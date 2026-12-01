# Authentication and session management

Credential handling, MFA, session tokens, and JWT validation. Several of the incidents here started with a valid session or a stolen password, not a code bug.

[Back to the index](../README.md)

## Incident write ups

### Okta October 2023 security incident investigation closure

Okta, 2024. <https://sec.okta.com/articles/harfiles/>

- **Summary:** Closing post on the incident in which an attacker accessed Okta's support case system and downloaded files customers had uploaded, including browser HAR files that contained live session tokens. Lists the session and admin hardening features Okta shipped afterwards.
- **Root cause:** Session tokens shared in troubleshooting files, stored in a support system, and still valid when stolen.
- **Defensive takeaway:** Sanitize HAR files before sharing, treat support uploads as sensitive data, bind admin sessions to network or device, and require step up MFA for high impact admin actions.

### CircleCI incident report for January 4, 2023

CircleCI, 2023. <https://circleci.com/blog/jan-4-2023-incident-report/>

- **Summary:** Malware on an engineer's laptop stole a valid SSO session cookie that was already backed by 2FA. The attacker used it to reach production systems and take customer environment variables, tokens, and keys.
- **Root cause:** Long lived session cookies that could be replayed from another device, and production access that did not require fresh authentication.
- **Defensive takeaway:** Shorten session lifetime for production access, bind sessions to managed devices where you can, and plan for customer secret rotation as part of incident response.

### The mechanics of a sophisticated phishing scam and how we stopped it

Cloudflare, 2022. <https://blog.cloudflare.com/2022-07-sms-phishing-attacks/>

- **Summary:** Cloudflare employees received the same SMS phishing campaign that hit Twilio. Some entered credentials on the fake page, but the attack failed because every employee used FIDO2 hardware keys.
- **Root cause:** The campaign relied on relaying passwords and one time codes in real time. That works against TOTP and SMS codes but not against origin bound authenticators.
- **Defensive takeaway:** FIDO2 or passkeys stop real time phishing relays. Pair them with fast takedown of lookalike domains and endpoint checks for dropped payloads.

### Uber security update on the September 2022 breach

Uber, 2022. <https://www.uber.com/newsroom/security-update/>

- **Summary:** An attacker bought a contractor's corporate password, then sent repeated MFA push requests until one was accepted. From there they reached other employee accounts and internal tools including Slack and the bug bounty dashboard.
- **Root cause:** Push based MFA with no number matching or rate limits, and internal access that let one compromised account reach several sensitive tools.
- **Defensive takeaway:** Move privileged and workforce access to phishing resistant MFA, limit and alert on repeated push prompts, and require re-authentication for high impact internal tools.

## Research write ups

### Critical vulnerabilities in JSON Web Token libraries

Auth0, 2015. <https://auth0.com/blog/critical-vulnerabilities-in-json-web-token-libraries/>

- **Summary:** Showed that several JWT libraries let the token header decide which algorithm to verify with, including accepting unsigned tokens or confusing an RSA public key with an HMAC secret.
- **Root cause:** Verification code that trusted the alg value inside the token it was supposed to be verifying.
- **Defensive takeaway:** Configure the expected algorithm and key on the server, reject anything else, and use a maintained library with safe defaults.

## Guides and cheat sheets

### Authentication Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html>

- **Summary:** Covers user IDs, password storage and strength, generic error messages, re-authentication, brute force protection, and MFA.
- **Root cause:** Login flows that leak account existence, lack throttling, or skip re-authentication for sensitive changes.
- **Defensive takeaway:** Use generic login errors, throttle by account and source, and re-check credentials before changing email, password, or MFA.

### Authentication vulnerabilities

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/authentication>

- **Summary:** Learning material with labs on password based login, MFA, and other authentication mechanisms, plus a section on securing them.
- **Root cause:** Logic gaps between authentication steps and inconsistent error handling.
- **Defensive takeaway:** Treat every step of a multi step login as a separate check that must pass, and keep responses uniform.

### Forgot Password Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html>

- **Summary:** How to build a reset flow that does not leak account existence, uses single use expiring tokens, and does not trust the Host header for links.
- **Root cause:** Reset tokens that are guessable, reusable, long lived, or sent to a host taken from the request.
- **Defensive takeaway:** Use random single use tokens with short expiry, build reset links from configuration, and notify the user when a reset happens.

### JWT attacks

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/jwt>

- **Summary:** Learning material on how JWT validation goes wrong, with a prevention section covering signature checks, algorithm pinning, and header parameters such as jku and kid.
- **Root cause:** Libraries or custom code that skip signature verification, accept attacker chosen keys, or trust header parameters without restriction.
- **Defensive takeaway:** Verify every token signature with a server pinned algorithm, allowlist key sources, and check exp, aud, and iss.

### Multifactor Authentication Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html>

- **Summary:** Compares factor types, explains when to require MFA, and covers recovery and reset flows, which are often the weak point.
- **Root cause:** MFA that can be reset or skipped through a weaker recovery path.
- **Defensive takeaway:** Protect MFA enrollment and reset as strongly as login itself and prefer phishing resistant factors.

### Session Management Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html>

- **Summary:** Session ID properties, cookie attributes, lifetime and idle timeouts, renewal after login, and server side invalidation.
- **Root cause:** Sessions that never expire, are not rotated on login, or survive logout.
- **Defensive takeaway:** Rotate the session on privilege change, set Secure, HttpOnly, and SameSite, enforce idle and absolute timeouts, and invalidate on the server.

## Standards and specifications

### NIST SP 800-63B Authentication and Authenticator Management

NIST, 2025. <https://pages.nist.gov/800-63-4/sp800-63b.html>

- **Summary:** The US federal baseline for authenticators, assurance levels, password rules, phishing resistance, and session management. Widely used outside government as a reference for password and MFA policy.
- **Root cause:** Password and MFA policies built on habit (forced rotation, composition rules) rather than evidence.
- **Defensive takeaway:** Allow long passwords, check them against breached lists, drop periodic rotation, and offer phishing resistant options for higher assurance.

### OWASP Top 10 A07:2021 Identification and Authentication Failures

OWASP, 2021. <https://top10.owasp.org/A07_2021-Identification_and_Authentication_Failures/>

- **Summary:** The authentication category of the 2021 list, covering credential stuffing, weak recovery, missing MFA, and session handling.
- **Root cause:** Weak or missing controls around credentials and sessions.
- **Defensive takeaway:** MFA, breached password checks, throttling, and proper session lifecycle.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
