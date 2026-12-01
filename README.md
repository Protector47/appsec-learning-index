<p align="center">
  <img src="assets/banner.svg" alt="AppSec Learning Index" width="100%">
</p>

# AppSec Learning Index

[![CI](https://github.com/Protector47/appsec-learning-index/actions/workflows/ci.yml/badge.svg)](https://github.com/Protector47/appsec-learning-index/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A curated reading list for application security engineers and developers, grouped by vulnerability class. Each entry is a public incident write up, research post, talk, advisory, or guide, with three short notes: what happened or what it covers, the root cause, and what a defender should change.

## Why this exists

Bug bounty write ups and breach reports are some of the best training material we have, but they are scattered across blogs, mailing lists, and slide decks, and most of them are written from the attacker's side. When I onboard developers or prepare a design review, I want the opposite view: the root cause in one sentence and the control that would have stopped it.

This index keeps that view. It does not reproduce payloads or attack steps. If you want the technical detail, follow the link to the original author.

## Index

<!-- index:start -->
| Class | Entries | Case studies | Page |
| --- | --- | --- | --- |
| Access control and IDOR | 7 | 3 | [docs/01-access-control.md](docs/01-access-control.md) |
| Authentication and session management | 13 | 5 | [docs/02-auth-session.md](docs/02-auth-session.md) |
| Server side request forgery | 8 | 3 | [docs/03-ssrf.md](docs/03-ssrf.md) |
| Business logic and race conditions | 7 | 2 | [docs/04-business-logic.md](docs/04-business-logic.md) |
| OAuth, OIDC, and SAML | 13 | 7 | [docs/05-oauth-sso.md](docs/05-oauth-sso.md) |
| API security | 11 | 3 | [docs/06-api.md](docs/06-api.md) |
| Mobile (Android and iOS) | 14 | 1 | [docs/07-mobile.md](docs/07-mobile.md) |
| Cloud and tenant isolation | 5 | 3 | [docs/08-cloud.md](docs/08-cloud.md) |
| Software supply chain and CI/CD | 13 | 9 | [docs/09-supply-chain.md](docs/09-supply-chain.md) |
| Injection and client side issues | 7 | 2 | [docs/10-injection.md](docs/10-injection.md) |
| HTTP parsing and caching | 3 | 3 | [docs/11-http-cache.md](docs/11-http-cache.md) |
| Standards and foundations | 4 | 0 | [docs/12-foundations.md](docs/12-foundations.md) |
| **Total** | **105** | **41** | |
<!-- index:end -->

"Case studies" counts incident write ups, research posts, talks, and official advisories about real issues. The rest are guides and standards that explain the fix.

## How to use it

- **Onboarding.** Give a new developer the access control, auth, and injection pages and ask them to map each takeaway to a part of your own codebase.
- **Design reviews.** Before reviewing a feature that touches OAuth, file fetching, or money movement, read the matching page and turn the takeaways into review questions.
- **Threat modeling.** Use the incidents as concrete examples when a team says "nobody would do that".
- **Lunch and learn.** Pick one incident per week. Ten minutes on what happened, twenty on whether it could happen to you.

## How it is built

The source of truth is [catalog/entries.yml](catalog/entries.yml), with class definitions in [catalog/classes.yml](catalog/classes.yml). The pages in [docs/](docs/) and the table above are generated:

```bash
pip install pyyaml
python3 scripts/build_index.py          # validate the catalog and regenerate docs
python3 scripts/build_index.py --check  # what CI runs
python3 scripts/check_external_links.py # check every URL still resolves
```

The build script validates every entry: required fields, known class and kind, unique IDs and URLs, HTTPS only, and no em or en dashes. CI fails if the generated pages are stale.

Every URL was checked by hand when it was added. A scheduled workflow re-checks them weekly and fails on 404s so dead links get replaced.

## Scope

In scope: public write ups, talks, advisories, and vendor or OWASP guidance that explain a vulnerability class and how to prevent it.

Out of scope: exploit code, payload lists, attack tooling, and step by step instructions. Entries summarize the lesson, not the technique.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The short version: add an entry to the catalog, run the build script, open a pull request.

## Related

- [appsec-hardening-checklist](https://github.com/Protector47/appsec-hardening-checklist) for review checklists
- [secure-design-review-playbook](https://github.com/Protector47/secure-design-review-playbook) for running design reviews
- [secure-sdlc-playbook](https://github.com/Protector47/secure-sdlc-playbook) for SDLC gates
- [appsec-detection-reference](https://github.com/Protector47/appsec-detection-reference) for detections
- [identity-hardening-guide](https://github.com/Protector47/identity-hardening-guide) for Entra ID and Okta

## License

MIT. See [LICENSE](LICENSE). Linked material belongs to its authors.

---

Maintained by [Protector47](https://github.com/Protector47) · <https://www.protector47.com/>
