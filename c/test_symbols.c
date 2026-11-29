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

    const char surrogate[] = "\xed\xa0\x80";
    check(yay_string(surrogate) == NULL, "a string constructor refuses a surrogate");
    check(yay_symbol(surrogate) == NULL, "a symbol constructor refuses a surrogate");
    check(yay_tagged(surrogate, NULL) == NULL, "a tag constructor refuses a surrogate");
    yay_value_t *object = yay_object();
    yay_object_set(object, surrogate, yay_int(1));
    check(object->data.object.length == 0, "an object key constructor refuses a surrogate");
    yay_free(object);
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
        "- - (d)\n  - e\n",
        "- e f\n",
        "- (a)\n- e\n",
    };
    for (size_t i = 0; i < sizeof(refused) / sizeof(refused[0]); i++) {
        yay_result_t result = yay_parse(refused[i], 0, NULL);
        check(result.error != NULL,
              "bare text beside a nested symbol is refused");
        yay_result_free(&result);
    }
}

/* Is source refused with exactly this message? */
static bool refused_with(const char *source, const char *message) {
    yay_result_t result = yay_parse(source, 0, NULL);
    bool ok = result.error && strcmp(result.error->message, message) == 0;
    if (!ok) {
        printf("  %s: %s\n", source,
               result.error ? result.error->message : "(parsed)");
    }
    yay_result_free(&result);
    return ok;
}

/* A colon in a root tag line's comment is not a key's. */
static void test_root_comment_colon(void) {
    yay_value_t *v = parse_ok("(a)  # note: here\n");
    yay_value_t *want = yay_symbol("a");
    check(v && yay_equal(v, want), "a root symbol's comment may hold a colon");
    yay_free(v);
    yay_free(want);

    v = parse_ok("(a) (b)  # note: here\n");
    want = yay_tagged("b", yay_symbol("a"));
    check(v && yay_equal(v, want),
          "a tagged root symbol's comment may hold a colon");
    yay_free(v);
    yay_free(want);

    v = parse_ok("(t)  # note: x\n- 1\n");
    yay_value_t *list = yay_array();
    yay_array_push(list, yay_int(1));
    want = yay_tagged("t", list);
    check(v && yay_equal(v, want), "a tagged list's comment may hold a colon");
    yay_free(v);
    yay_free(want);

    v = parse_ok("(t)  # a: b\na: 1\n");
    yay_value_t *object = yay_object();
    yay_object_set(object, "a", yay_int(1));
    want = yay_tagged("t", object);
    check(v && yay_equal(v, want),
          "a tagged mapping's comment may hold a colon");
    yay_free(v);
    yay_free(want);

    const char *comments[] = {
        "(t)  # 'q: r\n- 1\n",
        "(t)  # (x): y\n- 1\n",
        "(t) # note: x\n- 1\n",
        "(a)  # 'x': y\n",
        "(a)  # <x:y>\n",
    };
    for (size_t i = 0; i < sizeof(comments) / sizeof(comments[0]); i++) {
        v = parse_ok(comments[i]);
        check(v != NULL, "quotes and tags in a comment hide no key");
        yay_free(v);
    }

    check(refused_with("(a): 1\n", "A key is a string"),
          "a symbol as a key is refused");
    check(refused_with("(a): 1  # c: d\n", "A key is a string"),
          "a symbol as a key is refused before a comment");
    check(refused_with("(a) b: 1\n", "A key is a string"),
          "a tag before a key is refused");
    check(refused_with("(a)  'k': v\n", "A key is a string"),
          "a tag before a quoted key is refused");
    check(refused_with("('a'): 1\n", "A key is a string"),
          "a quoted tag as a key is refused");
    check(refused_with("(a) # note: here\n",
                       "Expected two spaces before a comment"),
          "a comment's colon does not hide its spacing");
}

int test_symbols(void) {
    test_model();
    test_parse();
    test_root_comment_colon();
    printf("symbols: %d/%d checks passed\n", checks - failures, checks);
    return failures;
}
