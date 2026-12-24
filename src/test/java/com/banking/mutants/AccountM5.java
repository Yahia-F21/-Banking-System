package com.banking.mutants;

/**
 * Mutant M5 - Withdrawal status check (Suspended)
 * Original: if (status.equals("Closed") || status.equals("Suspended")) return false;
 * Mutated:  if (status.equals("Closed")) return false;
 * Defect:   Removes Suspended-status check, allowing withdrawals from Suspended accounts.
 */
public class AccountM5 implements MutantAccount {
    private double balance;
    private String status;

    public AccountM5(double initialBalance, String initialStatus) {
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    public boolean deposit(double amount) {
        if (status.equals("Closed") || amount <= 0) return false;
        balance += amount;
        return true;
    }

    public boolean withdraw(double amount) {
        if (status.equals("Closed")) return false; // MUTATED: removed Suspended check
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
