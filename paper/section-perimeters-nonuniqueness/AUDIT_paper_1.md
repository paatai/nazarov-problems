Curated by Paata Ivanisvili

# First paper audit of `paper/section-perimeters-nonuniqueness` (draft 1, 21 pages; N115)

22 December 2026, PT. Work 05:59–06:25 and 06:56–07:04 (interrupted by a technical error).

| File | md5 | Remark |
|---|---|---|
| `main.tex`, audited version | `d90d9ed5dfb36b0ecc43a28c4a4d3c7a` | state of 06:53 PT; the findings and `fixes.diff` refer to this version |
| `main.tex`, first reading | `4ee8babfc10c378d333d80a5b9ac9eb8` | state of 05:53 PT; every proof was read line by line in this version. All changes since then (diff of the two files) were read, and the new proofs were checked from the beginning |
| `code_audit1/fixes.diff` | see the end | all findings; tested with `patch -p1` on the audited version, compiles without warnings |

The report of the other paper auditor, the two audits of the target and the blind reconstruction were not opened.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 5.

I re-derived every proof and found no gap. The paper proves that Gardner's question (Problem 7.6 for origin-symmetric convex bodies in dimension three) has a negative answer. The paper describes correctly what stays open: the case in which one body is a ball, and all cases of (1.1) with n ≥ 4 and i < k.

## Findings (all MINOR; exact texts in `code_audit1/fixes.diff`)

**1. Section 11.2: the coordinates of the harmonics are not stated.** The script works with harmonics in the coordinates (x_1, x_2, x_3/3), in which the body is less elongated. Without this information the stated accuracy cannot be reproduced. With harmonics in the original coordinates my own program reaches only 2.4·10⁻⁶ for degree 60 and 2.1·10⁻⁷ for degree 84; in the coordinates (x_1, x_2, x_3/3) it reaches 2.4·10⁻⁸ for degree 60.
- Old: `We discretized the block of the mode $4$ with spherical harmonics of degree at most $90$. Its determinant`
- New: `We discretized the block of the mode $4$ with spherical harmonics of degree at most $90$ in the coordinates $(x_1,x_2,x_3/3)$, in which $K(a)$ is less elongated. Its determinant`
- Old: `and with harmonics of degree at most $60$, gives for $a=0.155578$`
- New: `and with harmonics of degree at most $60$ in the same coordinates, gives for $a=0.155578$`

**2. Section 11.2: what the number 4.6·10⁻⁹ refers to.** It is the maximum over eight random directions. The same output gives 2.47·10⁻⁸ on the grid of 456 directions, and in my computation the maximum over 200 random directions is 2.4·10⁻⁸. The first-order perturbation alone gives up to 3.41·10⁻⁴ in the eight directions, not 3·10⁻⁴.
- Old: `In random directions, and with a different quadrature, they agree with those of $K_2$ up to $4.6\cdot10^{-9}$. For the first-order perturbation alone the difference is up to $3\cdot10^{-4}$.`
- New: `In eight random directions, and with a different quadrature, they agree with those of $K_2$ up to $4.6\cdot10^{-9}$; on the grid of $456$ directions that is used in Newton's method, up to $2.5\cdot10^{-8}$. For the first-order perturbation alone the difference in the eight directions is up to $3.4\cdot10^{-4}$.`

**3. Section 1.3, "Largest perimeters": the statement attributed to [He26].** The manuscript proves that there are smooth convex bodies, arbitrarily close to the ball and not balls (the radial function has an odd component of degree 3), with constant largest perimeters. It does not say that these bodies have no centre of symmetry. This is true, but it follows from the present text: a body with centre of symmetry p has, after translation to p, constant perimeters of central sections (by the remark that follows), and if it is close enough to the ball, it is a ball by [P, Corollary A.1].
- Old: `there are bodies without a centre of symmetry, arbitrarily close to the ball, for which this function is constant;`
- New: `there are smooth convex bodies, arbitrarily close to the ball but not balls, for which this function is constant;`
- Old: `So the largest perimeters do not distinguish the bodies in Theorem~\ref{t:main} either.`
- New: `So the bodies of \cite{He26} that are close enough to the ball have no centre of symmetry \cite[Corollary~A.1]{P1}, and the largest perimeters do not distinguish the bodies in Theorem~\ref{t:main} either.`

**4. Section 8.3: notation.** `c_1(\delta), c_2(\delta)` can be negative, but by Section 1.7 the letters c_1, c_2, … denote positive constants (they are used so in Section 5). New: `\varsigma_1(\delta)`, `\varsigma_2(\delta)` ("real numbers"), in two places of one sentence.

**5. Proof of Lemma 2.2(ii): the choice of m_0.** "If l_α is the degree of Y_α and m_0 is even, then …" reads like a condition; m_0 is chosen here and is fixed for the rest of the paper.
- Old: `If $l_\alpha$ is the degree of $Y_\alpha$ and $m_0$ is even, then $|c_{\alpha\beta}|`
- New: `We take $m_0$ even. If $l_\alpha$ is the degree of $Y_\alpha$, then $|c_{\alpha\beta}|`

## The points named in the task

**Weighted transform and mode-4 block at cylinders with spherical ends.** Lemma 4.1 is correct: I recomputed the Hessian of Γ = ρG(z/ρ), the measure on the great circle and |∇Π|². The Volterra form (4.5)–(4.6), the three identities of Section 5 and the Euler operator E (indicial roots 3/2 and 5/2) are correct. So near the equator the solutions have exactly the two free data a(0) and a''(0)/2.

**Pole conditions.** Lemma 8.2 is correct. The map Θ is the conformal map of the sphere that sends the plane sections z = Px_1 to the circles Y_1 = b/P, keeps the azimuth and maps circles of latitude to circles of latitude. The weights w_i cancel the factor Υ⁻²√(1−x²), and what remains are the moments ∫cos^{2i}χ cos4χ dχ, which vanish for i = 0, 1. In Proposition 9.3 the two relations are used only as necessary conditions; together with the index 0 this is enough, and Remark 9.4 says so.

**Sign change of the determinant.** In the paper the sign is proved by a limit, not by numbers. I checked every step of the limit: Lemma 6.3 (decay, uniform in the length), Lemma 9.1 (δ → 0), Lemma 9.2 (c → ∞; the regions v ≤ V, V < v < v_c with P ≥ 2v_c or v ≤ v_c/2, and the corner near v = P = v_c) and the algebra of Proposition 9.3 (I_0I_4 − I_2² = π²/256). In the limit the condition is L_τ(A_*) = τ, so the sign changes at τ = 0 by construction. My own computation with two independent methods agrees with this; see "Own computations". For Lemma 7.1 I found the exact constant: for the solutions A_1, A_2 with the data (1,0), (0,1) the Wronskian of Lemma 7.1 is W(λ) = −κ̂(λ)⁶/(8π²). Hence W(0+) = −8/π² ≠ 0, which is the contradiction in the proof of Lemma 7.1(i). It also gives ∫_0^∞ v²A_*(v)dv = −8/(π² m(A_2)) < 0, where A_* = A_1 − (m(A_1)/m(A_2))A_2 and A_*(0) = 1. So the sign change can be seen directly: a profile ψ concentrated near v = 0 gives L(A_*) > 0, and a profile that is close to v² on a long interval gives L(A_*) < 0.

**Kernel and cokernel.** Every block has index 0 (homotopy to the Funk transform), so injectivity is enough everywhere. At the singular parameters the kernel of the mode-4 block is one-dimensional, because a kernel element with ℓ(g) = 0 would be in the kernel of the bijective bordered operator. The higher modes are excluded for j ≥ j_0 by Lemma 2.3(ii), and for 8 ≤ j < j_0 the parity argument in Section 10, Steps 2 to 5, is correct (n is the largest j with odd total parity, and X_n contains only the multiples of n).

**Smoothness of the family at the junction.** The bent side is C^∞ at v = Z, because ψ_τ vanishes there to infinite order. At v = v_c the smoothed second derivative equals the second derivative for the sphere on [v_c, ∞) and is a smooth positive interpolation to the left of v_c. The two corrected moments make the body coincide with the exact spherical ends for z/ρ ≥ v_c, so Lemma 8.2 applies without change. The dependence on τ is affine, with the smooth function ρq(z/ρ).

**No tame estimates any more.** The present version does not use the Nash–Moser theorem. Its replacement, Lemma 2.4, is correct. After an integration by parts along the great circles every term of Ω^J per_Γ, |J| ≤ k, is T_{c'} applied to one derivative of Γ. The factor c' is even in η (E is even in p, and ∂_t changes the parity), and it contains derivatives of Γ of order at most k/2 + 2. So k ≥ 2m_0 + 8 is what is needed. The implicit function theorem in H^k → H^{k+1/2} is legitimate, and so is the bootstrap in Step 3 of the proof of Proposition 3.1. There the identity for Ω^J per_Γ is differentiated in H^{k_0}, the terms with at least two blocks lie in H^{k_0+3/2}, and (3.6) lifts Ω^JΓ from H^{k_0} to H^{k_0+1}.

**Degree argument, convexity, difference of the bodies.** The degree argument is correct. For small ε, Γ_τ + g is C²-close to Γ_τ, so K_2 is convex with positive curvature. K_1 and K_2 are different because |ℓ(g)| = ε > 0. K_2 is not a body of revolution: about the same axis Lemma 4.2(i) would give g = 0; about another axis K_2 would be a ball, because n ≥ 4 gives two different axes. So K_1 and K_2 are not congruent.

## New parts since the first reading (all correct)

- Section 2.1 (spaces W^m), Lemma 2.2 with (i) moved into it, Lemma 2.3 for all H^k.
- Lemma 2.4 and the proof of Proposition 3.1.
- Proposition 3.2(ii): local diffeomorphism H^k → H^{k+1/2}, and the sentence on perimeter functions in Section 1.3. A nearby Γ has k − 2 ≥ 2 continuous derivatives and is C²-close to Γ_0, so it is the gauge function of a convex body.
- Theorem 1(a), last sentence: K_0 is the body with the gauge function Γ_{τ_i}. The pairs with different ε are not dilates of each other, because Γ_τ(e_3) does not depend on τ. (The reason given in STATUS is right: "close to each other" alone would be trivial, since dilation makes the difference small.)
- The remark on bodies of revolution with different axes; Remark 7.2 ("up to the sign", since T_2(0) = −1); the changes of single words and estimates in Lemma 5.1, Section 6.1, Lemma 6.3 and Lemma 8.2.
- The items that STATUS lists as not checked by the target (Proposition 3.2; Remark 7.2; the central section has the largest perimeter among parallel sections, because ½(A − A) has the same perimeter as A; a negative answer for (n, k, i) implies one for (n − 1, k, i)): all correct.

## Statement by statement

| Statement | Result |
|---|---|
| Lemma 2.1 | VALID; finite differences of the perimeters agree with −T_ωg up to 2.4·10⁻⁹ for a body without symmetry of revolution |
| Lemmas 2.2–2.4 | VALID; kernel and principal symbol of RT_ω recomputed |
| Section 3.1, Propositions 3.1, 3.2 | VALID |
| Lemmas 4.1, 4.2 | VALID |
| Lemma 5.1 | VALID |
| Lemmas 6.1–6.3 | VALID |
| Lemma 7.1, Remark 7.2 | VALID |
| Sections 8.1–8.3, Lemma 8.1 | VALID |
| Lemma 8.2 | VALID; also checked numerically without Lemma 4.1 (below) |
| Lemmas 9.1, 9.2, Proposition 9.3 | VALID |
| Proofs of Theorems 1 and 2 | VALID |
| Statements in Sections 1.2–1.5 | correct; see finding 3 |

## Own computations (evidence; no code of the paper; outputs in `code_audit1/*.txt`)

1. **Infinite cylinder** (`own_determinant.py`): m(A_1) = 0.87671, m(A_2) = 0.35236; A_* has its zero at v = 0.8169 and its minimum −0.3270 at v = 1.40, as in Figure 1(b). Every solution satisfies v³a(v) → −m(a). The exact identity ∫v²A_* = −8/(π²m(A_2)) holds up to the truncation error (`own_identities.py`).
2. **Determinant from the Volterra equation with the two pole conditions**, for bodies with exact spherical ends and ψ_w(v) = B(v)(1 − w + wv²), B a smooth bump on (−3, 3). The number c²μ(w) of Proposition 9.3 converges to ∫ψ_wA_*/∫q_0A_*, and the zero of the determinant converges to the zero w = 0.31029 of ∫ψ_wA_*.
3. **The block T_ω|M_4 in spherical harmonics**, computed from the definition (2.3) of ω on great circles, without Lemma 4.1 and without pole conditions (`own_block.py`). Its determinant changes its sign at the same place, and the second smallest singular value is clearly different from 0, so the kernel is one-dimensional. For the unit ball the normalized block is the identity up to 5·10⁻¹⁵.

| c | v_c | det = 0 at w (Volterra, pole conditions) | block, degree ≤ 140 (c = 12: 150) | second singular value |
|---|---|---|---|---|
| 6 | 9.41 | −0.08258 | −0.08248 | 0.067 |
| 8 | 11.08 | 0.08503 | 0.08538 | 0.038 |
| 12 | 14.85 | 0.20905 | 0.20957 | 0.016 |
| 20 / 40 / 80 | 22.7 / 42.6 / 82.6 | 0.27267 / 0.30043 / 0.30774 | not computed | |
| ∞ | | 0.31029 | | |

4. **Lemma 8.2** for a random continuous velocity on the sphere: the integrals for i = 0, 1 are −1.1·10⁻⁷ and −3·10⁻⁹, with integrals of the absolute value 2.0 and 0.6; for i = 2, where no relation is claimed, −0.14.
5. **Section 11.1**: my programs give w = 0.60874 (paper 0.6087) and the limit 0.9185 (paper 0.92).
6. **A pair K_1, K_2** for K(a) (`own_pair.py`): the mode-4 block is singular at a = 0.15542 (paper 0.15542). Newton's method gives a body K_2 that is not a body of revolution, with perimeters that agree with those of K_1 up to 2.4·10⁻⁸ in 200 random planes; the curvatures of all these sections are positive.

## Sources, novelty, form

- **Compared with the sources:** Rusu's thesis (the quotation on p. 1, Conjecture 1, Theorem 7), the survey [ANRY23] (Section 7, Problems 3 and 4), Gardner's update of 2026 (p. 12, both statements), [RY13] (Question 1.1, Theorem 2.4), [Tao26] (Corollary 1.2), the companion paper [P] (Theorems A and C, Corollaries A.1 and B.1), and the manuscript [He26] through the second link in the bibliography. All agree, apart from finding 3. Bibliographic data checked with Crossref for [ANRY23], [RYZ13], [Yas10], [Bom93], [Qui80].
- **Not seen by me:** Gardner's book itself, [RYZ13], [Yas10], [HNRZ], [Hor85], [SSV12] and [Qui80] (the numbers of theorems there are those of the writer).
- **Novelty:** arXiv (16 queries), Crossref, DataCite with Zenodo, two public servers for preprints. I found no earlier answer to the question. Related but different: [He26] (largest perimeters, not symmetric), [Tao26] (comparison), and two manuscripts of October 2026 (perimeters of central sections of the cube; largest perimeters), seen by title only. Recent papers on the determination of bodies by sections (arXiv:2610.10229, 2605.00299, 2612.32525) concern areas or volumes, not perimeters. "As far as we know, the theorem is new" is justified.
- **Form:** compiles without warnings; author line and metadata as required; the prescribed sentence once; no internal words; every entry of the bibliography is cited. The note in the companion paper that cites this paper is consistent with the present Theorem 1.

## Files

| File | md5 |
|---|---|
| `main.tex` at the end of the audit | `d90d9ed5dfb36b0ecc43a28c4a4d3c7a` |
| `code_audit1/fixes.diff` | `2f599708297a2e0e79df97910e5a71d2` |

`make_fixes.py` writes `fixes.diff` and checks that every old text occurs exactly once.
