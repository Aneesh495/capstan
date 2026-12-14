#!/usr/bin/env bash
# Outputs the active Git commit SHA or local timestamp for catalog compilation tracking.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"

if command -v git >/dev/null 2>&1 && [ -e "$ROOT_DIR/.git" ]; then
  # Git hooks and parent build jobs can point Git at a different checkout.
  (unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR; git -C "$ROOT_DIR" rev-parse --short HEAD) 2>/dev/null || date +%s
else
  date +%s
fi
