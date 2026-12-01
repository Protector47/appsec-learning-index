# Injection and client side issues

SQL injection, XSS, and deserialization. Old classes, still shipping, with well understood fixes.

[Back to the index](../README.md)

## Advisories and official reports

### CL0P ransomware gang exploits CVE-2023-34362 MOVEit vulnerability (AA23-158A)

CISA and FBI, 2023. <https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a>

- **Summary:** A SQL injection in MOVEit Transfer was exploited at scale to steal data from hundreds of organizations through a single file transfer product.
- **Root cause:** SQL injection in an internet facing product that stored sensitive files.
- **Defensive takeaway:** Use parameterized queries everywhere, inventory internet facing file transfer tools, and be ready to patch or take them offline quickly.

### Actions taken by Equifax and federal agencies in response to the 2017 breach

US Government Accountability Office, 2018. <https://www.gao.gov/products/gao-18-559>

- **Summary:** GAO summary of the Equifax breach, which began with an unpatched Apache Struts flaw in an online dispute portal and exposed data on about 145 million people.
- **Root cause:** A known, patched framework vulnerability left unpatched, plus weak detection, segmentation, and data governance according to Equifax's own findings.
- **Defensive takeaway:** Track framework versions per app, patch critical internet facing flaws within days, segment databases, and make sure traffic inspection keeps working.

## Guides and cheat sheets

### Content Security Policy

MDN Web Docs, 2024. <https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP>

- **Summary:** Reference for CSP directives, nonces and hashes, strict CSP, and reporting.
- **Root cause:** Pages that allow any inline script to run.
- **Defensive takeaway:** Use a nonce or hash based strict CSP as defense in depth, not as the only XSS control.

### Cross Site Scripting Prevention Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html>

- **Summary:** Output encoding by context, safe sinks, framework escape hatches, and where CSP and sanitization fit.
- **Root cause:** Untrusted data placed in HTML, attributes, JavaScript, or URLs without context aware encoding.
- **Defensive takeaway:** Rely on framework auto escaping, review every escape hatch, and sanitize HTML with a maintained library.

### Deserialization Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html>

- **Summary:** Language specific guidance for Java, .NET, PHP, and Python on avoiding native deserialization of untrusted data.
- **Root cause:** Native object deserialization on data an attacker can control.
- **Defensive takeaway:** Use data only formats such as JSON with schemas. If native formats are unavoidable, use strict type allowlists.

### Prevent DOM based cross site scripting vulnerabilities with Trusted Types

web.dev, 2024. <https://web.dev/articles/trusted-types>

- **Summary:** How Trusted Types lock down dangerous DOM sinks so only reviewed policies can create HTML or script values.
- **Root cause:** Many scattered uses of innerHTML and similar sinks that are hard to audit.
- **Defensive takeaway:** Roll out Trusted Types in report only mode, fix violations, then enforce.

### SQL Injection Prevention Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html>

- **Summary:** Parameterized queries, safe stored procedures, allowlist validation for identifiers, and least privilege database accounts.
- **Root cause:** Queries built with string concatenation.
- **Defensive takeaway:** Parameterize every query and allowlist anything that cannot be a parameter, such as column names.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
