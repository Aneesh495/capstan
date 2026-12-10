#!/usr/bin/env bash
# Outputs the active Git commit SHA or local timestamp for catalog compilation tracking.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"

if command -v git >/dev/null 2>&1 && [ -e "$ROOT_DIR/.git" ]; then
  git -C "$ROOT_DIR" rev-parse --short HEAD 2>/dev/null || date +%s
else
  date +%s
fi
