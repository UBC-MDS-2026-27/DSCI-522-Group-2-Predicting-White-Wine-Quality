"""Create the regression models used in the wine-quality analysis."""

from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def build_regression_models(seed):
    """Create the unfitted regression models used for comparison.

    Parameters
    ----------
    seed : int
        Random seed for the random forest model.

    Returns
    -------
    dict
        A mapping from model names to unfitted scikit-learn estimators.

    Raises
    ------
    TypeError
        If seed is not an integer.
    """
    if not isinstance(seed, int):
        raise TypeError("seed must be an integer.")

    return {
        "Mean baseline": DummyRegressor(strategy="mean"),
        "Linear regression": Pipeline(
            [
                ("standardize", StandardScaler()),
                ("model", LinearRegression()),
            ]
        ),
        "Random forest": RandomForestRegressor(
            n_estimators=500,
            random_state=seed,
            n_jobs=1,
        ),
    }