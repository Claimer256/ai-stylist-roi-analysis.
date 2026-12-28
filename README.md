# AI Stylist: A/B Test Analysis on Simulated E-Commerce Data

A demo of how to measure the effect of an AI styling assistant in an online fashion store, using Python and SQL.

> **All data here is synthetic.** The effect of the AI stylist is set by hand in `scripts/generate_data.py`. The results show that the analysis pipeline recovers it. They say nothing about how a real AI stylist would perform.

## Question

If a retailer adds an AI stylist, how would we measure its effect on conversion, order value and gross margin?

## Simulation setup

| Parameter | Without AI | With AI |
|---|---|---|
| Share of sessions | 60% | 40% |
| Purchase probability | 12% | 35% |
| Mean order value, RUB | 4,100 | 5,500 |

5,000 users, 12,000 sessions, random seed 42. Margin is drawn uniformly from 30–55% in both groups.

## Results on the simulated data

| Metric | Without AI | With AI |
|---|---|---|
| Sessions | 7,138 | 4,862 |
| Orders | 837 | 1,672 |
| Conversion rate | 11.73% | 34.39% |
| Average order value, RUB | 4,110 | 5,453 |
| Gross margin per session, RUB | 204 | 798 |

The difference in conversion is 22.7 percentage points (approximate 95% CI: 21.1 to 24.2). The interval treats sessions as independent.

## Limitations

- Synthetic data with a built-in effect.
- The group is assigned per session, so one user can appear in both groups. A real test should randomize by user.
- ROI is not calculated: the simulation has no development or inference costs.

## Next steps

- Randomize by user and add a power analysis.
- Add AI costs and calculate ROI under explicit assumptions.

## How to run

```bash
pip install pandas numpy

# optional: regenerate the data (the script writes to the current folder)
cd data && python ../scripts/generate_data.py && cd ..

# run the SQL analysis from the project root
python scripts/analytical_queries.py
```

## Stack

Python (pandas, NumPy), SQL (SQLite), Git.
