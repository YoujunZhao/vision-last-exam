#!/usr/bin/env bash
set -euo pipefail
ws="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$ws"
cat > "$ws/answer.json" <<'JSON'
{"A":"Chopin, Nocturne No. 20 in C-sharp minor, Op. posth.","B":"Chopin, Prelude in E minor, Op. 28 No. 4"}
JSON
