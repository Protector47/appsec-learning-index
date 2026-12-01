# API security

REST and GraphQL APIs, where the client is untrusted and every field in a request or response is a decision someone has to make on purpose.

[Back to the index](../README.md)

## Incident write ups

### Security update on the View As access token issue

Meta Newsroom, 2018. <https://about.fb.com/news/2018/09/security-update/>

- **Summary:** A combination of bugs in the View As feature and a video upload tool caused access tokens for the viewed user to be generated and exposed. Meta reset tokens for tens of millions of accounts.
- **Root cause:** An impersonation style feature that produced real credentials for another user as a side effect.
- **Defensive takeaway:** Features that show the app as another user should never mint that user's tokens. Make sure you can revoke tokens at scale quickly.

### Public key security vulnerability and mitigation

GitHub Blog, 2012. <https://github.blog/news-insights/the-library/public-key-security-vulnerability-and-mitigation/>

- **Summary:** A researcher used a mass assignment flaw in the public key update form to attach his key to another account, then demonstrated it by committing to the Rails repository. GitHub audited keys and fixed the bug.
- **Root cause:** Framework default that bound every request parameter to model attributes, including the owner field.
- **Defensive takeaway:** Allowlist bindable attributes per action (strong parameters, DTOs) and never accept ownership fields from the client.

## Research write ups

### Tour de Peloton, exposed user data

Pen Test Partners, 2021. <https://www.pentestpartners.com/security-blog/tour-de-peloton-exposed-user-data/>

- **Summary:** Peloton API endpoints returned private profile data, including for users who had set their profile to private, to requests that were not properly authenticated. The post includes the disclosure timeline.
- **Root cause:** Missing authentication on some endpoints and privacy settings enforced only in the client.
- **Defensive takeaway:** Authenticate every API endpoint by default, enforce privacy flags on the server, and respond to vulnerability reports within a defined window.

## Guides and cheat sheets

### GraphQL API vulnerabilities

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/graphql>

- **Summary:** Learning material on GraphQL specific issues, including introspection, batching against rate limits, and CSRF on GraphQL endpoints, with a prevention section.
- **Root cause:** Treating one GraphQL endpoint as one request for rate limiting and access control.
- **Defensive takeaway:** Count operations rather than HTTP requests and require a JSON content type to avoid CSRF.

### GraphQL Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html>

- **Summary:** Query depth and cost limits, batching limits, introspection, field level authorization, and error handling for GraphQL APIs.
- **Root cause:** Authorization at the endpoint instead of the resolver, and no limits on query cost.
- **Defensive takeaway:** Authorize in resolvers or a data layer, limit depth and cost, and disable introspection in production unless the API is public.

### Mass Assignment Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html>

- **Summary:** Explains mass assignment and gives framework specific fixes for Spring, .NET, Rails, Django, Laravel, and others.
- **Root cause:** Automatic binding of request data to internal objects.
- **Defensive takeaway:** Use DTOs or allowlists, and mark sensitive fields read only.

### REST Security Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html>

- **Summary:** HTTPS, access control, JWT handling, API keys, method restrictions, input validation, and security headers for REST services.
- **Root cause:** Inconsistent controls across endpoints.
- **Defensive takeaway:** Baseline checklist for new REST services.

## Standards and specifications

### API1:2023 Broken Object Level Authorization

OWASP API Security Project, 2023. <https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/>

- **Summary:** Why object identifiers in API paths and bodies need an authorization check every time, with prevention guidance.
- **Root cause:** Endpoints that trust the object ID in the request.
- **Defensive takeaway:** Use an authorization mechanism that checks the logged in user against the object for every function that takes an ID, and write tests for it.

### API3:2023 Broken Object Property Level Authorization

OWASP API Security Project, 2023. <https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/>

- **Summary:** Combines excessive data exposure and mass assignment. Covers APIs that return or accept properties the user should not see or change.
- **Root cause:** Serializing whole model objects in and out of the API.
- **Defensive takeaway:** Use explicit response and request schemas per endpoint and role, and validate responses as well as requests.

### API5:2023 Broken Function Level Authorization

OWASP API Security Project, 2023. <https://api-security.owasp.org/editions/2023/en/0xa5-broken-function-level-authorization/>

- **Summary:** Admin or privileged API functions reachable by ordinary users because the only protection was that the UI did not show them.
- **Root cause:** Role checks missing on some endpoints or methods.
- **Defensive takeaway:** Deny by default at the routing layer and review every admin endpoint for an explicit role check.

### OWASP API Security Top 10 2023

OWASP API Security Project, 2023. <https://api-security.owasp.org/editions/2023/en/0x11-t10/>

- **Summary:** The ten most common API risk categories, led by broken object level authorization and broken authentication.
- **Root cause:** APIs designed around what the official client sends, not what any client could send.
- **Defensive takeaway:** Use the list to scope API design reviews and tests.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
