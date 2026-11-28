# Web Application Security Assessment Report

**Major Project — Cyber Security Internship**  
**Intern:** Shantanu Rajawat  
**Intern ID:** TT-INT-2026-10/2639  
**Organization:** Ternovate Technology  
**Internship dates stated in offer letter:** 15 October 2026 – 15 December 2026  
**Report preparation date:** 28 November 2026  
**Assessment type:** Static source-code review of a local training application

## 1. Executive summary
This report reviews the supplied Flask training application's source code for common web application security weaknesses. The review identified six code-level concerns involving SQL query construction, output handling, secret management and debug configuration. These are source-review observations, not the results of a completed live penetration test. Runtime behavior, response headers and exploitability have not been independently validated for this report.

## 2. Scope and authorization
The reviewed target is the deliberately vulnerable Flask application supplied in the internship ZIP. The intended context is a local learning lab. This report does not authorize testing of third-party websites, networks, accounts or devices. The application must not be exposed to the public internet.

**Reviewed file:** `vulnerable_app/vulnerable_app.py`  
**Review method:** Manual source-code inspection  
**Tools:** Source review; no active security test execution claimed  
**Out of scope:** External systems, production services, credential testing, internet scanning

## 3. Findings

### F-01 — SQL injection risk in login query
**Severity:** High (potential; confirm in an approved lab)  
**Evidence:** The login handler constructs a SQL statement by inserting request-supplied username and password directly into the query string.  
**Impact:** Crafted input may alter query logic and undermine authentication.  
**Recommendation:** Use parameterized queries and store password hashes. Never concatenate request values into SQL.

### F-02 — SQL injection risk in comment insertion
**Severity:** High (potential; confirm in an approved lab)  
**Evidence:** The comment handler inserts request-supplied text into an SQL statement using string interpolation.  
**Impact:** Specially crafted comment input may alter the database statement.  
**Recommendation:** Use a parameterized INSERT statement and validate reasonable input length.

### F-03 — Reflected HTML/script injection risk
**Severity:** Medium (potential; confirm in an approved lab)  
**Evidence:** The search handler places the query-string value directly into an HTML response.  
**Impact:** Untrusted content may be interpreted as markup or script by a browser.  
**Recommendation:** Render through an auto-escaping template and avoid HTML string concatenation.

### F-04 — Stored HTML/script injection risk
**Severity:** Medium (potential; confirm in an approved lab)  
**Evidence:** Stored comment values are concatenated into the HTML response without visible output encoding.  
**Impact:** Untrusted stored content may be interpreted by browsers of users viewing the page.  
**Recommendation:** Use auto-escaping templates and parameterized database operations.

### F-05 — Hardcoded application secret
**Severity:** High (configuration weakness; context-dependent)  
**Evidence:** A literal Flask secret key is assigned in the source file.  
**Impact:** Anyone with access to the source can learn the key; reuse or exposure can undermine session integrity.  
**Recommendation:** Load a unique high-entropy secret from an environment variable or secret manager. Rotate exposed secrets.

### F-06 — Debug mode enabled
**Severity:** High if exposed beyond isolated development  
**Evidence:** The app's development server is started with debug mode enabled.  
**Impact:** Debug features can expose sensitive diagnostic information and are not appropriate for production.  
**Recommendation:** Disable debug mode outside local development and use a production WSGI server.

## 4. Items requiring runtime verification
- Verify actual HTTP response headers before reporting missing headers.
- Confirm application behavior only in the authorized local training environment.
- Record the exact date, environment, steps, observed result and screenshot for each check.
- Port exposure and hidden-path findings are not established by this static review and are not counted as confirmed findings.

## 5. Remediation priorities
1. Replace all SQL string interpolation with parameterized statements.
2. Use auto-escaping templates for every user-controlled value.
3. Remove hardcoded secrets and rotate any secret that may have been shared.
4. Disable debug mode outside isolated development.
5. Add and verify security headers; configure HTTPS before enabling HSTS.
6. Hash passwords using a purpose-built password hashing function.

## 6. Conclusion
The source review found several important insecure coding patterns in the supplied training application. The defensive reference examples in this project demonstrate safer alternatives. A complete penetration-test conclusion should be issued only after authorized runtime validation and evidence collection. This report intentionally does not claim that active tests were performed.

## Appendix A — Evidence checklist
- [ ] Screenshot of the local application running in the approved lab
- [ ] Screenshot or source excerpt showing the reviewed code locations
- [ ] Actual response-header output, if checked
- [ ] Date and environment for each runtime check
- [ ] Mentor/organization approval for any additional testing
