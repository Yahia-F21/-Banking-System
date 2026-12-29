# Banking System Testing

**Course:** Software Testing, Validation, and Verification (`CSE341`, `CSE338`, `CSE225` — Fall 2026)  
**Instructor:** Dr. Islam El-Maddah

A Java + Maven testing project for a simplified banking system covering **Black-Box**, **White-Box**, **UI**, **State-Based**, **Mutation**, **Integration**, and **TDD** testing.

---

## Team Roles & Scope

| Member | Role | Testing Scope | Weight |
| :--- | :--- | :--- | :---: |
| **Member A** | Requirements & Interface Tester | Black-Box (EP, BVA), White-Box (CFG, branch coverage), UI Testing | 30% + 5% Docs |
| **Member B** | State & Mutation Tester | State-Based Testing (transition matrix & lifecycle), Mutation Testing (Tasks 1–4) | 30% + 5% Docs |
| **Member C** | TDD & Integration Lead | TDD (`Client Credit Score Check`), Integration Testing (Mockito), Final Report & Slides | 25% + 5% Docs |

---

## Project Structure

```text
Banking System Testing/
├── pom.xml                                        # Java 17+ / JUnit 5, Mockito, Selenium, JaCoCo, PITest
├── mvnw / mvnw.cmd                                # Maven Wrapper (Maven 3.9.9)
├── gui/                                           # Member A: login.html, dashboard.html, admin.html
├── docs/
│   ├── Member_A_Report.docx                       # Member A report section
│   ├── reference/                                 # Original combined Java source (not compiled)
│   ├── cfg/                                       # Member A Control Flow Graphs
│   ├── coverage/                                  # Member A coverage report (PDF, text, HTML)
│   ├── screenshots/                               # Member A screenshots for the UI bug list
│   └── MemberB_Report.md                          # Member B tables, matrices, defects, mutation score & slides
└── src/
    ├── main/java/banking/                         # Shared official provided source
    │   ├── Account.java                           # Bank account: deposit, withdraw, transfer, updateStatus
    │   ├── AccountService.java                    # Account lookup & transaction service
    │   ├── ClientController.java                  # GUI action coordination & transfer limit
    │   └── TransactionProcessor.java              # White-box testing target
    └── test/java/banking/
        ├── BlackBoxTest.java                      # Member A: EP and BVA
        ├── WhiteBoxTest.java                      # Member A: paths and branches
        ├── UiTest.java / UiHelper.java            # Member A: Selenium
        ├── CodeDefectsTest.java                   # Member A: intentional failing defect tests
        ├── UiDefectsTest.java                     # Member A: intentional failing UI defect tests
        ├── AccountTest.java                       # Member B: mutation baseline (11 tests)
        ├── StateBasedTest.java                    # Member B: state-based & defect documentation (18 tests)
        └── mutants/
            ├── MutantAccount.java                 # Test-only interface
            ├── AccountM1.java ... AccountM8.java    # Manual mutants (M1–M7 killed, M8 equivalent)
            └── MutationExecutionTest.java         # Member B: mutation execution & score
```

> **Rule for all teammates:** Keep the shared provided source in `src/main/java/banking/` unmodified so testing baselines stay consistent. Member A's original combined source is preserved in `docs/reference/BankingSystemCodePackage.java` as a reference only; compiling it alongside the four shared classes would create duplicate class definitions. Member A's checked-in coverage reports describe the original combined-source run.

---

## Prerequisites

- **JDK 17 or newer** with `JAVA_HOME` configured
- **Maven** (or use the included Maven Wrapper `./mvnw` / `.\mvnw.cmd`)
- **Google Chrome** (for the Selenium UI tests)
- Internet for the first run (it downloads the dependencies)

---

## How to Run Tests

### Run the full test suite + JaCoCo coverage report
```powershell
.\mvnw.cmd test
```
*(macOS/Linux: `./mvnw test`)*

Tests tagged `defect` fail on purpose, so the normal run skips them.

### Run only the defect tests (they fail on purpose)
```powershell
.\mvnw.cmd test -Pdefects
```
Each one checks a requirement that the code or the page does not follow.
In the VS Code Testing panel, `CodeDefectsTest` and `UiDefectsTest` are red. This is normal.

### Run individual test classes
```powershell
.\mvnw.cmd test -Dtest=BlackBoxTest            # Member A: Black-Box (39 tests)
.\mvnw.cmd test -Dtest=WhiteBoxTest            # Member A: White-Box (40 tests)
.\mvnw.cmd test -Dtest=UiTest                  # Member A: UI with Selenium (24 tests)
.\mvnw.cmd test -Dtest=AccountTest             # Member B: Mutation Task 1 (11 tests)
.\mvnw.cmd test -Dtest=StateBasedTest          # Member B: State-Based Testing (18 tests)
.\mvnw.cmd test -Dtest=MutationExecutionTest   # Member B: Mutation Tasks 3 & 4 (10 tests)
```

### View the JaCoCo Code Coverage Report
After running `test`, open:
```text
target/site/jacoco/index.html
```

### Optional: Run PITest Mutation Coverage
```powershell
.\mvnw.cmd org.pitest:pitest-maven:mutationCoverage "-DtargetClasses=banking.Account" "-DtargetTests=banking.AccountTest"
```
Reports are generated under `target/pit-reports/`.

---

## Verified Run (Linux, JDK 17)

The suite was run for real while preparing this README, not just documented. Environment: Temurin JDK 17.0.21.1, Maven Wrapper 3.9.9, Google Chrome 159, Linux x86-64, headless X server for the Selenium tests.

```
$ JAVA_HOME=/path/to/jdk-17 ./mvnw -B test
...
[INFO] Tests run: 11, Failures: 0, Errors: 0, Skipped: 0 -- in banking.AccountTest
[INFO] Tests run: 6,  Failures: 0, Errors: 0, Skipped: 0 -- in banking.BankingIntegrationTest
[INFO] Tests run: 39, Failures: 0, Errors: 0, Skipped: 0 -- in banking.BlackBoxTest
[INFO] Tests run: 8,  Failures: 0, Errors: 0, Skipped: 0 -- in banking.CreditScoreServiceTest
[INFO] Tests run: 18, Failures: 0, Errors: 0, Skipped: 0 -- in banking.StateBasedTest (5 nested classes)
[INFO] Tests run: 4,  Failures: 0, Errors: 0, Skipped: 0 -- in banking.TopDownBottomUpTest
[INFO] Tests run: 24, Failures: 0, Errors: 0, Skipped: 0 -- in banking.UiTest
[INFO] Tests run: 40, Failures: 0, Errors: 0, Skipped: 0 -- in banking.WhiteBoxTest
[INFO] Tests run: 10, Failures: 0, Errors: 0, Skipped: 0 -- in banking.mutants.MutationExecutionTest
[INFO]
[INFO] Tests run: 160, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
[INFO] Total time:  27.451 s
```

The full console output is saved in [`test-run.log`](test-run.log) at the repo root.

JaCoCo, from the same run (`./mvnw test jacoco:report`):

| Metric | Coverage |
| --- | --- |
| Instructions | 99.2% (384/387) |
| Branches | 100% (87/87) |
| Lines | 99.0% (96/97) |
| Methods | 95.8% (23/24) |

Per class, lines covered: `Account` 36/36, `AccountService` 15/15, `ClientController` 20/20, `CreditScoreService` 16/16, `TransactionProcessor` 9/10 (one line uncovered).

Two things worth knowing about that run: the 24 Selenium tests really drove Chrome (`UiTest` took 14.7 s of the 27 s total), and Selenium prints a harmless warning that no CDP build matches Chrome 159. `CodeDefectsTest` and `UiDefectsTest` are not in the totals because the default profile skips the `defect` tag, exactly as described above; run `-Pdefects` to see them fail on purpose.

---


## Member A: Try the Pages by Hand

Open `gui/login.html` in Chrome. Any password of 4 to 8 letters or digits works.

| Client ID | Name | Status | Balance |
| --- | --- | --- | --- |
| ACC-1001 | John Doe | Verified | $1000 |
| ACC-1002 | Sara Ali | Suspended | $500 |
| ACC-1003 | Omar Hassan | Closed | $300 |
| ACC-1004 | Mona Adel | Unverified | $0 |
| ACC-1005 | Ali Samir | Verified | $5000 |

For the admin page, choose Administrator with any ID like ACC-9000.
To put the demo data back, open the browser console (F12) and run
`localStorage.clear()`, then refresh.

---

## Documentation

- **Member A (Black-Box, White-Box & UI Testing):** [`docs/Member_A_Report.docx`](docs/Member_A_Report.docx)
- **Member B (State-Based & Mutation Testing):** [`docs/MemberB_Report.md`](docs/MemberB_Report.md)
