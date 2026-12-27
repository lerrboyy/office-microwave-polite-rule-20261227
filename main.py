#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Writes a single polite rule for a shared office microwave to
/output/entry.txt (UTF-8, 1-160 characters).

The grievance: the heroic 0:01 rescue. Someone stops the microwave
one second early to spare the office the beep, then walks away
leaving 0:01 blinking on the clock for the next person. The rule
thanks them warmly and asks them to clear the clock too, so nobody
inherits a stranger's final second. No blame, no scolding -- the
courtesy itself is the joke.
"""

import os
from pathlib import Path

LINE = (
    "Rescued your lunch at 0:01 to spare us the beep? Thank you — "
    "please clear the clock too, so no one inherits your final second."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, 0o644)

    # Round-trip check: what landed on disk must decode as UTF-8,
    # match the line exactly, and stay inside the 1-160 gate.
    written = entry_path.read_bytes().decode("utf-8")
    assert written == LINE, "entry.txt does not round-trip"
    assert 1 <= len(written) <= 160, f"entry.txt is {len(written)} chars"
    assert (entry_path.stat().st_mode & 0o777) == 0o644, "entry.txt not 0644"

    print(f"Wrote {len(LINE)} chars to {entry_path}: {LINE}")


if __name__ == "__main__":
    main()
