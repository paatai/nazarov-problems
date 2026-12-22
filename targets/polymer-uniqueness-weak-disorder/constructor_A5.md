Curated by Paata Ivanisvili

# N214, fifth part: Poissonian forcing (a non-Gaussian case)

Problem N214, item (3) of "What remains open" on the sheet (non-Gaussian forcing). Constructor report A5; it uses `constructor_A.md` ([A]) and `constructor_A2.md` ([A2]).
Started 00:07 PT, Tuesday 22 December 2026. Finished: see `MAIN_READY.txt`.

## 1. Status

**PROVED.** For the Brownian polymer in a space-time Poisson environment (Comets–Yoshida), i.e. for the viscous Hamilton–Jacobi equation with Poissonian kicks, d ≥ 3, attractive points (β > 0), in the whole L² region λ² < γ_d, λ = e^β−1: the same results as in [A2], Theorem 5: on one event of probability one, for every fixed environment and all velocities at once, existence and uniqueness (up to a factor) of the global solution, classification of all positive solutions, almost sure pullback attraction for all sublinear data, almost sure attraction as t → ∞ for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1. Times are restricted to Z; this is no loss for uniqueness (Remark after Theorem 11).

*What is new compared with [A2]:* the negative moments (W3), for which the Gaussian isoperimetric inequality is replaced by the convex distance inequality on Poisson space (Reitzner), and the crude bounds, because the kernel is not continuous in time.

*Not claimed:* β < 0 (repulsive points): there I have no bound for the negative moments; everything else in the proof works for both signs. Weak disorder beyond the L² region. Forcing that is correlated in time.

## 2. Claims

> **Setting.** d ≥ 3. η: Poisson random measure on R×R^d with intensity ds dz. U(x): closed ball of volume 1 around x. V_{s,t}(X) = {(r,z) : s < r ≤ t, z ∈ U(X_r)}. β > 0, λ = e^β−1, e_{s,t}(X) = exp(βη(V_{s,t}(X))−λ(t−s)). 𝒵^{y,t}_{x,s} = E_Xe_{s,t}(X), X the Brownian bridge from (x,s) to (y,t); Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}. v₀(z) = |U(0)∩U(z)|, γ_d = sup{γ : E exp(γ∫_0^∞v₀(√2B_r)dr) < ∞}. Hypothesis: λ² < γ_d.
> A *positive solution on {k ∈ Z : k < k₀}*, k₀ ∈ Z∪{∞}, for a fixed η: u : R^d×{k < k₀} → (0,∞), Borel in space, u(y,l) = ∫u(x,k)Z^{y,l}_{x,k}dx for all integers k < l < k₀, y ∈ R^d.
>
> **Theorem 11.** There is an event Ω₀ of probability one such that for every η ∈ Ω₀ the assertions (0)–(vi) of `blind_statements_A5.md` hold. In words: (0) positivity, finiteness and Chapman–Kolmogorov equation for all integer times and all x, y; (i) for every v ∈ R^d a positive global solution 𝒦_v, 𝒦_v(0,0) = 1, continuous in (v,y), with |ln𝒦_v(y,k)+v·y−½|v|²k| ≤ C(η)+m ln(1+|v|+|y|+|k|); (ii) Z^{y,k}_{x,−T}/Z^{0,0}_{x,−T} → 𝒦_v(y,k) as T → ∞, −x/T → v, locally uniformly in (v,y); (iii) every positive solution on {k < k₀} is ∫𝒦_vμ(dv) with exactly one measure μ; (iv) if −ln u(±R_je_i,k₁) ≥ ±b_iR_j−o(R_j) along sequences R_j → ∞ for all i and both signs, then u = c𝒦_b; (v) pullback attraction for |ln f_T+b·x| ≤ ψ(|x|), ψ(r) = o(r); (vi) attraction as k → ∞ for |ln f+b·x| ≤ A(1+|x|)^σ, σ < 1.

*Remark (real times).* If u is a positive solution for all real times s < t < k₀, then its restriction to Z is a positive solution in the sense above, and it determines u by u(y,t) = ∫u(x,k)Z^{y,t}_{x,k}dx, k < t. So the uniqueness statements hold for solutions in real time as well.

## 3. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 11 | [proved], Section 4 |
| β < 0 | [conditional on (W3)] |

## 4. Proofs

Constants depend on d, β and named parameters; C(η) is random and finite.

### 4.1 (W1), (W2), (W3)

For a finite union I of bounded intervals (open on the left, closed on the right) let V_I(X) = {(r,z) : r ∈ I, z ∈ U(X_r)}, e_I(X) = exp(βη(V_I(X))−λ|I|), 𝓩_I[𝐏] = E^𝐏e_I(X). Since |V_I(X)| = |I|, E e_I(X) = 1; and for two paths, with D = V_I(X)∩V_{I'}(X̃), |D| = ∫_{I∩I'}v₀(X_r−X̃_r)dr,
 E[e_I(X)e_{I'}(X̃)] = exp((e^{2β}−1)|D|+(e^β−1)(|I|+|I'|−2|D|)−λ(|I|+|I'|)) = exp(λ²|D|).
So [A] (4.1) holds with R replaced by v₀ and β² by λ²:

(4.1) E(𝓩_I[𝐏]𝓩_{I'}[𝐏']) = E^{𝐏⊗𝐏'}exp(λ²∫_{I∩I'}v₀(X_r−X̃_r)dr).

v₀ is continuous, 0 ≤ v₀ ≤ 1, with compact support. In [A2], Section 4.6 the proofs of (a)–(e), (W1) and (W2) use the noise only through this formula and through the bounds R ≥ 0, R bounded, continuous, of compact support. So they give (W1) (p = 2) and (W2) (θ = 1/8) for the Poisson environment with λ² < γ_d, and, for some γ' > λ² and C₀,

(4.2) E^{𝐏⊗𝐏}exp(γ'∫_Jv₀(X_r−X̃_r)dr) ≤ C₀

for all laws 𝐏 of Brownian bridges and of Brownian motions with drift (forward or backward) on bounded intervals J.

**Lemma P1 ((W3)).** Let β > 0. For all these laws 𝐏 and all 0 < ε < ½: P(𝓩_J[𝐏] ≤ ε) ≤ C exp(−c ln²(1/(2ε))), with C, c > 0 independent of 𝐏 and J. So all negative moments are bounded, uniformly in 𝐏, J.

*Proof.* For R₁ > 0 let 𝓩^{(R₁)} = E^𝐏[e_J(X);|X_r| ≤ R₁ for all r ∈ J]. It is a function of the restriction of η to E = \bar J×B(0,R₁+1+r_d) (r_d the radius of U), which has finite intensity, and 𝓩^{(R₁)} ↑ 𝓩_J[𝐏] as R₁ → ∞. Let R₁ be so large that E𝓩^{(R₁)} ≥ ¾. We write 𝓩(ξ) for the value of 𝓩^{(R₁)} at the configuration ξ, a finite counting measure on E. Let μ_ξ be the polymer measure, i.e. the law with density e_J(X)1{|X| ≤ R₁}/𝓩(ξ) with respect to 𝐏, and h_ξ(p) = μ_ξ(p ∈ V_J(X)) for p ∈ E.
*A typical set.* By (4.1), (4.2) E𝓩(η)² ≤ C₀, so P(𝓩(η) ≥ ½) ≥ (E𝓩−½)²/E𝓩² ≥ 1/(16C₀). Further, 𝓩(η)²∫h_η²dη ≤ E^{𝐏⊗𝐏}[e_J(X)e_J(X̃)η(V_J(X)∩V_J(X̃))], and its expectation is e^{2β}E^{𝐏⊗𝐏}[|D|e^{λ²|D|}] ≤ C₁, D = V_J(X)∩V_J(X̃) (differentiate the Laplace transform of η(D); use (4.2)). With K = 32C₀C₁ the set 𝒜 = {𝓩(η) ≥ ½, 𝓩(η)²∫h_η²dη ≤ K} has probability ≥ 1/(32C₀), and ∫h_η²dη ≤ 4K on 𝒜.
*Comparison.* Let η ∈ 𝒜 and let ξ be a configuration with 𝓩(ξ) ≤ ε. Let η∖ξ = (η−ξ)^+ be the set difference with multiplicity. As β > 0, 𝓩 is nondecreasing in the configuration, and η−η∖ξ ≤ ξ. By Jensen's inequality
 ε ≥ 𝓩(ξ) ≥ 𝓩(η−η∖ξ) = 𝓩(η)E^{μ_η}exp(−β(η∖ξ)(V_J(X))) ≥ ½exp(−β∫h_ηd(η∖ξ)),
 so ∫h_ηd(η∖ξ) ≥ β^{−1}ln(1/(2ε)). The function α = h_η/(4K)^{1/2} satisfies ∫α²dη ≤ 1. Hence the convex distance d(η,𝓑) = sup{inf_{ξ∈𝓑}∫α d(η∖ξ) : α ≥ 0, ∫α²dη ≤ 1} of η ∈ 𝒜 from 𝓑 = {ξ : 𝓩(ξ) ≤ ε} is ≥ s := ln(1/(2ε))/(2βK^{1/2}).
*Concentration.* For a Poisson process with finite intensity measure P(η ∈ 𝓑)P(d(η,𝓑) > s') ≤ e^{−s'^2/4} for every measurable 𝓑 and s' ≥ 0 (M. Reitzner, Electron. Commun. Probab. 18 (2013), no. 96, Theorem 1.1; read in arXiv:1306.0693v1). With s' ↑ s we get P(𝓩(η) ≤ ε) ≤ 32C₀e^{−s²/4}. Since 𝓩_J[𝐏] ≥ 𝓩^{(R₁)}, the claim follows. ∎

So hypothesis (W) of [A2] holds for this model.

### 4.2 Crude bounds at integer times

**Lemma P2.** On an event Ω₁ of probability one: (0) holds, and there are C(η) and m = m(d) with (𝒵^{y,l}_{x,k})^{±1} ≤ C(η)(1+|k|+|l|+|x|+|y|)^m for all integers k < l, x, y ∈ R^d.

*Proof.* *Unit time steps.* Let x ∈ Q_z, y ∈ Q_{z'} (Q_z = z+[0,1)^d). The bridge from (x,k) to (y,k+1) is X_r = X⁰_r+(x−z)(k+1−r)+(y−z')(r−k), X⁰ the bridge from (z,k) to (z',k+1). So |X−X⁰| ≤ 2√d, and V_{k,k+1}(X) is contained in the tube V^+ of radius r_d+2√d around X⁰. As β > 0, e^{−λ} ≤ 𝒵^{y,k+1}_{x,k} ≤ 𝒵^+_{k,z,z'} := E_{X⁰}e^{βη(V^+)}, and E(𝒵^+_{k,z,z'})^r ≤ exp((e^{rβ}−1)|V^+|) ≤ C_r for every r ≥ 1. By the Borel–Cantelli lemma (r large) a.s. 𝒵^+_{k,z,z'} ≤ C(η)(1+|k|+|z|+|z'|)^{1/2} for all k, z, z'.
*Chapman–Kolmogorov equation.* V_{k,l}(X) is the disjoint union of V_{k,j}(X) and V_{j,l}(X), so (0) holds for every η by the Markov property of the bridge (as an identity in [0,∞]).
*l−k = 2.* 𝒵^{y,k+2}_{x,k} = E[𝒵^{X_{k+1},k+1}_{x,k}𝒵^{y,k+2}_{X_{k+1},k+1}] over the Gaussian variable X_{k+1}; so the bounds follow from the first step. *l−k ≥ 3.* As in [A2], Lemma B2, with k+1, l−1 instead of k, l there: Σ_{k<l}∫∫(1+|k|+|l|+|z|+|w|)^{−2d−4}(𝒵^{w,l}_{z,k}+(𝒵^{w,l}_{z,k})^{−1})dzdw has finite mean by Lemma P1, and the first and the last unit time step are bounded above and below by the first part of the proof. ∎

Fix η ∈ Ω₁. *Lemmas B3 and B4* of [A2] hold for integer times l, l+t', T', T (T' ≥ 2T; the intermediate times l−2^kT are integers), with the same proofs: they use the kernel only through (0) and the polynomial bounds.

**Lemma P3 (instead of [A2], Lemma B5).** Let s ∈ Z, and suppose that for a.e. x ∈ R^d the functions u_{T,v}(x,s) := Z^{x,s}_{−vT,−T}/Z^{0,0}_{−vT,−T} converge as N ∋ T → ∞, uniformly for |v| ≤ ϖ, for every ϖ. Then for every t > s, t ∈ Z, u_{T,v}(y,t) converges for all y, v, uniformly on compact sets, and the limits satisfy 𝒦_v(y,t) = ∫𝒦_v(x,s)Z^{y,t}_{x,s}dx.

*Proof.* u_{T,v}(y,t) = ∫u_{T,v}(x,s)Z^{y,t}_{x,s}dx. By Lemma B4 and [A2] (4.1), u_{T,v}(x,s) ≤ C(η,s,ϖ)(1+|x|)^{m'}e^{2ϖ|x|} for |v| ≤ ϖ and T ≥ T(s), and sup_{|y|≤ϖ}Z^{y,t}_{x,s} ≤ C(η,s,t,ϖ)e^{−|x|²/(4(t−s))} by Lemma P2. So sup_{|v|,|y|≤ϖ}|u_{T,v}(y,t)−u_{T',v}(y,t)| ≤ ∫sup_{|v|≤ϖ}|u_{T,v}(x,s)−u_{T',v}(x,s)|sup_{|y|≤ϖ}Z^{y,t}_{x,s}dx → 0 as T, T' → ∞ by dominated convergence; and the equation passes to the limit. ∎

*Continuity.* For η ∈ Ω₁ without points at integer times (a.s.) (x,y) ↦ 𝒵^{y,l}_{x,k} is continuous: by the representation of the bridge above η(V_{k,l}(X)) is, for fixed (x,y), for almost every path continuous at (x,y) (a point (r,z) of η, k < r < l, lies on the boundary of U(X_r) with probability 0), and there is a local majorant, integrable by the bounds of Lemma P2 applied to the enlarged tubes (a.s. finite simultaneously for all z, z', k, l, by the first moments). So u_{T,v}(y,t) is continuous in (v,y), and so are its locally uniform limits.

### 4.3 The main proposition

Section 4.2 of [A2] applies with the following conventions: l, t', T, T' are integers, and L_j is replaced by the integer ⌈T^{1/4+j/(4N)}⌉, 0 ≤ j ≤ N (the rounding changes L_j by a factor 1+O(T^{−1/4}) and no estimate). The noise in disjoint time windows is independent; all other properties of the noise enter through (0), (W1)–(W3), Lemma P2 and Lemmas B3, B4. The local windows τ_j = √ℓ_j need not be integers. So Proposition B11 holds.

### 4.4 Proof of Theorem 11

*Limits.* Let s ∈ Z and x ∈ R^d be fixed. As in [A2], Section 4.3 (Proposition B11 with l = 0, e₁ = (x,s), T = 2^k), a.s. u_{T,v}(x,s) converges as T → ∞, uniformly for |v| ≤ ϖ. By Fubini's theorem a.s. this holds for a.e. x ∈ R^d, for all s ∈ Z and ϖ ∈ N. Lemma P3 gives the functions 𝒦_v(y,t) for all (v,y,t) ∈ R^d×R^d×Z, their continuity in (v,y), and the equation 𝒦_v(y,t) = ∫𝒦_v(x,s)Z^{y,t}_{x,s}dx, s < t. The bounds in (i) follow from Lemma B4 as in [A2], and (ii) is proved.
*(iii), (iv), (v).* [A], Theorem D and its proof are used with integer times only. In Step 2 let t ≤ k₀−2 and t_* ≤ k₀−2 and take t' = k₀−1 (if k₀ = ∞: t' = max(t,t_*)+1); this gives the representation u = ∫𝒦_vμ(dv) for all times ≤ k₀−2, and for the time k₀−1 it follows from u(y,k₀−1) = ∫u(x,k₀−2)Z^{y,k₀−1}_{x,k₀−2}dx and Tonelli's theorem. Of the continuity of the kernel only the continuity of 𝒦_v(y,t) in v is used. Steps 3, 4 and 5 are unchanged (T ∈ N).
*(vi).* As in [A2], Section 4.4, with base times k ∈ N and t = k+1; the bounds for Z^{y,k+1}_{w,k} are those of Lemma P2. ∎

## 5. Bearing on the sheet; what stays open

This gives a non-Gaussian forcing for which the conjecture holds in the whole L² region, in the almost sure form. Open: β < 0; the rest of weak disorder for Poisson environments (the adaptation of `constructor_A3.md` would need a substitute for hypercontractivity to have p* > 1+2/d strictly, and (W3)); forcing that is correlated in time.

## 6. Literature and novelty

The model: F. Comets, N. Yoshida, *Brownian directed polymers in random environment*, Comm. Math. Phys. 254 (2005), 257–287. In d = 1 the one force–one solution principle for the Burgers equation with Poissonian forcing is due to Bakhtin, Cator and Khanin (J. Amer. Math. Soc. 27 (2014), 193–238; inviscid case). For d ≥ 3 and Poissonian forcing we found no result on global solutions. Opened for this part: M. Reitzner, arXiv:1306.0693v1, Section 1. The lower tail estimate by the convex distance is the Poisson version of Talagrand's and Carmona–Hu's argument; for this model we did not find it in the literature, but did not search for it systematically. Theorem 11: NEW AS FAR AS WE CAN TELL.

## 7. What an auditor should attack hardest

1. Lemma P1: monotonicity in the configuration (β > 0), the inequality 𝓩(ξ) ≥ 𝓩(η−η∖ξ), and the direction in which the convex distance is used (the weight function depends on η ∈ 𝒜, the distance is to 𝓑).
2. The truncation to finite intensity, uniformity of C₀, C₁ in 𝐏, J.
3. Lemma P2: the enlarged tubes; all moments of 𝒵^+.
4. Lemma P3: domination.
5. That [A2], Section 4.6 (a)–(e), (W1), (W2) really use only (4.1).

## 8. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Poissonian forcing.}
Let $\eta$ be a Poisson random measure on $\mathbb R\times\mathbb R^d$, $d\ge3$, with intensity $ds\,dz$, let $\beta>0$, and let the forcing consist of
kicks: at a point $(r,z)$ of $\eta$ the solution $u$ of the heat equation is multiplied by $e^{\beta}$ on the ball of volume $1$ around
$z$ (Brownian polymers in Poisson environment). In the whole $L^2$ region $(e^\beta-1)^2<\gamma_d$ all statements of the theorem above hold,
with times restricted to $\mathbb Z$: for almost every environment and all $b\in\mathbb R^d$ at once there is up to a factor exactly one positive
global solution with $-\ln u(x,0)=b\cdot x+o(|x|)$, all positive global solutions are mixtures of these, and the attraction statements
hold almost surely. The proof is the same; the negative moments of the partition function come from the convex distance inequality on
Poisson space (Reitzner).
```

## Errata after the audit (22 December 2026, 01:48 PT)

The hostile audit (`audit_hostile_B.md`) and the blind reconstruction (`blind_reconstruction_A2.md`) found no error in a proof. The following corrections concern the text around the theorems. The labels F1–F8 are those of the audit.

- **F8.** Section 8: attraction as the time tends to infinity is proved along integer times. Uniqueness and the classification of all positive solutions hold also for solutions in real time, because such a solution is determined by its values at integer times.
- The sheet N214 uses its own text; it replaces Section 8.
