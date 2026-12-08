"""Evaluate the white wine quality regression model.

Reads the training data, the test data and the fitted model, and saves a table
of the test RMSE and MAE of the model and, for context, of a mean baseline.
"""

import os
import pickle
import sys

import click
import pandas as pd
from sklearn.dummy import DummyRegressor

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.calculate_regression_metrics import calculate_regression_metrics


@click.command()
@click.option(
    "--training-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the training data (.csv), used to fit the mean baseline.",
)
@click.option(
    "--test-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the test data (.csv).",
)
@click.option(
    "--model-from",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the fitted model (.pickle).",
)
@click.option(
    "--table-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the table in (created if it doesn't exist).",
)
def main(training_data, test_data, model_from, table_to):
    """Evaluate the fitted model on the test data."""
    train_data = pd.read_csv(training_data)
    test_data = pd.read_csv(test_data)
    with open(model_from, "rb") as f:
        final_model = pickle.load(f)

    X_test = test_data.drop(columns="quality")
    y_test = test_data["quality"]
    test_predictions = final_model.predict(X_test)

    # mean baseline
    baseline_model = DummyRegressor(strategy="mean")
    baseline_model.fit(train_data.drop(columns="quality"), train_data["quality"])
    baseline_predictions = baseline_model.predict(X_test)
    model_metrics = calculate_regression_metrics(
        y_test, test_predictions
    )
    baseline_metrics = calculate_regression_metrics(
        y_test, baseline_predictions
    )

    os.makedirs(table_to, exist_ok=True)
    pd.DataFrame(
        {
            "Model": ["Random forest", "Mean baseline"],
            "Test RMSE": [
                model_metrics["RMSE"],
                baseline_metrics["RMSE"],
            ],
            "Test MAE": [
                model_metrics["MAE"],
                baseline_metrics["MAE"],
            ],
        }
    ).to_csv(os.path.join(table_to, "test_performance.csv"), index=False)


if __name__ == "__main__":
    main()
