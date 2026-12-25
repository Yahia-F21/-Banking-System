package banking;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.OutputType;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;

// Small helper methods used by the two UI test classes
class UiHelper {

    static WebDriver openBrowser() {
        ChromeOptions options = new ChromeOptions();
        // delete the next line if you want to watch the browser while it works
        options.addArguments("--headless=new");
        options.addArguments("--window-size=1000,900");
        return new ChromeDriver(options);
    }

    // opens a page from the gui folder
    static void open(WebDriver driver, String page) {
        driver.get(new File("gui/" + page).toURI().toString());
    }

    // puts the demo accounts back, so every test starts the same way
    static void reset(WebDriver driver) {
        open(driver, "login.html");
        ((JavascriptExecutor) driver).executeScript("localStorage.clear(); sessionStorage.clear();");
        open(driver, "login.html");
    }

    static void type(WebDriver driver, String id, String text) {
        WebElement box = driver.findElement(By.id(id));
        box.clear();
        box.sendKeys(text);
    }

    static void click(WebDriver driver, String id) {
        driver.findElement(By.id(id)).click();
    }

    static String text(WebDriver driver, String id) {
        return driver.findElement(By.id(id)).getText();
    }

    static boolean enabled(WebDriver driver, String id) {
        return driver.findElement(By.id(id)).isEnabled();
    }

    static void login(WebDriver driver, String clientId, String password, String roleButton) {
        type(driver, "clientId", clientId);
        type(driver, "password", password);
        if (roleButton != null) {
            click(driver, roleButton);
        }
        click(driver, "loginButton");
    }

    static void loginClient(WebDriver driver, String clientId) {
        login(driver, clientId, "1234", "roleClient");
    }

    static void loginAdmin(WebDriver driver) {
        login(driver, "ACC-9000", "1234", "roleAdmin");
    }

    // saves a picture of the page in docs/screenshots
    static void screenshot(WebDriver driver, String name) throws IOException {
        byte[] picture = ((TakesScreenshot) driver).getScreenshotAs(OutputType.BYTES);
        Files.createDirectories(Path.of("docs/screenshots"));
        Files.write(Path.of("docs/screenshots/" + name + ".png"), picture);
    }
}
