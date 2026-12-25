// Shared data and rules for the three pages.
// The rules are the same ones as in Account and ClientController (Java).

const TRANSFER_LIMIT = 1000;

// Accounts used for the demo and for the tests
const START_ACCOUNTS = [
  { number: "ACC-1001", name: "John Doe",    balance: 1000, status: "Verified",   statement: [] },
  { number: "ACC-1002", name: "Sara Ali",    balance: 500,  status: "Suspended",  statement: [] },
  { number: "ACC-1003", name: "Omar Hassan", balance: 300,  status: "Closed",     statement: [] },
  { number: "ACC-1004", name: "Mona Adel",   balance: 0,    status: "Unverified", statement: [] },
  { number: "ACC-1005", name: "Ali Samir",   balance: 5000, status: "Verified",   statement: [] }
];

// Accounts are kept in the browser (localStorage) so all pages see the same data
function loadAccounts() {
  const text = localStorage.getItem("accounts");
  if (text === null) {
    saveAccounts(START_ACCOUNTS);
    return START_ACCOUNTS;
  }
  return JSON.parse(text);
}

function saveAccounts(accounts) {
  localStorage.setItem("accounts", JSON.stringify(accounts));
}

function findAccount(accounts, number) {
  for (let i = 0; i < accounts.length; i++) {
    if (accounts[i].number === number) {
      return accounts[i];
    }
  }
  return null;
}

function deposit(account, amount) {
  if (account.status === "Closed" || account.status === "Unverified" || amount <= 0) {
    return false;
  }
  account.balance = account.balance + amount;
  return true;
}

function withdraw(account, amount) {
  if (account.status !== "Verified" || amount <= 0 || amount > account.balance) {
    return false;
  }
  account.balance = account.balance - amount;
  return true;
}

function transfer(source, target, amount) {
  if (source.status !== "Verified") {
    return false;
  }
  if (amount <= 0 || amount > TRANSFER_LIMIT || amount > source.balance) {
    return false;
  }
  if (target.status === "Closed") {
    return false;
  }
  source.balance = source.balance - amount;
  target.balance = target.balance + amount;
  return true;
}

// Returns the next status, or null when the transition is illegal
function nextStatus(status, action) {
  if (status === "Unverified" && action === "Verify") return "Verified";
  if (status === "Verified" && action === "Suspend") return "Suspended";
  if (status === "Suspended" && action === "Appeal") return "Verified";
  if (status !== "Closed" && action === "Close") return "Closed";
  return null;
}
