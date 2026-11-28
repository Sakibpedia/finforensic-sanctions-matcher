"""Local watchlist matching using string similarity only."""

from __future__ import annotations

from difflib import SequenceMatcher
import re

def _clean(text):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", str(text).lower())).strip()

def analyze(rows, threshold=0.9):
    watch = [str(r.get("watch", "")) for r in rows if r.get("watch")]
    parties = [str(r.get("name", "")) for r in rows if r.get("name")]
    hits = []
    for party in parties:
        for name in watch:
            score = SequenceMatcher(None, _clean(party), _clean(name)).ratio()
            if score >= threshold:
                hits.append({"party": party, "watch_entry": name, "score": round(score, 3)})
    return {"summary": f"{len(hits)} potential matches", "hits": hits}
