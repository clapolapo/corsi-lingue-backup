# Brief: writing lessons for a {LANGNAME} course for Italians (40 lessons × 50 words, goal: conversational level)

Learner: Italian adult beginner, owns a gym, studies alone with a printed book + audio. All explanations and translations are in ITALIAN. The {LANGNAME} text will be read aloud by a speech synthesizer, so it must be clean, natural and correct.

## Inputs (all in /tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad/work/)
- `{L}_master.tsv` — columns lesson, lemma, rank, pos, it. The 50 words of each lesson, IN THIS ORDER. Do not add, drop or reorder words.
- `{L}_lessons.tsv` — lesson titles. Use the title exactly.
- `{L}_grammar.txt` — line N = the grammar point of lesson N.
- `sample_ru.json` — shape of one lesson file (Russian example; same keys for every language).
- `validate.py` — the checker. Run: `python3 /tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad/work/validate.py {L} FIRST LAST`

## Output
One file per lesson: `/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad/content/{L}/LNN.json` (NN = 01…40, UTF-8, real characters not \u escapes). Tip: write each lesson as a Python dict in a small script and `json.dump(..., ensure_ascii=False, indent=1)` — avoids JSON syntax errors.

Keys:
- `n` (int), `title` (exact title from the tsv), `intro` (2–3 Italian sentences: what you learn and why it is useful).
- `words`: 50 objects in master order:
  - `w`: the word as the learner should learn it (see language rules below).
  - `it`: Italian meaning(s), short, max ~5 words, alternatives separated by ", ". NO abbreviations (never "qc.", "qn.", "ecc."), no parentheses unless essential. It is read aloud.
  - `pos`: copy from master.
  - `note`: short Italian note only when useful (gender, irregular forms, false friend, register, regional variant). "" otherwise.
  - `ex`: one natural, everyday {LANGNAME} sentence of 4–9 words using the word (any form). Prefer words from this or earlier lessons. Mix situations: daily life, work, travel, gym/sport sometimes (not always).
  - `ex_it`: its Italian translation.
- `grammar`: `title`, `text` (2–4 short Italian paragraphs, simple language, compare with Italian when it helps), `table` (optional: {"head": [...], "rows": [[...]]}, every row same length as head; or null), `examples` (3–5 objects {"t": {LANGNAME} sentence, "it": Italian}).
- `dialogue`: `title` (Italian), `lines`: 8–12 objects {"s": "A" or "B", "name": a {LANGNAME} first name (same name for the same speaker), "t": line, "it": Italian}. A realistic scene on the lesson theme that uses several of the lesson's words. Speaker A is female, B is male (two different voices in the audio).
- `phrases`: exactly 6 {"t", "it"} ready-to-use phrases for the lesson's theme.
- `exercises`: exactly 8 {"q", "a"} in Italian instructions: mix translation Italian→{LANGNAME}, fill the gap (use "___"), choose the right form, on the lesson's words and grammar. `a` is the full answer.
- `tip`: 1–3 Italian sentences, a cultural note or a practical study tip.

## Quality rules
- Correct, natural, modern {LANGNAME}. Short sentences: this is for beginners speaking, not literature.
- Translations faithful and natural Italian.
- No violence-heavy, vulgar or political content.
{LANGRULES}

## Done when
`validate.py {L} FIRST LAST` prints `TOTAL ERRORS: 0` for your range. Then reply with: lessons written, the validator's last line, any master-list problems you noticed (wrong lemma, wrong Italian meaning — fix the meaning in your file, just report it), max 10 lines. Never paste lesson content in the reply.
