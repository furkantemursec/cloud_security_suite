import json

containers = [
    {"name": "auth-api", "image": "company/auth-api:latest", "run_as_root": True, "exposed_ports": [22, 443]},
    {"name": "payment-worker", "image": "company/payment:v1.4.2", "run_as_root": False, "exposed_ports": [8080]},
    {"name": "report-service", "image": "company/report:latest", "run_as_root": True, "exposed_ports": [80]},
    {"name": "redis-cache", "image": "redis:7.2-alpine", "run_as_root": False, "exposed_ports": [3883]}
]

def audit_containers(container_list):
    uyari = []
    for c in container_list:
        if c["image"].endswith(":latest"):
            uyari.append({"container": c["name"], "risk": "UNPINNED_LATEST_TAG", "severity": "MEDIUM"})
        if c["run_as_root"] == True:
            uyari.append({"container": c["name"], "risk": "CONTAINER_RUNNING_AS_ROOT", "severity": "HIGH"})
        if 22 in c["exposed_ports"]:
            uyari.append({"container": c["name"], "risk": "SSH_ENABLED_IN_CONTAINER", "severity": "CRITICAL"})
    return uyari

rapor = audit_containers(containers)

try:
    with open("audit_containers.json", "w") as file:
        json.dump(rapor, file, indent=4)
    with open("audit_containers.json", "r") as file:
        print(file.read())
except Exception as e:
    print(f"Hatalı giriş: {e}")
