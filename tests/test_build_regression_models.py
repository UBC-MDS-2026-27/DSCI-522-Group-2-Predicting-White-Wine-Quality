import pytest
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline

from src.build_regression_models import build_regression_models


def test_returns_expected_model_names():
    """It returns all three models used in the analysis."""
    models = build_regression_models(seed=522)

    assert set(models) == {
        "Mean baseline",
        "Linear regression",
        "Random forest",
    }


def test_returns_expected_estimator_types():
    """It returns the expected estimators and linear-regression pipeline."""
    models = build_regression_models(seed=522)

    assert isinstance(models["Mean baseline"], DummyRegressor)
    assert isinstance(models["Linear regression"], Pipeline)
    assert isinstance(
        models["Linear regression"].named_steps["model"], LinearRegression
    )
    assert isinstance(models["Random forest"], RandomForestRegressor)


def test_zero_is_a_valid_seed():
    """It accepts zero as a boundary-value random seed."""
    models = build_regression_models(seed=0)

    assert models["Random forest"].random_state == 0


def test_non_integer_seed_raises_type_error():
    """It rejects a seed that is not an integer."""
    with pytest.raises(TypeError, match="seed must be an integer"):
        build_regression_models(seed="522")