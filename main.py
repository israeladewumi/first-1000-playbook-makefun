"""The First $1,000 Playbook - v2 entry program.

Writes the playbook text to /output/entry.txt for the make.fun judge.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Hour 1 today: your agent lists 40 plumbers, HVAC and electrician firms "
    "nearby whose reviews say \"never called back\" or \"still waiting on a quote\". "
    "Cost: $0. Your phone, free tiers.\n"
    "\n"
    "Offer one thing: an agent that texts back every missed call within a "
    "minute, books the job, then chases open quotes and unpaid invoices until "
    "they answer. $260 setup, paid upfront by card link before work starts.\n"
    "\n"
    "Days 1-2: walk in or call all 40. Demo live: ring the demo number, watch "
    "the text land. Allow for failure: 40 approached, about 12 demos, 4 paid. "
    "4 x $260 = $1,040; after card fees about $1,009 lands this week.\n"
    "\n"
    "Same evening your agent builds each setup on free tiers, loads their "
    "prices and hours, tests it with you; live next morning. Days 3-7 it "
    "answers, books, chases and logs every job; you review the log nightly "
    "and replace each no next morning. One recovered job pays the fee, so "
    "the demo sells."
)

MAX_CHARS = 900


def validate(text):
    """Check the text against the 1-900 character gate; return its length."""
    count = len(text)
    if count < 1:
        raise ValueError("entry is empty")
    if count > MAX_CHARS:
        raise ValueError(f"entry is {count} chars, over {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return count


def main():
    count = validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
