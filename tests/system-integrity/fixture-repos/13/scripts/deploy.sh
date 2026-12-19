#!/usr/bin/env bash
set -euo pipefail
slot="$1"
# Upload the package; the platform restarts the slot in the background.
platform-cli webapp deploy --slot "$slot" --src-path ./dist.zip --async
echo "Deployment to $slot started"
