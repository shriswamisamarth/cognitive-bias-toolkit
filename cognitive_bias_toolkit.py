"""Cognitive Bias Toolkit: searchable dataset + CLI.

A curated starter set of well-known cognitive biases with marketing and
product implications. This is an open educational dataset; it is not any
company's proprietary research base.

Usage:
    python3 cognitive_bias_toolkit.py list
    python3 cognitive_bias_toolkit.py list --category social
    python3 cognitive_bias_toolkit.py search pricing
    python3 cognitive_bias_toolkit.py show anchoring
    python3 cognitive_bias_toolkit.py categories
"""

import argparse
import json
import os
import sys

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "biases.json")
REQUIRED_FIELDS = ("name", "slug", "category", "description", "marketing_implication")


def load_biases(path: str = DATA_PATH) -> list[dict]:
    with open(path, "r", encoding="utf-8") as fh:
        biases = json.load(fh)
    for entry in biases:
        missing = [f for f in REQUIRED_FIELDS if not entry.get(f)]
        if missing:
            raise ValueError(f"Bias entry {entry.get('name', '?')!r} missing fields: {missing}")
    return biases


def search_biases(biases: list[dict], query: str) -> list[dict]:
    needle = query.strip().lower()
    if not needle:
        return list(biases)
    return [
        b for b in biases
        if needle in " ".join(str(b[f]) for f in REQUIRED_FIELDS).lower()
    ]


def find_bias(biases: list[dict], slug_or_name: str) -> dict | None:
    needle = slug_or_name.strip().lower().replace(" ", "-")
    for bias in biases:
        if bias["slug"] == needle or bias["name"].lower() == slug_or_name.strip().lower():
            return bias
    return None


def _print_entry(bias: dict) -> None:
    print(f"{bias['name']}  [{bias['category']}]  ({bias['slug']})")
    print(f"  {bias['description']}")
    print(f"  Marketing: {bias['marketing_implication']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search a dataset of cognitive biases")
    sub = parser.add_subparsers(dest="command", required=True)
    list_cmd = sub.add_parser("list", help="List biases, optionally by category")
    list_cmd.add_argument("--category", default=None)
    list_cmd.add_argument("--json", action="store_true", help="Output JSON")
    search_cmd = sub.add_parser("search", help="Search names, descriptions, implications")
    search_cmd.add_argument("query", nargs="+")
    search_cmd.add_argument("--json", action="store_true", help="Output JSON")
    show_cmd = sub.add_parser("show", help="Show one bias by slug or name")
    show_cmd.add_argument("slug_or_name", nargs="+")
    show_cmd.add_argument("--json", action="store_true", help="Output JSON")
    sub.add_parser("categories", help="List categories with counts")

    args = parser.parse_args(argv)
    biases = load_biases()

    if args.command == "list":
        selected = [b for b in biases if not args.category or b["category"] == args.category]
        if args.json:
            print(json.dumps(selected, indent=2))
        else:
            for bias in selected:
                print(f"{bias['slug']:<28} {bias['name']} [{bias['category']}]")
            print(f"\n{len(selected)} biases")
    elif args.command == "search":
        results = search_biases(biases, " ".join(args.query))
        if args.json:
            print(json.dumps(results, indent=2))
        elif not results:
            print("No matches.")
        else:
            for bias in results:
                _print_entry(bias)
                print()
    elif args.command == "show":
        bias = find_bias(biases, " ".join(args.slug_or_name))
        if bias is None:
            print("Not found. Try: list, or search <word>.", file=sys.stderr)
            return 1
        if args.json:
            print(json.dumps(bias, indent=2))
        else:
            _print_entry(bias)
    elif args.command == "categories":
        counts: dict[str, int] = {}
        for bias in biases:
            counts[bias["category"]] = counts.get(bias["category"], 0) + 1
        for category in sorted(counts):
            print(f"{category:<20} {counts[category]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
