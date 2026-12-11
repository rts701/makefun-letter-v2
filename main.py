#!/usr/bin/env python3
# Writes my short letter to a friend after their first crypto mistake
# into entry.txt, in whichever output folder the harness points at.

import os
from pathlib import Path

LETTER = """Hey,

So you sent it on the wrong network and watched it vanish. I know that stomach-drop feeling — I've refreshed a block explorer at 2 a.m., hoping the money would magically reappear. It didn't, and yours won't either. That's not because you're careless. The buttons are designed to look identical right up until they aren't.

Here's the one lesson worth keeping: send a tiny test amount first, and check the network twice before the real transfer. Ten seconds of boring caution beats a week of hoping.

You paid tuition, same as everyone who stayed in this space. You're not behind, and you're definitely not alone. Coffee's on me.

— me"""


def save_letter(folder):
    """Save LETTER as entry.txt inside folder, readable by everyone."""
    # Bounty gate: UTF-8 text of 1-700 characters, not whitespace-only.
    assert 1 <= len(LETTER) <= 700, "letter must be 1-700 characters"
    assert LETTER.strip(), "letter must not be whitespace only"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LETTER, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback when
    # the program is run by hand outside the harness.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_letter(out_dir)


if __name__ == "__main__":
    main()
