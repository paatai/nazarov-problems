Curated by Paata Ivanisvili

# Second paper audit of `paper/lattice-lebesgue`, version 4

FINAL, 22 December 2026, 05:09 PT (first version 05:06 PT). Audited: `main.tex`, md5 5a6855e9db6bddc210e50eb44a061dbd (633 lines, 14 pages), unchanged during the audit. The files of audit 1 of version 4 were not opened.

## Verdict: ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 10 MINOR.

Every line of every proof was read and every estimate was recomputed. All statements are correct as printed, and the proofs are complete. The abstract and the introduction claim what is proved and no more, with the small exceptions F1–F3. The fixes change no theorem and no constant.
`code_audit2_v4/fixes.diff` contains all fixes (`patch -p1` in the folder of the paper; tested: 14 pages, no warnings, no overfull or underfull boxes). `code_audit2_v4/optional_plane.diff` is applied after it; it is optional and needs a second reader (Section 4).

## 1. Statements and proofs

| Statement | Proof | Remarks |
|---|---|---|
| Lemma 2.2 (tree sums) | complete, correct | (2): the places of the points with m₁ < t are the same in both trees, on every level |
| Lemma 2.3 (cosets) | complete, correct | characters of ℤⁿ/Γ; x ↦ Aᵀx preserves the Haar measure |
| Lemma 2.4 (window) | complete, correct | ψ = (Fourier transform of the ball)²/volume ≥ 0 is integrable; (2) by Fejér kernels |
| Theorem 3.1 (criterion) | complete, correct | recomputed: Σσ_j ≤ γσ_{i+1}/7; weight of the poor nodes ≤ Cnλ^{−γσ_{i+1}(1/2−1/7)}; (3.1); λ₀ depends on n, γ, C, r only |
| Remark 3.2 (cusp) | correct | both sums recomputed; (1,1/e) is an exposed point, since e^{−1/x} is concave near x = 1 |
| Lemma 4.1 (porous sets) | complete, correct | the half-open cube of diameter ≤ cℓ/8 lies in the open ball; m^{g−1} ≤ r/s_*; η depends on d, c only |
| Lemma 4.2 (thin in directions) | complete, correct | the bound on a line does not depend on \|a_l\|: (1/(h\|a_l\|)+1)·s₁\|a_l\| ≤ Cs₁ |
| Lemma 4.3, Theorem 1.2, Remark 4.4 | complete, correct | C does not depend on the directions ν_l; this is needed in Section 5. Remark 4.4: F4 |
| Corollary 1.3 (1)–(4) | complete, correct | (2): M c₀^α = 1/2; (3): \|w′/ϑ\| < t uses ϱ ≤ D |
| Theorem 1.4 (one exposed point) | complete, correct | Section 2 below |
| Theorem 1.5, Corollary 1.6 | complete, correct | Qⁿ > N^{n−ε}; N/Q ≥ N^{ε/2n} for N ≥ 4^{n/ε} |
| Theorem 1.7 (1), (2), Lemmas 6.1, 6.2 | complete, correct | polynomial boundedness is used once, for 1/m(1/u) |
| Theorem 1.8 (domains) | complete, correct | lower semicontinuity of ρ, compactness of K_δ, place of the j-th good node ≤ j+2ηN |
| Theorem 1.9 (superlevel sets) | complete, correct | order of the limits in the Vitali argument is right: first K → ∞ for fixed t₀ |
| Theorem 1.10 (quasi-periodic sets) | complete, correct | the vectors w_i are chosen before a, so g and μ_i do not depend on a; 2β = 1/(2(s+1)) is the exponent of the discrepancy; αβ/2 < 2β |
| Theorem 1.11 (lattice form) | complete, correct | p_j divides p_i k′ only if p_j divides k′; at most (4C+1)ⁿ exceptional points |
| **Proposition 9.1** (checked once before) | complete, correct | the children of a node of the orthant tree are consecutive integers, because the smallest possible coordinates minimize \|m−b\|; m_i−b_i < place ≤ J |

*Uniformity.* In every theorem N₀ depends on the set and not on b. The dilation N is real everywhere except in Theorem 1.11(3) and Proposition 9.1, where N is an integer, as stated.
*No Whitney decomposition* is used; the covering argument is the one of Lemma 4.1.

## 2. The reduction to one exposed point (Theorem 1.4)

Checked in detail, because everything outside of B(q,r₁) is arbitrary.
- V∩B(0,r₁) is cut off by φ_{r₁}. For V = ℝⁿ∖W one needs the sum over *all* lattice points in the window; its norm is ≤ 1 by Lemma 2.4(2). So ‖P‖ ≤ 1+‖R‖ in both cases.
- λ = N^{1/2}, A = λ(O+E), ‖E‖ ≤ n/λ, (Am−b)/N = T^{−1}p_m. Correct since λ² = N.
- The cap: ξ·x < h/2+4n/λ < h, so |x| < r₁/4, where the window is ≥ (3/4)ⁿ. The points of the cap come first in the first coordinate, so Lemma 2.2(2) applies. No property of the rest of V_* is used.
- (T1) is needed for U only; the sections of U over y with y₁ < τ+h/2 are the full sections of V_*. The corkscrew and horn conditions hold for V_* on U with constants c/4, min(1,2r₀), or c₀′, h₀/2, that do not depend on N and b; the balls and horns stay in B(0,r₁), since r₀ ≤ r₁/2, h₀ ≤ r₁/4.
- (T2): a ball of radius independent of N and b. Correct.

## 3. Findings (all MINOR; old and new text in `fixes.diff`)

- **F1** (Section 1.1). L_N([0,1)ⁿ) ≤ (1+ln N)ⁿ is false for real N slightly above 1 (N = 1.01: the norm of {0,1} is 4/π = 1.273…). Add "for all integers N ≥ 1".
- **F2** (Section 1.4, curved boundaries). Hölder's inequality alone does not give a power of R. One also needs that the integral of the square of the Fourier transform over |x| > R is O(1/R). With this, every exponent below (p₀−1)/(2−p₀), p₀ = 1+(n−1)α/(n+α), is possible. Text added.
- **F3** (Section 1.5, item 3). "n ≥ 3" says silently that the case n = 2 is settled. The paper neither proves this nor gives a reference. New text: what version 3, Corollary 7.8, contains. A complete answer for n = 2 is in the optional patch.
- **F4** (Remark 4.4). W may depend on N if also c, or α, is fixed.
- **F5** (proof of Lemma 6.2). The definition of m(s) ("the minimum of g on K_s, or 1 if this is smaller") can be misread. New: m(s) = min(1, min g).
- **F6** (proof of Theorem 1.8). "A node of level 1 is an integer κ with t ∈ π(W)": only one direction is true, and only this one is used. Reworded.
- **F7** (after Proposition 9.1). "If the sets R violate (3)" has no exact meaning. New: for sequences N_j → ∞ with ‖R_j‖/lnⁿN_j → 0.
- **F8** (proof of Theorem 1.11). Name Bertrand's postulate for the prime with N/2 < p ≤ N.
- **F9** (proof of Corollary 1.3(1)). No reference is given for the statement that the snowflake domain is a John domain. New reference: Buckley and Koskela, Math. Res. Lett. 2 (1995), 577–593, Section 1, with the same definition of John domains.
- **F10** (Section 1.3). Language: "the danger are fibres" → "the danger lies in fibres".

## 4. Optional

- `optional_plane.diff`: new Remark 6.3. *For n = 2, Theorem 1.7(2) holds for every o-minimal expansion of the real field.* Complete proof there: up to a set without interior points (Lemma 6.1, Theorem 1.5) W is a regular open set whose boundary consists of finitely many points and open C² arcs, with W on exactly one side of each arc. At a point of nonzero curvature the locally convex side is exposed, and Theorem 1.4 applies; without such points W is a polygon up to finitely many lines, and Theorem 1.7(1) applies. This is my proof; it needs a second check before it is used.
- After Theorem 1.11 one could say that Proposition 9.1 describes the sets R in (3) near the vertices of Q_N.
- A recent preprint on finite sets A ⊂ ℤ^d with small norm (Burgin and Mao, arXiv:2609.26619) could be cited next to [Pe], [Ha]. It contains no lower bound for dilates of general sets.

## 5. Literature

Opened and compared: Liflyand's survey (the quotation in Section 1.1 is exact, p. 38; Theorem 1.3; (6.1) with the reference to Belinsky); Dencker–Erb–Kolomoitsev–Lomako, (1.10); Hanson, Theorems 1.1–1.3; Lebedev, Corollaries 1 and 4; the statement of Ash and De Carli in their Section 1.3; Alsalem, Theorem 3.15. The conclusion L_N(W)/ln N → ∞ from the last theorem is right (progressions in {k₁+Mk₂+…} with M large correspond to points on lines). The number of the inequality of Erdős and Turán in Kuipers–Niederreiter (Chapter 2, Theorem 2.5) is right. Bibliographic data of 10 entries compared with Crossref: correct.
Not opened: Travaglini, Baiborodov, Belinsky, Podkorytov, Yudin; the sentences agree with the sheet N223.
A search for later work on lower bounds for Lebesgue constants of sets that are not convex found nothing. The novelty claims are stated with "as far as we know" and are fair.

## 6. Comparison with the sheet N223, style

- The theorems agree with items (i)–(viii) of the sheet. Not on the sheet: Proposition 9.1, Remark 3.2; both are proved in the paper (Section 1 above).
- Section 1.6 describes the results of version 3 that are not repeated correctly.
- First line, author line, pdfauthor: "Curated by Paata Ivanisvili". The acknowledgment sentence stands exactly once. No other names of products or companies, no e-mail addresses. Title, abstract and keywords are accurate; the text is short and readable. No undefined symbols.

## 7. Numerical checks (evidence only)

`code_audit2_v4/check_tools.py`, output `check_tools.txt`: Lemma 2.3 for random sets and matrices; Lemma 2.4 and the inequality for the complement in Section 5, Step 2; S_a = ℤ²∩λU_a in Theorem 1.10, Step 3, for 20 cases (no difference); the identity for ℤ²∩p_iW in Theorem 1.11 (exact); F1.
