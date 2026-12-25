package banking.mutants;

/**
 * Mutant M4 - Withdrawal boundary
 * Original: if (amount > balance) {
 * Mutated:  if (amount >= balance) {
 * Defect:   Rejects withdrawing the exact available balance (off-by-one boundary error).
 */
public class AccountM4 implements MutantAccount {
    private String accountNumber;
    private double balance;
    private String status;

    public AccountM4(String accountNumber, double initialBalance, String initialStatus) {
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
        if (amount >= balance) { // MUTATED: > changed to >=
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
