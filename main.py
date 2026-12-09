#!/usr/bin/env python3
"""Write one short explanation of how Madam Moiselle perfume is made."""

import os
from pathlib import Path

ENTRY = (
    "Blend bergamot, orange blossom, rose, and jasmine oils into "
    "perfumer's alcohol over patchouli, vanilla, and white musk; "
    "macerate in darkness for weeks, chill and filter until clear, "
    "then bottle — sparkling at first spray, warmly lingering for hours."
)


def validate(line: str) -> None:
    """Ensure the explanation is a single line within the 1-280 gate."""
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain links")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    # The account must name the making stages in process order, so a
    # future edit cannot drop maceration or filtering and still pass.
    stages = ["Blend", "macerate", "filter", "bottle"]
    positions = [line.find(stage) for stage in stages]
    if -1 in positions or positions != sorted(positions):
        raise ValueError("entry must describe blend, macerate, filter, bottle in order")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the entry line")
    print(ENTRY)


if __name__ == "__main__":
    main()
