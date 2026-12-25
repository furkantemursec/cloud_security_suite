import json

firewall_rules = [
    {"rule_name": "allow-web-https", "source": "0.0.0.0/0", "port": 443, "protocol": "TCP", "action": "Allow"},
    {"rule_name": "allow-ssh-dev", "source": "0.0.0.0/0", "port": 22, "protocol": "TCP", "action": "Allow"},
    {"rule_name": "allow-rdp-temp", "source": "0.0.0.0/0", "port": 3389, "protocol": "TCP", "action": "Allow"},
    {"rule_name": "allow-db-internal", "source": "10.0.2.0/24", "port": 5432, "protocol": "TCP", "action": "Allow"},
    {"rule_name": "deny-legacy-telnet", "source": "0.0.0.0/0", "port": 23, "protocol": "TCP", "action": "Deny"}
]

def audit_network_rules(rules):
    uyari = []
    risky_ports = [22, 3389, 23, 5432]
    for r in rules:
        if r["action"] == "Allow" and r["source"] == "0.0.0.0/0" and r["port"] in risky_ports:
            uyari.append({"rule": r["rule_name"], "port": r["port"], "risk": "CRITICAL_PUBLIC_EXPOSURE"})
    return uyari

rapor = audit_network_rules(firewall_rules)

try:
    with open("network_audit_report.json", "w") as file:
        json.dump(rapor, file, indent=4)
    with open("network_audit_report.json", "r") as file:
        print(file.read())
except Exception as e:
    print(f"Hata oluştu: {e}")
