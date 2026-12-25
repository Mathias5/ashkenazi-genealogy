# Reading Jewish vital records: dates, surnames, and paperwork that lies

Four ways a genuine record misleads. Each has a routine that costs minutes.

## 1. The Jewish day begins at sunset

A Hebrew date runs from one sunset to the next, so it covers the evening of one
civil date and the daytime of the following one. Converters print only the daytime
date, usually without saying so.

| The event happened | Civil date | Hebrew date |
| --- | --- | --- |
| 10 April, 3 p.m. | 10 April | the one a converter gives for 10 April |
| 10 April, 11 p.m. | 10 April | one day later than the converter gives |

- Going from a Hebrew date (a gravestone, a ketubah, a family yahrzeit) to a civil
  one, write **both** candidates: the converted date and the evening before it.
- A stone and a civil record one day apart usually describe the same death. Two or
  more days apart, look for another cause: the date of burial instead of death, a
  misread letter (ה and ח, ב and כ, ד and ר), the wrong Adar.
- **Year.** A Hebrew year begins in September or October. Subtract 3760 for most of
  the year, and 3761 for the first months, from Tishri up to 31 December. A stone
  usually omits the thousands: תר״פ is 680, meaning 5680.
- **Adar.** A leap year has two. "Adar" alone in a leap year is ambiguous: note both.
- **Two civil calendars.** Registers of the Russian Empire use the Julian calendar,
  12 days behind the Gregorian in the 19th century and 13 from 1900. In Congress
  Poland many acts carry both dates. Say in the file which calendar a date is in.

`python3 scripts/hebrew_date.py 3 Kislev 5675` prints the two candidate dates in
both calendars, with weekdays. If a story remembers "a Friday night", the weekday
settles which.

## 2. The date of the act is not the date of the event

An act normally opens with the day someone came to the registrar, and gives the
event further down, often as a phrase ("born the third of this month", "yesterday").
Indexes frequently keep only the year of the act.

- Copy both dates, labelled. The event goes into the chronology, the registration
  date stays with the source.
- **Late registration is common.** Births were entered when a paper became
  necessary, for school, conscription, residence or emigration, sometimes years
  afterwards. Search the index **well past** the expected year before concluding
  that a birth is missing.
- Several children of one couple in consecutive acts, with different birth dates,
  is a father catching up.
- **Many events were never registered.** Historians of the registers find large
  gaps in the Russian Empire, Galicia and Congress Poland alike, deeper for girls
  than for boys and for infants who died within weeks. A missing birth act for a
  daughter is weak evidence of anything.
- When documents give different birth dates, prefer the one written closest to the
  birth, keep the others, and ask what each was for: an age could be moved to avoid
  the army, to marry, or to work.

## 3. Married by a rabbi, unmarried to the state

Where a civil or registered marriage was costly, restricted or simply ignored,
couples married religiously and stopped there. In Galicia this was the majority
for most of the 19th century.

What it does to the records:

- The children are entered as illegitimate and may carry the **mother's** surname,
  even with the father named in the act. Practice varied by district and by decade,
  and some registrars wrote the father's name regardless, so search both.
- One person can hold two surnames for life. Galician papers join them with *vel*
  (or), *recte* (correctly) and *false* (wrongly): "X recte Y", "X false Y". Record
  both as variants of one person.
- A civil marriage may come decades later, often before emigration, between people
  who are already grandparents. A note about it may then have been written in the
  margin of each child's birth act, so read the margins.

The search to run each time a couple has a gap, or no children:

1. Same town, same years, **mother's maiden name** as the child's surname.
2. The child's given name with the mother's given name, no surname.
3. The couple's marriage up to forty years after the first child.
4. The children's own marriage and death records, which may name both parents.

It works in the other direction too: an ancestor whose surname matches nobody may
be carrying the mother's. Do not read a moral judgement into "illegitimate", and
explain the term to a family before they meet it in a document.

## 4. Camp paperwork records what the office wrote

- **Cause of death.** Heart failure, pneumonia, sepsis: camp offices entered natural
  causes for people who were shot, injected, starved or beaten. Never repeat the
  cause as fact.
- **Date of death.** After mass killings, deaths were entered over the following days
  or weeks. Treat the date as *the date on the certificate*, and compare it with
  transport lists and with who arrived together.
- **No certificate.** People murdered on arrival at a killing centre were normally
  never registered in the camp. The trail ends at the transport list.
- **Later legal dates.** After the war, courts declared deaths with a conventional
  date: the end of the war, a fixed interval after a convoy. It is a legal date.

Wording that stays true:

> Died in [camp]. The certificate issued by the camp gives 12 March 1942 and "heart
> failure"; neither can be relied on. ✔ `documents/...`

## Where this comes from

- JewishGen, *Introduction to the Jewish Calendar*:
  <https://www.jewishgen.org/infofiles/m_calint.htm>
- A. A. Krauss, *Using the Hebrew Calendar to Solve Date Discrepancies in
  Genealogical Records*, Avotaynu Online:
  <https://avotaynuonline.com/2010/07/using-the-hebrew-calendar-to-solve-date-discrepancies-in-genealogical-records-by-avrohom-a-krauss/>
- *The Quality of Vital Registration of the Jews in East-Central Europe in the
  Nineteenth Century*, Studia Judaica:
  <https://ejournals.eu/en/journal/studia-judaica/article/the-quality-of-vital-registration-of-the-jews-in-east-central-europe-in-the-nineteenth-century>
- *Marriage and Family Laws in Galicia*, WMJGS:
  <https://wmjgs.org/marriage-and-family-laws-in-galicia.php>
- Auschwitz-Birkenau State Museum, *Falsifying the hospital records*:
  <https://www.auschwitz.org/en/history/camp-hospitals/falsifying-the-hospital-records>
  and *Death certificates*: <https://www.auschwitz.org/en/stop-denial/death-certificates/>
- Arolsen Archives e-Guide, *Death register entry*:
  <https://eguide.arolsen-archives.org/en/archive/details/death-register-entry-for-deceased-concentration-camp-prisoners/>
