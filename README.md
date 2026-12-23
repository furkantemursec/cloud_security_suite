Cloud & Linux Security Audit Suite

An automated Python security auditing tool that inspects both Azure Virtual Machine (VM) network configurations and Linux file permissions, exporting findings into a structured JSON report.

Features

• Azure VM Port Scanner: Detects virtual machines with exposed remote management ports (SSH - 22 and RDP - 3389).
• Linux Permission Auditor: Identifies sensitive configuration and key files that do not enforce strict owner-only access (chmod 600).
• Automated JSON Reporting: Consolidates all detected vulnerabilities into a clean, machine-readable daily_audit.json file for security teams.

Usage

bash
python security_suite.py

Author: Furkan - Dec 2026
