Curated by Paata Ivanisvili

# Hostile audit A3 of `busemann-petty-5-r3/constructor_A3.md` (N112, N113: the inequality (I) near ellipsoids, all n ≥ 3)

Audited file: `constructor_A3.md`, md5 f28874828603883890c1c2a9f52fa967. Start 14:18 PT, 22 December 2026. **Final version, 14:38 PT.** Own programs: `code_audit_A3/`. Read for the comparison: `volume-product-global/constructor_A4.md`, `constructor_A5.md`, `volume-product-intersection-body/constructor_A2.md`, the sheets N112 and N113. No `blind_*` file of this target was opened.

Notation of the report: w = log A_K, A_K(u) = h_K(u)|K∩u^⊥|; ν and ν° are the normalized cone measures of K (as a measure on normals) and of K°; (I): 𝔼_{ν°}w ≥ 𝔼_νw.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem G** ((I) near ellipsoids, equality only for ellipsoids, all n ≥ 3) | **VALID** | new as far as I can tell |
| **Corollary**, for dν = F(A_K)dν° with F nondecreasing, and for A_K constant | **VALID** | new as far as I can tell for general F. For Problems 5 and 8 it is weaker than what is on the sheets (explicit neighbourhoods) |
| "one inequality gives both results" as a new fact | **not new** | sheet N112, item (xi)(a) (fix 1) |

No gap was found. (I) for arbitrary bodies stays open, and the report says so.

## 2. Required fixes (statements about novelty, and credits)

1. **"New are the inequality (I) near ellipsoids and the fact that one inequality gives both results."** The second half has to go. `volume-product-intersection-body/constructor_A2.md`, Theorem 1 and Corollary 2 (sheet N112, item (xi)(a)): near ellipsoids 𝒟(IK) ≤ c𝒟(K) with c < 1, 𝒟 the deficit in the Blaschke–Santaló inequality, and this one inequality gives the local theorems for Problems 5 and 8, with stability. What is really new besides (I) is the Corollary for *every* nondecreasing F. The deduction in item (xi) (Minkowski's first inequality, then Hölder's inequality) needs F to grow fast enough: for F(t) = ct^q near the ball it works for q > (n+1)/2 and fails for q < (n+1)/2 (`older_argument.py`; Problem 8 is q = n+1).
2. **Comparison.** For Problem 5 (`volume-product-global/constructor_A4.md`, Theorem 6; sheet N112, item (xiii)) and Problem 8 (`constructor_A5.md`, Theorem 10; sheet N113, item (iii)) explicit neighbourhoods are known for every n ≥ 3. The ε_n of Theorem G is not computed. Remark 4 must be changed accordingly (1.0013 for n = 3 instead of 1.001, and all n ≥ 3).
3. **Credit for the method.** The main step, Lemma 3 (ii), (iii) — moving along the arc from θ to u(θ), the bound (2/(1−s))^{n−1} for the density of the interpolated map, and the one-sided bound of the second derivative on the last part of the arc —, is the method of `volume-product-intersection-body/constructor_A2.md`, Section 3, Lemma 3, with the constant 3 in place of 2. The position without degree 2 for log ρ is Lemma 4 there. The second part of Lemma 2 (e ≥ ½D_ℓ−o(1)D) is Lemma 3 of the blind report of that target. The splitting into the degrees ≤ l and > l, together with the boundedness of the maximal function in L² for the non-smooth part, is already in the paper of Alfonseca, Nazarov, Ryabogin and Yaskin (2021), Lemmas 2 and 3.
4. *(Clarity.)* S is a matrix in 1.2 and the sphere elsewhere; ε has two meanings (1.2 and 1.3); "η smaller than a constant depending on n" should be said before the claim in (ii). In (iii) "for almost every η" is not needed: the claim with s = 1−η gives differentiability at θ_{1−η} for every η.

## 3. The points named in the task

**Order of the error terms.** Both e = 𝔼log(h/ρ) and D = 𝔼|∇log ρ|² are of second order, and every error is o(1)(D+e); there is no error of first order. I checked each one: in Lemma 1 the bracket has mean 0, so only w−𝔼w enters; ‖ψ′−φ′‖² ≤ 𝔼δ² ≤ 2εe because 0 ≤ δ ≤ 2ε; the products are ≤ Cε^{1/2}(D+e). In Lemma 2 the remainder of the Jacobian is quadratic in χ and is multiplied by φ′. In Lemma 3 (i) the error is o(1)α² pointwise. The errors o(1)e are absorbed by the term κe, κ = 1/8; this is why e is split at the end.

**Position.** The linear image is the one with (log ρ)_2 = 0. It is needed: 1+m_2 = 0 and L_2 = 2n, so the degree 2 gives nothing positive, while D would contain it. The fixed point argument in 1.2 is right (M[⟨θ,Sθ⟩] = 2S/(n(n+2)), C_n first, then ε). (I) is invariant under GL(n); I checked the three transformation rules in 1.1. Another normalization, for instance (ρ^{n−1})_2 = 0, would serve as well.

**Uniformity in the degree.** The degrees k ≤ N are treated with exact multipliers, with errors that depend on N; the degrees k > N together, with the factor c_N = max_{k>N}|m_k| → 0, which needs n ≥ 3. The order of the choices is n, η, N, j, and no constant depends on a later choice: C(n,η) = 2∫₀^{1−η}(2/(1−s))^{(n−1)/2}ds+2η(2/η)^{(n−1)/2}, C from (1.2) depends on n only. For high degrees only ½D_h is available (from T(ψ)), and this is enough.

**Bodies whose derivatives are not close to those of the ball.** This is the content of Lemma 3 (ii), (iii). PQ ≤ 1, the formula P−Q = ⟨θ−θ′,p+p′⟩ and P+Q ≤ 2+Cε|θ−θ′|² are right; so y_s is expanding up to the factor (1−s)(1−o(1)). The passage from y_s to θ_s loses O(η³+ε^{1/2}) relative to |θ−θ′|, which is small compared with 1−s ≥ η. The image measure has a density ≤ (2/(1−s))^{n−1}, so a_h is differentiable at θ_s for almost every θ. The one-sided bound a_h″ ≤ C is used in the right direction: an upper bound of a_h(u(θ)) is what −T(a_h) needs. (1.2) holds along great circles because the points of S∩u^⊥ move on curves with speed and acceleration at most 1, on which ρ^{n−1} is semiconcave.

**(I) implies both local statements.** Yes. If A_K is constant, there is equality in (I). If dν = F(A_K)dν°, then 𝔼_νw−𝔼_{ν°}w = 𝔼_{ν°}[(w−w̄)(F(e^w)−F(e^{w̄}))] ≥ 0, w̄ = 𝔼_{ν°}w, so there is equality. Problem 8: ν has a density proportional to hf_K, and hf_K = cA_K^{n+1}h^{−n}; so F(t) = c′t^{n+1}.

**Quadratic form.** Section 3 of the report: the coefficient of x_k is (1+m_k)(1−2n/L_k)−κ/2 ≥ 3/16−1/16. Right for all n ≥ 3 and k ≥ 4.

## 4. Two consequences that the report does not state (mine; short, one check only)

1. *Explicit lower bound.* The last display of the proof gives, for bodies near the ball with (log ρ_K)_2 = 0, 𝔼_{ν°}w−𝔼_νw ≥ (1/16)𝔼[|∇log ρ_K|²+log(h_K/ρ_K)]. [Otherwise there would be a sequence that contradicts it.] By Jensen's inequality |K||K°| ≥ κ_n²e^{−n𝔼log(h/ρ)}. So, without any reference to a position,
 **𝔼_{ν°}w−𝔼_νw ≥ (1/(16n))·log(κ_n²/(|K||K°|))** for all K near ellipsoids.
 For Problem 5 this is a stability statement: if c₁ ≤ h_K(u)|K∩u^⊥| ≤ c₂ for all u, then log(κ_n²/(|K||K°|)) ≤ 16n·log(c₂/c₁).
2. *A family of equations.* The equations f_Kh_K^{n+1} = c·(h_K|K∩u^⊥|)^q with q ≥ 0 have only ellipsoids as solutions near the ellipsoids, with the same ε_n for all q. q = 0 is Petty's equation (known for all bodies), q = n+1 is Problem 8, and Problem 5 is the limit q → ∞.

## 5. Own tests (evidence)

- `quadratic_form.py`: smooth bodies of revolution, n = 3, 4, 5, 7, 12, degrees 4, 6, 8 and a mixture with 10. The quotient of 𝔼_{ν°}w−𝔼_νw and Σ(1+m_k)(L_k−2n)‖φ_k‖² tends to 1 (error ≤ 7·10^{−4} at amplitude 3·10^{−4}). For degree 2 the difference is of fourth order, as it must be for ellipsoids.
- `polytopes.py`: twelve polytopes in ℝ³ with up to 1000 pairs of facets, in the position of the report; ν is then a finite sum over the facets. (I) holds; (𝔼_{ν°}w−𝔼_νw)/(D+e) is between 0.34 and 0.70 and close to 0.65 for fine polytopes (the proof gives 1/16). T(ψ)/(e+½D) → 1 and e ≥ ½D_ℓ, as in Lemma 2. The claim in Lemma 3 (ii): min |θ_s−θ′_s|/((1−s)|θ−θ′|) over 60000 pairs is 0.98, 0.97 for the finest polytopes and tends to 1. For the cube it is 0.001: the claim is a local one, as stated.
- `family.py`: the lower bound in Section 4 for smooth bodies, and for the ball without two caps and the convex hull of the ball and two points, n = 3, 4, 6, 10: the quotient is at least 12. In the linearized equations the critical exponents q are negative (−8 or less for n = 3).
- `invariance.py`: 𝔼_{ν°}w−𝔼_νw for three polytopes and three random linear images of each, with exact areas of the sections. For the seven maps with condition number ≤ 5.3 the values agree to at least four digits and converge under refinement of the grid. The two maps with condition numbers 68 and 228 are not resolved by the grid (400 × 800 points) and say nothing.
- `older_argument.py`: the exponent (n+1)/2 in fix 1, by expansion to second order and at random values.
- *n = 2 as a control:* m_6 = −1 and λ_k does not tend to 0, so the proof breaks down in two places, as it must because of the Radon curves.

## 6. Literature (14:25–14:29 PT)

arXiv queries (volume product with intersection bodies, cone-volume measure, centro-affine curvature with sections; Busemann–Petty with ellipsoid; logarithmic Minkowski), two web searches: no inequality of the type (I), and no result on the equations with general F. arXiv:2612.18368 (local dynamics of a Monge–Ampère reconstruction near the ball) is about another equation. The logarithmic Minkowski inequality (announced for all centred bodies in arXiv:2610.10152, unrefereed) does not give (I): with M = (IK)°, (I) says 𝔼_νlog(h_M/h_K) ≥ 𝔼_{ν°}log(h_M/h_K); the logarithmic Minkowski inequality bounds the left side from below, and Jensen's inequality bounds the right side from below as well, not from above.

## 7. Wording that I accept for the sheet N112 (with a pointer on N113)

```latex
\item[(xv)] \emph{A second inequality that contains Problems 5 and 8, near ellipsoids.} For an origin-symmetric convex body $K\subset\R^n$ put $A_K(u)=h_K(u)\,|K\cap u^\perp|$, and let $\nu_K$ and $\nu_K^\circ$ be the probability measures on $S^{n-1}$ that are proportional to $h_K\,dS_K$ and to $h_K^{-n}du$ (the cone measures of $K$ and of $K^\circ$). \emph{Let $n\ge3$. There is $\varepsilon_n>0$ such that}
\begin{equation*}
\int\log A_K\,d\nu_K^\circ\ \ge\ \int\log A_K\,d\nu_K ,
\end{equation*}
\emph{with equality only for ellipsoids, whenever $\mathcal E\subset K\subset(1+\varepsilon_n)\mathcal E$ for some ellipsoid $\mathcal E$.} No smoothness is assumed, and $\varepsilon_n$ is not computed. Consequence: if, for a body $K$ in this neighbourhood, $A_K$ is constant or $d\nu_K=F(A_K)\,d\nu_K^\circ$ with a nondecreasing function $F$, then $K$ is an ellipsoid. In particular this holds for the equations $f_Kh_K^{n+1}=c\,A_K^q$ with $q\ge0$, where $f_K$ is the density of $S_K$; $q=n+1$ is Problem~8, and Problem~5 is the limiting case $q=\infty$. (For Problems~5 and~8 themselves items (xi), (xiii) and problem N113 give more.) For bodies far from the ellipsoids the inequality is open; it holds in all numerical tests. If it holds, with this case of equality, for all origin-symmetric convex bodies in $\R^n$, then both problems have a positive answer in $\R^n$. \emph{Idea of the proof.} In the linear position in which $\varphi=\log\varrho_K$ has no part of degree $2$, the difference of the two sides is, up to small errors, at least a multiple of $\int|\nabla\varphi|^2d\sigma+\int\log(h_K/\varrho_K)\,d\sigma$. For harmonics of low degree $k$ this is a computation with the coefficients $(1+m_k)(k(k+n-2)-2n)$, where $m_k\ge-\frac58$ for $k\ge4$ is $n-1$ times the multiplier of the spherical Radon transform. For high degrees the difference of $\log|K\cap u^\perp|$ at a direction $\theta$ and at the normal of $K$ at the corresponding boundary point is integrated along the arc between them, as in item (xi): the interpolated maps have bounded densities except at the end of the arc, and there $\log|K\cap u^\perp|$ is semiconcave.
```

If the lower bound of Section 4 is wanted on the sheet, it should be marked as checked once.
