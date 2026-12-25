package banking.mutants;

/**
 * Common test-only interface implemented by manual mutants M1-M8 so the exact same
 * test suite can run against every mutant without editing banking.Account.
 */
public interface MutantAccount {
    boolean deposit(double amount);
    boolean withdraw(double amount);
    double getBalance();
    void setStatus(String status);
}
