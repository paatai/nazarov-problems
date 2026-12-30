Curated by Paata Ivanisvili

# Hostile audit of n017 B: one Riesz transform with arbitrary measures, p = 2 (N017)

**Verdict: VALID.** Theorem B1 and Corollaries B2, B3 are proved, given Theorem 1 of [S] for matrix measures. I derived every step twice, read the whole proof of [S], Theorem 1, with matrix values, and compared with five examples whose answer is known. No fatal error, no gap, no counterexample. To be fixed, all outside the proofs of the main claims: one word in B3 for n = 2 (C1), a constant for vector-valued kernels (C2), the proposed text for the sheet (C3: a reference that does not exist, notation). Three cosmetic points. The proof gives more than is claimed: a_j, b_j need not be polynomials (R1), and P = |x−y|² gives the case of common point masses for every smooth kernel without Part II of [S] (R2).

Text audited: n017_B_audit_version.md, md5 668714fa8d1afb66b802aff6c2a573bc. Used: [S] = targets/two-weight-general-kernels/constructor_S.md, md5 cc35427a79524fd69be50a4b9f8eaa2e (branch commit 4b9a5a884; its record: hostile audit VALID, blind reader PROVED). Automated reader. Started Wed Dec 30, 07:27 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| (4): T_{a,b} on L²(σ) → L²(w) = scalar kernel K_{a,b} between Σ = \overline{b}bᵀσ and W = \overline{a}aᵀw, same norm | VALID |
| (5): extension of K_{a,b} to ℝ^{n+m} in the class of [S], constants independent of a, b | VALID |
| **Theorem B1 (i)**: ‖T_{a,b}‖ ≤ C(𝒜_P+𝓑+𝓑*) | **VALID** ((3) is not needed here: without it 𝒜_P = ∞) |
| **Theorem B1 (ii)**: 𝒜_P ≤ C(𝓑+𝓑*), hence sup‖T_{a,b}‖ ≈ 𝓑+𝓑* | **VALID** |
| **Corollary B2**: one Riesz transform, every n, all pairs of measures | **VALID** |
| "A₂ is not necessary, 𝒜_P is" | VALID (examples in Section 3, point 7) |
| **Corollary B3**: Ω_mΩ′, m ≥ 1; Riesz transforms of every order | **VALID** |
| B3 for n = 2: even or odd Ω with zeros of finite order | VALID, if Ω has at least one zero (C1) |
| Remark on 𝒜_P; consistency with (uncond)(iii), (iv); ledger | correct |

*Is it known?* I found nothing on a single Riesz transform for arbitrary measures (Section 6). *Does it settle the open item of the sheet?* For one Riesz transform (of any order) and p = 2: yes, in the same sense as for non-degenerate kernels (tests on polynomials times indicators). For all degenerate kernels: no (Section 6).

## 1. Step table (the points named in the task first)

| Step | What I checked | Result |
|---|---|---|
| (4), conjugates | v*(\overline{b}bᵀ)v = \|bᵀv\|², so Σ, W ≥ 0; P = aᵀ\overline{b}; T f = aᵀ∫K dΣF, ‖·‖_{L²(w)} = ‖G‖_W. Adjoint: T*_S G = ∫\overline{K}\overline{a}aᵀG dw, bᵀ\overline{a} = \overline{P}, so bᵀT*_SG = T*_{a,b}(aᵀG). | OK |
| (4), {b = 0} | P(x,y) = 0 there, so T f does not see f on {b = 0}; F = \overline{b}f/\|b\|² gives bᵀF = f elsewhere; ‖F‖_Σ = ‖f‖. L²(Σ) is a quotient; both norms agree. | OK |
| tested functions | 1_Rbᵀp, p ∈ (polynomials of degree ≤ n+m)ʳ = all of 𝒫_b; the same for a. 1_Q of ℝ^{n+m} restricts to 1_R with the same side. | OK |
| (5) | φ(z,z′) = χ(4\|z\|/\|z′\|) is C^∞ off 0 and homogeneous of degree 0 (φ = 1 near z′ = 0, φ = 0 near z = 0). On supp φ \|z\| ≤ \|(z,z′)\| ≤ 5\|z\|. \|D^iK_{a,b}\| ≤ C\|z\|^{−n−m−i} uniformly in a, b. Product rule: only pure x- or pure y-derivatives of K occur. Order n+m = dimension, i ≤ n+m+1: exactly 𝒦(C) of [S]. | OK |
| truncations | K̂_{a,b} is bounded by Ca^{−n−m} and 0 for \|X−Y\| ≥ 5b; [S] needs just this, the constant does not depend on it; tests for the same a, b. All 0 < a < b allowed. | OK |
| 𝒜(Σ,W) | tr(\overline{a}aᵀ\overline{b}bᵀ) = \|P\|²; ℓ(Q)+\|Y−c_Q\| ~ ℓ(R)+\|y−c_R\|. | OK |
| Step 1, M singular | M^{1/2}e_i an orthonormal basis of ran M exists; ΣMe_ie_i*M = M^{1/2}Π_{ran M}M^{1/2} = M; e_i depends on S, only r′ ≤ r is used. aᵀM\overline{a} = ∫_S\|P\|²dσ. | OK |
| Step 1, estimate | (α_i−εA)₊² ≥ ½α_i²−ε²A², Σα_i² = A²; ε = C(C₀/c₀)Λ₀^{−1}; for vector K the norm \|K₀\| suffices. ϱ → ∞ by monotone convergence with a, b depending on ϱ, S. | OK |
| Step 2 | S exists since x ≠ y; S ≠ R since Λ₀ ≥ 2√n; Λ₀ℓ(S) ≤ \|x−c_S\| ≤ 3Λ₀ℓ(S); Σ2^{jn−j(2n+2m)} < ∞; diagonal = Σ_t\|P(t,t)\|²σ({t})w({t}) = 0 by (3). | OK |
| Step 3 | tails by (6*), (6) for S = R; the rest by (7) for the cube of side 2Λ₀ℓ(R). | OK |
| B2 | a = (x_i,−1), b = (1,y_i), P(t,t) = 0, K = \|x−y\|^{−n−1}; 𝒫_a, 𝒫_b ⊂ polynomials of degree ≤ n+2. | OK |
| B3 | r ≤ C(n,m), degrees ≤ m+(n+m); n = 2: Π(x·θ_i^⊥)^{m_i} has simple factors at ±θ_i, the quotient is smooth and has no zeros. | OK (C1) |

*Order of the constants:* n, m, r, C₀, c₀ → Λ₀ (≥ 2√n, rε² ≤ ¼) → C in (6), (7) → 𝒜_P ≤ C(𝓑+𝓑*) → [S] in dimension n+m. No constant depends on the coefficients of P, on a, b or on the measures.

## 2. The deciding points, own derivation

**2.1 Reduction.** Let U_σ: L²(Σ) → L²(σ), F ↦ bᵀF. It is isometric, its range is {f : f = 0 on {b = 0}}, and U_σ^{−1}f = \overline{b}f/|b|². The same for U_w: G ↦ aᵀG. For the operator 𝕋F = ∫K_{a,b}dΣF one has T_{a,b}U_σ = U_w𝕋, and T_{a,b} = 0 on the complement of ran U_σ, T_{a,b}f = 0 where a = 0. So ‖T_{a,b}‖ = ‖𝕋‖, T_{a,b}(1_Rbᵀp) = U_w𝕋(1_Rp), ‖1_Rbᵀp‖_σ = ‖1_Rp‖_Σ; hence the tests agree exactly, not only up to constants. The zeros of P are now inside the matrices: for one Riesz transform Σ = (1,y_i)ᵀ(1,y_i)σ, W = (x_i,−1)ᵀ(x_i,−1)w, and tr(W({x})Σ({y})) = (x_i−y_i)²w({x})σ({y}).

**2.2 Why the A₂ condition of the matrix measures is necessary although k has zeros.** Far from S the kernel K is almost constant on S: T(1_Sbᵀe)(x) ≈ K₀aᵀΣ(S)e. With M = Σ(S) and an M-orthonormal system (e_i) of ran M: Σ_i|aᵀMe_i|² = aᵀM\overline{a} = ∫_S|P(x,y)|²dσ(y). So at most r tests see the *whole* L²-size of P(x,·) on S, even at points x where ∫_SP(x,y)dσ(y) = 0. For one Riesz transform the two tests are 1_S and 1_S(y_i−mean), and they see (x_i−c)²σ(S) and the variance of y_i. A test of T on 1_S alone does not see the variance; this is why 1 and y_i enter in the necessity. (The dual test on an indicator sees it too, but only for one pair of cubes, not summed over the tail; see R3.) Near the diagonal: R×R∖diagonal is covered by pairs (x,S) with |x−c_S| ~ Λ₀ℓ(S); there are 2^{jn} cubes S of side 2^{−j}ℓ(R), each with a contribution ≤ C𝓑²(2^{−j}ℓ(R))^{2n+2m}, and n < 2n+2m. On the diagonal nothing can be tested (k(x,x) = 0), so (3) is needed exactly there. For P ≡ 1 (m = 0) (3) excludes common point masses; for P(t,t) ≡ 0 they are harmless. In [S], Corollary 2, r = 1, the condition "no common point masses" has the same role: 𝒜 without hole is finite only if tr(W({t})Σ({t})) = 0.

**2.3 [S], Theorem 1: where matrix values and the dimension enter.** Read line by line in dimension N = n+m.
- (1.2): |⟨v(x),e⟩| ≤ β‖1_Eu‖_σσ(E)[e]^{1/2}, v = σ(E)^{1/2}v′, |W^{1/2}v|² ≤ tr(Wσ(E))|v′|²: correct for all r. (3.8) is the same with ΣN_C.
- Only the order of positive matrices, traces and inverses of m̂_P are used; m̂_P is invertible on 𝔛 = ran σ̂(Q₀) because it contains σ̂(Q₀) with a positive coefficient. Rank one, singular σ̂(P) and measures on ℝⁿ×{0} are therefore allowed; in Lemma 3 the inverse is taken on ran σ̂(P) only. No step needs full support or a lower bound of a mass.
- Dimension: 2^N children, weights 4^{−N}, exponents 2N+1 > 2N, γ = 1/(4N+2), tests and cancellation up to degree N, kernel derivatives up to N+1. All fit to order n+m = N. Lemma 1: 𝒵_{j+1} ≥ 2^N4^{−N}𝒱_j; correct.
- Grids: for almost every shift ω ∈ ℝ^N the faces of the cubes are null sets, also for measures on ℝⁿ×{0} (faces x′_i = const ≠ 0 do not meet it).
- Finiteness: ‖1_I𝕋1_{I′}‖² ≤ sup|k|²tr(W(I)Σ(I′)) ≤ C sup|k|²b^{2N}𝒜²; needs only 𝒜 < ∞.
- r enters through D = r·binom(2N,N) and det(1+sD₀) ≤ 2^D. So C = C(N,r,C₀).

## 3. Answers to the points of the task

1. *(4), conjugates, {b = 0}, the functions bᵀF.* Correct, 2.1. Every q ∈ 𝒫_b is bᵀp with p ∈ 𝒫 of [S], and conversely; so 𝓑(Σ,W) = 𝓑 and 𝓑*(Σ,W) = 𝓑* for fixed a, b (the text needs only ≤).
2. *(5).* Correct. The danger would be a loss of one derivative or of one power: neither occurs, because K has order n+m, not n, and (2) asks for n+m+1 derivatives. Dimension and order must be equal in [S], and they are.
3. *Step 1, M singular.* The e_i exist (r′ = rank M; if M = 0, (6) is trivial, because then P(x,·) = 0 σ-almost everywhere on S for every x).
4. *Step 2, near the diagonal.* Correct. The only place where (3) is used.
5. *Common point masses.* For one Riesz transform P(t,t) = 0, so W({t})Σ({t}) = 0 and 𝒜 without hole does not see them. If P(t,t) ≠ 0 at a common point mass, (ii) is false in general: P ≡ 1, σ = w = δ₀ gives T = 0, 𝒜_P = ∞. So the short form of the claim ("every kernel P·K") needs (3); the text has it.
6. *Truncations.* Correct for all 0 < a < b; in (i) the tests for the same a, b suffice.
7. *A₂ not necessary.* Correct. (α) σ = w = surface measure on {x_i = 0}: T = 0, 𝒜_P = 0, σ(R)w(R)ℓ(R)^{−2n} = ℓ(R)^{−2} is unbounded. (β) n = 2, i = 1, w = δ_{(0,1)}, σ = s^{−2}δ_{(s,0)}: ‖T‖² ≤ (1+s²)^{−3} ≤ 1, σ(R)w(R) = s^{−2} → ∞ for a square R of side 1 that contains both points. (γ) The measures of the sheet, (uncond)(iii): in block j |x−y| ≈ R_j, |Ω_m(x−y)| ≤ CR_j^{m−1}, both masses are u_j = R_j^{n+1/2}; so the block gives u_j²R_j^{2m−2−2n−2m} = R_j^{−1} in 𝒜_P², but u_j²R_j^{−2n} = R_j → ∞ in A₂.
8. *B3, n = 2.* Correct if Ω has a zero. Zeros of finite order are isolated, so there are finitely many; Ω(−θ) = ±Ω(θ) gives the same order at ±θ_i; near θ_i the factor x·θ_i^⊥ = ±sin(θ−θ_i) has a simple zero there and at −θ_i, and nowhere else.
9. *(uncond)(iv) of the sheet and the dependence on r.* No contradiction: the kernel there vanishes on open sets, so it is not P·K with a polynomial P ≢ 0 and K without zeros. One block of it, λ^{−j}sin(λx₁)ψ(x−z)sin(λy₁)ψ(y−z−2e₁), is of the form R1 below, with K = |x−y|^{−n−m}, n+m even, b = sin(λy₁)ψ·(monomials); the tests that R1 demands, 1_Rsin(λy₁)ψp, see the norm, the tests on polynomials do not. C depends on r through [S]; whether it must is not discussed in the text and not needed.

## 4. Examples with a known answer (one Riesz transform, k = (x₁−y₁)/|x−y|^{n+1})

**E1. One hyperplane x₁ = const.** k = 0, T = 0, 𝒜_P = 0; the tests are 0. Consistent.

**E2. Parallel hyperplanes** (w on x₁ = 0, σ on y₁ = h). −k = h(h²+|x′−y′|²)^{−(n+1)/2} > 0, radially decreasing: for positive kernels of this type tests on indicators for T and T* suffice (Sawyer). B2 asks for more tests, so it is consistent. Numerically N² ≤ 0.54·(tests on indicators), 4 cases.

**E3. Perpendicular lines**, n = 2, σ on the x₁-axis (points (s,0)), w on the x₂-axis (points (0,t)). k = −s(s²+t²)^{−3/2}; f ↦ −sgn(s)f makes it positive, and it is comparable with min(|s|^{−2}, |s||t|^{−3}), a sum of two Hardy operators. By Muckenhoupt's theorem N² ≈ A_H := sup_τ w(|t|≤τ)∫_{|s|≥τ}s^{−4}dσ + sup_τ ∫_{|t|≥τ}t^{−6}dw·∫_{|s|≤τ}s²dσ. For a square of side ~τ centred at 0 the two integrals in 𝒜_P² are comparable with these two products at τ plus D(τ) = τ^{−6}w(|t|≤τ)∫_{|s|≤τ}s²dσ, and D ≤ 4A_H (compare the medians t₀, s₀ of the two measures on [−τ,τ]: if t₀ ≤ s₀ use the first product at t₀, otherwise the second at s₀); squares that are not centred at 0 give at most C(A_H+D). So N² ≈ A_H ≈ 𝒜_P², as B1 predicts. Numerically (48 random multiscale pairs): A_H/N² in [1.0, 6.4], 𝒜_P²/N² in [0.28, 1.93], (𝓑²+𝓑*²)/N² in [1.6, 2.0], while A₂/N² reaches 10⁸ when σ is close to the other axis.

**E4. Products** σ = σ₁⊗dx′, w = w₁⊗dx′, σ₁, w₁ finite sums of point masses on ℝ. The Fourier transform in x′ gives the kernels c_n z^{−1}ψ(|ξ||z|), z = x₁−y₁ ≠ 0, ψ(ρ) = ρK₁(ρ) (K₁ the Bessel function), c₂ = 2, and 0 for z = 0. ψ(0) = 1 and ψ(ρ) = ∫₀^∞cos(ρt)(1+t²)^{−3/2}dt is an average of characters, so the norm for ξ is at most the norm for ξ → 0. Hence **exactly** N(R₁; σ, w) = c_n‖H‖, H the operator with kernel 1/(x₁−y₁) from L²(σ₁) to L²(w₁) (0 at common points). So B2 contains the two-weight problem of the Hilbert transform (Lacey; Lacey, Sawyer, Shen, Uriarte-Tuero; Hytönen with common point masses). There 𝒜_P is bounded by the A₂ constants with a hole: consistent. Numerically N(R₁)² for an interval of length 2, 8, 32 in x₂: 145.6, 151.8, 152.65; limit 4‖H‖² = 152.74 (three more cases alike).

**E5. n = 1.** P = x−y, K = |x−y|^{−2}: B2 is then the theorem for the Hilbert transform and all pairs of measures, with polynomials of degree ≤ 3 instead of indicators. Consistent with Hytönen's theorem.

*Search for a counterexample.* Random planar measures (uniform, Cantor type, in a thin slab, with common points; 40 and 90 points), then a search over the masses that makes N²/(𝓑²+𝓑*²) large: never above 0.64 (this quotient is always ≥ 0.5). Programs and outputs: n017_B_audit_code/.

## 5. Issues (fatal: none), with the complete text of each fix

**C1 (to be fixed, one word; B3 and its proof, n = 2).** An even Ω without zeros has m = 0, P ≡ 1, and then (3) excludes common point masses. Replace "every even or odd Ω ∈ C^∞(S¹) all of whose zeros have finite order" by "every even or odd Ω ∈ C^∞(S¹) that has at least one zero and all of whose zeros have finite order (Ω without zeros gives a non-degenerate kernel, which is covered by the sheet, Theorem 1(a))".

**C2 (to be fixed, a constant; B1.3, first lines, only for q > 1).** "𝓑+𝓑* ≤ 2 sup‖T_{a,b}‖" is right for q = 1. For values in ℂ^q the operator g ↦ ∫\overline{k}g dw is not the adjoint but the list of the adjoints of the components, and its norm can be √q‖T_{a,b}‖. Write: "𝓑+𝓑* ≤ (1+√q) sup‖T_{a,b}‖".

**C3 (to be fixed; the proposed LaTeX for the sheet).** (a) The sheet has no label t:H; its Theorem 1(H) for matrix measures is stated there only without common point masses, while here Theorem 1.5 of the paper two-weight-general-kernels (= [S], Theorem 1: integrals over ℝⁿ in 𝒜) is needed. (b) m is the number of components on the sheet, and the sheet uses T′_{a,b} and 𝓑_d. (c) A₂ is not necessary only if Ω_m has a zero ≠ 0. (d) ℝⁿ ⊂ ℝ^{n+m} and (3) should be mentioned. Complete text, with d for the degree:
```latex
\begin{theorem}[one Riesz transform, $p=2$]\label{t:oneR}
Let $\sigma,w$ be any positive locally finite measures on $\R^n$; common point masses are allowed. Let $k(x,y)=\Omega_d(x-y)\,\Omega'(\frac{x-y}{|x-y|})\,|x-y|^{-n-d}$, where $\Omega_d\not\equiv0$ is a real homogeneous polynomial of degree $d\ge1$ and $\Omega'\in C^{n+d+1}(S^{n-1})$ is real and has no zeros; for example $k=(x_i-y_i)/|x-y|^{n+1}$ with $d=1$. Then $N\sim\mathcal B_{n+2d}$, and the constant depends only on $n,d,\Omega',\chi$. So the tests on polynomials of degree at most $n+2d$ times indicators of cubes characterize boundedness. The following condition and its dual are necessary and take the place of the $A_2$ conditions, which for $n\ge2$ are not necessary if $\Omega_d$ has a zero on $S^{n-1}$ (Theorem~\ref{t:uncond}(iii)):
\[
\sup_Q\int_Q\int_{\R^n}\frac{|\Omega_d(x-y)|^2}{(\ell(Q)+|y-c_Q|)^{2n+2d}}\,d\sigma(y)\,dw(x)\le CN^2 .
\]
\end{theorem}
\noindent\emph{Proof in brief.} Write $\Omega_d(x-y)=\sum_{j\le r}\alpha_j(x)\beta_j(y)$ with real polynomials, $\alpha=(\alpha_j)$, $\beta=(\beta_j)$. Then $T_{a,b}(\beta^{\mathsf T}F)=\alpha^{\mathsf T}G$, where $G$ is the image of $F$ under the operator with the scalar kernel $\Omega'(\cdot)|x-y|^{-n-d}$, truncated in the same way, between the matrix measures $\beta\beta^{\mathsf T}d\sigma$ and $\alpha\alpha^{\mathsf T}dw$. This kernel has no zeros. It has the order $n+d$; therefore $\R^n$ is regarded as a subspace of $\R^{n+d}$. The estimate for matrix measures (paper \texttt{two-weight-general-kernels}, Theorem~1.5) bounds $N$ by the displayed constants and $\mathcal B_{n+2d}$. Common point masses do no harm, because $\Omega_d(0)=0$. Necessity of the displayed condition: for a cube $S$ let $M=\int_S\beta\beta^{\mathsf T}d\sigma$ and choose vectors $e_i$ such that the $M^{1/2}e_i$ are an orthonormal basis of the range of $M$. The functions $\mathbf 1_S\beta^{\mathsf T}e_i$, at most $r$ in number, have norm $1$, and $\sum_i|\alpha(x)^{\mathsf T}Me_i|^2=\int_S|\Omega_d(x-y)|^2d\sigma(y)$. This gives the part $|x-c_S|\ge\Lambda\ell(S)$; the pairs $x\ne y$ near the diagonal are sorted by dyadic cubes. $\square$
```
(e) *Other places of the sheet.* In "Not answered" replace "for $n\ge2$ and arbitrary measures, whether indicators suffice in (a); degenerate kernels and arbitrary measures, for example one Riesz transform;" by "for $n\ge2$ and arbitrary measures, whether indicators suffice in (a) or for one Riesz transform; arbitrary measures and degenerate kernels whose zeros do not come from a polynomial factor as in Theorem~\ref{t:oneR}, for example symbols with a one-sided zero;". After Theorem 2, at the end of "… for non-degenerate kernels the tests alone are one, by Theorem 1(a), (b)", add: "; for one Riesz transform they are one too, by Theorem~\ref{t:oneR}".

**C4 (cosmetic; Step 1, constants).** Replace "With K₀ = K(x,c_S) and ε = CΛ₀^{−1} we have …" by: "Let Λ₀ = max(2√n, (4/3)^{n+m+1}√(nr)C₀/c₀), K₀ = K(x,c_S), |K₀| its norm in ℂ^q. For y ∈ S, |x−c_S| ≥ Λ₀ℓ(S), the segment from c_S to y has distance ≥ ¾|x−c_S| from x. So |K(x,y)−K₀| ≤ C₀(¾|x−c_S|)^{−n−m−1}·½√nℓ(S) ≤ ε|K₀| with ε = 1/(2√r), rε² = ¼." The constant in (6) is then 4r𝓑²/c₀².

**C5 (cosmetic; B1.2).** Add at the end of the proof of (i): "Here only the tests for the same a, b were used, and (3) was not used; if P(t,t) ≠ 0 at a common point mass, then 𝒜_P = ∞." After Theorem B1: "(3) is needed in (ii): for P ≡ 1, σ = w = δ₀ all T_{a,b} are 0, but 𝒜_P = ∞."

**C6 (cosmetic; (5)).** Add: "The boundaries of the cubes of the grids in ℝ^{n+m} are null sets for Σ, W for almost every shift, because the faces x′_i = const ≠ 0 do not meet ℝⁿ×{0}." and "the factor χ(4|z|/|z′|) is 1 for |z′| ≤ 2|z| and 0 for |z| ≤ |z′|/4, so it is smooth away from z = z′ = 0".

**R1 (optional, stronger).** The proof never uses that a_j, b_j are polynomials. *Theorem B1 holds for all Borel functions a_j ∈ L²_loc(w), b_j ∈ L²_loc(σ)*, with 𝒫_b = {Σb_jp_j}, 𝒫_a = {Σa_jp_j}, deg p_j ≤ n+m: Σ, W are locally finite, (4) and (6)–(7) do not change. Polynomials are needed only to have tests on polynomials. This covers P(x−y) = trigonometric or exponential polynomials.

**R2 (optional by-product; mine, not audited).** *Common point masses for every smooth kernel, without Part II of [S].* Let |D_x^ik|+|D_y^ik| ≤ C₀|x−y|^{−n−i}, 0 ≤ i ≤ n+3. Take P(x,y) = |x−y|² = |x|²−2Σx_iy_i+|y|² (m = 2, r = n+2) and K = k/|x−y|². Then (2) holds, (3) holds for all pairs, and 𝒜_P ≤ C𝒜 with the constant 𝒜 of the sheet (integrals over ℝⁿ∖Q): for y ∉ R use |x−y| ≤ C(ℓ(R)+|y−c_R|); for x ≠ y in R use (w×σ){(x,y) ∈ R×R : x ≠ y} ≤ C𝒜²ℓ(R)^{2n}, which is (1) in the proofs on the sheet; x = y gives 0. So B1(i) gives ‖T_{a,b}‖ ≤ C(𝒜+𝓑_{n+4}) for all pairs σ, w, and B1(ii) gives N ~ 𝓑_{n+4} if k is non-degenerate. This is (H) and (a) of the sheet with degree n+4 for n and n+3 derivatives for n+1; it uses only [S], Theorem 1, and is an independent check of the common point masses. (n = 1: P = x−y, degree 3; n = 2: P = (x₁−y₁)+i(x₂−y₂), degree 4.) Numerically 𝒜_P ≤ 𝒜 in 300 random cases with common point masses.

**R3 (optional; mine, not audited).** *For one Riesz transform the local part of 𝒜_P needs only indicators:* if 𝒯_∞ is the constant of the tests of T and T* on 1_R (output on ℝⁿ), then ∫_R∫_R(x_i−y_i)²dσdw ≤ C𝒯_∞²ℓ(R)^{2n+2}. *Proof.* Let S, S′ be cubes of side l, Λ₀l/2 ≤ |c_S−c_{S′}| ≤ 4Λ₀l, K₀ = K(c_{S′},c_S), H = ∫_{S′}∫_S(x_i−y_i)²dσdw, c_σ, c_w the means of the i-th coordinate on S, S′. As |T1_S(x)−K₀σ(S)(x_i−c_σ)|² ≤ ε²|K₀|²σ(S)∫_S(x_i−y_i)²dσ on S′, σ(S)∫_{S′}(x_i−c_σ)²dw ≤ 2𝒯_∞²|K₀|^{−2}+2ε²H, and dually w(S′)∫_S(y_i−c_w)²dσ ≤ the same. Since ∫_S(y_i−c_σ)²dσ ≤ ∫_S(y_i−c_w)²dσ, H = σ(S)∫_{S′}(x_i−c_σ)²dw+w(S′)∫_S(y_i−c_σ)²dσ ≤ 4𝒯_∞²|K₀|^{−2}+4ε²H; take ε² ≤ ⅛. Then sum over dyadic pairs as in Step 2. ∎ The tails are not covered; whether indicators suffice for one Riesz transform stays open. Numerically H|K₀|² ≤ 2.2 (sum of the two tests) in 60000 random cases.

## 6. The question of the sheet; novelty

**Does it settle the open item "degenerate kernels and arbitrary measures, for example one Riesz transform" (p = 2)?** *For the example: yes.* For one Riesz transform, for all Riesz transforms of higher order and for all symbols Ω_mΩ′ (n = 2: all smooth even or odd symbols with zeros of finite order) boundedness for arbitrary measures is now characterized by tests, in the same form as Theorem 1(a) of the sheet: polynomials times indicators of cubes, output on ℝⁿ, T and T*; no A₂ condition is assumed, and the right substitute 𝒜_P is identified. *For the whole class: no.* Not covered: one-sided zeros (Ω(θ₀) = 0 ≠ Ω(−θ₀)), zeros of infinite order, zero sets that are not those of a polynomial factor (n ≥ 3), non-homogeneous degenerate kernels; by (uncond)(iv) no theorem with tests on polynomials alone can hold for all degenerate kernels. Still open for one Riesz transform: whether indicators suffice (as for the vector of Riesz transforms), and p ≠ 2. So the item should be reworded as in C3(e), not removed.

**Novelty and credit.** Five search queries (30 December 2026), and the full texts of arXiv:2612.32079 and 2612.37913 searched for single components, degenerate kernels and matrix measures: no characterization for a *single* Riesz transform and arbitrary measures. What was known for one component: the A₂ conditions with a hole and the tests on polynomials together are sufficient (Theorem 3.1 of arXiv:2612.32079, or (H) of the sheet); new is that A₂ can be dropped, although it is not necessary. Nearest: Li, Shen, Volberg, Wick, arXiv:2612.32079 (vector of Riesz transforms, arbitrary measures, indicators; polynomial tests with an A₂ condition for general kernels), arXiv:2612.37913 (its L^p version); Lacey and Wick, arXiv:1312.6163 (Riesz transforms, measures of full dimension); single Riesz transforms only for doubling measures (Sawyer and Wick; Alexis, Sawyer, Uriarte-Tuero; arXiv:2308.15739 for p ≠ 2). The trick P·K = scalar kernel between rank-one matrix measures, with ℝⁿ ⊂ ℝ^{n+m}, was not found. The words "new as far as we can tell (short search)" are adequate. Matrix measures in two-weight problems are older (Bickel, Culiuc, Treil, Wick, for dyadic models); the paper cites them.

## 7. Not checked

The proofs of (uncond)(iii), (iv) and of Part II of [S] (used only for comparison); Part A of N017; the preprints named above (only their statements were read); whether C must depend on r. R2 and R3 are my own additions and have not been audited by anyone. The numerical tests illustrate, they prove nothing.

## 8. Log
- 07:31 PT. Text and [S] (constructor_S.md, md5 cc35427a79524fd69be50a4b9f8eaa2e, branch commit 4b9a5a884) read completely. First derivation of every step.
  (4): **OK** (conj(b)b^T is positive, <dSigma F,F> = |b^T F|^2 dsigma, F = conj(b)f/|b|^2, adjoint gives conj(P)). (5): **OK** (chi(4|z|/|z'|) is smooth and homogeneous of degree 0 off 0; order n+m = dimension, derivatives up to n+m+1). Steps 1–3: **OK**, also for singular M; diagonal by (3). B2, B3: **OK** (one missing word for n = 2).
  [S], Theorem 1: read with matrix values: (1.2), (3.2), Lemmas 1–6 use only the order of positive matrices and traces; ran sigma-hat(Q_0) takes care of degenerate measures; nothing needs full support. No error found.
  Next: examples (one hyperplane, parallel hyperplanes, perpendicular lines, products), numerics, literature.
- 07:36 PT. Examples: check_axes_hardy.py (sigma, w on perpendicular lines; answer known from Muckenhoupt's Hardy inequality): N², the Hardy constant, A_P² and B²+B*² agree up to factors 0.3 to 6 in 48 random multiscale cases, while A_2/N² reaches 10^8. check_plane.py (random planar measures, also after a search for bad masses): N² <= 0.64(B²+B*²). Search: no result on ONE Riesz transform for arbitrary measures found; arXiv:2612.32079 treats the vector only (Section 11.2 asks nothing about single components).
- 07:43 PT. check_plane.py run again with squares around the closest pairs (same result, N² <= 0.64(B²+B*²)); check_known.py: grid measures, products (N(R_1) -> norm of the two-weight Hilbert transform when the length in x_2 grows), parallel lines. Second derivation of (4), (5), Steps 1–3: no error. Earlier audits of [S]: Theorem 1 for matrix measures VALID and PROVED by the blind reader.
- 07:48 PT. Section 2 compared line by line with [S] (Lemma 1, (1.2), (3.2), (3.8), finiteness): correct. New points: 𝓑+𝓑* ≤ (1+√q) sup‖T‖ instead of 2 sup‖T‖ for vector kernels; the proposed LaTeX refers to a label t:H that the sheet does not have, and uses m, T* where the sheet has another meaning or another symbol; by-product P = |x−y|² (common point masses for every smooth kernel without Part II of [S]); for one Riesz transform the local part of 𝒜_P follows from tests on indicators.
- 07:55 PT. check_r2_r3.py for the remarks R2, R3 (first run of the R3 part had a wrong distance of the two squares in one case; corrected, run again). Two more search queries, nothing found. The LaTeX text of C3 was compiled without errors. Report read once more from the beginning to the end.
- Finished Wed Dec 30, 07:55 PT 2026.
