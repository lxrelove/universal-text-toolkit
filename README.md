# Universal Text Toolkit

## What it does

A small Python library of 25 text utilities in a single module, with built-in support for Italian (`it`), English (`en`) and Romanian (`ro`). It can:

- clean text and split it into words and sentences;
- summarise text and extract keywords;
- estimate readability, reading time, sentiment and the likely language;
- convert text to a formal or informal tone, title case, a URL slug or hashtags;
- generate study questions, flashcards, bullet points, an outline and a simple quiz;
- draft a short email or social post from a topic;
- count word frequency, find capitalised entities and return statistics;
- run all of the above at once with `analyze()`.

Everything is rule-based and works offline: no AI model, no network calls and no API keys.

## Requirements

- Python 3.10 or newer (the code uses modern type-hint syntax);
- no third-party packages: only the Python standard library is used.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/lxrelove/universal-text-toolkit.git
   cd universal-text-toolkit
   ```

2. There is nothing else to install. To use the toolkit from your own script, keep `toolkit.py` in the same folder as your script, or copy it into your project.

## Running it

The toolkit is a library, not a command-line program: there is no `main` block and running `python toolkit.py` produces no output. Use it by importing it:

1. Create a script next to `toolkit.py`, for example `example.py`:

   ```python
   from toolkit import analyze, summary, keywords

   text = "Photosynthesis is how plants make food. It uses sunlight, water and carbon dioxide."

   print(summary(text))
   print(keywords(text))
   print(analyze(text, lang="en"))
   ```

2. Run it:

   ```bash
   python example.py
   ```

3. Or explore interactively: start `python` in the repository folder and type `from toolkit import *`.

## Usage examples

Most functions take the text as the first argument. The language-aware ones accept `lang="it"`, `lang="en"` (the default) or `lang="ro"`.

```python
from toolkit import (
    clean, words, sentences, summary, keywords, readability,
    formal, informal, title_case, slug, hashtags, questions,
    flashcards, sentiment, stats, bullet_points, outline,
    email_draft, social_post, quiz, entities, language_hint,
    word_frequency, reading_time, analyze,
)

text = "The city library opens a new reading room. Students can study there every day."

clean("  too   many    spaces  ")        # "too many spaces"
words(text)                               # list of words
sentences(text)                           # list of sentences
summary(text, n=1)                        # first sentence (default n=2)
keywords(text, n=5)                       # most frequent content words
readability(text)                         # average words per sentence
formal("thanks a lot", lang="en")        # "thank you very much"
informal("thank you", lang="en")         # "thanks"
title_case("a tale of two cities")        # "A Tale Of Two Cities"
slug("Città del Sole!")                   # "citta-del-sole"
hashtags(text)                            # ["#city", "#library", ...]
questions(text)                           # one study question per sentence
flashcards(text)                          # [{"front": ..., "back": ...}, ...]
sentiment("a good and useful guide")      # "positive" (also "negative" / "neutral")
stats(text)                               # words, sentences, characters, averages
bullet_points(text)                       # one "- " line per sentence
outline(text)                             # title, keywords and numbered points
email_draft("the meeting", lang="en")    # short email template
social_post(text)                         # first sentence plus hashtags
quiz(text)                                # multiple-choice items from keywords
entities("Rome and Paris are capitals")   # ["Rome", "Paris"]
language_hint("il sole e la luna")        # "it"
word_frequency(text)                      # word counts, most frequent first
reading_time(text)                        # minutes at 200 words per minute
analyze(text, lang="en")                 # dict with all results combined
```

`analyze()` returns a dictionary with the keys `summary`, `keywords`, `readability`, `sentiment`, `stats`, `language`, `hashtags`, `questions`, `flashcards`, `outline` and `quiz`.

## Project structure

```text
universal-text-toolkit/
|-- toolkit.py   # The whole library: 25 functions plus stop-word lists
`-- README.md
```

Inside `toolkit.py`, the `STOP` dictionary holds the stop words for the three languages, followed by the individual functions and the combined `analyze()` helper at the end.

## Limits

- Rule-based, not AI: summaries keep the first sentences of the text, questions and flashcards follow fixed templates, and quiz distractors are generic words. Treat the output as a draft to review, not a finished text.
- Language support covers Italian, English and Romanian only. `language_hint()` is a rough stop-word comparison and falls back to `"en"` when no stop words match, so short or mixed-language texts can be misclassified.
- `formal()` and `informal()` only replace a small set of known phrases per language; other wording is left unchanged.
- `sentiment()` checks a short list of positive and negative words and does not understand negation, irony or context.
- `readability()` is simply the average number of words per sentence, not a standard readability score.
- `slug()` strips accents and drops characters outside `a-z`, `0-9` and hyphens, so text in non-Latin scripts produces an empty or partial slug.
- `entities()` only finds capitalised words, so it also matches words at the start of a sentence and misses names written in lower case.
- There is no command-line interface, file input/output or packaging metadata: import the module as shown above.
