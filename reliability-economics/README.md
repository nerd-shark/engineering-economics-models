# Reliability Economics Calculator

**Article**: Engineering Economics Part 11 — "The Economics of Reliability: How Much Is a Nine Worth?"
**Series**: Engineering Economics

## What it does

Finds the economic optimum SLA level for your system by comparing the marginal cost of
adding each additional "nine" of availability against the marginal value of downtime avoided.

Catches both failure modes:
- **Over-engineering**: spending $2M/year to prevent $200K/year in losses
- **Under-engineering**: a $400K investment that prevents $2.4M/year in downtime costs

## How to use it

1. Open the **Reliability Calculator** tab
2. Enter your revenue-at-risk per minute of downtime (the single most important input)
3. Enter your engineering cost estimates for each SLA level
4. The RECOMMENDATION column shows where to stop investing

## Tabs

| Tab | Purpose |
|-----|---------|
| Start Here | Instructions and input summary |
| Reliability Calculator | Cost-per-nine analysis and economic optimum |
| Incident Cost Model | Full cost breakdown of a specific outage scenario |
| Sensitivity | How the optimum nine shifts by industry and revenue rate |

## Defaults

Defaults reproduce the article's worked example:
- E-commerce platform, $5,000/minute revenue at risk
- Current target: 99.9%
- Economic optimum: **99.99%** (the $400K step, not the $2M step)

---

Series: Engineering Economics, Part 11.1. All models: [engineering-economics-models](../README.md).
