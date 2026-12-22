Curated by Paata Ivanisvili

# Paper audit 3: `paper/disc-capacity`, version 2

- Title: *Capacity of sublevel sets of logarithmic potentials in the disc: the sharp order*, 12 pages.
- Audited file: `main.tex`, md5 `db1e4327d24de3380870af47058557d9`, the same at the start and at the end; `main.pdf`, md5 `23c31dfd57dd4f25eca95d0ce391a52e`.
- Report of 22 December 2026, final version of 03:54 PT.
- The report of the other auditor (`AUDIT_paper_4.md`) was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 3.

Every proof was read line by line and every inequality was derived again. All theorems are correct as printed, with the stated constants and quantifiers. The three minor points are one inaccurate sentence on the companion paper, one symbol that is used for sets for which it is not defined, and two missing words on polynomials. The fixes are in `code_audit3/fixes.diff` (md5 `2e8380e54aeec4001fb8b7937ff0428d`).

Two optional additions with complete proofs are in separate files (Section 9). They need a second reader.

## 2. Does the main theorem answer the question?

Source: Borichev, Nazarov, Sodin, Math. Scand. 95 (2004), Section 6.2, last paragraph, p. 58. I compared the quotation with the journal version, pp. 57–58: it agrees word for word.

The source asks for a lower bound for the size of {u ≤ −cδ} in terms of the size of E, now in the unit disc and "probably" with capacity. It names an ideal bound |E|^c and an asymptotic bound |E|^{c+ε}. The paper answers this in full.

| Part of the question | Answer in the paper |
|---|---|
| a lower bound for cap{u ≤ −cδ} | Theorem 1.2, with an absolute constant, for all δ, c, E |
| the asymptotic bound (cap E)^{c+ε} | true: Corollary 1.3. The threshold depends on δ₀, as in the comparison lemma of the source, and by Corollary 1.5(ii) this is necessary |
| the ideal bound (cap E)^c | false for every fixed δ, even up to a constant: Corollary 1.5(i) |
| the best bound | its order is known for all δ and cap E: Theorem 1.4 for δ ≤ log(1/cap E), Proposition 1.6 for δ ≥ log(1/cap E) |

Two readings of the source.
- *Harmonic part.* Read literally, the source allows u = U_μ + h with any harmonic h on ℂ. Then no bound κ(cap E)^γ with γ < 1 holds, not even for μ = 0 (Proposition 6.1, correct). The paper says this openly in Section 1.2 and takes h constant, as the words "logarithmic potentials of probability measures" suggest. This is the right way to treat the question.
- *Open or closed disc.* The source has the closed interval [0,1], so its "unit disk" may be the closed one. The paper takes E ⊂ 𝔻. Its proofs also work for E ⊂ closed disc, even for E on the circle; the text for a remark is in `optional_1_closed_disc.diff`. I recommend to add it. It is not an error.

## 3. Statements and proofs

| Item | Result of the check |
|---|---|
| Section 1.2: Definition 1.1, inequality (1.1) | correct |
| (F1)–(F5), (F4) computed | correct |
| Lemma 2.1 | correct; the kernel is bounded from below on B × B, so monotone convergence applies |
| Lemma 2.2, and u ≤ log⁺\|z\| | correct; the factor 1 + η is needed if μ(ℂ) = 1, and it is there |
| (1.4), derived after Lemma 2.2 | correct |
| Lemma 2.3 | correct, (i)–(iii) |
| Lemma 3.1 | correct; ν(ℂ) = 1 follows from the means over large circles |
| Lemma 3.2 | correct; \|z − b\| = 2h − d ≤ 2h, constants 7/2 and 5 |
| Proposition 3.3 | correct; see Section 4 |
| Lemma 3.4 | correct; boundary values at most −R on K and at most 0 on \|z\| = 1 + R |
| Proposition 3.5 | correct, both cases L ≤ ℓ and L > ℓ |
| Remark 3.6 | correct; the scaling for δ > Λ keeps the inequality u ≤ log⁺\|z\| |
| Theorem 1.4(a) | correct; the last term of (3.5) is at most R/ρ ≤ 1/2, and x log(2/x) ≤ 2/e, so 3/2 in (3.6) |
| Theorem 1.2 | correct; for δ > Λ by the scaling λ = Λ/δ |
| Corollary 1.3 | correct, uniform in c |
| Proposition 1.6 | **proof complete and correct**; see Section 4 |
| Proposition 1.7 and the sentences after it | **proof complete and correct**; see Section 4 |
| Corollary 1.8 | correct (fix 3 for the wording) |
| Lemma 4.1, (4.1) | correct |
| Theorem 1.4(b) | correct; see Section 4 |
| Corollary 1.5 | correct |
| (G1), (G2), Lemma 5.1 | correct |
| Theorem 1.9, with the case of equality | correct |
| Remark 5.2 | correct (fix 2 for V_𝔻(A_t)) |
| Corollary 5.3, and the sharpness of η^{1−c} | correct; 1 − s^{2c} ≥ cη/2 and β ≤ 3η |
| Proposition 6.1 | correct |
| Section 6.2 | correct |
| Section 6.3 | **proof complete and correct**; see Section 4 |
| Section 7 | the statements that are made as facts are correct: the limit 4^{1−c}, the factor 1/c for δ = m ≤ c, the loss (δ/log(1/\|E\|))^{2(1−c)} for the area in the examples, g_Ω ≤ dist. The two expectations are marked as not carried out |

## 4. The points that needed most care

**Proposition 3.3.** With T' = T + log(7/2) the set S lies in |z| < 3/2, because p < log 2 ≤ T for |z| ≥ 3/2. A point z ∈ S ∖ 𝔻 is not in K, so p(z) ≥ T' and p ≥ T on C_z. Hence ν'(B) = 1. The inequality p_{ν'} ≤ log 5 + p_ν holds at every point of ℂ, for the points of S ∩ 𝔻 trivially. So
I(ν') = ∫p_{ν'}dν' ≤ log 5 + ∫p_ν dν' = log 5 + ∫p_{ν'}dν ≤ 2 log 5 + I(ν).
The kernel is bounded from below on bounded sets, so the exchange is allowed, also if a term were infinite. The constant is (1/25)(2/7) = 2/175.

**Theorem 1.4(b).** Since ε = N e^{−δ/m}, we have log(1 + δ/ε) ≤ δ/m + δ/N and N/ρ ≤ N/m + 1. For δ ≥ m, N ≤ (5/4)·4m, so N ≤ 6ρ. For δ < m, N < eε ≤ eρ. In Step 2, r^{2c}a² ≤ (r²a²)^c because a^{2c} ≥ a². In Step 3, m ≤ 1 − a² ≤ N ≤ 6ρ ≤ 6cδ gives r^{2c} ≤ e^{−1/3} < 3/4. The number a does not depend on c, so one triple serves all c.

**The function ρ in place of R_*.** The checked version of Theorem 1.4 has R_*, the solution of R_*(Λ − log(1/R_*)) = δ. With x = δ/R_* one has δ/ε = xe^x and x ≤ log(1 + xe^x) ≤ 2x, so R_*/2 ≤ ρ ≤ R_*. The two theorems are equivalent, and the paper proves the new form directly.

**Proposition 1.6 (one reader before).** By Lemma 2.2 with t = δ, u ≤ −cδ wherever p ≥ L − (1−c)δ. Proposition 3.3 with T = max{log 2, L − (1−c)δ} gives the bound with k₀/2. The example log|z| − (δ − Λ) is admissible because δ ≥ Λ; A_{cδ} is the part of 𝔻 in |z| ≤ e^{(1−c)δ}ε. Complete and correct.

**Proposition 1.7 (one reader before).** (i) E ⊂ D(z₀, r) gives ε ≤ r ≤ k₁, so Λ > 0. (ii) For δ > Λ the scaling changes neither the bound for r nor the claim. (iii) For δ ≤ Λ, δ/Λ ≤ 2ρ gives r ≤ 2k₁ε^cρ^{1−c}. (iv) If log(1 + δ/ε) ≤ 1, then r ≤ 2ek₁ε < ε ≤ r, impossible. (v) Otherwise (3.6) gives c'Λ + (1−c')ℓ ≤ log(2k₁/r) + 3/2 < log(1/(2r)), because 4k₁e^{3/2} < 0.45. (vi) For compact K ⊂ E with cap K near ε the number T is still below log(1/(2r)), while L ≥ log(1/r) because K lies in a disc of radius r. So L > T; since L − T = (1−c')(L − ℓ), also ℓ < L, and Lemma 3.4 applies. (vii) For z ∈ 𝔻 ∩ D(z₀, r), p(z) > log(1/(2r)) > T. Complete and correct. The remark on the order of r is also right: 𝔻 ∩ D(z₀, r) contains a disc of radius r/2 if z₀ ∈ 𝔻 and r ≤ 1.

**Section 6.3 (new proof).** v = U_{μ−mδ_a} − M is subharmonic. On |z − a| = m one has |z| < 1 + m, so u ≤ log(1+m) ≤ m and v ≤ m + m log(1/m). The mean over the circle is at least v(a). Complete and correct. The numbers in the heuristic paragraph are right, and the paragraph is marked as heuristic.

## 5. Citations

Opened: BNS, CDL, Lub, Ze, GZ, BGZ, Ma, Iv. Through secondary texts: ELS, An1, An2 (abstracts and the survey of Andrievskii, arXiv:math/0601680), Ko (through BGZ), and the books GM, Ra, ST (tables of contents and papers that quote the theorems).

| Reference | Used for | Result |
|---|---|---|
| BNS | question, comparison lemma (§3) | journal version, pp. 57–58; correct. The threshold in §3 depends on δ₀ |
| CDL, Theorem 1.1 | (1.4) for polynomials | correct |
| Lub, Theorem 1.1 | (1.4) for potentials | correct (case of the sup norm) |
| Ze, GZ | several variables | correct: the capacity of a Lelong class in Ze, Section 6; the Alexander capacity in GZ, T_ω(φ < −t) ≤ C e^{−t} |
| ELS | length and area | correct: length on an interval; area for domains with smooth boundary |
| An1, An2 | capacity; area in the disc | correct (Theorems 3.1 and 3.6 of the survey) |
| Ko; BGZ, Corollary 2.5 | capacities of two sublevel sets relative to a domain | correct; BGZ credit Kołodziej for test functions. The comparison of the factors (1−c)/c and 1/c is right |
| GM, Section III.9; Ma | two constants in terms of capacity | correct |
| Ra, Theorem 2.3.1, Sections 3.1, 3.3, 3.7 | (F1)–(F3) | correct: maximum principle; potentials; equilibrium measures with Frostman's theorem; generalized Laplacian |
| ST, Chapter II, §5 | (G1) | correct for the edition of 1997 that is cited ("Green Potentials", pp. 123–137); in the second edition (2024) this is Section X.1 |
| Iv, Theorem 1.1, Section 3 | the interval | correct, except for the sentence in fix 1 |

The bibliographic data agree with the publishers' records.

## 6. Novelty

New searches on 22 December 2026: arXiv (sublevel sets and capacity; logarithmic potential and lemniscates or level sets; Remez and capacity or potentials; two-constants theorem; spreading lemma) and three web searches for comparisons of two sublevel sets. Nearest hits: Andrievskii (one sublevel set), Zeriahi and Guedj–Zeriahi (one sublevel set, several variables), Benelkourchi–Guedj–Zeriahi (two sublevel sets, relative capacity), Krishnapur–Lundberg–Ramachandran, arXiv:2503.18270 (area of lemniscates), Kalaj, arXiv:2407.19539 (area of one sublevel set of a Blaschke product). None compares the logarithmic capacities of two sublevel sets. The sentence "As far as we know, the results … are new" is justified. The description of the first version of the paper in Section 1.6 is accurate (its Problems 1 and 2 are Corollary 1.3 and Theorem 1.2). No search showed a text that comes from this repository.

## 7. House style

- Author line and `pdfauthor`: exactly "Curated by Paata Ivanisvili".
- The Acknowledgments sentence is there exactly once, as prescribed.
- No other names of products, companies, models or assistants; no e-mail addresses.
- The title and the abstract claim nothing beyond the theorems. "Up to a factor that depends only on c" is accurate.
- Three runs of pdfLaTeX: no warnings, no overfull or underfull boxes, 12 pages. No undefined references.

## 8. Issues

**MINOR 1. Section 1.5, comparison with the interval.** In the companion paper the two-constants estimate is made in discs of radius R about the points of a short interval that contains K, and with another measure on K; it is not made in a neighbourhood of the whole set. So the first part of the proof is not "the same".
- Old: `The first part of the proof is the same there. The power`
- New: `The first part of the proof is similar there. The power`

**MINOR 2. Section 5 and Remark 5.2.** V_𝔻 is defined for compact sets only, but the remark uses V_𝔻(A_t).
- Old: `let $\capD F=\sup\{\capD K:K\subset F\text{ compact}\}$. The number`
- New: `let $\capD F=\sup\{\capD K:K\subset F\text{ compact}\}$ and $\VD(F)=\log(1/\capD F)\in[0,\infty]$; for compact sets this agrees with the first definition. The number`
- Old: `says that $t\mapsto t/\VD(A_t)$ is a nonincreasing function on $(0,\infty)$. Inequalities`
- New: `says that $t\mapsto t/\VD(A_t)$ is a nonincreasing function on $(0,\infty)$, where $t/0=\infty$ and $t/\infty=0$. Inequalities`

**MINOR 3. Polynomials, Section 1.4 and proof of Corollary 1.8.** The zero polynomial has to be excluded in the sentence before the corollary, and the zeros have to be counted with multiplicity.
- Old: `If $P$ is a polynomial of degree at most $n$ with $|P|\le1$ on $\D$, then $u=\frac1n\log|P|$ has`
- New: `If $P\not\equiv0$ is a polynomial of degree at most $n$ with $|P|\le1$ on $\D$, then $u=\frac1n\log|P|$ has`
- Old: `$j\le n$, be the zeros of $P$ and $b\ne0$`
- New: `$j\le n$, be the zeros of $P$, counted with multiplicity, and $b\ne0$`

Each old text occurs exactly once. `fixes.diff` contains all of them; it was applied with `patch -p1` to a copy, and the result compiles without warnings (12 pages).

## 9. Optional additions (each needs a second reader)

Both files are made for the text after `fixes.diff`. With both of them the paper compiles without warnings and still has 12 pages. No number of an existing statement changes.

1. **`code_audit3/optional_1_closed_disc.diff`** (md5 `3479eb68fba85f8c3bf168ed3c2293c7`): Remark 3.7. Theorem 1.2, Theorem 1.4(a), Proposition 1.6 and Proposition 1.7 hold with the closed disc in place of the open one, also for sets E on the circle. Reason: for |z| > 1 the circle C_z of Lemma 3.2 lies in 𝔻 even with d = 0, and points of the circle need not be moved. I recommend this addition, because it covers the other reading of "unit disk".
2. **`code_audit3/optional_2_polynomials.diff`** (md5 `834a1e2ef2aa9ff7f69663e255d776e3`): Proposition 4.2. The upper bound of Theorem 1.4(b) holds, with 2C in place of C, also in the class of the functions (1/n) log|P| with polynomials P. So the last factor in Corollary 1.8 is necessary if the degree is not restricted, and the ideal bound is false for polynomials too. This is of interest because the comparison lemma of the source is a statement on polynomials. The proof puts the swept part of μ_a on the circle |ξ| = 1 + τ and replaces it by point masses.

## 10. Numerical tests (evidence only)

`../code/check_numbers.py` was run again; the output agrees with the stored one. My own script `code_audit3/check_audit3.py` (output in `check_audit3_output.txt`) uses potentials with up to 12 atoms near the circle.

| Test | Result |
|---|---|
| Theorem 1.4(a), 20,000 configurations with small sublevel sets | cap A_{cδ} ≥ 1.01·ε^cρ^{1−c} in all cases |
| Theorems 1.2, 1.4(a), Proposition 1.6, 147 configurations with sublevel sets of the size of the distance to the circle (level curves on a grid, capacity by collocation) | smallest quotients 1.07, 1.04, 1.03 |
| Proposition 3.3, random unions of discs K near the circle | smallest value of e^T·cap B: 0.22 (proved: 0.011) |
| Proposition 1.7, 7,519 clusters of atoms with E ⊂ D(z₀, r), r = B/40 | no violation; in every case the claim held for all r up to at least 0.96·B, where B = (cap E)^c min{1, δ/log(1/cap E)}^{1−c} |
| Section 6.3 | no violation |
| the approximation in optional addition 2, four sets of parameters (`polynomial_approximation.py`) | the inequality u − θ ≤ v ≤ u is reached with n ≤ 2000 |

FINAL VERSION, 22 December 2026, 03:54 PT. The md5 of `main.tex` is unchanged.
