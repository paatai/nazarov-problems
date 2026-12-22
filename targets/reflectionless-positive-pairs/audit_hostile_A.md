Curated by Paata Ivanisvili

# Hostile audit A of `targets/reflectionless-positive-pairs/constructor_A.md` (N051, N052(b))

Tuesday 22 December 2026, started 08:06 PT. **First version 08:30 PT.**

**Version audited.** md5 `cd176a2c3648d2f7ad12da4d8e739f7c` (file time 08:06:08 PT, headed "DRAFT, first version 08:03 PT"). The order named md5 842a58515c12cc9162abac2d1f3e534f; that version was replaced seconds before I opened the file and I did not see it. A copy of the audited text is kept outside the repository; see Section 8 for a comparison with the version at the end of the audit.
Read: this file, `SKETCH.md`, the output files of `code_A/`; the base paper [P] = `paper/reflectionless-higher-codimension/main.tex` (md5 6c44dd35…, Sections 1, 2, 3.1, 3.2, 4, 5, 8 line by line), [RSF] = `targets/riesz-square-function/constructor_A.md` (md5 6593ef59…, Sections 1–5), and for the table of Section 1 the quoted places in the older reports. No `blind_*` file of the target was opened.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (a), (b), (c) (multipliers of the family 𝖪_{α,β}) | **VALID** |
| "Consequence" of Theorem 1 and answer (1) in Section 0 | **VALID WITH FIXES** (F1, F2): "nonnegative" is proved for all real densities; the arguments need it only for nonnegative measures. The missing half is short and is supplied below |
| Lemma A (splitting off a line) | **VALID** |
| Theorem 2 (cones are singular only at the vertex if (n−1,d−1) is good) and its list of new pairs | **VALID** |
| Theorem 3 (a), (b) (cones over C² links, all pairs) | **VALID** |
| Proposition 4 (a), (b), (c) | **VALID** |
| Table in Section 1 | correct where I checked it; one exception is missing (F3) |

No fatal and no major error. The open question itself (N051, N052(b) for 2 ≤ n ≤ d−2) is not touched, and the file says so.

## 2. Theorem 1 and the claim that the reflectionless identity determines the kernel

*Decay, (a).* For |z| ≤ |y|/e the terms (K(y)−K(z))·K(y−z) and |z|^{−s−1}(Φ(y−z)−Φ(y)) each contribute −K(y)·K(z)+O(|z|^{1−s}) (|y| = 1); the last coefficient α+β cancels them. Near the diagonal |K(y)−K(z)| ≤ C|y−z|. Correct. The diagonalization of [RSF, 4.2, 4.3] uses nothing else.

*(b).* Decomposition 𝖪_{α,β} = (α+β)𝖤 − (β/(s−1))𝖡: correct (linearity, 𝖡 = 𝖪_{s−1,−(s−1)}). [RSF, (4.5), (4.6)] are proved for all pairs, so the multiplier of 𝖡 vanishes at τ = 0 for l ≠ 1. For 𝖤: ε_l(t) = O(e^t) at −∞ because the leading term −c has degree 1 only, O(e^{−st}) at +∞; so Λ_l is analytic in −s < Re ζ < 1. The operator K(y)·∇ multiplies |y|^{1+ζ}Y_l by (1+ζ)|y|^{−s−1}; the relation between ∫𝔢(y,z)|z|^{−b}Y_l and Λ_l has no further factor (d−s−b = ζ). In the strip the poles of K_l are ζ = −1 for l = 0 (cancelled by 1+ζ) and ζ = 0 for l = 1 (excluded); ζ = −s and ζ = 1 lie on the boundary. So the continuation is correct, and b_l(0) = −(α+β)c_sκ_l with c_s = C_1/(π(s−1)) > 0. Signs: κ_0 < 0 from Γ(−½), κ_l > 0 for l ≥ 2.
*Own numerical check* (`code_audit_A/multiplier_zero.py`, a different program, graded quadrature of ∫β_l(t)dt): for (s,d) = (2,4), (3,7), (6,12), (5/2,3), (4,16), l = 0, 2, 3, 4 and four choices of (α,β) the direct values agree with −(α+β)c_sκ_l to all five digits.

*(c).* Correct: opposite signs of b_0(0), b_2(0) if α+β ≠ 0; b_1(0) > 0 for 𝖡 for all pairs excludes α < 0; for α > 0 it is [RSF, Theorem 1].

**Attack: does the identity determine the kernel?** What is true:
1. The family is the natural one. If one asks for a kernel 𝔟(y,z)+𝔟(z,y) built from a(y)·K(y−z), b(y)(Φ(y−z)−Φ(z)) and c(y)·K(z), then homogeneity and O(d)-invariance force a, c ∈ ℝK and b ∈ ℝ|·|^{−s−1} (the stabilizer of y in O(d) fixes only multiples of y). Dropping the invariance does not help: if a kernel of this form is nonnegative, so is its average over O(d), which is in the family.
2. The normalization by decay is not needed: γK(y)·K(z) is controlled by (F3) for every γ, but it changes only the part of degree 1. The conflict between l = 0 and l = 2 remains. So Theorem 1(c) covers the three-parameter family in this sense.
3. A consistency test of the remark "(ID) for the class": for a flat measure u = 0 on the plane, so the energy per scale of every 𝖪_{α,β} must vanish, that is Σ_{l≠1}κ_l‖σ_l‖² = 0 for the uniform measure σ on S^{n−1} ⊂ S^{d−1}, s = n. The partial sums over l < L tend to 0 like 1/L for (2,3), (2,4), (3,5), (4,8), (6,12) (`multiplier_zero.txt`). For large L the comparison in the remark needs h(log|y|)(u(y)−u(0)) as the main part of the inner integral, and one partial summation with (F3) for the linear terms; it is a sketch and is not used.
4. It is an explanation of a method, not a theorem that nothing else can work. The file says this (Section 7, item 2). On the sheets it must be worded accordingly (Section 6 below).

**(F1) Gap in the "Consequence", with repair (the repair is mine).** Section 0 and the consequence say that no form controlled at one point "is nonnegative" for pairs that are not good. Theorem 1(c) proves that some *real* density gives a negative value. But (POS) is used only for *nonnegative* measures, and a form can be nonnegative on these although some multiplier is negative. For integers n ≥ 2 the stronger statement is true:
> **Addition to Theorem 1.** Let s ≥ 2. If α+β ≠ 0, there is 0 ≤ ρ ∈ C_c^∞(ℝ^d∖{0}) with ∬𝖪_{α,β}ρρ < 0. So the form of 𝖪_{α,β} is nonnegative for all nonnegative ρ ∈ C_c^∞(ℝ^d∖{0}) if and only if α+β = 0, α ≥ 0, and α = 0 or (s,d) is good.

*Proof.* Let ρ_ε(y) = |y|^{s−d}w(y/|y|)χ(ε log|y|), 0 ≤ χ ∈ C_c^∞(ℝ), χ ≢ 0, 0 ≤ w ∈ C^∞(S^{d−1}), w even. As in [RSF, 4.8], ε∬𝖪_{α,β}ρ_ερ_ε → ‖χ̂‖²Σ_{l even}b_l(0)‖w_l‖² = −(α+β)c_s‖χ̂‖²Σ_{l even}κ_l‖w_l‖², w_l the component of degree l (the b_l are bounded, Σ‖w_l‖² < ∞). If α+β < 0, take w = 1: the limit is a positive multiple of κ_0 < 0. If α+β > 0, let w → δ_θ+δ_{−θ}: then ‖w_l‖² → 4N_l/|S^{d−1}| for even l, N_l ≍ l^{d−2} the dimension of the space of harmonics, while κ_l ≍ l^{s−d−1}; since Σl^{s−3} = ∞ for s ≥ 2, Σ_{l even}κ_l‖w_l‖² → +∞, and the limit is negative for a suitable w. If α+β = 0: for α < 0 take w = 1+δY_1 (only b_1(0) > 0 of 𝖡 survives at τ = 0); for α > 0 this is [RSF, Theorem 2(c), (d)]. ∎

With this addition the consequence is correct as it stands for all integers n ≥ 2. (For reflectionless measures themselves the sign is still unknown, as in [P, Section 8].)

**(F2)** Section 0, "**Question (1): no.**": the text that follows ("by the recorded arguments") is right, the bold answer alone is not. Write "Question (1): not by the recorded arguments."

## 3. Lemma A and Theorem 2: which class is preserved?

*Lemma A.* (i) Correct. (ii) The pairing can be computed on the cylinder {|w| < ϱ}: outside it f = 0 and |∫K(x−y)f dμ| ≤ C_f|x|^{−n−1}, which costs C/ϱ; inside, far along the line, only y ∈ supp f contributes and |t|^{−n} is integrable (n ≥ 2). Near the diagonal, after the integration in t, t', the absolute value is at most C|w−w'|^{2−n}+C|w−w'|, and ∫|w−w'|^{2−n}dν < ∞ because ν has dimension n−1. ∫_ℝ(ρ²+t²)^{−(n+1)/2}dt = c_nρ^{−n} gives the kernel w|w|^{−n}, which is the Riesz kernel of dimension n−1. The tail for ν is C/ϱ as well. So ν is reflectionless in the sense of [P, (1.2)] for (d−1,n−1), with constants c₀/2 and 2^{n/2}C₀/2. (iii) Correct; the difference of the two potentials has a constant gradient.
So the class is preserved exactly: 𝓡(d,n) goes to 𝓡(d−1,n−1), and "u constant on the support" goes to "u affine on the support". It is not claimed, and not needed, that the cross-section is conical (Section 6, item 4 of the file is right that the step cannot be repeated).

*Theorem 2.* Blow-ups of a conical μ at θ ≠ 0 are invariant along θ ([P, proof of Lemma 5.3]). u = 0 on Σ holds for all pairs ([P, Lemma 5.3]) and passes to the blow-up by locally uniform convergence and (F2). [P, Theorem 3(i)] is stated for good pairs with an *affine* minorant, for all constants c₀, C₀, and for dimension n−1 ≥ 2; this is what is used. Flat blow-ups at θ give regularity ([P, Lemma 2.3(i)]). The last step (S = ∅ implies flat) is correct.
*List of new pairs:* recomputed (`code_audit_A/pairs.py`, d ≤ 120, and by hand from the integer criterion): n = 4, d ≥ 16, and (5,13), (5,14), (5,15), (5,16), (6,12), (6,13), (8,13), (12,16); nothing else. For integer pairs equality in the criterion does not occur.

## 4. Theorem 3: boundary terms and regularity

There is no integration over the radius: everything is evaluated at |x| = 1, and the height s over ℝ^d plays the role of the radius (ũ(ρθ,s) = ρF(θ,s/ρ)). So there is no boundary term at the vertex. Checked:
- (4.1): [P, (3.1)] in ℝ^{d+1} for T_θ⊕ℝe_{d+1}; the component of X−y orthogonal to this space is (θ−y)_{T_θ^⊥}. The factor n+1 is right.
- (4.2): valid on a C² submanifold for a smooth function u_s; h is the trace of the second fundamental form. Sign tested on a circle.
- (4.3): ∂_ρ(ρF(θ,s/ρ)) = F−(s/ρ)F_s, second derivative s²ρ^{−3}F_ss. The metric of Σ_1 is C¹, so Δ_{Σ_1} in divergence form has continuous coefficients, F(·,s)|_{Σ_1} is C², and its Laplacian has integral 0 (Σ_1 is compact without boundary, because Σ∖{0} is a closed submanifold of ℝ^d∖{0}).
- The integrating factor: correct. s → 0: |F|, |sF_s| ≤ Λs because u = 0 on Σ. s → ∞: sF_s−F = −θ·∇_xũ(θ/s,1) is bounded and (1+s²)^{(1−n)/2} → 0. The curvature part converges absolutely (h bounded on Σ_1, ∫s(1+s²)^{−(n+1)/2}ds < ∞ for n ≥ 2), so the part with D ≥ 0 converges.
- (a): D is continuous in (θ,s), so D = 0 everywhere, Σ ⊂ T_θ, and (F5) applies. The density of μ does not enter, only u = 0 on Σ.
C² is used only for (4.2), (4.3) and for the boundedness of h. For C^{1} or C^{1,1/2}, which is what [P] gives, the theorem says nothing; the file states this.
*Own numerical check in codimension two* (`code_audit_A/cone_identity_curve.py`): n = 2, d = 4, cone over the curve (a cos φ, a sin φ, b cos 2φ, b sin 2φ), density 1+½cos 3φ, potential in closed form. General form of (4.5) (Remark 2, right side ∫_{Σ_1}u): 5.797830 / 5.797823, 19.844855 / 19.844838, 28.212902 / 28.212866, 21.165569 / 21.165505 for a = 0.95, 0.8, 0.5, 0.3. The curvature part has both signs (−3.73, −3.26, +2.78, +2.50).
*Test case:* two n-planes that meet only at 0 (n ≤ d/2) form a C^∞ minimal submanifold outside 0; the theorem says that no combination of the two measures is reflectionless, which is clear directly.

## 5. Proposition 4

(a) g = h'−h is Lipschitz with values in [0,1] and compact support, so [P, Proposition 5.1(i)] applies to it. The mixed term: pairs with log|y−x| ≤ b+1, log|z−x| ≥ b; by [P, (5.2)] the far pairs give ∬e^{−|t−t'|} over a corner, the comparable ones lie in a bounded number of scales. Bounded, uniformly in b, b'. F_x(b) → ∞ follows from [P, Lemma 5.4(ii), Theorem 3(ii)] and (F6). (b) Antisymmetry and an annulus of small measure: correct, C does not depend on b. (c) Correct: the part |y−x| < 1 costs C(1+|l|), the linear part is bounded by (F3).
*Remark.* (c) is more useful than the file says. It contains, for good pairs:
> **Corollary (from Proposition 4(c)).** If u(y) ≥ ℓ(y) − C(1+|y|)^{1−δ} on Σ for an affine function ℓ and some δ > 0, then μ is flat.

This improves [P, Theorem 3(i)] (δ = 1), and it does not follow from the descending curves of [P, Theorem 4(iii)], which concern constant ℓ. It deserves half a sentence on the sheet.

## 6. What deserves a place on the sheets N051, N052

- **Theorem 3(a) and Theorem 2:** yes, one sentence each, with a proof in two or three lines on N051; on N052 one sentence with a reference to N051.
- **Corollary of Proposition 4(c):** yes, as an extension of the second case of Theorem C(iv) on N051 (and C(iii) on N052).
- **Theorem 1:** at most one sentence under "What remains open" on N051, because a reader will ask why the larger range of N041 and N046 is not used. Not as a result.
- **Lemma A, (4.5) in general, the rest of Proposition 4, Section 6:** no; the reference to the target is enough.

**Accepted wording, N051** (under "What remains open", after the sentence on the remaining pairs):
```latex
For conical measures more is known. For all $2\le n<d$, a conical $\mu$ is flat if $G\setminus\{0\}$ is a minimal submanifold of class $C^2$.
If $n\ge3$, and $d\le12$ or $\min(n-1,d-n)\le3$ (for example $n=4$ and every $d$), then a conical $\mu$ that is not flat has $S=\{0\}$: a blow-up
at $x\in G\setminus\{0\}$ is the product of a line and a measure of the class for $(n-1,d-1)$ whose potential is affine on its support, so
Theorem~\ref{thm:C}(iv) applies to it. Whether conical measures are flat for the remaining pairs is open.
The quadratic forms that are known to be positive for more pairs (problem N041) contain terms that cancel only after integration over the base point.
At a fixed point the reflectionless condition controls a two-parameter family of kernels, and in this family only the positive multiples of the
kernel $B$ used here give a nonnegative form, and only for the pairs above.
```
"The pairs above" must include min(n,d−n) = 4, d ≤ 15 and min(n,d−n) = 5, d = 12, which the preceding sentence of the sheet names. In the second sentence d ≤ 12 is d−1 ≤ 11.
**Second case of Theorem C(iv) on N051 (C(iii) on N052):** "the potential $u$ of $\mu$ satisfies $u(y)\ge\ell(y)-C(1+|y|)^{1-\delta}$ on $G$ for an affine function $\ell$ and some $C,\delta>0$, in particular if it is bounded below on $G$ by an affine function".
**N052:** one sentence: "For conical measures and the remaining pairs there are partial results: flatness if $G\setminus\{0\}$ is a $C^2$ minimal submanifold, and $S=\{0\}$ for $n=4$ and some other pairs (problem N051)."
`our_status` of both problems: no change (the head line "if μ is conical" for the good pairs stays true).

**Not accepted:** the sentence of Section 8 of the file "The method … works only for the kernel of the quadratic form used above; the larger range of positive three-point forms (sheet N041) does not help here" (it says more than Theorem 1 proves).

## 7. Required fixes (all minor)

- **F1** Add the statement for nonnegative densities (Section 2 above) to Theorem 1, or write "nonnegative for all real densities" in Section 0 and in the consequence.
- **F2** Section 0: "Question (1): not by the recorded arguments."
- **F3** Table of Section 1, third row from the bottom: [P, Theorem 5(iii)] uses [P, Theorem 3(i)] with an affine function that is not constant ([P, Section 8] names this exception).
- **F4** The values quoted in the *Check* after Theorem 1 ((26.3, −5.26), …) are 2πb_l(0), not b_l(0).
- **F5** The file is a draft: fill in Section 9, write `MAIN_READY.txt` with the md5 of the frozen version, replace the sheet text by the wording above.

## 8. Novelty

- Theorem 3(a): new as far as I can tell. The idea (Laplacian on Σ of the potential at height s, trace over T⊕ℝe_{d+1}) is that of [P, Theorem 1, Step 1], which in another form is an identity of Engelstein and Guillén-Mola for uniform measures; the integration over the link is new.
- Theorem 2: Federer's dimension reduction combined with [P, Theorem 3(i)]; routine once the potential is known to be constant, but the statement is new as far as I can tell.
- Theorem 1: a computation with the classical formula for Riesz potentials of |z|^{−b}Y_l; new as a statement about this family, of interest only for the method.
- Searches 08:20 PT (arXiv: reflectionless measures; Riesz transform with cone, minimal cone, mean curvature; David–Semmes; nothing on conical reflectionless measures of codimension ≥ 2; Chen–Liu–Liu, arXiv:2609.32179, treats graphs and compact perturbations of planes).
