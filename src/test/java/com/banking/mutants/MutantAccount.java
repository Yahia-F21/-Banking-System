package com.banking.mutants;

/**
 * Common test-only contract implemented by manual mutants M1-M8 so the same
 * test suite can be executed against every mutant without modifying Account.java.
 */
public interface MutantAccount {
    boolean deposit(double amount);
    boolean withdraw(double amount);
    double getBalance();
    void setStatus(String status);
}
