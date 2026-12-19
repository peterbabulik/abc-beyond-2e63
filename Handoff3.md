# Handoff: lattice points, primes, trees, Hurwitz/Fano, abc, QPU

**Tags:** [T] classical theorem, not re-proved here · [N] verified numerically · [I] interpretation or hypothesis · [?] unknown or inconclusive.  
**Environment notes:** Original sandbox had `gcc`, `numpy`, `scipy` (300 s limit). Kaggle compute environment: Python 3.13, `gcc` (OpenMP), `nvcc` (`/usr/local/cuda/bin/nvcc`, `sm_75`) + Thrust, 4 CPU cores, **2× NVIDIA Tesla T4** (`cuda:0`, `cuda:1`, 14.56 GB VRAM each), PyTorch 2.11, Numba CUDA, SciPy, SymPy, mpmath, Qiskit / Qiskit-Aer / `qiskit_ibm_runtime`.

---

## 1. Where the discussion started
- Geometry: points $A, B$ with $|AB| = 1$, circles of radius $r$ at $A$ and $B$, and a larger circle with diameter $1$ at $M(0,5)$. $S = \pi r^2$ (quadratic), $O = 2\pi r$ (linear). The large circle is Thales' circle.
- Question: is the "1/2" related to prime distribution? Answer: not directly. Related ideas are the Gauss circle problem (lattice points $\approx \pi r^2$) and the critical line $\operatorname{Re} s = 1/2$ (a formal analogy only).
- Picture: primes are building blocks ("numbers without a tree"), composites are tree-like, and decomposition order matters ($3 = 2+1 \neq 1+2$; Hurwitz quaternions, octonions, sedenions). Later: "code is also a tree", limits of the largest prime, time/complexity, Hurwitz/Fano triads, $>2^{63}$ $abc$ record attacks, and QPU mapping.

## 2. Definitions
$t = r^2$, $N(t) = \#\{(x,y)\in\mathbb{Z}^2 : x^2+y^2 \le t\}$, $E(t) = N(t) - \pi t$, $r_2(n) = \#$ representations, $N_4, E_4 = N_4 - \pi^2 t^2 / 2$ in $\mathbb{Z}^4$. $E$ is a sawtooth: slope $-\pi$ between integers, jump $r_2(n)$ at $t = n$. Half-integer sampling $t = k + \frac{1}{2}$ removes the sampling offset (at integers, $E_4/t$ has mean $\pi^2/2$).

## 3. Established theory [T]
- $r_2(n) = 4\sum_{d|n}\chi_4(d)$, $\sum r_2 n^{-s} = 4\zeta(s)L(s,\chi_4)$. Local rules: $p=2$ ramified $f=1$; $p\equiv 1\,(4)$ split $f=e+1$; $p\equiv 3\,(4)$ inert $f=[e\text{ even}]$; $r_2 = 4\prod f$.
- Hardy–Voronoï: $E(t) = \sqrt{t}\sum r_2(n) n^{-1/2} J_1(2\pi\sqrt{nt}) \approx (t^{1/4}/\pi)\sum r_2(n) n^{-3/4}\cos(2\pi\sqrt{nt} - 3\pi/4)$.
- Cramér mean square: $\langle E^2\rangle = (\sqrt{t}/2\pi^2)\sum r_2^2 n^{-3/2}$. Conjecture: $E = O(t^{1/4+\varepsilon})$. Hardy: $E \neq o(t^{1/4})$.
- $\mathbb{Z}^4$: $r_4(n) = 8\sum_{d|n, 4\nmid d} d$. Hurwitz quaternions: $24\sigma_{\text{odd}}(n)$ elements of norm $n$, primitive ones $24\psi(n_{\text{odd}})$ ($0$ if $4\mid n$), $\psi(n) = n\prod(1+1/p)$. Odd $p$: $(p+1)$-regular Bruhat–Tits tree, $\sigma(p^{k+1}) = (1+p)\sigma(p^k) - p\sigma(p^{k-1})$. Jarník: $\int E_4^2 \approx (2/3)\pi^2 X^3$. Walfisz: $E_4 = O(t\ln^{2/3} t)$; $\Omega(t\ln\ln t)$.
- Hurwitz: multiplicative norm only in dimensions $1, 2, 4, 8$ ($\mathbb{R}, \mathbb{C}, \mathbb{H}, \mathbb{O}$); $\mathbb{O}$ is non-associative and governed by the Fano plane $PG(2,2)$ (7 points, 7 oriented triads). Heegner/Stark: exactly 9 imaginary quadratic fields with $h=1$ ($D = -3, -4, -7, -8, -11, -19, -43, -67, -163$).
- $abc$ records (verified): $q = \ln c / \ln\operatorname{rad}(abc)$. All-time record (Reyssat, 1987): $2 + 3^{10}\cdot 109 = 23^5 = 6{,}436{,}343$ ($\operatorname{rad}=15{,}042$, $q = 1.62991168$); de Weger: $11^2 + 3^2\cdot 5^6\cdot 7^3 = 2^{21}\cdot 23 = 48{,}234{,}496$ ($\operatorname{rad}=53{,}130$, $q = 1.62599052$). ABC@home exhaustively cleared $c < 2^{63} \approx 9.22\times 10^{18}$ with no triple exceeding $1.62991168$.

---

## 4. Verified results [N]

### 4.1 $\mathbb{Z}^2$ (circle) & 2D prime smoothing $G_2$
- $\operatorname{rms}(E)/t^{1/4} \approx 1.59$ across all tested scales ($1.5867\text{--}1.5938$ up to $2\cdot 10^6$; samples to $10^{16}$). Cramér prediction from $\sum_{n\le 2\cdot 10^6} r_2^2 n^{-3/2} = 50.0456$: $1.592$.
- Exhaustive scan of integer $t \le 10^{10}$: $\max|E|/t^{1/4}$ per decade ($10^3\dots 10^{10}$): $5.78, 6.43, 7.40, 8.10, 8.28, 9.35, 9.30$ (earlier: $3.54, 4.27, 4.89$). Negative extremes deeper than positive ($+6.30$ vs $-9.30$ in last decade). "Long gaps before minima" failed (gaps 5–33).
- Mean-square shares of $\sum r_2^2 n^{-3/2}$: $n=1$ $31.9\%$, powers of 2 $17.5\%$, primes $4k+1$ $20.9\%$, rest $13.4\%$, $2p$ $7.4\%$, $pq$ $4.6\%$. Squarefree $n$: $78.5\%$.
- **2D $G_2 = 8(\pi_{1,4} - M)$ up to $N = 10^8$ (`2×T4 nvcc`, `75.7 s`):**
  - `Primes - 0.5*Li`: `mean/rms` $\approx -0.98$ everywhere (`rms(G)/rms(E2)`: $7.55\times \to 31.19\times$).
  - `Primes - 0.5*R`: **still** biased (`mean/rms = -0.920 to -0.946`, `rms(G)/rms(E2)`: $2.92\times \to 15.93\times$) because *all* odd prime squares ($p \equiv 1$ and $p \equiv 3 \pmod 4$) satisfy $p^2 \equiv 1 \pmod 4$, requiring double the $-\frac{1}{4}\operatorname{Li}(\sqrt{t})$ Chebyshev correction.
  - **Exact $M_{1,4}(t)$** ($= \sum_{\text{odd } m} \frac{\mu(m)}{m}\big[\frac{1}{2}\operatorname{Li}(t^{1/m}) - \sum_{\text{even } k \ge 2}\frac{1}{k} R(t^{1/(mk)})\big]$): removes bias cleanly (`mean/rms`: $+0.065, +0.075, -0.077, -0.110, +0.192, -0.143$ across decades $10^3\dots 10^8$), matches $\Pi_{1,4} - \frac{1}{2}\operatorname{Li}$ above $10^5$, gives `corr(G, E2) -> +0.0003`, and `rms(G)/rms(E2)` grows slowly ($1.23\times \to 1.52\times \to 2.62\times \to 3.26\times \to 4.89\times \to 5.38\times$).

### 4.2 4D prime smoothing $G_P$: $\operatorname{Li}$ vs. Riemann $R$ & synthetic validation ($N = 10^8$, `25.6 s`)
- **Primes-only vs. naive $\operatorname{Li}$ (`A_Primes_Li`):** `mean/rms = -0.837 to -0.904` across all 6 windows in $[10^3, 10^8)$—pure deterministic prime-power bias from omitting $-\frac{1}{2}\operatorname{Li}(\sqrt{t})$ in $\Pi(t) - \pi(t)$.
- **Primes-only vs. Riemann $R$ (`B_Primes_R`) and $\Pi$-weighted prime powers vs. $\operatorname{Li}$ (`C_Pi_Li`, $\sum_{p^k\le t} 8(p^k+1)/k$):** virtually identical across 5 orders of magnitude:
  - `rms/t^1.5`: `0.2063 → 0.1594 → 0.1305 → 0.1097 → 0.1102 → 0.0818` (`B`) vs `0.2034 → 0.1596 → 0.1304 → 0.1092 → 0.1103 → 0.0816` (`C`).
  - `mean/rms`: $+0.041\dots+0.010$ (and $-0.140$ in $[5\cdot 10^7, 10^8)$); `corr(G, E4)` decays $-0.0175 \to -0.0001$; `rms(G)/rms(E4)` grows $4.99\times \to 216\times$ (matching $\approx 43\times$ at $t\approx 10^6$).
- **Synthetic pipeline ($[10^6, 5\cdot 10^6]$):** With a planted zeta-zero oscillation + $-\frac{1}{2}\operatorname{Li}(\sqrt{t})$ bias, `Li` gives `mean/rms = -0.8657, corr = +0.40814`, while `R` recovers **`corr = +1.00000, rms_ratio = 1.0003`**.

### 4.3 $\mathbb{Z}^4$: Extrema, jump prediction & cofactor cancellation
- Original scan $t \in [10^3, 10^{10}]$ (half-integers): `rms(E4)/t = 3.409`, `mean ~ 10^-8`, Jarník `19.7390` vs $2\pi^2 = 19.7392$. Decade extremes ($10^3\dots 10^{10}$): `max E+`: $15.19, 15.56, 15.89, 17.07, 17.88, 18.71, 19.36$; `min E-`: $-14.45, -15.25, -16.41, -17.05, -17.62, -18.47, -19.07$.
- **Jump prediction up to $N = 5\times 10^8$ (`gcc` OpenMP segmented `__float128`, `252.8 s`):**
  - Half-integer `rms/t = 3.4090`, `mean/t = +3.773e-7`, Jarník `19.7385`.
  - Against maximizer's own jump: $\max(E^+/n) - \frac{1}{2} r_4(n_+)/n_+ = [2.392, 2.361, 1.881, 4.530, 2.870, 1.967]$, mean **`+2.667`** (confirming `~ +2.6`).
  - Against decade's global max jump: $\max(E^+/n) - \frac{1}{2}\max(r_4/n) = \mathbf{+1.731 \pm 0.283}$.
- **Cofactor cancellation of $G_P$ ($M = 10{,}000$, $K = 8{,}192$, $t \in [10^7, 10^8]$, `2×T4 nvcc`, `9.36 s`):**
  - Using $r_4(pm) = \frac{r_4(m)}{8} r_4(p)$ for $p > \max(2, P^+(m))$, projections $\beta_m = \langle G_m, G_P\rangle / \|G_P\|^2$ correlate **`r = +0.8741`** with the first Riemann-zero phase law $\frac{r_4(m)}{8 m^{1.5}}\cos(\gamma_1 \ln m)$ ($\gamma_1 = 14.134725$).
  - Strongest cancellers ($\cos < 0$): $m=2$ ($\beta = -0.6047$), $3$ ($-0.3687$), $5$ ($-0.3113$), $18$ ($-0.1868$), $42$ ($-0.1685$).
  - Strongest reinforcers ($\cos > 0$): $m=6$ ($+0.4208$), $14$ ($+0.2301$), $15$ ($+0.2002$), $22$ ($+0.1319$).
  - Selective negative-$\beta$ sums overshoot past $0$ (`2.75×..15.0×`), while natural prefix $m=2..50$ alternates signs back to `1.0349× rms(G_P)`.
- Exact decompositions (prior): levels $n=d^2 n'$ ($d=1$ explains 90% variance), parity cosets (cancellation $\times 1.9$), shuffling $r_4(n)/n$ gives errors $\propto t^{1.5}$ ($130\text{--}380\times$ larger).

### 4.4 Trees & Synthetic Branching Dials
- Hurwitz $H(n) = 24\sigma_{\text{odd}}(n)$, $P(n) = 24\psi(n_{\text{odd}})$ verified for $n \le 60$; primitive $\mathbb{Z}^4$ and $\mathbb{Z}^2$ counts verified; non-commutativity of quaternion factorization verified at $\alpha = 4+2i+j$ (norm 21). $\sum_{\text{odd } n \le t}\psi(n) \approx (3/\pi^2)t^2$.
- **Power branching dial $b(p) = 1 + p^\alpha$ ($\sigma_\alpha(n)$, $N = 5\times 10^7$, 21 $\alpha \in [0, 1]$, `2×T4 nvcc`, `3.87 s`):**
  - Exact Dirichlet main term from $\zeta(s)\zeta(s-\alpha)$ gives `mean/rms = -0.00001 to 0.00000` across all $\alpha$.
  - Phase transition at $\alpha = 0.50$: $\beta_{\text{upper}}$ tracks $\frac{1}{4}+\frac{\alpha}{2}$ on $[0, 0.45]$ (`0.2402 → 0.4748`), hits `0.5079` at $\alpha = 0.50$, and steepens toward $\beta = \alpha$ (`0.5435 → 0.7071 → 0.9339`).
- **Linear branching dial $b(p) = 2 + \alpha(p-1)$ ($N = 5\times 10^7$, 7 $\alpha \in [0, 1]$, `2×T4 nvcc`, `19.4 s`):**
  - Euler product develops an infinite cascade of real-axis branch points at $s = 2, \frac{3}{2}, \frac{4}{3}, \dots \to 1$: $\ln F_\alpha(s) = \ln\zeta(s) + \alpha\ln\zeta(s-1) + \frac{\alpha^2-\alpha}{2}\ln\zeta(2s-2) + \dots$.
  - Subtracting the unwrapped `Box[1.08, 2.10]` contour strips all singularities above $1.08$, leaving the $s \in [1, 1.08]$ tail (`exp 0.9932..1.2369`, `rms/t` falling from `17.77` at $\alpha=0$ to `0.606` at $\alpha=1$).

### 4.5 Rules and rings (imaginary, real quadratic, cyclotomic)
- Rule counts ($\mathbb{Z}^2$: 5 rules; $\mathbb{Z}^4$: 4 rules); program for $r_2$ is 196 bytes; $r_2(1..10^6)$ compresses to $\approx 133\text{ KB}$ lzma (entropy $1.13\text{ bits}/n$).
- Imaginary quadratic ($p \le 10^4$): 3 local types for all nine $h=1$ fields; for $h>1$: $\text{types} = 1 + (\#\text{ramified}) + (\#\text{inversion orbits})$; element counts fail multiplicativity ($7.0\text{--}12.8\%$), ideal counts never fail.
- **Real quadratic $\mathbb{Q}(\sqrt{D})$ (all 607 squarefree $D \le 1000$, $ab \le 3000$, $p \le 10^4$, exact Gauss–Lagrange class-group orbits, `14.59 s`):**
  - Ideal-count failures across all 607 fields: **0**.
  - $h=1, h^+=1$ ($N(\epsilon)=-1$, 75 fields): always **3** types; **0%** failure in both unsigned (`|N|`) and positive-norm (`N > 0`) counts.
  - $h=1, h^+=2$ ($N(\epsilon)=+1$, 184 fields, incl. $D=991$): unsigned has **3** types and **0%** failures; positive-norm splits into **3 or 4** types (4 when a ramified prime has norm $+p$ vs $-p$) and fails **`5.28%`** on average (e.g. $D=3$: $7.54\%$ at $(2,3)$; $D=991$: $9.27\%$ at $(3,7)$).
  - $h > 1$ (348 fields): unsigned fails **`8.88%`** ($D=10$: $10.07\%$ at $(2,3)$; $D=79, h=3$: $20.05\%$ at $(3,5)$), positive-norm fails **`6.12%`**.
- **Cyclotomic $\mathbb{Z}[\zeta_m]$ (74 distinct rings $3 \le m \le 100$, $m \not\equiv 2\,(4)$, $p \le 10^4$, `0.66 s`):**
  - Ideal splitting types $(e, f, g)$ match $(\mathbb{Z}/m\mathbb{Z})^\times$ element-order divisors (`3` total types at $m=3,4,8,12$ up to `10` at $m=37$). First non-PID is $m = 23$ ($h=3$, e.g. $p=47$ has 22 non-principal prime ideals of norm 47).

### 4.6 Resources and complexity
- Largest primes $< 2^k$: $251, 65521, 4294967291, 2^{64}-59$. Segmented sieve $\approx 0.9\cdot 10^9/s$; $\pi(10^{10}) = 455052511$ in $11.65\text{ s}$.
- `2× Tesla T4` benchmarks vs. 4-core CPU: `nvcc` 128-bit `__uint128_t` reaches `~20.4M pairs/s` on $x^2+z^3$, `167.4M vectors/s` on LLL enumeration, `243×` speedup on 60-bit `rad()`, `108×` on branching dial, `22×` on $G_P$ `Ei(x)` evaluation.
- [T] Largest prime printed by halting programs $\le L$ is finite but uncomputable; non-halting generators have no maximum.

### 4.7 $abc$ searches below $2^{63}$ & $[10^{32}, 10^{36})$ Gaussian
- Full scan $c < 4\cdot 10^8$: 31 triples with $q > 1.4$ (25 below $10^8$, 17 below $10^7$).
- Coprime $x^2 + y^2 < 10^8$: 23.9M pairs, mean $q = 0.545$, 194 with $q>1$, max $1.3556$ ($512^2 + 59^2 = 5^6\cdot 17$). Gaussian $n \le 10^{32}$ ($\omega \le 3, p \le 200$): max $1.3817$ ($186688^2 + 23409^2 = 5^{13}\cdot 29$), nothing $>1.3$ in $[10^{24}, 10^{32})$.
- **Gaussian $[10^{32}, 10^{36})$, primes $\le 400$, $\omega \le 3$ (`72.7 s`, `15.63M` branch evals):** $\omega \le 2$ has **0** hits $> 1.15$; $\omega \le 3$ has **6** hits $> 1.15$, max **`q = 1.2249`** ($885403024721928171^2 + 446684647^2 = 7.839\times 10^{35}$).
- **$a = x^2, b = z^3 \le 10^{12}$ (`519.0 s`, `5.11×10^9` pairs):** 26 hits $> 1.25$ (11 $> 1.30$); top: **`q = 1.5471`** ($243^2 + 7^3 = 59{,}392$), **`1.4433`** ($1^2 + 80^3 = 512{,}001$), **`1.3932`** ($6561^2 + 6272^3 = 246{,}770{,}882{,}369$), **`1.3556`** ($59^2 + 64^3$), **`1.3469`** ($11^2 + 5309^3$), **`1.3453`** ($12005^2 + 8192^3$).
- **$a = x^3, b = z^4 \le 10^{15}$ (`208.7 s`):** 5 hits $> 1.30$; top: **`q = 1.4433`** ($80^3+1^4$), **`1.3932`** ($6272^3+81^4$), **`1.3614`** ($4459^3+1587^4$), **`1.3176`** ($8^3+1^4$), **`1.3004`** ($42527^3+9^4$).
- **$a = x^2, b = z^5 \le 10^{13}$ (`168.5 s`):** 4 hits $> 1.30$; top: **`q = 1.4551`** ($3993^2 + 128^5 = 19^5\cdot 13883$), **`1.4410`** ($207^2 + 31^5$), **`1.4090`** ($7^2 + 83^5$), **`1.3611`** ($2048^2 + 3^5$).

### 4.8 Hurwitz algebras, Fano plane, split algebras & QPU/LLL mapping (`Exp A–D`)
- **Exp A — Hurwitz ladder & algebraic ablations (`2×T4`, `3.33 s`):**
  - `1M` walks/algebra ($k=10$): `mult_ok` = `100.00%` (`C2, H4, O8`) vs **`0.13%`** (`O_Flip1`), **`0.05%`** (`O_Flip2`), **`0.03%`** (`S16` sedenions). Breaking multiplicativity drops `mean_q` by `~0.10` (`0.5422 → 0.4373` on `1+(d-1)`). *(Flipping 3 triads sharing a point `O_Flip3` is an $e_1\mapsto -e_1$ isomorphism, `100%` multiplicative.)*
  - Paired Fano-triad vs. Non-triad `4+4` splits (`1M` octonions, `280,604` paired): `q` diff = **`-0.000047 ± 0.000022`** (null), though Fano coprime rate is roughly halved (`8.21%` vs `14.66%`).
  - Associativity/bracketing (`500k` 8-factor seqs, `1+7` split): `H4` `0.00%` non-assoc (`0.0000` spread); `O8` `100.00%` non-assoc, associator spread `mean = 0.0289, p99 = 0.1419, max = 0.5367`, `Balanced tree` hits **`1.2965`** (`Left/Right = 1.0846`).
- **Exp B — Sparse collapse & power interference (`2×T4`, `37.0 s`):**
  - Random $k=10$ walks (`2M` each): `99.62%–99.65%` keep all coords non-zero (`0` hits $>1.15$).
  - Power interference $\alpha^{e_1}\beta^{e_2}$ (`1.5M` trials): `O8` collapses to `nnz=2` (`21.27%`) and `nnz=3` (`16.63%`); `H4` & `O8` reach `1.4557` ($1+2400=7^4$, `396` and `303` hits $>1.20$), while `C2` dominates (`mean_q = 0.9719`, `8,651` hits $>1.20$).
- **Exp C — Split-Hurwitz algebras ($M_2(\mathbb{Z})$ & Zorn $\mathbb{O}_s(\mathbb{Z})$, $N = ad - \mathbf{u}\cdot\mathbf{v}$, `4.68 s`):**
  - Power interference (`1.5M` trials, $c < 2^{61}$): `M2(Z)` hits **`max_q = 1.4744`** ($1 + 3^{16}\cdot 7 = 2^3\cdot 11\cdot 23\cdot 53^3 = 301{,}327{,}048$, **`95`** hits $>1.30$); `Zorn O_s` hits `1.4557`, `1.4433` (`1,159` $>1.20$, `77` $>1.30$). Broken `Zorn_NoCross` drops `mult` `93.03% → 19.69%`, `mean_q` `0.5700 → 0.4647`.
- **Exp D & LLL/QAOA/IBM Heron Mapping (`>2^63`):**
  - D1 (`1M` trials/model): Fano $PG(2,2)$ (`mean 0.79508, max 1.3060`) gives zero enrichment over Unconstrained 2+2 (`mean 0.79467, max 1.3590`).
  - D2 (`147q` raw QUBO `a+b=c` $>2^{63}$): `corr(E, q) = +0.5452` (wrong sign; `0` SA hits $>1.05$). Raw $H=(\sum e_i \ln p_i)^2$ fails under QPU noise (`|Delta| ≈ 0.20`) because $q > 1.5$ requires $|\Delta| < 10^{-12}$.
  - **LLL-Preconditioned Penalty-Free QAOA:** Classical LLL (`10–12` primes) compresses $|\Delta|$ to `~1e-11`, flipping `corr(dt^2, q) = -0.2292`, `corr(ln_rad_AB, q) = -0.7695`, `corr(H_2local, q) = -0.1427`. With penalty-free 1-qubit-per-vector encoding and `COBYLA` (`beta < 0, gamma > 0`):
    - `16q` (`Sparse-top3`, `Heron_F = 0.835`): `mean_E` `46.10 → 26.42`, raising `mean_q` (`1.0401 → 1.0543`) and **`p95_q` (`1.0716 → 1.1171`)**.
    - `20q` (`Sparse-top3`, `Heron_F = 0.790`): `mean_E` `78.99 → 59.68`, `max_q = 1.2061` noisy (`1.2297` ideal) vs `1.1270` random.
  - **150q IBM Heron circuit ready:** 10 primes $[2..29]$ $\to$ 150 LLL combos (`median|Delta| = 1.13e-11`), masked to hardware-native heavy-hex edges + greedy edge-colored into parallel layers (`172` edges, `688` `cz`, `est_F ~ 0.252`). Deferred pending active IBM Quantum token/instance.

### 4.9 Classical/GPU $> 2^{63}$ $abc$ Attack Results (`2× Tesla T4`, `nvcc` + Thrust)
- **Engine 1 — GPU Thrust Folded-Modulus Congruence Sieve ($\min(r, M-r)$):**
  - `9.7M` tight terms (`rad <= 10,000` in $[2^{62}, 2^{80})$) $\times$ `4,000` moduli (`max rad(M) = 42`, `80.28 s`, `54.14B` collisions): **8** exact $> 2^{63}$ hits $> 1.30$:
    - **`q = 1.3955`** ($c = 2.020\times 10^{21}$): $3^2\cdot 73^{10} + 5^{25}\cdot 17^2\cdot 23 = 2^2\cdot 7^{11}\cdot 827^2\cdot 373357$
    - **`q = 1.3830`** ($c = 2.604\times 10^{20}$): $11^8\cdot 13^9\cdot 53 + 2^4\cdot 5^{16}\cdot 17\cdot 547\cdot 6163 = 7^6\cdot 19^{12}$
    - **`q = 1.3500`** ($c = 2.622\times 10^{20}$): $5^{15}\cdot 13^6\cdot 23^2 + 2^{31}\cdot 61\cdot 271^2\cdot 19157 = 3^{26}\cdot 7^3\cdot 67^3$
    - **`q = 1.3350`** ($c = 4.735\times 10^{20}$): $53^2\cdot 103^8 + 2^{29}\cdot 5^{10}\cdot 17^4 = 3^{21}\cdot 41^2\cdot 43\cdot 626201$
    - **`q = 1.3169`** ($c = 2.122\times 10^{22}$): $13^{15}\cdot 17\cdot 29^3 + 3^2\cdot 23^7\cdot 2927\cdot 16007 = 2^{18}\cdot 41^3\cdot 53^7$
  - `4.1M` terms (`rad <= 4,000`) $\times$ `6,000` moduli in $[10^{13}, 5\cdot 10^{15}]$ (`42.52 s`, `27.36B` collisions): `0` hits $> 1.32$ (moduli too sparse for `4.1M` pairs).
- **Engine 2 — Multi-Subset Near-BKZ LLL (`delta=0.99`) + Exhaustive GPU Enumeration (`~150–167M vectors/s`):**
  - `120` bases ($K=8..10$, `SCALE=10^10..10^12`, `660.8M` vectors, `12.92 s`): **10** hits $> 1.25$, led by **`q = 1.3750`** ($3^{34}\cdot 5^{13}\cdot 7^3 + 13\cdot 17^3\cdot 13933\cdot 14464088813 = 2^{84}\cdot 19^2 = 6.983\times 10^{27}$, `b/c = 1.84e-9`, `rad(b)/b = 0.0035`) and **`q = 1.3153`** ($6.609\times 10^{19}$).
  - Exhaustive `582` 5–7 prime subsets (`1.04B` vectors, `6.21 s`) + `1,287` 4–5 prime subsets (`697.7M` vectors, `4.58 s`): additionally found **`q = 1.3234`** ($2.101\times 10^{22}$, `b/c = 1.29e-9`, `rad(b)/b = 0.001`), **`1.3134`** ($7.494\times 10^{20}$, `rad(b)/b = 0.0003`), **`1.2937`**, **`1.2833`** ($7.032\times 10^{22}$, squarefree $b$).
- **Sublattice LLL ($2^a, q^f, 2^a q^f \mid b$ + small $|\ln(A/C)|$):**
  - `50` $q^f$ bases (`97.7M` vectors, `3.62 s`): **`q = 1.3481`** ($5^7\cdot 7^{15}\cdot 11\cdot 13\cdot 19^2 + 29^5\cdot 2038160287 = 2^{55}\cdot 3^{12} = 1.915\times 10^{22}$, `b/c = 2.18e-6`, `rad(b)/b = 0.000`); `124` composite/$2^a$ bases (`102.1M` vectors, `7.81 s`): `1.3750`, `1.3481`, `1.2878`.
- **Higher-Power & Algebraic Families (`> 2^63`):**
  - Unfiltered smooth `X^2 ± W^4 / Z^3 ± W^4 / X^2 ± Z^3` (`1.52B` pairs, `~4,100 s`, `0.3–0.6M pairs/s`): **`0` hits $> 1.32$**.
  - **Thrust-filtered cross-power sieve** (`233,627` bases `rad <= 8,000`, `12,000` moduli in `[1e9, 5e12]`, `4.27 s`, **`~960×` speedup**): `2,559` cross-collisions, **`q = 1.2638`** ($(37\cdot 127^4)^2 + (5^5\cdot 7^2\cdot 19)^3 = 2^3\cdot 3^7\cdot 11^6\cdot 67\cdot 103^2\cdot 5323 = 1.173\times 10^{20}$).
  - **Chebyshev–Pell ladders** ($1 + (m^2-1)U_{k-1}^2 = T_k^2$, $m \le 1.5\text{M}$ + $D \le 2{,}000$, `1.98 s`, `99` hits $>1.12$): **`q = 1.2952`** ($m=195{,}025, k=2$, $T_2 = 7^2\cdot 31^4\cdot 41^2$ collapses to a square, $c = 5.787\times 10^{21}$).
  - **Primitive Hall–Danilov** (`11.75 s`, `468` hits $>1.05$): **`q = 1.2160`** ($t=9{,}826, m=5{,}670, g=4$, $\max = 8.327\times 10^{21}$).
  - **Cyclotomic $a^n \pm b^n$** (`32.31 s`, `9` hits $>1.12$): **`q = 1.1510`** ($243^{10} - 13^{10}$, $\max = 7.179\times 10^{23}$).
  - **All 9 Heegner rings $A^2 + D B^2 = p_1^{e_1} p_2^{e_2}$** (`12.41 s`, `17` hits $>1.15$): **`q = 1.2483`** in **$D = 2$** ($(5\cdot 13^2\cdot 6821959)^2 + 2(2^9\cdot 29^2\cdot 20129)^2 = 3\cdot 11^{19} = 1.835\times 10^{20}$), beating $D=1$ Gaussian (`1.1995` / `1.2249`).
- [I] **Two-$b$ / smooth-$M$ synthesis:** In LLL-close pairs ($c \approx a$), $q \approx \ln c / (\ln\operatorname{rad}(ac) + \ln b)$ requires $b < c/\operatorname{rad}(ac)$; plain LLL gets $b/c \sim 10^{-9}\text{--}10^{-10}$ but generic $\operatorname{rad}(b) \approx b$, while Thrust congruence sieving forces $M \mid c$ directly (`q = 1.3955`) and Sublattice LLL forces $q^f \mid b$ (`q = 1.3481`). Because Minkowski bounds scale slowly with $\ln c$, the highest-$q$ hits cluster in $[2^{63}, 2^{95}]$.

---

## 5. Errors & pitfalls found and corrected (avoid repeating)
1. Old $\Delta$ was bias, not fluctuation; "10–20× compensation" was wrong.
2. Polynomial-in-$1/\ln t$ smoothing gave a common artifact across all classes (even a 23-element class correlated 0.95).
3. $\Phi_M$ for large $M$ was dominated by accumulated model bias; always check `mean/rms` before interpreting.
4. Naive `0.5*R(t)` in 2D leaves `-0.93` Chebyshev prime-square bias unless all even-power terms are inverted (`Exact R14`).
5. In linear dial $b(p)=2+\alpha(p-1)$, truncated $1/\ln^k t$ Selberg–Delange series and truncated $p^{-s}$ tails leave $O(t^2/\ln^k t)$ errors; unwrapped `Box` contours require full $y=p^{-s}$ zeta extraction and phase unwrapping.
6. In $\mathbb{Z}^4$ cofactor summation $G_m(t)$, evaluating $M_R(t/m)$ at integer $\lfloor t/m\rfloor$ or uncompensated $M_R(p_{\text{cut}})$ creates $O(m)$ bias.
7. In real quadratic fields, truncating $(x,y)$ boxes breaks multiplicativity and huge Pell units ($D=991$) cannot be looped; use Gauss–Lagrange reduced cycles + narrow class-group composition (`sp.gcdex` returns `(u, v, g)`).
8. Algebra isomorphism traps: flipping 3 Fano triads sharing a point is $e_i \mapsto -e_i$, and flipping both Zorn cross-products is isomorphic (`100%` multiplicative)—always verify `mult_ok` drops near `0%`.
9. In Hall–Danilov $u=(m^2-3t^2)/8$, $m^2\not\equiv 3\,(8)$ forces $t,m$ even ($\gcd(A,B)\ge 4$); in Heegner $D=2$, avoid double-counting $2$ between $D$ and $B$.
10. Qiskit / Heron traps: `AerSimulator` MPS + `noise_model` triggers trajectory timeouts (use `statevector` + analytic fidelity for audits); Qiskit 2.x `QAOAAnsatz` uses Greek `β, γ` and `+X` mixer (`beta < 0, gamma > 0` for adiabatic ramp); `+12.0` one-hot penalties eat shallow QAOA depth; uncolored `SparsePauliOp` builds a `depth=898` staircase (edge-color native edges instead); `75` primes blows up $\operatorname{rad}(AB)$; IBM Cloud (`ibm_quantum_platform`) requires active instance/CRN (`"open-instance"` or CRN).
11. GPU / C catches: `np.ascontiguousarray()` before `cuda.to_device`; `#include <stdint.h>` in `nvcc`; `__float128` for $N_4(t)$ up to $5\cdot 10^8$; check `rad % v != 0` in Pollard-rho; **never** emit `rem >= 2^62` composites to CPU `sympy.factorint` (unbounded ECM hangs CPU at 100%); keep `SCALE <= 10^12` and short sublattice rows inside `2^125` (`MAX125`); avoid unfiltered 128-bit `X^2 ± W^4` scans (use Thrust congruence pre-filtering for `~960×` speedup).

---

## 6. Open items / next steps
- **Real IBM Heron QPU test (when IBM Quantum access returns):** Plug active `API_TOKEN` + valid `INSTANCE` CRN into the 150q edge-colored script (`SHOTS = 8192`) and verify `mean_E(QPU) < mean_E(Random)` and $q$-enrichment above $2^{63}$.
- **Deeper $>2^{63}$ $abc$ hunting (`2×T4`):**
  - Density-matched Thrust cross-power sieve (`rad <= 25,000`, `1M` bases $\times$ moduli in `[1e9, 1e11]`).
  - Deeper Engine 1 (`9.7M+` tight terms $\times$ `10,000+` moduli in `[5e11, 5e13]`) to push past `q = 1.3955` toward `1.5+`.
- **Remaining earlier items:** Dense-band maxima tests; exhaustive 4D/2D scans $> 10^{10}$; non-maximal ring rule counts; adelic separation test on $E(t)$.