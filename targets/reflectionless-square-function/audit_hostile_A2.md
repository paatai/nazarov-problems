Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (reflectionless measures of non-integer dimension: planarity at small scales, endpoint of the growth theorem; N052(a), N055)

**Object:** `constructor_A2.md`, md5 ebcc6b8b38eeb5d1f73425a7f20267aa; `blind_statements_A2.md`, md5 da8c18580e30a138db6b29bd641a7def. Frozen at 05:23 PT; the frozen files are identical to the ones that I read from 04:52 PT on. Also read: `errata_A2.md`, md5 269473946f2b0de7ddc70cdae18f4ba1. First version 05:12 PT; final version 05:23 PT, 22 December 2026.
`constructor_A3.md` is not part of this audit.
No blind reconstruction of part 2 was opened. [A] is `constructor_A.md`; I audited it before (`audit_hostile_B.md`). k = ceil(s), κ_c = 2(k-s), g = 2k/3. (P): s <= 3, or s >= d-3, or d <= 11.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas A, B, C for k-planes, 2 <= k <= d-1 (Section 2) | **VALID**; the list of changes is complete |
| Theorem A2.1: ∫∫ δ_ν(x,r)^2 (dr/r) dν <= C R^{-2(k-s)} μ(B(0,2R)), and δ_μ(x,r) -> 0 for μ-a.e. x, under (P) | **VALID** |
| Theorem A2.2: limsup R^{-2k/3} μ(B(0,R)) = infinity for every nice reflectionless μ != 0, under (P) | **VALID**; a shorter second proof is in Section 4 |
| Section 4 of the file (notes) | not audited as a proof; correctly marked; must not be recorded as a result |

No gap and no wrong formula was found. The eleven points of `errata_A2.md` are correct; they concern wording and precision, and none changes an argument. Both theorems depend on [A], Sections 3–7, which passed two hostile audits and a blind reconstruction.

## 2. Theorem A2.1: is every lemma really proved for k-planes?

I read [A, B.0–B.3] again line by line and marked every place where the dimension 2, the weight 8 or a number derived from them occurs. The list in Section 2 contains all of them. Each new exponent was derived again (also symbolically, `code_audit_A2/exponents.py`).

| Place in [A, 7B] | New form for k-planes | Check |
|---|---|---|
| (B.1), normalization r^{-k} | θ_ν^2 r^{-κ} = D_ν^2 r^{2τ}, κ = κ_c-2τ | right |
| (e1), weight M = 2k+6 | factor 2^{-(k+6)j} | right; -M+k = -(k+6) |
| (e2)–(e4) | H^k on L is invariant under dilations; angles between k-planes are seen by y'_j y''_i times a cut-off | right for every k |
| (e5) | tail C r^{s-k} T^{s-M} | right |
| Lemma A | heat kernel (4πt)^{-k/2}e^{-|v|^2/4t}; both plane integrals of k_t are <= 0 and vanish on L; k_t = t^{-k}k_1(·/√t) | right; C depends only on d and the loss is 1/τ |
| Lemma B, Step 1 | no dimension: the covering argument (5.2) uses only d, and 2τ <= 1/4 < 1/2 | right |
| Step 2 | η_0 = n^{-k-3}, ν_n(B(0,T)) <= CT^{k+1/4}; so n^{k+1/4-k-3} = n^{-11/4} | right |
| Step 3 | mass a at a point gives a^2 2^{ki}, against 2^{i/4}; rigidity with σ = k; the limit plane contains 0 because the terms at x itself are kept | right |
| Step 4 (a) | if w != 0 the plane L-w is not a cone about 0, so some Ψ_i(w/t) != 0 | right for every k |
| Step 4 (b) | m_i = |S^{k-1}| ∫φt^{k-2}dt · e; one needs ∫φt^{k-1}dt = 0 and ∫φt^{k-2}dt != 0 | right |
| Step 4 (d), density ϱ | degree 0: spherical means, so harmonic; degree 1: first coefficient constant in r, so 0; hence ϱ constant | right |
| Step 4 (d), height h | degree 1: M(y',r)-h(y') = C r, so C = 0 and h harmonic; (u.e)H_2(u') is harmonic of degree 3 because e is orthogonal to L; second coefficient = C r, so 0; hence h affine; h(0) = 0 from the centre | right; harmonic quadratic forms exist since k >= 2 |
| Step 5 (a) | tails T^{k+2-M+1/4} = T^{-k-15/4}; second moment T^{-M+k+11/4} = T^{-k-13/4}; far part δ_n^{4(k+15/4)} | right; the strongest condition in the whole proof is M > k+11/4, so M = 2k+6 is enough |
| Step 5 (c) | one ball costs t^{k+2}, its mass is ≈ t^k, the average is at most (t^{-1/4}+1+1/t)δ_n; result t·δ_n | right |
| Lemma C | s+κ_c = 2k-s < k+1 <= d; (NI) on [0,κ] since s+κ/2 = k-τ. At κ_c itself (NI) fails, and it is not used there (errata, point 1); (P) does not depend on κ; κ' > 2κ_c-2 exists since κ_c < 2 | right |

*Passage to the theorem.* Fatou for τ -> 0. For the pointwise statement the difference of μ^{x,r} and ν^{x,r} is O(r^{M-k}), and it is multiplied by N_ν = O(r^{s-k}); the product is O(r^{s+6}). Right.

*Own tests.* `lemmaA_k.py`: identity, signs and the formulas for the plane integrals for (k,d) = (2,3), (3,4), (3,5), (4,5), (4,6). `kernel_k.py`: on polynomials of degree <= 4 the first variations with harmonics of degree <= 3 vanish exactly for {ϱ constant} + {h affine}, for k = 2, 3, 4. With degree <= 2 the kernel is {ϱ constant} + {h harmonic}. So degree 3 is needed and sufficient for every k, as in the proof.

## 3. Theorem A2.2: the endpoint

- *Range.* g < s holds: for k = 2 because s > 4/3, for k >= 3 because 2k/3 <= k-1 < s. For s <= 4/3 the theorem is contained in [A]. 3g-2s = κ_c.
- *3.0.* [A, 4.5 (ii)] is homogeneous of degree 3 in C_1: C_1^2 from the densities and C_1 from the mass m. C_1 >= 1 is never used. [A, Lemma 6.1] needs only 𝔅 > 0. Right. This is the point on which (b) below depends.
- *3.1, Step 1.* Proposition 6.3(b) of [A] with κ'; the iteration converges since κ_c-κ' < s+1; the term with h_{κ'}(4^J R) tends to 0 by 6.3(a). Right.
- *3.1, Step 2.* The weights: r^{1-κ} = r^{-κ'/2} r^{b/2} with b = 2-2κ+κ' in a compact subinterval of (0,2), so the constants in Hardy's inequalities do not depend on τ. The three ranges of t give the same power R^{κ_c+b}. Result C_1^3 R^{2τ}. Right. All constants are uniform for κ -> κ_c.
- *3.2 (a), (b).* δ is homogeneous of degree 1 in the measure, and δ_{μ_0}(x,r) = R_0^{k-s} δ_μ(R_0x,R_0r). Both sides scale with the exponent 2k-3s. So only the limit of M(R_0) enters: ∫∫δ_μ^2(dr/r)dμ <= C M_*^3. **This is where "limsup finite" is enough; no o(1) is used.** Right.
- *3.2 (c).* For the rescaled measures λ_j the integral over B(0,A)×[1/A,A] is a tail of a convergent integral, because 2(k-g)-g = 0. The bounds λ_j(B(0,t)) <= M(R_jt)t^g give uniform tails, since g < k < M. The limit is c·H^k on a plane that meets the closed unit ball, and it grows at most like t^{2k/3}; so c = 0, although λ(closed B(0,1)) >= M_* > 0. Right.
- *3.2 (d).* Then δ_μ = 0, and μ is a multiple of H^k on a k-plane, which is not nice for s < k. Right.

*Hidden assumptions.* None. Atoms are excluded because μ is nice; λ may have no lower bound and no upper bound of order s at small scales, and none is used.

## 4. A shorter proof of Theorem A2.2 (mine; it does not use Section 2)

Let Φ in C_c^∞(0,∞), Φ >= 0, Φ = 1 on [1,2], ψ(u) = kΦ(|u|)+|u|Φ'(|u|), and
F_r(x) = r^{-k}∫Φ(|y-x|/r)dμ(y), U_r(x) = r^{-k}∫ψ((y-x)/r)dμ(y). Then r∂_rF_r = -U_r, and ∫(kΦ+tΦ')t^{k-1}dt = ∫(t^kΦ)'dt = 0.
1. *∫∫_0^∞|U_r|^2(dr/r)dμ <= C M_*^3.* Change ψ by a multiple of a fixed function, so that the moment condition holds for σ = k-τ. By [A, (3.8), 4.1(a), Lemma 6.2] and Step 2 of 3.1, the square function of χ_Rμ with the weight r^{2τ} is at most C C_1^3 R^{2τ}. Let τ -> 0, then R -> ∞ (Fatou), and scale as in 3.2(b).
2. F_r(x) -> 0 as r -> ∞, because μ is nice and s < k. So F_q(x) <= ∫_q^∞|U_r(x)|dr/r. As μ has no atoms, ρ^{-k}μ(B(x,ρ)) <= C∫_0^{2ρ}(q/ρ)^kF_q(x)dq/q. By the Cauchy–Schwarz inequality, for 0 < 2a < k,

       (ρ^{-k}μ(B(x,ρ)))^2 <= C_a ∫_0^∞ min{(r/ρ)^k,(r/ρ)^{2a}} |U_r(x)|^2 dr/r.

3. *M_* = 0.* Let m(R) = μ(B(0,R)), 0 < a < k-g = k/3 and A >= 1. For |x| < R the ball B(x,2R) contains B(0,R). Integrate the inequality for ρ = 2R over B(0,R):

       R^{-2k}m(R)^3 <= C{ A^{-k}M_*^3 + A^{2a}∫∫_{r>=R/A}|U_r|^2(dr/r)dμ + A^{-2(k/3-a)}M(R)^3 },

   where the last term comes from r > AR, with |U_r(x)| <= C M(R) r^{g-k} and 3g = 2k. The left side is (R^{-g}m(R))^3. Let R -> ∞ along a sequence on which it tends to M_*^3; the middle term tends to 0. So M_*^3 <= C(A^{-k}+A^{-2(k/3-a)})M_*^3 for all A >= 1, and M_* = 0.
4. By 1, U_r(x) = 0 for μ-a.e. x and all r. So F_r(x) does not depend on r; it tends to 0, so it is 0, and μ(R^d minus {x}) = 0. Hence μ = 0. QED

So Theorem A2.2 needs only the square functions, not the distance to planes. For s = 4/3 this is the argument of `blind_reconstruction_A.md`, 10.2. The inequality in 2 was also tested numerically (`short_proof_check.py`). For the sheet I recommend this proof.

## 5. Section 4 of the file (notes)

The title says "not proofs", and the items are marked. This has to stay so.
- 4.1, second variation: I checked the symbols. The tangential parts have symbols of size |η|^{s-2} and |η|^{s'-2} with the same sign, the normal parts |η|^{s-1} and |η|^{s'-1}; so the powers |η|^{κ-κ_c} and |η|^{κ-κ_c+2} are right. It is a formal computation and proves nothing about (RP).
- 4.1, half-plane example: K_p*x^{-(3-s)/2} = 0 for x > 0 is right (Beta integral). It shows only that vanishing principal values are not enough.
- 4.2 (integer s) is an expectation, not a statement. 4.4 (N053) mentions a second proof of a vertex condition; it is not written out and was not audited.

## 6. Known results and novelty

- *Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), arXiv:1612.04754.* Theorem 3.2: for integer n and every measure with finite n-density, the sum of β_μ(Q)^2D_μ(Q)^2μ(Q) is at most a constant times the sum of the square functions with the kernel uφ(|u|), φ = 1 near 0. Theorem 3.1: for non-integer s the same with D_μ(Q)^2. Lemma B is an analogue of Theorem 3.2 with n = k. It does not follow from it: here only square functions with vanishing moment ∫φt^{k-1}dt = 0 are available, in all degrees, and δ_ν also controls the density along the plane. **This credit is missing.**
- *Coefficients of the type of δ_ν* (distance to multiples of H^k on planes, by duality with smooth functions) go back to Tolsa's α-coefficients. One sentence is enough.
- *Jaye–Nazarov 2018* (compactness of reflectionless measures) is used only through [A]. *Eiderman–Nazarov–Volberg* and *Mayboroda–Volberg, arXiv:0906.2666* (finite square functions imply integer dimension, for measures of finite H^s type) do not contain a statement on ceil(s)-planes at small scales.
- Searched on 22 December 2026 (arXiv: square functions with planes, β-numbers, Reifenberg conditions for measures, tangent measures with Riesz transforms, non-integer Riesz transforms, reflectionless): no overlap.

Point 11 of the errata mentions the normalization r^{-s} only; Theorem 3.2 for integer n has to be added.

**Theorems A2.1 and A2.2: NEW AS FAR AS WE CAN TELL.** A2.2 improves Theorem 2(b) of part 1 only at the endpoint exponent. A2.1 for k = 2 is Theorem 5(b) of part 1.

## 7. Fixes (wording and credit; no argument changes)

- **F1.** Title: "for all non-integer s" is too much. Say "for non-integer s with s <= 3, or s >= d-3, or d <= 11".
- **F2.** Credit Jaye–Nazarov–Tolsa, Theorem 3.2, and Tolsa's α-coefficients at Lemma B (Section 6 above).
- **F3.** Statement of Theorem A2.2, last sentence: "for every μ != 0" should be "for every nice reflectionless μ != 0".
- **F4.** (Errata, points 5 and 6.) The multiple of H^k in Theorem A2.1 may tend to 0; at such points the last sentence says nothing about the shape of μ. For k = 2 and s < 4/3+η_d both theorems are empty. The sheets must say this.
- **F5.** Sheet texts, Section 5: the label "claimed, audit pending" goes away after the checks; no symbols without definition in the text (δ_ν has to be defined or left out). With the proof of Section 4 above δ_ν is not needed on the sheet N055.

## 8. Accepted wording for the sheets

> **N055.** In part (b) of the theorem replace "for every g < 2k/3" by "for every g <= 2k/3". So limsup_{R->∞} R^{-2k/3} μ(B(0,R)) = ∞ for every nonzero nice reflectionless measure for the s-Riesz transform, s in (1,d-1) not an integer, k = ceil(s), if s <= 3, or s >= d-3, or d <= 11.
>
> **N052, after Theorem II.** Let s, k and μ be as in Theorem II, with μ(B(x,r)) <= r^s. Then for μ-almost every x the distance between r^{-k}μ(x+r·) and the set of all multiples of H^k on k-planes through 0 tends to 0 as r -> 0 (the multiple may tend to 0 as well). Here the distance is measured with C^2 functions f that satisfy |∂^αf(y)| <= (1+|y|)^{-2k-6} for |α| <= 2.

Both problems stay partial. Question 10.4 of Jaye and Nazarov is not affected by the endpoint: it asks for all large R.
