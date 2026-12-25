Cloud & Container Security Audit Suite

A modular, Python-based security auditing tool designed to automatically detect network firewall misconfigurations, identity and access risks (IAM), and container security vulnerabilities across cloud-native environments.

Features & Modules

• network_audit.py (Network & Firewall Auditor): Scans firewall/NSG rules to identify critical public exposures (0.0.0.0/0) on high-risk administrative and database ports (22, 3389, 23, 5432).
• iam_audit.py (Identity & Access Auditor): Audits IAM users to detect privileged accounts (Owner, Global Administrator) missing Multi-Factor Authentication (MFA) and flags stale/inactive accounts (> 90 days).
• container_audit.py (Container & Docker Auditor): Inspects container configurations for unpinned :latest image tags, containers running with root privileges, and exposed SSH (22) ports.
• main.py (Unified Orchestrator): Aggregates findings across all security modules with exception handling and generates a consolidated full_security_report.json output.
• test_suite.py (Automated Unit Tests): Built-in unittest suite validating detection logic and edge cases across all audit modules.

Quick Start


1. Run Full Security Audit

bash
python main.py
Kodu dikkatli kullanın.

2. Run Automated Unit Tests

bash
python -m unittest test_suite.py
Kodu dikkatli kullanın.

Tech Stack

• Language: Python 3 (Standard Library: json, unittest)
• Focus Areas: Cloud Security Posture Management (CSPM), Identity Security (IAM), Container Hardening, DevSecOps Automation
