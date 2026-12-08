import io
import os
import zipfile

import pytest
import requests

from src.download_zip import download_zip

# The FakeResponse, make_zip and serve helpers follow the pattern in the
# DSCI 522 breast cancer predictor template's tests/test_download_zip.py.

class FakeResponse:
    """A stand-in for what requests.get returns, so the tests need no internet."""

    def __init__(self, content, status_code=200):
        self.content = content
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} Error")


def make_zip(files):
    """Return the bytes of a zip archive holding `files` ({name: text})."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zip_file:
        for name, text in files.items():
            zip_file.writestr(name, text)
    return buffer.getvalue()


@pytest.fixture
def serve(monkeypatch):
    """Make requests.get return the given content and status code."""

    def _serve(content, status_code=200):
        monkeypatch.setattr(
            requests,
            "get",
            lambda url, timeout: FakeResponse(content, status_code),
        )

    return _serve


# Normal cases


def test_saves_only_the_named_file_and_returns_its_path(serve, tmp_path):
    serve(make_zip({"red.csv": "1;2\n", "white.csv": "3;4\n"}))
    path = extract_file_from_zip_url(
        "https://example.com/wine.zip", "white.csv", str(tmp_path)
    )
    assert path == str(tmp_path / "white.csv")
    assert (tmp_path / "white.csv").read_text() == "3;4\n"
    # the other file is not saved
    assert not (tmp_path / "red.csv").exists()


def test_creates_missing_folder(serve, tmp_path):
    serve(make_zip({"white.csv": "3;4\n"}))
    directory = tmp_path / "new" / "folder"
    extract_file_from_zip_url(
        "https://example.com/wine.zip", "white.csv", str(directory)
    )
    assert (directory / "white.csv").exists()


# Edge cases


def test_finds_file_in_a_subfolder_of_the_archive(serve, tmp_path):
    serve(make_zip({"inner/white.csv": "3;4\n"}))
    path = extract_file_from_zip_url(
        "https://example.com/wine.zip", "white.csv", str(tmp_path)
    )
    # saved directly in the folder, without the archive's subfolder
    assert path == str(tmp_path / "white.csv")


# Errors


def test_missing_file_raises_error(serve, tmp_path):
    serve(make_zip({"red.csv": "1;2\n"}))
    with pytest.raises(ValueError, match="has no file white.csv"):
        extract_file_from_zip_url(
            "https://example.com/wine.zip", "white.csv", str(tmp_path)
        )