"""Builds the CSE341 term project combined final report PDF."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, NextPageTemplate, CondPageBreak
from reportlab.platypus.tableofcontents import TableOfContents

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.environ.get("REPO_DIR") or os.path.abspath(os.path.join(HERE, "..", ".."))
BUILD = HERE
OUT = os.environ.get("OUT") or HERE
CH = os.path.join(HERE, "charts")
os.makedirs(OUT, exist_ok=True)

register_fonts()
S = styles()
COUNTS = make_charts(CH, f"{REPO_DIR}/target/site/jacoco/jacoco.csv", f"{REPO_DIR}/test-run.log")

STATE = {"section": ""}


class Doc(BaseDocTemplate):
    def __init__(self, path, **kw):
        BaseDocTemplate.__init__(self, path, pagesize=A4,
                                 leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                                 topMargin=MARGIN_T, bottomMargin=MARGIN_B,
                                 title="Testing a Banking System - CSE341 Term Project",
                                 author="Yahia Ahmed Kamal (24P0037) and Youssef Ahmed (24P0360)",
                                 subject="CSE341 Software Testing, Validation and Verification - Fall 2026",
                                 **kw)
        frame = Frame(MARGIN_L, MARGIN_B, CONTENT_W - 0.8, PAGE_H - MARGIN_T - MARGIN_B,
                      id="body", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.entries = []
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame], onPage=self.cover),
            PageTemplate(id="body", frames=[frame], onPageEnd=self.chrome),
        ])

    # ---- page 1
    def cover(self, canv, doc):
        canv.saveState()
        canv.setFillColor(colors.HexColor("#0E1424"))
        canv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        canv.setFillColor(ACCENT)
        canv.rect(0, PAGE_H - 8 * mm, PAGE_W, 8 * mm, stroke=0, fill=1)

        x = MARGIN_L
        canv.setFillColor(colors.HexColor("#8FA8EC"))
        canv.setFont("LibSans-B", 8.4)
        canv.drawString(x, PAGE_H - 34 * mm, "AIN SHAMS UNIVERSITY  \u00b7  FACULTY OF ENGINEERING")
        canv.drawString(x, PAGE_H - 40 * mm, "CSE341 / CSE338 / CSE225  \u00b7  SOFTWARE TESTING, VALIDATION AND VERIFICATION  \u00b7  FALL 2026")

        canv.setFillColor(colors.white)
        canv.setFont("LibSerif-B", 40)
        canv.drawString(x, PAGE_H - 66 * mm, "Testing a Banking System")
        canv.setFillColor(colors.HexColor("#B9C4DA"))
        canv.setFont("LibSans", 12.5)
        txt = canv.beginText(x, PAGE_H - 78 * mm)
        txt.setLeading(17)
        for line in ["Black-box, white-box, UI, state-based, mutation, TDD and",
                     "integration testing of a provided Java banking component",
                     "and its web front end"]:
            txt.textLine(line)
        canv.drawText(txt)

        # result strip
        y = PAGE_H - 116 * mm
        canv.setFillColor(colors.HexColor("#182238"))
        canv.roundRect(x, y, CONTENT_W, 26 * mm, 3 * mm, stroke=0, fill=1)
        metrics = [("160", "automated tests, all passing"), ("100%", "branch coverage"),
                   ("100%", "mutation score"), ("17", "defects documented")]
        w = CONTENT_W / len(metrics)
        for i, (big, small) in enumerate(metrics):
            cx = x + i * w + 8 * mm
            canv.setFillColor(colors.white)
            canv.setFont("LibSans-B", 20)
            canv.drawString(cx, y + 15 * mm, big)
            canv.setFillColor(colors.HexColor("#93A3BF"))
            canv.setFont("LibSans", 7.6)
            canv.drawString(cx, y + 8 * mm, small)
            if i:
                canv.setStrokeColor(colors.HexColor("#2A3550"))
                canv.setLineWidth(0.8)
                canv.line(x + i * w, y + 5 * mm, x + i * w, y + 21 * mm)

        # team block
        ty = PAGE_H - 152 * mm
        canv.setFillColor(colors.HexColor("#8FA8EC"))
        canv.setFont("LibSans-B", 7.6)
        canv.drawString(x, ty + 16 * mm, "TEAM AND CONTRIBUTIONS")
        rows = [("Member A", "Black-box, white-box and UI testing", "Youssef Ahmed (24P0360)"),
                ("Member B", "State-based and mutation testing", "Yahia Ahmed Kamal (24P0037)"),
                ("Member C", "TDD feature, integration, final report and slides", "Youssef Ahmed (24P0360)")]
        for i, (m, scope, who) in enumerate(rows):
            yy = ty + 8 * mm - i * 10 * mm
            canv.setFillColor(colors.white)
            canv.setFont("LibSans-B", 9)
            canv.drawString(x, yy, m)
            canv.setFillColor(colors.HexColor("#B9C4DA"))
            canv.setFont("LibSans", 9)
            canv.drawString(x + 22 * mm, yy, scope)
            canv.setFillColor(colors.HexColor("#8FA8EC"))
            canv.setFont("LibSans", 8.6)
            canv.drawRightString(PAGE_W - MARGIN_R, yy, who)

        # footer meta
        canv.setStrokeColor(colors.HexColor("#2A3550"))
        canv.setLineWidth(0.7)
        canv.line(x, 42 * mm, PAGE_W - MARGIN_R, 42 * mm)
        canv.setFillColor(colors.HexColor("#93A3BF"))
        canv.setFont("LibSans", 8)
        canv.drawString(x, 35 * mm, "Instructor: Dr. Islam El-Maddah")
        canv.drawString(x, 30 * mm, "Repository: " + REPO + "  (commit ffe68b5)")
        canv.drawString(x, 25 * mm, "Submission deadline: Thursday 31 December 2026, 11:59 PM")
        canv.drawRightString(PAGE_W - MARGIN_R, 35 * mm, "29 December 2026")
        canv.setFillColor(colors.HexColor("#5D6B87"))
        canv.setFont("LibSans", 7.2)
        canv.drawRightString(PAGE_W - MARGIN_R, 30 * mm, "Compiled from the team repository")
        canv.restoreState()

    # ---- pages 2..n
    def chrome(self, canv, doc):
        canv.saveState()
        canv.setStrokeColor(HAIR)
        canv.setLineWidth(0.6)
        canv.line(MARGIN_L, PAGE_H - 15 * mm, PAGE_W - MARGIN_R, PAGE_H - 15 * mm)
        canv.setFillColor(MUTED)
        canv.setFont("LibSans", 7)
        canv.drawString(MARGIN_L, PAGE_H - 13 * mm, COURSE_LINE + "  \u00b7  Term project")
        canv.drawRightString(PAGE_W - MARGIN_R, PAGE_H - 13 * mm,
                             "Contents" if doc.page == 2 else STATE["section"])
        canv.line(MARGIN_L, 14 * mm, PAGE_W - MARGIN_R, 14 * mm)
        canv.setFont("LibSans", 7)
        canv.drawString(MARGIN_L, 10.5 * mm, REPO)
        canv.drawRightString(PAGE_W - MARGIN_R, 10.5 * mm, str(doc.page))
        canv.restoreState()

    def afterFlowable(self, flowable):
        lvl = getattr(flowable, "_toc_level", None)
        if lvl is None:
            return
        text = flowable._toc_text
        self.entries.append((lvl, text, self.page))
        if lvl == 0:
            STATE["section"] = text

# ------------------------------------------------------------------ story
story = [NextPageTemplate("body"), PageBreak()]

SLOT_INDEX = len(story) + 2
story += [Paragraph("Contents", S["tocH"]), Spacer(1, 4), Spacer(1, 330),
          Spacer(1, 10),
          P("<b>About this document.</b> This is the team's final report, assembled from the "
            "repository at commit <font face='LibMono' size='8'>ffe68b5</font>. Member A's and Member B's "
            "written sections are reproduced and edited for one voice; Member C's section (the TDD "
            "feature and integration testing), the coverage chapter and the consolidated defect list "
            "were written from the code, the test suites and the run logs in the same repository. Every "
            "number in this report comes from a run or a file that is in the repository; nothing is "
            "estimated.", "caption"),
          PageBreak()]

# =========================================================== 1
story += [h1("01", "The brief, and where each deliverable is"),
          P("The project is the Software Testing, Validation and Verification term project for Fall 2026, "
            "set in the course's Project section as <i>Term Project Testing \u2013 Fall 2026</i> and opened as "
            "the assignment <i>term project 2026 Fall</i>, due <b>Friday 1 January 2027 at 12:00 AM</b> "
            "(that is, submitted by the end of Thursday 31 December 2026). The brief sets one system under "
            "test, a simplified banking component with a web front end, and asks for a portfolio of test "
            "techniques applied to it, each reported as test-case documents, with a coverage export, a UI "
            "bug list, a TDD narrative and a final presentation.", "lead"),
          P("The graded components and their weights are below. Section numbers in the last column point "
            "to where this report answers each one."),
          make_table([
              ["Graded component", "Weight", "What it asks for", "Answered in"],
              ["Black-box and white-box testing", "15%", "Equivalence partitioning and boundary value tables; control flow graphs, cyclomatic complexity, branch coverage, unit tests", "\u00a705, \u00a706"],
              ["UI testing", "15%", "Input validation and UX checks on the pages; Selenium or manual checklists; bug list with screenshots", "\u00a707"],
              ["State-based testing", "20%", "State transition matrix, legal and illegal transitions, state-dependent actions", "\u00a708"],
              ["TDD implementation", "25%", "A new feature built test-first: test plan, expected behaviour, stub, then full implementation", "\u00a710"],
              ["Mutation testing", "10%", "Tasks 1\u20134: baseline suite, at least six mutants, kill table, mutation score", "\u00a709"],
              ["Documentation and creativity", "15%", "This report, the presentation, and the artefacts listed below", "all"],
          ], widths=[122, 34, 250, 75], caption="Table 1. Graded components, weights and where this report answers them."),
          Spacer(1, 6),
          h2("Required artefacts and where they are"),
          make_table([
              ["Artefact the brief asks for", "In this report", "In the repository"],
              ["Test case documents (EP, BVA, white-box paths, state, mutation)", "\u00a705\u2013\u00a709", "JUnit suites in <font face='LibMono' size='7.5'>src/test/java/banking/</font>"],
              ["Code coverage report (PDF or text export)", "\u00a712", "<font face='LibMono' size='7.5'>docs/coverage/</font> (PDF, CSV, TXT, HTML)"],
              ["UI bug list with screenshots", "\u00a707.4, \u00a713", "<font face='LibMono' size='7.5'>docs/screenshots/UB-1..10.png</font>"],
              ["TDD summary narrative", "\u00a710", "<font face='LibMono' size='7.5'>CreditScoreService.java</font>, <font face='LibMono' size='7.5'>CreditScoreServiceTest.java</font>"],
              ["Final presentation", "separate deck", "slides delivered with this report"],
          ], widths=[190, 78, 213], caption="Table 2. Brief artefacts mapped to the report and the repository."),
          ]

# =========================================================== 2
story += [PageBreak(), h1("02", "Executive summary"),
          P("The team tested a simplified banking system supplied by the course: four Java classes "
            "(<font face='LibMono' size='8'>Account</font>, <font face='LibMono' size='8'>AccountService</font>, "
            "<font face='LibMono' size='8'>ClientController</font>, <font face='LibMono' size='8'>TransactionProcessor</font>) "
            "and three static web pages that mirror the same rules in JavaScript. The supplied code was kept "
            "unmodified throughout, so that every technique is measured against the same baseline. Where a "
            "test disagreed with a requirement, the disagreement is reported as a defect rather than quietly "
            "fixed in the source.", "lead"),
          P("<b>Result.</b> The suite runs green: <b>160 automated tests, no failures</b>, in about 30 seconds on "
            "a clean clone. A second profile holds <b>21 tests that fail on purpose</b>, one per requirement the "
            "system breaks. Coverage on the merged code is <b>100% of branches and 99.0% of lines</b>; the only "
            "uncovered line is a default constructor that nothing calls. The hand-written mutation suite kills "
            "seven of seven non-equivalent mutants, for a mutation score of <b>100%</b>."),
          P("<b>What the testing found.</b> Seventeen defects, each reproduced by a named failing test: seven in the "
            "Java code and ten in the pages. Four of them matter more than the rest:"),
          ] + bullets([
              "<b>An Unverified account can move money.</b> <font face='LibMono' size='8'>deposit</font>, <font face='LibMono' size='8'>withdraw</font> and <font face='LibMono' size='8'>transfer</font> never check for the initial <i>Unverified</i> state, so an account that was never verified can deposit, withdraw and send funds (DEF-1, DEF-2).",
              "<b>The daily transfer limit is enforced per transfer, not per day.</b> Two transfers of 600 from the same account both succeed against a stated $1,000 daily limit (DEF-3).",
              "<b>A client can open the administrator page.</b> The login page never checks whether the chosen role is allowed for that account, so ACC-1001 reaches the admin dashboard (UB-1).",
              "<b>Typing <i>Infinity</i> as an amount destroys the balance.</b> The page accepts the word, reports success, and leaves the stored balance unreadable after a refresh (UB-2).",
          ]) + [
          P("The more useful finding is methodological. The techniques disagree with each other in exactly the "
            "places a single technique would hide. Black-box tests pass on cases the code cannot handle "
            "(<i>NaN</i>); white-box tests pass on behaviour the requirement forbids (a Suspended account "
            "accepted by <font face='LibMono' size='8'>TransactionProcessor</font>); state-based testing is the only "
            "technique that catches the missing <i>Unverified</i> guard, because it is the only one that asks what "
            "state the account is in. Section 14 records the two places where the brief's own wording left the "
            "team a choice, and which reading each section took."),
          Spacer(1, 4),
          make_table([
              ["Metric", "Value", "Where it comes from"],
              ["Automated tests in the default run", "160 passing, 0 failures", "<font face='LibMono' size='7.5'>test-run.log</font>; re-run 29 Dec 2026"],
              ["Defect tests that fail on purpose", "21 (11 code, 10 UI)", "<font face='LibMono' size='7.5'>mvn test -Pdefects</font>"],
              ["Instruction coverage", "99.2% (384 of 387)", "JaCoCo 0.8.13, merged code"],
              ["Branch coverage", "100% (87 of 87)", "JaCoCo 0.8.13, merged code"],
              ["Line coverage", "99.0% (96 of 97)", "JaCoCo 0.8.13, merged code"],
              ["Mutation score", "100% (7 killed, 0 survived, 1 equivalent)", "<font face='LibMono' size='7.5'>MutationExecutionTest</font>"],
              ["Defects documented", "7 code, 10 UI", "\u00a713"],
              ["Wall-clock run time", "27.5 s (14.7 s of it Selenium)", "<font face='LibMono' size='7.5'>test-run.log</font>"],
          ], widths=[150, 180, 151], caption="Table 3. Results at a glance."),
          ]

# =========================================================== 3
story += [PageBreak(), h1("03", "System under test and the team split"),
          P("The system under test is small on purpose, which is what makes it possible to test it from seven "
            "different angles and compare what each angle sees. Four classes carry the business rules; three "
            "static pages carry a JavaScript copy of the same rules for the user interface."),
          make_table([
              ["Component", "What it holds", "Role in the project"],
              ["<font face='LibMono' size='7.5'>Account</font>", "<font face='LibMono' size='7.5'>deposit</font>, <font face='LibMono' size='7.5'>withdraw</font>, <font face='LibMono' size='7.5'>transfer</font>, <font face='LibMono' size='7.5'>updateStatus</font>, balance and status state", "Black-box, white-box, state-based and mutation target"],
              ["<font face='LibMono' size='7.5'>AccountService</font>", "Account lookup in a list, deposit and withdrawal by account number", "Loop testing, integration"],
              ["<font face='LibMono' size='7.5'>ClientController</font>", "Turns GUI actions into service calls and user messages; holds the $1,000 transfer limit", "White-box, integration, message contracts"],
              ["<font face='LibMono' size='7.5'>TransactionProcessor</font>", "One static method, four nested conditions on amount, status and credit score", "White-box path testing, TDD neighbour"],
              ["<font face='LibMono' size='7.5'>gui/login.html</font>, <font face='LibMono' size='7.5'>dashboard.html</font>, <font face='LibMono' size='7.5'>admin.html</font>", "Client-side validation, account dashboard, admin actions; data in <font face='LibMono' size='7.5'>localStorage</font>", "UI testing (Selenium) and the UI bug list"],
              ["<font face='LibMono' size='7.5'>CreditScoreService</font>", "Added by the team for the TDD task: eligibility and decision message from a credit score", "TDD feature"],
          ], widths=[120, 230, 131], caption="Table 4. Components under test."),
          Spacer(1, 4),
          P("One rule governed all the work: <b>the supplied source in <font face='LibMono' size='8'>src/main/java/banking/</font> "
            "stays unmodified.</b> Mutants live in the test source tree, defect expectations live in tests that are "
            "excluded from the normal run, and the original combined source package is kept in "
            "<font face='LibMono' size='8'>docs/reference/</font> for reference only. This keeps one baseline for every "
            "technique, and it means a defect stays visible instead of being patched away."),
          h2("How the work was divided"),
          make_table([
              ["Member", "Owns", "Marks exposure"],
              ["Member A \u2014 requirements and interface tester", "Black-box (equivalence partitioning, boundary value analysis), white-box (control flow graphs, branch coverage), UI testing and the UI bug list", "30% + 5% documentation"],
              ["Member B \u2014 state and mutation tester", "State-based testing (transition matrix, lifecycle paths, illegal transitions), mutation testing Tasks 1\u20134", "30% + 5% documentation"],
              ["Member C \u2014 TDD and integration lead", "The credit-score feature built test-first, integration testing, the final report and the slides", "25% + 5% documentation"],
          ], widths=[120, 290, 71], caption="Table 5. Split of the graded work, as recorded in the repository README."),
          P("Documentation is divided by who built what rather than given to one writer, so no member is the "
            "secretary of the project. The repository history shows the same split in practice: Member A's "
            "black-box, white-box and UI suites and Member C's TDD and integration suites were merged through "
            "two pull requests, and Member B's state and mutation work arrived with the Maven setup."),
          ]

# =========================================================== 4
story += [PageBreak(), h1("04", "Strategy and the verified run"),
          P("Seven techniques were applied in order of increasing knowledge of the code, so that each one could "
            "be judged on what it saw that the previous one did not. The tests are ordinary JUnit 5 tests; the "
            "only special machinery is Selenium for the pages, JaCoCo for coverage and a small hand-written "
            "mutation runner."),
          make_table([
              ["Layer", "Technique", "What it answers", "Suite"],
              ["1", "Black-box: equivalence partitioning, boundary value analysis", "Does the system meet the stated rules for any input?", "<font face='LibMono' size='7.5'>BlackBoxTest</font> (39)"],
              ["2", "White-box: control flow graphs, cyclomatic complexity, path and branch coverage", "Does every path through the code behave as the code says it should?", "<font face='LibMono' size='7.5'>WhiteBoxTest</font> (40)"],
              ["3", "State-based: transition matrix, lifecycle, illegal transitions", "Does behaviour depend on the account's state, and are illegal transitions refused?", "<font face='LibMono' size='7.5'>StateBasedTest</font> (18)"],
              ["4", "Mutation: six-plus hand-written mutants, kill table, mutation score", "Would the suite notice if the code were subtly wrong?", "<font face='LibMono' size='7.5'>AccountTest</font> (11) + <font face='LibMono' size='7.5'>MutationExecutionTest</font> (10)"],
              ["5", "TDD: the credit-score feature", "Can a new requirement be driven out by tests, one red step at a time?", "<font face='LibMono' size='7.5'>CreditScoreServiceTest</font> (8)"],
              ["6", "Integration: controller, service and account together; stubs and drivers", "Do the units work together, and are the message contracts right?", "<font face='LibMono' size='7.5'>BankingIntegrationTest</font> (6), <font face='LibMono' size='7.5'>TopDownBottomUpTest</font> (4)"],
              ["7", "UI: Selenium against the real pages in Chrome", "Do the pages validate input and keep the state they claim to keep?", "<font face='LibMono' size='7.5'>UiTest</font> (24) + <font face='LibMono' size='7.5'>UiDefectsTest</font> (10)"],
          ], widths=[24, 168, 165, 124], caption="Table 6. The seven layers and what each one is for."),
          Spacer(1, 6),
          h2("The run"),
          P("The numbers in this report come from a run on <b>29 December 2026, 02:55</b> (the log kept in the "
            "repository) and were reproduced from a clean clone on the same day at 08:17. Environment: Temurin "
            "JDK 17.0.21.1, Maven Wrapper 3.9.9, Google Chrome 159 in headless mode on Linux x86-64. The suite "
            "finished in 27.5 s, of which 14.7 s is the Selenium class actually driving Chrome."),
          make_table([
              ["Test class", "Tests", "Result"],
              ["<font face='LibMono' size='7.5'>WhiteBoxTest</font>", "40", "pass"],
              ["<font face='LibMono' size='7.5'>BlackBoxTest</font>", "39", "pass"],
              ["<font face='LibMono' size='7.5'>UiTest</font> (Selenium)", "24", "pass"],
              ["<font face='LibMono' size='7.5'>StateBasedTest</font> (5 nested classes)", "18", "pass"],
              ["<font face='LibMono' size='7.5'>AccountTest</font> (mutation baseline)", "11", "pass"],
              ["<font face='LibMono' size='7.5'>MutationExecutionTest</font>", "10", "pass"],
              ["<font face='LibMono' size='7.5'>CreditScoreServiceTest</font> (TDD)", "8", "pass"],
              ["<font face='LibMono' size='7.5'>BankingIntegrationTest</font>", "6", "pass"],
              ["<font face='LibMono' size='7.5'>TopDownBottomUpTest</font>", "4", "pass"],
              ["<b>Total</b>", "<b>160</b>", "<b>0 failures, 0 errors, BUILD SUCCESS</b>"],
          ], widths=[300, 60, 121], caption="Table 7. The default run, from test-run.log."),
          Spacer(1, 4),
          P("Two test classes are tagged <font face='LibMono' size='8'>defect</font> and excluded from the default run, "
            "because they fail on purpose: <font face='LibMono' size='8'>CodeDefectsTest</font> (11 tests, one per code "
            "defect) and <font face='LibMono' size='8'>UiDefectsTest</font> (10 tests, one per UI bug, each of which "
            "also saves its screenshot). Run with <font face='LibMono' size='8'>./mvnw test -Pdefects</font> they "
            "produce 21 failures and nothing else, which is the point: the defect list is executable, not a "
            "list of opinions."),
          figure(f"{CH}/tests_by_suite.png", 330, "Figure 1. Tests per suite in the default run (160 in total)."),
          h2("Reproducing it"),
          P("<font face='LibMono' size='8'>./mvnw test</font> runs the suite and writes the coverage report to "
            "<font face='LibMono' size='8'>target/site/jacoco/index.html</font>. "
            "<font face='LibMono' size='8'>./mvnw test -Pdefects</font> runs only the tests that demonstrate the "
            "defects. <font face='LibMono' size='8'>./mvnw test -Dtest=BlackBoxTest</font> runs one suite. The UI "
            "tests need Chrome installed; they open the pages from the repository with <font face='LibMono' size='8'>file://</font> "
            "and reset <font face='LibMono' size='8'>localStorage</font> before each test so every run starts from the "
            "same demo data."),
          h2("What the run does and does not prove"),
          P("It proves that all seven layers execute and agree: 160 tests across nine classes, no failure, in "
            "27.5 s. It also proves that the defect list is real. Under <font face='LibMono' size='8'>-Pdefects</font> "
            "the only failures are the 21 tests written to fail, which means every entry in \u00a713 can be "
            "reproduced on demand rather than taken on trust."),
          P("It does not prove that the code is correct. A green run says only that no assertion fired: the UI "
            "suite drives three pages in one browser, not every control on them, and timings and screenshots "
            "depend on the machine. Coverage in \u00a712 measures which lines and branches ran, not whether a "
            "wrong line would have been caught. That second question is what the defect suite and the manual "
            "mutants in \u00a711 are for, and it is why this report never treats a coverage figure as a grade on "
            "its own."),
          P("Commands to reproduce each number, and the path to every artefact used here, are in Appendices A "
            "and B. The console output of the default run is kept in the repository as "
            "<font face='LibMono' size='8'>test-run.log</font>."),
          ]

# =========================================================== 5
story += [PageBreak(), h1("05", "Section A \u2014 Black-box testing"),
          P("Black-box tests are written from the requirements alone. The rules used here come from the brief: "
            "amounts must be positive, a withdrawal cannot exceed the balance, a transfer cannot exceed the "
            "$1,000 limit, an account that is Closed may not transact, and an account's status governs what it "
            "may do. Each class of input is represented once, and every boundary is probed from both sides. A row "
            "marked <b>Fail</b> is a defect; its DEF number is explained in \u00a713."),
          h2("Equivalence partitioning: deposit"),
          make_table([
              ["ID", "Class", "Precondition", "Input", "Expected", "Actual", "Result"],
              ["EP-D1", "Valid amount", "Verified, 1000", "deposit(100)", "true, 1100", "true, 1100", "Pass"],
              ["EP-D2", "Negative amount", "Verified, 1000", "deposit(-100)", "false, 1000", "false, 1000", "Pass"],
              ["EP-D3", "Zero", "Verified, 1000", "deposit(0)", "false, 1000", "false, 1000", "Pass"],
              ["EP-D4", "Closed account", "Closed, 1000", "deposit(100)", "false, 1000", "false, 1000", "Pass"],
              ["EP-D5", "Suspended account", "Suspended, 1000", "deposit(100)", "true, 1100", "true, 1100", "Pass"],
              ["DEF-1a", "Unverified account", "Unverified, 1000", "deposit(100)", "false", "true", "<b>Fail</b>"],
              ["DEF-4a", "Not a number", "Verified, 1000", "deposit(NaN)", "false", "true", "<b>Fail</b>"],
          ], widths=[44, 78, 78, 76, 70, 70, 45], caption="Table 8. Equivalence classes for deposit."),
          Spacer(1, 3),
          h2("Equivalence partitioning: withdraw and transfer"),
          make_table([
              ["ID", "Class", "Precondition", "Input", "Expected", "Actual", "Result"],
              ["EP-W1", "Valid amount", "Verified, 1000", "withdraw(50)", "true, 950", "true, 950", "Pass"],
              ["EP-W2", "More than balance", "Verified, 100", "withdraw(500)", "false, 100", "false, 100", "Pass"],
              ["EP-W3", "Negative amount", "Verified, 1000", "withdraw(-50)", "false, 1000", "false, 1000", "Pass"],
              ["EP-W4", "Zero", "Verified, 1000", "withdraw(0)", "false, 1000", "false, 1000", "Pass"],
              ["EP-W5", "Suspended account", "Suspended, 1000", "withdraw(50)", "false, 1000", "false, 1000", "Pass"],
              ["EP-W6", "Closed account", "Closed, 1000", "withdraw(50)", "false, 1000", "false, 1000", "Pass"],
              ["DEF-1b", "Unverified account", "Unverified, 1000", "withdraw(100)", "false", "true", "<b>Fail</b>"],
              ["DEF-4b", "Not a number", "Verified, 1000", "withdraw(NaN)", "false", "true", "<b>Fail</b>"],
              ["EP-T1", "Valid transfer", "Verified, 1000", "300 to 200", "true, 700 / 500", "true, 700 / 500", "Pass"],
              ["EP-T2", "Negative amount", "Verified, 1000", "-300", "false", "false", "Pass"],
              ["EP-T3", "Zero", "Verified, 1000", "0", "false", "false", "Pass"],
              ["EP-T4", "More than balance", "Verified, 100", "500", "false", "false", "Pass"],
              ["EP-T5", "More than the limit", "Verified, 5000", "1500", "false", "false", "Pass"],
              ["EP-T6", "Suspended source", "Suspended, 1000", "300", "false", "false", "Pass"],
              ["EP-T7", "Closed source", "Closed, 1000", "300", "false", "false", "Pass"],
              ["EP-T8", "Closed target", "Verified, 1000", "300 to Closed", "false", "false", "Pass"],
              ["EP-T9", "Missing target", "Verified, 1000", "300, null", "false", "false", "Pass"],
              ["DEF-1c", "Unverified source", "Unverified, 1000", "100", "false", "true", "<b>Fail</b>"],
              ["DEF-2", "Unverified target", "Verified, 1000", "100 to Unverified", "false", "true", "<b>Fail</b>"],
              ["DEF-3", "Over the limit in one day", "Verified, 5000", "600, then 600", "second refused", "both succeed", "<b>Fail</b>"],
          ], widths=[44, 84, 78, 82, 66, 70, 37], caption="Table 9. Equivalence classes for withdrawal and transfer (target account starts at 200)."),
          Spacer(1, 3),
          h2("Boundary value analysis"),
          make_table([
              ["ID", "Boundary", "Input", "Expected", "Actual", "Result"],
              ["BVA-D1", "Just below 0", "-0.01", "false, 1000", "false, 1000", "Pass"],
              ["BVA-D2", "At 0", "0", "false, 1000", "false, 1000", "Pass"],
              ["BVA-D3", "Just above 0", "0.01", "true, 1000.01", "true, 1000.01", "Pass"],
              ["BVA-W1", "Just below 0", "-0.01", "false, 1000", "false, 1000", "Pass"],
              ["BVA-W2", "At 0", "0", "false, 1000", "false, 1000", "Pass"],
              ["BVA-W3", "Just above 0", "0.01", "true, 999.99", "true, 999.99", "Pass"],
              ["BVA-W4", "Balance \u2212 1", "999", "true, 1", "true, 1", "Pass"],
              ["BVA-W5", "Equal to balance", "1000", "true, 0", "true, 0", "Pass"],
              ["BVA-W6", "0.01 over balance", "1000.01", "false, 1000", "false, 1000", "Pass"],
              ["BVA-W7", "Balance + 1", "1001", "false, 1000", "false, 1000", "Pass"],
              ["BVA-T1", "At 0", "0 (balance 5000)", "false", "false", "Pass"],
              ["BVA-T2", "Just above 0", "0.01", "true", "true", "Pass"],
              ["BVA-T3", "Limit \u2212 1", "999", "true", "true", "Pass"],
              ["BVA-T4", "Equal to limit", "1000", "true", "true", "Pass"],
              ["BVA-T5", "0.01 over limit", "1000.01", "false", "false", "Pass"],
              ["BVA-T6", "Limit + 1", "1001", "false", "false", "Pass"],
              ["BVA-T7", "Balance \u2212 1", "499 (balance 500)", "true", "true", "Pass"],
              ["BVA-T8", "Equal to balance", "500", "true", "true", "Pass"],
              ["BVA-T9", "Balance + 1", "501", "false", "false", "Pass"],
          ], widths=[56, 112, 96, 76, 76, 45], caption="Table 10. Boundaries at 0, at the balance and at the $1,000 transfer limit."),
          Spacer(1, 3),
          P("<b>What black-box testing found.</b> Four defects, all of them invisible to a test suite that only "
            "uses well-behaved numbers: the missing <i>Unverified</i> guard on all three money operations (DEF-1), "
            "the same gap on the receiving side of a transfer (DEF-2), a daily limit that is only ever a per-transfer "
            "limit (DEF-3), and an amount check that lets <i>NaN</i> through, because every comparison with <i>NaN</i> "
            "is false (DEF-4). The last one is the clearest argument for testing outside the happy path: "
            "<font face='LibMono' size='8'>amount &lt;= 0</font> is false for <i>NaN</i>, so the guard never fires and "
            "the balance becomes <i>NaN</i> permanently."),
          ]

# =========================================================== 6
story += [PageBreak(), h1("06", "Section B \u2014 White-box testing"),
          P("White-box tests are derived from the code. For each method a control flow graph is drawn, its "
            "cyclomatic complexity V(G) is computed as the number of simple conditions plus one, and every "
            "independent path gets one test. Because each simple condition is its own decision node, the number of "
            "tests equals the number of paths, and branch coverage of the method is complete by construction."),
          figure(f"{REPO_DIR}/docs/cfg/deposit.png", 205,
                 "Figure 2. Control flow graph for Account.deposit(); V(G) = 3, three independent paths, three tests."),
          figure(f"{REPO_DIR}/docs/cfg/withdraw.png", 245,
                 "Figure 3. Control flow graph for Account.withdraw(); V(G) = 5, five independent paths, five tests."),
          figure(f"{REPO_DIR}/docs/cfg/processor.png", 330,
                 "Figure 4. Control flow graph for TransactionProcessor.validateTransactionMetrics(); V(G) = 7, seven paths plus five boundary variants."),
          figure(f"{REPO_DIR}/docs/cfg/findAccount.png", 300,
                 "Figure 5. Control flow graph for AccountService.findAccount(), the only loop in the supplied code."),
          h2("Path coverage"),
          make_table([
              ["Method", "V(G)", "Tests", "Paths covered"],
              ["<font face='LibMono' size='7.5'>Account.deposit</font>", "3", "WB-D1\u2026D3", "Closed true; amount \u2264 0 true; both false"],
              ["<font face='LibMono' size='7.5'>Account.withdraw</font>", "5", "WB-W1\u2026W5", "Closed; Suspended; amount \u2264 0; amount &gt; balance; success"],
              ["<font face='LibMono' size='7.5'>validateTransactionMetrics</font>", "7", "WB-P1\u2026P7", "Closed; amount \u2264 0; Suspended &gt; 100; low score &gt; 500; success (twice, by status and by score)"],
              ["<font face='LibMono' size='7.5'>AccountService.findAccount</font>", "3", "WB-L1\u2026L4", "Loop 0, 1 (found), 1 (not found), 3 iterations"],
              ["<font face='LibMono' size='7.5'>Account.transfer</font>", "8", "WB-T1\u2026T8", "Each of seven conditions true once, then all false"],
              ["<font face='LibMono' size='7.5'>ClientController</font> (all three handlers)", "9", "WB-C1\u2026C8", "Success and failure message of each handler"],
          ], widths=[200, 34, 76, 171], caption="Table 11. Cyclomatic complexity and path coverage per method."),
          Spacer(1, 4),
          P("<b>What white-box testing found.</b> Two things that requirements-based tests could not see. First, "
            "<font face='LibMono' size='8'>TransactionProcessor</font> accepts a Suspended account for any amount up to "
            "100 (path WB-P4): the condition is <font face='LibMono' size='8'>status.equals(\"Suspended\") &amp;&amp; amount &gt; 100</font>, "
            "which is a white-box pass and a requirement failure (DEF-6). Second, the method's <font face='LibMono' size='8'>balance</font> "
            "parameter is never read, so an amount larger than the balance is accepted, and a credit score of 299 or "
            "851 is accepted without the range exception the brief requires (DEF-7)."),
          P("This is the honest limitation of path testing and the reason the report keeps both sections: a test "
            "that asserts what the code does will always pass. The value of the white-box section is that it makes "
            "the code's actual decision structure visible, so the disagreements with the requirements can be named "
            "precisely instead of appearing as a vague suspicion."),
          ]

# =========================================================== 7
story += [PageBreak(), h1("07", "Section C \u2014 UI testing"),
          P("The three pages are static HTML with a JavaScript copy of the account rules; they never call the Java "
            "code. That makes them a second implementation of the same requirements, and it is why they get their "
            "own section: a bug in the page is a real bug even when every Java test passes. The tests drive Chrome "
            "through Selenium, so the same tables can be used as a manual checklist by hand."),
          h2("What the tests check"),
          make_table([
              ["Area", "Checks", "Result"],
              ["Login page (UI-L1\u2026L8)", "Blank client ID; format ACC-XXXX across five malformed IDs; password shorter than 4, longer than 8, non-alphanumeric; role not chosen; client login; administrator login", "8 pass"],
              ["Client dashboard (UI-D1\u2026D12)", "Status label and enabled buttons per state; empty, alphabetic, negative and zero amounts; deposit, withdraw, overdraft; transfer within and over the limit; blocked transfer on a suspended account; statement after a deposit", "12 pass"],
              ["Admin dashboard (UI-A1\u2026A4)", "Only legal actions enabled per state; suspend changes the label and writes an audit line; an appeal from Closed is refused; a suspend is seen by a client page open in another tab", "4 pass"],
          ], widths=[130, 300, 51], caption="Table 12. UI test coverage (24 Selenium tests)."),
          Spacer(1, 4),
          P("The validation rules on the pages are worth naming because they are where the interesting bugs are: "
            "the client ID must match <font face='LibMono' size='8'>ACC-</font> plus four characters, the password must be 4 to 8 "
            "alphanumeric characters, an amount must be numeric and positive, and the transfer target must exist and "
            "not be Closed. Every one of those rules is implemented in JavaScript in the page, so every one of them "
            "is a candidate for a client-side bypass."),
          h2("UI bug list"),
          P("Ten bugs, each reproduced by a failing test in <font face='LibMono' size='8'>UiDefectsTest</font> that also saves the "
            "screenshot below. All ten are still open in the code as submitted, by the same rule that keeps the "
            "supplied source unmodified."),
          make_table([
              ["ID", "Severity", "Bug", "Steps and observed result", "Fix"],
              ["UB-1", "High", "A client can open the admin page", "Log in as ACC-1001 and choose Administrator. The admin dashboard opens; the login page never checks who is an administrator.", "Keep a list of administrator IDs and check the role against it"],
              ["UB-2", "High", "The word <i>Infinity</i> is accepted as an amount", "Deposit <i>Infinity</i>. The page reports \u201cDeposit successful\u201d; after a refresh the balance is empty.", "Accept digits and one decimal point only"],
              ["UB-3", "High", "The daily limit is not checked", "Two transfers of 600 from ACC-1005 both succeed; the balance falls from $5000 to $3800. Same root cause as DEF-3.", "Keep a per-day transferred total in storage and check it"],
              ["UB-4", "High", "An Unverified account can receive a transfer", "Transfer 100 to ACC-1004 (Unverified). The page reports success. Same root cause as DEF-2.", "Check the target status, not only the source"],
              ["UB-5", "Medium", "Too many decimals are accepted", "Deposit 10.555. The balance becomes $1010.55; money is created and destroyed by rounding.", "Round to two decimals before applying"],
              ["UB-6", "Medium", "A client can transfer to the same account", "Transfer 100 from ACC-1001 to ACC-1001. The page says \u201cTransfer successful\u201d and nothing moved.", "Reject source equal to target"],
              ["UB-7", "Medium", "An old success message stays", "Deposit 100, then click Transfer with no target. The error and \u201cDeposit successful\u201d appear together.", "Clear the message area before each action"],
              ["UB-8", "Medium", "The audit log is lost on refresh", "Suspend an account, then refresh the admin page. The log is empty.", "Persist the log in <font face='LibMono' size='7.5'>localStorage</font> like the accounts"],
              ["UB-9", "Low", "The receiver does not see an incoming transfer", "ACC-1005 receives 100; View Statement says \u201cNo transactions yet\u201d.", "Write a transaction line on both accounts"],
              ["UB-10", "Medium", "Close has no confirmation", "One click closes an account, and Closed cannot be undone.", "Ask for confirmation on the admin action"],
          ], widths=[38, 42, 108, 210, 83], caption="Table 13. UI bug list: 4 high, 5 medium, 1 low."),
          Spacer(1, 6),
          h2("Evidence"),
          figure(f"{REPO_DIR}/docs/screenshots/UB-1.png", 400,
                 "Figure 6. UB-1. ACC-1001 is a client account, but the administrator dashboard is open."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-2.png", 400,
                 "Figure 7. UB-2. After depositing <i>Infinity</i> and refreshing, the balance and status are empty."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-3.png", 400,
                 "Figure 8. UB-3. Two transfers of 600 from ACC-1005 succeed; the balance is $3800.00."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-4.png", 400,
                 "Figure 9. UB-4. The transfer into the Unverified account ACC-1004 is reported as successful."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-5.png", 400,
                 "Figure 10. UB-5. A deposit of 10.555 is accepted and the balance becomes $1010.55."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-6.png", 400,
                 "Figure 11. UB-6. A transfer from ACC-1001 to itself is reported as successful."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-7.png", 400,
                 "Figure 12. UB-7. The error and the previous success message are shown together."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-8.png", 400,
                 "Figure 13. UB-8. ACC-1001 is Suspended, but the audit log is empty after a refresh."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-9.png", 400,
                 "Figure 14. UB-9. ACC-1005 received 100, but its statement is empty."),
          figure(f"{REPO_DIR}/docs/screenshots/UB-10.png", 400,
                 "Figure 15. UB-10. One click closed ACC-1001, with no confirmation."),
          ]

# =========================================================== 8
story += [PageBreak(), h1("08", "Section D \u2014 State-based testing"),
          P("An account is not a function of its inputs alone; it is a machine with four states, and the same call "
            "is legal or illegal depending on which state the account is in. The model below is the one used by the "
            "tests. <font face='LibMono' size='8'>Account.updateStatus(trigger)</font> implements four triggers: "
            "<i>Verify</i>, <i>Violation</i>, <i>AdminAction</i> and <i>Appeal</i>."),
          figure(f"{CH}/state_machine.png", 420,
                 "Figure 16. Account lifecycle. Closed is terminal; a Suspended account is view-only apart from an Appeal."),
          h2("Transition matrix"),
          make_table([
              ["Current state", "Verify", "Violation", "AdminAction", "Appeal", "Money operations"],
              ["Unverified", "Verified", "ignored", "Closed", "ignored", "should be refused \u2014 <b>is allowed</b>"],
              ["Verified", "ignored", "Suspended", "Closed", "ignored", "allowed within the rules"],
              ["Suspended", "ignored", "ignored", "Closed", "Verified", "withdraw and transfer refused; <b>deposit allowed</b>"],
              ["Closed", "ignored", "ignored", "ignored", "ignored", "refused"],
          ], widths=[78, 62, 62, 74, 62, 143], caption="Table 14. Every state crossed with every event and action."),
          Spacer(1, 3),
          h2("Scenarios and results"),
          make_table([
              ["ID", "Precondition", "Action", "Expected", "Result"],
              ["ST01", "Unverified, 500", "updateStatus(\"Verify\")", "Verified", "Pass"],
              ["ST02", "Verified, 1000", "updateStatus(\"Violation\")", "Suspended", "Pass"],
              ["ST03", "Verified, 1000", "updateStatus(\"AdminAction\")", "Closed", "Pass"],
              ["ST04", "Suspended, 1000", "updateStatus(\"Appeal\")", "Verified", "Pass"],
              ["ST05", "Suspended, 1000", "updateStatus(\"AdminAction\")", "Closed", "Pass"],
              ["ST06", "Unverified, 0", "updateStatus(\"AdminAction\")", "Closed", "Pass"],
              ["ST07", "Unverified", "Violation, Appeal, unknown trigger", "stays Unverified", "Pass"],
              ["ST08", "Verified", "Verify, Appeal, unknown trigger", "stays Verified", "Pass"],
              ["ST09", "Suspended", "Verify, Violation, unknown trigger", "stays Suspended", "Pass"],
              ["ST10", "Closed", "every trigger", "stays Closed", "Pass"],
              ["ST11", "Verified, 1500", "deposit 500, withdraw 300, transfer 1000, four invalid transfers", "valid operations succeed, invalid refused", "Pass"],
              ["ST12", "Suspended, 1000", "withdraw 100, transfer 100", "both false, balance unchanged, getters work", "Pass"],
              ["ST13", "Closed, 1000", "deposit, withdraw, transfer", "all false, balance unchanged", "Pass"],
              ["ST14", "Unverified, 500", "full lifecycle path with operations between transitions", "status Closed, balance 500, Appeal ignored", "Pass"],
              ["ST15", "Unverified, 300", "Verify \u2192 Violation \u2192 AdminAction \u2192 Appeal \u2192 withdraw", "Closed, withdraw refused", "Pass"],
          ], widths=[38, 96, 196, 106, 45], caption="Table 15. State-based scenarios (StateBasedTest, 18 tests including nested classes)."),
          Spacer(1, 4),
          h2("What happens when a Suspended account tries a transaction"),
          P("<b>Withdraw and transfer are refused</b> immediately and neither balance changes; the account stays "
            "Suspended and read-only until an <i>Appeal</i> restores it. <b>Deposit is not refused.</b> "
            "<font face='LibMono' size='8'>Account.deposit</font> checks only for <i>Closed</i> and for a non-positive amount, so "
            "depositing 100 into a Suspended account returns true and the balance rises from 1000 to 1100 (DEFECT-01)."),
          h2("Defects found in the supplied Account class"),
          make_table([
              ["ID", "Requirement", "What the code does", "Test"],
              ["DEFECT-01", "Suspended means view-only", "<font face='LibMono' size='7.5'>deposit()</font> omits the Suspended check, so a suspended account can receive money", "StateBasedTest"],
              ["DEFECT-02", "Unverified permits no deposits or withdrawals", "None of the three money methods checks for Unverified", "StateBasedTest"],
              ["DEFECT-03", "A transfer must not land in a Suspended account", "<font face='LibMono' size='7.5'>transfer()</font> checks only the Closed target, then calls <font face='LibMono' size='7.5'>deposit()</font>, which succeeds on Suspended", "StateBasedTest"],
          ], widths=[58, 132, 232, 59], caption="Table 16. The three state-related defects, each reproduced by a failing test."),
          ]

# =========================================================== 9
story += [PageBreak(), h1("09", "Section E \u2014 Mutation testing"),
          P("Mutation testing asks a different question from coverage: not <i>was this line run</i> but <i>would "
            "the suite notice if this line were wrong</i>. Eight mutants were written by hand, one small syntactic "
            "change each, kept in <font face='LibMono' size='8'>src/test/java/banking/mutants/</font> so the supplied source "
            "stays untouched. Task 1 is the baseline suite, Task 2 the mutants, Task 3 the kill table, Task 4 the score."),
          h2("Task 1 \u2014 baseline suite"),
          P("<font face='LibMono' size='8'>AccountTest</font> holds 11 tests against the unmodified "
            "<font face='LibMono' size='8'>Account</font>: valid deposit and withdraw, zero and negative amounts, overdraft, "
            "exact-balance withdrawal, Suspended and Closed accounts, and a balance assertion after every operation. "
            "Combined with the state-based suite it reaches 100% branch and line coverage of <font face='LibMono' size='8'>Account</font>."),
          make_table([
              ["ID", "Precondition", "Input", "Expected", "Result"],
              ["MT01", "Verified, 1000", "deposit(200)", "true, 1200", "Pass"],
              ["MT02", "Verified, 1000", "withdraw(200)", "true, 800", "Pass"],
              ["MT03", "Verified, 1000", "deposit(0)", "false, 1000", "Pass"],
              ["MT04", "Verified, 1000", "deposit(-100)", "false, 1000", "Pass"],
              ["MT05", "Verified, 1000", "withdraw(1500)", "false, 1000", "Pass"],
              ["MT06", "Suspended, 1000", "withdraw(100)", "false, 1000", "Pass"],
              ["MT07", "Closed, 1000", "deposit(100)", "false, 1000", "Pass"],
              ["MT08", "Closed, 1000", "withdraw(100)", "false, 1000", "Pass"],
              ["MT09", "Verified, 1000", "withdraw(1000)", "true, 0", "Pass"],
              ["MT10", "Verified, 1000", "withdraw(0), withdraw(-50)", "false, 1000", "Pass"],
              ["MT11", "Verified, 500", "setStatus(Suspended), withdraw(50)", "false, 500", "Pass"],
          ], widths=[42, 108, 150, 96, 45], caption="Table 17. The baseline suite, Task 1."),
          Spacer(1, 3),
          h2("Task 2 \u2014 the mutants"),
          make_table([
              ["Mutant", "Target", "Change", "Defect it represents", "Killing test"],
              ["M1", "deposit boundary", "<font face='LibMono' size='7'>amount &lt;= 0</font> \u2192 <font face='LibMono' size='7'>amount &lt; 0</font>", "zero-value deposits allowed", "MT03"],
              ["M2", "deposit status", "removes the <i>Closed</i> check", "deposit into a closed account", "MT07"],
              ["M3", "deposit arithmetic", "<font face='LibMono' size='7'>balance += amount</font> \u2192 <font face='LibMono' size='7'>-=</font>", "deposit subtracts", "MT01"],
              ["M4", "withdraw boundary", "<font face='LibMono' size='7'>amount &gt; balance</font> \u2192 <font face='LibMono' size='7'>&gt;=</font>", "exact-balance withdrawal blocked", "MT09"],
              ["M5", "withdraw status", "removes the <i>Suspended</i> check", "withdrawal from a suspended account", "MT06"],
              ["M6", "withdraw arithmetic", "<font face='LibMono' size='7'>balance -= amount</font> \u2192 <font face='LibMono' size='7'>+=</font>", "withdrawal adds money", "MT02"],
              ["M7", "withdraw status", "removes the <i>Closed</i> check", "withdrawal from a closed account", "MT08"],
              ["M8", "withdraw relation", "<font face='LibMono' size='7'>amount &gt; balance</font> \u2192 <font face='LibMono' size='7'>balance &lt; amount</font>", "none: semantically identical", "cannot be killed"],
          ], widths=[42, 92, 150, 130, 57], caption="Table 18. Eight mutants, Task 2 (the brief asks for at least six)."),
          Spacer(1, 3),
          h2("Tasks 3 and 4 \u2014 kill table and score"),
          make_table([
              ["Mutant", "Test", "Original", "Mutant", "Outcome"],
              ["M1", "MT03 deposit(0)", "false, 1000", "true, 1000", "<b>Killed</b>"],
              ["M2", "MT07 deposit on Closed", "false, 1000", "true, 1100", "<b>Killed</b>"],
              ["M3", "MT01 deposit(200)", "true, 1200", "true, 800", "<b>Killed</b>"],
              ["M4", "MT09 withdraw(1000) at balance 1000", "true, 0", "false, 1000", "<b>Killed</b>"],
              ["M5", "MT06 withdraw on Suspended", "false, 1000", "true, 900", "<b>Killed</b>"],
              ["M6", "MT02 withdraw(200)", "true, 800", "true, 1200", "<b>Killed</b>"],
              ["M7", "MT08 withdraw on Closed", "false, 1000", "true, 900", "<b>Killed</b>"],
              ["M8", "MT01\u2013MT10", "all pass", "all pass", "Equivalent"],
          ], widths=[42, 176, 82, 82, 59], caption="Table 19. Kill table, Task 3."),
          Spacer(1, 3),
          P("<b>Score.</b> Seven killed, none survived, one equivalent, so the mutation score is 100 \u00d7 7 / (8 \u2212 1) = "
            "<b>100%</b>. M8 is equivalent rather than surviving: for every finite pair of numbers "
            "<font face='LibMono' size='8'>amount &gt; balance</font> and <font face='LibMono' size='8'>balance &lt; amount</font> evaluate "
            "identically, so no test in the valid domain can tell them apart, and an equivalent mutant is excluded "
            "from the denominator rather than counted as a miss. The honest reading of the 100% is that the suite is "
            "strong on the operators and boundaries that were mutated, not that the code is correct: mutation "
            "testing only measures the mutants a person thought to write. The boundary mutant M4 is the one worth "
            "pointing at, because it is killed by exactly one test (MT09, withdrawing the whole balance) and by "
            "nothing else in the suite."),
          ]

# =========================================================== 10
story += [PageBreak(), h1("10", "Section F \u2014 TDD: the Client Credit Score Check"),
          P("The new feature the brief asks for is a credit-score check applied to a client's request: an amount "
            "should be approved or refused according to the client's score, with a decision message the interface "
            "can show. The feature was built test-first, and the repository keeps the three stages of that work in "
            "one file: the stub, the first implementation, and the refactor, in that order, commented out above the "
            "final class. That is unusual to read and useful to grade, because the red-green-refactor cycle is "
            "visible in the artefact rather than only described."),
          h2("The rules the feature had to meet"),
          make_table([
              ["Rule", "Decision", "Message"],
              ["Score below 300 or above 850", "<font face='LibMono' size='7.5'>IllegalArgumentException</font>", "\u201cInvalid credit score. Score must be between 300 and 850.\u201d"],
              ["Account Suspended or Closed", "refused", "\u201cTransaction denied: Account is not active.\u201d"],
              ["Amount up to 500", "approved", "\u201cTransaction approved.\u201d"],
              ["Amount above 500 and score below 600", "refused", "\u201cTransaction denied: Credit score below 600 threshold for high-value requests.\u201d"],
              ["Amount above 500 and score 600 or more", "approved", "\u201cTransaction approved.\u201d"],
          ], widths=[150, 110, 221], caption="Table 20. Credit-score policy implemented by the feature."),
          h2("Red, green, refactor"),
          P("<b>Red.</b> The first version of <font face='LibMono' size='8'>CreditScoreService</font> is the stub the tests were written "
            "against: <font face='LibMono' size='8'>isEligible</font> returns <font face='LibMono' size='8'>false</font> and "
            "<font face='LibMono' size='8'>getDecisionMessage</font> returns an empty string. All eight tests fail, which is the point "
            "of starting here: the tests describe behaviour that does not exist yet, and their failure proves they "
            "are actually asserting something."),
          P("<b>Green.</b> The second version is the smallest implementation that makes all eight pass: a range check "
            "that throws, a status check that refuses, and the 500 / 600 split. No abstraction, no helper, no "
            "message constants: the tests decide when the code is finished, and at this stage it is."),
          P("<b>Refactor.</b> The final version extracts the duplicated range check into a private "
            "<font face='LibMono' size='8'>checkScoreRange(int)</font>, called from both public methods. The behaviour does not change, "
            "so the tests stay green without being edited, which is the whole test of a refactor. The duplication that "
            "was removed is the kind that becomes a defect later: two copies of a boundary rule drift apart."),
          h2("The tests"),
          make_table([
              ["Test", "Input", "Expected"],
              ["<font face='LibMono' size='7.5'>scoreBelow300ThrowsException</font>", "score 299, 100, Verified", "exception with the exact message"],
              ["<font face='LibMono' size='7.5'>scoreAbove850ThrowsException</font>", "score 851, 100, Verified", "exception with the exact message"],
              ["<font face='LibMono' size='7.5'>suspendedAccountIsRejected</font>", "750, 200, Suspended", "false and the not-active message"],
              ["<font face='LibMono' size='7.5'>closedAccountIsRejected</font>", "800, 100, Closed", "false and the not-active message"],
              ["<font face='LibMono' size='7.5'>amountUpTo500IsApprovedForVerifiedAccount</font>", "550, 500, Verified", "true and the approved message (the boundary is inclusive)"],
              ["<font face='LibMono' size='7.5'>highAmountWithLowScoreIsRejected</font>", "599 and 300, 500.01, Verified", "false and the threshold message"],
              ["<font face='LibMono' size='7.5'>highAmountWithScore600OrMoreIsApproved</font>", "600 with 750, 850 with 1000", "true and the approved message"],
              ["<font face='LibMono' size='7.5'>boundaryScore300IsValidForLowAmount</font>", "300, 250, Verified", "true: 300 is a valid score, not an error"],
          ], widths=[196, 140, 145], caption="Table 21. The eight TDD tests (CreditScoreServiceTest)."),
          Spacer(1, 4),
          P("<b>What the feature exposed.</b> Writing the range rule as a test first made it obvious that the supplied "
            "<font face='LibMono' size='8'>TransactionProcessor.validateTransactionMetrics</font> accepts scores outside 300\u2013850 "
            "without complaint, and accepts a Suspended account for small amounts (DEF-6, DEF-7 in \u00a713). The new "
            "service is correct on both counts; the old class is not, and the difference is now documented by tests "
            "rather than by a comment."),
          ]

# =========================================================== 11
story += [PageBreak(), h1("11", "Section G \u2014 Integration testing"),
          P("Unit tests prove that each class behaves; integration tests prove that the three of them together produce "
            "the messages the interface actually shows. Two styles are used, and both are in the repository."),
          h2("Component integration: controller, service, account"),
          P("<font face='LibMono' size='8'>BankingIntegrationTest</font> builds a real "
            "<font face='LibMono' size='8'>AccountService</font> and a real <font face='LibMono' size='8'>ClientController</font> over four real "
            "accounts and asserts the exact strings the UI displays. Six flows:"),
          make_table([
              ["Flow", "What it asserts"],
              ["Deposit on a verified account", "\u201cDeposit successful\u201d and the balance rises by the amount"],
              ["Deposit on a closed account and a negative amount", "the failure message, and the balance unchanged"],
              ["Withdrawal", "success on a verified account; refusal on a suspended account; refusal on an overdraft"],
              ["Transfer within the limit", "success, and both balances move by the right amount"],
              ["Transfer over the limit and to a missing account", "the limit message naming $1000.0; the not-found message; no balance change"],
              ["Missing account for deposit and withdrawal", "the failure messages, with no exception thrown"],
          ], widths=[180, 301], caption="Table 22. Integration flows and the contracts they pin down."),
          Spacer(1, 3),
          h2("Top-down and bottom-up"),
          P("<font face='LibMono' size='8'>TopDownBottomUpTest</font> runs the same two business flows in both directions. Top-down, "
            "the controller is exercised against <font face='LibMono' size='8'>AccountServiceStub</font>, which fakes the service so the "
            "controller's message branches can be tested without the real lookup; then the real service is substituted "
            "to confirm the integration. Bottom-up, a driver calls <font face='LibMono' size='8'>Account</font> directly, then the "
            "service, then the controller, so a failure can be attributed to the lowest level that misbehaves. Four "
            "tests, two flows, both directions."),
          P("<b>One honest note on tooling.</b> <font face='LibMono' size='8'>pom.xml</font> declares Mockito 5.14.2 for "
            "\u201cservice mocking for integration testing\u201d, and the README repeats that description, but the integration "
            "tests as submitted use the hand-written <font face='LibMono' size='8'>AccountServiceStub</font> instead: no test imports "
            "Mockito. The stub does the job the flow needs and is easy to read, so the tests are sound; the dependency "
            "and the README line are simply ahead of the code. Either the dependency is removed or one flow is rewritten "
            "with <font face='LibMono' size='8'>Mockito.mock</font> and <font face='LibMono' size='8'>verify</font>; leaving the claim in place "
            "without the code is the one thing that should not stand in a submitted project."),
          ]

# =========================================================== 12
story += [PageBreak(), h1("12", "Section H \u2014 Coverage"),
          P("Coverage is measured by JaCoCo 0.8.13, attached to the same run that produces the test results, so the "
            "numbers below and the 160 passing tests describe exactly the same execution. The report is written to "
            "<font face='LibMono' size='8'>target/site/jacoco/index.html</font>, and the repository keeps a PDF, a CSV, a text "
            "summary and the HTML tree under <font face='LibMono' size='8'>docs/coverage/</font>."),
          make_table([
              ["Class", "Instructions", "Branches", "Lines", "Methods"],
              ["<font face='LibMono' size='7.5'>Account</font>", "163 / 163 (100%)", "37 / 37 (100%)", "36 / 36 (100%)", "9 / 9"],
              ["<font face='LibMono' size='7.5'>AccountService</font>", "59 / 59 (100%)", "8 / 8 (100%)", "15 / 15 (100%)", "5 / 5"],
              ["<font face='LibMono' size='7.5'>ClientController</font>", "64 / 64 (100%)", "10 / 10 (100%)", "20 / 20 (100%)", "4 / 4"],
              ["<font face='LibMono' size='7.5'>CreditScoreService</font>", "65 / 65 (100%)", "20 / 20 (100%)", "16 / 16 (100%)", "4 / 4"],
              ["<font face='LibMono' size='7.5'>TransactionProcessor</font>", "33 / 36 (91.7%)", "12 / 12 (100%)", "9 / 10 (90%)", "1 / 2"],
              ["<b>Total</b>", "<b>384 / 387 (99.2%)</b>", "<b>87 / 87 (100%)</b>", "<b>96 / 97 (99.0%)</b>", "<b>23 / 24 (95.8%)</b>"],
          ], widths=[120, 104, 92, 88, 77], caption="Table 23. JaCoCo coverage of the merged code, from the run on 29 December 2026."),
          Spacer(1, 4),
          figure(f"{CH}/coverage_by_class.png", 380,
                 "Figure 17. Branch and line coverage per class. The only dip is TransactionProcessor, whose default constructor is never called."),
          P("The single uncovered line is the implicit default constructor of <font face='LibMono' size='8'>TransactionProcessor</font>. The "
            "class exists to hold one static method, so no code ever instantiates it and the constructor is unreachable "
            "from any test that does not invent a reason to call it. Reporting it is more useful than covering it: "
            "covering it would raise the number and tell a reader nothing. The missing method is that same constructor, "
            "which is why method coverage reads 23 of 24."),
          h2("Why the committed export shows lower numbers"),
          P("The coverage export checked into <font face='LibMono' size='8'>docs/coverage/</font> was produced earlier, from Member A's "
            "103-test run against the original combined source package, before Member B's state-based and mutation work "
            "and Member C's TDD and integration work were merged. It reports <b>85% of instructions, 83% of branches "
            "and 87% of lines over four classes</b>, with all eleven missed branches inside "
            "<font face='LibMono' size='8'>Account.updateStatus()</font>. That is not a contradiction: it is a snapshot of a "
            "smaller suite. Once the state-based suite exercises every transition, <font face='LibMono' size='8'>updateStatus</font> "
            "is fully covered and the totals in Table 23 apply to the code as submitted. Both numbers are kept in the "
            "repository because the difference between them is itself evidence of what the later suites added."),
          ]

# =========================================================== 13
story += [PageBreak(), h1("13", "Section I \u2014 The defects, consolidated"),
          P("Seventeen defects, each with a failing test that reproduces it. The code defects are one per failing test in "
            "<font face='LibMono' size='8'>CodeDefectsTest</font>; the UI bugs are one per failing test in "
            "<font face='LibMono' size='8'>UiDefectsTest</font>, which also saves the screenshot shown in \u00a707."),
          h2("Code defects"),
          make_table([
              ["ID", "Severity", "Requirement", "What the code does", "Fix"],
              ["DEF-1", "High", "Unverified: no deposits or withdrawals permitted", "An Unverified account can deposit, withdraw and transfer", "Refuse when the status is Unverified"],
              ["DEF-2", "High", "Unverified: no deposits permitted", "An Unverified account can receive a transfer", "Check the target's status too"],
              ["DEF-3", "High", "The limit is $1,000 per transaction and per day", "Two transfers of 600 on the same day both succeed", "Store the day's total and check it"],
              ["DEF-4", "High", "The amount must be a valid number", "NaN is accepted and the balance becomes NaN", "Reject non-finite amounts"],
              ["DEF-5", "Low", "The message must show ($1,000.00)", "The message shows ($1000.0)", "Format the number in the message"],
              ["DEF-6", "High", "A Suspended account is rejected for any amount", "TransactionProcessor accepts amounts up to 100", "Refuse any amount when Suspended"],
              ["DEF-7", "Medium", "A score under 300 or over 850 raises an exception", "299 and 851 are accepted silently", "Check the range before deciding"],
          ], widths=[42, 44, 132, 156, 107], caption="Table 24. Seven defects in the supplied Java code: 5 high, 1 medium, 1 low."),
          Spacer(1, 3),
          P("Three of the seven share one root cause, and it is worth naming: <font face='LibMono' size='8'>Account</font> guards "
            "against <i>Closed</i> and against <i>Suspended</i> in some methods and against neither in others, because each "
            "method repeats the status check by hand instead of asking one predicate. DEF-1, DEF-2 and DEF-6 are all "
            "that repetition failing. The fix in every case is the same shape: one <font face='LibMono' size='8'>canTransact()</font> "
            "predicate on the account, called by all three money methods."),
          h2("UI bugs, and where they overlap the code"),
          make_table([
              ["Bug", "Severity", "Same root cause as"],
              ["UB-1 client reaches the admin page", "High", "no equivalent in the Java code: a missing authorisation check"],
              ["UB-2 Infinity accepted", "High", "DEF-4 (NaN accepted)"],
              ["UB-3 daily limit not checked", "High", "DEF-3"],
              ["UB-4 Unverified account receives a transfer", "High", "DEF-2"],
              ["UB-5 too many decimals accepted", "Medium", "not present in the Java code: rounding is a UI-only problem"],
              ["UB-6 transfer to the same account", "Medium", "not present in the Java code"],
              ["UB-7 stale success message", "Medium", "UI only"],
              ["UB-8 audit log lost on refresh", "Medium", "UI only (persistence)"],
              ["UB-9 receiver's statement empty", "Low", "UI only (missing ledger line)"],
              ["UB-10 close without confirmation", "Medium", "UI only"],
          ], widths=[230, 60, 191], caption="Table 25. Ten UI bugs, and the code defects they share a cause with."),
          Spacer(1, 4),
          P("Two of the ten UI bugs (UB-5, UB-6) exist only in the JavaScript copy of the rules and have no Java "
            "equivalent; four (UB-3, UB-4, UB-2) are the same defect appearing twice, once in each implementation. That "
            "duplication is itself a finding: the pages reimplement the account rules instead of calling them, so every "
            "rule has to be fixed in two places and tested in two places, and the two copies have already drifted."),
          ]

# =========================================================== 14
story += [PageBreak(), h1("14", "Limitations, and the questions the brief left open"),
          P("A report that hides its own weak points is worth less than one that names them. Five things limit what this "
            "work proves, and two of them are genuine ambiguities in the brief rather than mistakes."),
          h2("Where the brief allows two readings"),
          P("<b>Can a Suspended account deposit?</b> The brief's state table marks Suspended as <i>view only</i>, but its GUI "
            "guidelines disable only withdrawal and transfer. Section A follows the guidelines, so EP-D5 expects "
            "<font face='LibMono' size='8'>deposit(100)</font> on a Suspended account to return <font face='LibMono' size='8'>true</font> and the "
            "test passes; Section D follows the state table, so it records the same behaviour as DEFECT-01. Both readings "
            "are defensible and they cannot both be the intended one. The team's position is that <i>view only</i> is the "
            "stronger statement and should win, which makes DEFECT-01 a real defect; the black-box test is left as it is so "
            "that the disagreement stays visible. This is question 1 for the instructor."),
          P("<b>Which state diagram is correct?</b> The brief contains two state diagrams that do not agree, and the "
            "transition table in the guidelines is a third description. The tests follow the transition table, which is "
            "the most specific of the three. This is question 2."),
          h2("Limits of the evidence"),
          ] + bullets([
              "<b>The supplied code is not fixed.</b> Every defect is documented and reproduced, none is repaired, because one baseline had to hold across seven techniques. A submission that fixed them would invalidate its own mutation and coverage evidence.",
              "<b>Coverage is not correctness.</b> 100% branch coverage sits next to seven real defects; that is the report's most useful lesson, not an embarrassment.",
              "<b>The mutation score is a measure of the mutants written.</b> Eight hand-written mutants, seven killed. PITest is configured in the build and would generate a larger, machine-made set; running it is the obvious next step and its numbers would be a fairer estimate of the suite's fault detection.",
              "<b>The UI tests run against <font face='LibMono' size='8'>file://</font> pages in headless Chrome.</b> They prove the page logic, not a deployed server, and they depend on Chrome being installed on the machine that runs them.",
              "<b>The Mockito claim is ahead of the code</b> (\u00a711): the dependency is declared, the integration tests use a hand-written stub.",
          ]) + [
          h2("What we would do with another week"),
          P("Run PITest over the whole package for a machine-generated mutation score; replace the hand-written stub with "
            "Mockito so the dependency claim is true; add a persisted daily-total to the page and to "
            "<font face='LibMono' size='8'>ClientController</font> so DEF-3 and UB-3 close together; and add one end-to-end test that "
            "drives the page and checks the same rules the Java suite checks, which is the only way to stop the two "
            "implementations drifting further."),
          ]

# =========================================================== 15
story += [PageBreak(), h1("15", "Conclusion"),
          P("Seven techniques, one small system, and a result that is more interesting than a green build: a suite with "
            "100% branch coverage and a 100% mutation score, sitting on top of seventeen defects that the suite "
            "deliberately keeps failing. Each technique found something the others could not. Black-box testing found "
            "the requirement gaps that no amount of code coverage exposes. White-box testing showed exactly where the "
            "code's decisions differ from the brief's rules, and produced the one test that kills the boundary mutant. "
            "State-based testing found the missing <i>Unverified</i> guard, which is invisible to any test that starts "
            "from a verified account. Mutation testing showed the suite would notice a wrong operator. TDD kept the new "
            "feature honest, and its refactor step removed a duplication that would have become the next DEF-1. "
            "Integration testing pinned the messages the user actually sees, and UI testing found four high-severity bugs "
            "in a second implementation of the same rules that every Java test had passed."),
          P("The project also produced something the marks do not measure: an executable defect list. Every claim in "
            "section 13 is a test that fails today and would pass the day the defect is fixed, which means the team can "
            "hand this repository to whoever maintains the banking component next and they will know exactly what is "
            "wrong, where, and how to prove it is fixed."),
          Spacer(1, 8),
          Rule(),
          Paragraph("Appendix A \u00b7 How to run the project", S["h3"]),
          P("<font face='LibMono' size='8'>./mvnw test</font> \u2014 the 160-test suite plus the JaCoCo report. "
            "<font face='LibMono' size='8'>./mvnw test -Pdefects</font> \u2014 the 21 tests that fail on purpose. "
            "<font face='LibMono' size='8'>./mvnw test -Dtest=StateBasedTest</font> \u2014 one suite. "
            "<font face='LibMono' size='8'>./mvnw org.pitest:pitest-maven:mutationCoverage -DtargetClasses=banking.Account "
            "-DtargetTests=banking.AccountTest</font> \u2014 the optional PITest run. Requirements: JDK 17 or newer, Chrome "
            "for the UI tests, internet for the first dependency download.", "bodyL"),
          Paragraph("Appendix B \u00b7 Where everything lives", S["h3"]),
          make_table([
              ["Path", "Contents"],
              ["<font face='LibMono' size='7.5'>src/main/java/banking/</font>", "The four supplied classes, unmodified, plus the TDD feature"],
              ["<font face='LibMono' size='7.5'>src/test/java/banking/</font>", "BlackBox, WhiteBox, Ui, StateBased, Account, MutationExecution, CreditScoreService, BankingIntegration, TopDownBottomUp; the defect suites; <font face='LibMono' size='7.5'>mutants/</font>; <font face='LibMono' size='7.5'>AccountServiceStub</font>"],
              ["<font face='LibMono' size='7.5'>gui/</font>", "login.html, dashboard.html, admin.html, bank.js, style.css"],
              ["<font face='LibMono' size='7.5'>docs/Member_A_Report.docx</font>", "Member A's original section"],
              ["<font face='LibMono' size='7.5'>docs/MemberB_Report.md</font>", "Member B's tables, matrices, mutants and slide notes"],
              ["<font face='LibMono' size='7.5'>docs/cfg/</font>", "The four control flow graphs"],
              ["<font face='LibMono' size='7.5'>docs/coverage/</font>", "Coverage export: PDF, CSV, text, HTML"],
              ["<font face='LibMono' size='7.5'>docs/screenshots/</font>", "UB-1 to UB-10"],
              ["<font face='LibMono' size='7.5'>docs/reference/</font>", "The original combined source package, reference only"],
              ["<font face='LibMono' size='7.5'>test-run.log</font>", "Full console output of the run reported here"],
          ], widths=[160, 321], caption="Table 26. Repository map."),
          Paragraph("Appendix C \u00b7 Provenance", S["h3"]),
          P("Every figure and table in this report is traceable to one of: the LMS project section (<i>Term Project Testing "
            "\u2013 Fall 2026</i>, twelve pages) and the assignment <i>term project 2026 Fall</i> for the requirements and "
            "weights; <font face='LibMono' size='8'>test-run.log</font> for the results; "
            "<font face='LibMono' size='8'>target/site/jacoco/jacoco.csv</font> from the same run for coverage; "
            "<font face='LibMono' size='8'>docs/coverage/</font> for the earlier export quoted in \u00a712; and the test sources for "
            "every test table. The run was reproduced from a clean clone on 29 December 2026 at 08:17 with the same "
            "result: 160 tests, 0 failures, BUILD SUCCESS.", "bodyL"),
          ]

def contents_table(entries):
    rows = []
    for lvl, text, page in entries:
        if lvl == 0:
            rows.append([Paragraph(text, S["toc1"]), Paragraph(str(page), S["toc1"])])
        else:
            rows.append([Paragraph(text, S["toc2"]), Paragraph(str(page), S["toc2"])])
    t = Table(rows, colWidths=[CONTENT_W - 30, 30], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.2),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#F0F2F6")),
    ]))
    return t



def contents_table(entries):
    rows = []
    for lvl, text, page in entries:
        if lvl != 0:
            continue
        st = S["toc1"]
        rows.append([Paragraph(text, st), Paragraph(str(page), st)])
    t = Table(rows, colWidths=[CONTENT_W - 30, 30], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.4),
        ("LINEBELOW", (0, 0), (-1, -2), 0.3, colors.HexColor("#F0F2F6")),
    ]))
    return t


def flatten(items):
    out = []
    for f in items:
        if isinstance(f, list):
            out.extend(flatten(f))
        else:
            out.append(f)
    return out


def with_breaks(items):
    out = []
    for f in flatten(items):
        if getattr(f, "_toc_level", None) == 1:
            out.append(CondPageBreak(86))
        out.append(f)
    return out


def clear_postponed(items):
    for f in items:
        if hasattr(f, "_postponed"):
            del f._postponed


story = with_breaks(story)
path = f"{OUT}/CSE341_Term_Project_Report.pdf"
clear_postponed(story)
doc = Doc(path)
doc.build(list(story))
entries = list(doc.entries)

story2 = list(story)
story2[SLOT_INDEX] = contents_table(entries)
clear_postponed(story2)
doc2 = Doc(path)
doc2.build(story2)
print("built", path, "pages", doc2.page, "entries", len(entries))
