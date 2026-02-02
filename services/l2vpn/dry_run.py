import json
import os
from common.nso_client import NSOClient

NSO_BASE_URL = os.getenv("NSO_BASE_URL", "http://192.168.68.103:8080/restconf")
#NSO_USER = os.getenv("API_USERNAME")
#NSO_PASS = os.getenv("API_PASSWORD")
NSO_USER = "admin"
NSO_PASS = "admin"

if not NSO_USER or not NSO_PASS:
    raise RuntimeError("NSO credentials not set in environment")

client = NSOClient(
    base_url=NSO_BASE_URL,
    username=NSO_USER,
    password=NSO_PASS
)

#SERVICE_PATH = "/data/l2vpn:l2vpn-service"
DRY_RUN_OP = "/operations/tailf-ncs:services-dry-run"

print("[1/2] Loading L2VPN service intent")
with open("services/l2vpn/service.json") as f:
    service_data = json.load(f)

print("[2/2] Submitting service and running dry-run")
"""
SERVICE_NAME = "L2VPN-DEMO"
INSTANCE_PATH = f"/data/l2vpn:l2vpn-service={SERVICE_NAME}"

client.put(
    f"/data/l2vpn:l2vpn-service={SERVICE}",
    {}
)

# For PUT to a specific instance with key in URL, don't repeat the key in payload
service_payload = service_data

client.put(INSTANCE_PATH, service_payload)
"""
SERVICE = "L2VPN-demo"

print("[1/2] Creating complete service")
client.put(
    f"/data/l2vpn:l2vpn-service={SERVICE}",
    {
        "l2vpn:l2vpn-service": {
            "service-name": SERVICE,
            "endpoint": [
                {
                    "name": "A",
                    "device": "ios-0",
                    "interface": "GigabitEthernet0/0",
                    "vlan-id": 100
                },
                {
                    "name": "B",
                    "device": "ios-1",
                    "interface": "GigabitEthernet0/0",
                    "vlan-id": 100
                }
            ]
        }
    }
)

print("[2/2] Running dry-run")
print("L2VPN service created successfully")

dry_run_payload = {
    "tailf-ncs:input": {
        "path": f"/l2vpn:l2vpn-service[service-name='{SERVICE}']",
        "outformat": "cli"
    }
}

dry_run_result = client.post_operation(DRY_RUN_OP, dry_run_payload)

print("\n=== DRY-RUN OUTPUT ===")
print(json.dumps(dry_run_result, indent=2))

print("\nL2VPN dry-run completed successfully")

