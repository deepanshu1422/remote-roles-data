#!/usr/bin/env python3
"""Fetch the latest remote roles CSV from jobhuntdaily.com, snapshot it, rebuild README stats."""
import csv, collections, datetime, pathlib, re, statistics, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
SRC = "https://jobhuntdaily.com/remote-roles-data.csv"
today = datetime.date.today().isoformat()

req = urllib.request.Request(SRC, headers={"User-Agent": "remote-roles-data-updater"})
data = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
rows = list(csv.DictReader(data.splitlines()))
if len(rows) < 10:
    raise SystemExit(f"too few rows ({len(rows)}), not updating")

(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "data" / "snapshots").mkdir(exist_ok=True)
(ROOT / "data" / "remote-roles.csv").write_text(data)
(ROOT / "data" / "snapshots" / f"{today}.csv").write_text(data)


def nums(p):
    return [int(x.replace(",", "")) for x in re.findall(r"\$([\d,]+)", p or "")]


by = collections.defaultdict(list)
for r in rows:
    by[r["field"]].append(r)

lines = []
for field, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    lo = [nums(r["stated_pay"])[0] for r in rs if nums(r["stated_pay"])]
    hi = [nums(r["stated_pay"])[-1] for r in rs if nums(r["stated_pay"])]
    med = lambda xs: f"${statistics.median(xs):g}" if xs else "n/a"
    lines.append(f"| {field} | {len(rs)} | {med(lo)} | {med(hi)} |")

snaps = sorted(p.stem for p in (ROOT / "data" / "snapshots").glob("*.csv"))

readme = f"""# Remote roles data: pay for remote AI-training and expert roles

An open, daily-updated dataset of remote roles listed on [Job Hunt Daily](https://jobhuntdaily.com), with the field and the pay each listing states. Useful for anyone studying what remote AI-training and expert work pays, how it shifts over time, or which fields are hiring.

- Source: [jobhuntdaily.com/remote-jobs](https://jobhuntdaily.com/remote-jobs) (each role there also shows which countries can apply)
- Updated: {today} ({len(rows)} open roles)
- Snapshots: one file per day in `data/snapshots/` since {snaps[0]} ({len(snaps)} so far)
- License: CC BY 4.0. Please credit "Job Hunt Daily (jobhuntdaily.com)".

## Summary ({today})

Median of the low and high ends of the stated hourly pay range, per field.

| Field | Open roles | Median low ($/hr) | Median high ($/hr) |
|---|---|---|---|
{chr(10).join(lines)}

## Files

| File | What |
|---|---|
| `data/remote-roles.csv` | Latest list |
| `data/snapshots/YYYY-MM-DD.csv` | The list as it was on that day |

## Columns

| Column | Meaning |
|---|---|
| `title` | Role title as listed |
| `field` | Field group (software and engineering, legal, health and medicine, ...) |
| `stated_pay` | Pay as the listing states it, usually an hourly USD range |
| `first_listed` | Date the role was first seen |

## Related tools

- [Can I work from my country?](https://jobhuntdaily.com/can-i-work-from-my-country) checks which roles accept a given country
- [Job offer scam checker](https://jobhuntdaily.com/scam-checker)
- [Take-home pay calculator](https://jobhuntdaily.com/take-home-calculator)
- [Top paying remote jobs this week](https://jobhuntdaily.com/top-paying-remote-jobs)

Pay figures are what each listing states, not verified earnings. Roles close often; check the live page before applying.
"""
(ROOT / "README.md").write_text(readme)
print(f"ok {len(rows)} rows, {len(snaps)} snapshots")
