# Paper audit 1 — `paper/riesz-max-principle/main.tex` (N047)

**STATUS: PASS WITH FIXES** (audit 1, completed 2026-12-08 02:15 UTC).

Every theorem, lemma and proposition is correct as stated, and every proof is complete. This includes the 19.2 sphere proof
(checked independently, line by line), the new Cauchy–Schwarz proof of Θ_m(s) = ρ_m(s) and all the other items beyond the
verified list. Every decimal in the body of the paper is correct and rounded down. Hygiene passes. Seven text-level fixes are
required:
- the conditional converse of Proposition 8.2 assumes more than (C_1) as stated;
- the abstract states item (1) without m ≥ 2;
- the abstract's last sentence overstates what the missing lemmas would settle; §1.4 says the same thing imprecisely;
- one remark after Theorem D is inaccurate;
- one workshop title lacks its serial comma;
- 13 appendix decimals are rounded up instead of down.

Read: `targets/ROLES.md`, `main.tex` (all 762 lines), `main.pdf` (fresh build), `STATUS.md`, `targets/riesz-max-principle/`
`AUDIT.md`, `NOTE.md`, `audit_hostile.md`, `blind_reconstruction.md`, `constructor_A.md` §§4–5. Not read: `AUDIT_paper_2.md`.
Scripts (single-threaded, all outputs < 10 kB): `code_audit1/crossref_check.py`, `numbers_check.py`, `a2_table.py`, each with
its `.txt` output. Downloads were kept in /tmp only.

---

## Required fixes

### Mathematical

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| M1 | §8.2, paragraph after the proof of Prop. 8.2 (l. 656), sentence "Conversely, a positive answer to Problem~\ref{prob:ML1} would imply $\MP(3,1)$ if $(\mathrm C_1)$ holds and if every $1$-reflectionless measure … for large $n$." | The conditional names the wrong hypothesis. As defined (l. 623), (C_1) only says that *some* nonzero 1-reflectionless measure with linear growth exists. The sketch needs the stronger compactness step: the blow-up limits of the given counterexample sequence at its dense balls are reflectionless. Then flatness makes them lines, and the rescaled measures contradict (ML_1). From (C_1) as stated plus flatness one only gets some λH¹ on a line, which contradicts nothing. The label "conditional" is present ("We have verified neither input"); the hypothesis must be stated correctly. | Replace that sentence by: "Conversely, a positive answer to Problem~\ref{prob:ML1} would imply $\MP(3,1)$ under two further inputs. The first is the compactness step behind $(\mathrm C_1)$ in the form in which \cite[proof of Theorem~2.3]{EN18} proves it for $0<s<1$: if $\mu_n$ is a counterexample sequence \eqref{eq:cexseq} with $s=1$ and $\mu_n(B(x_n,r_n))\ge\frac12r_n$, then every weak limit of the measures $r_n^{-1}\mu_n(x_n+r_n\,\cdot\,)$ is $1$-reflectionless. This is stronger than $(\mathrm C_1)$ as stated, which only asserts that some nonzero reflectionless measure exists. The second is that every $1$-reflectionless measure in $\R^3$ with linear growth is a multiple of $H^1$ on a line. Then blow-up limits of a counterexample sequence at its dense balls would be lines, and the rescaled measures would violate Problem~\ref{prob:ML1} for large $n$." (The next sentence, "We have verified neither input.", stays.) In `STATUS.md`, update the row "§8.2, converse" and BEYOND item 11 to match. |
| M2 | Paragraph after the proof of Thm D (l. 518): "Steps~1 and~2 do not use the sign of $f$; positivity enters only through Step~3." | Inaccurate. Step 4 also uses μ ≥ 0 directly: \|R¹μ(x)\| ≤ M/δ, and the near and far integrals of positive kernels against dμ, bounded through μ(B(x*,2δ)) and the layer-cake formula. | "Steps~1 and~2 do not use the sign of $f$; Steps~3 and~4 use $f\ge0$." |

### Scope

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| S1 | Abstract, item (1) (l. 43): "(1) For measures with continuous density on an $m$-plane and $m-1\le s<m$, the best constant is" | Without m ≥ 2 the abstract claims the sharp constant ρ_1(s) on lines for 0 < s < 1. The paper does not prove this: Theorem A and Theorem 3.8 assume 2 ≤ m < d, and the Cauchy–Schwarz proof that Θ_m = ρ_m needs ∫P_1\|u\|^{-1} < ∞, which fails at m = 1. (Numerically Θ_1(s) = ρ_1(s) at s = 0.3 and 0.5, `numbers_check.txt`, so the m = 1 statement may be true; but it is unproved.) | "(1) For measures with continuous density on an $m$-plane, $2\le m<d$, and $m-1\le s<m$, the best constant is" |
| S2 | Abstract, last sentence (l. 43): "We state the missing lemmas that would settle the case $d=3$." | Overstates. By §8 the lemmas (ML_s) and (ML_1) settle d = 3 only together with the compactness step (C_s), which is unverified for s ≥ 1, and, for s = 1, the flatness of 1-reflectionless measures in ℝ³, which is not known. | "We state two missing lemmas which, together with a compactness step that we have not verified for $s\ge1$ and, for $s=1$, the flatness of $1$-reflectionless measures in $\R^3$, would settle the case $d=3$." |
| S3 | §1.4 (l. 142): "Section~\ref{sec:open} states two missing lemmas: for non-integer $s$, the non-existence of nonzero reflectionless measures with growth (together with a compactness step that we have not verified for $s>1$), and for $s=1$ a stability statement for lines." | "for $s>1$" contradicts §8.1, which says "(C_s) for s ≥ 1 is conditional". The sentence also omits that the s = 1 route needs (C_1) and flatness (§8.2). | "Section~\ref{sec:open} states two missing lemmas: for non-integer $s$, the non-existence of nonzero reflectionless measures with growth, and for $s=1$ a stability statement for lines. Either would give $\MP(3,s)$ only together with a compactness step that we have not verified for $s\ge1$, and for $s=1$ also with the flatness of $1$-reflectionless measures in $\R^3$, which we do not know." |

### Citation

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| C1 | Bibliography, [Jay17] | The workshop title is "Real Analysis, Harmonic Analysis, and Applications", with a serial comma, both in the report PDF (title page and running heads) and in the DOI metadata. | "in: Real Analysis, Harmonic Analysis, and Applications, Oberwolfach Rep. …" (rest of the entry unchanged) |

### Presentation

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| P1 | Appendix A.2 table, A.4, A.5, A.6 (l. 686–705) | Decimals must be rounded down everywhere. Thirteen appendix values are rounded to nearest and lie above the computed value; in A.2, Q(ε) is described as a lower bound for the ratio. The true values (`code_audit1/a2_table.txt`; for A.4–A.6, the stored outputs `code_A/scan_*.txt` and `blind_reconstruction.md` §9) are: A.2: max-of-F row 3.2051777, 5.8476824, 6.1960819; max-of-N row 7.0495518, 9.2940863, 9.6393971; Q row 1.3533813, 1.4909540. A.4: 1.5469132, 2.3035420, 1.8357797. A.5: 1.56829/1.51388 = 1.03594. A.6: 0.682089/0.649234 = 1.05061. | A.2 table: keep the row labels and the column ε = 1, 0.5, 0.25, 0.1, 0.05, 0.02, and replace the six numbers of each row. Second row (maximum of the in-plane field): "3.2051 & 4.3257 & 5.2088 & 5.8476 & 6.0654 & 6.1960". Third row (maximum of the normal field): "2.9158 & 4.9630 & 7.0495 & 8.7186 & 9.2940 & 9.6393". Fourth row (Q): "0.9097 & 1.1473 & 1.3533 & 1.4909 & 1.5323 & 1.5557". A.4: "$1.546$, $1.845$, $2.303$ and $2.984$" and "$1.8137$, $1.8357$, $1.8417$, $1.8438$". A.5: "$1.035$, $1.113$ and $1.383$". A.6: "the ratio is $1.050$". A.3: append "(rounded to six decimals)" after the list of ratios, since the stored output has only six decimals. Also make `code/check_constants.py` §4 print truncated values (it uses `:.4f`), so that A.2 stays "reproduced by" the script. |

---

## Optional suggestions (not required)

- O1 (paragraph after the proof of Thm D, the "8300" sentence). Add "($\theta_{\mu_\delta}\le\theta_\mu$, because $t\ge1$)". The
  remark is correct: θ_{μ_δ} ≤ θ_μ ≤ 4A, sup over supp μ_δ → A, and 1 + 4C_1(3,1) = 8246.33… < 8300. The step is just unstated.
- O2 (Remark 6.2). The maximum of g has a two-line proof: g′(R) = (log((R+1)/(R−1)) − 2R)/R³, so the maximizer R* solves
  R tanh R = 1, and g(R*) = R* = 1.1996786…. With this, the remark need not point to Appendix A. Checked symbolically and to
  15 digits in `numbers_check.txt`.
- O3 (proof of Thm 3.8, "\|a+bv/t\|>0 for almost every v"). This needs (a,b) ≠ 0. That holds because (a,b) = 0 would give
  e·R^sμ(x) = 0 although \|R^sμ(x)\| = ρA > 0. A half-sentence would make it explicit.
- O4 (§8.2, "multiples of H^s on an s-plane are reflectionless (see [Tol26, §4])"). [Tol26, §4] states this only implicitly
  (it asks whether reflectionless measures are flat). It is elementary: the kernel is odd, so R^s(ψH^s|_L) pairs to 0 against 1
  when ∫ψ = 0. One could add "(elementary, by the oddness of the kernel)".
- O5 (l. 571, "The next three statements constrain it"). Lemma 7.3 is a tool; Lemma 7.4 and Proposition 7.5 are the constraints.
- O6 ((K2)). ENV14 proves the componentwise principle in ℝ² (its section "The maximum principle", C^∞ densities, 1 < s < 2).
  Its concluding remarks say that the same proof works for s ∈ (d−1, d) in any ℝ^d. The current attribution "see [EN18, §1]"
  is acceptable; the precise pointer could be added.
- O7. After the fixes, update the md5 values in `STATUS.md` and, if A.2 changes, `code/check_constants.txt`.
- O8. For lines (m = 1, 0 < s < 1), every ingredient of the upper bound in Theorem A holds except Θ_1(s) ≤ ρ_1(s): Theorem 3.4,
  the first part of Corollary 3.6, and Proposition 3.7 all hold for m = 1. A grid search gives Θ_1(s) = ρ_1(s) at s = 0.3 and
  0.5, and near (a,b) = (0,1) the second-order condition P_1(0) < ρ_1(s)/2 holds there. The paper could pose this as a
  question; it must not be claimed (S1).

---

## Details

### 1. Hygiene (all pass)
- A /tmp copy of `main.tex` compiles with three pdflatex passes. There are no LaTeX warnings, no undefined references or
  citations, and no over- or underfull boxes. The PDF has 16 pages, and its text equals that of the committed `main.pdf`
  (empty `pdftotext` diff).
- md5: `main.tex` 2e8b4739a99a7aaa50421ce0750112ed and `main.pdf` dd28b36a0971e0d237389baede185a2f, both as in `STATUS.md`.
- The author line is exactly "Curated by Paata Ivanisvili" (uncapitalized, also in the running heads), and so is the PDF
  Author; Creator and Producer are empty. There is no affiliation, address or e-mail.
- The acknowledgment (unnumbered subsection before the bibliography) is exactly the required sentence, character by character.
  No other company, product or AI-lab name occurs in `main.tex` (grep over a list of such names).
- The bibliography has 16 entries; every entry is cited, and every citation has an entry.

### 2. Proofs, line by line
All statements below were re-derived. Unless a point is listed in the fixes, it is correct.

- **§2.**
  - Lemma 2.1: the operator norm of DK is max(1,s)\|z\|^{−s−1}; the layer-cake bounds (s+1)θt^{−1} and max(1,s)θt are right.
  - Lemma 2.2: ε(r) = Λβ(β−s)^{−1}r^{β−s}; the truncated kernels K^{(r)} are uniform limits.
  - Lemma 2.3: Tonelli applies. The bounds ω(δ) and 2ω(δ) hold, and the last statement holds (density ≥ ∫_{B(x,ε_0δ)}φ_δ dν > 0).
  - Remark 2.4 and Corollary 2.5 hold.
  - Lemma 2.6: the ψ-derivative, the asymptotics 2Γ((m+1)/2)/(√πΓ(m/2)(m−s)) and the special values ρ_2(1) = π/2,
    ρ_3(1) = 4/π, ρ_3(2) = 2 are right (also numerically to 12 digits).
- **§3.**
  - Lemma 3.1: the Beta integral and c_{m,α}\|S^{m−1}\| are right, and the γ = −1 moment is ρ_m(s)(m−s)/(m−1).
  - Proposition 3.2, Step 1 (Gaussian subordination): P^{(a)}_t = ∫g_λ dπ_t holds by the Gamma integral. The substitution
    κ = λτ/(λ+τ) gives the inner integral λ^{1−a/2}∫_0^λ κ^{b/2−1}(λ−κ)^{a/2−1}e^{−κ\|w\|²}dκ, and the λ-integral gives
    Γ(a/2)t^{−a}e^{−κt²}.
  - Proposition 3.2, Step 2 (continuation): the dominating function C(1+\|v\|)^{−m−a_1}(\|w−v\|^{a_1−m} + \|w−v\|^{a_2−m}) is
    integrable when a_2 − a_1 < m.
  - Proposition 3.2, Step 3: β = s−1 < m−1 makes the boundary terms vanish, and ∂_tP_t = −t^{−1}div_v(vP_t).
  - Proposition 3.2, Step 4 (s = 1 by continuity) holds. (I0)–(I2) also agree with direct quadrature at m = 1, s = 0.5
    (residuals ≤ 10^{−23}, `numbers_check.txt`).
  - Theorem 3.4 holds; both Fubini justifications hold.
  - Corollary 3.6: the seminorm argument holds. The Cauchy–Schwarz proof (BEYOND 2) is correct: ∫P_1\|u\| = ρ, the cross
    term is odd, ∫P_1\|a\|²/\|u\| = \|a\|²ρ(m−s)/(m−1) is at most \|a\|²ρ because s ≥ 1, and the bound is attained at (0,1).
  - Proposition 3.7: for m−1 < s < m the comparison c_1t^α ≤ C_0t² with α < 2 holds, and W(t) is smooth and even because
    \|z−x_0\| ≥ δ_0. For s = m−1 the harmonic case holds.
  - Theorem 3.8: the strictness argument holds (equality would force \|F\| = A a.e.); see O3.
  - Remark 3.9 (BEYOND 4) is correct. The lower bound C*(m,s) comes from restricting the ratio to the plane. The upper bound
    ρ_m(s)C*(m,s) comes from Corollary 3.6 with Θ = ρ for m ≥ 2, s ≥ 1.
- **§4.**
  - Lemma 4.1: (a)–(e) hold; (e) because the e_N-component of each truncated integral is ≥ 0 when x_{m+1} ≤ 0.
  - Lemma 4.2: \|h\| ≤ min(1, ε\|log\|w\|\|); I_ε decreases, so Dini's theorem applies; J_ε → 0.
  - Proposition 4.3(a) holds: the normal component at e_N plus dominated convergence give c_F = N_0/ρ_m(s). N_0 is right
    (closed form equals polar quadrature for (1,0.5), (2,1.5), (3,2.5)).
  - Remark 4.4: c_F = 2π and N_0 = π² by Gauss's law.
  - Remark 4.5(c) (BEYOND 5) is correct. The normal component is ∫f(y_0+u)t(u²+t²)^{−(s+1)/2}du ~ f(y_0)B(1/2,s/2)t^{1−s}:
    a jump at s = 1, a blow-up for s > 1.
  - Theorem B: its proof and items (1), (2) hold.
- **§5, Theorem C.**
  - On the sphere, R^sσ(x) = −Ax.
  - The profile: r_0 = εe^{−1/ε}, γ(x) = 0 for \|x−p\| > ε.
  - At x_*: \|R^sμ(x_*)\| ≥ A + λN_0 − o(1).
  - On supp ν_ε the field is tangential plus normal, which gives the quadrature bound.
  - On Σ near p: h ≤ \|x′\|², \|ξ_{m+1}\| ≤ \|x′\|, distance to the equator ≤ 2ε, e_N·H(x−p) ≥ 0, x·H ≥ −\|x′\|\|H\|.
  - Optimizing λ = ρA/c_F gives (1+ρ²)^{1/2}, and the choice is optimal by Cauchy–Schwarz. Lemma 2.3 applies (β = m > s).
- **§6, Theorem D** (BEYOND 1, checked independently).
  - Step 1: (y−x)·x = −\|x−y\|²/2 on S, so the normal component is −M/(2a); this holds for any real f.
  - Step 2:
    - The formula Δ_S(−log\|x−y\|) = 1/2 is right: ∂_ϑ(sinϑ·(−½cot(ϑ/2))) = ∂_ϑ(−cos²(ϑ/2)) = ½sinϑ.
    - Bochner on the unit sphere (Ric = 1) with Δ_SU constant gives ½Δ\|T\|² = \|∇²U\|² + \|T\|² ≥ 0 on Ω.
    - The strong maximum principle on each component Ω_0 applies, since ∂Ω_0 ⊂ supp f ≠ ∅.
    - Hence A = (τ² + M²/4)^{1/2}, so τ ≤ A and M ≤ 2A.
  - Step 3:
    - Green's formula on the cap gives ∮T·n = (M/2)\|D_ϑ\| − 2πμ(D_ϑ). Removing a disc about y contributes −2π (the flux of
      ∇(−log ρ_g) through a small geodesic circle).
    - Fubini applies because ∫\|x−y\|^{−1}dμ is bounded, and μ(∂D_ϑ) = 0 because μ has a bounded density with respect to σ.
    - With 1 − cosϑ = r²/2 and sinϑ ≤ r this gives μ(B(x_0,r)) ≤ τr + Mr²/4.
    - For θ_μ: B(x,r) ⊂ B(x_0,2r); r < 1 gives 2τ + Mr ≤ 4A, and r ≥ 1 gives M ≤ 2A. So θ_μ ≤ 4A.
  - Step 4:
    - The case δ ≥ ½ gives 2M ≤ 4A.
    - \|y−x\|² = δ² + \|x\|\|y−x*\|² ≥ max(δ², \|y−x*\|²/2), using \|x\| ≥ ½. Also \|x−z\| < 2δ on D.
    - Near part: ⟨\|y−·\|^{−1}⟩ ≤ 2/δ, because the cap about y maximizes the integral by rearrangement and σ{\|z−y\| < r} = πr²
      on the unit sphere. So the near part is at most (3/δ)(2δτ + δ²M) ≤ 6A + 3A.
    - Far part:
      - \|K(b)−K(c)\| = \|b−c\|/(\|b\|\|c\|) ≤ 2δ·√2\|y−x*\|^{−1}·2\|y−x*\|^{−1} = 4√2δ\|y−x*\|^{−2}.
      - Layer cake: ∫_{2δ}^2 2r^{−3}(τr + Mr²/4)dr + ∫_2^∞ 2Mr^{−3}dr ≤ τ/δ + (M/2)log(1/δ) + M/4 (numerical spot check
        at δ = 0.1: 10.40 ≤ 11.40).
      - So the far part is at most 4√2τ + 2√2Mδlog(1/δ) + √2Mδ ≤ (4√2 + 4√2/e + √2)A = 9.15210…A < 9.16A.
    - Total: 1 + 9 + 9.1521 = 19.1521 < 19.2.
  - Thin shells: μ_δ has continuous density g_δ(\|x\|)f(x/\|x\|)\|x\|^{−2}, R¹μ_δ = ∫g_δ(t)t^{−1}R¹μ(x/t)dt → R¹μ uniformly,
    and the supports converge. The proof is complete and correct.
  - Remark 6.2: g(R) follows from the integral (checked), g(6/5) = 5/6 + (11/72)log 11 = 1.19967844…, and max g = 1.19967864…
    (see O2).
- **§7.**
  - Theorem E(a):
    - Doubling scale: the annulus bound 4^s, the geometric series (4^s/D < 1/4 because s < d), so Σ + 1 ≤ 7/3.
    - Good radius: ∫Ψ ≤ 8max(1,s)θR_0μ(B(x,4R_0)), using B(x,4R_0) ⊂ B(z,8R_0) and Lemma 2.1(c).
    - Averaging: μ(B) ≥ D^{−1}μ(B(x,4R_0)); the μ_1 term vanishes by antisymmetry; the μ_2 term is ≤ 8max(1,s)Dθ; the μ_3
      term is ≤ (s+1)max(1,s)2^sθ, from Lemma 2.1(a) with \|x−z\| < 2R_0 ≤ \|y−x\|/2.
    - The sum is C_1, and C_1(3,1) = 2061.33….
  - Lemma 7.1: div K = (d−s−1)\|w\|^{−s−1}, with no singular part because s+1 < d; c_2 = d2^{s+1}/(d−s−1), c_2(3,1) = 12.
  - Theorem E(c) and (7.2) hold.
  - Lemma 7.3: (w−z_0)·e ≥ \|w−z_0\|²/(2D); for s < 1, a^{1−s} + b^{1−s} ≥ D^{1−s}.
  - Lemma 7.4 and Proposition 7.5 hold; Λ_0 is strict, and the empty annulus gives A_n ≥ 2^{−s−3}c.
- **§8.**
  - Proposition 8.2: ε_0 ≤ 1/40 and λ ≥ 1/8 give μ(B(0,1)) ≥ 1/10; then c_2C* = 12C*, and ε_0 < (120C*)^{−1} makes (i) fail.
  - "If (C_s) holds, a positive answer to Problem 2 implies MP(d,s)" holds with (C_s) as defined.
  - The converse of Proposition 8.2 is M1.
  - (8.1): the symmetrization over the six permutations holds because three points span a plane, and absolute convergence
    holds for μ ∈ 𝒜_d. Hence c²(μ_n) ≤ 6A_n²μ_n(ℝ^d) = o(μ_n(ℝ^d)).
  - liminf_{s↑2}(2−s)C*(3,s) ≥ 1 and Questions 4–6 are correctly formulated as questions. Question 6's formula
    x·R^sμ(x) = −½∫\|y−x\|^{1−s}dμ is right.

### 3. Items beyond the verified list (`STATUS.md` 1–12)

| Item | Verdict |
|---|---|
| 1 | Theorem D, constant 19.2: complete and correct (§2 above). The total is 19.1521…. |
| 2 | The Cauchy–Schwarz proof of Θ_m(s) = ρ_m(s) for m ≥ 2, s ≥ 1: correct. |
| 3 | Lemma 2.3, last statement, and Remark 2.4: correct. |
| 4 | Remark 3.9: correct. |
| 5 | Remark 4.5(c): correct (the normal field is ~ f(y_0)B(1/2,s/2)t^{1−s}). |
| 6 | Remark 4.4: correct. |
| 7 | The 8300 sentence: correct (see O1). |
| 8 | g(6/5) = 1.1996784…: correct. |
| 9 | Theorem C, last sentence: correct. |
| 10 | Questions 4 and 6 and the liminf: fine. |
| 11 | §8.2 converse: labelled conditional, but with the wrong hypothesis (M1). Flatness in ℝ³ "not known to us" is consistent with [Tol26, §4], whose n = 1 result is the planar Cauchy case. |
| 12 | A.1: reproduced. `code/check_constants.py`, run in /tmp, gives output identical to `code/check_constants.txt`. |

Other statements stated without proof:
- (K2)'s sentence on continuous densities is Proposition 3.7 with m = d; correct.
- Remark 6.2 attributes the maximum of g to the appendix; O2 gives a two-line proof that could replace that pointer.
- No unproved claim is stated as a result, apart from abstract item (1) for m = 1 (S1).

### 4. Conditional statements
- (C_s) for s ≥ 1 is labelled conditional in §8.1, with the unverified inputs named ([JN18, Lemma 8.4], [Vih96, Lemma 2]).
  The sentence "Our reading … is an inference" is appropriately hedged. EN18's text (`data/src/P118/main.tex` l. 272–297)
  confirms the list of ingredients.
- The converse of Proposition 8.2 is labelled conditional, but the named hypothesis is too weak (M1).
- The abstract and §1.4 present the missing lemmas without these conditions (S2, S3).

### 5. Scope, novelty and credit
- PARTIAL is stated consistently in the abstract ("We do not settle the open range. Our results are partial"), in §1.4
  ("Problem 1 remains open; this paper gives partial results only") and in §8 (first paragraph and Summary). The exceptions are
  S1–S3.
- Novelty is hedged ("As far as we can tell, Theorems A, B and C are new").
- The Menger identity is credited as known to Melnikov [Mel95] and Melnikov–Verdera [MV95], and in ℝ^d to [Far00], both in
  §1.4 and in §8.2.
- The sphere result is presented as partly known: the constancy of the normal component is called classical, and the paper
  says "we did not find the maximum principle on spheres in the literature".
- Theorem E is called "known in essence", with [EN18] and [NTV98, Thm 7.1].
- The in-plane principle is credited to [ENV14], and the Poisson kernel to [CS07]. P_t is the CS07 kernel for (−Δ)^{α/2},
  α = 2σ ∈ (1,2).

### 6. References and cited statements
- **Bibliographic data.** All 16 DOIs resolve, and authors, titles, journals, volumes, issues, pages and years match the DOI
  metadata (`code_audit1/crossref_check.txt`). There are three caveats:
  - [EN18]: the series volume 261 was confirmed from the publisher's page and library catalogues (the metadata omit it).
  - [MV95] and [NTV98]: the metadata give no titles. The titles and pages are standard and agree with the bibliography of
    [EN18].
  - [Jay17]: the serial comma (C1).
- **Verbatim quotes, all exact.**
  - [EN18]: Conjecture 1.1, the constants convention, the abstract, and the sentences at l. 121, 129, 133 and 252.
  - [JNV13] l. 135 ("Proposition 6.8" is the arXiv numbering).
  - [NToV14] l. 196–198.
  - [Tol26] §4 l. 856–857 (arXiv source).
  - [Jay17], p. 2124 (report PDF; the abstract spans pp. 2123–2124).
- **Cited statements.**
  - (K1)–(K7) match [EN18]: Theorem 2.3, Lemma 2.2, Propositions 2.1 and 3.1, §4, and the remark on [VE13, Conj. 7.3].
  - [PT15, Thm 1.1]: "There are no non-trivial reflectionless measures for the s-dimensional Riesz transform if 0<s<1"; the
    paper's narrower phrasing is correct.
  - [JN18, Lemma 8.4] (arXiv numbering, §8 "Weak convergence results"): reflectionlessness passes to weak limits of uniformly
    diffuse measures with uniformly restricted growth. This matches "weak-limit lemma".
  - [Far00], eqs. (2) and (4): the ℝ^n permutation identity and its untruncated integrated form.
  - [ENV14]: see O6.
  - [Tol26, §4] supports both §8.2 pointers; the "flat ⇒ reflectionless" pointer only implicitly (O4).
- **Not checked against the source (access):** [NTV98, Thm 7.1] and [Vih96, Lemma 2]. Both are cited as in [EN18], and the
  paper says so.
- **Names in the audit request that are not in the paper:** there is no Reguera–Tolsa entry and no Tolsa book. The Tolsa
  works cited are [Tol26] (ICM 2026 survey) and [PT15] (Prat–Tolsa). Nothing is missing for the statements made.

### 7. Numerical values (`code_audit1/numbers_check.txt`, `a2_table.txt`; 40-digit arithmetic)
- **Body of the paper: no failures.** Every decimal in Table 1 (20 values) is the true value truncated, as are the abstract's
  1.8620, Theorem C's 1.86209…, the table caption's 1.86209588…, A.3's 1.8620958…, ρ_2(1.8) = 5.6615…, 2π, π², π/2,
  g(6/5) = 1.199678… ≥ 1.19967, max g = argmax g = 1.1996786…, C_1(3,1) = 2061.33…, 8246.33 < 8300, 9.1521 < 9.16 and
  19.152 < 19.2.
- **Appendix.**
  - A.2: recomputed in closed form; every entry is correct to nearest, and 8 of them are rounded up (P1).
  - A.3: matches `code_audit/audit_curvature_s1.txt` (outer radius 0.01).
  - A.4: matches `code_A/scan_disc_s*.txt` and `scan_cap60_s1*.txt` (the non-K8 runs; the K8 run at N = 192 gives 1.8355,
    so "largest found" is accurate).
  - A.5 and A.6: match `blind_reconstruction.md` §9.
  - Rounding direction: see P1.

---

## Re-review of revision 1

**VERDICT: PASS** (re-review completed 2026-12-08 02:35 UTC). All six of my required fixes are correctly applied, the other
changes introduce no error, and no fix remains.

**What was re-reviewed.**
- Revision 1 has `main.tex` md5 807c0c3001c0b8861150e3a6298f39e8 and `main.pdf` md5 50c9254de1c53559aa8ea8d6282094e8.
  These match `STATUS.md` and `REVISIONS.md`.
- I diffed it line by line against my own copy of the audited source (md5 2e8b4739a99a7aaa50421ce0750112ed) and read every
  changed line in full. Exactly 16 places changed, with no lines added or removed: l. 43, 61, 64, 71, 126, 142, 325, 518,
  656, 687–689, 697, 699, 701, 703, 705 and 725. Each is listed in `REVISIONS.md`, and nothing else changed.
- As before, I did not read `AUDIT_paper_2.md`, did not edit the paper and ran no git write command.

**My required fixes.**

| Fix | Status |
|---|---|
| M1 (converse of Prop. 8.2) | Applied, merged with the other audit's text. The hypothesis is now the reflectionless-limit form of the compactness step: every weak limit of ν_n = r_n^{−1}μ_n(x_n + r_n·) at balls with μ_n(B(x_n,r_n)) ≥ ½r_n is 1-reflectionless. The text says this is stronger than (C_1) as stated, and the flatness input is named. The added details are correct. A weak limit ν satisfies ν(B̄(0,1)) ≥ ½ and, by lower semicontinuity on open balls, θ_ν ≤ 1; so ν = λH¹\|_L forces ¼ ≤ λ ≤ ½ and L ∩ B̄(0,1) ≠ ∅. Translating by a point of L ∩ B̄(0,1) gives a line through 0, and λ lies in [⅛, ½] as Problem 3 requires. The passage is labelled "This is a sketch, not a proof, and we have verified neither input." |
| M2 (positivity) | Applied verbatim: "Steps 1 and 2 do not use the sign of f; Steps 3 and 4 use f ≥ 0." |
| S1 (abstract item (1)) | Applied: "on an m-plane in ℝ^d, where 2 ≤ m < d, and m−1 ≤ s < m". |
| S2 (abstract, last sentence) | Applied, merged. The new sentence makes the settlement of d = 3 conditional on the compactness step (unverified for s ≥ 1) and, for s = 1, on flatness in ℝ³. |
| S3 (§1.4) | Applied verbatim. |
| C1 ([Jay17]) | Applied: "Real Analysis, Harmonic Analysis, and Applications". |
| P1 (appendix decimals) | Applied. All 13 values are exactly the truncations I gave: eight in A.2, three in A.4 (1.546, 2.303, 1.8357), one in A.5 (1.035) and one in A.6 (1.050). "(rounded to six decimals)" follows the A.3 list. `code/check_constants.py` changed only in its §4 printing (truncation, 7 decimals in brackets). Re-run in /tmp it reproduces `code/check_constants.txt` exactly, its A.2 lines equal the revised table, and its 7-decimal values agree with `code_audit1/a2_table.txt`. |

**The other changes (no error).**
- **Proof of Theorem 3.8.** The text now restricts to "x ∉ L with R^sμ(x) ≠ 0" and adds "(a,b) ≠ 0 because
  e·R^sμ(x) = \|R^sμ(x)\| > 0". This is correct: (a,b) = 0 would make e·R^sμ(x) = ∫P_t(v)(a+bv/t)·F(x′+v)dv vanish. The
  restriction loses nothing, because the attained supremum is at least A > 0, so a maximizer off L has R^sμ ≠ 0.
- **Theorem D, thin-shell sentence.** The new statement (the shell's ratio tends to the ratio of μ; it is below 19.2 once the
  thickness is small, depending on f) is what the proof shows. The convergence R¹μ_δ → R¹μ is uniform, independently of the
  radial profile g_δ, and the supports converge. The ratio of μ is at most 19.16 < 19.2, so a threshold exists. The statement
  is consistent with the sentence after the proof ("nothing is proved at a fixed positive thickness").
- **EN18 tag.** The source (`data/src/P118/main.tex`) uses `\numberwithin{equation}{section}`, and the conjecture's display
  (label `f2`) is the first numbered equation of §1, so the printed tag is (1.1). The added sentence "We refer to this
  inequality as (f2)." keeps the later references to (f2) consistent.
- **Tolsa label.** The arXiv source of [Tol26] cites `NazarovTolsaVolberg1`. In its numeric (siamplain) bibliography of 111
  items this is item 90: Nazarov–Tolsa–Volberg, Acta Math. 213 (2014), 237–321, i.e. [NToV14]. The new parenthetical note is
  accurate. My first report called this quote verbatim, but the bracketed label "[NToV]" there was the paper's own and not the
  printed one; the revision now marks the substitution explicitly.

**Nothing else changed.**
- No theorem, lemma or proposition statement changed except the listed thin-shell sentence of Theorem D. All constants are
  unchanged: Table 1, ρ_m(s), C_1, c_2, 19.2, 8300 and g(6/5).

**Build and hygiene.**
- A /tmp copy of the revised `main.tex` compiles with three pdflatex passes: 0 LaTeX or package warnings, no undefined
  references, no over- or underfull boxes, 16 pages. Its text is identical to the committed `main.pdf`.
- The PDF Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and the acknowledgment is unchanged.
- The md5 values in `STATUS.md` match the files. `STATUS.md` also updates the "§8.2, converse" row and BEYOND item 11, as fix
  M1 asked.

**Optional suggestions.**
- O3 is resolved by the new (a,b) ≠ 0 sentence in the proof of Theorem 3.8.
- O7 is done: the md5 values and `code/check_constants.txt` are updated.
- O1, O2, O4, O5, O6 and O8 were not applied. They remain optional, and none is required.
