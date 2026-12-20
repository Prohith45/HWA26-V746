#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$repo_dir/agentic-mode"

if [[ -z "${LOBO_PYTHON:-}" ]]; then
    if [[ ! -x .venv/bin/python ]]; then
        "${PYTHON_BIN:-python3.12}" -m venv .venv
    fi
    LOBO_PYTHON="$PWD/.venv/bin/python"
    if [[ ! -e .venv/.lobo-requirements-installed || requirements.txt -nt .venv/.lobo-requirements-installed ]]; then
        "$LOBO_PYTHON" -m pip install -r requirements.txt
        touch .venv/.lobo-requirements-installed
    fi
fi

if [[ ! -f .env && -z "${LLM_PROVIDER:-}" ]]; then
    cp .env.example .env
    printf '%s\n' 'Configure agentic-mode/.env for your local model or provider, then rerun ./start_lobo.sh.'
    exit 1
fi

exec "$LOBO_PYTHON" -m brain.main
