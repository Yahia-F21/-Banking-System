package banking;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Mutation Testing - Task 1: Original JUnit Test Suite for banking.Account.
 * Also shared with Member A for branch coverage analysis of Account.java.
 */
@DisplayName("Mutation Task 1 - Original Account Test Suite")
class AccountTest {

    @Test
    @DisplayName("MT01: Valid deposit on Verified account increases balance")
    void testValidDeposit() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        boolean result = account.deposit(200.0);

        assertTrue(result);
        assertEquals(1200.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT02: Valid withdrawal on Verified account decreases balance")
    void testValidWithdrawal() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        boolean result = account.withdraw(200.0);

        assertTrue(result);
        assertEquals(800.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT03: Zero deposit is rejected and balance stays unchanged")
    void testZeroDeposit() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        boolean result = account.deposit(0.0);

        assertFalse(result);
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT04: Negative deposit is rejected and balance stays unchanged")
    void testNegativeDeposit() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        boolean result = account.deposit(-100.0);

        assertFalse(result);
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT05: Withdrawal greater than available balance is rejected")
    void testWithdrawalExceedsBalance() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        boolean result = account.withdraw(1500.0);

        assertFalse(result);
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT06: Withdrawal from Suspended account is rejected")
    void testWithdrawalFromSuspendedAccount() {
        Account account = new Account("ACC-1001", 1000.0, "Suspended");

        boolean result = account.withdraw(100.0);

        assertFalse(result);
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT07: Deposit into Closed account is rejected")
    void testDepositIntoClosedAccount() {
        Account account = new Account("ACC-1001", 1000.0, "Closed");

        boolean result = account.deposit(100.0);

        assertFalse(result);
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT08: Withdrawal from Closed account is rejected")
    void testWithdrawalFromClosedAccount() {
        Account account = new Account("ACC-1001", 1000.0, "Closed");

        boolean result = account.withdraw(100.0);

        assertFalse(result);
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT09: Withdrawal equal to available balance succeeds and leaves zero")
    void testWithdrawalEqualToBalance() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        boolean result = account.withdraw(1000.0);

        assertTrue(result);
        assertEquals(0.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT10: Zero and negative withdrawals are rejected")
    void testZeroAndNegativeWithdrawal() {
        Account account = new Account("ACC-1001", 1000.0, "Verified");

        assertFalse(account.withdraw(0.0));
        assertFalse(account.withdraw(-50.0));
        assertEquals(1000.0, account.getBalance(), 0.001);
    }

    @Test
    @DisplayName("MT11: Changing status via setStatus blocks subsequent withdrawal")
    void testSetStatusBlocksSubsequentWithdrawal() {
        Account account = new Account("ACC-1001", 500.0, "Verified");
        account.setStatus("Suspended");

        boolean result = account.withdraw(50.0);

        assertFalse(result);
        assertEquals("Suspended", account.getStatus());
        assertEquals("ACC-1001", account.getAccountNumber());
        assertEquals(500.0, account.getBalance(), 0.001);
    }
}
