#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — writes exactly one emoji to /output/entry.txt.

Candidate emojis considered (judge criteria, in order: shows the wallet
today, funniest/sharpest hit, most painfully accurate, instantly understood,
exactly one emoji):
  - U+1FAE0 MELTING FACE (chosen): the wallet is not dead, it is slowly
    melting to dust — funnier and more painfully accurate than a headstone,
    and every trader instantly reads a melting face as "my money is
    dissolving". 4 UTF-8 bytes.
  - U+1FAA6 HEADSTONE (runner-up): "my wallet is dead" — the obvious joke
    the field will overuse, and less accurate: the wallet is still alive,
    still grinding, just dissolving.
The entry is exactly one emoji, no words, no numbers, no newline.
"""

import os
import sys

EMOJI = "\U0001FAE0"  # MELTING FACE


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = EMOJI.encode("utf-8")
    # Write via a temp file so a partial write never ships, then chmod 0644
    # before the atomic rename (a 0600 output is unreadable to the grader).
    tmp = path + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    # Self-check: exactly one code point, valid UTF-8, no trailing newline.
    # The point must sit in the emoji range (a stray letter or digit would
    # fail the judge's "exactly one emoji" rule), and the finished file must
    # still be mode 0644 after the rename (a filesystem surprise that left
    # it 0600 would make it unreadable to the grader).
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    assert len(text) == 1 and text == EMOJI, "entry must be exactly one emoji"
    assert 0x1F000 <= ord(text) <= 0x1FAFF, "entry must be an emoji code point"
    assert len(raw) == 4, "melting face is 4 UTF-8 bytes"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry.txt must be 0644"
    print("entry.txt:", text, "bytes:", len(raw))
    return 0


if __name__ == "__main__":
    sys.exit(main())
