#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — a single sentence, deliberately built.

The line this entry submits is:

    Sorry I'm late—my houseplant staged an intervention about my screen
    time and brought notes.

Why it works, in the order a reader meets it:

* The apology lands first and stays plain. "Sorry I'm late" is the exact
  social move the moment requires, so nothing about the setup fights the
  reader. The em dash then promises that whatever follows will be stranger
  than the apology was ordinary, which is where the tension lives.
* The culprit is specific and domestic. Not "a plant", not "nature" — a
  houseplant, the quietest possible roommate, the thing that has supposedly
  been watching you from the corner for months without saying a word. That
  specificity is what makes the image stick instead of sliding past.
* The accusation reverses the expected roles. An intervention is something
  concerned humans stage for someone whose habits worry them; here the
  houseplant has apparently been keeping score on screen time, of all
  things — the one habit a plant, which does nothing but sit in light,
  is uniquely qualified to judge.
* The twist is saved for the final three words. "and brought notes" turns
  a one-off outburst into a prepared, documented, long-planned event. It
  implies lists, dates, examples. The joke does not end on the strange
  premise; it ends on the paperwork, and that escalation in the last beat
  is what earns the laugh.
* The excuse quietly incriminates the speaker. The houseplant is not an
  obstacle that ambushed an innocent person; it is right, and the lateness
  itself becomes evidence in its case. So the speaker arrives chastened
  rather than defensive, which makes the absurdity feel charming instead
  of evasive.
* Nothing in it is borrowed from the standard excuse drawer. No traffic,
  no alarm clock, no dog, no train, no "my phone died". Every noun here is
  doing fresh work, so the line cannot be mistaken for a template with the
  blanks filled in.
* It survives being said out loud, which is the real test for an excuse
  you would deliver standing in a doorway. The rhythm is one breath, the
  words are all common, and the punch arrives at the very end where a
  spoken pause naturally falls — no subordinate clause to trip over, no
  punctuation trick that only works on the page, and the listener gets
  the whole picture before the sentence lets go of them.

The gate for this bounty is a single sentence of 1–160 characters written
to /output/entry.txt. This script writes exactly that sentence plus a
trailing newline, creating the output directory first if needed, and
echoes the line to stdout so a human running it can see what was filed.
"""

import os

LINE = (
    "Sorry I'm late\u2014my houseplant staged an intervention "
    "about my screen time and brought notes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
