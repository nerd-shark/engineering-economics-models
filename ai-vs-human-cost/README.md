# ai-vs-human-cost

**An honest three-year comparison of AI as an amplifier versus AI as headcount replacement. Live formulas, sensitivity analysis, yours to use.**

"AI replaces engineers" is a spreadsheet claim before it is anything else, and most versions of that spreadsheet leave out half the columns. This workbook puts them back: the AI seat and governance cost, the review and rework that eat part of the gain, the severance, the recruiting, the ramp, the output you give up while the seats are empty, and the premium you may pay to get people back.

It's the companion to **"The Economics of AI Labor Substitution"** (Engineering Economics, Part 10). The article makes the argument. This tool lets you run it against your own team.

> **Download:** [`ai-vs-human-cost-calculator.xlsx`](./ai-vs-human-cost-calculator.xlsx)

---

## Why this exists

The usual pitch multiplies a vendor's task-level speedup across the whole team and subtracts the headcount. The honest version has three corrections. Only part of the work is the kind AI helps with. Part of the gain gets spent on reviewing and fixing what the AI wrote. And if the cut turns out to be premature, you pay to reverse it.

Run those corrections through and the picture changes. The AI tooling itself is cheap compared with an engineer, so the amplifier strategy pays for itself easily. The net gain, though, lands in the low single digits of capacity, which is nowhere near enough to replace a fifth of the team. The model shows both halves of that at once.

---

## What's in the workbook

Three tabs:

### 1. Start Here
A one-screen orientation: the four strategies, the idea in a paragraph, and the honest limits.

### 2. AI-vs-Human Model
The core model. **Edit only the shaded blue cells.** Everything else is a formula.

Inputs:
- **Engineers (baseline headcount)** and **loaded hourly rate / productive hours** (series convention: $175 and 1,900).
- **AI-addressable share of the work** and **task-level gain** (the share of time where AI helps, and how much it helps there).
- **Review and rework take-back** (the share of the gross gain spent checking and fixing AI-generated code).
- **AI cost per engineer per month** and **governance, scanning, and platform cost** (annual, fixed).
- **Headcount cut %**, **months until rehiring lands**, **severance**, **rehire premium**, **recruiting cost**, **ramp months**.
- **Value of an engineer-year of output** as a multiple of loaded cost (default 1.0x, the conservative floor).

Computed for you, for four strategies over three years: **No AI (baseline)**, **AI as amplifier**, **Cut, no rehire**, and **Cut, then rehire**:
- 3-year total cost
- 3-year output in engineer-years
- Cost per engineer-year of output
- Value-adjusted net versus the baseline
- The break-even value multiple for the cut-and-no-rehire path, the amplifier's annual net benefit and ROI, the seat break-even in hours per month, and the one-time and recurring costs of the cut-and-rehire round trip.

### 3. Sensitivity
Three sweeps:
- **Review take-back:** how much review overhead the amplifier can absorb before it stops paying.
- **Value of an engineer-year of output:** where the cut-and-no-rehire path flips from a saving to a loss.
- **Rehire premium:** how the round trip changes when returning engineers cost more, the same, or less.

---

## How to use it

1. Open `ai-vs-human-cost-calculator.xlsx` in Excel, Google Sheets, LibreOffice Calc, or Numbers.
2. On **AI-vs-Human Model**, replace the blue inputs with your own. Start with the three that drive the result: addressable share, task gain, and review take-back. Measure them in your environment if you can.
3. Read the four-strategy table, especially cost per engineer-year of output and the value-adjusted net.
4. Open **Sensitivity** and see which assumption your answer is most exposed to.

The defaults reproduce the worked example from the article: **100 engineers** at **$332,500** loaded each, **30%** of work addressable, a **30%** task gain, and **40%** of the gross gain consumed by review and rework, which nets to a **5.4%** capacity gain. Over three years that gives **+$4,036,500** for the amplifier, **+$2,239,200** for cutting 20 engineers without rehiring (with 47 engineer-years of output given up), and **-$278,830** for cutting and then rehiring 16 at a 15% premium. The cut-and-no-rehire path flips to a loss once an engineer-year of output is worth more than about **1.14x** its loaded cost.

---

## The honest limits

- **Every default is illustrative.** The addressable share, the task gain, and the review take-back drive the whole result. They are planning assumptions informed by published studies, not measurements of your team.
- **Output is valued at a multiple of loaded cost.** At the default 1.0x the model is generous to the cut. Engineers are hired because their output is worth more than they cost, so the true multiple is probably higher.
- **The rehire premium is contested.** Some surveys find returning workers want substantially more pay; Forrester expects much of the work to come back offshore or at lower pay. Sweep it.
- **Not priced:** morale and attrition among the people who stay, lost institutional knowledge, customer impact, and reputational damage. Those make the cut paths look better here than they are in practice.
- **Months-to-rehire plus ramp months must be 12 or fewer.** The model assumes the rehire lands in year 1.

---

## Read the full article

**[The Economics of AI Labor Substitution](#)** - Engineering Economics, Part 10.
*(Replace this with the published article URL.)*

Part of the Engineering Economics series: why good technical decisions are also financial decisions. This calculator lives in the [engineering-economics-models](../) collection alongside the other models from the series.

---

## License

Released under the [MIT License](../LICENSE). Free to use, copy, and adapt for your own workforce decisions. Attribution appreciated but not required. No warranty: the numbers are only as good as the assumptions you put in the blue cells.

---

Series: Engineering Economics, Part 10. All models: [engineering-economics-models](../README.md).
