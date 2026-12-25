# Word Smart II: Everyday Vocabulary

A daily vocabulary website for IBA MBA admission prep. It has 829 words from *Word Smart II* in 42 groups of 20, in A–Z order.

## Word Smart I section
The **Word Smart I** tab (`#wordsmart1`) has the 841 words of *Word Smart* (book 1). They are in 42 groups of 20–21 words, and like Word Smart II every group runs from A to Z: 2 groups a day for 21 days from 12 Dec 2026. Each word has pronunciation, English and Bangla meaning, a memory trick, synonyms, an antonym, an example and a photo or emoji, and every group has a story and a 20-question exam.

## IBA Hit Parade section
The **IBA Hit Parade** tab (`#hitparade`) has the 800 high-frequency words of *The IBA Vocabulary Hit Parade*. They are in 40 groups of 20 words, and every group runs from A to Z, like Word Smart I and II: 2 groups a day for 20 days from 14 Dec 2026. Each word has the same study material as the other lists, and every group has its own story and a 20-question exam.

## All Words section
The **সব শব্দ একসাথে** tab (`#allwords`) puts the 2,480 unique words of all four lists into one list: 124 groups of 20, every group running A to Z, 2 groups a day for 62 days from 15 Dec 2026. A word that appears in several lists is shown once, with the study material it already has, and every group has its own story and exam.

## GregMat section
The **GregMat ভোকাব** tab (`#gregmat`) has the 960 words of the GregMat vocabulary list in 32 groups. It works the same way: one group a day for 32 days from 12 Dec 2026.

The Anki practice tab offers groups from every list, plus a deck of the words you got wrong.

Every list has a day picker at the top (any day can be opened), a "read" button on each word and group, and a coach box that tracks your reading progress and mistakes and suggests what to study next. Progress is saved in the browser.

## Features
- **21-day plan**: 2 groups a day, starting 4 Dec 2026. By default today and the previous 3 days are open; a switch opens every day.
- **Word cards**: pronunciation, English meaning, Bangla meaning, synonyms, antonym and an example sentence.
- **A story for every group** that uses all of its words, with a moral.
- **A 20-question exam per group**: synonym, antonym, analogy, sentence completion, meaning, word from meaning and Bangla meaning questions.
- **Anki-style flashcard practice**: pick any groups (or all 42) and rate each card Again / Hard / Good / Easy. Spaced repetition is saved in the browser.

## Files
| File | What it is |
| --- | --- |
| `index.html` | The whole website: HTML, CSS, JS, and the words, stories, memory tricks and picture list embedded as JSON |
| `images/` | Word photos (480×320 WebP) from [Pixabay](https://pixabay.com), free under the Pixabay Content License; abstract words show an emoji instead |

## Battle of Errors (`#battle`)
400 error-detection questions from *The Battle of Errors* in 40 Battles of 10: four Battles a day from 26 Dec 2026 to 4 Jan 2027, then three days (5–7 Jan) for reviewing mistakes before the 8 Jan exam.
- Options (A)–(D) are underlined in the sentence; (E) is No Error.
- After you submit, each question shows the right answer, the book's explanation for every option and its PDF page numbers.
- Wrong or skipped questions go into "আমার ভুলগুলো". A question leaves that list after you answer it right twice in a row.
- Progress is saved in the browser (localStorage keys `ws2-boe` and `ws2-err`).
- Rule pictures from the explanations are in `images/boe/`.

## Sentence Correction Game (`#scgame`)
400 sentence-correction questions from *The Sentence Correction Game*, in 40 Games of 10, on the same 13-day plan.
- Part of each sentence is underlined; options (A)–(E) are five ways to write it, and (A) repeats the original.
- [MBA] questions from past exams have no options: you write the correct sentence, compare it with the book's answer, and mark yourself right or wrong.
- Progress is saved under `ws2-scg` and `ws2-scg-err`; pictures are in `images/scg/`.

## Manhattan Sentence Correction (`#manhattan`)
The 149 chapter Problem Set questions from Manhattan Prep's *Sentence Correction* (GMAT Strategy Guide 8), in 14 sets (one per chapter or section). Days 1–8 cover the sets; the rest of the plan is review.
- Each question shows the book's instructions, the sentence with its underlines and circled words, the book's Solution and the PDF page numbers.
- How each type is answered:
  - Chapter 2, questions 1–6: choose (A)–(D); checked automatically.
  - Idiom versions: mark each RIGHT or WRONG; checked automatically.
  - All other questions: write your answer, then mark yourself against the Solution.
- Progress is saved under `ws2-mh` and `ws2-mh-err`. The circled-word pictures are in `images/mh/`.

## Rules notebook ("আমার ভুলের রুলস")
Collects the grammar rule of every question you got wrong in any of the three books, most-missed rule first. For Battle of Errors and the Sentence Correction Game the rule is the "Knowledge tested" line with its Cliffs pages; for Manhattan it is the chapter or section topic.
- 📌 adds any question's rule by hand.
- Each rule has a box for your own note.
- Saved under `ws2-rnote` and `ws2-pin`.

## Settings
At the top of the script in `index.html`, each list in `BOOKS` has:
- `start`: course start date (the month is 0-based, so `[2026,11,4]` means 4 Dec 2026)
- `days` and `per`: number of days and groups per day

`OPEN_PREV` sets how many past days stay open.

## Run locally
Everything is in `index.html`, so you can open it directly in a browser, or serve the folder:
```
python3 -m http.server 8000
```
Then open http://localhost:8000.
