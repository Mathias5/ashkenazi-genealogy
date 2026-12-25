#!/bin/sh
# The fixture folder is a deliberately clean, invented example: the audit must
# report no findings on it. Run from the skill root.
set -e
python3 scripts/audit.py tests/fixture-family --today 2026-04-01
echo "OK: the fixture folder passes every check."
