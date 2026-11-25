#!/usr/bin/env python3
"""Validate TYPO3 SEO and social metadata lengths, order, and hygiene.

Checks all eight TYPO3 Page Properties metadata fields produced by the
`typo3-meta-info` skill against recommended minimum/maximum character lengths,
approximate desktop SERP pixel widths, keyword counts, and copy-paste hygiene.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class FieldSpec:
    canonical_key: str
    typo3_column: str
    label: str
    min_chars: int
    max_chars: int
    sweet_min: int
    sweet_max: int
    single_line: bool = True
    max_px: int | None = None
    px_scale: float = 1.0


FIELD_SPECS: tuple[FieldSpec, ...] = (
    FieldSpec(
        canonical_key="title_for_search_engines",
        typo3_column="seo_title",
        label="Title for search engines",
        min_chars=30,
        max_chars=60,
        sweet_min=50,
        sweet_max=60,
        single_line=True,
        max_px=600,
        px_scale=1.0,  # ~20px Google SERP title font
    ),
    FieldSpec(
        canonical_key="description_for_search_engines",
        typo3_column="description",
        label="Description for search engines",
        min_chars=120,
        max_chars=160,
        sweet_min=140,
        sweet_max=155,
        single_line=False,
        max_px=920,
        px_scale=0.70,  # ~14px Google SERP description font
    ),
    FieldSpec(
        canonical_key="open_graph_title",
        typo3_column="og_title",
        label="Open Graph Title (for Facebook)",
        min_chars=30,
        max_chars=65,
        sweet_min=40,
        sweet_max=60,
        single_line=True,
    ),
    FieldSpec(
        canonical_key="open_graph_description",
        typo3_column="og_description",
        label="Open Graph Description",
        min_chars=65,
        max_chars=200,
        sweet_min=110,
        sweet_max=160,
        single_line=False,
    ),
    FieldSpec(
        canonical_key="x_twitter_title",
        typo3_column="twitter_title",
        label="X / Twitter Title",
        min_chars=30,
        max_chars=65,
        sweet_min=40,
        sweet_max=60,
        single_line=True,
    ),
    FieldSpec(
        canonical_key="x_twitter_description",
        typo3_column="twitter_description",
        label="X / Twitter Description",
        min_chars=70,
        max_chars=160,
        sweet_min=120,
        sweet_max=155,
        single_line=False,
    ),
    FieldSpec(
        canonical_key="abstract",
        typo3_column="abstract",
        label="Abstract",
        min_chars=100,
        max_chars=250,
        sweet_min=140,
        sweet_max=200,
        single_line=False,
    ),
    FieldSpec(
        canonical_key="meta_keywords",
        typo3_column="keywords",
        label="Meta Keywords",
        min_chars=40,
        max_chars=255,
        sweet_min=40,
        sweet_max=180,
        single_line=True,
    ),
)

KEY_ALIAS_MAP: dict[str, str] = {}
for _spec in FIELD_SPECS:
    KEY_ALIAS_MAP[_spec.canonical_key.lower()] = _spec.canonical_key
    KEY_ALIAS_MAP[_spec.typo3_column.lower()] = _spec.canonical_key
    KEY_ALIAS_MAP[_spec.label.lower()] = _spec.canonical_key
KEY_ALIAS_MAP["open graph title"] = "open_graph_title"
KEY_ALIAS_MAP["twitter title"] = "x_twitter_title"
KEY_ALIAS_MAP["twitter description"] = "x_twitter_description"

KEYWORDS_MIN_COUNT = 5
KEYWORDS_MAX_COUNT = 8


def estimate_serp_px(text: str, scale: float = 1.0) -> int:
    """Estimate desktop SERP pixel width for Arial/Roboto-like proportional text."""
    total = 0.0
    for ch in text:
        if ch in "ilI1.,:;'|!jft()[]{} ":
            width = 5.5
        elif ch in "r-–/\\`\"":
            width = 6.8
        elif ch in "mwMW@%&":
            width = 15.2
        elif ch.isupper():
            width = 12.6
        elif ch.isdigit():
            width = 10.5
        elif ord(ch) > 0x2E80:
            # CJK full-width glyphs
            width = 18.0
        else:
            width = 9.6
        total += width * scale
    return round(total)


def check_hygiene(value: str, single_line: bool) -> list[str]:
    warnings: list[str] = []
    if value != value.strip():
        warnings.append("has leading or trailing whitespace")
    if len(value) >= 2 and (
        (value[0] == '"' and value[-1] == '"')
        or (value[0] == "'" and value[-1] == "'")
        or (value[0] == "“" and value[-1] == "”")
        or (value[0] == "„" and value[-1] == "“")
    ):
        warnings.append("wrapped in outer quotation marks (remove for copy-paste)")
    if single_line and ("\n" in value or "\r" in value):
        warnings.append("contains line breaks in a single-line field")
    return warnings


def validate_fields(
    raw_items: list[tuple[str, str]],
    site_suffix: str = "",
    check_order: bool = True,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    mapped: dict[str, str] = {}
    observed_order: list[str] = []

    for raw_key, raw_val in raw_items:
        norm = KEY_ALIAS_MAP.get(raw_key.strip().lower())
        if norm is None:
            warnings.append(f"Unrecognized extra field ignored: {raw_key!r}")
            continue
        if norm in mapped:
            errors.append(f"Duplicate field provided: {raw_key!r}")
            continue
        if not isinstance(raw_val, str):
            errors.append(f"Field {norm!r} must be a string")
            continue
        mapped[norm] = raw_val
        observed_order.append(norm)

    expected_order = [spec.canonical_key for spec in FIELD_SPECS]
    missing = [spec.label for spec in FIELD_SPECS if spec.canonical_key not in mapped]
    if missing:
        errors.append("Missing required fields: " + ", ".join(missing))

    if check_order and not missing and observed_order != expected_order:
        errors.append(
            "Fields are not in the exact required TYPO3 order. "
            "Expected: " + " -> ".join(spec.label for spec in FIELD_SPECS)
        )

    results: list[dict[str, Any]] = []
    for spec in FIELD_SPECS:
        if spec.canonical_key not in mapped:
            results.append(
                {
                    "field": spec.label,
                    "typo3_column": spec.typo3_column,
                    "status": "fail",
                    "chars": 0,
                    "issues": ["missing"],
                    "notes": [],
                }
            )
            continue

        value = mapped[spec.canonical_key]
        chars = len(value)
        field_errors: list[str] = []
        field_warnings: list[str] = []
        field_notes: list[str] = []

        for h_warn in check_hygiene(value, spec.single_line):
            field_warnings.append(h_warn)
            warnings.append(f"{spec.label}: {h_warn}")

        effective_text = value
        if spec.canonical_key == "title_for_search_engines" and site_suffix:
            effective_text = value + site_suffix
            combined_chars = len(effective_text)
            if chars < 15:
                field_errors.append(
                    f"too short ({chars} chars before site suffix; need at least 15)"
                )
            if combined_chars < spec.min_chars:
                field_errors.append(
                    f"combined title with suffix too short ({combined_chars} chars; min {spec.min_chars})"
                )
            elif combined_chars > spec.max_chars:
                field_errors.append(
                    f"combined title with suffix too long ({combined_chars} chars; max {spec.max_chars})"
                )
            elif combined_chars < spec.sweet_min or combined_chars > spec.sweet_max:
                field_warnings.append(
                    f"combined title ({combined_chars} chars) outside sweet spot ({spec.sweet_min}-{spec.sweet_max})"
                )
            field_notes.append(
                f"with suffix {site_suffix!r}: {combined_chars} chars"
            )
        else:
            if chars < spec.min_chars:
                field_errors.append(f"too short ({chars} chars; min {spec.min_chars})")
            elif chars > spec.max_chars:
                field_errors.append(f"too long ({chars} chars; max {spec.max_chars})")
            elif chars < spec.sweet_min or chars > spec.sweet_max:
                field_warnings.append(
                    f"within bounds ({spec.min_chars}-{spec.max_chars}), outside sweet spot ({spec.sweet_min}-{spec.sweet_max})"
                )

        est_px: int | None = None
        if spec.max_px is not None:
            est_px = estimate_serp_px(effective_text, spec.px_scale)
            if est_px > spec.max_px:
                msg = f"estimated desktop width ~{est_px}px exceeds ~{spec.max_px}px"
                field_warnings.append(msg)
                warnings.append(f"{spec.label}: {msg}")

        keyword_count: int | None = None
        if spec.canonical_key == "meta_keywords":
            if value.rstrip().endswith(","):
                field_errors.append("has trailing comma")
            raw_parts = [part.strip() for part in value.split(",")]
            parts = [part for part in raw_parts if part]
            if len(parts) != len(raw_parts):
                field_errors.append("contains empty comma-separated entry")
            keyword_count = len(parts)
            if keyword_count < KEYWORDS_MIN_COUNT or keyword_count > KEYWORDS_MAX_COUNT:
                field_errors.append(
                    f"keyword count is {keyword_count}; expected {KEYWORDS_MIN_COUNT}-{KEYWORDS_MAX_COUNT}"
                )
            seen: set[str] = set()
            dups: list[str] = []
            for part in parts:
                lower = part.casefold()
                if lower in seen:
                    dups.append(part)
                seen.add(lower)
            if dups:
                field_errors.append("duplicate keywords: " + ", ".join(dups))

        for err in field_errors:
            errors.append(f"{spec.label}: {err}")

        status = "fail" if field_errors else ("warn" if field_warnings else "pass")
        entry: dict[str, Any] = {
            "field": spec.label,
            "typo3_column": spec.typo3_column,
            "status": status,
            "chars": chars,
            "range": f"{spec.min_chars}-{spec.max_chars}",
            "issues": field_errors,
            "notes": field_notes + field_warnings,
        }
        if est_px is not None:
            entry["estimated_px"] = est_px
            entry["max_px"] = spec.max_px
        if keyword_count is not None:
            entry["keyword_count"] = keyword_count
        results.append(entry)

    return {
        "ok": len(errors) == 0,
        "site_suffix": site_suffix,
        "fields": results,
        "errors": errors,
        "warnings": warnings,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Validate TYPO3 SEO and social metadata lengths, exact field order, "
            "keyword count, and copy-paste hygiene."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 scripts/check_meta_lengths.py --file meta.json\n"
            "  cat meta.json | python3 scripts/check_meta_lengths.py --file - --site-suffix ' - Brand'\n"
            "  python3 scripts/check_meta_lengths.py --seo-title '...' --description '...' ...\n"
        ),
    )
    parser.add_argument(
        "--file",
        help="Path to a JSON object with the 8 metadata fields in order (use '-' for stdin).",
    )
    parser.add_argument(
        "--site-suffix",
        default="",
        help="Optional automatic TYPO3 site-name suffix appended to seo_title (e.g. ' - Acme').",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit structured JSON output instead of a human-readable summary.",
    )
    parser.add_argument("--seo-title", help="1. Title for search engines (seo_title)")
    parser.add_argument("--description", help="2. Description for search engines (description)")
    parser.add_argument("--og-title", help="3. Open Graph Title (for Facebook) (og_title)")
    parser.add_argument("--og-description", help="4. Open Graph Description (og_description)")
    parser.add_argument("--twitter-title", help="5. X / Twitter Title (twitter_title)")
    parser.add_argument("--twitter-description", help="6. X / Twitter Description (twitter_description)")
    parser.add_argument("--abstract", help="7. Abstract (abstract)")
    parser.add_argument("--keywords", help="8. Meta Keywords (keywords)")
    return parser.parse_args(argv)


def load_items(args: argparse.Namespace) -> tuple[list[tuple[str, str]], bool]:
    flag_pairs = [
        ("seo_title", args.seo_title),
        ("description", args.description),
        ("og_title", args.og_title),
        ("og_description", args.og_description),
        ("twitter_title", args.twitter_title),
        ("twitter_description", args.twitter_description),
        ("abstract", args.abstract),
        ("keywords", args.keywords),
    ]
    provided_flags = [(k, v) for k, v in flag_pairs if v is not None]

    if args.file and provided_flags:
        raise ValueError("Provide either --file or individual field flags, not both.")

    if args.file:
        if args.file == "-":
            raw_text = sys.stdin.read()
        else:
            raw_text = Path(args.file).read_text(encoding="utf-8")
        pairs = json.loads(raw_text, object_pairs_hook=list)
        if not isinstance(pairs, list):
            raise ValueError("JSON input must be an object mapping field names to string values.")
        return [(str(k), v) for k, v in pairs], True

    if provided_flags:
        return provided_flags, False

    raise ValueError("No metadata provided. Pass --file <path|-> or field flags (see --help).")


def format_text_report(report: dict[str, Any]) -> str:
    lines: list[str] = []
    header = "PASS" if report["ok"] else "FAIL"
    lines.append(f"TYPO3 Meta Info Check: {header}")
    if report["site_suffix"]:
        lines.append(f"Site title suffix: {report['site_suffix']!r}")
    lines.append("")
    for item in report["fields"]:
        extras: list[str] = [f"{item['chars']} chars (target {item['range']})"]
        if "estimated_px" in item:
            extras.append(f"~{item['estimated_px']}/{item['max_px']}px")
        if "keyword_count" in item:
            extras.append(f"{item['keyword_count']} keywords")
        lines.append(
            f"[{item['status'].upper():4s}] {item['field']} ({item['typo3_column']}): "
            + ", ".join(extras)
        )
        for issue in item["issues"]:
            lines.append(f"       ERROR: {issue}")
        for note in item["notes"]:
            lines.append(f"       NOTE:  {note}")
    if report["errors"]:
        lines.append("")
        lines.append(f"Total errors: {len(report['errors'])}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        items, check_order = load_items(args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2

    report = validate_fields(items, site_suffix=args.site_suffix, check_order=check_order)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_text_report(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
