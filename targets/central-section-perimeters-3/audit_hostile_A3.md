Curated by Paata Ivanisvili

# Hostile audit A3 of `constructor_A3.md` (N114: the local theorem in all dimensions)

22 December 2026, 08:00–08:20 PT; final version. Audited: `constructor_A3.md`, md5 `449a548f910592f13e1a6649931f8254`. Parts 1 and 2 are used as verified. No `blind_*` file of parts 2 and 3 was opened.
Notation as in the file: m = n−1, M = n−2, ρ_K = e^y, p = e^{−y}, v = ∇y, X = |v|², H = ∇²y, q = ∇²p + pg, ω = measure of S_u, C = cosine transform (𝒞), κ = ε log(1/ε).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 7** (n ≥ 3, K origin-symmetric, convex, Hausdorff-close to a ball, all central hyperplane sections of the same surface area ⇒ K is a ball) | **VALID** |
| **Corollary 8** (sections by i-dimensional subspaces, 2 ≤ i < n) | **VALID** |
| Lemmas 1, 2, 3, 4 | **VALID**, checked line by line; Lemma 1 also by an own program for n = 3, 4, 5 |
| Section 7: formula in Remark 2 (n = 3) and formula for 𝒯(K) in Remark 3 | correct (Remark 2 after one more integration by parts, G2) |
| Section 7, Remark 3, heuristic ("sup\|T₂y\| ≤ ¼ would be enough") | not checked; it is labelled [not proved] and must not go on the sheet |
| Novelty | **NEW AS FAR AS WE CAN TELL** |
| Proposed sheet text | VALID; wording in Section 6 |

No fatal and no major issue. The proof is quantitative: it uses no compactness, so ε_n could be computed. For n = 3 it is a second proof of Theorem 1 by a different method.

## 2. Line-by-line check

- **1.1.** (1.2) holds in every dimension (Hessian of the 1-homogeneous extension of w, restricted to θ^⊥); trace: Rb = (Δ+m)w. Δ+m is invertible on even functions (−m is the eigenvalue of degree 1). Eigenvalue of degree 2: 2(m+1) = 2n.
- **1.2.** Area element of a star-shaped surface in R^m: ρ^{m−1}(1+|∇log ρ|²)^{1/2}. (1.5): ∇²p = p(v⊗v − H), so H = g + v⊗v − ρq.
- **1.3.** Surface area is monotone for convex bodies. |v| ≤ C√ε by convexity of the norm along θ+se. Correct.
- **Lemma 1.** Velocity −hu and covariant acceleration −h∇h of A_tθ; ẏ = −hy_n; ÿ = h²H_nn − h⟨∇h,v_u⟩; ∇y_n = H_n on S_u, because the tangential part of the constant vector u is parallel along S_u; the three sums over the basis (Σh_i² = 1, Σh_i∇h_i = 0, Σ∇h_i⊗∇h_i = g). The integration by parts uses div_{S_u} v_u = tr H|_{TS_u}, true because S_u is totally geodesic. All terms agree.
  *Structure:* Σ_{a,b}Ψ_{ab}(H(u,e_a)H(u,e_b) − H(e_a,e_b)H(u,u)) is a combination of 2×2 minors with rows (u,e_a) and columns (u,e_b), quadratic in u; it does not see the components a = u or b = u, so it may be computed in any basis of θ^⊥. This gives smoothness in u ∈ S_θ.
- **Lemma 2.** Multiplier formula: compared with the Gegenbauer values for R (m = 2,…,7, k ≤ 30). λ̃_k(−1)λ̃_k(−m) = c_m²Γ(½)/(πΓ(m/2)) (recomputed; for even m the quotient Γ(1+s/2)/Γ(1+(s−k)/2) is the polynomial ∏_{j<k/2}(s/2−j), so there is no pole). Poles of ∫|t|^sφ(t)dt at −1, −3,… are cancelled by 1/Γ((1+s)/2).
  After subtraction of h(θ) the integrand is O(r^{Re s+m}), so the integral is analytic for Re s > −m−1, which contains s = −m; both sides are analytic there. At s = −m the measure is dr dx′/sin r, and |h(x)−h(θ)| ≤ min(2‖h‖_∞, ‖∇h‖_∞ min(r,π−r)) by evenness. Correct.
- **Lemma 3.** (4.1): −∫XΔy = 2∫H(v,v) ≤ 2∫X(1+X). |q∧q| ≤ σ₂(q) for q ≥ 0 (trace of the second compound matrix). div q = ∇tr q (commutation on S^m: Ric = (m−1)g), div T = 0 for T = (tr q)g − q. −T(∇Ω,∇p) = 2ρ(1+2X)T(v,v) − 2ρ²⟨qv,Tv⟩, and the last term has the good sign because q and T commute and are ≥ 0. Correct for every m ≥ 2.
- **Lemma 4.** ϑ = |ξ|⁴/8 + …, D^jϑ = O(|ξ|^{max(4−j,0)}). (5.1): D²ϑ(v_u) = O(X) with all derivatives in u, since each derivative of v_u in u is O(|v|); the other terms are O(X²)(1+|H|). (5.2), first term: ∫Δ_uI[Ψ]dσ = 0, so only (m/ω)∫I[Ψ] = O(∫X²) is left; here the minors, which are not small, cancel. This is the decisive point: R^{−1}p is 1/ω plus R^{−1}(p−1), and the minors are multiplied by the small part only. Second term: Lemma 2 for fixed θ, then Lemma 3. Correct.
- **Section 6, Step 1.** K_l = body with norm p_{1/l}; w = p_δ. The constants of Lemma 4 depend on sup X_l, ‖p_δ−1‖_∞ and ‖∇p_δ‖_∞ only, which are bounded by those of p; so they do not depend on δ and l. First l → ∞ (δ fixed, b_δ smooth): s_{K_l} → s_K uniformly, ∇y_l → ∇y in L². Then δ → 0 after the integration by parts; only first derivatives of p_δ remain. No second derivative of the original y is used. The term ½∫e^{My}(X tr q_δ − q_δ(v,v)) ≥ 0 is dropped. Correct.
- **Steps 2, 3.** Mean of |v_u|² over S_θ: (1−1/m)X = (M/m)X. avg[p − e^{(M−1)y}] = −Mȳ + ½(1−(M−1)²)Y + O(εY), and ½[M²+1−(M−1)²] = M. So Y ≥ (1/(2m) − Cκ)D − CεY, against Y ≤ (1/(2m+2)+Cε)D + CεY. For n = 3: ¼ against 1/6, as in part 2. Correct for all n ≥ 3, also for the density e^{(n−2)y} with n ≥ 4.
- **Corollary 8.** Sections of K by (i+1)-dimensional subspaces, i+1 ≥ 3. Correct.
- **Remark 3.** 𝒯(K) = ½∫ρXq(e₂,e₂) − ∫∫(R^{−1}p)(𝖬+𝖮): correct for smooth K, because (F−ρ)²/(2ρ) = ρϑ(v_u).

## 3. The points of attack
1. *Exact formula, minors:* confirmed (Section 2; own test for n = 3, 4, 5 with two functions Ψ, difference ≤ 4·10⁻⁷, the size of the discretization error for n = 5).
2. *Order zero of R^{−1} after integration over S_θ:* confirmed. The logarithm is harmless because the factor is ‖p−1‖_∞ = O(ε).
3. *Convexity controls the minors:* confirmed. On norms approaching polytopes with 36 (n = 3) and 80 (n = 4) facets, (∫X|H∧H|)/∫X stays below 1.2 and 2.9, and (4.1) stays below 3.1.
4. *Order of the limits:* confirmed; l first, then δ.
5. *∇²y is only a measure:* it is never used for the original body.
6. *n ≥ 4:* the only new features are the factor e^{My} and Ric = (m−1)g; both are treated correctly.
7. *Where convexity enters:* q ≥ 0 in Step 1 (sign of the quadratic term) and in Lemma 3. Without it the statement is false (part (iii) on the sheet, n = 3).

## 4. Fixes (all minor)
- **G1.** "The proof here is independent of [A1]": it uses two elementary facts from [A1], Lemma 4.1 (formula (1.2)) and the first part of Lemma 5.1. Say "independent of the blow-up argument of [A1]".
- **G2.** Remark 2: the printed formula is Lemma 1 plus a total derivative: add d/dt[ρy_n²a/√(1+a²)] with a = ⟨v,τ⟩, y_n = ⟨v,u⟩ (I recomputed it; the two integrands differ exactly by this derivative).
- **G3.** Lemma 2: replace "read the product as a limit in s" by the polynomial ∏_{j<k/2}(s/2−j).
- **G4.** (5.1): the trace of D²ϑ over T_θS_u is the trace over θ^⊥ minus D²ϑ(u,u), so it is smooth in u ∈ S_θ.
- **G5.** Remark 3: keep the numerical values and the count of constants off the sheet. In view of audit A2, Section 5, 𝒯(K) can be negative; the right target is 𝒯(K) ≥ −cD.

## 5. Novelty (22 December 2026)
Searches of parts 1 and 2, and 14 further arXiv queries (surface area, intrinsic volumes and quermassintegrals of sections; constant surface area of sections; stability and local uniqueness near the Euclidean ball; Funk transform and convex bodies). Known for n ≥ 4: analytic deformations (Rusu 2008, Theorem 7, sections of every dimension) and polytopes among themselves (Yaskin 2010). Related but different, both for C²-small perturbations: Makai–Martini, arXiv:1602.00959 (quermassintegrals of sections by supporting planes of a given body) and arXiv:1507.01467 (largest sections). No local theorem for convex bodies was found. The problem of Gardner contains the question for all n. **Verdict: new as far as we can tell.**

## 6. Accepted wording for the sheet N114

```latex
\textbf{Theorem 4 (all dimensions).} For every $n\ge3$ there is $\varepsilon_n>0$ such that every origin-symmetric convex body $K\subset\R^n$ with $(1-\varepsilon_n)rB\subset K\subset(1+\varepsilon_n)rB$ for some $r>0$, all of whose sections by hyperplanes through the origin have the same surface area, is a ball. The same is true for sections by $i$-dimensional subspaces, $2\le i<n$, with a constant $\varepsilon_{n,i}>0$ (for $i=2$ the surface area is the perimeter).

\emph{Proof.} The second statement follows from the first one, applied in all $(i+1)$-dimensional subspaces. Let $S=S^{n-1}$, $m=n-1$, $M=n-2$, $S_u=S\cap u^\perp$, $\omega$ the measure of $S_u$, $R$ the Funk transform (integration over $S_u$), $\mathcal Cb(\theta)=\frac12\int_S|\langle\theta,u\rangle|b(u)\,d\sigma(u)$, $\rho_K=e^y$, $p=e^{-y}$, $v=\nabla y$, $X=|v|^2$, and let $v_u$ be the part of $v$ orthogonal to $u$. The surface area of $K\cap u^\perp$ is $s_K(u)=\int_{S_u}e^{My}(1+|v_u|^2)^{1/2}d\theta$. We may assume that $s_K\equiv\omega$ and $|y|\le\varepsilon$; then $|v|\le C\sqrt\varepsilon$. For $w=\mathcal Cb$ one has $\int_{S_\theta}u\otimes u\,b(u)\,du=\nabla^2w+wg$ on $\theta^\perp$, so $R=(\Delta+m)\mathcal C$. In (1) and (2) one replaces the norm of $K$ by its mollifications by rotations, which are again norms; all constants are uniform, and only first derivatives of $y$ remain in the limit.

\emph{(1) Energy.} Write $(1+|\xi|^2)^{1/2}=1+\frac12|\xi|^2-\vartheta(\xi)$, $0\le\vartheta(\xi)\le\frac18|\xi|^4$, and integrate $s_K=\omega$ against $b=\mathcal C^{-1}p$. As $\int Rb=\omega\int b$ and $\int_{S_\theta}|v_u|^2b\,du=X\operatorname{tr}q-q(v,v)\ge0$ for $q=\nabla^2p+pg\ge0$ (convexity), one gets
\[
m\int_Sp\,d\sigma\ \ge\ \int_Se^{My}(\Delta p+mp)\,d\sigma-\mathcal N=\int_S(m+MX)\,e^{(M-1)y}\,d\sigma-\mathcal N,
\]
where $\mathcal N=\int_S\int_{S_\theta}e^{My}\vartheta(v_u)\,b(u)\,du\,d\sigma(\theta)$.

\emph{(2) The remainder: $|\mathcal N|\le C\varepsilon\log\frac1\varepsilon\int X$.} As $\mathcal C^{-1}=(\Delta+m)R^{-1}$, $\mathcal N=\int_S(R^{-1}p)\,(\Delta+m)J\,d\sigma$ with $J(u)=\int_{S_u}e^{My}\vartheta(v_u)\,d\theta$. Two derivatives with respect to rotations of $u^\perp$ and one integration by parts give an exact formula: $(\Delta+m)J(u)=\int_{S_u}A(\theta,u)\,d\theta$, where $A$ contains the second derivatives $H=\nabla^2y$ linearly with coefficients $O(X^2)$, and quadratically only through $2\times2$ minors of $H$, with coefficients $O(X)$; the same bounds hold for all derivatives of $A$ in $u\in S_\theta$. Convexity controls the minors: $H=g+v\otimes v-e^yq$ with $q\ge0$, and integration by parts, with $\operatorname{div}((\operatorname{tr}q)g-q)=0$, yields $\int X(1+|H|+|H\wedge H|)\le C\int X$. Finally $R^{-1}$ is a multiple of the analytic continuation to $s=-m$ of the operator with the kernel $|\langle x,u\rangle|^s$; therefore, for even $h$, smooth $G$ on $S_\theta$, $0<r_0\le\frac12$ and some $N=N(n)$,
\[
\Bigl|\int_{S_\theta}G\,R^{-1}h\,du\Bigr|\le C\|G\|_{C^N}\Bigl(\|h\|_\infty\log\tfrac1{r_0}+r_0\|\nabla h\|_\infty\Bigr).
\]
Write $R^{-1}p=\frac1\omega+R^{-1}(p-1)$. The constant contributes $\frac m\omega\int J=O(\int X^2)$, because $\int\Delta J=0$. For the second part take $h=p-1$, $G=A(\theta,\cdot)$ and $r_0=\sqrt\varepsilon$.

\emph{(3) Conclusion.} Let $D$ and $Y$ be the means of $X$ and $y^2$ over $S$. The mean value of $s_K$ gives $\operatorname{avg}[e^{My}(1+\frac M{2m}X)]\ge1$. With (1), (2) and Taylor's formula, $Y\ge(\frac1{2m}-o(1))D$ as $\varepsilon\to0$. On the other hand $|\operatorname{avg}y|\le C(D+Y)$, and the first nonzero eigenvalue of $-\Delta$ on even functions is $2m+2$, so $Y\le(\frac1{2m+2}+o(1))D$. Hence $D=0$ for small $\varepsilon$. $\square$

For $n=3$ this is another proof of Theorem~1; it uses no compactness, so $\varepsilon_n$ could be computed.
```

Credits: "Theorem 4 is new as far as we can tell. Analytic deformations of the ball: Rusu [Rus08, Theorem 7]; polytopes: Yaskin [Yas10]."
What remains open for n ≥ 4: convex bodies that are not close to a ball; other intrinsic volumes of the sections. Not to be claimed: a stability estimate in dimensions n ≥ 4 (it is not in the file).

## 7. Programs (`code_audit_A3/`, evidence only)
`check_lemma1.py` (Lemma 1, n = 3, 4, 5); `check_energy_n4.py` (energy identity behind Step 1 and the mean value of Step 2 for a body of revolution in R⁴: agreement to 3·10⁻⁸ of 59.28); `check_lemmas.py`: (a) multipliers in Lemma 2; (b) Lemma 3 for norms approaching polytopes; (c) Lemma 4 for rotated regular polygons in R⁴ with 24 to 192 edges: 𝒩/∫X between 2·10⁻³ and 3·10⁻⁵, at most 0.05·ε log(1/ε).
