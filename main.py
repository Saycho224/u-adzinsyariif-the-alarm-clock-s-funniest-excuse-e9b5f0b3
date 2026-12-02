#!/usr/bin/env python3
"""The Noise Complaint — entry program for make.fun competition
u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.

Writes one line — the excuse an alarm clock gives for letting its owner
sleep in — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (from kit competition.yaml / RULES.txt): /output/entry.txt must be
UTF-8 text of 1 to 100 characters, not only white space, a single line.
This program validates the line against that gate before writing, then
re-reads the written file and verifies it byte-for-byte (size + SHA-256),
failing loudly on any mismatch.

Python 3 standard library only. No network access.
"""

import hashlib
import os
import sys

ENTRY = "I filed a noise complaint against the morning and refused to ring until it apologised."

MIN_CHARS = 1
MAX_CHARS = 100


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    line = ENTRY

    # --- Gate validation (before writing) ---
    if "\n" in line or "\r" in line:
        fail("entry is not a single line")
    if not line.strip():
        fail("entry is only white space")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        fail(
            "entry is %d characters, outside the gate range %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    for ch in line:
        if ord(ch) < 0x20 and ch not in ("\t",):
            fail("entry contains a control character U+%04X" % ord(ch))
        if ord(ch) == 0x7F:
            fail("entry contains a DEL character U+007F")
    try:
        data = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        fail("entry is not valid UTF-8: %s" % exc)
    if len(data) != len(line.encode("utf-8")):
        fail("UTF-8 round-trip mismatch")

    # --- Write ---
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if out_dir.endswith("entry.txt"):
        out_path = out_dir
        directory = os.path.dirname(out_path) or "."
    else:
        directory = out_dir
        out_path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(out_path, "wb") as fh:
        fh.write(data)

    # --- Verify the written file byte-for-byte ---
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        fail("written file differs from the entry bytes")
    if written.endswith(b"\n"):
        fail("written file has a trailing newline")
    digest = hashlib.sha256(written).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(written), digest))
    print("entry: %s" % line)


if __name__ == "__main__":
    main()
