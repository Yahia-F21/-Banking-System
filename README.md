# Banking System Testing

**Course:** Software Testing, Validation, and Verification (`CSE341`, `CSE338`, `CSE225` — Fall 2026)  
**Instructor:** Dr. Islam El-Maddah

A complete Java + Maven + Selenium testing project for a simplified banking system covering **Black-Box**, **White-Box**, **UI**, **State-Based**, **Mutation**, **Integration**, and **TDD** testing.

---

## Team Roles & Scope

| Member | Role | Testing Scope | Weight |
| :--- | :--- | :--- | :---: |
| **Member A** | Requirements & Interface Tester | Black-Box (EP, BVA), White-Box (CFG, branch coverage), UI Implementation & Selenium Testing | 30% + 5% Docs |
| **Member B** | State & Mutation Tester | State-Based Testing (transition matrix & lifecycle), Mutation Testing (Tasks 1–4) | 30% + 5% Docs |
| **Member C** | TDD & Integration Lead | TDD (`Client Credit Score Check`), Integration Testing (real + Mockito), Final Report & Slides | 25% + 5% Docs |

---

## Project Structure

```text
Banking System Testing/
├── pom.xml                                        # Java 17/21 + JUnit 5, Mockito, Selenium, JaCoCo, PITest
├── mvnw / mvnw.cmd                                # Maven Wrapper (Maven 3.9.9)
├── gui/                                           # Web GUI (Login, Client Dashboard, Admin Dashboard)
│   ├── login.html
│   ├── dashboard.html
│   ├── admin.html
│   ├── bank.js
│   └── style.css
├── docs/
│   ├── Final_Report.md                            # Merged final team report (all sections & artifacts)
│   ├── Final_Presentation.pdf                     # Final presentation slide deck
│   ├── Member_A_Report.docx                       # Member A detailed report (Black-Box, White-Box, UI)
│   ├── MemberB_Report.md                          # Member B detailed report (State-Based & Mutation)
│   ├── MemberC_Report.md                          # Member C detailed report (TDD & Integration)
│   ├── cfg/                                       # Control Flow Graph diagrams (PNG)
│   ├── coverage/                                  # Exported JaCoCo coverage reports (PDF, HTML, CSV, TXT)
│   └── screenshots/                               # UI bug screenshots (UB-1 to UB-10)
└── src/
    ├── main/java/banking/
    │   ├── Account.java                           # Provided Account class (unmodified)
    │   ├── AccountService.java                    # Provided AccountService class
    │   ├── ClientController.java                  # Provided ClientController class
    │   ├── TransactionProcessor.java              # Provided white-box testing target
    │   └── CreditScoreService.java                # TDD feature: Client Credit Score Check
    └── test/java/banking/
        ├── BlackBoxTest.java                      # Section A: Equivalence Partitioning & BVA (39 tests)
        ├── WhiteBoxTest.java                      # Section B: Path, branch & loop tests (40 tests)
        ├── UiTest.java                            # Section C: Selenium UI tests (24 tests)
        ├── CodeDefectsTest.java                   # Tagged @Tag("defect"): 11 failing code-defect proofs
        ├── UiDefectsTest.java                     # Tagged @Tag("defect"): 10 failing UI-bug proofs
        ├── StateBasedTest.java                    # Section D: State transitions, actions & defects (18 tests)
        ├── AccountTest.java                       # Mutation Task 1 original JUnit suite (11 tests)
        ├── CreditScoreServiceTest.java            # Section E: TDD tests for CreditScoreService (9 tests)
        ├── BankingIntegrationTest.java            # Integration tests (real stack + Mockito mocks, 9 tests)
        └── mutants/
            ├── MutantAccount.java                 # Test-only contract for manual mutants
            ├── AccountM1.java ... AccountM8.java  # Manual mutants (M1–M7 killed, M8 equivalent)
            └── MutationExecutionTest.java         # Mutation Tasks 3 & 4 runner & score check (10 tests)
```

> **Rule for all teammates:** Keep `src/main/java/banking/Account.java` unmodified so mutation tests and coverage baselines stay consistent.

---

## Prerequisites

- **Java 17 or 21** with `JAVA_HOME` configured
- **Google Chrome** (for Selenium UI tests)
- **Maven** (or use the included Maven Wrapper `./mvnw` / `.\mvnw.cmd`)

---

## How to Run Tests

### Run the full normal test suite + JaCoCo coverage report
```powershell
.\mvnw.cmd test
```
*(macOS/Linux: `./mvnw test` — runs all 160 tests across Black-Box, White-Box, UI, State-Based, Mutation, TDD, and Integration.)*

### Run only the intentional defect-reproduction tests (`CodeDefectsTest` & `UiDefectsTest`)
```powershell
.\mvnw.cmd test -Pdefects
```

### Run individual test classes
```powershell
.\mvnw.cmd test -Dtest=BlackBoxTest
.\mvnw.cmd test -Dtest=WhiteBoxTest
.\mvnw.cmd test -Dtest=UiTest
.\mvnw.cmd test -Dtest=StateBasedTest
.\mvnw.cmd test -Dtest=AccountTest
.\mvnw.cmd test -Dtest=MutationExecutionTest
.\mvnw.cmd test -Dtest=CreditScoreServiceTest
.\mvnw.cmd test -Dtest=BankingIntegrationTest
```

### View the JaCoCo Code Coverage Report
After running `test`, open `target/site/jacoco/index.html` (or the exported copy in `docs/coverage/coverage-report.pdf`).

### Optional: Run PITest Mutation Coverage
```powershell
.\mvnw.cmd org.pitest:pitest-maven:mutationCoverage "-DtargetClasses=banking.Account" "-DtargetTests=banking.AccountTest"
```
