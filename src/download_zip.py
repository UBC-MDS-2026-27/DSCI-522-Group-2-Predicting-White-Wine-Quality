import os
import zipfile
from io import BytesIO

import requests


def download_zip(url, file_name, directory):
    """Download a zip archive from a URL and save one of its files to a folder.

    Only the file whose name matches `file_name` is saved; the zip archive
    and its other files are not. The file keeps its name, without the
    subfolders it may have inside the archive.

    Parameters
    ----------
    url : str
        The URL of the zip archive, e.g.
        "https://archive.ics.uci.edu/static/public/186/wine+quality.zip".
    file_name : str
        The name of the file to extract, e.g. "winequality-white.csv".
    directory : str
        The folder to save the file in. It is created if it doesn't exist.

    Returns
    -------
    str
        The path of the saved file.

    Raises
    ------
    requests.HTTPError
        If the download fails (e.g., the URL doesn't exist).
    ValueError
        If the file at the URL is not a zip archive, or the archive has no
        file called `file_name`.

    Examples
    --------
    >>> download_zip(
    ...     "https://archive.ics.uci.edu/static/public/186/wine+quality.zip",
    ...     "winequality-white.csv",
    ...     "data/raw",
    ... )
    'data/raw/winequality-white.csv'
    """
    response = requests.get(url, timeout=60)
    response.raise_for_status()

    zip_bytes = BytesIO(response.content)
    if not zipfile.is_zipfile(zip_bytes):
        raise ValueError(f"The file at {url} is not a zip archive.")

    with zipfile.ZipFile(zip_bytes) as archive:
        # a file can sit in a subfolder of the archive, so compare names only
        matches = [
            name for name in archive.namelist() if os.path.basename(name) == file_name
        ]
        if not matches:
            raise ValueError(f"The zip archive at {url} has no file {file_name}.")

        os.makedirs(directory, exist_ok=True)
        file_path = os.path.join(directory, file_name)
        with open(file_path, "wb") as f:
            f.write(archive.read(matches[0]))

    return file_path