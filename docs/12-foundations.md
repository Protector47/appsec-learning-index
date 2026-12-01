# Standards and foundations

Verification standards and testing guides that the rest of this index maps to.

[Back to the index](../README.md)

## Guides and cheat sheets

### Secure by Design

CISA, 2024. <https://www.cisa.gov/resources-tools/resources/secure-by-design>

- **Summary:** Guidance for software makers on taking ownership of customer security outcomes, including memory safety, MFA by default, and eliminating whole vulnerability classes.
- **Root cause:** Security pushed onto customers through insecure defaults.
- **Defensive takeaway:** Ship secure defaults and remove classes of bugs at the framework level rather than fixing instances one at a time.

## Standards and specifications

### OWASP Application Security Verification Standard

OWASP, 2025. <https://asvs.owasp.org/>

- **Summary:** A list of verifiable security requirements for web applications at three levels. Good source for acceptance criteria.
- **Root cause:** Not applicable. Standard.
- **Defensive takeaway:** Pick a level per application risk tier and turn the requirements into tickets and tests.

### CWE Top 25 Most Dangerous Software Weaknesses

MITRE, 2024. <https://cwe.mitre.org/top25/>

- **Summary:** Ranking of software weaknesses based on real CVE data. Useful for prioritizing secure coding training and SAST rules.
- **Root cause:** Not applicable. Ranking.
- **Defensive takeaway:** Map your SAST rules and training to the current list.

### OWASP Web Security Testing Guide

OWASP, 2023. <https://owasp.org/projects/web-security-testing-guide>

- **Summary:** The OWASP testing methodology for web applications, organized by test category.
- **Root cause:** Not applicable. Standard.
- **Defensive takeaway:** Use for scoping assessments and for building internal test plans.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
