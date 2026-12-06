
# Predicting White Wine Quality Using Physicochemical Properties

## Authors

- Ivan Tse
- Nidhi Danda
- Yunjin Zhang (Alice)
- Weizhuo Zhang (Nathan)

## About

This project investigates whether the physicochemical properties of Portuguese white wines can be used to predict their sensory quality scores. Using the White Wine Quality dataset from the UCI Machine Learning Repository, we apply regression analysis to examine the relationship between chemical measurements, such as alcohol content, acidity, and residual sugar, and wine quality. Our findings show that a Random Forest regression model achieved a Root Mean Squared Error (RMSE) of 0.591 and a Mean Absolute Error (MAE) of 0.419 on the held-out test data. This indicates that the model's predictions differed from the observed wine quality scores by approximately 0.419 points on average. These results suggest that physicochemical measurements can provide useful information for predicting wine quality, although chemical measurements alone may not fully explain subjective human preferences.


## Report

The final report can be found here [HTML](https://ubc-mds-2026-27.github.io/DSCI-522-Group-2-Predicting-White-Wine-Quality/).

## Usage

We run the analysis in a Docker container, so the same software and package versions are used. The image is published on Docker Hub at [link](https://hub.docker.com/r/nathanzhang96/dsci-522-group-2-predicting-white-wine-quality)

### Setup

If it is your first time running this project, install and launch [Docker](https://www.docker.com/get-started/), then clone this repository and move into it:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI-522-Group-2-Predicting-White-Wine-Quality
cd DSCI-522-Group-2-Predicting-White-Wine-Quality
```
Run all the commands below from the root of this repository.

### 1. Make an ssh key

If you don't have an ssh key yet, make one and press Enter at each question:

```bash
ssh-keygen -t ed25519
```

The container lets you log in with this key. If you skip this step, Docker makes a folder named ~/.ssh/id_ed25519.pub instead, and connecting to the container over ssh fails until you delete that folder and make the key.

### 2. Download the image

```bash
docker compose pull
```

### 3. Run the analysis scripts
 
Run these five scripts **in order** from the root of the repository. Each script reads the files the previous one wrote. Each command runs in the container and removes it when it finishes (`--rm`), so there is nothing to stop afterwards. The first script needs an internet connection.
 
**1. Download the data** (writes the raw files, including `winequality-white.csv`, to `data/raw/`):
 
```bash
docker compose run --rm analysis-env uv run python scripts/download_data.py --url "https://archive.ics.uci.edu/static/public/186/wine+quality.zip" --write-to data/raw
```
 
**2. Validate the data and split it into training and test sets** (writes to `data/processed/`; stops with an error if a validation check fails):
 
```bash
docker compose run --rm analysis-env uv run python scripts/split_data.py --raw-data data/raw/winequality-white.csv --data-to data/processed --seed 522
```
 
**3. Exploratory data analysis** (writes figures to `results/figures/` and tables to `results/tables/`):
 
```bash
docker compose run --rm analysis-env uv run python scripts/eda.py --training-data data/processed/white-wine-training-data.csv --figure-to results/figures --table-to results/tables
```
 
**4. Compare the models by cross-validation and fit the random forest** (writes the model to `results/models/` and the comparison table to `results/tables/`):
 
```bash
docker compose run --rm analysis-env uv run python scripts/fit_wine_quality_model.py --training-data data/processed/white-wine-training-data.csv --model-to results/models --table-to results/tables --seed 522
```
 
**5. Evaluate the model on the test data** (writes the test performance table to `results/tables/`):
 
```bash
docker compose run --rm analysis-env uv run python scripts/evaluate_wine_quality_model.py --training-data data/processed/white-wine-training-data.csv --test-data data/processed/white-wine-test-data.csv --model-from results/models/random_forest_model.pickle --table-to results/tables
```
 
Run `docker compose run --rm analysis-env uv run python scripts/<script name>.py --help` to see all the arguments of a script.
 
### 4. Render the report

```bash
docker compose run --rm analysis-env uv run quarto render analysis/white-wine-quality.qmd
```

The report only displays the figures and tables saved by the scripts above, so run all five scripts first. Then render it:

## Contributing

Want to change the analysis, add a package, or update the published report? See [CONTRIBUTING.md](CONTRIBUTING.md).

## Dependencies

Docker

The image is built from the Dockerfile in this repository. It installs Quarto, uv, and Python with the packages listed in pyproject.toml (exact versions are locked in uv.lock).

## AI Use Statement

Generative AI tools were used during the development of this project.

ChatGPT was used to assist with:
- Understanding the project requirements and planning the analysis.
- Brainstorming potential research questions.
- Explaining statistical and machine learning concepts.
- Troubleshooting Python code and Quarto formatting and Docker containerization.
- Reviewing and improving the clarity of written explanations.

All code, statistical analyses, interpretations, and final written content were reviewed and verified by the project authors.

Example prompts:
- "Help me develop a research question using the Wine Quality dataset."
- "Explain how to perform a regression analysis using scikit-learn."
- "Help me interpret the RMSE of my regression model."
- "Explain how to split data into training and testing sets without data leakage."

No additional AI instruction files were used. 

## Licenses

This project uses the following licenses:

- Project source code: [MIT License](LICENSE.md)
- Project Report: [Creative Commons Attribution 4.0 International (CC BY-NC-ND 4.0)](LICENSE.md)

See [LICENSE.md](LICENSE.md) for additional information.


## References

Cortez, Paulo, António Cerdeira, Fernando Almeida, Telmo Matos, and José Reis. 2009. “Modeling Wine Preferences by Data Mining from Physicochemical Properties.” Decision Support Systems 47 (4): 547–53. https://doi.org/10.1016/j.dss.2009.05.016.

Natalie Harris, Claudia Gonzalez Viejo, Christopher Barnes, Alexis Pang, Sigfredo Fuentes. 2023. "Wine quality assessment for Shiraz vertical vintages based on digital technologies and machine learning modeling", Food Bioscience, Volume 56, 2023, 103354, ISSN 2212-4292. https://doi.org/10.1016/j.fbio.2023.103354.

María-Pilar Sáenz-Navajas, Chelo Ferreira, Susan E.P. Bastian, David W. Jeffery. 2025. "Bagging and boosting machine learning algorithms for modelling sensory perception from simple chemical variables: Wine mouthfeel as a case study", Food Quality and Preference, Volume 129, 2025, 105494, ISSN 0950-3293. https://doi.org/10.1016/j.foodqual.2025.105494.

Agyemang, Perpetual Opoku. 2010. “Modeling the Preference of Wine Quality Using Logistic Regression Techniques Based on Physicochemical Properties.” Master’s thesis, Youngstown State University. http://hdl.handle.net/1989/10638.

Angus, Dale. 2019. “Modeling Wine Quality from Physicochemical Properties.” CS229: Machine Learning project report, Stanford University. https://cs229.stanford.edu/proj2019aut/data/assignment_308832_raw/25895690.pdf.

