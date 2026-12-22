Curated by Paata Ivanisvili

# N073: zeros of the Gaussian entire function as a weakly correlated perturbation of the square lattice

Problem N073 (Nazarov–Sodin, ICM 2010 survey, Section 2.1, after Theorem 2.1, and Section 1.4.2). Target S3 of the seventeenth pass.
Constructor A. Started 15:43 PT, completed 16:30 PT, Monday 21 December 2026. Status: **PROVED (written proof, not yet audited)**; see the ledger at the end of the box.

## 0. Claims

**Setting.** Λ = √π(Z+iZ); μ ~ ν means that μ, ν ∈ Λ are nearest neighbours (|μ−ν| = √π). F(z) = Σ_{n≥0} ζ_n z^n/√(n!), ζ_n i.i.d. standard complex
Gaussian (the Gaussian entire function, GEF); 𝒵 is its zero set. For a field ξ = (ξ_λ)_{λ∈Λ} of complex random variables and A ⊂ Λ put
ξ_A = (ξ_λ)_{λ∈A}; P_{ξ_A} is its law; dist(A,B) is the Euclidean distance; ‖P−P'‖_TV = sup_Θ |P(Θ)−P'(Θ)|. "Labels": an i.i.d. family
X = (X_λ)_{λ∈Λ} of random elements of a Polish space 𝒳; (θ_λX)_μ = X_{λ+μ}. All constants C, c > 0 below are absolute.

> **Theorem 1.** There are i.i.d. labels X = (X_λ)_{λ∈Λ} and a measurable Ψ: 𝒳^Λ → C such that the field ξ_λ := Ψ(θ_λX), λ ∈ Λ, has the
> following properties.
> (a) Almost surely λ ↦ λ+ξ_λ is a bijection of Λ onto the zero set of a Gaussian entire function F (which is itself a function of X).
> In particular ξ is invariant in law under the shifts of Λ and {λ+ξ_λ : λ∈Λ} has the law of 𝒵.
> (b) P{|ξ_λ| > R} ≤ C e^{−cR⁴} for all R ≥ 0.
> (c) (Quasi-locality.) For every r ≥ 1 there is a measurable function Ψ_r of (X_μ)_{|μ|≤r} such that ξ^{(r)}_λ := Ψ_r(θ_λX) satisfies
>   P{ |ξ_λ − ξ^{(r)}_λ| > e^{−cr²} } ≤ C e^{−cr}.
>
> **Theorem 2 (decay of covariances).** Let ξ be the field of Theorem 1.
> (i) Let A ⊂ Λ be finite and non-empty, B ⊂ Λ non-empty (**B may be infinite**), d = dist(A,B) ≥ 1, and let φ: C^A → [−1,1], ψ: C^B → [−1,1] be measurable and
>   1-Lipschitz for the sup norms (|ψ(x)−ψ(y)| ≤ sup_{μ∈B}|x_μ−y_μ|). Then |cov(φ(ξ_A), ψ(ξ_B))| ≤ C|A| e^{−cd}.
> (ii) For λ ≠ μ: |E ξ_λ ξ̄_μ − Eξ_λ·Eξ̄_μ| + |E ξ_λ ξ_μ − Eξ_λ·Eξ_μ| ≤ C e^{−c|λ−μ|}.
>
> **Theorem 3 (mixing in total variation; all bounded measurable functions).** Let ξ be the field of Theorem 1. For all finite non-empty
> A, B ⊂ Λ with d = dist(A,B) ≥ 1,
>   ‖P_{(ξ_A,ξ_B)} − P_{ξ_A} ⊗ P_{ξ_B}‖_TV ≤ C(|A|+|B|) e^{−cd}.
> Hence |cov(φ(ξ_A),ψ(ξ_B))| ≤ C(|A|+|B|)e^{−cd} for all Borel φ, ψ with values in [−1,1]. In particular the pair coefficients
> β(λ,μ) = ‖P_{(ξ_λ,ξ_μ)} − P_{ξ_λ}⊗P_{ξ_μ}‖_TV are at most C e^{−c|λ−μ|}.
>
> **Theorem 4 (upper bounds of the Jancovici–Lebowitz–Manificat law, derived from the structure of ξ).** Let N(R) = #{λ∈Λ : |λ+ξ_λ| ≤ R} be the number of points of 𝒵 in D(0,R). There are absolute
> constants C, c such that for all R ≥ 1: P{|N(R)−R²| > s} ≤ C exp(−c s³/R²) for CR ≤ s ≤ R², and P{|N(R)−R²| > s} ≤ C exp(−c s²) for s ≥ R². (For s = R^α: exponents 3α−2 for 1<α≤2, 2α for α≥2.)

**The notion of weak correlation that is fixed here.** ξ is a factor of i.i.d. labels which is, up to an error e^{−cr²} and outside an event of
probability Ce^{−cr}, a function of the labels at distance ≤ r (Theorem 1(c)): "exponential quasi-locality". Theorem 2 shows that this implies the decay of covariances
of bounded Lipschitz functions (its proof uses only (b), (c)). Theorem 3 is the stronger statement for total variation. A coding radius with
respect to F itself would be an empty notion: F is analytic, so its restriction to any small disc determines it everywhere; this is why the
labels are used and why (c) contains a small error e^{−cr²}.

**What is not claimed.** (1) The rate e^{−cd} is not claimed to be sharp (the covariance of F decays like e^{−d²/2}). (2) In total variation nothing is claimed for
infinite sets (Theorem 3); for bounded Lipschitz functions one of the two sets may be infinite (Theorem 2). (3) ξ is a factor of i.i.d. labels, not a function of the zero
set alone. (4) In the JLM law the range α < 1, that is s < CR, and the lower bounds are not derived from ξ; the explanation in words in 10.2 is heuristic.
By-product: the tail in (b) has no logarithm, and e^{−cR⁴} is the best possible order (hole probability); see Section 11.

**Ledger.** Theorem 1 [proved], Theorem 2 [proved], Theorem 3 [proved], Theorem 4 [proved], the explanation in words in 10.2 [heuristic].

**Idea in five lines.** Let σ be the Weierstrass sigma function of Λ. M = F/σ is meromorphic, its zeros are 𝒵, its poles are Λ, and its law is
invariant under the shifts of Λ. The increments of arg M along the sides of the cells Q_λ give a real flow f on Z² with divergence
#(𝒵∩Q_λ) − 1; subtracting the gradient of the function (1/2π)Arg M ∈ [0,1) at the corners makes it *integer valued*, changes it by less than 1, and is
completely local. This is the finitary rounding. On scale L the flow through a contour is ≪ L² except with probability e^{−cL⁴}; so a random partition of
Λ into blocks of (random) size ℛ, P{ℛ>t} ≤ Ce^{−ct⁴}, chosen by a greedy rule with independent labels, can exchange its surplus zeros with
neighbouring blocks and then match inside.

---

## 1. Preliminaries: F, σ and the noise

**1.1. Notation.** D(z,r) is the closed disc, m the Lebesgue measure on C. Q = [−√π/2, √π/2)², Q_λ = λ+Q (area π; the Q_λ, λ∈Λ, tile C). 𝔾 = ∪_λ ∂Q_λ is the
grid, Λ* = Λ+√π(1+i)/2 the set of its vertices. L, L' … run over reals ≥ 1 unless stated otherwise. For an entire function P put
|P|_*(z) = |P(z)|e^{−|z|²/2} and (T_wP)(z) = P(z+w)e^{−z w̄−|w|²/2}. Then

(1.1) |T_wP|_*(z) = |P|_*(z+w), and T_wT_{w'} = (unimodular constant)·T_{w+w'}.

U = log|F|_* = log|F| − |z|²/2. For fixed w the function T_wF is a GEF (its covariance is e^{(z+w)(z̄'+w̄) − z w̄ − w z̄' − |w|²} = e^{z z̄'}), hence U(·+w) has the law of U.
For fixed z: |F|_*(z)² is exponential with mean 1, and (T_zF)(0) = F(z)e^{−|z|²/2} and (T_zF)'(0) are independent standard
complex Gaussians (the first two coefficients of the GEF T_zF).

𝓕 is the Fock space of entire P with ‖P‖² = π^{−1}∫|P|_*²dm < ∞; P(z) = π^{−1}∫e^{z w̄}P(w)e^{−|w|²}dm(w), so |P|_* ≤ ‖P‖ pointwise.

(1.2) For entire P, an integer p ≥ 1 and all z: |P|_*(z)^{2p} ≤ (ep/π) ∫_{D(z,1)} |P|_*^{2p} dm.
*Proof.* |T_zP|^{2p} is subharmonic, so with s = p^{−1/2} ≤ 1: |P|_*(z)^{2p} = |T_zP(0)|^{2p} ≤ (πs²)^{−1}∫_{D(0,s)}|T_zP|^{2p}dm ≤ (p/π)e^{ps²}∫_{D(z,s)}|P|_*^{2p}dm. ∎

(1.3) For a bounded Borel set K with 1-neighbourhood K_1: E sup_K |F|_*^{2p} ≤ (ep/π)·m(K_1)·p!. (From (1.2) and E|F|_*(z)^{2p} = p!.)

**1.2. The sigma function.** Let σ be the Weierstrass sigma function of Λ: entire, with simple zeros exactly at Λ. Then

(1.4) σ(z+ω) = ε(ω)σ(z)exp(ω̄z+|ω|²/2) for ω ∈ Λ, with ε(ω) ∈ {1,−1}.

*Proof.* Classically σ(z+ω) = ε(ω)σ(z)exp(η(ω)(z+ω/2)), where η: Λ → C is additive and ζ_W(z+ω) = ζ_W(z)+η(ω), ζ_W = σ'/σ. As iΛ = Λ, ζ_W(iz) = −iζ_W(z), so
η(iω) = −iη(ω). Legendre's relation η(ω_1)ω_2 − η(ω_2)ω_1 = 2πi for ω_1 = √π, ω_2 = i√π gives 2iη(ω_1)√π = 2πi, η(√π) = √π, η(i√π) = −i√π; by additivity η(ω) = ω̄. ∎
Hence |σ|_* is Λ-periodic. (This is the known remark that σ is the deterministic counterpart of F; see Section 11.)

**1.3. The noise.** Let V be complex white noise on C: φ ↦ ∫φdV is complex linear and centred Gaussian on L²(C), E|∫φdV|² = ∫|φ|²dm, E(∫φdV)² = 0. Put s = σ/|σ|
(s = 1 on Λ) and K(z,w) = π^{−1/2} s(w) e^{z w̄ − |w|²/2}. For Borel Y ⊂ C let
F_Y(z) = Σ_n ζ_n^Y z^n/√(n!), ζ_n^Y = ∫_Y π^{−1/2} s(w) w̄^n (n!)^{−1/2} e^{−|w|²/2} dV(w).
As E|ζ_n^Y|² ≤ 1, a.s. |ζ_n^Y| ≤ n for large n and F_Y is entire; for each z, F_Y(z) = ∫_Y K(z,w)dV(w) a.s. For Y = C the functions
π^{−1/2}s w̄^n(n!)^{−1/2}e^{−|w|²/2} are orthonormal, so **F := F_C is a GEF**. F = F_Y + F_{C∖Y}, and F_Y, F_{C∖Y} are independent. Moreover

(1.5) E|F_Y|_*(z)² = π^{−1}∫_Y e^{−|z−w|²}dm(w).

Put M = F/σ and M_Y = F_Y/σ. For ω ∈ Λ let V^ω be the white noise ∫φdV^ω = ∫φ(w−ω)dV(w).

(1.6) M[V^ω](z) = M[V](z+ω), and M_Y[V^ω](z) = M_{Y+ω}[V](z+ω).

*Proof.* It is enough that K(z+ω,w+ω)/σ(z+ω) = K(z,w)/σ(z). By (1.4), σ(z+ω) = ε(ω)σ(z)e^{ω̄z+|ω|²/2} and s(w+ω) = ε(ω)s(w)e^{i Im(ω̄w)}. So the left side is
π^{−1/2}s(w)/σ(z) times the exponential of (z+ω)(w̄+ω̄) − |w+ω|²/2 + i Im(ω̄w) − ω̄z − |ω|²/2 = zw̄ + ωw̄ + |ω|² − |w|²/2 − Re(ω̄w) − |ω|²/2 + i Im(ω̄w) − |ω|²/2
= zw̄ − |w|²/2, because ωw̄ = Re(ω̄w) − i Im(ω̄w). ∎

**1.4. Labels.** Let (e_j)_{j≥1} be an orthonormal basis of L²(Q), let τ_λ be uniform on [0,1], β_λ uniform on [0,2π), all independent of each other and of V, and
X_λ = ((∫_{Q_λ} e_j(w−λ)dV(w))_{j≥1}, τ_λ, β_λ). The X_λ are i.i.d., (V,τ,β) is a measurable function of X, and θ_ωX corresponds to (V^ω, τ_{·+ω}, β_{·+ω}).
By (1.6) every functional of (M,τ,β) that commutes with the shifts of Λ is a factor of X, and all probabilities concerning (M,τ,β) are invariant under
shifts of Λ. Note that |F|_* = |M||σ|_* and 𝒵 = M^{−1}(0) (off the null event 𝒵∩Λ ≠ ∅).

Almost surely 𝒵 ∩ (𝔾∪Λ) = ∅ and all zeros of F are simple (E#(𝒵∩N) = 0 for null sets N; simplicity: Section 8, (G3)). We work on this event.

## 2. The integer flow

For λ ~ μ let S = S_{λμ} be the common side of Q_λ and Q_μ, with end points v_1, v_2 ∈ Λ* ordered so that [v_1,v_2] is positively oriented as a part of ∂Q_λ. Let
f(λ→μ) = (1/2π)·(increment of a continuous branch of arg M along S from v_1 to v_2).
For v ∈ Λ* let h(v) ∈ [0,1) be the number with M(v) = |M(v)|e^{2πi h(v)}. Put

(2.1) g(λ→μ) = f(λ→μ) − h(v_2) + h(v_1).

**Lemma 2.1.** g(λ→μ) is an integer, g(μ→λ) = −g(λ→μ), |g−f| < 1, and with n(λ) := #(𝒵∩Q_λ)

(2.2) Σ_{μ~λ} g(λ→μ) = n(λ) − 1 for every λ ∈ Λ.

*Proof.* The increment of (1/2π)arg M along S is ≡ h(v_2)−h(v_1) mod 1; this gives integrality, and |h(v_2)−h(v_1)| < 1. Reversing the orientation gives antisymmetry. In the
sum over the four sides of Q_λ the differences of h telescope to 0 and the f's add up to the winding number of M along ∂Q_λ, that is the number of zeros minus
the number of poles of M in Q_λ, n(λ) − 1. ∎

g(λ→μ) depends only on the restriction of M to S_{λμ}. Put w(μ) = Σ_{ν~μ}|g(μ→ν)|.

## 3. The flow is small on large scales

**Lemma 3.1.** Almost surely, for all μ ∈ Λ: w(μ) ≤ C(1 + #(𝒵∩D(μ,10)) + ∫_{D(μ,10)}|∇U|dm).

*Proof.* Let H = T_μF. By (1.4), M(μ+ζ) = ±H(ζ)/σ(ζ). So 2πf(μ→ν) is the increment along a side S' ⊂ ∂Q of arg H minus that of arg σ; the latter is one of four
numbers. Let a_1,…,a_N be the zeros of H in the open disc |ζ|<10; H = e^G∏(ζ−a_j) with G holomorphic there. The increment of arg(ζ−a_j) along a segment that does not
contain a_j is at most π. The increment of Im G is at most √π·max_{S'}|G'|. For ζ ∈ S', |ζ| < 2, so by the mean value property |G'(ζ)| ≤ (9π)^{−1}∫_{D(0,5)}|G'|dm. Now
|G'| = |∇Re G| ≤ |∇log|H|| + Σ_j|ζ−a_j|^{−1}, ∫_{D(0,5)}|ζ−a|^{−1}dm ≤ 10π for every a, and ∇log|H|(ζ) = (∇U)(μ+ζ)+ζ. Hence |f(μ→ν)| ≤ C(1+N+∫_{D(μ,5)}|∇U|dm), and |g| ≤ |f|+1. ∎

**Lemma 3.2.** For every κ ∈ (0,1] there are C_κ, c_κ > 0 such that for all λ ∈ Λ and L ≥ 1
P{ Σ_{μ∈Λ, |μ−λ|≤L} w(μ) > κL³ } ≤ C_κ e^{−c_κL⁴}.

*Proof.* By stationarity λ = 0. Let η ∈ (0,1/10] (to be chosen, depending on κ). Choose x_1 = 0, x_2,…,x_J ∈ D(0,3L), J ≤ Cη^{−2}, such that the discs D(x_j,ηL) cover D(0,3L). Let
E_1 = {U ≤ ηL² on D(0,12L)}, E_2 = {for every j there is w_j ∈ D(x_j,ηL) with U(w_j) ≥ −ηL²}.

*P(E_1^c).* By (1.3) and Markov with p = ⌈L²⌉ ≤ 2L²: P(E_1^c) ≤ ep(12L+1)²p!e^{−2pηL²} ≤ CL⁴exp(2L²log(2L²) − 2ηL⁴) ≤ C_η e^{−ηL⁴}.

*P(E_2^c).* By stationarity of U it is at most J·P{U < −ηL² on D(0,ηL)}. On that event |F(z)| ≤ e^{−ηL²+η²L²/2} ≤ e^{−ηL²/2} for |z| ≤ ηL, and Cauchy's inequalities give
|ζ_n| ≤ √(n!)(ηL)^{−n}e^{−ηL²/2} ≤ e^{−ηL²/2} for all integers 0 ≤ n ≤ (ηL)² (since n! ≤ n^n ≤ (ηL)^{2n}). There are at least (ηL)² such n, and P{|ζ_n| ≤ t} ≤ t². So the probability is
at most exp(−ηL²·η²L²) = e^{−η³L⁴}.

From now on we are on E_1∩E_2.

(i) *Number of zeros.* Jensen's formula for H = T_{w_1}F, |w_1| ≤ L/10, in |ζ| ≤ 4eL: every zero in D(0,4L) contributes at least 1 to Σ log(4eL/|a|), so
#(𝒵∩D(w_1,4L)) ≤ max_{|ζ|=4eL}log|H| − log|H(0)| ≤ ηL² + (4eL)²/2 + ηL² ≤ 60L², because log|H(ζ)| = U(w_1+ζ)+|ζ|²/2 and D(w_1,4eL) ⊂ D(0,12L). Hence #(𝒵∩D(0,3L)) ≤ 60L².

(ii) *L¹ norm of U.* Fix j and s = 2ηL; D(w_j,s) ⊃ D(x_j,ηL). As log|T_{w_j}F| is subharmonic, πs²U(w_j) ≤ ∫_{D(0,s)}log|T_{w_j}F|dm = ∫_{D(w_j,s)}U dm + πs⁴/4. So
−∫_{D(w_j,s)}U dm ≤ 4πη³L⁴+4πη⁴L⁴ ≤ 8πη³L⁴, and with U ≤ ηL² on D(w_j,s): ∫_{D(w_j,s)}|U|dm = 2∫U^+ − ∫U ≤ 16πη³L⁴. Summation over j ≤ Cη^{−2} gives ∫_{D(0,3L)}|U|dm ≤ CηL⁴.

(iii) *L¹ norm of ∇U.* Let ε = √η·L ≤ L, ρ_ε a smooth radial probability density supported in D(0,ε) with |∇ρ_ε| ≤ Cε^{−3}, N_0(z) = (2π)^{−1}log|z|, k_ε = N_0 − N_0*ρ_ε. By Newton's
theorem k_ε = 0 outside D(0,ε), and ∫|∇k_ε|dm ≤ 2 sup_a∫_{D(0,ε)}dm(z)/(2π|z−a|) ≤ 2ε. The distributional Laplacian of U is ν = 2πΣ_{a∈𝒵}δ_a − 2m. In the interior of D(0,2L)
(indeed on D(0,3L−ε)) we have U − U*ρ_ε = Δk_ε*U = k_ε*ν, so ∇U = U*∇ρ_ε + (∇k_ε)*ν there, and
∫_{D(0,2L)}|∇U|dm ≤ Cε^{−1}∫_{D(0,3L)}|U|dm + 2ε|ν|(D(0,3L)) ≤ Cε^{−1}ηL⁴ + CεL² ≤ C√η L³,
by (ii) and |ν|(D(0,3L)) ≤ 120πL²+18πL².

(iv) *Conclusion.* If L ≥ 10, the discs D(μ,10), |μ| ≤ L, lie in D(0,2L) and have bounded multiplicity. By Lemma 3.1, Σ_{|μ|≤L}w(μ) ≤ C_5(L²+√η L³) with an absolute C_5. Choose η with
C_5√η ≤ κ/2; for L ≥ L(κ) := max(10,2C_5/κ) the sum is ≤ κL³. For L < L(κ) the lemma is trivial after enlarging C_κ. ∎

*Remark.* The use of L¹ averages on the scale L, instead of values on the unit scale, is what removes the logarithm: a dip of depth L² on a *unit* disc
costs only e^{−cL⁴/log L}, a dip of depth ηL² on a disc of radius ηL costs e^{−cL⁴}.

## 4. The scale function

Let κ_0 ∈ (0,1] be the absolute constant fixed in (5.6), and 𝓛 = {2^j : j ≥ 5}. For μ ∈ Λ, L ∈ 𝓛 let Bad(μ,L) be the event Σ_{|μ'−μ|≤L}w(μ') > κ_0L³. Define for z ∈ C

(4.1) ℛ(z) = sup( {32} ∪ { 2L − |z−μ|/100 : μ∈Λ, L∈𝓛, Bad(μ,L) } ).

(4.2) ℛ ≥ 32; |ℛ(z)−ℛ(z')| ≤ |z−z'|/100 (when finite); if λ∈Λ, L∈𝓛 and L > ℛ(λ)/2, then Bad(λ,L) does not hold (otherwise ℛ(λ) ≥ 2L).

(4.3) P{ℛ(λ) > t} ≤ Ce^{−ct⁴} for all t ≥ 0, λ ∈ Λ.
*Proof.* For t ≥ 32: ℛ(λ)>t implies Bad(μ,L) for some μ, L with 2L > t+|λ−μ|/100, so L > t/2 and |λ−μ| < 200L. By Lemma 3.2 the probability is at most
Σ_{L∈𝓛, L>t/2}C(200L+1)²e^{−cL⁴} ≤ Ce^{−c't⁴}. For t < 32 enlarge C. ∎ In particular ℛ < ∞ a.s. on Λ, hence on C.

(4.4) Almost surely, for every bounded set Z ⊂ C only finitely many pairs (μ,L) with Bad(μ,L) satisfy dist(μ,Z) < 200L (Lemma 3.2 and Borel–Cantelli). So, if ℛ(z) > 32, the supremum in (4.1) is attained:
ℛ(z) = 2L_z−|z−μ_z|/100 with Bad(μ_z,L_z), and then ℛ(z) ≤ 2L_z and |z−μ_z| < 200L_z.

The next lemma says that far apart bad discs are as rare as if they were independent. It is used in Lemma 7.1 and in Section 10.

**Lemma 4.1 (joint tails).** There are absolute L_* ≥ 32, C, c such that, if μ_i∈Λ, L_i∈𝓛, L_i ≥ L_* (1≤i≤N) and the discs D(μ_i,10³L_i) are pairwise disjoint, then P(∩_{i=1}^N Bad(μ_i,L_i)) ≤ ∏_{i=1}^N Ce^{−cL_i⁴}.

*Proof.* Let η be the number chosen in the proof of Lemma 3.2 for κ = κ_0, and x_1,…,x_J the net used there. For an entire G let 𝔓(G,i,η') be the property: log|G|_* ≤ η'L_i² on D(μ_i,12L_i), and max_{D(μ_i+x_j,ηL_i)}log|G|_* ≥ −η'L_i² for every j. Parts (i)–(iv) of that proof are deterministic: if L_i ≥ L(κ_0) and 𝔓(F,i,η) holds, then Bad(μ_i,L_i) does not.
Let Y_i = D(μ_i,500L_i) (pairwise disjoint), F_i = F_{Y_i}, err_i = sup_{D(μ_i,12L_i)}|F−F_i|_*, 𝔅_i = {err_i > e^{−ηL_i²}}, 𝔄_i = {𝔓(F_i,i,η/2) fails}. If L_* is large, 𝔓(F_i,i,η/2) and err_i ≤ e^{−ηL_i²} imply 𝔓(F,i,η) (since e^{ηL²/2}+1 ≤ e^{ηL²} and e^{−ηL²/2}−e^{−ηL²} ≥ e^{−ηL²}). So Bad(μ_i,L_i) ⊂ 𝔄_i∪𝔅_i.
*(1) P(∩_{i∈J}𝔅_i) ≤ ∏_{i∈J}Ce^{−L_i⁴} for J ⊂ {1,…,N}.* Put p_i = L_i². By Markov's inequality and (1.2) the probability is at most
∏_{i∈J}(e^{2ηL_i⁴}·eL_i²/π)·∫…∫E∏_{i∈J}|g_i|^{2p_i}∏dm(z_i), z_i∈D(μ_i,13L_i), g_i = F_{C∖Y_i}(z_i)e^{−|z_i|²/2}.
The g_i are jointly circular complex Gaussian. By Wick's formula E∏|g_i|^{2p_i} is the permanent of the matrix with entries E g_iḡ_j (row and column i repeated p_i times), which is at most the product of the absolute row sums: E∏|g_i|^{2p_i} ≤ ∏_i(Σ_{j∈J}p_j|E g_iḡ_j|)^{p_i}. By 1.3, |E g_iḡ_j| ≤ π^{−1}∫e^{−|z_i−w|²/2−|z_j−w|²/2}dm(w) over the w∉Y_i∪Y_j, where
|z_i−w| ≥ 487L_i and |z_j−w| ≥ 487L_j; and ¼|z_i−w|²+¼|z_j−w|² = ½|w−(z_i+z_j)/2|²+⅛|z_i−z_j|². So |E g_iḡ_j| ≤ 2e^{−59000(L_i²+L_j²)−|z_i−z_j|²/8}. The points z_j have mutual distances ≥ 1, hence Σ_jp_j|E g_iḡ_j| ≤ Ce^{−59000L_i²}, and the probability is at most ∏_{i∈J}e^{2ηL_i⁴}·CL_i⁴·C^{L_i²}e^{−59000L_i⁴} ≤ ∏_{i∈J}Ce^{−L_i⁴}.
*(2) P(𝔄_i) ≤ Ce^{−cL_i⁴}.* As above, 𝔓(F,i,η/4) and err_i ≤ e^{−ηL_i²} imply 𝔓(F_i,i,η/2). The estimates of P(E_1^c), P(E_2^c) in the proof of Lemma 3.2 with the thresholds ±(η/4)L² (and the radii ηL unchanged; note η²/2 ≤ η/20) give P{𝔓(F,i,η/4) fails} ≤ Ce^{−cL_i⁴}; and P(𝔅_i) ≤ Ce^{−L_i⁴} by (1).
*(3)* The events 𝔄_i are independent (V on disjoint sets). By the Cauchy–Schwarz inequality P(∩_iBad(μ_i,L_i)) ≤ Σ_J P(∩_{i∉J}𝔄_i)^{1/2}P(∩_{i∈J}𝔅_i)^{1/2} ≤ 2^N∏_i(Ce^{−cL_i⁴})^{1/2}. ∎

## 5. A random partition into blocks

**5.1. Net.** For λ ≠ μ in Λ write λ ≈ μ if |λ−μ| ≤ ½max(ℛ(λ),ℛ(μ)). By (4.2), max(ℛ(λ),ℛ(μ)) ≤ ℛ(λ)+|λ−μ|/100, so

(5.1) λ ≈ μ implies |λ−μ| ≤ min(ℛ(λ),ℛ(μ)).

Let 𝒩 ⊂ Λ be defined by the greedy rule: λ ∈ 𝒩 if and only if no μ ≈ λ with τ_μ < τ_λ belongs to 𝒩. By Lemma 7.1 below, a.s. there is no infinite chain λ_0≈λ_1≈λ_2≈… with
τ_{λ_0}>τ_{λ_1}>…; so (finite branching, by (5.1)) the rule determines 𝒩 by recursion, and 𝒩 is a maximal set without two points in the relation ≈. Hence:

(5.2) the discs D(c,ℛ(c)/4), c∈𝒩, are pairwise disjoint (|c−c'| > ½max(ℛ(c),ℛ(c')) ≥ ¼(ℛ(c)+ℛ(c')));

(5.3) for every λ∈Λ there is c∈𝒩 with |λ−c| ≤ ℛ(c) (c = λ, or c ≈ λ and (5.1)).

**5.2. Good radii.** For finite A ⊂ Λ let W(A) = Σ_{μ∈A, ν∉A, μ~ν}|g(μ→ν)|. Let c∈𝒩, R = ℛ(c), A_t = Λ∩D(c,t). For an edge {μ,ν} the set of t with exactly one end point in A_t is an
interval of length ≤ |μ−ν| = √π. Hence ∫_0^{2R}W(A_t)dt ≤ √πΣ_{|μ−c|≤2R}w(μ). Let L be the smallest element of 𝓛 with L ≥ 2R; as 2R ≥ 64, L < 4R, and L > R/2, so
Bad(c,L) does not hold: Σ_{|μ−c|≤2R}w(μ) ≤ κ_0(4R)³. Consequently ∫_0^{2R}W(A_t)dt ≤ 114κ_0R³, and there are s∈[R,2R] and t∈[R/8,R/4] with W(A_s) ≤ 114κ_0R², W(A_t) ≤ 912κ_0R².
Let s(c) be the smallest minimiser of W(A_s) in the finite set {R}∪([R,2R]∩{|μ−c|:μ∈Λ}) (A_s takes on [R,2R] only these values), and t(c) likewise for [R/8,R/4]. Put
A(c) = Λ∩D(c,s(c)), a(c) = Λ∩D(c,t(c)). Then

(5.4) a(c) ⊂ A(c); W(A(c)), W(a(c)) ≤ 912κ_0ℛ(c)²; the sets a(c), c∈𝒩, are pairwise disjoint by (5.2); ∪_cA(c) = Λ by (5.3).

**5.3. Blocks.** The *owner* of λ∈Λ is the unique c∈𝒩 with λ∈a(c), if there is one; otherwise it is the c∈𝒩 with λ∈A(c) for which τ_c is smallest. (Only finitely many c∈𝒩 have λ∈A(c): then
|λ−c| ≤ 2ℛ(c) ≤ 2ℛ(λ)+|λ−c|/50, so |λ−c| ≤ 2.1ℛ(λ).) Let B(c) be the set of points with owner c. The blocks B(c), c∈𝒩, form a partition of Λ, and
Λ∩D(c,ℛ(c)/8) ⊂ a(c) ⊂ B(c) ⊂ A(c) ⊂ D(c,2ℛ(c)).

(5.5) Call c, c'∈𝒩 *near* if |c−c'| ≤ 2ℛ(c)+2ℛ(c')+2. Then ℛ(c') ≤ 2ℛ(c) and ℛ(c) ≤ 2ℛ(c'), and for given c there are at most 3136 near c' (c included).
*Proof.* ℛ(c') ≤ ℛ(c)+|c−c'|/100 gives 0.98ℛ(c') ≤ 1.02ℛ(c)+0.02. The discs D(c',ℛ(c)/8) ⊂ D(c',ℛ(c')/4) are disjoint and lie in D(c,7ℛ(c)), since 2ℛ(c)+4ℛ(c)+2+ℛ(c)/8 ≤ 7ℛ(c). ∎

(5.6) W(B(c)) ≤ ½|B(c)| for all c∈𝒩, if κ_0 is a suitable absolute constant.
*Proof.* Let μ∈B(c), ν∉B(c), μ~ν. The owner of a point is determined by the family of those sets A(c'), a(c') that contain it (and by the labels τ). So some A(c') or a(c') contains
exactly one of μ, ν. For this c' one of μ, ν is in D(c',2ℛ(c')), and |μ−c| ≤ 2ℛ(c), |μ−ν| < 2; so c' is near c. By (5.4), (5.5)
W(B(c)) ≤ Σ_{c' near c}(W(A(c'))+W(a(c'))) ≤ 3136·2·912κ_0·(2ℛ(c))² =: C_6κ_0ℛ(c)². On the other hand the cells Q_λ, λ∈Λ∩D(c,ρ), cover D(c,ρ−√(π/2)), so for ρ = ℛ(c)/8 ≥ 4:
|B(c)| ≥ |Λ∩D(c,ρ)| ≥ (ρ−√(π/2))² ≥ ρ²/4 = ℛ(c)²/256. Take κ_0 = min(1,1/(512C_6)). ∎

## 6. The matching

For c ≠ c' in 𝒩 let G(c→c') = Σ_{μ∈B(c), ν∈B(c'), μ~ν}g(μ→ν) ∈ Z. G is antisymmetric, and by (2.2) (edges inside B(c) cancel), with n(B) := Σ_{μ∈B}n(μ),

(6.1) Σ_{c'}G(c→c') = n(B(c)) − |B(c)|, Σ_{c'}|G(c→c')| ≤ W(B(c)) ≤ ½|B(c)|.

So the *export* E(c) := Σ_{c'}G(c→c')^+ satisfies E(c) ≤ ½|B(c)| ≤ |B(c)|+Σ_{c'}G(c→c') = n(B(c)).

*Order of the zeros.* Order the zeros in Q_μ by the values of Re(e^{−iβ_μ}a) (a.s. distinct) and the zeros in ∪_{μ∈B(c)}Q_μ first by the lexicographic order of μ, then inside Q_μ.
*Exchange.* Let c'_1,c'_2,… be the c' with G(c→c')>0, in the order of increasing τ_{c'}. The first G(c→c'_1) zeros of the block c are sent to c'_1, the next G(c→c'_2) to c'_2, and
so on; this is possible because E(c) ≤ n(B(c)). The other zeros stay. After all exchanges c holds n(B(c)) − Σ_{c'}G(c→c')^+ + Σ_{c'}G(c'→c)^+ = n(B(c)) − Σ_{c'}G(c→c') = |B(c)| zeros.
*Matching.* Order the zeros held by c by the label τ of the block of origin and then by their order there; match the i-th of them with the i-th point of B(c) in the
lexicographic order. This defines b: Λ → 𝒵. Every zero is held by exactly one c and the blocks partition Λ, so **b is a bijection**. Put ξ_λ = b(λ) − λ.

(6.2) |ξ_λ| ≤ 14ℛ(λ).
*Proof.* Let λ∈B(c), b(λ)∈Q_μ, μ∈B(c'). If c' ≠ c, then G(c'→c)>0, so there are neighbours μ'∈B(c'), λ'∈B(c), and |c−c'| ≤ 2ℛ(c)+2ℛ(c')+√π: near. In both cases ℛ(c') ≤ 2ℛ(c) and
|λ−b(λ)| ≤ |λ−c|+|c−c'|+|c'−μ|+√(π/2) ≤ 4ℛ(c)+4ℛ(c')+4 ≤ 13ℛ(c). Finally ℛ(c) ≤ ℛ(λ)+2ℛ(c)/100, so ℛ(c) ≤ 1.03ℛ(λ). ∎

**Proof of Theorem 1(a),(b).** All steps are defined through (M,τ,β) by rules that commute with the shifts of Λ (the lexicographic order is translation invariant; h, g, w, ℛ, 𝒩, the blocks, the
exchange). So ξ_λ = Ψ(θ_λX) with a measurable Ψ by 1.4, and (a) holds since b is a bijection onto the zero set of the GEF F. (b) follows from (6.2) and (4.3):
P{|ξ_λ|>R} ≤ P{ℛ(λ)>R/14} ≤ Ce^{−cR⁴}. ∎

## 7. The matching is computed locally

For λ∈Λ, r ≥ 1 and an entire function P without zeros on 𝔾∩D(λ,r+2) let 𝔇_{λ,r}(P) be the *local data*: the zeros of P in Q_μ, their number n(μ), the numbers g(μ→ν), ν~μ, computed from P/σ in
place of M = F/σ, and the labels τ_μ, β_μ, for μ ∈ Λ∩D(λ,r). Lemma 2.1 holds for these numbers: the winding number of P/σ along ∂Q_μ is n(μ)−1 also when P(μ) = 0.

For ρ ≥ 32 let K_ρ(λ,r) = {ℛ ≤ ρ on Λ∩D(λ,r/2)}. Let 𝒞_r(λ) be the event that there is a chain λ_0≈λ_1≈…≈λ_N with τ_{λ_0}>τ_{λ_1}>…>τ_{λ_N}, |λ_0−λ| ≤ r/10 and |λ_N−λ| > r/5.

**Lemma 7.1.** P(K_{r/1000}(λ,r)^c) + P(𝒞_r(λ)) ≤ Ce^{−cr} for all r ≥ 32000 and λ∈Λ. Almost surely there is no infinite chain λ_0≈λ_1≈… with decreasing labels τ.

*Proof.* By (4.3), P(K_{r/1000}^c) ≤ C(r+2)²e^{−cr⁴}. Let T∈𝓛 be a large absolute constant (T ≥ 2L_*, further conditions below), and let r be large (for smaller r enlarge C). Let 𝒞_r(λ) occur and let λ_N be the first point of the chain outside D(λ,r/5). By (5.1), |λ_{i+1}−λ_i| ≤ ℛ(λ_i).

*Case A: N ≥ n_1 := ⌈r/(100T)⌉.* Then there are distinct λ_0,…,λ_{n_1}∈Λ, |λ_0−λ| ≤ r/10, with decreasing labels and |λ_{i+1}−λ_i| ≤ ℛ(λ_i) for i < n_1. The labels τ are independent of M, and they decrease along a fixed sequence of distinct points with probability 1/(n_1+1)!. For fixed points, as the probability of an intersection
of n_1 events is at most the geometric mean of their probabilities, (4.3) gives P{|λ_{i+1}−λ_i| ≤ ℛ(λ_i), i<n_1} ≤ C∏_{i<n_1}exp(−c|λ_{i+1}−λ_i|⁴/n_1). Since Σ_{v∈Λ}exp(−c|v|⁴/n_1) ≤ C√n_1, the probability of Case A is at most
C(r+2)²(C√n_1)^{n_1}/(n_1+1)! ≤ C(r+2)²(C'/√n_1)^{n_1} ≤ C(r+2)²e^{−r} for large r.

*Case B: N < r/(100T).* Call i<N big if ℛ(λ_i) > T. For big i let (μ_i,L_i) be a pair as in (4.4) for z = λ_i: T/2 < L_i, |λ_i−μ_i| < 200L_i, |λ_{i+1}−λ_i| ≤ 2L_i, Bad(μ_i,L_i). Choose greedily, the largest L_i first, a set I' of big indices with pairwise disjoint discs D(μ_i,10³L_i), i∈I', such that for every big i there
is i' = rep(i)∈I' with L_{i'} ≥ L_i and D(μ_i,10³L_i)∩D(μ_{i'},10³L_{i'}) ≠ ∅. Then λ_i, λ_{i+1} ∈ D_{i'} := D(μ_{i'},2202L_{i'}).
Follow the chain in the following way, starting at i = 0, until i = N. If i is not big, make the *small move* λ_i → λ_{i+1} (of length ≤ T). If i is big, i' = rep(i), let i* be the last index ≤ N with λ_{i*}∈D_{i'}, so i* ≥ i+1, and make the *big move* λ_i → λ_{i*} (of length ≤ 4404L_{i'}). After this i' is never used again: if j ≥ i* is big and rep(j) = i', then
λ_{j+1}∈D_{i'}, contradicting the choice of i*. So we get a path from λ_0 to λ_N with less than r/(100T) small moves and with big moves belonging to pairwise different elements of I'. As |λ_N−λ_0| ≥ r/10 and the small moves have total length ≤ r/100, the big moves satisfy ΣL ≥ c_2r, c_2 = 0.09/4404.
Now sum over all such paths. For λ_0 there are ≤ (r+2)² choices; for the sequence of types ≤ 2^{n+m} (n small, m big moves); for the end of a small move ≤ (T+2)²; for a big move from y with parameter L∈𝓛, L>T/2: ≤ CL⁴ choices of (μ,y') with |y−μ|, |y'−μ| ≤ 2202L. For given data the probability that all the pairs (μ,L) are bad is ≤ ∏Ce^{−cL⁴} by Lemma 4.1.
As ∏e^{−(c/2)L⁴} ≤ e^{−(c/16)T³ΣL} ≤ e^{−(cc_2/16)T³r}, the probability of Case B is at most
(r+2)²e^{−(cc_2/16)T³r}Σ_{n<r/(100T)}(2(T+2)²)^nΣ_{m≥0}(2Σ_{L∈𝓛,L>T/2}CL⁴e^{−(c/2)L⁴})^m ≤ 4(r+2)²exp(−(cc_2/16)T³r + (r/(100T))log(2(T+2)²)) ≤ 4(r+2)²e^{−r},
if T is a sufficiently large absolute constant (such that also the sum over L is ≤ 1/4).

An infinite chain with decreasing labels consists of distinct points, so 𝒞_r(λ_0) occurs for all large r; this has probability 0 for each λ_0. ∎

(This lemma uses only the relation ≈, that is ℛ, not 𝒩; so there is no circularity with 5.1.)

**The local algorithm Φ_r.** Given 𝔇 = 𝔇_{λ,r}(P), let w^{(r)}(μ) = w(μ) if |μ−λ| ≤ r and 0 otherwise, let ℛ^{(r)} be defined by (4.1) with w^{(r)} in place of w (a supremum over finitely many
relevant pairs), and let 𝒩^{(r)} ⊂ Λ∩D(λ,r/4) be defined by the greedy rule of 5.1 *inside the finite set* Λ∩D(λ,r/4), with ℛ^{(r)}. Then follow 5.2, 5.3 and Section 6 with
(ℛ^{(r)},𝒩^{(r)}), with g(μ→ν) replaced by 0 if |μ−λ| > r, and let Φ_r(𝔇) be the resulting value b(λ)−λ; if the recipe cannot be carried out for λ (no owner, not enough zeros, …) put Φ_r(𝔇) = 0.

(7.1) By construction b(λ), when Φ_r(𝔇) is obtained by the recipe, is the i-th zero of P in the cell Q_μ (in the β_μ-order), where the pair (μ,i) is a function of the integers n, g and the
labels τ only.

**Lemma 7.2.** Let r ≥ r_1 := 32000 and ρ = r/1000. On K_ρ(λ,r)∖𝒞_r(λ) we have ξ_λ = Φ_r(𝔇_{λ,r}(F)). Hence P{ξ_λ ≠ Φ_r(𝔇_{λ,r}(F))} ≤ Ce^{−cr}.

*Proof.* *Step 1: ℛ^{(r)} = ℛ on Λ∩D(λ,r/4).* As w^{(r)} ≤ w, ℛ^{(r)} ≤ ℛ. Let |μ−λ| ≤ r/4 and let Bad(μ',L) hold with 2L−|μ−μ'|/100 > 32. Suppose |μ'−λ| > r/2. Let y be the point of the segment [μ,μ'] with
|y−λ| = r/2−2 and μ''∈Λ a lattice point nearest to y; |μ''−y| ≤ √(π/2) < 2, so μ''∈D(λ,r/2) and ℛ(μ'') ≤ ρ. Then 32 < 2L−|μ'−y|/100−|y−μ|/100 ≤ 2L−|μ'−μ''|/100+0.02−(r/4−2)/100 ≤ ℛ(μ'')+0.04−r/400 ≤
ρ+0.04−2.5ρ < 0, a contradiction. So |μ'−λ| ≤ r/2, hence 2L ≤ ℛ(μ') ≤ ρ and D(μ',L) ⊂ D(λ,r); the sums defining Bad(μ',L) for w and w^{(r)} coincide. So the suprema defining ℛ(μ) and
ℛ^{(r)}(μ) are equal.
*Step 2: 𝒩^{(r)} = 𝒩 in D(λ,r/10).* Let μ∈Λ∩D(λ,r/10). Whether μ∈𝒩 is decided by recursion over the points that can be reached from μ by chains with decreasing labels. As 𝒞_r(λ) does not occur these
points lie in D(λ,r/5), and by (5.1) all ≈-neighbours of points of D(λ,r/5) are within ρ of them, hence in D(λ,r/4), where ℛ^{(r)} = ℛ. (Inside D(λ,r/4) the relation defined by ℛ^{(r)} is the same relation.) So both recursions are the same.
*Step 3.* If λ'∈Λ∩D(λ,30ρ) and λ'∈A(c), c∈𝒩, then |λ'−c| ≤ 2.1ℛ(λ') ≤ 2.1ρ by 5.3; if λ'∈A^{(r)}(c), c∈𝒩^{(r)}, then |λ'−c| ≤ 2ℛ^{(r)}(c) = 2ℛ(c) ≤ 2ρ. So for these λ' the candidates c for the owner are in
D(λ,33ρ) ⊂ D(λ,r/10), they are the same in both constructions, and their radii s(c), t(c) are computed from the same numbers g. So the owners agree on Λ∩D(λ,30ρ). The block B(c) of λ lies in
D(λ,4.2ρ), the blocks adjacent to it in D(λ,8.4ρ+2), and the blocks adjacent to those in D(λ,12.6ρ+4) ⊂ D(λ,30ρ). The value ξ_λ is determined by these blocks, by the numbers g on their edges and by
the zeros and labels in B(c) and in the blocks adjacent to B(c). So both constructions give the same ξ_λ. The last statement follows from Lemma 7.1 (enlarge C for r < r_1). ∎

## 8. Stability under small perturbations; proofs of Theorems 1(c) and 2

(8.1) P{sup_{D(z,1)}|F|_* > t} ≤ Ce^{−t²/2} for z∈C, t ≥ 1. (By (1.3) with p = ⌊t²⌋ it is ≤ 4ep·p!·t^{−2p} ≤ Cp^{3/2}e^{−p}.)

**Lemma 8.1.** There are r_0, C such that for λ∈Λ and r ≥ r_0 there is an event 𝒢_r(λ), depending on F and (β_μ), with P(𝒢_r(λ)^c) ≤ Ce^{−r/4}, on which the following holds.
(α) The zeros of F in D(λ,r+2) are simple, their mutual distances are at least e^{−r}, and |(T_aF)'(0)| ≥ e^{−r/2} at each of them. Moreover |F|_* ≤ r on D(λ,r+6).
(β) Let P be entire with |P|_* ≤ e^{−r²/8} on D(λ,r+3). Then F+P has no zeros on 𝔾∩D(λ,r+2), and for |μ−λ| ≤ r, ν~μ, the integers n(μ), g(μ→ν) computed from F+P and from F coincide. For each zero a of F in
Q_μ, |μ−λ| ≤ r, F+P has exactly one zero ã in D(a,e^{−r²/10}); ã∈Q_μ, these are all zeros of F+P in Q_μ, and a ↦ ã preserves the β_μ-order.
(γ) In (β), |(T_ãF̃)'(0)| ≥ ½e^{−r/2} for F̃ = F+P.

*Proof.* We may take λ = 0 (1.4; all conditions below are shift invariant conditions on (M,β)). 𝒢_r(0) is defined by the following conditions, for large r.
(G0) |F|_* ≤ r on D(0,r+6). By (8.1) this fails with probability ≤ Cr²e^{−r²/2}. Consequence: for |z| ≤ r+4 the function H = T_zF satisfies |H| ≤ e²r on D(0,2), so |H'|, |H''| ≤ Cr on D(0,1), and
||F|_*(z+w)−|F|_*(z)| ≤ Cr|w| for |w| ≤ 1.
(G1) |F|_* ≥ ½e^{−r} on 𝔾∩D(0,r+3). Take a net of ≤ Cr²e^{3r/2} points on this part of 𝔾 with spacing e^{−3r/2}; P{|F|_*(z) ≤ e^{−r}} ≤ e^{−2r} at each of them; so with probability ≥ 1−Cr²e^{−r/2} we have |F|_* > e^{−r} on
the net, and by (G0) |F|_* ≥ e^{−r}−Cre^{−3r/2} on 𝔾∩D(0,r+3).
(G2) For v∈Λ*∩D(0,r+3): h(v)∈[e^{−r},1−e^{−r}]. As h(v) is uniformly distributed on [0,1), this fails with probability ≤ Cr²e^{−r}.
(G3) |(T_aF)'(0)| ≥ e^{−r/2} for each zero a∈D(0,r+3). If (G0) holds and this fails, let z be the nearest point to a in a net of spacing e^{−2r} in D(0,r+4) (≤ Cr²e^{4r} points). With H = T_aF, w = z−a,
|w| ≤ e^{−2r}: |T_zF(0)| = |F|_*(z) ≤ Cr|w|, and T_zF = (unimodular)·T_wH gives |(T_zF)'(0)| = |H'(w)−w̄H(w)|e^{−|w|²/2} ≤ e^{−r/2}+Cr|w| ≤ 2e^{−r/2}. As T_zF(0), (T_zF)'(0) are independent standard complex Gaussians, for fixed z this
has probability ≤ (Cre^{−2r})²(2e^{−r/2})²; summing over the net we get ≤ Cr⁴e^{−r}. (The same argument for a fixed disc, a net of spacing δ → 0 and (T_aF)'(0) = 0 shows that a.s. all zeros of F are simple.)
(G4) |Re(e^{−iβ_μ}(a−a'))| ≥ 3e^{−r²/10} for any two zeros a ≠ a' of F in the same cell Q_μ, |μ| ≤ r. On (G0), (G3), H = T_aF satisfies |H(w)| ≥ e^{−r/2}|w|−Cr|w|² > 0 for 0<|w| ≤ e^{−r}; so the zeros are e^{−r}-separated, there are at most
Cr²e^{2r} of them in D(0,r+2), and since β_μ is uniform and independent of F, (G4) fails with probability ≤ Cr⁴e^{4r}·Ce^{−r²/10}/e^{−r}.
The sum of the probabilities is ≤ Ce^{−r/4}, and (α) holds.

(β) Let F̃ = F+P. On 𝔾∩D(0,r+3), |P/F| ≤ 2e^{r−r²/8} =: ϑ < 1/10. So F̃ ≠ 0 there and χ := Arg(F̃/F) ∈ (−2ϑ,2ϑ) is continuous. For a side S = [v_1,v_2] of Q_μ, |μ| ≤ r, the increments satisfy f̃−f = (χ(v_2)−χ(v_1))/2π. By (G2) and 2ϑ < 2πe^{−r},
h̃(v) = h(v)+χ(v)/2π at the vertices. Hence g̃ = g, and ñ(μ) = n(μ) by (2.2).
Let a∈Q_μ be a zero of F. By (G0), (G1) its distance to 𝔾 is ≥ ce^{−r}/r. On |w| = δ := e^{−r²/10}, |T_aF(w)| ≥ e^{−r/2}δ−Crδ² ≥ ½e^{−r/2}δ > 2e^{−r²/8} ≥ |T_aP(w)|. By Rouché's theorem F̃ has exactly one zero in D(a,δ) (F has exactly one). These discs are
disjoint and inside Q_μ; as ñ(μ) = n(μ), there are no other zeros. The order is preserved by (G4).
(γ) |(T_ãF)'(0)| ≥ |(T_aF)'(0)|−Crδ, and |(T_ãP)'(0)| ≤ Ce^{−r²/8} by Cauchy's inequality. ∎

**Lemma 8.2.** Let λ∈Λ, r ≥ r_0 and let Y contain all cells Q_μ with |μ−λ| ≤ 2r. Then P{sup_{D(λ,r+3)}|F−F_Y|_* > e^{−r²/4}} ≤ Ce^{−r²/4}.
*Proof.* For |z−λ| ≤ r+4 the distance of z to C∖Y is at least r−6, so by (1.5) E|F_{C∖Y}|_*(z)² ≤ e^{−(r−6)²}. By (1.2) with p = 1, E sup_{D(λ,r+3)}|F_{C∖Y}|_*² ≤ C(r+4)²e^{−(r−6)²}; use Chebyshev's inequality. ∎

**Proof of Theorem 1(c).** For r ≥ max(r_0,r_1) let Y = ∪_{|μ−λ|≤2r}Q_μ and ξ̂_λ = Φ_r(𝔇_{λ,r}(F_Y)) (0 if F_Y has zeros on the grid near λ). This is a function of (X_μ)_{|μ−λ|≤2r}, the same for all λ up to the shift, by (1.6). On the event ξ_λ = Φ_r(𝔇_{λ,r}(F)),
𝒢_r(λ) and |F−F_Y|_* ≤ e^{−r²/4} on D(λ,r+3), Lemma 8.1(β) with P = F_Y−F and (7.1) show that λ+ξ_λ and λ+ξ̂_λ are zeros of F and of F_Y in the same cell and with the same rank; so |ξ_λ−ξ̂_λ| ≤ e^{−r²/10}. (If the recipe fails for one of them it fails for both.)
The exceptional probability is ≤ Ce^{−cr} by Lemmas 7.2, 8.1, 8.2. This is (c) with 2r in place of r; for small r take ξ^{(r)} = 0 and C large. ∎

**Proof of Theorem 2.** (i) We may assume d ≥ 3 (otherwise the bound is trivial for large C). For λ∈A let ξ̂_λ = ξ^{(d/3)}_λ from (c). For μ∈B let d_μ = dist(μ,A) ≥ d and ξ̂_μ = ξ^{(d_μ/2)}_μ. The first variables depend on the labels in the discs D(λ,d/3), λ∈A, the second on those in the discs D(μ,d_μ/2), μ∈B;
as |μ−λ| ≥ d_μ ≥ d_μ/2+d/2 > d_μ/2+d/3, these sets of labels are disjoint. So ξ̂_A and ξ̂_B are independent and cov(φ(ξ̂_A),ψ(ξ̂_B)) = 0. Let 𝓗 be the event that |ξ_λ−ξ̂_λ| > e^{−cd²/9} for some λ∈A or |ξ_μ−ξ̂_μ| > e^{−cd_μ²/4} for some μ∈B. By (c)
P(𝓗) ≤ C|A|e^{−cd/3}+Σ_{μ∈B}Ce^{−cd_μ/2} ≤ C|A|e^{−cd/3}+CΣ_{λ∈A}Σ_{μ∈Λ,|μ−λ|≥d}e^{−c|μ−λ|/2} ≤ C|A|e^{−c'd}.
Outside 𝓗 the arguments of φ and ψ change by at most e^{−cd²/9} in the sup norms, so E|φ(ξ_A)−φ(ξ̂_A)|+E|ψ(ξ_B)−ψ(ξ̂_B)| ≤ 2e^{−cd²/9}+4P(𝓗), and as |φ|,|ψ| ≤ 1,
|cov(φ(ξ_A),ψ(ξ_B))| ≤ 2E|φ(ξ_A)−φ(ξ̂_A)|+2E|ψ(ξ_B)−ψ(ξ̂_B)| ≤ C|A|e^{−c''d}.
(ii) Let r = |λ−μ|/5 ≥ 2 (otherwise the claim is trivial), let ξ̂_λ = ξ^{(2r)}_λ, ξ̂_μ = ξ^{(2r)}_μ (independent, since 4r < |λ−μ|), and ξ̂°_λ = ξ̂_λ if |ξ̂_λ| ≤ r and 0 otherwise. If |ξ_λ−ξ̂_λ| ≤ e^{−cr²} and |ξ_λ| ≤ r−1, then |ξ_λ−ξ̂°_λ| ≤ e^{−cr²}; otherwise |ξ_λ−ξ̂°_λ|² ≤ 2|ξ_λ|²+2r². By (b), (c) and the Cauchy–Schwarz inequality E|ξ_λ−ξ̂°_λ|² ≤ Ce^{−c'r}. As
ξ̂°_λ, ξ̂°_μ are independent and all second moments are bounded by C r², the claim follows from the Cauchy–Schwarz inequality. ∎

## 9. Proof of Theorem 3

Let r = d/5, S = A∪B = {λ_1,…,λ_k}, k = |A|+|B|. If r < r_2 (a large absolute constant) or k > e^{r/10} = e^{d/50}, the bound is trivial for large C and c ≤ 1/50. So let r ≥ r_2 and k ≤ e^{r/10}.
Let Y_A be the union of all cells Q_μ with |μ−λ| ≤ 2r for some λ∈A, and Y_B likewise; Y_A∩Y_B = ∅. Put F_j = F_{Y_A} if λ_j∈A and F_j = F_{Y_B} if λ_j∈B, and let
ξ''_j = Φ_r(𝔇_{λ_j,r}(F)), ξ'_j = Φ_r(𝔇_{λ_j,r}(F_j)). The families (ξ'_j)_{λ_j∈A} and (ξ'_j)_{λ_j∈B} are functions of the labels in disjoint sets of cells, so they are independent. By Lemma 7.2, P{ξ''_S ≠ ξ_S} ≤ Cke^{−cr}. **It is enough to prove**

(9.1) ‖P_{ξ''_S} − P_{ξ'_S}‖_TV ≤ Cke^{−cr} =: ε_*.

Indeed then ‖P_{(ξ_A,ξ_B)} − P_{ξ'_A}⊗P_{ξ'_B}‖_TV ≤ 2ε_* (with a new C), the marginals satisfy the same bound, and ‖P_{ξ_A}⊗P_{ξ_B} − P_{ξ'_A}⊗P_{ξ'_B}‖_TV ≤ 4ε_*.

*Plan.* We move V by a tiny V-dependent element of the Cameron–Martin space so that the zeros of the new F near S used by ξ''_S become exactly the zeros of the F_j used by ξ'_S. To compute the density of the image we freeze the *directions* of the shift by rounding finitely many linear functionals of F.

**9.1. The good event.** Let 𝒬 = {μ∈Λ : |μ−λ_j| ≤ 2r for some j}, so Y := Y_A∪Y_B = ∪_{μ∈𝒬}Q_μ and #𝒬 ≤ Ckr². For entire P let T_μP(ζ) = Σ_nc_n(P;μ)ζ^n/√(n!). Let I = {(μ,n) : μ∈𝒬, 0 ≤ n ≤ r²}, #I ≤ Ckr⁴. Put
δ = e^{−r²/10}, ϖ = e^{−r²/100}, ε = e^{−r²/90} (so δ ≪ ε ≪ ϖ).
Let θ = (θ_i)_{i∈I} be independent and uniform on [0,1)², independent of (V,τ,β); for i∈I let R_i: C → ε(Z²+θ_i) ⊂ C be the rounding of the real and of the imaginary part to the nearest point of the shifted grid. Let x̂ = (x̂_i)_{i∈I}, x̂_{μ,n} = R_{μ,n}(c_n(F;μ)).

Let 𝒢 be the event that
(g1) 𝒢_r(λ_j) holds, j ≤ k; (g2) |F−F_j|_* ≤ e^{−r²/4} on D(λ_j,r+3), j ≤ k; (g3) ξ''_j = ξ_{λ_j} and |ξ_{λ_j}| ≤ r/2−2, j ≤ k; (g4) |F|_*(z) ≤ r(1+|z−λ_j|) for all z∈C, j ≤ k;
(g5) for each i = (μ,n)∈I the real and the imaginary part of c_n(F;μ) have distance > e^{−r²/5} from the discontinuities of the rounding R_i.
Then P(𝒢^c) ≤ Cke^{−cr}: for (g1)–(g3) by Lemmas 8.1, 8.2, 7.2 and Theorem 1(b); for (g4) by (8.1), summing over unit discs D(z_i,1), z_i∈Z², with t = r(1+|z_i−λ_j|)/2; for (g5), given F, the probability of failure is ≤ #I·4e^{−r²/5}/ε, as θ is independent of F.

Let 𝒢 occur. The b_j := λ_j+ξ_{λ_j} are k *distinct* zeros of F (b is injective), |b_j−λ_j| ≤ r/2−2. By Lemma 8.1(β) with P = F_j−F and by (7.1), a_j := λ_j+ξ'_j is the zero of F_j in the same cell and with the same rank as b_j; so |a_j−b_j| ≤ δ. By (α), |b_i−b_j| ≥ e^{−r} for i ≠ j (otherwise both are in D(λ_i,r+2)).

**9.2. The frozen function and interpolation.** For μ∈𝒬 let Ĥ_μ be the entire function with T_μĤ_μ(ζ) = Σ_{0≤n≤r²}x̂_{μ,n}ζ^n/√(n!), and put

G(z) = π^{−1}Σ_{μ∈𝒬}∫_{Q_μ}e^{z w̄}Ĥ_μ(w)e^{−|w|²}dm(w).

G is entire and is determined by θ and x̂. On 𝒢:

(9.2) |G−F|_* ≤ Cε on ∪_jD(λ_j,r+6), and |G|_*(z) ≤ Cr²e^{−dist(z,Y)²/4} for all z∈C.

*Proof.* Let μ∈𝒬. By (g4), |F|_* ≤ 3r² on D(μ,3), so |c_n(F;μ)|/√(n!) ≤ Cr²3^{−n} by Cauchy's inequality. For w = μ+ζ∈Q_μ, |ζ| < 1.3, we get |Ĥ_μ−F|_*(w) ≤ Σ_{n≤r²}ε|ζ|^n/√(n!) + Σ_{n>r²}Cr²(1.3/3)^n ≤ Cε. In particular |Ĥ_μ|_* ≤ 4r² on Q_μ. As |e^{z w̄}|e^{−|w|²−|z|²/2+|w|²/2} = e^{−|z−w|²/2},
|G|_*(z) ≤ π^{−1}∫_Y4r²e^{−|z−w|²/2}dm(w) ≤ 16r²e^{−dist(z,Y)²/4}. The mean value property of T_zF gives F(z) = π^{−1}∫_Ce^{z w̄}F(w)e^{−|w|²}dm(w) (absolutely convergent by (g4)). So for z∈D(λ_j,r+6), whose distance from C∖Y is ≥ r−8,
|G−F|_*(z) ≤ π^{−1}∫Cεe^{−|z−w|²/2}dm(w)+π^{−1}∫_{|w−z|≥r−8}r(1+|w−λ_j|)e^{−|z−w|²/2}dm(w) ≤ Cε. ∎

By Lemma 8.1(α), |T_{b_j}F(w)| ≥ ½e^{−r/2}|w| for |w| ≤ 4ϖ. So for every radius in [ϖ,4ϖ] Rouché's theorem and (9.2) show that G has exactly one zero in the disc of this radius about b_j. Let ω_j be the zero of G in D(b_j,ϖ), m_j := 1/(T_{ω_j}G)'(0). Since (T_{ω_j}(G−F))'(0) = O(ε) and |(T_{ω_j}F)'(0)| ≥ e^{−r/2}−Crϖ,

(9.3) |ω_j−b_j| ≤ ϖ, |a_j−ω_j| ≤ 2ϖ, and ω_j is the only zero of G in D(a_j,2ϖ); |ω_i−ω_j| ≥ ½e^{−r} for i ≠ j; |m_j| ≤ 2e^{r/2}; ||G|_*(z)−|G|_*(z')| ≤ Cr|z−z'| for z∈D(λ_j,r+3), |z−z'| ≤ 1.

Let ℓ_j(z) = m_jG(z)/(z−ω_j). This is an entire function, ℓ_j(ω_i) = 0 for i ≠ j, and T_{ω_j}ℓ_j(0) = ℓ_j(ω_j)e^{−|ω_j|²/2} = m_jG'(ω_j)e^{−|ω_j|²/2} = 1.

(9.4) |ℓ_j|_*(z) ≤ Cr²e^{r/2}exp(−(dist(z,Y)−2)_+²/4) for all z; ‖ℓ_j‖ ≤ e^r; and on 𝒢, π^{−1}∫|F|_*|ℓ_j|_*dm ≤ e^r.
*Proof.* If |z−ω_j| ≥ 1, then |ℓ_j|_*(z) ≤ |m_j||G|_*(z), and (9.2) applies. If |z−ω_j| < 1, apply the maximum principle to T_zℓ_j on |w| = 2, where |z+w−ω_j| ≥ 1: |ℓ_j|_*(z) ≤ e²max_{|w|=2}|ℓ_j|_*(z+w). For the integrals use ∫(1+dist(z,Y))e^{−(dist(z,Y)−2)_+²/4}dm(z) ≤ Σ_{μ∈𝒬}∫(1+dist(z,Q_μ))e^{−(dist(z,Q_μ)−2)_+²/4}dm(z) ≤ C#𝒬 ≤ Ckr² ≤ Cr²e^{r/10}
and |F|_*(z) ≤ r(4r+dist(z,Y)), which follows from (g4). So ‖ℓ_j‖² ≤ Cr⁴e^r·Cr²e^{r/10} and the last integral is ≤ Cr⁶e^{r/2+r/10}. ∎

(9.5) If |a−ω_i| ≤ 2ϖ and u = e^{−aω̄_i+|ω_i|²/2}, then |ℓ_j(a)u − 1{i=j}| ≤ e^{−r²/110} for all i, j ≤ k.
*Proof.* ℓ_i(a)u = T_{ω_i}ℓ_i(a−ω_i) equals 1 at a = ω_i, and |(T_{ω_i}ℓ_i)'| ≤ Cr²e^{r/2} on D(0,1) by (9.4) and Cauchy's inequality; so the case i = j follows from 2ϖ·Cr²e^{r/2} ≤ e^{−r²/110}. Let i ≠ j. As |u|e^{|a|²/2} = e^{|a−ω_i|²/2} ≤ 2 and |a−ω_j| ≥ ¼e^{−r}, (9.3) gives |ℓ_j(a)u| ≤ 2|m_j||G|_*(a)/|a−ω_j| ≤ 2·2e^{r/2}·Cr·2ϖ·4e^r ≤ e^{−r²/110}. ∎

**9.3. The shift.** For q∈𝓕 put 𝔧q(w) = π^{−1/2}s̄(w)q(w)e^{−|w|²/2}; 𝔧 is a linear isometry of 𝓕 into L²(C) and ∫K(z,w)𝔧q(w)dm(w) = q(z). Hence, writing V+φ for V+φdm,

(9.6) F[V+𝔧q] = F[V]+q, F_{Y'}[V+𝔧q] = F_{Y'}[V]+q_{Y'} with |q_{Y'}|_* ≤ ‖q‖ and |q−q_{Y'}|_*(z) ≤ ‖q‖e^{−dist(z,C∖Y')²/2}, for Borel Y' ⊂ C

(q_{Y'}(z) = ∫_{Y'}K(z,w)𝔧q(w)dm(w), Cauchy–Schwarz, and (1.5)).

On 𝒢 let q = q[V] = Σ_jy_jℓ_j be the solution of q(a_i) = −F(a_i), i = 1,…,k. It exists, is unique, and ‖q‖ ≤ e^{−r²/5}: with u_i = e^{−a_iω̄_i+|ω_i|²/2} the system is Σ_jA_{ij}y_j = −F(a_i)u_i, A_{ij} = ℓ_j(a_i)u_i. By (9.3), (9.5), Σ_j|A_{ij}−1{i=j}| ≤ ke^{−r²/110} ≤ ½, and |F(a_i)u_i| ≤ 2|F|_*(a_i) = 2|F−F_i|_*(a_i) ≤ 2e^{−r²/4},
as F_i(a_i) = 0. So max_j|y_j| ≤ 4e^{−r²/4} and ‖q‖ ≤ k·4e^{−r²/4}·e^r ≤ e^{−r²/5}.
Define 𝖲(V) = V+𝔧q[V] on 𝒢; the labels τ, β and θ are not changed (q depends on V, τ, β, θ).

**Claim 1.** On 𝒢: (a) ξ''_j(𝖲(V)) = ξ'_j(V) for j = 1,…,k; (b) the rounded vector x̂, and hence G, is the same for V and for 𝖲(V).
*Proof.* (a) F[𝖲(V)] = F+q and |q|_* ≤ ‖q‖ ≤ e^{−r²/8}. By Lemma 8.1(β) and (7.1), λ_j+ξ''_j(𝖲(V)) is the zero of F+q in the same cell and with the same rank as b_j; it is the only zero of F+q in D(b_j,δ). But a_j is in this disc and (F+q)(a_j) = 0. So it is a_j.
(b) |c_n(q;μ)| ≤ ‖T_μq‖ = ‖q‖ ≤ e^{−r²/5}; use (g5). ∎

**Claim 2.** For every measurable set 𝓔 of configurations (V,τ,β,θ): P{𝒢, (𝖲(V),τ,β,θ)∈𝓔} ≤ (1+e^{−r²/8})P{(V,τ,β,θ)∈𝓔}.

*Claims 1 and 2 imply (9.1):* for Borel Θ ⊂ C^k, P{ξ'_S∈Θ} ≤ P(𝒢^c)+P{𝒢, ξ''_S(𝖲(V))∈Θ} ≤ P(𝒢^c)+e^{−r²/8}+P{ξ''_S∈Θ}; and sup_Θ(P'(Θ)−P''(Θ)) = ‖P'−P''‖_TV for probability measures.

**9.4. Proof of Claim 2.** We fix θ (it is independent of the rest). The frozen data α(V) = (x̂,ω_1,…,ω_k), defined on 𝒢, take values in a countable set 𝒜 (x̂ is in a product of grids, and the ω_j are zeros of the function G ≢ 0 determined by x̂). They determine G, m_j, ℓ_j and the space E_α = span(ℓ_1,…,ℓ_k), which has dimension k by ℓ_j(ω_i) = 0 (i ≠ j), ℓ_j(ω_j) ≠ 0.
Fix α∈𝒜, let 𝒢_α = 𝒢∩{α(V) = α} ≠ ∅, let e_1,…,e_k be an orthonormal basis of E_α, x_l = ∫\overline{𝔧e_l}dV. Then x = (x_1,…,x_k) is standard complex Gaussian (density γ(x) = π^{−k}e^{−|x|²} on C^k), independent of V^⊥ := V−Σx_l𝔧e_l. For fixed (V^⊥,τ,β) let O ⊂ C^k be the set
of x with V∈𝒢_α. For x∈O, 𝖲(V) = V^⊥+Σ_l(x_l+T_l(x))𝔧e_l with T_l(x) = ⟨q,e_l⟩, |T(x)| = ‖q‖ ≤ e^{−r²/5}.

(A) *Extension.* Let x⁰∈O, δ_1 = e^{−r²/90}, 𝔹 = {|x−x⁰|<δ_1}. Write F^x, F_j^x for the functions belonging to V^⊥+Σx_l𝔧e_l; by (9.6), |F_j^x−F_j^{x⁰}|_* ≤ |x−x⁰|. Let a_j⁰ be the zero a_j at x⁰ and H = T_{a_j⁰}F_j^{x⁰}. By Lemma 8.1(α),(γ), |H'(0)| ≥ ½e^{−r/2}, |H''| ≤ Cr on D(0,1), so
|H(w)| ≥ ¼e^{−r/2}|w| for |w| ≤ ϖ; on |w| = ϖ/2 this is > 2δ_1. By Rouché's theorem F_j^x, x∈𝔹, has exactly one zero a_j(x) in D(a_j⁰,ϖ/2); it is simple and depends holomorphically on x. Since |a_j⁰−ω_j| ≤ δ+ϖ, we have |a_j(x)−ω_j| ≤ 2ϖ. So (9.5) applies, and the linear system of 9.3 with a_i(x), F^x in place of a_i, F (and the same ℓ_j, ω_j) has a unique
solution y(x); its right side is bounded by 2|F^x−F_i^x|_*(a_i(x)) ≤ 2(e^{−r²/4}+δ_1e^{−r²/2}), by (g2) and (9.6), since dist(a_i(x),C∖Y_A) ≥ r (or the same with Y_B). All coefficients are holomorphic in x. So T extends from x⁰ to a holomorphic map T̃ on 𝔹 with |T̃| ≤ e^{−r²/5}.
*T̃ = T on 𝔹∩O:* for x∈𝔹∩O the zero a_j used in the definition of T(x) satisfies |a_j−ω_j| ≤ 2ϖ by (9.3), so |a_j−a_j(x)| ≤ 4ϖ; both are zeros of F_j^x in cells Q_μ, |μ−λ_j| ≤ r; by Lemma 8.1 for V∈𝒢 two different zeros of F_j^x in these cells have distance ≥ ½e^{−r}. So a_j = a_j(x).
(B) By Cauchy's inequalities ‖DT̃‖ ≤ 2e^{−r²/5}/δ_1 ≤ e^{−r²/6} on {|x−x⁰| < δ_1/2} (r ≥ r_2).
(C) *x ↦ x+T(x) is injective on O:* if x+T(x) = x'+T(x'), then |x−x'| ≤ 2e^{−r²/5} < δ_1/2, and (A), (B) with x⁰ = x give |T(x)−T(x')| ≤ e^{−r²/6}|x−x'|, so x = x'.
(D) The real Jacobian determinant of x ↦ x+T̃(x) is |det_C(I+DT̃)|² ≥ (1−e^{−r²/6})^{2k} ≥ 1−2ke^{−r²/6}.
(E) γ(x)/γ(x+T(x)) = exp(2Re Σ_lx_l\overline{T_l(x)}+|T(x)|²), and Σ_lx_l\overline{T_l} = ∫\overline{𝔧q}dV = Σ_jȳ_j∫\overline{𝔧ℓ_j}dV. For each fixed α, almost surely ∫\overline{𝔧ℓ_j}dV = π^{−1}∫F(z)\overline{ℓ_j(z)}e^{−|z|²}dm(z): insert F(z) = ∫K(z,w)dV(w), use Fubini on D(0,R) and let R → ∞; the kernel
π^{−1}∫_{D(0,R)}K(z,w)\overline{ℓ_j(z)}e^{−|z|²}dm(z) tends in L²(dm(w)) to π^{−1/2}s(w)e^{−|w|²/2}\overline{ℓ_j(w)} = \overline{𝔧ℓ_j(w)}, because the orthogonal projection onto 𝓕 is continuous. By (9.4) the modulus of the right side is ≤ e^r on 𝒢. So |Σ_lx_l\overline{T_l}| ≤ k·4e^{−r²/4}·e^r ≤ e^{−r²/5}, and the ratio is ≤ exp(3e^{−r²/5}).
(F) By (C) and the change of variables formula (the map is injective on the measurable set O and is locally the restriction of a smooth map), for Borel E ⊂ C^k:
∫_O1_E(x+T(x))γ(x)dx ≤ (1+e^{−r²/8})·γ(E∩{x+T(x):x∈O}). Integrating over (V^⊥,τ,β) we get P{𝒢_α, (𝖲(V),τ,β)∈𝓔} ≤ (1+e^{−r²/8})P{(V,τ,β)∈𝓔∩𝖲(𝒢_α)} (θ fixed; 𝖲(𝒢_α) is understood with the labels).
(G) The sets 𝖲(𝒢_α), α∈𝒜, are pairwise disjoint: let (𝖲(V),τ,β) = (𝖲(V'),τ,β) with V, V'∈𝒢 (and the same θ). By Claim 1(b) V and V' have the same x̂ and the same G; by Claim 1(a) a_j(V) = λ_j+ξ''_j(𝖲(V)) = a_j(V') for all j; and ω_j is the only zero of G in D(a_j,2ϖ), by (9.3). So α(V) = α(V'). The sets are measurable as injective images of measurable sets (Lusin–Souslin).
Summation over α∈𝒜 and integration over θ give Claim 2, and Theorem 3 is proved. ∎

## 10. The Jancovici–Lebowitz–Manificat law read off from the field ξ

N(R) := #(𝒵∩D_R) = #{λ∈Λ : |λ+ξ_λ| ≤ R}, D_R = D(0,R). The source asks for a weakly correlated ξ because this might explain the exponents 3α−2 (1≤α≤2) and 2α (α≥2) in P{|N(R)−R²|>R^α}. For the field constructed here they come out as follows.

**10.1. A deterministic inequality.** For R ≥ 1

(10.1) |N(R)−R²| ≤ C∫_{∂D_R}ℛ(z)|dz| + C·m_R²·1{m_R>2R}, m_R := sup_{∂D_R}ℛ.

*Proof.* N(R)−#(Λ∩D_R) is bounded by the number of the λ with exactly one of λ, b(λ) in D_R. For such λ let z_λ∈∂D_R be a nearest point to λ; by (6.2) |λ−z_λ| ≤ |ξ_λ| ≤ 14ℛ(λ), and ℛ(λ) ≤ ℛ(z_λ)+0.14ℛ(λ), so λ∈D(z_λ,17ℛ(z_λ)). By Vitali's covering lemma there are z_1,…,z_N
among the z_λ such that the discs D(z_i,17ℛ(z_i)) are disjoint and the discs D(z_i,51ℛ(z_i)) contain all these λ. So their number is ≤ CΣℛ(z_i)². If N ≥ 2, or N = 1 and ℛ(z_1) ≤ 2R, then ℛ(z_i) ≤ 2R, the set ∂D_R∩D(z_i,ℛ(z_i)) has length ≥ 2ℛ(z_i) and ℛ ≥ 0.99ℛ(z_i) on it; as these sets are
disjoint, Σℛ(z_i)² ≤ ∫_{∂D_R}ℛ|dz|. If N = 1 and ℛ(z_1)>2R the number is ≤ Cm_R². Finally |#(Λ∩D_R)−R²| ≤ CR ≤ C∫_{∂D_R}ℛ|dz|. ∎

**10.2. Why the exponents are 3α−2 and 2α (explanation in words).** A displacement of size t of one point has probability about e^{−ct⁴}, and then it comes at no further price together with a displacement of the same order of the whole block of ≈ t² neighbours (ℛ is 1/100-Lipschitz); blocks at distance ≫ t are almost independent. To change N(R) by R^α = R·t,
t = R^{α−1} ≤ R, one needs ≈ R/t blocks of size t along the circle: price (R/t)·t⁴ = Rt³ = R^{3α−2}. For α ≥ 2 one block of size t = R^{α/2} is enough: price t⁴ = R^{2α}. For independent Gaussian perturbations a block of t² points moves by t at the price t²·t² = t⁴ as well; this is why they lead to the same exponents. So, for the zeros, the right
picture is: *independent blocks, not independent points*. The upper bounds are proved in this way in 10.3.

**10.3. Proof of Theorem 4.** For s = R^α the bounds are e^{−cR^{3α−2}} (1<α≤2) and e^{−cR^{2α}} (α≥2). (These orders are known up to R^{±ε} from [NSV08], where the full law is proved, and for α ≥ 2 from [ST05], [Kr06]; the point here is that they follow from |ξ_λ| ≤ 14ℛ(λ) and the block structure of ℛ. The range α<1 is not treated here.)

*Case s ≥ R².* By (10.1), |N(R)−R²|>s implies m_R ≥ cs/R ≥ c√s or m_R² ≥ cs; so m_R ≥ c√s. As ℛ is Lipschitz it is enough to control ℛ at ≤ CR ≤ C√s points of Λ near ∂D_R, and (4.3) gives the bound C√s e^{−cs²}.
*Case C_7R ≤ s ≤ R²* (C_7 a large absolute constant). Let 𝓔_0 be the event that m_R>2R, or that Bad(μ,L) holds for some L∈𝓛, L ≥ R, dist(μ,∂D_R) < 200L. By (4.3) and Lemma 3.2, P(𝓔_0) ≤ Ce^{−cR⁴} ≤ Ce^{−cs³/R²}. Outside 𝓔_0, |N(R)−R²|>s implies ∫_{∂D_R}ℛ|dz| ≥ s/C_8 =: 4πRt, where t = s/(4πC_8R) ≥ C_7/(4πC_8) is as large as we
like; let t ≥ 2L_*. Then ∫_{∂D_R∩{ℛ>t}}ℛ|dz| ≥ 2πRt. For z∈∂D_R with ℛ(z)>t take (μ_z,L_z) from (4.4); so Bad(μ_z,L_z), t < ℛ(z) ≤ 2L_z, |z−μ_z| < 200L_z, and L_z < R outside 𝓔_0.
Choose greedily, the largest L first, a subfamily (μ_i,L_i), i ≤ N, of these pairs with pairwise disjoint discs D(μ_i,10³L_i) such that for every z as above there is i with L_i ≥ L_z and D(μ_z,10³L_z)∩D(μ_i,10³L_i) ≠ ∅. Then |z−μ_i| ≤ 2200L_i and ℛ(z) ≤ 2L_i, so 2πRt ≤ Σ_i2L_i·|∂D_R∩D(μ_i,2200L_i)| ≤ CΣL_i². On the other hand
∂D_R∩D(μ_i,10³L_i) has length ≥ min(1600L_i,2πR) ≥ 6L_i (it contains the part of ∂D_R within 800L_i of a point z_i∈∂D_R with |z_i−μ_i|<200L_i, and L_i<R), so ΣL_i ≤ 2R. By Hölder's inequality ΣL_i² ≤ (ΣL_i)^{2/3}(ΣL_i⁴)^{1/3}, hence

(10.2) ΣL_i⁴ ≥ (ΣL_i²)³/(ΣL_i)² ≥ c_0Rt³.

All L_i > t/2 ≥ L_*. For L<R there are at most CRL points μ∈Λ with dist(μ,∂D_R)<200L. By Lemma 4.1 the probability that such a family exists is at most
Σ_{N≥1}(1/N!)Σ_{(μ_i,L_i)_{i≤N}: (10.2)}∏Ce^{−cL_i⁴} ≤ e^{−(c/2)c_0Rt³}Σ_{N≥0}(1/N!)(Σ_{L∈𝓛,L>t/2}CRLe^{−(c/2)L⁴})^N ≤ exp(−c'Rt³+CRe^{−c''t⁴}) ≤ exp(−c'Rt³/2)
if C_7 is large. As Rt³ = c s³/R², this is the claim. ∎

## 11. Credits and literature

**What was known.** (Opened: arXiv sources or full texts of the items marked •.)
- • [ST06] M. Sodin, B. Tsirelson, *Random complex zeroes, II. Perturbed lattice*, Israel J. Math. 152 (2006), 105–124, arXiv:math/0309449. Main Theorem: a shift-invariant ξ with (a) and E exp(ε|ξ_{0,0}|²) < ∞. Existence by the marriage lemma and the Markov–Kakutani theorem; "the main theorem gives no information about correlations between ξ_{k,l}. […] Probably, ξ_{k,l} can be chosen as to be nearly independent on large distances."
- • [NS10] F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010, vol. III, 1450–1484, arXiv:1003.4237. Theorem 2.1: tails exp(−cR⁴/log R); the question answered here is in Sections 1.4.2 and 2.1.
- • [NSV07] F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), 887–935, arXiv:math/0510654: gradient flow allocation, a factor of F; almost independence (Theorem 3.2 there); Question 12.1: tails e^{−cR⁴}. • [NSV08] the same authors, *The Jancovici–Lebowitz–Manificat law…*, Comm. Math. Phys. 284 (2008), 833–865, arXiv:0707.3863: the law, almost independence for discs of different radii.
- [ST05] M. Sodin, B. Tsirelson, *Random complex zeroes, III*, Israel J. Math. 147 (2005), 371–379, arXiv:math/0312258 (abstract page and search excerpts only): hole probability e^{−Cr⁴} ≤ p(r) ≤ e^{−cr⁴}. The lower bound shows that e^{−cR⁴} in Theorem 1(b) is optimal up to c. [Kr06] M. Krishnapur, *Overcrowding estimates…*, J. Stat. Phys. 124 (2006), 1399–1423 (quoted from [NSV08], not opened).
- • [ESY26] D. Elboim, Y. Spinka, O. Yakir, *Optimal matchings of randomly perturbed lattices*, IMRN 2026, rnag034, arXiv:2506.16873: optimal invariant matchings for i.i.d. perturbed lattices, by an adaptive dyadic partition and compactness; the matching is not a factor. Section 4.2: "We do not know whether the logarithmic correction can be removed for the GEF zeros."
- • An unrefereed repository manuscript of 15 December 2026, *Signed flux and invariant matchings at the scale of holes* (DOI 10.5281/zenodo.25225186; the record was removed by the repository on 18 December 2026, see sheets N063 and `catalog/recheck/C.md`), claims an *invariant* matching with tails e^{−cr⁴} for the GEF zeros and the Ginibre process, by real-valued fluxes through the sides of
  adaptive dyadic squares, Hall's theorem and an averaging–compactness argument. I read a cached text of it only after the proofs of Theorems 1–3 (first version of Sections 0–9) had been written. The rule "the outward flux of a cell is at most half of its number of points" is common to that manuscript, to [ESY26] in spirit, and to Section 5–6 here. It contains no factor map and no decorrelation. Theorem 1(b) is proved here independently of it; but because of it,
  no novelty is claimed for the bare tail e^{−cR⁴} beyond the fact that a complete proof is given.
- • [KLLY] M. Klatt, G. Last, L. Lotz, D. Yogeshwaran, *Invariant transports of stationary random measures…*, arXiv:2506.05907: Theorem 5.5 uses exactly the pair coefficients ‖P_{(Z(y),Z(0))} − P_{Z(0)}^{⊗2}‖ of Theorem 3 (summability implies hyperuniformity of the perturbed lattice). • D. Flimmel, arXiv:2503.12179 and arXiv:2610.24650 (α-mixing displacement fields). • R. Lachièze-Rey, *Hyperuniform random measures, transport and rigidity*, arXiv:2510.18392 (survey).
- • R. Lachièze-Rey, D. Yogeshwaran, arXiv:2402.13705 (planar hyperuniform processes are L²-perturbed lattices; the GEF zeros included), • M. Huesmann, T. Leblé, arXiv:2404.18588, • D. Dereudre, D. Flimmel, M. Huesmann, T. Leblé, arXiv:2405.19881, • R. Butez, S. Dallaporta, D. García-Zelada, arXiv:2404.09549: abstracts and main theorems read; no decorrelation of the displacement field of the GEF zeros.
- • [NS11] F. Nazarov, M. Sodin, *Correlation functions for random complex zeroes: strong clustering and local universality*, Comm. Math. Phys. 310 (2012), 75–98, arXiv:1005.4113 (source file opened): clustering of the zero process itself, not of a matching.
- Factor matchings: • Á. Timár, *A factor matching of optimal tail between Poisson processes*, Combinatorica 43 (2023), 421–427, arXiv:2106.04524; A. Holroyd, R. Pemantle, Y. Peres, O. Schramm, *Poisson matching*, Ann. IHP 45 (2009), 266–287, and S. Chatterjee, R. Peled, Y. Peres, D. Romik, *Gravitational allocation to Poisson points*, Ann. Math. 172 (2010), 617–671 (not opened; cited for orientation); • Y. Spinka, O. Yakir,
  arXiv:2601.08983 (abstract: non-amenable graphs). A talk of G. Pete (26 October 2026, joint work with Á. Timár, title "Optimal factor matchings between point processes and Z^d") is announced without a text; it may be related to the word "factor" in Theorem 1.

**Sources of the ingredients.** σ as the deterministic counterpart of F, |σ|_* periodic: M. Sodin, *Zeroes of Gaussian analytic functions*, arXiv:math/0410343 (•, search excerpt); F as a white-noise integral with the reproducing kernel, almost independence by restriction of the noise: standard, cf. [NSV07, Section 3]. Cauchy/Jensen estimates in Lemma 3.2: as in [ST05], [NSV08]. Adaptive scales: Whitney-type metrics of [ST06], adaptive cubes of [ESY26].
Greedy nets with i.i.d. labels: standard in the theory of factors of i.i.d.
**What seems to be new.** The integer-valued local flow (2.1) obtained from M = F/σ (the rounding of the fractional problem costs nothing because the obstruction, a circle-valued function, is arg M itself; the principle, to round a flow with integer divergence on a planar graph by a [0,1)-valued lift of its circle-valued potential, is elementary and surely known in other contexts); the construction of ξ as a quasi-local factor of i.i.d. labels; the decay of correlations (Theorems 2, 3); the derivation of the JLM upper bounds from ξ. *Searches:* web searches (four queries on perturbed lattices, GEF zeros, matchings, factors, decorrelation), the citation lists recorded in
`catalog/recheck/C.md`, and the texts above. No earlier construction of ξ with any decay of correlations was found. Verdict: NEW AS FAR AS WE CAN TELL for Theorems 1(c), 2, 3.

**Bearing on the sheet.** N073 asks for ξ with (a) equality in law, (b) good tails, e.g. exp(−cR⁴/log R), (c) a quantitative decay of covariances or mixing coefficients, ideally strong enough to explain the JLM law. Theorem 1(a),(b) gives (a), (b) (without the logarithm); Theorems 2 and 3 give (c) in two natural senses; Section 10 gives the JLM exponents for α ≥ 1. If the audit confirms the proof this is an affirmative answer to N073 with these notions of weak
correlation. By-products for sheet N063 (to be decided by the coordinator, that sheet was not a target): part (ii), and part (i) with T(z) = λ+ξ_λ for z∈Q_λ.
**What remains.** The best rate of decorrelation (e^{−cr} comes from the greedy chains and from the union bounds in Lemma 8.1; the natural limit from the covariance of F is e^{−cr²}); infinite sets in total variation; a matching that is a factor of 𝒵 alone; the range α < 1 of the JLM law from ξ.

## 12. What an auditor should attack hardest

1. **Lemma 2.1 / equivariance (1.6).** Is g really integer valued, local and Λ-equivariant? The sign ε(ω) and the phase s(w) must cancel exactly (numerical check in Section 13).
2. **Lemma 3.2.** The bound e^{−cL⁴} without a logarithm: steps (ii) (the term πs⁴/4 forces discs of radius ηL, not L) and (iii) (interpolation through Newton's theorem). Constants depend on κ only.
3. **(5.5)–(5.6).** The count of near blocks, and that every boundary edge of B(c) is a boundary edge of some A(c') or a(c') with c' near c. κ_0 is tiny but absolute; no circularity: C_6 does not depend on κ_0.
4. **Section 6.** Every zero is used exactly once; E(c) ≤ n(B(c)).
5. **Lemma 7.1, Case B** (each representative disc is used once; the count of choices along the path) and **Lemma 7.2, Step 1.** Truncation decreases w, hence Bad and ℛ; the reverse inequality uses the Lipschitz property to exclude far away bad discs.
6. **Lemma 8.1.** The union bound in (G3) (net of spacing e^{−2r} against the joint small-ball probability of (T_zF(0),(T_zF)'(0))) and the role of the labels β in (G4).
7. **Section 9.** The freezing of the directions ℓ_j by rounding with a random grid (scales δ ≪ ε ≪ ϖ, and ‖q‖ ≪ ε), the global injectivity (G) of the shift across the pieces 𝒢_α, the identification T̃ = T on 𝔹∩O, and the density ratio (E), where |x| itself is not bounded but ⟨x,T⟩ is.
8. **Lemma 4.1(1).** The permanent bound, and that Y_i are disjoint while the 𝔅_i are not independent.
9. **Novelty** against any text of the announced Pete–Timár work.

## 13. Numerical sanity checks (evidence only, not used in the proof)

(a) (1.4) and the kernel identity K(z+ω,w+ω)/σ(z+ω) = K(z,w)/σ(z) at random points, with the product formula for σ truncated to |k|,|l| ≤ 60, for five ω∈Λ: agreement to 2·10^{−4} or better, ε(ω) = −1 for the five ω that were tried (none of them in 2Λ).
(b) `code_A/flow_check.py` simulates F on 27×27 cells and computes g from (2.1): the values are integers up to rounding errors 5·10^{−16}, (2.2) and the antisymmetry hold in all 729 cells (n(μ) computed from F alone); mean |g| = 0.23, max |g| = 1. With the block construction of Section 5 at constant scale (4 and 5 cells instead of ℛ), all 67 and all 42 blocks inside the window have export ≤ number of zeros.

## 14. Proposed text for the sheet N073 (to be used only if audit and blind reconstruction confirm the claims)

```latex
\begin{quote}
\textbf{Theorem.} Let $\Lambda=\sqrt\pi\,\mathbb Z^2\subset\C$. There are i.i.d.\ labels $X=(X_\lambda)_{\lambda\in\Lambda}$ and a measurable $\Psi$
such that the field $\xi_\lambda=\Psi((X_{\lambda+\mu})_{\mu\in\Lambda})$, which is invariant in law under the shifts of $\Lambda$, satisfies:
\textup{(a)} $\lambda\mapsto\lambda+\xi_\lambda$ is a.s.\ a bijection of $\Lambda$ onto the zero set of a Gaussian entire function;
\textup{(b)} $\P\{|\xi_\lambda|>R\}\le Ce^{-cR^4}$;
\textup{(c)} for every $r\ge1$ there is a function $\xi^{(r)}_\lambda$ of the labels at distance at most $r$ from $\lambda$, the same for all
$\lambda$ up to the shift, with $\P\{|\xi_\lambda-\xi_\lambda^{(r)}|>e^{-cr^2}\}\le Ce^{-cr}$.
Consequently, for a finite set $A\subset\Lambda$ and any $B\subset\Lambda$ at distance $d\ge1$ from it,
$|\operatorname{cov}(\varphi(\xi_A),\psi(\xi_B))|\le C|A|e^{-cd}$ for measurable $\varphi,\psi$ with values in $[-1,1]$ that are $1$-Lipschitz for the
sup norms. If $B$ is also finite, then the total variation distance between the law of
$(\xi_A,\xi_B)$ and the product of the laws of $\xi_A$ and $\xi_B$ is at most $C(|A|+|B|)e^{-cd}$.
\end{quote}
Method: with the Weierstrass function $\sigma$ of $\Lambda$, the law of $M=F/\sigma$ is invariant under $\Lambda$. The increments of
$\frac1{2\pi}\arg M$ along the sides of the cells, corrected by the values $\frac1{2\pi}\operatorname{Arg}M\in[0,1)$ at the corners, form an
\emph{integer valued} local flow whose divergence is the number of zeros in the cell minus one. Outside an event of probability $e^{-cL^4}$ this flow
is small on the scale $L$; a random partition into blocks of random size, chosen by a greedy rule with independent labels, exchanges the surplus zeros
between neighbouring blocks. The total variation bound uses a small non-linear shift of the underlying white noise. The upper bounds
$\exp(-cR^{3\alpha-2})$, $1<\alpha\le2$, and $\exp(-cR^{2\alpha})$, $\alpha\ge2$, in the JLM law follow from the block structure of $\xi$: a
displacement of size $t$ has probability about $e^{-ct^4}$, concerns a block of about $t^2$ points, and distant blocks are almost independent.
What remains: the optimal rate of decorrelation, total variation bounds for infinite sets, and a matching which is a factor of the zero set alone.
```

Bibliography entries with checked data: the entries [ESY26], [NS10], [NSV07], [NSV08], [ST06] of the sheet; new: M. A. Klatt, G. Last, L. Lotz, D. Yogeshwaran, *Invariant transports of stationary random measures: asymptotic variance, hyperuniformity, and examples*, arXiv:2506.05907 (title and authors checked on the listing).

## 15. Corrections after the audits (21 December 2026; clarifications, credits and wording; no argument is changed)

These texts replace or complete the places named in them.

**F1 (Section 1.3; used in (9.6) with a shift that depends on V).** After (1.6) add: "*Convention.* V is identified with the sequence of its coordinates in X. For Y' in a fixed countable family of finite unions of cells, their complements, and C, the coefficients ζ_n^{Y'} are linear series in
these coordinates that converge a.s. The set 𝔛 of all V for which all these series converge and sup_n|ζ_n^{Y'}|/(n+1) < ∞ is a linear space of full measure that contains L²(C). On 𝔛 we define F_{Y'} by these series. So F_{Y'}[V+φ] = F_{Y'}[V]+F_{Y'}[φ] holds for all V∈𝔛 and all φ∈L²(C) at the same time."

**F2 (Section 7, definition of Φ_r).** Replace "if the recipe cannot be carried out for λ (no owner, not enough zeros, …) put Φ_r(𝔇) = 0" by: "The recipe is *executable* for λ if λ has an owner c, the block of c and the blocks of all c' with G(c'→c) > 0 lie, with their lattice neighbours, in D(λ,r), these
neighbours have owners, E ≤ n holds for c and these c', and c holds |B(c)| zeros after the exchange. This depends only on the integers n, g and on τ. If the recipe is not executable, put Φ_r(𝔇) = 0."

**F3 (Section 9.1, after (g5)).** Add: "As 𝒵∩Λ = ∅ a.s., ξ_{λ_j} ≠ 0; so (g3) implies that the recipe is executable for F, and by Lemma 8.1(β) also for F_j and for F+q."

**F4 (Section 0, Theorem 4, and Section 10: what is used).** Add at the end of Section 10: "Theorem 4 does not follow from Theorems 1(c), 2, 3 alone: their exceptional probabilities e^{−cr}, with r ≤ R, are larger than e^{−cR^{3α−2}} for α > 1. The proof uses (6.2) and the product bound of Lemma 4.1."
(Otherwise a reader could think that the decay of correlations explains the JLM law.)

**F5 (Section 10.3, first lines: credit).** Replace "These orders are known up to R^{±ε} from [NSV08], …, and for α ≥ 2 from [ST05], [Kr06]" by: "These upper bounds are known. For fixed 1 < α < 2 the proof in [NSV08, Section 3] ends with exp(−cR^{3α−2}), without ε (the theorem there is stated with ε); α = 2 is [ST05]; for
α > 2 the bound of [Kr06] is stronger, exp(−(α/2−1)(1+o(1))R^{2α}log R); the lower bound exp(−CR^{3α−2}) for 1 < α < 2 is also in [Kr06]."

**F6 (Section 11 and "What remains": credit for a soft version).** Add: "Without a rate, a weakly correlated ξ can be obtained from known results. By Bowen, Kun and Sabok ([BKS], *Perfect matchings in hyperfinite graphings*, arXiv:2106.01988v2, Theorem 1.1) a hyperfinite one-ended bipartite graphing with a positive measurable fractional perfect matching has a measurable perfect matching; Timár
[Combinatorica 43 (2023), 421–427, Theorems 1 and 4] derived from it factor matchings of stationary processes that have equivariant allocations. With the weights m(Q_λ∩B(a))/π, B(a) the gradient-flow basins of [NSV07], this gives a perfect matching of Λ and 𝒵 that is an equivariant function of 𝒵 itself, with the tail of the
basin diameters. As 𝒵 is mixing, so is this ξ. The argument gives no rate of decorrelation." In "What remains" replace "a matching that is a factor of 𝒵 alone" by "a matching that is a factor of 𝒵 alone and has a *rate* of decorrelation". One more related reference: J. Buckley, M. Sodin, *Fluctuations of the increment
of the argument for the Gaussian entire function*, J. Stat. Phys. 168 (2017), 300–330, arXiv:1608.05590 (the increments of arg F along curves).

By-product for the sheet N063: Theorem 1(a), (b) answers its part (ii), and T(z) = λ+ξ_λ for z ∈ Q_λ answers its part (i).
