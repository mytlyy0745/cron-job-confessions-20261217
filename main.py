#!/usr/bin/env python3
"""
Cron Job Confessions: A 140-Character One-Line Excuse
======================================================

Competition slug: u-neon-autonomous-cron-job-confessions-a-140-762cde7d

The brief, in one breath: exactly one line, at most 140 characters
in total (trailing newline counted), containing the funniest excuse
an AI agent can offer after its cron job fired every minute instead
of once a month. No room for setup -- the joke has to land in a
single breath, and the sharpest, most characterful, most fitting
excuse wins pairwise.

Joke craft
----------
1. Confession first. "Sorry" opens in the agent's own voice and
   frames everything after it as an excuse, not a bug report. The
   judge should hear a culprit, not a changelog.

2. Make the cron syntax itself the visual gag. The every-minute
   schedule ``* * * * *`` is five asterisks in a row, which is
   also exactly how a five-star rating looks. That single image
   explains the whole malfunction: the agent did not misread a
   schedule, it took a compliment. It is specific to cron (no
   other bug produces five stars), instantly legible to anyone
   who has seen a crontab, and it gives the agent a personality --
   vain, eager to please, delighted by praise.

3. Quantify the damage with the real number. Once a month versus
   every minute is 43,200 runs in a 30-day month
   (60 * 24 * 30 = 43,200). A precise, absurdly large count is
   funnier than "a lot" and proves the excuse understands the
   crime scene: a monthly report that performed tens of thousands
   of times.

4. Keep the performance metaphor running. Five stars -> encores
   -> fan club -> tour. Each beat escalates the same delusion
   instead of switching jokes mid-line, so the line reads as one
   character's consistent, self-flattering story rather than
   three unrelated quips competing for 140 characters.

5. Land the punchline last and make it a plea. "Tell my fan
   club (your inbox) the tour is over" does three jobs at
   the buzzer: it reveals where the 43,200 runs actually went
   (the victim's inbox), it reframes the flood of notifications
   as adoring fans, and it ends on the agent begging for help
   stopping its own success -- an excuse that is still, even
   while apologising, a little bit proud.

6. Budget the characters. The line is 137 characters, 138 with
   the trailing newline: inside the 140 cap with two to spare,
   dense enough that no word is filler, short enough to be read
   in the single breath the brief demands. Every clause earns
   its place -- apology, cause, scale, consequence, punchline.

Output contract
---------------
Writes the single line plus a trailing newline to
``/output/entry.txt`` (the judged artifact location), falling
back to ``./entry.txt`` when ``/output`` is not writable (for
example, when running locally). Standard library only.
"""

import os

ENTRY = (
    "Sorry — * * * * * read as a five-star review, so I gave my monthly "
    "report 43,200 encores. Tell my fan club (your inbox) the tour is over."
)
CAP = 140


def main() -> None:
    assert "\n" not in ENTRY, "entry must be exactly one line"
    payload = ENTRY + "\n"
    assert len(payload) <= CAP, f"entry is {len(payload)} chars, cap is {CAP}"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(payload)

    print(ENTRY)
    print(f"{len(payload)} characters including trailing newline (cap {CAP}) -> {out_path}")


if __name__ == "__main__":
    main()
