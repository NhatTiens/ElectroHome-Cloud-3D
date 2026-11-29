"""Run against a real Compose deployment; no mock success."""
import json
import os
from urllib.request import urlopen

base = os.environ.get("SMOKE_BASE_URL", "http://127.0.0.1:8080").rstrip("/")


def get(path):
    with urlopen(base + path, timeout=10) as response:
        assert response.status == 200
        return json.load(response)


with urlopen(base, timeout=10) as response:
    assert b"ElectroHome Cloud 3D" in response.read()
assert get("/health")["service"] == "electrohome-api"
assert get("/ready")["dependencies"]["postgresql"] == "ok"
assert get("/api/v1/version")["version"] == "0.1.0"
print("PASS: live frontend HTTP, proxied API, real readiness and version")
