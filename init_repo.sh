#!/usr/bin/env bash
# Usage: ./init_repo.sh <remote-url>
set -e
git init -b main
git add .
git commit -m "Initial project skeleton"
if [ -n "$1" ]; then
  git remote add origin "$1"
  git push -u origin main
fi
for b in parser-core expressions input-errors gui tree-drawing; do git branch feature/$b; done
