Curated by Paata Ivanisvili

# Paper audit 2: `paper/busemann-k-intersection-full`, draft 1 (N118)

- Audited file: `main.tex`, md5 `62d63a03b7229bed42e7a0de28627910` (08:31 PT, 22 December 2026; 16 pages, 744 lines), the same at the end.
- Written 08:55–09:15 PT, 22 December 2026. No report of audit 1 and no report on part 2 of the target was opened.
- Disclosure: I am the author of the blind reconstruction of part 1 (Theorem 1, Corollaries 2, 3). My proof there is different from the one in the paper. Part 2 (Theorems 4–6, Corollary 7, Lemma 4.2) was new to me.
- `code_audit2/fixes.diff`: md5 at the end. Tested: `patch -p1` applies, three runs of pdflatex without warnings, undefined references or overfull lines, 16 pages.

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 1 MAJOR, 9 MINOR

Every theorem, corollary, lemma and proposition is correct as printed, and every proof is complete and correct. The major point is a missing credit: Theorem 4 is known for k = 1. No number of a statement and no formula changes.

## 1. Statements that had not been checked twice

"Complete" means: I derived every line again and found no gap.

| Statement | Proof |
|---|---|
| Lemma 4.2 and the equality cases of Theorem 1 without Lieb's theorem | **complete and correct** |
| Theorem 4, Proposition 6.1 (stability for all bodies) | **complete and correct**, given Theorem 4(a) of [Ivk2], which is a final paper with two audits and which has exactly the hypotheses that are used (real 0 < k < n/2, δ and c depend only on n and k) |
| Theorem 5, Lemma 7.1 (polar centroid bodies, −1 < p < 2) | **complete and correct** |
| Theorem 6, Lemma 8.1 (Fourier mean bodies, 0 < p ≤ n/2) | **complete and correct** |
| Corollary 7 (Radon transform) | **complete and correct** |
| Lemma 5.1 (new short proof of the formula of Koldobsky) | **complete and correct**; one clause is made explicit (m5) |
| Remark 5.2 | correct for smooth functions, as stated; the extension to L^p is made explicit (m6) |

Theorem 1 and Corollaries 2, 3 (checked twice before; the arrangement in the paper is new): also complete and correct.

## 2. Line by line

**Section 2.** Lemma 2.1: ∫e^{−πλN²} = λ^{−n/2}; (b) by Plancherel, s^{−n/2}(1+1/s)^{−n/2} = (1+s)^{−n/2}, the phase u cancels because it has degree 0; (c) (P^{1/P}Q^{−1/Q})^{nQ/2}(P^{−n/2})^{Q/P} = Q^{−n/2}. Lemma 2.2: 2k < n makes the tail integrable; the identity is one of distributions on ℝⁿ, so no part at the origin is lost; r = 1/t gives t^{−k−1}dt = r^{k−1}dr.

**Section 3.** κ > n/4 > k/2 if and only if k < n/2; for −2 < k ≤ 0 all steps hold. J[G]: the integrand is O(x^{−k/2−2}), so k > −2 is needed and enough. Step 1: s = e^{−2t}, β = (n−2k)/4, Re 2∫₀^∞e^{−2βt+2πitτ}dt = 4β/(4β²+4π²τ²). Step 2: φ'' ≥ Q|z+th|^{Q−2}|h|² for Q ≥ 2 and |z+th| ≥ |h||t−t₀|; the last integral is a positive continuous function of t₀ and equals ½ for |t₀| ≥ 2. Step 3: s^{κ−1−n/2}ds = x^{k/2−1}dx for x = 1/s because n/2−κ = k/2; the three brackets add up to ∫₀^∞x^{κ−1}e^{−πxr²}dx = c_κ^{−1}r^{−(n−k)}; |h|⁴ ≤ 2|h|^{x+1} for 2 ≤ x ≤ 3 and |h| ≤ 2. If J[a] = +∞, nothing is to be shown. Lemma 3.2: Fubini for the quadratic form by κ > n/4, Tonelli for the powers.

**Section 4.** Lemma 4.1: J scales with λ^{−n}, A with λ^{−k}; the case A[a] = 0 uses |a| ≤ 1. (4.3), (4.4): A[G]/m_k = π^{n/2−k}Γ(k/2)/Γ((n−k)/2), and 2k/n−1+1/p = 1/q. Lemma 4.2, Step 1: the formula holds for almost every θ and all r > 0; g(0) ≠ 0 and the constancy of ζ follow from the limit r → 0; g(r₀θ)/g(0) is continuous, so P is; the same for f after the change to the continuous representative, which needs g ∈ L¹. Step 2: positive definiteness. Step 3: N ≥ c₀|x| by compactness, so g₁ is smooth, and P is a quadratic form. Equality: ∫|g| = μ = 1, so Lemma 4.2 applies. The invariance under GL(n) has the right exponents (−1+1/q = −1/p).

**Section 5.** (5.1) in polar coordinates is ∫_HΨ̂ = ∫_{H^⊥}Ψ. (b): averages over the k-dimensional subspaces of a hyperplane. Corollary 3(b): the difference F̂_K−W has degree −k > −n and support {0}, hence it is 0; W may change its sign, which Theorem 1 allows; if the left side is +∞, then K is not an ellipsoid. Corollary 2: both constants cancel against the ball.

**Section 6.** Step 0: ∫|G_i|^s = s^{−n/2}μ_i; ‖g−G‖₂² = ‖g‖₂²−‖G‖₂²−2∫(g−G)G. Step 1: 1−|c| ≥ ½(1−c²); |{σ ≤ ½}| ≤ 2^{−n}·4‖g‖₂² ≤ 4; |tV∖Y| ≤ 4s₀^{−4}‖g−G‖₂²; |Λ|+|Λ+s| ≥ 7/4 > 3/2; 2√2·n·s₀ = ½; |c_j| ≤ 2 by Cramer's rule; |det D| = 1 and 2m√n ≤ 8√n. The transformation rules for f, g, G, V under K ↦ TK are right. Step 2: λ^n ≤ (1−2^{−n})^{−1}(λ^n−R₁^n) for λ > 2R₁. Step 3 (i): |x| ≤ Cτ^{−(n−1)} from the two estimates of |Θ|; (ii): f_i(x)−f_i(x+y) ≥ e^{−π}−e^{−4π}. Step 4: ∫f = 1 and ∫|g| = 1 by homogeneity, so Lemma 4.2 applies to the limit; K_i = {f_i ≥ e^{−π}}. Theorem 4 from Proposition 6.1: d(K) ≤ 1, 1−η ≤ e^{−ηd²}. The consequence for k > n/2: |I_kB_K|^k ≤ e^{−c(n−k)d²}|I_kK|^k.

**Section 7.** (7.1), (7.2): the signs of 1+n/p for p > 0 and for −1 < p < 0, and the entropy term for p = 0, are right; equality only for K = −K. (7.3): C_{n,p} = ∫2πt^{n+p+1}e^{−πt²}dt; for p = 0 the coefficient is 1/|K| because ∫f = 1. Lemma 7.1: (ε+2πis)^{−k} has the modulus at most (2π|s|)^{−k} and the limit has the real part cos(πk/2)(2π|s|)^{−k}, 0 < k < 1; for p = 0 the logarithms of ε cancel. (7.7): the integrals scale with λ^{−k} = λ^p; for p = 0 Frullani's integral gives −log λ. Conclusion: ∫_Sλ^n = |S||Γ_pK|/|Γ_pB|. Equality: only Step 3 of Lemma 4.2 is needed, since f has a Gaussian bound.

**Section 8.** Lemma 8.1: |χ̂|² is bounded and integrable, so the ray integral is locally integrable; for p = n/2 the isometry is Theorem 2 of Gressman and Stein. (8.1): the rearrangement of ‖·‖_{L_R}^{−(n−α)} is right; |L_R|^{α/n} is bounded, so R = ∞ is allowed; a dilate of L_∞ of volume less than 2^n|E| satisfies the hypothesis of Burchard's theorem. (b): exponents s = 2n/(2n−p), s' = 2n/p; the statement of Haddad and Ludwig (Theorem 1 with α = n−p) is quoted correctly; Fatou's lemma gives the inequality for all χ ∈ L^s, and equality passes to the inequality of Haddad and Ludwig. The factor |det T|^{−2+p/n} is right. Corollary 7: (8.2) for the two charts; −n+k+d = k−1; F̂(s,ω) = (2π)^{1−k}R_kg(ω,−s); k < d is needed for the local integrability of |ξ'|^{−k} and holds, also for d = 1. For k = 1 the constant agrees with a direct computation for (1+|y|²)^{−d/2}.

**Own numerical tests** (`code_audit2/check_part2.py`, `.txt`; evidence only). Theorem 5 for n = 2 (400 random bodies without symmetry for each of ten exponents between −0.95 and 1.9) and n = 3 (bodies of revolution): no quotient above 1, ellipsoids give 1. Theorem 6(a) for n = 3 and p = 0.4, 0.8, 1.2, 1.4, 1.5: two balls at four distances give quotients between 0.28 and 0.87, an ellipsoid gives 1.

## 3. Issues (exact texts in `code_audit2/fixes.diff`)

- **M1 (MAJOR, credit), after Theorem 4.** For k = 1 (n ≥ 3) and all star bodies the theorem is known: after a central projection it is the inequality with a quadratic remainder for the Radon transform of A. Drouot, J. Funct. Anal. 268 (2015), Theorem 2; the companion paper [Ivk2] says so. The draft does not mention it and calls all results of Section 1.2 new "beyond the cases that are quoted". New sentence and reference. The same sentence says that near the ellipsoids the theorem is Theorem 4(a) of [Ivk2].
- **m1, Section 1.1.** Busemann's inequality with its equality cases needs n ≥ 3; for n = 2 there is equality for every K.
- **m2, Section 8.1.** Inequality (8.1) is Lemma 10 of [HL25] (arXiv version 3) for all nonnegative functions, so for all sets of finite measure, not only for convex bodies. New are only the equality cases for general sets.
- **m3, Section 1.5.** For integers n/k ≥ 3 the condition F̂_K ≥ 0 is needed only if n/k is odd ([Ivk1, Theorem 3.1], [Ivk2, Section 1.3]).
- **m4, Section 1.3.** Adamczak, Paouris, Pivovarov and Simanjuntak write on p. 9 of the published version that they make no claim that the condition n/|p| ∈ ℕ is necessary, and hope for work on the other values. Theorem 5 answers this; the sentence is now quoted (compared with the published text).
- **m5, Lemma 5.1 (fix R2 of the hostile audit).** The proof gives the identity as one of locally integrable functions on ℝⁿ, but (a) and (c) speak only about ℝⁿ∖{0}. Both places are made explicit.
- **m6, Remark 5.2 (fix R3).** "Is a contraction" → "extends to a contraction from the space of even functions in L^{n/(n−k)}"; for such f the relation between the mean values holds for almost every H.
- **m7, Section 1.4 (R1).** J = +∞ arbitrarily close to G, so J has no derivative there: "formal derivative", with a reference to the tangent inequality (3.2).
- **m8, Section 1.5.** One sentence says that the two companion papers were written before this one and still call the inequality open for the integers k < n/2 that do not divide n.
- **m9, Section 6.** V_i, V (sets) and V_k(K) (functional) stand side by side. The sets are renamed U_i, U.

## 4. Claims, credits, citations, form

- Abstract and introduction claim nothing beyond the theorems. "As far as we know … new" is justified after M1; my searches (arXiv, Crossref, web; 22 December 2026) found no earlier proof of Theorem 1, of Theorem 5 for non-integer n/|p|, −1 < p < 0, or of Theorem 6 for non-integer n/p.
- Compared with the sources: Gressman–Stein (preprint; Theorems 1, 2), Yaskin (Question 1, Theorems 2, 3, 5), the survey [ANRY23] (Section 4, (5), (6)), Koldobsky–Paouris–Zymonopoulou (Question 3, quotation verbatim), Adamczak et al. (Theorems 2.2, 2.3), Langharst–Manui–Zvavitch v3 (Theorems 14, 15, the question in Section 1.4), Haddad–Ludwig (Theorem 1, Lemma 10), Rubin (Theorem 6.1), Christ (arXiv:1106.0719), Drouot (Theorem 2), the statements quoted from [Ivk1] and [Ivk2]. All are quoted correctly, except for M1, m2, m3.
- Not opened: Babenko, Beckner, Lieb, Burchard, Busemann, Petty, Lutwak–Zhang, Oberlin–Stein, Saroglou–Wannerer, Milman–Shabelman–Yehudayoff, the books. The form of the sharp Hausdorff–Young inequality was compared with two papers of Christ (arXiv:1406.1210, 1506.00153), that of Burchard's theorem with [HL25, Theorem 4].
- Bibliographic data: 21 entries compared with Crossref; no error.
- Section 1.5: "contains Theorems 1, 3 and 4 of [Ivk1] and Theorems 2 and 5 of [Ivk2]" and the list of results that give more are correct.
- Form: author line, PDF author, one disclosure sentence, no other names, no working files or internal words; all references are cited. `main.tex` contains no sentence like "under check"; only `STATUS.md` does. Pages 1–5, 8, 10, 12, 15 and 16 were looked at as images.

No stronger statement is proposed; there is no optional diff.

md5 of `code_audit2/fixes.diff`: `2e4f3a9838c1cb86908a30394226c249`
