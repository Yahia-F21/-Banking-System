package banking;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

// Section B: White-box tests.
// The comment above each test says which path or branch it covers.
// The path numbers are the same as in the Control Flow Graphs.
class WhiteBoxTest {

    // ---------- Account.deposit() : 3 paths ----------

    // covers: status is Closed = true
    @Test
    @DisplayName("WB-D1 path 1")
    void depositPath1() {
        Account acc = new Account("ACC-1001", 100, "Closed");
        assertFalse(acc.deposit(10));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    // covers: Closed = false, amount <= 0 = true
    @Test
    @DisplayName("WB-D2 path 2")
    void depositPath2() {
        Account acc = new Account("ACC-1001", 100, "Verified");
        assertFalse(acc.deposit(-10));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    // covers: both conditions false, balance is updated
    @Test
    @DisplayName("WB-D3 path 3")
    void depositPath3() {
        Account acc = new Account("ACC-1001", 100, "Verified");
        assertTrue(acc.deposit(10));
        assertEquals(110, acc.getBalance(), 0.001);
    }

    // ---------- Account.withdraw() : 5 paths ----------

    // covers: status is Closed = true
    @Test
    @DisplayName("WB-W1 path 1")
    void withdrawPath1() {
        Account acc = new Account("ACC-1001", 100, "Closed");
        assertFalse(acc.withdraw(10));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    // covers: status is Suspended = true (suspended account check)
    @Test
    @DisplayName("WB-W2 path 2")
    void withdrawPath2() {
        Account acc = new Account("ACC-1001", 100, "Suspended");
        assertFalse(acc.withdraw(10));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    // covers: amount <= 0 = true (negative amount check)
    @Test
    @DisplayName("WB-W3 path 3")
    void withdrawPath3() {
        Account acc = new Account("ACC-1001", 100, "Verified");
        assertFalse(acc.withdraw(-10));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    // covers: amount > balance = true (overdraft check)
    @Test
    @DisplayName("WB-W4 path 4")
    void withdrawPath4() {
        Account acc = new Account("ACC-1001", 100, "Verified");
        assertFalse(acc.withdraw(150));
        assertEquals(100, acc.getBalance(), 0.001);
    }

    // covers: all conditions false, balance is updated
    @Test
    @DisplayName("WB-W5 path 5")
    void withdrawPath5() {
        Account acc = new Account("ACC-1001", 100, "Verified");
        assertTrue(acc.withdraw(40));
        assertEquals(60, acc.getBalance(), 0.001);
    }

    // ---------- Account.transfer() : one test per condition ----------

    // covers: source Closed = true
    @Test
    @DisplayName("WB-T1 condition 1")
    void transferCondition1() {
        Account source = new Account("ACC-1001", 100, "Closed");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 10, 1000));
        assertEquals(100, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    // covers: source Suspended = true
    @Test
    @DisplayName("WB-T2 condition 2")
    void transferCondition2() {
        Account source = new Account("ACC-1001", 100, "Suspended");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 10, 1000));
        assertEquals(100, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    // covers: amount <= 0 = true
    @Test
    @DisplayName("WB-T3 condition 3")
    void transferCondition3() {
        Account source = new Account("ACC-1001", 100, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, -10, 1000));
        assertEquals(100, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    // covers: amount > transferLimit = true
    @Test
    @DisplayName("WB-T4 condition 4")
    void transferCondition4() {
        Account source = new Account("ACC-1001", 5000, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 1001, 1000));
        assertEquals(5000, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    // covers: amount > balance = true
    @Test
    @DisplayName("WB-T5 condition 5")
    void transferCondition5() {
        Account source = new Account("ACC-1001", 100, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 150, 1000));
        assertEquals(100, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    // covers: target == null = true
    @Test
    @DisplayName("WB-T6 condition 6")
    void transferCondition6() {
        Account source = new Account("ACC-1001", 100, "Verified");
        assertFalse(source.transfer(null, 10, 1000));
        assertEquals(100, source.getBalance(), 0.001);
    }

    // covers: target Closed = true
    @Test
    @DisplayName("WB-T7 condition 7")
    void transferCondition7() {
        Account source = new Account("ACC-1001", 100, "Verified");
        Account target = new Account("ACC-1005", 200, "Closed");
        assertFalse(source.transfer(target, 10, 1000));
        assertEquals(100, source.getBalance(), 0.001);
        assertEquals(200, target.getBalance(), 0.001);
    }

    // covers: all conditions false
    @Test
    @DisplayName("WB-T8 condition 8")
    void transferCondition8() {
        Account source = new Account("ACC-1001", 100, "Verified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertTrue(source.transfer(target, 10, 1000));
        assertEquals(90, source.getBalance(), 0.001);
        assertEquals(210, target.getBalance(), 0.001);
    }

    // ---------- TransactionProcessor : 7 paths ----------
    // validateTransactionMetrics(amount, balance, status, creditScore)

    // covers: status is Closed = true
    @Test
    @DisplayName("WB-P1 path 1")
    void processorPath1() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(50, 1000, "Closed", 700));
    }

    // covers: amount <= 0 = true
    @Test
    @DisplayName("WB-P2 path 2")
    void processorPath2() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(-50, 1000, "Verified", 700));
    }

    // covers: Suspended = true, amount > 100 = true
    @Test
    @DisplayName("WB-P3 path 3")
    void processorPath3() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(150, 1000, "Suspended", 700));
    }

    // covers: Suspended = true, amount > 100 = false, credit < 600 = false
    @Test
    @DisplayName("WB-P4 path 4")
    void processorPath4() {
        assertTrue(TransactionProcessor.validateTransactionMetrics(50, 1000, "Suspended", 700));
    }

    // covers: Suspended = false, credit < 600 = false
    @Test
    @DisplayName("WB-P5 path 5")
    void processorPath5() {
        assertTrue(TransactionProcessor.validateTransactionMetrics(800, 1000, "Verified", 700));
    }

    // covers: credit < 600 = true, amount > 500 = true
    @Test
    @DisplayName("WB-P6 path 6")
    void processorPath6() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(800, 1000, "Verified", 550));
    }

    // covers: credit < 600 = true, amount > 500 = false
    @Test
    @DisplayName("WB-P7 path 7")
    void processorPath7() {
        assertTrue(TransactionProcessor.validateTransactionMetrics(300, 1000, "Verified", 550));
    }

    // boundary checks on the four numbers inside the code: 100, 500 and 600

    @Test
    @DisplayName("WB-P8 Suspended, exactly 100")
    void processorBoundary1() {
        assertTrue(TransactionProcessor.validateTransactionMetrics(100, 1000, "Suspended", 700));
    }

    @Test
    @DisplayName("WB-P9 Suspended, 100.01")
    void processorBoundary2() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(100.01, 1000, "Suspended", 700));
    }

    @Test
    @DisplayName("WB-P10 credit 599, exactly 500")
    void processorBoundary3() {
        assertTrue(TransactionProcessor.validateTransactionMetrics(500, 1000, "Verified", 599));
    }

    @Test
    @DisplayName("WB-P11 credit 599, 500.01")
    void processorBoundary4() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(500.01, 1000, "Verified", 599));
    }

    @Test
    @DisplayName("WB-P12 credit 600, 500.01")
    void processorBoundary5() {
        assertTrue(TransactionProcessor.validateTransactionMetrics(500.01, 1000, "Verified", 600));
    }

    // ---------- AccountService.findAccount() : loop testing ----------
    // TransactionProcessor has no loops. The only loop in the package is here.

    // covers: loop runs 0 times
    @Test
    @DisplayName("WB-L1 empty list")
    void loop1() {
        AccountService service = new AccountService();
        assertNull(service.findAccount("ACC-1001"));
    }

    // covers: loop runs 1 time, equals = true
    @Test
    @DisplayName("WB-L2 found first")
    void loop2() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 100, "Verified"));
        assertEquals("ACC-1001", service.findAccount("ACC-1001").getAccountNumber());
    }

    // covers: loop runs 1 time, equals = false
    @Test
    @DisplayName("WB-L3 not found")
    void loop3() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 100, "Verified"));
        assertNull(service.findAccount("ACC-1009"));
    }

    // covers: loop runs 3 times, found in the last one
    @Test
    @DisplayName("WB-L4 found last")
    void loop4() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 100, "Verified"));
        service.addAccount(new Account("ACC-1002", 100, "Verified"));
        service.addAccount(new Account("ACC-1003", 100, "Verified"));
        assertEquals("ACC-1003", service.findAccount("ACC-1003").getAccountNumber());
    }

    // ---------- AccountService and ClientController branches ----------

    // covers: success = true
    @Test
    @DisplayName("WB-C1 deposit message")
    void controllerDepositOk() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleDeposit("ACC-1001", 100);
        assertEquals("Deposit successful", message);
    }

    // covers: account not found, success = false
    @Test
    @DisplayName("WB-C2 deposit to a missing account")
    void controllerDepositFail() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleDeposit("ACC-9999", 100);
        assertEquals("Deposit failed: Invalid amount or account closed", message);
    }

    // covers: success = true
    @Test
    @DisplayName("WB-C3 withdraw message")
    void controllerWithdrawOk() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleWithdrawal("ACC-1001", 100);
        assertEquals("Withdrawal successful", message);
    }

    // covers: account not found, success = false
    @Test
    @DisplayName("WB-C4 withdraw from a missing account")
    void controllerWithdrawFail() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleWithdrawal("ACC-9999", 100);
        assertEquals("Withdrawal failed: Insufficient funds, suspended/closed account, or invalid amount", message);
    }

    // covers: source == null = true
    @Test
    @DisplayName("WB-C5 transfer from a missing account")
    void controllerNoSource() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleTransfer("ACC-9999", "ACC-1005", 100);
        assertEquals("Transfer failed: Account not found", message);
    }

    // covers: target == null = true
    @Test
    @DisplayName("WB-C6 transfer to a missing account")
    void controllerNoTarget() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleTransfer("ACC-1001", "ACC-9999", 100);
        assertEquals("Transfer failed: Account not found", message);
    }

    // covers: success = true
    @Test
    @DisplayName("WB-C7 transfer message")
    void controllerTransferOk() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleTransfer("ACC-1001", "ACC-1005", 100);
        assertEquals("Transfer successful", message);
    }

    // covers: success = false
    @Test
    @DisplayName("WB-C8 transfer over the limit")
    void controllerTransferFail() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleTransfer("ACC-1005", "ACC-1001", 1500);
        assertTrue(message.startsWith("Transfer failed: Check status, balance, or transfer limit"));
    }
}
