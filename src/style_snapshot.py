import argparse
import csv
import hashlib
import io
import json
import re
from datetime import date, timedelta
from decimal import Decimal, localcontext
from pathlib import Path
from typing import TypedDict


RETURN_COLUMNS = (
    "SMALL LoBM",
    "ME1 BM2",
    "SMALL HiBM",
    "BIG LoBM",
    "ME2 BM2",
    "BIG HiBM",
)
PORTFOLIOS = {
    "small": ("SMALL LoBM", "SMALL HiBM"),
    "big": ("BIG LoBM", "BIG HiBM"),
}


class Observation(TypedDict):
    month: str
    csv_line: int
    values: dict[str, str]
    spreads: dict[str, str]


class EvidencePacket(TypedDict):
    schema_version: str
    source: dict[str, str]
    requested_month: str
    previous_month: str
    observations: list[Observation]
    spread_changes: dict[str, str]
    limitations: list[str]


def read_month(value: str) -> date:
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}", value):
        raise ValueError(f"invalid observation month {value!r}: expected YYYY-MM")
    try:
        return date.fromisoformat(f"{value}-01")
    except ValueError as exc:
        raise ValueError(f"invalid calendar month: {value!r}") from exc


def read_return(value: str, month: str, column: str, line: int) -> Decimal:
    if not re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", value.strip()):
        raise ValueError(f"CSV line {line}, {month}, {column}: expected a decimal return")
    return Decimal(value.strip())


def subtract_exact(left: Decimal, right: Decimal) -> Decimal:
    with localcontext() as context:
        context.prec = len(format(left, "f")) + len(format(right, "f")) + 1
        return left - right


def snapshot(source: Path, month: str) -> EvidencePacket:
    requested = read_month(month)
    if requested == date.min:
        raise ValueError("requested month has no preceding month in the supported calendar")
    previous = (requested - timedelta(days=1)).isoformat()[:7]
    periods = (previous, month)
    raw = source.read_bytes()
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    headers = next(reader, None)
    if not headers or any(not header.strip() for header in headers):
        raise ValueError("CSV must start with nonempty column names")
    if len(set(headers)) != len(headers):
        raise ValueError("CSV column names must be unique")
    missing_columns = [column for column in ("Date", *RETURN_COLUMNS) if column not in headers]
    if missing_columns:
        raise ValueError(f"missing required CSV column(s): {', '.join(missing_columns)}")
    indexes = {column: headers.index(column) for column in ("Date", *RETURN_COLUMNS)}
    seen: set[str] = set()
    observations: dict[str, Observation] = {}
    while True:
        line = reader.line_num + 1
        row = next(reader, None)
        if row is None:
            break
        if not row or (len(row) == 1 and not row[0].strip()):
            continue
        if len(row) != len(headers):
            raise ValueError(f"CSV line {line}: expected {len(headers)} fields, found {len(row)}")
        row_month = row[indexes["Date"]]
        read_month(row_month)
        if row_month in seen:
            raise ValueError(f"CSV line {line}: duplicate observation month {row_month}")
        seen.add(row_month)
        if row_month not in periods:
            continue
        values = {
            column: read_return(row[indexes[column]], row_month, column, line)
            for column in RETURN_COLUMNS
        }
        observations[row_month] = {
            "month": row_month,
            "csv_line": line,
            "values": {column: format(value, "f") for column, value in values.items()},
            "spreads": {
                size: format(subtract_exact(values[high], values[low]), "f")
                for size, (low, high) in PORTFOLIOS.items()
            },
        }
    missing_months = [period for period in periods if period not in observations]
    if missing_months:
        raise ValueError(f"missing observation month(s): {', '.join(missing_months)}")
    return {
        "schema_version": "1.0",
        "source": {"file": source.name, "sha256": hashlib.sha256(raw).hexdigest()},
        "requested_month": month,
        "previous_month": previous,
        "observations": [observations[period] for period in periods],
        "spread_changes": {
            size: format(
                subtract_exact(
                    Decimal(observations[month]["spreads"][size]),
                    Decimal(observations[previous]["spreads"][size]),
                ),
                "f",
            )
            for size in PORTFOLIOS
        },
        "limitations": [
            "Values and spread differences remain in original source units; units are undeclared.",
            "Observation months do not establish publication time or point-in-time availability.",
            "High/low book-to-market are style proxies, not valuations or a replicated factor.",
            "Only the requested and previous months enter calculations; the digest binds the full file.",
            "Historical or synthetic evidence is not a forecast or a trade instruction.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate a verifiable monthly style-spread packet.")
    parser.add_argument("source", type=Path)
    parser.add_argument("month", help="Observation month in YYYY-MM format")
    args = parser.parse_args()
    try:
        evidence = snapshot(args.source, args.month)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(evidence, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
