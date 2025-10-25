"""Common utilities for working with plist files"""
import plistlib
from pathlib import Path


def load_plist(xml_path: Path) -> dict:
    """
    Loads a plist file and parses it into a dictionary. This function reads the
    specified XML file containing plist data and converts it into a Python
    dictionary. It throws an exception if the file does not exist or if there is
    an error during parsing.

    :param xml_path: Path to the XML file to be loaded
    :type xml_path: Path
    :return: A dictionary representing the parsed plist data
    :rtype: dict
    :raises FileNotFoundError: When the specified XML file is not found
    :raises Exception: When there is an error parsing the XML file
    """
    if not xml_path.is_file():
        raise FileNotFoundError(f"Plist not found: {xml_path}")

    try:
        with open(xml_path, 'rb') as fp:
            plist_data = plistlib.load(fp)
    except FileNotFoundError as e:
        print(f"Error: XML file not found: {xml_path}")
        raise e
    except Exception as e:
        print(f"Error parsing XML file: {e}")
        raise e
    return plist_data