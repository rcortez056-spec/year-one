# Year One

![update](https://github.com/rcortez056-spec/year-one/actions/workflows/update.yml/badge.svg)

My first year with AI, from December 17, 2025, as a page you can tap through month by month.

**[See it live](https://rcortez056-spec.github.io/year-one/)**

Built for the DEV New Year Challenge: Build Your 2026 Archive.

## Where the data comes from

| File | What it holds |
|---|---|
| `data.json` | My public repos and the day each was created. A GitHub Action fetches it |
| `milestones.json` | Moments I wrote down myself |
| `totals.json` | Totals I count myself |

Private repos and forks are left out. A repo's creation date is when it appeared on GitHub, which is not always when the work started.

## Run it

```bash
python3 scripts/fetch_repos.py
python3 -m http.server
```

Then open http://localhost:8000. Python 3.10+, no dependencies.

## License

MIT
