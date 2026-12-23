Curated by Paata Ivanisvili

# Paper audit 1: `paper/constant-projections-maximal-sections`

**Object:** `main.tex`, md5 9831fecc2c22613aff2730b6287d9a1e (13:17; 1210 lines, 25 pages), unchanged at the end of the audit. Tuesday 22 December 2026, PT: start 13:37, first version 13:50, FINAL 14:13. I read every line. The report of the other auditor was not opened. Disclosure: I audited the second report of the target `maximal-sections-projections`, recorded it, and wrote `addendum_one_interval.md`, one of the two earlier proofs for d ≥ 7. The target `maximal-sections-cartan` and the proofs in Sections 4, 7 and 8 of the paper were new to me.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.** All statements are correct as printed and all proofs are complete. `code_audit1/fixes.diff` (md5 5199cd02cfb7d6e974fde3d2062ae102) contains M1–M6; applied to the audited file it compiles without warnings (25 pages). The theorem for ℝ¹⁴ and ℝ²⁶ is prepared with complete proofs as a separate optional diff (Section 4).

| Statement | Checked before the paper | My check of the proof in the paper |
|---|---|---|
| Theorem 1, 3 ≤ d ≤ 6; Theorem 2, k ≤ 5 | audit and blind reconstruction | complete, correct |
| **Theorem 1, d ≥ 7, and Theorem 2, k ≥ 6, with the set a₀ ≤ abs⟨u,e⟩ ≤ a₁** (not on the sheet) | two proofs by two readers, cross-check pending | **complete, correct** (Section 2 below). The proof in Section 4 is a third one; it does not use the other two |
| Theorem 3, Propositions 7.4, 7.6, 7.9 | audits and blind reconstructions | complete, correct |
| Theorem 4, Section 8 | audit and blind reconstruction | complete, correct. **Section 8 should stay** |
| Appendix (Theorem 6.1) | supplement, checked in an audit | complete, correct; the dependence of η₀ on the constants is as claimed |

## 2. The points that STATUS.md asks to check first

1. **Lemma 4.2.** *Moments:* for b = 0 they give ∫K dβ = P(α)/α; for G = ΣA_a z^a both sides of (4.1) are ½ΣA_aA_b(ab)^{−1}S^{a+b}(μ_{a+b}−μ_aμ_b); the approximation by zp_j(z) is justified because the error of G is ≤ δ_jz. *d = 3:* (4.4) and the moments of the image measure are right. *d ≥ 4:* the identity for ρ(x) with ∂_β, ∂_a, ∂_ψ, the boundary term at a = 0 (ρ even), the sign in (4.6), and the passage to continuous ρ are right. *Product formula:* both Gaussian computations are right; for b = 0 one uses F(α,β) = F(β,α). The two integrations by parts give (4.3). For d = 6 I get K = ¾(1+α²+3β²−5α²β²).
2. **Lemma 4.3.** The maximum principle is right: at a point where G is maximal on (0,S] all factors of 𝓔[G] in (4.1) are ≥ 0. Local existence, uniqueness, and the smoothness by the implicit function theorem (parameter λ, space C[b₀′,b₂]) are right; the derivative is invertible because it is of Volterra type with a kernel in L¹. **Section 4.3:** f = f_σ on (0,δ], f ≥ 0, (4.11) and the order of the choices (δ, σ → 0 with σ ≤ δ) are right.
3. **Proposition 7.2.** det(εI+iv), the factor √3 of the volume element, the limit ε → 0, the two complex conjugate terms, the homogeneity (n−3q = −2) and the finite part for m = 1 are right.
4. **Proposition 7.5.** Recomputed by hand: ℓ₄, ℓ₈ in Taylor coefficients, (7.9), (7.10), L(Q_j)/Q_j′(0) = X(X−4)²/11025, |L(Q_j)Q_j′(0)| = 1, x₃, the three quotients t₃/t₁ (0.04792, 0.02330, 0.00868), the monotonicity of j²t_j, the trace for m = 1 (½+0.27698), and the constants (0.777, 0.4672, 0.4028, 0.3739). Numerically, with 30 to 40 harmonics, the largest eigenvalues are 0.537, 0.450, 0.394, 0.363.
5. **(7.16) for m = 4, 8.** The estimate for 𝒜_φ in H^k, k = 3m/2, is right (|ξ|^{2j−n} ≤ 1 for |ξ| ≥ 1, integrable near 0), and k−1 > m holds exactly for m ≥ 4; m = 2 is treated separately, as it must be.
6. **Lemma 7.8.** The relation 1+ζ′ = (1+o(1))/r₀ and the integration by parts are right; the vector field Y does not depend on K. The compactness argument for the bad set is right (|∇^C F|² is not identically 0 on any C_u).
7. **Section 8.** All brackets after (8.9), the sums over S₃ (7N₁²+3N₂², −16√2 Π(N)N₁) and the three divergences recomputed by hand.
8. **Sections 2, 3, 5, 6.** Formulas (2.3), (3.2), (3.3), (5.2), the contraction in Lemma 5.3 (1−4Λ²ε+Λε/L+Λ²ε ≤ 1−2Λ²ε) and the uniformity in ε in Lemma 5.4 and Section 6 are right, up to M4.

*Own numerical checks (evidence only, `code_audit1/`):* `own_checks.py`: moments (4.3) for d = 4, 5, 7, 10 (error ≤ 10^{−11}), (4.1) for a smooth G that is not a polynomial (8 digits), Proposition 7.2 for four harmonics and all m, the constants of Proposition 7.5. `own_bodies.py`: ℓ_m(P_K) = ℓ_m(A_K) and Lemma 7.7 for invariant bodies with radii of curvature between 0.28 and 1.39, relative difference 2·10^{−9} (m = 1) to 3·10^{−14}. The scripts of the paper `check_kernel.py`, `check_width.py`, `check_spectral.py`, `check_r8.py` were run again: same output.

## 3. Issues (all MINOR)

| No. | Place | Issue | Fix |
|---|---|---|---|
| M1 | abstract | "outside a set of arbitrarily small measure" can be read as "almost everywhere"; the exceptional set always has positive measure | "of positive but arbitrarily small measure" |
| M2 | Section 1.5 | "a solution G > 0 on the whole interval": G vanishes near 0, and the proof gives G ≥ 0 and W[G] > 0 | G ≥ 0, G ≢ 0; the conclusion g(S)−E g(St) > 0 stays |
| M3 | Section 1.4 | [GRYZ12, p. 278]: I can confirm the statement only in the arXiv version, Section 4 | cite Section 4 |
| M4 | proof of Lemma 5.2 | a(ε;S) = k₊(S,y₊) is needed for S near S_* = S₀−4δ₀, where y₊ < y₁ = S₀−3δ₀, but k_± is considered only for t ≥ y₁ | take t ∈ [½S_*,1] and J = [½S_*,1]; η and E vanish on [0,y₁], so nothing else changes |
| M5 | Section 7.6 | "the radial function of K is a function of F_Γ": for g = 1 the point 0 need not be in the interior of K | "K is a union of level sets of F_Γ in the spheres with centre 0"; the three cases follow as before |
| M6 | proof of Lemma 7.8 | the small number κ next to the volumes κ_n | a half-sentence |
| M7 | source | the marks `%R8`, among them the comment "if Section 8 is removed", and `code/without_section8.diff`, which no longer applies after M1 | after the merge: `sed -i -e '/^%R8/d' -e 's/ *%R8.*$//' main.tex` (tested with and without the new sections: same text, no warnings), and delete the diff |

Exact texts: `code_audit1/fixes.diff` (`patch -p1` inside the paper folder).

## 4. One more theorem: ℝ¹⁴ and ℝ²⁶ without closeness

**State of the checks at 14:04 PT.** ℝ¹⁴ (`constructor_A4.md`): hostile audit VALID (final 13:05), blind reconstruction of level 1 VALID (complete proof). ℝ²⁶ (`constructor_A5.md`): hostile audit VALID (final 13:52; it asks only for precise references), blind reconstruction of level 1 VALID (first version 14:03, complete proof, with exact computer arithmetic). **So both cases have passed.** The form in which only P_K−M_K is constant, and only near the orbit {tr u³ = 0}: for ℝ¹⁴ both checkers prove it; for ℝ²⁶ it is proved in Section 6 of the audit, I have checked this proof line by line (correct), and it follows at once from Theorem 1′ and Lemma 5 of the blind reconstruction.

**Statement**, after Theorem 4 (variant "both"):

```latex
Closeness to the ball is not needed in the dimensions $14$ and $26$ either. The proof is longer, because there the relation between $P_K$ and $A_K$ contains derivatives of the orders $4$ and $8$ at the orbit $\{\det u=0\}$.

\begin{theorem}\label{t:far}
Let $G=Sp(3)$ act on the space $\R^{14}$ of traceless Hermitian $3\times3$ matrices over the quaternions, or let $G=F_4$ act on the space $\R^{26}$ of traceless Hermitian $3\times3$ matrices over the octonions. Let $K$ be a $G$-invariant convex body in this space such that $P_K-M_K$ is constant in a neighbourhood of the orbit $\{u:\tr u^3=0\}$ in the unit sphere. Then $K$ is a ball.
\end{theorem}

So in Theorem~\ref{t:coh} the dimensions $8$, $14$ and $26$ can be removed from the list of the exceptional dimensions: if $d\ne5$, then no closeness to a ball is needed. For $d=26$ exact computer algebra is a part of the proof.
```

**Statement if only ℝ¹⁴ is used** (variant "d14"):

```latex
\begin{theorem}\label{t:far}
Let $G=Sp(3)$ act on the space $\R^{14}$ of traceless Hermitian $3\times3$ matrices over the quaternions. Let $K\subset\R^{14}$ be a $G$-invariant convex body such that $P_K-M_K$ is constant in a neighbourhood of the orbit $\{u\in\bS^{13}:\tr u^3=0\}$. Then $K$ is a ball.
\end{theorem}

So in Theorem~\ref{t:coh} the dimensions $8$ and $14$ can be removed from the list of the exceptional dimensions.
```

**Both proofs are ready for the paper** (they were not asked for, but the theorem must not be printed without them):

* `code_audit1/section_R14.tex` (new Section 9, 4 pages): complete proof for ℝ¹⁴, by hand, with elementary integrals only. It follows the blind reconstruction of the fourth report. I checked every step by hand and recomputed all integrals and identities exactly with my own program `check_r14.py` (20 identities, 7 exact tests: the moments of order 0 to 4 of the law in Lemma 9.1; the unit ball in (9.7); P_K(q) for the unit ball). For 3000 random polygons the quotient that has to be less than 1 is at most 0.382 (proof: 0.961).
* `code_audit1/section_R26.tex` (new Section 10, 4½ pages): complete proof for ℝ²⁶. It follows the fifth report, with three changes: the term with T⁸ has a shorter proof (the triangles of Lemma 9.3 instead of a Möbius substitution); Lemma 10.6(b) has a shorter proof; the relation of order 8 is proved for all invariant bodies (Lemma 10.4, after Section 6 of the audit), so only P_K−M_K near the orbit is needed. I checked every step by hand except the computer algebra. `r26.py` (the program of the fifth report with a new head; 27 exact checks, run again) is a part of the proof and **has to be put into `code/`**. `check_r26_text.py` reads the formulas of Section 10 *from the TeX source* and compares them with the exact results: ψ₁ to ψ₄, H, φ, φ″, p₁ to p₄, L₁ to L₄, the four majorants, 𝒢 and the numbers of the last proof agree; φ is also confirmed directly from the law in Lemma 10.1 (10 digits), and the constants for the unit ball (exactly). For 2000 random polygons the quotient that has to be less than 1 is at most 0.363 (proof: 0.932).

*Limits:* I wrote these two texts, so **the second auditor has to read them once before they are used.** The computer algebra for ℝ²⁶ was recomputed independently in the audit of the fifth report, not by me.

**How to insert.** Besides the new sections the theorem changes the abstract, Section 1.1 (last sentence, only "both"), the end of Section 1.3, Section 1.5 (a paragraph on the idea), Section 1.6, the last paragraph of Section 8, item (3) of the open questions and the bibliography. All this is done, after `fixes.diff`, by

* variant "both": `patch -p1 < code_audit1/optional_both.diff` (34 pages, no warnings), or `python3 code_audit1/extra_theorem.py main.tex new.tex both`;
* variant "d14": `patch -p1 < code_audit1/optional_d14.diff` (30 pages, no warnings), or the same program with `d14`. Then `r26.py` is not needed.

The program is safer if other changes have been made before: it stops if a text to be replaced does not occur exactly once.

**Recommendation:** variant "both". If the paper should stay short or without computer algebra, variant "d14".

## 5. Introduction, credit, literature

* The abstract and the introduction claim nothing beyond the theorems. The question is called open in the abstract, in Sections 1.1 and 9; the bodies of Theorem 1 are not presented as a step towards a counterexample.
* References to the companion papers are right: [BQ] Section 2, Lemmas 4.1, 7.4; [CS] Theorems A, B, C; [BC] Theorem 1.2 (d ≤ 20). [Gar26, p. 37] and the wording of [BIRS26] were compared with the documents, [NRZ13, p. 2] and [RYZ12, Question 10] with the preprints. All 25 references are cited.
* *Not compared with the source:* [Gar06], [Car39], [Mün80, Mün81], [FK94], [HC57], [IZ80], [Sch14], [Gro96], [Ham82], [SR89]. What is used from them is standard; [SR89] is replaced by the appendix. For the optional sections: the Dixon–Anderson density is in Forrester–Warnaar (seen), the stabilizer Spin(9) → SO(9) is Theorem 2.7.4 of Yokota, arXiv:0902.0431 (seen); Sawyer 1997 (not seen, quoted after the audit of the fifth report; the proof does not depend on it).
* *Search:* this morning and once more at 13:49 (convex bodies with the symmetry of Cartan's cubic; constant sections and projections): no earlier result. "As far as we know, the theorems of this paper are new" is fair.
* *House style:* author line, pdfauthor, Acknowledgments sentence (exactly once), no addresses, no other names: correct. No undefined references, no overfull boxes.

## 6. Consequence outside the paper

Sheet N110 has Theorem 1 for d ≥ 7 only with a less explicit set of directions, because a cross-check was pending. Section 4 of the paper is a complete proof of the explicit form for all d ≥ 3, and I have checked it line by line without being its author. So this statement now has a proof with an independent check, and the sheet can be brought to the form of the paper.
