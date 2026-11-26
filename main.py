"""The Funniest Excuse for Skipping a Meeting — one-line entry.

Decision record (candidates weighed against the judge's brief:
humour first, then a sharp surprising turn, then truth to office life,
then tightness, then freshness — stock wifi/cat/dentist angles lose):

1. CHOSEN (122 chars):
   "Sorry, I can't make the meeting — I'm stuck in another meeting
   about why we have too many meetings, and it's running over."
   Wins: the recursion IS the joke — skipping a meeting because you
   are trapped in a meeting about too many meetings. It lands
   instantly with zero explanation, every office worker has lived
   it, and the kicker "and it's running over" twists the knife:
   even the meeting about meetings cannot end on time. Fresh angle,
   no stock excuse, one tight line.

2. REJECTED (97 chars):
   "Can't make it — my calendar and I are in couples therapy, and
   it just told me we need some space."
   Clever and fresh, but the laugh is a smile, not a belly laugh:
   the therapy metaphor needs a beat to parse, and "we need space"
   is a familiar punchline shape. Less true-to-life than the winner.

3. REJECTED (97 chars):
   "I have to skip — my mute button filed a restraining order
   after the last three-hour 'quick sync'."
   Sharp Zoom-era image and relatable, but "restraining order"
   is a slightly forced metaphor and the joke leans on the
   three-hour-sync setup rather than landing in one turn. The
   winner's irony is simpler and hits harder head-to-head.

4. REJECTED (stock, not used):
   Any wifi-died / cat-on-keyboard / dentist variant. The judge
   brief explicitly demotes these; they lose on freshness before
   the laugh is even weighed.

5. LENGTH NOTE: at 122 characters the winner sits well inside the
   200-character gate with room to spare, so no word had to be cut
   for length — every word earns its place. The em dash sets up
   the turn ("I'm stuck in another meeting") as a single breath,
   and the final clause ("and it's running over") is the punchline
   that re-frames the whole excuse. A shorter version without that
   clause ("...too many meetings.") still smiles, but the extra
   clause is what converts the smile into the knowing laugh, so
   the extra 22 characters are worth carrying.

The program writes exactly the chosen line plus a trailing newline
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "Sorry, I can't make the meeting \u2014 I'm stuck in another "
    "meeting about why we have too many meetings, and it's running over."
)


def validate_line(line: str) -> None:
    """Gate-check the entry before writing: 1-200 chars, one line."""
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
