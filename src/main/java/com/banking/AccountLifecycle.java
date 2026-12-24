package com.banking;

/**
 * Simple state machine implementing the Account Lifecycle State Diagram and
 * state-dependent banking actions from Section 3 & Section 4 of the specification.
 *
 * States: Unverified -> Verified <-> Suspended -> Closed (and Unverified -> Closed).
 */
public class AccountLifecycle {

    public static final String UNVERIFIED = "Unverified";
    public static final String VERIFIED = "Verified";
    public static final String SUSPENDED = "Suspended";
    public static final String CLOSED = "Closed";

    public static final double TRANSFER_LIMIT = 1000.0;

    private final String clientName;
    private double balance;
    private String status;

    public AccountLifecycle(String clientName, double initialBalance, String initialStatus) {
        this.clientName = clientName;
        this.balance = initialBalance;
        this.status = initialStatus;
    }

    /**
     * [Initial] --Register [Valid onboarding data]--> Unverified
     */
    public static AccountLifecycle register(String clientName, double initialBalance) {
        if (clientName == null || clientName.isBlank() || initialBalance < 0) {
            throw new IllegalArgumentException("Invalid onboarding data");
        }
        return new AccountLifecycle(clientName, initialBalance, UNVERIFIED);
    }

    // --- State Transitions ---

    /**
     * Unverified --AdminVerify [KYC documents verified]--> Verified
     */
    public boolean adminVerify(boolean kycVerified) {
        if (UNVERIFIED.equals(status) && kycVerified) {
            status = VERIFIED;
            return true;
        }
        return false;
    }

    /**
     * Unverified --AdminReject [Documents invalid or timeout]--> Closed
     */
    public boolean adminReject(boolean invalidOrTimeout) {
        if (UNVERIFIED.equals(status) && invalidOrTimeout) {
            status = CLOSED;
            return true;
        }
        return false;
    }

    /**
     * Verified --Violation [Suspicious activity / fraud detected]--> Suspended
     */
    public boolean violation() {
        if (VERIFIED.equals(status)) {
            status = SUSPENDED;
            return true;
        }
        return false;
    }

    /**
     * Suspended --Appeal [Client submits appeal & fee paid]--> Verified
     */
    public boolean appeal(boolean feePaid) {
        if (SUSPENDED.equals(status) && feePaid) {
            status = VERIFIED;
            return true;
        }
        return false;
    }

    /**
     * Verified / Suspended --AdminClose--> Closed
     */
    public boolean adminClose() {
        if (VERIFIED.equals(status) || SUSPENDED.equals(status)) {
            status = CLOSED;
            return true;
        }
        return false;
    }

    // --- State-Dependent Banking Actions ---

    /**
     * Allowed only in Verified state with positive amount.
     * Unverified, Suspended (view-only), and Closed accounts cannot deposit.
     */
    public boolean deposit(double amount) {
        if (!VERIFIED.equals(status) || amount <= 0) {
            return false;
        }
        balance += amount;
        return true;
    }

    /**
     * Allowed only in Verified state with 0 < amount <= balance.
     */
    public boolean withdraw(double amount) {
        if (!VERIFIED.equals(status) || amount <= 0 || amount > balance) {
            return false;
        }
        balance -= amount;
        return true;
    }

    /**
     * Allowed only when source and target accounts are Verified,
     * 0 < amount <= balance, and amount <= $1,000.00.
     */
    public boolean transfer(AccountLifecycle target, double amount) {
        if (target == null || target == this) {
            return false;
        }
        if (!VERIFIED.equals(status) || !VERIFIED.equals(target.status)) {
            return false;
        }
        if (amount <= 0 || amount > balance || amount > TRANSFER_LIMIT) {
            return false;
        }
        balance -= amount;
        target.balance += amount;
        return true;
    }

    /**
     * Read-only statement view: allowed in Verified, Suspended, and Closed states.
     */
    public String viewStatement() {
        if (UNVERIFIED.equals(status)) {
            return "Statement unavailable: Account is Unverified";
        }
        return String.format("Client: %s | Status: %s | Balance: $%.2f", clientName, status, balance);
    }

    public String getClientName() {
        return clientName;
    }

    public double getBalance() {
        return balance;
    }

    public String getStatus() {
        return status;
    }
}
