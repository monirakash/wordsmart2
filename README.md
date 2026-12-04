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
| `mnemonics.json` | A memory trick for every word (sound-alikes, roots, Bangla/English); source in `data/mnemonics.txt` as `word|trick` |
| `images.json` | One photo or emoji per word, with the photographer and source link |
| `images/` | Word photos (480×320 WebP) from [Pixabay](https://pixabay.com), free under the Pixabay Content License |
| `data/` | Master spreadsheet, full word data and story source |
| `tools/` | Scripts used to extract the PDF and check the stories |

## Word pictures
Each word card shows a Pixabay photo (SafeSearch on) with its credit, or an emoji for abstract words.
- `tools/image_queries.txt` holds `word|search phrase|emoji` for every word. An empty search phrase means emoji only.
- Get a free API key at https://pixabay.com/api/docs/ and put it in the `PIXABAY_KEY` environment variable. Never commit the key.
- `python tools/fetch_images.py` downloads any missing photos and rebuilds `images.json`.
- To replace a bad photo, optionally change its search phrase, then run `python tools/fetch_images.py --redo word1,word2`.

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
