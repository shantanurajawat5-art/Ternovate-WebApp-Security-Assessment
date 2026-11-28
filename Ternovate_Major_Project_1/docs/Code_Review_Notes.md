# Code Review Notes

Reviewed source: supplied `Major-WebApp-Security-Testing/vulnerable_app/vulnerable_app.py`

## Observations from source

| ID | Area | Source observation | Assessment |
|---|---|---|---|
| F-01 | Login SQL query | User-supplied username and password are interpolated into an SQL string before execution. | SQL injection risk is directly visible in source. Runtime impact was not tested. |
| F-02 | Comment insertion | Comment text is interpolated into an SQL INSERT statement. | SQL injection risk is directly visible in source. |
| F-03 | Search response | Search query is inserted directly into an HTML string. | Reflected HTML/script injection risk is directly visible in source. |
| F-04 | Comment rendering | Stored comment text is concatenated into HTML without escaping. | Stored HTML/script injection risk is directly visible in source. |
| F-05 | Session secret | A literal secret key is assigned in source code. | Secret-management weakness is directly visible in source. |
| F-06 | Debug server | The app starts with debug mode enabled. | Unsafe production configuration is directly visible in source. |
| V-01 | Security headers | No application-level security-header configuration is visible in the reviewed file. | Verify actual response headers at runtime; not confirmed from source alone. |

## Recommended remediation
1. Use parameterized SQL queries for every value originating from a request.
2. Render user-controlled values through an auto-escaping template engine. Avoid building HTML by string concatenation.
3. Validate input length and expected format, while treating validation as an additional control rather than a replacement for parameterization or output encoding.
4. Load a strong, unique secret from an environment variable or secret manager.
5. Disable debug mode outside isolated development.
6. Configure and verify appropriate headers, including Content-Security-Policy, X-Content-Type-Options, Referrer-Policy and frame protections. Use HSTS only when HTTPS is correctly configured.
7. Store password hashes rather than plaintext passwords; use a dedicated password-hashing function such as Werkzeug's password hash utilities.

## Evidence discipline
The source code itself is the evidence for F-01 through F-06. No claim is made that the supplied test scripts were run. V-01 needs a response-header check in an approved local environment. Add screenshots and actual command output only after personally performing those checks.
