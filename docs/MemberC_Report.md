# Member C (Member 3) Report — TDD & Integration Testing

**Course:** CSE341 / CSE338 / CSE225 — Software Testing, Validation, and Verification (Fall 2026)  
**Owner:** Member C — TDD & Integration Lead (TDD 25% + Integration Testing + Final Assembly + Docs 5%)  
**Code Files (package `banking`):**
- TDD Feature Implementation (with stub & refactor history): `src/main/java/banking/CreditScoreService.java`
- TDD Unit Tests: `src/test/java/banking/CreditScoreServiceTest.java`
- Integration & Mockito Tests: `src/test/java/banking/BankingIntegrationTest.java`

---

## Part 1: Test-Driven Development (Section E — "Client Credit Score Check")

### 1.1 Feature Specification & Business Rules

When a client requests a high-value withdrawal, high-value transfer, or loan service, `CreditScoreService` evaluates three inputs:
- `creditScore` (`int`): Client credit bureau score (`300` to `850` inclusive).
- `amount` (`double`): Monetary amount of the requested transaction.
- `accountStatus` (`String`): Current account state (`"Verified"`, `"Suspended"`, `"Closed"`).

**Guard Conditions & Expected Behavior:**
1. **Account State Check (Rule 1):** If `accountStatus` is `"Closed"` or `"Suspended"`, reject immediately (`return false`, message: `"Transaction denied: Account is not active."`), regardless of credit score.
2. **Credit Score Range Validation (Rule 2):** Credit score must satisfy `300 <= creditScore <= 850`. Values `< 300` or `> 850` must throw `IllegalArgumentException("Invalid credit score. Score must be between 300 and 850.")`.
3. **Threshold & Score Evaluation (Rule 3):**
   - Low-to-medium transactions (`amount <= $500.00`): Permitted for any valid credit score (`300–850`) on a `"Verified"` account (`return true`, message: `"Transaction approved."`).
   - High-value transactions (`amount > $500.00`): Approved if `creditScore >= 600` (`return true`); rejected if `creditScore < 600` (`return false`, message: `"Transaction denied: Credit score below 600 threshold for high-value requests."`).

---

### 1.2 TDD Test Plan & Results (`CreditScoreServiceTest.java`)

| Test ID | Precondition | Input `(score, amount, status)` | Expected Result | Actual Result | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TDD-01** | Verified account | `(299, 100.0, "Verified")` | Throws `IllegalArgumentException` (`Invalid credit score...`) | Threw `IllegalArgumentException` with exact message | Pass |
| **TDD-02** | Verified account | `(851, 100.0, "Verified")` | Throws `IllegalArgumentException` (`Invalid credit score...`) | Threw `IllegalArgumentException` with exact message | Pass |
| **TDD-03** | Suspended account | `(750, 200.0, "Suspended")` | `false`, `"Transaction denied: Account is not active."` | `false`, exact message | Pass |
| **TDD-04** | Closed account | `(800, 100.0, "Closed")` | `false`, `"Transaction denied: Account is not active."` | `false`, exact message | Pass |
| **TDD-05** | Verified, at \$500 threshold | `(550, 500.0, "Verified")` | `true`, `"Transaction approved."` | `true`, exact message | Pass |
| **TDD-06** | Verified, high value + low score | `(599, 500.01, "Verified")` & `(300, 500.01, "Verified")` | `false`, `"Transaction denied: Credit score below 600 threshold for high-value requests."` | `false`, exact message | Pass |
| **TDD-07** | Verified, high value + valid score | `(600, 750.0, "Verified")` & `(850, 1000.0, "Verified")` | `true`, `"Transaction approved."` | `true`, exact message | Pass |
| **TDD-08** | Verified, minimum valid score | `(300, 250.0, "Verified")` | `true`, `"Transaction approved."` | `true`, exact message | Pass |
| **TDD-09** | Inactive account + invalid score (Rule 1) | `(200, 100.0, "Closed")` & `(900, 750.0, "Suspended")` | `false` immediately (no exception thrown), `"Transaction denied: Account is not active."` | `false`, exact message | Pass |

---

### 1.3 Red → Green → Refactor Progression (Stub + Full Implementation)

All three TDD stages are preserved inside `src/main/java/banking/CreditScoreService.java`:

1. **RED — Stub Code (Tests Written First, Stub Fails Tests):**
   ```java
   public class CreditScoreService {
       public boolean isEligible(int creditScore, double amount, String accountStatus) {
           return false;
       }
       public String getDecisionMessage(int creditScore, double amount, String accountStatus) {
           return "";
       }
   }
   ```
   Running `CreditScoreServiceTest` against the stub caused `TDD-01`, `TDD-02`, `TDD-05`, `TDD-07`, `TDD-08`, and all message assertions to **fail (Red)**, proving the test suite actively verifies every requirement.

2. **GREEN — Full Implementation:**
   Implemented the state check, range check (`300–850`), `<= 500.0` pass-through, and `creditScore >= 600` threshold check in both `isEligible()` and `getDecisionMessage()`, bringing all tests to **pass (Green)**.

3. **REFACTOR — Remove Duplication & Enforce Rule Order:**
   - Extracted the duplicated range check into a private helper `checkScoreRange(int creditScore)`.
   - Reordered the guard checks so **Rule 1** (`Suspended` / `Closed` immediate rejection) executes *before* `checkScoreRange()`, ensuring inactive accounts return `false` regardless of credit score (`TDD-09`), while maintaining **100% line and branch coverage (`20/20` branches)** in JaCoCo.

---

### 1.4 TDD Summary (Narrative Report)

Building `CreditScoreService` using Test-Driven Development changed how we designed the feature compared to writing code first:

- **Clarifying Edge Cases Up Front:** Translating the specification into JUnit tests *before* writing logic forced us to pin down exact boundaries immediately (`299` vs `300`, `850` vs `851`, `500.00` vs `500.01`, `599` vs `600`) and exact user-facing messages.
- **Catching Subtle Rule-Priority Bugs Early:** Reviewing the test suite against Section 7 Rule 1 revealed that validating the score range before checking account status caused an invalid score on a `Closed` account to throw an exception instead of returning `false` immediately. Adding `TDD-09` turned that requirement into a permanent regression guard.
- **Safe Refactoring:** Once the tests were green, extracting `checkScoreRange()` and reordering guards took seconds with full confidence because the 9 automated tests confirmed zero regressions and 100% branch coverage (`20/20` branches).
- **Key Takeaway:** Writing tests first produced a smaller, cleaner API (`isEligible` + `getDecisionMessage`) with zero dead code and direct traceability from every business rule to a passing test case.

---

## Part 2: Integration Testing (`BankingIntegrationTest.java`)

Tests the full **GUI Request → `ClientController` → `AccountService` → `Account`** workflow using both real service instances and **Mockito mocks** (`mock(AccountService.class)` + `when(...)` + `verify(...)`) to verify delegation and exact response messages.

| Test ID | Type | Precondition | Input / Action | Expected Result | Actual Result | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **INT-01** | Real stack | `ACC-VER-1` Verified, bal `1500` | `handleDeposit("ACC-VER-1", 250)` | `"Deposit successful"`, bal `1750.0` | `"Deposit successful"`, bal `1750.0` | Pass |
| **INT-02** | Real stack | `ACC-CLO` Closed (`500`), `ACC-VER-1` (`1500`) | `handleDeposit("ACC-CLO", 100)` & `handleDeposit("ACC-VER-1", -25)` | `"Deposit failed: Invalid amount or account closed"`, balances unchanged | Exact failure message, balances unchanged | Pass |
| **INT-03** | Real stack | Verified (`1500`), Suspended (`500`), Verified (`200`) | `handleWithdrawal`: `300` ok, `50` on Suspended, `500` overdraft | `"Withdrawal successful"` (`1200`), failure messages on Suspended & overdraft | Exact messages & balances | Pass |
| **INT-04** | Real stack | `ACC-VER-1` (`1500`), `ACC-VER-2` (`200`) | `handleTransfer("ACC-VER-1", "ACC-VER-2", 1000)` | `"Transfer successful"`, bal `500` & `1200` | `"Transfer successful"`, bal `500` & `1200` | Pass |
| **INT-05** | Real stack | `ACC-VER-1` (`1500`), `ACC-VER-2` (`200`) | `handleTransfer` `1000.01` (over limit) & target `"NO-SUCH-ACC"` | Over-limit error message & `"Transfer failed: Account not found"` | Exact messages, balances unchanged | Pass |
| **INT-06** | Real stack | Non-existent `"MISSING"` | `handleDeposit` & `handleWithdrawal` on `"MISSING"` | Safe failure messages (no `NullPointerException`) | Exact failure messages | Pass |
| **INT-07** | Mockito mock | Mocked `AccountService` | `handleDeposit` returning `true` (`ACC-1001`) & `false` (`ACC-1003`) | Returns exact success/failure GUI messages; `verify()` confirms service calls | Exact messages & Mockito verifications pass | Pass |
| **INT-08** | Mockito mock | Mocked `AccountService` | `handleWithdrawal` returning `true` (`ACC-1001`) & `false` (`ACC-1002`) | Returns exact success/failure GUI messages; `verify()` confirms service calls | Exact messages & Mockito verifications pass | Pass |
| **INT-09** | Mockito mock | Mocked `AccountService` returning `src` & `dst` | `handleTransfer("ACC-1001", "ACC-1005", 300)` | Returns `"Transfer successful"`, balances `700` & `500`, `findAccount` verified | Exact message, balances & Mockito verifications pass | Pass |
