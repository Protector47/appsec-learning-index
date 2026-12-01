# OAuth, OIDC, and SAML

Federated login and token issuance. Most real failures come from redirect URI handling, weak claim validation, and signing key management.

[Back to the index](../README.md)

## Incident write ups

### Results of major technical investigations for Storm-0558 key acquisition

Microsoft Security Response Center, 2023. <https://www.microsoft.com/en-us/msrc/blog/2023/09/results-of-major-technical-investigations-for-storm-0558-key-acquisition>

- **Summary:** A threat actor used an acquired consumer account signing key to forge tokens that were accepted for enterprise Exchange Online mailboxes. Microsoft's write up, with a 2024 addendum, covers how the key may have left the signing environment and why enterprise systems accepted it.
- **Root cause:** A signing key meant for consumer accounts was trusted for enterprise tokens because validation did not check key scope strictly enough. Key material handling outside the signing environment was also a factor.
- **Defensive takeaway:** Validate issuer, audience, and which keys are allowed for which tenants. Keep signing keys in HSMs, rotate them on a schedule, and make security logs available to customers by default.

## Research write ups

### Sign in as anyone, bypassing SAML SSO authentication with parser differentials

GitHub Security Lab, 2025. <https://github.blog/security/sign-in-as-anyone-bypassing-saml-sso-authentication-with-parser-differentials/>

- **Summary:** ruby-saml used two XML parsers in different parts of signature validation. Because they disagreed on some documents, the signed content and the content the library acted on could differ.
- **Root cause:** Different parsers for verification and for extracting assertions.
- **Defensive takeaway:** Use one parser end to end, act only on the exact node that was verified, and keep SAML libraries patched quickly since they sit on the login path.

### BingBang, AAD misconfiguration led to Bing.com results manipulation

Wiz Research, 2023. <https://www.wiz.io/blog/azure-active-directory-bing-misconfiguration>

- **Summary:** Several Microsoft internal applications were registered as multi-tenant in Azure AD, so a user from any tenant could sign in. One of them was a Bing content admin panel.
- **Root cause:** Multi-tenant app registrations where the application did not check which tenant the signed in user came from.
- **Defensive takeaway:** Use single tenant registrations for internal apps. If multi-tenant is needed, validate the tid and iss claims against an allowlist.

### nOAuth, how Microsoft OAuth misconfiguration can lead to full account takeover

Descope, 2023. <https://www.descope.com/blog/post/noauth>

- **Summary:** Apps that used the email claim from Azure AD to match existing accounts could be taken over, because that email value was editable and not verified in some tenant configurations.
- **Root cause:** Using a mutable, unverified claim as the account identifier when merging federated and local accounts.
- **Defensive takeaway:** Link accounts on the immutable subject identifier and issuer, never on email alone, and require a verified email before any merge.

### Traveling with OAuth, account takeover on Booking.com

Salt Security, 2023. <https://salt.security/blog/traveling-with-oauth-account-takeover-on-booking-com>

- **Summary:** Research on the social login flow of a large travel site where loose redirect URI handling allowed an authorization code to be sent to a path the attacker could influence. Fixed after disclosure.
- **Root cause:** Redirect URI matching that allowed more than the exact registered value.
- **Defensive takeaway:** Register and require exact redirect URIs, use PKCE for every client, and audit every page on the redirect domain that could leak a code.

### Account hijacking using dirty dancing in sign-in OAuth flows

Detectify Labs (Frans Rosen), 2022. <https://labs.detectify.com/writeups/account-hijacking-using-dirty-dancing-in-sign-in-oauth-flows/>

- **Summary:** Showed how deliberately breaking an OAuth flow can leave codes or tokens in a URL on a page that leaks them through third party scripts, analytics, or loose postMessage listeners.
- **Root cause:** Pages on the login domain that expose the current URL to other origins, combined with flows that do not tie the response to the original request.
- **Defensive takeaway:** Validate state and use PKCE, keep third party scripts off pages that receive OAuth responses, and always check event.origin in message handlers.

## Advisories and official reports

### Review of the Summer 2023 Microsoft Exchange Online Intrusion

Cyber Safety Review Board, 2024. <https://www.cisa.gov/resources-tools/resources/CSRB-Review-Summer-2023-MEO-Intrusion>

- **Summary:** Independent review of the Storm-0558 intrusion. Concludes it was preventable and points to a set of security culture and key management failures, with recommendations for all cloud providers.
- **Root cause:** Weak key management practices and a corporate culture that put security behind feature delivery, according to the board.
- **Defensive takeaway:** Automate key rotation, track the scope of each signing key, and treat identity infrastructure as the most sensitive system you run.

## Guides and cheat sheets

### OAuth 2.0 authentication vulnerabilities

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/oauth>

- **Summary:** Learning material on OAuth flows and how client and provider mistakes lead to account takeover, with prevention advice for both sides.
- **Root cause:** Missing state checks, loose redirect URIs, and trusting unverified data from the provider.
- **Defensive takeaway:** Same controls as RFC 9700, explained with examples.

### OAuth 2.0 Protocol Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html>

- **Summary:** Condensed guidance for clients and authorization servers based on the OAuth security best current practice.
- **Root cause:** Misconfigured clients and servers.
- **Defensive takeaway:** Quick review aid for OAuth integrations.

### SAML Security Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html>

- **Summary:** Validation steps for SAML messages, including signature wrapping defenses, schema validation, and replay protection.
- **Root cause:** Signature checks that do not cover the element the application reads.
- **Defensive takeaway:** Validate schema and signature, use absolute XPath to the signed element, and enforce recipient, audience, and time window checks.

### Secure applications and APIs by validating claims

Microsoft Learn, 2024. <https://learn.microsoft.com/en-us/entra/identity-platform/claims-validation>

- **Summary:** Microsoft's guidance on which token claims an app or API must validate, and which claims must not be used for authorization decisions.
- **Root cause:** Apps that validate the signature but not audience, tenant, or subject.
- **Defensive takeaway:** Validate aud, iss, and tid, and key user records on immutable identifiers such as oid and tid together.

## Standards and specifications

### RFC 9700 Best Current Practice for OAuth 2.0 Security

IETF, 2025. <https://datatracker.ietf.org/doc/html/rfc9700>

- **Summary:** The current security baseline for OAuth 2.0. Drops the implicit grant, requires exact redirect URI matching, and recommends PKCE for all clients.
- **Root cause:** Older OAuth deployments built on assumptions the original spec left open.
- **Defensive takeaway:** Use this as the checklist for any OAuth client or authorization server review.

### RFC 7636 Proof Key for Code Exchange

IETF, 2015. <https://datatracker.ietf.org/doc/html/rfc7636>

- **Summary:** Defines PKCE, which binds an authorization code to the client that started the flow so an intercepted code is useless.
- **Root cause:** Authorization codes that can be redeemed by whoever obtains them.
- **Defensive takeaway:** Use PKCE with S256 for every client type, not only mobile apps.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
