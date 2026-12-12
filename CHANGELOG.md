# Changelog

## Fixes from earlier feedback (Milestone 1)

-   **TA, Milestone 1:** the Summary paragraph - mention both test RMSE and cross validation RMSE; what the value means on the quality scale; fixed typos. ([#106](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/106))
-   **Peer review (reviewer: @Bodie946):** Included the 3,918 observations as the training subset in the Summary paragraph. ([#106](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/106))
-   **Peer review (reviewer: @HumphreyBao-pro):** The Results and Discussion sections were incorrectly nested under the Methods section in `analysis/white-wine-quality.qmd`. Updated the heading hierarchy so that Methods, Results, and Discussion are at the same level, improving the structure and readability of the report. ([#106](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/106))


## Fixes from earlier feedback (Milestone 1 - 4)

- **TA, Milestone 2:** Incorrect repository link in README.md - corrected the repository URL to point to the appropriate GitHub repository. ([#86] (https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/86))

- **TA, Milestone 2:** An unnecessary file was committed to the analysis/ directory - removed the unnecessary file to keep the project directory organized and avoid including unrelated files in the repository. ([#119](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/119))

-   **Peer review (reviewer: @christaingabire):** The docstring in `src/calculate_regression_metrics.py` did not clearly describe how input validation was handled. Updated the `Raises` section to clarify that input validation is performed by scikit-learn. ([#113](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/113))

-   **Peer review (reviewer: @christaingabire):** Generated data and analysis outputs were tracked in Git. Updated `.gitignore` and removed 15 generated files from Git tracking while preserving local copies and the `docs/` directory required for GitHub Pages. ([#115](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/115))

- **Peer review (reviewer: @christaingabire):** The `README.md` did not include instructions for using the Makefile or running unit tests. Updated the Usage section to include instructions for running the complete analysis with `make all`, removing generated outputs with `make clean`, and running the unit tests using pytest. ([#126](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/126))

- **Peer review (reviewer: @christaingabire):** The full name of the project report license in `README.md` did not match its abbreviation. Updated the license name to Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0) to ensure consistency with `LICENSE.md`. ([#130](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/130))

-   **Peer review (reviewer: @christaingabire):** Python code used to import pandas and read CSV files was visible in the published report, distracting from the results for non-technical readers. Added `execute: echo: false` to the YAML header in `analysis/white-wine-quality.qmd` to hide code cells while keeping the generated tables and figures visible. ([#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/120))

-   **Peer review (reviewer: @Bodie946):** The Makefile was missing `src/calculate_regression_metrics.py` as a prerequisite for model evaluation. Updated the Makefile to include all newly refactored functions as dependencies and verified that changes to these functions correctly trigger the rebuilding of affected pipeline stages. ([#117](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/117))

-   **Peer review (reviewer: @Bodie946):** The report linked to the dataset in the Methods section but did not include a formal dataset reference with its DOI or citations for the software and libraries used in the analysis. Added a formal dataset reference with its DOI and included citations for the analysis software and libraries. ([#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/120))

-   **Peer review (reviewer: @Bodie946):** Identified minor spelling and wording issues throughout the report, including changing "quality of white" to "quality of white wine" and correcting "The target we wan to predict" to "The target we want to predict." Reviewed and corrected these errors to improve the report's clarity and readability. ([#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/120))

-   **Peer review (reviewer: @HumphreyBao-pro):** The Methods section incorrectly stated that correlation checks occurred before the train/test split. Clarified that the basic validation checks occur before the split, while target-feature and feature-feature correlation checks use training data only. ([#119](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/119))

-   **Peer review (reviewer: @HumphreyBao-pro):** The README placed the reminder to run all five analysis scripts after the report-rendering command. Moved the reminder before the command and removed the redundant "Then render it" wording. ([#123](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/123))

- **Peer review (reviewer: @EvanPai):** The feature-feature correlation check in `scripts/split_data.py` raised an exception inside the loop, preventing the collection of all highly correlated feature pairs. This issue was addressed during the Milestone 4 function refactoring by extracting the correlation check into `find_high_correlations()` and moving the exception handling outside the loop. ([#114](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/114))

-   **Peer review (reviewer: @EvanPai):** In-text citations did not consistently match the reference list, some references were not cited in the report, and reference entries used inconsistent formatting. Added a `references.bib` bibliography file, updated the YAML header to include `bibliography: references.bib`, and replaced manually formatted citations with citation keys so Quarto could consistently format the in-text citations and reference list. ([#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/120))
-   **Peer review (reviewer: @EvanPai):** Numerical values in the report were manually typed into the prose, creating a risk that the text could become inconsistent with the tables if the analysis changed. Updated the report to read values from the generated CSV files using Python inline expressions, so numerical results in the prose are linked to the analysis outputs. Also added Quarto labels and cross-references for tables and figures to automatically manage their numbering. ([#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/120))


## Additional Peer Review Responses

Two peer review suggestions were deferred due to the current project scope and timeline.

For detailed explanations of these decisions, please refer to our [response to the peer review feedback](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/19#issuecomment-7609981590).