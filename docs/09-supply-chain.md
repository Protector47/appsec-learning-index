# Software supply chain and CI/CD

Dependencies, build systems, and pipelines. The common thread is code or credentials trusted more than they should be.

[Back to the index](../README.md)

## Incident write ups

### tj-actions/changed-files action is compromised

StepSecurity, 2025. <https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised>

- **Summary:** A widely used GitHub Action had its version tags repointed to a malicious commit that printed CI secrets into build logs. Detected through anomalous outbound network calls from runners.
- **Root cause:** Workflows referencing actions by mutable tags, and an upstream token compromise that let the attacker move those tags.
- **Defensive takeaway:** Pin third party actions to full commit SHAs, restrict runner egress, and review public build logs for leaked secrets.

### Backdoor in upstream xz/liblzma leading to SSH server compromise

oss-security mailing list (Andres Freund), 2024. <https://www.openwall.com/lists/oss-security/2024/03/29/4>

- **Summary:** The disclosure of CVE-2024-3094. A long running maintainer takeover put a backdoor into xz release tarballs that targeted sshd on some Linux distributions. Found because of a small performance regression.
- **Root cause:** A trusted maintainer account controlled by the attacker, and release tarballs that contained code not present in the git repository.
- **Defensive takeaway:** Build from source control instead of release tarballs where possible, fund and support critical maintainers, and investigate odd behavior in dependencies.

### Bash Uploader security update

Codecov, 2021. <https://about.codecov.io/security-update/>

- **Summary:** An attacker modified the Codecov Bash Uploader script using a credential taken from the Docker image build process. Customers running it in CI sent their environment variables to the attacker.
- **Root cause:** A credential exposed in an image build, and CI jobs that piped a remote script into bash with secrets in the environment.
- **Defensive takeaway:** Verify checksums or signatures for downloaded tools, keep secrets out of jobs that do not need them, and rotate CI secrets after any tool compromise.

### Evasive attacker leverages SolarWinds supply chain compromises with SUNBURST backdoor

Google Cloud Threat Intelligence (Mandiant), 2020. <https://cloud.google.com/blog/topics/threat-intelligence/evasive-attacker-leverages-solarwinds-supply-chain-compromises-with-sunburst-backdoor>

- **Summary:** The original public analysis of the trojanized SolarWinds Orion updates. Signed updates carried a backdoor to thousands of customers.
- **Root cause:** Compromise of the vendor's build environment, so malicious code was signed and shipped as a normal release.
- **Defensive takeaway:** Harden and isolate build systems, aim for reproducible and verifiable builds, and limit what monitoring tools can reach on your network.

### Details about the event-stream incident

npm Blog, 2018. <https://blog.npmjs.org/post/180565383195/details-about-the-event-stream-incident>

- **Summary:** A popular package was handed to a new maintainer who added a dependency with code targeting a specific cryptocurrency wallet application.
- **Root cause:** Maintainer handover with no vetting, and consumers taking new versions automatically.
- **Defensive takeaway:** Pin and review dependency updates, watch for maintainer changes on critical packages, and use lockfiles in production builds.

## Research write ups

### Dependency confusion

Alex Birsan, 2021. <https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610>

- **Summary:** Authorized research showing that build systems at many large companies would install a public package instead of an internal one with the same name if the public version number was higher.
- **Root cause:** Package managers configured to search public and private registries together without scoping internal names.
- **Defensive takeaway:** Use scoped or namespaced internal packages, point builds at a single proxy registry, reserve internal names publicly, and pin with lockfiles.

## Advisories and official reports

### Supply chain compromise of tj-actions/changed-files and reviewdog/action-setup

CISA, 2025. <https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction>

- **Summary:** CISA alert covering CVE-2025-30066 and the related reviewdog compromise, with recommended actions for affected organizations.
- **Root cause:** Same as above. Mutable references to compromised third party actions.
- **Defensive takeaway:** Identify affected workflows, rotate any secrets they could read, and move to SHA pinned actions.

### Apache Logging Services security

Apache Software Foundation, 2024. <https://logging.apache.org/security.html>

- **Summary:** The project's own list of vulnerabilities and fixed versions across Log4j and related libraries.
- **Root cause:** Not applicable. Vendor advisory list.
- **Defensive takeaway:** Use the vendor source for fixed versions rather than secondary reports.

### Apache Log4j vulnerability guidance

CISA, 2021. <https://www.cisa.gov/news-events/news/apache-log4j-vulnerability-guidance>

- **Summary:** CISA's central page for Log4Shell (CVE-2021-44228), with mitigation guidance and links to the joint advisory.
- **Root cause:** A logging library that performed JNDI lookups on logged strings, buried deep in dependency trees where many teams did not know they had it.
- **Defensive takeaway:** Keep an SBOM so you can answer "where do we use this" in hours, and patch transitive dependencies, not only direct ones.

## Guides and cheat sheets

### OpenSSF Scorecard

OpenSSF, 2024. <https://github.com/ossf/scorecard>

- **Summary:** Automated checks for open source project security practices such as branch protection, pinned dependencies, and token permissions.
- **Root cause:** Choosing dependencies without looking at how they are maintained.
- **Defensive takeaway:** Run Scorecard on your own repos and use it as one input when adopting new dependencies.

### Keeping your GitHub Actions and workflows secure, preventing pwn requests

GitHub Security Lab, 2021. <https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/>

- **Summary:** Explains why pull_request_target and workflow_run workflows that check out untrusted pull request code are dangerous, and how to split privileged and unprivileged work.
- **Root cause:** Running untrusted code from forks in a context that has secrets and a write token.
- **Defensive takeaway:** Never build or run fork code in pull_request_target. Use pull_request for untrusted code and pass results to a separate privileged workflow as data.

## Standards and specifications

### SLSA, Supply chain Levels for Software Artifacts

OpenSSF, 2024. <https://slsa.dev/>

- **Summary:** A framework of levels for build provenance and build platform hardening.
- **Root cause:** No way to prove which source and build produced an artifact.
- **Defensive takeaway:** Generate signed provenance for releases and verify it before deploy.

### OWASP Top 10 A08:2021 Software and Data Integrity Failures

OWASP, 2021. <https://top10.owasp.org/A08_2021-Software_and_Data_Integrity_Failures/>

- **Summary:** Covers unsigned updates, insecure CI/CD pipelines, and untrusted deserialization.
- **Root cause:** Code and data accepted without integrity verification.
- **Defensive takeaway:** Sign and verify artifacts and updates and lock down pipeline permissions.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
