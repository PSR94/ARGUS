from fastapi.testclient import TestClient
from argus_api.main import app

def test_report_export_json():
    client = TestClient(app)
    run = client.post('/api/v1/evals/run', json={'profile_id':'profile-doc-qa','suite_ids':['suite-grounding-refusal']}).json()
    res = client.post(f"/api/v1/reports/{run['id']}/export", json={'format':'json'})
    assert res.status_code == 200
    assert res.json()['path'].endswith('.json')
    report = client.get(f"/api/v1/reports/{run['id']}").json()
    assert report['artifacts']
