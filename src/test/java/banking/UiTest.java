package banking;

import static banking.UiHelper.*;
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WindowType;

// Section C: UI tests with Selenium for the three pages.
// IDs are the same as in the UI table of the report.
class UiTest {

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

    // ---------- Page 1: Login ----------

    @Test
    @DisplayName("UI-L1 blank client ID")
    void loginBlankId() {
        login(driver, "", "1234", "roleClient");
        assertEquals("Client ID cannot be blank.", text(driver, "clientIdError"));
        assertTrue(driver.getCurrentUrl().endsWith("login.html"));
    }

    @Test
    @DisplayName("UI-L2 wrong client ID formats")
    void loginWrongId() {
        String[] wrongIds = {"1001", "ACC-100", "ACC-10011", "ACC-10A1", "XYZ-1001"};
        for (int i = 0; i < wrongIds.length; i++) {
            login(driver, wrongIds[i], "1234", "roleClient");
            assertEquals("Invalid format. Expected format: ACC-XXXX.", text(driver, "clientIdError"));
        }
        assertTrue(driver.getCurrentUrl().endsWith("login.html"));
    }

    @Test
    @DisplayName("UI-L3 password with 3 characters")
    void passwordShort() {
        login(driver, "ACC-1001", "123", "roleClient");
        assertEquals("Password must be at least 4 characters long.", text(driver, "passwordError"));
    }

    @Test
    @DisplayName("UI-L4 password with 9 characters")
    void passwordLong() {
        login(driver, "ACC-1001", "123456789", "roleClient");
        assertEquals("Password cannot exceed 8 characters.", text(driver, "passwordError"));
    }

    @Test
    @DisplayName("UI-L5 password with a special character")
    void passwordSpecial() {
        login(driver, "ACC-1001", "12@4", "roleClient");
        assertEquals("Password must contain alphanumeric characters only.", text(driver, "passwordError"));
    }

    @Test
    @DisplayName("UI-L6 no role selected")
    void noRole() {
        login(driver, "ACC-1001", "1234", null);
        assertEquals("Please select a user role.", text(driver, "roleError"));
    }

    @Test
    @DisplayName("UI-L7 client goes to the client dashboard (password of 4)")
    void clientRoute() {
        login(driver, "ACC-1001", "1234", "roleClient");
        assertTrue(driver.getCurrentUrl().endsWith("dashboard.html"));
    }

    @Test
    @DisplayName("UI-L8 administrator goes to the admin dashboard (password of 8)")
    void adminRoute() {
        login(driver, "ACC-9000", "12345678", "roleAdmin");
        assertTrue(driver.getCurrentUrl().endsWith("admin.html"));
    }

    // ---------- Page 2: Client dashboard ----------

    @Test
    @DisplayName("UI-D1 Verified account: label and buttons")
    void verifiedAccount() {
        loginClient(driver, "ACC-1001");
        assertEquals("John Doe", text(driver, "clientName"));
        assertEquals("ACC-1001", text(driver, "accountNumber"));
        assertEquals("$1000.00", text(driver, "balance"));
        assertEquals("Verified", text(driver, "statusLabel"));
        assertEquals("rgba(0, 128, 0, 1)", driver.findElement(By.id("statusLabel")).getCssValue("background-color"));
        assertTrue(enabled(driver, "depositButton"));
        assertTrue(enabled(driver, "withdrawButton"));
        assertTrue(enabled(driver, "transferButton"));
    }

    @Test
    @DisplayName("UI-D2 Suspended account: label and buttons")
    void suspendedAccount() {
        loginClient(driver, "ACC-1002");
        assertEquals("Sara Ali", text(driver, "clientName"));
        assertEquals("ACC-1002", text(driver, "accountNumber"));
        assertEquals("$500.00", text(driver, "balance"));
        assertEquals("Suspended", text(driver, "statusLabel"));
        assertEquals("rgba(255, 165, 0, 1)", driver.findElement(By.id("statusLabel")).getCssValue("background-color"));
        assertTrue(enabled(driver, "depositButton"));
        assertFalse(enabled(driver, "withdrawButton"));
        assertFalse(enabled(driver, "transferButton"));
    }

    @Test
    @DisplayName("UI-D3 Closed account: label and buttons")
    void closedAccount() {
        loginClient(driver, "ACC-1003");
        assertEquals("Omar Hassan", text(driver, "clientName"));
        assertEquals("ACC-1003", text(driver, "accountNumber"));
        assertEquals("$300.00", text(driver, "balance"));
        assertEquals("Closed", text(driver, "statusLabel"));
        assertEquals("rgba(255, 0, 0, 1)", driver.findElement(By.id("statusLabel")).getCssValue("background-color"));
        assertFalse(enabled(driver, "depositButton"));
        assertFalse(enabled(driver, "withdrawButton"));
        assertFalse(enabled(driver, "transferButton"));
    }

    @Test
    @DisplayName("UI-D4 Unverified account: label and buttons")
    void unverifiedAccount() {
        loginClient(driver, "ACC-1004");
        assertEquals("Mona Adel", text(driver, "clientName"));
        assertEquals("ACC-1004", text(driver, "accountNumber"));
        assertEquals("$0.00", text(driver, "balance"));
        assertEquals("Unverified", text(driver, "statusLabel"));
        assertFalse(enabled(driver, "depositButton"));
        assertFalse(enabled(driver, "withdrawButton"));
        assertFalse(enabled(driver, "transferButton"));
    }

    @Test
    @DisplayName("UI-D5 wrong amounts show an error and change nothing")
    void wrongAmounts() {
        loginClient(driver, "ACC-1001");
        String[] wrongAmounts = {"", "abc", "-50", "0"};
        String[] errors = {"Amount cannot be blank.", "Amount must be a number.",
                "Amount must be greater than zero.", "Amount must be greater than zero."};
        for (int i = 0; i < wrongAmounts.length; i++) {
            type(driver, "amount", wrongAmounts[i]);
            click(driver, "depositButton");
            assertEquals(errors[i], text(driver, "amountError"));
            assertEquals("$1000.00", text(driver, "balance"));
        }
    }

    @Test
    @DisplayName("UI-D6 deposit updates the balance")
    void depositWorks() {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "200");
        click(driver, "depositButton");
        assertEquals("$1200.00", text(driver, "balance"));
        assertEquals("Deposit successful", text(driver, "notification"));
    }

    @Test
    @DisplayName("UI-D7 withdraw updates the balance")
    void withdrawWorks() {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "200");
        click(driver, "withdrawButton");
        assertEquals("$800.00", text(driver, "balance"));
        assertEquals("Withdrawal successful", text(driver, "notification"));
    }

    @Test
    @DisplayName("UI-D8 withdraw over the balance is refused")
    void withdrawTooMuch() {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "1500");
        click(driver, "withdrawButton");
        assertEquals("$1000.00", text(driver, "balance"));
        assertEquals("Withdrawal failed: Insufficient funds, suspended/closed account, or invalid amount", text(driver, "notification"));
    }

    @Test
    @DisplayName("UI-D9 transfer updates the balance")
    void transferWorks() {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "300");
        type(driver, "targetAccount", "ACC-1005");
        click(driver, "transferButton");
        assertEquals("$700.00", text(driver, "balance"));
        assertEquals("Transfer successful", text(driver, "notification"));
    }

    @Test
    @DisplayName("UI-D10 transfer over the limit is refused")
    void transferOverLimit() {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "1000.01");
        type(driver, "targetAccount", "ACC-1005");
        click(driver, "transferButton");
        assertEquals("$1000.00", text(driver, "balance"));
        assertEquals("Transfer failed: Check status, balance, or transfer limit ($1,000.00)", text(driver, "notification"));
    }

    @Test
    @DisplayName("UI-D11 forced transfer on a Suspended account fails")
    void forcedTransfer() {
        // call the page function directly, without the disabled button
        loginClient(driver, "ACC-1002");
        type(driver, "amount", "100");
        type(driver, "targetAccount", "ACC-1005");
        ((JavascriptExecutor) driver).executeScript("doTransfer();");
        assertEquals("$500.00", text(driver, "balance"));
        assertEquals("Transfer failed: Check status, balance, or transfer limit ($1,000.00)", text(driver, "notification"));
    }

    @Test
    @DisplayName("UI-D12 view statement shows the transactions")
    void statement() {
        loginClient(driver, "ACC-1001");
        type(driver, "amount", "200");
        click(driver, "depositButton");
        click(driver, "statementButton");
        assertEquals("Deposit $200.00", text(driver, "statement"));
    }

    // ---------- Page 3: Admin ----------

    @Test
    @DisplayName("UI-A1 only legal actions are enabled in each row")
    void adminButtons() {
        loginAdmin(driver);
        // Unverified
        assertTrue(enabled(driver, "Verify-ACC-1004"));
        assertFalse(enabled(driver, "Suspend-ACC-1004"));
        assertTrue(enabled(driver, "Close-ACC-1004"));
        assertFalse(enabled(driver, "Appeal-ACC-1004"));
        // Verified
        assertFalse(enabled(driver, "Verify-ACC-1001"));
        assertTrue(enabled(driver, "Suspend-ACC-1001"));
        assertTrue(enabled(driver, "Close-ACC-1001"));
        assertFalse(enabled(driver, "Appeal-ACC-1001"));
        // Suspended
        assertFalse(enabled(driver, "Verify-ACC-1002"));
        assertFalse(enabled(driver, "Suspend-ACC-1002"));
        assertTrue(enabled(driver, "Close-ACC-1002"));
        assertTrue(enabled(driver, "Appeal-ACC-1002"));
        // Closed
        assertFalse(enabled(driver, "Verify-ACC-1003"));
        assertFalse(enabled(driver, "Suspend-ACC-1003"));
        assertFalse(enabled(driver, "Close-ACC-1003"));
        assertFalse(enabled(driver, "Appeal-ACC-1003"));
    }

    @Test
    @DisplayName("UI-A2 suspend changes the label and the audit log")
    void adminSuspend() {
        loginAdmin(driver);
        click(driver, "Suspend-ACC-1001");
        assertEquals("Suspended", text(driver, "status-ACC-1001"));
        assertEquals("Suspend on ACC-1001: Verified -> Suspended", text(driver, "auditLog"));
    }

    @Test
    @DisplayName("UI-A3 forced appeal on a Closed account is blocked")
    void forcedAppeal() {
        loginAdmin(driver);
        ((JavascriptExecutor) driver).executeScript("changeStatus('ACC-1003', 'Appeal');");
        assertEquals("Closed", text(driver, "status-ACC-1003"));
        assertEquals("Appeal on ACC-1003 blocked (status is Closed)", text(driver, "auditLog"));
    }

    @Test
    @DisplayName("UI-A4 suspend locks the client page that is already open")
    void liveLock() throws Exception {
        loginClient(driver, "ACC-1001");
        String clientTab = driver.getWindowHandle();
        assertTrue(enabled(driver, "transferButton"));

        driver.switchTo().newWindow(WindowType.TAB);
        open(driver, "login.html");
        loginAdmin(driver);
        click(driver, "Suspend-ACC-1001");
        driver.close();

        driver.switchTo().window(clientTab);
        Thread.sleep(500);
        assertEquals("Suspended", text(driver, "statusLabel"));
        assertFalse(enabled(driver, "withdrawButton"));
        assertFalse(enabled(driver, "transferButton"));
    }
}
