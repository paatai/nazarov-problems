Curated by Paata Ivanisvili

# N214: almost sure uniqueness of global solutions of the random Hamilton–Jacobi equation in weak disorder

Problem N214 (`problems/N214-uniqueness-of-global-solutions-one-force-one-sol/`). Constructor report A.
Started 22:20 PT, Monday 21 December 2026. Finished: see `MAIN_READY.txt`.

## 1. Status

**PROVED** (for small coupling β ≤ β₀(d,φ), the regime that the sheet describes as weak disorder, "d ≥ 3 and small coupling (inverse temperature) β"; forcing: white in time, white noise mollified in space by a bounded kernel φ of compact support, of any sign).
On **one** event of probability one, for **every** realisation ω in it and for **all** velocities b ∈ R^d at once:
there is a global solution with average velocity b and it is unique up to an additive constant among **all** global solutions for this ω — no stationarity, no measurability in ω, solutions that anticipate the noise are included. In fact all positive global solutions are classified: they are exactly the mixtures ∫𝒢_v μ(dv) (the Martin boundary is that of the heat equation). Solutions started at time −T from b·x+Ψ, Ψ sublinear, converge to the global solution almost surely as T → ∞, for all b and all sublinear Ψ at once. Solutions started at a fixed time from b·x+Ψ_i with |Ψ_i(x)| ≤ A(1+|x|)^σ, σ < 1, approach each other up to an additive constant almost surely as t → ∞, if β ≤ β₀(d,φ,σ).
These are the two items "almost sure versions of (A)" and "uniqueness for almost every fixed realisation, including anticipating solutions, one null set for all b" of the list of open points on the sheet.

*Not claimed:* anything for β > β₀ (the L² region is treated in `constructor_A2.md` if that file exists); forcing that is correlated in time or not Gaussian; the lattice Z^d; numerical values of β₀. Attraction *in probability* and uniqueness for solutions that do not anticipate the noise were proved before, in the whole L² region (`targets/global-solutions-she/`), and are not repeated.

## 2. Claims

> **Setting.** d ≥ 3. φ : R^d → R is bounded, measurable, with compact support; R(x) = ∫φ(x+w)φ(w)dw. W is space-time white noise on R×R^d on a complete probability space (Ω,𝓕,P); β ≥ 0; p_t(x) = (2πt)^{−d/2}e^{−|x|²/(2t)}. For s < t, x, y ∈ R^d let X be a Brownian bridge from x (time s) to y (time t), independent of W, and
>
> 𝒵^{y,t}_{x,s} = E_X exp( β∫_s^t∫φ(X_r−w)W(dr,dw) − ½β²R(0)(t−s) ),  Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}.
>
> Z is the fundamental solution of the Itô equation ∂_tu = ½Δu+βuξ, ξ(t,x) = ∫φ(x−w)W(t,dw); −ln u solves the random Hamilton–Jacobi equation.
>
> **Definition.** Fix ω and a realisation of the kernel. Let t₀ ∈ (−∞,∞]. A *positive solution on (−∞,t₀)* is a function u : R^d×(−∞,t₀) → (0,∞), u(·,s) Borel for every s, with
>
> u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}(ω)dx for all s < t < t₀, y ∈ R^d.  (1)
>
> For t₀ = ∞: a *positive global solution*. Nothing is assumed about the dependence of u on ω.
>
> **Theorem 1.** There is β₀ = β₀(d,φ) > 0 such that for 0 ≤ β ≤ β₀ the kernel has a version that is continuous and positive on {s < t}, and there is an event Ω₀, P(Ω₀) = 1, such that for every ω ∈ Ω₀:
> (0) Z^{y,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{y,t}_{z,r}dz for all s < r < t, x, y.
> (i) There is a continuous (v,y,t) ↦ 𝒢_v(y,t) > 0 on R^d×R^d×R such that every 𝒢_v is a positive global solution and |ln𝒢_v(y,t)+v·y−½|v|²t| ≤ C(ω)+ln(1+|v|+|y|+|t|).
> (ii) Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒢_v(y,t)/𝒢_v(0,0) as s → −∞, x/s → v, uniformly for (v,y,t) in compact sets.
> (iii) For every t₀ ∈ (−∞,∞] and every positive solution u on (−∞,t₀) there is exactly one Borel measure μ on R^d with u(y,t) = ∫𝒢_v(y,t)μ(dv), y ∈ R^d, t < t₀.
> (iv) Let b ∈ R^d, let u be a positive solution on (−∞,t₀), t₁ < t₀, and suppose that for every i ≤ d and both signs there is a sequence R_k → ∞ with −ln u(±R_ke_i,t₁) ≥ ±b_iR_k−o(R_k). Then u = c𝒢_b with a constant c > 0. In particular, for every b there is, up to a positive factor, exactly one positive global solution with −ln u(x,0) = b·x+o(|x|).
> (v) For every b ∈ R^d, every locally bounded ψ ≥ 0 with ψ(r)/r → 0 (r → ∞) and all Borel f_T (T ≥ 1) with |ln f_T(x)+b·x| ≤ ψ(|x|), the functions u_T(y,t) = ∫f_T(x)Z^{y,t}_{x,−T}dx satisfy u_T(y,t)/u_T(0,0) → 𝒢_b(y,t)/𝒢_b(0,0) as T → ∞, locally uniformly in (y,t).
>
> **Theorem 2.** For every σ ∈ (0,1) there is β₀(σ) = β₀(d,φ,σ) ∈ (0,β₀] such that for 0 ≤ β ≤ β₀(σ), on an event of probability one, for all b ∈ R^d, s ∈ R, A, ϖ < ∞ and all Borel f with |ln f(x)+b·x| ≤ A(1+|x|)^σ: with u(y,t) = ∫f(x)Z^{y,t}_{x,s}dx,
> sup_{|y|≤ϖ}| ln[u(y,t)/u(0,t)] − ln[𝒢_b(y,t)/𝒢_b(0,t)] | → 0 as t → ∞ (at a rate t^{−κ}, κ = κ(σ) > 0).
>
> **Corollary 3 (one-sided polymers).** Let 0 ≤ β ≤ β₀, ω ∈ Ω₀. A *one-sided polymer ending at (y,t)* is the law of a process (X_r)_{r<t} such that for s < r₁ < … < r_n < t the conditional law of (X_{r₁},…,X_{r_n}) given (X_q)_{q≤s} has the density ∏_{i=0}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i}/Z^{y,t}_{x₀,s}, x₀ = X_s, r₀ = s, (x_{n+1},r_{n+1}) = (y,t). Then for every (y,t) and every v ∈ R^d there is exactly one one-sided polymer ending at (y,t) with X_s/s → v in probability (s → −∞), and every one-sided polymer ending at (y,t) is a mixture of these.
>
> **Corollary 4 (the statement of the conjecture).** Let Φ = −ln u; call Φ a global solution of the Hamilton–Jacobi equation if u is a positive global solution. Let 0 ≤ β ≤ β₀ and ω ∈ Ω₀. For every b ∈ R^d the function Φ_b = −ln𝒢_b is a global solution with Φ_b(x,t) = b·x−½|b|²t+O(ln(2+|x|+|t|)), and every global solution Φ with Φ(x,t₁) = b·x+o(|x|) at one time t₁ equals Φ_b+const. If Φ_T solves the equation for t > −T with Φ_T(x,−T) = b·x+Ψ(x), Ψ Borel, locally bounded, Ψ(x) = o(|x|), then Φ_T(y,t)−Φ_T(0,0) → Φ_b(y,t)−Φ_b(0,0) locally uniformly as T → ∞. If β ≤ β₀(σ) and Φ₁, Φ₂ solve the equation for t > 0 with Φ_i(x,0) = b·x+Ψ_i(x), |Ψ_i(x)| ≤ A(1+|x|)^σ, then, on the event of Theorem 2, [Φ₁(y,t)−Φ₁(0,t)]−[Φ₂(y,t)−Φ₂(0,t)] → 0 as t → ∞, locally uniformly in y.

## 3. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 1 (0)–(v) | [proved], Sections 4.1–4.5 |
| Theorem 2 | [proved], Section 4.6 |
| Corollary 3 | [proved], Section 4.7 |
| Corollary 4 | [proved], immediate from Theorems 1, 2 |
| Theorem D (deterministic: kernel estimates ⇒ classification), Section 4.4 | [proved] |
| Remarks on larger β in Section 5 | not claims |

## 4. Proofs

**The idea.** For a fixed realisation, all positive solutions are controlled by the ratios Z^{y,t}_{x,−T}/Z^{0,0}_{x,−T} for *all* starting points x, and T → ∞. For one x this ratio is close to its limit because the point-to-point partition function factorizes into a factor that depends on the noise near (x,−T), which cancels in the ratio, and a factor that depends on the noise near the end; the error is a power of T in L². For small β hypercontractivity gives the same power in L^p with p as large as we like, so that a union bound over the T^{C} relevant starting points is possible. The rest is a deterministic argument of Martin–Widder type.

### 4.0 Conventions

C, c > 0 denote constants that depend only on d and φ (other dependences are indicated); C(ω), c(ω) > 0 are finite random constants; all of them may change from line to line. We assume R(0) = ‖φ‖²_{L²} > 0 (otherwise 𝒵 = 1 and the claims are the special case β = 0). Let supp φ ⊂ B(0,ϱ/2). R is continuous, R(x) = 0 for |x| > ϱ, and |R| ≤ R(0). Put V = R(0)1_{\{|x| ≤ ϱ\}}, so |R| ≤ V.

*Wick exponentials.* For h ∈ L²(R×R^d) let W(h) be the Wiener integral and :e^{βW(h)}: = exp(βW(h)−½β²‖h‖²). Then E:e^{βW(h)}::e^{βW(h')}: = exp(β²⟨h,h'⟩).

*Laws.* We use three types of processes, with values in R^d; B is a standard Brownian motion, B_0 = 0:
 (Br) 𝐏^{y,t}_{x,s}: the Brownian bridge on [s,t] from x to y;
 (−) 𝐏^−_{y,t,a}: X_r = y−a(t−r)+B_{t−r}, r ∈ (−∞,t];
 (+) 𝐏^+_{x,s,a}: X_r = x+a(r−s)+B_{r−s}, r ∈ [s,∞).

*Partition functions.* Let I be a finite union of compact intervals and 𝐏 the law of a continuous process on I. For X ∈ C(I;R^d) let h_{I,X}(r,w) = 1_I(r)φ(X_r−w). Then ‖h_{I,X}−h_{I,X'}‖² = 2∫_I(R(0)−R(X_r−X'_r))dr, so X ↦ h_{I,X} ∈ L² is continuous and X ↦ W(h_{I,X}) is continuous in probability; hence (X,ω) ↦ W(h_{I,X})(ω) has a jointly measurable version. Put

 𝓩_I[𝐏] = 𝓩^β_I[𝐏] = E^𝐏:exp(βW(h_{I,X})):.

By Fubini, E𝓩_I[𝐏] = 1 and

(4.1) E(𝓩_I[𝐏]𝓩_{I'}[𝐏']) = E^{𝐏⊗𝐏'}exp(β²∫_{I∩I'}R(X_r−X'_r)dr).

In particular 𝒵^{y,t}_{x,s} = 𝓩_{[s,t]}[𝐏^{y,t}_{x,s}]. If I = I₁∪I₂ (disjoint interiors) and 𝐏 = 𝐏₁⊗𝐏₂ is a product of laws on I₁ and I₂, then 𝓩_I[𝐏] = 𝓩_{I₁}[𝐏₁]𝓩_{I₂}[𝐏₂].

### 4.1 Second moments

Let g(m) = min(1, C_dϱ^dm^{−d/2}), where C_d is such that P(|N| ≤ ϱ) ≤ g(m) for every Gaussian vector N in R^d with covariance matrix ≥ m·Id and any mean. As d ≥ 3, K := 2R(0)∫_0^∞g(m)dm < ∞. Put **β₁ := (4K)^{−1/2}**.

**Lemma 1.** Let X, X' be independent, each of one of the types (Br), (−), (+), and let J be a closed interval, bounded or not, on which both are defined. If 0 ≤ λ ≤ 1/(2K), then
 E exp(λ∫_JV(X_r−X'_r)dr) ≤ 2, and E[exp(λ∫_JV(X_q−X'_q)dq) | X_r,X'_r] ≤ 4 for every r ∈ J.

*Proof.* Let s₀ < t₀ be the end points of J (possibly infinite). Let r₁ < r in J. Given (X_q)_{q≤r₁}, the vector X_r is Gaussian with covariance ≥ ½min(r−r₁,t₀−r)·Id. Indeed, for type (Br) on [s,t] it is a bridge from X_{r₁} to y, with variance (r−r₁)(t−r)/(t−r₁) ≥ ½min(r−r₁,t−r), and t ≥ t₀; for type (−), by time reversal, X on [r₁,t] is, given X_{r₁} and the past before r₁, a Brownian bridge from X_{r₁} to y, so the same formula holds; for type (+) the variance is r−r₁. The unconditional covariance is ≥ ½min(r−s₀,t₀−r)·Id for the same reasons (for type (−) the variance is t−r). So X_r−X'_r has, given (X_q,X'_q)_{q≤r₁}, a covariance ≥ min(r−r₁,t₀−r)·Id, and since g is decreasing,
 ∫_{J∩(r₁,∞)}E[V(X_r−X'_r)|(X_q,X'_q)_{q≤r₁}]dr ≤ R(0)∫_{r₁}^{t₀}(g(r−r₁)+g(t₀−r))dr ≤ K,
and in the same way ∫_JE V(X_r−X'_r)dr ≤ K. Write E(∫_JV)^n = n!∫_{r₁<…<r_n}E∏V(X_{r_i}−X'_{r_i})dr and integrate over r_n first (given the past up to r_{n−1}), then over r_{n−1}, and so on: E(∫_JV)^n ≤ n!K^n. So E e^{λ∫_JV} ≤ Σ(λK)^n ≤ 2.
Given (X_r,X'_r), the parts of (X,X') before and after r are independent, and each part is again a pair of independent processes of the three types (with new end points). So the conditional expectation is ≤ 2·2. ∎

For a law 𝐏 of one of the three types, with time interval J, and I ⊂ J, let δ_I[𝐏] := ∫_{J∖I}(𝐏⊗𝐏)(|X_r−X̃_r| ≤ ϱ)dr, X̃ an independent copy of X. The variance of X_r−X̃_r is 2(r−s)(t−r)/(t−s) ≥ min(r−s,t−r) for (Br), 2(t−r) for (−), and 2(r−s) for (+). So the integrand is ≤ g(min(r−s,t−r)), g(t−r), g(r−s), respectively.

**Lemma 2 (comparison).** Let 0 ≤ β ≤ β₁.
(a) Let 𝐏 be of one of the three types, with time interval J. If I ⊂ I' ⊂ J are finite unions of compact intervals, then ‖𝓩_{I'}[𝐏]−𝓩_I[𝐏]‖₂² ≤ 4β²R(0)δ_I[𝐏]. For unbounded J the limit 𝓩_J[𝐏] of 𝓩_I[𝐏] as I ↑ J therefore exists in L², and (a) holds with I' = J.
(b) Let 𝐏, 𝐏' be laws on C(I;R^d), I a finite union of compact intervals, such that 𝐏' has a density ρ with respect to 𝐏, and such that 𝐏 is of one of the three types or a product of two such laws on two disjoint intervals. Then ‖𝓩_I[𝐏']−𝓩_I[𝐏]‖₂ ≤ 2‖ρ−1‖_{L²(𝐏)}.

*Proof.* (a) By (4.1) the cross term E𝓩_{I'}𝓩_I equals E𝓩_I². So with D = X−X̃ the left side is E[e^{β²∫_{I'}R(D)}−e^{β²∫_IR(D)}] ≤ E[β²∫_{I'∖I}V(D_r)dr·e^{β²∫_JV(D)}] = β²∫_{I'∖I}E[V(D_r)E(e^{β²∫_JV(D)}|X_r,X̃_r)]dr ≤ 4β²R(0)∫_{I'∖I}P(|D_r| ≤ ϱ)dr by Lemma 1. If J is unbounded, δ_I[𝐏] → 0 as I ↑ J because ∫^∞g < ∞.
(b) 𝓩_I[𝐏']−𝓩_I[𝐏] = E^𝐏[(ρ(X)−1):e^{βW(h_{I,X})}:]. Its second moment is E^{𝐏⊗𝐏}[(ρ(X)−1)(ρ(X̃)−1)e^{β²∫_IR(X−X̃)}] ≤ ‖ρ−1‖²_{L²(𝐏)}(E^{𝐏⊗𝐏}e^{2β²∫_IV(X−X̃)})^{1/2} by the Cauchy–Schwarz inequality, and the last expectation is ≤ 4 by Lemma 1, since 2β² ≤ 1/(2K). ∎

Write Z^−_{y,t,a} := 𝓩_{(−∞,t]}[𝐏^−_{y,t,a}], Z^+_{x,s,a} := 𝓩_{[s,∞)}[𝐏^+_{x,s,a}], and 𝒵_q := 𝒵^{y,t}_{x,s} for q = (x,s,y,t). For η ∈ (0,1] let D_η = {q = (x,s,y,t) : t−s ≥ η} ⊂ R^{2d+2}.

**Lemma 3 (L² estimates).** Let 0 ≤ β ≤ β₁.
(a) The L² norms of 𝒵_q, Z^±, and of all 𝓩_I[𝐏], 𝐏 of the three types, are ≤ √2.
(b) ‖Z^−_{y,t,a}−Z^−_{y,t,a'}‖₂ ≤ C|a−a'|^{1/4} for all y, t, a, a', and the same for Z^+.
(c) Let T = t−s ≥ 16, τ = √T, v₀ = (y−x)/T. Then
 ‖𝒵^{y,t}_{x,s}−𝓩_{[s,s+τ]}[𝐏^+_{x,s,v₀}]·𝓩_{[t−τ,t]}[𝐏^−_{y,t,v₀}]‖₂ ≤ CT^{−1/8},
 and for every a: ‖Z^+_{x,s,a}−𝓩_{[s,s+τ]}[𝐏^+_{x,s,a}]‖₂ ≤ CT^{−1/8}, ‖Z^−_{y,t,a}−𝓩_{[t−τ,t]}[𝐏^−_{y,t,a}]‖₂ ≤ CT^{−1/8}.
(d) ‖𝒵_q−𝒵_{q'}‖₂ ≤ C_η(1+|q|)|q−q'|^{1/4} for q, q' ∈ D_η.
(e) ‖Z^−_{y,t,a}−Z^−_{y',t',a'}‖₂ ≤ C(1+|a|)|(y,t,a)−(y',t',a')|^{1/4}, and the same for Z^+_{x,s,a}.
The constants do not depend on β.

*Proof.* (a) is (4.1) and Lemma 1 with λ = β² (E e^{β²∫V} ≤ 2). In (b), (d), (e) we may assume that the distance on the right side is ≤ 1, by (a). The statements for Z^+ follow from those for Z^− by time reversal: (r,w) ↦ (−r,w) maps W to a white noise and 𝐏^+_{x,s,a} to 𝐏^−_{x,−s,−a}.

(b) Let h = |a−a'| ∈ (0,1], τ = 1/h ≥ 1, I = [t−τ,t]. Then δ_I ≤ ∫_τ^∞g(m)dm ≤ Cτ^{−(d−2)/2} for both laws. On I the law with drift a' has with respect to the one with drift a the density ρ = exp(−(a'−a)·B_τ−½h²τ), so ‖ρ−1‖² = e^{h²τ}−1 = e^h−1 ≤ 2h. By Lemma 2 the norm is ≤ C(τ^{−(d−2)/4}+h^{1/2}) ≤ Ch^{1/4}, since d ≥ 3.

(c) The two estimates for Z^± follow from Lemma 2(a), since δ ≤ ∫_τ^∞g ≤ Cτ^{−(d−2)/2} and τ^{−(d−2)/4} ≤ T^{−1/8}. For the first one let I = [s,s+τ]∪[t−τ,t], 𝐏 = 𝐏^+_{x,s,v₀}⊗𝐏^−_{y,t,v₀} restricted to I, and 𝐏' = 𝐏^{y,t}_{x,s}. Then δ_I[𝐏'] ≤ 2∫_τ^∞g(m)dm ≤ Cτ^{−(d−2)/2}. Under 𝐏 put X_{s+τ} = x+v₀τ+g₁, X_{t−τ} = y−v₀τ+g₂; g₁, g₂ are independent N(0,τId). Under both laws, given the values of X at s+τ and t−τ, the parts of the path on the two pieces of I are independent bridges. So the density of 𝐏' on I with respect to 𝐏 is the quotient of the densities of (X_{s+τ},X_{t−τ}):
 ρ = p_τ(v₀τ+g₁)p_{T−2τ}(v₀(T−2τ)+g₂−g₁)p_τ(v₀τ−g₂) / [p_T(v₀T)p_τ(g₁)p_τ(g₂)] = (T/(T−2τ))^{d/2}exp(−|g₂−g₁|²/(2(T−2τ)));
in the exponent the terms with |v₀|² add up to |v₀|²(τ+(T−2τ)+τ−T) = 0, and those linear in v₀ to 2v₀·(g₁+(g₂−g₁)−g₂) = 0. Since τ ≤ T/4, |ρ−1| ≤ C(τ/T+|g₂−g₁|²/T), and ‖ρ−1‖_{L²(𝐏)} ≤ Cτ/T = CT^{−1/2}. Now Lemma 2 (a) and (b) give the bound C(τ^{−(d−2)/4}+T^{−1/2}) ≤ CT^{−1/8}.

(d) Let q = (x,s,y,t), q' = (x',s',y',t') ∈ D_η, h = |q−q'| ∈ (0,1], T = t−s, T' = t'−s', v = (y−x)/T; |v| ≤ 2|q|/η. Let A₀ ≥ 1 be a constant that depends on η, d, to be chosen, and ε₁ = A₀(1+|q|)²h^{1/2} ≥ h. If ε₁ > η/8, then (1+|q|)h^{1/4} ≥ (η/(8A₀))^{1/2} and the claim follows from (a). Let ε₁ ≤ η/8. Put r₁ = max(s,s')+ε₁, r₂ = min(t,t')−ε₁, I = [r₁,r₂]; this is an interval, since T ≥ η ≥ 8ε₁ and h ≤ ε₁. Then δ_I ≤ 4ε₁ for both bridges. The density of the second bridge with respect to the first on I is
 ρ = [p_{θ'}(z₁−x')/p_θ(z₁−x)]·[p_{θ₂'}(y'−z₂)/p_{θ₂}(y−z₂)]·[p_T(y−x)/p_{T'}(y'−x')],
 z_i = X_{r_i}, θ = r₁−s, θ' = r₁−s', θ₂ = t−r₂, θ₂' = t'−r₂; all four numbers θ lie in [ε₁,2ε₁], and |θ−θ'|, |θ₂−θ₂'| ≤ h. Under 𝐏^{y,t}_{x,s} we have z₁−x = vθ+g₁ with g₁ centred Gaussian of covariance ≤ 2ε₁Id; let ĝ₁ = g₁/√ε₁, u = z₁−x and k = x−x', |k| ≤ h. Then
 ln[p_{θ'}(u+k)/p_θ(u)] = (d/2)ln(θ/θ')+|u|²(θ'−θ)/(2θθ')−u·k/θ'−|k|²/(2θ'),
 and since |u| ≤ 2ε₁|v|+√ε₁|ĝ₁| and ε₁ ≤ 1, its modulus is ≤ C(1+|v|)²(h/ε₁)(1+|ĝ₁|²). The second factor is treated in the same way, with ĝ₂ (covariance ≤ 2Id). For the third one, |∂_T ln p_T(z)|+|∇_z ln p_T(z)| ≤ C_η(1+|z|²) for T ≥ η/2, so the modulus of its logarithm is ≤ C_η(1+|q|)²h. Altogether |ln ρ| ≤ Λ(1+|ĝ₁|²+|ĝ₂|²) with Λ = C_η(1+|q|)²h/ε₁ = C_ηh^{1/2}/A₀. Choose A₀ so large that Λ ≤ 1/64. Then, with w = |ĝ₁|²+|ĝ₂|², E(ρ−1)² ≤ E[(ln ρ)²e^{2|ln ρ|}] ≤ Λ²E[(1+w)²e^{(1+w)/32}] ≤ CΛ², because E e^{w/16} ≤ C (Cauchy–Schwarz inequality; the coordinates of ĝ_i have variance ≤ 2). By Lemma 2 the norm in (d) is ≤ C(ε₁^{1/2}+Λ) ≤ C_η(1+|q|)h^{1/4}.

(e) Let h = |(y,t,a)−(y',t',a')| ∈ (0,1], θ₀ = min(t,t'), τ = 1/h, ε₁ = A₀(1+|a|)²h^{1/2} ≥ h. If ε₁ > 1/4, the claim follows from (a). Otherwise let r₁ = θ₀−ε₁, r₂ = θ₀−τ (r₂ < r₁, since τ ≥ 1), I = [r₂,r₁]. Then δ_I ≤ 2ε₁+∫_τ^∞g ≤ 2ε₁+Cτ^{−(d−2)/2} for both laws. Let θ = t−r₁, θ' = t'−r₁ ∈ [ε₁,2ε₁]. Under 𝐏^−_{y,t,a} we have X_{r₁} = y−aθ+g, g ~ N(0,θId), and X_r = X_{r₁}−a(r₁−r)+B̂_{r₁−r} for r ≤ r₁, with a Brownian motion B̂ independent of g. So the density is ρ = ρ₁ρ₂ with
 ρ₁ = p_{θ'}(g+k)/p_θ(g), k = (y−y')+(a'−a)θ'+a(θ'−θ), |k| ≤ 3(1+|a|)h, ρ₂ = exp(−(a'−a)·B̂_{r₁−r₂}−½|a'−a|²(r₁−r₂)).
As in (d), |ln ρ₁| ≤ Λ(1+|ĝ|²), ĝ = g/√θ, Λ = C(1+|a|)²h/ε₁ = Ch^{1/2}/A₀ ≤ 1/64 for a suitable A₀; and E(ρ₂−1)² ≤ e^{h²τ}−1 ≤ 2h. As ρ₁ and ρ₂ are independent, ‖ρ−1‖² ≤ 2E(ρ₁−1)²Eρ₂²+2E(ρ₂−1)² ≤ C(Λ²+h). By Lemma 2 the norm is ≤ C(ε₁^{1/2}+τ^{−(d−2)/4}+Λ+h^{1/2}) ≤ C(1+|a|)h^{1/4}. ∎

### 4.2 High moments and negative moments

**Lemma 4.** Let p ≥ 2 and β√(2p−1) ≤ β₁. Then (a)–(e) of Lemma 3 hold with ‖·‖_p instead of ‖·‖₂ and with the same constants. Moreover, for q = (x,s,y,t), T = t−s ≥ 16, v₀ = (y−x)/T and every a ∈ R^d,

(4.2) ‖𝒵^{y,t}_{x,s}−Z^+_{x,s,a}Z^−_{y,t,a}‖_p ≤ C(T^{−1/8}+|a−v₀|^{1/4}).

*Proof.* Let P_ϑ, 0 ≤ ϑ ≤ 1, be the Ornstein–Uhlenbeck (Mehler) operator on L²(Ω,σ(W),P): it multiplies the n-th Wiener chaos by ϑ^n. Then P_ϑ:e^{β'W(h)}: = :e^{ϑβ'W(h)}:, hence P_ϑ𝓩^{β'}_I[𝐏] = 𝓩^{ϑβ'}_I[𝐏] for every law 𝐏, also for the L² limits with unbounded I. Nelson's theorem (e.g. Janson, *Gaussian Hilbert Spaces*, Theorem 5.8; Nualart, *The Malliavin Calculus and Related Topics*, 2nd ed., Theorem 1.4.1): ‖P_ϑF‖_p ≤ ‖F‖₂ if ϑ²(p−1) ≤ 1. Take β' = β√(p−1) ≤ β₁ and ϑ = (p−1)^{−1/2}. All differences in (a)–(e) have the form F_β = Σ_i±𝓩^β_{I_i}[𝐏_i] (in (c) the product is 𝓩_I[𝐏^+⊗𝐏^−] with I = [s,s+τ]∪[t−τ,t]), so F_β = P_ϑF_{β'} and ‖F_β‖_p ≤ ‖F_{β'}‖₂, to which Lemma 3 applies.
For (4.2) let first a = v₀, and let Ẑ^+, Ẑ^− be the partition functions with the windows of length τ = √T in (c). Then 𝒵−Z^+Z^− = (𝒵−Ẑ^+Ẑ^−)+(Ẑ^+−Z^+)Ẑ^−+Z^+(Ẑ^−−Z^−); by Hölder's inequality and (c), (a) in L^p and L^{2p} (this is where β√(2p−1) ≤ β₁ is used) the L^p norm is ≤ CT^{−1/8}. In general, replace v₀ by a in Z^+ and in Z^−, one after the other, with (b) in L^{2p}. ∎

**Lemma 5 (negative moments).** Let 0 ≤ β ≤ β₁. For every law 𝐏 of the three types with time interval J and all θ ≥ 2: P(𝓩_J[𝐏] < ½e^{−14θ}) ≤ e^{−(θ−2)²/2}. Hence sup_𝐏‖𝓩_J[𝐏]^{−1}‖_p ≤ C_p < ∞ for every p < ∞, with C_p depending on p only.

*Proof* (the known concentration argument, see Section 6). Let β > 0. Let first J be compact. For n ∈ N divide J into n intervals of equal length, let X^{(n)} be constant on each of them, equal to π_n(value of X at the left end point), where π_n : R^d → R^d is a Borel map with finitely many values and |π_n(x)−x| ≤ 1/n for |x| ≤ n. Then X^{(n)} takes finitely many values x¹,…,x^M (step functions), with probabilities m_i, and X^{(n)}_r → X_r uniformly on J for every continuous X. Put h_i = h_{J,x^i}, F_n = Σ_im_i:e^{βW(h_i)}:. By (4.1), which holds for step functions as well, and dominated convergence, E|F_n−𝓩_J[𝐏]|² → 0 and, for κ ∈ {1,2}, Σ_{i,j}m_im_je^{κβ²⟨h_i,h_j⟩} → E^{𝐏⊗𝐏}e^{κβ²∫_JR(X−X̃)} ≤ 2. So for large n these sums are ≤ 3, and for κ = 1 also ≤ 2, because the limit is ≤ √2 for κ = 1 by Jensen's inequality.
F_n is a function F(γ) of a standard Gaussian vector γ ∈ R^m (coordinates of W with respect to an orthonormal basis of span{h_i}): F(γ) = Σm_iexp(β⟨ĥ_i,γ⟩−½β²|ĥ_i|²), with ⟨ĥ_i,ĥ_j⟩ = ⟨h_i,h_j⟩. Let μ_i(γ) be the weight of the i-th term divided by F(γ), and 𝒪(γ) = |Σ_iμ_iĥ_i|². By Jensen's inequality, for all γ, k ∈ R^m,

(4.3) F(γ+k) = F(γ)Σ_iμ_i(γ)e^{β⟨ĥ_i,k⟩} ≥ F(γ)exp(−β|k|𝒪(γ)^{1/2}).

Further E[F²𝒪] = Σ_{i,j}m_im_j⟨h_i,h_j⟩e^{β²⟨h_i,h_j⟩} ≤ β^{−2}Σm_im_je^{2β²⟨h_i,h_j⟩} ≤ 3β^{−2}, since xe^{β²x} ≤ β^{−2}e^{2β²x} for real x. As EF = 1 and EF² ≤ 2, the Paley–Zygmund inequality gives P(F ≥ ½) ≥ 1/8, and P(F²𝒪 > 48β^{−2}) ≤ 1/16. So the closed set 𝒜 = {F ≥ ½, F²𝒪 ≤ 48β^{−2}} has Gaussian measure ≥ 1/16, and 𝒪 ≤ 192β^{−2} on 𝒜. By (4.3), F ≥ ½e^{−14θ} on the θ-neighbourhood of 𝒜 (14² > 192). By the Gaussian isoperimetric inequality (Sudakov–Tsirelson, Borell) the measure of the complement of this neighbourhood is ≤ P(N(0,1) > θ−2) ≤ e^{−(θ−2)²/2} for θ ≥ 2, because P(N(0,1) > 2) < 1/16. This proves the bound for F_n; let n → ∞ along a sequence for which F_n → 𝓩_J[𝐏] a.s. For unbounded J take the limit I ↑ J in the same way. ∎

### 4.3 Almost sure bounds for all parameters at once

**Lemma 6.** Let k ∈ N, C₁ ≥ 1, c₁ ∈ (0,1], ε ∈ (0,1), and p ≥ p₀ := max(8kC₁/(c₁ε), 4k/ε, 2). Let ℓ ∈ (0,1], let 𝒬 be a set of closed cubes with side ℓ and vertices in ℓZ^k, D = ∪𝒬, and let (X_q)_{q∈D} be a real random field. Suppose that there are A ≥ 1 and numbers λ_Q ∈ (0,1] (Q ∈ 𝒬) such that for all Q ∈ 𝒬, q, q' ∈ Q:
 ‖X_q‖_p ≤ Aλ_Q, ‖X_q−X_{q'}‖_p ≤ A(1+|q|)^{C₁}|q−q'|^{c₁}, λ_Q ≥ A^{−1}(1+|q|)^{−C₁}.
Then X has a modification that is continuous on D, and for it sup_{Q∈𝒬}sup_{q∈Q}|X_q|/(λ_Q(1+|q|)^ε) < ∞ almost surely.

*Proof.* Let κ = ε/(4C₁) and γ = c₁κ, so pγ ≥ 2k. The minimum of 2Aλ_Q and A(1+|q|)^{C₁}|q−q'|^{c₁} is at most their weighted geometric mean, so
 ‖X_q−X_{q'}‖_p ≤ (2Aλ_Q)^{1−κ}(A(1+|q|)^{C₁}|q−q'|^{c₁})^κ ≤ C_Aλ_Q(1+|q|)^{2C₁κ}|q−q'|^γ = C_Aλ_Q(1+|q|)^{ε/2}|q−q'|^γ.
By Kolmogorov's criterion in its quantitative form (e.g. Revuz–Yor, *Continuous Martingales and Brownian Motion*, Theorem I.2.1 and its proof) X has a continuous modification on Q with E sup_{q∈Q}|X_q|^p ≤ C(λ_Q(1+|Q|)^{ε/2})^p, where |Q| = max_{q∈Q}|q| and C does not depend on Q. The modifications on two cubes agree almost surely on the intersection of the cubes; so they define a continuous function on D (locally finite union of closed sets). Finally Σ_QE sup_{q∈Q}(|X_q|/(λ_Q(1+|q|)^ε))^p ≤ CΣ_Q(1+|Q|)^{−εp/2} < ∞, since εp/2 ≥ 2k. ∎

**Choice of β₀.** Let p₀ be the number of Lemma 6 for k = 2d+2, C₁ = 2, c₁ = 1/4, ε = 1/100, and **β₀ := β₁(8p₀)^{−1/2}**. It depends on d and φ only. From now on 0 ≤ β ≤ β₀. Then Lemma 4 can be used for all exponents p ≤ 4p₀.

**Proposition 7.** There are continuous versions of the fields q ↦ 𝒵_q on {s < t}, (y,t,a) ↦ Z^−_{y,t,a} and (x,s,a) ↦ Z^+_{x,s,a} on R^{2d+1}, and an event Ω₀ of probability one on which:
(a) all three are positive; for every η ∈ (0,1] there is C(ω,η) with 𝒵_q^{±1} ≤ C(ω,η)(1+|q|)^{1/100} for all q ∈ D_η;
(b) (Z^−_{y,t,a})^{±1} ≤ C(ω)(1+|y|+|t|+|a|)^{1/100} and (Z^+_{x,s,a})^{±1} ≤ C(ω)(1+|x|+|s|+|a|)^{1/100} for all parameters;
(c) for every ϖ ∈ N there are C(ω,ϖ) and T_ϖ such that for |y| ≤ ϖ, |t| ≤ ϖ, T ≥ T_ϖ, |x| ≤ T^{3/2} and v = −x/T:
 |𝒵^{y,t}_{x,−T}−Z^+_{x,−T,v}Z^−_{y,t,v}| ≤ C(ω,ϖ)T^{3/200−1/8};
(d) Z^{y,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{y,t}_{z,r}dz for all s < r < t, x, y;
(e) with 𝒢_v(y,t) := e^{−v·y+|v|²t/2}Z^−_{y,t,v} we have 𝒢_v(y,t) = ∫𝒢_v(x,s)Z^{y,t}_{x,s}dx for all v, y and s < t.

*Proof.* (a), (b). It is enough to take η = 1/j, j ∈ N. Apply Lemma 6 with p = p₀, λ_Q = 1 to the fields 𝒵_q and 𝒵_q^{−1} on the union of the cubes of side ℓ(η) that meet D_η; ℓ(η) is so small that these cubes lie in D_{η/2}. The hypotheses hold by Lemmas 4 and 5: ‖𝒵_q^{−1}−𝒵_{q'}^{−1}‖_{p₀} ≤ ‖𝒵_q−𝒵_{q'}‖_{2p₀}‖𝒵_q^{−1}‖_{4p₀}‖𝒵_{q'}^{−1}‖_{4p₀}. The product of the two continuous modifications is 1 at all rational points a.s., hence everywhere; so 𝒵_q > 0 for all q. In the same way for Z^±, with k = 2d+1.
(c) Use the coordinates q = (x,T,y,t) ∈ R^{2d+2} and the field E_q = 𝒵^{y,t}_{x,−T}−Z^+_{x,−T,−x/T}Z^−_{y,t,−x/T}, on the unit cubes that meet {T ≥ T_ϖ, |x| ≤ T^{3/2}, |y| ≤ ϖ, |t| ≤ ϖ}. If T_ϖ is large, then on these cubes |x| ≤ 2T^{3/2}, |y|, |t| ≤ C_ϖ, t+T ≥ T/2 ≥ 16. The mean velocity of the bridge is v₀ = (y−x)/(t+T) = (y+vT)/(t+T), so |v₀−v| = |y−vt|/(t+T) ≤ C_ϖ(1+|v|)/T ≤ C_ϖT^{−1/2}. By (4.2), ‖E_q‖_{p₀} ≤ C_ϖT^{−1/8}. By Lemma 4(a), (d), (e), Hölder's inequality and |x/T−x'/T'| ≤ (1+|q|)|q−q'| (T, T' ≥ 1), ‖E_q−E_{q'}‖_{p₀} ≤ C_ϖ(1+|q|)²|q−q'|^{1/4}. So Lemma 6 applies with λ_Q = min_{q∈Q}T^{−1/8} (the constants C_ϖ are absorbed in A), and |E_q| ≤ C(ω,ϖ)(1+|q|)^{1/100}T^{−1/8} ≤ C(ω,ϖ)T^{3/200−1/8}, since |q| ≤ C_ϖT^{3/2}.
(d) Fix x, s, r, y, t. Given X_r = z, the bridge splits into two independent bridges, and h_{[s,t],X} = h_{[s,r],X}+h_{[r,t],X}. So by Fubini's theorem a.s. 𝒵^{y,t}_{x,s} = ∫[p_{r−s}(z−x)p_{t−r}(y−z)/p_{t−s}(y−x)]𝒵^{z,r}_{x,s}𝒵^{y,t}_{z,r}dz. This is (d) for fixed parameters, hence a.s. for all rational ones. Let now the parameters be arbitrary and approximate them by rational ones; the gaps r−s and t−r stay ≥ η for some η > 0, by (a) the integrands are ≤ C(1+|z|)^{1/50}e^{−c|z|²} with C, c independent of the approximation, and they converge for every z. So (d) follows by dominated convergence.
(e) Under 𝐏^−_{y,t,v} the density of X_s is p_{t−s}(x−y+v(t−s)), and given X_s = x the part on [s,t] is the bridge from (x,s) to (y,t) and the part before s has the law 𝐏^−_{x,s,v} and is independent of it. For a finite horizon S < s this gives 𝓩_{[S,t]}[𝐏^−_{y,t,v}] = ∫p_{t−s}(x−y+v(t−s))𝓩_{[S,s]}[𝐏^−_{x,s,v}]𝒵^{y,t}_{x,s}dx a.s.; the two factors in the integrand are independent, so as S → −∞ the right side converges in L¹ (Lemma 2(a)), and Z^−_{y,t,v} = ∫p_{t−s}(x−y+v(t−s))Z^−_{x,s,v}𝒵^{y,t}_{x,s}dx a.s. As p_{t−s}(x−y+v(t−s)) = p_{t−s}(y−x)exp(−v·(x−y)−½|v|²(t−s)), this is (e) for fixed parameters. It extends to all parameters as in (d), now with (a) and (b). ∎

**Proposition 8.** On Ω₀, with G_v(y,t) := Z^−_{y,t,v}, the following holds for every ϖ ∈ N: there are T(ω,ϖ) and C(ω,ϖ) such that for all |y|, |t| ≤ ϖ, T ≥ T(ω,ϖ), v ∈ R^d
 C(ω,ϖ)^{−1}(1+|v|)^{−1} ≤ 𝒵^{y,t}_{−vT,−T}/𝒵^{0,0}_{−vT,−T} ≤ C(ω,ϖ)(1+|v|),
and the quotient tends to G_v(y,t)/G_v(0,0) as T → ∞, uniformly for |y|, |t|, |v| ≤ ϖ.

*Proof.* Let x = −vT. *Case |v| ≤ T^{1/2}.* Then |x| ≤ T^{3/2}, and by Proposition 7(c), (b) the quotient is (G_v(y,t)+e₁)/(G_v(0,0)+e₂) with |e_i| ≤ C(ω,ϖ)T^{3/200−1/8}/Z^+_{x,−T,v} ≤ C(ω,ϖ)T^{3/200−1/8+3/200} = C(ω,ϖ)T^{−19/200}, while G_v(y,t), G_v(0,0) ≥ c(ω,ϖ)(1+|v|)^{−1/100} ≥ c(ω,ϖ)T^{−1/200}. So for T ≥ T(ω,ϖ) the quotient lies between ¼ and 4 times G_v(y,t)/G_v(0,0), which lies between C(ω,ϖ)^{∓1}(1+|v|)^{∓1/50}. The convergence for |v| ≤ ϖ is clear from the same formula, since G is continuous and positive. *Case |v| > T^{1/2}.* Then the points q = (x,−T,y,t) and (x,−T,0,0) satisfy |q| ≤ C_ϖ(1+|v|)³, and T+t ≥ 1. By Proposition 7(a), the quotient lies between C(ω,ϖ)^{∓1}(1+|v|)^{∓6/100}. ∎

### 4.4 From kernel estimates to the classification: a deterministic theorem

In this subsection ω is fixed and there is no probability. Let 𝒵 : {(x,s,y,t) : s < t} → (0,∞) and G : R^d×R^d×R → (0,∞), (v,y,t) ↦ G_v(y,t), be continuous, Z^{y,t}_{x,s} := p_{t−s}(y−x)𝒵^{y,t}_{x,s}, 𝒢_v(y,t) := e^{−v·y+|v|²t/2}G_v(y,t). We assume that for some m ≥ 1 and C < ∞:
(K1) Z^{y,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{y,t}_{z,r}dz and 𝒢_v(y,t) = ∫𝒢_v(x,s)Z^{y,t}_{x,s}dx for all s < r < t, x, y, v;
(K2) C^{−1}(1+|v|+|y|+|t|)^{−m} ≤ G_v(y,t) ≤ C(1+|v|+|y|+|t|)^m for all v, y, t, and C^{−1}(T+|x|)^{−m} ≤ 𝒵^{0,0}_{x,−T} ≤ C(T+|x|)^m for all x ∈ R^d, T ≥ 1;
(K3) for every ϖ ∈ N there are T_ϖ, C_ϖ such that for |y|, |t| ≤ ϖ, T ≥ T_ϖ, v ∈ R^d
 C_ϖ^{−1}(1+|v|)^{−m} ≤ 𝒵^{y,t}_{−vT,−T}/𝒵^{0,0}_{−vT,−T} ≤ C_ϖ(1+|v|)^m,
 and the quotient tends to G_v(y,t)/G_v(0,0) as T → ∞, uniformly for |y|, |t|, |v| ≤ ϖ.

**Theorem D.** Under (K1)–(K3) the assertions (ii), (iii), (iv), (v) of Theorem 1 hold for the kernel Z and the functions 𝒢_v.

*Proof.* **Step 1 (ratios).** For t, t_* ∈ R and T > max(1,−t,−t_*) let
 k_T(v;y,t) = Z^{y,t}_{−vT,−T}/Z^{0,t_*}_{−vT,−T} = h_T(v;y,t)·[𝒵^{y,t}_{−vT,−T}/𝒵^{0,0}_{−vT,−T}]·[𝒵^{0,t_*}_{−vT,−T}/𝒵^{0,0}_{−vT,−T}]^{−1},
 h_T(v;y,t) = p_{T+t}(y+vT)/p_{T+t_*}(vT) = ((T+t_*)/(T+t))^{d/2}exp( −|y|²/(2(T+t)) − (T/(T+t))v·y + ½γ_T(t)(t−t_*)|v|² ), γ_T(t) = T²/((T+t)(T+t_*)).
Hence by (K3): k_T(v;y,t) → 𝒢_v(y,t)/𝒢_v(0,t_*) as T → ∞, uniformly for v, y, t in compact sets; for t_* = 0 this is (ii) (put s = −T, x = −vT, so v = x/s). Moreover for (y,t) in a compact set, T ≥ T₀ (depending on this set and t_*) and all v:

(4.4) C^{−1}(1+|v|)^{−2m}h_T(v;y,t) ≤ k_T(v;y,t) ≤ C(1+|v|)^{2m}h_T(v;y,t).

**Step 2 (existence of μ).** Let u be a positive solution on (−∞,t₀); fix t_* < t₀. For T > max(1,−t_*) let ν_T be the image of the measure u(x,−T)Z^{0,t_*}_{x,−T}dx under x ↦ −x/T. By (1), ν_T(R^d) = u(0,t_*), and for t < t₀, y ∈ R^d and T > max(1,−t,−t_*)

(4.5) u(y,t) = ∫k_T(v;y,t)ν_T(dv).

Fix (y,t), t < t₀, and choose t' with max(t,t_*) < t' < t₀. By (4.4) for (y,t) and for (0,t'), for large T and all v
 k_T(v;y,t)/k_T(v;0,t') ≤ C(1+|v|)^{4m}exp( 2|v||y| − ½[γ_T(t')(t'−t_*)−γ_T(t)(t−t_*)]|v|² ) ≤ C(1+|v|)^{4m}exp(2|v||y|−¼(t'−t)|v|²) =: ζ(|v|),
because the bracket tends to t'−t > 0. As ζ(r) → 0 for r → ∞, (4.5) for (0,t') gives
 ∫_{|v|>ℓ}k_T(v;y,t)ν_T(dv) ≤ sup_{r>ℓ}ζ(r)·u(0,t') → 0 as ℓ → ∞, uniformly in T ≥ T₀.
For (y,t) = (0,t_*), where k_T ≡ 1, this says that the family (ν_T) is tight. Choose T_n → ∞ with ν_{T_n} → ν weakly. The uniform convergence of k_T on compact sets and the uniform smallness of the tails give u(y,t) = ∫[𝒢_v(y,t)/𝒢_v(0,t_*)]ν(dv) for every y and t < t₀ (ν does not depend on (y,t)). So μ(dv) := ν(dv)/𝒢_v(0,t_*) represents u.

**Step 3 (uniqueness of μ).** Let u = ∫𝒢_v(·)μ(dv) on (−∞,t₀) for a Borel measure μ, and let ν_T be as in Step 2. For a bounded continuous g : R^d → R, by Fubini's theorem (∫𝒢_v(0,t_*)μ(dv) = u(0,t_*) < ∞),
 ∫g dν_T = ∫g(−x/T)u(x,−T)Z^{0,t_*}_{x,−T}dx = ∫μ(dv)∫g(−x/T)𝒢_v(x,−T)Z^{0,t_*}_{x,−T}dx.
For fixed v the measure 𝒢_v(x,−T)Z^{0,t_*}_{x,−T}dx has the mass 𝒢_v(0,t_*) by (K1), and with T' = T+t_* its density is
 e^{−v·x−|v|²T/2}p_{T'}(x)·G_v(x,−T)𝒵^{0,t_*}_{x,−T} = e^{|v|²t_*/2}p_{T'}(x+vT')·G_v(x,−T)𝒵^{0,t_*}_{x,−T} ≤ C_v(T+|x|)^{3m}p_{T'}(x+vT') for T ≥ T₀,
by (K2) and (K3). So for every δ > 0 the mass of {|x+vT'| > δT} tends to 0 as T → ∞, and the inner integral tends to g(v)𝒢_v(0,t_*). It is bounded by sup|g|·𝒢_v(0,t_*), which is μ-integrable. Hence ∫g dν_T → ∫g(v)𝒢_v(0,t_*)μ(dv). The left side depends only on u; so the measure 𝒢_v(0,t_*)μ(dv), and hence μ, is determined by u. This proves (iii).

**Step 4 (proof of (iv)).** Let u be as in (iv) and u = ∫𝒢_vμ(dv); μ ≠ 0. Let v₀ ∈ supp μ and suppose v₀ ≠ b, say b_i ≠ (v₀)_i. Let ς = sign(b_i−(v₀)_i), 0 < δ < |b_i−(v₀)_i|. By (K2), for x = ςRe_i,
 u(x,t₁) ≥ ∫_{B(v₀,δ)}e^{−v·x+|v|²t₁/2}G_v(x,t₁)μ(dv) ≥ c(1+R)^{−m}e^{−v₀·x−δR}, c = c(v₀,δ,t₁,μ) > 0.
So −ln u(ςRe_i,t₁) ≤ ς(v₀)_iR+δR+O(ln R). By assumption −ln u(ςR_ke_i,t₁) ≥ ςb_iR_k−o(R_k) for some R_k → ∞. Hence |b_i−(v₀)_i|R_k = ς(b_i−(v₀)_i)R_k ≤ δR_k+o(R_k), a contradiction. So supp μ = {b} and u = c𝒢_b. By (K2) 𝒢_b itself satisfies −ln𝒢_b(x,0) = b·x+O(ln(2+|x|)). This proves (iv).

**Step 5 (proof of (v)).** Let t_* = 0; b, ψ, f_T as in (v), and (y,t) in a compact set. For every ε > 0 there is C_ε with ψ(r) ≤ εr+C_ε. We use e^{−b·x}p_T(x) = e^{|b|²T/2}p_T(x+bT) and put z = x+bT. The integrals below are finite, and
 u_T(0,0) ≥ ∫_{|z|≤√T}e^{|b|²T/2−ψ(|x|)}p_T(z)𝒵^{0,0}_{x,−T}dx ≥ c_{b,ε}T^{−m}exp(½|b|²T−ε(|b|T+√T)).
Let ν_T be the image of the probability measure f_T(x)Z^{0,0}_{x,−T}dx/u_T(0,0) under x ↦ −x/T; so u_T(y,t)/u_T(0,0) = ∫k_T(v;y,t)ν_T(dv). Let δ ∈ (0,1]. By (4.4) and the formula for h_T, for T ≥ T₀, k_T(v;y,t) ≤ C(1+|v|)^{2m}exp(2|v||y|+|v|²t_+), t_+ = max(t,0). With |v| = |x|/T ≤ |b|+|z|/T and (K2),
 ∫_{|v−b|>δ}k_T(v;y,t)ν_T(dv) ≤ u_T(0,0)^{−1}C∫_{|z|>δT}e^{|b|²T/2+ε|x|+C_ε}p_T(z)(T+|x|)^{3m}exp(2|v||y|+|v|²t_+)dz.
In the exponent |x| ≤ |b|T+|z|, 2|v||y|+|v|²t_+ ≤ C_b+C|z|/T+2t_+|z|²/T², and for |z| > δT, ε ≤ δ/16 and T large all terms with |z| together are ≤ |z|²/(4T). So the right side is at most
 C_{b,ε}T^{C}exp(2ε|b|T+ε√T)·sup_{|z|>δT}e^{−|z|²/(8T)} ≤ C_{b,ε}T^{C}exp((2ε|b|+ε−δ²/8)T),
where C depends on d and m only (the factor (T+|x|)^{3m} and one more Gaussian integral are absorbed by e^{−|z|²/(8T)}). Choose ε < min(δ/16, δ²/(32(1+|b|))). Then it tends to 0 as T → ∞, uniformly for (y,t) in the compact set. For k_T ≡ 1, i.e. (y,t) = (0,0), we get ν_T(|v−b| > δ) → 0. On {|v−b| ≤ δ} the functions k_T(v;y,t) converge uniformly to 𝒢_v(y,t)/𝒢_v(0,0), which is continuous in (v,y,t). Letting first T → ∞ and then δ → 0 we get (v). ∎

### 4.5 Proof of Theorem 1

Let β ≤ β₀ and ω ∈ Ω₀ (Proposition 7). (0) is Proposition 7(d). With G_v(y,t) = Z^−_{y,t,v}, (i) is Proposition 7(b), (e). (K1) is Proposition 7(d), (e); (K2) follows from Proposition 7(a), (b) and (K3) from Proposition 8, all with m = 1. So Theorem D gives (ii)–(v). ∎

*Remarks.* (1) Z^−_{y,t,v} depends only on the noise before time t, and 𝒢_v is the limit of the solutions with data e^{−v·x−|v|²T/2} at time −T. So the unique solution is a functional of the past of the noise, although solutions that anticipate the noise were admitted. By construction the law of (𝒢_v(y,t+r)e^{−|v|²r/2})_{y,t} does not depend on r: Φ_v is stationary in time modulo additive constants, as in [BK18, Conjecture 1].
(2) As in [HKN26, Definition 1] a solution is defined by (1). For φ ∈ C_c^∞ one can also start from classical solutions: with B(t,x) = ∫_0^tξ(r,x)dr (smooth in x) the function e^{−βB+β²R(0)t/2}u solves a linear parabolic equation whose coefficients grow like powers of ln|x|. That positive classical solutions satisfy (1) is then a uniqueness theorem of Widder type (Aronson–Besala, Colloq. Math. 18 (1967), 125–135). We do not use this and do not claim it.

### 4.6 Proof of Theorem 2

Let σ ∈ (0,1), δ = (1−σ)/4 ∈ (0,¼), ε = δ/40. Let p₀(σ) be the number p₀ of Lemma 6 for k = 3d+2, C₁ = 3, c₁ = ¼ and this ε, and β₀(σ) := min(β₀, β₁(8p₀(σ))^{−1/2}). Let β ≤ β₀(σ). The proof of Proposition 7(a), (b) gives, on an event of probability one, for all parameters

(4.6) 𝒵_q^{±1} ≤ C(ω)(1+|q|)^ε (q ∈ D_1), (Z^−_{y,t,a})^{±1} ≤ C(ω)(1+|y|+|t|+|a|)^ε, (Z^+_{x,s,a})^{±1} ≤ C(ω)(1+|x|+|s|+|a|)^ε.

*A uniform error bound.* Consider the parameters q̃ = (z,s,y,t,b) ∈ R^{3d+2} with T := t−s ≥ 1, put x = y−bT+z and E_{q̃} = 𝒵^{y,t}_{x,s}−Z^+_{x,s,b}Z^−_{y,t,b}. The mean velocity of the bridge is v₀ = (y−x)/T = b−z/T. On the unit cubes that meet {T ≥ T₁, |z| ≤ T^{1−δ}} (T₁ large, depending on δ, d) we have T ≥ 16 and |v₀−b| = |z|/T ≤ 2T^{−δ}, so by (4.2) ‖E_{q̃}‖_{p₀(σ)} ≤ C(T^{−1/8}+T^{−δ/4}) ≤ CT^{−δ/4}. The map q̃ ↦ (x,s,y,t) satisfies |Δ(x,s,y,t)| ≤ C(1+|q̃|)|Δq̃| on unit cubes, and |(x,s,y,t)| ≤ C(1+|q̃|)²; so by Lemma 4 ‖E_{q̃}−E_{q̃'}‖_{p₀(σ)} ≤ C(1+|q̃|)³|q̃−q̃'|^{1/4} on these cubes. Lemma 6 with λ_Q = min_{q̃∈Q}T^{−δ/4} gives an event of probability one on which

(4.7) |𝒵^{y,t}_{x,s}−Z^+_{x,s,b}Z^−_{y,t,b}| ≤ C(ω)(1+|q̃|)^εT^{−δ/4} for all s, y, b, T = t−s ≥ T₁, x = y−bT+z, |z| ≤ T^{1−δ}.

*Conclusion.* Let ω be in the two events. Fix b, s, A, ϖ, f = e^{−b·x−Ψ(x)}, |Ψ(x)| ≤ A(1+|x|)^σ, and let |y| ≤ ϖ, T = t−s → ∞. Constants C', c' > 0 may now depend on ω, b, s, A, ϖ, σ, but not on y, t, f. With z = x−y+bT we have e^{−b·x}p_T(y−x) = e^{−b·y+|b|²T/2}p_T(z), so
 u(y,t) = e^{−b·y+|b|²T/2}(I₁+I₂), I₁ = ∫_{|z|≤T^{1−δ}}p_T(z)e^{−Ψ(x)}𝒵^{y,t}_{x,s}dz, I₂ = the same integral over |z| > T^{1−δ}.
Here |x| ≤ ϖ+|b|T+|z|, so |Ψ(x)| ≤ C'T^σ+A|z|^σ.
*I₂.* For |z| > T^{1−δ}: |z|^{2−σ}/T ≥ T^{(1−δ)(2−σ)−1} → ∞, since (1−δ)(2−σ)−1 = (1−σ)(1−(2−σ)/4) > 0; so A|z|^σ ≤ |z|²/(16T) for large T; and C'T^σ ≤ T^{1−2δ}/16 ≤ |z|²/(16T) for large T, since 1−2δ = (1+σ)/2 > σ. With (4.6), I₂ ≤ C'∫_{|z|>T^{1−δ}}p_T(z)e^{|z|²/(8T)}(T+|z|)^εdz ≤ exp(−T^{1−2δ}/8) for large T.
*I₁.* Let M(y) = ∫_{|z|≤T^{1−δ}}p_T(z)e^{−Ψ(x)}Z^+_{x,s,b}dz and m(y) = ∫_{|z|≤T^{1−δ}}p_T(z)e^{−Ψ(x)}dz (x = y−bT+z). As |z|^σ ≤ T^σ here, m(y) ≥ exp(−C'T^σ), and M(y) ≥ c'T^{−ε}m(y) by (4.6). By (4.7), |I₁−Z^−_{y,t,b}M(y)| ≤ C'T^{ε−δ/4}m(y) ≤ C'T^{2ε−δ/4}M(y), and Z^−_{y,t,b} ≥ c'T^{−ε}. Hence I₁ = Z^−_{y,t,b}M(y)(1+O'(T^{3ε−δ/4})), and I₂ ≤ e^{−T^{1−2δ}/16}Z^−_{y,t,b}M(y) for large T, since T^σ = o(T^{1−2δ}). Here and below |O'(r)| ≤ C'r.
*Dependence on y.* With z' = x+bT = z+y, M(y) = ∫_{|z'−y|≤T^{1−δ}}p_T(z')exp(z'·y/T−|y|²/(2T))e^{−Ψ(z'−bT)}Z^+_{z'−bT,s,b}dz'. For |z'| ≤ 2T^{1−δ} the additional exponential is 1+O'(T^{−δ}). The domains {|z'−y| ≤ T^{1−δ}} and {|z'| ≤ T^{1−δ}} differ by a subset of {T^{1−δ}−ϖ ≤ |z'| ≤ T^{1−δ}+ϖ}, whose contribution is ≤ e^{−T^{1−2δ}/8} for large T (as for I₂) and so ≤ e^{−T^{1−2δ}/16}M(0). Hence M(y) = M(0)(1+O'(T^{−δ})).
Altogether ln[u(y,t)/u(0,t)] = −b·y+ln[Z^−_{y,t,b}/Z^−_{0,t,b}]+O'(T^{3ε−δ/4}+T^{−δ}), uniformly for |y| ≤ ϖ, and −b·y+ln[Z^−_{y,t,b}/Z^−_{0,t,b}] = ln[𝒢_b(y,t)/𝒢_b(0,t)]. Since 3ε−δ/4 = −7δ/40 < 0, Theorem 2 follows with κ = 7δ/40 = 7(1−σ)/160. ∎

### 4.7 Proof of Corollary 3

Let ω ∈ Ω₀, and let 𝐐 be a one-sided polymer ending at (y,t); let π_s be the law of X_s, s < t. For s' < s < t put h_{s'}(x,s) = ∫π_{s'}(dx')Z^{x,s}_{x',s'}/Z^{y,t}_{x',s'} ∈ (0,∞]. By definition (n = 1) the law π_s has the density h_{s'}(x,s)Z^{y,t}_{x,s}. If s'' < s' < s, then π_{s'}(dx') = h_{s''}(x',s')Z^{y,t}_{x',s'}dx', and by (0) and Tonelli's theorem h_{s'}(x,s) = ∫h_{s''}(x',s')Z^{x,s}_{x',s'}dx' = h_{s''}(x,s) for every x. So h(x,s) := h_{s'}(x,s) does not depend on s' < s, and h(x,s) = ∫h(x',s')Z^{x,s}_{x',s'}dx' for all s' < s < t, x ∈ R^d. It is finite: for fixed x, s, s' the quotient Z^{x,s}_{x',s'}/Z^{y,t}_{x',s'} is bounded in x' by Proposition 7(a), because s−s' < t−s', and ∫h(x',s')Z^{y,t}_{x',s'}dx' = 1. So h is a positive solution on (−∞,t), and h = ∫𝒢_v(·)μ(dv) by Theorem 1(iii). By Tonelli's theorem and Theorem 1(i), 1 = ∫h(x,s)Z^{y,t}_{x,s}dx = ∫𝒢_v(y,t)μ(dv). Put μ̂(dv) = 𝒢_v(y,t)μ(dv), a probability measure. For r₀ < r₁ < … < r_n < t the density of (X_{r₀},…,X_{r_n}) under 𝐐 is

 h(x₀,r₀)∏_{i=0}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i} = ∫μ̂(dv)[𝒢_v(x₀,r₀)∏_{i=0}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i}/𝒢_v(y,t)], (x_{n+1},r_{n+1}) = (y,t).

For each v the densities in brackets are consistent (by (0) and (i)) and define a one-sided polymer 𝐐^{(v)} ending at (y,t). So 𝐐 = ∫𝐐^{(v)}μ̂(dv). Under 𝐐^{(v)} the density of X_s is
 𝒢_v(x,s)Z^{y,t}_{x,s}/𝒢_v(y,t) = p_{t−s}(x−y+v(t−s))Z^−_{x,s,v}𝒵^{y,t}_{x,s}/Z^−_{y,t,v} ≤ C(ω,v,y,t)(1+|x|+|s|)^{1/50}p_{t−s}(x−y+v(t−s)) for s ≤ t−1,
so 𝐐^{(v)}(|X_s−y+v(t−s)| > δ|s|) → 0 for every δ > 0, that is, X_s/s → v in probability as s → −∞. If X_s/s → v in probability under 𝐐 = ∫𝐐^{(v')}μ̂(dv'), then for bounded continuous g we get g(v) = lim_{s→−∞}∫g(X_s/s)d𝐐 = ∫g(v')μ̂(dv'), so μ̂ = δ_v and 𝐐 = 𝐐^{(v)}. ∎

*Corollary 4* is a translation: Φ_b = −ln𝒢_b with (i); uniqueness is (iv) with t₀ = ∞ (the hypothesis of (iv) holds along all sequences); the third statement is (v) with f_T = e^{−b·x−Ψ}, since |Ψ(x)| ≤ ψ(|x|) with ψ(r) = sup_{|x|=r}|Ψ(x)|, which is locally bounded and o(r); the last one is Theorem 2 for f₁ and f₂.

## 5. How this bears on the question of the sheet, and what stays open

The source (Hurth–Khanin–Navarro Lameda–Nazarov, Section 1) asks, for weak disorder: for fixed b, with probability one there is a unique (up to an additive constant) global solution; solutions with data b·x+Ψ_i, Ψ_i sublinear, approach each other up to an additive constant.

| Part of the question | Answer for β ≤ β₀(d,φ) (forcing: white in time, mollified in space) |
|---|---|
| existence and uniqueness, almost surely | **yes**, on one event for all b at once, for each fixed realisation, without assumptions on measurability or stationarity (Theorem 1(i), (iv)); complete list of all positive global solutions (iii) |
| attraction, pullback form (this is how [BK18, p. 7] describe the "real meaning" of the principle) | **yes**, almost surely, all b and all sublinear Ψ at once (Theorem 1(v)) |
| attraction, t → ∞, |Ψ_i(x)| ≤ A(1+|x|)^σ, σ < 1 | **yes**, almost surely, if β ≤ β₀(d,φ,σ) (Theorem 2) |
| attraction, t → ∞, all Ψ_i = o(|x|) | in probability: yes; almost surely: **false** for some Ψ (both for φ ≥ 0, in `targets/global-solutions-she/`) |

So for small coupling and this class of forcing nothing of the question remains open. In the terms of the sheet's list of open points: item 1 (almost sure versions) and item 2 (fixed realisation, anticipating solutions, one null set for all b) are settled for small β.

*Open:* (a) the same for the whole L² region β² < β²_{L²}, and for the rest of weak disorder; (b) forcing correlated in time, or not Gaussian (hypercontractivity is used through Lemma 4; for Poisson noise there is no substitute with p-independent rate); (c) Z^d, where for b ≠ 0 shear invariance is missing; (d) whether in Theorem 2 one β works for all σ < 1.

*Remarks (heuristic, not claims).* (1) In (d) the answer is probably no: for |Ψ| ~ |x|^σ the solution at time t looks like 𝒢_{v(t)} with |v(t)−b| ~ t^{−(1−σ)/2}; the probability that the profiles of 𝒢_{v(t)} and 𝒢_b differ by O(1) should be a power t^{−(1−σ)p/2} with an exponent p that is finite for each β > 0; then for σ close to 1 the exceptional times are not summable. (2) For larger β the function v ↦ 𝒢_v (normalised to mean one) should be discontinuous at random exceptional velocities as soon as the partition function has fewer than 2+2/d moments; so the statement "for all b at once" is most natural in the form of the ratios in (ii).

## 6. Literature and novelty

**Opened in this run** (21 December 2026, 22:20–23:15 PT): [BK18] = Bakhtin–Khanin, *On global solutions of the random Hamilton–Jacobi equations and the KPZ problem*, Nonlinearity 31 (2018), arXiv:1708.02134v2, Section 2 (Conjecture 1 and the discussion of one force–one solution); [HKN26] = Hurth–Khanin–Navarro Lameda, arXiv:2605.23222v1, Sections 1–2; [Ch26] = H. Chen, arXiv:2602.16126v5, Section 1; [Li26] = L. Li, arXiv:2611.08355v1, Section 3; the audit record of `targets/global-solutions-she/` with its literature section (which covers Kifer 1997, Cosco–Nakajima–Nakashima 2022, Comets–Cosco–Mukherjee 2020, Junk 2025, Junk–Lacoin 2026, Joseph–Khoshnevisan–Kim–Mueller 2026, Dunlap–Gu–Ryzhik–Zeitouni 2021, Janjigian–Rassoul-Agha–Seppäläinen, Groathouse–Janjigian–Rassoul-Agha).
**Searches:** five web searches (almost sure uniqueness/classification of global solutions, infinite-volume polymer measures and Gibbs measures in weak disorder, Martin boundary and the stochastic heat equation, eternal solutions of the parabolic Anderson model); six title/abstract searches in the arXiv listing. (The arXiv programming interface returned no answers at that time.)

| Result | Verdict |
|---|---|
| Theorem 1(i) (existence, velocity b, all b) | existence for each b KNOWN (b = 0: Kifer 1997, Cosco–Nakajima–Nakashima; every b, every dimension: [Li26, Theorem 3.1]); on one event for all b with joint continuity: new as far as we can tell, but routine for small β |
| Theorem 1(ii), (iii) (quenched Martin boundary, classification for fixed ω) | NEW AS FAR AS WE CAN TELL. [Ch26, Theorem 1.2] classifies *invariant laws with bounded second moments* by bounded harmonic functions (on R^d: constants) — an annealed statement; [HKN26, Theorem 3]: uniqueness (lattice, b = 0, small β) for time-stationary solutions that are measurable with respect to the past |
| Theorem 1(iv) (uniqueness for a.e. fixed ω, anticipating solutions, all b) | NEW AS FAR AS WE CAN TELL for d ≥ 3; for d = 1: Bakhtin–Cator–Khanin, Bakhtin–Li, Janjigian–Rassoul-Agha–Seppäläinen, [Li26, Theorem 3.2] (order and strong-disorder arguments; there exceptional velocities have to be excluded when all velocities are considered at once) |
| Theorem 1(v) (almost sure pullback attraction) | NEW AS FAR AS WE CAN TELL for d ≥ 3; [HKN26, Theorem 2] and `targets/global-solutions-she/` have convergence in probability; d = 1: [Li26, Theorem 3.3] and its predecessors |
| Theorem 2 | NEW AS FAR AS WE CAN TELL |
| Corollary 3 | NEW AS FAR AS WE CAN TELL for d ≥ 3. Existence and diffusivity of an infinite-volume polymer in weak disorder: Comets–Yoshida, Ann. Probab. 34 (2006), 1746–1770; existence for each velocity: [Li26, Theorem 3.5]; d = 1 uniqueness: Bakhtin–Li, Janjigian–Rassoul-Agha, [Li26] |

**Credit for the methods.** Representation of positive ancient solutions of the heat equation by e^{−v·y+|v|²t/2}: Widder; Lin–Zhang (Comm. Pure Appl. Math. 72 (2019), 2006–2028). Factorization of point-to-point partition functions: Sinai 1995, Kifer 1997, Vargas 2006, Cosco–Nakajima–Nakashima 2022, Hurth–Khanin–Navarro Lameda 2026. Sub-Gaussian lower tail by concentration: Talagrand; Carmona–Hu 2002; Moreno Flores 2014; Caravenna–Toninelli–Torri 2017; Comets–Cosco–Mukherjee 2020 (Theorem 1.3) — Lemma 5 is that argument. Hypercontractivity for partition functions: used e.g. by Caravenna–Sun–Zygouras (Ann. Probab. 48 (2020), 1086–1127). The possibility to combine hypercontractivity with a union bound for small β was mentioned, without proof, in the audit record of `targets/global-solutions-she/`.

## 7. What an auditor should attack hardest

1. Lemma 3(d), (e): the densities ρ and the claim that the constants grow only polynomially in |q| (bridges with large slopes).
2. Lemma 4: that every difference to which Nelson's theorem is applied is of the form Σ±𝓩^β_I[𝐏] with the *same* β (so that it is P_ϑ of the same expression at β'); in particular the product Ẑ^+Ẑ^− over disjoint windows. The product Z^+Z^− over overlapping windows is *not* of this form and is treated by Hölder's inequality.
3. Lemma 6 and the choice of p₀, β₀: p₀ must not depend on anything but d (it is fixed before β₀), and the exponent 1/100 has to be small compared with 1/8 (Proposition 7(c), 8).
4. Theorem D, Step 2: tightness and uniform integrability from the *future* values u(0,t'), t' > t. This is the step that replaces any assumption on measurability or growth.
5. Theorem D, Step 3: identification of μ from u.
6. Proposition 7(d), (e): passage from fixed to all parameters.
7. Theorem 2: the coordinates (z,s,y,t,b), and that the event does not depend on f, b, s.

## 8. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Almost sure uniqueness for small coupling.}
Let $d\ge3$, let the forcing be $\beta\,\xi$, $\xi(t,x)=\int\varphi(x-w)\,W(t,dw)$, $W$ space-time white noise,
$\varphi$ bounded with compact support, and let $Z^{y,t}_{x,s}$ be the fundamental solution of
$\partial_tu=\frac12\Delta u+\beta\xi u$. A \emph{positive global solution} for a fixed realisation $\omega$ is a function
$u>0$ on $\mathbb R^d\times\mathbb R$ with $u(y,t)=\int u(x,s)Z^{y,t}_{x,s}(\omega)\,dx$ for all $s<t$; no measurability in $\omega$ is assumed.

\begin{theorem*}
There is $\beta_0(d,\varphi)>0$ such that for $0\le\beta\le\beta_0$ there is an event of probability one on which the following holds.
\begin{enumerate}
\item For every $v\in\mathbb R^d$ there is a positive global solution $\mathcal G_v$ with
$-\ln\mathcal G_v(x,t)=v\cdot x-\frac12|v|^2t+O(\ln(2+|x|+|t|))$, and
$Z^{y,t}_{x,s}/Z^{0,0}_{x,s}\to\mathcal G_v(y,t)/\mathcal G_v(0,0)$ as $s\to-\infty$, $x/s\to v$, locally uniformly in $v,y,t$.
\item Every positive global solution is $\int\mathcal G_v\,\mu(dv)$ with a unique measure $\mu$. If
$-\ln u(x,t_1)=b\cdot x+o(|x|)$ at one time $t_1$, then $u=c\,\mathcal G_b$.
\item If $u_T$ solves the equation for $t>-T$ with data $e^{-b\cdot x-\Psi(x)}$ at time $-T$, $\Psi(x)=o(|x|)$, then
$u_T(y,t)/u_T(0,0)\to\mathcal G_b(y,t)/\mathcal G_b(0,0)$ locally uniformly as $T\to\infty$, for all $b$ and $\Psi$ at once.
\item Let $\sigma<1$ and $\beta\le\beta_0(d,\varphi,\sigma)$. On an event of probability one, for all $b$, all $\Psi$ with
$|\Psi(x)|\le A(1+|x|)^\sigma$ and the solution $u$ with data $e^{-b\cdot x-\Psi(x)}$ at time $0$,
$\ln\frac{u(y,t)}{u(0,t)}-\ln\frac{\mathcal G_b(y,t)}{\mathcal G_b(0,t)}\to0$ as $t\to\infty$, locally uniformly in $y$.
\end{enumerate}
\end{theorem*}
\noindent\emph{Idea of the proof.} The point-to-point partition function factorizes into a factor that depends on the noise near its
starting point and a factor that depends on the noise near its end point, with an error $O(T^{-1/8})$ in $L^2$. By hypercontractivity the
same rate holds in $L^p$ if $\beta\le c\,p^{-1/2}$. With $p=p(d)$ large, Kolmogorov's criterion, a union bound and the sub-Gaussian lower
tail of the partition function make the factorization uniform over all starting points $|x|\le T^{3/2}$; so the Martin kernels converge for
almost every realisation. A deterministic argument of Widder type gives (2); the exponential moments that it needs come from the
values $u(0,t')$ at later times. (3) and (4) follow from the same uniform estimates and Laplace's method.

\noindent\emph{What remains.} Larger $\beta$ (the $L^2$ region and the rest of weak disorder) for a fixed realisation; forcing that is
correlated in time or not Gaussian; the lattice. For $t\to\infty$ statement (4) is false for some $\Psi=o(|x|)$ (see above).
```

## Errata after the audit (21 December 2026, 23:55 PT)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction found no error in a proof. The following corrections concern the text around the theorems.

- **F1.** Section 5, Remark (1) ("In (d) the answer is probably no …") is withdrawn: it argues with the normalised functions 𝒢_v, but only the quotients 𝒢_v(y,t)/𝒢_v(0,t) enter Theorem 2; its exponent is also wrong (for |Ψ| ~ |x|^σ the velocity at time t is of order t^{−(1−σ)/(2−σ)}). Item (d) reads: "(d) whether in Theorem 2 one β works for all σ < 1; in this proof the dependence comes from the union bound."
- **F2.** Section 5, last row of the table: attraction in probability as t → ∞ for all Ψ = o(|x|) holds for β ≤ β₀(d,φ) and φ of any sign. It follows from Theorem 1(v): by stationarity of the noise (u(·,t)/u(0,t), 𝒢_b(·,t)/𝒢_b(0,t)) for data at time 0 has the same law as (u_t(·,0)/u_t(0,0), 𝒢_b(·,0)/𝒢_b(0,0)) for the same data at time −t. The counterexample to almost sure convergence is proved for φ ≥ 0.
- **F3.** Section 5, "So for small coupling and this class of forcing nothing of the question remains open." reads: "So for this class of forcing and small coupling all readings of the question are answered; for almost sure attraction as t → ∞ the bound on β may depend on σ."
- **F4.** Section 1: "PROVED" refers to the class of forcings named there. The source states the conjecture without naming a class of forcings.
- **F5.** Section 6, row on Theorem 1(iii): add that [Ch26, Section 1] formulates a Martin representation of the invariant measures of the linear equation as a conjecture (annealed form, general spaces), and that for d = 1 at temperature zero (directed landscape) eternal solutions are classified by F. Rassoul-Agha and M. Sweeney, arXiv:2605.21366.
- **F6.** Section 8: the environment `theorem*` is not defined on the sheet; the first line must name the class of forcings; in item (4) β₀(d,φ,σ) depends on σ in this proof. The text on the sheet replaces Section 8.
