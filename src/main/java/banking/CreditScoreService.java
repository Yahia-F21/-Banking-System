package banking;

/*
public class CreditScoreService {

    public boolean isEligible(int creditScore, double amount, String accountStatus) {
        return false;
    }

    public String getDecisionMessage(int creditScore, double amount, String accountStatus) {
        return "";
    }
}
*/

/*
public class CreditScoreService {

    public boolean isEligible(int creditScore, double amount, String accountStatus) {
        if (creditScore < 300 || creditScore > 850) {
            throw new IllegalArgumentException("Invalid credit score. Score must be between 300 and 850.");
        }

        if (accountStatus.equals("Suspended") || accountStatus.equals("Closed")) {
            return false;
        }

        if (amount <= 500.0) {
            return true;
        }

        return creditScore >= 600;
    }

    public String getDecisionMessage(int creditScore, double amount, String accountStatus) {
        if (creditScore < 300 || creditScore > 850) {
            throw new IllegalArgumentException("Invalid credit score. Score must be between 300 and 850.");
        }

        if (accountStatus.equals("Suspended") || accountStatus.equals("Closed")) {
            return "Transaction denied: Account is not active.";
        }

        if (amount > 500.0 && creditScore < 600) {
            return "Transaction denied: Credit score below 600 threshold for high-value requests.";
        }

        return "Transaction approved.";
    }
}
*/

public class CreditScoreService {

    private void checkScoreRange(int creditScore) {
        if (creditScore < 300 || creditScore > 850) {
            throw new IllegalArgumentException("Invalid credit score. Score must be between 300 and 850.");
        }
    }

    public boolean isEligible(int creditScore, double amount, String accountStatus) {
        if (accountStatus.equals("Suspended") || accountStatus.equals("Closed")) {
            return false;
        }

        checkScoreRange(creditScore);

        if (amount <= 500.0) {
            return true;
        }

        return creditScore >= 600;
    }

    public String getDecisionMessage(int creditScore, double amount, String accountStatus) {
        if (accountStatus.equals("Suspended") || accountStatus.equals("Closed")) {
            return "Transaction denied: Account is not active.";
        }

        checkScoreRange(creditScore);

        if (amount > 500.0 && creditScore < 600) {
            return "Transaction denied: Credit score below 600 threshold for high-value requests.";
        }

        return "Transaction approved.";
    }
}