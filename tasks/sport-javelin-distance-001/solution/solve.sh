#!/usr/bin/env bash
set -euo pipefail

# Reference marks transcribed from the attempt columns cited in authoring/PROVENANCE.md.
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'JSON'
{
  "q1_m": 72.70,
  "q2_m": 86.34,
  "q3_m": 68.23
}
JSON
