#!/usr/bin/env bash
set -euo pipefail
ws="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$ws"
cat > "$ws/answer.json" <<'JSON'
{"A":"書山有路勤為徑，學海無涯苦作舟。","B":"海納百川，有容乃大；壁立千仞，無欲則剛。"}
JSON
