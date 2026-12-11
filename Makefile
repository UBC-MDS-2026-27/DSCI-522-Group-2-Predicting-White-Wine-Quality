# Declare phony targets
.PHONY: all clean publish

# Run the entire analysis pipeline and publish the report
all: publish


# Download the raw white wine quality dataset
data/raw/winequality-white.csv: scripts/download_data.py src/download_zip.py
	uv run python scripts/download_data.py --url "https://archive.ics.uci.edu/static/public/186/wine+quality.zip" --write-to data/raw
# Validate the raw data and split it into training and test sets
data/processed/white-wine-training-data.csv \
data/processed/white-wine-test-data.csv &: \
    data/raw/winequality-white.csv \
    scripts/split_data.py \
    src/correlations.py
	uv run python scripts/split_data.py --raw-data data/raw/winequality-white.csv --data-to data/processed --seed 522
# Generate exploratory data analysis tables and figures
results/tables/training_overview.csv \
results/tables/quality_counts.csv \
results/tables/quality_correlations.csv \
results/figures/quality_distribution.png \
results/figures/quality_correlations.png &: \
    data/processed/white-wine-training-data.csv \
    scripts/eda.py \
    src/correlations_with_target.py
	uv run python scripts/eda.py --training-data data/processed/white-wine-training-data.csv --figure-to results/figures --table-to results/tables
# Compare models using cross-validation and fit the random forest
results/tables/model_comparison.csv \
results/models/random_forest_model.pickle &: \
    data/processed/white-wine-training-data.csv \
    scripts/fit_wine_quality_model.py \
    src/build_regression_models.py
	uv run python scripts/fit_wine_quality_model.py --training-data data/processed/white-wine-training-data.csv --model-to results/models --table-to results/tables --seed 522
# Evaluate the fitted model and mean baseline on the test data
results/tables/test_performance.csv: \
    data/processed/white-wine-training-data.csv \
    data/processed/white-wine-test-data.csv \
    results/models/random_forest_model.pickle \
    scripts/evaluate_wine_quality_model.py \
    src/calculate_regression_metrics.py
	uv run python scripts/evaluate_wine_quality_model.py --training-data data/processed/white-wine-training-data.csv --test-data data/processed/white-wine-test-data.csv --model-from results/models/random_forest_model.pickle --table-to results/tables
# Render the Quarto report using the generated tables and figures
analysis/white-wine-quality.html: \
    analysis/white-wine-quality.qmd \
    analysis/references.bib \
    results/tables/training_overview.csv \
    results/tables/quality_counts.csv \
    results/tables/quality_correlations.csv \
    results/figures/quality_distribution.png \
    results/figures/quality_correlations.png \
    results/tables/model_comparison.csv \
    results/tables/test_performance.csv
	uv run quarto render analysis/white-wine-quality.qmd --to html
# Publish the rendered report to GitHub Pages
publish: docs/index.html

docs/index.html: analysis/white-wine-quality.html
	mkdir -p docs
	cp analysis/white-wine-quality.html docs/index.html
	touch docs/.nojekyll
# Remove all generated files while preserving the published report
clean:
	rm -f data/raw/winequality-white.csv \
	    data/raw/winequality-red.csv \
	    data/raw/winequality.names \
	    data/raw/wine+quality.zip \
	    data/processed/white-wine-training-data.csv \
	    data/processed/white-wine-test-data.csv \
	    results/tables/training_overview.csv \
	    results/tables/quality_counts.csv \
	    results/tables/quality_correlations.csv \
	    results/tables/model_comparison.csv \
	    results/tables/test_performance.csv \
	    results/figures/quality_distribution.png \
	    results/figures/quality_correlations.png \
	    results/models/random_forest_model.pickle \
	    analysis/white-wine-quality.html

