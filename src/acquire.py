import argparse
import csv
import hashlib
import io
import json
import re
import sys
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

from style_snapshot import read_month


URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/6_Portfolios_2x3_CSV.zip"
COLUMNS = ("Date", "SMALL LoBM", "ME1 BM2", "SMALL HiBM", "BIG LoBM", "ME2 BM2", "BIG HiBM")


def normalize(raw: bytes) -> tuple[str, str]:
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        entries = [entry for entry in archive.infolist() if entry.filename.lower().endswith(".csv")]
        if len(entries) != 1 or entries[0].file_size > 20_000_000:
            raise ValueError("provider archive must contain one bounded CSV")
        text = archive.read(entries[0]).decode("utf-8-sig")
    section = text.split("Average Value Weighted Returns -- Monthly", 1)
    if len(section) != 2:
        raise ValueError("provider monthly value-weighted table is missing")
    rows = csv.reader(io.StringIO(section[1].lstrip()), strict=True)
    header = next(rows, None)
    if header is None or len(header) != 7 or tuple(header[1:]) != COLUMNS[1:]:
        raise ValueError("provider column contract changed")
    target = io.StringIO(newline="")
    writer = csv.writer(target, lineterminator="\n")
    writer.writerow(COLUMNS)
    latest = ""
    for row in rows:
        if not row or all(not field.strip() for field in row):
            break
        if not re.fullmatch(r"[0-9]{6}", row[0].strip()):
            raise ValueError("provider monthly row has an invalid observation month")
        if len(row) != 7:
            raise ValueError("provider monthly row has an unexpected width")
        period = row[0].strip()
        month = period[:4] + "-" + period[4:]
        read_month(month)
        if latest and month <= latest:
            raise ValueError("provider monthly observations must be unique and increasing")
        latest = month
        writer.writerow([latest, *(value.strip() for value in row[1:])])
    if not latest:
        raise ValueError("provider returned no monthly observations")
    return target.getvalue(), latest


def main() -> None:
    parser = argparse.ArgumentParser(description="Acquire Tiltwise's approved six-sleeve research source")
    parser.add_argument("destination", type=Path)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    try:
        if args.destination.exists():
            raise ValueError("destination already exists; preserve immutable source snapshots")
        if args.archive:
            raw = args.archive.read_bytes()
        else:
            request = urllib.request.Request(URL, headers={"User-Agent": "Tiltwise-Research/1.0"})
            with urllib.request.urlopen(request, timeout=45) as response:
                raw = response.read(20_000_001)
        if len(raw) > 20_000_000:
            raise ValueError("provider download exceeded the source size limit")
        normalized, latest = normalize(raw)
        args.destination.mkdir(parents=True)
        (args.destination / "provider.zip").write_bytes(raw)
        (args.destination / "returns.csv").write_text(normalized, encoding="utf-8", newline="\n")
        manifest = {
            "label": "Kenneth R. French Data Library: six portfolios formed on size and book-to-market",
            "url": URL, "retrieved_at": datetime.now(timezone.utc).isoformat(), "units": "percent",
            "table": "Average Value Weighted Returns -- Monthly", "latest_month": latest,
            "archive_sha256": hashlib.sha256(raw).hexdigest(),
            "normalized_sha256": hashlib.sha256(normalized.encode()).hexdigest(),
            "transformation": "First value-weighted monthly table only; YYYYMM to YYYY-MM; trim field whitespace; LF CSV",
            "limitations": ["Provider observations may be revised; retrieval is not point-in-time publication evidence", "Style sleeves are not individual client holdings", "Missing tokens -99.99 and -999 must be rejected"],
        }
        (args.destination / "source.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, zipfile.BadZipFile, csv.Error) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        raise SystemExit(2) from exc
    print(json.dumps({"destination": str(args.destination.resolve()), "latest_month": latest, "manifest": manifest}, indent=2))


if __name__ == "__main__":
    main()
