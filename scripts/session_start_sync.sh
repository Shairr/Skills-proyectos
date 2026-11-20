#!/usr/bin/env sh
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
python3 "$SCRIPT_DIR/sync_context.py" --hook 2>/dev/null || python "$SCRIPT_DIR/sync_context.py" --hook
