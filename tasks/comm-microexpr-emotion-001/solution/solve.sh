#!/usr/bin/env bash
set -euo pipefail
# Oracle replays the reference annotations to test the verifier.
ws="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$ws"
cat > "$ws/answer.json" <<'JSON'
{"A": "contempt", "B": "surprise", "C": "contempt"}
JSON
