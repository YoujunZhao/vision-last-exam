#!/usr/bin/env bash
set -euo pipefail
ws="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$ws"
here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
"${VLE_PYTHON:-python3}" -I "$here/recover.py" "$ws" > "$ws/answer.json"
