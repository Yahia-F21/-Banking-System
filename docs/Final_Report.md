# Designing and Executing Tests for a Banking System — Final Team Report

**Course:** Software Testing, Validation, and Verification (`CSE341`, `CSE338`, `CSE225`)  
**Term:** Fall 2026 | **Instructor:** Dr. Islam El-Maddah  

---

## Executive Summary

Our team designed, implemented, and executed a full test suite for the simplified Banking System (`package banking` + 3 HTML/JS GUI pages).

| Metric | Result |
| :--- | :--- |
| **Total Automated Passing Tests (`mvnw test`)** | **160 tests — 0 failures, 0 errors** |
| **Defect-Proof Failing Tests (`mvnw test -Pdefects`)** | **21 tests** (11 Java code defects + 10 UI/UX bugs) |
| **Combined JaCoCo Branch Coverage (All 5 Classes)** | **87 / 87 branches (100%)** |
| **Combined JaCoCo Line Coverage (All 5 Classes)** | **96 / 97 lines (99%)** *(only missed line: default constructor of static `TransactionProcessor`)* |
| **Mutation Score (`banking.Account`)** | **100%** (`7` killed / `(8 total − 1 equivalent)`) |

### Team Ownership & Suite Breakdown

| Member | Scope | Test Classes | Passing Tests | Detailed Report |
| :--- | :--- | :--- | :---: | :--- |
| **Member A** | Black-Box, White-Box, UI & Coverage | `BlackBoxTest`, `WhiteBoxTest`, `UiTest` (+ `CodeDefectsTest`, `UiDefectsTest`) | 103 *(+ 21 defect proofs)* | [`docs/Member_A_Report.docx`](Member_A_Report.docx) |
| **Member B** | State-Based & Mutation Testing | `StateBasedTest`, `AccountTest`, `MutationExecutionTest` | 39 | [`docs/MemberB_Report.md`](MemberB_Report.md) |
| **Member C** | TDD & Integration Testing + Assembly | `CreditScoreServiceTest`, `BankingIntegrationTest` | 18 | [`docs/MemberC_Report.md`](MemberC_Report.md) |

---

## Section A: Black-Box Testing (Member A)

- **File:** `src/test/java/banking/BlackBoxTest.java` (**39 tests**) + `CodeDefectsTest.java`
- **Techniques Applied:**
  - **Equivalence Partitioning (EP):** Covered valid, zero, negative, over-balance, over-limit (\$1,000), `Verified`, `Suspended`, `Closed`, `Unverified`, `NaN`, and `null`-target partitions across `deposit()`, `withdraw()`, and `transfer()`. Includes brief cases `BB01` (`deposit(-100)` → `false`), `BB02` (`withdraw(50)` → `true`), and `BB03` (`withdraw(500)` → `false`).
  - **Boundary Value Analysis (BVA):** Tested exact boundaries around `0` (`-0.01`, `0`, `0.01`), `balance` (`bal−1`, `bal`, `bal+0.01`, `bal+1`), and `transferLimit` (`999`, `1000`, `1000.01`, `1001`).
- **Full EP & BVA Tables:** See [`docs/Member_A_Report.docx`](Member_A_Report.docx) (Pages 1–4).

---

## Section B: White-Box Testing & Code Coverage (Member A)

- **File:** `src/test/java/banking/WhiteBoxTest.java` (**40 tests**)
- **Control Flow Graphs (CFGs):** Generated for all core methods under `docs/cfg/`:
  - `Account.deposit()` (`V(G) = 3`) — [`docs/cfg/deposit.png`](cfg/deposit.png)
  - `Account.withdraw()` (`V(G) = 5`) — [`docs/cfg/withdraw.png`](cfg/withdraw.png)
  - `TransactionProcessor.validateTransactionMetrics()` (`V(G) = 7`) — [`docs/cfg/processor.png`](cfg/processor.png)
  - `AccountService.findAccount()` loop testing (0, 1, and 3 iterations; `V(G) = 3`) — [`docs/cfg/findAccount.png`](cfg/findAccount.png)

### Combined Code Coverage Report (JaCoCo 0.8.13 — All 160 Passing Tests)

Exported to [`docs/coverage/coverage-report.pdf`](coverage/coverage-report.pdf), [`docs/coverage/coverage.txt`](coverage/coverage.txt), [`docs/coverage/coverage.csv`](coverage/coverage.csv), and [`docs/coverage/html/index.html`](coverage/html/index.html):

| Class | Branches Covered | Lines Covered | Methods Covered |
| :--- | :---: | :---: | :---: |
| `banking.Account` | **37 / 37 (100%)** | **36 / 36 (100%)** | 9 / 9 |
| `banking.AccountService` | **8 / 8 (100%)** | **15 / 15 (100%)** | 5 / 5 |
| `banking.ClientController` | **10 / 10 (100%)** | **20 / 20 (100%)** | 4 / 4 |
| `banking.TransactionProcessor` | **12 / 12 (100%)** | **9 / 10 (90%)** | 1 / 2 *(static only)* |
| `banking.CreditScoreService` | **20 / 20 (100%)** | **16 / 16 (100%)** | 4 / 4 |
| **Total** | **87 / 87 (100%)** | **96 / 97 (99%)** | **23 / 24** |

---

## Section C: UI Testing & Bug List (Member A)

- **Implemented GUI Pages:** `gui/login.html`, `gui/dashboard.html`, `gui/admin.html` (`gui/bank.js`, `gui/style.css`).
- **Automated Selenium Suite:** `src/test/java/banking/UiTest.java` (**24 passing tests**) verifying:
  - Login field validation (`ACC-XXXX` format, 4–8 alphanumeric password, role selection & routing).
  - Client Dashboard status badge styling (Green/Orange/Red), state-dependent button disabling, inline amount validation, live updates, and statement display.
  - Admin Dashboard state-transition matrix compliance, audit log, and live cross-tab session locking.
- **UI Bug List (`UiDefectsTest.java` + 10 screenshots in `docs/screenshots/UB-1.png`–`UB-10.png`):**
  - **High:** `UB-1` Client can open Admin page; `UB-2` `Infinity` accepted as deposit and corrupts stored balance; `UB-3` Daily \$1,000 limit not aggregated across transfers; `UB-4` Transfer to Unverified account allowed.
  - **Medium:** `UB-5` >2 decimal places accepted (`10.555`); `UB-6` Self-transfer allowed; `UB-7` Stale success banner remains after validation error; `UB-8` Audit log lost on refresh; `UB-10` Account closure has no confirmation dialog.
  - **Low:** `UB-9` Incoming transfer missing from receiver statement.

---

## Section D: State-Based Testing (Member B)

- **File:** `src/test/java/banking/StateBasedTest.java` (**18 tests**) — Full transition matrix & tables in [`docs/MemberB_Report.md`](MemberB_Report.md).
- **Lifecycle Tested:** `Unverified` → `Verified` ↔ `Suspended` → `Closed` (plus `Unverified` → `Closed` via `AdminAction`).
- **Valid & Illegal Transitions:** Verified all legal triggers (`Verify`, `Violation`, `AdminAction`, `Appeal`) and confirmed illegal transitions (e.g., `Appeal` from `Closed`, `Violation` from `Unverified`) are ignored.
- **Suspended Account Behavior:** `withdraw()` and `transfer()` return `false` with balances unchanged while read-only getters work; `Appeal` restores `Verified`.
- **Key Spec-vs-Code Defects Found in `banking.Account`:**
  - `DEFECT-01`: `deposit()` succeeds in `Suspended` state (violates "View only" in State Table).
  - `DEFECT-02`: `deposit()`, `withdraw()`, and `transfer()` all succeed in `Unverified` state.
  - `DEFECT-03`: `transfer()` succeeds into a `Suspended` target account.

---

## Mutation Testing — Tasks 1–4 (Member B)

- **Task 1 Original Test Suite:** `src/test/java/banking/AccountTest.java` (**11 tests**) covering valid deposit/withdraw, `0`, negative, overdraft, exact-balance withdrawal, `Suspended`, `Closed`, and balance assertions.
- **Task 2 Manual Mutants:** `AccountM1.java` – `AccountM8.java` in `src/test/java/banking/mutants/` (original `Account.java` left unmodified).
- **Tasks 3 & 4 Execution & Score (`MutationExecutionTest.java`, 10 tests):**
  - **Killed (`7`):** `M1` (`<=` → `<`), `M2` (drop `Closed` check in deposit), `M3` (`+=` → `-=`), `M4` (`>` → `>=`, uniquely killed by `withdraw == balance`), `M5` (drop `Suspended` check in withdraw), `M6` (`-=` → `+=`), `M7` (drop `Closed` check in withdraw).
  - **Equivalent (`1`):** `M8` (`amount > balance` → `balance < amount`) — mathematically identical for all finite numbers.
  - **Mutation Score:** $\frac{100 \times 7}{8 - 1} = \mathbf{100\%}$.
- **Full Mutation Tables:** See [`docs/MemberB_Report.md`](MemberB_Report.md).

---

## Section E: TDD — "Client Credit Score Check" (Member C)

- **Files:** `src/main/java/banking/CreditScoreService.java` & `src/test/java/banking/CreditScoreServiceTest.java` (**9 tests**, **100% branch coverage**).
- **TDD Cycle Documented:** Red (failing stub) → Green (full implementation) → Refactor (`checkScoreRange()` helper + strict Rule 1 precedence so `Closed`/`Suspended` reject immediately regardless of score).
- **Test Plan & TDD Narrative Summary:** See [`docs/MemberC_Report.md`](MemberC_Report.md).

---

## Integration Testing (Member C)

- **File:** `src/test/java/banking/BankingIntegrationTest.java` (**9 tests**).
- **Coverage:** Tests `ClientController` → `AccountService` → `Account` flows for deposits, withdrawals, transfers, daily limits, missing accounts, and GUI response strings using both the **real service stack (6 tests)** and **Mockito mocks (`mock(AccountService.class)` + `verify()`, 3 tests)**.
- **Full Integration Table:** See [`docs/MemberC_Report.md`](MemberC_Report.md).

---

## Summary of Defects Found Across the Provided Java Code

| ID | Severity | Location | Defect Summary |
| :--- | :---: | :--- | :--- |
| **DEF-1 / DEFECT-02** | High | `Account` (`deposit`, `withdraw`, `transfer`) | `Unverified` status is never checked; all transactions succeed. |
| **DEF-2 / DEFECT-03** | High | `Account.transfer()` | Allows transferring into `Unverified` or `Suspended` target accounts. |
| **DEFECT-01** | High | `Account.deposit()` | Allows depositing into a `Suspended` account (contradicts View-Only state table). |
| **DEF-3** | High | `ClientController.handleTransfer()` | Checks \$1,000 limit per transaction only, not cumulative daily total. |
| **DEF-4** | High | `Account.deposit()` / `withdraw()` | `Double.NaN` bypasses `<= 0` and corrupts balance to `NaN`. |
| **DEF-5** | Low | `ClientController.handleTransfer()` | Error message prints `($1000.0)` instead of `($1,000.00)`. |
| **DEF-6** | High | `TransactionProcessor` | Allows `Suspended` transactions when `amount <= 100`. |
| **DEF-7** | Medium | `TransactionProcessor` | Does not throw `IllegalArgumentException` for credit scores `< 300` or `> 850`. |

---

## Submission Artifacts Checklist

- [x] **Test Case Documents (Structured Tables):** `docs/Member_A_Report.docx`, `docs/MemberB_Report.md`, `docs/MemberC_Report.md`, `docs/Final_Report.md`
- [x] **Code Coverage Report (PDF + Text + HTML):** `docs/coverage/coverage-report.pdf`, `docs/coverage/coverage.txt`, `docs/coverage/html/index.html`
- [x] **UI Bug List + Screenshots:** `docs/Member_A_Report.docx` + `docs/screenshots/UB-1.png` – `UB-10.png`
- [x] **TDD Summary (Narrative Report):** `docs/MemberC_Report.md` (Section 1.4)
- [x] **Final Presentation (Slides):** [`docs/Final_Presentation.pdf`](Final_Presentation.pdf)
