"""Standup Alibi Sprint — make.fun entry.

Writes one line — the funniest excuse for missing the morning
standup meeting — to /output/entry.txt (or ./output/entry.txt when
run locally without a sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (a real excuse for missing the
# morning standup, an unexpected twist, one breath, a concrete
# detail, fresh wording — no dog-ate-my-homework or alarm-clock
# clichés); the winner was picked over the rest:
# 1. "Sorry I missed standup — my dog ate my laptop charger, then
#    looked so proud of it I had to sit down and process what just
#    happened." (131 chars; dog-ate-my-homework variant, too worn.)
# 2. "I missed standup because my alarm clock and I had a long talk
#    about boundaries, and it agreed to let me sleep in until noon."
#    (124 chars; nice personification, but the payoff is a nap.)
# 3. "Sorry, I was stuck in the elevator with a man who spent twenty
#    minutes explaining why standup meetings are a waste of time."
#    (123 chars; the irony is strong, the situation a little flat.)
# 4. "I missed standup because my coffee machine filed a formal
#    complaint about my sleep schedule and refused to brew until I
#    apologised." (131 chars; funny, but the machine does the
#    talking, not the person.)
# 5. "Sorry I missed standup — I got locked out of my own flat by a
#    cat who learned to turn the key, and I had to negotiate through
#    the letterbox." (140 chars; WINNER — see below.)
# 6. "I missed standup because my calendar sent the invite to my
#    2019 self, and he is still waiting in a meeting room that no
#    longer exists." (134 chars; clever, but the image stays
#    abstract.)
# 7. "Sorry — I spent the whole morning arguing with my GPS, which
#    insists my office moved to a lake in 2021 and refuses to
#    reroute." (126 chars; vivid, but the argument, not the excuse,
#    does the work.)
# Winner: #5. It is a genuine excuse for missing standup, told in a
# voice a real person would use; the twist — the cat is the one who
# locked the human out — turns where the reader cannot see it coming;
# it lands in one breath with the payoff ("negotiate through the
# letterbox") as the last words; and every detail is concrete (the
# key, the letterbox), not a vague apology.
LINE = (
    "Sorry I missed standup \u2014 I got locked out of my own flat "
    "by a cat who learned to turn the key, and I had to negotiate "
    "through the letterbox."
)

MAX_CHARS = 180

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-180 characters, a single line, and not only
    # whitespace — the same checks the sealed gate applies.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
