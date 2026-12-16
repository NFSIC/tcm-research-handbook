# -*- coding: utf-8 -*-
"""Build the reader's edition of Handbook Vol.1 as one Markdown file.

The chapter files in this directory are the working drafts: they carry status lines, locked-source
lists and compilation notes. This script assembles a reader-facing text from them:

  * strips the compilation scaffolding from every chapter (status line, "Locked sources",
    "Beats", the standing guardrail paragraph) and gives each part a numbered title;
  * follows the teaching order recommended by two independent external reviews (ORDER below) —
    change ORDER and rebuild to change the book; the chapter files themselves do not move;
  * adds English names after bare pinyin substance names in the grading chapter, taken from
    data/substances.json;
  * demotes each chapter's "Part 2 — For the technical reader" block is kept but announced;
  * writes a table of contents and a build report (what was stripped, what was renamed).

usage:  python build_book.py            -> writes dist/Vol1_reader_draft.md and dist/build_report.txt
"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
CH, FR, PT, DIST = HERE / "chapters", HERE / "front", HERE / "parts", HERE / "dist"
DIST.mkdir(exist_ok=True)

# ---- the book, in order: (kind, file, number/label, reader title) -------------------------------
ORDER = [
    ("front", "00-about-this-volume.md", "", "About this volume"),
    ("front", "04-what-this-book-can-and-cannot-say.md", "", "What this book can and cannot tell you"),
    ("front", "01-how-to-use-this-book.md", "", "How to use this book"),
    ("front", "05-for-patients-and-carers.md", "", "For patients and carers: what the grades do not tell you"),
    ("front", "06-for-health-professionals.md", "", "For health professionals: what this registry is, and what it is not"),
    ("front", "02-pronunciation-and-names.md", "", "A short guide to pronunciation and names"),
    ("front", "03-sources-and-citations.md", "", "Sources and citations: the five source documents"),
    ("chapter", "ch01-what-is-fmh.md", "1", "What is food–medicine homology?"),
    ("chapter", "ch00-how-to-read-the-numbers.md", "Guide", "How to read the numbers"),
    ("chapter", "ch05-how-evidence-is-graded.md", "2", "How evidence gets graded"),
    ("chapter", "ch02-how-to-read-an-id-card.md", "3", "How to read a substance ID card"),
    ("chapter", "ch04-classical-cases.md", "4", "Classical cases: what the 4,259 structured records look like"),
    ("part", "walkthrough-dried-ginger.md", "Walkthrough", "One substance, end to end: dried ginger"),
    ("chapter", "ch06-the-corpus.md", "5", "The larger corpus: 597 books, 619,440 statements"),
    ("chapter", "ch07-reading-the-classics-with-data.md", "6", "Reading the classics with data"),
    ("part", "chapter-summaries.md", "Recap", "What each chapter showed"),
    ("part", "glossary-and-questions.md", "Word list", "Words used in this book, and questions readers ask"),
    ("part", "known-open-items.md", "Open items", "Corrections, versions and known open items"),
    ("chapter", "ch03-the-102-substances.md", "Reference", "The 102 substances"),
    ("chapter", "chA0-appendix.md", "Appendix A", "The data files, licences, and how to cite"),
    ("chapter", "ch08-ai-models-on-fmh.md", "Appendix B", "A benchmark for AI models (an instrument, not the subject)"),
]
NOTE = "appears only where the source asset requires it, labeled as instrumentation."
report = []
# substance names for the grading chapter: pinyin -> (item_zh, name_en)
SUB = {}
try:
    for e in json.loads((HERE / "data" / "substances.json").read_text(encoding="utf-8")):
        SUB[e["pinyin"].lower()] = (e["item_zh"], e["name_en"])
except Exception as ex:
    report.append("WARNING: substances.json not loaded: %s" % ex)

def strip(text, fname):
    """Remove compilation scaffolding; return (title kept?, body)."""
    lines = text.replace("\r\n", "\n").split("\n")
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    out, i, removed = [], 0, []
    if lines and lines[0].strip() == "":
        lines = lines[1:]
    # blockquote status (+ continuation lines, + QA note lines starting with '>')
    while lines and (lines[0].startswith(">") or lines[0].strip() == "" and out and out[-1].startswith(">")):
        if lines[0].startswith(">"):
            removed.append("status/QA note line")
        lines = lines[1:]
    while lines and lines[0].strip() == "":
        lines = lines[1:]
    # drop "## Locked sources" and "## Beats ..." sections up to the standing note
    text2 = "\n".join(lines)
    m = re.search(r"^## Locked sources?.*?" + re.escape(NOTE), text2, flags=re.S | re.M)
    if m:
        removed.append("Locked sources + Beats + standing guardrail")
        text2 = text2[m.end():]
    elif "## Beats" in text2:
        removed.append("WARNING: Beats section without standing note — left in place")
    # the standing guardrail is also repeated as a closing blockquote in some chapters
    text2, n_end = re.subn(r"^> Guardrail carried by every chapter:.*?(?:\n\n|\Z)", "", text2, flags=re.S | re.M)
    if n_end:
        removed.append("closing guardrail blockquote x%d" % n_end)
    # compilation-only bullet in the catalogue's guardrail list (who decided the grouping)
    text2, n_grp = re.subn(r"^- Grouping decision \(domain window\):.*?\n\n", "", text2, flags=re.S | re.M)
    if n_grp:
        removed.append("grouping-decision bullet")
    # the ch07 guardrail note has no "Locked sources" heading but has the note
    text2 = re.sub(r"^> status:.*?\n\n", "", text2, flags=re.S | re.M)
    text2 = text2.lstrip("\n")
    # rename the guardrail section
    text2 = re.sub(r"^## Guardrails carried by this chapter", "## What this chapter does and does not do", text2, flags=re.M)
    # demote headings one level (## -> ###) so chapter title is the single H1
    text2 = re.sub(r"^(#{2,5}) ", lambda mm: "#" + mm.group(1) + " ", text2, flags=re.M)
    return text2.rstrip("\n") + "\n", removed

def name_fix(text):
    """After a bare pinyin substance name, add (Chinese, English) on first use in this chapter."""
    used = set()
    def rep(m):
        py = m.group(2).lower().replace("-", "")
        if py not in SUB or py in used:
            return m.group(0)
        used.add(py)
        zh, en = SUB[py]
        return "%s%s (%s, %s)" % (m.group(1), m.group(2), zh, en)
    # "Gegen: 85 …", "Shengjiang (190 cases)", "—Shanyao (134 …", "Gancao (912 cases) and Fuling (…)"
    return re.sub(r"(^|[\s(—])([A-Z][a-z]+(?:-[a-z]+)?)(?= \(|,|:| and | is | was | headed)", rep, text, flags=re.M)

# Cross-references to the volume's own chapters, remapped for the reader's order.
# The chapter files keep the working numbering (ch02 = ID card, ch03 = catalogue, ch05 = grading).
XREF = {
    "ch02-how-to-read-an-id-card.md": [("opens Chapter 3.", "is given at the start of the Reference catalogue.")],
    "ch04-classical-cases.md": [("evidence grades of Chapters 2, 3 and 5 are counts", "evidence grades of Chapters 2 and 3 and of the Reference catalogue are counts")],
    "ch05-how-evidence-is-graded.md": [("The substance ID cards in Chapter 3 label", "The substance ID cards in the Reference catalogue label"),
                                       ("The substance card in Chapter 3 lists", "The substance card in the Reference catalogue lists")],
    "ch06-the-corpus.md": [("(Chapters 2–5) is built", "(Chapters 2 to 4 and the Reference catalogue) is built")],
}

book, toc = [], []
for kind, fname, num, title in ORDER:
    p = {"chapter": CH, "front": FR, "part": PT}[kind] / fname
    raw = p.read_text(encoding="utf-8")
    if kind == "chapter":
        body, removed = strip(raw, fname)
    else:
        body = "\n".join(raw.replace("\r\n", "\n").split("\n")[1:]).lstrip("\n")
        body = re.sub(r"^(#{2,5}) ", lambda mm: "#" + mm.group(1) + " ", body, flags=re.M).rstrip("\n") + "\n"
        removed = ["own title line"]
    for old, new in XREF.get(fname, []):
        if old in body:
            body = body.replace(old, new)
            removed.append("xref: %r" % old[:40])
        else:
            removed.append("WARNING: xref not found: %r" % old[:40])
    if fname.startswith("ch05-") and SUB:
        before = body
        body = name_fix(body)
        added = len(re.findall(r"\([\u4e00-\u9fff]+, [^)]+\)", body)) - len(re.findall(r"\([\u4e00-\u9fff]+, [^)]+\)", before))
        report.append("%-40s English names added after pinyin: %d" % (fname, added))
    head = ("# %s" % title) if not num else ("# %s  %s" % (num, title))
    toc.append("- **%s** %s" % (num, title) if num else "- %s" % title)
    book.append(head + "\n\n" + body)
    report.append("%-40s %5d words | stripped: %s" % (fname, len(body.split()), "; ".join(removed) or "nothing"))

TITLE = ("TCM, Made Scientific — International Handbooks, Volume 1\n"
         "Food–Medicine Homology: An Evidence-Graded Introduction for International Readers\n"
         "READER'S EDITION — DRAFT FOR REVIEW")
front = ("---\n" + "\n".join("**%s**" % l if i == 0 else l for i, l in enumerate(TITLE.split("\n"))) + "\n\n"
         "Compiled %s from the chapter drafts in `handbook-vol1/`. Not reviewed by an expert; not for quotation.\n---\n\n"
         "## Contents\n\n" % "2026-12-16") + "\n".join(toc) + "\n\n---\n\n"
out = front + "\n\n---\n\n".join(book)
dst = DIST / "Vol1_reader_draft.md"
dst.write_text(out, encoding="utf-8", newline="\n")
(DIST / "build_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8", newline="\n")
print("\n".join(report))
print("\nwritten: %s | %d words | sha256 %s" % (dst, len(out.split()), hashlib.sha256(out.encode("utf-8")).hexdigest()[:16]))
left = [l for l in out.split("\n") if re.search(r"status: DRAFT|Locked sources|Beats \(|TO COMPILE|TO FILL\b", l)]
print("scaffolding strings left in the book:", len(left))
for l in left[:8]:
    print("   ", l[:120])
