"""Fit the white wine quality regression model.

Reads the training data, compares a mean baseline, linear regression and a
random forest by 5-fold cross-validation (RMSE and MAE), and saves a table of
the cross-validation results and the random forest refitted to all the
training data.
"""

import os
import pickle

import click
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


@click.command()
@click.option(
    "--training-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the training data (.csv).",
)
@click.option(
    "--model-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the fitted model in (created if it doesn't exist).",
)
@click.option(
    "--table-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the table in (created if it doesn't exist).",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    show_default=True,
    help="Random seed for the cross-validation folds and the random forest.",
)
def main(training_data, model_to, table_to, seed):
    """Compare models by cross-validation, and fit the random forest."""
    train_data = pd.read_csv(training_data)
    X_train = train_data.drop(columns="quality")
    y_train = train_data["quality"]

    models = {
        "Mean baseline": DummyRegressor(strategy="mean"),
        # scale inside the pipeline (each cross-validation fold is scaled)
        "Linear regression": Pipeline(
            [
                ("standardize", StandardScaler()),
                ("model", LinearRegression()),
            ]
        ),
        # no scaling needed for random forest
        "Random forest": RandomForestRegressor(
            n_estimators=500,
            random_state=seed,
            n_jobs=1,
        ),
    }

    cross_validation = KFold(n_splits=5, shuffle=True, random_state=seed)

    model_scores = []
    for model_name, model in models.items():
        cross_validation_scores = cross_validate(
            model,
            X_train,
            y_train,
            scoring={
                "RMSE": "neg_root_mean_squared_error",
                "MAE": "neg_mean_absolute_error",
            },
            cv=cross_validation,
            n_jobs=1,
        )
        rmse_scores = -cross_validation_scores["test_RMSE"]
        mae_scores = -cross_validation_scores["test_MAE"]
        model_scores.append(
            {
                "Model": model_name,
                "Mean cross-validated RMSE": rmse_scores.mean(),
                "Standard deviation of RMSE": rmse_scores.std(),
                "Mean cross-validated MAE": mae_scores.mean(),
                "Standard deviation of MAE": mae_scores.std(),
            }
        )

    os.makedirs(table_to, exist_ok=True)
    (
        pd.DataFrame(model_scores)
        .sort_values("Mean cross-validated RMSE")
        .to_csv(os.path.join(table_to, "model_comparison.csv"), index=False)
    )

    final_model = models["Random forest"]
    final_model.fit(X_train, y_train)

    os.makedirs(model_to, exist_ok=True)
    with open(os.path.join(model_to, "random_forest_model.pickle"), "wb") as f:
        pickle.dump(final_model, f)


if __name__ == "__main__":
    main()
