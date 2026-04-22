#!/usr/bin/env python3
"""Build a hotel tax-rule batch import workbook from a Nova detail export."""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


DATE_FORMATS = (
    "%Y-%m-%d",
    "%Y/%m/%d",
    "%Y-%m-%d %H:%M:%S",
    "%Y/%m/%d %H:%M:%S",
)

REQUIRED_RULE_KEYS = (
    "tax_id",
    "currency",
    "calculation_method_id",
    "amount",
    "check_in",
    "check_out",
)

HEADER_ALIASES = {
    "mother_hotel": {
        "母酒店id",
        "masterhotelid",
        "motherhotelid",
        "parenthotelid",
    },
    "star": {
        "star",
        "星级",
        "酒店星级",
    },
    "standard": {
        "isstandardaa",
        "是否非标",
        "是否标准酒店",
    },
}


@dataclass(frozen=True)
class HotelRecord:
    mother_hotel_id: str
    star: int
    non_standard: bool


def normalize_text(value: Any) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).strip().lower()
    return re.sub(r"[\s_\-()（）\[\]【】:/\\]+", "", text)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a batch import workbook from Nova detail export."
    )
    parser.add_argument("--detail", help="Downloaded dashboard detail file (.xlsx or .csv)")
    parser.add_argument("--template", help="Import template workbook (.xlsx)")
    parser.add_argument("--rules-json", help="JSON file containing tax rule mappings")
    parser.add_argument("--output", help="Output workbook path (.xlsx)")
    parser.add_argument("--sheet-name", default="导入模板", help="Target sheet in the template")
    parser.add_argument("--mother-hotel-column", help="Explicit mother hotel ID column header")
    parser.add_argument("--star-column", help="Explicit star column header")
    parser.add_argument("--standard-column", help="Explicit standard/non-standard column header")
    parser.add_argument(
        "--list-headers",
        action="store_true",
        help="Print detected detail headers and exit",
    )
    return parser.parse_args()


def require_args(args: argparse.Namespace) -> None:
    if args.list_headers:
        if not args.detail:
            raise SystemExit("--detail is required with --list-headers")
        return

    missing = [
        name
        for name in ("detail", "template", "rules_json", "output")
        if getattr(args, name) is None
    ]
    if missing:
        raise SystemExit(f"Missing required arguments: {', '.join('--' + x.replace('_', '-') for x in missing)}")


def load_tabular_rows(path: Path) -> tuple[list[str], list[dict[str, Any]]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return load_csv_rows(path)
    if suffix == ".xlsx":
        return load_xlsx_rows(path)
    raise SystemExit(f"Unsupported detail file type: {path.suffix}")


def load_csv_rows(path: Path) -> tuple[list[str], list[dict[str, Any]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        rows = [dict(row) for row in reader]
    return headers, rows


def load_xlsx_rows(path: Path) -> tuple[list[str], list[dict[str, Any]]]:
    workbook = load_workbook(path, read_only=True, data_only=True)
    sheet = workbook[workbook.sheetnames[0]]
    iterator = sheet.iter_rows(values_only=True)
    try:
        raw_headers = next(iterator)
    except StopIteration as exc:
        raise SystemExit(f"Detail workbook is empty: {path}") from exc

    headers = [str(value).strip() if value is not None else "" for value in raw_headers]
    rows: list[dict[str, Any]] = []
    for values in iterator:
        if not values or all(value in (None, "") for value in values):
            continue
        row: dict[str, Any] = {}
        for index, header in enumerate(headers):
            if not header:
                continue
            row[header] = values[index] if index < len(values) else None
        rows.append(row)
    return headers, rows


def resolve_header(
    headers: list[str],
    explicit_name: str | None,
    alias_group: str,
    human_name: str,
) -> str:
    if explicit_name:
        if explicit_name not in headers:
            raise SystemExit(f"Explicit {human_name} column not found: {explicit_name}")
        return explicit_name

    alias_set = HEADER_ALIASES[alias_group]
    normalized = {normalize_text(header): header for header in headers if header}
    matches = [normalized[key] for key in normalized if key in alias_set]

    if not matches:
        raise SystemExit(
            f"Could not detect the {human_name} column. Use --list-headers and pass --{alias_group.replace('_', '-')}-column."
        )

    if len(matches) > 1:
        raise SystemExit(
            f"Detected multiple possible {human_name} columns: {matches}. Pass an explicit column name."
        )
    return matches[0]


def normalize_hotel_id(value: Any) -> str:
    if value is None or str(value).strip() == "":
        raise SystemExit("Encountered a row with empty mother hotel ID.")
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def parse_star(value: Any, fallback_star: int) -> int:
    if value is None or str(value).strip() == "":
        return fallback_star
    if isinstance(value, (int, float)):
        return int(value)

    text = str(value).strip()
    match = re.search(r"(\d+)", text)
    if match:
        return int(match.group(1))
    if text.lower() in {"无星", "未评级", "unrated", "na", "n/a"}:
        return fallback_star
    return fallback_star


def parse_non_standard(value: Any) -> bool:
    if value is None:
        return False
    text = unicodedata.normalize("NFKC", str(value)).strip().lower()
    if text == "":
        return False
    if "aa" in text:
        return True
    if text in {"true", "t", "1", "y", "yes", "是", "非标"}:
        return True
    if text in {"false", "f", "0", "n", "no", "否", "标准"}:
        return False
    return False


def parse_date(value: Any, field_name: str) -> str:
    if value in (None, ""):
        return ""
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d")

    text = str(value).strip()
    for pattern in DATE_FORMATS:
        try:
            return datetime.strptime(text, pattern).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise SystemExit(f"Invalid {field_name} date: {value}")


def load_rules(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    if "rules" not in data or not isinstance(data["rules"], list) or not data["rules"]:
        raise SystemExit("rules-json must contain a non-empty 'rules' list.")

    data.setdefault("fallback_star", 1)
    data.setdefault("include_non_standard", True)
    data.setdefault("template_defaults", {})

    validated_rules = []
    for index, rule in enumerate(data["rules"], start=1):
        missing = [key for key in REQUIRED_RULE_KEYS if key not in rule]
        if missing:
            raise SystemExit(f"Rule {index} is missing keys: {missing}")

        stars = rule.get("stars", [])
        if isinstance(stars, int):
            stars = [stars]
        if not stars:
            raise SystemExit(f"Rule {index} must contain at least one star in 'stars'.")

        validated_rules.append(
            {
                "stars": [int(star) for star in stars],
                "non_standard": bool(rule.get("non_standard", False)),
                "tax_id": rule["tax_id"],
                "currency": rule["currency"],
                "calculation_method_id": rule["calculation_method_id"],
                "amount": rule["amount"],
                "check_in": parse_date(rule["check_in"], f"rule {index} check_in"),
                "check_out": parse_date(rule["check_out"], f"rule {index} check_out"),
            }
        )

    data["rules"] = validated_rules
    return data


def deduplicate_hotels(
    rows: list[dict[str, Any]],
    mother_hotel_column: str,
    star_column: str,
    standard_column: str,
    fallback_star: int,
) -> list[HotelRecord]:
    records: dict[str, HotelRecord] = {}
    for row in rows:
        hotel = HotelRecord(
            mother_hotel_id=normalize_hotel_id(row.get(mother_hotel_column)),
            star=parse_star(row.get(star_column), fallback_star),
            non_standard=parse_non_standard(row.get(standard_column)),
        )
        current = records.get(hotel.mother_hotel_id)
        if current and current != hotel:
            raise SystemExit(
                f"Conflicting values found for mother hotel {hotel.mother_hotel_id}: {current} vs {hotel}"
            )
        records[hotel.mother_hotel_id] = hotel
    return sorted(records.values(), key=lambda record: int(record.mother_hotel_id))


def build_output_row(headers: list[str], hotel: HotelRecord, rule: dict[str, Any], defaults: dict[str, Any]) -> list[Any]:
    value_map = {header: "" for header in headers}
    value_map.update(defaults)
    value_map["母酒店ID"] = hotel.mother_hotel_id
    value_map["税费ID"] = rule["tax_id"]
    value_map["税费币种"] = rule["currency"]
    value_map["计算方式ID"] = rule["calculation_method_id"]
    value_map["金额/值"] = rule["amount"]
    value_map["入住日期"] = rule["check_in"]
    value_map["离店日期"] = rule["check_out"]
    return [value_map.get(header, "") for header in headers]


def save_output(template: Path, output: Path, sheet_name: str, rows: list[list[Any]]) -> None:
    if output.resolve() == template.resolve():
        raise SystemExit("Output path must not overwrite the source template.")
    if output.exists():
        raise SystemExit(f"Output file already exists: {output}")

    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(template, output)
    workbook = load_workbook(output)
    if sheet_name not in workbook.sheetnames:
        raise SystemExit(f"Template sheet not found: {sheet_name}")
    sheet = workbook[sheet_name]

    for row in rows:
        sheet.append(row)

    workbook.save(output)


def main() -> int:
    args = parse_args()
    require_args(args)

    detail_path = Path(args.detail) if args.detail else None
    headers, rows = load_tabular_rows(detail_path)
    if args.list_headers:
        for header in headers:
            print(header)
        return 0

    template_path = Path(args.template)
    rules_path = Path(args.rules_json)
    output_path = Path(args.output)

    rules = load_rules(rules_path)
    mother_hotel_column = resolve_header(
        headers, args.mother_hotel_column, "mother_hotel", "mother hotel ID"
    )
    star_column = resolve_header(headers, args.star_column, "star", "star")
    standard_column = resolve_header(
        headers, args.standard_column, "standard", "standard/non-standard"
    )

    hotels = deduplicate_hotels(
        rows,
        mother_hotel_column=mother_hotel_column,
        star_column=star_column,
        standard_column=standard_column,
        fallback_star=int(rules["fallback_star"]),
    )

    workbook = load_workbook(template_path, read_only=True, data_only=True)
    if args.sheet_name not in workbook.sheetnames:
        raise SystemExit(f"Template sheet not found: {args.sheet_name}")
    template_headers = [cell.value for cell in workbook[args.sheet_name][1]]
    workbook.close()

    output_rows: list[list[Any]] = []
    skipped_non_standard = 0
    unmatched: list[HotelRecord] = []

    for hotel in hotels:
        if hotel.non_standard and not rules["include_non_standard"]:
            skipped_non_standard += 1
            continue

        matching_rules = [
            rule
            for rule in rules["rules"]
            if hotel.star in rule["stars"] and hotel.non_standard == rule["non_standard"]
        ]
        if not matching_rules:
            unmatched.append(hotel)
            continue

        for rule in matching_rules:
            output_rows.append(
                build_output_row(
                    template_headers,
                    hotel,
                    rule,
                    defaults=rules["template_defaults"],
                )
            )

    if unmatched:
        sample = ", ".join(record.mother_hotel_id for record in unmatched[:10])
        raise SystemExit(
            f"No matching rules found for {len(unmatched)} hotel(s): {sample}"
        )

    save_output(template_path, output_path, args.sheet_name, output_rows)

    print(f"detail_file={detail_path}")
    print(f"output_file={output_path}")
    print(f"unique_hotels={len(hotels)}")
    print(f"rows_written={len(output_rows)}")
    print(f"skipped_non_standard={skipped_non_standard}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
