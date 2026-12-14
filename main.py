"""The Funniest One-Line Late Excuse.

Craft choices: several candidates were drafted (a reflection needing a pep
talk, an alarm negotiated with like a hostage situation, a cat legally
pinning the speaker's shoes, a GPS reintroducing the speaker to their own
neighbourhood) and the houseplant line won. It avoids the traffic and
dog-ate-homework clichés, stays a single sayable sentence, and lands its
twist in the final three words: the plant did not just stage an
intervention about screen time, it came prepared, with notes. The concrete,
domestic detail keeps it good-natured enough to say aloud to a boss, a
friend, or a date, and the tight single clause keeps the timing crisp.
"""

from pathlib import Path

ENTRY = "Sorry I'm late—my houseplant staged an intervention about my screen time and brought notes."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
