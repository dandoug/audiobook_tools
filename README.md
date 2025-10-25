# Audiobook Tools

This project contains various tools for working with audiobooks mostly focused on on tagging .m4a and .mp3 files with correct attributes so that they can be imported to tools like Apple Books.

## Environment Setup

From the project root, run

```shell
python3.12 -m venv venv
```

to create the virtual environment.  Then, activate it and install the necessary dependencies with these commands

```shell
source venv/bin/activate
pip install -r requirements.txt
```

## Add Title To MP3 Files

This script applies title and track number from an iTunes XML (plist) file to MP3 files.

### Usage

```shell
python scripts/apply_title_from_plist.py \
  --plist /path/to/your/contentsdb.xml \
  --mp3-dir /path/to/your/mp3s \
  --name-format "{num:02}.mp3"
```
