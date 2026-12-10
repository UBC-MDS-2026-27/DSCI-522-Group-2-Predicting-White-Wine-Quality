import pandas as pd
import pytest

from src.correlations import find_high_correlations


def test_finds_highly_correlated_pair():
    """Finds a pair of features with correlation above the threshold."""
    features = pd.DataFrame({
        "alcohol": [1, 2, 3, 4],
        "density": [2, 4, 6, 8],
        "pH": [4, 1, 3, 2]
    })

    result = find_high_correlations(features)

    assert result == {"alcohol / density": 1.0}

def test_finds_multiple_correlated_pairs():
    """Finds all pairs that exceed the correlation threshold."""
    features = pd.DataFrame({
        "a": [1, 2, 3, 4],
        "b": [2, 4, 6, 8],
        "c": [3, 6, 9, 12]
    })

    result = find_high_correlations(features)

    assert result == {
        "a / b": 1.0,
        "a / c": 1.0,
        "b / c": 1.0
    }

def test_single_feature_returns_empty_dictionary():
    """Returns an empty dictionary when there is only one feature."""
    features = pd.DataFrame({
        "alcohol": [1, 2, 3, 4]
    })

    result = find_high_correlations(features)

    assert result == {}

def test_non_dataframe_input_raises_error():
    """Raises TypeError when the input is not a DataFrame."""
    features = [1, 2, 3, 4]

    with pytest.raises(TypeError):
        find_high_correlations(features)