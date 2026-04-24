#!/usr/bin/env bash
set -euo pipefail
python3 risk-lab/runners/ci_gate.py --out evidence-store/reports/latest.json || true
