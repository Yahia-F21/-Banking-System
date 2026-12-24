package com.banking.mutants;

/**
 * Mutant M1 - Deposit boundary
 * Original: if (status.equals("Closed") || amount <= 0) return false;
 * Mutated:  if (status.equals("Closed") || amount < 0) return false;
 * Defect:   Allows zero-amount deposits (amount == 0).
 */
public class AccountM1 implements MutantAccount {
    private double balance;
    private String status;

    public AccountM1(double initialBalance, String initialStatus) {
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    public boolean deposit(double amount) {
        if (status.equals("Closed") || amount < 0) return false; // MUTATED: <= changed to <
        balance += amount;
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
