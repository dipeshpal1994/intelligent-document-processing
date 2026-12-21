import json
import urllib.request

request = urllib.request.Request(
    "http://localhost:8000/v1/documents",
    data=b'{"file_name":"invoice-1001.txt","content":"INVOICE 1001 Total: $245.50 Vendor: Acme Ltd","document_type":"invoice"}',
    headers={"content-type": "application/json", "x-api-key": "local-development-key"},
    method="POST",
)
with urllib.request.urlopen(request, timeout=10) as response:
    body = json.load(response)
assert "document_id" in body, body
print(json.dumps(body, indent=2))
