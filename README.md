# Savant RRF API — Auto-Generated Repo

## Quickstart (local)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
./scripts/start_local.sh
```

Open:
- http://127.0.0.1:8000/docs

## Run Bench + Gate
```bash
./scripts/run_bench_local.sh http://127.0.0.1:8000 /judge
```

Artifacts in `artifacts/`: smoke.json, hardening.json, benchmark.json, gate.json.

## Replace placeholder core
Replace `savant_core/judge.py` with your AGIRRFCore + HF models pipeline.
