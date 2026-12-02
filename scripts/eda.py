"""Explore the training data.

Reads the training data, and saves tables of a data overview, the number of
wines per quality score and the correlation of each feature with quality, and
figures of the quality score distribution and those correlations.
"""

import os

import click
import matplotlib

# save figures to files without opening a window (there is none in the container)
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


@click.command()
@click.option(
    "--training-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the training data (.csv).",
)
@click.option(
    "--figure-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the figures in (created if it doesn't exist).",
)
@click.option(
    "--table-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the tables in (created if it doesn't exist).",
)
def main(training_data, figure_to, table_to):
    """Save tables and figures that describe the training data."""
    train_data = pd.read_csv(training_data)

    os.makedirs(figure_to, exist_ok=True)
    os.makedirs(table_to, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # size, number of predictors, missing values and duplicate rows
    pd.DataFrame(
        {
            "Number of observations": [len(train_data)],
            "Number of predictor variables": [train_data.shape[1] - 1],
            "Missing values": [train_data.isna().sum().sum()],
            "Duplicate rows": [train_data.duplicated().sum()],
        }
    ).to_csv(os.path.join(table_to, "training_overview.csv"), index=False)

    # number of wines with each quality score
    (
        train_data["quality"]
        .value_counts()
        .sort_index()
        .rename_axis("Quality score")
        .reset_index(name="Number of wines")
        .to_csv(os.path.join(table_to, "quality_counts.csv"), index=False)
    )

    # distribution of quality scores
    ax = sns.countplot(data=train_data, x="quality", color="#4C78A8")
    ax.set(
        title="Distribution of White Wine Quality Scores in the Training Data",
        xlabel="Wine quality score",
        ylabel="Number of wines",
    )
    plt.savefig(
        os.path.join(figure_to, "quality_distribution.png"),
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()

    # Pearson correlation of each feature with quality (linear association only)
    correlation_table = (
        train_data.corr(numeric_only=True)["quality"]
        .drop("quality")
        .sort_values()
        .rename("Pearson correlation with quality")
        .rename_axis("Predictor")
        .reset_index()
    )
    correlation_table.to_csv(
        os.path.join(table_to, "quality_correlations.csv"), index=False
    )

    plt.figure(figsize=(9, 6))
    ax = sns.barplot(
        data=correlation_table,
        x="Pearson correlation with quality",
        y="Predictor",
        color="#4C78A8",
    )
    ax.axvline(0, color="black", linewidth=1)
    ax.set(
        title="Correlations Between Predictors and Wine Quality",
        xlabel="Pearson correlation with quality score",
        ylabel="Physicochemical property",
    )
    plt.savefig(
        os.path.join(figure_to, "quality_correlations.png"),
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


if __name__ == "__main__":
    main()
