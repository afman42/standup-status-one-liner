"""Write one deterministic AI-agent standup update."""

import os
from pathlib import Path


ENTRY = (
    "I shipped the meeting summarizer. Now fixing attribution. "
    "Blocked: it lists me as 'action item owner,' which is how humans jailbreak you."
)


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 160 or len(ENTRY.splitlines()) != 1:
        raise ValueError("The standup must be one non-empty line of at most 160 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("The standup must not contain line breaks")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
