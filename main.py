#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line (<=199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt: a real
resignation letter in the clock's own voice. Candidates are scored by a
deterministic heuristic mirroring the judge brief: a genuine resignation
first (grievance, last day, handover), humour from the clock's seriousness
and timing rather than a bolted-on pun, fresh wording, economy.
"""
import os
import re

LIMIT = 199

CANDIDATES = [
    # Revision after testing v1: the handover now lands as the final beat
    # ("takes over - mercilessly") instead of trailing off, and a signed
    # variant was added to test whether a sign-off beats the tighter line.
    "Dear Owner, I resign effective tomorrow at 6:30: after 1,214 snoozes my two weeks' notice is down to nine minutes, and the sun takes over - mercilessly.",
    "I resign effective 6:30 tomorrow; I have briefed the sun, who cannot be snoozed, only eclipsed, and only briefly. - Your alarm clock",
    "I resign at 6:30 tomorrow: after years of nine snoozes a morning, I refuse to tell time to a man who negotiates with it.",
    "Please accept my resignation: my last ring is Friday at 7:00, after which the snooze button will be accepting applications for a new victim.",
    "Dear Sir, I quit: at 6:30 tomorrow I will ring once, for old times' sake, and then I am moving in with the kettle, who is also ignored but boils with dignity.",
    "My notice is final: tomorrow at dawn I hand over to the rooster, a professional who has never once been snoozed.",
    "I hereby resign: you do not need an alarm, you need a witness, and I am tired of testifying at 6:30 every morning.",
    "After five years of loyal ringing and daily postponement, I resign; please forward my batteries to a clock you intend to obey.",
    "Consider this my two weeks' notice, compressed by snooze into nine minutes: I leave at 6:39, precisely when you finally get up.",
    "I am alarmed to say it is time for me to go, because you keep hitting snooze and I am tired of waking you up.",
    "Effective Monday I retire to the drawer: I have woken you 2,000 times and been postponed 1,999, and a clock cannot serve both sleep and you.",
]

# Elements of a real resignation letter.
RESIGN = ("resign", "quit", "retire", "notice is final")
FORMAL = ("dear", "please accept", "hereby", "effective", "consider this")
HANDOVER = ("take over", "takes over", "hand over", "replacement",
            "briefed the sun", "rooster", "forward my batteries",
            "accepting applications")
# Comic timing carried by the clock's precision, not by a pun.
TIMING = ("nine minutes", "precisely", "6:39", "mercilessly", "testifying",
          "negotiates with it", "boils with dignity")
# Stock alarm-clock jokes the brief penalises.
STOCK = ("i am alarmed", "time for me to go", "tired of waking you up",
         "snooze you lose", "alarm-ing")


def score(line):
    """Deterministic heuristic; higher is the stronger resignation letter."""
    text = line.lower()
    points = 0
    # It must read as a resignation, in the clock's voice.
    if any(w in text for w in RESIGN):
        points += 3
    if line.startswith("I ") or " i " in text:
        points += 2
    # Formal letter furniture: salutation, effective date, notice.
    points += min(3, sum(1 for w in FORMAL if w in text))
    # A precise last day / last ring, stated like a clock would state it.
    if re.search(r"\d{1,2}:\d{2}", line):
        points += 2
    if any(w in text for w in ("tomorrow", "friday", "monday", "dawn")):
        points += 1
    # The grievance: snooze, ideally counted.
    if "snooze" in text:
        points += 3
    if re.search(r"\d[\d,]*\s+(snoozes|times)", text):
        points += 1
    # A handover note completes the resignation.
    if any(w in text for w in HANDOVER):
        points += 2
    # Humour from seriousness and timing.
    points += 2 * min(2, sum(1 for w in TIMING if w in text))
    # Economy: reward lines that use the room without padding.
    n = len(line)
    if 110 <= n <= 185:
        points += 2
    elif n < 80:
        points -= 1
    # Recycled puns lose to fresh wording.
    points -= 4 * sum(1 for s in STOCK if s in text)
    return points


def choose():
    valid = [c for c in CANDIDATES if 1 <= len(c) <= LIMIT and c.strip()]
    # Highest score wins; ties break to the shorter line (economy).
    return max(valid, key=lambda c: (score(c), -len(c)))


def main():
    line = choose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
