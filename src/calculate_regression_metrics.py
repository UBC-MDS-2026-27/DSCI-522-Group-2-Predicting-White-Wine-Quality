from sklearn.metrics import mean_absolute_error, root_mean_squared_error

def calculate_regression_metrics(y_true, y_pred):
    """
    Calculate RMSE and MAE for regression predictions.

    Parameters
    ----------
    y_true : array-like
        Actual target values.
    y_pred : array-like
        Predicted target values.

    Returns
    -------
    dict
        A dictionary containing the RMSE and MAE
        of the predictions.

    Raises
    ------
    ValueError
        If the inputs fail scikit-learn's input validation,
        such as when they have different lengths.

    Examples
    --------
    >>> calculate_regression_metrics([1, 2, 3], [2, 3, 4])
    {'RMSE': 1.0, 'MAE': 1.0}
    """
    rmse = root_mean_squared_error(y_true, y_pred)
    mae = mean_absolute_error(y_true, y_pred)

    return {"RMSE": rmse, "MAE": mae}