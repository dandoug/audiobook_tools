"""Apply title and track number from iTunes XML to MP3 files."""
import os
import argparse
from pathlib import Path
from datetime import datetime, timezone

from mutagen.id3 import ID3, TIT2, TRCK
from mutagen.id3 import ID3NoHeaderError

from audiobook_utilities.plist_services import load_plist
from audiobook_utilities.validators import validate_mp3_dir


def update_mp3_tags(plist_data: dict, mp3_dir_path: Path, name_format: str):
    """
    Use the date from an iTunes XML (plist) file and update
    the Title (TIT2) and Track Number (TRCK) ID3 tags of corresponding
    MP3 files in the specified directory.
    """
    tracks = plist_data.get('tracks', [])
    if not tracks:
        print("No tracks found in the XML file.")
        return

    print(f"Found {len(tracks)} track entries in XML.")
    updated_count = 0
    not_found_count = 0

    for track_info in tracks:
        title = track_info.get('Name')
        track_num = track_info.get('Track Number')
        # Using 'Numeric Path' to guess the filename (e.g., '1' -> '1.mp3')
        numeric_path = track_info.get('Numeric Path')
        # Optional: use 'Date Modified' from plist to set filesystem mtime
        date_modified_str = track_info.get('Date Modified')

        if title and track_num is not None and numeric_path:
            # Construct the expected MP3 filename using the provided format
            mp3_filename = name_format.format(num=int(numeric_path.strip()))
            mp3_filepath = mp3_dir_path / mp3_filename

            if mp3_filepath.exists():
                try:
                    # Load the ID3 tags
                    try:
                        audio = ID3(mp3_filepath)
                    except ID3NoHeaderError:
                        # Add ID3 tag header if it doesn't exist
                        print(f"Adding ID3 header to: {mp3_filename}")
                        audio = ID3()

                    # Update Title (TIT2)
                    audio['TIT2'] = TIT2(encoding=3, text=title)  # encoding=3 is UTF-8

                    # Update Track Number (TRCK)
                    audio['TRCK'] = TRCK(encoding=3, text=str(track_num))

                    # Save the changes
                    audio.save(mp3_filepath, v2_version=3)

                    # If provided, set file modified time from plist 'Date Modified' (e.g., 2014-10-21T14:08:44Z)
                    if date_modified_str:
                        try:
                            # Parse ISO 8601 with 'Z' (UTC)
                            dt = datetime.strptime(date_modified_str,
                                                   "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                            mtime = dt.timestamp()
                            # Use the same value for atime to avoid unintended atime changes
                            os.utime(mp3_filepath, (mtime, mtime))
                        except Exception as _:
                            # Non-fatal: continue even if timestamp parsing/apply fails
                            pass

                    print(f"Updated: {mp3_filename} -> Title: '{title}', Track: {track_num}")
                    updated_count += 1

                except Exception as e:
                    print(f"Error updating {mp3_filename}: {e}")
            else:
                print(f"Warning: MP3 file not found: {mp3_filename}")
                not_found_count += 1
        else:
            print(f"Warning: Skipping track entry due to missing data: {track_info}")

    print("\n--- Summary ---")
    print(f"Successfully updated tags for {updated_count} files.")
    if not_found_count > 0:
        print(f"Could not find {not_found_count} corresponding MP3 files.")


def _parse_args():
    parser = argparse.ArgumentParser(
        description="Update MP3 ID3 tags from an iTunes XML (plist) using 'Numeric Path' to locate files."
    )
    parser.add_argument(
        "--plist",
        required=True,
        type=Path,
        help="Path to the XML plist file.",
    )
    parser.add_argument(
        "--mp3-dir",
        required=True,
        type=Path,
        help="Directory containing the MP3 files.",
    )
    parser.add_argument(
        "--name-format",
        default="{num:02}.mp3",
        help="Format for generating MP3 filenames from 'Numeric Path'. Use {num} as the placeholder. "
             'Examples: "{num:02}.mp3", "Track {num}.mp3"',
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = _parse_args()

    update_mp3_tags(load_plist(args.plist),
                    validate_mp3_dir(args.mp3_dir),
                    args.name_format)
