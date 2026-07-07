#!/usr/bin/env python3
"""Import a subset of the agent roster into your project.

Instead of adopting all 131 agents at once, answer a few questions about
what you're building and which business functions you want help with, and
this script copies just the matching agents from this repo's
.claude/agents/ into your project's .claude/agents/.

Interactive (recommended):
  python3 scripts/import_agents.py --dest ~/my-project

Non-interactive:
  python3 scripts/import_agents.py --list
  python3 scripts/import_agents.py --all --dest ~/my-project
  python3 scripts/import_agents.py --categories mobile,qa --dest ~/my-project
  python3 scripts/import_agents.py --agents ios-engineer,aso-specialist --dest ~/my-project

Existing files at the destination are never overwritten unless --force is
given; --dry-run shows what would be copied without writing anything.
"""
import argparse
import difflib
import os
import shutil
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENTS_DIR = os.path.join(REPO, ".claude", "agents")

CATEGORY_TITLES = {
    "customer": "Customer Success & Support",
    "data": "Data & Analytics",
    "design": "Design",
    "devops": "DevOps & Infrastructure",
    "docs": "Documentation & Knowledge",
    "engineering": "Engineering",
    "executive": "Executive Leadership",
    "finance": "Finance",
    "game-art": "Game Art & Audio",
    "game-design": "Game Design",
    "game-engineering": "Game Engineering",
    "game-production": "Game Production & Live Ops",
    "game-qa": "Game QA & Testing",
    "hr": "People & HR",
    "legal": "Legal",
    "marketing": "Marketing & Growth",
    "mobile": "Mobile",
    "operations": "Operations & Program Management",
    "product": "Product",
    "qa": "Quality Assurance",
    "sales": "Sales",
    "security": "Security & Compliance",
}

# Question 1: what are you building? (multi-select)
BUILD_OPTIONS = [
    ("Web / backend / SaaS product", ["engineering", "qa", "devops"]),
    ("Mobile apps", ["mobile", "qa"]),
    ("Games", ["game-design", "game-engineering", "game-qa", "game-art",
               "game-production"]),
    ("Data / analytics / ML products", ["data"]),
]

# Follow-up yes/no questions mapping to the non-build categories.
YES_NO_QUESTIONS = [
    ("Product & design agents (PM, UX, user research)?",
     ["product", "design"]),
    ("Go-to-market agents (marketing, sales, customer success & support)?",
     ["marketing", "sales", "customer"]),
    ("Business-operations agents (finance, legal, HR, ops & program management)?",
     ["finance", "legal", "hr", "operations"]),
    ("Executive advisors (CEO/CTO/CFO-level strategy)?",
     ["executive"]),
    ("Security & compliance agents?",
     ["security"]),
    ("Documentation & knowledge agents (tech writing, changelogs, KB)?",
     ["docs"]),
]


def title(cat):
    return CATEGORY_TITLES.get(cat, cat.replace("-", " ").title())


def discover_roster():
    """Return {category: [agent-name, ...]} from the repo's agents dir."""
    if not os.path.isdir(AGENTS_DIR):
        sys.exit(f"error: agents directory not found: {AGENTS_DIR}")
    roster = {}
    for cat in sorted(os.listdir(AGENTS_DIR)):
        cat_dir = os.path.join(AGENTS_DIR, cat)
        if not os.path.isdir(cat_dir):
            continue
        agents = sorted(os.path.splitext(n)[0] for n in os.listdir(cat_dir)
                        if n.endswith(".md"))
        if agents:
            roster[cat] = agents
    if not roster:
        sys.exit(f"error: no agents found under {AGENTS_DIR}")
    return roster


def ask(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        sys.exit("\naborted: no more input")
    except KeyboardInterrupt:
        sys.exit("\naborted")


def ask_yes_no(prompt, default=False):
    suffix = " [Y/n] " if default else " [y/N] "
    while True:
        answer = ask(prompt + suffix).lower()
        if not answer:
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  please answer y or n")


def ask_build_options():
    """Multi-select over BUILD_OPTIONS; returns the chosen categories."""
    print("What are you building? (comma-separated numbers, or press Enter to skip)")
    for i, (label, cats) in enumerate(BUILD_OPTIONS, start=1):
        names = ", ".join(title(c) for c in cats)
        print(f"  {i}. {label}  ({names})")
    while True:
        answer = ask("> ")
        if not answer:
            return []
        picks = [p.strip() for p in answer.replace(",", " ").split()]
        if all(p.isdigit() and 1 <= int(p) <= len(BUILD_OPTIONS) for p in picks):
            chosen = []
            for p in picks:
                for cat in BUILD_OPTIONS[int(p) - 1][1]:
                    if cat not in chosen:
                        chosen.append(cat)
            return chosen
        print(f"  please enter numbers between 1 and {len(BUILD_OPTIONS)}")


def interactive_select(roster):
    """Run the questionnaire; return the selected categories in order."""
    print(f"This roster has {sum(len(a) for a in roster.values())} agents "
          f"in {len(roster)} categories. Answer a few questions to import "
          f"just what you need.\n")
    selected = ask_build_options()
    print()
    for question, cats in YES_NO_QUESTIONS:
        if ask_yes_no(question):
            for cat in cats:
                if cat not in selected:
                    selected.append(cat)
    return [c for c in selected if c in roster]


def resolve_agents(names, roster):
    """Map agent names to (category, name) pairs; exit on unknown names."""
    index = {agent: cat for cat, agents in roster.items() for agent in agents}
    picks, unknown = [], []
    for name in names:
        if name in index:
            picks.append((index[name], name))
        else:
            unknown.append(name)
    if unknown:
        for name in unknown:
            hint = difflib.get_close_matches(name, index, n=1)
            suggestion = f" (did you mean {hint[0]!r}?)" if hint else ""
            print(f"error: unknown agent {name!r}{suggestion}", file=sys.stderr)
        sys.exit(1)
    return picks


def list_roster(roster):
    total = sum(len(agents) for agents in roster.values())
    print(f"{total} agents in {len(roster)} categories:\n")
    for cat, agents in roster.items():
        print(f"{cat} — {title(cat)} ({len(agents)} agents)")
        for agent in agents:
            print(f"  {agent}")
        print()


def copy_agents(picks, dest, dry_run=False, force=False):
    """Copy (category, agent) picks into dest/.claude/agents/. Returns
    (copied, skipped) file counts."""
    dest_agents = os.path.join(dest, ".claude", "agents")
    copied, skipped = 0, 0
    for cat, agent in picks:
        src = os.path.join(AGENTS_DIR, cat, agent + ".md")
        dst_dir = os.path.join(dest_agents, cat)
        dst = os.path.join(dst_dir, agent + ".md")
        if os.path.exists(dst) and not force:
            skipped += 1
            continue
        if dry_run:
            print(f"  would copy {cat}/{agent}.md")
        else:
            os.makedirs(dst_dir, exist_ok=True)
            shutil.copy2(src, dst)
        copied += 1
    return copied, skipped


def main():
    parser = argparse.ArgumentParser(
        description="Import a subset of the agent roster into a project.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="With no selection flags, runs an interactive questionnaire.")
    parser.add_argument("--dest", default=os.getcwd(),
                        help="project directory to import into (default: cwd)")
    parser.add_argument("--list", action="store_true",
                        help="list categories and agents, then exit")
    parser.add_argument("--all", action="store_true",
                        help="import every agent")
    parser.add_argument("--categories",
                        help="comma-separated category names to import")
    parser.add_argument("--agents",
                        help="comma-separated agent names to import")
    parser.add_argument("--dry-run", action="store_true",
                        help="show what would be copied without writing")
    parser.add_argument("--force", action="store_true",
                        help="overwrite files that already exist at the destination")
    args = parser.parse_args()

    roster = discover_roster()
    if args.list:
        list_roster(roster)
        return

    dest = os.path.abspath(args.dest)
    if os.path.realpath(dest) == os.path.realpath(REPO):
        sys.exit("error: destination is this roster repo itself; "
                 "pass --dest <your-project>")
    if not os.path.isdir(dest):
        sys.exit(f"error: destination directory does not exist: {dest}")

    picks = []
    if args.all:
        picks = [(cat, agent) for cat, agents in roster.items()
                 for agent in agents]
    elif args.agents:
        names = [n.strip() for n in args.agents.split(",") if n.strip()]
        picks = resolve_agents(names, roster)
    elif args.categories:
        cats = [c.strip() for c in args.categories.split(",") if c.strip()]
        unknown = [c for c in cats if c not in roster]
        if unknown:
            sys.exit(f"error: unknown categories: {', '.join(unknown)} "
                     f"(run --list to see valid names)")
        picks = [(cat, agent) for cat in cats for agent in roster[cat]]
    else:
        selected = interactive_select(roster)
        if not selected:
            sys.exit("nothing selected; run again or use --all / --categories")
        print("\nSelected categories:")
        for cat in selected:
            print(f"  {cat} — {title(cat)} ({len(roster[cat])} agents)")
        count = sum(len(roster[c]) for c in selected)
        if not ask_yes_no(f"\nImport {count} agents into {dest}?", default=True):
            sys.exit("aborted: nothing imported")
        picks = [(cat, agent) for cat in selected for agent in roster[cat]]

    copied, skipped = copy_agents(picks, dest, args.dry_run, args.force)
    verb = "would import" if args.dry_run else "imported"
    summary = f"{verb} {copied} agents into {os.path.join(dest, '.claude', 'agents')}"
    if skipped:
        summary += f" ({skipped} already existed; use --force to overwrite)"
    print(summary)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        # stdout was closed early (e.g. piped through `head`); exit quietly.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        sys.exit(0)
