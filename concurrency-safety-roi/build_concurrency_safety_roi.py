#!/usr/bin/env python3
"""
Build script: Concurrency Safety ROI Calculator
Companion to: Rust for Systems Architects, Part 7 — The Concurrent Engine
Part of the Engineering Economics spreadsheet model series.

Tabs:
  1. Start Here  — instructions, limitations
  2. Incident Cost — annual cost of data races; compare no protection / race detector / Rust
  3. Lock Strategy — Mutex vs. RwLock throughput and CPU cost at varying read fractions
  4. Sensitivity   — detection-lag sweep and race-probability sweep

Usage:
  python build_concurrency_safety_roi.py
Produces concurrency-safety-roi-calculator.xlsx in the same directory.

Conventions (matches the series):
  Blue fill  = input cells (edit these)
  Orange fill = calculated output cells
  Green fill  = recommendation / best-outcome cells
  Grey fill   = section headers
  Dark-blue fill + white text = table column headers
"""

from pathlib import Path
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side

# ---------------------------------------------------------------------------
# Style constants
# ---------------------------------------------------------------------------
BLUE_FILL   = PatternFill("solid", fgColor="BDD7EE")
ORANGE_FILL = PatternFill("solid", fgColor="FCE4D6")
GREEN_FILL  = PatternFill("solid", fgColor="E2EFDA")
GREY_FILL   = PatternFill("solid", fgColor="D9D9D9")
TBLHDR_FILL = PatternFill("solid", fgColor="4472C4")
WHITE_FILL  = PatternFill("solid", fgColor="FFFFFF")

BOLD_WHITE  = Font(bold=True, color="FFFFFF", size=10)
BOLD        = Font(bold=True)
NORMAL      = Font()
ITALIC_GREY = Font(italic=True, color="595959", size=9)
TITLE_FONT  = Font(bold=True, size=14)
H2_FONT     = Font(bold=True, size=12)
BODY_FONT   = Font(size=10)

THIN = Border(
    left=Side(style="thin"),   right=Side(style="thin"),
    top=Side(style="thin"),    bottom=Side(style="thin"),
)

# Number formats
USD  = '$#,##0'
USD2 = '$#,##0.00'
PCT  = '0.0%'
PCT3 = '0.000%'
INT  = '#,##0'
F1   = '#,##0.0'

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def cw(ws, col_letter, width):
    ws.column_dimensions[col_letter].width = width


def cell(ws, row, col, value=None, fill=None, font=None, fmt=None,
         bold=False, align=None, wrap=False, border=False, merge_to=None):
    c = ws.cell(row=row, column=col, value=value)
    if fill:
        c.fill = fill
    if font:
        c.font = font
    elif bold:
        c.font = Font(bold=True)
    if fmt:
        c.number_format = fmt
    if align:
        c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=wrap)
    elif wrap:
        c.alignment = Alignment(wrap_text=True, vertical="top")
    if border:
        c.border = THIN
    if merge_to:
        ws.merge_cells(
            start_row=row, start_column=col,
            end_row=merge_to[0], end_column=merge_to[1],
        )
    return c


def input_row(ws, row, label, value, fmt, label_col=2, val_col=3):
    """Write a labelled input row (grey label, blue input)."""
    c_lbl = ws.cell(row=row, column=label_col, value=label)
    c_lbl.border = THIN
    c_lbl.alignment = Alignment(vertical="center")
    c_lbl.font = NORMAL

    c_val = ws.cell(row=row, column=val_col, value=value)
    c_val.fill = BLUE_FILL
    c_val.border = THIN
    c_val.alignment = Alignment(horizontal="right", vertical="center")
    c_val.number_format = fmt
    return c_lbl, c_val


def output_row(ws, row, label, formula, fmt, label_col=2, val_col=3,
               fill=ORANGE_FILL, bold_val=False):
    """Write a labelled output row (formula cell)."""
    c_lbl = ws.cell(row=row, column=label_col, value=label)
    c_lbl.border = THIN
    c_lbl.alignment = Alignment(vertical="center")

    c_val = ws.cell(row=row, column=val_col, value=formula)
    c_val.fill = fill
    c_val.border = THIN
    c_val.alignment = Alignment(horizontal="right", vertical="center")
    c_val.number_format = fmt
    if bold_val:
        c_val.font = Font(bold=True)
    return c_lbl, c_val


def section_header(ws, row, label, col=2, colspan=2):
    """Write a section header spanning two columns."""
    c = ws.cell(row=row, column=col, value=label)
    c.fill = GREY_FILL
    c.font = Font(bold=True, size=10)
    c.border = THIN
    c.alignment = Alignment(vertical="center")
    if colspan > 1:
        ws.merge_cells(
            start_row=row, start_column=col,
            end_row=row,   end_column=col + colspan - 1,
        )
    ws.row_dimensions[row].height = 18
    return c


def tbl_header(ws, row, col, label):
    c = ws.cell(row=row, column=col, value=label)
    c.fill = TBLHDR_FILL
    c.font = BOLD_WHITE
    c.border = THIN
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = 32
    return c


def spacer(ws, row, height=6):
    ws.row_dimensions[row].height = height


# ===========================================================================
# TAB 1: Start Here
# ===========================================================================
def build_start_here(wb):
    ws = wb.create_sheet("Start Here")
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 100

    cw(ws, "A", 2)
    cw(ws, "B", 70)
    cw(ws, "C", 2)

    ws.row_dimensions[1].height = 10

    def txt(row, text, bold=False, size=11, color="000000", wrap=False, indent=0):
        v = ("    " * indent) + text
        c = ws.cell(row=row, column=2, value=v)
        c.font = Font(bold=bold, size=size, color=color)
        c.alignment = Alignment(wrap_text=wrap, vertical="top")
        current = ws.row_dimensions[row].height or 0
        ws.row_dimensions[row].height = max(current, 15)
        return c

    txt(2,  "Concurrency Safety ROI Calculator",         bold=True, size=16)
    txt(3,  "Companion to: Rust for Systems Architects, Part 7 — The Concurrent Engine")
    txt(4,  "Engineering Economics spreadsheet model series")
    spacer(ws, 5, 10)

    txt(6,  "What this models", bold=True, size=13)
    ws.row_dimensions[7].height = 56
    ws.cell(row=7, column=2,
        value=(
            "Two decisions in concurrent systems design:\n"
            "  1. What do data races cost — and when does paying for prevention beat paying for incidents?\n"
            "  2. When does RwLock outperform Mutex — in throughput and CPU dollars?"
        )
    ).alignment = Alignment(wrap_text=True, vertical="top")

    spacer(ws, 8, 10)
    txt(9,  "Tabs", bold=True, size=13)
    tabs = [
        ("Incident Cost",
         "Annual cost of data race bugs reaching production. Compares three strategies: "
         "no protection, a runtime race detector, and compile-time prevention (Rust ownership model). "
         "Shows the breakeven incident rate for each strategy."),
        ("Lock Strategy",
         "Mutex vs. RwLock throughput at a given read fraction and concurrent reader count. "
         "Outputs throughput improvement %, annual CPU cost difference, and a lookup table "
         "across read fractions from 50% to 99%."),
        ("Sensitivity",
         "Sweeps detection lag (the assumption teams are most uncertain about) and race probability "
         "across a wide range. Shows how annual incident cost and the prevention recommendation "
         "change as those inputs vary."),
    ]
    r = 10
    for name, desc in tabs:
        c = ws.cell(row=r, column=2, value=f"  \u2022 {name}")
        c.font = Font(bold=True, size=10)
        ws.row_dimensions[r].height = 16
        ws.cell(row=r+1, column=2, value=f"    {desc}") \
          .alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[r+1].height = 42
        r += 3

    spacer(ws, r, 10)
    txt(r+1, "How to use it", bold=True, size=13)
    ws.row_dimensions[r+2].height = 68
    ws.cell(row=r+2, column=2,
        value=(
            "1. Go to the Incident Cost tab. Replace the blue input cells with your numbers.\n"
            "2. The defaults reproduce the worked example from the article.\n"
            "3. Blue cells = inputs. All other cells are formulas — do not edit them.\n"
            "4. Check the Sensitivity tab last. It shows whether your recommendation \n"
            "   survives being wrong about detection lag, which is the input teams most often overestimate."
        )
    ).alignment = Alignment(wrap_text=True, vertical="top")

    spacer(ws, r+3, 10)
    txt(r+4, "Honest limits", bold=True, size=12, color="CC0000")
    ws.row_dimensions[r+5].height = 100
    ws.cell(row=r+5, column=2,
        value=(
            "\u2022 Race probability inputs are estimates. Actual race rates depend on concurrency level, "
            "timing windows, and production load — not just this model.\n"
            "\u2022 The model prices cost, not value. It does not account for reputational risk, "
            "customer churn from incidents, or opportunity cost of debugging time.\n"
            "\u2022 Lock throughput numbers are theoretical upper bounds. Real overhead depends on "
            "cache-line contention, OS scheduling, and workload shape.\n"
            "\u2022 Use this to frame the conversation with real numbers, not to make a final decision."
        )
    ).alignment = Alignment(wrap_text=True, vertical="top")

    return ws


# ===========================================================================
# TAB 2: Incident Cost
# ===========================================================================
def build_incident_cost(wb):
    ws = wb.create_sheet("Incident Cost")
    ws.sheet_view.showGridLines = False

    cw(ws, "A", 2)
    cw(ws, "B", 50)
    cw(ws, "C", 18)
    cw(ws, "D", 2)

    # --- Title ---
    ws.cell(row=1, column=2, value="Incident Cost Calculator").font = TITLE_FONT
    ws.row_dimensions[1].height = 24
    ws.cell(row=2, column=2,
        value="Blue cells = your inputs. Everything else is a formula.") \
      .font = ITALIC_GREY
    spacer(ws, 3, 8)

    # ---- Section A: Workload Profile ----
    section_header(ws, 4, "A — Workload Profile")
    # C5 = Annual tasks
    input_row(ws, 5,  "Annual tasks on shared state (total ops/year)",         5_000_000,  INT)
    # C6 = Peak concurrent workers
    input_row(ws, 6,  "Average peak concurrency (simultaneous workers)",       50,         INT)
    # C7 = Shared state access rate
    input_row(ws, 7,  "Shared state access rate (% of tasks touching it)",     0.30,       PCT)
    # C8 = Race window probability
    input_row(ws, 8,  "Race window probability (% chance per shared access)",  0.0001,     PCT3)
    spacer(ws, 9, 8)

    # ---- Section B: Incident Impact ----
    section_header(ws, 10, "B — Incident Impact")
    # C11 = Detection lag hours
    input_row(ws, 11, "Detection lag: avg hours to diagnose a data race",      72,         INT)
    # C12 = Resolution hours
    input_row(ws, 12, "Engineering hours to resolve per incident",             40,         INT)
    # C13 = Loaded hourly rate
    input_row(ws, 13, "Loaded engineer hourly rate ($)",                       175,        USD)
    # C14 = Revenue impact per 24h
    input_row(ws, 14, "Revenue at risk per 24 hours of degraded service ($)",  8_000,      USD)
    spacer(ws, 15, 8)

    # ---- Section C: Prevention Costs ----
    section_header(ws, 16, "C — Prevention Costs")
    # C17 = Race detector annual CI cost
    input_row(ws, 17, "Race detector: annual CI compute overhead ($)",         6_000,      USD)
    # C18 = Race detector detection fraction
    input_row(ws, 18, "Race detector: fraction of races it catches (0–1)",     0.65,       PCT)
    # C19 = Team training hours (one-time)
    input_row(ws, 19, "Rust learning curve: team training hours (one-time)",   160,        INT)
    # C20 = Amortization years
    input_row(ws, 20, "Rust learning curve: amortization years",               5,          INT)
    spacer(ws, 21, 8)

    # ---- Section D: Results ----
    section_header(ws, 22, "D — Results")

    # C23 = Race events/year = C5 * C7 * C8
    output_row(ws, 23, "  Race events per year (expected)",
               "=C5*C7*C8", F1)

    # C24 = Incidents/year = C23 * 0.10
    output_row(ws, 24, "  Visible incidents per year (10% of race events become observable failures)",
               "=C23*0.10", F1)

    # C25 = Annual cost, no protection
    # = incidents * (debug_hours * rate + resolve_hours * rate + revenue * debug_days)
    output_row(ws, 25, "  Annual cost: no protection",
               "=C24*(C13*(C11+C12) + C14*(C11/24))", USD)

    # C26 = Annual cost, race detector
    # Prevents C18 of incidents; still pays CI cost
    output_row(ws, 26, "  Annual cost: with race detector (CI overhead + remaining incidents)",
               "=C24*(1-C18)*(C13*(C11+C12)+C14*(C11/24)) + C17", USD)

    # C27 = Annual cost, Rust prevention
    # Amortized training cost only; prevents 100% of this bug class
    output_row(ws, 27, "  Annual cost: Rust compile-time prevention (amortized training only)",
               "=(C19*C13)/C20", USD, fill=GREEN_FILL)

    spacer(ws, 28, 8)

    # C29 = Recommendation
    section_header(ws, 29, "E — Recommendation")
    rec_lbl = ws.cell(row=30, column=2, value="  Cheapest strategy for this incident profile")
    rec_lbl.border = THIN
    rec_val = ws.cell(row=30, column=3,
        value='=IF(AND(C27<=C26,C27<=C25),"Rust compile-time prevention",'
              'IF(C26<=C25,"Race detector","No dedicated protection — incidents are cheaper"))')
    rec_val.fill = GREEN_FILL
    rec_val.border = THIN
    rec_val.font = Font(bold=True)
    rec_val.alignment = Alignment(horizontal="center", vertical="center")
    spacer(ws, 31, 8)

    # C32 = Incidents/year where race detector breaks even
    section_header(ws, 32, "F — Breakeven Analysis")
    output_row(ws, 33, "  Incidents/year for race detector to break even vs. no protection",
               "=IFERROR(C17/((C13*(C11+C12)+C14*(C11/24))*C18), \"N/A\")", F1)
    output_row(ws, 34, "  Incidents/year for Rust to beat race detector",
               "=IFERROR((C27-C17)/((C13*(C11+C12)+C14*(C11/24))*C18), \"N/A\")", F1)

    spacer(ws, 35, 8)
    note = ws.cell(row=36, column=2,
        value=("Note: Row 24 uses a 10% severity filter — not every race event creates a visible "
               "incident. Race probability (C8) and severity rate together determine incident "
               "frequency. Adjust C8 if your domain has higher or lower data race exposure."))
    note.font = ITALIC_GREY
    note.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[36].height = 36
    ws.merge_cells("B36:C36")

    return ws


# ===========================================================================
# TAB 3: Lock Strategy
# ===========================================================================
def build_lock_strategy(wb):
    ws = wb.create_sheet("Lock Strategy")
    ws.sheet_view.showGridLines = False

    cw(ws, "A", 2)
    cw(ws, "B", 50)
    cw(ws, "C", 18)
    cw(ws, "D", 2)
    cw(ws, "E", 14)
    cw(ws, "F", 14)
    cw(ws, "G", 14)
    cw(ws, "H", 14)

    ws.cell(row=1, column=2, value="Lock Strategy: Mutex vs. RwLock").font = TITLE_FONT
    ws.row_dimensions[1].height = 24
    ws.cell(row=2, column=2,
        value=("Models throughput and CPU cost for Mutex vs. RwLock "
               "at a given read fraction and concurrent reader count.")) \
      .font = ITALIC_GREY
    spacer(ws, 3, 8)

    # ---- Inputs ----
    section_header(ws, 4, "Inputs")
    # C5–C11
    input_row(ws, 5,  "Total operations per second (reads + writes)",          10_000, INT)
    input_row(ws, 6,  "Read fraction (% of ops that are reads)",               0.80,   PCT)
    input_row(ws, 7,  "Average concurrent readers at peak",                    8,      INT)
    input_row(ws, 8,  "Average lock hold time (microseconds)",                 5,      "0.0")
    input_row(ws, 9,  "CPU cores allocated to this service",                   4,      INT)
    input_row(ws, 10, "CPU compute cost per core-hour ($)",                    0.048,  USD2)
    input_row(ws, 11, "Service hours per year",                                8_760,  INT)
    spacer(ws, 12, 8)

    # ---- Derived ----
    section_header(ws, 13, "Derived")
    # C14 = write fraction
    output_row(ws, 14, "  Write fraction",
               "=1-C6", PCT)
    # C15 = max ops/s through one lock = 1,000,000 / hold_μs
    output_row(ws, 15, "  Max ops/s through a single exclusive lock (1,000,000 ÷ hold_μs)",
               "=1000000/C8", INT)
    # C16 = read ops/s target
    output_row(ws, 16, "  Target read ops/s",
               "=C5*C6", INT)
    # C17 = write ops/s target
    output_row(ws, 17, "  Target write ops/s",
               "=C5*(1-C6)", INT)
    spacer(ws, 18, 8)

    # ---- Mutex ----
    section_header(ws, 19, "Mutex — All Accesses Serialize")
    # Mutex: at any moment, one task holds the lock.
    # Max throughput = C15. If C5 > C15, the lock is the bottleneck.
    # C20 = effective throughput = MIN(C5, C15)
    output_row(ws, 20, "  Effective throughput (ops/s)",
               "=MIN(C5,C15)", INT)
    # C21 = utilization
    output_row(ws, 21, "  Throughput utilization (%)",
               "=C20/C5", PCT)
    # C22 = core-hours needed per year (more ops/s needed → more core-hours)
    output_row(ws, 22, "  Core-hours needed per year (at target ops/s)",
               "=C9*C11*(C5/C20)", INT)
    # C23 = annual CPU cost
    output_row(ws, 23, "  Annual CPU cost",
               "=C22*C10", USD)
    spacer(ws, 24, 8)

    # ---- RwLock ----
    section_header(ws, 25, "RwLock — Concurrent Reads, Exclusive Writes")
    # Reads: MIN(concurrent_readers, cores) can proceed in parallel.
    # Effective read throughput = MIN(target_reads, MIN(C7,C9)*C15)
    # C26 = effective read throughput
    output_row(ws, 26, "  Effective read throughput (ops/s)",
               "=MIN(C16, MIN(C7,C9)*C15)", INT)
    # Writes still serialize: C27 = MIN(target_writes, C15)
    output_row(ws, 27, "  Effective write throughput (ops/s, writes still exclusive)",
               "=MIN(C17,C15)", INT)
    # C28 = total throughput
    output_row(ws, 28, "  Total effective throughput (ops/s)",
               "=MIN(C5, C26+C27)", INT)
    # C29 = utilization
    output_row(ws, 29, "  Throughput utilization (%)",
               "=C28/C5", PCT)
    # C30 = core-hours
    output_row(ws, 30, "  Core-hours needed per year (at target ops/s)",
               "=C9*C11*(C5/C28)", INT)
    # C31 = annual CPU cost
    output_row(ws, 31, "  Annual CPU cost",
               "=C30*C10", USD)
    spacer(ws, 32, 8)

    # ---- Comparison ----
    section_header(ws, 33, "Comparison")
    output_row(ws, 34, "  Throughput improvement: RwLock vs. Mutex",
               "=(C28-C20)/C20", PCT, fill=GREEN_FILL, bold_val=True)
    output_row(ws, 35, "  Annual CPU cost savings (RwLock vs. Mutex)",
               "=C23-C31", USD, fill=GREEN_FILL, bold_val=True)
    output_row(ws, 36, "  Recommendation",
               '=IF(C28>C20, "Use RwLock — concurrent reads improve throughput", '
               '"Mutex is sufficient — read concurrency does not add throughput here")',
               "@", fill=GREEN_FILL, bold_val=True)
    spacer(ws, 37, 8)

    # ---- Read-fraction lookup table ----
    section_header(ws, 38, "Read Fraction Lookup Table", col=5, colspan=4)

    tbl_header(ws, 39, 5, "Read Fraction")
    tbl_header(ws, 39, 6, "Mutex (ops/s)")
    tbl_header(ws, 39, 7, "RwLock (ops/s)")
    tbl_header(ws, 39, 8, "Improvement")

    fractions = [0.50, 0.60, 0.70, 0.80, 0.90, 0.95, 0.99]
    for i, pct in enumerate(fractions):
        r = 40 + i
        c_pct = ws.cell(row=r, column=5, value=pct)
        c_pct.number_format = PCT
        c_pct.border = THIN
        c_pct.alignment = Alignment(horizontal="center")

        # Mutex: MIN(C5, C15) — same regardless of read fraction
        c_mx = ws.cell(row=r, column=6,
            value=f"=MIN($C$5,$C$15)")
        c_mx.number_format = INT
        c_mx.border = THIN
        c_mx.alignment = Alignment(horizontal="right")

        # RwLock: MIN(C5, MIN(read_tput, MIN(C7,C9)*C15) + MIN(write_tput, C15))
        # read_tput = C5 * pct, write_tput = C5 * (1-pct)
        c_rw = ws.cell(row=r, column=7,
            value=f"=MIN($C$5, MIN($C$5*{pct}, MIN($C$7,$C$9)*$C$15) + MIN($C$5*{1-pct:.2f},$C$15))")
        c_rw.number_format = INT
        c_rw.border = THIN
        c_rw.alignment = Alignment(horizontal="right")
        if abs(pct - 0.80) < 0.001:
            c_rw.fill = BLUE_FILL  # highlight the default

        # Improvement
        c_imp = ws.cell(row=r, column=8,
            value=f"=IFERROR((G{r}-F{r})/F{r}, 0)")
        c_imp.number_format = PCT
        c_imp.border = THIN
        c_imp.alignment = Alignment(horizontal="right")

    note = ws.cell(row=48, column=5,
        value="Highlighted row = current read fraction from C6. "
              "Change C6 to move the highlight.")
    note.font = ITALIC_GREY
    ws.merge_cells("E48:H48")

    return ws


# ===========================================================================
# TAB 4: Sensitivity
# ===========================================================================
def build_sensitivity(wb):
    ws = wb.create_sheet("Sensitivity")
    ws.sheet_view.showGridLines = False

    cw(ws, "A", 2)
    cw(ws, "B", 20)
    cw(ws, "C", 16)
    cw(ws, "D", 16)
    cw(ws, "E", 16)
    cw(ws, "F", 4)
    cw(ws, "G", 20)
    cw(ws, "H", 16)
    cw(ws, "I", 16)
    cw(ws, "J", 16)

    ws.cell(row=1, column=2, value="Sensitivity Analysis").font = TITLE_FONT
    ws.row_dimensions[1].height = 24
    ws.cell(row=2, column=2,
        value=("Sweeps detection lag and race probability — the two inputs teams are least certain about. "
               "Change any input on Incident Cost and re-open this tab to update.")) \
      .font = ITALIC_GREY
    ws.merge_cells("B2:J2")
    spacer(ws, 3, 10)

    # --- Table 1: Detection Lag Sweep ---
    ws.cell(row=4, column=2, value="Detection Lag Sweep (hours to diagnose a race in production)") \
      .font = H2_FONT
    ws.merge_cells("B4:E4")

    tbl_header(ws, 5, 2, "Detection\nLag (hrs)")
    tbl_header(ws, 5, 3, "Annual Cost\nNo Protection")
    tbl_header(ws, 5, 4, "Annual Cost\nRace Detector")
    tbl_header(ws, 5, 5, "Annual Cost\nRust Prevention")

    lag_values = [4, 8, 24, 48, 72, 120, 168, 336, 720]
    # References to Incident Cost tab:
    # incidents/yr = C24 (Incident Cost)
    # C13 = hourly rate, C12 = resolve hours, C14 = revenue/24h
    # C18 = race detector fraction, C17 = CI cost
    # C27 = Rust annual cost (fixed)
    ic = "'Incident Cost'"
    for i, lag in enumerate(lag_values):
        r = 6 + i
        c_lag = ws.cell(row=r, column=2, value=lag)
        c_lag.number_format = INT
        c_lag.border = THIN
        c_lag.alignment = Alignment(horizontal="center")
        # Highlight the row matching the current default (72h)
        if lag == 72:
            c_lag.fill = BLUE_FILL

        # No protection cost: C24 * (C13*(lag+C12) + C14*(lag/24))
        f_no_prot = (
            f"={ic}!C24*({ic}!C13*({lag}+{ic}!C12)+{ic}!C14*({lag}/24))"
        )
        c_np = ws.cell(row=r, column=3, value=f_no_prot)
        c_np.number_format = USD
        c_np.border = THIN
        c_np.alignment = Alignment(horizontal="right")
        if lag == 72:
            c_np.fill = BLUE_FILL

        # Race detector: (1-C18) of incidents still get through + CI overhead
        f_det = (
            f"={ic}!C24*(1-{ic}!C18)*({ic}!C13*({lag}+{ic}!C12)+{ic}!C14*({lag}/24))+{ic}!C17"
        )
        c_det = ws.cell(row=r, column=4, value=f_det)
        c_det.number_format = USD
        c_det.border = THIN
        c_det.alignment = Alignment(horizontal="right")
        if lag == 72:
            c_det.fill = BLUE_FILL

        # Rust: fixed amortized cost (independent of lag)
        c_rust = ws.cell(row=r, column=5, value=f"={ic}!C27")
        c_rust.number_format = USD
        c_rust.border = THIN
        c_rust.alignment = Alignment(horizontal="right")
        if lag == 72:
            c_rust.fill = BLUE_FILL

    spacer(ws, 6 + len(lag_values), 8)

    note_r = 6 + len(lag_values) + 1
    note = ws.cell(row=note_r, column=2,
        value="Blue rows = current detection lag from Incident Cost!C11 (default: 72 hrs).")
    note.font = ITALIC_GREY
    ws.merge_cells(f"B{note_r}:E{note_r}")

    # --- Table 2: Race Probability Sweep ---
    t2_start = note_r + 3
    ws.cell(row=t2_start, column=7,
        value="Race Window Probability Sweep").font = H2_FONT
    ws.merge_cells(f"G{t2_start}:J{t2_start}")

    tbl_header(ws, t2_start + 1, 7, "Race\nProbability")
    tbl_header(ws, t2_start + 1, 8, "Events/Year")
    tbl_header(ws, t2_start + 1, 9, "Incidents/Year")
    tbl_header(ws, t2_start + 1, 10, "Annual Cost\nNo Protection")

    prob_values = [0.00001, 0.00005, 0.0001, 0.0005, 0.001, 0.005, 0.01, 0.05, 0.10]
    for i, prob in enumerate(prob_values):
        r = t2_start + 2 + i
        c_prob = ws.cell(row=r, column=7, value=prob)
        c_prob.number_format = PCT3
        c_prob.border = THIN
        c_prob.alignment = Alignment(horizontal="center")
        if abs(prob - 0.0001) < 1e-8:
            c_prob.fill = BLUE_FILL

        # Events/year = C5 * C7 * prob
        c_ev = ws.cell(row=r, column=8,
            value=f"={ic}!C5*{ic}!C7*{prob}")
        c_ev.number_format = F1
        c_ev.border = THIN
        c_ev.alignment = Alignment(horizontal="right")
        if abs(prob - 0.0001) < 1e-8:
            c_ev.fill = BLUE_FILL

        # Incidents/year = events * 0.10
        c_inc = ws.cell(row=r, column=9,
            value=f"=H{r}*0.10")
        c_inc.number_format = F1
        c_inc.border = THIN
        c_inc.alignment = Alignment(horizontal="right")
        if abs(prob - 0.0001) < 1e-8:
            c_inc.fill = BLUE_FILL

        # Annual cost no protection
        c_cost = ws.cell(row=r, column=10,
            value=f"=I{r}*({ic}!C13*({ic}!C11+{ic}!C12)+{ic}!C14*({ic}!C11/24))")
        c_cost.number_format = USD
        c_cost.border = THIN
        c_cost.alignment = Alignment(horizontal="right")
        if abs(prob - 0.0001) < 1e-8:
            c_cost.fill = BLUE_FILL

    t2_note_r = t2_start + 2 + len(prob_values) + 1
    note2 = ws.cell(row=t2_note_r, column=7,
        value="Blue rows = current race probability from Incident Cost!C8 (default: 0.0100%).")
    note2.font = ITALIC_GREY
    ws.merge_cells(f"G{t2_note_r}:J{t2_note_r}")

    return ws


# ===========================================================================
# Main
# ===========================================================================
def main():
    output_dir = Path(__file__).parent
    output_path = output_dir / "concurrency-safety-roi-calculator.xlsx"

    wb = openpyxl.Workbook()
    wb.remove(wb.active)   # remove the default empty sheet

    build_start_here(wb)
    build_incident_cost(wb)
    build_lock_strategy(wb)
    build_sensitivity(wb)

    wb.save(output_path)
    print(f"Saved: {output_path}")
    print("Tabs: Start Here, Incident Cost, Lock Strategy, Sensitivity")


if __name__ == "__main__":
    main()
