#!/usr/bin/env bash
# Smoke tests: the checker must pass a faithful rewrite and flag an overclaiming one.
set -euo pipefail
cd "$(dirname "$0")/.."
CHK=skills/prose-polish/scripts/check_invariants.py
F=tests/fixtures

python3 "$CHK" "$F/original.md" "$F/faithful.md" --strict >/dev/null
echo "pass: faithful rewrite is clean"

if python3 "$CHK" "$F/original.md" "$F/overclaimed.md" --strict >/dev/null; then
  echo "FAIL: overclaimed rewrite was not flagged"; exit 1
fi
python3 "$CHK" "$F/original.md" "$F/overclaimed.md" --json | python3 -c 'import json,sys; json.load(sys.stdin)'
echo "pass: overclaimed rewrite flagged, JSON output parses"

bash -n install.sh && echo "pass: install.sh syntax"
for f in .claude-plugin/plugin.json .claude-plugin/marketplace.json gemini-extension.json; do
  python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "$f"
done
echo "pass: manifests are valid JSON"
