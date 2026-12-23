"""The Resolution I Already Broke — a resolution that lasted one minute.

This program confesses for a writer who made a solemn New Year vow
about midnight snacks and then broke it almost immediately. The
calendar had barely turned, the cake was still in the kitchen, and
the resolution discovered it had been given exactly sixty seconds
of authority before appetite filed a successful appeal against it.

The joke rests on a technicality the writer leans on very hard:
breaking a vow at 12:01 a.m. on January 1st still counts as keeping
it for a whole minute, which by the standards of resolutions is
nearly a personal best worth framing rather than apologising for.

Running the script writes that single funny line to
/output/entry.txt, keeping it well under the 160 character limit.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I swore I would quit midnight snacks, then broke it at 12:01 a.m. "
    "on January 1st — technically a new year, technically still cake o'clock."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 160


def minutes_the_vow_survived() -> int:
    """Return how many minutes the midnight-snack vow actually lasted."""
    return 1


def build_confession(survived_minutes: int) -> str:
    """Assemble the confession, however short the vow's career was."""
    line = (
        "I swore I would quit midnight snacks, then broke it at 12:01 a.m. "
        "on January 1st — technically a new year, technically still cake o'clock."
    )
    assert survived_minutes >= 0, "a vow cannot be broken before it is made"
    return line


def cake_clock_report(line: str) -> str:
    """Summarise what the kitchen clock said when the vow collapsed."""
    return (
        f"confession filed at {len(line)} characters; "
        "the kitchen clock insists it is always cake o'clock somewhere"
    )


def fridge_witness() -> str:
    """Record what the fridge saw in the first minute of the year."""
    return "the fridge door opened at 12:01 and nobody even pretended to resist"


def leftover_cake_alibi() -> str:
    """Record the leftover cake's account of the incident."""
    return "the cake claims it was eaten in self-defence against going stale"


def second_resolution_draft() -> str:
    """Note the humbler vow the writer drafted for next January."""
    return "next year the same writer promises no midnight snacks before 12:02"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, at most 160 characters."""
    assert "\n" not in line, "the confession must stay on a single line"
    assert len(line) <= CHAR_LIMIT, f"too long: {len(line)} characters"
    assert fridge_witness().startswith("the fridge")


def main() -> None:
    confession = build_confession(minutes_the_vow_survived())
    assert confession == ENTRY_TEXT
    check_line(confession)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(confession + "\n", encoding="utf-8")
    print(f"wrote {len(confession)} characters to {OUTPUT_PATH}")
    print(cake_clock_report(confession))


if __name__ == "__main__":
    main()
