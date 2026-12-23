Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N112, additions D and E)

**Target:** `targets/busemann-petty-5-reductions/constructor_A2.md`, md5 dabb4612d7c3d35a241fcabe4fb2ce44. It rests on (A1)–(A3), (B2) of `constructor_A.md`, see `audit_hostile_A.md`.
**Time:** 22 December 2026, 00:19 PT to 00:24 PT. No `blind_*` file of the target was opened before this report was finished.
**Own programs:** `code_audit_A/d1_exact.py`, `d_geometry.py`, `e_check.py` (outputs `.txt`).

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **D** (D1), (D2), (D3), n ≥ 3 | **VALID** (remarks m2, m3) | New as far as I can tell; short |
| **E**, all n, constant √6 | **VALID WITH FIXES** (credit S1, remark m1) | **KNOWN in substance:** Hensley 1980 with exactly this constant, plus one line |
| **E**, n = 3, constant 1.3 | **VALID** | New as far as I can tell. Uses (B2), not Fei's inequality |

I found no mathematical error. The problem N112 stays open.

## 2. Findings

**S1 (credit). The first half of E is Hensley's theorem.** D. Hensley, Proc. Amer. Math. Soc. 79 (1980), 619–625, Theorem 1' with J = 1: for a symmetric convex body of volume 1 with covariance V²·Id, C₁(1)/V ≤ |K∩u^⊥| ≤ C₂(1)/V with C₁(1) = 3^{−1/2}π^{−1/2}Γ(3/2) = 1/√12 and C₂(1) = 1/√2 (checked in the text of the paper). So for *every* symmetric convex body IK lies between an ellipsoid and its √6-fold. This is quoted as a known theorem ("Hensley and Borell") in Koldobsky–Paouris–Zymonopoulou, arXiv:1105.2629, Introduction, and in Alfonseca–Kim, Canad. J. Math. 67 (2015), Introduction. For a solution K° = C^{−1}IK, and polarity gives the claim. The proof in the target is correct; the sheet must give the credit.

**m1. John's theorem.** For n ≤ 6 the constant √6 is not better than √n, which John's theorem gives for every symmetric convex body. So the first half of E has content only for n ≥ 7. For n = 3 the second half has content (1.3 < √3 = 1.73).
Optional improvement (mine, not needed): f_u^{1/(n−1)} is concave, so one can compare with the double-cone density f(0)(1−2f(0)|s|/n)₊^{n−1} instead of the exponential one. This gives f(0)²∫s²f ≤ n²/(2(n+1)(n+2)) and the constant (6n²/((n+1)(n+2)))^{1/2}, which is smaller than √6 and than √n for all n ≥ 3.

**m2. (D1) contains the same information as (A2).** By homogeneity (D1) is one scalar identity I₁ = nI₂ for each M, namely (A2) contracted with M. So it also holds for the cube, where ψ ≠ 0 (exact: I₁ = 288, I₂ = 96 for M = Id). The new content of D is the criterion (D2), (D3).

**m3. Wording for the sheet.** "Strictly subharmonic" must be defined as in (D2). The hypothesis C^{1,1} must be part of the pinching criterion. (In (D2) it is enough that μ_M ≥ 0 and that its support is ℝⁿ: then ψ = 0 on the support.)

**m4.** The time in the header, 00:25 PT, is later than the file itself (00:11 PT, see `MAIN_READY_A2.txt`).

## 3. Check of D

- *(1.1).* F'(p) is continuous and ∇p is of bounded variation, so the product rule has no jump term. The three limits in the mollification argument are correct.
- *1.2.* Δ_Mp(tE) = t^{n−1}Δ_Mp(E), so the images are I₁r^{n−1}dr and I₂r^ndr. The signed case follows from the uniqueness of the Jordan decomposition.
- *1.3.* F ∈ C_c^∞((0,∞)) is admissible in (A2). Both integrations by parts are justified (F(p) and ψ are locally Lipschitz, their second derivatives are measures). I₁∫F'r^{n−1} + I₂∫F''r^n = (I₁−nI₂)∫F'r^{n−1}, and the last integral is not 0 for F ≥ 0, F ≢ 0.
- *1.4.* (1−n)(−n) = n(n−1). The two terms cancel exactly by I₁ = nI₂.
- *1.5.* Uses ψ ≥ 0, continuity and (A3). For n ≥ 3 only.
- *1.6.* tr(M·D²q) ≤ nθ; D²q(x)[x,x] = 2q(x); |∇p|²_M ≥ p²/G₀(x,x) ≥ 1/θ; (n+1)/θ − nθ > 0 iff θ² < (n+1)/n. Correct, and invariant under linear maps.
- *Geometric form.* D²p(ν,ν) = II(x^T,x^T)/h³ and h²(n|∇p|²−pΔp) = n − hH − II(x^T,x^T)/h. Correct; confirmed by finite differences on three smooth bodies (`d_geometry.py`).
- *Exact test of the identities behind (D1)* (`d1_exact.py`, rational arithmetic, no smoothness): for the cube, the octahedron, the rhombic dodecahedron and K₀ and three matrices M, 3I₂(g) − I₁(g) = ∫|v|²_M A_K dS_K for g = h_{ΠK} and = ∫|v|²_M/h_K dS_K for g = ‖·‖_K. For the first three bodies, where h_KA_K is constant on the facet normals, 3I₂(ψ) = I₁(ψ) with I₂(ψ) ≠ 0. This tests all constants and signs.

## 4. Check of E

- *2.1.* f_u(0) = γ/h_K(u) by (1). Lower bound: bathtub principle. Upper bound: log(f/g) is concave and 0 at 0, and equal integrals force one sign change. ∫s²g = 1/(2f(0)²). Correct.
- *2.2.* k = (F_u/γ)^{1/2} is concave and nonincreasing with k(0) = 1; ∫₀¹k² = 1/(2γ). In (α) k−ℓ is concave and 0 at 0. In (β) the set {k ≥ k₀} in [1−L,1] is an interval that contains 1. So both sign patterns are right, and m₋ ≤ m(u) ≤ m₊ with bounds that do not depend on u. This is the point where (1) is used for all u.
- *Numbers, in rational arithmetic* (`e_check.py`): D(τ) as printed; 1−τ+τ²/3 < 1/1.772 at τ = 0.529; W'' ≥ 0.66 on [0,0.529]; W'(0.529) = −0.01347; W(0.529) = 0.000211 > 0. So m₊/m₋ < 1.69.
- *Test* (floating point): 6000 pairs (K,u) with random symmetric polytopes in ℝ³ satisfy both bounds; m/m₋ comes as close to 1 as 1.0009.

## 5. Literature

Searched: closeness of solutions of (1) to ellipsoids; Hensley and Borell with intersection bodies; subharmonicity criteria for ellipsoids. The papers of Alfonseca–Nazarov–Ryabogin–Yaskin (2021, 2023) and Milman–Shabelman–Yehudayoff (2025) do not contain E or D. In the 2021 paper the size of the neighbourhood is not explicit.

## 6. Wording that I accept (to follow the parts (a)–(c) of the text in `audit_hostile_A.md`, Section 8)

```latex
(d) \emph{A uniqueness region.} Let $M=(m_{ij})$ be a positive definite symmetric matrix and $\Delta_M=\sum m_{ij}\partial_i\partial_j$. Then
$\int\Phi(\|x\|_K)\,\psi\,d\Delta_M(\|x\|_K^{1-n})=0$ for every continuous $\Phi$ with compact support in $(0,\infty)$. As $\psi\ge0$, $K$ is an ellipsoid
if $\Delta_M(\|x\|_K^{1-n})\ge c\,|x|^{-n-1}$ outside $0$ for some $M$ and some $c>0$. This holds if $\frac12\|x\|_K^2$ is $C^{1,1}$ outside $0$ and
$\theta^{-1}G_0\le D^2(\frac12\|x\|_K^2)\le\theta G_0$ almost everywhere, with a positive definite quadratic form $G_0$ and $\theta^2<\frac{n+1}n$.
(e) \emph{Every solution is close to an ellipsoid.} There is an ellipsoid $\mathcal E$ with $\mathcal E\subset K\subset\sqrt6\,\mathcal E$. This is
Hensley's theorem on central sections \cite{Hen80}, applied to $K^\circ=C^{-1}IK$; for $n\le6$ John's theorem, which holds for all
origin-symmetric convex bodies, gives the constant $\sqrt n\le\sqrt6$. In $\R^3$ there is an ellipsoid with $\mathcal E\subset K\subset1.3\,\mathcal E$: by (1) the density at $0$
of $\langle x,u\rangle/h_K(u)$, $x$ uniformly distributed in $K$, has the same value $C/|K|<0.886$ for all $u$.
```

Credits: (d) and the constant 1.3 in (e) are new as far as we can tell. New reference: [Hen80] D. Hensley, *Slicing convex bodies: bounds for slice area in terms of the body's covariance*, Proc. Amer. Math. Soc. 79 (1980), 619–625, DOI 10.1090/S0002-9939-1980-0572315-5.

## 7. Required fixes

S1 (credit to Hensley), m1 (John), m3 (definitions), m4 (time). If the text of Section 6 is used, the sheet needs nothing else. For the target file an errata section is enough.
