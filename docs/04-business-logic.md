# Business logic and race conditions

Flaws in how a workflow is designed rather than how input is parsed. Scanners rarely find these. Design review and targeted tests do.

[Back to the index](../README.md)

## Research write ups

### Smashing the state machine, the true potential of web race conditions

PortSwigger Research, 2023. <https://portswigger.net/research/smashing-the-state-machine>

- **Summary:** Showed that sending many requests so they complete at nearly the same moment makes race windows reliable to hit, and that multi step flows have hidden intermediate states that can be abused. Includes a defense section.
- **Root cause:** Check then act logic spread across separate queries, and session or database state that is briefly inconsistent during a workflow.
- **Defensive takeaway:** Make state changes atomic with transactions, row locks, or unique constraints. Avoid mixing data from different storage layers in one decision, and do not rely on session state for multi step security checks.

### Hacking Starbucks for unlimited coffee

Sakurity (Egor Homakov), 2015. <https://sakurity.com/blog/2015/05/21/starbucks.html>

- **Summary:** A race condition in gift card balance transfers let the same balance be moved twice by sending requests in parallel. A clear, short example of why money movement needs transactional logic.
- **Root cause:** Balance check and balance update done as separate, non atomic steps.
- **Defensive takeaway:** Move money inside a single database transaction with locking, use idempotency keys, and reconcile balances with alerts on mismatches.

## Guides and cheat sheets

### Business logic vulnerabilities

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/logic-flaws>

- **Summary:** Examples of flawed assumptions about user behavior, input ranges, workflow order, and domain rules, with prevention guidance.
- **Root cause:** Developers assuming users follow the intended path through the UI.
- **Defensive takeaway:** Write down the business rules and enforce each one on the server. Test with skipped steps, repeated steps, negative values, and out of order calls.

### Race conditions

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/race-conditions>

- **Summary:** Learning material on limit overrun and multi endpoint race conditions, with a section on prevention.
- **Root cause:** Limits such as one coupon per user checked and recorded in separate steps.
- **Defensive takeaway:** Enforce limits with database constraints or atomic operations instead of application side checks.

### Transaction Authorization Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html>

- **Summary:** How to require and verify a separate authorization step for sensitive operations such as payments, including what the user must see and what the server must bind.
- **Root cause:** Confirmation steps that can be skipped, or that are not bound to the exact transaction data the user approved.
- **Defensive takeaway:** Bind the authorization to the transaction details, enforce it on the server, and make each authorization single use.

## Standards and specifications

### API6:2023 Unrestricted Access to Sensitive Business Flows

OWASP API Security Project, 2023. <https://api-security.owasp.org/editions/2023/en/0xa6-unrestricted-access-to-sensitive-business-flows/>

- **Summary:** Covers automated abuse of legitimate flows such as buying limited stock, creating accounts, or posting content at scale.
- **Root cause:** Business flows exposed through an API with no consideration of what happens when they are called by a script thousands of times.
- **Defensive takeaway:** Identify the flows that hurt the business when automated, then add device fingerprinting, human checks, or velocity limits to those specific flows.

### WSTG Business Logic Testing

OWASP Web Security Testing Guide, 2023. <https://wstg.owasp.org/stable/4-Web_Application_Security_Testing/10-Business_Logic_Testing/>

- **Summary:** Test cases for data validation, request forgery, integrity checks, timing, usage limits, workflow circumvention, and file upload abuse.
- **Root cause:** Missing server side enforcement of workflow rules.
- **Defensive takeaway:** Use these as a checklist when writing abuse cases for a new feature.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
