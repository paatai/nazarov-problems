# Paper audit 1: `paper/uncentered-maximal-dimension/`, version 1

Paper Auditor 1, working independently; no other auditor's report was read. Audited files: `main.tex`
(md5 `e0cb2ad0c73ab104a38942ab3caf643a`, confirmed) and `main.pdf` (md5 `48462aefbb859ede9cd0914e49c2e904`, working
tree), source commit 5ee93ba5. I read `STATUS.md` and, in `targets/uncentered-maximal-dimension/`, `AUDIT.md`,
`constructor_A.md`, `audit_hostile_A.md` and `blind_reconstruction_A.md`. Scratch code and its outputs are in
`code_audit1/`. I made no git writes and did not edit `main.tex`.

## Verdict: PASS WITH FIXES

All theorems and proofs are correct. This covers Theorems A–E, Lemmas 2.1–2.2, Remark 2.3, Remarks 4.1–4.2, the
slab formula in Remark 7.1, and the κ_n bounds. The 14 required fixes (F1–F11, with F7 and F9 in several parts)
do not touch any theorem. They concern:

* **Attribution to Trotter (F1–F6).** I obtained Trotter's paper and checked it against the text. The quotation is
  not verbatim, and the introduction says more about Bennett and Sharpley's motivation than Trotter does. The
  Ganter–Sands credit for the two-hole example and the omitted proof of Theorem 5 are not mentioned. "Needs" is used
  for scale ratios and a voxel count that are only those of Trotter's construction.
* **Two false heuristic or numerical claims in §7.1.**
  * F10: R_p(1_B) does **not** grow like 2^{n/2} up to lower-order factors. The paper's own Table 2 gives rates of
    about 1.61ⁿ, 1.53ⁿ and 1.45ⁿ at p = 1.5, 2, 4. A large-deviation version of the paper's heuristic gives limiting
    rates 1.612, 1.540, 1.466, all above √2.
  * F9: "No tested ball family has ratio decreasing in n" is false. The slab ratio drops from n = 1 to n = 2 at
    p = 1.5 and p = 2, and the same paragraph quotes 2.98 < 3.
* **Slab values at p = 4 (F11).** The quoted values are about 0.3% too high, from the trapezoid rule in
  `code/ball_slab.py`.
* **Exact verification (F7).** The description of the 7 exactly verified partitions is inaccurate.
* **Prior bound (F8).** The bound (1+λ)ⁿ−1 is called "previously recorded", but it was recorded only in the
  project's own openness check.

The formal requirements are met: author line, `pdfauthor`, acknowledgment, no company names, and a clean 12-page
rebuild.

## Required fixes

Each old text below occurs exactly once in `main.tex`. `code_audit1/check_fixes.py` checks this, applies all fixes
to a scratch copy under `/tmp`, and rebuilds it cleanly (output in `code_audit1/check_fixes.txt`).

### F1. §1.3, after Theorem B: what Trotter records about Bennett and Sharpley

Trotter's only statement on the origin of the problems (§4, p. 321) is: "The problems discussed in this paper were
proposed by Bennett and Sharpley [1] who tried to extend the elementary result that every bounded open subset S of
ℝ¹ can be tiled by closed intervals each of which touches the boundary of S." He mentions no maximal function and no
level-set inequality. §5.1 of the paper says itself that "we do not know which maximal inequality Bennett and Sharpley
had in mind". So "it is the motivation … as recorded by Trotter" overstates the source.

**Old**
```latex
is known in substance: it is the motivation of a tiling problem of Bennett and Sharpley, as recorded by Trotter \cite[\S4]{Tr85}.
```
**New**
```latex
is known in substance, as the higher-dimensional form of the rising sun argument; Trotter \cite[\S4]{Tr85} records that the tiling problems were proposed by Bennett and Sharpley \cite{BS79}, who tried to extend the one-dimensional tiling result, but he states no maximal inequality.
```

### F2. §5.1: the quotation from Trotter is not verbatim

Trotter writes "elementary result", not "argument", and "touches the boundary of S".

**Old**
```latex
``who tried to extend the elementary argument that every bounded open subset of $\R^1$ can be tiled by closed intervals each of which touches the boundary''. That one-dimensional argument is the rising sun argument behind Lemma~\ref{lem:levelset} and $(\FPL_{1,1})$.
```
**New**
```latex
``who tried to extend the elementary result that every bounded open subset $S$ of $\R^1$ can be tiled by closed intervals each of which touches the boundary of $S$''. That one-dimensional result is, in substance, the rising sun argument behind Lemma~\ref{lem:levelset} and $(\FPL_{1,1})$.
```

### F3. §5.1, Theorem 3 bullet: credit Ganter and Sands

Trotter (§4): "Bernhard Ganter and Bill Sands (as communicated by George McNulty) produced an example with two holes;
the proof given here for THEOREM 3 is a simplification of their argument."

**Old**
```latex
\item \cite[Theorem~3]{Tr85}: the set $S=(-100,100)^2$
```
**New**
```latex
\item \cite[Theorem~3]{Tr85}, whose proof Trotter describes as a simplification of an argument of B.~Ganter and B.~Sands: the set $S=(-100,100)^2$
```

### F4. §5.1, Theorems 4 and 5 bullet: the proof of Theorem 5 is not given in Tr85

Trotter (p. 321): "In the interest of brevity, we do not include the details of the proof of THEOREM 5 since it is a
straightforward extension of the previous result." Theorem 4 is the result for rectangles. A reader should know that
the n-dimensional statement is not proved in the cited source.

**Old**
```latex
can be tiled by \emph{boxes} touching the boundary. This is the global counterpart
```
**New**
```latex
can be tiled by \emph{boxes} touching the boundary (Theorem~4 is the planar case with rectangles; for Theorem~5 Trotter omits the details of the proof as a straightforward extension). This is the global counterpart
```

### F5. §5.2, last sentence: "needs" claims an unproved necessity

The ratios 1:100:20000 (hole, gap, outer side) are those of Trotter's construction. I confirmed them: holes of side
0.01, 1 apart, in a square of side 200. Nobody has shown that smaller ratios cannot work.

**Old**
```latex
The obstruction in Trotter's examples needs extreme ratios of scales, about $1:100:20000$ for hole, gap and outer side.
```
**New**
```latex
Trotter's examples use extreme ratios of scales, about $1:100:20000$ for hole, gap and outer side; we do not know whether such ratios are needed.
```

### F6. §5.3, after Table 1: same issue

**Old**
```latex
while Trotter's planar counterexample needs about $1.6\cdot10^9$ voxels.
```
**New**
```latex
while Trotter's planar counterexample has about $1.6\cdot10^9$ voxels.
```

### F7. Table 1 (hostile row) and §10: what was checked in exact arithmetic

`code/verify_partitions.py` does not check partitions produced by the original or hostile runs. Those were not
stored. It re-solves the integer program with an independent list of cubes and checks those new solutions exactly.
Of its 7 sets, 6 come from the original runs (`disc_R23`, `3d:ball_R4.6`) or the hostile adversarial runs
(`sq20_hole_9_9`, `sq20_hole_5_9`, `3d_cube8_hole`, `4d_cube6_hole`). The seventh, `sq16_two_holes`, appears in
neither run.

**Old (F7a, Table 1)**
```latex
$7$ partitions, from the original and the hostile runs, checked in exact integer arithmetic
```
**New (F7a)**
```latex
$7$ partitions, recomputed with an independent list of cubes for $6$ sets of the original and hostile runs and for one further square with two holes, checked in exact integer arithmetic
```
**Old (F7b, §10)**
```latex
and the exact integer verification of $7$ partitions.
```
**New (F7b)**
```latex
and the exact integer verification of $7$ recomputed partitions.
```

### F8. §1.3, after Theorem E: "previously recorded"

`problems/N029-…/problem.tex` describes (1+λ)ⁿ−1 as an "Elementary observation recorded in the openness check (not
from a paper)". A reader will take "previously recorded" to mean the literature. Also, M₀f = f holds only for the
fixed-point f of Theorem E(b), so the sentence should say so.

**Old**
```latex
The bound previously recorded for (b) is $(1+\lambda)^n-1$, which follows from $M_\lambda f\le(1+\lambda)^nM_0f$ and $M_0f=f$.
```
**New**
```latex
The elementary bound $(1+\lambda)^n-1$ for (b), which we did not find in the literature, follows from $M_\lambda f\le(1+\lambda)^nM_0f$ and $M_0f=f$ for this $f$.
```

### F9. Abstract, §1.3 and §7.1: the slab ratio is not monotone in n

In the ball basis the slab ratio is (p+1)/(p−1) at n = 1, that is 5 and 3 at p = 1.5 and 2. At n = 2 it is 4.674
and 2.983: stored `code/ball_slab.json`, and my independent computation 4.6747 and 2.9835
(`code_audit1/audit1_checks.txt` [3]). At p = 4, and in every other stored ball sequence (ball indicator, n = 1–320;
slabs, n = 2–800), the ratios increase. Every tested family does tend to infinity: Theorem D(a),(b) proves this for
radial non-increasing functions and for slabs.

**Old (F9a, abstract)**
```latex
and it grows with $n$ in every family we tested;
```
**New (F9a)**
```latex
and in every family we tested it tends to infinity with $n$;
```
**Old (F9b, §1.3, after Theorem D)**
```latex
Every family we tested grows with $n$.
```
**New (F9b)**
```latex
In every family we tested the ratio tends to infinity with $n$, though not always monotonically (Section~\ref{sec:balls}).
```
**Old (F9c, §7.1, end of first paragraph)**
```latex
No tested ball family has ratio decreasing in $n$.
```
**New (F9c)**
```latex
Apart from this step from $n=1$ to $n=2$ for slabs at $p=1.5$ and $p=2$ (from $5$ to $4.67$ and from $3$ to $2.98$), no tested ball family has ratio decreasing in $n$.
```

### F10. §7.1: R_p(1_B) does not grow like 2^{n/2} up to lower-order factors

Table 2 itself contradicts the sentence. From the stored values in `code/ball_indicator.json`, R_p(1_B)^{1/n} at
n = 320 is 1.6109, 1.5325 and 1.4469 for p = 1.5, 2, 4. The successive rates (R_p(320)/R_p(160))^{1/160} are 1.610,
1.537 and 1.460, and they still increase with n at p = 2 and 4. Under 2^{n/2}·(lower order), these would tend to
√2 = 1.414.

The paper's heuristic misses that R_t → √2 is not uniform in t. A ball has density about e^{−αn} in B exactly when
max_y min(1−y², r²−(y−a)²) ≥ q r², with q = e^{−2α}. Maximising a + r gives the limiting radius
R(α) = √(1 + (1+√(1−q))²/q), which exceeds √2 by order √α. Hence (1/n) log R_p(1_B) → sup_α [log R(α) − pα],
giving limiting rates 1.612, 1.540 and 1.466. Two checks support this:

* the numerical R_t at α = 0.05 is 1.674 (n = 320) and 1.692 (n = 1280), against the limit 1.7006;
* the limiting rates agree with the Table 2 trend.

Details are in `code_audit1/audit1_checks.txt` [2].

**Old**
```latex
Thus $R_p(\one_B)\approx\int_0^1pt^{p-1}R_t^n\,dt$ grows like $2^{n/2}$ up to lower-order factors, in accordance with Theorem~\ref{thmD}(a).
```
**New**
```latex
By Theorem~\ref{thmD}(c), $R_p(\one_B)=\int_0^1pt^{p-1}R_t^n\,dt$, which grows exponentially, at least like $2^{n/2-p}$ by Theorem~\ref{thmD}(a). The rate is larger than $\sqrt2$: the values in Table~\ref{tab:ball} give $R_p(\one_B)^{1/n}\approx1.61$, $1.53$, $1.45$ at $n=320$ for $p=1.5$, $2$, $4$, because the convergence $R_t\to\sqrt2$ is not uniform in $t$ and, heuristically, levels $t$ that are exponentially small in $n$ dominate the integral.
```

### F11. §7.1: slab values at p = 4 are about 0.3% too high

`code/ball_slab.py` integrates 2∫p t^{p−1}R_t dt with the trapezoid rule in L = −log t. Its spacing reaches about
0.16 near L = 0.5, which overestimates the integral at p = 4. Its own n = 1 value is 1.6726, against the exact
5/3 = 1.6667.

The R_t values themselves agree with mine to 10⁻¹⁰. With Gauss–Legendre quadrature in L, confirmed with
12 panels × 40 nodes, I get the following (`code_audit1/slab_quadrature_check.txt`):

| n | p = 1.5 | p = 2 | p = 4 | paper |
|---|---|---|---|---|
| 10 | 2.2119 | 1.4066 | 0.8350 | 2.2115, 1.4063, 0.8377 |
| 100 | 2.2249 | 1.4059 | 0.8203 | 2.2242, 1.4054, 0.8226 |
| 800 | 2.2274 | 1.4064 | 0.8188 | 2.2264, 1.4059, 0.8211 |

The same quadrature reproduces 5, 3, 5/3 at n = 1. The corrected n = 800 values are closer to
C(p) = 2.2278, 1.4065, 0.8186, which I confirmed. Also rerun `code/ball_slab.py` with a finer quadrature, or state
in §10 that these values were recomputed, so that `code/` matches the text.

**Old**
```latex
is $2.2115$, $1.4063$, $0.8377$ for $n=10$, $2.2242$, $1.4054$, $0.8226$ for $n=100$, and $2.2264$, $1.4059$, $0.8211$ for $n=800$.
```
**New**
```latex
is $2.212$, $1.407$, $0.835$ for $n=10$, $2.225$, $1.406$, $0.820$ for $n=100$, and $2.227$, $1.406$, $0.819$ for $n=800$.
```

## Optional suggestions (not required)

1. **Remark 4.1.** "so this gives nothing" could read "so this gives nothing new". With C = B(n), Theorem B(ii)
   gives p/((p−1)B(n)). This is non-trivial for p close to 1 but always weaker than the bound
   1 + 1/((p−1)B(n)) of [IJN].
2. **§7, proof of Theorem D(b).** The slab fraction is exactly √(2/3) = 0.81650 at n = 1, slightly below 0.8165, and
   0.8183 or more for 2 ≤ n ≤ 200. "At least √(2/3) ≈ 0.8165" would be exact.
3. **§6, cross-polytope heuristic.** Write "a typical point x of {‖x‖₁ = ρ}". The threshold
   1/min_k E|X − kU| = 1.31070 (X exponential, U uniform) assumes exponential-like coordinates and fails at
   x = ρe₁.
4. **Problem 9.1.** The octahedron is not a voxel set; "voxel approximations of the octahedron" fits Definition 1.1.
5. **§5.1, Theorem 6 bullet.** A clearer phrase than "drilled as two deep holes into a box" is: "the box
   [−100,100]²×[0,1001] with the two holes of S, times [0,1000], drilled from its bottom face".
6. **[BS79].** Trotter's reference adds "In: Harmonic Analysis in Euclidean Spaces, Proceedings of Symposia in Pure
   Mathematics 35".
7. **Credits paragraph.** "(the Bennett--Sharpley problem as recorded in \cite[\S4]{Tr85})" is accurate, but should
   stay consistent with F1.
8. **κ_n.** κ_n(λ) has the closed form d(d+λ)^{n−1}, with d = √(1+λ²/n²) − λ/n, from the interior critical point.
   This makes the expansion in the remark after Theorem E(b) immediate. Checked numerically in
   `audit1_checks.txt` [8].
9. **Reproduction notes for `code/`.** The stored outputs reproduce under the conditions of §10 (record §7), but two
   facts would help anyone rerunning them. First, the stored `run_fpl.txt` has refinement levels k = 1, 2 only, which
   corresponds to `python3 run_fpl.py 1 2`. The script's default arguments also run k = 4, adding 14 lines, all with
   τ = 1. Second, pinning `verify_partitions.py` to one core with `taskset` makes HiGHS stall on the disc case far
   past the script's 60 s limit. Unpinned, the same case finishes in 15 s.
10. **Remark after Theorem E(b).** "Agrees with κ₃(λ) to 5·10⁻⁶" is slightly optimistic. The stored and rerun
    grid suprema differ from κ₃ by 3.3·10⁻⁶, 3.8·10⁻⁶ and 5.5·10⁻⁶ at λ = 0.03, 0.1, 0.3. "To 6·10⁻⁶" would
    be exact.

## Record of checks

### 1. Theorem A (cubes: no growth)

Line by line:

* **Slab part.** M F_T ≤ Mf ⊗ 1, since ⟨F_T⟩_{Q×I} ≤ ⟨f⟩_Q.
* **Cap bound.** G(x,u) ≤ min{‖f‖_∞, ‖f‖₁ max(u, |x|_∞−1)^{−n}}. I re-derived the x-integral
  ≲ min{1, u^{n−np}}.
* **Cap terms.** The three ranges u < 1, 1 ≤ u ≤ T and u > T give O(1 + log T + T^{n+1−np}) = o(T).
* **c_cube(1,p) = p/(p−1).** This follows from Lerner [Le10, §4] together with the one-dimensional
  near-extremizers of [N24, Theorem 1.2], which I checked in `paper/maximal-lower-bound/main.tex`.
* **Monotonicity in n.** It follows from the density argument (Lemma 2.1) and the slab tensorization.

### 2. Level-set lemma and Theorem B

Correct:

* the layer cake and Tonelli computation, and Remark 2.3;
* facts (F1)–(F3), including |∂U_t| = 0 off a countable set;
* the outer dyadic approximations V_j, with Ū ⊂ int V_j, V_j decreasing to Ū, and |V_j| → |U|;
* the key step: each Q ∈ 𝒬(V_j) contains y ∉ int V_j ⊃ U, so ⟨f⟩_Q ≤ Mf(y) ≤ t;
* the passage to general t from the right;
* (ii) via Lemma 2.1;
* (iii) via open G ⊃ E, the weak (1,1) constant 3ⁿ for uncentered cubes, and limits in δ, η and t′ ↓ t;
* FPL_{1,1}.

Only (FPL_{n,C}) is assumed, applied to the sets V_j. Remark 4.1 (Besicovitch, η = 0) and Remark 4.2 (duality,
labelled heuristic, with gaps stated) are correct as stated.

### 3. Trotter, Ann. NY Acad. Sci. 440 (1985) 304–322

I obtained the scan from the author's web page. It was read in `/tmp` only and is not stored in the repo. Checked:

* the definition of a tiling by cubes touching the boundary (P1–P4);
* Theorems 1–2 (disc, annulus) and Theorem 3 with its exact geometry: (−100,100)² minus two closed squares of side
  0.01 centred at ∓0.505 on the x-axis. After scaling by 200 this is a 40000² voxel square, so 1.6·10⁹ voxels, with
  2×2 holes 200 voxels apart;
* Theorems 4–5 (boxes; the proof of Theorem 5 is omitted, see F4);
* Theorem 6 (n ≥ 3, the 3-D example as described), and the unproved octahedron remark (correctly labelled);
* §4 on Bennett–Sharpley and Ganter–Sands (F1–F3).

The statement that the tiling version of (FPL_{n,1}) is false for every n ≥ 2 is correct: Theorem 3 for n = 2,
Theorem 6 for n ≥ 3. The aside on Trotter's set satisfies (FPL_C) with C = 1 + ε²/|V| as stated: fill one hole,
then use Theorem 2.

### 4. Theorem C

* **(a)** Mf(x) ≥ the average over the K-ball B_K(0, ‖x‖_K). The substitution u = sⁿ reduces this to the
  one-dimensional reverse Hardy inequality for non-increasing ψ. The citation is checked: Bergh, Burenkov and
  Persson, *Best constants in reversed Hardy's inequalities for quasimonotone functions*, Acta Sci. Math. (Szeged)
  59 (1994), 221–239, verified against the journal PDF. Their Theorem 3.1(I) and (III), with β = α = 0, give
  ‖H₁f‖_p ≥ (p/(p−1))^{1/p}‖f‖_p for non-increasing f and p ≥ 1, which is exactly what is used.
* **(b)** The truncation argument is correct, including the polar decomposition in the ℓ^∞ distance and the
  exponents.
* **(c)** R_p(g^{⊗n}) ≥ ρ(g)ⁿ holds because the supremum over product cubes of a fixed side factorizes. For
  ρ(1_{[0,1]}): when s ≤ 1, ‖m_s g‖_p^p = 1 + 2s/(p+1); when s ≥ 1, it is s^{−p}(2s − 1 + 2/(p+1)), which is
  decreasing in s. The maximum is (p+3)/(p+1), at s = 1. Numerically: 1.8, 1.6667, 1.4 at p = 1.5, 2, 4; Gaussian
  1.6939, Laplace 1.6429 (paper about 1.69 and 1.64).

### 5. Balls (Theorem D, Remark 7.1, Table 2)

* **(a)** The half-ball computation is correct.
* **(b)** The Chebyshev step gives P(|Z| < a) ≥ 1/2 with r₀ = ½√((n+2)/2). The measure count and the bound
  2^{−p}√((n+2)/2)(1 − r₀/R)^{n−1} are correct.
* **(c)** Correct: the annuli swept under rotation, a − r < 1, the union with B, and M1_B ≤ 1, together with the
  hostile audit's m6 fix (open balls, continuity of the density).
* **Remark 7.1** is correct: free motion in x′, radius bound D_t/2, sandwich, dominated convergence, and the weak
  (1,1) tail.
* **Table 2, recomputed independently.** I used slice integrals in x₁ (scipy quad, cross-checked against mpmath to
  12 digits) and bisection on the reach a + r with an inner maximisation over r. This differs from the code's
  incomplete-beta lens volumes with bisection on the centre. All ten R_{1/2}, R_{1/10} entries agree to 4 decimals
  (n = 5: 1.572367 and 2.495369; n = 80: 1.423100 and 1.538676; n = 320: 1.416426 and 1.470203).
* **Other numbers.** The R_p(1_B) entries match the stored output, and the 2^{n/2−2} column is correct.
  C(p) = 2.22778, 1.40647, 0.81864 (mpmath).
* **Labels.** The conjecture is labelled as a conjecture, and the evidence is labelled "evidence only".
* **Problems found.** F9, F10, F11.

### 6. Question (b) (Theorem E, Remark 8.1)

* **(a)** The enlargement argument is correct; central symmetry is used in the triangle inequality.
* **(b)** The Newton potential values are correct: |c|^{2−n} if |c| ≥ r, and (nr² − (n−2)|c|²)/(2rⁿ) otherwise.
  So are the case analysis s ≥ 1 / s < 1 and the superposition over the sphere. κ_n is in the blind's simplified
  form, without the redundant second term.
* **Size bounds.** Checked on n = 3–300 and 400 values of λ ≤ 1/6, with no violations. The maximum of
  (κ − 1 − (n−2)λ)/(2n²λ²) for λ ≤ min(1/6, 1/(2n)) is 0.29.
* **Expansion.** The coefficient (n−2)(n²−3n+1)/(2n) is confirmed. The table values 1.0100, …, 8.3674 are
  confirmed by the closed form and by a grid maximum.
* **Remark 8.1.** All three thresholds and the expansion 1 − (2/(np)) log(p/(p−1)) + O(n^{−2}) are correct.
* **Open problems.** Accurate.

### 7. Numerics: reruns

I reran in scratch copies under `/tmp` at `nice -n 10`, with BLAS threads 1. The first pass also pinned each
script to one core. That stalled the HiGHS integer programs, so the two scripts that depend on them were rerun
without pinning. Everything reproduces.

* **First pass (`rerun_cheap.sh` → `rerun_cheap.txt`).**
  * The stdout of `check_constants.py`, `kls_check.py`, `kls_check_refined.py` and `ball_indicator_exact_t.py` is
    identical to the stored files.
  * The rewritten files `const_checks.txt`, `fpl3d.txt`, `check_constants.json`, `lambda_newton.json`,
    `cube_products.json`, `kls_check.json` and `check_lens.json` are byte-identical to the stored ones.
  * `milp_integral.txt` differs only in one timing (2.0 s against 2.1 s).
  * `run_fpl.txt` is identical apart from timings and 14 extra k = 4 lines, all with τ = 1 (optional suggestion 9).
  * The values quoted in the paper are reproduced, for example κ_n, ‖M_λf‖₄/‖f‖₄ − 1 = 0.0136, 0.0453, 0.154,
    ρ ≈ 1.69 and 1.64, and slab fraction ≥ 0.8165 (rounded).
  * Pinned, `verify_partitions.py` hit the 900 s limit and `trotter_test.py` was stopped after 664 s. Neither
    rewrote its JSON file, so the "byte-identical" lines for `verify_partitions.json` and `trotter_test.json` at
    the end of the log compare the stored files with themselves and mean nothing.
* **`verify_partitions.py`, the exact-verification script (`rerun_verify_partitions.sh` →
  `verify_partitions_rerun.txt`).** Unpinned, it finishes in 18 s with exit code 0. The enumeration comparison is
  identical (0 mismatches of 60). All 7 partition records are identical to the stored ones apart from timings, each
  with `verified_exact: true`; this includes the disc with |V| = 1708 and 101 pieces. With one process per case
  (`verify_partitions_percase.txt`), cases 1–6 also reproduce pinned. The disc case stalls pinned for 600 s but
  finishes unpinned in 15 s with the stored record.
* **`trotter_test.py` (`rerun_trotter_test.sh` → `trotter_test_rerun.txt`).** Unpinned, with a 600 s limit. The six
  stored records, from `sq32_two_holes_gap6` to `sq64_two_holes_gap16`, reproduce exactly: the same volumes, cube
  counts and partition flags, and the same excess to every printed digit. The seventh instance, (64, 32), was cut
  off at 600 s, as the stored note reports for that instance.
* **Table 1 counts against the stored outputs.**
  * Original: 453 sets (33 + 10 + 10 + 300 + 100). The integer program returned a partition in all 93 runs, and
    max |τ − 1| ≤ 9·10^{−15}.
  * Hostile: 134 sets (115 + 13 + 6), integer-program partitions in 133 (`3d_cube13_hole_center` hit its limit), and
    max |τ − 1| ≤ 10^{−11}.
  * Blind: 846 planar (46 structured + 800 random) plus 8 in ℝ³, and 3 integral MILP partitions.
  * Total 1441 > 1400. The wording "floating-point solver output" for the original row is accurate.

### 8. Scope and credit

* **Abstract.** It matches Theorems A–E, apart from F9a. "1400" is correct and the open problem is stated as open.
* **Credit.**
  * The cube upper bound and the tiling-to-inequality reduction are called known in substance (but see F1).
  * Monotonicity in n, the fractional relaxation, the ball bounds and the small-λ bound κ_n are called new "as far
    as we can tell".
  * The level-set lemma is credited to Lerner and IJN.
  * The reverse Hardy inequality is credited to Renaud and BBP.
* **Open problems.** Accurate. Apart from F8, I found no overclaim.

### 9. Formalities

* **Author.** The author line is exactly `Curated by Paata Ivanisvili`, and `pdfauthor` is the same (pdfinfo:
  "Curated by Paata Ivanisvili").
* **Acknowledgment.** Exactly "This work was done with Grok Bot and Cursor agents."
* **Company names.** None in `main.tex` beyond the prescribed acknowledgment; none in `code/` or `code_audit1/`.
* **Rebuild.** A clean rebuild in `/tmp/audit1_build` (pdflatex ×4) has no warnings, overfull or underfull boxes,
  or undefined references. It has 12 pages, and its text (pdftotext) is identical to the stored `main.pdf`.

## Files in `code_audit1/`

* `rerun_cheap.sh`, `rerun_cheap.txt`: the first rerun of the cheap scripts of `code/`, pinned to one core, and its
  comparison with the stored outputs.
* `rerun_verify_partitions.sh`, `verify_partitions_rerun.txt`: the unpinned full rerun of `verify_partitions.py`.
* `verify_partitions_percase.py`, `run_percase.sh`, `verify_partitions_percase.txt`: the 7 exact checks, one process
  per case and pinned, followed by the unpinned disc case.
* `rerun_trotter_test.sh`, `trotter_test_rerun.txt`: the unpinned rerun of `trotter_test.py`.
* `audit1_checks.py`, `audit1_checks.txt`: independent checks of Table 2, the growth rate (F10), small-n slabs (F9),
  C(p), the slab fraction, ρ, the cross-polytope threshold, κ_n and Remark 8.1.
* `slab_quadrature_check.py`, `slab_quadrature_check.txt`: the slab ratios of §7.1 with Gauss–Legendre quadrature
  (F11).
* `check_fixes.py`, `check_fixes.txt`: checks that each old text is unique, applies all fixes to a scratch copy, and
  rebuilds it.

## Confirmation round (revision 1)

Revision 1 is commit 2e58be25. `main.tex` has md5 `37e0613f4a3393bed4ad152c3c01a2e1` (confirmed); `main.pdf` in the
working tree has md5 `023a17b6922abe35f8f6ea74c6e34775` and 12 pages. I read the Revision 1 section of `STATUS.md`
and the full diff of `main.tex` against version 1 (5ee93ba5). I did not read `AUDIT_paper_2.md`: I checked its fixes
as they appear in the diff, against the sources. I made no git writes and did not edit `main.tex`.

### Verdict: PASS

All required fixes F1–F11 are applied correctly. The three deviations are correct, and audit 2's fixes introduce no
new error. The three new scripts reproduce their stored outputs byte for byte, and the clean rebuild meets the
formal requirements. Nothing further is required.

### The fixes of this report

* **F1–F6 (Trotter).** All applied; F1 and F5 are merged with audit 2's wording, and F2–F4 and F6 are verbatim or
  equivalent. I rechecked them against the scan of Trotter's p. 321. The quotation now reads exactly "who tried to
  extend the elementary result that every bounded open subset S of ℝ¹ can be tiled by closed intervals each of which
  touches the boundary of S." The Ganter–Sands credit and the remark that the proof of Theorem 5 is omitted are
  accurate. "Needs" is gone from both places.
* **F7 (exact verification).** "Partitions of 7 sets (2 original, 4 hostile, one further square with two holes),
  recomputed with an independent enumeration of the admissible cubes and an independent integer program" matches
  `code/verify_partitions.json` and the source: the script has its own cube enumeration (`my_cubes`) and its own
  `milp` call. The new §10 sentence is also correct. `rerun_fpl.py`, `fpl_adversarial.py`, `fpl_deep.py` and
  `trotter_test.py` import `fpl_lp_nd` (and `rerun_fpl.py` also `fpl_lp_2d`) and call its `tau`, while
  `verify_partitions.py` uses `fpl_lp_nd` only for `ball` (its two original sets), `blob` and `cubes` (the cube-list
  comparison).
* **F8.** Applied, with the credit to the project's openness check (deviation 3).
* **F9 (slab ratio not monotone).** Applied verbatim in the abstract, §1.3 and §7.1. The n = 2 values 4.6747 and 2.9835
  in `code/ball_slab_gl.txt` agree with my independent 4.6747 and 2.9835, so "from 5 to 4.67 and from 3 to 2.98" is
  right. After n = 2 every slab ratio increases (n = 3: 5.0461, 3.2290, 1.9522).
* **F10 (growth of R_p(1_B)).** Applied verbatim. The Table 2 entries at n = 320 give R_p(1_B)^{1/n} = 1.6109, 1.5325
  and 1.4469, which round to the paper's 1.61, 1.53, 1.45. The sentence added after F10 is correct as a heuristic.
  * In high dimension, the density of B in B(ae₁, r) is about (max_s ρ(s)/r)ⁿ, where ρ(s)² = min(1 − s², r² − (s − a)²)
    is the squared radius of the slice {y₁ = s}.
  * Setting this equal to t = e^{−αn} and maximising a + r gives exactly √(1 + (1+√(1−q))²/q), with q = e^{−2α}.
  * The limits sup_α e^{−pα}R(α) = 1.612, 1.540 and 1.466 agree with my values in `audit1_checks.txt` [2]. The
    successive rates in `code/ball_rates.txt` (1.6101, 1.5366, 1.4596 from n = 160 to 320) increase towards them.
  * The sentence is marked heuristic and new in the paper.
* **F11 (slab values at p = 4).** Applied verbatim. The stored Gauss–Legendre values in `code/ball_slab_gl.txt` agree
  with my `slab_quadrature_check.txt` to every printed digit. For example, at n = 10 they are 2.211938, 1.406594 and
  0.835026, against my 2.21194, 1.40659 and 0.83503. They round to the paper's values at n = 10, 100 and 800. §10
  now names the script and states the 0.3% trapezoid error.

### Deviations

1. **Count in the Table 1 hostile row (R14).** "2 original, 4 hostile, one further set" is correct.
   `disc_R23.4_N48` and `3d_ball_R4.6` come from the original runs. `sq20_hole_9_9`, `sq20_hole_5_9`, `3d_cube8_hole`
   and `4d_cube6_hole` come from the hostile adversarial runs. `sq16_two_holes` is in no LP run. This is the count of
   my F7.
2. **"Recomputed" in §5.3 (R13).** "Recomputed 7 partitions with its own code, which it checked in exact arithmetic" is
   correct: `verify_partitions.py` re-solves the integer programs and does not read stored partitions.
3. **Credit in F8.** "Noted in the openness check of this project and … we did not find in the literature" is
   accurate. `problem.tex` calls the bound an elementary observation of the openness check.

### Audit 2's fixes as applied

* **Trotter §4.** The quotation is verbatim (see F1–F6 above). "Motivation" no longer occurs in `main.tex`. "He states
  no maximal inequality" and "we do not know whether Bennett and Sharpley had a maximal inequality in mind" are
  accurate.
* **The λ → 0 qualification (§1.2, §8, Remark 8.1).** Correct.
  * Ivanisvili–Zbarsky (arXiv:1807.04399, §1) write that comparing Mf ≥ C(n)M_u f with the bound of [IJN] shows that
    the centered inequality "holds true whenever p is sufficiently close to 1", in every dimension.
  * Zbarsky (arXiv:1908.08487, §1) repeats this remark, so "(see also [Zb])" is justified.
  * Zbarsky's Theorem 1 covers d = 1, 2, every K and every p, as §1.2 states.
* **Füredi–Loeb.** "(FL, as stated in [IJN, §4.2])" is correct. The IJN arXiv source states (1.001)ⁿ ≤ B(n) ≤ 5ⁿ for
  every origin-symmetric convex body in the appendix subsection on the Besicovitch lemma. That subsection is numbered
  4.2 there, because the appendices are an unnumbered section after §4.
* **Lerner.** The locator §4 is dropped in all four places; none remains.
* **FPL only for the V_j (§4, after the proof of Theorem B).** Matches the proof. (FPL_C) is applied only in (i), to
  the V_j for f ∈ C_c⁺ and t with |∂U_t| = 0; parts (ii) and (iii) use (i).
* **Four overstatements softened.** All four new texts are correct.
  * §5.2: "use … ratios; we do not know whether milder ratios can also obstruct exact tilings".
  * §6: "appears to grow … (heuristic)", with "a typical point".
  * §5.4: "at these three levels … (numerically)".
  * §1.4: the restricted inequality "which Theorem B(iii) gives under (FPL_{n,1})".
* **Other edits.** All correct.
  * Theorem E(b) now states the range 0 ≤ λ ≤ 1/(2n). This is enough because n ≥ 3, so 1/(2n) ≤ 1/6.
  * Remark 4.1: p/((p−1)B(n)) > 1 exactly when p < B(n)/(B(n)−1), and p/((p−1)B) ≤ 1 + 1/((p−1)B) since B ≥ 1.
  * Table 2 caption: the Gauss–Legendre values match `code/ball_indicator_gl.txt`. The table entries at n = 5 and 20
    are within 0.02–1.46% of them, so "accurate to about 1.5%" holds.
  * The abstract's statement on K-radial functions, the renaming V → ξ (no V remains in §7) and the Caps sentence in
    the proof of Theorem A.
  * The Theorem 6 bullet, "voxel approximations of the octahedron", and the [BS79] entry.

### Reruns

`code_audit1/conf_rerun_ball_gl.sh` reran `ball_rates.py`, `ball_indicator_gl.py` and `ball_slab_gl.py` in a scratch
copy of `code/` under `/tmp/audit1_conf_run`. Each ran as one process, with BLAS threads 1 and `nice -n 10`. All three
exited with code 0 (wall times 0 s, 201 s and 269 s) and rewrote their outputs. `ball_rates.txt`,
`ball_indicator_gl.txt` and `ball_slab_gl.txt` are byte-identical to the stored files; the log is
`code_audit1/conf_rerun_ball_gl.txt`.

### Build and formalities

A clean rebuild of `main.tex` in `/tmp/audit1_conf_build` (pdflatex ×4) passes every check:

* no warnings, overfull or underfull boxes, or undefined references;
* 12 pages, and its text (pdftotext) is identical to the stored `main.pdf`;
* the author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor` matches (pdfinfo: "Curated
  by Paata Ivanisvili");
* the acknowledgment is exactly "This work was done with Grok Bot and Cursor agents.";
* no company names appear in `main.tex` or the new code files.

### Optional suggestions (not required)

1. **§1.3, after Theorem E.** "Explicit positive lower bounds only for λ close to 1 when n is large" holds for fixed p.
   Remark 8.1 also gives λ = 0 when p is close enough to 1, depending on n, so "for fixed p, only for λ close to 1
   when n is large" would be exact.
2. **§1.4.** The restricted inequality |{M_cube 1_E > t}| ≥ |E|/t holds only for 0 < t < 1, as in Theorem B(iii).
   The range could be stated there.
