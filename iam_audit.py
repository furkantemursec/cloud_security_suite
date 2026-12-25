import json

iam_users = [
    {"username": "furkan.admin", "role": "Global Administrator", "mfa_enabled": False, "last_login_days": 2},
    {"username": "yigit.dev", "role": "Contributor", "mfa_enabled": True, "last_login_days": 12},
    {"username": "old.vendor", "role": "Owner", "mfa_enabled": True, "last_login_days": 140},
    {"username": "baran.intern", "role": "Reader", "mfa_enabled": True, "last_login_days": 5}
]

def audit_iam_users(users):
    uyari = []
    for u in users:
        if u["mfa_enabled"] == False and u["role"] in ["Owner", "Global Administrator"]:
            uyari.append({"user": u["username"], "risk": "PRIVILEGED_ACCOUNT_NO_MFA", "severity": "CRITICAL"})
        if u["last_login_days"] > 90:
            uyari.append({"user": u["username"], "risk": "STALE_INACTIVE_ACCOUNT", "severity": "HIGH"})
    return uyari

rapor = audit_iam_users(iam_users)

try:
    with open("audit_iam_users.json", "w") as file:
        json.dump(rapor, file, indent=4)
    with open("audit_iam_users.json", "r") as file:
        print(file.read())
except Exception as e:
    print(f"Hatalı giriş: {e}")