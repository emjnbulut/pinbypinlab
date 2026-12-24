#!/usr/bin/env bash
set -u

LESSON_DIR="$(cd "$(dirname "$0")" && pwd)"
UNO_DIR="$(cd "$LESSON_DIR/../.." && pwd)"
RUN="$UNO_DIR/sim/run.mjs"

fail=0
run_case() {
  local name="$1" sketch="$2" scenario="$3"
  echo "=== $name ==="
  if node "$RUN" "$sketch" --scenario "$scenario"; then
    echo "RESULT $name: PASS"
  else
    echo "RESULT $name: FAIL"
    fail=1
  fi
}

run_case "step1_light" "$LESSON_DIR/step1_light/Step1Light" "$LESSON_DIR/step1_light/scenario.json"
run_case "step2_missed" "$LESSON_DIR/step2_missed/Step2Missed" "$LESSON_DIR/step2_missed/scenario.json"
run_case "crossing" "$LESSON_DIR/crossing/Crossing" "$LESSON_DIR/crossing/scenario.json"

if [ "$fail" -ne 0 ]; then
  echo "TRAFFIC LIGHT TESTS: FAIL"
  exit 1
fi
echo "TRAFFIC LIGHT TESTS: ALL PASS"
