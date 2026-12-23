Curated by Paata Ivanisvili

# Hostile audit A of `busemann-petty-5-r3/constructor_A.md` (N112, solutions of h_K(u)|K∩u^⊥| = C in ℝ³)

Audited file: `constructor_A.md`, md5 2fd9d770433d27508d1224dfbc47c053. Start 12:14 PT, 22 December 2026. Read: `constructor_A.md`, `blind_statements_A.md` (named in the task), `NOTE.md`, `code_A/`. Not opened: `blind_hints_A.md`, `SKETCH.md`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem A** (F_K ≤ 3/2 ⟹ ellipsoid) | **VALID** | new as far as I can tell |
| **Theorem B** (B1), (B2), (B3) | **VALID**; credit of Lemma 2 to be corrected (fix 3) | (B1) new as far as I can tell; its main tool, Lemma 2, is known. (B2), (B3) improve constants on the sheet |
| **Theorem C** (finite symmetry group, order ≤ N₀) | **VALID**, given its two inputs | new as far as I can tell; a short compactness argument |
| **Proposition D** | **VALID WITH FIXES**: the equality case of (D1) is wrong as printed, and one reason is incomplete (fixes 1, 2) | inclusions in (D1), (D3): new as far as I can tell. The volume inequality in (D1), and (D2), are weaker than known facts (fix 4) |

No fatal error. Problem 5 in ℝ³ stays open, and the report says so.

## 2. Required fixes

1. **(D1), equality.** *Printed:* "In the case of equality |K°∩u^⊥| = |K°|u^⊥| for all u; then K° is an ellipsoid." This condition is false for ellipsoids that are not balls. Example: half-axes 1, 2, 3 and u = (1,1,1)/√3 give |K∩u^⊥| = 8.7256 and |K|u^⊥| = 12.6966. Equality in the chain says only that the radial functions satisfy ρ_{I(K°)} = ρ_{ΠK°} = (π²/C)ρ_K. *Replace by:* "In the case of equality I(K°) = ΠK° = (π²/C)K, and K° is an ellipsoid by Martini's theorem." A shorter way, without Martini's theorem (my repair): ΠK° = (π²/C)K means |K°|u^⊥| = π²/|K∩u^⊥| for all u, that is, equality in the planar Blaschke–Santaló inequality for every K∩u^⊥. So all central sections of K are ellipses, and K is an ellipsoid.
2. **(D1), first inclusion.** *Printed:* "IK° ⊂ ΠK° holds for every symmetric convex body (sections are contained in projections)." The reason in brackets gives only ρ_{IK°}(u) ≤ h_{ΠK°}(u). The proof needs ρ_{IK°} ≤ ρ_{ΠK°}. *Add:* for all u, v ∈ S² the projection of K°∩u^⊥ to v^⊥ has the area |K°∩u^⊥||⟨u,v⟩| and lies in K°|v^⊥; so ⟨ρ_{IK°}(u)u,v⟩ ≤ h_{ΠK°}(v) for all v. (Petty 1952; Martini 1989.)
3. **Credit of Lemma 2.** The statement, for all isotropic probability measures on ℝⁿ and with the cases of equality, is Lemma 5 (a) of B. Bukh and C. Cox, *Nearly orthogonal vectors and small antipodal spherical codes*, Israel J. Math. 238 (2020), 359–388 (arXiv:1803.02949; their corrigendum of 2026 concerns only the complex case). For unit vectors the estimate, with the same polynomial, is already in König and Tomczak-Jaegermann, J. Funct. Anal. 119 (1994), 253–280, (4.3)–(4.6). König, Lewis and Lin (1983) have only the number, for superspaces of dimension n(n+1)/2 (Remark (i) after Theorem 1.1 in the paper of 1994). *Do not cite Theorem 1.1 of the paper of 1994 as the source:* its proof uses Proposition 3.1, which is false (Chalmers and Lewicki, Studia Math. 200 (2010), 103–129); a complete proof was given by Deręgowska and Lewandowska, J. Funct. Anal. 285 (2023), 109950, with the lemma of Bukh and Cox. Lemma 2 is not affected, since the report proves it completely. To be changed: the heading of Lemma 2, the last item of Section 7 ("the upper bound for projection constants"), and the sheet text ("the bound of König, Lewis and Lin").
4. **Novelty of (D1), (D2).** By Busemann's intersection inequality and IK = CK°, every solution satisfies C³|K°| ≤ (3π²/4)|K|². With C ≥ ¾|K| this gives C²|K°| ≤ π²|K|·(¾|K|/C) ≤ π²|K|. So the volume inequality in (D1) is weaker than what follows from the two facts already used in item (x)(d) of the sheet, and (D2) holds in the stronger form: the mean of F_K is at least 4C/(3|K|). The printed proof of (D1) has the merit that it does not use Fei's inequality. "NEW" should be claimed only for the inclusion ΠK° ⊂ (π²/C)K and for (D3).
5. **Missing hypothesis.** (D2), and the sentence after the claims ("So for a solution that is not an ellipsoid F_K has a mean ≥ 1 and an essential supremum > 3/2"), need "if S_K is absolutely continuous".
6. **Sheet.** The number (xi) is already in use on the sheet (volume product near ellipsoids); the new item must be (xii). In (b) "for a C² boundary this means that" should be "for a C² boundary it is enough that". Accepted text: Section 6.
7. *(Reference.)* In arXiv:2101.08384 the local theorem is an unnumbered "Theorem"; the hypotheses are as quoted (n ≥ 3, closeness in the Banach–Mazur distance, no smoothness).

## 3. What was checked

### 3.1. Theorem A
*Lemma 1.* At almost every w both h and ρ are differentiable. x = ∇h(w) ∈ K, ξ = ∇‖w‖_K ∈ K°, both at the **same** w; ⟨x,ξ⟩ ≤ 1 gives ⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) ≥ 0. ∇X = −ch^{−2}∇h and ∇Y = 2ρ∇ρ, so the sign is right. Test: 20 000 points on polytopes, minimum of the difference −5·10^{−16}.
*Degree 2.* Isotropic position means that (ρ⁵)₂ = 0, so Y₂ = (Y−bρ⁵)₂ for every b. d(Y−bY^{5/2})/dY = 1−(5b/2)ρ³, and ρ³ varies by the factor ω³ at most; the optimal b gives η = (ω³−1)/(ω³+1). (3.1) and (3.2) follow; k(k+1) ≥ 20 for even k ≥ 4.
*Spectral step.* X and Y are Lipschitz, so the series for ‖∇X‖², E⟨∇X,∇Y⟩, ‖∇Y‖² are legitimate. λ_k = P_k(0) ∈ [−5/16,3/8] for even k ≥ 4 (exactly checked up to k = 398; |λ_k| decreases). (λ−3/8)(λ+5/16) = λ²−λ/16−15/128, and the excess at λ₂ = −1/2 is 21/128. The coefficient 1/16 of E⟨∇X,∇Y⟩ ≤ 0 is positive, as it must be.
*Change of variables (3.3).* dw = hρ^{−3}dℋ² on ∂K. S_K is the image of ℋ² under the normal map; the normals with more than one boundary point form a set of measure 0, hence of S_K-measure 0. So ∫g(x)dℋ² = ∫g(x(u))f_K(u)du. |∇Y|² = 4ρ⁴t², |∇X| = ct/h, sec α = |x|/h ≤ ω. All right. Test with the gauge N⁴ = Σx_i⁴+½|x|⁴ (ratio 1.156): both sides 0.11017336 after refinement of the grid.
*Constants (rational arithmetic, own program).* η² = 0.129132, θ = 0.124175, 4ωθ·(3/2) = 0.957388 < 1.
*Non-smooth S_K.* If S_K has a singular part, the first line of 3.3 has a further non-negative term, and the proof breaks down. The theorem excludes this case explicitly. The hypothesis can be written without mentioning a density: S_K ≤ (3/2)(C/π)²h_K^{−4}du as measures.
*Robustness (mine).* Theorem A does not depend on Theorem B: with the factor 1.3 of item (x)(c), which is already verified, the final constant is 0.97374 < 1.
*Invariance.* A_{TK}(ξ) = |det T|A_K(T^tξ), h_{TK}(ξ) = h_K(T^tξ), and f_Kh_K⁴ is the quotient of the cone measures of K and K°; so F_K is invariant. For ellipsoids F_K = 1. For a C² boundary with the stated lower bound κ > 0, so f_K = 1/κ exists.

### 3.2. Theorem B
*Polynomial (symbolically, for all n).* The coefficients of t and t³ vanish; p₀ = (2+(n−1)√(n+2))/(n(n+1)); −a₄ > 0 gives p ≥ |t| and p₄ < 0; g₂ = 2/3, g₃ = (1+√5)/4. Equality ∬|⟨u,v⟩| = p₀ is attained for n = 2, 3, 7 by equiangular lines.
*(2.1).* The linear image with isotropic S_K exists for every convex body (Petty, Proc. Amer. Math. Soc. 12 (1961), 824–828), and min_uh_KA_K/|K| is invariant. Each inequality has the right direction. The argument even bounds min_uh_K(u)|K|u^⊥| in this position. n = 2: for the regular hexagon h_KA_K is constant (= √3), so equality holds.
*(B2).* Equality forces |⟨u,v⟩| ∈ {1,1/√5} on supp S_K × supp S_K, hence a finite support, and polytopes are not solutions for n ≥ 3 (sheet, item (i); Campi 1999, Zhang 1999). The lower bound is Fei's inequality (credited; the deposit is unrefereed). I went through the second, independent proof in `busemann-petty-5-reductions/blind_reconstruction_A.md`, Section 6, (6.1)–(6.6), line by line: the derivatives (a)–(c), the divergence (6.2), the coefficients c_j, the square (6.5). It is correct. So C ≥ ¾|K| does not depend on the deposit.
*(B1) is strict for every K ⊂ ℝ³ (my remark).* Equality in Lemma 2 forces six equiangular lines with equal masses (Bukh and Cox, Lemma 5 (a)), so S_K, and by Minkowski's uniqueness theorem K, would be that of a regular dodecahedron. But equality in (2.1) also needs |K∩u^⊥| = |K|u^⊥| at the normals of the faces, which is false for the dodecahedron (its minimum is 0.7318|K|, `code_A/check_bounds.txt`).
*(B3).* I derived the two extremal profiles again (1−τt, and the truncated one); N and D are as printed. 1.649D−N has its first zero at 0.449717 > τ₁ = 0.449237, and (N/D)^{1/2} = 1.28399 at τ₁.
*Literature.* In Minkowski geometry the quantity in (B1) is, up to the factor κ_n/κ_{n−1}, the inner radius of the unit ball with respect to its isoperimetrix for Busemann's measure. Martini and Mustafaev (Colloq. Math. 123 (2011), Theorem 4; repeated in Colloq. Math. 127 (2012)) state the sharp bound 1 for it, which would be stronger than (B1). For d = 3 this is false by item (ix) of the sheet. I found no correct upper bound of this kind. The quotation from Martini, Mustafaev and Zarbaliev is right (Section 1; they assume d ≥ 3). Lutwak's inequality (J. Math. Anal. Appl. 176 (1993), 148–155) is min_uh_K(u)|K∩u^⊥| ≤ κ_nκ_{n−1}/|K°|; the report describes it correctly.

### 3.3. Theorem C
G(K) preserves |K| and the inertia form, so in isotropic position it is a closed subgroup of O(3). If it is infinite, its identity component contains all rotations about an axis; with K = −K the body is invariant under O(2)×O(1), and item (viii) applies. −I ∈ G(K), so |G∩SO(3)| = |G|/2, and a rotation of order at least |G|/4 exists if |G| > 120. The solutions in isotropic position with volume 1 lie between two fixed balls, h and A_K depend continuously on K in the Hausdorff metric, so limits are solutions; the limit of the K_j is invariant under all rotations about e₃. It is a ball, and the local theorem applies to K_j in the Banach–Mazur distance. The argument is complete. John's position could replace (B3). N₀ is not effective, and the report does not claim that it is.
*Inputs.* Item (viii): I went through its proof for n = 3 (`busemann-petty-8-revolution/blind_reconstruction_A.md`, Theorem B with p = 2, q = 1) step by step. It is complete and uses no regularity. The local theorem (Adv. Math. 390 (2021), 107920): I compared the statement with the paper; I did not check its proof.

### 3.4. Proposition D
See fixes 1, 2, 4, 5. The rest is right: K°|u^⊥ is the polar of K∩u^⊥; the self-adjointness is used with the exponent 2 = n−1 on both sides; ∫h_KdS_K = 3|K|. (D3) is (2.1) with C ≥ ¾|K|.

## 4. Programs
`code_audit_A/`: `exact.py` (all constants, symbolic and rational), `bodies.py` (Lemma 1, isotropic measures, (B1) for n = 2, 4, (D1), Fei's inequality), `smooth.py`, `refine.py` (Section 3 of the report on smooth bodies). The three programs `check_*.py` in `code_A/` reproduce their saved outputs exactly (run in a copy).

## 5. Remarks, no action needed
- Section 6 of the report says "min hA_K/|K| is at most 0.7502"; the largest value in `code_A/check_bounds.txt` is 0.75000 (rhombic dodecahedron). Not used.
- The remark after 3.4 is right: caps cut off from a ball give the ratio 3 (β⁴/8 against β⁴/24), and solutions need at least 2.01.

## 6. Wording that I accept for the sheet
```latex
\item[(xii)] \emph{Dimension three: curvature, constant, symmetries.} Let $K\subset\R^3$ satisfy (1). (a) $\frac34|K|\le C<\frac{1+\sqrt5}4|K|$, and there is an ellipsoid with $\mathcal E\subset K\subset1.285\,\mathcal E$; this improves the upper bounds in (x)\,(c), (d). For every origin-symmetric convex body $K\subset\R^n$, $n\ge2$, one has $\min_uh_K(u)|K\cap u^\perp|\le\frac{2+(n-1)\sqrt{n+2}}{2(n+1)}|K|$: the section is contained in the projection to $u^\perp$; integrate against the surface area measure in the position of smallest surface area, and apply the sharp bound for $\iint|\langle u,v\rangle|$ of isotropic measures \cite[Lemma 5]{BC20}. So the largest value of $\min_uh_K(u)|K\cap u^\perp|/|K|$ in $\R^3$, see (ix), lies between $0.75019$ and $0.80902$. (b) If the surface area measure of $K$ has a density $f_K$ and $f_Kh_K^4\le\frac32(C/\pi)^2$, then $K$ is an ellipsoid; for a $C^2$ boundary it is enough that the Gauss curvature is at least $\frac23(\pi/C)^2\langle x,\nu(x)\rangle^4$, that is, $\frac23$ of the value for ellipsoids. (c) If $K$ is not an ellipsoid, the group of linear maps $T$ with $TK=K$ is finite, and its order is at most an absolute constant (compactness, item (viii) and the local theorem \cite{ANRY21}).
```

followed by the short proof of (b) in Section 9 of the report, which is correct as printed. Status of the problem: unchanged, open in ℝ³. The paragraph "Still open" of the sheet should mention the new interval for the maximin problem. (D1)–(D3) need not go on the sheet; if they do, with fixes 1, 2, 4, 5.
