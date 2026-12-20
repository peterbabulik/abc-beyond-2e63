#!/usr/bin/env python3
"""Compare data/triples.csv against local Bart de Smit / ABC@Home reference tables
and update novelty_status to 'known' or 'new'.

Usage examples:
  python scripts/compare_desmit.py --ref external/desmit_table.txt external/abcathome.csv.gz
  python scripts/compare_desmit.py --ref-dir external/ --dry-run
"""

import argparse
import bz2
import csv
import datetime
import gzip
import hashlib
import io
import math
import re
import sys
import zipfile
from pathlib import Path
from typing import Iterator

SPLIT_RE = re.compile(r"[,;\t\s+=\"]+")
INT_TOKEN_RE = re.compile(r"^\d+$")
EQ_RE = re.compile(r"(\d+)\s*\+\s*(\d+)\s*=\s*(\d+)")
EXHAUSTIVE_ABC_HOME_CUTOFF = 10**18


def iter_lines_any(path: Path) -> Iterator[str]:
    suf = path.suffix.lower()
    if suf == ".gz":
        with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
            yield from f
    elif suf == ".bz2":
        with bz2.open(path, "rt", encoding="utf-8", errors="replace") as f:
            yield from f
    elif suf == ".zip":
        with zipfile.ZipFile(path, "r") as zf:
            for member in zf.namelist():
                if member.endswith("/"):
                    continue
                with zf.open(member, "r") as raw:
                    with io.TextIOWrapper(raw, encoding="utf-8", errors="replace") as f:
                        yield from f
    else:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            yield from f


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_triple_fast(
    line: str,
    target_c_strs: set[str],
    col_indices: tuple[int, int, int] | None = None,
) -> tuple[int, int, int] | None:
    s = line.strip()
    if not s or s.startswith("#"):
        return None

    parts = [p for p in SPLIT_RE.split(s) if p]
    if not any(tok in target_c_strs for tok in parts):
        return None

    m = EQ_RE.search(s)
    if m:
        a, b, c = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 0 and b > 0 and a + b == c and math.gcd(a, b) == 1:
            return (min(a, b), max(a, b), c)

    if col_indices is not None:
        try:
            a = int(parts[col_indices[0]])
            b = int(parts[col_indices[1]])
            c = int(parts[col_indices[2]])
            if a > 0 and b > 0 and a + b == c and math.gcd(a, b) == 1:
                return (min(a, b), max(a, b), c)
        except (IndexError, ValueError):
            pass

    ints = [int(tok) for tok in parts if INT_TOKEN_RE.match(tok)]
    best = None
    for i in range(len(ints)):
        for j in range(i + 1, len(ints)):
            for k in range(len(ints)):
                if k != i and k != j and ints[i] > 0 and ints[j] > 0 and ints[i] + ints[j] == ints[k]:
                    if math.gcd(ints[i], ints[j]) == 1:
                        cand = (min(ints[i], ints[j]), max(ints[i], ints[j]), ints[k])
                        if best is None or cand[2] > best[2]:
                            best = cand
    return best


def detect_header_cols(first_line: str) -> tuple[int, int, int] | None:
    parts = [p.strip().lower() for p in re.split(r"[,;\t\s]+", first_line.strip().lstrip("#")) if p.strip()]
    if "a" in parts and "b" in parts and "c" in parts:
        return (parts.index("a"), parts.index("b"), parts.index("c"))
    return None


def collect_ref_files(refs: list[str], ref_dir: str | None) -> list[Path]:
    files: list[Path] = []
    for r in refs:
        p = Path(r)
        if not p.is_file():
            raise FileNotFoundError(f"Reference file not found: {p}")
        files.append(p)
    if ref_dir:
        d = Path(ref_dir)
        if not d.is_dir():
            raise NotADirectoryError(f"Reference directory not found: {d}")
        for p in sorted(d.iterdir()):
            if p.is_file() and p.suffix.lower() in {".csv", ".tsv", ".txt", ".dat", ".gz", ".bz2", ".zip"}:
                files.append(p)
    # Deduplicate preserving order
    seen: set[Path] = set()
    uniq: list[Path] = []
    for f in files:
        rf = f.resolve()
        if rf not in seen:
            seen.add(rf)
            uniq.append(f)
    return uniq


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare abc-triples-catalog against external reference tables.")
    parser.add_argument("csv_file", nargs="?", default="data/triples.csv", help="Catalog CSV (default: data/triples.csv)")
    parser.add_argument("--ref", nargs="+", default=[], help="One or more reference table files (.txt/.csv/.tsv/.gz/.bz2/.zip)")
    parser.add_argument("--ref-dir", default=None, help="Directory of reference table files")
    parser.add_argument("--cols", default=None, help="Optional 0-based column indices 'a,b,c' (e.g. '2,3,4')")
    parser.add_argument("--only-unchecked", action="store_true", help="Only update rows currently marked 'unchecked'")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying csv_file")
    args = parser.parse_args()

    csv_path = Path(args.csv_file)
    if not csv_path.is_file():
        print(f"ERROR: catalog CSV not found: {csv_path}", file=sys.stderr)
        return 1

    try:
        ref_files = collect_ref_files(args.ref, args.ref_dir)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if not ref_files:
        print(
            "ERROR: no reference files provided. Pass --ref <file...> or --ref-dir <dir> "
            "(leaving novelty_status unchanged).",
            file=sys.stderr,
        )
        return 1

    explicit_cols: tuple[int, int, int] | None = None
    if args.cols:
        try:
            parts = [int(x.strip()) for x in args.cols.split(",")]
            if len(parts) != 3:
                raise ValueError
            explicit_cols = (parts[0], parts[1], parts[2])
        except ValueError:
            print("ERROR: --cols must be three comma-separated 0-based integers, e.g. '0,1,2'", file=sys.stderr)
            return 1

    # Load catalog triples
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        if not fieldnames:
            print("ERROR: empty catalog CSV", file=sys.stderr)
            return 1
        rows = list(reader)

    target_triples: dict[tuple[int, int, int], list[int]] = {}
    target_c_strs: set[str] = set()
    for idx, row in enumerate(rows):
        if args.only_unchecked and row["novelty_status"].strip().lower() != "unchecked":
            continue
        a, b, c = int(row["a"]), int(row["b"]), int(row["c"])
        key = (min(a, b), max(a, b), c)
        target_triples.setdefault(key, []).append(idx)
        target_c_strs.add(str(c))

    if not target_triples:
        print("No target rows selected for comparison.")
        return 0

    matched_by: dict[tuple[int, int, int], str] = {}
    ref_summaries = []

    for ref_path in ref_files:
        line_count = 0
        file_hits = 0
        col_idx = explicit_cols
        for li, line in enumerate(iter_lines_any(ref_path)):
            line_count += 1
            if li == 0 and col_idx is None:
                col_idx = detect_header_cols(line)
                if col_idx is not None:
                    continue
            triple = extract_triple_fast(line, target_c_strs, col_indices=col_idx)
            if triple is not None and triple in target_triples:
                if triple not in matched_by:
                    matched_by[triple] = ref_path.name
                file_hits += 1
        digest = sha256_file(ref_path)[:16]
        ref_summaries.append((ref_path.name, digest, line_count, file_hits))
        print(f"Scanned {ref_path.name} ({line_count:,} lines, sha256:{digest}...) -> {file_hits} catalog match(es)")

    n_known = 0
    n_new = 0
    scrutiny_warnings = []
    for triple, idxs in target_triples.items():
        status = "known" if triple in matched_by else "new"
        for idx in idxs:
            rows[idx]["novelty_status"] = status
            if status == "known":
                n_known += 1
            else:
                n_new += 1
                if triple[2] < EXHAUSTIVE_ABC_HOME_CUTOFF:
                    scrutiny_warnings.append((rows[idx]["id"], rows[idx]["c"], rows[idx]["q"]))

    print(f"\nComparison summary: {n_known} known, {n_new} new (out of {n_known + n_new} checked).")
    if scrutiny_warnings:
        print(
            "\n[WARNING] The following rows have c < 10^18 (exhaustively searched by ABC@Home) "
            "yet were not found in the supplied reference files:",
            file=sys.stderr,
        )
        for rid, c_str, q_str in scrutiny_warnings:
            print(f"  - {rid}: c={c_str}, q={q_str}", file=sys.stderr)

    if not args.dry_run:
        with csv_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"Updated novelty_status in {csv_path}.")
    else:
        print("Dry run: catalog CSV was not modified.")

    today = datetime.date.today().isoformat()
    print("\n--- Provenance snippet for docs/methods.md ---")
    print(f"Comparison run on {today} against:")
    for name, digest, lc, hits in ref_summaries:
        print(f"- `{name}` (`sha256:{digest}...`, {lc:,} lines, {hits} matches)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
