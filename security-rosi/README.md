# Security ROSI Calculator

**Article**: Engineering Economics Part 11.2 — "The Economics of Security: How Much Is a Breach Worth Preventing?"

## What it does

Estimates your Expected Annual Loss (EAL) from inadequate security investment, then finds the economic optimum security level using Gordon-Loeb marginal analysis.

## Tabs

| Tab | Purpose |
|-----|---------|
| Start Here | Instructions, Gordon-Loeb note, honest limits |
| ALE Calculator | Build your breach cost and expected annual loss |
| Security Investment ROI | Marginal analysis — where to stop investing |
| Compliance Floor | Regulatory minimums by framework |

## Key result at defaults

At $1.5M breach cost / 20% breach probability:

| Item | Value |
|------|-------|
| Expected Annual Loss (EAL) | $300,000 |
| Gordon-Loeb optimal investment | ~$111,000 |
| Basic hygiene decision | **INVEST** (saves $150K EAL, costs $100K) |
| Mature posture decision | **STOP HERE** (saves $45K EAL, costs $400K) |

## How to use it

1. Open **ALE Calculator** tab
2. Enter your annual breach probability (use Verizon DBIR for your industry)
3. Fill in breach cost components for your situation
4. Check the Gordon-Loeb optimal figure
5. Open **Security Investment ROI** tab
6. Adjust the probability reduction estimates if you have better data
7. Read the INVEST / STOP HERE decisions

## Data sources

- [IBM Cost of a Data Breach Report 2024](https://www.ibm.com/reports/data-breach) — component-level breach cost data
- [Verizon DBIR 2024](https://www.verizon.com/business/resources/reports/dbir/) — breach probability by industry
- [Gordon & Loeb (2002), Management Science](https://doi.org/10.1287/mnsc.48.4.438.264) — the economic model

---

Series: Engineering Economics, Part 11.2. All models: [engineering-economics-models](../README.md).
