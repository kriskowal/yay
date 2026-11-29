#!/bin/bash
# Reads test/yay and test/nay with every port this machine can build and run,
# and writes each port's readings to <out>/<port>.jsonl, one JSON line per
# case, or the reason it was not run to <out>/<port>.skipped.
# Usage: scripts/examples-page/observe/run.sh <out>

set -euo pipefail

HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "$HERE/../../.." && pwd)
OUT=$1
mkdir -p "$OUT/build"
OUT=$(cd "$OUT" && pwd)
rm -f "$OUT"/*.jsonl "$OUT"/*.skipped

skip() {
  echo "$2" >"$OUT/$1.skipped"
  echo "$1: skipped: $2" >&2
}

if command -v cc >/dev/null; then
  cc -std=c11 -Wall -Wextra -Werror -O2 -I "$ROOT/c" "$HERE/observe.c" "$ROOT/c/yay.c" -lm -o "$OUT/build/observe-c"
  "$OUT/build/observe-c" "$ROOT" >"$OUT/c.jsonl"
else
  skip c "no C compiler"
fi

if command -v go >/dev/null; then
  mkdir -p "$OUT/build/go-tmp"
  (cd "$HERE/go" && GOTMPDIR="$OUT/build/go-tmp" GOFLAGS=-mod=mod go run . "$ROOT") >"$OUT/go.jsonl"
else
  skip go "no Go toolchain"
fi

if command -v node >/dev/null; then
  node "$HERE/observe.mjs" "$ROOT" >"$OUT/js.jsonl"
else
  skip js "no Node.js"
fi

if command -v python3 >/dev/null; then
  python3 -I "$HERE/observe.py" "$ROOT" >"$OUT/py.jsonl"
else
  skip py "no Python 3"
fi

if command -v cargo >/dev/null; then
  (cd "$HERE/rust" && CARGO_TARGET_DIR="$OUT/build/rust" cargo run --release -q -- "$ROOT") >"$OUT/rs.jsonl"
else
  skip rs "no Rust toolchain"
fi

skip java "no driver here yet (this page was made without a JDK)"
skip scm "no driver here yet (this page was made without Guile)"
