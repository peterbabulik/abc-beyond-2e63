# abc-triples-catalog

[![verify](https://github.com/<github-user>/abc-triples-catalog/actions/workflows/verify.yml/badge.svg)](https://github.com/<github-user>/abc-triples-catalog/actions)
[![DOI](https://zenodo.org/badge/DOI/<zenodo-doi>.svg)](https://doi.org/<zenodo-doi>)

A reproducible, machine-verifiable catalog of **abc triples** (coprime positive integers
`a + b = c` with `rad(abc) < c`) found by independent searches, with provenance and
search-coverage records.

> **Status:** early draft. Every row is verified with exact integer arithmetic. **Novelty is not
> asserted:** rows are marked `novelty_status = unchecked` until compared against the
> existing tables (see [Relation to existing catalogs](#relation-to-existing-catalogs)).

## Definitions

For coprime `a < b`, `a + b = c`, `rad(abc)` is the product of the distinct primes dividing `abc`.

- quality  `q = log c / log rad(abc)`
- merit    `m = (q - 1)^2 · log rad(abc) · log log rad(abc)`
- size     number of decimal digits of `c`

A triple is an *abc triple* if `q > 1`. All big integers are stored as **decimal strings**.

## Contents

```
data/
  triples.csv          # one row per triple (schema below)
  coverage.csv         # what was searched, with bounds and results (negative results included)
scripts/
  verify.py            # exact verification of every row (CI runs this)
  compare_desmit.py    # compare against external tables, set novelty_status
  search_buckets.c     # exhaustive radical-bucket search (c < N)
  search_gaussian.c    # x^2 + y^2 = n family via Gaussian integers
  README.md            # how to run each search
docs/
  methods.md           # algorithms, pruning bounds, known limitations
CITATION.cff
LICENSE                # code: MIT
DATA_LICENSE           # data: CC0-1.0 (or CC-BY-4.0)
```

## Data schema (`data/triples.csv`)

| column | meaning |
|---|---|
| `id` | stable identifier (`abc-000001`) |
| `a`, `b`, `c` | decimal strings, `a < b`, `a + b = c` |
| `fact_a`, `fact_b`, `fact_c` | prime factorizations, e.g. `3^2*73^10` |
| `rad` | `rad(abc)` as decimal string |
| `q`, `merit` | computed with 50-digit arithmetic (display only; `verify.py` recomputes) |
| `digits` | number of digits of `c` |
| `method` | e.g. `radical-buckets`, `gaussian-enum`, `lll-nearcoincidence`, `family:x^2+z^3` |
| `search_params` | parameters needed to reproduce the hit |
| `found_by`, `found_on` | person or program, date (ISO 8601) |
| `verified_by`, `verified_on` | tool and date of exact verification |
| `primality` | `bpsw`, `deterministic`, `ecpp` (how factor primality was established) |
| `novelty_status` | `unchecked` / `known` / `new` |
| `notes` | free text |

## Seed entries

| id | q | digits(c) | factorization (a + b = c) | status |
|---|---|---|---|---|
| T1 | 1.3955 | 22 | 3^2·73^10 + 5^25·17^2·23 = 2^2·7^11·827^2·373357 | verified, novelty unchecked |
| T2 | 1.3830 | 21 | 11^8·13^9·53 + 2^4·5^16·17·547·6163 = 7^6·19^12 | verified, novelty unchecked |
| N1 | 1.3750 | 28 | 3^34·5^13·7^3 + 13·17^3·13933·14464088813 = 2^84·19^2 | verified, novelty unchecked |
| T3 | 1.3500 | 21 | 5^15·13^6·23^2 + 2^31·61·271^2·19157 = 3^26·7^3·67^3 | verified, novelty unchecked |
| N2 | 1.3153 | 20 | 2^22·11^6·17·23^3·43 + 13^2·97·1259 = 3^3·5^2·7^8·19^8 | verified, novelty unchecked |
| N3 | 1.2833 | 23 | 5·17^18 + 2287·33353·710573 = 2^44·3^3·23^6 | verified, novelty unchecked |

Method and discovery date: *to be filled*.

## Verification

```bash
pip install sympy mpmath
python scripts/verify.py data/triples.csv
```

For each row the script checks, in exact integer arithmetic: `a + b = c`, pairwise coprimality,
that the stated factorization multiplies back to `a`, `b`, `c`, that every listed prime is prime
(deterministic below 3.3·10^24, BPSW above — flagged in `primality`), and recomputes
`rad`, `q`, `merit`. CI fails on any mismatch.

## Reproducing the searches

Validation of the pipeline: the radical-bucket search reproduces the 31 triples with `q > 1.4`
and `c < 4·10^8` (including Reyssat's 2 + 3^10·109 = 23^5, q = 1.6299, and 11^2 + 3^2·5^6·7^3 = 2^21·23)
and agrees with brute force for `c < 3·10^4`. See `scripts/README.md`.

## Coverage log (`data/coverage.csv`)

Negative results matter. Examples of entries:

| search | bound | threshold | result |
|---|---|---|---|
| radical buckets, all triples | c < 4·10^8 | q > 1.4 | exhaustive, 31 triples |
| x²+y²=n, all coprime (x,y) | n < 10^8 | q > 0.9 | exhaustive |
| Gaussian enumeration (≤3 split primes ≤ 200, optional factor 2) | n < 10^32 | q > 1.3 | partial; best q = 1.3817 |

## Relation to existing catalogs

- Bart de Smit's ABC triples tables (Leiden) are the reference collection. Maintain here a list of
  the sets that were compared and when (`docs/methods.md`).
- ABC@Home enumerated all triples with `c < 10^18` and found many more below `2^63`
  (not exhaustive). Rows with `c < 10^18` should be present in the exhaustive tables;
  anything new there needs scrutiny.
- `compare_desmit.py` sets `novelty_status` to `known` or `new`. Until it is run on a row the
  value stays `unchecked`.

## Contributing

1. Add rows to `data/triples.csv` with full provenance (`method`, `search_params`, `found_on`).
2. Run `python scripts/verify.py data/triples.csv` locally; the PR must pass CI.
3. Add the search to `data/coverage.csv`, including its bounds and whether it was exhaustive.
4. Do not claim novelty without running the comparison script.

## Citation

See `CITATION.cff`. Please cite the Zenodo DOI of the release you used.

## License

Code: MIT. Data: CC0-1.0 (or CC-BY-4.0, your choice).

## Acknowledgements

Bart de Smit and the ABC@Home project for the reference tables; the open-source tools used
(SymPy, mpmath).

## Changelog

- v0.1 — initial skeleton, six seed triples, verification script.
