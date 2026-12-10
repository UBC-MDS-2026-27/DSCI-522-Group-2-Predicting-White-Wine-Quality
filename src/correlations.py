import pandas as pd
from itertools import combinations


def find_high_correlations(features, threshold=0.9):
    """
    Find pairs of features with absolute Pearson correlations
    greater than or equal to a specified threshold.

    Parameters
    ----------
    features : pandas.DataFrame
        A DataFrame containing numerical predictor variables.
    threshold : float, default=0.9
        The minimum absolute correlation required to flag
        a pair of features.

    Returns
    -------
    dict
        A dictionary containing highly correlated feature pairs
        and their absolute correlation values, rounded to
        three decimal places.

    Raises
    ------
    TypeError
        If features is not a pandas DataFrame.
    ValueError
        If threshold is not between 0 and 1.
    """

    # Check that the input is a DataFrame
    if not isinstance(features, pd.DataFrame):
        raise TypeError("features must be a pandas DataFrame.")

    # Check that threshold is valid
    if not isinstance(threshold, (int, float)) or not 0 <= threshold <= 1:
        raise ValueError("threshold must be between 0 and 1.")

    # Calculate absolute correlations
    feature_correlations = features.corr().abs()

    # Store highly correlated feature pairs
    anomalous_correlations = {}

    # Examine every unique pair of features
    for first_feature, second_feature in combinations(features.columns, 2):

        correlation = feature_correlations.loc[first_feature, second_feature]

        if correlation >= threshold:
            feature_pair = f"{first_feature} / {second_feature}"
            anomalous_correlations[feature_pair] = round(correlation, 3)

    return anomalous_correlations
