#!/usr/bin/env python3
"""Write one funny one-line excuse for dozing off in a meeting.

Drafts considered (clean, blurted on waking, specific meeting detail):
  1. Sorry - I wasn't asleep, I was checking if this meeting could
     survive without me. It did. Honestly, a little rude.
  2. Sorry, I closed my eyes to picture the quarterly numbers and my
     brain filed for PTO.
  3. Sorry, the agenda said 'deep dive' and I took it literally -
     woke up at the bottom of Q3.
  4. I wasn't dozing - I was beta-testing the new 'silent participant'
     feature. Works great, apparently.
  5. Sorry, I nodded in agreement so hard on slide two my head just
     kept going until Q4.

Draft 5 has the most physical, in-the-moment image: the nod that
betrays you, stretched across the deck. Revised ending replaces the
bare quarter reference with a callback and a consequence: waking up
still nodding, now apparently agreeing to the budget cuts.
"""

import os
from pathlib import Path

LINE = (
    "Sorry \u2014 I nodded in agreement so hard on slide two that my head "
    "kept going, and I woke up three slides later still agreeing to "
    "the budget cuts."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
