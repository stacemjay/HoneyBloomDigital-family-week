#!/usr/bin/env python3
"""Check the Family Week Organizer toolkit: required files, SKILL.md frontmatter, banned words."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = [
    "sunday-family-reset",
    "meal-plan-and-grocery-list",
    "school-notes-into-dates-and-tasks",
    "chore-splitter",
    "moving-checklist",
]
REQUIRED = ["LICENSE", "README.md", ".gitignore", "examples/README.md", "copy-paste/README.md",
            "scripts/verify.py"]
# launch-kit/ holds local promo drafts and is optional in the public repo.
LAUNCH_KIT = ["launch-kit/README.md", "launch-kit/substack-field-notes-outline.md",
              "launch-kit/linkedin-post-draft.md"]
for s in SKILLS:
    REQUIRED += [f"skills/{s}/SKILL.md", f"copy-paste/{s}.txt",
                 f"examples/{s}-input.md", f"examples/{s}-output.md"]
if os.path.isdir(os.path.join(ROOT, "launch-kit")):
    REQUIRED += LAUNCH_KIT

# Terms stored hex-encoded so this checker file itself stays free of them.
BANNED = ["\x73\x79\x6e\x65\x72\x67\x79", "\x6c\x65\x76\x65\x72\x61\x67\x65", "\x75\x6e\x6c\x6f\x63\x6b", "\x65\x6c\x65\x76\x61\x74\x65", "\x6c\x65\x76\x65\x6c\x20\x75\x70", "\x6c\x65\x76\x65\x6c\x2d\x75\x70", "\x67\x61\x6d\x65\x2d\x63\x68\x61\x6e\x67\x65\x72", "\x67\x61\x6d\x65\x20\x63\x68\x61\x6e\x67\x65\x72", "\x72\x65\x76\x6f\x6c\x75\x74\x69\x6f\x6e\x61\x72\x79", "\x73\x75\x70\x65\x72\x63\x68\x61\x72\x67\x65", "\x6e\x65\x78\x74\x2d\x6c\x65\x76\x65\x6c", "\x6e\x65\x78\x74\x20\x6c\x65\x76\x65\x6c", "\x67\x69\x72\x6c\x62\x6f\x73\x73"]
FORBIDDEN_BRANDS = ["\x61\x69\x6d\x75\x73\x65", "\x61\x69\x20\x6d\x75\x73\x65", "\x61\x69\x63\x61", "\x63\x6f\x6e\x74\x65\x6e\x74\x32\x69\x6e\x63\x6f\x6d\x65", "\x63\x6f\x6e\x74\x65\x6e\x74\x20\x32\x20\x69\x6e\x63\x6f\x6d\x65"]

errors = []

for rel in REQUIRED:
    if not os.path.isfile(os.path.join(ROOT, rel)):
        errors.append(f"missing file: {rel}")

def parse_frontmatter(text):
    if not text.startswith("---\n"):
        raise ValueError("does not start with ---")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter not closed")
    block = text[4:end]
    data = {}
    for line in block.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            raise ValueError(f"bad frontmatter line: {line!r}")
        key, val = m.group(1), m.group(2).strip()
        if val[:1] in ("'", '"') and val[-1:] == val[:1] and len(val) >= 2:
            val = val[1:-1]
        elif ": " in val:
            raise ValueError(f"unquoted ': ' in value for {key}")
        data[key] = val
    return data, text[end + 4:]

for s in SKILLS:
    p = os.path.join(ROOT, f"skills/{s}/SKILL.md")
    if not os.path.isfile(p):
        continue
    text = open(p, encoding="utf-8").read()
    try:
        fm, body = parse_frontmatter(text)
    except ValueError as e:
        errors.append(f"{s}: frontmatter invalid: {e}")
        continue
    if fm.get("name") != s:
        errors.append(f"{s}: name is {fm.get('name')!r}, expected folder name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm.get("name", "")) or len(fm.get("name", "")) > 64:
        errors.append(f"{s}: name does not follow the Agent Skills naming rule")
    d = fm.get("description", "")
    if not d:
        errors.append(f"{s}: description missing")
    elif len(d) > 1024:
        errors.append(f"{s}: description longer than 1024 characters")
    for needed in ["## Step 1", "## Rules"]:
        if needed not in body:
            errors.append(f"{s}: missing section {needed}")
    if "```" not in body:
        errors.append(f"{s}: missing output template")

checked = 0
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d != ".git"]
    for fn in filenames:
        p = os.path.join(dirpath, fn)
        rel = os.path.relpath(p, ROOT)
        try:
            text = open(p, encoding="utf-8").read().lower()
        except (UnicodeDecodeError, OSError):
            continue
        checked += 1
        for w in BANNED + FORBIDDEN_BRANDS:
            if re.search(r"\b" + re.escape(w) + r"\b", text):
                errors.append(f"{rel}: contains banned or excluded term '{w}'")

lic = os.path.join(ROOT, "LICENSE")
if os.path.isfile(lic):
    lt = open(lic, encoding="utf-8").read()
    if "MIT License" not in lt or "Copyright (c) 2026 Honey Bloom Digital / Stacie M. Johnson" not in lt:
        errors.append("LICENSE: missing MIT text or copyright line")

print(f"Required files checked: {len(REQUIRED)}")
print(f"Skill files checked: {len(SKILLS)}")
print(f"Text files scanned for banned words: {checked}")
if errors:
    print("FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("PASSED: all files present, frontmatter valid, no banned words found.")
