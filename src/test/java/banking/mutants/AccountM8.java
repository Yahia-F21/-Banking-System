package banking.mutants;

/**
 * Mutant M8 - Equivalent Mutant (Relational operand swap)
 * Original: if (amount > balance) {
 * Mutated:  if (balance < amount) {
 * Defect:   None (Equivalent) - Mathematically identical for all valid finite monetary amounts.
 */
public class AccountM8 implements MutantAccount {
    private String accountNumber;
    private double balance;
    private String status;

    public AccountM8(String accountNumber, double initialBalance, String initialStatus) {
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
        if (balance < amount) { // MUTATED: amount > balance rewritten as balance < amount (Equivalent)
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
