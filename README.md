<p align="center">
  <img src="ashkenazi-genealogy/assets/logo.svg" width="104" alt="A register page with a lineage drawn out of one entry">
</p>

<h1 align="center">ashkenazi-genealogy</h1>

<p align="center"><em>Jewish family history, from the record images, with every page read written down.</em></p>

**An agent skill for Jewish family history in Eastern Europe: how to trace a
family whose name changes at every border, back past the start of Jewish civil
registration, and record it so that it still holds up in five years.**

![Agent Skills spec](https://img.shields.io/badge/Agent%20Skills-v1-informational)
![Licence MIT](https://img.shields.io/badge/licence-MIT-blue)
![Audit script](https://img.shields.io/badge/folder%20audit-included-success)
![No data collected](https://img.shields.io/badge/data%20collected-none-success)

It searches nothing by itself. It is the discipline you wrap around an agent that
can already search, read images, write files and draft letters.

---

## Why this one and not a general genealogy skill

Ashkenazi research breaks the assumptions a general method is built on, and a
capable AI agent breaks on them confidently:

| The assumption | What is actually true |
| --- | --- |
| A person has a name you can search | One man is Josek, Iosif, József, Joseph and Yosef, with a Hebrew name on his gravestone that appears in no civil record |
| A surname identifies a family | Surnames were imposed by decree between the 1780s and 1840s. Before that, "Mendel Szmulowicz" means Mendel son of Szmul, and two Szmulowicz families in one town are probably unrelated |
| There is a birth record to find | Jewish civil registration starts in 1808 in Congress Poland and 1835 in most of the Russian Empire. Earlier, you work from tax censuses or not at all |
| A predicted 3rd cousin is a 3rd cousin | Two Ashkenazi strangers routinely share 30-100 cM with no traceable common ancestor. The relationship tables do not apply |
| Absence of a later record suggests doubt | Where a community was destroyed, absence is expected and proves nothing |
| An index entry is a fact | It is a page reference. Jewish indexes misstate the type of act, mis-split the patronymic, and omit infants who died unnamed |

## The seven rules

> 1. **Save every image you look at.** Reading it on the site does not count.
> 2. **Log every page read, including the negatives**, with what you searched for.
>    A negative is a finding: it says where the family is not.
> 3. **Never conclude from a tree, an index, or what you happen to have on disk.**
>    Open the register and look.
> 4. **Take the neighbouring view.** The act two lines away is often the twin or
>    the sibling, and the page break hides it.
> 5. **Integrate, never append.** A fact goes to its place in the person's file.
>    The dated trace belongs in the research log.
> 6. **Keep proven, hypothesis and testimony visibly apart** - and accept that
>    most pre-1850 Ashkenazi links are hypotheses.
> 7. **Write once, with a reference, and follow up on a date.** East European
>    archives answer in months.

Each was bought with a mistake. The mistakes are written up, with the lesson each
one taught, in [`references/pitfalls.md`](ashkenazi-genealogy/references/pitfalls.md).

## What a question looks like under this discipline

A question is stated as a record you expect to exist - not *"who were her
parents"* but *"the 1869 marriage register of this town should name her father"*.
Then, end to end:

**1. Read your own folder first.** The record index says that register was already
read for another family, views 1-40, nothing noted for this surname. So: read it
again, but only the unread views.

**2. Locate before searching.** The archive's description database says the
register exists, confession and years match, and 61 views are digitised. No name
search was needed to learn that.

**3. Index hit, treated as a page reference.** A volunteer index gives
`marriage 1869, act 14`. A pointer, nothing more.

**4. Open the image. Take the neighbouring view.** Act 14 sits at the top of view
29, so view 28 comes down too. View 28 carries act 13: the bride's sister, married
the same day, naming the same parents. One click, one generation, two witnesses.

**5. Log it, including what failed.** Three lines enter the record index, one of
them a negative:

| Date read | Reference | Place / type / years | Views | Question | Result | Image |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-03-05 | AP ... 50/123/0/-/18 | Townlet / marriages / 1869 | 28-29, acts 13-14 | parents of the bride | ✔ father Yosek, miller, 54; mother Sura | `documents/.../1869/..._act14.jpg` |
| 2026-03-05 | AP ... 50/123/0/-/18 | Townlet / marriages / 1869 | 1-27, 30-61 | other acts for the surname | ✘ nil, register read in full | `documents/.../1869/` |
| 2026-03-05 | - | Townlet / marriage annexes / 1869 | - | parents' death records | not digitised, request sent | see request tracker |

**6. Integrate in the same sitting.** The father enters his daughter's file as
`✔` with the act reference; his own file is created; the mill dates his trade;
the chronology gets its row; the graph box and the summary table are brought into
step.

**7. Chase what the record opened.** The marriage annexes, not digitised, hold the
parents' own death records: one letter goes out with the exact reference and a
follow-up date five months out. The witnesses' surname is new and goes on the list.

Six months later the thing that matters still works: every claim in that paragraph
can be clicked back to an image on disk.

## With and without

| Without the discipline | With it |
| --- | --- |
| "Found her father: Yosek, born about 1815 (from an online tree)" | "Father Yosek, miller, aged 54 in 1869 ✔ (act 14, image on disk), so born about 1815" |
| Four registers read, nothing written down | Four registers read, three negatives logged with reference and years |
| A file ending in eleven "Update of ..." blocks | A chronology in date order, with a contradictions section naming the two conflicting dates |
| Three letters to the same archive, two of them duplicates | One letter per reference, tracked, followed up on its date |
| A 42 cM match treated as a second cousin | The largest segment checked against known pile-up regions, then triangulated, then proved on paper |

## The folder it builds, and the script that checks it

```
family-research/
├── README.md                  # who, what is proven, what is open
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

`scripts/audit.py` reads that folder and reports where the discipline has slipped:

```
$ python3 scripts/audit.py ~/family-research

## Rule 1 - a cited document is not on disk  (1)
  people/avrum-kalmanowicz.md: documents/missing.jpg
## Rule 2 - a record index line that does not state its result  (1)
  documents/record-index.md: line 4: a negative must say what was read
## Rule 5 - a dated update block appended to a person file  (1)
  people/avrum-kalmanowicz.md: line 9: ## Update of 14 June
## Rule 7 - a follow-up now due  (1)
  requests/request-tracker.md: line 3: State Archive, due 2026-07-10
```

It reads only and changes nothing. `tests/run.sh` runs it against a clean,
invented fixture family, which must report no findings.

## What is in the skill

| File | What it holds |
| --- | --- |
| [`SKILL.md`](ashkenazi-genealogy/SKILL.md) | The seven rules, the evidence classes, names, what exists before civil registration, what each Holocaust-era source proves, the folder layout, the workflow for one question, and the guard rails for an agent |
| [`references/names.md`](ashkenazi-genealogy/references/names.md) | The four layers of a given name, the Hebrew-Yiddish pairs as a lookup table, surnames imposed by decree, transliteration traps (an initial H under both Х and Г), Hebraisation in Israel, place names |
| [`references/before-civil-registration.md`](ashkenazi-genealogy/references/before-civil-registration.md) | Revision lists, the 1897 census, box-tax and kahal records, burial societies, notarial acts, yizkor books, landsmanshaftn - and how to combine them into an honest pre-1835 conclusion |
| [`references/sources-by-country.md`](ashkenazi-genealogy/references/sources-by-country.md) | Where records live: Poland, Hungary, Romania, Moldova, Latvia, Lithuania, Belarus, Austria, France, Israel, the Americas - what is indexed, what is imaged, what is only described |
| [`references/archive-requests.md`](ashkenazi-genealogy/references/archive-requests.md) | How to write to an East European archive and get an answer: official forms first, one reference per request, dated follow-ups, typical delays |
| [`references/pitfalls.md`](ashkenazi-genealogy/references/pitfalls.md) | Twelve documented failures and their lessons, from the page break that invented a duplicate to the grave that could not exist |
| [`references/dna.md`](ashkenazi-genealogy/references/dna.md) | Endogamy: largest segment over total, pile-up regions, triangulation, and what not to publish |
| [`assets/`](ashkenazi-genealogy/assets) | Templates: person file, research log, record index, request tracker |

## Evidence classes

The same five marks in every file, so a page can be graded at a glance:

`✔` original document seen as an image · `(index)` database entry, image not seen ·
`(tree)` online tree, unsourced · `(family)` oral tradition, name who told it ·
`(pub)` printed source, including yizkor books

## Guard rails for the agent

The failure mode of an AI in an archive is not laziness, it is fluency. The skill
spells out: never invent a reference, an act number, a date or an archive's
holdings; report a failed lookup as a failure, not as a plausible answer; before
drafting any letter, re-read the file of every person named in it, including the
contextual sentences, which is where the errors are; never present an old finding
as new; page through by hand, because some databases return plausible but wrong
data when queried in a loop rather than refusing; and ask before anything that
leaves the desk - sending, paying, creating an account, posting to a shared tree,
contacting a living person.

## Install

```sh
git clone https://github.com/Mathias5/ashkenazi-genealogy
cp -r ashkenazi-genealogy/ashkenazi-genealogy ~/.claude/skills/
```

Without git: use the green **Code** button above, **Download ZIP**, unzip it, and
copy the inner `ashkenazi-genealogy/` folder into your skills directory.

It loads by itself when you ask about Jewish ancestors in Eastern Europe, vital
records, revision lists, Hebrew gravestones, an archive portal, or a research
folder. The skill follows the
[Agent Skills specification](https://agentskills.io/specification) and works with
any agent that reads `SKILL.md`.

## What this skill does not do

- **It does not search for you.** No database, no API keys, no scraping. It tells
  your agent where records live and how to treat what it finds.
- **It does not read handwriting for you.** Nineteenth-century Cyrillic, Hebrew
  and Hungarian hands still need a reader.
- **It does not cover Sephardi or Mizrahi research**, which has a different name
  system, different archives and a different periodisation.
- **It does not guarantee the source list is current.** Archives redesign their
  portals constantly; `sources-by-country.md` is a starting point to confirm, and
  corrections are the most useful contribution you can make.
- **It makes research slower per finding and faster per question.** Saving and
  logging every page costs real minutes. It buys back weeks of searches not
  repeated and conclusions not rebuilt.
- **It will not make a thin case look solid.** If the evidence is an index entry,
  the skill makes you write `(index)` and leave it there.

## Privacy

A Jewish research folder mixes the dead with the living: addresses, DNA kit
identifiers, survivors' testimony, family disputes. Nothing here is designed to be
published as it stands - publish only where everyone concerned is dead and
documented. This repository collects nothing, calls nothing home, and contains no
real family's data. Every name, town and reference in its examples is invented.

## Contributing

The two most valuable contributions:

1. **Corrections and additions to `sources-by-country.md`** - a portal that moved,
   a fonds that was digitised, a region not yet covered.
2. **New cases for `pitfalls.md`** - a mistake you made, written up generically,
   with its lesson. Those are the pages people read twice.

Keep examples invented or drawn from public cases, and keep real families out.

## Licence

MIT.
