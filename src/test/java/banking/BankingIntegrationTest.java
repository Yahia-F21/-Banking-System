package banking;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class BankingIntegrationTest {

    private AccountService accountService;
    private ClientController controller;
    private Account verifiedSource;
    private Account verifiedTarget;
    private Account suspendedAccount;
    private Account closedAccount;

    @BeforeEach
    void setUp() {
        accountService = new AccountService();
        controller = new ClientController(accountService);

        verifiedSource = new Account("ACC-VER-1", 1500.0, "Verified");
        verifiedTarget = new Account("ACC-VER-2", 200.0, "Verified");
        suspendedAccount = new Account("ACC-SUS", 500.0, "Suspended");
        closedAccount = new Account("ACC-CLO", 500.0, "Closed");

        accountService.addAccount(verifiedSource);
        accountService.addAccount(verifiedTarget);
        accountService.addAccount(suspendedAccount);
        accountService.addAccount(closedAccount);
    }

    @Test
    //Happy path
    void depositFlowUpdatesBalanceOnVerifiedAccount() {
        String result = controller.handleDeposit("ACC-VER-1", 250.0);

        assertEquals("Deposit successful", result);
        assertEquals(1750.0, verifiedSource.getBalance(), 1e-6);
    }

    @Test
    //Check guard branches
    void depositFlowRejectsClosedAccountAndInvalidAmount() {
        String closedResult = controller.handleDeposit("ACC-CLO", 100.0);
        assertEquals("Deposit failed: Invalid amount or account closed", closedResult);
        assertEquals(500.0, closedAccount.getBalance(), 1e-6);

        String invalidResult = controller.handleDeposit("ACC-VER-1", -25.0);
        assertEquals("Deposit failed: Invalid amount or account closed", invalidResult);
        assertEquals(1500.0, verifiedSource.getBalance(), 1e-6);
    }

    @Test
    //Testing withdrawals
    void withdrawalFlowUpdatesBalanceAndBlocksRestrictedOrOverdraft() {
        String okResult = controller.handleWithdrawal("ACC-VER-1", 300.0);
        assertEquals("Withdrawal successful", okResult);
        assertEquals(1200.0, verifiedSource.getBalance(), 1e-6);

        String suspendedResult = controller.handleWithdrawal("ACC-SUS", 50.0);
        assertEquals("Withdrawal failed: Insufficient funds, suspended/closed account, or invalid amount", suspendedResult);
        assertEquals(500.0, suspendedAccount.getBalance(), 1e-6);

        String overdraftResult = controller.handleWithdrawal("ACC-VER-2", 500.0);
        assertEquals("Withdrawal failed: Insufficient funds, suspended/closed account, or invalid amount", overdraftResult);
        assertEquals(200.0, verifiedTarget.getBalance(), 1e-6);
    }

    @Test
    //Testing Good Transfer
    void transferFlowMovesFundsWithinDailyLimit() {
        String result = controller.handleTransfer("ACC-VER-1", "ACC-VER-2", 1000.0);

        assertEquals("Transfer successful", result);
        assertEquals(500.0, verifiedSource.getBalance(), 1e-6);
        assertEquals(1200.0, verifiedTarget.getBalance(), 1e-6);
    }

    @Test
    //Testing Invalid Transfer
    void transferFlowRejectsOverDailyLimitAndMissingTarget() {
        String overLimitResult = controller.handleTransfer("ACC-VER-1", "ACC-VER-2", 1000.01);
        assertEquals("Transfer failed: Check status, balance, or transfer limit ($1000.0)", overLimitResult);
        assertEquals(1500.0, verifiedSource.getBalance(), 1e-6);
        assertEquals(200.0, verifiedTarget.getBalance(), 1e-6);

        String missingTargetResult = controller.handleTransfer("ACC-VER-1", "NO-SUCH-ACC", 100.0);
        assertEquals("Transfer failed: Account not found", missingTargetResult);
        assertEquals(1500.0, verifiedSource.getBalance(), 1e-6);
    }

    @Test
    //Tests Missing responses
    void missingAccountHandlesDepositAndWithdrawalSafely() {
        assertEquals("Deposit failed: Invalid amount or account closed", controller.handleDeposit("MISSING", 50.0));
        assertEquals("Withdrawal failed: Insufficient funds, suspended/closed account, or invalid amount", controller.handleWithdrawal("MISSING", 50.0));
    }
}