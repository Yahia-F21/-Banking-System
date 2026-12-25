package banking;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Nested;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Section D: State-Based Testing directly against the provided banking.Account class.
 * Tests valid transitions, illegal transitions, state-dependent actions (deposit,
 * withdraw, transfer), full lifecycle paths, and spec-vs-code defects found in Account.java.
 */
@DisplayName("Section D - State-Based Testing (banking.Account)")
class StateBasedTest {

    private static final double TRANSFER_LIMIT = 1000.0;

    // =========================================================================
    // 1. Valid State Transitions (updateStatus)
    // =========================================================================
    @Nested
    @DisplayName("Valid State Transitions")
    class ValidTransitions {

        @Test
        @DisplayName("ST01: Unverified --Verify--> Verified")
        void unverifiedToVerified() {
            Account acc = new Account("ACC-1001", 500.0, "Unverified");

            acc.updateStatus("Verify");

            assertEquals("Verified", acc.getStatus());
        }

        @Test
        @DisplayName("ST02: Verified --Violation--> Suspended")
        void verifiedToSuspended() {
            Account acc = new Account("ACC-1001", 1000.0, "Verified");

            acc.updateStatus("Violation");

            assertEquals("Suspended", acc.getStatus());
        }

        @Test
        @DisplayName("ST03: Verified --AdminAction--> Closed")
        void verifiedToClosed() {
            Account acc = new Account("ACC-1001", 1000.0, "Verified");

            acc.updateStatus("AdminAction");

            assertEquals("Closed", acc.getStatus());
        }

        @Test
        @DisplayName("ST04: Suspended --Appeal--> Verified")
        void suspendedToVerifiedOnAppeal() {
            Account acc = new Account("ACC-1001", 1000.0, "Suspended");

            acc.updateStatus("Appeal");

            assertEquals("Verified", acc.getStatus());
        }

        @Test
        @DisplayName("ST05: Suspended --AdminAction--> Closed")
        void suspendedToClosed() {
            Account acc = new Account("ACC-1001", 1000.0, "Suspended");

            acc.updateStatus("AdminAction");

            assertEquals("Closed", acc.getStatus());
        }

        @Test
        @DisplayName("ST06: Unverified --AdminAction--> Closed (matches AdminReject in lifecycle)")
        void unverifiedToClosedOnAdminAction() {
            Account acc = new Account("ACC-1001", 0.0, "Unverified");

            acc.updateStatus("AdminAction");

            assertEquals("Closed", acc.getStatus());
        }
    }

    // =========================================================================
    // 2. Illegal & Ignored State Transitions
    // =========================================================================
    @Nested
    @DisplayName("Illegal State Transitions")
    class IllegalTransitions {

        @Test
        @DisplayName("ST07: Illegal triggers from Unverified (Violation, Appeal, unknown) keep state Unverified")
        void illegalTransitionsFromUnverified() {
            Account acc = new Account("ACC-1001", 500.0, "Unverified");

            acc.updateStatus("Violation");
            assertEquals("Unverified", acc.getStatus());

            acc.updateStatus("Appeal");
            assertEquals("Unverified", acc.getStatus());

            acc.updateStatus("UnknownTrigger");
            assertEquals("Unverified", acc.getStatus());
        }

        @Test
        @DisplayName("ST08: Illegal triggers from Verified (Verify, Appeal, unknown) keep state Verified")
        void illegalTransitionsFromVerified() {
            Account acc = new Account("ACC-1001", 1000.0, "Verified");

            acc.updateStatus("Verify");
            assertEquals("Verified", acc.getStatus());

            acc.updateStatus("Appeal");
            assertEquals("Verified", acc.getStatus());

            acc.updateStatus("UnknownTrigger");
            assertEquals("Verified", acc.getStatus());
        }

        @Test
        @DisplayName("ST09: Illegal triggers from Suspended (Verify, Violation, unknown) keep state Suspended")
        void illegalTransitionsFromSuspended() {
            Account acc = new Account("ACC-1001", 1000.0, "Suspended");

            acc.updateStatus("Verify");
            assertEquals("Suspended", acc.getStatus());

            acc.updateStatus("Violation");
            assertEquals("Suspended", acc.getStatus());

            acc.updateStatus("UnknownTrigger");
            assertEquals("Suspended", acc.getStatus());
        }

        @Test
        @DisplayName("ST10: Closed is terminal - Verify, Violation, Appeal, and unknown keep state Closed")
        void illegalTransitionsFromClosed() {
            Account acc = new Account("ACC-1001", 1000.0, "Closed");

            acc.updateStatus("Verify");
            assertEquals("Closed", acc.getStatus());

            acc.updateStatus("Violation");
            assertEquals("Closed", acc.getStatus());

            acc.updateStatus("Appeal");
            assertEquals("Closed", acc.getStatus());

            acc.updateStatus("AdminAction");
            assertEquals("Closed", acc.getStatus());

            acc.updateStatus("UnknownTrigger");
            assertEquals("Closed", acc.getStatus());
        }
    }

    // =========================================================================
    // 3. State-Dependent Actions
    // =========================================================================
    @Nested
    @DisplayName("State-Dependent Actions")
    class StateDependentActions {

        @Test
        @DisplayName("ST11: Verified account allows deposit, withdraw, and transfer within $1000 limit")
        void verifiedAllowsAllTransactions() {
            Account source = new Account("ACC-1001", 1500.0, "Verified");
            Account target = new Account("ACC-1002", 200.0, "Verified");

            assertTrue(source.deposit(500.0));
            assertEquals(2000.0, source.getBalance(), 0.001);

            assertTrue(source.withdraw(300.0));
            assertEquals(1700.0, source.getBalance(), 0.001);

            assertTrue(source.transfer(target, 1000.0, TRANSFER_LIMIT));
            assertEquals(700.0, source.getBalance(), 0.001);
            assertEquals(1200.0, target.getBalance(), 0.001);

            // Invalid transfer amounts (<= 0, > balance, > $1000 limit) or Closed/null target fail
            Account rich = new Account("ACC-1003", 5000.0, "Verified");
            Account closedTarget = new Account("ACC-1004", 100.0, "Closed");
            assertFalse(source.transfer(target, 0.0, TRANSFER_LIMIT));
            assertFalse(source.transfer(target, 800.0, TRANSFER_LIMIT)); // exceeds source balance (700)
            assertFalse(rich.transfer(target, 1000.01, TRANSFER_LIMIT));
            assertFalse(rich.transfer(closedTarget, 100.0, TRANSFER_LIMIT));
            assertFalse(rich.transfer(null, 100.0, TRANSFER_LIMIT));
        }

        @Test
        @DisplayName("ST12: Suspended account trying withdraw or transfer is blocked (view still works)")
        void suspendedBlocksWithdrawAndTransfer() {
            Account suspended = new Account("ACC-1001", 1000.0, "Suspended");
            Account target = new Account("ACC-1002", 200.0, "Verified");

            assertFalse(suspended.withdraw(100.0), "Withdraw must be blocked when Suspended");
            assertFalse(suspended.transfer(target, 100.0, TRANSFER_LIMIT), "Transfer must be blocked when Suspended");

            // Balances remain unchanged and view-only getters still work
            assertEquals(1000.0, suspended.getBalance(), 0.001);
            assertEquals(200.0, target.getBalance(), 0.001);
            assertEquals("Suspended", suspended.getStatus());
        }

        @Test
        @DisplayName("ST13: Closed account permanently blocks deposit, withdraw, and transfer (view still works)")
        void closedBlocksAllTransactions() {
            Account closed = new Account("ACC-1001", 1000.0, "Closed");
            Account target = new Account("ACC-1002", 200.0, "Verified");

            assertFalse(closed.deposit(100.0), "Deposit must fail in Closed state");
            assertFalse(closed.withdraw(100.0), "Withdraw must fail in Closed state");
            assertFalse(closed.transfer(target, 100.0, TRANSFER_LIMIT), "Transfer must fail in Closed state");

            assertEquals(1000.0, closed.getBalance(), 0.001);
            assertEquals(200.0, target.getBalance(), 0.001);
            assertEquals("Closed", closed.getStatus());
        }
    }

    // =========================================================================
    // 4. End-to-End State Lifecycle Paths
    // =========================================================================
    @Nested
    @DisplayName("End-to-End Lifecycle Scenarios")
    class LifecyclePaths {

        @Test
        @DisplayName("ST14: Full lifecycle Unverified -> Verified -> Suspended -> Appeal -> Verified -> Closed")
        void fullLifecycleWithAppealAndClosure() {
            Account acc = new Account("ACC-1001", 500.0, "Unverified");
            Account target = new Account("ACC-1002", 100.0, "Verified");

            acc.updateStatus("Verify");
            assertEquals("Verified", acc.getStatus());
            assertTrue(acc.deposit(500.0)); // balance = 1000

            acc.updateStatus("Violation");
            assertEquals("Suspended", acc.getStatus());
            assertFalse(acc.withdraw(200.0));
            assertFalse(acc.transfer(target, 200.0, TRANSFER_LIMIT));

            acc.updateStatus("Appeal");
            assertEquals("Verified", acc.getStatus());
            assertTrue(acc.withdraw(200.0)); // balance = 800
            assertTrue(acc.transfer(target, 300.0, TRANSFER_LIMIT)); // balance = 500, target = 400

            acc.updateStatus("AdminAction");
            assertEquals("Closed", acc.getStatus());
            acc.updateStatus("Appeal"); // Illegal from Closed
            assertEquals("Closed", acc.getStatus());
            assertFalse(acc.deposit(100.0));
            assertFalse(acc.withdraw(100.0));
            assertFalse(acc.transfer(target, 100.0, TRANSFER_LIMIT));

            assertEquals(500.0, acc.getBalance(), 0.001);
            assertEquals(400.0, target.getBalance(), 0.001);
        }

        @Test
        @DisplayName("ST15: Permanent ban path Unverified -> Verified -> Suspended -> Closed")
        void permanentBanPath() {
            Account acc = new Account("ACC-1001", 300.0, "Unverified");

            acc.updateStatus("Verify");
            acc.updateStatus("Violation");
            acc.updateStatus("AdminAction");

            assertEquals("Closed", acc.getStatus());
            acc.updateStatus("Appeal");
            assertEquals("Closed", acc.getStatus());
            assertFalse(acc.withdraw(50.0));
        }
    }

    // =========================================================================
    // 5. Spec-vs-Code Defects Found in Provided banking.Account
    // =========================================================================
    @Nested
    @DisplayName("Defects Found in Provided banking.Account")
    class ProvidedAccountDefects {

        @Test
        @DisplayName("DEFECT-01: deposit() succeeds in Suspended state (violates 'View only' in State Table)")
        void depositAllowedWhenSuspended() {
            Account suspended = new Account("ACC-1001", 1000.0, "Suspended");

            // Actual behavior: Account.deposit() only checks status.equals("Closed")
            boolean actual = suspended.deposit(100.0);

            assertTrue(actual, "Documents defect: deposit() does not block Suspended accounts");
            assertEquals(1100.0, suspended.getBalance(), 0.001);
        }

        @Test
        @DisplayName("DEFECT-02: deposit(), withdraw(), and transfer() all succeed in Unverified state")
        void transactionsAllowedWhenUnverified() {
            Account unverified = new Account("ACC-1001", 1000.0, "Unverified");
            Account target = new Account("ACC-1002", 200.0, "Verified");

            // Actual behavior: Account never checks status.equals("Unverified")
            assertTrue(unverified.deposit(100.0), "Documents defect: deposit() does not block Unverified");
            assertTrue(unverified.withdraw(50.0), "Documents defect: withdraw() does not block Unverified");
            assertTrue(unverified.transfer(target, 50.0, TRANSFER_LIMIT),
                    "Documents defect: transfer() does not block Unverified");
            assertEquals(1000.0, unverified.getBalance(), 0.001);
            assertEquals(250.0, target.getBalance(), 0.001);
        }

        @Test
        @DisplayName("DEFECT-03: transfer() succeeds when target account is Suspended")
        void transferToSuspendedTargetAllowed() {
            Account source = new Account("ACC-1001", 1000.0, "Verified");
            Account suspendedTarget = new Account("ACC-1002", 200.0, "Suspended");

            // Actual behavior: transfer() only checks targetAccount.getStatus().equals("Closed")
            boolean actual = source.transfer(suspendedTarget, 100.0, TRANSFER_LIMIT);

            assertTrue(actual, "Documents defect: transfer() allows crediting a Suspended account");
            assertEquals(900.0, source.getBalance(), 0.001);
            assertEquals(300.0, suspendedTarget.getBalance(), 0.001);
        }
    }
}
