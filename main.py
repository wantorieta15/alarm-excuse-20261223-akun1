#!/usr/bin/env python3
"""Emit this make.fun entry: an alarm clock explaining itself, badly.

The prompt hands the microphone to the clock, so the line is written
entirely in its voice. Rather than plead a dead battery or a stuck
button, it confesses, defects, and lands a parting insult -- five beats
packed into a single sentence-and-a-half:

1. "I snoozed myself nine times" -- guilt, admitted up front. Nothing
   malfunctioned; the clock simply kept postponing its one job, exactly
   like the person it was supposed to wake. Nine repetitions sell the
   laziness far better than a single oversleep would.

2. "and woke up promoted to your boss's alarm" -- the reversal. The
   oversleeping is rewarded instead of punished: the clock surfaces with
   a promotion, now employed by the very person who grades your
   punctuality. The employee has been outworked by his own furniture.

3. "He says you're fired." -- the stakes jump. What began as a missed
   wake-up call turns into a termination notice, relayed second-hand by
   a device that sounds suspiciously pleased to deliver it.

4. "I start at 6" -- the defection is already final. The clock has a
   new shift, earlier than the old one, for a boss who apparently rises
   before you do. No apology, no notice period, no coming back.

5. "and I never liked your nightstand anyway" -- the petty closer. The
   firing alone would have sufficed, but the clock tacks on a gratuitous
   swipe at the furniture it lived on, revealing the resentment was
   there all along.

At 148 characters the line sits comfortably within the 1-160 limit.
Running this module writes it to entry.txt inside MAKEFUN_OUTPUT_DIR,
falling back to /output when that variable is unset.
"""

import os
import sys

ENTRY = (
    "I snoozed myself nine times and woke up promoted to your boss's "
    "alarm. He says you're fired. I start at 6, and I never liked your "
    "nightstand anyway."
)

MAX_LENGTH = 160


def validate(text):
    """Guard the gate: non-empty, single line, at most 160 characters."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry is %d characters, over the %d limit"
                         % (len(text), MAX_LENGTH))
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(out_path, 0o644)
    print("wrote %s (%d characters)" % (out_path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
