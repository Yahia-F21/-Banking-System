package com.banking.mutants;

/**
 * Mutant M3 - Deposit calculation
 * Original: balance += amount;
 * Mutated:  balance -= amount;
 * Defect:   Subtracts deposit amount from balance instead of adding it.
 */
public class AccountM3 implements MutantAccount {
    private double balance;
    private String status;

    public AccountM3(double initialBalance, String initialStatus) {
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    public boolean deposit(double amount) {
        if (status.equals("Closed") || amount <= 0) return false;
        balance -= amount; // MUTATED: += changed to -=
        return true;
    }

    public boolean withdraw(double amount) {
        if (status.equals("Closed") || status.equals("Suspended")) return false;
        if (amount > balance) return false;
        balance -= amount;
        return true;
    }

    public double getBalance() {
        return balance;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
