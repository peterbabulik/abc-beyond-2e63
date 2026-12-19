# Handoff: lattice points, primes, trees, abc (Updated)

**Tags:** [T] classical theorem, not re-proved here · [N] verified numerically · [I] interpretation or hypothesis · [?] unknown or inconclusive.  
**Environment notes:** Original sandbox had `gcc`, `numpy`, `scipy` (300 s limit). Current compute environment (Kaggle): Python 3.13, `gcc` (OpenMP), `nvcc` (`/usr/local/cuda/bin/nvcc`, `sm_75`), 4 CPU cores, **2× NVIDIA Tesla T4** (`cuda:0`, `cuda:1`, 14.56 GB VRAM each), PyTorch 2.11, Numba CUDA, SciPy, SymPy, mpmath.

---

## 1. Where the discussion started
- Geometry: points $A, B$ with $|AB| = 1$, circles of radius $r$ at $A$ and $B$, and a larger circle with diameter $1$ at $M(0,5)$. $S = \pi r^2$ (quadratic), $O = 2\pi r$ (linear). The large circle is Thales' circle.
- Question: is the "1/2" related to prime distribution? Answer: not directly. Related ideas are the Gauss circle problem (lattice points $\approx \pi r^2$) and the critical line $\operatorname{Re} s = 1/2$ (a formal analogy only).
- Picture: primes are building blocks ("numbers without a tree"), composites are tree-like, and decomposition order matters ($3 = 2+1 \neq 1+2$; Hurwitz quaternions, sedenions). Later: "code is also a tree", limits of the largest prime, time/complexity, $abc$.

## 2. Definitions
$t = r^2$, $N(t) = \#\{(x,y)\in\mathbb{Z}^2 : x^2+y^2 \le t\}$, $E(t) = N(t) - \pi t$, $r_2(n) = \#$ representations, $N_4, E_4 = N_4 - \pi^2 t^2 / 2$ in $\mathbb{Z}^4$. $E$ is a sawtooth: slope $-\pi$ between integers, jump $r_2(n)$ at $t = n$. Half-integer sampling $t = k + \frac{1}{2}$ removes the sampling offset (at integers, $E_4/t$ has mean $\pi^2/2$).

## 3. Established theory [T]
- $r_2(n) = 4\sum_{d|n}\chi_4(d)$, $\sum r_2 n^{-s} = 4\zeta(s)L(s,\chi_4)$. Local rules: $p=2$ ramified $f=1$; $p\equiv 1\,(4)$ split $f=e+1$; $p\equiv 3\,(4)$ inert $f=[e\text{ even}]$; $r_2 = 4\prod f$.
- Hardy–Voronoï: $E(t) = \sqrt{t}\sum r_2(n) n^{-1/2} J_1(2\pi\sqrt{nt}) \approx (t^{1/4}/\pi)\sum r_2(n) n^{-3/4}\cos(2\pi\sqrt{nt} - 3\pi/4)$.
- Cramér mean square: $\langle E^2\rangle = (\sqrt{t}/2\pi^2)\sum r_2^2 n^{-3/2}$. Conjecture: $E = O(t^{1/4+\varepsilon})$. Hardy: $E \neq o(t^{1/4})$.
- $\mathbb{Z}^4$: $r_4(n) = 8\sum_{d|n, 4\nmid d} d$. Hurwitz quaternions: $24\sigma_{\text{odd}}(n)$ elements of norm $n$, primitive ones $24\psi(n_{\text{odd}})$ ($0$ if $4\mid n$), $\psi(n) = n\prod(1+1/p)$. Odd $p$: $(p+1)$-regular Bruhat–Tits tree, $\sigma(p^{k+1}) = (1+p)\sigma(p^k) - p\sigma(p^{k-1})$. Jarník: $\int E_4^2 \approx (2/3)\pi^2 X^3$. Walfisz: $E_4 = O(t\ln^{2/3} t)$; $\Omega(t\ln\ln t)$.
- Hurwitz: multiplicative norm only in dimensions 1, 2, 4, 8. Heegner/Stark: exactly 9 imaginary quadratic fields with $h=1$ ($D = -3, -4, -7, -8, -11, -19, -43, -67, -163$).
- $abc$ records (verified exactly): $q = \ln c / \ln\operatorname{rad}(abc)$. All-time record (Reyssat, 1987): $2 + 3^{10}\cdot 109 = 23^5 = 6{,}436{,}343$ ($q = 1.62991168$); de Weger: $11^2 + 3^2\cdot 5^6\cdot 7^3 = 2^{21}\cdot 23 = 48{,}234{,}496$ ($q = 1.62599052$). ABC@home exhaustively cleared $c < 2^{63} \approx 9.22\times 10^{18}$ with no triple exceeding $1.62991168$.

---

## 4. Verified results [N]

### 4.1 $\mathbb{Z}^2$ (circle) & 2D prime smoothing $G_2$
- $\operatorname{rms}(E)/t^{1/4} \approx 1.59$ across all tested scales ($1.5867\text{--}1.5938$ up to $2\cdot 10^6$; samples to $10^{16}$). Cramér prediction from $\sum_{n\le 2\cdot 10^6} r_2^2 n^{-3/2} = 50.0456$: $1.592$.
- Exhaustive scan of integer $t \le 10^{10}$: $\max|E|/t^{1/4}$ per decade ($10^3\dots 10^{10}$): $5.78, 6.43, 7.40, 8.10, 8.28, 9.35, 9.30$ (earlier: $3.54, 4.27, 4.89$). Negative extremes deeper than positive ($+6.30$ vs $-9.30$ in last decade). "Long gaps before minima" failed (gaps 5–33).
- Mean-square shares of $\sum r_2^2 n^{-3/2}$: $n=1$ $31.9\%$, powers of 2 $17.5\%$, primes $4k+1$ $20.9\%$, rest $13.4\%$, $2p$ $7.4\%$, $pq$ $4.6\%$. Squarefree $n$: $78.5\%$.
- **2D $G_2 = 8(\pi_{1,4} - M)$ up to $N = 10^8$ (2×T4 `nvcc`, `75.7 s`):**
  - `Primes - 0.5*Li`: `mean/rms` $\approx -0.98$ everywhere (`rms(G)/rms(E2)` grows $7.55\times \to 31.19\times$).
  - `Primes - 0.5*R`: **still** biased (`mean/rms = -0.920 to -0.946`, `rms(G)/rms(E2)`: $2.92\times \to 15.93\times$) because *all* odd prime squares ($p \equiv 1$ and $p \equiv 3 \pmod 4$) satisfy $p^2 \equiv 1 \pmod 4$, requiring double the $-\frac{1}{4}\operatorname{Li}(\sqrt{t})$ Chebyshev correction.
  - **Exact $M_{1,4}(t)$** ($= \sum_{\text{odd } m} \frac{\mu(m)}{m}\big[\frac{1}{2}\operatorname{Li}(t^{1/m}) - \sum_{\text{even } k \ge 2}\frac{1}{k} R(t^{1/(mk)})\big]$): removes the bias cleanly (`mean/rms`: $+0.065, +0.075, -0.077, -0.110, +0.192, -0.143$ across decades $10^3\dots 10^8$), matches $\Pi_{1,4} - \frac{1}{2}\operatorname{Li}$ above $10^5$, gives `corr(G, E2) -> +0.0003`, and `rms(G)/rms(E2)` grows slowly ($1.23\times \to 1.52\times \to 2.62\times \to 3.26\times \to 4.89\times \to 5.38\times$).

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
  - Ideal splitting types $(e, f, g)$ match $(\mathbb{Z}/m\mathbb{Z})^\times$ element-order divisors (from `3` total types at $m=3,4,8,12$ up to `10` at $m=37$). First non-PID is $m = 23$ ($h=3$, e.g. $p=47$ has 22 non-principal prime ideals of norm 47).

### 4.6 Resources and complexity
- Largest primes $< 2^k$: $251, 65521, 4294967291, 2^{64}-59$. Segmented sieve $\approx 0.9\cdot 10^9/s$; $\pi(10^{10}) = 455052511$ in $11.65\text{ s}$.
- `2× Tesla T4` benchmarks vs. 4-core CPU: `nvcc` 128-bit `__uint128_t` reaches `~20.4M pairs/s` on $x^2+z^3$, `243×` speedup on 60-bit `rad()`, `108×` on branching dial, `22×` on $G_P$ `Ei(x)` evaluation.
- [T] Largest prime printed by halting programs $\le L$ is finite but uncomputable; non-halting generators have no maximum.

### 4.7 $abc$ experiments (all verified on `2×T4` with `nvcc` `__uint128_t`)
- Full scan $c < 4\cdot 10^8$: 31 triples with $q > 1.4$ (25 below $10^8$, 17 below $10^7$).
- Coprime $x^2 + y^2 < 10^8$: 23.9M pairs, mean $q = 0.545$, 194 with $q>1$, max $1.3556$ ($512^2 + 59^2 = 5^6\cdot 17$). Gaussian $n \le 10^{32}$ ($\omega \le 3, p \le 200$): max $1.3817$ ($186688^2 + 23409^2 = 5^{13}\cdot 29$), nothing $>1.3$ in $[10^{24}, 10^{32})$.
- **Gaussian $[10^{32}, 10^{36})$, primes $\le 400$, $\omega \le 3$ (`72.7 s`, `15.63M` branch evals):**
  - $\omega \le 2$: **0 hits** with $q > 1.15$.
  - $\omega \le 3$: **6 hits** with $q > 1.15$, max **`q = 1.2249`** ($885403024721928171^2 + 446684647^2 = 7.839\times 10^{35}$).
- **$a = x^2, b = z^3 \le 10^{12}$ (`519.0 s`, `5.11×10^9` pairs):** 26 hits $> 1.25$ (11 $> 1.30$); top: **`q = 1.5471`** ($243^2 + 7^3 = 59{,}392$), **`1.4433`** ($1^2 + 80^3 = 512{,}001$), **`1.3932`** ($6561^2 + 6272^3 = 246{,}770{,}882{,}369$), **`1.3556`** ($59^2 + 64^3$), **`1.3469`** ($11^2 + 5309^3$), **`1.3453`** ($12005^2 + 8192^3$).
- **$a = x^3, b = z^4 \le 10^{15}$ (`208.7 s`):** 5 hits $> 1.30$; top: **`q = 1.4433`** ($80^3+1^4$), **`1.3932`** ($6272^3+81^4$), **`1.3614`** ($4459^3+1587^4$), **`1.3176`** ($8^3+1^4$), **`1.3004`** ($42527^3+9^4$).
- **$a = x^2, b = z^5 \le 10^{13}$ (`168.5 s`):** 4 hits $> 1.30$; top: **`q = 1.4551`** ($3993^2 + 128^5 = 19^5\cdot 13883$), **`1.4410`** ($207^2 + 31^5$), **`1.4090`** ($7^2 + 83^5$), **`1.3611`** ($2048^2 + 3^5$).
- [I] Structural pattern: higher-power families ($x^2+z^5, x^3+z^4$) push $q$ up to $1.455$ by forcing a high prime power onto $c$ as well, whereas overall records ($1.6299, 1.5471$) concentrate exponents on two terms and leave the third tiny ($2$, $7^3$).

---

## 5. Errors & pitfalls found and corrected (avoid repeating)
1. Old $\Delta$ was bias, not fluctuation; "10–20× compensation" was wrong.
2. Polynomial-in-$1/\ln t$ smoothing gave a common artifact across all classes (even a 23-element class correlated 0.95).
3. $\Phi_M$ for large $M$ was dominated by accumulated model bias.
4. Compiler-hoisted benchmark fixed with volatile input; always check `mean/rms` before interpreting.
5. `G_P` `mean/rms` is not identically 0 per window; naive `0.5*R(t)` in 2D leaves `-0.93` Chebyshev prime-square bias unless all even-power terms are inverted (`Exact R14`).
6. In the linear dial $b(p) = 2 + \alpha(p-1)$, truncated $1/\ln^k t$ Selberg–Delange series and truncated $p^{-s}$ Euler tails leave $O(t^2/\ln^k t)$ errors; unwrapped `Box` contours require full $y=p^{-s}$ zeta extraction and continuous phase unwrapping.
7. In $\mathbb{Z}^4$ cofactor summation $G_m(t)$, evaluating $M_R(t/m)$ at integer $\lfloor t/m \rfloor$ or subtracting an uncompensated $M_R(p_{\text{cut}})$ creates $O(m)$ bias that blows up for large $m$.
8. In real quadratic fields, truncating $(x, y)$ boxes breaks multiplicativity and huge Pell units ($D=991$) cannot be looped directly; use Gauss–Lagrange reduced indefinite cycles + narrow class-group composition.
9. Technical CUDA/C catches: `np.ascontiguousarray()` before `cuda.to_device` on strided slices; `#include <stdint.h>` in `nvcc`; `__float128` / 80-bit `long double` for $N_4(t)$ up to $5\cdot 10^8$; check `rad % v != 0` inside Pollard-rho prime-square splitting; `sp.gcdex(a,b)` returns `(u, v, g)`.

---

## 6. Open items / next steps
- **Primary next step:** Attacking the $abc$ world record ($q > 1.62991168$) above $c > 2^{63}$ (using user's upcoming approach / algebraic / LLL / modular strategies).
- **Remaining earlier items:**
  - Dense-band maxima tests with many more realizations; exhaustive 4D/2D scans beyond $10^{10}$.
  - Higher-dimensional / non-maximal ring rule counts (e.g., $\mathbb{Z}[\sqrt{-3}]$-type orders, Hurwitz orders, octonion/Cayley integers).
  - Adelic separation test on $E(t)$ (multiplicative amplitudes vs. Euclidean phases).