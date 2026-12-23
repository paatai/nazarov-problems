Curated by Paata Ivanisvili

# Paper audit 2 — paper/weak-type-multipliers (problem N026)

- Audited file: `main.tex`, draft 1, 14 pages, md5 `3cad5455de7355e494a0af7f3a149263` (the same at the start and at the end of the audit). Tuesday 22 December 2026, 03:01–04:00 PT.
- **Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 12.** No theorem, no proof and no number has to be changed. The findings concern credit (1–5), precision of three statements in the introduction and the abstract (6, 7), locators and wording (8–12).
- `code_audit2/fixes.diff` (md5 `372d3d244b58a3cfed43ec64a541c91d`) contains all replacements; use it with `patch -p1` in the paper folder. Tested on a copy: 15 pages, three runs, no warnings, no undefined references, no overfull or underfull boxes.
- Four optional additions with complete proofs (Section 5). They need a second check before they are used. **The most important one is number 4: the best constants for signs and for multipliers in [−1,1] are equal for every single weight, for both kinds of level sets.** The paper asks this in Section 1.5 and says "We do not know the answer". The proof takes one and a half pages, is elementary, contains Theorem 2 and does not use Theorem 1.
- Not opened: the report and the folder of the first paper auditor.

## 1. Theorems and proofs, line by line

Every inequality was derived again. "Twice" means: hostile audit and blind reconstruction of the target; "writer only": not checked before in this form (STATUS.md).

| Statement | Checked before | Result |
|---|---|---|
| (2.1)–(2.3), regions | twice | correct; 4ΔpΔq = (Δy)² − (Δx)², min(p,q) = (1−y−\|x\|)/2, max(p,q) = (1−y+\|x\|)/2 |
| Lemma 2.1 (copies of nodes) | twice | correct; (iii) gives the converse in Theorem 1(a), also for intervals inside a leaf |
| Lemma 2.2 (cost) | twice | proof complete and correct, for both sets G |
| Proposition 2.3 (reduction) | twice | proof complete and correct; see finding 11 for the range of η |
| Lemma 3.1 | twice | correct; in (b) the total weight of the parts that start at (0,q) is 1 − 2^{−k}, the defect is at most η + 2^{−k}, the cost at most m_J(p+q) + 2^{−k}m_Jq + η |
| Lemma 3.2 | twice | correct in all three cases; the identities for α, β, A, B and the two decompositions in Case 2 were also checked symbolically. For α = 0 or β = 0 the first inequality is an equality by Lemma 3.1(a) |
| Lemma 4.1 (functions V_J) | bound on S: once | proof complete and correct: attained supremum, continuity of W_J, V_J ∈ 𝒢_J, g_J ≤ −V_J; (p ± d, q) ∈ R and the mean of \|q−p−d\|, \|q−p+d\| is max(\|q−p\|, d) ≤ 1 |
| Lemmas 4.3, 4.4 | in one blind reconstruction | proofs complete and correct |
| **Proposition 4.5** (property (M)) | writer only | **proof complete and correct.** Points of R other than O, O′: V_J is affine on a segment around the point. Case 1: the modified function is biconcave (a local property), is not changed on R, is at least W_J, so it belongs to 𝒢_J. Case 2: uniqueness of the maximum points, choice of κ (the rectangles lie in 0 < q < 1, so they avoid O and O′), convexity of k_±, contradiction |
| **Proposition 4.6** (steps with \|ε\| ≤ 1) | writer only | **proof complete and correct.** The supremum D is attained, 𝒩 is compact; O and O′ are not end points of pairs in 𝒩; (4.6) with the case of equality; the set called M is closed and open; the last step increases q_+ inside 𝒩 |
| **Remark 4.7** (one-sided from two-sided) | writer only | **correct.** The map y ↦ (2y+A−1)/(A+1) sends 1, −A to 1, −1; the bound for {ψ̃ ≤ −A} is uniform in A, because min w̃ = min w |
| Theorem 2, Section 5 | twice | correct: approximation by E_n, periodic extension, 1/2 − Σ_{k≥2}2^{−k} = 0, w(J) ≤ (1 − 1/(2Q))w(Ĵ), r_I → 0; the same text works for \|T_εφ\| |
| Theorem 3, Section 6 | twice for step weights; reduction to them in one audit | proof complete and correct: (1)–(3), the passage from w to E_nw, the last adjustment of the third datum |
| **Proposition 7.1** (example) | writer only | **proof complete and correct.** Concavity of the function in (U3), both bounds A ≤ −2/3 and B ≤ 3/4 − √290/12 < −2/3, and −29/44 were checked by hand and in rational arithmetic (`code_audit2/check_examples.py`) |
| **Remark 7.2** (two weights) | once | **correct** as stated, for step weights |

Numerical control, not needed for the proofs: `code_audit2/lattice_prop46.c` computes V_J on lattices for random weight trees of depth 1 to 3 with random sets T. Over about 6·10⁷ admissible pairs with midpoint in S, the largest value of ½(V_{J₊}(P₊) + V_{J₋}(P₋)) − V_J(P) is 0 up to rounding. The small violations for depth 3 that STATUS.md reports from another lattice program do not occur here.

**Comparison with the sheet N026 and with `targets/weak-type-multipliers/AUDIT.md`.** Theorems 1–3 are the statements of the sheet; Theorem 1(a) is more detailed (distributions on dyadic intervals), as in Theorem 5(a) of the target. No claim goes beyond them, except Remark 4.7 and the converse in (a), which are proved. The example has other numbers than the one on the sheet; both are correct. The list of open points agrees with the sheet.

**House style.** Author line and `pdfauthor`: exactly "Curated by Paata Ivanisvili". One unnumbered Acknowledgments subsection with the prescribed sentence, which occurs once. No e-mail addresses, no other names of tools, companies or project members; one of the authors of the cited preprint [IV] is the curator, which is a normal citation.

## 2. References compared with the sources

| Reference | Opened | Result |
|---|---|---|
| [NRVV15] arXiv:1506.04710v1 | yes | the quotation is literal (Section 3.4, p. 16); (3.2) has one-sided level sets; Theorem 3.8 (p < 1/5) and 2/7 correct |
| [NRVV18] arXiv:1612.03958v1 and the published version | both | (1.1), (3.1), Theorems 1.1, 1.2, Section 2.6, Corollary 2.7, quotation: correct. The published version has only \|ε_J\| ≤ 1 and does not compare the classes: correct. See findings 3 and 6 |
| [Bu84] | full text | Theorem 1.3 (constant 2 for p = 1, predictable multipliers in [−1,1]), Section 3 (zigzag martingales), Section 10 (dyadic case): correct |
| [Bu66] | full text | Theorem 1 correct |
| [HL] arXiv:0710.3991 | yes | Definition 2.1, Lemma 2.2 and Proposition 2.3 correct; Lemma 2.2 there contains property (M) |
| [Os14] | yes | exact function for signs, two-sided: Section 4; one-sided: Section 3 |
| [Os17] | author's version | Theorem 5.3 correct, multipliers in [−1,1]; see finding 5 |
| [Os21] | author's version | Theorem 1.1 correct, signs, lim inf φ(c)/(c log c) ≥ 1/432; pages correct |
| [IV] arXiv:1711.10578 | yes | Theorem 3.2 correct, multipliers −1 and 0 by (3.2) there; see finding 1 |
| [SW] | yes | it is Lemma 2.3, stated for a measure space |
| [LOP] | abstract and Theorem 1.1 | for Calderón–Zygmund operators; see finding 5 |
| [RV] | abstract and list of references | consistent with the text: the proof uses the formula |
| [BD] | no | standard theorem; bibliographic data correct |

Search for earlier work on the question with weights: my own search consisted of four web searches and the lists of references of the papers above; nothing was found. The works citing [NRVV15], [NRVV18], [Os17] and [RV] were checked in the target audit (`audit_hostile_A.md`), not again here. "New as far as we know" is justified.

## 3. Findings (all MINOR)

**1. Credit: Lerner, Nazarov and Ombrosi are missing.** [IV] says that the proof of its Theorem 3.2 is "verbatim the same" as the proof of Lerner, Nazarov and Ombrosi for the Hilbert transform (Anal. PDE 13 (2020), 1939–1954). The paper cites [IV] for the exponent s = 1 without this.
- Old: `in the unrefereed preprint \cite[Theorem~3.2]{IV}, and with`
- New: `in the unrefereed preprint \cite[Theorem~3.2]{IV}, which follows the proof of Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform, and with`
- New entry before [LOP]: `\bibitem[LNO]{LNO} A.~K.~Lerner, F.~Nazarov and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal. PDE \textbf{13} (2020), no.~6, 1939--1954; arXiv:1710.07700.`
- The same credit is missing on the sheet N026 (item "Growth").

**2. Credit: who found the formula for constant weights.** Section 1.3 says that the proofs of coincidence use "the explicit formula", but not whose formula it is.
- Old: `The Bellman functions of the two classes for one-sided level sets coincide by \cite[Section~2 and Corollary~2.7]{NRVV18}; see also Reznikov and Volberg \cite{RV}. These proofs use the explicit formula for the Bellman function, and the authors`
- New: `For signs and one-sided level sets the formula for the Bellman function was found by Nazarov, Reznikov, Vasyunin and Volberg (see \cite{RVV} and \cite[Remark~2.5]{NRVV18}) and independently by \Osek{} \cite[Section~3]{Os14}. In this case the Bellman functions of the two classes coincide by \cite[Section~2 and Corollary~2.7]{NRVV18}; see also Reznikov and Volberg \cite{RV}. These proofs use the explicit formula, and the authors`
- New entry before [SW]: `\bibitem[RVV]{RVV} A.~Reznikov, V.~Vasyunin and A.~Volberg, \emph{Extremizers and Bellman function for martingale weak type inequality}, preprint (2013), arXiv:1311.2133.`

**3. Credit: the coordinates p, q and the cone ΔpΔq ≤ 0.** Both are in [NRVV18, Section 2.2]: concavity in each of the two variables for signs, concavity in all directions of the cone for |ε_J| ≤ 1.
- Old: `do not have the same sign.`
- New: `do not have the same sign; see also \cite[Section~2.2]{NRVV18}.`

**4. Credit: averages of transforms by signs.** The expansion ε = Σ2^{−k}ε_k and its use for norms are Burkholder's (Lemma 2.1 of [Bu84]).
- Old: `both classes have the same constant.`
- New: `both classes have the same constant; this is the argument of Burkholder \cite[Lemma~2.1]{Bu84} for the norm of $L^p$.`

**5. Upper bounds.** [LOP] treats Calderón–Zygmund operators; the statement for martingale transforms is [NRVV18, Theorem 1.2]. In [Os17] explicit Bellman functions give weighted L^p estimates, and the weak-type bound follows by extrapolation; the present sentence reads as if there were a Bellman function for the weak-type bound.
- Old: `proved an upper bound of the order $Q\log Q$ (see \cite[Theorem~1.2]{NRVV18}). \Osek{} \cite[Theorem~5.3]{Os17} proved such a bound for all multipliers in $[-1,1]$ with explicit Bellman functions.`
- New: `proved an upper bound of the order $Q\log Q$ for Calder\'on--Zygmund operators; for martingale transforms see \cite[Theorem~1.2]{NRVV18}. \Osek{} \cite[Theorem~5.3]{Os17} gave another proof for all multipliers in $[-1,1]$; it combines explicit Bellman functions for weighted $L^p$ estimates with extrapolation.`

**6. Theorem 3 does not cover the whole domain of the Bellman function of the source.** The domain [NRVV18, (3.2)] has x_3 ≥ |x_1|x_5; the paper has x_3 > |x_1|x_5 and does not say that something is left out. (Optional addition 2 proves the theorem there too.)
- Old: `it is the Bellman function \cite[(3.1)]{NRVV18}.`
- New: `it is the Bellman function \cite[(3.1)]{NRVV18}. (Its domain in \cite[(3.2)]{NRVV18} also contains the points with $x_3=|x_1|x_5$. At these points $\varphi$ does not change its sign and vanishes almost everywhere on $\{w>x_5\}$; we do not consider them.)`

**7. Abstract, two sentences.** The example is only for two-sided level sets, and the maximum principle fails at the two points φ = 0, ψ = ±1.
- Old: `An example shows that in general the weight has to be rearranged.`
- New: `For two-sided level sets an example shows that in general the weight has to be rearranged.`
- Old: `For two-sided level sets we show that the value functions for signs satisfy a maximum principle with respect to affine functions, and that this excludes any gain from multipliers in $(-1,1)$.`
- New: `For two-sided level sets the value functions for signs satisfy, away from two points, a maximum principle with respect to affine functions; this excludes any gain from multipliers in $(-1,1)$.`

**8. Locators.** `\cite{SW} on sums` → `\cite[Lemma~2.3]{SW} on sums`; `the exact function was found by \Osek{} \cite{Os14}.` → `the exact function was found by \Osek{} \cite[Section~4]{Os14}.`

**9. One letter for two things.** In the proof of Proposition 4.6 the letter M is a set, while (M) is the property used in the same proof. Replace the set M by Λ₀ (four places): `Let $M$ be the set of all` → `Let $\Lambda_0$ be the set of all`; `The set $M$ is closed in` → `The set $\Lambda_0$ is closed in`; `if $(p_+,p_-)\in M$, then` → `if $(p_+,p_-)\in\Lambda_0$, then`; `is connected, $M=\Lambda_+\times\Lambda_-$.` → `is connected, $\Lambda_0=\Lambda_+\times\Lambda_-$.`

**10. Two ambiguous phrases.**
- After (4.4), "all terms are 0" is not true for u_+(a_+,q_0) and u_−(a_−,q_0) separately. Old: `and all terms are $0$ if $q=q_0$ and $p_\pm=a_\pm$.` New: `and all three members of this chain are $0$ if $q=q_0$ and $p_\pm=a_\pm$.`
- Proof of Proposition 7.1(i): the last expression of the display is −2/3. Old: `The maximum of the last expression over $t>0$ is attained at $t=\sqrt{10/29}\in(\frac12,1)$.` New: `The function $\frac34-\frac1{24}(29t+\frac{10}t)$ of $t>0$ attains its maximum at $t=\sqrt{10/29}\in(\frac12,1)$.`

**11. Two small omissions.**
- Section 6, (1): the function ψ is not given. Old: `this is possible because $2x_3/x_5\ge2|x_1|$. Then` New: `this is possible because $2x_3/x_5\ge2|x_1|$. Let $\psi=\varphi-x_1+x_2$. Then`
- Proof of Proposition 2.3: g^η is defined only for η ≤ 1. Old: `Let $\eta>0$. By the definition of $g_I$` New: `Let $0<\eta\le1$. By the definition of $g_I$`

**12. Remark 7.2.** The second weight is called v, but v = x − y is a coordinate in the same section. Replace v by ϱ in the whole remark (exact text in `fixes.diff`).

## 4. Points that I looked at and that need no change

- The constants do not depend on ">λ" or "≥λ"; C_ℰ may be infinite in the definitions, and Section 5 is written for this case.
- Theorem 1 for complements of open intervals and half-lines: the change of variables multiplies φ by the same factor, and for (a, ∞) one also replaces ε by −ε.
- Lemma 4.1: the infimum in the definition of V_J is taken over a non-empty set, because −m_J|ξ| belongs to 𝒢_J.
- "The value functions" in the abstract: the paper proves only g_J ≤ −V_J, and calls V the negative of the smallest cost "roughly speaking". In fact g_J = −V_J (optional addition 3), so the word is correct.
- Section 1.5: the question about a single weight has a positive answer (optional addition 4).
- Two numbered displays, (1.8) and (2.4), are never referred to; harmless.

## 5. Optional additions (each needs a second check)

`code_audit2/optional_additions.py IN.tex OUT.tex 1 2 3 4` applies any subset to the text after `fixes.diff` by exact replacement; the order does not matter. The diffs show the single additions and all four together, relative to the text after `fixes.diff`; some of them change the same line, so use the script to combine them. Every version was compiled without warnings (15 to 17 pages; all together 18 pages).

**4. A single weight** (`optional_4_single_weight.diff`; new Theorem 4 in Section 1.2 and new Section 6). *Let w be a weight on I with ess inf w > 0, φ, ψ step functions, ψ a transform of φ with multipliers in [−1,1], G = [1,∞) or ℝ∖(−1,1), δ > 0. Then there are step functions φ̃, ψ̃, ψ̃ a transform of φ̃ with signs, with ⟨ψ̃⟩ = ⟨ψ⟩, ∫|φ̃|w ≤ ∫|φ|w + δ and w{ψ̃ ∈ G} ≥ w{ψ ∈ G} − δ. Consequently the best constants in (1.1), and also those in (1.2), for this single weight are the same for the two classes, on dyadic intervals and on the line.* So one can keep the weight if one gives up the mean of φ; Theorem 1 keeps the mean of φ and gives up the weight; by the examples one cannot always keep both.
- Proof by counting. Take the tree of the averages of (φ, ψ), stop at the first interval J where the position is outside S (there the cost m_J|ξ| can be reached with signs), and minimize the cost over all admissible positions of the τ end intervals with ⟨ψ⟩ fixed. Every end position has a direction in which its cost is affine or concave: (1,1), or the direction of the side of S on which it lies. The corners φ = 0, ψ = ±1 of S are the only exceptions, and they cannot occur, because the step above would not be admissible. A step with signs is one linear equation, the mean of ψ is one more. If one of the τ − 1 steps is not a step with signs, there are at most τ − 1 equations for τ parameters, so the minimal configuration can be moved along a line without a change of the cost; this contradicts an extremal choice (as many steps with signs as possible, then Σ|P_J|² as large as possible).
- The count also explains the examples: with both means prescribed there is one more equation, so one step with |ε| < 1 can be necessary, and in Proposition 7.1 it is one step.
- Controls (not used in the proof): two-sided level sets, random weights with 2, 4 and 8 pieces and random sets T on lattices (`single_weight_twosided.c`): with ⟨ψ⟩ prescribed no difference between the classes in 564 comparisons; with both means prescribed a difference for 23 of 25 weights with 8 pieces. One-sided level sets, exact linear programs (`single_weight_onesided_lp.py`): 180 cases, agreement up to 10⁻¹⁵; with both means prescribed a difference in 19 of 80 cases.
- If it is accepted, Section 1.5 and the sheet N026 ("Not addressed: whether the two best constants agree for each fixed weight") change, and the statement deserves a sentence in the abstract (contained in the diff).

**1. The weight also has to be rearranged for one-sided level sets** (`optional_1_onesided_example.diff`), if both means are prescribed as in Theorem 1. New Proposition 7.2: w = 1 on I₋, w = 3/2 on I₊, ⟨φ⟩ = 2, ⟨ψ⟩ = −3, Π₁ = |I|⁻¹(w{ψ ≥ 1} − ∫|φ|w). With signs Π₁ ≤ −9/16 − 3√6/8 = −1.4810…; with multipliers in [−1,1] (first multiplier 1/3) every number below −59/40 = −1.475 is exceeded. The proof has the pattern of Proposition 7.1 with the function 1 − (b−a) for a ≤ 0, (1−a)(1−b) for 0 < a, b ≤ 1, (b−a)(1/b − 1) for a > 0, b > 1, where a = min(p,q), b = max(p,q). With this addition the original sentence of the abstract is correct for both kinds of level sets.

**2. Theorem 3 on the whole domain of [NRVV18], including x_3 = |x_1|x_5** (`optional_2_boundary_points.diff`). One paragraph: at such points φ ≥ 0 (for x_1 > 0) lives on {w = x_5}; Theorem 1 gives signs with a cost that is too large by δ; one removes the part of φ̃ of mass O(δ) that is negative or lies on {w̃ > x_5}, which changes ψ̃ by less than √δ outside a set of measure O(√δ) (weak-type inequality for the Lebesgue measure), and one uses that the Bellman function for signs is continuous in (x_1, x_2) on this part of the boundary, because it is separately concave in x_2 ± x_1. It replaces finding 6.

**3. Remark after Lemma 4.1: g_J = −V_J** (`optional_3_value_function.diff`), with a proof by induction. It justifies the word "value functions" in the abstract.

## 6. Files in `code_audit2/`

| File | md5 or content |
|---|---|
| `fixes.diff` | 372d3d244b58a3cfed43ec64a541c91d |
| `optional_additions.py` | 3219616134e5ea4e1c74137ab003dd5c |
| `optional_1_onesided_example.diff` | 30bf2fbff04caa63e77db76243098415 |
| `optional_2_boundary_points.diff` | 03eb8d2453377b5114e244323273bfbf |
| `optional_3_value_function.diff` | 4e4d7e84be985b5e4248483c9a475f36 |
| `optional_4_single_weight.diff` | 96d4062eeeaab37e5447c9593c8c04ad |
| `optional_all.diff` | 4f1c26af0bf902518d818302e6418f15 |
| `check_examples.py`, `.log` | exact checks for Proposition 7.1 and for optional addition 1 |
| `lattice_prop46.c`, `.log` | lattice test of Proposition 4.6 |
| `single_weight_twosided.c`, `.log`; `single_weight_onesided_lp.py`, `single_weight_onesided_control.py`, `.log` | controls for optional addition 4 |
