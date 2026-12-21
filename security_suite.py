import json

azure_vms = [{"name": "web-prod", "open_ports": [80, 443]}, {"name": "db-internal", "open_ports": [22, 5432]}, {"name": "jump-box", "open_ports": [3389]}]
server_files = [{"file": "ssh_key.pem", "perm": "600"}, {"file": "db_passwords.env", "perm": "777"}, {"file": "api_secret.json", "perm": "644"}]

def find_critical_vms(vms):
    kritik_bulunan = []
    for vm in vms:
        if 22 in vm["open_ports"] or 3389 in vm["open_ports"]:
            kritik_bulunan.append(vm["name"])
    return kritik_bulunan

def audit_permissions(files):
    audits = []
    for f in files:
        if f["perm"] != "600":
            audits.append(f["file"])
    return audits

rapor = {"exposed_vms": find_critical_vms(azure_vms), "insecure_files": audit_permissions(server_files)}

with open("daily_audit.json", "w") as f:
    json.dump(rapor, f, indent=4)

with open("daily_audit.json", "r") as f:
    print(f.read())
    
