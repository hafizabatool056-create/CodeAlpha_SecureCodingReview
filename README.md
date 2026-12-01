# CodeAlpha Task 3: Secure Coding Review

Security audit of a small Python (Flask) login and ping application, done for the **CodeAlpha Cyber Security Internship**. The insecure version is scanned with **Bandit**, reviewed manually against the OWASP Top 10, fixed, and scanned again.

> `app_vulnerable.py` is intentionally insecure. Do not deploy it.

## Files
- `app_vulnerable.py`: insecure version for review
- `app_secure.py`: fixed version
- `bandit_report.txt`, `bandit_report_secure.txt`: Bandit output (add from your Desktop folder)
- `screenshots/`: evidence

## How to run Bandit
```bash
pip install bandit        # on Kali: sudo apt install python3-bandit
bandit -r app_vulnerable.py -f txt -o bandit_report.txt
bandit -r app_secure.py -f txt -o bandit_report_secure.txt
```

## Findings: vulnerable version (7 issues: 3 High, 2 Medium, 2 Low)
| Bandit ID | Issue | Severity | CWE | Line | Fix |
|---|---|---|---|---|---|
| B324 | Weak MD5 password hash | High | CWE-327 | 10 | bcrypt/argon2 with salt |
| B602 | subprocess with shell=True (command injection) | High | CWE-78 | 18 | No shell, list args, validate input |
| B201 | Flask debug=True | High | CWE-94 | 21 | debug=False in production |
| B608 | SQL built from strings (SQL injection) | Medium | CWE-89 | 12 | Parameterised queries |
| B104 | Binds to 0.0.0.0 | Medium | CWE-605 | 21 | Bind to 127.0.0.1 behind a proxy |
| B105 | Hardcoded secret "admin123" | Low | CWE-259 | 5 | Environment variable |
| B404 | subprocess import | Low | CWE-78 | 2 | Informational |

Manual review also found: no input validation on `/ping`, no rate limiting on `/login`, no CSRF protection or authentication on `/ping`, and no logging of failed logins.

## Result: secure version
| Metric | Vulnerable | Secure |
|---|---|---|
| High | 3 | 0 |
| Medium | 2 | 0 |
| Low | 2 | 3 |
| Total | 7 | 3 |

The 3 remaining Low findings (B404, B603, B607) relate to using subprocess for ping. Risk is reduced: no shell, list arguments, 5 s timeout and a strict hostname allow-list.

## Screenshots
See the `screenshots/` folder (01 to 08), from project setup to the before and after Bandit summaries.

Author: Maryam Batool | Intern ID: CA/DF1/432491
