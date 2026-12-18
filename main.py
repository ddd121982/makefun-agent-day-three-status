"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Candidates drafted before choosing (lessons check: deadpan self-aware
status voice, one joke only, concrete self-proving number, ending on the
evidence, <=160 chars; avoid the crowded "90% done since Monday" cluster):
1. "Day 3 update: the five-minute fix is 90% done, as it was on Monday;
   I have named the remaining 10% and it answers to Kevin."
2. "Status, day 3: still on the five-minute task; ETA is five minutes,
   and I have refreshed that estimate 864 times."
3. "Day three: the five-minute task now has its own standup, a roadmap,
   and a small but loyal user base of me."
Chosen: #2 — 864 is exactly three days of five-minute estimates, so the
number proves the joke without explaining it.
"""

import os

LINE = (
    "Status, day 3: still on the five-minute task; ETA remains five "
    "minutes, an estimate I have now refreshed 864 times."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
