"""Read the raw white wine data, and split it in two.

Reads the raw data and writes a training set and a test set. The split is
stratified by quality score, so both sets keep the same score distribution.

The data validation checks go in this script, after the raw data is read and
before it is split (see the "VALIDATION" comment below).
"""

import os
import warnings

import click
import pandas as pd
import pandera.pandas as pa
from sklearn.model_selection import train_test_split
from itertools import combinations


# Plausible value ranges for white wine measurements.
# Leave room beyond the observed values to detect anomalies
# without rejecting valid extreme observations.
VALUE_RANGES = {
    "fixed acidity": (0, 20),
    "volatile acidity": (0, 2),
    "citric acid": (0, 2),
    "residual sugar": (0, 100),
    "chlorides": (0, 1),
    "free sulfur dioxide": (0, 350),
    "total sulfur dioxide": (0, 500),
    "density": (0.9, 1.1),
    "pH": (2, 5),
    "sulphates": (0, 2),
    "alcohol": (0, 25),
    "quality": (0, 10),
}


# The dataset is documented to have no missing values.
MAX_MISSING = 0

@click.command()
@click.option(
    "--raw-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the raw data file (winequality-white.csv).",
)
@click.option(
    "--data-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the training and test data in "
    "(created if it doesn't exist).",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    show_default=True,
    help="Random seed for the train/test split.",
)
def main(raw_data, data_to, seed):
    """Split the raw data into training and test sets."""

    # check 1: correct file format (a semicolon-separated CSV file with a header)
    if not raw_data.lower().endswith(".csv"):
        raise click.ClickException(f"Expected a .csv file, but got {raw_data}.")

    try:
        # keep blank lines, so that check 3 can find them
        wine_data = pd.read_csv(raw_data, sep=";", skip_blank_lines=False)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError) as e:
        raise click.ClickException(f"{raw_data} is not a valid CSV file: {e}")


    # VALIDATION: data validation checks go here (before the split).

    # Check 2: Validate column names.
    schema = pa.DataFrameSchema(
        columns={
            "fixed acidity": pa.Column(nullable=True),
            "volatile acidity": pa.Column(nullable=True),
            "citric acid": pa.Column(nullable=True),
            "residual sugar": pa.Column(nullable=True),
            "chlorides": pa.Column(nullable=True),
            "free sulfur dioxide": pa.Column(nullable=True),
            "total sulfur dioxide": pa.Column(nullable=True),
            "density": pa.Column(nullable=True),
            "pH": pa.Column(nullable=True),
            "sulphates": pa.Column(nullable=True),
            "alcohol": pa.Column(nullable=True),
            "quality": pa.Column(nullable=True),
        },
        strict=True,
    )
    try:
        schema.validate(wine_data, lazy=True)
    except pa.errors.SchemaErrors as e:
        failures = e.failure_cases[
            ["column", "check", "failure_case", "index"]
        ]
        raise click.ClickException(
            f"The raw data contains incorrect column names:\n"
            f"{failures.to_string(index=False)}"
        )


    # Check 3: Check for completely empty observations.
    if wine_data.isna().all(axis=1).any():
        raise click.ClickException(
            "The dataset contains completely empty rows."
        )
    
    # Check 4: Missing values not beyond the threshold.
    missing_check = pa.Check(
        lambda column: column.isna().mean() <= MAX_MISSING,
        ignore_na=False,
        error=f"More than {MAX_MISSING:.0%} missing values found.",
    )


    # Check 5: Correct data types in each column.
    # Check 7: No outlier or anomalous values.
    schema = pa.DataFrameSchema(
        {
            feature: pa.Column(
                int if feature == "quality" else float,
                [missing_check, pa.Check.between(low, high)],
                nullable=True,
            )
            for feature, (low, high) in VALUE_RANGES.items()
        },
        strict=True,
        ordered=True,
    )

    try:
        schema.validate(wine_data, lazy=True)
    except pa.errors.SchemaErrors as e:
        failures = e.failure_cases[["column", "check", "failure_case", "index"]]
        raise click.ClickException(
            f"The raw data failed validation:\n{failures.to_string(index=False)}"
        )
    
    # Check 6: No duplicate observations.
    n_duplicates = wine_data.duplicated().sum()

    if n_duplicates > 0:
        warnings.warn(
            f"The dataset contains {n_duplicates} duplicate observations. "
            "Duplicate rows are retained because identical measurements "
            "may represent distinct wine samples."
        )
    
    # Check 8: Correct category levels.
    # All predictors are continuous numerical variables.
    # Quality is an ordinal score with valid integer levels
    # from 0 to 10, already checked by the schema.
    if wine_data["quality"].nunique() < 2:
        raise click.ClickException(
            "The quality column must contain at least two distinct scores."
        )


    # split the data into training (80%) and test (20%) sets
    train_data, test_data = train_test_split(
        wine_data,
        test_size=0.20,
        random_state=seed,
        stratify=wine_data["quality"],
    )

    # Check 9: target distribution
    # The quality score should be centred around the middle of its 0--10 scale
    # and retain a non-trivial spread after the stratified split.
    quality_mean = train_data["quality"].mean()
    quality_std = train_data["quality"].std()
    if not (5.0 <= quality_mean <= 7.0 and 0.5 <= quality_std <= 1.5):
        raise click.ClickException(
            "Unexpected quality distribution in the training data: "
            f"mean={quality_mean:.2f}, std={quality_std:.2f}."
            )

    # Check 10: target-feature correlations
    features = train_data.drop(columns="quality")
    target_correlations = features.corrwith(train_data["quality"]).abs()

    anomalous_target_correlations = target_correlations[
        # Absolute correlations of 0.9 or greater may indicate target leakage.
        target_correlations >= 0.9
    ]

    if not anomalous_target_correlations.empty:
        raise click.ClickException(
            "Features are too strongly correlated with quality: "
            f"{anomalous_target_correlations.round(3).to_dict()}."
        )

    # Check 11: feature-feature correlations
    feature_correlations = features.corr().abs()

    anomalous_feature_correlations = {}

    for first_feature, second_feature in combinations(features.columns, 2):
        correlation = feature_correlations.loc[first_feature, second_feature]
        
        # Correlations of 0.9 or greater may indicate duplicated or derived features.
        if correlation >= 0.9:
            feature_pair = f"{first_feature} / {second_feature}"
            anomalous_feature_correlations[feature_pair] = round(correlation, 3)

        if anomalous_feature_correlations:
            raise click.ClickException(
                "Feature pairs are too strongly correlated: "
                f"{anomalous_feature_correlations}."
            )


    os.makedirs(data_to, exist_ok=True)
    train_data.to_csv(
        os.path.join(data_to, "white-wine-training-data.csv"), index=False
    )
    test_data.to_csv(os.path.join(data_to, "white-wine-test-data.csv"), index=False)


if __name__ == "__main__":
    main()
