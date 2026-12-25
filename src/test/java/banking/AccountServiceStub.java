package banking;

class AccountServiceStub extends AccountService {
    boolean depositOk;
    boolean withdrawOk;
    Account foundAccount;

    @Override
    public boolean processDeposit(String accNo, double amount) {
        return depositOk;
    }

    @Override
    public boolean processWithdrawal(String accNo, double amount) {
        return withdrawOk;
    }

    @Override
    public Account findAccount(String accNo) {
        if (foundAccount != null && foundAccount.getAccountNumber().equals(accNo)) {
            return foundAccount;
        }
        return null;
    }
}