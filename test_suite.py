import unittest
from network_audit import audit_network_rules, firewall_rules
from iam_audit import audit_iam_users, iam_users
from container_audit import audit_containers, containers

class TestSecuritySuite(unittest.TestCase):
    def test_network_risk(self):
        test_net = [{"rule_name": "ssh-open", "source": "0.0.0.0/0", "port": 22, "protocol": "TCP", "action": "Allow"}]
        sonuc = audit_network_rules(test_net)
        self.assertEqual(len(sonuc), 1)
    def test_iam_risk(self):
        test_iam = [{"username": "admin1", "role": "Owner", "mfa_enabled": False, "last_login_days": 5}]
        sonuc = audit_iam_users(test_iam)
        self.assertEqual(len(sonuc), 1)
    def test_container_risk(self):
        test_cont = [{"name": "safe-app", "image": "app:v1.0", "run_as_root": False, "exposed_ports": []}]
        sonuc = audit_containers(test_cont)
        self.assertEqual(len(sonuc), 0)

if __name__ == "__main__":
    unittest.main()