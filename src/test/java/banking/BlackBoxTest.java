package banking;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

// Section A: Black-box tests.
// EP = Equivalence Partitioning, BVA = Boundary Value Analysis.
// The IDs are the same as in the report tables.
class BlackBoxTest {

    // ---------- Equivalence Partitioning: deposit ----------

    @Test
    @DisplayName("EP-D1 valid deposit")
    void validDeposit() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertTrue(acc.deposit(100));
        assertEquals(1100, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-D2 negative deposit (BB01)")
    void negativeDeposit() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.deposit(-100));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-D3 zero deposit")
    void zeroDeposit() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.deposit(0));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-D4 deposit in Closed account")
    void depositClosed() {
        Account acc = new Account("ACC-1001", 1000, "Closed");
        assertFalse(acc.deposit(100));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-D5 deposit in Suspended account")
    void depositSuspended() {
        Account acc = new Account("ACC-1001", 1000, "Suspended");
        assertTrue(acc.deposit(100));
        assertEquals(1100, acc.getBalance(), 0.001);
    }

    // ---------- Equivalence Partitioning: withdraw ----------

    @Test
    @DisplayName("EP-W1 valid withdrawal (BB02)")
    void validWithdraw() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertTrue(acc.withdraw(50));
        assertEquals(950, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-W2 withdrawal over the balance (BB03)")
    void withdrawOverBalance() {
        Account acc = new Account("ACC-1001", 100, "Verified");
        assertFalse(acc.withdraw(500));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-W3 negative withdrawal")
    void negativeWithdraw() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(-50));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-W4 zero withdrawal")
    void zeroWithdraw() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(0));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-W5 withdrawal from Suspended account")
    void withdrawSuspended() {
        Account acc = new Account("ACC-1001", 1000, "Suspended");
        assertFalse(acc.withdraw(50));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-W6 withdrawal from Closed account")
    void withdrawClosed() {
        Account acc = new Account("ACC-1001", 1000, "Closed");
        assertFalse(acc.withdraw(50));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    // ---------- Equivalence Partitioning: transfer (limit = 1000) ----------

    @Test
    @DisplayName("EP-T1 valid transfer")
    void validTransfer() {
        Account source = new Account("ACC-1001", 1000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 300, 1000));
        assertEquals(700, source.getBalance(), 0.001);
        assertEquals(500, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T2 negative transfer")
    void negativeTransfer() {
        Account source = new Account("ACC-1001", 1000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, -300, 1000));
        assertEquals(1000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T3 zero transfer")
    void zeroTransfer() {
        Account source = new Account("ACC-1001", 1000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 0, 1000));
        assertEquals(1000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T4 transfer over the balance")
    void transferOverBalance() {
        Account source = new Account("ACC-1001", 100, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 500, 1000));
        assertEquals(100, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T5 transfer over the limit")
    void transferOverLimit() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 1500, 1000));
        assertEquals(5000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T6 transfer from Suspended account")
    void transferSuspended() {
        Account source = new Account("ACC-1001", 1000, "Suspended");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 300, 1000));
        assertEquals(1000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T7 transfer from Closed account")
    void transferClosed() {
        Account source = new Account("ACC-1001", 1000, "Closed");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 300, 1000));
        assertEquals(1000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T8 transfer to a Closed account")
    void transferToClosed() {
        Account source = new Account("ACC-1001", 1000, "Verified");
        Account target = new Account("ACC-1005", 200, "Closed");
        assertFalse(source.transfer(target, 300, 1000));
        assertEquals(1000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("EP-T9 transfer to a missing account")
    void transferToNull() {
        Account source = new Account("ACC-1001", 1000, "Verified");
        assertFalse(source.transfer(null, 300, 1000));
        assertEquals(1000, source.getBalance(), 0.001);
    }

    // ---------- Boundary Value Analysis: deposit (boundary at 0) ----------

    @Test
    @DisplayName("BVA-D1 just below 0")
    void depositBelowZero() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.deposit(-0.01));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-D2 exactly 0")
    void depositAtZero() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.deposit(0));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-D3 just above 0")
    void depositAboveZero() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertTrue(acc.deposit(0.01));
        assertEquals(1000.01, acc.getBalance(), 0.001);
    }

    // ---------- Boundary Value Analysis: withdraw (balance = 1000) ----------

    @Test
    @DisplayName("BVA-W1 just below 0")
    void withdrawBelowZero() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(-0.01));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-W2 exactly 0")
    void withdrawAtZero() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(0));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-W3 just above 0")
    void withdrawAboveZero() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertTrue(acc.withdraw(0.01));
        assertEquals(999.99, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-W4 balance - 1")
    void withdrawBalanceMinus1() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertTrue(acc.withdraw(999));
        assertEquals(1, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-W5 equal to balance")
    void withdrawAllBalance() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertTrue(acc.withdraw(1000));
        assertEquals(0, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-W6 0.01 over balance")
    void withdrawJustOverBalance() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(1000.01));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-W7 balance + 1")
    void withdrawBalancePlus1() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(1001));
        assertEquals(1000, acc.getBalance(), 0.001);
    }

    // ---------- Boundary Value Analysis: transfer ----------

    @Test
    @DisplayName("BVA-T1 exactly 0")
    void transferAtZero() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 0, 1000));
        assertEquals(5000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T2 just above 0")
    void transferAboveZero() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 0.01, 1000));
        assertEquals(4999.99, source.getBalance(), 0.001);
        assertEquals(200.01, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T3 limit - 1")
    void transferLimitMinus1() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 999, 1000));
        assertEquals(4001, source.getBalance(), 0.001);
        assertEquals(1199, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T4 equal to limit")
    void transferAtLimit() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 1000, 1000));
        assertEquals(4000, source.getBalance(), 0.001);
        assertEquals(1200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T5 0.01 over limit")
    void transferJustOverLimit() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 1000.01, 1000));
        assertEquals(5000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T6 limit + 1")
    void transferLimitPlus1() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 1001, 1000));
        assertEquals(5000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T7 balance - 1")
    void transferBalanceMinus1() {
        Account source = new Account("ACC-1001", 500, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 499, 1000));
        assertEquals(1, source.getBalance(), 0.001);
        assertEquals(699, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T8 equal to balance")
    void transferAllBalance() {
        Account source = new Account("ACC-1001", 500, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 500, 1000));
        assertEquals(0, source.getBalance(), 0.001);
        assertEquals(700, target.getBalance(), 0.001);
    }

    @Test
    @DisplayName("BVA-T9 balance + 1")
    void transferBalancePlus1() {
        Account source = new Account("ACC-1001", 500, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 501, 1000));
        assertEquals(500, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }
}
