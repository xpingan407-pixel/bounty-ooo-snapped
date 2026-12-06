import os
import sys
from pathlib import Path


source = Path(__file__).resolve().parent / "entry.txt"
entry = source.read_text(encoding="utf-8").removesuffix("\n")

if not entry:
    print("Error: entry.txt is empty", file=sys.stderr)
    raise SystemExit(1)
if "\n" in entry:
    print("Error: entry.txt contains a newline", file=sys.stderr)
    raise SystemExit(1)
if len(entry) > 150:
    print("Error: entry.txt is longer than 150 characters", file=sys.stderr)
    raise SystemExit(1)

output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(entry + "\n", encoding="utf-8")
print(f"{output} ({len(entry)} characters)", file=sys.stderr)
