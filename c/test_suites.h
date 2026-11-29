/*
 * The test runner's suites beyond the corpus: each runs its checks, prints
 * its summary and returns the number that failed.
 */

#ifndef TEST_SUITES_H
#define TEST_SUITES_H

int test_tagged(void);
int test_references(void);
int test_symbols(void);

#endif
