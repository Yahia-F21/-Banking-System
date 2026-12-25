package banking;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class TopDownBottomUpTest {

    // Flow 1: Deposit & Withdrawal
    @Test
    void flow1_topDown() {
        // Stub replaces AccountService to test ClientController messages
        AccountServiceStub stub = new AccountServiceStub();
        ClientController ctrl = new ClientController(stub);
        stub.depositOk = true;
        assertEquals("Deposit successful", ctrl.handleDeposit("A1", 100));

        // Real AccountService + Account
        AccountService realSvc = new AccountService();
        Account acc = new Account("A1", 500, "Verified");
        realSvc.addAccount(acc);
        assertEquals("Deposit successful", new ClientController(realSvc).handleDeposit("A1", 200));
        assertEquals(700, acc.getBalance(), 1e-6);
    }

    @Test
    void flow1_bottomUp() {
        // Driver (JUnit) calls Account directly
        Account acc = new Account("A1", 500, "Verified");
        assertTrue(acc.deposit(100));

        // Driver calls real AccountService
        AccountService realSvc = new AccountService();
        realSvc.addAccount(acc);
        assertTrue(realSvc.processWithdrawal("A1", 50));

        // Real ClientController on top
        assertEquals("Withdrawal successful", new ClientController(realSvc).handleWithdrawal("A1", 50));
    }

    // Flow 2: Transfer
    @Test
    void flow2_topDown() {
        // Stub fakes findAccount; real Account runs transfer()
        Account src = new Account("S1", 1000, "Verified");
        Account dst = new Account("D1", 200, "Verified");
        AccountServiceStub stub = new AccountServiceStub();
        stub.foundAccount = src;
        ClientController ctrl = new ClientController(stub);
        assertEquals("Transfer failed: Account not found", ctrl.handleTransfer("S1", "D1", 100));

        // Real AccountService lookup + real transfer
        AccountService realSvc = new AccountService();
        realSvc.addAccount(src);
        realSvc.addAccount(dst);
        assertEquals("Transfer successful", new ClientController(realSvc).handleTransfer("S1", "D1", 300));
    }

    @Test
    void flow2_bottomUp() {
        // Driver calls Account.transfer directly
        Account src = new Account("S1", 1000, "Verified");
        Account dst = new Account("D1", 200, "Verified");
        assertTrue(src.transfer(dst, 200, 1000));

        // Driver calls findAccount, then ClientController
        AccountService realSvc = new AccountService();
        realSvc.addAccount(src);
        realSvc.addAccount(dst);
        assertSame(src, realSvc.findAccount("S1"));
        assertEquals("Transfer successful", new ClientController(realSvc).handleTransfer("S1", "D1", 100));
    }
}