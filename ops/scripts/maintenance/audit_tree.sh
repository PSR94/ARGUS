#!/usr/bin/env bash
set -euo pipefail
find . -type d -empty -not -path './.git/*'
