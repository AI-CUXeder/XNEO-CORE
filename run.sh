#!/usr/bin/env bash
set -e
if [ -f ".venv/bin/activate" ]; then
  source .venv/bin/activate
fi
export NVIDIA_API_KEY="${NVIDIA_API_KEY:-}"
echo "NVIDIA_API_KEY set? ${NVIDIA_API_KEY:+YES}"
uvicorn xneo.orchestrator:app --reload --host 0.0.0.0 --port 8000
