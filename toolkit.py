"""Universal Text Toolkit.

Multilingual text utilities for Italian (it), English (en) and Romanian (ro).
25 public functions; no personal data required.
"""
import re
import unicodedata
from collections import Counter

SUPPORTED_LANGUAGES = ("it", "en", "ro")
STOP = {
    "it": set("il lo la i gli le un uno una di a da in con su per tra fra e o che non si è sono del della dei delle nel nella".split()),
    "en": set("the a an and or of to in on for with is are was were be been this that it as at by from not".split()),
    "ro": set("și sau de la în pe pentru cu este sunt un o nu se că din mai fost acest aceasta".split()),
}
POSITIVE = {
    "it": set("bello ottimo buono felice grande amore grazie eccellente".split()),
    "en": set("beautiful great good happy excellent love thanks wonderful".split()),
    "ro": set("frumos excelent bun fericit mare dragoste mulțumesc minunat".split()),
}
NEGATIVE = {
    "it": set("brutto cattivo triste odio problema errore male".split()),
    "en": set("bad sad hate problem error awful terrible".split()),
    "ro": set("urât rău trist ură problemă eroare groaznic".split()),
}
GREETINGS = {
    "it": ("Buongiorno", "Ciao", "Cordiali saluti"),
    "en": ("Dear Sir or Madam", "Hi", "Kind regards"),
    "ro": ("Bună ziua", "Salut", "Cu stimă"),
}
QUESTION = {
    "it": "Che cosa significa {}?",
    "en": "What does {} mean?",
    "ro": "Ce înseamnă {}?",
}
FORMAL_PAIRS = {
    "it": [("ciao", "buongiorno"), ("grazie", "la ringrazio")],
    "en": [("hi", "dear Sir or Madam"), ("thanks", "thank you very much")],
    "ro": [("salut", "bună ziua"), ("mersi", "vă mulțumesc")],
}


def _lang(text, lang=None):
    return lang if lang in SUPPORTED_LANGUAGES else language_hint(text)


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return re.findall(r"[^\W\d_]+", text.lower(), flags=re.UNICODE)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", clean(text)) if s.strip()]


def summary(text, n=2):
    return " ".join(sentences(text)[:n])


def keywords(text, n=8, lang=None):
    stop = STOP[_lang(text, lang)]
    counts = Counter(w for w in words(text) if len(w) > 3 and w not in stop)
    return [w for w, _ in counts.most_common(n)]


def readability(text):
    w = words(text)
    s = max(1, len(sentences(text)))
    return round(len(w) / s, 2) if w else 0


def formal(text, lang=None):
    result = clean(text)
    for old, new in FORMAL_PAIRS[_lang(text, lang)]:
        result = re.sub(r"\b" + re.escape(old) + r"\b", new, result, flags=re.I)
    return result


def informal(text, lang=None):
    result = clean(text)
    for old, new in FORMAL_PAIRS[_lang(text, lang)]:
        result = re.sub(re.escape(new), old, result, flags=re.I)
    return result


def title_case(text):
    return clean(text).title()


def slug(text):
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")


def hashtags(text, lang=None):
    return ["#" + k for k in keywords(text, lang=lang)]


def questions(text, lang=None):
    template = QUESTION[_lang(text, lang)]
    return [template.format(k) for k in keywords(text, lang=lang)]


def flashcards(text, lang=None):
    return [{"front": k, "back": summary(text, 1)} for k in keywords(text, lang=lang)]


def sentiment(text, lang=None):
    code = _lang(text, lang)
    found = words(text)
    pos = sum(w in POSITIVE[code] for w in found)
    neg = sum(w in NEGATIVE[code] for w in found)
    return {"positive": pos, "negative": neg, "score": pos - neg}


def stats(text):
    return {"words": len(words(text)), "characters": len(text), "sentences": len(sentences(text))}


def bullet_points(text):
    return ["- " + s for s in sentences(text)]


def outline(text, lang=None):
    return [f"{i + 1}. {k.title()}" for i, k in enumerate(keywords(text, lang=lang))]


def email_draft(topic, lang="en"):
    code = lang if lang in SUPPORTED_LANGUAGES else "en"
    greeting, _, closing = GREETINGS[code]
    return f"{greeting},\n\n{topic}\n\n{closing}"


def social_post(text, lang=None):
    return summary(text, 1) + " " + " ".join(hashtags(text, lang=lang)[:5])


def quiz(text, lang=None):
    return [{"question": q, "answer": k} for q, k in zip(questions(text, lang), keywords(text, lang=lang))]


def entities(text):
    return sorted(set(re.findall(r"\b[A-ZÀ-ÞĂÂÎȘȚ][a-zà-ÿăâîșț]+\b", text)))


def language_hint(text):
    found = set(words(text))
    scores = {code: len(found & STOP[code]) for code in SUPPORTED_LANGUAGES}
    return max(scores, key=scores.get) if any(scores.values()) else "en"


def word_frequency(text, n=10):
    return Counter(words(text)).most_common(n)


def reading_time(text, words_per_minute=200):
    return round(len(words(text)) / max(1, words_per_minute), 2)


def analyze(text, lang=None):
    code = _lang(text, lang)
    return {
        "language": code,
        "summary": summary(text),
        "keywords": keywords(text, lang=code),
        "readability": readability(text),
        "sentiment": sentiment(text, code),
        "stats": stats(text),
        "reading_time_minutes": reading_time(text),
    }
