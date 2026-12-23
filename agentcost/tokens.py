"""Offline token counting.

Uses ``tiktoken`` (``o200k_base``) when it is installed, otherwise a deterministic
regex estimator that approximates BPE token counts. The estimator is an
*estimate*: it is good enough to rank files and size a context budget, but it is
not a billing-grade tokenizer. Every report prints which counter was used.
"""
from __future__ import annotations

import math
import os
import re
from typing import Callable, Tuple

_WORD_RE = re.compile(
    r"'s|'t|'re|'ve|'m|'ll|'d"          # common contractions
    r"| ?[A-Za-z]+"                       # latin words (leading space merges)
    r"| ?\d{1,3}"                        # digit groups up to 3
    r"| ?[^\sA-Za-z\d]+"                # punctuation / symbol runs
    r"|\s+(?!\S)"                       # trailing whitespace
    r"|\s+"                              # other whitespace
)
_CJK_RE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uac00-\ud7af]")


def estimate_tokens(text: str) -> int:
    """Deterministic BPE-like estimate (no dependencies)."""
    if not text:
        return 0
    total = 0
    for m in _WORD_RE.finditer(text):
        tok = m.group(0)
        core = tok.strip()
        if not core:
            total += max(1, math.ceil(len(tok) / 6)) if len(tok) > 1 else 1
            continue
        cjk = len(_CJK_RE.findall(core))
        if cjk:
            # CJK: roughly 1 token per 1-1.5 characters in modern BPEs
            total += cjk + math.ceil((len(core) - cjk) / 3)
            continue
        if core[0].isalpha() and len(core) > 6:
            # long words split into sub-words
            total += math.ceil(len(core) / 5)
        elif not core[0].isalnum() and core[0] != "'" and len(core) > 3:
            total += math.ceil(len(core) / 3)
        else:
            total += 1
    return total


def get_counter(prefer_tiktoken: bool = True) -> Tuple[Callable[[str], int], str]:
    """Return ``(count_fn, counter_name)``.

    Set ``AGENTCOST_NO_TIKTOKEN=1`` to force the built-in estimator.
    """
    if prefer_tiktoken and not os.environ.get("AGENTCOST_NO_TIKTOKEN"):
        try:
            import tiktoken  # type: ignore

            enc = tiktoken.get_encoding("o200k_base")
            return (lambda t: len(enc.encode(t, disallowed_special=()))), "tiktoken/o200k_base"
        except Exception:
            pass
    return estimate_tokens, "builtin-estimator"
