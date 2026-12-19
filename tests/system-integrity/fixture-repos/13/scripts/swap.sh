#!/usr/bin/env bash
set -euo pipefail
platform-cli webapp slot swap --slot "$1" --target-slot "$2"
