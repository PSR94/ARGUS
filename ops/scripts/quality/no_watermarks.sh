#!/usr/bin/env bash
set -euo pipefail
terms=("generated"" by" "chat""gpt" "co""dex" "ai-""generated" "lorem"" ipsum")
pattern=$(IFS='|'; echo "${terms[*]}")
! rg -i "$pattern" . --glob '!node_modules/**' --glob '!.git/**' --glob '!.venv/**'
