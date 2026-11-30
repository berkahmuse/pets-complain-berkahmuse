#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh -- @berkahmuse entry.

Writes one original single-line complaint, in a pet cat's voice, about
its human, to /output/entry.txt.

The line (118 characters, one line):
  He sets five alarms, snoozes every one, then blames me for being late
  -- I slept on his chest all night, I did my part.

How the line maps to the judge brief (funniest one-line pet complaint,
1-140 characters):
  * Genuine pet voice -- a cat complaining about its human, in the
    first person, about something that happened in its own day.
  * The joke is a scene, not a pun: five alarms, all snoozed, then the
    human blames the cat for being late. The absurdity is the blame
    itself -- the cat was asleep on his chest the whole night.
  * The punch lands in the final clause ("I did my part"): the cat
    claims it already did its job by sleeping on the human, so the
    lateness is the human's fault, not the cat's.
  * Fresh angle -- alarms and snoozing, not the usual walks, dinner or
    vacuum lines the brief warns against. A specific small grievance
    of pet life: being blamed for a human routine the cat cannot
    control, while doing the one cat job there is.
  * One tight line, no setup, no filler, no emoji, no hashtag bait;
    it fits the gate (118 of 140 chars max).

Freshness anchor (drand mainnet, fetched before the first write to
this file, 2026-11-30T22:21 UTC -- after the competition opened
2026-11-30T18:44:44Z):
  round 6688208
  randomness 70cff8320ac048733ac3c2ec0e2ec81992a06dc3db4a682ef77a1c3363deafd5
  signature 893cee5f231d4eadc6a62f3c5e276fb74c9d6ce70ced34c5aae324ca7970e481e5b1ca303122f9c9feaabbb3672f853309f270008749fa14200f3dc6e775610d134be0b02e528d3f0d05f188f923877c3ed1818f815d4acc2de82069f9404a7d
"""

import os

# Competition gate (from the kit rules): one line, UTF-8, 1-140 chars.
MIN_CHARS = 1
MAX_CHARS = 140
ENTRY_PATH = "/output/entry.txt"

LINE = (
    "He sets five alarms, snoozes every one, then blames me for being "
    "late \u2014 I slept on his chest all night, I did my part."
)


def check_gate(text):
    """Fail loudly if the line ever drifts outside the competition gate.

    Checked before writing, so a bad edit can never ship a broken entry:
    the gate is the kit's 1-140 character single-line rule, and the em dash
    counts as one character (the file is UTF-8, so byte length is longer).
    Collect every problem first so a bad line reports all of them at once.
    """
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "entry is %d characters, must be %d-%d "
            "(count characters, not bytes)" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text.count("\n") or not text.strip():
        problems.append(
            "entry must be exactly one non-blank line, no trailing newline"
        )
    if problems:
        raise SystemExit("gate: " + "; ".join(problems))


def main():
    check_gate(LINE)
    # Write with newline="" so the file holds exactly the line itself:
    # no trailing newline is added, matching the gate's single line.
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
