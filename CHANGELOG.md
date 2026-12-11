# Changelog

## Fixes from earlier feedback (Milestone 1)

-   **TA, Milestone 1:** the Summary paragraph - mention both test RMSE and cross validation RMSE; what the value means on the quality scale; fixed typos.
-   **Peer review (reviewer: @Bodie946):** Included the 3,918 observations as the training subset in the Summary paragraph. 

## Fixes from earlier feedback (Milestone 4)
-   **Peer review (reviewer: @christaingabire):** The docstring in `src/calculate_regression_metrics.py` did not clearly describe how input validation was handled. Updated the `Raises` section to clarify that input validation is performed by scikit-learn. ([#113](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/113))

## Fixes from earlier feedback (Milestone 1 - 4)
- **Peer review (reviewer: @christaingabire):** Generated data and analysis outputs were tracked in Git. Updated `.gitignore` and removed 15 generated files from Git tracking while preserving local copies and the `docs/` directory required for GitHub Pages. ([#115](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/115))
- **Peer review (reviewer: @Bodie946):** The Makefile was missing `src/calculate_regression_metrics.py` as a prerequisite for model evaluation. Updated the Makefile to include all newly refactored functions as dependencies and verified that changes to these functions correctly trigger the rebuilding of affected pipeline stages. ([#117](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality/pull/117))


