#!/usr/bin/env python3
"""Offline checks for the seven-column reading-habits example. Python 3.9+."""
import argparse
import csv
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples" / "synthetic"
HEADER = ["form_id", "format", "places", "enjoyment", "minutes", "club", "club_status"]
EXAMPLE = ["00123", "A", "A,C", "4", "", "", "REVIEW"]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check(rows, expected, final=False):
    require(expected > 0, "expected count must be positive")
    require(rows and rows[0] == HEADER, "unexpected header or field order")
    require(len(rows) - 1 == expected, "row count does not match intake")
    ids = set()
    unresolved = 0
    for number, row in enumerate(rows[1:], 2):
        def valid(ok, message):
            require(ok, f"Row {number} — {message}")

        valid(len(row) == len(HEADER), "wrong number of columns")
        key, fmt, places, score, minutes, club, status = row
        valid(isinstance(key, str) and re.fullmatch("[0-9]{5}", key), "ID must be five text digits")
        valid(key not in ids, "duplicate ID")
        ids.add(key)
        valid(fmt in ("A", "B"), "format outside A/B")
        choices = places.split(",")
        valid(set(choices) <= {"A", "B", "C"} and choices == sorted(set(choices)),
              "places must be unique codes in A,B,C order")
        valid(score in ("1", "2", "3", "4", "5"), "enjoyment outside 1–5")
        valid(minutes == "" or re.fullmatch("[0-9]+", minutes), "minutes must be blank or a whole number")
        if status == "REVIEW":
            valid(club == "", "unresolved choice already coded")
            unresolved += 1
        else:
            valid(status == "" and club in ("A", "B"), "expected A/B or a blank with REVIEW")
    require(not final or not unresolved, f"{unresolved} unresolved row(s) block final handover")
    return unresolved


def sheet(path, width):
    """Read only the bundled, fixed-layout single-sheet workbooks."""
    with ZipFile(path) as book:
        names = book.namelist()
        require(len([n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)]) == 1,
                "expected one worksheet")
        xml = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
        require(not xml.findall(".//{*}f"), "unexpected formula")
        strings = []
        if "xl/sharedStrings.xml" in names:
            strings = ["".join(node.itertext()) for node in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        result = []
        for idx, row in enumerate(xml.findall(".//{*}sheetData/{*}row"), 1):
            require(row.get("r") == str(idx), "unexpected row position")
            values = [""] * width
            seen = set()
            for cell in row.findall("{*}c"):
                ref = cell.get("r", "")
                require(re.fullmatch("[A-Z]" + str(idx), ref) and ref not in seen, "bad cell reference")
                seen.add(ref)
                col = ord(ref[0]) - ord("A")
                require(0 <= col < width, "unexpected column")
                kind = cell.get("t", "n")
                value = cell.findtext("{*}v", "")
                if kind == "s":
                    value = strings[int(value)]
                elif kind == "inlineStr":
                    value = "".join(cell.itertext())
                if path.name == "extracted-data.xlsx" and idx > 1:
                    if col == 0:
                        require(kind in ("str", "s", "inlineStr"), "form_id is stored as a number")
                    if col == 3:
                        require(kind == "n", "enjoyment must be numeric")
                values[col] = value
            result.append(values)
        return result


def example_rows():
    data = sheet(DEMO / "extracted-data.xlsx", 7)
    require(data == [HEADER, EXAMPLE], "synthetic answer key changed")
    with (DEMO / "extracted-data.csv").open(encoding="utf-8-sig", newline="") as f:
        require(data == list(csv.reader(f)), "CSV differs from workbook")
    book = sheet(DEMO / "codebook.xlsx", 5)
    with (ROOT / "templates" / "codebook.csv").open(encoding="utf-8-sig", newline="") as f:
        template = list(csv.reader(f))
    require(book == [row[:5] for row in template], "template differs from codebook")
    require([row[0] for row in book[1:]] == HEADER and [row[4] for row in book[1:]] == list("1112222"),
            "codebook order or page mismatch")
    with ZipFile(DEMO / "synthetic-demo.zip") as package:
        items = ["questionnaire-sample.pdf", "extracted-data.xlsx", "codebook.xlsx", "README.txt"]
        require(sorted(package.namelist()) == sorted(items), "unexpected archive contents")
        for item in items:
            require(package.read(item) == (DEMO / item).read_bytes(), "archive differs from sample")
    return data


def self_test():
    coded = ["00124", "B", "B", "1", "0", "A", ""]
    require(check([HEADER, EXAMPLE, coded], 2) == 1, "draft test failed")
    require(check([HEADER, coded], 1, final=True) == 0, "final test failed")
    bad = [([HEADER, EXAMPLE], 1, True), ([HEADER, EXAMPLE], 2, False),
           ([HEADER, EXAMPLE, EXAMPLE], 2, False), ([HEADER[::-1], EXAMPLE], 1, False),
           ([HEADER, EXAMPLE[:-1]], 1, False)]
    for index, value in [(0, 12345), (0, "123"), (1, "C"), (2, "C,A"), (2, "A,A"),
                         (2, "A,D"), (3, "6"), (4, "-1"), (5, "B"), (6, ""), (6, "DONE")]:
        row = EXAMPLE.copy()
        row[index] = value
        bad.append(([HEADER, row], 1, False))
    for case in bad:
        try:
            check(*case)
        except ValueError:
            continue
        raise ValueError("a negative control passed unexpectedly")
    print(f"PASS 2 positive and {len(bad)} negative controls")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, help="local UTF-8 CSV using the example schema")
    parser.add_argument("--expected", type=int, help="expected number of forms, excluding the header")
    parser.add_argument("--final", action="store_true", help="reject all pending manual reviews")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.csv:
        if args.expected is None:
            parser.error("provide --expected from the intake log")
        with args.csv.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f, strict=True))
    else:
        rows = example_rows()
    count = args.expected if args.expected is not None else 1
    pending = check(rows, count, args.final)
    print(f"PASS {count} form(s), {pending} pending manual review")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, BadZipFile, KeyError, IndexError, ET.ParseError, csv.Error) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        sys.exit(1)
