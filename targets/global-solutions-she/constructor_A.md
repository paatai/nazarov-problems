Curated by Paata Ivanisvili

# N214: global solutions of the stochastic heat equation in continuous space, d ≥ 3, for every average velocity and all data of sublinear growth

Constructor A, sixteenth pass (area H2), Monday 21 December 2026 (times in PT; log at the end). Sheet:
`problems/N214-uniqueness-of-global-solutions-one-force-one-sol/problem.tex` (Hurth–Khanin–Navarro Lameda–Nazarov, J. Stat. Phys. 190 (2023), Section 1; the "main
conjecture" on the random Hamilton–Jacobi equation).

## 1. Status: PROVED (for Gaussian forcing that is white in time and smooth in space, in the whole L² region, with convergence in probability)

Model: d ≥ 3, forcing ξ Gaussian, white in time, obtained from space-time white noise by convolution in space with a bounded, non-negative, compactly supported kernel; coupling β with
β² < β²_{L²} (the L² region; it contains all small β). Equation ∂_t u = ½Δu + βuξ (Itô), equivalently ∂_tΦ + ½|∇Φ|² = ½ΔΦ − βξ + const for Φ = −ln u. For b ∈ R^d let
𝒢_b(y,t) = e^{−b·y+|b|²t/2} Z^{y,t,(b)}_{−∞}, where Z^{y,t,(b)}_{−∞} is the limit of the backward point-to-line partition functions of Brownian motion with drift b.

* **Theorem 1 (solutions forget the initial data).** Let b ∈ R^d and u(x,0) = f(x) = exp(−b·x − Ψ(x)) with Ψ measurable, locally bounded and Ψ(x) = o(|x|). Then for every y
  u(y,t)/u(0,t) − 𝒢_b(y,t)/𝒢_b(0,t) → 0 in probability as t → ∞ (for |y| ≤ r the probabilities of deviations are bounded uniformly in y; locally uniform convergence in y is not claimed). Hence for two such data with the same b,
  [Φ_1(y,t) − Φ_1(0,t)] − [Φ_2(y,t) − Φ_2(0,t)] → 0 in probability. The hypothesis on Ψ can be weakened to a condition (V_b), "f has velocity b", which also covers all compactly
  supported data (b = 0). If |Ψ(x)| ≤ c(1+|x|)^σ with 0 < σ < 1, both differences are O_P(t^{−γ}) with γ = (1−σ)(d−2)/(2d).
* **Theorem 2 (existence and uniqueness of global solutions).** 𝒢_b is a positive adapted global solution. Conversely, let u be any positive global solution that does not anticipate the noise, and suppose that at *one* time t_1
  −ln u(x,t_1) = b·x + o(|x|) a.s. Then u = c·𝒢_b with a random variable c > 0 that does not depend on (y,t); c is a constant if u is adapted. No stationarity in time is assumed, and instead of the growth condition it suffices that
  ln u(±Re_i,t_1) ≤ ∓Rb_i + o(R) in probability along some sequence R → ∞, i = 1,…,d. Since 𝒢_b satisfies this weaker condition, existence and uniqueness hold in the same class.
* **Theorem 3 (reduction in the whole weak-disorder region).** For every β in weak disorder (uniformly integrable partition functions), Theorems 1 (without the rate) and 2 follow from the local limit theorem
  *at zero displacement*, a single L¹ statement about 𝒵^{0,T}_{0,0}. In the L² region this statement is known ([CF, Proposition 4.1]); outside it Theorem 3 is conditional for this model.

These are the statements of the conjecture on the sheet (existence, uniqueness up to an additive constant, attraction of all data b·x + sublinear) for this forcing, for each fixed b, with convergence in probability (the sheet's "approach each other" is not made precise there; in the literature almost sure convergence is also asked).
Of the items listed under "What remains open" on the sheet they settle, *for this continuous model*: continuous space (both equations), b ≠ 0, merely sublinear data, and the extension from small β to the whole L² region. For lattice models, which are not shear invariant, these items stay open.

*Not claimed:* forcing correlated in time or non-Gaussian; weak disorder outside the L² region; global solutions that anticipate the noise (they are excluded in Theorem 2, as in [HKN26a, Definition 1]); almost sure convergence as t → ∞; one null set for all b simultaneously; pointwise sublinear growth of −ln 𝒢_b(·,t) − b·x
(it follows from known lower tail bounds when the kernel is smooth and radial, see Remark 3 in Section 6).

**Input.** The tilted factorization formula with an L¹ error that is uniform over *all* pairs of endpoints, and the continuity of the point-to-line limits in the drift: Theorem 1.1, Lemma 3.1, Corollary 3.3, Lemma 3.4 and
Proposition 5.1 of the project's paper [CF] = `paper/continuous-factorization/main.pdf` (N215; verified by a hostile audit, a blind reconstruction and two paper audits). They are quoted in Section 3. Everything else is proved here.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Facts (CF1)–(CF5) | quoted from [CF], [proved] there (N215, verified) |
| Lemmas 1–4, 7, 8; Propositions 5, 6; Theorems 1, 2; Corollary | [proved] in Sections 4–6 |
| Theorem 3 (reduction) | [proved] in Section 6; its conclusion outside the L² region is [conditional on (LLT)] |
| Remarks in Section 6 | as stated there; Remark 3 uses a cited theorem and is not used elsewhere |
| Lattice simulation (`code_A/check_attraction.py`) | [numerical], illustration only |
| Almost sure convergence, all b simultaneously, time-correlated or non-Gaussian forcing, weak disorder beyond L² | not claimed, open |
| Novelty | "new as far as we can tell", Section 8 |

## 3. Setting and quoted facts

**Noise and partition functions** (as in [CF], Section 1.2 and Section 2). W is a Gaussian white noise on R × R^d (time × space), d ≥ 3, on a probability space with probability P and expectation ⟨·⟩. φ ≥ 0 is bounded, measurable, not a.e.
zero, supported in the ball of radius ρ/2 about 0; ξ(r,x) = ∫φ(x−w)W(r,dw); R(x) = ∫φ(x+w)φ(w)dw. For an interval J ⊂ R let 𝒲_J be the σ-field generated by W on J × R^d and the null sets. For disjoint J, J' the σ-fields 𝒲_J, 𝒲_{J'} are
independent. p_r is the heat kernel, p_r^{(a)}(z) = p_r(z−ra). For s < t, Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s} is the point-to-point partition function,
 𝒵^{y,t}_{x,s} = E^{x,s→y,t}[exp(β∫_s^t ξ(B_r,r)dr − ½β²(t−s)R(0))] (Brownian bridge from (x,s) to (y,t)),
defined by its Wiener chaos expansion; ⟨𝒵^{y,t}_{x,s}⟩ = 1. For a ∈ R^d, Z^{T,(a)}_{x,s} (s < T ≤ ∞) and Z^{y,t,(a)}_S (−∞ ≤ S < t) are the forward and backward point-to-line partition functions of Brownian motion with drift a: forward,
started at (x,s); backward, ending at (y,t), with position y − (t−r)a plus a Brownian motion at time r. For a = 0 the superscript is dropped. β²_{L²} = sup{γ ≥ 0 : E_0 exp(γ∫_0^∞R(X_r)dr) < ∞}, X a Brownian motion with covariance 2I;
β²_{L²} ≥ 2(d−2)/(R(0)ρ²) > 0. *From now on β ≥ 0 and β² < β²_{L²}.* Put m = E_0exp(β²∫_0^∞R(X_r)dr) < ∞, θ_0 = (d−2)/(d+2), θ_1 = (d−2)/d. C, C_1, … denote constants that depend on d, β, φ and on the parameters named.

**Facts from [CF].**
(CF1) [Theorem 1.1] There are t_0 ≥ 1 and C_F such that for all s < t with T = t−s ≥ t_0 and *all* x, y ∈ R^d, with v = (y−x)/T: ⟨|𝒵^{y,t}_{x,s} − Z^{∞,(v)}_{x,s} Z^{y,t,(v)}_{−∞}|⟩ ≤ C_F T^{−θ_0}.
(CF2) [Lemma 3.1, Corollary 3.3] All functions Z^{T,(a)}_{x,s}, Z^{y,t,(a)}_S (T ≤ ∞, S ≥ −∞) have mean 1 and second moment at most m, and ⟨(Z^{y,t,(a)}_s − Z^{y,t,(a)}_{−∞})²⟩ ≤ C_A(t−s)^{1−d/2}, ⟨(Z^{T,(a)}_{x,s} − Z^{∞,(a)}_{x,s})²⟩ ≤ C_A(T−s)^{1−d/2}.
 The norm ‖𝒵^{y,t}_{x,s}‖_{L²} is finite and depends only on t−s.
(CF3) [Proposition 5.1 with Lemma 3.1] For |a−b| ≤ 1: ‖Z^{∞,(a)}_{x,s} − Z^{∞,(b)}_{x,s}‖_{L²} = ‖Z^{y,t,(a)}_{−∞} − Z^{y,t,(b)}_{−∞}‖_{L²} ≤ C_D|a−b|^{θ_1}.
 (The proposition is stated for b = 0. By Lemma 3.1 the second moments are m for every drift, and ⟨Z^{∞,(a)}_{x,s}Z^{∞,(b)}_{x,s}⟩ = E_0exp(β²∫_0^∞R(X_r + r(a−b))dr), similarly for the backward functions. So the norms depend only on a−b.)
(CF4) [Lemma 3.4] The law of the noise is invariant under translations in space and time and under the shears (r,w) ↦ (r,w+ru); Z^{∞,(a)}_{0,0}[W] = Z^∞_{0,0}[W^{−a}], where W^{−a} is a sheared noise with the law of W.
(CF5) [Section 2] 𝒵^{y,t}_{x,s} is 𝒲_{(s,t)}-measurable, Z^{T,(a)}_{x,s} is 𝒲_{(s,T)}-measurable, Z^{y,t,(a)}_S is 𝒲_{(S,t)}-measurable. If F = Σ_kI_k(g_k) and G = Σ_mI_m(h_m) have kernels with times in disjoint windows (the first one earlier), then FG = Σ_nI_n(Σ_{k+m=n}g_k⊗h_m) in L².

**Solutions.** The solution of ∂_tu = ½Δu + βuξ (Itô) on (s,∞) with u(·,s) = f ≥ 0 is
 (3.1) u(y,t) = ∫ f(x) Z^{y,t}_{x,s} dx.
This is the Feynman–Kac (mild) form; as in [HKN26a, Definition 1] we take it as the definition. It makes sense if ∫p_{t−s}(y−x)f(x)dx < ∞, and then ⟨u(y,t)⟩ equals this integral (Lemma 1).

**Weights and velocity.** For z ∈ R^d, T > 0 and measurable f : R^d → [0,∞) let M^z_T(f) = ∫p_T(z−x)f(x)dx, and if 0 < M^z_T(f) < ∞ and δ > 0,
 ω^z_{T,δ}(f) = M^z_T(f)^{−1} ∫_{|x+bT|>δT} p_T(z−x)f(x)dx.
(b is fixed and not shown in the notation.) *f has velocity b* if f is not a.e. zero, M^0_T(f) < ∞ for all T > 0, and
 (V_b) lim_{T→∞} ω^0_{T,δ}(f) = 0 for every δ > 0.
So the points x that contribute to the heat flow at (0,T) satisfy x = −bT + o(T).

## 4. Lemmas

**Lemma 1 (measurability).** The maps (x,y) ↦ 𝒵^{y,t}_{x,s}, x ↦ Z^{T,(a)}_{x,s} (T ≤ ∞) and y ↦ Z^{y,t,(a)}_S (S ≥ −∞) are continuous into L²(P). So they have versions that are jointly measurable in the space variables and ω, with respect to the product of the Borel σ-field and 𝒲_{(s,t)}, 𝒲_{(s,T)}, 𝒲_{(S,t)} respectively; we always use such versions. For such a family Y_x with sup_x⟨|Y_x|⟩ < ∞ and a finite measure q,
∫Y_xq(dx) is a.s. well defined and ⟨|∫Y_xq(dx)|⟩ ≤ ∫⟨|Y_x|⟩q(dx). In particular (3.1) is well defined.

*Proof.* The kernels of Z^{∞,(a)}_{x,s} are translates in space of those of Z^{∞,(a)}_{0,s}, and likewise for the backward functions. By the proof of [CF, Lemma 3.4(a)] and translation, the n-th kernel of 𝒵^{y,t}_{x,s} is f_n(r, w_1−ℓ(r_1), …, w_n−ℓ(r_n)) with f_n the kernel for x = y = 0 and
ℓ(r) = x + (r−s)(y−x)/(t−s). Such maps depend continuously on (x,y) in the strong topology of L² (check on continuous functions with compact support), and the squared norms of the kernels, multiplied by β^{2n}, are summable and do not depend on x, y. So the chaos expansions converge in L² uniformly and the maps
are continuous. A process that is continuous in probability has a jointly measurable version (Doob, *Stochastic Processes*, Theorem II.2.6). The rest is Fubini's theorem. ∎

**Lemma 2 (Chapman–Kolmogorov and tilting).** Let S < s < t and b ∈ R^d. Almost surely
(i) Z^{y,t}_{x,S} = ∫Z^{z,s}_{x,S}Z^{y,t}_{z,s}dz;
(ii) Z^{y,t,(b)}_S = ∫Z^{y,t}_{x,S} e^{b·(y−x)−|b|²(t−S)/2}dx;
(iii) Z^∞_{x,S} = ∫Z^{z,s}_{x,S}Z^∞_{z,s}dz.

*Proof.* (i) By (CF5) and independence ∫‖Z^{z,s}_{x,S}Z^{y,t}_{z,s}‖_{L²}dz = ∫‖Z^{z,s}_{x,S}‖_{L²}‖Z^{y,t}_{z,s}‖_{L²}dz = C∫p_{s−S}(z−x)p_{t−s}(y−z)dz < ∞, so the integral converges in L²(P) and can be computed in each chaos. By (CF5) the n-th kernel of the integrand is Σ_{k=0}^n of the products of
the kernels p_{s−S}(z−x)f_k^{x,S;z,s} and p_{t−s}(y−z)f_{n−k}^{z,s;y,t}. In the k-th product the variable z occurs only in p_{s−r_k}(z−z_k)p_{r_{k+1}−s}(z_{k+1}−z), and the integral over z gives p_{r_{k+1}−r_k}(z_{k+1}−z_k). The time domains {r_k < s < r_{k+1}}, k = 0,…,n, form a partition of Δ_n(S,t) up to a null set.
So the sum is the n-th kernel of Z^{y,t}_{x,S}.
(ii) Use p_τ(z)e^{b·z−|b|²τ/2} = p^{(b)}_τ(z) in every factor of the n-th kernel of Z^{y,t}_{x,S} and integrate over x: the factor p^{(b)}_{r_1−S}(z_1−x) integrates to 1, and what remains is the n-th kernel of Z^{y,t,(b)}_S. The interchange is justified as in (i), because ∫p_{t−S}(y−x)e^{b·(y−x)}dx < ∞.
(iii) Integrating (i) over y (the last heat kernel integrates to 1, so ∫Z^{y,T}_{x,S}dy = Z^T_{x,S}) gives Z^T_{x,S} = ∫Z^{z,s}_{x,S}Z^T_{z,s}dz for s < T < ∞. By independence and (CF2) ⟨∫Z^{z,s}_{x,S}|Z^T_{z,s}−Z^∞_{z,s}|dz⟩ ≤ (C_A(T−s)^{1−d/2})^{1/2}∫p_{s−S}(z−x)dz → 0 as T → ∞. ∎

**Lemma 3 (positivity).** (i) Z^{y,t}_{x,s} > 0 a.s. for all s < t and x, y. (ii) All random variables Z^{∞,(a)}_{x,s} and Z^{y,t,(a)}_{−∞} have the same law, that of F := Z^∞_{0,0}; ⟨F⟩ = 1 and F > 0 a.s.

*Proof.* (i) By [CF, Remark 2.1] 𝒵^{y,t}_{x,s} is the average over the Brownian bridge B of exp(βW(η_B) − ½β²‖η_B‖²), where η_B(r,w) = 1_{(s,t)}(r)φ(B_r−w) ∈ H = L²(R×R^d). The map B ↦ η_B ∈ H is measurable, so W(η_B) = Σ_k⟨η_B,e_k⟩W(e_k) has a version that is jointly measurable in (B,ω). So 𝒵^{y,t}_{x,s} is an average of strictly
positive numbers for a.e. ω.
(ii) For the forward functions this is (CF4). For the backward ones let W'(f) = W(f(−·,·)), again a white noise. Reversing the order of the times shows that the n-th kernel of Z^{0,0,(a)}_{−∞} at times r_1 < … < r_n < 0 is the n-th kernel of Z^{∞,(−a)}_{0,0} at times −r_n < … < −r_1, since p^{(a)}_τ(−z) = p^{(−a)}_τ(z). So Z^{0,0,(a)}_{−∞}[W] = Z^{∞,(−a)}_{0,0}[W'],
which has the law of F; translate. ⟨F⟩ = 1 by (CF2). *F > 0:* let N ≥ 1 be an integer. By Lemma 2(iii) F = ∫Z^{z,N}_{0,0}Z^∞_{z,N}dz, and a.s. Z^{z,N}_{0,0} > 0 for a.e. z by (i) and Fubini. So up to a null set {F = 0} = {Z^∞_{z,N} = 0 for a.e. z} ∈ 𝒲_{(N,∞)}. This holds for every N, so {F = 0} belongs to the tail σ-field of the independent
σ-fields 𝒲_{(n−1,n)}, n ≥ 1, and P(F = 0) ∈ {0,1} by Kolmogorov's law. As ⟨F⟩ = 1, P(F = 0) = 0. ∎

**Lemma 4 (data with velocity b).** N denotes a standard normal vector in R^d.
(i) Let r < ∞ and a > 0. There is C = C(d,b,r,a) such that for every measurable f ≥ 0, |z| ≤ r, δ > 0 and T ≥ a(1+2|b|/δ) with M^0_{T+a}(f) ∈ (0,∞) and ω^0_{T+a,1}(f) ≤ ½: M^z_T(f) < ∞ and ω^z_{T,δ}(f) ≤ C ω^0_{T+a,δ/2}(f).
In particular (a = 1), if f has velocity b, then sup_{|z|≤r}ω^z_{T,δ}(f) → 0 as T → ∞ for every δ > 0.
(ii) If f(x) = e^{−b·x−Ψ(x)} with Ψ measurable, locally bounded and Ψ(x) = o(|x|) as |x| → ∞, then f has velocity b.
(iii) If moreover |Ψ(x)| ≤ c(1+|x|)^σ with 0 < σ < 1, there are K, C depending on c, σ, b, d with ω^0_{T,δ}(f) ≤ C exp(−T^σ) for all T ≥ 1 and δ ≥ KT^{−(1−σ)/2}.
(iv) Every measurable f ≥ 0 that vanishes outside a bounded set, is not a.e. zero and has ∫f < ∞, has velocity 0.

*Proof.* (i) Note T ≥ a. From |x|² ≤ (1+a/T)|x−z|² + (1+T/a)|z|² we get |x|²/(2(T+a)) ≤ |x−z|²/(2T) + |z|²/(2a), that is, p_T(z−x) ≤ 2^{d/2}e^{r²/(2a)}p_{T+a}(x) for all x. This gives M^z_T(f) < ∞. If |x+bT| > δT, then |x+b(T+a)| > δT − a|b| ≥ δ(T+a)/2, because T ≥ a(1+2|b|/δ). So
 ∫_{|x+bT|>δT}p_T(z−x)f(x)dx ≤ 2^{d/2}e^{r²/(2a)} ω^0_{T+a,δ/2}(f) M^0_{T+a}(f).
Let L = |b|+1. If |x+b(T+a)| ≤ T+a, then |x| ≤ L(T+a) and
 p_T(z−x)/p_{T+a}(x) = ((T+a)/T)^{d/2} exp(−a|x|²/(2T(T+a)) + x·z/T − |z|²/(2T)) ≥ c_* := exp(−aL² − 2Lr − r²/(2a)).
So M^z_T(f) ≥ c_*(1−ω^0_{T+a,1}(f))M^0_{T+a}(f) ≥ ½c_*M^0_{T+a}(f). Divide.
(ii) Completing the square, ∫p_T(x)e^{−b·x}h(x)dx = e^{|b|²T/2}E h(−bT+√T N) for h ≥ 0. Let ε ∈ (0,1) and choose C_ε with |Ψ(x)| ≤ ε|x| + C_ε. By Jensen's inequality and E|N| ≤ √d,
 M^0_T(f) ≥ e^{|b|²T/2} e^{−C_ε−ε|b|T} E e^{−ε√T|N|} ≥ e^{|b|²T/2−C_ε−ε|b|T−ε√(dT)}.
On {|N| > δ√T} we have 1 ≤ e^{|N|²/4−δ²T/4}, and ε√T|N| ≤ 2ε²T + |N|²/8. Since E e^{3|N|²/8} = 2^d,
 ∫_{|x+bT|>δT}p_T(x)f(x)dx ≤ e^{|b|²T/2+C_ε+ε|b|T} E[e^{ε√T|N|}; |N| > δ√T] ≤ 2^d e^{|b|²T/2+C_ε+ε|b|T+2ε²T−δ²T/4}.
(The same computation without the restriction on N gives M^0_T(f) < ∞.) So ω^0_{T,δ}(f) ≤ 2^d exp(2C_ε + ε√(dT) − (δ²/4 − 2ε² − 2ε|b|)T), which tends to 0 if ε is chosen with 2ε²+2ε|b| < δ²/4.
(iii) For T ≥ 1, |Ψ(−bT+√T N)| ≤ c(1+|b|T)^σ + cT^{σ/2}|N|^σ ≤ C_2T^σ + |N|²/8 by Young's inequality (cT^{σ/2}n^σ ≤ n²/8 + C'T^{σ/(2−σ)} and σ/(2−σ) ≤ σ). As in (ii), the numerator of ω^0_{T,δ}(f) is at most e^{|b|²T/2+C_2T^σ−δ²T/4}E e^{3|N|²/8} and M^0_T(f) ≥ e^{|b|²T/2−C_2T^σ}E e^{−|N|²/8}. So ω^0_{T,δ}(f) ≤ Ce^{2C_2T^σ−δ²T/4}, and
δ²T ≥ K²T^σ. Take K² = 4(2C_2+1).
(iv) If f = 0 outside B(0,ℓ), then ω^0_{T,δ}(f) = 0 for δT > ℓ (b = 0). ∎

**Proposition 5 (key estimate).** There is C_1 = C_1(d,β,φ) such that for all s < t with T = t−s ≥ t_0 and all x, z, b ∈ R^d
 ⟨|𝒵^{z,t}_{x,s} − Z^{∞,(b)}_{x,s} Z^{z,t,(b)}_s|⟩ ≤ C_1 [ T^{−θ_0} + min(1, |x−z+bT|/T)^{θ_1} ].

*Proof.* Let v = (z−x)/T; then |v−b| = |x−z+bT|/T. By (CF1) we may replace 𝒵^{z,t}_{x,s} by Z^{∞,(v)}_{x,s}Z^{z,t,(v)}_{−∞} at the cost C_FT^{−θ_0}. If |v−b| ≤ 1, then by the Cauchy–Schwarz inequality, (CF2) and (CF3)
 ⟨|Z^{∞,(v)}_{x,s}Z^{z,t,(v)}_{−∞} − Z^{∞,(b)}_{x,s}Z^{z,t,(b)}_{−∞}|⟩ ≤ 2m^{1/2}C_D|v−b|^{θ_1};
if |v−b| > 1, the left side is at most 2m. Finally ⟨|Z^{∞,(b)}_{x,s}(Z^{z,t,(b)}_{−∞} − Z^{z,t,(b)}_s)|⟩ ≤ m^{1/2}(C_AT^{1−d/2})^{1/2}, and T^{−(d−2)/4} ≤ T^{−θ_0} because T ≥ 1 and d+2 ≥ 4. ∎

The point of using Z^{z,t,(b)}_s instead of Z^{z,t,(b)}_{−∞} is that all random variables in Proposition 5 are 𝒲_{(s,∞)}-measurable, so the data at time s may be random and depend on the past.

## 5. The main estimate

**Proposition 6.** Let b ∈ R^d, r < ∞ and η ∈ (0,1/10]. There are constants C, T_1, 𝓔_1 > 0 that depend only on d, β, φ, b, r, η, with the following property. Let s ∈ R, T ≥ T_1, t = s+T, |y| ≤ r, let f ≥ 0 be measurable with M^0_T(f), M^y_T(f) ∈ (0,∞), let δ ∈ (0,1], ω = max(ω^0_{T,δ}(f), ω^y_{T,δ}(f)) ≤ ½ and
 𝓔 := T^{−θ_0} + δ^{θ_1} + ω ≤ 𝓔_1.
Let u be given by (3.1). Then with probability at least 1−8η
 (5.1) | u(y,t)/u(0,t) − e^{−b·y} Z^{y,t,(b)}_s / Z^{0,t,(b)}_s | ≤ C𝓔.

*Proof.* For z ∈ {0,y} let M^z = M^z_T(f), let q^z be the probability measure with density p_T(z−x)f(x)/M^z, and
 U^z = u(z,t)/M^z = ∫𝒵^{z,t}_{x,s}q^z(dx), A^z = ∫Z^{∞,(b)}_{x,s}q^z(dx), G^z = Z^{z,t,(b)}_s.
Let D = {x : |x+bT| ≤ δT}; so q^z(D^c) ≤ ω. Assume T_1 ≥ t_0 (≥ 1).

*Step 1: ⟨|U^z − A^zG^z|⟩ ≤ C_2𝓔.* Integrate Proposition 5 with respect to q^z. On D the minimum is at most δ+r/T, outside D at most 1. Since (δ+r/T)^{θ_1} ≤ δ^{θ_1}+r^{θ_1}T^{−θ_1} and θ_1 > θ_0, the claim follows.

*Step 2: comparison of the weights.* On D, x·y/T = −b·y + (x+bT)·y/T, so
 p_T(y−x)/p_T(x) = exp(x·y/T − |y|²/(2T)) ∈ e^{−b·y}[e^{−δr−r²/(2T)}, e^{δr}].
Let Λ = (1−ω)^{−1}exp(δr+r²/(2T)) ≥ 1. Since (1−ω)M^z ≤ ∫_Dp_T(z−x)f(x)dx ≤ M^z for z = 0, y, we get
 (5.2) M^y/M^0 ∈ e^{−b·y}[Λ^{−1},Λ],
and on D the density dq^y/dq^0 = (p_T(y−x)/p_T(x))(M^0/M^y) lies in [Λ^{−2},Λ²]. So the total variation satisfies ‖q^y−q^0‖ ≤ (Λ²−1)+2ω. As ω ≤ ½, δ ≤ 1 and T ≥ 1, we have Λ ≤ C, Λ−1 ≤ C𝓔 and ‖q^y−q^0‖ ≤ C_4𝓔 with constants depending on r. Because ⟨Z^{∞,(b)}_{x,s}⟩ = 1 for all x, ⟨|A^y−A^0|⟩ ≤ C_4𝓔.

*Step 3: no small denominators.* Choose κ ∈ (0,1] with P(F < 2κ) ≤ η (Lemma 3). Then
 P(A^0 < κ) ≤ 2η: by Lemma 3 the expected value of q^0{x : Z^{∞,(b)}_{x,s} < 2κ} is at most η, so this q^0-mass is at most ½ with probability at least 1−2η, and then A^0 ≥ 2κ·½ = κ.
 P(G^0 < κ) ≤ P(Z^{0,t,(b)}_{−∞} < 2κ) + P(|G^0−Z^{0,t,(b)}_{−∞}| > κ) ≤ η + C_AT^{1−d/2}κ^{−2} ≤ 2η for T ≥ T_1.
 P(G^y > 1/η) ≤ η, since ⟨G^y⟩ = 1.

*Step 4.* By Markov's inequality and Steps 1, 2, outside an event of probability at most 3η: |U^z−A^zG^z| ≤ C_2𝓔/η for z = 0, y, and |A^y−A^0| ≤ C_4𝓔/η. So with probability at least 1−8η all these bounds and those of Step 3 hold; we work on this event. Let ρ^z = U^z − A^0G^z. Then |ρ^0| ≤ C_2𝓔/η and
|ρ^y| ≤ |U^y−A^yG^y| + |A^y−A^0|G^y ≤ C_5𝓔/η², C_5 = C_2+C_4. If 𝓔_1 is so small that C_5𝓔_1/η² ≤ κ²/2, then U^0 ≥ A^0G^0−|ρ^0| ≥ κ²/2, and
 | U^y/U^0 − G^y/G^0 | = |ρ^y − ρ^0G^y/G^0| / U^0 ≤ (C_5𝓔/η²)(1+1/(ηκ))(2/κ²) ≤ 4C_5𝓔/(η³κ³).

*Step 5.* u(y,t)/u(0,t) = (M^y/M^0)(U^y/U^0). By (5.2) |M^y/M^0−e^{−b·y}| ≤ e^{|b|r}(Λ−1) and M^y/M^0 ≤ e^{|b|r}Λ, and G^y/G^0 ≤ 1/(ηκ). So the left side of (5.1) is at most e^{|b|r}Λ·4C_5𝓔/(η³κ³) + e^{|b|r}(Λ−1)/(ηκ) ≤ C𝓔. ∎

**Lemma 7 (infinite past).** For b, r, η as in Proposition 6 there are C, T_1 such that for T = t−s ≥ T_1 and |y| ≤ r, with probability at least 1−5η, |Z^{y,t,(b)}_s/Z^{0,t,(b)}_s − Z^{y,t,(b)}_{−∞}/Z^{0,t,(b)}_{−∞}| ≤ CT^{−(d−2)/4} ≤ CT^{−θ_0}.

*Proof.* Write a_z = Z^{z,t,(b)}_s, A_z = Z^{z,t,(b)}_{−∞} and h = (C_AT^{1−d/2}/η)^{1/2}. By Lemma 3, Markov and Chebyshev, with probability at least 1−5η: A_0 ≥ κ, A_0 ≤ 1/η, A_y ≤ 1/η, |a_0−A_0| ≤ h, |a_y−A_y| ≤ h. If h ≤ κ/2, then a_0 ≥ κ/2 and |a_y/a_0−A_y/A_0| = |(a_y−A_y)A_0−(a_0−A_0)A_y|/(a_0A_0) ≤ (2h/η)/(κ²/2). ∎

**Lemma 8 (comparison with the heat flow, for arbitrary data).** For η ∈ (0,1/10] there are κ_1 ∈ (0,1] and T_η, depending only on d, β, φ, η, such that for all s ∈ R, T ≥ T_η, t = s+T, y ∈ R^d and all measurable f ≥ 0 with M^y_T(f) ∈ (0,∞), the function u of (3.1) satisfies
 P( u(y,t) ≥ κ_1M^y_T(f) ) ≥ 1−5η, P( u(y,t) ≤ η^{−1}M^y_T(f) ) ≥ 1−η.
If M^y_T(f) = ∞, then P(u(y,t) = ∞) ≥ 1−5η. Consequently, if u is a positive global solution (Section 6), then M^y_{t−s}(u(·,s)) ∈ (0,∞) a.s. whenever t−s ≥ T_{1/10}.

*Proof.* The second bound is Markov's inequality, since ⟨u(y,t)⟩ = M^y_T(f). For the first let v_x = (y−x)/T, Y_x = Z^{∞,(v_x)}_{x,s}, V_x = Z^{y,t,(v_x)}_s and let q be the probability measure with density p_T(y−x)f(x)/M^y_T(f). (The maps x ↦ Y_x, V_x are continuous into L², so they have measurable versions as in Lemma 1: for Y_x use (CF3) and Lemma 1; the same holds for x ↦ Z^{y,t,(v_x)}_{−∞}, and V_x is its conditional expectation given 𝒲_{(s,t)}, which is a contraction of L².)
By (CF1) and (CF2) ⟨|𝒵^{y,t}_{x,s}−Y_xV_x|⟩ ≤ C_FT^{−θ_0}+m^{1/2}(C_AT^{1−d/2})^{1/2} ≤ C_6T^{−θ_0} for all x. Choose κ ∈ (0,1] with P(F < 3κ) ≤ η/2. Then P(Y_x < 2κ) ≤ η and P(V_x < 2κ) ≤ P(F < 3κ)+C_AT^{1−d/2}κ^{−2} ≤ η for all x if T is large. So the expected q-mass of {x : Y_x < 2κ or V_x < 2κ} is at most 2η; with probability
at least 1−4η it is at most ½, and then ∫Y_xV_xq(dx) ≥ 2κ². With probability at least 1−η, ∫|𝒵^{y,t}_{x,s}−Y_xV_x|q(dx) ≤ C_6T^{−θ_0}/η ≤ κ² if T is large. So u(y,t)/M^y_T(f) = ∫𝒵^{y,t}_{x,s}q(dx) ≥ κ² =: κ_1 with probability at least 1−5η.
If M^y_T(f) = ∞, apply this to f_n ↑ f with M^y_T(f_n) < ∞ (restrict min(f,n) to balls): u(y,t) ≥ κ_1M^y_T(f_n) → ∞ on an event of probability at least 1−5η (limes superior of events). For the last statement let H ∈ 𝒜_s be the event M^y_{t−s}(u(·,s)) = ∞; conditionally on 𝒜_s, u(y,t) = ∞ with probability at least ½ on H, so P(H) = 0. ∎

## 6. Theorems

Let 𝒢_b(y,t) = e^{−b·y+|b|²t/2}Z^{y,t,(b)}_{−∞}; so 𝒢_b(y,t)/𝒢_b(0,t) = e^{−b·y}Z^{y,t,(b)}_{−∞}/Z^{0,t,(b)}_{−∞}.

**Theorem 1.** Let d ≥ 3, β ≥ 0, β² < β²_{L²}, b ∈ R^d, let f have velocity b (for example f(x) = e^{−b·x−Ψ(x)} with Ψ measurable, locally bounded, Ψ(x) = o(|x|)), and let u be the solution with u(·,0) = f. Then for all r < ∞ and ε > 0
 sup_{|y|≤r} P( | u(y,t)/u(0,t) − 𝒢_b(y,t)/𝒢_b(0,t) | > ε ) → 0 as t → ∞,
and the same holds for ln(u(y,t)/u(0,t)) − ln(𝒢_b(y,t)/𝒢_b(0,t)). If f = e^{−b·x−Ψ} with |Ψ(x)| ≤ c(1+|x|)^σ, 0 < σ < 1, then for every η > 0 there is C_η such that for all large t (how large depends also on σ, c, b, r, η)
 sup_{|y|≤r} P( | u(y,t)/u(0,t) − 𝒢_b(y,t)/𝒢_b(0,t) | > C_η t^{−γ} ) ≤ η, γ = (1−σ)(d−2)/(2d).

*Proof.* By Lemma 4(i) there are δ_T ↓ 0 such that ω_T := sup_{|z|≤r}ω^z_{T,δ_T}(f) → 0 as T → ∞ (choose δ_T = 1/k on [T_k,T_{k+1}) with T_k increasing fast enough). Apply Proposition 6 with s = 0, T = t, δ = δ_T, and Lemma 7. Given η, for large t the ratio u(y,t)/u(0,t) differs from 𝒢_b(y,t)/𝒢_b(0,t) by at most C(t^{−θ_0}+δ_t^{θ_1}+ω_t) → 0 with
probability at least 1−13η, uniformly for |y| ≤ r. As η is arbitrary, the first claim follows. For the logarithms note that by Lemma 3 and Markov's inequality, for |y| ≤ r the ratio 𝒢_b(y,t)/𝒢_b(0,t) lies in [e^{−|b|r}ηκ, e^{|b|r}/(ηκ)] with probability at least 1−4η, for all t. For the rate take δ_T = 2K(T+1)^{−(1−σ)/2}: by Lemma 4(i),(iii)
ω^z_{T,δ_T}(f) ≤ Cω^0_{T+1,δ_T/2}(f) ≤ Ce^{−T^σ} for large T (the condition T ≥ 1+2|b|/δ_T holds for large T), so 𝓔 ≤ C(T^{−θ_0}+T^{−(1−σ)θ_1/2}) ≤ CT^{−(1−σ)θ_1/2}, because (1−σ)θ_1/2 < (d−2)/(2d) ≤ (d−2)/(d+2) = θ_0. ∎

**Corollary (Hamilton–Jacobi form).** Let Φ_i(x,0) = b·x+Ψ_i(x), i = 1, 2, with Ψ_i measurable, locally bounded, Ψ_i(x) = o(|x|), and let Φ_i = −ln u_i, where u_i is the solution with u_i(·,0) = e^{−Φ_i(·,0)}. Then for every y, [Φ_1(y,t)−Φ_1(0,t)] − [Φ_2(y,t)−Φ_2(0,t)] → 0 in probability as t → ∞; if |Ψ_i(x)| ≤ c(1+|x|)^σ, 0 < σ < 1, it is O_P(t^{−γ}) with γ as in Theorem 1.
*Proof.* Apply Theorem 1 to both solutions. For the rate use |ln X − ln Y| ≤ 2|X−Y|/Y if |X−Y| ≤ Y/2, with Y = 𝒢_b(y,t)/𝒢_b(0,t), which is at least e^{−|b|r}ηκ with probability at least 1−4η. ∎
(Solutions of the Hamilton–Jacobi equation are defined here by the Cole–Hopf formula Φ = −ln u. If φ is smooth, Φ solves ∂_tΦ+½|∇Φ|² = ½ΔΦ−βξ+½β²R(0) in the Itô sense; the constant ½β²R(0) is the Itô correction and only adds a function of t to Φ.)

**Global solutions.** A *positive global solution* is a family of random variables u(y,t) ∈ (0,∞), (y,t) ∈ R^d×R, such that
(G1) u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}dx a.s. for all s < t and y;
(G2) for every s there is a σ-field 𝒜_s independent of 𝒲_{(s,∞)} such that (x,ω) ↦ u(x,s,ω) is measurable with respect to ℬ(R^d)⊗𝒜_s (u does not anticipate the noise). It is *adapted* if one can take 𝒜_s = 𝒲_{(−∞,s)}.
For b ∈ R^d and t_1 ∈ R consider the one-sided growth condition at time t_1
(U) there are R_k → ∞ such that for every ε > 0, every i ≤ d and both signs, P( ln u(±R_ke_i,t_1) ≤ ∓R_kb_i + εR_k ) → 1 as k → ∞.
It holds if −ln u(x,t_1) ≥ b·x − o(|x|) a.s. as |x| → ∞, in particular if −ln u(x,t_1) = b·x + o(|x|) a.s.

(For the a.s. form of the condition a jointly measurable version of u(·,t_1) is fixed; (U) does not depend on the version. For 𝒢_b we use the version of Lemma 1, changed to the value 1 on the null set, for each (y,t), where Z^{y,t,(b)}_{−∞} is not in (0,∞).)

**Theorem 2.** Let d ≥ 3, β ≥ 0, β² < β²_{L²} and b ∈ R^d.
(i) 𝒢_b is a positive adapted global solution; it satisfies (U) at every time; the law of the random function 𝒢_b(·,t)/𝒢_b(0,t) does not depend on t.
(ii) If u is a positive global solution that satisfies (U) at *one* time t_1, then there is a random variable c > 0 such that u(y,t) = c𝒢_b(y,t) a.s. for every (y,t) ∈ R^d×R. If u is adapted, c is a.s. constant.

*Proof.* (i) Positivity is Lemma 3, adaptedness (CF5), and the last statement follows from the invariance of the noise under time translations. (U) with R_k = k: ln 𝒢_b(±Re_i,t_1) = ∓Rb_i+|b|²t_1/2+ln Z^{±Re_i,t_1,(b)}_{−∞}, and P(ln Z^{±Re_i,t_1,(b)}_{−∞} > εR) ≤ e^{−εR} because the mean is 1.
*(G1):* by Lemma 2(ii), u_S(y,t) := e^{−b·y+|b|²t/2}Z^{y,t,(b)}_S = ∫Z^{y,t}_{x,S}e^{−b·x+|b|²S/2}dx for S < t. By Lemma 2(i) and Tonelli's theorem u_S(y,t) = ∫u_S(z,s)Z^{y,t}_{z,s}dz for S < s < t. Let S → −∞. The left side tends to 𝒢_b(y,t) in L² by (CF2). On the right, by independence and (CF2),
 ⟨∫|u_S(z,s)−𝒢_b(z,s)|Z^{y,t}_{z,s}dz⟩ ≤ (C_A(s−S)^{1−d/2})^{1/2}∫e^{−b·z+|b|²s/2}p_{t−s}(y−z)dz → 0.

(ii) *Step A: the velocity is seen from time t_1.* We show: for every δ > 0, ω^0_{t_1−s,δ}(u(·,s)) → 0 in probability as s → −∞. Let T = t_1−s, let ν_s be the image of the measure p_T(x)u(x,s)dx under x ↦ v = −x/T, and N_s = ν_s(R^d) = M^0_T(u(·,s)). Since p_T(y−x)/p_T(x) = e^{x·y/T−|y|²/(2T)},
 (6.1) M^y_T(u(·,s)) = e^{−|y|²/(2T)}∫e^{−v·y}ν_s(dv), and ω^0_{T,δ}(u(·,s)) = ν_s(|v−b| > δ)/N_s.
Let η ∈ (0,1/10], δ' = δ/√d, i ≤ d and R > 0. Taking y = −Re_i in (6.1),
 ν_s(v_i ≥ b_i+δ') ≤ e^{−R(b_i+δ')}∫e^{Rv_i}ν_s(dv) = e^{−R(b_i+δ')+R²/(2T)}M^{−Re_i}_T(u(·,s)).
By (G1), (G2) and Lemma 8, applied conditionally on 𝒜_s (Fubini's theorem on the product of (Ω,𝒜_s) and (Ω,𝒲_{(s,∞)})), for T ≥ T_η with probability at least 1−5η, M^{−Re_i}_T(u(·,s)) ≤ κ_1^{−1}u(−Re_i,t_1). By (U), if R = R_k with k large, u(−Re_i,t_1) ≤ e^{Rb_i+δ'R/2} with probability at least 1−η. By Lemma 8 again,
N_s ≥ ηu(0,t_1) with probability at least 1−η, and u(0,t_1) ≥ κ_2 with probability at least 1−η for some κ_2 = κ_2(η) > 0. Altogether, with probability at least 1−8η,
 ν_s(v_i ≥ b_i+δ')/N_s ≤ e^{−δ'R/2+R²/(2T)}/(κ_1κ_2η).
Given ε' > 0, first choose R = R_k so large that e^{−δ'R/2}/(κ_1κ_2η) ≤ ε'/2; then for T ≥ R² the right side is at most ε'. So limsup_{s→−∞}P(ν_s(v_i ≥ b_i+δ')/N_s > ε') ≤ 8η, and η is arbitrary. The same argument with y = +Re_i handles {v_i ≤ b_i−δ'}. Since {|v−b| > δ} is contained in the union of these 2d sets, Step A is proved.
*Step B.* Let t < t_1, r < ∞ and δ > 0. By Lemma 4(i) with a = t_1−t and T = t−s, sup_{|z|≤r}ω^z_{t−s,δ}(u(·,s)) ≤ Cω^0_{t_1−s,δ/2}(u(·,s)) as soon as ω^0_{t_1−s,1}(u(·,s)) ≤ ½ and −s is large; so it tends to 0 in probability as s → −∞.
*Step C.* Fix t < t_1, y and η ∈ (0,1/10], and let r = |y|. For s < t let T = t−s. By Step B there are δ_s ∈ (0,1], δ_s → 0, such that ω^0_{T,δ_s}(u(·,s)) and ω^y_{T,δ_s}(u(·,s)) tend to 0 in probability as s → −∞. Let ε_0 > 0 and let H_s ∈ 𝒜_s be the event that both are at most ε_0; P(H_s) → 1. Conditionally on 𝒜_s, u(·,t) is given by (3.1) with the data
f = u(·,s), and the noise after time s has its original law. So Proposition 6 gives, if ε_0 is small enough and −s is large enough: with conditional probability at least 1−8η on H_s,
 |u(y,t)/u(0,t)−e^{−b·y}Z^{y,t,(b)}_s/Z^{0,t,(b)}_s| ≤ C(T^{−θ_0}+δ_s^{θ_1}+ε_0).
By Lemma 7 we may replace s by −∞ in the second ratio, at the cost of CT^{−θ_0} and of an event of probability 5η. Let s → −∞, then ε_0 → 0 and η → 0. Since u(y,t)/u(0,t) − 𝒢_b(y,t)/𝒢_b(0,t) does not depend on s, it is 0 a.s. So for all y and all t < t_1
 (6.2) u(y,t) = c_t𝒢_b(y,t) a.s., c_t := u(0,t)/𝒢_b(0,t).
*Step D.* Let s < t_1 and t > s. By (6.2) and Fubini's theorem, a.s. u(x,s) = c_s𝒢_b(x,s) for a.e. x. So by (G1) for u and for 𝒢_b, u(y,t) = c_s∫𝒢_b(x,s)Z^{y,t}_{x,s}dx = c_s𝒢_b(y,t) a.s. If t < t_1, y = 0 gives c_t = c_s a.s. So all c_s, s < t_1, are a.s. equal to one random variable c, and u(y,t) = c𝒢_b(y,t) a.s. for all (y,t).
If u is adapted, then c = c_s a.s. is 𝒲_{(−∞,s)}-measurable for every s < t_1, so it is measurable with respect to the tail σ-field at −∞, which is trivial by Kolmogorov's law. ∎

**Theorem 3 (reduction in the whole weak-disorder region).** Let β ≥ 0 be such that the martingale (Z^T_{0,0})_{T>0} is uniformly integrable, and suppose:
(LLT) there are τ_T ∈ (0,T/2] with τ_T → ∞ and ε_1(T) := ⟨|𝒵^{0,T}_{0,0} − Z^{τ_T}_{0,0}Z^{0,T}_{T−τ_T}|⟩ → 0 as T → ∞.
Then Theorem 1 (without the rate), the Corollary and Theorem 2 hold for this β.
(In the L² region (LLT) is [CF, Proposition 4.1]. For discrete polymers it is known in the whole weak-disorder phase, including β_c [JL26, Theorem 1]; for the present model outside the L² region we know no reference.)

*Proof.* We go through Sections 3–6 and replace L² estimates by L¹ estimates. *Limits.* For finite T and S the facts of Section 3 hold for every β ([CF, Lemmas 3.1, 3.4]; second moments are finite). By uniform integrability Z^T_{0,0} converges in L¹; let g(T) = ⟨|Z^T_{0,0}−Z^∞_{0,0}|⟩ → 0. By (CF4) for finite horizons (jointly in the horizon) and time reversal,
Z^{s+T,(a)}_{x,s} and Z^{y,t,(a)}_{t−T} converge in L¹ as T → ∞ with the same error g(T), for all a, x, y, s, t. So the limits have mean 1 and depend continuously in L¹ on the space point, and Lemmas 1–3 hold, with g in place of the L² bounds in Lemma 2(iii).
*Drift.* Let ϖ(h) = sup_{T>0}⟨|Z^{T,(h)}_{0,0}−Z^T_{0,0}|⟩ ≤ 2. *ϖ(h) → 0 as h → 0:* for T ≤ L, Z^{T,(h)}_{0,0}−Z^T_{0,0} is the conditional expectation of Z^{L,(h)}_{0,0}−Z^L_{0,0} given 𝒲_{(0,T)}; for T ≥ L, by the triangle inequality and because Z^{·,(h)}_{0,0} has the law of Z^·_{0,0},
⟨|Z^{T,(h)}_{0,0}−Z^T_{0,0}|⟩ ≤ 2⟨|Z^T_{0,0}−Z^L_{0,0}|⟩+⟨|Z^{L,(h)}_{0,0}−Z^L_{0,0}|⟩. The first term is at most 2sup_{T≥L}⟨|Z^T_{0,0}−Z^L_{0,0}|⟩, small for large L; for fixed L, ⟨(Z^{L,(h)}_{0,0}−Z^L_{0,0})²⟩ = 2E_0[e^{β²∫_0^LR(X_r)dr}−e^{β²∫_0^LR(X_r+rh)dr}] → 0, because R is bounded and continuous (a convolution of two L² functions).
Let ϖ̄(ϱ) = sup_{|h|≤ϱ}ϖ(h). By (CF4) and time reversal two forward (or two backward) functions with the same base point and horizon and drifts a, b differ in L¹ by at most ϖ̄(|a−b|).
*Key estimate.* Let T = t−s, τ = τ_T. Then for all x, z, b
 ⟨|𝒵^{z,t}_{x,s}−Z^{s+τ,(b)}_{x,s}Z^{z,t,(b)}_{t−τ}|⟩ ≤ ε_1(T)+2ϖ̄(|x−z+bT|/T).
Indeed, with v = (z−x)/T in place of b the left side equals ε_1(T) by shear invariance; the two factors depend on disjoint time windows, so they are independent, they have mean 1, and we may change v to b in one factor after the other.
*Main estimate.* In the proof of Proposition 6 put A^z = ∫Z^{s+τ,(b)}_{x,s}q^z(dx) and G^z = Z^{z,t,(b)}_{t−τ}. Step 1 gives ⟨|U^z−A^zG^z|⟩ ≤ ε_1(T)+2ϖ̄(δ+r/T)+4ω. Step 2 is unchanged. In Step 3 choose κ with P(F < 3κ) ≤ η/2; then P(Z^{s+τ,(b)}_{x,s} < 2κ) ≤ P(F < 3κ)+g(τ)/κ ≤ η for all x if T is large, and the same holds for G^0.
Steps 4 and 5 are unchanged, with 𝓔 replaced by 𝓔' = ε_1(T)+ϖ̄(δ+r/T)+δ+ω+1/T, which bounds, up to constants, the errors of Steps 1 and 2 and tends to 0 as T → ∞, δ → 0, ω → 0. The result: for all ε > 0 and η there are T_1, 𝓔_1 > 0 such that T ≥ T_1, δ ≤ 𝓔_1, ω ≤ 𝓔_1 and |y| ≤ r imply |u(y,t)/u(0,t)−e^{−b·y}Z^{y,t,(b)}_{t−τ}/Z^{0,t,(b)}_{t−τ}| ≤ ε with probability at least 1−8η; all these random variables are 𝒲_{(s,t)}-measurable. Lemma 7 holds with t−τ in place of s and error o(1), by Markov's inequality with g(τ). Lemma 8 holds with Y_x = Z^{s+τ,(v_x)}_{x,s}, V_x = Z^{y,t,(v_x)}_{t−τ}: the error ⟨|𝒵^{y,t}_{x,s}−Y_xV_x|⟩ is ε_1(T) for all x, and P(Y_x < 2κ), P(V_x < 2κ) ≤ η as above.
With this the proofs of Theorem 1, the Corollary and Theorem 2 apply; in Theorem 2(i) the limit S → −∞ is taken in L¹ with error g. ∎

**Remarks.** 1. *The growth condition is needed.* For b_1 ≠ b_2 the sum 𝒢_{b_1}+𝒢_{b_2} is a positive adapted global solution. It satisfies (U) for no b: its logarithm at ±Re_i is at least max_j(∓R(b_j)_i)+O(1) in probability (Lemma 3), so (U) would force b_i ≤ (b_j)_i ≤ b_i for j = 1, 2 and all i.
2. *Class of data.* (V_b) restricts only the heat flow of f. It allows zeros, unbounded oscillation on small sets, and compactly supported data, so Theorem 1 covers in one statement data from the "droplet" to e^{o(|x|)}. For f = e^{−b_1·x}+e^{−b_2·x} with |b_1| > |b_2| the velocity is b_1.
3. *Pointwise sublinear growth of 𝒢_b.* The uniqueness class (U) contains 𝒢_b without further estimates. For the two-sided statement −ln 𝒢_b(x,t) = b·x+o(|x|) a.s. one needs lower tails: if φ is smooth and radial, [CCM20, Theorem 1.3] gives sub-Gaussian lower tails, P(ln F < −θ) ≤ Ce^{−θ²/C}; with P(F > e^{ε|x|}) ≤ me^{−2ε|x|} and the Borel–Cantelli lemma this gives |ln Z^{x,t,(b)}_{−∞}| ≤ ε|x| for all but finitely many lattice points x ∈ Z^d, a.s., for every ε > 0. Not used above.
4. *Other models.* The Gaussian white noise enters only through shear and translation invariance, independence of disjoint time windows, Lemmas 2 and 3 and (LLT). For polymer models with these properties the same proof applies. For the Brownian polymer in a Poisson environment, an unrefereed preprint (Y. Shmalo, *Directional half moments for the Brownian polymer in a Poisson environment*, 4 December 2026)
announces the local limit theorem with factors on disjoint time windows in the whole weak-disorder region; with it one would get the analogues of Theorems 1 and 2 for that non-Gaussian forcing. We have not checked that preprint and claim nothing here.
5. *Pullback form.* Let u^{(T)} be the solution with data f at time −T. By invariance of the noise under time translations, the pair (u^{(T)}(y,0)/u^{(T)}(0,0), 𝒢_b(y,0)/𝒢_b(0,0)) has the law of (u(y,T)/u(0,T), 𝒢_b(y,T)/𝒢_b(0,T)) in Theorem 1. So Theorem 1 is equivalent to: u^{(T)}(y,0)/u^{(T)}(0,0) → 𝒢_b(y,0)/𝒢_b(0,0) in probability as T → ∞.
This attraction from the past, together with the fact that 𝒢_b(·,t) is a functional of the noise up to time t, is how the "one force – one solution principle" is described in [BK18, p. 7 of arXiv:1708.02134v2].

## 7. How this bears on the sheet, and what stays open

The sheet asks for: a global solution with average velocity b, unique up to an additive constant; and attraction of all solutions with data b·x+Ψ(x), Ψ sublinear, in weak disorder. Theorems 1, 2 give all of this for the forcing of Section 3 and β in the L² region, for each fixed b; for uniqueness, sublinear growth at one time is enough.
Compared with the closest previous result [HKN26a] (space Z^d, continuous time, b = 0, small β, |ln f(x)| ≤ c|x|^{1−ε}): continuous space, every b, every sublinear Ψ (and more), the whole L² region, uniqueness without stationarity in time (growth at one time suffices), no lower tail estimate, a rate.

Open: (1) forcing correlated in time, and non-Gaussian forcing (the factorization formula with uniform error is missing; see [CF, Section 7]); (2) weak disorder outside the L² region: by Theorem 3 it would suffice to prove (LLT), the local limit theorem at zero displacement; (3) almost sure convergence as t → ∞, and one exceptional null set for all b (the formulation of [BK18, Conjecture 1]); (4) the inviscid equation and strong disorder (not part of the restatement on the sheet).

## 8. Literature

**Read.** [HKNN] Section 1. [HKN26a] arXiv:2605.23222v1: Introduction, Section 2, Theorems 1–5, remarks after Theorem 3 ("We certainly believe that our results and methods can be extended to the continuous-space setting, and plan to address this problem in the future"; "In continuous space, this extension [to b ≠ 0] would be a simple consequence of shear-invariance";
"we believe that they can be extended to the whole of the L² regime"). [CF] Sections 1–5. [CCM20] arXiv:1902.04104v2, Theorems 1.1, 1.3. [CNN22] arXiv:2005.12689v1, Section 1.4. [Ch26] H. Chen, arXiv:2602.16126v5, Section 1. [Li26] L. Li, arXiv:2611.08355v1, abstract and Theorems 3.1, 3.2.

**Searched** (21 December 2026). Web searches for: global solutions of the stochastic heat equation / KPZ / Hamilton–Jacobi equation in d ≥ 3 and weak disorder; one force – one solution principle in higher dimensions; attraction of data with sublinear growth; continuous-space follow-ups of Hurth, Khanin and Navarro Lameda;
basin of attraction of the stationary solution; combinations of these phrases with "continuous space", "average velocity", "Brownian polymer". A second, independent search by a helper: arXiv by topic and by author (Khanin, Hurth, Navarro Lameda, Bakhtin, Dunlap, Gu, Mukherjee, Cosco, Junk, Nakajima, Nakashima, L. Li, H. Chen); papers citing arXiv:2605.23222 (none), arXiv:2605.09377 (1) and arXiv:2107.12738 (3), and the newest 30 papers citing each of [Ki97] and [BK18];
several preprint repositories. Not opened: Tessitore–Zabczyk, Gu–Li, Vargas, Janjigian–Rassoul-Agha–Seppäläinen; one citation index was mostly unavailable.
Navarro Lameda's thesis (Toronto, 2020) contains the semi-discrete results. No paper with Theorem 1 or 2 in continuous space was found.

**Known results in continuous space, d ≥ 3, weak disorder** (none contains Theorem 1 or 2).
* *Announced without proof.* Bakhtin and Khanin [BK18, p. 7 of the arXiv version] write that the one force – one solution principle "also can be proved in higher-dimensional (d ≥ 3) quadratic Hamiltonian case with positive viscosity and weak forcing", with references to the literature on weak disorder, but without a theorem, a proof or a class of data. We found no such proof;
  [HKN26a] (2026, also with Khanin) says that "at present there are only few mathematical results supporting this conjecture" and lists the continuous-space case as future work. So the statement was expected by experts.
* *Data that are uniformly bounded in x in mean square.* Kifer [Ki97] (Theorem 2.7 according to our helper search, which used a scanned text; we know it from the summary in [HKN26a, pp. 3–4]): convergence to the L²-stationary global solution if the initial condition is itself L²-stationary. Joseph, Khoshnevisan, Kim and Mueller [JKKM26, Lemma 6.2, Theorem 4.3(c)], for small noise and also for nonlinear equations:
  two solutions with sup_x⟨u_0(x)²⟩, sup_x⟨v_0(x)²⟩ < ∞ approach each other if the heat flow of u_0−v_0 tends to 0 in the same norm, and there is only one annealed invariant law for each mean. Chen, Ouyang, Tindel and Xia [COTX24, Theorem 5.14]: convergence in law for measures whose heat flow is asymptotically bounded. H. Chen [Ch26, Theorems 1.2, 1.7]: bounded data whose heat flow converges, and one stationary solution with
  uniformly bounded second moments for each mean. Data of the form e^{−Ψ} with unbounded Ψ, and b ≠ 0, are outside these classes.
* *Data that vary on the macroscopic scale*, u(0,x) = u_0(εx): [CCM20, Theorem 1.1] (ln u_0 continuous and bounded above), and Dunlap, Gu, Ryzhik and Zeitouni (quoted in [CNN22, Section 1.4]).
* *Existence.* Li [Li26, Theorem 3.1]: global solutions with every average velocity in every dimension; uniqueness and attraction only in d = 1 [Li26, Theorem 3.2]. In d = 1 the conjecture is known by different methods (Bakhtin–Cator–Khanin, Bakhtin–Li).

**Method and credit.** The strategy "factorization formula ⇒ attraction ⇒ uniqueness" is the one of [HKNN], [HKN26a]. The factorization at all endpoints with tilted factors rests on shear invariance, which is known ([CF, Section 1.5]), and [HKN26a] point out that shear invariance should give b ≠ 0. New here: the argument itself, which (a) uses the uniform tilted factorization directly, so that no truncation at a sub-ballistic scale is
needed and any sublinear Ψ is allowed; (b) replaces the lower tail estimate (Talagrand's method) by the soft Step 3; (c) works in the whole L² region; the uniqueness proof for non-anticipating solutions: stability with respect to random data, and the determination of the velocity from the growth at one time (Step A of Theorem 2); and the reduction to one point (Theorem 3).

**Verdict.** Theorems 1, 2, 3: NEW AS FAR AS WE CAN TELL, with two caveats: given [CF], the proof is short; and the attraction statement was expected and announced without proof ([BK18, p. 7]; the authors of [HKN26a] also announced a continuous-space extension). No written proof was found up to 21 December 2026. Uniqueness from the growth at one single time, and Theorem 3, we have not seen even as announcements.

## 9. The steps an auditor should attack hardest

1. (CF1) is used for all x ∈ R^d, with v = (z−x)/T unbounded, and is integrated against q^z. The uniformity over all endpoints is exact shear invariance.
2. Proposition 6, Step 2: total variation distance of q^y and q^0, and Step 3: the lower bound for A^0 (no ergodicity is used).
3. Theorem 2(ii), Step A (the exponential Chebyshev bound (6.1) together with Lemma 8, which holds for arbitrary data), and the conditioning on 𝒜_s. All random variables in (5.1) are 𝒲_{(s,∞)}-measurable; this is why Z^{z,t,(b)}_s and not Z^{z,t,(b)}_{−∞} appears in Proposition 5.
4. Lemma 3(ii): the 0–1 law.
5. Lemma 4(i): passage from z = 0 to |z| ≤ r with the shift T → T+a.
6. (CF3) for a general base drift b.

## 10. Other targets considered

* N190(b) (is Leb(C_a+λC_b) = 0 for some λ ≠ 0, e.g. a = 1/4, b = 1/3): I found a ten-line proof for all multiplicatively independent integers 1/a, 1/b ≥ 3, but it is KNOWN: J. Branch, "Zero-length projections of independent Cantor sets", preprint (version 1.0.1) of 1 December 2026, with a proof-assistant check, and an anonymous follow-up "Zero-length projections of multiplicatively invariant sets" of 7 December 2026; both unrefereed, with the same mechanism. Branch also proves the sharp
  dichotomy for digit blocks: null for a dense G_δ of λ if 1/(1/a−1)+1/(1/b−1) < 1, a finite union of intervals for every λ otherwise.
  **The sheet N190 says that (b) is entirely open; it should be updated.** For non-integer Pisot pairs the answer depends on the pair: if (1/a−2)(1/b−2) < 1, the gap lemma gives an interval in C_a+λC_b for every λ ≠ 0.
* N189, N190(a): the case λ = 1 for Pisot pairs needs a new idea (the resonance method fails for fixed λ by Baker's theorem). N188: long. N193: χ of T_4 is hard. N199, N212: unrefereed claims of full solutions. N203: far from elementary.
* Half sheets N187, N191, N196, N210, N215, N218, N230, N235: the remaining questions are the hard cores.

## 11. Numerical illustration (`code_A/check_attraction.py`; evidence only)

Lattice analogue in d = 3 (lazy simple random walk, i.i.d. Gaussian weights, β = 0.7, 12 noise samples, no boundary effects). D_n(y) = |ln(u_1(y,n)/u_1(0,n)) − ln(u_2(y,n)/u_2(0,n))|, averaged over samples and four points y near 0; Ψ(x) = 1.5|x|^{1/2}cos(3ln(1+|x|)) + sin(1.7x_1+0.9x_2).

| data u_1(·,0), u_2(·,0) | n = 9 | 18 | 24 | 30 | 36 |
|---|---|---|---|---|---|
| 1 and e^{−Ψ} (b = 0) | 0.415 | 0.317 | 0.262 | 0.212 | 0.175 |
| 1 and the indicator of {abs(x) ≤ 2} (b = 0) | 0.761 | 0.452 | 0.348 | 0.275 | 0.237 |
| e^{−b·x} and e^{−b·x−Ψ}, b = 0.35e_1 | 0.496 | 0.439 | 0.418 | 0.352 | 0.151 |
| 1 and e^{−b·x} (different velocities, tilt e^{−b·y} removed) | 0.104 | 0.093 | 0.106 | 0.141 | 0.116 |

The first three rows decrease, as Theorem 1 says for its continuous model; the last one does not. (Command: `python3 check_attraction.py 36 12`, about one minute.)

## 12. Proposed sheet text (LaTeX)

Preamble addition: `\newtheorem*{theorem*}{Theorem}`. Replace the two status lines and the section "Our progress"; in "Previous results" add the items at the end of this section. (The coordinator adds the verification status and the usual disclosure sentence.)

```latex
\textbf{Literature status:} PARTIALLY SOLVED (see Section~\ref{sec:prev}).\\
\textbf{Our progress:} The conjecture, in the form of the precise restatement and with convergence in probability, for Gaussian forcing that is white in time and
smooth in space, $d\ge3$, for every $\beta$ in the $L^2$ region (which contains all small $\beta$) and every fixed $b\in\R^d$; see Section~\ref{sec:our}.

\section{Our progress}\label{sec:our}
\textbf{Setting.} Let $d\ge3$, let $W$ be a Gaussian white noise on $\R\times\R^d$ (time $\times$ space) with expectation $\langle\cdot\rangle$, let $\phi\ge0$ be bounded, measurable,
compactly supported and not a.e.\ zero, and let $\xi(r,x)=\int\phi(x-w)\,W(r,dw)$, $R(x)=\int\phi(x+w)\phi(w)\,dw$. This is Kifer's continuous setting. Let $Z^{y,t}_{x,s}=p_{t-s}(y-x)\mathcal Z^{y,t}_{x,s}$ be the
normalized point-to-point partition function of Brownian motion in the potential $\beta\xi$ (so $\langle Z^{y,t}_{x,s}\rangle=p_{t-s}(y-x)$, the heat kernel). The solution of the stochastic heat equation
$\partial_tu=\frac12\Delta u+\beta u\,\xi$ (It\^o) with data $f$ at time $s$ is $u(y,t)=\int f(x)Z^{y,t}_{x,s}\,dx$, and $\Phi=-\ln u$ is the (Cole--Hopf) solution of $\partial_t\Phi+\frac12|\nabla\Phi|^2=\frac12\Delta\Phi-\beta\xi+\frac12\beta^2R(0)$.
Let $\beta^2<\beta_{L^2}^2:=\sup\{\gamma:E_0e^{\gamma\int_0^\infty R(X_r)dr}<\infty\}$, $X$ a Brownian motion with covariance $2I$ (the $L^2$ region). For $b\in\R^d$ let $Z^{\infty,(b)}_{x,s}$ and $Z^{y,t,(b)}_{-\infty}$ be the limits of
the forward and backward point-to-line partition functions of Brownian motion with drift $b$; they are positive and have mean $1$. Put
\[
\mathcal G_b(y,t)=e^{-b\cdot y+|b|^2t/2}\,Z^{y,t,(b)}_{-\infty},\qquad \Phi_b=-\ln\mathcal G_b .
\]
A \emph{positive global solution} is a family $u(y,t)>0$, $(y,t)\in\R^d\times\R$, with $u(y,t)=\int u(x,s)Z^{y,t}_{x,s}\,dx$ a.s.\ for all $s<t$ and $y$, such that $u(\cdot,s)$ is independent of the noise after time $s$ (the solution does not anticipate the
noise).

\begin{theorem*}[A: attraction]
Let $b\in\R^d$ and $u(x,0)=e^{-b\cdot x-\Psi(x)}$ with $\Psi$ measurable, locally bounded and $\Psi(x)=o(|x|)$. Then, for every $y$,
\[
\frac{u(y,t)}{u(0,t)}-\frac{\mathcal G_b(y,t)}{\mathcal G_b(0,t)}\longrightarrow0\quad\text{in probability as }t\to\infty .
\]
Hence for $\Phi_i(x,0)=b\cdot x+\Psi_i(x)$ with $\Psi_1,\Psi_2$ of sublinear growth, $[\Phi_1(y,t)-\Phi_1(0,t)]-[\Phi_2(y,t)-\Phi_2(0,t)]\to0$ in probability. If $|\Psi(x)|\le c(1+|x|)^\sigma$ (respectively $|\Psi_i(x)|\le c(1+|x|)^\sigma$), $0<\sigma<1$, these differences are $O_{\P}(t^{-\gamma})$ with
$\gamma=\frac{(1-\sigma)(d-2)}{2d}$. Non-negative integrable data with bounded support, not a.e.\ zero, are also attracted, with $b=0$.
\end{theorem*}

\begin{theorem*}[B: global solutions]
For every $b\in\R^d$, $\mathcal G_b$ is a positive global solution, adapted to the noise. If $u$ is a positive global solution and $-\ln u(x,t_1)=b\cdot x+o(|x|)$ a.s.\ as $|x|\to\infty$ at \emph{one} time $t_1$, then $u=c\,\mathcal G_b$ with a random
variable $c>0$ that does not depend on $(y,t)$. The growth condition can be weakened to: $\ln u(\pm Re_i,t_1)\le\mp Rb_i+o(R)$ in probability along a sequence $R\to\infty$, for $i=1,\dots,d$; $\mathcal G_b$ satisfies it. So in this class
$\Phi_b$ is the unique global solution of the Hamilton--Jacobi equation with average velocity $b$, up to an additive constant.
\end{theorem*}

\noindent\emph{Proof in brief.} The input is the tilted factorization formula of \cite{CF} (see N215): with $T=t-s$ and $v=(z-x)/T$, $\langle|\mathcal Z^{z,t}_{x,s}-Z^{\infty,(v)}_{x,s}Z^{z,t,(v)}_{-\infty}|\rangle\le C\,T^{-(d-2)/(d+2)}$ for \emph{all} endpoints (by the
shear invariance of the noise the error does not depend on $v$), together with $\|Z^{\infty,(v)}_{x,s}-Z^{\infty,(b)}_{x,s}\|_{L^2}\le C|v-b|^{(d-2)/d}$, the same for the backward functions, and $\|Z^{z,t,(b)}_{s}-Z^{z,t,(b)}_{-\infty}\|_{L^2}\le CT^{-(d-2)/4}$ for the backward functions with
horizon $s$. So
\begin{equation}\label{eq:key}
\bigl\langle\bigl|\mathcal Z^{z,t}_{x,s}-Z^{\infty,(b)}_{x,s}Z^{z,t,(b)}_{s}\bigr|\bigr\rangle\le C\Bigl[T^{-\frac{d-2}{d+2}}+\min\Bigl(1,\frac{|x-z+bT|}T\Bigr)^{\frac{d-2}d}\Bigr].
\end{equation}
Let $f=u(\cdot,s)$, $M^z=\int p_T(z-x)f(x)\,dx$ and let $q^z$ be the probability measure with density $p_T(z-x)f(x)/M^z$. If $f=e^{-b\cdot x-\Psi}$ with $\Psi$ sublinear, completing the square shows that $q^z$ is concentrated on $|x+bT|\le\delta T$ for every $\delta>0$, up to
an exponentially small mass. Integrating \eqref{eq:key} gives $u(z,t)/M^z=A^z\,Z^{z,t,(b)}_s+o(1)$ in $L^1$, $A^z=\int Z^{\infty,(b)}_{x,s}\,q^z(dx)$. On $|x+bT|\le\delta T$ the ratio $p_T(y-x)/p_T(x)=e^{x\cdot y/T-|y|^2/(2T)}$ is $e^{-b\cdot y+O(\delta|y|+|y|^2/T)}$; so
$M^y/M^0\to e^{-b\cdot y}$, the total variation of $q^y-q^0$ tends to $0$ and $\langle|A^y-A^0|\rangle\to0$. The denominators are not small: if $\P(Z^{\infty,(b)}_{0,0}<2\kappa)\le\eta$, then the expected $q^0$-mass of $\{x:Z^{\infty,(b)}_{x,s}<2\kappa\}$ is at most $\eta$, so
$\P(A^0<\kappa)\le2\eta$. The factor $A^0$ cancels in the quotient, and $u(y,t)/u(0,t)=e^{-b\cdot y}Z^{y,t,(b)}_s/Z^{0,t,(b)}_s+o(1)$ in probability. With $s=0$, $t\to\infty$ this is Theorem A.

For Theorem B note first that all quantities in this estimate depend only on the noise after time $s$, so it applies conditionally on $u(\cdot,s)$. \emph{The velocity.} Let $T=t_1-s$ and let $\nu_s$ be the image of $p_T(x)u(x,s)\,dx$ under $x\mapsto v=-x/T$; so
$M^y=e^{-|y|^2/(2T)}\int e^{-v\cdot y}\,\nu_s(dv)$. For arbitrary data the factorization formula gives $u(y,t_1)\ge\kappa_1M^y$ with probability at least $1-5\eta$, where $\kappa_1=\kappa_1(\eta)>0$ (the product $Z^{\infty,(v)}_{x,s}Z^{y,t_1,(v)}_s$ is rarely small, whatever $v$
is), and $M^0\ge\eta\,u(0,t_1)$ with probability at least $1-\eta$. With $y=-Re_i$ and Chebyshev's inequality, $\nu_s(v_i\ge b_i+\delta)\le e^{-R(b_i+\delta)+R^2/(2T)}M^{-Re_i}\le C_\eta e^{-\delta R/2+R^2/(2T)}$ by the growth condition at time $t_1$. Let $s\to-\infty$ and then
$R\to\infty$: $\nu_s/M^0$ concentrates at $b$, that is, the data $u(\cdot,s)$ have velocity $b$ seen from time $t_1$, and then also from every earlier time $t$. \emph{Conclusion.} The estimate above, with $t<t_1$ fixed and $s\to-\infty$, gives $u(y,t)/u(0,t)=\mathcal G_b(y,t)/\mathcal G_b(0,t)$ a.s.
The factor $u(0,t)/\mathcal G_b(0,t)$ is constant in time, because both functions solve the same linear equation, and the equation carries the identity to all later times. That $\mathcal G_b$ is a global solution follows from the Chapman--Kolmogorov equation and the identity
$\int Z^{y,t}_{x,S}e^{b\cdot(y-x)-|b|^2(t-S)/2}\,dx=Z^{y,t,(b)}_S$, letting $S\to-\infty$.

\medskip\noindent\textbf{Remarks.} (1) \emph{The whole weak-disorder region.} The proof uses the $L^2$ region only through the factorization formula. For any $\beta$ for which the martingale $(Z^T_{0,0})_T$ is uniformly integrable, Theorems A (without the rate) and B follow from the local limit theorem at
zero displacement: $\langle|\mathcal Z^{0,T}_{0,0}-Z^{\tau}_{0,0}Z^{0,T}_{T-\tau}|\rangle\to0$ for some $\tau=\tau_T\to\infty$, $\tau\le T/2$. For discrete polymers this is known in the whole weak-disorder phase \cite{JL26}. (2) A growth condition in Theorem B is needed:
$\mathcal G_{b_1}+\mathcal G_{b_2}$ is a global solution as well. (3) No lower tail estimate for the partition functions is used.

\medskip\noindent\textbf{Novelty and credit.} The strategy (factorization formula, then attraction, then uniqueness) is that of \cite{HKNN,HKN26}; Theorems 2 and 3 of \cite{HKN26} are the analogues on $\Z^d$ for $b=0$, small $\beta$ and $|\ln f(x)|\le c\|x\|^{1-\epsilon}$, and the authors
announced extensions to continuous space and to $b\ne0$. Bakhtin and Khanin \cite{BK18} had stated, without proof, that the principle ``also can be proved'' for $d\ge3$ and weak forcing. In continuous space, attraction was known for data that are uniformly bounded in $x$ in mean square, or vary on the macroscopic scale
\cite{Kif,JKKM26,Ch26,CCM20}, uniqueness for invariant laws and stationary solutions with bounded second moments \cite{JKKM26,Ch26}, and existence of global solutions with every average velocity in every dimension \cite{Li26}. New as far as we can tell: the proof of Theorems A and B for all sublinear data and all $b$, in the whole $L^2$ region, uniqueness without stationarity in time, and the reduction in Remark (1).

\medskip\noindent\textbf{What remains open.} Forcing correlated in time and non-Gaussian forcing; weak disorder outside the $L^2$ region (by Remark (1) the local limit theorem at one point would suffice); almost sure convergence, and one null set for all $b$.

Complete proofs: \texttt{targets/global-solutions-she/constructor\_A.md}.

% new bibliography entries
\bibitem{CF} Curated by Paata Ivanisvili, \emph{The factorization formula for continuum Brownian polymers in the sub-ballistic range}, \texttt{paper/continuous-factorization/main.pdf} (problem N215).
\bibitem{CCM20} F.~Comets, C.~Cosco, C.~Mukherjee, \emph{Renormalizing the Kardar--Parisi--Zhang equation in $d\ge3$ in weak disorder}, J.\ Stat.\ Phys.\ \textbf{179} (2020), 713--728; arXiv:1902.04104.
\bibitem{JL26} S.~Junk, H.~Lacoin, \emph{Local limit theorem for directed polymers in a random environment in the full weak disorder regime}, arXiv:2611.02998 (2 Nov 2026).
\bibitem{Ch26} H.~Chen, \emph{Martin boundary and invariant fields for multiplicative SHE}, arXiv:2602.16126 (v5, Aug 2026).
\bibitem{JKKM26} M.~Joseph, D.~Khoshnevisan, K.~Kim, C.~Mueller, \emph{The ergodic theory of SPDEs in a weak-noise regime}, arXiv:2603.18384 (19 Mar 2026).
\bibitem{Li26} L.~Li, \emph{Global solutions for continuous-time Burgers equations and infinite-volume polymer measures}, arXiv:2611.08355 (5 Nov 2026).
```

Additions to "Previous results" of the sheet: (a) *Existence in every dimension (2026).* Li [Li26, Theorem 3.1] (unrefereed): in continuous space, for Gaussian forcing white in time and correlated in space, at least one global solution for every average velocity in every dimension; uniqueness and attraction in d = 1 (Theorem 3.2). (b) *Bounded data and stationary
solutions.* Chen [Ch26, Theorems 1.2, 1.7] (unrefereed): for small β, stationary solutions with uniformly bounded second moments are determined by their mean, and bounded data whose heat flow converges are attracted. In "What remains open" record that continuous space, b ≠ 0, sublinear data and the whole L² region are settled for white-in-time Gaussian forcing in continuous space (in probability); for lattice models b ≠ 0 and merely sublinear data stay open.

## 13. References

[HKNN] T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov, J. Stat. Phys. 190 (2023), no. 10, 165; arXiv:2107.12738. [HKN26a] T. Hurth, K. Khanin, B. Navarro Lameda, On global solutions to the semidiscrete stochastic heat equation, arXiv:2605.23222 (22 May 2026) (= [HKN26] on the sheet). [CF] see Section 1. [BK18] Yu. Bakhtin, K. Khanin, Nonlinearity 31 (2018), R93–R121; arXiv:1708.02134. [Ki97] Yu. Kifer,
Probab. Theory Related Fields 108 (1997), 29–65. [CCM20], [JL26], [Ch26], [Li26], [JKKM26]: as in the bibliography entries above. [COTX24] L. Chen, C. Ouyang, S. Tindel, P. Xia, On ergodic properties of stochastic PDEs, arXiv:2412.03521 (2024). [CNN22] C. Cosco, S. Nakajima, M. Nakashima, Stochastic Process. Appl. 151 (2022), 127–173; arXiv:2005.12689.

## 14. Log (PT)

14:35 start, triage; 14:41 N190(b) chosen, literature check: known (Branch, 1 December 2026); 14:43 switch to N214; 14:52 complete first version (Theorems 1, 2); 14:55 Theorem 3 and simulation; 14:57 sheet text; 15:01 Theorem 2 strengthened (growth at one time instead of stationarity or average velocity; Lemma 8); 15:02 sheet text adapted, second reading; 15:03–15:08 check by a fresh reader (no fatal error; nine small repairs, all made: rate exponent simplified, measurability of versions, wording of scope); 15:09 final version; 15:15 credits completed after a second literature search ([BK18] announcement, [JKKM26], [COTX24]; Remark 5 added); no theorem or proof changed.
