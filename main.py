#!/usr/bin/env python3
"""Write one prediction line to the output directory."""

import os
from pathlib import Path

LINE = (
    "In 2027, the first AI to be fired will lose a multisig seat, not a job: "
    "a DAO will vote out its model treasurer after one $20 million trade "
    "no human approved."
)


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory).expanduser() / "entry.txt"


def check_line(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(payload)
    os.chmod(temporary, 0o644)
    os.replace(temporary, path)
    if path.read_bytes() != payload:
        raise OSError("written entry does not match the line")


if __name__ == "__main__":
    main()
