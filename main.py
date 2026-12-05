"""Publish the one-line Wi-Fi roast as the program's output.

The roast itself lives in entry.txt next to this script. When the
program runs, it copies that file's bytes unchanged into the directory
named by MAKEFUN_OUTPUT_DIR (or /output when the variable is unset),
so the finished entry appears there as entry.txt.

Standard library only: no third-party imports, so it runs on the
make.fun server's Python 3.13.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def source_path() -> Path:
    """Return the entry text shipped beside this script."""
    return HERE / "entry.txt"


def output_dir() -> Path:
    """Return the output directory from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy entry.txt byte-for-byte into the output directory.

    Fail fast when the entry breaks the sealed scorer's gate (RULES.txt:
    one line, 1 to 180 characters, not only white space).
    """
    payload = source_path().read_bytes()
    text = payload.decode("utf-8")
    line = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(line) <= 180 or "\n" in line or not line.strip():
        raise SystemExit("entry fails the 1-180 single-line gate")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
