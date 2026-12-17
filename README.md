# Universal Text Toolkit

Universal, multilingual text toolkit with 20+ functions (25 in total) and support for Italian, English and Romanian.

Functions include: cleaning, word and sentence splitting, summary, keywords, readability, formal/informal tone, title case, slug, hashtags, study questions, flashcards, sentiment, statistics, bullet points, outline, email draft, social post, quiz, entities, language hint (Italian/English/Romanian), word frequency, reading time and full analysis.

## Languages

- Italian (`it`)
- English (`en`)
- Romanian (`ro`)

Pass `lang="it"`, `lang="en"` or `lang="ro"` where supported, or use `language_hint(text)` / `analyze(text)` to detect the language automatically.

## Run

```python
from toolkit import analyze

print(analyze("Testo italiano da analizzare..."))
print(analyze("English text to analyse...", lang="en"))
print(analyze("Text în limba română de analizat...", lang="ro"))
```

## Stack

Python, NLP utilities, pytest-ready tests
