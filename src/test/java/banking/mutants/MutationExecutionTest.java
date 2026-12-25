package banking.mutants;

import banking.Account;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Mutation Testing - Tasks 3 & 4: Executes the Task 1 test suite against
 * the original banking.Account and each manual mutant M1-M8, verifies which
 * tests kill each mutant, and calculates the final Mutation Score.
 */
@DisplayName("Mutation Tasks 3 & 4 - Mutant Execution & Score Verification")
class MutationExecutionTest {

    @FunctionalInterface
    interface AccountFactory {
        MutantAccount create(String accountNumber, double balance, String status);
    }

    private List<String> runSuiteAndCollectKills(AccountFactory factory) {
        List<String> killingTests = new ArrayList<>();

        // MT01: Valid deposit (200 on Verified, balance 1000 -> true, balance 1200)
        MutantAccount a1 = factory.create("ACC-1001", 1000.0, "Verified");
        if (!a1.deposit(200.0) || Math.abs(a1.getBalance() - 1200.0) > 0.001) {
            killingTests.add("MT01");
        }

        // MT02: Valid withdrawal (200 on Verified, balance 1000 -> true, balance 800)
        MutantAccount a2 = factory.create("ACC-1001", 1000.0, "Verified");
        if (!a2.withdraw(200.0) || Math.abs(a2.getBalance() - 800.0) > 0.001) {
            killingTests.add("MT02");
        }

        // MT03: Zero deposit (0 on Verified, balance 1000 -> false, balance 1000)
        MutantAccount a3 = factory.create("ACC-1001", 1000.0, "Verified");
        if (a3.deposit(0.0) || Math.abs(a3.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT03");
        }

        // MT04: Negative deposit (-100 on Verified, balance 1000 -> false, balance 1000)
        MutantAccount a4 = factory.create("ACC-1001", 1000.0, "Verified");
        if (a4.deposit(-100.0) || Math.abs(a4.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT04");
        }

        // MT05: Withdrawal > balance (1500 on Verified, balance 1000 -> false, balance 1000)
        MutantAccount a5 = factory.create("ACC-1001", 1000.0, "Verified");
        if (a5.withdraw(1500.0) || Math.abs(a5.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT05");
        }

        // MT06: Withdrawal from Suspended (100 on Suspended, balance 1000 -> false, balance 1000)
        MutantAccount a6 = factory.create("ACC-1001", 1000.0, "Suspended");
        if (a6.withdraw(100.0) || Math.abs(a6.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT06");
        }

        // MT07: Deposit into Closed (100 on Closed, balance 1000 -> false, balance 1000)
        MutantAccount a7 = factory.create("ACC-1001", 1000.0, "Closed");
        if (a7.deposit(100.0) || Math.abs(a7.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT07");
        }

        // MT08: Withdrawal from Closed (100 on Closed, balance 1000 -> false, balance 1000)
        MutantAccount a8 = factory.create("ACC-1001", 1000.0, "Closed");
        if (a8.withdraw(100.0) || Math.abs(a8.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT08");
        }

        // MT09: Withdrawal == balance (1000 on Verified, balance 1000 -> true, balance 0)
        MutantAccount a9 = factory.create("ACC-1001", 1000.0, "Verified");
        if (!a9.withdraw(1000.0) || Math.abs(a9.getBalance() - 0.0) > 0.001) {
            killingTests.add("MT09");
        }

        // MT10: Zero & negative withdrawal (0 and -50 on Verified -> false, balance 1000)
        MutantAccount a10 = factory.create("ACC-1001", 1000.0, "Verified");
        if (a10.withdraw(0.0) || a10.withdraw(-50.0) || Math.abs(a10.getBalance() - 1000.0) > 0.001) {
            killingTests.add("MT10");
        }

        return killingTests;
    }

    private MutantAccount wrapOriginal(String accountNumber, double balance, String status) {
        Account acc = new Account(accountNumber, balance, status);
        return new MutantAccount() {
            public boolean deposit(double amount) { return acc.deposit(amount); }
            public boolean withdraw(double amount) { return acc.withdraw(amount); }
            public double getBalance() { return acc.getBalance(); }
            public void setStatus(String s) { acc.setStatus(s); }
        };
    }

    @Test
    @DisplayName("Original banking.Account passes 100% of the test suite")
    void originalAccountPassesAllTests() {
        List<String> failures = runSuiteAndCollectKills(this::wrapOriginal);
        assertTrue(failures.isEmpty(), "Original Account should pass all tests");
    }

    @Test
    @DisplayName("M1 (amount <= 0 -> amount < 0) is KILLED by zero deposit (MT03)")
    void mutantM1IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM1::new);
        assertTrue(kills.contains("MT03"), "M1 should be killed by MT03, got: " + kills);
    }

    @Test
    @DisplayName("M2 (remove Closed check in deposit) is KILLED by Closed deposit (MT07)")
    void mutantM2IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM2::new);
        assertTrue(kills.contains("MT07"), "M2 should be killed by MT07, got: " + kills);
    }

    @Test
    @DisplayName("M3 (balance += -> balance -= in deposit) is KILLED by valid deposit (MT01)")
    void mutantM3IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM3::new);
        assertTrue(kills.contains("MT01"), "M3 should be killed by MT01, got: " + kills);
    }

    @Test
    @DisplayName("M4 (amount > balance -> amount >= balance) is KILLED by withdraw == balance (MT09)")
    void mutantM4IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM4::new);
        assertTrue(kills.contains("MT09"), "M4 should be killed by MT09, got: " + kills);
    }

    @Test
    @DisplayName("M5 (remove Suspended check in withdraw) is KILLED by Suspended withdraw (MT06)")
    void mutantM5IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM5::new);
        assertTrue(kills.contains("MT06"), "M5 should be killed by MT06, got: " + kills);
    }

    @Test
    @DisplayName("M6 (balance -= -> balance += in withdraw) is KILLED by valid/full withdrawal (MT02, MT09)")
    void mutantM6IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM6::new);
        assertTrue(kills.contains("MT02") && kills.contains("MT09"), "M6 should be killed by MT02 & MT09, got: " + kills);
    }

    @Test
    @DisplayName("M7 (remove Closed check in withdraw) is KILLED by Closed withdraw (MT08)")
    void mutantM7IsKilled() {
        List<String> kills = runSuiteAndCollectKills(AccountM7::new);
        assertTrue(kills.contains("MT08"), "M7 should be killed by MT08, got: " + kills);
    }

    @Test
    @DisplayName("M8 (amount > balance -> balance < amount) is EQUIVALENT and passes all tests")
    void mutantM8IsEquivalent() {
        List<String> kills = runSuiteAndCollectKills(AccountM8::new);
        assertTrue(kills.isEmpty(), "M8 is equivalent and should not fail any test, got: " + kills);
    }

    @Test
    @DisplayName("Task 4: Mutation Score = 100 * Killed / (Total - Equivalent) = 100%")
    void mutationScoreIs100Percent() {
        List<AccountFactory> allMutants = List.of(
                AccountM1::new, AccountM2::new, AccountM3::new, AccountM4::new,
                AccountM5::new, AccountM6::new, AccountM7::new, AccountM8::new
        );

        int totalMutants = allMutants.size();
        int equivalentMutants = 1; // M8
        int killedMutants = 0;

        for (AccountFactory mutant : allMutants) {
            if (!runSuiteAndCollectKills(mutant).isEmpty()) {
                killedMutants++;
            }
        }

        double mutationScore = 100.0 * killedMutants / (totalMutants - equivalentMutants);

        assertEquals(7, killedMutants);
        assertEquals(100.0, mutationScore, 0.001);
    }
}
