package com.banking.mutants;

/**
 * Mutant M8 - Equivalent Mutant (Relational operand swap)
 * Original: if (amount > balance) return false;
 * Mutated:  if (balance < amount) return false;
 * Defect:   None (Equivalent) - Mathematically identical for all valid finite monetary amounts.
 */
public class AccountM8 implements MutantAccount {
    private double balance;
    private String status;

    public AccountM8(double initialBalance, String initialStatus) {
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
        if (balance < amount) return false; // MUTATED: amount > balance rewritten as balance < amount (Equivalent)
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
