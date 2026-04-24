SHELL := /bin/bash

.PHONY: bootstrap seed api console test gate compose-up compose-down
bootstrap:
	python3 -m venv .venv
	. .venv/bin/activate && pip install -e control-plane[dev]
	cd console && npm install

seed:
	. .venv/bin/activate && python ops/scripts/seed/load_seed_data.py

api:
	. .venv/bin/activate && uvicorn argus_api.main:app --app-dir control-plane --reload --host 0.0.0.0 --port 8080

console:
	cd console && npm run dev

test:
	. .venv/bin/activate && pytest control-plane/tests risk-lab/tests


gate:
	. .venv/bin/activate && python3 risk-lab/runners/ci_gate.py --config quality-gates/eval_configs/default.yaml

compose-up:
	docker compose up --build

compose-down:
	docker compose down -v
