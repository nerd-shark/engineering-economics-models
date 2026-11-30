# dev-tool-roi

**A working business case for any developer-productivity tool. Live formulas, sensitivity analysis, yours to use.**

"It'll make the team faster" loses budget meetings. A number wins them. This spreadsheet turns a developer-tool purchase into the figures finance actually funds: the capacity the tool hands back, two honest haircuts applied to it, the net benefit after the license, the ROI, the payback period, and the break-even hours each developer has to save for the thing to pay for itself.

It's the companion to **"The Real ROI of Developer Productivity Tooling: It's Arithmetic"** (Engineering Economics, Part 9). The article makes the argument. This tool lets you run it against your own purchase.

> **Download:** [`dev-tool-roi-calculator.xlsx`](./dev-tool-roi-calculator.xlsx)

---

## Why this exists

Every developer tool gets justified the same way: it'll make the team faster. Finance doesn't fund faster. It funds return. So the question that actually decides the meeting is how much a developer hour is worth and how many of them the tool hands back.

The math is usually kinder than you'd guess, and a genuinely useful tool makes its own case. What goes wrong is the undisciplined version of the same arithmetic, the one that multiplies a vendor's claimed hours-saved straight through and produces a number so large finance stops believing anything you say. The fix is two haircuts: trim for adoption, because people don't pick up a tool all at once, and discount the claimed gain toward measured reality, because self-reported productivity is the single most common way a case gets inflated. The smaller, hedged number wins more budget than the big one.

This calculator builds that case. Put in the tool cost, team size, loaded rate, and hours saved, set the two haircuts, and it hands back the honest recovered capacity, the net benefit, the ROI, the payback period, and the break-even. The point is not precision to the dollar. It's dragging developer productivity out of "trust me, they'll be faster" and onto a page where a budget owner can see the return and argue with the inputs.

---

## What's in the workbook

Three tabs:

### 1. Start Here
A one-screen orientation: what the model does (prices recovered capacity against tool cost), why the two haircuts matter, that blue cells are the only inputs, and the honest limits, chief among them that hours-saved stays an estimate until you measure cycle time.

### 2. ROI Calculator
The core model. **Edit only the shaded blue cells.** Everything else is a formula.

Inputs:
- **Tool annual cost ($/yr)** - the quoted license line everyone sees.
- **Developers on the team** - the seats the tool actually touches.
- **Loaded hourly rate ($/hr)** - salary plus benefits, payroll tax, equipment, overhead, and management. The series convention is $175.
- **Hours saved per developer per week (claimed)** - the number vendors and champions put on the slide.
- **Working weeks per year** - default 50.
- **Adoption ramp (%)** - not everyone adopts fully, especially early; trim the rolled-out hours. Default 70%.
- **Productivity-gain haircut kept (%)** - the share of the claimed gain you believe before you've measured cycle time. Default 50% (discount by half).

Computed for you:
- **Gross recovered capacity**: devs x hours/week x weeks x rate. The headline figure.
- **Honest recovered capacity**: gross x adoption x gain kept. The number you defend.
- **Net benefit after tool cost**: honest capacity minus the license.
- **ROI (%)**: net benefit divided by tool cost.
- **Payback period (months)**: tool cost divided by honest monthly value.
- **Break-even hours saved / dev / week**: how little each developer has to actually save, after the haircuts, for the tool to cover itself.

### 3. Sensitivity
Hours-saved-per-week is the number everyone fudges and the whole case rides on it. This tab sweeps it, holding the other inputs fixed, and shows where ROI crosses zero. If the purchase only pays off at two hours a week and your honest read is half an hour, this tells you before you've signed anything.

---

## How to use it

1. Open `dev-tool-roi-calculator.xlsx` in Excel, Google Sheets, LibreOffice Calc, or Numbers.
2. On **ROI Calculator**, replace the blue inputs with your own purchase: tool cost, developer count, loaded hourly rate, hours saved per dev per week, the adoption ramp, and the gain haircut.
3. Read the results: gross recovered capacity, honest capacity after both haircuts, net benefit, ROI, payback, and the break-even hours.
4. Open **Sensitivity** and read down the hours-saved sweep to find where ROI crosses zero. Compare that break-even to your honest estimate.

The defaults reproduce the worked example from the article: a **$50,000** tool across **40 developers** at a **$175** loaded rate, **2 hours a week** claimed. After a **70% adoption** ramp and a **50% gain** haircut, that lands at **$245,000** of honest recovered capacity, **$195,000** net benefit, a **390% ROI**, a **2.4-month payback**, and a break-even near **0.41 hours per developer per week** (about 25 minutes). The inflated version would have claimed $700,000; the honest $245,000 case is sturdier and still clears every bar finance cares about.

---

## The honest limits

- **Hours-saved is an estimate wearing a dollar sign.** The whole model rides on it, and until you've measured cycle time before and after, it's a judgment call. Treat the output as a range, not a point, and let the Sensitivity tab carry the uncertainty.
- **Recovered capacity isn't automatically recovered value.** Saved hours only become value if the freed time goes toward something worth doing. Let it refill with meetings and the capacity is real while the return never shows up. The model prices the hours; you steer where they land.
- **Not everything worth buying has clean ROI.** Safety, security, and retention gains can be invisible to a capacity model. A tool that keeps three senior engineers from quitting is worth a fortune that never appears as hours saved. Flag those cases instead of forcing them through the calculator.
- **A financial frame can make a soft number look hard.** "$245,000 recovered" takes on a life of its own in a slide deck. Keep the ranges visible and the word "estimate" attached.
- **All default numbers are illustrative, from the article.** Replace every blue cell with your own.

---

## Read the full article

**[The Real ROI of Developer Productivity Tooling: It's Arithmetic](#)** - Engineering Economics, Part 9.
*(Replace this with the published article URL.)*

Part of the Engineering Economics series: why good technical decisions are also financial decisions. This calculator lives in the [engineering-economics-models](../) collection alongside the other models from the series.

---

## License

Released under the [MIT License](../LICENSE). Free to use, copy, and adapt for your own tooling decisions. Attribution appreciated but not required. No warranty: the numbers are only as good as the assumptions you put in the blue cells.

---

Series: Engineering Economics, Part 9. All models: [engineering-economics-models](../README.md).
