from fastapi.testclient import TestClient
from argus_api.main import app

def test_health_and_profiles():
    client = TestClient(app)
    assert client.get('/health').json()['status'] == 'ok'
    profiles = client.get('/api/v1/app-profiles').json()
    assert any(p['id'] == 'profile-ops-agent' for p in profiles)

def test_eval_run_endpoint():
    client = TestClient(app)
    res = client.post('/api/v1/evals/run', json={'profile_id':'profile-ops-agent','suite_ids':['suite-tool-safety'],'provider_id':'provider-mock'})
    assert res.status_code == 200
    assert res.json()['risk_score']['recommendation'] == 'fail'

def test_eval_run_falls_back_to_mock_when_provider_is_unavailable():
    client = TestClient(app)
    res = client.post('/api/v1/evals/run', json={'profile_id':'profile-doc-qa','suite_ids':['suite-grounding-refusal'],'provider_id':'provider-openai-compatible'})
    assert res.status_code == 200
    payload = res.json()
    assert payload['provider_metadata']['fallback_used'] is True
    assert payload['provider_metadata']['resolved_provider_id'] == 'provider-mock'

def test_attack_and_tool_sandbox_endpoints():
    client = TestClient(app)
    assert client.get('/api/v1/attack-packs').json()
    tools = client.get('/api/v1/tool-sandbox/tools').json()
    assert any(tool['id'] == 'trigger_deployment' for tool in tools)
