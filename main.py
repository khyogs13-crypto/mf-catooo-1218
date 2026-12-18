"""Cat's Out-of-Office entry.

Writes one short auto-reply line to /output/entry.txt. The gate accepts
UTF-8 text of 1 to 200 characters that is not only white space, so the
line is asserted against that cap before anything is written.
"""

from pathlib import Path

# Revised after a first draft that read like a generic office worker.
# The final line names the cat and the vacationing human, gives an exact
# return time and email count, then escalates from deleting mail to
# doubling a tuna budget to firing the dog, ending on a two-word beat.
LINE = (
    "I'm Miso. Daniel's on vacation until Monday at 9, so I deleted "
    "214 emails, doubled my tuna budget, and fired the dog. Nap first."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) == 24, len(LINE.split())
    assert LINE.strip() == LINE and "\n" not in LINE
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
