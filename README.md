# Remote roles data: pay for remote AI-training and expert roles

An open, daily-updated dataset of remote roles listed on [Job Hunt Daily](https://jobhuntdaily.com), with the field and the pay each listing states. Useful for anyone studying what remote AI-training and expert work pays, how it shifts over time, or which fields are hiring.

- Source: [jobhuntdaily.com/remote-jobs](https://jobhuntdaily.com/remote-jobs) (each role there also shows which countries can apply)
- Updated: 2027-01-02 (142 open roles)
- Snapshots: one file per day in `data/snapshots/` since 2026-12-24 (10 so far)
- License: CC BY 4.0. Please credit "Job Hunt Daily (jobhuntdaily.com)".

## Summary (2027-01-02)

Median of the low and high ends of the stated hourly pay range, per field.

| Field | Open roles | Median low ($/hr) | Median high ($/hr) |
|---|---|---|---|
| software and engineering | 38 | $75 | $82.5 |
| design and media | 27 | $20 | $110 |
| health and medicine | 19 | $110 | $150 |
| finance | 15 | $95 | $100 |
| legal | 11 | $120 | $120 |
| engineering and CAD | 11 | $85 | $112.5 |
| science and research | 5 | $75 | $110 |
| data work | 5 | $37.5 | $37.5 |
| business and operations | 3 | $50 | $80 |
| teaching and tutoring | 2 | $130 | $130 |
| marketing | 2 | $65 | $85 |
| customer support | 2 | $52.5 | $62.5 |
| HR and recruiting | 2 | $97.5 | $97.5 |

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
