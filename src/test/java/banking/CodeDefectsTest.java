package banking;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;

// These tests FAIL ON PURPOSE. Each one checks a requirement that the
// given Java code does not follow, so a red test here = a defect found.
// Run them with:  mvnw test -Pdefects
@Tag("defect")
class CodeDefectsTest {

    @Test
    @DisplayName("DEF-1a Unverified account must not deposit")
    void unverifiedDeposit() {
        Account acc = new Account("ACC-1001", 1000, "Unverified");
        assertFalse(acc.deposit(100));
    }

    @Test
    @DisplayName("DEF-1b Unverified account must not withdraw")
    void unverifiedWithdraw() {
        Account acc = new Account("ACC-1001", 1000, "Unverified");
        assertFalse(acc.withdraw(100));
    }

    @Test
    @DisplayName("DEF-1c Unverified account must not transfer")
    void unverifiedTransfer() {
        Account source = new Account("ACC-1001", 1000, "Unverified");
        Account target = new Account("ACC-1005", 200, "Verified");
        assertFalse(source.transfer(target, 100, 1000));
    }

    @Test
    @DisplayName("DEF-2 Unverified account must not receive a transfer")
    void transferToUnverified() {
        Account source = new Account("ACC-1001", 1000, "Verified");
        Account target = new Account("ACC-1005", 200, "Unverified");
        assertFalse(source.transfer(target, 100, 1000));
    }

    @Test
    @DisplayName("DEF-3 Two transfers of 600 in one day are over the daily limit")
    void dailyLimit() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        ClientController controller = new ClientController(service);
        controller.handleTransfer("ACC-1005", "ACC-1001", 600);
        String second = controller.handleTransfer("ACC-1005", "ACC-1001", 600);
        assertNotEquals("Transfer successful", second);
    }

    @Test
    @DisplayName("DEF-4a Deposit of NaN (not a number) must be rejected")
    void depositNaN() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.deposit(Double.NaN));
    }

    @Test
    @DisplayName("DEF-4b Withdrawal of NaN must be rejected")
    void withdrawNaN() {
        Account acc = new Account("ACC-1001", 1000, "Verified");
        assertFalse(acc.withdraw(Double.NaN));
    }

    @Test
    @DisplayName("DEF-5 Transfer error message must show the limit as ($1,000.00)")
    void transferMessage() {
        AccountService service = new AccountService();
        service.addAccount(new Account("ACC-1005", 5000, "Verified"));
        service.addAccount(new Account("ACC-1001", 1000, "Verified"));
        ClientController controller = new ClientController(service);
        String message = controller.handleTransfer("ACC-1005", "ACC-1001", 1500);
        assertEquals("Transfer failed: Check status, balance, or transfer limit ($1,000.00)", message);
    }

    @Test
    @DisplayName("DEF-6 Suspended account must be rejected for any amount")
    void suspendedSmallAmount() {
        assertFalse(TransactionProcessor.validateTransactionMetrics(50, 1000, "Suspended", 700));
    }

    @Test
    @DisplayName("DEF-7a Credit score 299 must throw IllegalArgumentException")
    void creditScoreTooLow() {
        assertThrows(IllegalArgumentException.class,
                () -> TransactionProcessor.validateTransactionMetrics(50, 1000, "Verified", 299));
    }

    @Test
    @DisplayName("DEF-7b Credit score 851 must throw IllegalArgumentException")
    void creditScoreTooHigh() {
        assertThrows(IllegalArgumentException.class,
                () -> TransactionProcessor.validateTransactionMetrics(50, 1000, "Verified", 851));
    }
}
