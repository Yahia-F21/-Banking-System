package com.banking;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Nested;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Section D: State-Based Testing for the Banking System Account Lifecycle.
 * Covers valid transitions, guard conditions, illegal transitions, state-dependent
 * actions (including Suspended transaction attempts), full lifecycle paths, and
 * spec-vs-implementation defects in the provided Account.java snippet.
 */
@DisplayName("Section D - State-Based Testing")
class StateBasedTest {

    // =========================================================================
    // 1. Valid State Transitions & Guard Conditions
    // =========================================================================
    @Nested
    @DisplayName("Valid Transitions & Guard Conditions")
    class ValidTransitions {

        @Test
        @DisplayName("ST01: Register with valid onboarding data enters Unverified state")
        void registerValidDataStartsUnverified() {
            AccountLifecycle acc = AccountLifecycle.register("John Doe", 500.0);

            assertEquals(AccountLifecycle.UNVERIFIED, acc.getStatus());
            assertEquals(500.0, acc.getBalance(), 0.001);
        }

        @Test
        @DisplayName("ST02: Register with invalid onboarding data fails guard condition")
        void registerInvalidDataThrowsException() {
            assertThrows(IllegalArgumentException.class, () -> AccountLifecycle.register("", 100.0));
            assertThrows(IllegalArgumentException.class, () -> AccountLifecycle.register("John Doe", -50.0));
        }

        @Test
        @DisplayName("ST03: Unverified --AdminVerify [KYC verified]--> Verified")
        void unverifiedToVerifiedOnAdminVerify() {
            AccountLifecycle acc = AccountLifecycle.register("John Doe", 500.0);

            assertFalse(acc.adminVerify(false), "Guard failed: KYC not verified");
            assertEquals(AccountLifecycle.UNVERIFIED, acc.getStatus());

            assertTrue(acc.adminVerify(true), "Guard passed: KYC verified");
            assertEquals(AccountLifecycle.VERIFIED, acc.getStatus());
        }

        @Test
        @DisplayName("ST04: Unverified --AdminReject [invalid/timeout]--> Closed")
        void unverifiedToClosedOnAdminReject() {
            AccountLifecycle acc = AccountLifecycle.register("John Doe", 0.0);

            assertFalse(acc.adminReject(false), "Guard failed: documents not invalid/timeout");
            assertEquals(AccountLifecycle.UNVERIFIED, acc.getStatus());

            assertTrue(acc.adminReject(true), "Guard passed: invalid documents or timeout");
            assertEquals(AccountLifecycle.CLOSED, acc.getStatus());
        }

        @Test
        @DisplayName("ST05: Verified --Violation--> Suspended")
        void verifiedToSuspendedOnViolation() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.VERIFIED);

            assertTrue(acc.violation());
            assertEquals(AccountLifecycle.SUSPENDED, acc.getStatus());
        }

        @Test
        @DisplayName("ST06: Verified --AdminClose--> Closed")
        void verifiedToClosedOnAdminClose() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.VERIFIED);

            assertTrue(acc.adminClose());
            assertEquals(AccountLifecycle.CLOSED, acc.getStatus());
        }

        @Test
        @DisplayName("ST07: Suspended --Appeal [fee paid]--> Verified")
        void suspendedToVerifiedOnAppeal() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.SUSPENDED);

            assertFalse(acc.appeal(false), "Guard failed: appeal fee not paid");
            assertEquals(AccountLifecycle.SUSPENDED, acc.getStatus());

            assertTrue(acc.appeal(true), "Guard passed: appeal submitted & fee paid");
            assertEquals(AccountLifecycle.VERIFIED, acc.getStatus());
        }

        @Test
        @DisplayName("ST08: Suspended --AdminClose--> Closed")
        void suspendedToClosedOnAdminClose() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.SUSPENDED);

            assertTrue(acc.adminClose());
            assertEquals(AccountLifecycle.CLOSED, acc.getStatus());
        }
    }

    // =========================================================================
    // 2. Illegal State Transitions (Blocked in Every State)
    // =========================================================================
    @Nested
    @DisplayName("Illegal State Transitions")
    class IllegalTransitions {

        @Test
        @DisplayName("ST09: Illegal transitions from Unverified (Violation, Appeal, AdminClose)")
        void illegalTransitionsFromUnverified() {
            AccountLifecycle acc = AccountLifecycle.register("John Doe", 500.0);

            assertFalse(acc.violation());
            assertFalse(acc.appeal(true));
            assertFalse(acc.adminClose());
            assertEquals(AccountLifecycle.UNVERIFIED, acc.getStatus());
        }

        @Test
        @DisplayName("ST10: Illegal transitions from Verified (AdminVerify, AdminReject, Appeal)")
        void illegalTransitionsFromVerified() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.VERIFIED);

            assertFalse(acc.adminVerify(true));
            assertFalse(acc.adminReject(true));
            assertFalse(acc.appeal(true));
            assertEquals(AccountLifecycle.VERIFIED, acc.getStatus());
        }

        @Test
        @DisplayName("ST11: Illegal transitions from Suspended (AdminVerify, AdminReject, Violation)")
        void illegalTransitionsFromSuspended() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.SUSPENDED);

            assertFalse(acc.adminVerify(true));
            assertFalse(acc.adminReject(true));
            assertFalse(acc.violation());
            assertEquals(AccountLifecycle.SUSPENDED, acc.getStatus());
        }

        @Test
        @DisplayName("ST12: Closed is terminal - all transitions (including Appeal) are blocked")
        void illegalTransitionsFromClosed() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.CLOSED);

            assertFalse(acc.adminVerify(true));
            assertFalse(acc.adminReject(true));
            assertFalse(acc.violation());
            assertFalse(acc.appeal(true));
            assertFalse(acc.adminClose());
            assertEquals(AccountLifecycle.CLOSED, acc.getStatus());
        }
    }

    // =========================================================================
    // 3. State-Dependent Actions (Allowed vs Illegal per State)
    // =========================================================================
    @Nested
    @DisplayName("State-Dependent Actions")
    class StateDependentActions {

        @Test
        @DisplayName("ST13: Unverified state blocks deposit, withdraw, and transfer")
        void unverifiedBlocksAllTransactions() {
            AccountLifecycle acc = AccountLifecycle.register("John Doe", 500.0);
            AccountLifecycle target = new AccountLifecycle("Jane Doe", 200.0, AccountLifecycle.VERIFIED);

            assertFalse(acc.deposit(100.0));
            assertFalse(acc.withdraw(100.0));
            assertFalse(acc.transfer(target, 100.0));
            assertEquals(500.0, acc.getBalance(), 0.001);
            assertEquals(200.0, target.getBalance(), 0.001);
            assertTrue(acc.viewStatement().contains("Unverified"));
        }

        @Test
        @DisplayName("ST14: Verified state allows deposit, withdraw, transfer (<= $1000), and view")
        void verifiedAllowsAllBankingFeatures() {
            AccountLifecycle acc = new AccountLifecycle("John Doe", 1500.0, AccountLifecycle.VERIFIED);
            AccountLifecycle target = new AccountLifecycle("Jane Doe", 200.0, AccountLifecycle.VERIFIED);

            assertTrue(acc.deposit(500.0));
            assertEquals(2000.0, acc.getBalance(), 0.001);

            assertTrue(acc.withdraw(300.0));
            assertEquals(1700.0, acc.getBalance(), 0.001);

            assertTrue(acc.transfer(target, 1000.0));
            assertEquals(700.0, acc.getBalance(), 0.001);
            assertEquals(1200.0, target.getBalance(), 0.001);

            // Exceeds $1000 transfer limit
            AccountLifecycle richAcc = new AccountLifecycle("Rich", 5000.0, AccountLifecycle.VERIFIED);
            assertFalse(richAcc.transfer(target, 1000.01));

            assertTrue(acc.viewStatement().contains("Verified"));
        }

        @Test
        @DisplayName("ST15: Suspended state is view-only - blocks withdraw, transfer, and deposit")
        void suspendedAccountTryingTransactionIsBlocked() {
            AccountLifecycle suspended = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.SUSPENDED);
            AccountLifecycle target = new AccountLifecycle("Jane Doe", 200.0, AccountLifecycle.VERIFIED);

            assertFalse(suspended.withdraw(100.0), "Withdraw must be blocked when Suspended");
            assertFalse(suspended.transfer(target, 100.0), "Transfer must be blocked when Suspended");
            assertFalse(suspended.deposit(100.0), "Deposit must be blocked in view-only Suspended mode");

            // Balances remain untouched
            assertEquals(1000.0, suspended.getBalance(), 0.001);
            assertEquals(200.0, target.getBalance(), 0.001);

            // View-only access still works
            assertTrue(suspended.viewStatement().contains("Suspended"));
            assertTrue(suspended.viewStatement().contains("$1000.00"));
        }

        @Test
        @DisplayName("ST16: Closed state is view-only - permanently blocks deposit, withdraw, and transfer")
        void closedBlocksAllTransactionsButAllowsViewing() {
            AccountLifecycle closed = new AccountLifecycle("John Doe", 1000.0, AccountLifecycle.CLOSED);
            AccountLifecycle target = new AccountLifecycle("Jane Doe", 200.0, AccountLifecycle.VERIFIED);

            assertFalse(closed.deposit(100.0));
            assertFalse(closed.withdraw(100.0));
            assertFalse(closed.transfer(target, 100.0));

            assertEquals(1000.0, closed.getBalance(), 0.001);
            assertEquals(200.0, target.getBalance(), 0.001);
            assertTrue(closed.viewStatement().contains("Closed"));
        }
    }

    // =========================================================================
    // 4. End-to-End Lifecycle Scenarios
    // =========================================================================
    @Nested
    @DisplayName("End-to-End State Lifecycle Scenarios")
    class LifecyclePaths {

        @Test
        @DisplayName("ST17: Full lifecycle Unverified -> Verified -> Suspended -> Appeal -> Verified -> Closed")
        void fullLifecycleWithAppealAndClosure() {
            AccountLifecycle acc = AccountLifecycle.register("John Doe", 500.0);
            assertFalse(acc.deposit(100.0)); // Blocked in Unverified

            assertTrue(acc.adminVerify(true));
            assertTrue(acc.deposit(500.0));  // Allowed in Verified -> 1000
            assertEquals(1000.0, acc.getBalance(), 0.001);

            assertTrue(acc.violation());
            assertFalse(acc.withdraw(200.0)); // Blocked in Suspended

            assertTrue(acc.appeal(true));     // Restored to Verified
            assertTrue(acc.withdraw(200.0));  // Allowed again -> 800
            assertEquals(800.0, acc.getBalance(), 0.001);

            assertTrue(acc.adminClose());     // Closed permanently
            assertFalse(acc.appeal(true));    // Cannot appeal once Closed
            assertFalse(acc.deposit(100.0));
            assertFalse(acc.withdraw(100.0));
            assertEquals(800.0, acc.getBalance(), 0.001);
        }

        @Test
        @DisplayName("ST18: Permanent ban path Unverified -> Verified -> Suspended -> Closed")
        void permanentBanPath() {
            AccountLifecycle acc = AccountLifecycle.register("Alex Smith", 300.0);

            assertTrue(acc.adminVerify(true));
            assertTrue(acc.violation());
            assertTrue(acc.adminClose());
            assertEquals(AccountLifecycle.CLOSED, acc.getStatus());
            assertFalse(acc.appeal(true));
        }
    }

    // =========================================================================
    // 5. Spec-vs-Code Defect Detection on Provided Account.java
    // =========================================================================
    @Nested
    @DisplayName("Defects Found in Provided Account.java")
    class ProvidedAccountDefects {

        @Test
        @DisplayName("DEFECT-01: Provided Account.deposit() allows depositing into a Suspended account (violates View-Only spec)")
        void providedAccountAllowsDepositWhenSuspended() {
            Account raw = new Account(1000.0, "Suspended");

            // Actual behavior of provided Account.java: returns true (spec says Suspended is View-only)
            boolean actualResult = raw.deposit(100.0);

            assertTrue(actualResult, "Documents defect: Account.deposit() only checks Closed, not Suspended");
            assertEquals(1100.0, raw.getBalance(), 0.001);
        }

        @Test
        @DisplayName("DEFECT-02: Provided Account allows deposit and withdraw in Unverified state (violates Unverified spec)")
        void providedAccountAllowsTransactionsWhenUnverified() {
            Account raw = new Account(1000.0, "Unverified");

            // Actual behavior of provided Account.java: neither deposit nor withdraw checks for Unverified
            assertTrue(raw.deposit(100.0), "Documents defect: Account.deposit() does not block Unverified");
            assertTrue(raw.withdraw(50.0), "Documents defect: Account.withdraw() does not block Unverified");
            assertEquals(1050.0, raw.getBalance(), 0.001);
        }
    }
}
