Curated by Paata Ivanisvili

# N062, deep reading B: angular mass of Bergman functions without univalence

22 December 2026; first version 16:51 PT, final version 16:53 PT. Reader B; I had no part in the project's own proof, and I opened no file in `targets/` or `paper/` on N062 and no report of the other reader before this verdict. Of the project I used only the sheet.

## 1. Verdict

- **Text 1** (`ortel-smith-bergman-angular-mass.md`): **VALID.** Complete proof, no repair needed. For every ε > 0 there is c_ε > 0 with ∫_{f^{-1}(Σ_ε)} |f| dA ≥ c_ε ∫_D |f| dA for all f in A^1 with f(0) = 0.
- **Text 2** (`ortel-smith-bergman-sharp-weighted-angle.md`): **VALID.** With |f|^p (1−|z|²)^α, p > 0, α > −1, 0 < ε < π, the inequality holds if and only if 2p(1−ε/π) < 2+α; at and beyond equality it fails even for bounded univalent functions.
- Text 1 answers the Question of the sheet completely. It was pushed to the public collection on 18 December 2026, 05:47 PT, before the project's proof of 21/22 December (Section 6). **N062 has to be recorded as solved in the literature before us.** Text 2 contains the whole Theorem 2 of the sheet.

I read both texts completely, line by line, and derived every step myself.

## 2. Text 1, step by step

Notation: ζ = x+iy; Q_K = (1/(2K),4)×(−5/2,5/2), B_K = [1/K,2/K]×[−½,½], P = [1,2]×[−½,½], K ≥ 4. It is enough to treat ε < π/2, because Σ_ε grows with ε.

| Step | Verdict | What I checked |
|---|---|---|
| Choice of p, q | correct | π/(2(π−ε)) lies in (½,1) for 0 < ε < π/2, so p exists, q = 1/p ∈ (1,2), p(π−ε) < π/2 |
| F omits Σ_ε on Q_K | correct | A zero of a non-constant F would give a neighbourhood of 0 in the range. So F ≡ 0 or F has no zero, and arg(−F) ∈ [−(π−ε), π−ε]. The principal branch (−F)^p is holomorphic, u = Re(−F)^p is harmonic, κ\|F\|^p ≤ u ≤ \|F\|^p with κ = cos(p(π−ε)) > 0 |
| Harnack discs | correct | Centre x_0+iy_i, x_0 = 3/(2K), radius 9/(10K): 0.6/K ≤ x ≤ 2.4/K ≤ 0.6, \|y\| < 1, so the closed disc lies in Q_K. The cell has points up to √2/(2K); the ratio is 0.786 and the Harnack constant H ≤ 8.34 |
| (3) | correct | ∫_{B_K}\|F\| ≤ κ^{−q} Σ_i K^{−2}(H u_i)^q |
| Harmonic measure | correct | In (x_0,3)×(−2,2), x_0 ≤ 3/8. The tube event keeps the first coordinate in [3/4,9/4] up to time 1, below 9/4 up to time 2, and at time 2 at most −3/4 < x_0; so x_0 is hit before 3 at a time in [1,2]. The killed kernel of the second coordinate is at least the Gaussian density times P(sup\|bridge\| < 1) = 0.73, because ½+√2 < 2. The coordinates are independent. The bound c_0 depends neither on K nor on w ∈ P |
| (2) | correct | u(w) ≥ c_0 (HK)^{−1} Σu_i on P, \|F\| ≥ u^q, (Σu_i)^q ≥ Σu_i^q as q ≥ 1. Together ∫_P\|F\| ≥ b K^{2−q} ∫_{B_K}\|F\| with b = (c_0κ/H²)^q, independent of K and F |
| (4), compactness | correct | K and L are fixed first, η comes last. If it fails, there are F_j with mass 1 on B_K, at most L on Q_K, sector mass → 0 and ∫_P\|F_j\| < ½bK^{2−q}. The mean value inequality gives local bounds from the mass on Q_K; B_K and P are compact in Q_K, so their masses converge (convergence of the mass on Q_K is not needed). If F(z_0) ∈ Σ_ε for the limit F, a closed disc is mapped by all F_j, j large, into Σ_ε with \|F_j\| ≥ c > 0: contradiction. So F omits Σ_ε, has mass 1 on B_K, and (2) gives ∫_P\|F\| ≥ bK^{2−q}, but the limit is at most half of this |
| (5) | correct | If one hypothesis of (4) fails, its term alone bounds M_B; otherwise (4). All masses are finite, and the common factor h_n² cancels |
| Coordinates | correct | z = e^{−ζ}, dA = e^{−2x}dx dy; g(ζ) = f(e^{−ζ}) is holomorphic for x > 0 and 2πi-periodic; the condition g(ζ) ∈ Σ_ε is the condition on f(z) |
| Boxes | correct | h_n = 2π2^{−n}, 2^n intervals. Top boxes [h_n,2h_n]×I tile 0 < x < 2a, bottom boxes tile 0 < x < 2a/K, enlarged boxes lie in 0 < x < 4a ≤ 1; their width 5h_n is smaller than 2π, so the seam is harmless |
| Overlap | correct | An open interval of length 5h_n contains at most 5 centres; x/4 < h_n < 2Kx admits at most ⌈log_2(8K)⌉ levels. The stated D_K = 6(2+⌈log_2(8K)⌉) is larger |
| Factor e² | correct | dx dy = e^{2x}dA ≤ e²dA for x ≤ 4a ≤ 1; on the bottom strip dA ≤ dx dy |
| (6) | correct | The strip mass is at most (e²D_K/L + 2e²b^{−1}K^{−(2−q)})‖f‖_1 + e²D_Kη^{−1}·(sector mass). First K (possible since 2−q > 0 and b does not depend on K), then L, then η. (6) holds for every f ∈ A^1, without f(0) = 0 |
| Last step | correct | If it fails: ‖f_j‖_1 = 1, f_j(0) → 0, sector mass → 0. A limit f omits Σ_ε and has f(0) = 0, so f ≡ 0 by the open mapping theorem, and the mass on \|z\| ≤ e^{−2a/K} tends to 0. By (6) its lower limit is at least ½. Contradiction. This gives also ‖f‖_1 ≤ C(\|f(0)\| + sector mass) |
| Range | correct | every ε > 0 and every f ∈ A^1 with f(0) = 0 |

## 3. Text 2, step by step

| Step | Verdict | What I checked |
|---|---|---|
| Choice of q | correct | max{1, 2p(1−ε/π)} < q < 2+α is possible exactly under (2) (α > −1). With t = p/q: t(π−ε) < π/2. No bound on t is needed |
| Amplification | correct | With the weight x^α the bottom mass is ≤ CK^{−2−α}Σu_i^q and the top mass ≥ cK^{−q}Σu_i^q; the gain K^{2+α−q} tends to ∞ |
| Compactness, p < 1 | correct | \|F\|^p is subharmonic for all p > 0; the weight is bounded above and below on Q_K; normalization by a positive factor |
| Sum | correct | 1−e^{−2x} ≍ x on (0,1]; the masses scale with h_n^{2+α}; K is chosen first, then L |
| Failure, f_r = −z/(1−rz)^s, s = (2+α)/p | correct | Re(zf_r'/f_r) = 1+s Re(rz/(1−rz)) > 1−s/2 > 0, so f_r is starlike. sp = 2+α gives M(f_r) ≥ c log(1/(1−r)). In the box \|y\| < δ, f_r(z) ∈ Σ_ε forces π/2−\|arg(1−rz)\| < δ/s, hence 1−r+x ≤ C_sδ\|y\|, and the sector mass is at most C_δ+C'δ^{1+α}log(1/(1−r)). First r → 1, then δ → 0. Outside of the box \|1−rz\|² ≥ r\|1−z\|² keeps the mass bounded |

## 4. Attempts to refute (numerical, evidence only)

- Harmonic measure: the density on |y'| ≤ ½ is at least 0.076, 0.064, 0.0605, 0.0603 for K = 4, 16, 256, 10^6. It does not degenerate.
- (2): −F = φ^{2−2ε/π}, φ a sum of up to 12 poles on or left of the side of Q_K, ε = 0.2, 0.8, 1.4, K = 4,…,128 (60 samples each): the quotient divided by K^{2−q} stays above 0.17.
- f = −z/(1−rz)^s, 0 ≤ s ≤ 2, r up to 1−10^{−4}: the share of the sector stays above 0.040 (ε = 0.3) and 0.25 (ε = 1).
- Text 2, α = ½, ε = 1: at the critical p the share falls (0.090, 0.040, 0.024, 0.016, 0.0097 for 1−r = 10^{−1},…,10^{−4},10^{−6}); at 0.8 of the critical p it settles near 0.093.

## 5. The weakest points, and why they hold

1. *Constants in (2) independent of K.* The whole proof rests on this. H is scale invariant, κ depends on ε only, and c_0 comes from an event that does not involve K.
2. *Overlap D_K grows with K.* It enters only with L^{−1} and η^{−1}, which are chosen after K; the term with K^{−(2−q)} carries the top boxes, which do not overlap.
3. *Compactness on the non-compact Q_K.* Only the masses on compact parts have to converge; mass that escapes to the boundary of Q_K does no harm.
4. *Mass that escapes to the circle in the last step.* This is excluded by (6), not by compactness.
5. *Zeros of f.* The power is taken only of functions that omit the sector; general f enter only through (4).

## 6. Provenance

- Public collection https://github.com/aadrianvv/kiwi-math-slopdrop of Adrián Vázquez Velasco; automated assistance disclosed by the author; unrefereed. Times from the push log of the code host:

| Text | Commit | Push |
|---|---|---|
| 1 | `28440f42b028534dbdfe44bb82d70b2729019552` | **18 December 2026, 05:47:15 PT** (13:47:15 UTC), a further branch |
| 2 | `c87e2f54e301dad08f990bbba14335750f3fae86` | **18 December 2026, 05:48:09 PT**, a further branch |
| both, on the main branch | `7bafe3a1eaf4ebaf10025683e5c86c12b88ab036` | 22 December 2026, 07:56:15 PT |

- Paths: `research/major-open-problems-2026-12-16/analysis/` (further branch); `results/analysis-probability-and-optimization/s0449-ortel-smith-angular-mass/` (main branch; there text 2 is called `PROOF.md`).
- md5 `b50123aa6823421ea96760431084a5e6` (text 1), `99c933df962dcbeafc0dcbb26996117c` (text 2). Our copies, the first commits and the present versions are identical. No correction, withdrawal or objection found. The collection has a review of its own, which calls itself "not specialist refereeing". The archived release with a DOI (12 December 2026) is older and does not contain the texts, so the commit must be cited.
- *Was the collection public at the hour of the push?* I found no direct record for 05:47 PT, but everything points to yes: an open archived release of 12 December 2026 links to it, and the event feed of the code host, which goes back only to 12:58 PT on 18 December, marks all events as public and shows no change of visibility. (An hourly public archive of such events does not list the push; it does not list this collection in any of 13 hours that I tried, also not in hours with confirmed pushes, so it proves nothing.)

## 7. Match with the sheet

- **Question of the sheet:** "Is it true that for every ε∈(0,π) there is δ(ε)>0 such that ∫_{f^{-1}(Σ_ε)}|f| dA ≥ δ(ε)‖f‖_1 for every f∈L^1_a with f(0)=0?" **Text 1:** "For every ε>0 there is c_ε>0 such that ∫_{f^{-1}(Σ_ε)}|f| dA ≥ c_ε∫_D|f| dA (f∈A^1, f(0)=0)." The same statement, with the same hypotheses and the same order of the quantifiers. (In the papers of 1999 and 2005 the inequality is strict; for f ≠ 0 this is only a smaller constant.) The sectors of any direction in (1.6) of Nazarov and Sodin follow by a rotation of f. Nothing of the Question stays open.
- **Theorem 1 of the sheet** has one more sentence, for f with ∫|f| = ∞. It is not in text 1, but follows at once: apply (1) to f(Rz), whose constant does not depend on R, and let R → 1.
- **Theorem 2 of the sheet:** (a) and (b) are the two directions of text 2, with the same condition, also at equality.
- **Corollary 3 of the sheet:** text 1 gets the conjecture of Ortel and Smith from the equivalence of Marshall and Smith (1999, pp. 95–96). I read the direction that is needed: it is correct if f_n is replaced by f_n − f_n(0), where f_n(0) → 0; the sheet does this. The stronger form of the sheet (the essential range contains the circle) is not in the texts.
- **Method:** different from the proof on the sheet (there subordination and an average over conformal maps; here Harnack's inequality, harmonic measure and dyadic boxes). The common ideas are the power of −F and the compactness argument.
- **Opened:** Marshall–Smith (1999), introduction; Ortel–Smith (1988), p. 499; Oberwolfach Report 36/2005, p. 2084, where W. Smith states exactly this conjecture (missing on the sheet). Not opened: Pérez-González and Ramos Fernández (2009), Ramos Fernández and Pérez-González (2004); the proofs do not use them.

## 8. Proposed text for the sheet

> **Literature status:** SOLVED (yes, for every sector). A. Vázquez Velasco [Va26a], an unrefereed research draft in a public collection, pushed on 18 December 2026, proves: for every ε > 0 there is c_ε > 0 with ∫_{f^{-1}(Σ_ε)}|f| dA ≥ c_ε‖f‖_1 for all f ∈ L^1_a with f(0) = 0. A second draft [Va26b] of the same day contains the statement with weights and powers (Theorem 2 below), including the failure at the critical angle. Both proofs were read line by line in this project and are complete. The proofs below were found independently on 21 and 22 December 2026 and use another method; the priority belongs to [Va26a, Va26b]. The conjecture is also stated by W. Smith in [Sm05].

- [Va26a] A. Vázquez Velasco, *The Ortel–Smith angular mass conjecture for the Bergman space*, research draft, 18 December 2026, https://github.com/aadrianvv/kiwi-math-slopdrop, commit 28440f42.
- [Va26b] A. Vázquez Velasco, *The sharp angular threshold in every power-weighted Bergman space*, research draft, 18 December 2026, same collection, commit c87e2f54.
- [Sm05] W. Smith, *Distribution of mass by a Bergman function*, in: Mini-Workshop: Operators on Spaces of Analytic Functions, Oberwolfach Report 36/2005, p. 2084.

To be changed on the sheet as well: "STILL OPEN"; "In the literature we found no answer"; the sentence "New, as far as we can tell: Theorem 1, Theorem 2(a) and Corollary 3" (not in the two drafts: the strong form of Corollary 3, the explicit constants for wide sectors, and the upper bound 24ε² for the best constant). The same claims in the two papers of the project need a check; I have not opened them.
