"""Copy entry.txt to the make.fun output directory, verifying size.

Reads MAKEFUN_OUTPUT_DIR only as a plain path (default /output).
Python 3.13 standard library only.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    with open(SOURCE, "rb") as f:
        data = f.read()
    if not 1 <= len(data) <= 199:
        raise SystemExit(f"entry.txt is {len(data)} bytes, expected 1-199")
    if not data.strip():
        raise SystemExit("entry.txt is only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    dest = os.path.join(OUTPUT_DIR, "entry.txt")
    shutil.copyfile(SOURCE, dest)
    copied = os.path.getsize(dest)
    if copied != len(data):
        raise SystemExit(f"copied size {copied} != source size {len(data)}")
    with open(dest, "rb") as f:
        copied_data = f.read()
    if hashlib.sha256(copied_data).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("copied entry.txt sha256 mismatch")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(f"wrote {dest} ({copied} bytes)")


if __name__ == "__main__":
    main()
