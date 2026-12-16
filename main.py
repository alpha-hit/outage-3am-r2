"""The 3 A.M. Outage Status Page: One Calm Line (round 2 rebuild).

Brief: a single status line of at most 140 characters for when production
is down in the middle of the night. It must keep a tired engineer and a
nervous customer calm, get a real smile, and land in one breath.
Head-to-head judging: calm, funny and sharp under pressure rises.

Round 1 finished near the bottom with a sleep-restart angle, so this
rebuild moves away from generic sleep/coffee/pager jokes (the field is
saturated with them) toward a specific customer fear named and settled.

Variants drafted fresh in this session:
  A. "3:04 a.m. - Checkout is down, carts and receipts are safe, next
     update 3:19; the only thing charging right now is our coffee."
     (125 chars) Rejected: the coffee twist is the most-used joke in
     this field; "charging" pun is cute but the reassurance is vague.
  B. "3:06 a.m. - Search is down, your saved lists still open fine,
     next update 3:21; we've paged the database, not your alarm clock."
     (127 chars) Rejected: solid structure, but pager/alarm angles are
     also heavily used and "saved lists" stakes feel low.
  C. "3:11 a.m. - Photo uploads paused, albums untouched, next update
     3:26; your 2,000 sunsets are safer than our on-call's sleep."
     (124 chars) Rejected, close second: warm and specific, but the
     sunset image narrows it to one kind of service.
  D. WINNER below (130 chars). Payments is the outage customers fear
     most, and "no card charged twice" names and settles that exact
     3 a.m. anxiety in five words. Exact incident time, what is held
     safe, and a concrete next-update time give the calm; the receipts
     sleeping better than the team is the smile, saved for last.
"""

import json
import os

LINE = (
    "3:09 a.m. — Payments paused, no card charged twice, orders held safe; "
    "next update 3:24 — receipts are sleeping better than we are."
)


def main() -> None:
    assert len(LINE) <= 140, f"line is {len(LINE)} chars, limit is 140"
    print(LINE, flush=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            with open(os.path.join(out_dir, "result.json"), "w", encoding="utf-8") as fh:
                json.dump({"line": LINE, "characters": len(LINE)}, fh)
        except OSError:
            pass  # stdout already carries the line; never fail the run


if __name__ == "__main__":
    main()
