#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$repo_dir/agentic-mode"
if [[ -x .venv/bin/python ]]; then
    default_python="$PWD/.venv/bin/python"
else
    default_python=python3
fi
exec "${LOBO_PYTHON:-$default_python}" -m pytest tests --cov=brain --cov-report=term "$@"
