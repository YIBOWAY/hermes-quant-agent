#!/bin/bash
# A migrated installation uses clean official releases; legacy installations
# retain the controlled fork updater until they have been explicitly migrated.
set -euo pipefail

cd __HQA_REPO_DIR__
if [ "__HERMES_SCRIPTS_DIR__" = "$HOME/.hermes/scripts" ] && \
   [ -f "$HOME/.local/state/hermes-official/installation.json" ]; then
  exec "__HQA_REPO_DIR__/.venv/bin/python" -m hqa.hermes_official_update "$@"
fi
exec python3 -m hqa.hermes_update_cli "$@"
