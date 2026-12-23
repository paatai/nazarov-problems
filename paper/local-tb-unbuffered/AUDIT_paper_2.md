Curated by Paata Ivanisvili

# Paper audit 2: "The local Tb theorem without buffer: the sharp range of exponents" (draft 1)

22 December 2026, 03:32–03:53 PT. Audited file: `main.tex`, md5 a12033bbc04bead1b050fea041228a8f (1292 lines, 26 pages); unchanged at the end. Files opened: `main.tex`, `STATUS.md`, the rules, the sources named below. Not opened before this verdict was saved: `AUDIT_paper_1.md`, `blind_reconstruction_C.md`, and all other reports of the target.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 5.** All fixes are in `code_audit2/fixes.diff` (5 replacements and one new reference; applies with `patch -p1`, compiles in three runs without warnings and without bad boxes; 27 pages instead of 26, because three references move to a new page).

I read every proof line by line and derived every step again. **All statements are correct as printed, and all proofs are complete**, in particular

| Statement | Proof complete and correct? |
|---|---|
| Theorem 1(a) (Lemma 2.1, Proposition 2.2) | yes |
| Theorem 1(b) (truncations, §2.3) | yes |
| Lemma 3.1, Table 2, Lemma 3.2 (walk) | yes, with C independent of N |
| Lemmas 4.1, 4.2 (coarse operator) | yes |
| Lemmas 5.1–5.4 (finite rank, arcs, exit links, fine operator) | yes |
| Theorem 2, p, q < 2, dyadic cubes (§6) | yes |
| Lemmas 7.1, 7.2, 7.3 and Theorem 2 for all p, q (§7) | yes; fix 1 (one sentence) |
| Theorem 5 (Lemma 8.1) | yes, for every d ≥ 1 and all cubes |
| Lemmas 8.2, 8.3 and Theorem 2 for all cubes, p, q < 2 (§8) | yes; fixes 2 and 3 (wording) |
| Corollary 3 | yes (Theorem 1(a) and Theorem 2; the kernels of Theorem 2 are bounded) |
| Corollary 4 (§9.1), Section 9.2 | yes |

So the negative part has now a second positive line-by-line check. This is a check of the written proof, not an independent reconstruction.

## 2. The points that I checked with special care

**Theorem 1(b).** (1) Lemma 2.1 and Proposition 2.2 use only the size of the kernel, so they apply to K·1_{|x−y|>ε}. (2) In (2.4): for t ≥ 16√d ε the cube R has diam R ∈ (t/8,t/4], so R ⊂ Q (as t < diam Q), 2R ⊂ B(x_0,t) (the distance from x_0 ∈ R to a point of 2R is at most (3/2)diam R ≤ 3t/8), and |x−y| > t/(16√d) ≥ ε for x ∈ R, y ∉ 2R; so T_ε(f1_{(2R)^c}) is not truncated on R. (3) The buffer of the system for (T_ε)* is used exactly once, in the integral over 2R. (4) The exponents fit: M_p f ∈ L^{p,∞}, M_{q′}(1_QT_εf) ∈ L^{q′,∞}, u < min{p,q′} for the first and u < min{q,p′} for the second system; p_0 = min{p,q}. (5) T^ε is a bounded standard kernel with a constant independent of ε, and Theorem B is quoted correctly (Hytönen–Nazarov, version 2, Theorem 2.13, even with u ∈ [0,∞)). (6) The remark on the qualitative L² bound is correct: every truncation of T^{(n)} is an average of differences of truncations of T.

**Lemma 3.1.** Step 3 (start inside a visit with j ≥ 1): Δ_{i+1} = (δ_i/δ_{i+1})Δ_i/μ = (2/(rμ))Δ_i = ½Δ_i because r = 4/μ; |q_0| ≤ 2r; so all data at the next entrance are bounded by C(s). Step 2 covers j = 0 also when W lies between δ(1,n−1) and δ(0,n). Independence of N: only (3.7) and a geometric series are used.

**Lemmas 4.1(b),(c), 4.2.** The start values A_0(P) = (S_k1_Q)(x_P) are different for the cubes P ⊂ Q, but they lie in [−1,1], which is all that Lemma 3.1 needs. The dead cubes are controlled by η ≤ c_d/(k_*G^s), and G is fixed before η. The errors G2^{m_l−n_l} are summable by (4.5).

**Compatibility conditions.** Lemma 5.3: (1,3): 0 = −A|I|+A|I|; (2,3): −g|I| on both sides; (3,1): 0; (3,2): −g|I|; (3,3): −Ag|I|. Lemma 7.3: (2,3): −h|I|, (3,2): −g|I|, (3,3): −Ah|I|−F_{l−1}+F_l = −gB|I|. The three kinds of terms in §8.3: x_2x′_1−x_1x′_2 is invariant under simultaneous rotations, so kinds (1), (2) and kind (3) have opposite signs. The exchange terms on Π_Q cancel, and they occur only in Zf¹_Q.

**Order of the choices (Table 3).** ν, κ, κ′, c_0; N; G; (M_0;) η; the scales; m_*; the arcs; J. Every o(1) is a limit J → ∞ with everything else fixed; G² ≤ c a_Ja′_Jρ_J^d (needed for (7.12)) uses κ+κ′ > d with strict inequality. No constant C depends on a later choice.

**Lemma 7.1.** Powers of μ in one period: −p/2+2k_2(1−p/2)+k_1(1−p) = k_1(1−p)+k_2(2−p)−p/2 and −q/2+2k_2(1−q/2)+k_1 = k_1+k_2(2−q)−q/2; both are positive by (7.1), which can be satisfied because (p−1)(q−1) < 1. The estimate E|V′_1|_q^q ≤ Cμ|V′|_q^q after a reset is correct because the second component of V′_* is zero.

**Section 8.** The arcs (8.4) are disjoint: |π(x_I−x_{I′})|² ∈ ℓ²·(1/d)ℤ. (8.5) holds because every coordinate of the centres grows by at least 3ρ_J per ball. (8.7) needs only Δ_Q(x_I) ≤ √d ℓ(Q) < ½τ_k. In Lemma 8.3 the irregular set is contained in O(1) layers of width C2^{−n_k} at the upper faces, a layer of width τ_{k+2}, and sets of measure O(k_*2^{n_*}ℓ|Q|). The case k = 1, c(I,Q) = M_I (cube not left) is covered: then ξ = 0.

**Consistency of the two parts.** With 1/p+1/q ≤ d/(d−1) no κ, κ′ as in (5.1) exist; for d = 2 a curve has codimension one and κ+κ′ < 1/p+1/q < 2 = d. So the counterexample and Theorem 1 do not contradict each other at any exponent.

## 3. Numerical tests (evidence only; scripts outside the repository)

1. Lemma 3.1, exact expectation over all paths, maximum over all reachable states and A_0 ∈ {−1,0,1}: for s = 1.2, ν = 5; s = 1.5, ν = 9; s = 1.7, ν = 16 (condition (3.7) holds) the maximum is constant in N from N = 12, 16 and 24 on (tested up to N = 32). If (3.7) fails (s = 1.5, ν = 3) it grows slowly; for s = 2 it grows without bound, as it must.
2. Lemma 7.1: factor of E|V|_p^p and E|V′|_q^q over one full period for (p,q) = (1.3,2.6), (1.5,2.4): both tend to zero as μ → 0 (10^{−2}…10^{−8} at ν = 16…24).
3. Finite model of the kernels of §§5.5, 7.3, 8.3 (4 zones of 20 balls, random directions): defect of all compatibility conditions ≤ 10^{−16}; for a test function that is cut after the ball B_c the output of zone and connecting kernels vanishes outside B_{c+2}, for T and T*.

## 4. Definitions and quotations, compared with the sources

- *Hytönen–Nazarov* (arXiv:1206.0907, versions 1 and 2 opened): Definition 2.3 ((p,u)-accretive system; buffered: average over 2Q), Theorem 2.10, Remark 2.11 (p. 4), Proposition 2.12, Theorem 2.13, Lemma 3.2, Remark 3.3; version 1: Remark 2.10 on p. 3 with the sentence quoted. The definitions in the paper are the same: dyadic cubes, kernel qualitatively bounded, T_εf(x) = ∫_{|x−y|>ε}, T_# = sup_ε|T_ε|. All numbers and quotations are right.
- *Martikainen–Mourgoglou–Tolsa* (arXiv:1512.02950): Theorem 3.1 has the condition 1/p+1/q < 1+1/(np) for the Cotlar inequality for T; both operators together give max{p,q} (fix 5). Theorem 4.6: antisymmetric kernels, one exponent, sup over all truncations δ > 0. "Buffer" = 2Q, as here.
- *Merlo–Mourgoglou–Puliatti* (arXiv:2610.40135v2): Corollary 1.5 and the remark on p. 10 are quoted correctly.
- *Auscher–Routin* (arXiv:1011.1747v2): the quotation on p. 2 is exact; Theorem 3.1 assumes (3.3) on the union of Q and its neighbours (buffered) and the two conditions (3.4), (3.5), the second one of weak boundedness type. The paper does not use or define weak boundedness; its description of [AR] is accurate. (There is an erratum, J. Geom. Anal. 23 (2013), 375–376; I could not open it.)
- *Auscher–Hofmann–Muscalu–Tao–Thiele*: Theorem 6.8 is stated for L²; the general exponents p, q and the sentence on dual exponents are in the remarks after its proof, as the paper says.
- *Lacey–Vähäkangas*, arXiv:1206.2861: withdrawn (17 June 2012, "The argument fails, due to a casual use of the classical Cotlar inequality"). Their paper on the case 1/p+1/q ≤ 1 is missing (fix 4).
- All other bibliographic data agree with Crossref.

## 5. Novelty

I found no earlier or simultaneous answer to the question of Hytönen and Nazarov and no counterexample. Searched: arXiv interface (five queries; titles and abstracts of 11 722 entries of December 2026), Crossref, zbMATH Open (all 25 titles with "local Tb"), HAL, DataCite with Zenodo, World Research State (index of 12 195 texts), Hexagon, two web searches. The most recent text on the subject, arXiv:2610.40135v2 (November 2026), says that the full range without buffer is not known. The sentence "As far as we know, Theorems 1, 2 and 5 are new" is justified.

## 6. Style

Author line and pdfauthor are exactly "Curated by Paata Ivanisvili"; the disclosure sentence occurs exactly once, in the unnumbered Acknowledgments; no other product or company names, no e-mail addresses. No claim goes beyond the theorems; the limits (all truncations at once, antisymmetric kernels, all cubes for max{p,q} ≥ 2) are stated in §1.5. The text is clear and self-contained; figures and tables are correct (Tables 1–3 were compared with the proofs).

## 7. Issues (all MINOR; exact replacements in `code_audit2/fixes.diff`)

1. **Proof of Lemma 7.2, part (b).** For l > L the reset operators also contribute to S1_{P_*}. The argument is correct, because on the event of Lemma 3.2 the walk stops in the first visit, which is plain. This should be said (one sentence).
2. **§8.4, irregular cells.** "The other kernels of Z_I live on 2I × 2I" is not true for the connecting kernels between two zones. They give zero for the same reason as the zone kernels (f = 0 on the balls with i > J). Reworded.
3. **§8.2.** "By (8.1) the chains are contained in 2Q_0": this uses also (4.5), M_02^{−n_1} ≤ 2^{−m_1} ≤ η/4, and that c_d is small. Added.
4. **§1.3, credit.** A second direct proof for 1/p+1/q ≤ 1 is due to Lacey and Vähäkangas, Proc. Edinb. Math. Soc. (2) 59 (2016), 193–222 (arXiv:1209.4161). Citation added.
5. **§1.3.** The range (1.7) is the one for the Cotlar inequalities for T and T* together; for T alone Martikainen, Mourgoglou and Tolsa need only 1/p+1/q < 1+1/(dp). Reworded.

I have no optional stronger statement to propose.

## 8. Comparison with the problem sheet

Opened after the verdict was saved. The sheet N049 contains Theorem 1 (a) and (b) with the same hypotheses. Theorems 2 and 5 and Corollaries 3 and 4 are not on the sheet; `STATUS.md` gives the reason (the negative part had one positive check only). With this audit it has two. The sheet should be extended only when the independent reconstruction is finished, as `STATUS.md` says. The sheet states the result of Martikainen, Mourgoglou and Tolsa separately for T and T*; fix 5 makes the paper agree with it.
