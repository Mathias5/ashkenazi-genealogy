#!/bin/sh
# Run from anywhere: sh ashkenazi-genealogy/tests/run.sh
set -e
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.."

# 1. A clean invented folder must produce no findings.
python3 scripts/audit.py tests/fixture-family --today 2026-04-01
echo "OK: the fixture folder passes every check."

# 2. The demo folder must produce exactly the six findings shown in the README.
{ python3 scripts/audit.py examples/demo-family --today 2026-12-01 || true; } |
  sed 's/^Audited .*/Audited demo-family/' | diff tests/demo-expected.txt -
echo "OK: the demo folder shows its six planted mistakes."

# 3. Dates.
python3 tests/test_hebrew_date.py
