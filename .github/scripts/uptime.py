"""Rewrite the `Uptime` line of README.md's fetch block with the owner's age.

Reads the birthdate (YYYY-MM-DD) from the BIRTHDATE environment variable,
which the workflow fills from a repository secret, so the date never appears
in the repo. Never prints the date. Exits non-zero, leaving README.md
untouched, if anything looks wrong.
"""

import datetime as dt
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

README = Path(__file__).resolve().parents[2] / "README.md"
TIMEZONE = ZoneInfo("America/Denver")
UPTIME_LINE = re.compile(r"^(.*\bUptime\s+).*$", re.MULTILINE)


def fail(message: str) -> None:
    print(f"uptime: {message}", file=sys.stderr)
    sys.exit(1)


def birthday_in(year: int, birth: dt.date) -> dt.date:
    """The birthday in `year`; Feb 29 falls back to Feb 28 in common years."""
    try:
        return birth.replace(year=year)
    except ValueError:
        return dt.date(year, 2, 28)


def age(birth: dt.date, today: dt.date) -> tuple[int, int]:
    """Completed years, and days since the most recent birthday."""
    years = today.year - birth.year
    last = birthday_in(today.year, birth)
    if last > today:
        years -= 1
        last = birthday_in(today.year - 1, birth)
    return years, (today - last).days


def main() -> None:
    raw = os.environ.get("BIRTHDATE", "").strip()
    if not raw:
        fail("BIRTHDATE is not set (add it as a repository secret)")
    try:
        birth = dt.date.fromisoformat(raw)
    except ValueError:
        fail("BIRTHDATE must be YYYY-MM-DD")

    today = dt.datetime.now(TIMEZONE).date()
    if birth > today:
        fail("BIRTHDATE is in the future")

    years, days = age(birth, today)
    value = f"{years} {'year' if years == 1 else 'years'}, {days} {'day' if days == 1 else 'days'}"

    text = README.read_text(encoding="utf-8")
    matches = UPTIME_LINE.findall(text)
    if len(matches) != 1:
        fail(f"expected exactly one Uptime line in README.md, found {len(matches)}")

    updated = UPTIME_LINE.sub(lambda m: m.group(1) + value, text)
    if updated != text:
        README.write_text(updated, encoding="utf-8")
        print("uptime: README.md updated")
    else:
        print("uptime: already current")


if __name__ == "__main__":
    main()
