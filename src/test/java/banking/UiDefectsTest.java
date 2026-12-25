package banking;

import static banking.UiHelper.*;
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.WebDriver;

// These tests FAIL ON PURPOSE. Each one shows a bug from the UI bug list
// and saves a screenshot of it in docs/screenshots.
// Run them with:  mvnw test -Pdefects
@Tag("defect")
class UiDefectsTest {

    static WebDriver driver;

    @BeforeAll
    static void start() {
        driver = openBrowser();
    }

    @BeforeEach
    void resetData() {
        reset(driver);
    }

    @AfterAll
    static void stop() {
        driver.quit();
    }

    // types an amount and a target account, then clicks Transfer
    void transfer(String amount, String target) {
        type(driver, "amount", amount);
        type(driver, "targetAccount", target);
        click(driver, "transferButton");
    }

    @Test
    @DisplayName("UB-1 a client must not enter the admin page")
    void clientAsAdmin() throws Exception {
        login(driver, "ACC-1001", "1234", "roleAdmin");
        screenshot(driver, "UB-1");
        assertFalse(driver.getCurrentUrl().endsWith("admin.html"));
    }

    @Test
    @DisplayName("UB-2 the word Infinity must be rejected as an amount")
    void infinityAmount() throws Exception {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "Infinity");
        click(driver, "depositButton");
        // after a refresh the balance is empty: the saved value was destroyed
        driver.navigate().refresh();
        screenshot(driver, "UB-2");
        assertEquals("$1000.00", text(driver, "balance"));
    }

    @Test
    @DisplayName("UB-3 two transfers of 600 in one day are over the daily limit")
    void dailyLimit() throws Exception {
        loginClient(driver, "ACC-1005");
        transfer("600", "ACC-1001");
        transfer("600", "ACC-1001");
        screenshot(driver, "UB-3");
        assertEquals("$4400.00", text(driver, "balance"));
    }

    @Test
    @DisplayName("UB-4 transfer to an Unverified account must be refused")
    void transferToUnverified() throws Exception {
        loginClient(driver, "ACC-1001");
        transfer("100", "ACC-1004");
        screenshot(driver, "UB-4");
        assertEquals("$1000.00", text(driver, "balance"));
    }

    @Test
    @DisplayName("UB-5 an amount with 3 decimals must be rejected")
    void threeDecimals() throws Exception {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "10.555");
        click(driver, "depositButton");
        screenshot(driver, "UB-5");
        assertEquals("$1000.00", text(driver, "balance"));
    }

    @Test
    @DisplayName("UB-6 transfer to the same account must be refused")
    void transferToSelf() throws Exception {
        loginClient(driver, "ACC-1001");
        transfer("100", "ACC-1001");
        screenshot(driver, "UB-6");
        assertNotEquals("Transfer successful", text(driver, "notification"));
    }

    @Test
    @DisplayName("UB-7 an old success message must not stay when a new action fails")
    void oldMessage() throws Exception {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "100");
        click(driver, "depositButton");
        transfer("100", "");
        screenshot(driver, "UB-7");
        assertNotEquals("Deposit successful", text(driver, "notification"));
    }

    @Test
    @DisplayName("UB-8 the audit log must stay after a page refresh")
    void auditLogLost() throws Exception {
        loginAdmin(driver);
        click(driver, "Suspend-ACC-1001");
        driver.navigate().refresh();
        screenshot(driver, "UB-8");
        assertNotEquals("", text(driver, "auditLog"));
    }

    @Test
    @DisplayName("UB-9 the receiver must see the incoming transfer in the statement")
    void incomingStatement() throws Exception {
        loginClient(driver, "ACC-1001");
        transfer("100", "ACC-1005");
        click(driver, "logoutButton");
        loginClient(driver, "ACC-1005");
        click(driver, "statementButton");
        screenshot(driver, "UB-9");
        assertNotEquals("No transactions yet", text(driver, "statement"));
    }

    @Test
    @DisplayName("UB-10 closing an account must ask for confirmation first")
    void closeNoConfirm() throws Exception {
        loginAdmin(driver);
        click(driver, "Close-ACC-1001");
        screenshot(driver, "UB-10");
        assertNotEquals("Closed", text(driver, "status-ACC-1001"));
    }
}
