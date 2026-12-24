# Member B (Member 2) Report — State-Based Testing & Mutation Testing

**Course:** CSE341 / CSE338 / CSE225 — Software Testing, Validation, and Verification (Fall 2026)  
**Owner:** Member B — State & Mutation Tester (State-Based 20% + Mutation 10% + Docs 5%)  
**Code Files:**
- Original (unmodified): `src/main/java/com/banking/Account.java`
- Lifecycle state machine: `src/main/java/com/banking/AccountLifecycle.java`
- Mutation Task 1 JUnit suite (shared with Member A): `src/test/java/com/banking/AccountTest.java`
- State-Based JUnit suite: `src/test/java/com/banking/StateBasedTest.java`
- Manual mutants & runner (Tasks 2–4): `src/test/java/com/banking/mutants/AccountM1.java` – `AccountM8.java`, `MutationExecutionTest.java`

---

## Part 1: State-Based Testing (Section D)

### 1.1 Account Lifecycle State Diagram

```
[Initial] --Register [Valid data]--> Unverified
Unverified --AdminVerify [KYC verified]--> Verified
Unverified --AdminReject [Invalid/Timeout]--> Closed
Verified   --Violation [Fraud/Policy]--> Suspended
Verified   --AdminClose [Request/Compliance]--> Closed
Suspended  --Appeal [Appeal & fee paid]--> Verified
Suspended  --AdminClose [Permanent ban]--> Closed
```

### 1.2 Complete State Transition & Action Matrix

Every account state crossed with every lifecycle event and banking action:

| Current State | Event / Action | Guard / Condition | Expected Result | Target State |
| :--- | :--- | :--- | :--- | :--- |
| **[Initial]** | `Register` | Valid name & balance >= 0 | Allowed; account created | **Unverified** |
| **[Initial]** | `Register` | Blank name or balance < 0 | Blocked (`IllegalArgumentException`) | *(none)* |
| **Unverified** | `AdminVerify` | KYC documents verified (`true`) | Allowed (`true`) | **Verified** |
| **Unverified** | `AdminVerify` | KYC not verified (`false`) | Blocked (`false`) | **Unverified** |
| **Unverified** | `AdminReject` | Invalid docs / timeout (`true`) | Allowed (`true`) | **Closed** |
| **Unverified** | `AdminReject` | Guard false (`false`) | Blocked (`false`) | **Unverified** |
| **Unverified** | `Violation` | — | Illegal transition (`false`) | **Unverified** |
| **Unverified** | `Appeal` | — | Illegal transition (`false`) | **Unverified** |
| **Unverified** | `AdminClose` | — | Illegal transition (`false`) | **Unverified** |
| **Unverified** | `Deposit / Withdraw / Transfer` | — | Illegal action (`false`), balance unchanged | **Unverified** |
| **Unverified** | `View Statement` | — | Unavailable message | **Unverified** |
| **Verified** | `Violation` | Fraud / policy violation | Allowed (`true`) | **Suspended** |
| **Verified** | `AdminClose` | Client request / compliance | Allowed (`true`) | **Closed** |
| **Verified** | `AdminVerify / AdminReject / Appeal` | — | Illegal transition (`false`) | **Verified** |
| **Verified** | `Deposit` | `amount > 0` | Allowed (`true`), balance += amount | **Verified** |
| **Verified** | `Withdraw` | `0 < amount <= balance` | Allowed (`true`), balance -= amount | **Verified** |
| **Verified** | `Transfer` | Target Verified, `0 < amount <= min(balance, 1000)` | Allowed (`true`), funds moved | **Verified** |
| **Verified** | `View Statement` | — | Allowed (shows client, status, balance) | **Verified** |
| **Suspended** | `Appeal` | Appeal submitted & fee paid (`true`) | Allowed (`true`) | **Verified** |
| **Suspended** | `Appeal` | Fee not paid (`false`) | Blocked (`false`) | **Suspended** |
| **Suspended** | `AdminClose` | Unresolved violation / ban | Allowed (`true`) | **Closed** |
| **Suspended** | `AdminVerify / AdminReject / Violation` | — | Illegal transition (`false`) | **Suspended** |
| **Suspended** | `Deposit / Withdraw / Transfer` | — | Illegal action (`false`, view-only), balance unchanged | **Suspended** |
| **Suspended** | `View Statement` | — | Allowed (view-only mode) | **Suspended** |
| **Closed** | `AdminVerify / AdminReject / Violation / Appeal / AdminClose` | — | Illegal transition (`false`, terminal state) | **Closed** |
| **Closed** | `Deposit / Withdraw / Transfer` | — | Illegal action (`false`, permanently blocked) | **Closed** |
| **Closed** | `View Statement` | — | Allowed (view-only mode) | **Closed** |

---

### 1.3 State-Based Test Scenarios & Results (`StateBasedTest.java`)

| Test ID | Precondition | Input / Action | Expected Result | Actual Result | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ST01** | Initial | `register("John Doe", 500.0)` | Status = `Unverified`, balance = `500.0` | Status = `Unverified`, balance = `500.0` | Pass |
| **ST02** | Initial | `register("", 100.0)` / `register("John", -50.0)` | Throws `IllegalArgumentException` | Threw `IllegalArgumentException` | Pass |
| **ST03** | `Unverified`, bal `500` | `adminVerify(false)` then `adminVerify(true)` | `false` (stays `Unverified`), then `true` (`Verified`) | `false` (`Unverified`), then `true` (`Verified`) | Pass |
| **ST04** | `Unverified`, bal `0` | `adminReject(false)` then `adminReject(true)` | `false` (stays `Unverified`), then `true` (`Closed`) | `false` (`Unverified`), then `true` (`Closed`) | Pass |
| **ST05** | `Verified`, bal `1000` | `violation()` | `true`, status = `Suspended` | `true`, status = `Suspended` | Pass |
| **ST06** | `Verified`, bal `1000` | `adminClose()` | `true`, status = `Closed` | `true`, status = `Closed` | Pass |
| **ST07** | `Suspended`, bal `1000` | `appeal(false)` then `appeal(true)` | `false` (`Suspended`), then `true` (`Verified`) | `false` (`Suspended`), then `true` (`Verified`) | Pass |
| **ST08** | `Suspended`, bal `1000` | `adminClose()` | `true`, status = `Closed` | `true`, status = `Closed` | Pass |
| **ST09** | `Unverified` | `violation()`, `appeal(true)`, `adminClose()` | All `false`; status remains `Unverified` | All `false`; status = `Unverified` | Pass |
| **ST10** | `Verified` | `adminVerify(true)`, `adminReject(true)`, `appeal(true)` | All `false`; status remains `Verified` | All `false`; status = `Verified` | Pass |
| **ST11** | `Suspended` | `adminVerify(true)`, `adminReject(true)`, `violation()` | All `false`; status remains `Suspended` | All `false`; status = `Suspended` | Pass |
| **ST12** | `Closed` | All 5 transition events including `appeal(true)` | All `false`; status remains `Closed` | All `false`; status = `Closed` | Pass |
| **ST13** | `Unverified`, bal `500` | `deposit(100)`, `withdraw(100)`, `transfer(target, 100)` | All `false`; balance stays `500.0` | All `false`; balance = `500.0` | Pass |
| **ST14** | `Verified`, bal `1500` | `deposit(500)`, `withdraw(300)`, `transfer(1000)`, `transfer(1000.01)` | First 3 `true` (bal `700.0`); over-limit transfer `false` | First 3 `true` (bal `700.0`); over-limit `false` | Pass |
| **ST15** | `Suspended`, bal `1000` | `withdraw(100)`, `transfer(100)`, `deposit(100)`, `viewStatement()` | Transactions all `false` (bal `1000.0`); view allowed | Transactions all `false` (bal `1000.0`); statement shown | Pass |
| **ST16** | `Closed`, bal `1000` | `deposit(100)`, `withdraw(100)`, `transfer(100)`, `viewStatement()` | Transactions all `false` (bal `1000.0`); view allowed | Transactions all `false` (bal `1000.0`); statement shown | Pass |
| **ST17** | Initial | `register -> verify -> deposit -> violation -> appeal -> withdraw -> close` | Transitions & actions follow rules; closed blocks further ops | Final status `Closed`, balance `800.0`, appeal blocked | Pass |
| **ST18** | Initial | `register -> verify -> violation -> adminClose -> appeal(true)` | Ends in `Closed`; subsequent `appeal` returns `false` | Status `Closed`; `appeal` returned `false` | Pass |

### 1.4 Key Question: What happens if a Suspended account tries a transaction?

- **Expected (per State Table & Lifecycle Spec):** The account is in **View-only** mode. `withdraw()` and `transfer()` (and `deposit()` under strict view-only enforcement) must be rejected (`false`), the balance must remain completely unchanged, and the account must stay in `Suspended` state until an `Appeal` (with fee paid) transitions it back to `Verified`. Viewing the balance/statement remains allowed.
- **Test Evidence (`ST15`):** Executing `withdraw(100)`, `transfer(target, 100)`, and `deposit(100)` on a `Suspended` account with `$1,000.00` returned `false` for all three, kept balance at `$1,000.00`, and still allowed `viewStatement()`.

### 1.5 Spec-vs-Code Defects Found in Provided `Account.java`

Testing the provided `Account.java` snippet against the State Specification uncovered **2 defects** (documented in `StateBasedTest$ProvidedAccountDefects`):

1. **DEFECT-01 (Deposit allowed in `Suspended`):** `Account.deposit()` checks `if (status.equals("Closed") || amount <= 0)` and omits `"Suspended"`. Calling `deposit(100)` on a `Suspended` account returns `true` and changes the balance from `1000.0` to `1100.0`, contradicting the State-Based Testing table which lists `Suspended` as **"View only"**.
2. **DEFECT-02 (Transactions allowed in `Unverified`):** Neither `Account.deposit()` nor `Account.withdraw()` checks for `"Unverified"`. Calling `deposit(100)` and `withdraw(50)` on an `Unverified` account both return `true`, contradicting Section 3 (*"Unverified: Initial state upon registration. No deposits or withdrawals permitted."*).

---

## Part 2: Mutation Testing

### Task 1 — Original Test Suite Results (`AccountTest.java`)

All 10 test cases executed against the unmodified `Account.java` (yielding **100% line coverage** and **100% branch coverage** on `Account.java` via JaCoCo):

| Test ID | Precondition | Input | Expected Result | Actual Result | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MT01** | `Verified`, balance = `1000.0` | `deposit(200.0)` | `true`, balance = `1200.0` | `true`, balance = `1200.0` | Pass |
| **MT02** | `Verified`, balance = `1000.0` | `withdraw(200.0)` | `true`, balance = `800.0` | `true`, balance = `800.0` | Pass |
| **MT03** | `Verified`, balance = `1000.0` | `deposit(0.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT04** | `Verified`, balance = `1000.0` | `deposit(-100.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT05** | `Verified`, balance = `1000.0` | `withdraw(1500.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT06** | `Suspended`, balance = `1000.0` | `withdraw(100.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT07** | `Closed`, balance = `1000.0` | `deposit(100.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT08** | `Closed`, balance = `1000.0` | `withdraw(100.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT09** | `Verified`, balance = `1000.0` | `withdraw(1000.0)` | `true`, balance = `0.0` | `true`, balance = `0.0` | Pass |
| **MT10** | `Verified`, balance = `500.0` | `setStatus("Suspended")`, `withdraw(50.0)` | `false`, balance = `500.0` | `false`, balance = `500.0` | Pass |

---

### Task 2 — Manual Mutants Created (`M1` – `M8`)

Each mutant introduces exactly one small syntactic change to `Account.java` and lives in `src/test/java/com/banking/mutants/`:

| Mutant ID | Mutation Target | Original Statement | Mutated Statement | Defect Represented | Detecting Test Input |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **M1** | Deposit boundary | `if (status.equals("Closed") \|\| amount <= 0) return false;` | `if (status.equals("Closed") \|\| amount < 0) return false;` | Allows zero-value deposits (`amount == 0`) | `MT03`: `deposit(0.0)` on `Verified` |
| **M2** | Deposit status check | `if (status.equals("Closed") \|\| amount <= 0) return false;` | `if (amount <= 0) return false;` | Removes `Closed` check; allows depositing into closed accounts | `MT07`: `deposit(100.0)` on `Closed` |
| **M3** | Deposit calculation | `balance += amount;` | `balance -= amount;` | Subtracts deposited money instead of adding it | `MT01`: `deposit(200.0)` on `Verified` (bal `1000`) |
| **M4** | Withdrawal boundary | `if (amount > balance) return false;` | `if (amount >= balance) return false;` | Off-by-one boundary error; blocks withdrawing full available balance | `MT09`: `withdraw(1000.0)` on `Verified` (bal `1000`) |
| **M5** | Withdrawal Suspended check | `if (status.equals("Closed") \|\| status.equals("Suspended")) return false;` | `if (status.equals("Closed")) return false;` | Removes `Suspended` check; allows withdrawals from suspended accounts | `MT06`: `withdraw(100.0)` on `Suspended` |
| **M6** | Withdrawal calculation | `balance -= amount;` | `balance += amount;` | Adds withdrawn amount to balance instead of subtracting it | `MT02`: `withdraw(200.0)` on `Verified` (bal `1000`) |
| **M7** | Withdrawal Closed check | `if (status.equals("Closed") \|\| status.equals("Suspended")) return false;` | `if (status.equals("Suspended")) return false;` | Removes `Closed` check; allows withdrawals from closed accounts | `MT08`: `withdraw(100.0)` on `Closed` |
| **M8** | Withdrawal relational swap | `if (amount > balance) return false;` | `if (balance < amount) return false;` | None (semantically equivalent relational rewrite) | None (cannot be killed in valid numeric domain) |

---

### Task 3 — Killing the Mutants (`MutationExecutionTest.java`)

| Mutant | Test Input | Original Result | Mutant Result | Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **M1** | `MT03`: `Verified`, bal `1000`, `deposit(0.0)` | `false`, bal `1000.0` | `true`, bal `1000.0` | **Killed** |
| **M2** | `MT07`: `Closed`, bal `1000`, `deposit(100.0)` | `false`, bal `1000.0` | `true`, bal `1100.0` | **Killed** |
| **M3** | `MT01`: `Verified`, bal `1000`, `deposit(200.0)` | `true`, bal `1200.0` | `true`, bal `800.0` | **Killed** |
| **M4** | `MT09`: `Verified`, bal `1000`, `withdraw(1000.0)` | `true`, bal `0.0` | `false`, bal `1000.0` | **Killed** |
| **M5** | `MT06`: `Suspended`, bal `1000`, `withdraw(100.0)` | `false`, bal `1000.0` | `true`, bal `900.0` | **Killed** |
| **M6** | `MT02`: `Verified`, bal `1000`, `withdraw(200.0)` | `true`, bal `800.0` | `true`, bal `1200.0` | **Killed** |
| **M7** | `MT08`: `Closed`, bal `1000`, `withdraw(100.0)` | `false`, bal `1000.0` | `true`, bal `900.0` | **Killed** |
| **M8** | All tests (`MT01`–`MT09`) | All pass | All pass (identical outputs) | **Equivalent** |

**Justification for Equivalent Mutant (`M8`):**  
For every finite real number pair `(amount, balance)` in the valid monetary input domain, `amount > balance` is mathematically identical to `balance < amount`. Both expressions return the exact same boolean value on every valid input, so no test case can produce a differing observable output. Therefore, `M8` is strictly equivalent and excluded from the denominator.

---

### Task 4 — Mutation Score Calculation

$$\text{Mutation Score} = \frac{100 \times \text{Killed Mutants}}{\text{Total Mutants} - \text{Equivalent Mutants}}$$

- **Total Mutants:** `8` (`M1` – `M8`)
- **Killed Mutants:** `7` (`M1` – `M7`)
- **Survived (non-equivalent) Mutants:** `0`
- **Equivalent Mutants:** `1` (`M8`)

$$\text{Mutation Score} = \frac{100 \times 7}{8 - 1} = \frac{700}{7} = \mathbf{100\%}$$

*(Note: Considering only the 6 canonical mutants `M1`–`M6`, the score is also `100 * 6 / (6 - 0) = 100%`.)*

---

## Part 3: Presentation Slide Outline (2–3 Slides for Member C)

- **Slide 1 — State-Based Testing & Transition Matrix:**
  - Show the 4-state account lifecycle (`Unverified → Verified ↔ Suspended → Closed`) and key matrix rows (valid transitions with guards vs. blocked illegal transitions like `Appeal` from `Closed`).
  - Highlight the Suspended-account test (`ST15`) and the **2 defects discovered in `Account.java`** (allows deposit in `Suspended` and transactions in `Unverified`).
- **Slide 2 — Mutation Testing Design (Tasks 1 & 2):**
  - Summary of the 10-case JUnit 5 suite (`AccountTest.java`) covering 100% of branches in `Account.java`.
  - Compact table of the 8 manual mutants (`M1`–`M8`: boundary, status checks, arithmetic operators, and 1 equivalent mutant).
- **Slide 3 — Mutation Results & Score (Tasks 3 & 4):**
  - Kill matrix showing every non-equivalent mutant caught (highlighting how `MT09: withdraw(1000)` uniquely kills boundary mutant `M4`).
  - Final Mutation Score: **100%** (`7 / (8 - 1)`), proving strong fault-detection power.
