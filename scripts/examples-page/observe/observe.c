/* Reads every case in test/yay and test/nay with the C port and prints one
 * JSON line per case: the value it reads, in the canonical form every observe
 * driver shares, or the whole message of its error.
 *
 * Usage: cc -std=c11 -I c observe.c c/yay.c -lm -o observe && ./observe <repo>
 */
#define _DEFAULT_SOURCE
#include <dirent.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "yay.h"

static void hex(const unsigned char *p, size_t n) {
    for (size_t i = 0; i < n; i++) printf("%02x", p[i]);
}

static void hexstr(const char *s) {
    putchar('"');
    hex((const unsigned char *)s, strlen(s));
    putchar('"');
}

static void jstr(const char *s) {
    putchar('"');
    for (const unsigned char *p = (const unsigned char *)s; *p; p++) {
        if (*p == '"' || *p == '\\') printf("\\%c", *p);
        else if (*p < 0x20) printf("\\u%04x", *p);
        else putchar(*p);
    }
    putchar('"');
}

static void canon(const yay_value_t *v) {
    switch (v->type) {
    case YAY_UNDEFINED: printf("[\"undefined\"]"); break;
    case YAY_NULL: printf("[\"null\"]"); break;
    case YAY_BOOL: printf("[\"bool\",%s]", v->data.boolean ? "true" : "false"); break;
    case YAY_INT:
        printf("[\"int\",\"%s%s\"]", v->data.bigint.negative ? "-" : "", v->data.bigint.digits);
        break;
    case YAY_FLOAT: {
        double d = v->data.number;
        if (d != d) { printf("[\"float\",\"nan\"]"); break; }
        uint64_t bits;
        memcpy(&bits, &d, sizeof bits);
        printf("[\"float\",\"%016llx\"]", (unsigned long long)bits);
        break;
    }
    case YAY_STRING: printf("[\"str\","); hexstr(v->data.string); printf("]"); break;
    case YAY_REFERENCE: printf("[\"ref\","); hexstr(v->data.reference); printf("]"); break;
    case YAY_SYMBOL: printf("[\"symbol\","); hexstr(v->data.name); printf("]"); break;
    case YAY_BYTES:
        printf("[\"bytes\",\"");
        hex(v->data.bytes.data, v->data.bytes.length);
        printf("\"]");
        break;
    case YAY_ARRAY:
        printf("[\"array\",[");
        for (size_t i = 0; i < v->data.array.length; i++) {
            if (i) putchar(',');
            canon(v->data.array.items[i]);
        }
        printf("]]");
        break;
    case YAY_OBJECT:
        printf("[\"object\",[");
        for (size_t i = 0; i < v->data.object.length; i++) {
            if (i) putchar(',');
            putchar('[');
            hexstr(v->data.object.pairs[i].key);
            putchar(',');
            canon(v->data.object.pairs[i].value);
            putchar(']');
        }
        printf("]]");
        break;
    case YAY_TAGGED:
        printf("[\"tag\",");
        hexstr(v->data.tagged.tag);
        putchar(',');
        canon(v->data.tagged.payload);
        putchar(']');
        break;
    }
}

static int by_name(const struct dirent **a, const struct dirent **b) {
    return strcmp((*a)->d_name, (*b)->d_name);
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    const char *kinds[] = {"yay", "nay"};
    for (int k = 0; k < 2; k++) {
        char dir[4096];
        snprintf(dir, sizeof dir, "%s/test/%s", argv[1], kinds[k]);
        struct dirent **names;
        int n = scandir(dir, &names, NULL, by_name);
        if (n < 0) { perror(dir); return 1; }
        for (int i = 0; i < n; i++) {
            const char *name = names[i]->d_name;
            size_t len = strlen(name);
            if (len < 5 || strcmp(name + len - 4, k ? ".nay" : ".yay") != 0) continue;
            char file[8192];
            snprintf(file, sizeof file, "%s/%s", dir, name);
            FILE *f = fopen(file, "rb");
            if (!f) { perror(file); return 1; }
            fseek(f, 0, SEEK_END);
            long size = ftell(f);
            fseek(f, 0, SEEK_SET);
            char *src = malloc(size + 1);
            if (fread(src, 1, size, f) != (size_t)size) { perror(file); return 1; }
            src[size] = 0;
            fclose(f);
            printf("{\"case\":\"%s/%.*s\",", kinds[k], (int)(len - 4), name);
            /* As test_yay.c reads them: the bytes and their length, the file name given. */
            yay_result_t r = yay_parse(src, (size_t)size, name);
            if (r.error) {
                printf("\"error\":");
                jstr(r.error->message);
            } else {
                printf("\"value\":");
                canon(r.value);
            }
            printf("}\n");
            fflush(stdout);
            yay_result_free(&r);
            free(src);
            free(names[i]);
        }
        free(names);
    }
    return 0;
}
