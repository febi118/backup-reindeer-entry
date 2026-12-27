"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Candidate names considered, each from a different angle:
1. Pun name: "Plan Bambi, Santa's backup reindeer, called only when
   Rudolph's nose needs a sick day." Neat pun, but Plan B is the first
   joke most entrants would reach for, and Bambi is borrowed.
2. Alliterative standby: "Standby Stanley, Santa's backup reindeer:
   nine years on call, first shift tonight, still wearing a visitor
   badge." The visitor badge is a good specific image, but the line
   spends words on setup before the grin.
3. Unqualified hire: "Nigel, Santa's backup reindeer: allergic to
   snow, afraid of heights, available immediately." A clean list
   joke, yet the unqualified-understudy angle is well worn.
4. Modern on-call: "On-Call Carl, Santa's backup reindeer: phone at
   4%, antlers at 100%, expectations managed." Specific and current,
   but the percentages fight the fairy-tale setting.
5. The embarrassed nose: "Santa's backup reindeer is Doug: his nose
   only glows when he's embarrassed, so one compliment from Santa
   and he'll outshine Rudolph." This is the pick. Doug is a plain,
   funny name for a magical job; the line names him as Santa's
   backup at once, twists the famous glowing nose into a character
   flaw instead of repeating it, and lands the surprise in the last
   words, where the backup beats Rudolph by being complimented.

The chosen line is one breath, names the backup reindeer plainly,
and stays under the 160-character gate with every word working.

Pre-submit recheck: the compliment mechanism still reads clearly
on a second pass and Doug remains the joke, so the line itself
stays unchanged; only this note is new.
"""

import os

LINE = (
    "Santa's backup reindeer is Doug: his nose only glows when "
    "he's embarrassed, so one compliment from Santa and he'll "
    "outshine Rudolph."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
