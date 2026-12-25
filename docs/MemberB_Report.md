# Member B (Member 2) Report — State-Based Testing & Mutation Testing

**Course:** CSE341 / CSE338 / CSE225 — Software Testing, Validation, and Verification (Fall 2026)  
**Owner:** Member B — State & Mutation Tester (State-Based 20% + Mutation 10% + Docs 5%)  
**Code Files (package `banking`):**
- Original provided classes (unmodified): `src/main/java/banking/Account.java`, `AccountService.java`, `ClientController.java`, `TransactionProcessor.java`
- Mutation Task 1 JUnit suite (shared with Member A): `src/test/java/banking/AccountTest.java`
- State-Based JUnit suite: `src/test/java/banking/StateBasedTest.java`
- Manual mutants & runner (Tasks 2–4): `src/test/java/banking/mutants/AccountM1.java` – `AccountM8.java`, `MutationExecutionTest.java`

---

## Part 1: State-Based Testing (Section D)

### 1.1 Account Lifecycle State Diagram

```
Unverified --Verify--> Verified --Violation--> Suspended --AdminAction--> Closed
Unverified --AdminAction--> Closed   |   Verified --AdminAction--> Closed
Suspended  --Appeal--> Verified
```

*(Note: In the provided `banking.Account` code, `updateStatus(trigger)` implements the 4 triggers `"Verify"`, `"Violation"`, `"AdminAction"`, and `"Appeal"`. In the supplementary specification document, these map to `AdminVerify`, `Violation`, `AdminClose` / `AdminReject`, and `Appeal`.)*

### 1.2 Complete State Transition & Action Matrix

Every account state crossed with every `updateStatus(trigger)` event and banking action on `banking.Account`:

| Current State | Event / Action | Expected Behavior (Spec) | Actual Behavior (`banking.Account`) | Target State |
| :--- | :--- | :--- | :--- | :--- |
| **Unverified** | `updateStatus("Verify")` | Allowed → Verified | Status becomes `"Verified"` | **Verified** |
| **Unverified** | `updateStatus("AdminAction")` | Allowed (AdminReject) → Closed | Status becomes `"Closed"` | **Closed** |
| **Unverified** | `updateStatus("Violation")` | Illegal transition | Ignored; stays `"Unverified"` | **Unverified** |
| **Unverified** | `updateStatus("Appeal")` | Illegal transition | Ignored; stays `"Unverified"` | **Unverified** |
| **Unverified** | `deposit / withdraw / transfer` | Illegal (no transactions permitted) | **DEFECT-02:** All 3 return `true`! | **Unverified** |
| **Verified** | `updateStatus("Violation")` | Allowed → Suspended | Status becomes `"Suspended"` | **Suspended** |
| **Verified** | `updateStatus("AdminAction")` | Allowed → Closed | Status becomes `"Closed"` | **Closed** |
| **Verified** | `updateStatus("Verify" / "Appeal")` | Illegal transition | Ignored; stays `"Verified"` | **Verified** |
| **Verified** | `deposit(amount > 0)` | Allowed, balance += amount | Returns `true`, balance updated | **Verified** |
| **Verified** | `withdraw(0 < amount <= balance)` | Allowed, balance -= amount | Returns `true`, balance updated | **Verified** |
| **Verified** | `transfer(target, 0 < amt <= min(bal, 1000))` | Allowed if target not Closed | Returns `true`, funds moved | **Verified** |
| **Suspended** | `updateStatus("Appeal")` | Allowed → Verified | Status becomes `"Verified"` | **Verified** |
| **Suspended** | `updateStatus("AdminAction")` | Allowed → Closed | Status becomes `"Closed"` | **Closed** |
| **Suspended** | `updateStatus("Verify" / "Violation")` | Illegal transition | Ignored; stays `"Suspended"` | **Suspended** |
| **Suspended** | `withdraw()` / `transfer()` | Illegal (view-only) | Returns `false`, balance unchanged | **Suspended** |
| **Suspended** | `deposit(amount > 0)` | Illegal (view-only per State Table) | **DEFECT-01:** Returns `true`, balance increases! | **Suspended** |
| **Suspended** | `getBalance()` / `getStatus()` | Allowed (view-only) | Returns balance & status | **Suspended** |
| **Closed** | `updateStatus("Verify" / "Violation" / "Appeal")` | Illegal (terminal state) | Ignored; stays `"Closed"` | **Closed** |
| **Closed** | `deposit / withdraw / transfer` | Illegal (permanently blocked) | Returns `false`, balance unchanged | **Closed** |
| **Closed** | `getBalance()` / `getStatus()` | Allowed (view-only) | Returns balance & status | **Closed** |

---

### 1.3 State-Based Test Scenarios & Results (`StateBasedTest.java`)

| Test ID | Precondition | Input / Action | Expected Result | Actual Result | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ST01** | `Unverified`, bal `500` | `updateStatus("Verify")` | Status = `Verified` | Status = `Verified` | Pass |
| **ST02** | `Verified`, bal `1000` | `updateStatus("Violation")` | Status = `Suspended` | Status = `Suspended` | Pass |
| **ST03** | `Verified`, bal `1000` | `updateStatus("AdminAction")` | Status = `Closed` | Status = `Closed` | Pass |
| **ST04** | `Suspended`, bal `1000` | `updateStatus("Appeal")` | Status = `Verified` | Status = `Verified` | Pass |
| **ST05** | `Suspended`, bal `1000` | `updateStatus("AdminAction")` | Status = `Closed` | Status = `Closed` | Pass |
| **ST06** | `Unverified`, bal `0` | `updateStatus("AdminAction")` | Status = `Closed` | Status = `Closed` | Pass |
| **ST07** | `Unverified` | `Violation`, `Appeal`, `UnknownTrigger` | Stays `Unverified` | Stays `Unverified` | Pass |
| **ST08** | `Verified` | `Verify`, `Appeal`, `UnknownTrigger` | Stays `Verified` | Stays `Verified` | Pass |
| **ST09** | `Suspended` | `Verify`, `Violation`, `UnknownTrigger` | Stays `Suspended` | Stays `Suspended` | Pass |
| **ST10** | `Closed` | `Verify`, `Violation`, `Appeal`, `AdminAction`, `Unknown` | Stays `Closed` (terminal) | Stays `Closed` | Pass |
| **ST11** | `Verified`, bal `1500` | `deposit(500)`, `withdraw(300)`, `transfer(1000)`, invalid transfers (`0`, `> bal`, `1000.01`, `Closed`/`null` target) | Valid ops `true` (bal `700`); invalid transfers `false` | Valid ops `true` (bal `700`); invalid transfers `false` | Pass |
| **ST12** | `Suspended`, bal `1000` | `withdraw(100)`, `transfer(target, 100, 1000)` | Both `false`; balance stays `1000.0`; getters work | Both `false`; balance = `1000.0`; status = `Suspended` | Pass |
| **ST13** | `Closed`, bal `1000` | `deposit(100)`, `withdraw(100)`, `transfer(target, 100, 1000)` | All 3 `false`; balance stays `1000.0` | All 3 `false`; balance = `1000.0` | Pass |
| **ST14** | `Unverified`, bal `500` | `Verify -> deposit -> Violation -> withdraw/transfer -> Appeal -> withdraw/transfer -> AdminAction -> Appeal/ops` | Transitions & actions follow lifecycle; final bal `500.0` | Final status `Closed`, bal `500.0`, `Appeal` ignored | Pass |
| **ST15** | `Unverified`, bal `300` | `Verify -> Violation -> AdminAction -> Appeal -> withdraw(50)` | Ends `Closed`; `Appeal` ignored; `withdraw` returns `false` | Status `Closed`; `withdraw` returned `false` | Pass |

### 1.4 Key Question: What happens if a Suspended account tries a transaction?

- **Withdraw & Transfer (`ST12`):** Blocked immediately (`return false`). Neither the source nor target balance changes, and the account remains `Suspended` with read-only access (`getBalance()`, `getStatus()`) still working until an `"Appeal"` restores it to `Verified`.
- **Deposit (`DEFECT-01`):** In the provided `Account.java`, `deposit()` only checks `status.equals("Closed") || amount <= 0` and **fails to check `"Suspended"`**, so `deposit(100)` unexpectedly returns `true` and adds to the balance even though the State-Based Testing table specifies `Suspended` as **View only**.

### 1.5 Spec-vs-Code Defects Found in Provided `banking.Account`

Testing `banking.Account` directly against the project specifications uncovered **3 real defects** (verified by `StateBasedTest$ProvidedAccountDefects`):

1. **DEFECT-01 — Deposit allowed when `Suspended`:** `Account.deposit()` checks `if (status.equals("Closed") || amount <= 0)` and omits `"Suspended"`. Depositing `100.0` on a `Suspended` account returns `true` (balance `1000.0 → 1100.0`), violating the State Table which marks `Suspended` as **"View only"**.
2. **DEFECT-02 — All transactions allowed when `Unverified`:** `deposit()`, `withdraw()`, and `transfer()` never check `status.equals("Unverified")`. An `Unverified` account can deposit, withdraw, and transfer money, violating Section 3 (*"Unverified: Initial state upon registration. No deposits or withdrawals permitted."*).
3. **DEFECT-03 — Transfer allowed into a `Suspended` target account:** `Account.transfer()` only checks `targetAccount.getStatus().equals("Closed")` and then calls `targetAccount.deposit(amount)`. Because of DEFECT-01, transferring money into a `Suspended` account succeeds (`return true`) and modifies the suspended account's balance.

---

## Part 2: Mutation Testing

### Task 1 — Original Test Suite Results (`AccountTest.java`)

All 11 test cases executed against the unmodified `banking.Account` (combined with `StateBasedTest`, JaCoCo reports **100% instruction, 100% line, 100% method, and 100% branch coverage** on `banking.Account`):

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
| **MT10** | `Verified`, balance = `1000.0` | `withdraw(0.0)`, `withdraw(-50.0)` | `false`, balance = `1000.0` | `false`, balance = `1000.0` | Pass |
| **MT11** | `Verified`, balance = `500.0` | `setStatus("Suspended")`, `withdraw(50.0)` | `false`, balance = `500.0` | `false`, balance = `500.0` | Pass |

---

### Task 2 — Manual Mutants Created (`M1` – `M8`)

Each mutant introduces one small syntactic change to `banking.Account` and lives in `src/test/java/banking/mutants/`:

| Mutant ID | Mutation Target | Original Statement | Mutated Statement | Defect Represented | Detecting Test Input |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **M1** | Deposit boundary | `if (status.equals("Closed") \|\| amount <= 0)` | `if (status.equals("Closed") \|\| amount < 0)` | Allows zero-value deposits (`amount == 0`) | `MT03`: `deposit(0.0)` on `Verified` |
| **M2** | Deposit status check | `if (status.equals("Closed") \|\| amount <= 0)` | `if (amount <= 0)` | Removes `Closed` check; allows depositing into closed accounts | `MT07`: `deposit(100.0)` on `Closed` |
| **M3** | Deposit calculation | `balance += amount;` | `balance -= amount;` | Subtracts deposited money instead of adding it | `MT01`: `deposit(200.0)` on `Verified` (bal `1000`) |
| **M4** | Withdrawal boundary | `if (amount > balance)` | `if (amount >= balance)` | Off-by-one boundary bug; blocks withdrawing exact available balance | `MT09`: `withdraw(1000.0)` on `Verified` (bal `1000`) |
| **M5** | Withdrawal Suspended check | `if (status.equals("Closed") \|\| status.equals("Suspended") \|\| amount <= 0)` | `if (status.equals("Closed") \|\| amount <= 0)` | Removes `Suspended` check; allows withdrawals from suspended accounts | `MT06`: `withdraw(100.0)` on `Suspended` |
| **M6** | Withdrawal calculation | `balance -= amount;` | `balance += amount;` | Adds withdrawn amount to balance instead of subtracting it | `MT02`: `withdraw(200.0)` on `Verified` (bal `1000`) |
| **M7** | Withdrawal Closed check | `if (status.equals("Closed") \|\| status.equals("Suspended") \|\| amount <= 0)` | `if (status.equals("Suspended") \|\| amount <= 0)` | Removes `Closed` check; allows withdrawals from closed accounts | `MT08`: `withdraw(100.0)` on `Closed` |
| **M8** | Withdrawal relational swap | `if (amount > balance)` | `if (balance < amount)` | None (semantically equivalent relational rewrite) | None (cannot be killed in valid numeric domain) |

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
| **M8** | All tests (`MT01`–`MT10`) | All pass | All pass (identical outputs) | **Equivalent** |

**Justification for Equivalent Mutant (`M8`):**  
For every finite numeric pair `(amount, balance)` in the valid monetary input domain, `amount > balance` is mathematically identical to `balance < amount`. Both expressions evaluate identically on every valid input, so no test case can detect any observable difference. Therefore, `M8` is strictly equivalent and excluded from the denominator.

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

## Part 3: Ready-to-Use Slide Content (3 Slides for Member C)

### Slide 1 — State-Based Testing (Account Lifecycle)
- **What was tested:** All 4 states (`Unverified`, `Verified`, `Suspended`, `Closed`), all 4 triggers (`Verify`, `Violation`, `AdminAction`, `Appeal`), illegal transitions (e.g. `Appeal` from `Closed`), and state-dependent actions (`deposit`, `withdraw`, `transfer`).
- **Suspended Account Question:** `withdraw()` and `transfer()` are blocked and leave balances untouched; read-only status/balance view stays active until `"Appeal"` restores `Verified`.
- **3 Real Defects Found in `banking.Account`:**
  1. `deposit()` succeeds in `Suspended` (violates View-Only spec).
  2. `deposit()`, `withdraw()`, and `transfer()` all succeed in `Unverified`.
  3. `transfer()` allows sending money into a `Suspended` target account.

### Slide 2 — Mutation Testing Design (Tasks 1 & 2)
- **Task 1 Test Suite (`AccountTest.java`):** 11 JUnit 5 tests covering valid deposit/withdraw, `0` and negative amounts, overdraft, exact-balance withdrawal, `Suspended`, `Closed`, and post-operation balance assertions (**100% branch coverage** on `Account.java`).
- **Task 2 Manual Mutants (`M1`–`M8`):** Isolated in `banking.mutants` (original `Account.java` untouched):
  - Boundary mutations (`M1`: `<=` → `<`, `M4`: `>` → `>=`)
  - Missing status checks (`M2`, `M5`, `M7`)
  - Wrong arithmetic operators (`M3`: `+=` → `-=`, `M6`: `-=` → `+=`)
  - Equivalent relational swap (`M8`: `amount > balance` → `balance < amount`)

### Slide 3 — Mutation Results & Score (Tasks 3 & 4)
- **Results (`MutationExecutionTest.java`):**
  - **7 Killed (`M1`–`M7`)** — notably, boundary mutant `M4` is uniquely killed by `MT09` (`withdraw(1000)` when `balance == 1000`).
  - **0 Survived** non-equivalent mutants.
  - **1 Equivalent (`M8`)** — mathematically identical for all finite numbers.
- **Final Mutation Score:** `100 × 7 / (8 − 1) = 100%` (strong fault-detection suite).
