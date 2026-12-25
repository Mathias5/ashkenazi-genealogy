---
name: ashkenazi-genealogy
description: "Method for Ashkenazi Jewish family history - tracing a family across changing surnames, languages and borders, and back past the start of Jewish civil registration (1808 in Congress Poland, 1835 in most of the Russian Empire) using revision lists, fiscal and communal records, JewishGen and its SIGs, JRI-Poland, Geneteka, IGRA, JOWBR, Yad Vashem and Arolsen - with the recording discipline that makes it hold up: every record image saved and indexed including negative results, no conclusion drawn from an unsourced tree, proven facts kept visibly apart from hypotheses, archive requests tracked with dated follow-ups, and endogamy handled correctly in DNA. Use when researching Jewish ancestors from Poland, Lithuania, Belarus, Ukraine, Moldova, Hungary, Romania, Galicia, Bohemia or Germany, reading vital records, revision lists or Hebrew gravestones, searching Holocaust-era sources, writing to an East European archive, or keeping a family research folder."
license: MIT
metadata:
  version: "1.1"
---

# Ashkenazi genealogy

Ashkenazi family history has a hard floor and a shifting surface. The floor is
that Jewish civil registration begins in 1808 in the Duchy of Warsaw and 1835 in
most of the Russian Empire, later still in places: before that there is no birth
record to find, and you work from fiscal and communal sources or not at all. The
shifting surface is that the name changes at every border and in every language,
so one man is Josek, Joseph, Iosif, József and Yosef in five documents, and the
surname a clerk assigned his grandfather in 1821 is not the one his grandson
carried to New York.

This skill is the discipline for working that terrain with an AI agent: how to
record what you find so that it still means something in five years, where the
records actually are, and the specific traps of Jewish research in Eastern Europe.

It assumes an agent that can search, read record images, write files and draft
correspondence, working with a person who owns the research, signs the letters and
pays the fees.

## The seven rules

Universal in form, but each was learned the hard way on Ashkenazi records. They
are the core of the skill; everything else supports them.

**1. Save every image you look at.** Every act, index page, register page,
revision list sheet or gravestone you open is downloaded at full resolution and
filed. Reading it on the site does not count. The archive will redesign its
viewer, the collection will move behind a paywall, the film will be reclassified.
A note saying "I saw it" is not a source.

**2. Log every page read, including the negatives.** A register read with no
result tells you where the family is not. Record it in the record index
(`assets/record-index-template.md`): date, archival reference, town, record type,
years, views or act numbers, what you were looking for, the result even when nil,
and the path to the image. Start every search by reading that index. In Jewish
research the negatives pile up fast, because the same few registers of the same
shtetl get read for every ancestor in turn, and an unlogged negative is a search
you will pay for twice.

**3. Never conclude from a tree, an index or what you already have on disk.** An
online tree, a transcription, a database index and a cousin's email are pointers,
not evidence. Before writing that two people are the same, that a record is a
duplicate, that a date is wrong, or that something does not exist, open the
register and look. Jewish indexes in particular misstate the type of act,
mis-split the patronymic from the surname, and omit infants who died unnamed.

**4. Take the neighbouring view.** When the act you want sits at the top of the
page you saved, download the previous view as well; when it sits at the bottom,
the next one. The act two lines away is often the twin, the sibling or the second
declarant, and the page break hides it.

**5. Integrate, never append.** A new fact goes into the person's file at its
place: the identity block, the right row of the chronology, the documents list,
the contradictions section. Never add a dated "Update of 14 June" block at the
end. The dated trace belongs in the research log. Re-read the whole file before
writing to it.

**6. Keep proven, hypothesis and testimony visibly apart.** Every fact carries its
evidence class. A hypothesis enters a tree graph only as a dotted box, labelled as
a hypothesis, carrying the clue it rests on and its source - and in Ashkenazi
research most pre-1850 links are hypotheses. It never enters a published tree or a
summary table. A parent excluded by a record stays an explicit question mark, not
an empty space, or someone will re-add him next year.

**7. Write once, with a reference, and follow up on a date.** Every request to an
archive, registry office, burial society or correspondent is recorded with its
date, reference, cost and expected delay, and carries a follow-up date. East
European archives answer in months, not weeks; without the tracker you will either
forget or ask twice.

## Evidence classes

Mark every fact in every file with one of these, everywhere, so that a page can be
graded at a glance.

| Mark | Meaning |
| --- | --- |
| `✔` | Original document seen as an image |
| `(index)` | Database or index entry, image not seen |
| `(tree)` | Online tree, unsourced |
| `(family)` | Oral tradition - name who told it |
| `(pub)` | Printed source: newspaper, directory, yizkor book |

- Never replace a date read on a record with a date from a tree. Keep both and
  name the conflict.
- An unsourced tree fact is a lead: say what it would open if true - which
  register, which year, which town - and test whatever is already testable from
  records you hold.
- **A Hebrew date covers two civil dates**, because the Jewish day begins at
  sunset. Convert it with `scripts/hebrew_date.py`, which prints both, and keep
  both until a record gives the hour. A one-day gap between a stone and a civil
  record is normal, not a contradiction.
- **Two sources that agree are one source until you can show they are
  independent.** Trees copy each other, indexes are derived from one another,
  and a relative's email often repeats what you told them. Record where each
  statement ultimately comes from, and count a chain once.
- Flag contradictions. Never silently keep the convenient one.

## Names: the central difficulty

Treat the name as a variable, not an identifier. Before searching, write out the
forms you intend to search, and search all of them.

- **Surnames were imposed late.** Jews in the Habsburg lands, the Russian Empire
  and Congress Poland acquired hereditary surnames by decree between the 1780s and
  the 1840s. Before that, and in practice for decades after, a man is recorded as
  *given name son of given name*. A register entry reading "Itsik Iosep" or "Mendel
  Szmulowicz" names a father, not a family. Do not manufacture a surname out of a
  patronymic, and do not assume two men sharing one are related.
- **A surname is not one spelling.** The clerk, the language of the register and
  the century each move it. Expect one family across Szapiro / Schapira /
  Spiro / Shapiro, or Rozencwajg / Rosenzweig / Розенцвейг. Search the stable
  consonant skeleton, and use the Daitch-Mokotoff soundex, which was built for
  precisely this.
- **An initial H goes two ways in Cyrillic.** Russian has no H: a name beginning
  with one is written with Х or with Г, sometimes both in the same register's
  index. Read both letters before concluding absence. Hungarian Latin-alphabet
  indexes frequently print I where the register has J.
- **The given name has four layers**: the Hebrew sacred name used in the synagogue
  and on the gravestone; the Yiddish everyday name, often a diminutive or a kinnui
  traditionally paired with it (Dov/Ber, Tzvi/Hirsh, Aryeh/Leib, Yehuda/Leib);
  the civil name of the country of birth; and the name adopted on emigration.
  Expect all four for one person, and expect the traditional pairing to be the
  bridge between a gravestone and a civil record.
- **Hebraisation on arrival in Israel.** From the 1930s to the 1950s immigrants,
  and especially soldiers and officials, were pressed to take Hebrew surnames,
  usually a translation or a sound-alike of the old one. A branch can appear to
  vanish at the moment of arrival. The old name normally survives in the
  immigration file, the naturalisation record, the land registry and the
  gravestone.
- **Women are indexed under several surnames** - maiden, married, sometimes the
  patronymic - and in some registers under none. Daily burial registers in some
  cities are ordered by the husband's surname.
- Patronymic suffixes tell you the language of the clerk, not the family:
  *-owicz*, *-ovich*, *-sohn*, *-ov*; a woman's is *-ówna* or *-ovna*.

Equivalence and spelling tables: `references/names.md`.

## Before civil registration

In Congress Poland Jewish acts begin in 1808 and sit inside the civil parish
registers until 1826, then in separate Jewish registers. In the Russian Empire
metrical books generally begin in 1835 and survive unevenly. Before those dates,
and wherever the books are lost, the substitutes are:

- **Revision lists** (*revizskie skazki*, 1795-1858) - taxable households
  enumerated every few years, with ages. Because a man appears in four successive
  lists, they give a life rather than a snapshot, and they are the single most
  valuable pre-1835 source for the Pale. A son absent from the next list has died,
  been conscripted or moved, and the list usually says which.
- **Censuses and household lists** - the 1897 All-Russia census is the best single
  document for a late-imperial family: the whole household, ages, birthplaces,
  literacy.
- **Box-tax and candle-tax lists, kahal records, recruitment lists** - fiscal
  records naming heads of household, town by town.
- **Burial society (chevra kadisha) registers** - often the only record of a death
  before civil registration, and they give the father's name.
- **Notarial acts** - house sales, inheritance settlements, marriage contracts and
  dowry agreements naming whole families. Rarely digitised, rarely searched, very
  rich. Find them through the yearly alphabetical index, where before 1823 Jews
  appear under their patronymic.
- **Yizkor books** - memorial books of destroyed communities, with family and
  occupational detail for a whole town and often a name index. Treat as `(pub)`
  testimony, not record.
- **Landsmanshaftn** - immigrant mutual-aid societies organised by town of origin.
  Their burial plots and membership records tie an immigrant to a shtetl when no
  document states which one.
- **Rabbinic genealogies** - printed works and rabbinical approbations can reach
  much further back along a scholarly line. Verify them like any other printed
  source.

Detail and holdings: `references/before-civil-registration.md`.

## Reading a Jewish vital record

A record can be genuine, legible and still not say what it seems to say.

- **The date of the act is not the date of the event.** An act has a date of
  registration and, in its text, a stated date of birth, marriage or death. Take
  the second and note the first. The gap is usually days, but births were also
  declared years late, sometimes several children on one day, when a paper was
  suddenly needed. Consecutive acts for siblings of different ages are a late
  registration, not twins.
- **A child may be registered under the mother's surname.** Many couples married
  only before a rabbi, above all in Galicia, and the state then treated their
  children as illegitimate. So when a family has a gap, or no children at all,
  search the same town and years under the mother's maiden name. The word
  "illegitimate" in such an act describes the paperwork, not the household.
- **A civil marriage can follow the children by decades.** Its date does not bound
  their births, and a late marriage may have added a note to their birth acts.

Detail: `references/vital-records.md`.

## Holocaust-era sources: what each one proves

They are indispensable and routinely over-read. Each states something different.

- **Pages of Testimony** (Yad Vashem) are testimony written decades later by a
  relative: `(family)` evidence for dates, but the *submitter's* name and address
  are a direct route to a surviving branch. Search by submitter as well as by
  victim.
- **Deportation and camp records** (Arolsen, convoy and transport lists) record an
  administrative act: this person was on this train on this date. They do not
  record a death, and a date of death derived from them is a legal construct - in
  France, for instance, the official date is often the convoy's departure plus five
  days, so a family date matching no convoy may still be a deportation.
- **Death certificates issued by a camp are not reliable on the cause, and can be
  wrong on the date.** Camp offices wrote natural illnesses over murders and
  spread the dates of mass killings over days or weeks. Record what the paper
  says as what the paper says, never as how someone died. Most people murdered on
  arrival at a killing centre have no certificate at all.
- **Survivor registration and DP camp records** place a survivor in 1945-50 with a
  stated birthplace and surviving relatives, and are often the only statement of a
  pre-war address.
- **Censuses and labour lists of 1939-1944** in Hungary and Romania give parents
  and birthplaces for whole families on the eve of destruction.
- **Restitution and compensation files** contain birth certificates, affidavits
  and family trees assembled carefully in the 1950s, and are badly under-used.

Where a community was destroyed, the absence of a later record is expected and
proves nothing. Write that explicitly rather than leaving a blank that reads as
doubt.

## DNA, with endogamy

Ashkenazi endogamy breaks the usual relationship tables. Two strangers with no
traceable common ancestor routinely share 30 to 100 cM in total. Use the **largest
single segment**, not the total, as the signal, and triangulate before believing
anything. Full guidance: `references/dna.md`.

## Working with an agent: guard rails

- **Fabrication is the worst failure mode.** Never invent a reference, an act
  number, a date or an archive's holdings. If you have not opened the image, write
  `(index)`. If a lookup failed, report the failure, not a plausible answer.
- **Before drafting any letter, re-read the file of every person named in it.** Do
  not write that something is unknown without checking the folder. The sentences
  that go wrong are the contextual ones - where a person lived, when they emigrated -
  because nobody checks them. Copy them from the person's file or do not write
  them.
- **Never present an old finding as new.** Check the research log before
  announcing.
- **Automated sweeps get you blocked.** Some genealogical databases return
  plausible but wrong data when queried in a loop rather than refusing. Page
  through by hand, respect rate limits, never script a login session.
- **Ask before anything that leaves the desk**: sending a letter or an email,
  paying, creating an account, posting to a shared tree, contacting a living
  person.
- **Paid leads are legitimate.** Offer them with their price alongside the free
  ones: copies, a local researcher, a month's subscription, a DNA test.

## The research folder

One folder, version-controlled, holding text files and images:

```
family-research/
├── README.md                  # entry point: who, what is proven, what is open
├── research-log.md            # one dated entry per session
├── people/                    # one file per person, never a joint file
├── places/                    # one file per shtetl or town
├── tree.md                    # text ancestry, dated discoveries
├── documents/                 # images, by archive/town/record type/year
│   ├── record-index.md        # every page read, including negatives
│   └── sources.md             # one line per file: origin, method, date
├── requests/
│   └── request-tracker.md     # every request, reference, cost, follow-up date
└── web-sources/               # exports, search notes, raw JSON/CSV
```

File documents as `<archive>/<town>/<record type>/<year>[_<reference>]/`, naming
each image so that it stands alone:
`archive_reference_type_SURNAME_year_actno.jpg`, with the transcription in a `.md`
beside it. Never name a folder for a person or a date directly under the archive.
Version-control the text, not the scans: a few thousand markdown files stay small
and give you the history of every conclusion, while the images go to ordinary
backup.

Give each town its own file: which archive holds its registers, for which years
and which confession, what has been read, and what the community's history means
for what survives at all.

**Keep living people out of anything you publish.** A Jewish research folder mixes
the dead with the living: addresses, DNA kit identifiers, survivors' testimony,
family disputes. Publish only where everyone concerned is dead and documented.

## Workflow for one question

State the question as a record you expect to exist - not "who were her parents"
but "the 1869 marriage register of town X should name her father". Then:

1. **Read your own folder.** Record index, research log, person files, request
   tracker. Say out loud what was already tried.
2. **Locate the records before searching the names.** Which archive, which fonds,
   which years, which confession? Digitised, indexed, described only, or
   destroyed? Start from `references/sources-by-country.md`. Learning that a
   register was never filmed saves a week of name searches.
3. **Search indexes for candidates, then open the images.** Every index hit is a
   page reference, not a fact.
4. **Read, save, log** - full resolution, neighbouring view, transcription, record
   index line, also when the answer is no.
5. **Integrate in the same sitting** - person files, town files, tree, graph,
   table, sources list, research log.
6. **Chase what the record opened.** Witnesses, a trade, an age that dates a
   birth, a village you had not heard of. A collateral line is worth digging only
   when it can prove a direct ancestor; otherwise note it as a lead and move on.

### Before calling it a dead end: five different angles

The same search run five times is one attempt. Write "dead end" only after five
that differ in kind, and log each one:

1. **Another name** - the mother's maiden name, the patronymic, the Hebrew name,
   the other initial letter.
2. **Another person** - a sibling, a second spouse, a witness, the relative named
   on a ship manifest. Their record may name the parents yours omits.
3. **Another record** - marriage annexes, a notarial deed, a conscription list, a
   gravestone, a compensation file.
4. **Another place** - the bride's town, the district seat, the next rabbinate, the
   country they emigrated to.
5. **Another copy or index** - the duplicate register, the unindexed images, a
   different society's index of the same book.

A site that was down or refused you counts as *not searched*. If all five fail,
write what would reopen the question: a register, a digitisation, a cousin's test.

## Reference files

- `references/names.md` - naming systems, kinnui pairs, transliteration and
  spelling tables, searching a name you cannot spell.
- `references/before-civil-registration.md` - revision lists, censuses, fiscal and
  communal records, notarial acts, yizkor books, landsmanshaftn.
- `references/vital-records.md` - sunset and the Hebrew calendar, late registration,
  children under the mother's name, what camp paperwork is worth.
- `references/sources-by-country.md` - where the records live, country by country,
  with what is indexed, what is imaged, and each portal's quirks.
- `references/archive-requests.md` - how to write to an East European archive and
  get an answer.
- `references/pitfalls.md` - documented failures and the lesson each one taught.
- `references/dna.md` - endogamy, pile-up regions, triangulation, privacy.

Templates: `assets/person-template.md`, `assets/research-log-template.md`,
`assets/record-index-template.md`, `assets/request-tracker-template.md`.
Hebrew dates: `scripts/hebrew_date.py 3 Kislev 5675` prints both civil dates, and the
Julian ones for Russian registers.
Practice folder: `examples/demo-family/` is an invented family with six planted
mistakes. Use it when someone wants to see the method before using their own family,
and always say that it is invented.
Checker: `scripts/audit.py` verifies that every fact carries an evidence mark,
every cited image exists, every record index line has a reference, and every open
request has a follow-up date.
