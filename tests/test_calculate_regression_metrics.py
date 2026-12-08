import pytest

from src.calculate_regression_metrics import calculate_regression_metrics

# Normal case 1
def test_equal_prediction_errors():
    """Test predictions with equal absolute errors."""
    y_true = [1, 2, 3]
    y_pred = [2, 3, 4]

    result = calculate_regression_metrics(y_true, y_pred)

    assert result["RMSE"] == pytest.approx(1.0)
    assert result["MAE"] == pytest.approx(1.0)

# Normal case 2
def test_unequal_prediction_errors():
    """Test predictions with unequal absolute errors."""
    y_true = [1, 3]
    y_pred = [1, 5]

    result = calculate_regression_metrics(y_true, y_pred)

    assert result["RMSE"] == pytest.approx(2**0.5)
    assert result["MAE"] == pytest.approx(1.0)

# Edge case
def test_single_perfect_prediction():
    """Test a single observation with a perfect prediction."""
    y_true = [5]
    y_pred = [5]

    result = calculate_regression_metrics(y_true, y_pred)

    assert result["RMSE"] == pytest.approx(0.0)
    assert result["MAE"] == pytest.approx(0.0)

# Error case
def test_mismatched_input_lengths():
    """Test that mismatched input lengths raise a ValueError."""
    y_true = [1, 2, 3]
    y_pred = [1, 2]

    with pytest.raises(ValueError):
        calculate_regression_metrics(y_true, y_pred)