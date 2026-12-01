# HTTP parsing and caching

Request smuggling, cache poisoning, and cache deception. These sit between the application and its proxies, so ownership is often unclear.

[Back to the index](../README.md)

## Research write ups

### HTTP Desync Attacks, request smuggling reborn

PortSwigger Research, 2019. <https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn>

- **Summary:** Brought request smuggling back into focus by showing that front end and back end servers often disagree on where one request ends, across many major sites. Includes a section on defense.
- **Root cause:** Inconsistent handling of Content-Length and Transfer-Encoding between chained HTTP servers, and connection reuse to the back end.
- **Defensive takeaway:** Use HTTP/2 end to end where possible, normalize or reject ambiguous requests at the edge, and keep proxies and servers patched.

### Practical web cache poisoning

PortSwigger Research, 2018. <https://portswigger.net/research/practical-web-cache-poisoning>

- **Summary:** Showed how request headers that change a response but are not part of the cache key let one user's request affect cached pages served to everyone.
- **Root cause:** Unkeyed inputs that influence cached responses.
- **Defensive takeaway:** Know your cache key, strip or key on headers the app uses, and avoid reflecting request headers into cacheable responses.

### Web cache deception attack

Omer Gil, 2017. <https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html>

- **Summary:** Introduced web cache deception, where a cache stores a private page because the URL looks like a static file, making it readable by others.
- **Root cause:** Caches that decide based on file extension while the app ignores the extra path, and private pages without no-store headers.
- **Defensive takeaway:** Send Cache-Control no-store on authenticated responses, cache by content type and explicit rules, and have the app reject unexpected path suffixes.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
