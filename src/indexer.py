from pathlib import Path

WHITELIST: set[str] = {'.py', '.md', '.txt'}


def file_founder(file: Path) -> list[Path]:
    """Recursively collect the corpus files to index under a directory.

    Only regular files whose extension is listed in ``WHITELIST`` are
    kept; directories and every other file type are skipped. The result
    is sorted so that the index is identical from one run to the next.

    Args:
        file: Root directory to scan (e.g. ``Path("data/raw")``).

    Returns:
        Sorted list of matching file paths, relative to the working
        directory when ``file`` is relative. Empty if the directory does
        not exist or contains no matching file.
    """
    files: list[Path] = []
    for elem in file.rglob("*"):
        if not elem.is_file() or elem.suffix not in WHITELIST:
            continue
        files.append(elem)
    return sorted(files)
