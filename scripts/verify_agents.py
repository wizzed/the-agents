#!/usr/bin/env python3
"""Verify every agent definition under .claude/agents/.

Checks, per file:
  - YAML frontmatter is present and parseable (strict key: value lines)
  - required fields exist: name, description, tools, model
  - name matches the filename and is unique across the roster
  - name is a valid identifier (lowercase letters, digits, hyphens)
  - model is one of: haiku, sonnet, opus
  - every declared tool is a known Claude Code tool
  - description is substantive (>= 80 chars) so automatic delegation can route on it
  - description contains no ': ' sequence, which would break strict-YAML loaders
  - system prompt body is substantive (>= 400 chars) and contains the expected sections

Roster-level checks:
  - README.md links every agent exactly once and lists no phantom agents
  - README's advertised roster count matches reality
  - every README roster row's link path, model, and description match the agent file

Exits 0 with a summary on success, 1 with per-file errors otherwise.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENTS_DIR = os.path.join(REPO, ".claude", "agents")
README = os.path.join(REPO, "README.md")

KNOWN_TOOLS = {
    "Read", "Grep", "Glob", "Write", "Edit", "Bash", "WebSearch", "WebFetch",
    "NotebookEdit", "Agent", "TodoWrite",
}
VALID_MODELS = {"haiku", "sonnet", "opus"}
REQUIRED_FIELDS = ("name", "description", "tools", "model")
REQUIRED_SECTIONS = ("## Responsibilities", "## How you work",
                     "## Output standards", "## Boundaries")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text, errors):
    if not text.startswith("---\n"):
        errors.append("missing frontmatter opening '---'")
        return {}, ""
    end = text.find("\n---\n", 4)
    if end == -1:
        errors.append("missing frontmatter closing '---'")
        return {}, ""
    fm, body = {}, text[end + 5:]
    for i, line in enumerate(text[4:end].splitlines(), start=2):
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.+)$", line)
        if not m:
            errors.append(f"frontmatter line {i} is not 'key: value': {line!r}")
            continue
        key, value = m.group(1), m.group(2).strip()
        if key in fm:
            errors.append(f"duplicate frontmatter key: {key}")
        fm[key] = value
    return fm, body


def verify_file(path):
    errors = []
    with open(path, encoding="utf-8") as f:
        text = f.read()
    fm, body = parse_frontmatter(text, errors)

    for field in REQUIRED_FIELDS:
        if not fm.get(field):
            errors.append(f"missing required field: {field}")

    name = fm.get("name", "")
    stem = os.path.splitext(os.path.basename(path))[0]
    if name and name != stem:
        errors.append(f"name {name!r} does not match filename {stem!r}")
    if name and not NAME_RE.match(name):
        errors.append(f"name {name!r} is not lowercase-hyphenated")

    if fm.get("model") and fm["model"] not in VALID_MODELS:
        errors.append(f"invalid model {fm['model']!r} (expected one of {sorted(VALID_MODELS)})")

    if fm.get("tools"):
        tools = [t.strip() for t in fm["tools"].split(",")]
        if len(tools) != len(set(tools)):
            errors.append("duplicate tools in tools list")
        for t in tools:
            if t not in KNOWN_TOOLS:
                errors.append(f"unknown tool {t!r}")

    if len(fm.get("description", "")) < 80:
        errors.append("description too short (< 80 chars) for reliable delegation")
    if ": " in fm.get("description", ""):
        errors.append("description contains ': ' — invalid as an unquoted YAML "
                      "scalar; rephrase without the colon")

    if len(body.strip()) < 400:
        errors.append("system prompt body too short (< 400 chars)")
    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"missing section: {section!r}")

    return name, fm, errors


def main():
    files = []
    for root, _dirs, names in os.walk(AGENTS_DIR):
        files.extend(os.path.join(root, n) for n in sorted(names) if n.endswith(".md"))
    if not files:
        print(f"FAIL: no agent files found under {AGENTS_DIR}")
        return 1

    failures = 0
    seen = {}
    frontmatter = {}
    for path in sorted(files):
        rel = os.path.relpath(path, REPO)
        name, fm, errors = verify_file(path)
        if name:
            if name in seen:
                errors.append(f"duplicate agent name (also in {seen[name]})")
            else:
                seen[name] = rel
                frontmatter[name] = fm
        if errors:
            failures += 1
            print(f"FAIL {rel}")
            for e in errors:
                print(f"  - {e}")

    # Roster-level: README must list every agent, and only real agents.
    readme_errors = []
    if os.path.exists(README):
        with open(README, encoding="utf-8") as f:
            readme = f.read()
        linked = set(re.findall(r"\[`([a-z0-9-]+)`\]\(\.claude/agents/[^)]+\.md\)", readme))
        missing = sorted(set(seen) - linked)
        phantom = sorted(linked - set(seen))
        if missing:
            readme_errors.append(f"README is missing agents: {', '.join(missing)}")
        if phantom:
            readme_errors.append(f"README lists nonexistent agents: {', '.join(phantom)}")
        m = re.search(r"\*\*(\d+) specialized AI agents\*\*", readme)
        if m and int(m.group(1)) != len(seen):
            readme_errors.append(
                f"README claims {m.group(1)} agents but roster has {len(seen)}")
        # Every roster-table row must mirror the agent file it links to.
        row_re = re.compile(
            r"^\| \[`([a-z0-9-]+)`\]\(([^)]+)\) \| (\w+) \| (.*?) \|$",
            re.MULTILINE)
        for row_name, row_path, row_model, row_desc in row_re.findall(readme):
            fm = frontmatter.get(row_name)
            if fm is None:
                continue  # phantom rows are reported above
            if row_path != seen[row_name]:
                readme_errors.append(
                    f"README row for {row_name} links {row_path}, "
                    f"file is at {seen[row_name]}")
            if row_model != fm.get("model"):
                readme_errors.append(
                    f"README row for {row_name} says model {row_model}, "
                    f"file says {fm.get('model')}")
            if row_desc != fm.get("description"):
                readme_errors.append(
                    f"README row for {row_name} has a stale description "
                    f"(does not match the agent file)")
    else:
        readme_errors.append("README.md not found")

    for e in readme_errors:
        print(f"FAIL README.md\n  - {e}")

    if failures or readme_errors:
        print(f"\n{failures} of {len(files)} agent files failed verification"
              f"{'; README inconsistent' if readme_errors else ''}.")
        return 1

    print(f"OK: {len(files)} agent files verified "
          f"({len(seen)} unique agents, all listed in README.md).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
