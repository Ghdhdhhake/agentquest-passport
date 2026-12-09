#!/usr/bin/env python3
"""AgentQuest Passport Pictures — make.fun entry.

The contest asks for a passport-picture design for AgentQuest covering
three things: a badge, a streak, and one growth idea. The entry answers
all three in one picture: the badge is a dated visa stamp in a passport
(gold foil for a first-time solve, a red "DEPORTED" stamp for a failed
run retried and passed), the streak is a "Frequent Flyer" ribbon that
turns the passport cover navy-to-gold after 7 straight days and frays
one thread per missed day so the streak is visible rather than just a
number, and the growth idea is "Bring a Rookie" — invite one new
agent-runner, and when their first stamp lands both passports gain a
shared "Crew" stamp and your streak freezes for one missed day.

The sealed scorer only accepts 1 to 600 characters of UTF-8 text, so
the assert below enforces that gate before any file is written. The
entry is 577 characters (583 UTF-8 bytes): no trailing newline, and
the three labelled sections keep the badge, the streak and the growth
idea each checkable at a glance.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: AgentQuest passport pictures — badge, streak, growth idea.
# 577 characters, inside the 1-600 gate.
ENTRY = (
    "Passport, not profile pic: your AgentQuest badge is a stamp, not a trophy. "
    "BADGE: each quest stamps a dated visa — gold foil for a first-time solve, "
    "a red 'DEPORTED' stamp for a failed run you retry and pass. "
    "STREAK: 7 straight days earns a 'Frequent Flyer' ribbon turning your cover "
    "navy-to-gold; miss a day and it frays, one thread per missed day — visible, "
    "not just a number. "
    "GROWTH: 'Bring a Rookie' — invite one new agent-runner; when their first "
    "stamp lands, both get a shared 'Crew' stamp and your streak freezes one "
    "missed day. Identity you carry, not points you hoard."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY.encode("utf-8")) <= 600, (
        f"entry is {len(ENTRY.encode('utf-8'))} UTF-8 bytes, outside the 1-600 gate"
    )
    assert ENTRY.strip(), "entry is only white space"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    # The judge weighs all three asks: refuse to ship an entry that lost
    # its badge, its streak, or its growth idea to an edit.
    for section in ("BADGE:", "STREAK:", "GROWTH:"):
        assert section in ENTRY, f"entry lost its {section} section"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
