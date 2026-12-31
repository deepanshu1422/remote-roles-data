# Remote roles data: pay for remote AI-training and expert roles

An open, daily-updated dataset of remote roles listed on [Job Hunt Daily](https://jobhuntdaily.com), with the field and the pay each listing states. Useful for anyone studying what remote AI-training and expert work pays, how it shifts over time, or which fields are hiring.

- Source: [jobhuntdaily.com/remote-jobs](https://jobhuntdaily.com/remote-jobs) (each role there also shows which countries can apply)
- Updated: 2026-12-31 (208 open roles)
- Snapshots: one file per day in `data/snapshots/` since 2026-12-24 (8 so far)
- License: CC BY 4.0. Please credit "Job Hunt Daily (jobhuntdaily.com)".

## Summary (2026-12-31)

Median of the low and high ends of the stated hourly pay range, per field.

| Field | Open roles | Median low ($/hr) | Median high ($/hr) |
|---|---|---|---|
| software and engineering | 50 | $65 | $120 |
| design and media | 31 | $20 | $110 |
| health and medicine | 28 | $70 | $115 |
| engineering and CAD | 25 | $80 | $120 |
| legal | 21 | $90 | $130 |
| finance | 15 | $87.5 | $100 |
| data work | 11 | $20 | $40 |
| science and research | 10 | $60 | $120 |
| business and operations | 7 | $50 | $80 |
| HR and recruiting | 4 | $67.5 | $80 |
| teaching and tutoring | 2 | $130 | $130 |
| marketing | 2 | $65 | $85 |
| customer support | 2 | $52.5 | $62.5 |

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
