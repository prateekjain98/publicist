#!/usr/bin/env python3
"""Validate every skill and, with --link, refresh the links agents use to find them."""
import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
LINK_DIRS = [ROOT / ".claude" / "skills", ROOT / ".agents" / "skills"]
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PATH = re.compile(r"`((?:skills|strategy|personas/_template|scripts)/[^`\s<>*\[]+)`")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if len(v) > 1 and v[0] == v[-1] == '"':
                v = v[1:-1].replace('\\"', '"')
            out[k.strip()] = v
    return out


def check():
    errors, names = [], []
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        f = d / "SKILL.md"
        if not f.is_file():
            errors.append(f"{d.name}: no SKILL.md")
            continue
        text = f.read_text(encoding="utf-8")
        fm = frontmatter(text)
        if fm is None:
            errors.append(f"{d.name}: no frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if name != d.name:
            errors.append(f"{d.name}: name '{name}' does not match the folder")
        if not NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{d.name}: invalid name")
        if not 1 <= len(desc) <= 1024:
            errors.append(f"{d.name}: description must be 1-1024 characters")
        if text.count("\n") > 500:
            errors.append(f"{d.name}: SKILL.md is over 500 lines")
        for md in d.rglob("*.md"):
            for ref in PATH.findall(md.read_text(encoding="utf-8")):
                if not (ROOT / ref.rstrip("/.,")).exists():
                    errors.append(f"{md.relative_to(ROOT)}: missing path {ref}")
        names.append(d.name)
    for md in list(ROOT.glob("*.md")) + list((ROOT / "strategy").glob("*.md")):
        for ref in PATH.findall(md.read_text(encoding="utf-8")):
            if not (ROOT / ref.rstrip("/.,")).exists():
                errors.append(f"{md.relative_to(ROOT)}: missing path {ref}")
    return names, errors


AGENTS = ROOT / "agents"


def check_agents(skill_names):
    """Validate agents/*.md: name matches the file, description present, listed skills and specialists exist."""
    errors, names = [], []
    files = sorted(AGENTS.glob("*.md")) if AGENTS.is_dir() else []
    metas = {}
    for md in files:
        text = md.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"agents/{md.name}: no frontmatter")
            continue
        meta = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        metas[md.stem] = (meta, text)
        names.append(md.stem)
        if meta.get("name") != md.stem:
            errors.append(f"agents/{md.name}: name '{meta.get('name')}' does not match the file name")
        if not meta.get("description"):
            errors.append(f"agents/{md.name}: missing description")
        for sk in [x.strip() for x in meta.get("skills", "").split(",") if x.strip()]:
            if sk not in skill_names:
                errors.append(f"agents/{md.name}: unknown skill '{sk}'")
        for ref in PATH.findall(text):
            if not (ROOT / ref.rstrip("/.,")).exists():
                errors.append(f"agents/{md.name}: missing path {ref}")
    if "publicist" in metas:
        body = metas["publicist"][1]
        for n in names:
            if n != "publicist" and f"`{n}`" not in body:
                errors.append(f"agents/publicist.md: does not mention specialist '{n}'")
    return names, errors


def make_link(dest, target):
    try:
        dest.symlink_to(target, target_is_directory=True)
    except OSError as e:
        # WinError 1314 is the missing-privilege error. Other Windows
        # failures (a full disk, a bad path) are not fixed by Developer
        # Mode, so let those raise with their own error intact.
        if os.name != "nt" or getattr(e, "winerror", None) != 1314:
            raise
        sys.exit(
            f"Could not create the link {dest} -> {target}: {e}\n"
            "On Windows, creating symbolic links needs Developer Mode "
            "(Settings > System > For developers > Developer Mode) or an "
            "administrator terminal. Switch one of those on and run this "
            "again. Links already created are fine to leave in place."
        )


def link_agents():
    dest = ROOT / ".claude" / "agents"
    if not AGENTS.is_dir():
        return
    if dest.is_symlink():
        if os.readlink(dest) == "../agents":
            return
        dest.unlink()
    elif dest.exists():
        sys.exit(f"{dest} exists and is not a link. Move it, then run again.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    make_link(dest, "../agents")


def link(names):
    for base in LINK_DIRS:
        base.mkdir(parents=True, exist_ok=True)
        for old in base.iterdir():
            if old.is_symlink() and old.name not in names:
                old.unlink()
        for n in names:
            dest = base / n
            target = os.path.relpath(SKILLS / n, base)
            if dest.is_symlink():
                if os.readlink(dest) == target:
                    continue
                dest.unlink()
            elif dest.exists():
                sys.exit(f"{dest} exists and is not a link. Move it, then run again.")
            make_link(dest, target)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--link", action="store_true", help="refresh .claude/skills and .agents/skills")
    a = p.parse_args()
    names, errors = check()
    agents, agent_errors = check_agents(set(names))
    errors += agent_errors
    if errors:
        sys.exit("\n".join(errors))
    if a.link:
        link(names)
        link_agents()
    print(f"{len(names)} skills and {len(agents)} agents valid" + (", links refreshed" if a.link else ""))


if __name__ == "__main__":
    main()
