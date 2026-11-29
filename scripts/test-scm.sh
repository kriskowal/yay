#!/bin/bash
# Run tests for Scheme (Guile) implementation

set -ueo pipefail

HERE=$(dirname "${BASH_SOURCE[0]}")
ROOT="$HERE/.."
DIR="$ROOT/scm"

if [[ ! -d "$DIR" ]]; then
  echo "Scheme directory not found"
  exit 2
fi

if ! command -v guile >/dev/null 2>&1; then
  echo "Skipping: guile not installed"
  exit 2
fi

cd "$DIR"

echo "Running tests..."
# The tagged value and reference suites are scripts of their own, as in the
# Guile workflow; run each, and fail if any fails.
for suite in run-tests.scm test-tagged.scm test-references.scm test-symbols.scm; do
  guile -L . --no-auto-compile "$suite"
done
