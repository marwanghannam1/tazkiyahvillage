#!/bin/sh
# Build and publish tazkiyahvillage.com
set -e
cd "$(dirname "$0")"
PYTHONIOENCODING=utf-8 python build.py
git add -A
git diff --cached --quiet && { echo "No changes to publish"; exit 0; }
git -c user.name=marwanghannam1 -c user.email=marwanghannam1@users.noreply.github.com commit -qm "${1:-Update website}" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q && echo "Published"
