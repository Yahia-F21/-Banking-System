package banking.mutants;

/**
 * Mutant M6 - Withdrawal calculation
 * Original: balance -= amount;
 * Mutated:  balance += amount;
 * Defect:   Adds withdrawn amount to balance instead of subtracting it.
 */
public class AccountM6 implements MutantAccount {
    private String accountNumber;
    private double balance;
    private String status;

    public AccountM6(String accountNumber, double initialBalance, String initialStatus) {
        this.accountNumber = accountNumber;
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    public boolean deposit(double amount) {
        if (status.equals("Closed") || amount <= 0) {
            return false;
        }
        balance += amount;
        return true;
    }

    public boolean withdraw(double amount) {
        if (status.equals("Closed") || status.equals("Suspended") || amount <= 0) {
            return false;
        }
        if (amount > balance) {
            return false;
        }
        balance += amount; // MUTATED: -= changed to +=
        return true;
    }

    public double getBalance() {
        return balance;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
