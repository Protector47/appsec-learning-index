# Access control and IDOR

Object level and function level authorization failures. Still the most common serious finding in web and API reviews, and usually the cheapest to prevent with a central authorization layer.

[Back to the index](../README.md)

## Incident write ups

### First American Financial exposed title insurance records

KrebsOnSecurity, 2019. <https://krebsonsecurity.com/2019/05/first-american-financial-corp-leaked-hundreds-of-millions-of-title-insurance-records/>

- **Summary:** Document links on the company website pointed at records by sequential number. Anyone with one link could read other customers' documents, which included bank account details and identity documents. Reporting put the number of exposed records at around 885 million.
- **Root cause:** No authentication or ownership check on document retrieval. The only thing protecting a record was that nobody had changed the number in the URL.
- **Defensive takeaway:** Authorize every object fetch against the caller, including links sent by email. Random identifiers are defense in depth, not access control. Alert on one client reading many sequential objects.

### USPS Informed Visibility API exposed account data

KrebsOnSecurity, 2018. <https://krebsonsecurity.com/2018/11/usps-site-exposed-data-on-60-million-users/>

- **Summary:** An API behind the USPS website let any logged in user query account details of other users, affecting data on roughly 60 million accounts. A researcher had reported the issue a year earlier.
- **Root cause:** The API trusted identifiers and search parameters supplied by the client and did not check that the caller was allowed to see the matching accounts.
- **Defensive takeaway:** Object level checks belong in the API, not in the web page that calls it. Reject broad or wildcard queries from ordinary users, and have a working path for external vulnerability reports.

## Advisories and official reports

### Preventing Web Application Access Control Abuse (AA23-208A)

CISA, NSA, and ACSC, 2023. <https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-208a>

- **Summary:** Joint government advisory on IDOR, written because these flaws kept showing up in breaches of personal, financial, and health data. Has separate guidance for vendors, developers, and organizations running web apps.
- **Root cause:** Applications that accept an identifier from the client and return the object without checking authentication and authorization for that object.
- **Defensive takeaway:** Use secure by design defaults, check authorization on every request that touches an object, use automated tooling and code review to find missing checks, and include IDOR in penetration test scope.

## Guides and cheat sheets

### Access control vulnerabilities and privilege escalation

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/access-control>

- **Summary:** Free learning material with labs covering vertical, horizontal, and context dependent access control flaws. Useful for training developers to recognize the pattern in their own code.
- **Root cause:** Decisions based on values the client controls, such as role flags, referer headers, or hidden URLs.
- **Defensive takeaway:** Never rely on obscurity or client state. Enforce one access control mechanism across the app and test it with two accounts of different roles.

### Authorization Cheat Sheet

OWASP Cheat Sheet Series, 2023. <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html>

- **Summary:** Covers least privilege, deny by default, checks on every request, RBAC versus ABAC and ReBAC, and how to test authorization logic.
- **Root cause:** Authorization scattered through handlers with no central policy and no tests that try one user's request against another user's data.
- **Defensive takeaway:** Centralize policy decisions, prefer attribute or relationship based models for multi-tenant data, and write automated tests for cross user access.

### Insecure Direct Object Reference Prevention Cheat Sheet

OWASP Cheat Sheet Series, 2023. <https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html>

- **Summary:** Short, practical page on preventing IDOR, including why indirect references and complex identifiers help but do not replace an access check.
- **Root cause:** Lookups by identifier with no scoping to the current user or tenant.
- **Defensive takeaway:** Scope queries to the caller (for example, look objects up through the user's own collection) and add access control checks for every object.

## Standards and specifications

### OWASP Top 10 A01:2021 Broken Access Control

OWASP, 2021. <https://top10.owasp.org/A01_2021-Broken_Access_Control/>

- **Summary:** The top category in the 2021 list, with mapped CWEs, common patterns such as metadata tampering and force browsing, and prevention guidance.
- **Root cause:** Access rules enforced in the client, missing on some routes, or written separately in every handler so they drift.
- **Defensive takeaway:** Deny by default, enforce in trusted server side code, model ownership explicitly, log access control failures, and rate limit APIs.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
