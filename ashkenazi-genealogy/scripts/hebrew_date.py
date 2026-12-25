#!/usr/bin/env python3
"""Convert a Hebrew date to BOTH civil dates it covers, or a civil date back.

The Jewish day begins at sunset, so one Hebrew date spans two civil dates: the
evening before, and the day itself. Ordinary converters print only the second.
Dates are given in the Gregorian calendar and in the Julian one, which registers
of the Russian Empire used.

Usage:
    python3 scripts/hebrew_date.py 3 Kislev 5675
    python3 scripts/hebrew_date.py 3 Kislev 675        # thousands omitted, as on stones
    python3 scripts/hebrew_date.py --civil 1914-11-22
    python3 scripts/hebrew_date.py --civil 1889-03-02 --julian

Standard library only. Nothing is sent anywhere.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys

# Days before 1 January of year 1 at which the Hebrew calendar starts.
HEBREW_EPOCH = -1373427

MONTHS = {
    1: "Nisan", 2: "Iyar", 3: "Sivan", 4: "Tammuz", 5: "Av", 6: "Elul",
    7: "Tishri", 8: "Cheshvan", 9: "Kislev", 10: "Tevet", 11: "Shevat",
    12: "Adar", 13: "Adar II",
}
ALIASES = {
    "nissan": 1, "nisan": 1, "iyar": 2, "iyyar": 2, "sivan": 3, "siwan": 3,
    "tammuz": 4, "tamuz": 4, "tamus": 4, "av": 5, "ab": 5, "menachem-av": 5,
    "elul": 6, "tishri": 7, "tishrei": 7, "tishre": 7, "cheshvan": 8,
    "heshvan": 8, "marcheshvan": 8, "marheshvan": 8, "kislev": 9, "kislew": 9,
    "tevet": 10, "teves": 10, "tebet": 10, "shevat": 11, "shvat": 11,
    "sh'vat": 11, "schwat": 11, "adar": 12, "adar-1": 12, "adar-i": 12,
    "adar-2": 13, "adar-ii": 13, "ve-adar": 13,
}


def is_leap(year: int) -> bool:
    return (7 * year + 1) % 19 < 7


def last_month(year: int) -> int:
    return 13 if is_leap(year) else 12


def new_year(year: int) -> int:
    """Ordinal of 1 Tishri, after the four postponement rules."""

    def elapsed(y: int) -> int:
        months = (235 * y - 234) // 19
        parts = 12084 + 13753 * months
        day = 29 * months + parts // 25920
        return day + 1 if (3 * (day + 1)) % 7 < 3 else day

    before, this, after = elapsed(year - 1), elapsed(year), elapsed(year + 1)
    delay = 2 if after - this == 356 else 1 if this - before == 382 else 0
    return HEBREW_EPOCH + this + delay


def month_length(year: int, month: int) -> int:
    length = new_year(year + 1) - new_year(year)
    if month in (2, 4, 6, 10, 13):
        return 29
    if month == 12 and not is_leap(year):
        return 29
    if month == 8 and length % 10 != 5:
        return 29
    if month == 9 and length % 10 == 3:
        return 29
    return 30


def month_order(year: int) -> list[int]:
    return list(range(7, last_month(year) + 1)) + list(range(1, 7))


def to_ordinal(year: int, month: int, day: int) -> int:
    total = new_year(year) + day - 1
    for m in month_order(year):
        if m == month:
            return total
        total += month_length(year, m)
    raise ValueError(f"{MONTHS[month]} does not exist in {year}")


def from_ordinal(ordinal: int) -> tuple[int, int, int]:
    year = dt.date.fromordinal(ordinal).year + 3760
    while new_year(year + 1) <= ordinal:
        year += 1
    rest = ordinal - new_year(year)
    for m in month_order(year):
        if rest < month_length(year, m):
            return year, m, rest + 1
        rest -= month_length(year, m)
    raise AssertionError("unreachable")


def julian(ordinal: int) -> str:
    """The Julian calendar date of an ordinal, as YYYY-MM-DD."""
    c = ordinal + 1721425 + 32082
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    return f"{d - 4800 + m // 10:04d}-{m + 3 - 12 * (m // 10):02d}-{day:02d}"


def julian_to_ordinal(text: str) -> int:
    y, m, d = (int(part) for part in text.split("-"))
    if not (1 <= m <= 12 and 1 <= d <= 31):
        raise ValueError(f"not a date: {text}")
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    ordinal = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083 - 1721425
    if julian(ordinal) != f"{y:04d}-{m:02d}-{d:02d}":
        raise ValueError(f"not a date in the Julian calendar: {text}")
    return ordinal


def month_name(year: int, month: int) -> str:
    return "Adar I" if month == 12 and is_leap(year) else MONTHS[month]


def show(label: str, ordinal: int) -> None:
    date = dt.date.fromordinal(ordinal)
    print(f"  {label:<22} {date:%A} {date.isoformat()}   (Julian {julian(ordinal)})")


def print_hebrew(day: int, month: int, year: int) -> None:
    if not 1 <= day <= month_length(year, month):
        raise ValueError(
            f"{month_name(year, month)} {year} has {month_length(year, month)} days"
        )
    ordinal = to_ordinal(year, month, day)
    print(f"{day} {month_name(year, month)} {year}")
    show("after sunset on", ordinal - 1)
    show("or in daytime on", ordinal)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("date", nargs="*", help="day, month, year: 3 Kislev 5675")
    parser.add_argument("--civil", metavar="YYYY-MM-DD", help="convert a civil date")
    parser.add_argument(
        "--julian", action="store_true", help="the --civil date is in the Julian calendar"
    )
    args = parser.parse_args()

    try:
        if args.civil:
            ordinal = (
                julian_to_ordinal(args.civil)
                if args.julian
                else dt.date.fromisoformat(args.civil).toordinal()
            )
            calendar = "Julian" if args.julian else "Gregorian"
            print(f"{dt.date.fromordinal(ordinal):%A} {args.civil} ({calendar})")
            for label, value in (("before sunset", ordinal), ("after sunset", ordinal + 1)):
                y, m, d = from_ordinal(value)
                print(f"  {label:<22} {d} {month_name(y, m)} {y}")
            return 0

        if len(args.date) < 3:
            parser.error("give a day, a month and a year, for example: 3 Kislev 5675")
        day, year = int(args.date[0]), int(args.date[-1])
        name = "-".join(args.date[1:-1]).lower()
        if name not in ALIASES:
            raise ValueError(f"unknown month: {' '.join(args.date[1:-1])}")
        month = ALIASES[name]
        if year < 1000:
            year += 5000
        if not 4000 <= year <= 6500:
            raise ValueError(f"year out of range: {year}")
        if month == 13 and not is_leap(year):
            raise ValueError(f"{year} is not a leap year: it has a single Adar")
        print_hebrew(day, month, year)
        if name == "adar" and is_leap(year):
            print(f"{year} is a leap year with two Adars. If the source says only \"Adar\":")
            print_hebrew(day, 13, year)
        return 0
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
