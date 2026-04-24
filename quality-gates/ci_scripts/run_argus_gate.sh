#!/usr/bin/env bash
set -euo pipefail
python3 risk-lab/runners/ci_gate.py --config quality-gates/eval_configs/default.yaml --out evidence-store/reports/ci-gate-report.json
