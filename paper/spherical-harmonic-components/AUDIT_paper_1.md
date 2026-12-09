# AUDIT_paper_1 — paper/spherical-harmonic-components (N089)

- **Paper:** "Spherical harmonics with more than n²/4 nodal components, and a conjecture of Leydold", `main.tex` / `main.pdf`, 22 pp., commit 634bdbc9.
- **md5 checked at start:** `main.tex` 0f062806d0c0de11eaf099c02b1d602a (matches), `main.pdf` 48c6e199fd0bc269cc271523a44cd054 (matches); both re-checked at the end of the audit, unchanged.
- **Independence:** independent of paper audit 2 (not read; `AUDIT_paper_2.md` and `code_audit2/` were not opened; no coordination).
- **Scratch:** `code_audit1/` contains `iv_conditions.py` (interval-arithmetic certification of every numerical condition the proofs use), `c0_check.py` (independent interval bound for c₀(1/28)), `dois.py` (Crossref/arXiv lookups), `litsearch.py` (novelty search), each with a `.txt` output.
- **Status:** COMPLETE

## Verdict: PASS WITH FIXES

All main results are correct: Theorem 1.1 (the count m(m−1)+2m′(ρₙ−1)⁺ near gₙ), Corollary 1.2 (liminf ≥ ¼ + c₀(1/28) = 0.2510820722…, hence c_N ≥ 0.2510820722…), Corollary 1.3 (Leydold's nonsingular conjecture from his thesis fails for all n ∈ 28ℕ, n ≥ 2128), Theorem 1.4 (local optimality of separable harmonics) and Proposition 1.5. I re-derived every constant I could reach analytically. The rewritten octagon proof (§§5–7) is correct, and it needs fewer hypotheses than the verified Lemma T / Proposition C scheme. It uses the same mechanism as the level-1 blind reconstruction (sign-definite octagon boundaries plus a counting lemma). The threshold n ≥ 2128 and the liminf argument are complete.

The paper checks the numerical conditions in floating point only, and its proofs depend on them; the tightest ratios are 0.9921 and 0.9974. I certified **every** condition the proofs use in interval arithmetic: (B0)–(B4) at n = 1008, (C0)–(C6) at all three (N₀(η), η), ρ⁻₂₁₂₈ > 15 and ρ⁻₂₂₆₈ > 17. All of them hold, so nothing in the paper is false. The paper must still say that the verification is rigorous and ship the certifying script (fix 1). Remark 8.2 must be labelled numerical (fix 2). One sentence in the proof of Proposition 7.5 is false as written, though the conclusion it supports is right (fix 3). Three proposition titles use internal project names that the paper never defines (fix 4).

Other checks found no errors:
- All corrections from `AUDIT.md` are applied.
- The question and both Leydold conjectures are quoted and located exactly; I checked them against the thesis itself.
- There is no overclaim: c_N stays open.
- The bibliography is correct (12 DOIs verified, and the citations the writer flagged as section-level are right).
- A fresh build is identical to the committed PDF up to dates and /ID.
- All five scripts reproduce their committed outputs byte for byte.

**Number of required fixes: 4.**

## Required fixes

**1. State a rigorous verification of the numerical conditions** (Lemma 6.1, Lemma 7.1, proof of Corollary 1.3, §9). The proofs of Theorem 1.1 and Corollary 1.3 rest on the values in Tables 1–2 and on ρ⁻₂₁₂₈ > 15 and ρ⁻₂₂₆₈ > 17. `band.py`, `caps.py` and `count.py` compute these in 40-digit floating point (only θ₁ and σ₁ are certified, in `constants.py`). The tightest ratio is (C1) at 0.9921 (n = 2268) and 0.9974 (n = 6188). My interval certification (`code_audit1/iv_conditions.py`, which the writer may adapt as `code/ivcheck.py`) confirms all of them; see §1.6. Add the script with its `.txt` output, and change the text as follows.
- Lemma 6.1, proof (l. 619). Old: "All these ratios, and $32\omega/n^4$, are decreasing in $n$, and Table~\ref{tab:band} shows that they are less than $1$ at $n=1008$." New: "All these ratios, and $32\omega/n^4$, are decreasing in $n$, and Table~\ref{tab:band} shows that they are less than $1$ at $n=1008$; these values at $n=1008$ are certified in interval arithmetic (\texttt{code/ivcheck.py})."
- Lemma 7.1, proof (l. 726). Old: "and it suffices to check them at $n=N_0(\eta)$; see Table~\ref{tab:cap}." New: "and it suffices to check them at $n=N_0(\eta)$; see Table~\ref{tab:cap}. The values at $n=N_0(\eta)$ are certified in interval arithmetic (\texttt{code/ivcheck.py}); the smallest margin is that of (C1), whose ratio is at most $0.99213$ at $(n,\eta)=(2268,0.002)$ and at most $0.99737$ at $(6188,0.001)$."
- Proof of Corollary 1.3 (l. 829). Old: "one finds $\rho_{2128}^-=15.3108\ldots>15$ (while $\rho^-_{2100}=14.998\ldots$)." New: "one finds $\rho_{2128}^-=15.3108\ldots>15$ (while $\rho^-_{2100}=14.998\ldots$); this inequality and $\rho^-_{2268}>17$ below are certified in interval arithmetic (\texttt{code/ivcheck.py})."
- §9 (l. 868). Old: "They use the \texttt{mpmath} library; certified statements use its interval arithmetic." New: "They use the \texttt{mpmath} library; certified statements use its interval arithmetic. The scripts \texttt{band.py}, \texttt{caps.py} and \texttt{count.py} work in 40-digit floating point; every value on which a proof relies is certified by \texttt{ivcheck.py}."
- §9 table (after l. 879). Add the row: "\texttt{ivcheck.py} & interval certification of the ratios of (B0)--(B4) at $n=1008$ (Lemma~\ref{lem:Bcheck}), of (C0)--(C6) at $n=N_0(\eta)$ (Lemma~\ref{lem:Ccheck}), and of $\rho^-_{2128}>15$, $\rho^-_{2268}>17$ (Corollary~\ref{cor:leydold})\\". `STATUS.md` should then list six scripts.

**2. Label Remark 8.2 (smaller degrees) as numerical** (l. 855). Its claims rest on `caps.txt`/`count.txt` (floating point). Old: "Theorem~\ref{thm:main} with $\eta$ adapted to $n$ does slightly better." New: "Numerically (floating-point evaluation of the conditions; this remark is not used elsewhere), Theorem~\ref{thm:main} with $\eta$ adapted to $n$ does slightly better."

The three instances are true. In interval arithmetic, (C1) has ratio ≤ 0.99886, 0.99873 and 0.99892, and ρ⁻ ≥ 15.08, 15.40 and 15.73 at n = 2044, 2072 and 2100. So, alternatively, the writer may certify them in `ivcheck.py` and label only the last sentence ("For $n\le2016$ … does not exceed $m(m+1)$") as numerical.

**3. Proposition 7.5, proof, item (Z)** (l. 796). Old: "by Lemma~\ref{lem:FactZ} there are no further zeros within distance $\pi/(n+\frac12)>r_c$ of $I_n$;" New: "by Lemma~\ref{lem:FactZ} there are no further zeros within distance $\pi/(n+\frac12)>r_c$ of the $\vth_i$;".

As written the claim is false: a zero of p_h just outside Iₙ may lie arbitrarily close to an endpoint of Iₙ. Lemma 4.8 (zero spacing ≥ π/(n+½) for μ ≥ 1) gives exactly the corrected statement, and that is all (Z) requires.

**4. Remove the internal project names from three proposition titles** (writing rule). "Lemma T" and "Proposition C" are defined nowhere in the paper, so the reader meets names that point to nothing.
- l. 672, old `\begin{proposition}[Lemma T(a): the band]`, new `\begin{proposition}[the band]`.
- l. 791, old `\begin{proposition}[Lemma T(b): the caps]`, new `\begin{proposition}[the caps]`.
- l. 803, old `\begin{proposition}[Proposition C: zeros in the cap]`, new `\begin{proposition}[zeros in the cap]`.

## Optional suggestions

1. **EJN quote location** (l. 76). The quoted sentence is in Remark 1.2 (§1) of [EJN07], not in §2. "and wrote:" → "and wrote (Remark 1.2 there):".
2. **Donnelly's scope** (l. 73, "extended such an improvement to closed manifolds; thus $c_N\le0.691-\delta$"). The [Don14] abstract says only that earlier results are improved and generalized. If the writer has not checked the paper itself, write "to closed surfaces, including $S^2$ (see [Don14, Theorem 1])" after checking, or soften the wording.
3. **Lemma 7.3.** The step θ ≤ θ₁ uses r_c ≤ n^{−1/2}. This follows from the definition of r_c (r_c < n^{−3/2}/100) but is not stated. Alternatively, state Lemma 4.12(c) for all 0 < θ ≤ π/6, where the tangent-line bound holds by convexity.
4. **§5.** The grid data assume A > 0, while the southern cap uses t′ = (−1)^{m′}t. Say once "replace (A, a) by (|A|, sign(A)a)", or "take A = t and a = (−1)^{m′}p_h" in the southern cap. The proof of Proposition 7.5 already argues this way.
5. **Lemma 2.2 wording.** "at least K components, each contained in the interior of one of the D_k" could read "K distinct components C_k with C_k ⊂ int D_k", which is what the proof gives.
6. **Lemma 4.12(d).** The hypothesis "μ < t" is implied by μ < sin t.
7. **Remark 8.4.** "k = 7 is the best odd choice" is checked numerically for k ≤ 13 only, plus the limit c₀(1/(4k)) → 0. Add "(numerically)".
8. **Stale labels in the code.** `caps.py`/`count.py` print "Remark 8.3" for the smaller-degrees remark (the paper's Remark 8.2). The `constants.py` docstring says "Lemma 4.11" for the closed forms (now Lemma 4.12). `caps.py` comments use old condition names. These are harmless but confusing.

## 1. Statements and proofs, line by line

### 1.1 §§1–2

- **Theorem 1.1, statement.** gₙ ∈ Hₙ: all three terms are degree-n harmonics, and the sectoral harmonic sin^n θ cos nφ is the resolver. The constants N₀(η) = 1008, 2268, 6188 are the first n ∈ 28ℕ at which (C0)–(C6) hold. One step lower, (C1) fails rigorously: its lower ratio end is 1.00452 at (2240, 0.002) and 1.00190 at (6160, 0.001). The sentence after the theorem ("holds for every η > 0 and n satisfying (B0)–(B4), (C0)–(C6)") is correct; (C2) forces η < θ₁ − arcsin μ′.
- **Lemma 2.1 (nonsingular harmonics are dense).** The incidence-manifold dimension count (2n) and the projection argument are correct.
- **Proposition 1.5 (i)–(iii)** are correct.
  - (i) N is lower semicontinuous. The strong maximum principle gives sign changes near every zero.
  - (ii) For nonsingular g, D = N + 1 by Alexander duality.
  - (iii) max N is attained by a nonsingular harmonic and equals max(D − 1) ≤ n². This follows from (i), Lemma 2.1, (ii) and Courant's theorem.
- **Lemma 2.2 (counting lemma)** is correct. The proof needs only invariance of domain: a component meeting int D_k with no zero on ∂D_k stays in int D_k. The sign conditions survive perturbations below min|g| on the boundaries and chosen points. **Corollary 2.3** is correct.

### 1.2 §3 (Theorem 1.4, local optimality)

I checked the pieces (δ1)–(δ4), (G1)–(G4) and (S0)–(S5) one by one.
- Lemma 3.1 (no small nodal domains), including the constant π²cos(½)/4 = 2.165, is correct.
- Lemma 3.2 (crossing lemma, via [Mae84]) is correct.
- Steps (A) and (B) give N ≤ m(n−m) + N₁/2 ≤ m(n−m+1).
- The cases m = n and m = 1 are correct; for m = 1 the poles are regular points, as the paragraph after the theorem says.
- The 2n⁻⁶ remark is correct: ‖gₙ − Y‖_∞ ≤ n⁻⁶ + 2⁻ⁿn⁻¹⁰√(n+½) < 2n⁻⁶ by Lemma 4.1. Together with Corollary 1.3, no neighbourhood on which N ≤ m(n−m+1) contains that ball.
- The neighbourhood U is stated as unquantified, as required.

### 1.3 §4, one-dimensional Ferrers facts (priority item)

- **Lemma 4.1 (Bernstein-type bounds).** On meridians and latitudes ‖f‖_∞ ≤ ω for L²-normalised Ferrers functions, and the Bernstein derivative bounds hold with the stated constants. Re-derived.
- **Lemma 4.2 (forbidden zone, Riccati comparison w = u′/u > s).** Correct. **Lemma 4.3 (decay of p_n^{n/2}).** I re-derived all three terms of Δₙ. Δ₁₀₀₈ = 0.56026839, Δ₂₂₆₈ = 0.55619728 and Δ₆₁₈₈ = 0.55327948 agree with Table 2 and §9.
- **Lemma 4.4 = Lemma A(ii).** The value 1.345 at n = 4 is correct. The proof actually gives the bound with n+2, which is enough.
- **Lemma 4.5 (Sonin–Pólya).** The formula for F′ is correct, and so is the value at π/2 for both parities of n − μ, via DLMF 14.5.1, 14.10.5 and the Wallis bound.
- **Lemma 4.6 (Prüfer angle).** I re-derived ψ′ = Q^{1/2} + (Q′/4Q) sin 2ψ and parts (a)–(c).
- **Lemma 4.7 (the first zero)** is correct.
- **Lemma 4.8 = Fact Z for μ ≥ 1.** The zero spacing ≥ π/(n+½) holds because Q ≤ (n+½)² when μ ≥ 1.
- **Remark 4.9** is correct.
- **Lemma 4.10 = Lemma P\*.** The numbers check: 3.3446 > π at n = 41, Q′(π/4) = n² − 1, and c₁ = (1 − 1/(2π))/π = 0.2676492.
- **Lemma 4.11 (κ_h).** The formula is correct. The assumption r ≤ η is not needed but is harmless.
- **Lemma 4.12 (rate function).** I differentiated both closed forms (S and G_μ) and recovered the integrands. θ₁ = 0.0970632485134102288184519… (my interval enclosure has width 2·10⁻⁴⁵) and σ₁ = 5.0615392251009… agree with the paper. Part (c) is the tangent line of a convex function.
- **A″** is not used in the paper; nothing to check.

### 1.4 §§5–7, the octagon counting proof (priority item)

- **Lemma 5.1 (diagonal estimate).** This is a Taylor expansion with remainder M|h|³, where M = 2√2·A·n³·ω. The constants check: 59/60 from (K1) Mr ≤ σ/20, and 1 − 30/472 = 0.936 > 7/8. Hypothesis (K3) 8γ² ≤ σπ₀ controls the cross term.
- **Grid data and Definition 5.2** are correct.
- **Proposition 5.3.**
  - On the straight edges the sign is the sign of a(ϑ_i), by (K4) and (K5).
  - On the diagonal edges ε₁ε₂s_c = −s, by Lemma 5.1.
  - The centre has the opposite sign.
  - Octagons with different (i, j) have disjoint interiors.
  - Every edge of every octagon carries the required fixed sign, so the counting lemma applies directly. No Jordan-curve or tube argument is needed.
- **Lemma 5.4 (slope).** The constant checks: 0.4978 ≥ 0.495.
- **§6 (band).**
  - The formulas of Lemma 6.1 are correct: β\*, r_b, β₂, π₁ᵇ, g_b, and the ratios of (B0)–(B4).
  - I checked the monotonicity in n. g_b decreases because n·r_b ∝ (n² − 1)^{1/3}/(nω) does.
  - Lemmas 6.2 and 6.3 are correct ((1 − 1/n)^n ≥ ¼ for n ≥ 2), and so is Proposition 6.5, which gives m(m−1) octagons with sin θ_c ≥ 0.4997.
- **§7 (caps).**
  - The formulas of Lemma 7.1 are correct: (C5) has right-hand side 0.495q^{3/2}/(3200π^{5/2}(n+½)), and the (C6) right-hand side, the (C4) ratio and Λₙ also check.
  - Monotonicity holds; the logarithmic derivative is ≤ 11.5/n − σ₁/(2√n) < 0 for √n > 23/σ₁.
  - Lemmas 7.2–7.4 are correct (see optional suggestion 3 for Lemma 7.3).
  - In Proposition 7.5, the octagon count m′(ρₙ − 1) per cap is correct. The southern cap is handled with t′ = (−1)^{m′}t, and the m′ odd case is treated.
  - The only defect is the (Z) wording (required fix 3).
- **Comparison with the verified Lemma T / Proposition C** (`constructor_A_lemmaT.md`). That scheme builds Jordan curves Γ_R inside tubes (Lemma T0, Lemma D). The paper replaces this with sign conditions on octagon boundaries plus the counting lemma, which needs strictly fewer hypotheses. The counts are the same: m(m−1) in the band and m′(ρ − 1) per cap.
- **Comparison with the level-1 blind reconstruction** (`blind_reconstruction_T4_L1.md` §3). Its octagons in Prüfer coordinates satisfy (O1)–(O6) with sign-definite diagonal edges, which is the same mechanism. The paper's (K1)–(K5) are the quantitative form of (O1)–(O6).

### 1.5 §8 (priority items: Corollary 1.2 as a liminf, threshold n ≥ 2128)

- **Proposition 8.1 (zeros in the cap).** The Prüfer-angle count with 9/14 = ½ + 1/7 is correct, as is the rounding convention ρₙ ≥ ⌈ρₙ⁻⌉.
- **Proof of Theorem 1.1.** The band octagons lie in θ ≥ τ₁ − r_b with τ₁ > θ_c(m) > 0.52, and the caps lie in θ < 0.1, so all interiors are disjoint. The case ρₙ ≤ 1 is handled. δₙ is the minimum of |gₙ| over the boundaries and the chosen points.
- **Corollary 1.2 (liminf).** For each fixed η ∈ (0, θ₁ − arcsin μ′), the ratios in Lemma 7.1 tend to 0, or to θ_a/θ₁ < 1 for (C2), so the theorem applies for all large n. gₙ does not depend on η, so N(gₙ) ≥ (¼ + I(η)/(14π))n² − O(n^{3/2}) holds for the same sequence, for every η. Letting η → 0 gives I(η) → G_{μ′}(θ₁) = 14π·c₀(1/28). Since c_N is a limsup over all n, c_N ≥ liminf_{n∈28ℕ} N(gₙ)/n². The logic is correct.
- **c₀(1/28) = 0.0010820722616943…** By independent interval Riemann sums (`code_audit1/c0_check.py`), c₀(1/28) ∈ [0.001082069, 0.001082075].
- **Corollary 1.3 (threshold).**
  - The count exceeds m(m+1) if and only if ⌈ρ⁻⌉ ≥ 16, i.e. ρ⁻ > 15. Then m(m−1) + 2m′·15 = m² + m + n/14.
  - ρ⁻ increases in n for fixed η, since the derivative is (1/π)(I − ½n^{−1/2}) > 0 for n > 1/(4I²) ≈ 119, and the logarithmic term increases.
  - η = 0.005 is admissible for all n ≥ 1008.
  - In interval arithmetic, ρ⁻₂₁₂₈ ≥ 15.31083 > 15 and ρ⁻₂₁₀₀ ≤ 14.99839. With η = 0.005 the threshold is therefore exactly 2128.
  - Arithmetic for n = 2128: 1 131 032 + 152·15 = 1 133 312, so D ≥ 1 133 313 > 1 133 161.
  - Arithmetic for n = 2268 (η = 0.002): ρ⁻ ≥ 17.70389 > 17, and 1 284 822 + 162·17 = 1 287 576, so D ≥ 1 287 577 > 1 287 091.
  - Corollary 2.3 supplies the nonsingular g with N(g) ≥ N(gₙ) and D = N + 1.
- **Remark 8.2.** This remark is code-only; required fix 2 asks for the numerical label. **Remark 8.3** is labelled heuristic, and its values (gain 3.6·10⁻⁷ at s ≈ ½ + 1.3·10⁻⁴) agree with `tradeoff.txt`. **Remark 8.4** should say "numerically" (optional suggestion 7). **Table 3** agrees with `count.txt`.

### 1.6 Interval certification of the conditions (priority item)

`code_audit1/iv_conditions.py` uses mpmath interval arithmetic at 60 digits. arcsin and arctan are enclosed via endpoint checks with interval sin and tan, and sin(arcsin μ + x) is evaluated by the addition formula. θ₁ is enclosed by S(a) > log 2 > S(b); I(η) uses the closed form, cross-checked by bracketing Riemann sums. The table gives the upper ends of the enclosures; all of them are < 1.

| case | (B0)/(C0) | (B1)/(C1) | (B2)/(C2) | (B3)/(C3) | (B4)/(C4) | (C5) | (C6) |
|---|---|---|---|---|---|---|---|
| band, n = 1008 | 4.6406e-5 | 9.8434e-10 | 5.5515e-16 | 6.9771e-8 | 1.2904e-7 | — | — |
| cap (1008, 0.005) | 5.982e-5 | 0.61752 | 0.62108 | 1.9213e-4 | 6.62e-34 | 3.77e-29 | 1.14e-28 |
| cap (2268, 0.002) | 2.9658e-5 | **0.99212** | 0.49591 | 8.568e-5 | 7.22e-65 | 1.79e-59 | 7.64e-59 |
| cap (6188, 0.001) | 9.4956e-6 | **0.99736** | 0.43535 | 3.741e-5 | 2.31e-128 | 2.86e-122 | 1.24e-121 |

- Band, also certified: g_b ≤ 2.0411106 (≤ 2.042) and sin θ_c ≥ 0.499751 (≥ 0.4997).
- Caps: the lower end of s̲ exceeds μ′ in all three cases. κ_h is 0.308758, 0.496061 and 0.498681.
- I(η) has closed form 0.045930202429, 0.047156773180 and 0.047436261432 for η = 0.005, 0.002, 0.001, and the Riemann sums bracket each value.
- ρ⁻ enclosures (η in parentheses): 2128 (0.005) is 15.31083; 2100 (0.005) is 14.99839; 2268 (0.002) is 17.70389; 6188 (0.001) is 67.16306.

Every table entry in the paper agrees with these enclosures to the printed digits. Monotonicity in n, which reduces the checks to n = N₀(η), is proved analytically in Lemmas 6.1 and 7.1, and I re-checked that argument (§1.4).

### 1.7 §§9–10

- The constants list in §9 agrees with my enclosures: θ₁, σ₁ ≥ 5.061539225, c₀, sin θ_c ≥ 0.4997, c₁, the three I(η) lower bounds, and Δₙ.
- §10 (open problems) is hedged correctly.
  - Item 1 leaves c_N open: 0.2510820… ≤ c_N ≤ 0.691 − δ.
  - Item 4 correctly says that the neighbourhood in Theorem 1.4 cannot contain the 2n⁻⁶ ball for m = n/2.
  - Leydold's 1996 conjecture is left open (item 5).

## 2. Fixes from `AUDIT.md`

| item | status |
|---|---|
| F1 (band local gradient), F2 (diagonal estimate, Lemma 5.1) | applied; §6 uses the local bound and Lemma 5.1 is correct |
| C1–C3 (constants/conditions) | applied; re-derived (Lemmas 6.1, 7.1) |
| degree 2128 | applied; threshold proved and certified (§1.5–1.6) |
| tube widths | moot: the octagon argument needs no tubes; §3 states explicit widths |
| Theorem 1.4, m = 1 | applied (paragraph after the theorem; poles regular) |
| Theorem 1.4, unquantified neighbourhood | applied (stated, with the 2n⁻⁶ obstruction) |
| false Remark 4(b) / §7 item 2 | omitted; no such statement remains |
| Remark 5.4(2) (tradeoff) | corrected as Remark 8.3, labelled heuristic; numbers agree with `tradeoff.txt` |
| southern-cap ovals for m′ odd | applied (proof of Proposition 7.5, t′ = (−1)^{m′}t) |

## 3. The question, quotations, Leydold's conjectures, overclaim

- **The question.** The Nazarov–Sodin passage (ICM 2010, §5.2, around Theorem 5.6, p. 23 of arXiv:1003.4237v1) is quoted verbatim, with that location. I checked it against `data/pdf/P067.txt`. The question itself ("Apparently, the sharp asymptotic upper bound is not known yet…") follows Theorem 5.6, as the paper says.
- **Framing of the question.** NS write "(½ + o(1))n²" for components. The paper explains correctly (l. 70) that this lower bound holds for nodal *domains*: separable harmonics have connected nodal sets. For components the known lower bound was ¼. It also explains that NS's identification N = D − 1 needs nonsingularity. Defining c_N as a limsup of n⁻² max N is the faithful reading of the question.
- **Other quotations.** The EJN sentence "It seems difficult to determine…" is verbatim but sits in Remark 1.2 of [EJN07] (optional suggestion 1). The Badger–Jeznach sentence "Except for some low degrees (d ≤ 6), …" is verbatim.
- **Leydold's two conjectures.** I downloaded the thesis (Vienna, 1993) from the department paper server and checked the printed page numbers. Theorem 1(i) is on p. 63: "If ℓ = 2k … there exists a non-singular spherical harmonic of degree ℓ with k² + k + 1 nodal domains." The Remark is on p. 66: "After making a lot of numerical experiments we can conjecture that (i) gives the maximal number of nodal domains for non-singular spherical harmonics of even degree. …" The paper cites exactly these places.
- **Scope of the disproof.** The paper disproves only the thesis conjecture. It says explicitly (sentence after Corollary 1.3; §10 item 5) that the 1996 conjecture is untouched. That conjecture covers all harmonics, with maximal number of nodal domains ½(n+1)² for odd n and ½n(n+2) for even n, as stated correctly at l. 76. The paper's examples have ≈ 0.2511n² nodal domains.
- **No overclaim.** The abstract says "the best lower bound known to us was c_N ≥ 1/4". c_N is not determined.

## 4. Credits and novelty

- **[EJN07].** The description is correct. Theorem 2.1(ii) in §2 perturbs Y_{2m}^m by ε·Y_{2m}^{2m}∘R̃ and gets m(m+1) ovals. The paper's resolver is the unrotated sectoral harmonic, giving m(m−1), "2m fewer"; this is stated correctly.
- **[Ley93], [Ley96].** Credited precisely (§3 above). The count m(m+1) for the thesis examples is credited to both.
- **[BH16] and [BJ26].** Bérard–Helffer (Stern revisited) and Badger–Jeznach are cited for context only, with correct descriptions.
- **Upper bounds.** Courant, Pleijel, Bourgain, Steinerberger and Donnelly are credited; see optional suggestion 2 on Donnelly's scope.
- **Own novelty search** (`code_audit1/litsearch.txt`).
  - Eight arXiv API queries (nodal components / domains of spherical harmonics, Leydold conjecture, EJN, NS + maximal), sorted newest first.
  - OpenAlex lists of works citing [EJN07] (36), [Ley96] (41) and [NS10] (37).
  - A web search.
  - Result: no lower bound c_N > ¼ and no counterexample to Leydold's nonsingular conjecture found. The newest hits concern critical points, random waves, caloric polynomials, or Leydold's unrelated hypercube conjecture.
  - This agrees with the novelty searches in `audit_hostile_lemmaT.md`. The paper's hedged wording ("known to us") is appropriate.

## 5. Bibliography

`code_audit1/dois.txt` contains Crossref lookups for every entry with a DOI, plus arXiv checks. All of these are correct:
- BJ26: Ann. H. Lebesgue 9 (2026) 261–298.
- BH16: Monatsh. Math. 180(3) 435–468.
- Don14: Ann. Global Anal. Geom. 46(1) 57–61.
- EJN07: Ann. Inst. Fourier 57(7) 2345–2360.
- Lew77: Comm. PDE 2(12) 1233–1244. Crossref's title has a typo ("mininum"); the paper's "minimum" is right.
- Ley96: Topology 35(2) 301–321.
- Mae84: Amer. Math. Monthly 91(10) 641–643.
- Mil64: Proc. AMS 15(2) 275–280.
- NS10: Proc. ICM 2010, Hindustan Book Agency, pp. 1450–1484. The DOI version is dated 2011; citing the HBA 2010 volume is fine.
- Ple56: CPAM 9(3) 543–550.
- Ste14: Ann. Henri Poincaré 15(12) 2299–2319.
- Bou15: IMRN 2015, no. 6, 1601–1612. Crossref has no pages; confirmed through the MR record.

The thesis entry [Ley93] is correct (§3). The located citations [NS10, §5.2], [EJN07, §2] and [Ley93, Theorem 1, p. 63; Remark, p. 66] point to the right places. The only imprecise one is the EJN quote (optional suggestion 1).

The writer flagged several citations as checked only at section level (`STATUS.md` l. 59).
- **DLMF.** I checked these against the online DLMF.
  - 14.2.2 is the associated Legendre equation in x = cos θ, which gives the θ-form at l. 314.
  - 14.5.1 gives P_ν^μ(0) through Gamma functions. For n − μ even this reduces to |P_n^μ(0)| = (n+μ−1)!!/(n−μ)!! (re-derived), as used at l. 373.
  - 14.10.5 is (1−x²)P′ = (ν+μ)P_{ν−1}^μ − νxP_ν^μ, which gives P′(0) = (n+μ)P_{n−1}^μ(0) at x = 0.
- **[Mae84]** (l. 242) is cited for "a path joining the bottom side of a square to the top side meets every path joining the left side to the right side". This is exactly the lemma Maehara derives from Brouwer's theorem.
- **Standard texts.** I did not have these books and checked them from standard knowledge only; all are consistent.
  - Hatcher Theorem 3.44 is Alexander duality.
  - Gilbarg–Trudinger Theorem 3.5 is the strong maximum principle.
  - Gilbarg–Trudinger Lemma 7.7 (Du = 0 a.e. on level sets), together with the fact that Z(g) is a null set, gives ∇(g1_Ω) = 1_Ω∇g a.e.
  - Courant–Hilbert Vol. I, Ch. VI §6 is the nodal domain theorem.
  - Szegő §7.31 contains the Sonin–Pólya theorem.
  - Hartman Ch. XI covers Sturm comparison and the Prüfer transformation.
  - Zygmund Vol. II, Ch. X §3 contains Bernstein's inequality.
- **Pleijel's constant.** 4/j₀,₁² = 0.69166… is correct.

## 6. Author line, acknowledgment, writing rule

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 41) and `pdfauthor` (l. 8) read exactly "Curated by Paata Ivanisvili". The PDF metadata of the fresh and committed builds both show this author and the full title, with empty Creator and Producer.
- **Acknowledgment.** The acknowledgment line (l. 903–904, `\subsection*{Acknowledgments}`) sits just before the bibliography (l. 906), as in the project's other papers. It is the only mention of software tools in `main.tex`; the other pattern hits are the LaTeX label `lem:Ai`. There are no such mentions in `code/`.
- **E-mail addresses.** There are none in `main.tex`, `code/` or `STATUS.md`.
- **Writing rule.** The prose is clear and in complete sentences. The one violation is the internal names in three proposition titles (required fix 4).
- **This report.** This report and `code_audit1/` contain no company or tool names and no e-mail addresses.

## 7. Compilation and code reruns

- **Compile.** I copied the paper to `/tmp/audit1_build` and ran four LaTeX passes (nice 10, timeout 900); all exited with 0. `main.log` has no LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request. The only pattern matches are the `infwarerr`/`rerunfilecheck` package banners. The PDF has 22 pages and the metadata of §6.
- **Comparison with the committed PDF.** Both files have 484 823 bytes. The only differing bytes are the /CreationDate, the /ModDate and the /ID array. `pdftotext` output is identical.
- **Code reruns** in `/tmp/audit1_code` (nice 10, timeout 900, 2 threads). `constants.py` (5 s), `band.py` (1 s), `tradeoff.py` (< 1 s), `caps.py` (7 s) and `count.py` (< 1 s) all exit with 0 and empty stderr. Each `.txt` output is byte-identical to the committed one.

## Confirmation round (revision 1)

- **Checked:** revision 1, commit 836347e1.
  - `main.tex` md5 ce328ecf0a8d1824abc97c69d980093f (matches).
  - `main.pdf` md5 bb2f2701b1716cc2a0f94e0993d9d63c (matches), 22 pp.
  - `code/certify_intervals.py` md5 ac3eb5370fad434c16752de6e7b75467.
  - `code/certify_intervals.txt` md5 90b7adffb4881244a660bd1c2713d50a (matches; my rerun reproduces it byte for byte).
- **Read:** `REVISIONS.md`, and the text diffs `git diff 634bdbc9 836347e1` of `main.tex` and `code/`. I read nothing from the other audit beyond what `REVISIONS.md` quotes.
- **Scratch:** builds and reruns in `/tmp/audit1_r1`; no other files edited.

### Verdict: FAIL

All four of my required fixes are applied correctly. The certifying script is rigorous and covers the paper's verification statement. The margin statement and the 17.7038… correction are right. All other changes are correct. The fresh build and all six scripts reproduce the committed files.

**One problem remains.** It was present in revision 0 and I missed it in round 1: the paper misstates the known upper bound for c_N. Pleijel's method, extended to closed surfaces by Bérard–Meyer, gives c_N ≤ 4/j₀,₁² = 0.6916603… (l. 73 itself gives this value). Bourgain, Steinerberger and Donnelly lower this constant only by a tiny or unspecified amount; the paper itself says "a small absolute amount" and "some tiny δ". So "c_N ≤ 0.69" and "c_N ≤ 0.691 − δ" are stronger than anything known. One of them is in the abstract. My round-1 statements that the bounds "0.2510820… ≤ c_N ≤ 0.691 − δ" are correctly hedged (§1.7, §3) were wrong on this point.

Exact fix:
- **l. 46 (abstract).** Old: `Pleijel's method gives $\cN\le0.69$;` New: `Pleijel's method gives $\cN\le0.6917$;`
- **l. 73.** Old: `improves this to $N(g)\le(0.69+o(1))n^2$;` New: `improves this to $N(g)\le(0.6917+o(1))n^2$;`
- **l. 73.** Old: `thus $\cN\le0.691-\delta$ for some tiny $\delta>0$.` New: `thus $\cN\le4/j_{0,1}^2-\delta=0.6916\ldots-\delta$ for some tiny $\delta>0$.`
- **l. 897 (§10, item 1).** Old: `We now know $0.2510820\ldots\le\cN\le0.691-\delta$ with a tiny $\delta>0$.` New: `We now know $0.2510820\ldots\le\cN\le0.6916\ldots-\delta$ with a tiny $\delta>0$.`
- **l. 899 (§10, item 3), for consistency.** Old: `Can one prove $\cN\le0.691-\delta$ with a reasonable $\delta$,` New: `Can one prove $\cN\le0.6916\ldots-\delta$ with a reasonable $\delta$,`

The quotation at l. 63 ("improved by Pleijel [41] to $0.69n^2$") is Nazarov–Sodin's own wording and must stay as it is.

### 1. My required fixes

**Fix 1 (rigorous verification).**
- **Text.** The texts at l. 619 (Lemma 6.1), l. 726 (Lemma 7.1) and l. 829 (Corollary 1.3) are mine, with the script name `certify_intervals.py`. The §9 sentence (l. 868) and the new table row (l. 881) merge both audits' texts, and their content is accurate (checked below).
- **Method.** I read the whole script.
  - Every quantity is an outward-rounded interval at 60 digits.
  - Each decision converts the endpoints exactly to `Fraction` and compares them with exact rationals or integers.
  - Decimal constants enter as strings or `Fraction`s, never as binary floats.
  - The point values (the root for θ₁; arcsin and arctan) serve only as candidate brackets. θ₁ is confirmed by S(lower end) > log 2 > S(upper end) with S decreasing (Lemma 4.12(a)). arcsin and arctan are confirmed by interval sin and tan at the bracket ends.
  - artanh, arccosh and cube roots are written through interval log, exp and sqrt.
  - No decisive comparison uses a float.
- **Formulas.** The band and cap formulas are the paper's:
  - β\*, r_b, β₂ = c₁β\*r_b, π₁ᵇ, g_b and the ratios of (B0)–(B4) as in Lemma 6.1.
  - q, q₂, β′\*, r_c = q^{1/2}/(40√(2π)nω), κ_h = 14/(nq₂^{3/2}), β₂ᶜ, Δₙ, Λₙ, s̲, V_c, G₁ and the ratios of (C0)–(C6) as in Lemma 7.1 and the caps.py docstring.
  - ρ⁻ as in (eq:rhominus).
- **Coverage.** I listed every decimal constant in §§3–8 of `main.tex`. Each one that a proof uses has a check in groups [1]–[5]:
  - 2.16 (Lemma 3.1);
  - 0.02, 0.1 and 1.345 (Lemma 4.4);
  - 1.44 and 3.3446 (Lemma 4.10(1));
  - the fractions of Lemma 5.1;
  - 0.495 (Lemma 5.4);
  - 0.49, 0.4997 and 10⁻⁷ (Lemma 6.3);
  - 11.5 via (23/σ₁)² < 1008 (Lemma 7.1);
  - 0.1, 40√(2π) > 100 (Lemma 7.3) and 0.52 (proof of Theorem 1.1);
  - 1/(4I(0.005)²) < 1008 and the integer arithmetic (Corollary 1.3);
  - 2⁻ⁿn⁻⁴√(n+½) < 1 (after Theorem 1.4);
  - the brackets for θ₁, σ₁, arcsin(1/28), G and c₀;
  - (B0)–(B4) together with g_b, sin θ_c and r_b at n = 1008;
  - (C0)–(C6) and s̲ > 1/28 at the three (N₀(η), η);
  - ρ⁻₂₁₂₈ > 15 and ρ⁻₂₂₆₈ > 17.

  The other decimals are table entries (checked in group [6]), citation numbers, or the explicitly numerical Remarks 8.2–8.4. The reduction to n = N₀(η) is the analytic monotonicity of Lemmas 6.1 and 7.1 and of Corollary 1.3, as the script and §9 both say. So the §9 claim "every numerical inequality used in a proof is verified rigorously" is accurate.
- **Run.** `timeout 900 nice -n 10` in a fresh `git archive` copy. Exit 0, 0.6 s, empty stderr. Output byte-identical to the committed file. 61/61 proof checks and 54/54 supplementary checks PASS.
- **Agreement with my independent `code_audit1/iv_conditions.txt`.** All band and cap ratios, κ_h, β\*, r_b, g_b, sin θ_c, I(η) and ρ⁻ agree to the printed digits, up to the direction of the last-digit rounding. Two apparent differences are explained:
  - (C1) at N₀ − 28: the script prints lower ends ≥ 1.0045243 and 1.0018963, and I printed 1.0045244 and 1.0018964. The script rounds lower bounds down.
  - Remark 8.2 instances: my ρ⁻ lower bounds (15.0819, 15.4072, 15.7333) came from conservative Riemann sums for I(η). The script's closed-form enclosures (15.0848, 15.4101, 15.7362) lie above them.

**Fix 2.** Remark 8.2 is titled "smaller degrees; numerical". It now begins "This remark is a numerical observation (40-digit floating point, `code/caps.txt` and `code/count.txt`) and is not used elsewhere", and says "(C0)–(C6) hold there numerically". This is correct: `caps.py` and `count.py` use 40 digits.

**Fix 3.** l. 796 now reads "within distance π/(n+½) > r_c of the ϑ_i", as required.

**Fix 4.** The titles at l. 672, 791 and 803 are now "the band", "the caps" and "zeros in the cap". "Lemma T" and "Proposition C" no longer occur in `main.tex`.

### 2. Margin statement and the 17.7038… correction

- **Margins.** The enclosures give (C1) ≤ 0.99736289 at (6188, 0.001) and ≤ 0.99212284 at (2268, 0.002). These are the two largest ratios among (B0)–(B4) and (C0)–(C6); the next is (C2) at (1008, 0.005), ≤ 0.62108033. So (6188, 0.001) is the closest to 1, and the paper is right to state both values.
  - Lemma 7.1's "at most 0.99213" and "at most 0.99737" are valid upper bounds.
  - §9's "0.99212…" and "0.99736…" are correct truncations (true values 0.992122839… and 0.997362886…).
- **17.7038….** ρ⁻₂₂₆₈ ∈ [17.70389139, 17.7038914]. The paper's "…" convention is truncation (15.3108… for 15.310833…, 14.998… for 14.998394…), so "17.7038…" is right. The old "17.7039…" was a rounded value. Table 3's "17.704" is correctly rounded, in keeping with the table's rounding convention.

### 3. Other changes

All of the following are correct and introduce no error or overclaim.
- **l. 46.** The abstract now says "n ≥ 1008" (Theorem 1.1 requires it).
- **l. 56.** "pp. 22–23" is correct: in arXiv:1003.4237v1 the quoted passage starts on printed p. 22 ("There are few classical facts…") and Theorem 5.6 and the question are on p. 23.
- **l. 73, Pleijel.** "which extends to closed surfaces" is true (Bérard–Meyer).
- **l. 73, Donnelly.** The scope is accurate. The zbMATH review (Zbl 1296.58018) states the result for Dirichlet eigenfunctions on relatively compact domains in complete Riemannian manifolds, improving Bérard–Meyer's γ(n) to γ(n) − ε(n). A closed surface is such a domain in itself.
- **l. 75, EJN.** `\cite[Remark~1.2]{EJN07}` is the right place.
- **l. 75, Badger–Jeznach.** The label "[Ley96]" is what the original paper prints, so the quotation is now verbatim. My round-1 report called the old "[Leydold96]" verbatim; that overlooked the label.
- **l. 112.** The added restriction n ∈ 28ℕ, n ≥ 1008 makes the claim weaker and safe.
- **l. 155, Leydold credit.** This is accurate. Thesis pp. 63–64 build u = u₁ + ε₂(u₂ + ε₁u₃), with u₁ = P_ℓ^k(cos θ) sin kφ, u₂ = P_ℓ^ℓ(cos θ) cos ℓφ (the unrotated sectoral harmonic) and u₃ zonal. Rotating by φ₀ = π/(2m) turns u₁ + ε₂u₂ into P_n^m cos mφ − ε₂P_n^n cos nφ. Since m = n/2 ∈ 14ℕ and n are even, the Condon–Shortley phase does not matter, so "positive factors" holds. EJN do use a rotated sectoral harmonic.
- **l. 364.** The proof gives (√A+1)/sin θ ≤ (n+2)/(2 sin θ) while the statement has n+4, so the added clause is right.
- **l. 408.** For μ = 0, Q = (n+½)² + 1/(4 sin²θ) > (n+½)².
- **l. 773.** The r_c formula matches Lemma 7.1, Table 2 and the script, and r_c < n^{−1/2} follows from 40√(2π) > 100.
- **l. 798.** In the grid data, A > 0 and a enter (K1)–(K5) only through F = A·a, |a| and |a′| (σ_c, M, α_P, α_M). So replacing (A, a) by (−A, −a) changes neither F nor (eq:aBern), (Z) or (K1)–(K5).
- **l. 863.** "numerically" has been added.
- **Scripts.** The edits to `band.py`, `caps.py`, `constants.py`, `count.py` and `tradeoff.py` change only labels, comments and two printed header lines. `count.py` now describes its η loop correctly. Outputs differ from revision 0 only in those label lines.

### 4. Build, metadata, scripts

- **Build.** Fresh copy via `git archive 836347e1` in `/tmp/audit1_r1`; four LaTeX passes (nice 10, timeout 900), each exiting 0. `main.log` has no LaTeX or package warnings, no undefined references, no overfull or underfull boxes and no rerun request.
- **PDF.** 22 pages, letter size. The fresh PDF and the committed `main.pdf` both have 488 568 bytes. They differ only in /CreationDate, /ModDate and /ID, and are identical once these are neutralised. `pdftotext` output is identical.
- **Metadata.** Title in full; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 41) and `pdfauthor` (l. 8) are unchanged.
- **Acknowledgment.** The acknowledgment line (l. 904–905) sits just before the bibliography (l. 907). It is the only mention of software tools; the other `@` hits are LaTeX column specifications.
- **E-mail addresses and tool names.** There are none in `code/certify_intervals.py` or its output.
- **Scripts** (nice 10, timeout 900, 2 threads). `constants.py` (4.7 s), `band.py` (0.8 s), `tradeoff.py` (0.2 s), `caps.py` (6.4 s), `count.py` (0.2 s) and `certify_intervals.py` (0.6 s) all exit 0 with empty stderr. All six outputs are byte-identical to the committed `.txt` files. Precision is as §9 states: 30 digits for `band.py`/`tradeoff.py`, 40 for `caps.py`/`count.py`.

## Confirmation round (revision 2)

- **Checked:** revision 2, commit 05a62445.
  - `main.tex` md5 e76c8c302e3a933465bfd4e5ceb220d0 (matches).
  - `main.pdf` md5 a956cf46d2c8026b444b5809291cd1f8 (matches), 22 pp.
  - `code/certify_intervals.py` md5 6b260839c81315de5331b7ef0ab2ae89 (matches).
  - `code/certify_intervals.txt` md5 90b7adffb4881244a660bd1c2713d50a (matches; my rerun reproduces it byte for byte).
- **Read:** the "Revision 2" section of `REVISIONS.md` and the text diffs `git diff 836347e1 05a62445` of `main.tex` and `code/`.
- **Scratch:** builds and reruns in `/tmp/audit1_r2`; no other files edited.

### Verdict: PASS

- The problem that remained after the revision-1 round (the misstated upper bound for c_N) is fixed exactly as specified.
- The new Bérard–Meyer citation is correct in authors, title, journal, volume, issue, pages, year, DOI and theorem number. I checked it against the article itself.
- The new `frac` helper is correct. The certifying script still verifies all 61 inequalities used in the proofs, and its output is byte-identical.
- The fresh build is clean and identical to the committed PDF up to dates and /ID.

Nothing remains.

### 1. The upper bound for c_N

- **The five replacements** are verbatim my texts:
  - l. 46: `Pleijel's method gives $\cN\le0.6917$;`
  - l. 73: `improves this to $N(g)\le(0.6917+o(1))n^2$;`
  - l. 73: `thus $\cN\le4/j_{0,1}^2-\delta=0.6916\ldots-\delta$ for some tiny $\delta>0$.`
  - l. 897: `We now know $0.2510820\ldots\le\cN\le0.6916\ldots-\delta$ with a tiny $\delta>0$.`
  - l. 899: `Can one prove $\cN\le0.6916\ldots-\delta$ with a reasonable $\delta$,`
- **Search of the whole `main.tex`.** The only remaining "0.69" is the Nazarov–Sodin quotation at l. 63, which is unchanged ("improved by Pleijel [41] to $0.69n^2$"). No "0.691" or other truncated value stated as a bound remains. The clause "the constant is $4/j_{0,1}^2=0.6916\ldots$" (l. 73) is unchanged and correct.
- **The values.** 4/j₀,₁² = 0.6916602761…, so 0.6917 is a valid upper bound and "0.6916…" is a correct truncation.

### 2. The Bérard–Meyer citation [BM82]

- **Crossref** (DOI 10.24033/asens.1435): Pierre Bérard and Daniel Meyer, "Inégalités isopérimétriques et applications", Annales scientifiques de l'École normale supérieure, vol. 15, no. 3, pp. 513–541, 1982. The article's header reads "Annales scientifiques de l'É.N.S. 4e série, tome 15, no 3 (1982), p. 513-541". The entry (l. 915–917) matches in every field, including "(4)".
- **The article.** I read the scan from the journal's digital archive and saved nothing in the repository.
  - p. 513 sets up a compact Riemannian manifold "avec ou sans bord", with the Dirichlet problem or the problem without boundary.
  - The introduction (p. 514) states the result as "(théorème II.7)": there is γ(n) < 1 with lim sup ν(k)/k ≤ γ(n). It adds that "le théorème II.7 généralise" the results of Pleijel and Peetre.
  - Part II, "Généralisation du théorème de Pleijel-Courant" (p. 523), defines in its n° 1 a compact (N, g) "de bord ∂N (éventuellement vide)", and ν(k) as the supremum of the number of nodal domains of eigenfunctions of λ_k.
  - Item 7 (p. 524) reads "7. THÉORÈME. — Soit N une variété riemannienne compacte à bord (éventuellement vide). Alors … lim sup ν(k)/k ≤ γ(n) < 1".
  - §II.8 (p. 525) gives "γ(2) = 4/j₀² ≈ 0,692".
- **Conclusion.** "[BM82, Theorem II.7]" is the right theorem, in the article's own numbering. On S² the eigenvalue n(n+1) first appears at position n² + 1, so the theorem gives D(g) ≤ (4/j₀,₁² + o(1))n². Proposition 1.5 then gives N(g) ≤ (0.6917 + o(1))n², which is the bound stated at l. 73. In the PDF the citation renders as "[BM82, Theorem II.7]", and the entry appears in the reference list on p. 22, in alphabetical order after [BH16].

### 3. The `frac` helper

- **The defect.** In mpmath 1.3.0, `man_exp` returns the unsigned mantissa. The old helper therefore returned |x| for a negative endpoint and 0 for ±∞ or NaN. I tested this: −0.75 gave 3/4, and the lower end of [−2, 3] gave 2.
- **The new helper** reads (sign, man, exp, bc) from `_mpf_`. It raises an error on non-finite values (zero mantissa with nonzero exponent: +∞, −∞, NaN), accepts zero, and returns the exact signed rational. Tests: −0.75 gives −3/4, [−2, 3] gives −2 and 3, and ±∞ and NaN raise `ValueError`.
- **Instrumented run.** I ran the revision-2 script with a counter in `frac`. It made 724 endpoint conversions, none negative and none non-finite. So the old and new helpers agree on every call, and the revision-1 certification was already valid. The guards that now take effect (`assert LO(b) > 0` in `band()`/`cap()`, and the range assertions in `iv_asin`/`iv_atan`) all pass. The instrumented output is identical to the committed one.
- **Rerun.** In a fresh `git archive` copy (timeout 900, nice 10): exit 0, 0.6 s, empty stderr, output byte-identical (md5 90b7adff…). 61/61 proof checks and 54/54 supplementary checks PASS. The list of checks is unchanged from revision 1, whose coverage of every proof inequality I verified in the previous round, and revision 2 adds no inequality to any proof.

### 4. Build and scripts

- **Build.** Fresh copy via `git archive 05a62445` in `/tmp/audit1_r2`; four LaTeX passes, each exiting 0. `main.log` has no LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request.
- **PDF.** 22 pages, letter size.
- **Metadata.** Title in full; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- **Comparison with the committed PDF.** Both files have 488 755 bytes. They differ only in /CreationDate, /ModDate and /ID, and `pdftotext` output is identical.
- **Author line and acknowledgment.** The author line (l. 41, `pdfauthor` l. 8) and the acknowledgment line (l. 904–905, just before the bibliography at l. 907) are unchanged.
- **Other scripts.** The other five scripts are unchanged since revision 1. Rerun, they all exit 0 with empty stderr, and their outputs are byte-identical.
