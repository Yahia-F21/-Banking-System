package banking.mutants;

/**
 * Mutant M7 - Withdrawal status check (Closed)
 * Original: if (status.equals("Closed") || status.equals("Suspended") || amount <= 0) {
 * Mutated:  if (status.equals("Suspended") || amount <= 0) {
 * Defect:   Removes Closed-status check, allowing withdrawals from Closed accounts.
 */
public class AccountM7 implements MutantAccount {
    private String accountNumber;
    private double balance;
    private String status;

    public AccountM7(String accountNumber, double initialBalance, String initialStatus) {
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
        if (status.equals("Suspended") || amount <= 0) { // MUTATED: removed Closed check
            return false;
        }
        if (amount > balance) {
            return false;
        }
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
