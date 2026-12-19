#!/usr/bin/env python3
"""Exact integer and 60-digit verification for data/triples.csv."""

import argparse
import csv
import math
import re
import sys
from pathlib import Path

import mpmath as mp
import sympy as sp

# Sorenson-Webster / Sinclair deterministic Miller-Rabin bound for 64-bit primes
DET_PRIME_LIMIT = 3317044064679887385961981
FACTOR_TOKEN_RE = re.compile(r"^(\d+)(?:\^(\d+))?$")

REQUIRED_COLUMNS = [
    "id", "a", "b", "c", "fact_a", "fact_b", "fact_c", "rad",
    "q", "merit", "digits", "method", "search_params",
    "found_by", "found_on", "verified_by", "verified_on",
    "primality", "novelty_status", "notes",
]


def parse_factorization(expr: str, expected_val: int, col_name: str) -> set[int]:
    expr = expr.strip()
    if expected_val == 1:
        if expr in ("1", ""):
            return set()
        raise ValueError(f"{col_name}: expected '1' for value 1, got '{expr}'")

    if not expr or expr == "1":
        raise ValueError(f"{col_name}: missing factorization for value {expected_val}")

    primes_seen: set[int] = set()
    prod_val = 1
    for tok in expr.split("*"):
        m = FACTOR_TOKEN_RE.match(tok.strip())
        if not m:
            raise ValueError(f"{col_name}: malformed factor token '{tok}' in '{expr}'")
        p = int(m.group(1))
        e = int(m.group(2)) if m.group(2) is not None else 1
        if p < 2 or e < 1:
            raise ValueError(f"{col_name}: invalid prime/exponent {p}^{e}")
        if p in primes_seen:
            raise ValueError(f"{col_name}: duplicate prime {p} in '{expr}'")
        if not sp.isprime(p):
            raise ValueError(f"{col_name}: factor {p} is NOT prime")
        primes_seen.add(p)
        prod_val *= p ** e

    if prod_val != expected_val:
        raise ValueError(
            f"{col_name}: '{expr}' multiplies to {prod_val}, expected {expected_val}"
        )
    return primes_seen


def verify_csv(csv_path: Path) -> tuple[int, list[str]]:
    mp.mp.dps = 60
    errors: list[str] = []
    seen_ids: set[str] = set()
    seen_triples: set[tuple[int, int, int]] = set()
    row_count = 0

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            return 0, ["CSV file is empty or missing header row."]

        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            return 0, [f"Missing required columns: {missing}"]

        for line_no, row in enumerate(reader, start=2):
            row_count += 1
            rid = (row.get("id") or "").strip()
            try:
                if not rid:
                    raise ValueError("empty id")
                if rid in seen_ids:
                    raise ValueError(f"duplicate id '{rid}'")
                seen_ids.add(rid)

                for col in ("a", "b", "c", "rad", "digits"):
                    val_str = (row.get(col) or "").strip()
                    if not val_str.isdigit():
                        raise ValueError(f"column '{col}' must be a non-negative integer, got '{val_str}'")

                a = int(row["a"])
                b = int(row["b"])
                c = int(row["c"])
                rad_csv = int(row["rad"])
                digits_csv = int(row["digits"])

                if not (0 < a < b):
                    raise ValueError(f"expected 0 < a < b, got a={a}, b={b}")
                if a + b != c:
                    raise ValueError(f"a + b != c ({a} + {b} != {c})")
                if math.gcd(a, b) != 1 or math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
                    raise ValueError("a, b, c are not pairwise coprime")

                if (a, b, c) in seen_triples:
                    raise ValueError(f"duplicate triple ({a}, {b}, {c})")
                seen_triples.add((a, b, c))

                if digits_csv != len(str(c)):
                    raise ValueError(f"digits={digits_csv} != len(str(c))={len(str(c))}")

                pa = parse_factorization(row["fact_a"], a, "fact_a")
                pb = parse_factorization(row["fact_b"], b, "fact_b")
                pc = parse_factorization(row["fact_c"], c, "fact_c")

                all_primes = pa | pb | pc
                rad_calc = 1
                for p in all_primes:
                    rad_calc *= p

                if rad_calc != rad_csv:
                    raise ValueError(f"rad={rad_csv} != recomputed {rad_calc}")
                if rad_calc >= c:
                    raise ValueError(f"rad >= c ({rad_calc} >= {c}); not an abc triple (q <= 1)")

                max_p = max(all_primes)
                prim = row["primality"].strip().lower()
                if prim not in ("deterministic", "bpsw", "ecpp"):
                    raise ValueError(f"invalid primality '{prim}' (expected deterministic/bpsw/ecpp)")
                if max_p >= DET_PRIME_LIMIT and prim == "deterministic":
                    raise ValueError(
                        f"max prime {max_p} >= {DET_PRIME_LIMIT}; primality cannot be 'deterministic' (use 'bpsw' or 'ecpp')"
                    )

                nov = row["novelty_status"].strip().lower()
                if nov not in ("unchecked", "known", "new"):
                    raise ValueError(f"invalid novelty_status '{nov}' (expected unchecked/known/new)")

                for meta in ("method", "search_params", "found_by", "found_on", "verified_by", "verified_on"):
                    if not (row.get(meta) or "").strip():
                        raise ValueError(f"empty provenance field '{meta}'")

                log_c = mp.log(mp.mpf(c))
                log_r = mp.log(mp.mpf(rad_calc))
                q_calc = log_c / log_r
                merit_calc = ((q_calc - 1) ** 2) * log_r * mp.log(log_r)

                q_csv = mp.mpf(row["q"].strip())
                merit_csv = mp.mpf(row["merit"].strip())

                if abs(q_calc - q_csv) > mp.mpf("1e-11"):
                    raise ValueError(f"q mismatch: csv={q_csv}, recomputed={mp.nstr(q_calc, 16)}")
                if abs(merit_calc - merit_csv) > mp.mpf("1e-10") * max(mp.mpf(1), abs(merit_calc)):
                    raise ValueError(f"merit mismatch: csv={merit_csv}, recomputed={mp.nstr(merit_calc, 16)}")

            except Exception as exc:
                errors.append(f"Line {line_no} ({rid or 'no-id'}): {exc}")

    if row_count == 0:
        errors.append("CSV contains header only (0 rows).")

    return row_count, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify abc-triples-catalog CSV.")
    parser.add_argument(
        "csv_file",
        nargs="?",
        default="data/triples.csv",
        help="Path to triples CSV (default: data/triples.csv)",
    )
    args = parser.parse_args()

    path = Path(args.csv_file)
    if not path.is_file():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    count, errors = verify_csv(path)
    if errors:
        print(f"FAILED: {len(errors)} error(s) across {count} row(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK: verified {count} triple(s) in {path} (exact integer + 60-digit mpmath checks passed).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
