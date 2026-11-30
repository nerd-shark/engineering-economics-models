# concurrency-safety-roi

**Concurrency Safety ROI Calculator — live formulas, yours to use.**

Companion to **"The Concurrent Engine: Shared State Without Data Races in Rust"**  
([Rust for Systems Architects, Part 7](https://the-architect-ds.medium.com/list/rust-agentic-promise-engine-8c7ba731b311))

This workbook answers two economic questions that Part 7 raises:

1. **What do data races actually cost?** And when does paying for prevention (a runtime race detector, or Rust's compile-time enforcement) beat paying for the incidents?
2. **When does `RwLock` outperform `Mutex`?** At what read fraction and concurrent reader count does the extra complexity pay off in throughput and CPU dollars?

> Download: [`concurrency-safety-roi-calculator.xlsx`](./concurrency-safety-roi-calculator.xlsx)

---

## Tabs

### Start Here
Instructions, limitations, and a brief orientation to the model. Read this first.

### Incident Cost
Models the annual cost of data race bugs reaching production. Three strategies compared:

| Strategy | What it costs |
|----------|--------------|
| No protection | Full incident cost: debugging hours + remediation hours + revenue impact |
| Runtime race detector | Reduced incidents (at a detection fraction you set) + CI compute overhead |
| Rust compile-time prevention | Amortized team training cost only; prevents 100% of this bug class |

**Default inputs reproduce the article's worked example:**

| Input | Default |
|-------|---------|
| Annual tasks on shared state | 5,000,000 |
| Shared state access rate | 30% |
| Race window probability | 0.0100% |
| Detection lag (hours) | 72 |
| Resolution hours per incident | 40 |
| Loaded engineer hourly rate | $175 |
| Revenue at risk per 24h of degraded service | $8,000 |
| Race detector CI overhead | $6,000/yr |
| Race detector catch fraction | 65% |
| Team training hours (one-time) | 160 |
| Amortization years | 5 |

**Default results:**

| Strategy | Annual cost |
|----------|-------------|
| No protection | $654,000 |
| Race detector | $234,900 |
| Rust compile-time prevention | **$5,600** |

Race detector breaks even at just 0.21 incidents/year. Rust's amortized learning curve is cheaper than the race detector's annual CI overhead alone.

### Lock Strategy
Models `Mutex` vs. `RwLock` at a given read fraction and concurrent reader count.

- **Mutex**: all accesses serialize. Max throughput = 1,000,000 ÷ hold time (μs).
- **RwLock**: up to `min(concurrent_readers, cores)` can read simultaneously. Write accesses still serialize.

Outputs throughput improvement %, annual CPU cost difference, and a lookup table across read fractions from 50% to 99%.

**Default: 80% reads, 8 concurrent readers, 5 μs hold time, 4 cores at $0.048/core-hour.**

The table shows that `RwLock` starts paying off at ~70% reads with 8 concurrent readers at this hold time.

### Sensitivity
Sweeps the two inputs teams are least certain about:

- **Detection lag sweep** — 4 hours to 720 hours. Shows how annual incident cost (and which strategy wins) changes as your diagnosis speed improves or worsens.
- **Race probability sweep** — 0.001% to 10%. Shows how race event and incident counts change with workload concurrency and timing window size.

Blue rows in both tables = the default inputs from Incident Cost, so you can see where your current assumptions land in the full range.

---

## How to use it

1. Open `concurrency-safety-roi-calculator.xlsx` in Excel, Google Sheets, LibreOffice Calc, or Numbers.
2. Read the **Start Here** tab.
3. Go to **Incident Cost** and replace the blue cells with your team's numbers.
4. Check the **Sensitivity** tab to see whether your recommendation holds if you're wrong about detection lag.
5. If you're evaluating `Mutex` vs. `RwLock` for a specific workload, go to **Lock Strategy** and set the read fraction, concurrent reader count, and hold time for your use case.

---

## Honest limits

- Race probability inputs are estimates. Real rates depend on your concurrency level, timing windows, and production load pattern.
- The model prices cost, not value. It does not capture reputational risk, customer churn from incidents, or the opportunity cost of engineer time.
- Lock throughput numbers are theoretical upper bounds based on hold time and reader count. Real overhead depends on cache-line contention, OS scheduling, and workload shape.
- The 10% severity filter (row 24) is a rough heuristic — not every race event creates a visible incident. Adjust the race window probability input if your domain has higher or lower data race exposure.

---

## Relationship to the Engineering Economics series

This model sits at the intersection of two series. The Rust Part 7 article establishes the technical argument: Rust's ownership model makes data races a compile error. This spreadsheet establishes the economic argument: at typical incident rates and debugging costs, compile-time prevention costs roughly $5,600/year (amortized team training) vs. $654,000/year with no protection and $234,900/year with a runtime race detector.

The numbers change with your inputs. The structure of the comparison does not.

---

**Series**: Engineering Economics / Rust for Systems Architects (crossover companion)  
**Article**: Part 7 of Rust for Systems Architects  
**Build script**: `build_concurrency_safety_roi.py`  
**License**: MIT — free to use, adapt, and share

---

Series: Rust for Systems Architects, Part 7. All models: [engineering-economics-models](../README.md).
