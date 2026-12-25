import json
from network_audit import audit_network_rules, firewall_rules
from iam_audit import audit_iam_users, iam_users
from container_audit import audit_containers, containers

def run_all_audits():
    try:
        iam_findings = audit_iam_users(iam_users)
        network_findings = audit_network_rules(firewall_rules)
        container_findings = audit_containers(containers)
        sonuc = {"summary": {"total_network_risks": len(network_findings), "total_iam_findings": len(iam_findings), "total_container_findings": len(container_findings)}, "network_findings": network_findings, "iam_findings": iam_findings, "container_findings": container_findings}
        with open("full_security_report.json", "w") as file:
            json.dump(sonuc, file, indent=4)
        with open("full_security_report.json", "r") as file:
            print(file.read())
    except Exception as a:
        print(f"Hata oluştu: {a}")

run_all_audits()