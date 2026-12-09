import os

ENTRY_TEXT = (
    "Hour 1 today: ask your agent to list 100 local businesses and small creators "
    "who posted a video in the last 14 days but have weak captions or slow hooks. "
    "Cost: $0, your laptop, free tiers.\n"
    "\n"
    "Offer one thing: 5 short clips, captioned and hooked, for $200, delivered "
    "in 48 hours. Agent cuts a free 30-second sample from their own footage "
    "for each reply.\n"
    "\n"
    "Days 1-5: you send 30 DMs a day (150 total). Agent drafts each DM around "
    "a hook for their last video, tracks replies, cuts samples same day. "
    "Allow for failure: expect about 20 replies, "
    "10 sample requests, 5 paid packs. That is 5 x $200 = $1,000.\n"
    "\n"
    "Days 2-7: agent edits, captions, adds hooks, schedules delivery. You review "
    "and send. Take 50% upfront by direct bank transfer (no platform fee), rest "
    "on delivery, so cash lands inside the week. If a prospect says no, agent "
    "logs why and you replace them next morning. No audience needed; the sample sells."
)

MAX_CHARS = 900


def validate(text):
    count = len(text)
    if count < 1:
        raise ValueError("entry is empty")
    if count > MAX_CHARS:
        raise ValueError(f"entry is {count} chars, over {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return count


def main():
    validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
