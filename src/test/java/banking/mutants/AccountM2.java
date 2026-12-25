package banking.mutants;

/**
 * Mutant M2 - Deposit status check
 * Original: if (status.equals("Closed") || amount <= 0) {
 * Mutated:  if (amount <= 0) {
 * Defect:   Removes Closed-status check, allowing deposits into Closed accounts.
 */
public class AccountM2 implements MutantAccount {
    private String accountNumber;
    private double balance;
    private String status;

    public AccountM2(String accountNumber, double initialBalance, String initialStatus) {
        this.accountNumber = accountNumber;
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    public boolean deposit(double amount) {
        if (amount <= 0) { // MUTATED: removed status.equals("Closed") check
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
