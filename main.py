"""Write the one-line entry for the typing-dots bounty."""

import os
import stat
from pathlib import Path


def entry_line() -> str:
    # Final mechanism: pasta plated for two is the single personal detail;
    # the rehearsed "no worries" collides with it in the final clause.
    return (
        "I rehearsed 'no worries' as the dots vanished, then ate the pasta "
        "I'd plated for two to look casually optimistic."
    )


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    line = entry_line()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    output.write_text(line + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
