"""CSE341 term project slide deck (editable PPTX)."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT") or HERE
CH = os.path.join(HERE, "charts")
REPO = os.environ.get("REPO_DIR") or os.path.abspath(os.path.join(HERE, "..", ".."))
DOCS = f"{REPO}/docs"

INK = RGBColor(0x14, 0x16, 0x1A)
BODY = RGBColor(0x2A, 0x2F, 0x36)
MUTED = RGBColor(0x5C, 0x64, 0x70)
HAIR = RGBColor(0xDF, 0xE3, 0xE9)
ACCENT = RGBColor(0x1F, 0x4F, 0xD8)
SOFT = RGBColor(0xEE, 0xF2, 0xFF)
PAPER = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x0E, 0x14, 0x24)
PALE = RGBColor(0xB9, 0xC4, 0xDA)
GREEN = RGBColor(0x0F, 0x7A, 0x5A)
AMBER = RGBColor(0xA3, 0x5A, 0x12)
RED = RGBColor(0xB3, 0x26, 0x1E)

W, H = 13.333, 7.5
FONT = "Arial"

prs = Presentation()
prs.slide_width = Inches(W)
prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]


def tb(slide, x, y, w, h, text, size=14, color=BODY, bold=False, align=PP_ALIGN.LEFT,
       leading=1.25, anchor=MSO_ANCHOR.TOP, font=FONT, space_after=0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = text.split("\n") if isinstance(text, str) else text
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = leading
        p.space_after = Pt(space_after)
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = font
    return box


def rule(slide, x, y, w, color=HAIR, thick=0.75):
    ln = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Pt(thick))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()
    ln.shadow.inherit = False
    return ln


def block(slide, x, y, w, h, fill=PAPER, line=HAIR):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.04
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(0.75)
    sh.shadow.inherit = False
    return sh


def slide_base(eyebrow, title, number):
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(H))
    bg.fill.solid()
    bg.fill.fore_color.rgb = PAPER
    bg.line.fill.background()
    bg.shadow.inherit = False
    tb(s, 0.85, 0.62, 10, 0.3, eyebrow.upper(), size=10.5, color=ACCENT, bold=True)
    tb(s, 0.85, 0.95, 11.4, 0.7, title, size=30, color=INK, bold=True)
    rule(s, 0.85, 1.72, 11.6)
    rule(s, 0.85, 7.0, 11.6, HAIR, 0.5)
    tb(s, 0.85, 7.12, 8, 0.25, "CSE341 Term Project  \u00b7  Testing a Banking System", size=9, color=MUTED)
    tb(s, 11.0, 7.12, 1.4, 0.25, str(number), size=9, color=MUTED, align=PP_ALIGN.RIGHT)
    return s


def table(slide, x, y, w, rows, col_w, size=11, head_size=10, row_h=0.34, head_fill=SOFT):
    n_r, n_c = len(rows), len(rows[0])
    shape = slide.shapes.add_table(n_r, n_c, Inches(x), Inches(y), Inches(w), Inches(row_h * n_r))
    tbl = shape.table
    total = sum(col_w)
    for i, cw in enumerate(col_w):
        tbl.columns[i].width = Emu(int(Inches(w) * cw / total))
    for r, row in enumerate(rows):
        tbl.rows[r].height = Inches(row_h)
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.06)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = head_fill if r == 0 else (PAPER if r % 2 else RGBColor(0xF7, 0xF8, 0xFA))
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = str(val)
            run.font.size = Pt(head_size if r == 0 else size)
            run.font.bold = (r == 0)
            run.font.color.rgb = MUTED if r == 0 else BODY
            run.font.name = FONT
    return tbl

# ---------------------------------------------------------------- 1 title
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(H))
bg.fill.solid(); bg.fill.fore_color.rgb = DARK; bg.line.fill.background(); bg.shadow.inherit = False
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(0.16))
band.fill.solid(); band.fill.fore_color.rgb = ACCENT; band.line.fill.background(); band.shadow.inherit = False
tb(s, 0.9, 0.95, 11, 0.3, "AIN SHAMS UNIVERSITY  \u00b7  FACULTY OF ENGINEERING", size=11, color=RGBColor(0x8F,0xA8,0xEC), bold=True)
tb(s, 0.9, 1.3, 11.6, 0.3, "CSE341 / CSE338 / CSE225  \u00b7  SOFTWARE TESTING, VALIDATION AND VERIFICATION  \u00b7  FALL 2026",
   size=10.5, color=RGBColor(0x8F,0xA8,0xEC))
tb(s, 0.9, 1.95, 11.6, 1.0, "Testing a Banking System", size=48, color=PAPER, bold=True)
tb(s, 0.9, 3.05, 10.6, 1.0,
   "Black-box, white-box, UI, state-based, mutation, TDD and integration testing\nof a provided Java banking component and its web front end",
   size=15, color=PALE, leading=1.35)
metrics = [("160", "tests, all passing"), ("100%", "branch coverage"), ("100%", "mutation score"), ("17", "defects documented")]
x = 0.9
for big, small in metrics:
    tb(s, x, 4.35, 2.6, 0.6, big, size=30, color=PAPER, bold=True)
    tb(s, x, 4.95, 2.6, 0.3, small, size=10.5, color=RGBColor(0x93,0xA3,0xBF))
    x += 2.95
rule(s, 0.9, 5.6, 11.6, RGBColor(0x2A,0x35,0x50), 0.75)
tb(s, 0.9, 5.8, 6.4, 0.9,
   "Instructor: Dr. Islam El-Maddah\nYahia Ahmed Kamal (24P0037)  \u00b7  Youssef Ahmed (24P0360)",
   size=11, color=PALE, leading=1.4)
tb(s, 7.6, 5.8, 4.9, 0.9,
   "github.com/Yahia-F21/-Banking-System\n29 December 2026  \u00b7  due 31 December 2026",
   size=11, color=PALE, align=PP_ALIGN.RIGHT, leading=1.4)

# ---------------------------------------------------------------- 2 brief
s = slide_base("The brief", "What the project is graded on", 2)
rows = [["Component", "Weight", "What it asks for"],
        ["Black-box and white-box", "15%", "EP and BVA tables; control flow graphs, V(G), branch coverage"],
        ["UI testing", "15%", "Input validation and UX checks; bug list with screenshots"],
        ["State-based testing", "20%", "Transition matrix, illegal transitions, state-dependent actions"],
        ["TDD implementation", "25%", "A new feature built test-first: plan, stub, implementation"],
        ["Mutation testing", "10%", "Tasks 1\u20134: suite, \u22656 mutants, kill table, mutation score"],
        ["Documentation", "15%", "Report, presentation, artefacts"]]
table(s, 0.85, 2.05, 7.6, rows, [3.0, 1.0, 4.4], size=11.5, row_h=0.52)
block(s, 8.75, 2.05, 3.7, 3.6, SOFT, None)
tb(s, 9.05, 2.3, 3.1, 0.3, "THE SYSTEM UNDER TEST", size=10, color=ACCENT, bold=True)
tb(s, 9.05, 2.65, 3.1, 2.9,
   "Four Java classes supplied by the course, plus three static pages that reimplement the same rules in JavaScript.\n\n"
   "One rule held throughout: the supplied source stays unmodified, so every technique is measured against the same baseline.",
   size=11, color=BODY, leading=1.35)
tb(s, 0.85, 6.1, 11.6, 0.5, "Due Friday 1 January 2027, 12:00 AM \u2014 that is, submitted by the end of Thursday 31 December 2026.",
   size=12, color=MUTED)

# ---------------------------------------------------------------- 3 team
s = slide_base("Team", "Three members, all in the core work", 3)
cards = [("Member A", "Youssef Ahmed \u00b7 24P0360", "Requirements and interface tester",
          "Black-box: EP, BVA\nWhite-box: CFG, branches\nUI testing and bug list", "30% + 5% docs"),
         ("Member B", "Yahia Ahmed Kamal \u00b7 24P0037", "State and mutation tester",
          "State-based: matrix, lifecycle\nMutation Tasks 1\u20134\nExecutable defect suite", "30% + 5% docs"),
         ("Member C", "Youssef Ahmed \u00b7 24P0360", "TDD and integration lead",
          "Credit-score feature, test-first\nIntegration and stub tests\nFinal report and slides", "25% + 5% docs")]
x = 0.85
for name, who, role, work, marks in cards:
    block(s, x, 2.0, 3.7, 4.2)
    tb(s, x + 0.3, 2.25, 3.1, 0.3, name.upper(), size=10.5, color=ACCENT, bold=True)
    tb(s, x + 0.3, 2.6, 3.2, 0.3, who, size=10.5, color=MUTED)
    tb(s, x + 0.3, 3.0, 3.1, 0.4, role, size=14.5, color=INK, bold=True)
    tb(s, x + 0.3, 3.7, 3.1, 1.5, work, size=11, color=BODY, leading=1.4)
    tb(s, x + 0.3, 5.6, 3.1, 0.3, marks, size=10.5, color=MUTED)
    x += 3.95
tb(s, 0.85, 6.45, 11.6, 0.4, "Documentation is split by who built what, 4/4/7, so nobody is the writer of someone else's work.",
   size=11.5, color=MUTED)

# ---------------------------------------------------------------- 4 strategy
s = slide_base("Approach", "Seven techniques, in order of how much they know about the code", 4)
layers = [("1", "Black-box", "EP and BVA from the requirements", "BlackBoxTest \u00b7 39"),
          ("2", "White-box", "CFG, V(G), every independent path", "WhiteBoxTest \u00b7 40"),
          ("3", "State-based", "Transition matrix, illegal transitions", "StateBasedTest \u00b7 18"),
          ("4", "Mutation", "8 mutants, kill table, score", "AccountTest + MutationExecution \u00b7 21"),
          ("5", "TDD", "The credit-score feature, test-first", "CreditScoreServiceTest \u00b7 8"),
          ("6", "Integration", "Controller + service + account; stubs and drivers", "BankingIntegration + TopDownBottomUp \u00b7 10"),
          ("7", "UI", "Selenium against the real pages in Chrome", "UiTest \u00b7 24")]
y = 1.98
for num, name, what, suite in layers:
    block(s, 0.85, y, 11.6, 0.6, PAPER, HAIR)
    tb(s, 1.05, y + 0.14, 0.4, 0.3, num, size=13, color=ACCENT, bold=True)
    tb(s, 1.55, y + 0.13, 2.2, 0.3, name, size=13, color=INK, bold=True)
    tb(s, 3.8, y + 0.16, 5.3, 0.3, what, size=11, color=BODY)
    tb(s, 9.3, y + 0.16, 3.0, 0.3, suite, size=10, color=MUTED, align=PP_ALIGN.RIGHT)
    y += 0.68

# ---------------------------------------------------------------- 5 the run
s = slide_base("Results", "The run: 160 tests, no failures", 5)
vals = [("160", "tests in the default run"), ("0", "failures or errors"), ("27.5 s", "wall clock, 14.7 s of it Selenium"),
        ("21", "defect tests that fail on purpose")]
x = 0.85
for big, small in vals:
    block(s, x, 2.0, 2.8, 1.35, SOFT, None)
    tb(s, x + 0.25, 2.16, 2.3, 0.5, big, size=26, color=INK, bold=True)
    tb(s, x + 0.25, 2.75, 2.4, 0.5, small, size=10, color=MUTED, leading=1.2)
    x += 2.95
tb(s, 0.85, 3.65, 6.3, 0.3, "TESTS PER SUITE", size=10, color=ACCENT, bold=True)
s.shapes.add_picture(f"{CH}/tests_by_suite.png", Inches(0.85), Inches(3.95), width=Inches(6.3))
block(s, 7.55, 3.65, 4.9, 2.9, PAPER, HAIR)
tb(s, 7.8, 3.85, 4.4, 0.3, "ENVIRONMENT", size=10, color=ACCENT, bold=True)
tb(s, 7.8, 4.2, 4.4, 2.2,
   "Temurin JDK 17.0.21.1\nMaven Wrapper 3.9.9\nGoogle Chrome 159, headless, Linux x86-64\n\n"
   "test-run.log records the run of 29 Dec 02:55; reproduced from a clean clone the same day at 08:17 with the same result.",
   size=10.5, color=BODY, leading=1.35)

# ---------------------------------------------------------------- 6 black-box
s = slide_base("Section A", "Black-box: the rules, and where the code breaks them", 6)
tb(s, 0.85, 2.0, 5.6, 0.3, "EQUIVALENCE PARTITIONING AND BOUNDARY VALUES", size=10, color=ACCENT, bold=True)
tb(s, 0.85, 2.35, 5.6, 1.2,
   "37 deposit, withdrawal and transfer cases, plus 19 boundary probes at 0, at the balance and at the $1,000 limit. "
   "Each class of input once; each boundary from both sides.",
   size=11.5, color=BODY, leading=1.35)
rows = [["Found", "Requirement broken"],
        ["DEF-1", "Unverified accounts can deposit, withdraw and transfer"],
        ["DEF-2", "An Unverified account can receive a transfer"],
        ["DEF-3", "The daily limit is only a per-transfer limit"],
        ["DEF-4", "NaN is accepted as an amount; the balance becomes NaN"]]
table(s, 0.85, 3.75, 5.6, rows, [0.9, 4.7], size=11, row_h=0.5)
block(s, 6.85, 2.0, 5.6, 4.4, SOFT, None)
tb(s, 7.15, 2.25, 5.0, 0.3, "WHY IT MATTERS", size=10, color=ACCENT, bold=True)
tb(s, 7.15, 2.6, 5.0, 3.6,
   "Every one of those four defects passes a test suite that only uses well-behaved numbers.\n\n"
   "The NaN case is the clearest: amount <= 0 is false for NaN, so the guard never fires and the balance becomes "
   "permanently unreadable. A boundary test at 0 does not catch it; a test at \u201cnot a number\u201d does.",
   size=11.5, color=BODY, leading=1.4)

# ---------------------------------------------------------------- 7 white-box
s = slide_base("Section B", "White-box: what the code does, path by path", 7)
s.shapes.add_picture(f"{DOCS}/cfg/processor.png", Inches(0.85), Inches(1.95), height=Inches(4.85))
tb(s, 5.5, 2.0, 6.9, 0.3, "CONTROL FLOW GRAPHS AND CYCLOMATIC COMPLEXITY", size=10, color=ACCENT, bold=True)
rows = [["Method", "V(G)", "Tests"],
        ["Account.deposit", "3", "3"],
        ["Account.withdraw", "5", "5"],
        ["TransactionProcessor", "7", "7 + 5 boundary"],
        ["AccountService.findAccount (loop)", "3", "4"],
        ["Account.transfer", "8", "8"],
        ["ClientController (3 handlers)", "9", "8"]]
table(s, 5.5, 2.35, 6.95, rows, [4.3, 0.9, 1.7], size=11, row_h=0.4)
tb(s, 5.5, 5.55, 6.95, 1.1,
   "What it found: TransactionProcessor accepts a Suspended account up to 100 (DEF-6), ignores its balance "
   "parameter entirely, and never checks the 300\u2013850 credit-score range (DEF-7).",
   size=11.5, color=BODY, leading=1.35)

# ---------------------------------------------------------------- 8 coverage
s = slide_base("Section H", "Coverage: 100% of branches, 99.0% of lines", 8)
rows = [["Class", "Instructions", "Branches", "Lines"],
        ["Account", "100%", "100%", "36/36"],
        ["AccountService", "100%", "100%", "15/15"],
        ["ClientController", "100%", "100%", "20/20"],
        ["CreditScoreService", "100%", "100%", "16/16"],
        ["TransactionProcessor", "91.7%", "100%", "9/10"],
        ["Total", "99.2%", "100%", "96/97"]]
table(s, 0.85, 2.05, 5.2, rows, [2.4, 1.2, 1.0, 1.0], size=11, row_h=0.42)
tb(s, 0.85, 5.2, 5.2, 1.3,
   "The one uncovered line is TransactionProcessor's default constructor: the class holds one static method, so "
   "nothing instantiates it.",
   size=11, color=BODY, leading=1.35)
s.shapes.add_picture(f"{CH}/coverage_by_class.png", Inches(6.4), Inches(2.15), width=Inches(6.1))
tb(s, 6.4, 5.15, 6.1, 1.2,
   "JaCoCo 0.8.13, attached to the same run that produced the 160 passing tests.\n\n"
   "The export committed in docs/coverage/ shows 83% of branches: it is Member A's earlier 103-test run, before the "
   "state-based and TDD suites were merged. Section 12 of the report explains the difference.",
   size=10.5, color=MUTED, leading=1.3)

# ---------------------------------------------------------------- 9 state
s = slide_base("Section D", "State-based: the account is a machine, not a function", 9)
s.shapes.add_picture(f"{CH}/state_machine.png", Inches(0.85), Inches(1.9), width=Inches(5.85))
rows = [["Found", "What the code does"],
        ["DEFECT-01", "deposit() omits the Suspended check: a suspended account can receive money"],
        ["DEFECT-02", "No money method checks for Unverified: it can deposit, withdraw, transfer"],
        ["DEFECT-03", "transfer() checks only a Closed target, then calls deposit()"]]
table(s, 0.85, 4.6, 6.4, rows, [1.4, 5.2], size=10.5, row_h=0.56)
block(s, 7.75, 2.0, 4.7, 4.3, SOFT, None)
tb(s, 8.0, 2.25, 4.2, 0.3, "THE QUESTION THE BRIEF ASKS", size=10, color=ACCENT, bold=True)
tb(s, 8.0, 2.6, 4.2, 3.5,
   "What happens if a Suspended account tries a transaction?\n\n"
   "Withdraw and transfer are refused, and both balances stay put; the account is read-only until an Appeal "
   "restores it.\n\n"
   "Deposit is not refused \u2014 and that is the defect no input-based test would find, because it depends on the "
   "state the account is in, not on the value passed in.",
   size=11, color=BODY, leading=1.35)

# ---------------------------------------------------------------- 10 mutation
s = slide_base("Section E", "Mutation: would the suite notice a wrong operator?", 10)
rows = [["Mutant", "Change", "Killed by"],
        ["M1", "deposit: amount <= 0 becomes < 0", "MT03"],
        ["M2", "deposit: Closed check removed", "MT07"],
        ["M3", "deposit: += becomes -=", "MT01"],
        ["M4", "withdraw: > becomes >=", "MT09"],
        ["M5", "withdraw: Suspended check removed", "MT06"],
        ["M6", "withdraw: -= becomes +=", "MT02"],
        ["M7", "withdraw: Closed check removed", "MT08"],
        ["M8", "withdraw: amount > balance becomes balance < amount", "equivalent"]]
table(s, 0.85, 2.0, 7.3, rows, [1.0, 4.9, 1.4], size=11, row_h=0.44)
block(s, 8.6, 2.0, 3.85, 2.5, SOFT, None)
tb(s, 8.85, 2.2, 3.4, 0.3, "MUTATION SCORE", size=10, color=ACCENT, bold=True)
tb(s, 8.85, 2.55, 3.4, 0.6, "100%", size=34, color=INK, bold=True)
tb(s, 8.85, 3.35, 3.4, 1.0, "7 killed \u00b7 0 survived \u00b7 1 equivalent\n100 \u00d7 7 / (8 \u2212 1)", size=11, color=BODY, leading=1.3)
tb(s, 0.85, 6.35, 11.6, 0.5,
   "M8 is equivalent rather than surviving: the two expressions are identical for every finite pair, so no test can tell them apart.",
   size=11, color=MUTED)

# ---------------------------------------------------------------- 11 TDD
s = slide_base("Section F", "TDD: the Client Credit Score Check, built test-first", 11)
steps = [("RED", "The stub", "isEligible returns false, getDecisionMessage returns an empty string. All eight tests fail \u2014 which proves they assert something."),
         ("GREEN", "The smallest implementation", "Range check that throws, status check that refuses, the 500 / 600 split. The tests decide when the code is done."),
         ("REFACTOR", "Remove the duplication", "checkScoreRange(int) extracted and called from both methods. Behaviour unchanged, tests stay green without edits.")]
x = 0.85
for tag, head, body in steps:
    block(s, x, 2.0, 3.7, 2.9, PAPER, HAIR)
    tb(s, x + 0.28, 2.2, 3.1, 0.3, tag, size=10.5, color=ACCENT, bold=True)
    tb(s, x + 0.28, 2.55, 3.1, 0.4, head, size=14, color=INK, bold=True)
    tb(s, x + 0.28, 3.05, 3.1, 1.6, body, size=11, color=BODY, leading=1.35)
    x += 3.95
rows = [["Rule", "Decision"],
        ["Score below 300 or above 850", "IllegalArgumentException"],
        ["Account Suspended or Closed", "refused: \u201cAccount is not active.\u201d"],
        ["Amount up to 500", "approved"],
        ["Above 500 with score below 600", "refused: below threshold"],
        ["Above 500 with score 600+", "approved"]]
table(s, 0.85, 5.1, 11.6, rows, [5.2, 6.4], size=10.5, row_h=0.28)

# ---------------------------------------------------------------- 12 integration
s = slide_base("Section G", "Integration: the messages the user actually sees", 12)
tb(s, 0.85, 2.0, 6.2, 0.3, "SIX FLOWS, EXACT STRINGS", size=10, color=ACCENT, bold=True)
tb(s, 0.85, 2.35, 6.2, 3.4,
   "Real AccountService and real ClientController over four real accounts: deposit, deposit guards, withdrawal "
   "(success, suspended, overdraft), transfer within the limit, transfer over the limit and to a missing account, "
   "and missing accounts for deposit and withdrawal.\n\n"
   "Top-down against AccountServiceStub, then bottom-up from Account through the service to the controller: four "
   "tests, two flows, both directions.",
   size=11.5, color=BODY, leading=1.4)
block(s, 7.45, 2.0, 5.0, 3.6, RGBColor(0xFD, 0xF4, 0xE8), None)
tb(s, 7.7, 2.2, 4.5, 0.3, "ONE HONEST NOTE", size=10, color=AMBER, bold=True)
tb(s, 7.7, 2.55, 4.5, 2.9,
   "pom.xml declares Mockito 5.14.2 and the README calls it \u201cservice mocking for integration testing\u201d, but the "
   "tests use a hand-written AccountServiceStub \u2014 no test imports Mockito.\n\n"
   "The flows are sound; the dependency claim is ahead of the code. Either remove the dependency or rewrite one flow "
   "with mock() and verify().",
   size=11, color=BODY, leading=1.35)

# ---------------------------------------------------------------- 13 UI
s = slide_base("Section C", "UI testing: a second implementation of the same rules", 13)
s.shapes.add_picture(f"{DOCS}/screenshots/UB-3.png", Inches(0.85), Inches(2.0), width=Inches(4.9))
tb(s, 0.85, 5.75, 4.9, 0.6, "UB-3: two transfers of 600 both succeed; the balance falls to $3,800 against a $1,000 daily limit.",
   size=9.5, color=MUTED, leading=1.25)
rows = [["Bug", "Sev", "Issue"],
        ["UB-1", "High", "A client can open the admin page"],
        ["UB-2", "High", "Infinity accepted as an amount"],
        ["UB-3", "High", "Daily limit never checked"],
        ["UB-4", "High", "Unverified account receives a transfer"],
        ["UB-5", "Med", "Too many decimals accepted"],
        ["UB-6", "Med", "Transfer to the same account"],
        ["UB-7", "Med", "Stale success message"],
        ["UB-8", "Med", "Audit log lost on refresh"],
        ["UB-9", "Low", "Receiver sees no incoming transfer"],
        ["UB-10", "Med", "Close without confirmation"]]
table(s, 6.1, 2.0, 6.35, rows, [1.1, 0.7, 4.6], size=10.5, row_h=0.4)
tb(s, 6.1, 6.5, 6.35, 0.4, "24 Selenium tests pass; 10 defect tests fail on purpose, each saving its screenshot.",
   size=10, color=MUTED)

# ---------------------------------------------------------------- 14 defects
s = slide_base("Findings", "Seventeen defects, each one reproduced by a failing test", 14)
groups = [("7", "code defects", "5 high, 1 medium, 1 low", "One per test in CodeDefectsTest"),
          ("10", "UI bugs", "4 high, 5 medium, 1 low", "One per test in UiDefectsTest, with screenshot"),
          ("3", "shared root causes", "DEF-1, DEF-2, DEF-6", "Status checks repeated by hand in each method")]
x = 0.85
for big, label, sev, note in groups:
    block(s, x, 2.0, 3.7, 1.9, SOFT, None)
    tb(s, x + 0.28, 2.15, 3.1, 0.6, big, size=30, color=INK, bold=True)
    tb(s, x + 0.28, 2.75, 3.1, 0.3, label, size=12, color=INK, bold=True)
    tb(s, x + 0.28, 3.05, 3.1, 0.7, sev + "\n" + note, size=9.5, color=MUTED, leading=1.25)
    x += 3.95
tb(s, 0.85, 4.2, 11.6, 0.3, "THE FOUR THAT MATTER MOST", size=10, color=ACCENT, bold=True)
items = ["An Unverified account can move money \u2014 the initial state is never checked (DEF-1, DEF-2).",
         "The daily transfer limit is enforced per transfer, not per day (DEF-3, UB-3).",
         "A client can open the administrator page (UB-1): the page never checks the role against the account.",
         "Typing Infinity destroys the stored balance (UB-2, DEF-4): every comparison with NaN is false."]
y = 4.55
for it in items:
    tb(s, 0.85, y, 0.2, 0.3, "\u2022", size=12, color=ACCENT, bold=True)
    tb(s, 1.15, y, 11.2, 0.4, it, size=11.5, color=BODY)
    y += 0.55

# ---------------------------------------------------------------- 15 limits
s = slide_base("Limits", "What this proves, and what it does not", 15)
left = ["The supplied code is not fixed. Every defect is documented and reproduced; none is repaired, because one baseline had to hold across seven techniques.",
        "100% branch coverage sits next to seven real defects. That is the report's most useful lesson, not an embarrassment.",
        "The mutation score measures the mutants we wrote: eight by hand. PITest is configured and would generate a fairer set."]
right = ["Can a Suspended account deposit? The brief says \u201cview only\u201d; its GUI guidelines lock only withdrawal and transfer. Section A follows the guidelines, Section D follows the state table, and the disagreement is left visible.",
         "Two state diagrams in the brief do not agree with each other or with the transition table. The tests follow the table.",
         "The UI tests run against file:// pages in headless Chrome: page logic, not a deployed server."]
tb(s, 0.85, 2.0, 5.6, 0.3, "LIMITS OF THE EVIDENCE", size=10, color=ACCENT, bold=True)
y = 2.4
for it in left:
    tb(s, 0.85, y, 5.6, 1.3, it, size=11, color=BODY, leading=1.35)
    y += 1.45
tb(s, 6.9, 2.0, 5.6, 0.3, "TWO READINGS THE BRIEF ALLOWS", size=10, color=ACCENT, bold=True)
y = 2.4
for it in right:
    tb(s, 6.9, y, 5.6, 1.4, it, size=11, color=BODY, leading=1.35)
    y += 1.55

# ---------------------------------------------------------------- 16 close
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(H))
bg.fill.solid(); bg.fill.fore_color.rgb = DARK; bg.line.fill.background(); bg.shadow.inherit = False
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(0.16))
band.fill.solid(); band.fill.fore_color.rgb = ACCENT; band.line.fill.background(); band.shadow.inherit = False
tb(s, 0.9, 1.55, 11.5, 0.9, "Seven techniques, one executable defect list.", size=34, color=PAPER, bold=True)
tb(s, 0.9, 2.6, 10.8, 1.4,
   "Every claim in the defect list is a test that fails today and passes the day the defect is fixed. The project can be "
   "handed to whoever maintains the banking component next, and they will know what is wrong, where, and how to prove it is fixed.",
   size=14, color=PALE, leading=1.4)
tb(s, 0.9, 4.5, 6.2, 0.3, "REPOSITORY", size=10, color=RGBColor(0x8F,0xA8,0xEC), bold=True)
tb(s, 0.9, 4.85, 6.6, 0.8, "github.com/Yahia-F21/-Banking-System\ncommit ffe68b5  \u00b7  public", size=12, color=PAPER, leading=1.4)
tb(s, 7.6, 4.5, 4.9, 0.3, "TO RUN IT", size=10, color=RGBColor(0x8F,0xA8,0xEC), bold=True)
tb(s, 7.6, 4.85, 4.9, 1.2, "./mvnw test            \u2192 160 tests + coverage\n./mvnw test -Pdefects  \u2192 21 failing on purpose",
   size=11.5, color=PALE, leading=1.5)
tb(s, 0.9, 6.55, 11.5, 0.4, "Yahia Ahmed Kamal (24P0037)  \u00b7  Youssef Ahmed (24P0360)  \u00b7  Dr. Islam El-Maddah  \u00b7  Fall 2026",
   size=10.5, color=RGBColor(0x93,0xA3,0xBF))

prs.save(f"{OUT}/CSE341_Term_Project_Slides.pptx")
print("slides", len(prs.slides.__iter__.__self__._sldIdLst))
