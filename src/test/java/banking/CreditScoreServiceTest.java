package banking;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class CreditScoreServiceTest {

    private CreditScoreService service;

    @BeforeEach
    void setUp() {
        service = new CreditScoreService();
    }

    @Test
    void scoreBelow300ThrowsException() {
        IllegalArgumentException ex = assertThrows(
                IllegalArgumentException.class,
                () -> service.isEligible(299, 100.0, "Verified")
        );
        assertEquals("Invalid credit score. Score must be between 300 and 850.", ex.getMessage());
    }

    @Test
    void scoreAbove850ThrowsException() {
        IllegalArgumentException ex = assertThrows(
                IllegalArgumentException.class,
                () -> service.isEligible(851, 100.0, "Verified")
        );
        assertEquals("Invalid credit score. Score must be between 300 and 850.", ex.getMessage());
    }

    @Test
    void suspendedAccountIsRejected() {
        assertFalse(service.isEligible(750, 200.0, "Suspended"));
        assertEquals("Transaction denied: Account is not active.", service.getDecisionMessage(750, 200.0, "Suspended"));
    }

    @Test
    void closedAccountIsRejected() {
        assertFalse(service.isEligible(800, 100.0, "Closed"));
        assertEquals("Transaction denied: Account is not active.", service.getDecisionMessage(800, 100.0, "Closed"));
    }

    @Test
    void amountUpTo500IsApprovedForVerifiedAccount() {
        assertTrue(service.isEligible(550, 500.0, "Verified"));
        assertEquals("Transaction approved.", service.getDecisionMessage(550, 500.0, "Verified"));
    }

    @Test
    void highAmountWithLowScoreIsRejected() {
        String expectedMsg = "Transaction denied: Credit score below 600 threshold for high-value requests.";

        assertFalse(service.isEligible(599, 500.01, "Verified"));
        assertEquals(expectedMsg, service.getDecisionMessage(599, 500.01, "Verified"));

        assertFalse(service.isEligible(300, 500.01, "Verified"));
        assertEquals(expectedMsg, service.getDecisionMessage(300, 500.01, "Verified"));
    }

    @Test
    void highAmountWithScore600OrMoreIsApproved() {
        assertTrue(service.isEligible(600, 750.0, "Verified"));
        assertEquals("Transaction approved.", service.getDecisionMessage(600, 750.0, "Verified"));

        assertTrue(service.isEligible(850, 1000.0, "Verified"));
        assertEquals("Transaction approved.", service.getDecisionMessage(850, 1000.0, "Verified"));
    }

    @Test
    void boundaryScore300IsValidForLowAmount() {
        assertTrue(service.isEligible(300, 250.0, "Verified"));
        assertEquals("Transaction approved.", service.getDecisionMessage(300, 250.0, "Verified"));
    }

    @Test
    void inactiveAccountRejectedImmediatelyRegardlessOfCreditScore() {
        // Rule 1: Closed/Suspended must return false immediately regardless of credit score
        assertFalse(service.isEligible(200, 100.0, "Closed"));
        assertEquals("Transaction denied: Account is not active.", service.getDecisionMessage(200, 100.0, "Closed"));

        assertFalse(service.isEligible(900, 750.0, "Suspended"));
        assertEquals("Transaction denied: Account is not active.", service.getDecisionMessage(900, 750.0, "Suspended"));
    }
}