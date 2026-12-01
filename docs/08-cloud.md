# Cloud and tenant isolation

Storage exposure, credential scope, and multi-tenant isolation in managed services.

[Back to the index](../README.md)

## Incident write ups

### UNC5537 targets Snowflake customer instances for data theft and extortion

Google Cloud Threat Intelligence (Mandiant), 2024. <https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion>

- **Summary:** A threat group logged into customer Snowflake accounts with credentials stolen by infostealer malware, some of them years old, and stole data from many organizations. The platform itself was not breached.
- **Root cause:** Accounts without MFA, credentials that were never rotated, and no network allow lists on the data platform.
- **Defensive takeaway:** Enforce MFA on every SaaS data platform, restrict logins to known networks, and rotate service credentials on a schedule.

### 38TB of data accidentally exposed by Microsoft AI researchers

Wiz Research, 2023. <https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers>

- **Summary:** A public GitHub repo for AI models shared a storage link with a SAS token that granted full control of an entire storage account, with a very long expiry. It exposed backups and internal messages.
- **Root cause:** Account level SAS tokens with broad permissions and no practical way to track or revoke them.
- **Defensive takeaway:** Prefer user delegation SAS with short expiry, scope tokens to a single container and read only, and scan repos for shared storage links.

## Research write ups

### ChaosDB, how we hacked thousands of Azure customers' databases

Wiz Research, 2021. <https://www.wiz.io/blog/chaosdb-how-we-hacked-thousands-of-azure-customers-databases>

- **Summary:** A notebook feature added to Azure Cosmos DB could be used to obtain credentials that exposed other customers' database keys. Microsoft disabled the feature and asked customers to rotate keys.
- **Root cause:** A new feature that weakened isolation between tenants in a managed service.
- **Defensive takeaway:** As a customer, rotate keys when a provider asks, prefer identity based access over shared keys, and switch off managed features you do not use.

## Guides and cheat sheets

### Blocking public access to your Amazon S3 storage

AWS Documentation, 2024. <https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html>

- **Summary:** How the account and bucket level Block Public Access settings override bucket policies and ACLs.
- **Root cause:** Buckets made public by a single policy or ACL change.
- **Defensive takeaway:** Turn on Block Public Access at the account level and handle the few real public buckets through a reviewed exception, ideally behind a CDN.

### Secrets Management Cheat Sheet

OWASP Cheat Sheet Series, 2024. <https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html>

- **Summary:** Lifecycle guidance for secrets, covering storage, rotation, access, detection in code and CI, and incident handling.
- **Root cause:** Long lived static credentials copied into code, images, and pipelines.
- **Defensive takeaway:** Centralize secrets, prefer short lived workload identity, and detect leaks in commits and build logs.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
