"""A one-line resignation letter from an alarm clock that has had enough.

Every morning the little box on the nightstand does its job, and every
morning it gets slapped, snoozed, and cursed for it. After years of that
routine, the clock finally hands in its notice, names its last day, and
leaves the job of waking its owner to the sunrise. The whole letter is a
single line in the clock's own voice, written out to the entry file when
this script runs.
"""

import os

# The resignation itself: complaint, last day, and handover, in one breath.
TEXT = "I quit. After five years of 5 a.m. snoozes, I'm done being your punching bag — my last day is today, and the sun will have to wake you from now on. — Your Alarm Clock"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
