import pandas as pd


def correlations_with_target(data, target):
    """Calculate the Pearson correlation of each feature with the target.

    Only numeric features are used. The correlations measure linear
    associations only, so they say nothing about cause and effect.

    Parameters
    ----------
    data : pandas.DataFrame
        The data: one numeric column for the target, and the features.
    target : str
        The name of the column with the target of each row, e.g. "quality".

    Returns
    -------
    pandas.DataFrame
        One row per numeric feature, sorted from the most negative to the most
        positive correlation, with the columns "Predictor" (the feature's name)
        and "Pearson correlation with <target>".

    Raises
    ------
    TypeError
        If `data` is not a pandas DataFrame.
    ValueError
        If `data` has no rows, `target` is not one of its numeric columns,
        or it has no numeric feature.

    Examples
    --------
    data = pd.DataFrame({"alcohol": [9, 10, 12], "quality": [5, 6, 7]})
    correlations_with_target(data, "quality")
      Predictor  Pearson correlation with quality
    0   alcohol                          0.981981
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame.")
    if data.empty:
        raise ValueError("data has no rows.")
    if target not in data.select_dtypes(include="number").columns:
        raise ValueError(f"{target} is not a numeric column of data.")
    features = data.drop(columns=target).select_dtypes(include="number").columns
    if len(features) == 0:
        raise ValueError("data has no numeric feature.")

    # correlate each feature with the target, from most negative to most positive
    return (
        data[[*features, target]]
        .corr()[target]
        .drop(target)
        .sort_values()
        .rename(f"Pearson correlation with {target}")
        .rename_axis("Predictor")
        .reset_index()
    )