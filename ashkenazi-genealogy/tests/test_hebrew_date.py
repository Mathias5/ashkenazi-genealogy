"""Known dates, plus a round trip over four centuries. Run from the skill root."""

import datetime as dt
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import hebrew_date as h  # noqa: E402

KNOWN = [
    # (Hebrew year, month, day), Gregorian daytime date
    ((5580, 1, 26), "1820-04-10"),  # example in JewishGen's calendar InfoFile
    ((5708, 2, 5), "1948-05-14"),  # Israel's declaration of independence
    ((5784, 7, 1), "2023-09-16"),  # Rosh Hashanah
    ((5784, 13, 14), "2024-03-24"),  # Purim in a leap year, in Adar II
]

for hebrew, civil in KNOWN:
    ordinal = dt.date.fromisoformat(civil).toordinal()
    assert h.to_ordinal(*hebrew) == ordinal, (hebrew, civil)
    assert h.from_ordinal(ordinal) == hebrew, (hebrew, civil)

# The Russian calendar change: 31 January 1918 was followed by 14 February.
assert h.julian(dt.date(1918, 2, 13).toordinal()) == "1918-01-31"

start, end = dt.date(1650, 1, 1).toordinal(), dt.date(2050, 1, 1).toordinal()
for ordinal in range(start, end, 5):
    assert h.to_ordinal(*h.from_ordinal(ordinal)) == ordinal
    assert h.julian_to_ordinal(h.julian(ordinal)) == ordinal

print("OK: Hebrew and Julian dates convert both ways.")
