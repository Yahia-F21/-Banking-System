package banking;

/**
 * Component for transaction verification and metrics logging (White-box testing target).
 * Provided source code for the Software Testing Term Project (CSE341, CSE338, CSE225).
 */
public class TransactionProcessor {
    public static boolean validateTransactionMetrics(double amount, double balance, String status, int creditScore) {
        // Complex decision path for white-box testing and control flow graphs
        if (status.equals("Closed")) {
            return false;
        }
        if (amount <= 0) {
            return false;
        }
        if (status.equals("Suspended") && amount > 100.0) {
            return false;
        }
        if (creditScore < 600 && amount > 500.0) {
            return false;
        }
        return true;
    }
}
