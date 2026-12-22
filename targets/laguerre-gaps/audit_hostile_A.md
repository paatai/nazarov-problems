Curated by Paata Ivanisvili

# Hostile audit A: Laguerre polynomials with gaps on a half-line (Lemma P), and Conjecture X for one point mass (N134)

**Object:** `constructor_A.md`, md5 b117950ad11ea557760e5fde55499992 (259 lines, frozen). Tuesday 22 December 2026, PT: start 13:33, first version 13:43, FINAL 13:56. My programs and outputs: `code_audit_A/`. No `blind_*` file was opened. `constructor_A2.md` of this folder is a later addendum and is not audited here.

Notation as in the report: ⟨f,g⟩_a = ∫_a^∞fg e^{−(s−a)}ds; ℓ_m = L_m(−a), Σ_mE_m(a)w^m = exp(aw/(1−w)); H_{mn} = ∫_{−a}^∞L_mL_ne^{−s}ds/(e^aℓ_mℓ_n), Δ_{mn} = H_{m−1,n−1}−H_{mn} (m,n ≥ 1); U(z;t), Λ(z;t), W, N as in Sections 4 and 5; V(x;t) = √t e^t|U(x;t)|².

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 1 (residual r of L_k against span{L_j : j ∈ J}, J ⊂ {0,…,k−1}: r(a)² ≤ ‖r‖_a²; strict for a > 0 and J ≠ {0,…,k−1}; in particular Lemma P) | **VALID** | new |
| Theorem 2 (L_m/L_m(−a) ↦ L_{m+1}/L_{m+1}(−a) is a contraction of L²((−a,∞),e^{−s}ds), strict for a > 0) | **VALID** | new |
| Corollary 3 (Conjecture X for one point mass, every mass and every finite K; for M > 0 equality only for K = {1,…,abs K}) | **VALID** | new |
| Proposed text for the sheet (Section 10 of the report) | correct after F1; accepted text in Section 7 | – |

I found no gap. No fix concerns a statement or a step of a proof. **N134 stays PARTIAL:** the reduction of N134 needs the inequality for the measures l·χ_E dm, not for point masses; no new case of the question follows.

**Status of Corollary 5.1 of `semi-one-sided-5/constructor_A2.md` (md5 a0df0bdf77ca7076fa0b05fe0dec267e, unchanged): VERIFIED.** Hostile audit A2 (`audit_hostile_A2.md`, final 11:29 PT) VALID, blind reconstruction A2 (level 1) VALID, recorded at 11:50 PT in `semi-one-sided-5/AUDIT.md`, Part A2; it is on the sheet, item (9)(e). The errata G1–G4 to that file do not concern it. Independently of it I tested Corollary 3 directly from the definition of the cost (Section 5).

## 2. Fixes (all minor)

* **F1 (sheet text, last paragraph).** The displayed formula for N(z) has no meaning at z = 1, 2, …, where ψ(1−z) has poles. Say: "N extends analytically to the closed upper half plane; Δ_{mn} = (N(m)−N(n))/(m−n), Δ_{mm} = N′(m)". For the step from the real line to the half plane name the Phragmén–Lindelöf argument (N = o(|z|) in a weighted mean, Lemma 5.5).
* **F2 (credit, Section 8).** Add: H. Volkmer, *The modulus of Whittaker functions*, arXiv:1608.04780 (2016). He deduces from a product formula of A. Erdélyi (1938; an integral with ₂F₁, not the integral (5.2) with K_0) that t^{−1}e^{t Re y}|W_{k,μ}(ty)|² is completely monotone (Theorem 3.3 there: k < ½, |μ| ≤ ½−k, |arg y| < π). In the boundary case arg y = −π, μ = 0, k = x−½, x < 1, this function is |U(x;t)|² up to a constant factor; so |U(x;t)|² decreases in t. Lemma 5.3 is the complementary statement, that √t e^t|U|² increases; I did not find it there.
* **F3 (credit, optional).** The Gram matrices (∫_a^∞L_mL_ne^{−s}ds)_{m,n≤N} commute with a tridiagonal matrix (F. A. Grünbaum, *A new property of reproducing kernels for classical orthogonal polynomials*, J. Math. Anal. Appl. 95 (1983), DOI 10.1016/0022-247X(83)90123-3; I saw the abstract and the introduction). This gives no information on Theorems 1 and 2 that I can see. The duality (3.1) is of the type known in prediction with missing observations (compare *Duals of random vectors and processes with applications to prediction problems with missing values*, Statist. Probab. Lett. 79 (2009), 1637–1646; I saw the abstract).

## 3. The points named in the task

1. **Duality (3.1).** L_j(a+u) = Σ_{i≤j}d_{j−i}L_i(u), Σd_iw^i = exp(−aw/(1−w)), and X_j(u) = L_j(u−a) has the coefficients E_{j−i}; so the vectors D_i = Σ_{m=i}^kE_{m−i}z^m are the dual basis of C_0,…,C_k. r/‖r‖² = D_k+Σ_{i∉J}b_iD_i, and r ⊥ D_i for i ∉ J, i < k; so its norm 1/‖r‖ is the distance of D_k from their span, and the reversal z^m → z^{k−m} is an isometry. Correct; exact for 300 random (J,k,a).
2. **Monotone Gram matrices.** For fixed b ≠ 0 the function 1−2Σb_j+Σb_ib_jG_{ij}(a) has a negative derivative. The minimizer is not 0, because I ≠ ∅ (this is J ≠ {0,…,k−1}) and ⟨1,X_j⟩ = E_j(a) > 0; so the envelope argument gives a strict sign. Correct.
3. **Identity (3.2).** M_{mn}−M_{m−1,n−1} = E_mE_n, M′ = ℓ_mℓ_n−M, E_m′ = ℓ_{m−1}, E_m+ℓ_{m−1} = ℓ_m. Correct; checked as an identity of polynomials in a for m,n ≤ 9.
4. **N in the closed half plane.** *Poles:* U(z;a) has no zero for Im z ≥ 0, z ∉ {1,2,…}, since te^tIm(ŪU′) = Im c(z)+Im z∫_0^te^τ|U|²dτ ≥ π; here Im ψ(1−z) ≤ 0 for Im z ≥ 0, the limit t → 0 is right (tU′ → −1, so Im(Ū·tU′) → Im c(z)), and equality holds on the real line. At z = m the pole of c(z) = iπ−2γ−ψ(1−z) (residue −1) makes 1/U analytic with 1/U = −(z−m)/Λ(m;a)+…, and the combination W = tU′/U+Λ/U gives W(m) = h(m), W′(m) = H_{m−1,m−1}−1. So W has no singularity in {Im z ≥ 0}. *(4.5):* I recomputed Lemmas 4.1 and 4.2, including the constant Φ(0+) = 0. *Nicholson type formula:* the change of variables (inverse map, Jacobian (1+σ)η₁/σ²) and the continuation from s_{1,2} > 0 to s = te^{±iπ} are correct: the left side is entire in φ, the right side is analytic in {|Re φ| < π, Re cos φ > −1}, which is connected, and dominated convergence covers φ = π, because √(ξ(1+ξ)) ≥ ξ. The solution I(te^{−iπ}) is identified by its expansion at t = 0. V increases: √ρe^ρK_0(ρ) increases in ρ, and (√(1+ξ)−√ξ)² > 0 in the exponent. For x > 1 one has √tV′ ≥ (π−2)|p| ≥ 0, because λ ≥ 1 and tλ′ ≥ 0; correct. *Phase argument:* θ(0+) = 0, since Re U → +∞ and Im U → π; θ′ > 0; θ(a) is finite; Ω is a function of V_A, V_B alone, increasing in both, and it is bounded at t → 0. So ∫_0^{θ(a)}Ω sin φ dφ ≥ 0, also for θ(a) > π. Correct. *Infinity:* each of F₁(z), F₁(z+1), F₂(z), F₂(z+1) has nonnegative imaginary part in ℂ₊ (for F₂ = −Λ/U this uses the solution U−rΛ with real r; correct), the linear terms cancel in pairs, and the remainder is o(R) in the mean with the weight sin θ; this is what Poisson's formula for the half disc needs (I get the constant 32/π ≤ 11). Correct.
5. **Interpolation and strictness.** N(m) and N′(m) are real; the limit ε → 0 on the diagonal is Im N(m+iε)/ε → N′(m). Fatou's lemma goes in the right direction. Im N(0) = π(e^{−a}−e^{−2a})/|U(0;a)|² > 0 for a > 0, so the measure has a positive density near 0 and Σc_j/(s−m_j) ≢ 0; hence Δ is positive definite. Correct.
6. **a = 0.** Both sides of Theorem 1 are 1, both sides of Theorem 2 are Σc_m². The division by a > 0 is used only for a > 0. Correct.
7. **Corollary 3.** *Complex coefficients:* for an atom at 1 everything is real, and the residual over ℂ is the residual over ℝ; other atoms are rotations. *All masses:* a = 2M runs over [0,∞), as in Theorem 1. *Equality:* if K ≠ {1,…,n}, let i be the first index with k_i ≠ i; then {0,…,i−1} ≠ {0,…,k_i−1}, so |e_i(ζ)| < 1 for all positive masses, |α_i|′ ≤ 2Σ_{m<i}|G_{im}|E_m < 2Σ_{m<i}E_m = E_i′ (already the term m = 0 is smaller), and |α_i(M)| < E_i(M). For K = {1,…,n} equality is Theorem 2 of `semi-one-sided-5/constructor_A.md` (verified). Note that E_i there is E_i(2M) in the notation of this report. Correct.

## 4. The other steps

(3.1) derivative of ‖f‖_a²: correct. Shift of the problem when J ⊃ {0,…,p} (Section 7, no. 4): correct, r has no components of degree ≤ p. The identity for J = ∅ there: correct, and it is the proof of (9)(e) of the present sheet. (4.2), (4.3), (4.4): correct. Lemma 5.2, both formulas: correct. The representation of Nevanlinna functions, Pick's formula with boundary points and Stieltjes inversion are used in standard form.

## 5. Tests (no proof uses them)

* `exact_theorem1.py` (exact rational arithmetic): Theorem 1 for 1580 pairs (J,k), k ≤ 45, 0 < a ≤ 400: always r(a)² ≤ ‖r‖_a², strict in all 1367 cases with J ≠ {0,…,k−1}; ‖r‖_a² increases on a grid of 79 values of a for 60 random (J,k). Theorem 2: Δ on {1,…,40} is positive definite for a = 0.001, 0.1, 1, 3, 10, 40, 150 (all pivots positive; so on every subset of {1,…,40}). Corollary 3 from the definition of the cost: 700 random (K,M), cost² ≤ D² with equality exactly in the 115 cases K = {1,…,n}.
* `balls.py` (ball arithmetic): Theorem 1 for 120 random sets with k ≤ 240, |J| ≤ 60, a ≤ 300; Im N(z) > 0 at 2016 points of {−8 ≤ x ≤ 14, 0 ≤ y ≤ 15} for a between 0.05 and 60; V(x;·) increasing in 1357 comparisons.
* `certificate.py` (own solution U from its series at t = 0): (4.3), (4.4), Lemma 4.1, (4.5), Lemma 5.1(a), (5.2), (5.1) including the diagonal, the formula for Im N(0): errors 10^{−15} or smaller.
* `reduction_check.py`: (3.1), (3.2) exact.
* `pick_measure.py`, the whole certificate at once: Δ_{mn} = ∫_ℝIm N(s)/(π(s−m)(s−n))ds for m,n ≤ 4, with Δ from the Laguerre polynomials and Im N from the second solution. For a = ½ and a = 3 the difference is at most 3·10^{−8} (tail s < −1600 extrapolated); so also α = 0 numerically.

## 6. Novelty

*Theorems 1 and 2.* Seven web searches on 22 December 2026 (Laguerre polynomials with gaps and Gram–Schmidt on a shifted half-line; Nevanlinna functions in the index of confluent hypergeometric functions; squared modulus of Whittaker functions; refinements of Szegő's inequality; Nikolskii type inequalities with the number of terms; Gram matrices on a truncated half-line; contractive index shift), with a look at the nearest papers, found neither theorem and no equivalent form. Nearest results: Szegő's inequality |L_n(x)| ≤ e^{x/2} (DLMF 18.14.8), which follows from the case J = ∅ by L_n(x)² ≤ e^x∫_x^∞L_n²e^{−s}ds ≤ e^x; Müntz–Legendre polynomials (Borwein, Erdélyi and Zhang 1994); and R. Zhang, arXiv:2607.10501, Theorem 3.1 of version 1 (Theorem A.1 of version 2). Verdict: **new as far as we can tell**; (5.2) is known in substance (F2).

*A consequence that makes the content visible* (mine, immediate): **for every finite set S of nonnegative integers, a ≥ 0 and f ∈ span{L_j : j ∈ S}, |f(a)|² ≤ |S|∫_a^∞|f(s)|²e^{−(s−a)}ds.** (Expand f in the orthonormalization of {L_j}, whose elements are at most 1 at a.) For a > 0 the constant |S| is attained only if S = {0,…,|S|−1}: gaps never increase the norm of the point evaluation. At r = 0 Zhang's theorem is the same inequality, with the number of terms, for exponential sums with real frequencies. (Exact test: 400 random (S,a).)

## 7. Accepted text for the sheet N134

(i) *Item (9)(b):* "It holds for K = {1,…,n} and for K = {2}" becomes "It holds for K = {1,…,n}, for K = {2}, and, if μ is a point mass, for every K (see (e))".

(ii) *Item (9)(e)* is replaced by

```latex
(e) \emph{One atom.} The conjecture in (b) holds for every point mass $\mu$ and every $K$; if $\mu\ne0$, there is equality exactly for $K=\{1,\dots,|K|\}$. This follows from an
inequality for the Laguerre polynomials $L_m$. Let $a\ge0$, $k\ge0$, $J\subset\{0,\dots,k-1\}$, and let $r=L_k-\sum_{j\in J}c_jL_j$ be orthogonal to all $L_j$, $j\in J$, in
$L^2([a,\infty),e^{-(s-a)}ds)$. Then
\[ r(a)^2\le\int_a^\infty r(s)^2e^{-(s-a)}ds , \]
with strict inequality if $a>0$ and $J\ne\{0,\dots,k-1\}$. Equivalently, the distance from $L_k$ to the span of the $L_j$, $j\in J$, in this space does not decrease when $a$ increases. The
proof reduces this to the following statement: for $a>0$ and real numbers $c_0,\dots,c_n$ that are not all $0$,
\[ \int_{-a}^\infty\Bigl(\sum_mc_m\frac{L_{m+1}(s)}{L_{m+1}(-a)}\Bigr)^2e^{-s}ds<\int_{-a}^\infty\Bigl(\sum_mc_m\frac{L_m(s)}{L_m(-a)}\Bigr)^2e^{-s}ds . \]
```

(iii) *Proof of (9)(e):* keep the first part (flow for the α_i, the space L²([a,∞),…)); replace the part on K = {1,…,n−1,k} by: with J = {0,k_1,…,k_{i−1}} and k = k_i the inequality says |q_i(a)| ≤ 1; the case of equality as in Section 3, no. 7; and the proof of the two inequalities (Sections 3–5 of the report), with F1.

(iv) *"Still open":* delete "and also for point masses and general K". *Limits of (9):* unchanged; add "(e) settles no case of the problem, because the measures in (a) are absolutely continuous".

(v) *Credits:* "(e) is new as far as we can tell; the formula for |U|² in its proof is of the type of Nicholson's formula for Bessel functions (for product formulas and the modulus of Whittaker functions compare \cite{Vol})." *Reference:* H. Volkmer, *The modulus of Whittaker functions*, arXiv:1608.04780.

(vi) *Audit records:* add `targets/laguerre-gaps/AUDIT.md`. The status line can get half a sentence in the part on the fifth pass: "for point masses the conjecture is proved". No status change.

Not acceptable on the sheet: any wording that suggests progress on N134 itself, or that the method extends to several atoms (∫|e_i|²dμ̄ ≤ 1 is false for general measures).

## 8. Files read, limits

*Read completely:* `constructor_A.md`, `SKETCH.md`, `semi-one-sided-5/constructor_A2.md`, `AUDIT.md`, `ERRATA_A2.md`. *In part:* the sheet (head, item (9)(b)–(f), its proof of (e), credits, "Still open"), the outputs in `code_A/` (the programs there were not checked; mine are independent of them), arXiv:1608.04780 and 2607.10501 (statements). *Not opened:* `blind_*`. *Not compared with the source:* Watson §§13.73–13.74, Gradshteyn–Ryzhik 6.669, Durand 1975/78, Erdélyi 1938; the report proves (5.2) completely, so nothing depends on them. The literature search is short and not a complete review.
