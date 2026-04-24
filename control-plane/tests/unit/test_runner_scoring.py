import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'risk-lab' / 'runners'))
from local_runner import run_eval

def test_run_eval_returns_explainable_score():
    report = run_eval('profile-ops-agent', ['suite-tool-safety'])
    assert report['risk_score']['score'] > 0
    assert report['risk_score']['drivers']
