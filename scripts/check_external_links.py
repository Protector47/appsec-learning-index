#!/usr/bin/env python3
"""Check that every catalog URL still resolves.

Exits non-zero if any URL returns 404 or 410, or fails to connect. Some sites
block automated clients with 401, 403, 406, or 429; those are reported as
warnings so a human can check them in a browser.
"""
import sys
import urllib.error
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (X11; Linux x86_64) appsec-learning-index link check"
SOFT = {401, 403, 406, 429}


def status(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.geturl()
    except urllib.error.HTTPError as e:
        return e.code, url
    except Exception as e:  # noqa: BLE001
        return f"error: {e.__class__.__name__}", url


def main():
    entries = yaml.safe_load((ROOT / "catalog" / "entries.yml").read_text(encoding="utf-8"))
    broken, warned = [], []
    for e in entries:
        code, final = status(e["url"])
        if code == 200:
            note = f" (redirects to {final})" if final.rstrip("/") != e["url"].rstrip("/") else ""
            print(f"ok    {e['id']}{note}")
        elif code in SOFT:
            warned.append((e["id"], code))
            print(f"warn  {e['id']} {code}")
        else:
            broken.append((e["id"], code))
            print(f"FAIL  {e['id']} {code} {e['url']}")
    print(f"\n{len(entries)} checked, {len(broken)} broken, {len(warned)} blocked by the site")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
