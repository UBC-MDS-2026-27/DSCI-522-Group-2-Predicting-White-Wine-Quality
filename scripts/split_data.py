"""Read the raw white wine data, and split it in two.

Reads the raw data and writes a training set and a test set. The split is
stratified by quality score, so both sets keep the same score distribution.

The data validation checks go in this script, after the raw data is read and
before it is split (see the "VALIDATION" comment below).
"""

import os

import click
import pandas as pd
from sklearn.model_selection import train_test_split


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
    wine_data = pd.read_csv(raw_data, sep=";")

    # VALIDATION: data validation checks go here (before the split).

    # split the data into training (80%) and test (20%) sets
    train_data, test_data = train_test_split(
        wine_data,
        test_size=0.20,
        random_state=seed,
        stratify=wine_data["quality"],
    )

    os.makedirs(data_to, exist_ok=True)
    train_data.to_csv(
        os.path.join(data_to, "white-wine-training-data.csv"), index=False
    )
    test_data.to_csv(os.path.join(data_to, "white-wine-test-data.csv"), index=False)


if __name__ == "__main__":
    main()
