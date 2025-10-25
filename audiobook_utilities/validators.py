"""Validates used by audiobook_tools"""
from pathlib import Path


def validate_mp3_dir(mp3_dir: Path) -> Path:
    """
    Validates whether the provided directory path is a valid directory. Raises an
    exception if the directory does not exist.

    :param mp3_dir: The path to the directory to validate.
    :type mp3_dir: Path
    :return: A `Path` object representing the validated directory.
    :rtype: Path
    :raises NotADirectoryError: If the provided directory path does not exist.
    """
    if not mp3_dir.is_dir():
        raise NotADirectoryError(f"Directory does not exist: {mp3_dir}")
    return mp3_dir
