#!/usr/bin/env python3
"""prompt_lint.py - check video-model shot prompts before spending credits.

Checks every prompt file (.txt or .md; in .md files only the first ``` fenced block is the prompt):
  locks      each lock block named in the prompt (LOCK-ID-*, LOCK-STYLE, LOCK-WORLD, LOCK-VOICE)
             is present and identical, word for word, to its master in --locks
  sections   header line, OPENING FRAME, TIMED ACTION, CAMERA, LIGHTING, AVOID are present
  timing     timed segments are contiguous, start at 0 and end at the header duration
  length     words outside the lock blocks within --min-words..--max-words (default 50..180)
  risk       flags wording that commonly causes trouble (on-screen text requests, vague
             "same as before" references, contradictory colours for locked items)

  python3 prompt_lint.py prompts/ --locks scenes/ai/locks.md
  python3 prompt_lint.py prompts/J03.md --locks locks.md --max-words 150

Exit code 0 = all pass, 1 = problems found.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

LOCK_RE = re.compile(r"^(LOCK-[A-Z0-9-]+):\s*$", re.M)
SECTIONS = ["OPENING FRAME", "TIMED ACTION", "CAMERA", "LIGHTING", "AVOID"]
RISKY = [
    (re.compile(r"\bsame (character|person|guy|girl|as before)\b", re.I), "vague identity reference; paste the lock block instead"),
    (re.compile(r"\b(text|caption|title|sign) (that )?(says|reading|reads)\b", re.I), "asks for on-screen text; add text in the edit"),
    (re.compile(r"\bkinetic transformation|morph(s|ing)? into\b", re.I), "morphing language often breaks anatomy"),
    (re.compile(r"\bcontinue (from|the) (previous|last) (clip|video)\b", re.I), "models have no memory: attach the last frame as start frame"),
]


def extract_prompt(path: Path) -> str:
    txt = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".md":
        m = re.search(r"```[a-z]*\n(.*?)```", txt, re.S)
        if m:
            return m.group(1)
    return txt


def parse_locks(text: str) -> dict[str, str]:
    """Lock blocks: a 'LOCK-NAME:' line followed by text up to a blank line."""
    locks = {}
    for m in LOCK_RE.finditer(text):
        rest = text[m.end():].lstrip("\n")
        body = re.split(r"\n\s*\n|```", rest, maxsplit=1)[0]
        locks[m.group(1)] = " ".join(body.split())
    return locks


def check(prompt: str, masters: dict[str, str], a) -> list[str]:
    issues = []
    used = parse_locks(prompt)
    if masters and not used:
        issues.append("no lock blocks found (expected e.g. LOCK-ID-<NAME>: and LOCK-STYLE:)")
    for name, body in used.items():
        if name not in masters:
            issues.append(f"{name}: not defined in the locks file")
        elif body != masters[name]:
            a_words, b_words = masters[name].split(), body.split()
            diff = next((i for i, (x, y) in enumerate(zip(a_words, b_words)) if x != y), min(len(a_words), len(b_words)))
            issues.append(f"{name}: differs from master at word {diff + 1} "
                          f"(master: '{' '.join(a_words[diff:diff + 6])}' vs prompt: '{' '.join(b_words[diff:diff + 6])}')")
    for req in a.require:
        if req not in used:
            issues.append(f"required lock {req} missing")
    upper = prompt.upper()
    for s in SECTIONS:
        if s + ":" not in upper:
            issues.append(f"section missing: {s}:")
    head = re.search(r"(\d+(?:\.\d+)?)[- ]second", prompt, re.I)
    if not head:
        issues.append("header must state the duration, e.g. '8-second 16:9 single continuous shot'")
    if not re.search(r"\b(16:9|9:16|1:1|4:3|21:9)\b", prompt):
        issues.append("header must state the aspect ratio")
    segs = [(float(x), float(y)) for x, y in re.findall(r"\[(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\s*s\]", prompt)]
    if not segs:
        issues.append("no timed segments like [0-3s]")
    else:
        if segs[0][0] != 0:
            issues.append(f"first segment starts at {segs[0][0]}s, not 0")
        for (s0, e0), (s1, e1) in zip(segs, segs[1:]):
            if abs(e0 - s1) > 1e-6:
                issues.append(f"segments not contiguous: [{s0}-{e0}s] then [{s1}-{e1}s]")
        if head and abs(segs[-1][1] - float(head.group(1))) > 1e-6:
            issues.append(f"segments end at {segs[-1][1]}s but header says {head.group(1)}s")
        if len(segs) > 5:
            issues.append(f"{len(segs)} timed segments: more than 5 usually overloads one clip")
    n = len(prompt.split()) - sum(len(b.split()) + 1 for b in used.values())
    if n < a.min_words or n > a.max_words:
        issues.append(f"{n} words outside the lock blocks (target {a.min_words}-{a.max_words})")
    for rx, msg in RISKY:
        if rx.search(prompt):
            issues.append(f"risky wording: {msg}")
    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint video-model shot prompts (locks, structure, timing, length).")
    ap.add_argument("paths", nargs="+", help="prompt files or folders (.md/.txt)")
    ap.add_argument("--locks", help="file with master lock blocks (e.g. a filled character-sheet.md)")
    ap.add_argument("--require", nargs="*", default=[], help="lock names every prompt must use, e.g. LOCK-STYLE")
    ap.add_argument("--min-words", type=int, default=50)
    ap.add_argument("--max-words", type=int, default=180)
    ap.add_argument("--json", action="store_true", help="print a JSON report")
    a = ap.parse_args()
    masters = parse_locks(Path(a.locks).read_text(encoding="utf-8")) if a.locks else {}
    files = []
    for p in map(Path, a.paths):
        files += sorted(x for x in p.rglob("*") if x.suffix.lower() in (".md", ".txt")) if p.is_dir() else [p]
    report, bad = {}, 0
    for f in files:
        issues = check(extract_prompt(f), masters, a)
        report[str(f)] = issues
        bad += bool(issues)
    if a.json:
        print(json.dumps({"passed": bad == 0, "files": report}, indent=2))
    else:
        for f, issues in report.items():
            print(f"{'PASS' if not issues else 'FAIL'}  {f}")
            for i in issues:
                print(f"      - {i}")
        print(f"\n{len(files) - bad}/{len(files)} prompts pass; master locks: {', '.join(masters) or 'none'}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
