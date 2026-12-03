#!/usr/bin/env bash
# Build dist/prose-polish.zip (and .skill) for uploading to Claude.ai / Claude Desktop.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir dist
(cd skills && zip -qr ../dist/prose-polish.zip prose-polish -x '*/__pycache__/*' '*.pyc')
cp dist/prose-polish.zip dist/prose-polish.skill
echo "built dist/prose-polish.zip"
