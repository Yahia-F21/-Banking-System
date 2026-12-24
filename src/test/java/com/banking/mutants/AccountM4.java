package com.banking.mutants;

/**
 * Mutant M4 - Withdrawal boundary
 * Original: if (amount > balance) return false;
 * Mutated:  if (amount >= balance) return false;
 * Defect:   Rejects withdrawing the exact available balance (off-by-one boundary error).
 */
public class AccountM4 implements MutantAccount {
    private double balance;
    private String status;

    public AccountM4(double initialBalance, String initialStatus) {
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    public boolean deposit(double amount) {
        if (status.equals("Closed") || amount <= 0) return false;
        balance += amount;
        return true;
    }

    public boolean withdraw(double amount) {
        if (status.equals("Closed") || status.equals("Suspended")) return false;
        if (amount >= balance) return false; // MUTATED: > changed to >=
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
