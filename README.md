# engineering-economics-models

**Working spreadsheet models for the Engineering Economics series: live formulas, sensitivity analysis, yours to use.**

Each article in the [Engineering Economics](https://the-architect-ds.medium.com/list/engineering-economics-3b3a950758c7) series makes an argument about the money behind a technical decision. The models in this repo let you run that argument against your own numbers instead of just reading mine.

Every workbook follows the same conventions:

- **Edit only the shaded blue cells.** Everything else is a formula.
- **Defaults reproduce the worked example** from the matching article, so you can see the model working before you replace the numbers.
- **The honest limits are stated on a "Start Here" tab.** These price cost, not value, and the output is only as good as the assumptions you put in.

---

## Models

### [`unit-economics/`](./unit-economics/) — Unit economics & cost-curve simulator

Plots whether your cost per unit falls, holds, or rises against revenue per unit as you scale from 1x to 1000x, and flags the volume where margin goes negative. Reproduces the "three cost curves" (sublinear / linear / superlinear) from the article.

Companion to **"Cost as a Non-Functional Requirement: The Frugal Architect"** (Part 3).

> Download: [`unit-economics-calculator.xlsx`](./unit-economics/unit-economics-calculator.xlsx)

### [`shared-services-chargeback/`](./shared-services-chargeback/) — Shared-services chargeback allocator

Shows each team's bill for a shared service under all three allocation methods (split equally, by usage, absorb centrally), and the cross-subsidy that equal split quietly creates. Includes the cross-AZ data-transfer worked example.

Companion to **"Cloud Cost Allocation as Architecture: Your Bill Is an X-Ray"** (Part 4).

> Download: [`shared-services-chargeback-calculator.xlsx`](./shared-services-chargeback/shared-services-chargeback-calculator.xlsx)

### [`build-buy-automate-tco/`](./build-buy-automate-tco/) — Build vs. Buy vs. Automate TCO calculator

A five-year total-cost-of-ownership model for the build-vs-buy-vs-automate decision. The build estimate is the deposit; maintenance is the mortgage. Simple cash mode plus an advanced after-tax NPV mode (capex vs. opex, Section 174 amortization, the tax shield, discounting).

Companion to **"Build vs. Buy vs. Automate: The Real TCO Nobody Models"** (Part 5).

> Download: [`build-buy-automate-tco-calculator.xlsx`](./build-buy-automate-tco/build-buy-automate-tco-calculator.xlsx)

### [`migration-crossover/`](./migration-crossover/) — Migration crossover calculator

Finds the crossover year when keeping an aging system stops being cheaper than replacing it. Plots cumulative "keep" vs. "replace" over time, folds in the hidden costs of not migrating, and sweeps the maintenance growth rate you're least sure of. Sunk cost is deliberately absent from the model.

Companion to **"The Economics of Migration: Sunk Cost vs. Rip-and-Replace"** (Part 6).

> Download: [`migration-crossover-calculator.xlsx`](./migration-crossover/migration-crossover-calculator.xlsx)

### [`technical-debt-balance-sheet/`](./technical-debt-balance-sheet/) — Technical debt balance sheet
Turns "the codebase is slowing us down" into the three numbers finance can act on: the principal to clear a piece of debt, the interest you pay each year you carry it, and the payback period on a paydown. Includes a sensitivity tab on the assumptions you are least sure of.
Companion to **"Technical Debt Is a Balance Sheet Liability, Not a Metaphor"** (Part 7).
> Download: [`technical-debt-balance-sheet-calculator.xlsx`](./technical-debt-balance-sheet/technical-debt-balance-sheet-calculator.xlsx)

### [`portfolio-review/`](./portfolio-review/) — Production portfolio review scorecard
Scores every application in your portfolio on a value-to-cost ratio, makes a keep / watch / sunset call against a threshold you control, and totals the annual spend you would recover by retiring the worst performers.
Companion to **"The Production Portfolio Review"** (Part 8).
> Download: [`portfolio-review-calculator.xlsx`](./portfolio-review/portfolio-review-calculator.xlsx)

### [`dev-tool-roi/`](./dev-tool-roi/) — Dev-Tool ROI & payback calculator

Turns a developer-productivity tool purchase into a business case: gross recovered capacity, two honest haircuts (adoption ramp and a productivity-gain discount), net benefit, ROI, payback period, and the break-even hours each developer has to save for the tool to pay for itself. Sweeps hours-saved-per-week to show where ROI crosses zero.

Companion to **"The Real ROI of Developer Productivity Tooling: It's Arithmetic"** (Part 9).

> Download: [`dev-tool-roi-calculator.xlsx`](./dev-tool-roi/dev-tool-roi-calculator.xlsx)

### [`ai-vs-human-cost/`](./ai-vs-human-cost/) — AI-vs-Human cost model

Compares four ways to run an engineering org over three years: no AI, AI as an amplifier, cutting headcount and not backfilling, and cutting then rehiring. Prices the AI seats, governance, review and rework overhead, severance, recruiting, ramp, and the output given up while seats are empty. Sweeps review overhead, the value of an engineer-year of output, and the rehire premium.

Companion to **"The Economics of AI Labor Substitution"** (Part 10).

> Download: [`ai-vs-human-cost-calculator.xlsx`](./ai-vs-human-cost/ai-vs-human-cost-calculator.xlsx)

### [`reliability-economics/`](./reliability-economics/) — Reliability economics calculator
Finds the economic optimum SLA by comparing the marginal cost of each additional "nine" of availability against the marginal value of the downtime it avoids. Catches both over-engineering (spending $2M a year to prevent $200K in losses) and under-engineering.
Companion to **"The Economics of Reliability: How Much Is a Nine Worth?"** (Part 11.1).
> Download: [`reliability-economics-calculator.xlsx`](./reliability-economics/reliability-economics-calculator.xlsx)

### [`security-rosi/`](./security-rosi/) — Security ROSI calculator
Estimates expected annual loss from under-investing in security, then finds the economic optimum security spend using Gordon-Loeb marginal analysis and return on security investment (ROSI).
Companion to **"The Economics of Security: How Much Is a Breach Worth Preventing?"** (Part 11.2).
> Download: [`security-rosi-calculator.xlsx`](./security-rosi/security-rosi-calculator.xlsx)

### [`concurrency-safety-roi/`](./concurrency-safety-roi/) — Concurrency Safety ROI calculator

Answers two economic questions from concurrent systems design: (1) what do data race incidents cost per year, and when does Rust's compile-time prevention beat a runtime race detector or no protection? (2) When does `RwLock` outperform `Mutex` in throughput and CPU dollars, at a given read fraction and concurrent reader count?

Crossover companion to **"The Concurrent Engine: Shared State Without Data Races in Rust"** (Rust for Systems Architects, Part 7).

> Download: [`concurrency-safety-roi-calculator.xlsx`](./concurrency-safety-roi/concurrency-safety-roi-calculator.xlsx)
---

## How to use any of them

1. Open the `.xlsx` in Excel, Google Sheets, LibreOffice Calc, or Numbers.
2. Read the **Start Here** tab first.
3. Edit the blue input cells on the main calculator tab with your own numbers.
4. Read the results, then check the **Sensitivity** tab to see whether your answer survives being wrong about the assumption you're least sure of.

Each model's own `README.md` has the full tab-by-tab walkthrough.

---

## The series

Part of **Engineering Economics: Why Good Technical Decisions Are Also Financial Decisions**. The full list of published articles lives [here](https://the-architect-ds.medium.com/list/engineering-economics-3b3a950758c7).

---

## License

Released under the [MIT License](./LICENSE). Free to use, copy, and adapt for your own decisions. Attribution appreciated but not required. No warranty: the numbers are only as good as the assumptions you put in the blue cells.
