# Security Coding Review Report

## CodeAlpha Cyber Security Internship — Task 3

### Project: Secure Coding Review

---

## 1. Introduction

This project performs a security review of a Python Flask web application.

The review was conducted using:

- Manual code inspection
- Bandit static security analysis
- Secure coding best practices

The purpose of the review is to identify common security vulnerabilities,
understand their security impact, and implement safer coding practices.

The project contains two versions of the application:

- `vulnerable_app.py` — intentionally vulnerable version
- `secure_app.py` — improved and security-focused version

---

## 2. Technology Used

- **Programming Language:** Python
- **Framework:** Flask
- **Database:** SQLite
- **Security Analysis Tool:** Bandit
- **Testing Method:** Static Code Analysis and Manual Review

---

## 3. Files Reviewed

### vulnerable_app.py

This application intentionally contains several insecure coding practices
for security auditing and educational purposes.

The vulnerable application was used as the baseline for identifying
security issues.

### secure_app.py

This file contains the improved version of the application.

Security controls were added to address the vulnerabilities identified
during the review.

---

# 4. Security Scan

Bandit was used to perform static security analysis of the vulnerable
application.

### Command Used

```bash
python -m bandit -r vulnerable_app.py