# Banking System Testing - Member A

Black-box testing, white-box testing and UI testing.

## Folders

| Folder | What is inside |
| --- | --- |
| `src/main/java/banking` | The given Java code. Do not change it. |
| `src/test/java/banking` | The JUnit and Selenium tests |
| `gui` | The three pages: `login.html`, `dashboard.html`, `admin.html` |
| `docs/Member_A_Report.docx` | The Member A report section |
| `docs/cfg` | Control Flow Graphs |
| `docs/coverage` | Coverage report (PDF, text and HTML) |
| `docs/screenshots` | Screenshots for the UI bug list |

## What you need

- JDK 17 or newer
- Google Chrome
- VS Code with the "Extension Pack for Java"
- Internet for the first run (it downloads JUnit, Selenium and JaCoCo)

## How to run

1. In VS Code choose File > Open Folder and open this folder.
2. Open Terminal > New Terminal and run:

```
.\mvnw test
```

On Mac or Linux: `./mvnw test`

Expected result: **103 tests, 0 failures**.
The coverage report is written to `target/site/jacoco/index.html`.

To run only the tests that show the defects:

```
.\mvnw test -Pdefects
```

Expected result: **21 tests, 21 failures**. They fail on purpose.
Each one checks a requirement that the code or the page does not follow.

In the VS Code Testing panel the two classes `CodeDefectsTest` and
`UiDefectsTest` are also red. This is normal.

## Test classes

| Class | Tests | What it tests |
| --- | --- | --- |
| `BlackBoxTest` | 39 | Equivalence Partitioning and Boundary Value Analysis |
| `WhiteBoxTest` | 40 | Paths and branches from the Control Flow Graphs |
| `UiTest` | 24 | The three pages, with Selenium |
| `CodeDefectsTest` | 11 | Defects in the Java code (fail on purpose) |
| `UiDefectsTest` | 10 | Bugs in the pages (fail on purpose) |

## Try the pages by hand

Open `gui/login.html` in Chrome. Any password of 4 to 8 letters or digits works.

| Client ID | Name | Status | Balance |
| --- | --- | --- | --- |
| ACC-1001 | John Doe | Verified | $1000 |
| ACC-1002 | Sara Ali | Suspended | $500 |
| ACC-1003 | Omar Hassan | Closed | $300 |
| ACC-1004 | Mona Adel | Unverified | $0 |
| ACC-1005 | Ali Samir | Verified | $5000 |

For the admin page, choose Administrator with any ID like ACC-9000.
To put the demo data back, open the browser console (F12) and run
`localStorage.clear()`, then refresh.
