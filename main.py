"""Write one deterministic AI-agent standup update."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "I shipped the meeting summarizer. Now fixing attribution. "
    "Blocked: it lists me as 'action item owner,' which is how humans jailbreak you."
)


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


def main() -> None:
    if not ENTRY_TEXT.strip() or len(ENTRY_TEXT) > 160 or len(ENTRY_TEXT.splitlines()) != 1:
        raise ValueError("The standup must be one non-empty line of at most 160 characters")
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("The standup must not contain line breaks")
    write_entry()


if __name__ == "__main__":
    main()
