# Web Application Security Assessment — Major Project

**Intern:** Shantanu Rajawat  
**Intern ID:** TT-INT-2026-10/2639  
**Organization:** Ternovate Technology  
**Project category:** Cyber Security — Major Task

## Project overview
This project reviews the supplied, intentionally vulnerable Flask training application through a defensive source-code assessment. It identifies insecure coding patterns, explains their potential impact, and provides safer implementation examples.

## Important status and scope
- This deliverable is a **static source-code review** of the supplied `vulnerable_app.py`.
- The application and supplied active test scripts have **not** been executed as part of this prepared package.
- No live penetration test, exploit validation, port scan, or directory enumeration is claimed.
- Findings are marked as code-observed or requiring runtime verification.
- The intentionally vulnerable training application is not included in this upload package. Keep the original archive private and do not deploy its vulnerable app publicly.

## Contents
- `docs/Assessment_Report.pdf` — formatted report.
- `docs/Assessment_Report.md` — editable report source.
- `docs/Code_Review_Notes.md` — observations and evidence locations.
- `src/secure_patterns.py` — defensive Flask/SQLite examples.
- `requirements.txt` — dependencies for the secure examples.

## How to use
1. Read the PDF report.
2. Review the code-review notes.
3. Study the defensive examples in `src/secure_patterns.py`.
4. If your internship mentor requires runtime evidence, ask for an approved lab environment and perform only authorized checks there.
5. Add your own screenshots and dated results after you personally run the approved lab. Do not label placeholders as test evidence.

## Learning outcomes
- Recognize SQL injection risks caused by query string concatenation.
- Understand context-aware output encoding and safe HTML rendering.
- Apply parameterized SQL queries.
- Avoid hardcoded application secrets and production debug mode.
- Add baseline HTTP security headers.
