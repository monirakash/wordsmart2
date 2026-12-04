# Word Smart II: Everyday Vocabulary

A daily vocabulary website for IBA MBA admission prep. It has 829 words from *Word Smart II* in 42 groups of 20, in A–Z order.

## Features
- **21-day plan**: 2 groups a day, starting 4 Dec 2026. By default today and the previous 3 days are open; a switch opens every day.
- **Word cards**: pronunciation, English meaning, Bangla meaning, synonyms, antonym and an example sentence.
- **A story for every group** that uses all of its words, with a moral.
- **A 20-question exam per group**: synonym, antonym, analogy, sentence completion, meaning, word from meaning and Bangla meaning questions.
- **Anki-style flashcard practice**: pick any groups (or all 42) and rate each card Again / Hard / Good / Easy. Spaced repetition is saved in the browser.

## Files
| File | What it is |
| --- | --- |
| `index.html` | The whole website (HTML, CSS and JS in one file) |
| `words.json` | Word data the site loads: `[group, word, pronunciation, english, bangla, example, synonyms, antonym]` |
| `stories.json` | One story per group; `[[word]]` marks the bold words |
| `data/` | Master spreadsheet, full word data and story source |
| `tools/` | Scripts used to extract the PDF and check the stories |

## Settings
At the top of the script in `index.html`:
- `START`: course start date (the month is 0-based, so `[2026,11,4]` means 4 Dec 2026)
- `OPEN_PREV`: how many past days stay open

## Run locally
The site loads JSON files, so serve the folder rather than opening the file directly:
```
python3 -m http.server 8000
```
Then open http://localhost:8000.
