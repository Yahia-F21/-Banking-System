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
├── pom.xml                                        # Java 21 + JUnit 5, Mockito, Selenium, JaCoCo, PITest
├── mvnw / mvnw.cmd                                # Maven Wrapper (Maven 3.9.9)
├── docs/
│   └── MemberB_Report.md                          # Member B tables, matrices, defects, mutation score & slides
└── src/
    ├── main/java/banking/                         # Official provided source classes (do not edit Account.java)
    │   ├── Account.java                           # Bank account: deposit, withdraw, transfer, updateStatus
    │   ├── AccountService.java                    # Account lookup & transaction service
    │   ├── ClientController.java                  # Controller coordinating GUI actions & daily transfer limit
    │   └── TransactionProcessor.java              # White-box testing target (validateTransactionMetrics)
    └── test/java/banking/
        ├── AccountTest.java                       # Mutation Task 1 JUnit suite (also used for Account coverage)
        ├── StateBasedTest.java                    # State-based transitions, actions, lifecycle & defect tests
        └── mutants/
            ├── MutantAccount.java                 # Test-only interface for executing mutants
            ├── AccountM1.java ... AccountM8.java  # Manual mutants (M1–M7 killed, M8 equivalent)
            └── MutationExecutionTest.java         # Runs Task 1 suite across M1–M8 & verifies Mutation Score
```

> **Rule for all teammates:** Keep `src/main/java/banking/Account.java` unmodified so mutation tests and coverage baselines stay consistent.

---

## Prerequisites

- **Java 21 (JDK 21)** with `JAVA_HOME` configured
- **Maven** (or use the included Maven Wrapper `./mvnw` / `.\mvnw.cmd`)

---

## How to Run Tests

### Run the full test suite + JaCoCo coverage report
```powershell
.\mvnw.cmd test
```
*(macOS/Linux: `./mvnw test`)*

### Run individual test classes
```powershell
.\mvnw.cmd test -Dtest=AccountTest             # Mutation Task 1 (11 tests)
.\mvnw.cmd test -Dtest=StateBasedTest          # State-Based Testing (18 tests)
.\mvnw.cmd test -Dtest=MutationExecutionTest   # Mutation Tasks 3 & 4 (10 tests)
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

## Documentation

- **Member B (State-Based & Mutation Testing):** [`docs/MemberB_Report.md`](docs/MemberB_Report.md)
