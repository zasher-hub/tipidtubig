"""Keyword search over the Markdown files in knowledge/."""

import re
from pathlib import Path

KNOWLEDGE = Path(__file__).resolve().parents[1] / "knowledge"
STOP = set("a an and are at can do does for from how i in is it my of on or the to use we what when why with you your water".split())


def words(text):
    return {w.rstrip("s") for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}


def load():
    passages = []
    for path in sorted(KNOWLEDGE.glob("*.md")):
        title, source, *body = path.read_text(encoding="utf-8").strip().split("\n\n")
        for text in body:
            passages.append({"title": title.lstrip("# "), "source": source, "text": text})
    return passages


PASSAGES = load()


def search_knowledge(query: str):
    wanted = words(query)
    scored = [(len(wanted & words(p["title"] + " " + p["text"])), p) for p in PASSAGES]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return {"passages": [p for score, p in scored[:3] if score > 0]}
