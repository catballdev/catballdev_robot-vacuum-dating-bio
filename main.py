"""Write the contest entry into the configured output directory.

This small deterministic utility reads a single-line entry from the
line.txt file that lives alongside this script and writes its exact
bytes to entry.txt inside the directory specified by the
MAKEFUN_OUTPUT_DIR environment variable (defaults to /output).

Requirements preserved:
- Always locate line.txt relative to this file (Path(__file__).resolve())
- Create the output directory if necessary
- Write identical bytes every run and set output file mode to 0644
"""

import os
from pathlib import Path


def main():
    # locate line.txt next to this script (not relative to CWD)
    path = Path(__file__).resolve().parent / "line.txt"

    # Read raw bytes to ensure we reproduce the file exactly.
    text = path.read_bytes()

    # Determine output directory from env or use the default.
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / "entry.txt"

    # Write the exact bytes and make the file world-readable.
    outpath.write_bytes(text)
    outpath.chmod(0o644)


if __name__ == "__main__":
    main()
