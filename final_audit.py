import json

cloud_services = [
    {"service": "user-database", "subnet": "Public", "port": 5432, "encryption": False, "backup_enabled": True},
    {"service": "payment-gateway", "subnet": "Private", "port": 443, "encryption": True, "backup_enabled": True},
    {"service": "admin-panel", "subnet": "Public", "port": 22, "encryption": True, "backup_enabled": False},
    {"service": "analytics-worker", "subnet": "Private", "port": 8080, "encryption": False, "backup_enabled": False}
]

def audit_services(services):
    uyarilar = []
    for s in services:
        if s["subnet"] == "Public" and s["port"] != 443:
            uyarilar.append({"service": s["service"], "risk": "EXPOSED_PUBLIC_PORT", "severity": "CRITICAL"})
        if s["encryption"] == False:
            uyarilar.append({"service": s["service"], "risk": "UNENCRYPTED_DATA", "severity": "HIGH"})
        if s["backup_enabled"] == False:
            uyarilar.append({"service": s["service"], "risk": "NO_BACKUP", "severity": "MEDIUM"})
    return uyarilar

rapor = audit_services(cloud_services)

with open("final_audit_reports.json", "w") as file:
    json.dump(rapor, file, indent=4)
with open("final_audit_reports.json", "r") as file:
    print(file.read())
