# Contributing

Pull requests are welcome. The most useful ones add a well documented incident or research post that is not already covered, or fix an entry that is wrong or out of date.

## Adding an entry

1. Add it to [catalog/entries.yml](catalog/entries.yml) under the right class.
2. Fill in every field:

   | Field | Notes |
   | --- | --- |
   | `id` | Lowercase kebab case, unique |
   | `class` | One of the ids in [catalog/classes.yml](catalog/classes.yml) |
   | `kind` | `incident`, `research`, `talk`, `advisory`, `guide`, or `standard` |
   | `title` | The original title, lightly shortened if needed |
   | `source` | Publisher or author |
   | `year` | Year of publication |
   | `url` | HTTPS link to the original, not a summary or aggregator |
   | `summary` | Two to four sentences on what happened or what the resource covers |
   | `root_cause` | The underlying design or implementation mistake |
   | `takeaway` | What a defender should change. Concrete controls, not slogans |

3. Run `python3 scripts/build_index.py` to regenerate `docs/` and the README table.
4. Open the URL in a browser and confirm it loads.

## What will not be merged

- Exploit code, payloads, or step by step attack instructions in any field
- Links to paywalled content, unofficial mirrors, or leaked data
- Write ups about systems the author was not authorized to test
- Vendor marketing with no technical content

## Style

- Plain, direct sentences. Write it the way you would explain it to a colleague.
- No em dashes or en dashes. Use commas, periods, or parentheses.
- Keep summaries neutral. Name the root cause, not the people.

Run the checks locally before opening a PR:

```bash
npx markdownlint-cli2 "**/*.md"
bash scripts/check-style.sh
python3 scripts/build_index.py --check
```
