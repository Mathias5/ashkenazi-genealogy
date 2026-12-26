<p align="center">
  <img src="docs/images/banner.png" width="880" alt="One ancestor, five names. The same man is Moszek at birth in Poland in 1866, Мошекъ on his marriage act in Russian in 1889, Moses on the Hamburg ship's list in 1891, Morris in the New York census in 1910, and משה on his gravestone in 1934. Invented example.">
</p>

<p align="center">
  <b><a href="#install-it-without-a-terminal">Install</a></b> ·
  <b><a href="#your-first-message">Your first message</a></b> ·
  <b><a href="#try-it-on-an-invented-family">Try the demo</a></b> ·
  <b><a href="README.fr.md">En français</a></b>
</p>

# ashkenazi-genealogy

Somewhere there is a page with your great-grandmother's name on it, spelled in a way
nobody in the family would recognise. This skill teaches Claude how to look for that
page, how to read what it does and does not prove, and how to keep what you find so
that your grandchildren can check it.

It is free, it collects nothing, and it is made for one thing: **Jewish families of
Eastern and Central Europe**, whose names changed at every border.

## Install it without a terminal

You are on GitHub, a site where people share files. You do not need an account here.
You need a [Claude](https://claude.ai) account, in the browser or the desktop app.
Using ChatGPT? The steps are [just below](#install-it-in-chatgpt).

1. **[Download the skill](https://github.com/Mathias5/ashkenazi-genealogy/raw/main/ashkenazi-genealogy.zip)**
   (one small zip file). Do not unzip it. Some browsers unzip by themselves: if you
   get a folder, compress it again.
2. In Claude, open **Plugins** in the sidebar, or go to
   [claude.ai/plugins](https://claude.ai/plugins). Choose **Add**, then **Upload
   plugin**, and pick the file. If your sidebar says **Customize** instead, go to
   Customize, then Skills, then **+**, then **Upload a skill**.
3. Start a new chat and paste the message below.

Skills need *code execution* to be on, in Settings, under Capabilities. If a menu has
moved, [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills)
has the current steps.

<details>
<summary><b>Get updates automatically, or use Claude Code or another agent</b></summary>

**In the Claude app, with updates.** On the Plugins page of Cowork, choose **Add
marketplace**, enter `Mathias5/ashkenazi-genealogy`, and install the plugin it lists.

**Claude Code**

```
/plugin install ashkenazi-genealogy --marketplace Mathias5/ashkenazi-genealogy
```

**Any agent that reads `SKILL.md`** ([Agent Skills specification](https://agentskills.io/specification))

```sh
git clone https://github.com/Mathias5/ashkenazi-genealogy
cp -r ashkenazi-genealogy/ashkenazi-genealogy ~/.claude/skills/
```

</details>

### Install it in ChatGPT

Download the same zip file and leave it zipped. Open
[chatgpt.com/skills](https://chatgpt.com/skills), choose **Add**, then **Upload from
your computer**, and pick the file. Then start a new chat, begin with "Use the
ashkenazi-genealogy skill", and paste the message below.

Your ChatGPT plan has to let you upload skills. If you do not see that button, your plan
may not offer it yet.

## Your first message

You do not need dates, documents or the right spelling. Copy this and change the
details:

> I would like to find my Jewish ancestors and I have never done this. My
> grandmother was called Regina, maybe Rywka before. She was born around 1912,
> somewhere near Lublin I think, and her maiden name sounded like "Zilberman". She came
> to France before the war. I have two old photos and nothing else. Where do we start?

Claude should ask you a few short questions, tell you which records may still exist
for that place and those years, and propose one first search. Then, whenever you like:

| You say | What happens |
| --- | --- |
| "How else could this name be spelled?" | The Hebrew, Yiddish, Polish, Russian and adopted forms, and which index uses which |
| "Can you read this gravestone?" *(with a photo)* | The Hebrew name, the father's name, and **both** civil dates the Hebrew date can mean |
| "Were there records in this town before 1835?" | What was kept, what survived, and which archive to ask |
| "A cousin sent me this family tree" | Each claim becomes a clue to check, not a fact |
| "Write to the archive for me" | A short letter with the exact reference, for you to read and send |
| "I am stuck" | Five different angles before anyone says dead end |

## Try it on an invented family

The skill comes with a small made-up family, two made-up register pages and six
mistakes. Nothing of yours is needed. Paste this:

> Open the demo family that comes with the ashkenazi-genealogy skill. I am a complete
> beginner. Tell me who Rywka's parents were, how sure you are of each thing, and what
> is wrong with this folder.

There is a sister to discover, a birth hiding under another surname, and a gravestone
that seems to contradict the death record. [What a careful answer
contains](docs/demo-answers.md) (spoilers).

If you do use a terminal, the skill has a checker that reads a research folder and
changes nothing. This is its real output on the demo family:

```
$ python3 ashkenazi-genealogy/scripts/audit.py ashkenazi-genealogy/examples/demo-family

## Rule 1 - a cited document is not on disk  (1)
  people/rywka-kalmanowicz.md: documents/Cemetery/Townlet/1914/stone_KALMANOWICZ_Rywka.jpg

## Rule 2 - a record index line that does not state its result  (1)
  documents/record-index.md: line 6: a negative must say what was read

## Rule 2 - an image on disk cited by no file  (1)
  documents/State_Archive/Townlet/marriages/1869/SA_50-123_marriages_1869_view28.jpg: not referenced from a person file or the record index

## Rule 5 - a dated update block appended to a person file  (1)
  people/rywka-kalmanowicz.md: line 33: ## Update of 14 June

## Rule 6 - a dated fact without an evidence mark  (1)
  people/rywka-kalmanowicz.md: line 21: 1871

## Rule 7 - a follow-up now due  (1)
  requests/request-tracker.md: line 5: State Archive, due 2026-07-10

6 finding(s).
```

And a date converter that knows the Jewish day begins at sunset:

```
$ python3 ashkenazi-genealogy/scripts/hebrew_date.py 3 Kislev 5675
3 Kislev 5675
  after sunset on        Friday 1914-11-20   (Julian 1914-11-07)
  or in daytime on       Saturday 1914-11-21   (Julian 1914-11-08)
```

## How it works

<p align="center">
  <img src="docs/images/method.png" width="880" alt="No image, no proof. A clue tells you where to look; find out whether the register survives; open the image itself and the page before it; then the fact goes into the person's file with a link to the image. Nothing found is written down too, and what is still a clue stays marked as a hypothesis.">
</p>

Every fact carries a mark, so anyone can see what it rests on:

`✔` the document itself was seen · `(index)` a database entry · `(tree)` an online
tree · `(family)` what a relative said · `(pub)` a printed source

## Why Jewish families need their own method

| What a general method assumes | What you actually meet |
| --- | --- |
| A person has a name you can search | One man is Moszek, Мошекъ, Moses, Morris and משה |
| A surname identifies a family | Surnames were imposed between the 1780s and the 1840s. Before that, "Mendel Szmulowicz" is Mendel, son of Szmul |
| Children carry their father's surname | Couples married only by a rabbi often had children registered under the mother's |
| A date is a date | A Hebrew date covers two civil ones, and a birth may be registered years late |
| There is a birth record to find | Jewish registers start in 1808 in the Duchy of Warsaw and 1835 in most of the Russian Empire. Earlier, you work from tax lists |
| No later record means something is wrong | Where a community was murdered, silence is expected |
| An official death record is true | Camp offices invented causes of death, and sometimes dates |
| DNA says "third cousin" | Two Ashkenazi strangers often share 30 to 100 cM with no ancestor anyone can name |

## What it does not do

- **It is not a database.** It tells Claude where records are and how to treat them.
  Some sites need your own account, and some registers need a letter or a visit.
- **It does not guarantee a reading.** Old Cyrillic, Hebrew and Hungarian handwriting
  is hard, for Claude as well. Have an important reading checked by someone who knows
  the script.
- **It will not make a thin case look solid.** If all you have is an online tree, it
  says so.
- **It does not cover Sephardi or Mizrahi families**, who have other names, archives
  and dates.
- **No professional genealogist has reviewed it yet.** If you are one, your
  corrections are very welcome. Websites and archive rules also change, so confirm
  before you pay or travel.

## Your family stays yours

This repository collects nothing and contains no real family: every person, town and
reference in its examples is invented. What you type goes to Claude or ChatGPT like any
other chat. The skill asks Claude never to send a letter, pay, or contact anyone without
your agreement, and to keep living people out of anything published.

## What is inside

| File | What it holds |
| --- | --- |
| [`SKILL.md`](ashkenazi-genealogy/SKILL.md) | The seven rules, the evidence marks, the steps for one question |
| [`names.md`](ashkenazi-genealogy/references/names.md) | The four layers of a given name, imposed surnames, spelling traps, Hebrew names taken in Israel |
| [`vital-records.md`](ashkenazi-genealogy/references/vital-records.md) | Sunset, late registration, children under the mother's name, camp paperwork, with sources |
| [`before-civil-registration.md`](ashkenazi-genealogy/references/before-civil-registration.md) | Revision lists, the 1897 census, communal and notarial records |
| [`sources-by-country.md`](ashkenazi-genealogy/references/sources-by-country.md) | Poland, Hungary, Romania, Moldova, the Baltics, Belarus, Germany, Austria, the Czech lands and Theresienstadt, France, Israel, the Americas |
| [`archive-requests.md`](ashkenazi-genealogy/references/archive-requests.md) | How to write to an archive and get an answer |
| [`pitfalls.md`](ashkenazi-genealogy/references/pitfalls.md) | Twelve mistakes and what each one taught |
| [`dna.md`](ashkenazi-genealogy/references/dna.md) | What a DNA match means when everyone is a distant cousin |
| [`assets/`](ashkenazi-genealogy/assets) | Blank files for a person, a log, the pages you read, the letters you send |

## Help make it better

You do not have to write code. The most useful things you can send are a **corrected
or missing source** for a country you know, and a **mistake you made** that others
could avoid, told without names. [Open an
issue](https://github.com/Mathias5/ashkenazi-genealogy/issues) and write it in your
own words, in any language. Please keep real families out.

If you change the skill folder, run `sh ashkenazi-genealogy/tests/run.sh` and
`python3 tools/build_zip.py`.

[MIT licence](LICENSE).
