/* Symbol model and parser tests. The shared symbol corpus runs in test_yay.c. */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "test_suites.h"
#include "yay.h"

static int failures = 0;
static int checks = 0;

static void check(bool ok, const char *what) {
    checks++;
    if (!ok) {
        failures++;
        printf("FAIL: %s\n", what);
    }
}

static yay_value_t *parse_ok(const char *source) {
    yay_result_t result = yay_parse(source, 0, NULL);
    if (result.error) {
        printf("  %s: %s\n", source, result.error->message);
        yay_error_free(result.error);
        return NULL;
    }
    return result.value;
}

static void test_model(void) {
    yay_value_t *a = parse_ok("(list)\n");
    yay_value_t *b = parse_ok("(list)\n");
    yay_value_t *different = yay_symbol("map");
    yay_value_t *string = yay_string("list");
    yay_value_t *tagged = yay_tagged("list", yay_int(1));

    check(a && a->type == YAY_SYMBOL, "type");
    check(a && strcmp(a->data.name, "list") == 0, "name");
    check(yay_equal(a, b), "symbols with the same name are equal");
    check(!yay_equal(a, different), "symbols with different names differ");
    check(!yay_equal(a, string) && !yay_equal(string, a),
          "a symbol never equals a string");
    check(!yay_equal(a, tagged) && !yay_equal(tagged, a),
          "a symbol never equals a tag");

    char *text = yay_to_string(a);
    check(text && strcmp(text, "(list)") == 0, "to string");
    free(text);
    yay_free(a);
    yay_free(b);
    yay_free(different);
    yay_free(string);
    yay_free(tagged);
}

static void test_parse(void) {
    yay_value_t *v = parse_ok("(@@iterator)\n");
    check(v && v->type == YAY_SYMBOL &&
              strcmp(v->data.name, "@@iterator") == 0,
          "@@iterator is an ordinary symbol name");
    yay_free(v);

    v = parse_ok("(list) (kind)\n");
    yay_value_t *want = yay_tagged("kind", yay_symbol("list"));
    check(v && yay_equal(v, want), "a symbol takes a tag suffix");
    yay_free(v);
    yay_free(want);

    const char *refused[] = {
        "- - (d)\n  - e f\n",
        "- - (d)\n  - e!\n",
    };
    for (size_t i = 0; i < sizeof(refused) / sizeof(refused[0]); i++) {
        yay_result_t result = yay_parse(refused[i], 0, NULL);
        check(result.error != NULL,
              "bare text beside a nested symbol is refused");
        yay_result_free(&result);
    }
}

int test_symbols(void) {
    test_model();
    test_parse();
    printf("symbols: %d/%d checks passed\n", checks - failures, checks);
    return failures;
}
