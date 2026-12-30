# Report and slide source

Two scripts rebuild the deliverables in this folder: `python3 report.py` writes `CSE341_Term_Project_Report.pdf` and `python3 deck.py` writes `CSE341_Term_Project_Slides.pptx` (both land here, or in `$OUT`).

Run `./mvnw test` at the repo root first: the scripts read `target/site/jacoco/jacoco.csv` and `test-run.log` for every number in the report, and find the repo two levels up (`$REPO_DIR` overrides that). Needs Python 3 with `reportlab`, `python-pptx` and `matplotlib`.
