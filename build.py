#!/usr/bin/env python3
"""Build build/bepixeled-sans.ttf from src/bepixeled-sans.bdf (stdlib + Java)."""
import hashlib
import os
import struct
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "src" / "bepixeled-sans.kbitx"
OUTPUT = ROOT / "build" / "bepixeled-sans.ttf"
JAR = ROOT / "tools" / "BitsNPicas.jar"
JAR_URL = "https://github.com/kreativekorp/bitsnpicas/releases/download/v2.2.2/BitsNPicas.jar"
JAR_SHA256 = "22685a52bc1a7f26680f80197548e74dc61a9f58eb083d6f700220a48a1165a6"

UNITS_PER_PIXEL = 100
EM_PIXELS = 9               # the size Besprited loads the font at
ASCENT, DESCENT = 9, 2      # line box, in pixels


def fetch_jar():
    if not JAR.exists():
        print(f"Downloading {JAR_URL}")
        JAR.parent.mkdir(exist_ok=True)
        with urllib.request.urlopen(JAR_URL) as response:
            JAR.write_bytes(response.read())
    if hashlib.sha256(JAR.read_bytes()).hexdigest() != JAR_SHA256:
        sys.exit(f"Checksum mismatch: delete {JAR} and retry.")


def checksum(data):
    data = data + b"\0" * (-len(data) % 4)
    return sum(struct.unpack(f">{len(data) // 4}I", data)) & 0xFFFFFFFF


def set_units_per_em(path):
    """Bits'N'Picas makes the em ascent+descent tall. Shrink it to EM_PIXELS
    so that one font pixel is one screen pixel at size EM_PIXELS."""
    font = bytearray(path.read_bytes())
    for i in range(struct.unpack_from(">H", font, 4)[0]):
        record = 12 + 16 * i
        tag, _, offset, length = struct.unpack_from(">4sIII", font, record)
        if tag == b"head":
            break
    else:
        sys.exit("No head table in the generated TTF.")

    found = struct.unpack_from(">H", font, offset + 18)[0]
    expected = (ASCENT + DESCENT) * UNITS_PER_PIXEL
    if found != expected:
        sys.exit(f"unitsPerEm is {found}, expected {expected}: check FONT_ASCENT "
                 f"({ASCENT}) and FONT_DESCENT ({DESCENT}) in {SOURCE.name}.")

    struct.pack_into(">H", font, offset + 18, EM_PIXELS * UNITS_PER_PIXEL)
    struct.pack_into(">I", font, offset + 8, 0)
    struct.pack_into(">I", font, record + 4, checksum(bytes(font[offset:offset + length])))
    struct.pack_into(">I", font, offset + 8, (0xB1B0AFBA - checksum(bytes(font))) & 0xFFFFFFFF)
    path.write_bytes(font)


def main():
    fetch_jar()
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.unlink(missing_ok=True)
    env = {**os.environ}
    env.setdefault("SOURCE_DATE_EPOCH", "0")  # reproducible timestamps
    subprocess.run(
        ["java", "-jar", str(JAR), "convertbitmap", "-f", "ttf",
         "-w", str(UNITS_PER_PIXEL), "-h", str(UNITS_PER_PIXEL),
         "-o", str(OUTPUT), str(SOURCE)],
        check=True, env=env)
    if not OUTPUT.exists():
        sys.exit("Bits'N'Picas did not produce a TTF.")
    set_units_per_em(OUTPUT)
    print(f"Built {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
