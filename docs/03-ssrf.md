# Server side request forgery

Servers that fetch URLs on behalf of users. The impact depends far more on network position and cloud metadata access than on the bug itself.

[Back to the index](../README.md)

## Incident write ups

### What we can learn from the Capital One hack

KrebsOnSecurity, 2019. <https://krebsonsecurity.com/2019/08/what-we-can-learn-from-the-capital-one-hack/>

- **Summary:** A misconfigured web application firewall could be made to send requests to the EC2 instance metadata service. The returned IAM role credentials gave access to S3 data on more than 100 million people.
- **Root cause:** SSRF reaching an unauthenticated metadata endpoint, combined with an instance role that could read far more data than the WAF needed.
- **Defensive takeaway:** Enforce IMDSv2, give each workload the narrowest role possible, restrict egress from edge components, and alert on role credentials used from unexpected places.

## Research write ups

### ProxyLogon

DEVCORE, 2021. <https://proxylogon.com/>

- **Summary:** Disclosure site for CVE-2021-26855, a server side request forgery in the Microsoft Exchange front end that let unauthenticated requests reach the back end with elevated trust. It was chained with a second bug and exploited at very large scale in early 2021.
- **Root cause:** A front end proxy that let request data influence which back end it called and with what identity.
- **Defensive takeaway:** Patch internet facing mail and collaboration servers within days, limit exposure of admin paths, and design proxies so user input never selects a privileged back end target.

## Talks

### A New Era of SSRF, Black Hat USA 2017

Orange Tsai, 2017. <https://blackhat.com/docs/us-17/thursday/us-17-Tsai-A-New-Era-Of-SSRF-Exploiting-URL-Parser-In-Trending-Programming-Languages.pdf>

- **Summary:** Showed that URL parsers in popular languages and libraries disagree about which host a URL points to. Validation code and the HTTP client often use different parsers, so a check can pass for one host while the request goes to another.
- **Root cause:** Validating a URL with one parser and fetching it with another, and relying on blocklists of hosts or IP ranges.
- **Defensive takeaway:** Parse once and pass the parsed result to the client, resolve and check the IP you actually connect to, allowlist destinations, and block internal ranges at the network layer too.

## Guides and cheat sheets

### Configure the instance metadata service options

AWS Documentation, 2024. <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html>

- **Summary:** Reference for enforcing IMDSv2, setting the hop limit, and turning the metadata service off where it is not needed.
- **Root cause:** Instances launched with defaults that still allow IMDSv1.
- **Defensive takeaway:** Set account level defaults to IMDSv2 only and check for drift in config monitoring.

### Server side request forgery

PortSwigger Web Security Academy, 2024. <https://portswigger.net/web-security/ssrf>

- **Summary:** Learning material with labs explaining SSRF impact against the server itself and internal systems, and why blocklist filters fail.
- **Root cause:** Trusting requests that come from the local host or internal network.
- **Defensive takeaway:** Internal services should authenticate callers instead of trusting network location.

### Server Side Request Forgery Prevention Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html>

- **Summary:** Splits SSRF defenses into the case where you know the allowed destinations and the case where users can supply any URL, with application and network layer controls for each.
- **Root cause:** Features such as webhooks, URL previews, and importers that fetch arbitrary user supplied URLs from inside the trusted network.
- **Defensive takeaway:** Allowlist where possible. Otherwise validate scheme and resolved IP, turn off redirects, and run fetchers in an isolated network segment.

### Defense in depth against open firewalls, reverse proxies, and SSRF with EC2 IMDS enhancements

AWS Security Blog, 2019. <https://aws.amazon.com/blogs/security/defense-in-depth-open-firewalls-reverse-proxies-ssrf-vulnerabilities-ec2-instance-metadata-service/>

- **Summary:** The post that introduced IMDSv2. Explains how a session token obtained with a PUT request, a hop limit, and rejecting forwarded requests block most SSRF and open proxy paths to instance credentials.
- **Root cause:** The original metadata service answered any simple GET from the instance, so any request the instance could be tricked into making reached it.
- **Defensive takeaway:** Require IMDSv2 on all instances and launch templates, and keep the hop limit at 1 unless containers truly need more.

## Standards and specifications

### OWASP Top 10 A10:2021 Server Side Request Forgery

OWASP, 2021. <https://top10.owasp.org/A10_2021-Server-Side_Request_Forgery_(SSRF)/>

- **Summary:** Added to the 2021 list from the community survey. Includes network and application layer prevention guidance.
- **Root cause:** Fetching remote resources without validating the destination.
- **Defensive takeaway:** Deny by default egress, sanitize and validate URLs, and do not return raw responses to the client.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
