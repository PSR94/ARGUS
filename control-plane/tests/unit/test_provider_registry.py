import importlib.util
from pathlib import Path


def test_provider_registry_hides_secret_fields():
    root = Path(__file__).resolve().parents[3]
    path = root / "model-targets" / "registry" / "provider_registry.py"
    spec = importlib.util.spec_from_file_location("provider_registry_under_test", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    providers = module.ProviderRegistry(root).list_public()
    assert any(provider["id"] == "provider-mock" and provider["status"] == "available" for provider in providers)
    assert all("api_key" not in provider for provider in providers)
