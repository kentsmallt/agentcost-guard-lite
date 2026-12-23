"""Price table loading and model-name resolution."""
from __future__ import annotations

import json
import os
import re
from typing import Dict, Optional, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PRICES = os.path.join(HERE, "prices.json")


class PriceTable:
    def __init__(self, data: dict):
        self.data = data
        self.models: Dict[str, dict] = data.get("models", {})
        self.aliases: Dict[str, str] = data.get("aliases", {})
        self.family: Dict[str, str] = data.get("fallback_family", {})
        self.as_of = data.get("as_of", "unknown")

    def resolve(self, name: Optional[str]) -> Tuple[Optional[str], Optional[dict], str]:
        """Return (canonical_name, price_row, how) where how is exact|alias|family|unknown."""
        if not name:
            return None, None, "unknown"
        raw = str(name).strip().lower()
        norm = raw.replace(".", "-")
        if raw in self.models:
            return raw, self.models[raw], "exact"
        if norm in self.models:
            return norm, self.models[norm], "exact"
        if raw in self.aliases:
            c = self.aliases[raw]
            return c, self.models[c], "alias"
        # strip date suffixes like -20261001
        stripped = re.sub(r"-\d{8}$", "", norm)
        if stripped in self.models:
            return stripped, self.models[stripped], "exact"
        for fam, target in self.family.items():
            if fam in norm:
                # prefer matching major version when present, e.g. sonnet-4
                m = re.search(fam + r"-(\d)", norm)
                if m:
                    for cand in self.models:
                        if fam in cand and re.search(fam + r"-" + m.group(1), cand):
                            return cand, self.models[cand], "family"
                return target, self.models[target], "family"
        if "gpt" in norm:
            c = "gpt-6-mini" if "mini" in norm or "nano" in norm else "gpt-6.2-sol"
            return c, self.models[c], "family"
        if "gemini" in norm:
            c = "gemini-flash-latest" if "flash" in norm else "gemini-pro-latest"
            return c, self.models[c], "family"
        if "deepseek" in norm:
            return "deepseek-v4-flash", self.models["deepseek-v4-flash"], "family"
        return None, None, "unknown"


def load_prices(path: Optional[str] = None) -> PriceTable:
    with open(path or DEFAULT_PRICES, "r", encoding="utf-8") as fh:
        return PriceTable(json.load(fh))
