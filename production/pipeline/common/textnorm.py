"""Text normalisation shared by the ATRS parser and the quote checker.

Two rules, one module, so the parser and the planned quote checker (roadmap P2, production/pipeline/coding/)
cannot drift apart. P2 must import quote_norm from here rather than write its own.

line_norm(s): applied by parse.py to every line of text it renders from details.body.
    1. Each run of spaces, tabs, no-break spaces (U+00A0) and zero-width spaces (U+200B) becomes one space.
    2. Leading and trailing whitespace is stripped (str.strip(): any Unicode whitespace, e.g. U+202F).
    3. A line that is then empty is dropped (parse._Lines does this).
    Nothing else changes: curly quotes, dashes and every other character are kept as in the source.

quote_norm(s): applied by the quote checker to BOTH the quote and the text it is checked against.
    1. Unicode NFKC (e.g. U+00A0 and U+202F become spaces, ligatures are split).
    2. Curly single quotes to ', curly double quotes to ", en and em dashes to -.
    3. Each run of whitespace (Python's \\s, which includes newlines) and zero-width spaces becomes one space.
    4. Leading and trailing spaces are stripped.
    This is the coding trial's norm() (research/coding-trial-2026-12-10/verify_trial.py) plus step 3's U+200B,
    which the trial's \\s did not cover.

Guarantee (tested on every record of the 13 Dec 2026 snapshot): quote_norm absorbs line_norm. For a record's
raw rendered text R and its text-file lines L, quote_norm(R) == quote_norm("\\n".join(L)). So a quote that
passes against the text file also passes against the raw archived bytes, rendered by the same splitter.
Stdlib only.
"""
import re
import unicodedata
from functools import lru_cache

LINE_SPACE = re.compile(r"[ \t\u00a0\u200b]+")
QUOTE_SPACE = re.compile(r"[\s\u200b]+")
FOLD = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2013": "-", "\u2014": "-"})


def line_norm(s: str) -> str:
    """The parser's rule for one rendered line (an empty result means the line is dropped)."""
    return LINE_SPACE.sub(" ", s).strip()


def quote_norm(s: str) -> str:
    """The quote checker's rule, applied to the quote and to the text searched."""
    s = s or ""
    return _short(s) if len(s) <= 2000 else _long(s)


def _quote_norm(s):
    return QUOTE_SPACE.sub(" ", unicodedata.normalize("NFKC", s).translate(FOLD)).strip()


# The checkers ask for the same lines and texts again and again; what is remembered never changes a result.
_short, _long = lru_cache(maxsize=1 << 16)(_quote_norm), lru_cache(maxsize=64)(_quote_norm)


def quote_in(quote: str, text: str) -> bool:
    """True when the normalised quote occurs in the normalised text (an empty quote never matches)."""
    q = quote_norm(quote)
    return bool(q) and q in quote_norm(text)
