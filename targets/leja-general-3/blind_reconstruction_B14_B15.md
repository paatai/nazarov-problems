Curated by Paata Ivanisvili

# N162, parts B14 and B15: blind reconstruction

Started: Wednesday 30 December 2026, 3:54 PM PT. Input: `blind_inputs/n162_B14.md` (md5 d24e0076..., confirmed) and `blind_inputs/n162_B15.md` (md5 e8eaf534..., confirmed). Allowed and used: my own reports on N162, called [B9] (`n162_B9_blind_reconstruction.md`, md5 1283498d...) and [B10] (`n162_B10_blind_reconstruction.md`, md5 f90ec4f7...).

## Verdict table

| Statement | Verdict | Level |
|---|---|---|
| B14 Claim 1 (rate exp(-c (log n)^{5/4} (log log n)^{-1/2}), set S of first points) | PROVED – Sections 0–8 | 1 |
| B14 Claim 2 (bounded turning, constant <= A^2/c) | PROVED, with the set of B15 – Section 9 | 1 |
| B15 Claim (closed quasidisc) | PROVED, with the explicit bound C(A) = C·A², C absolute – Section 9 | 1 |

No level 2 request was made. The proofs build on my reports [B9] and [B10] and are only as good as these (see Section 10, point 6).

## Material used
- The two statement files. They contain strong hints: the exponents 5/4 and −1/2 told me which relation between p and M to aim at (M of the size p^{5/2}(log p)²), and A²/c suggested p of the size A².
- My own reports [B9] and [B10] (allowed); through [B9] also the lemmas (Q1)–(Q3) of the published paper on the totally disconnected example. From my report on B7 only the upper bound, for a test of consistency.
- Classical theorems: Harnack, Koebe, Beurling (projection), Riesz decomposition, Faber polynomials, Baire, Ahlfors (quasicircles) and normality of quasiconformal maps.
- Not opened: `n162_B1113_audit_version`, `n162_B1415_audit_version`, `EX/targets/leja-general-*`, audits and other blind reports of N162.

## Working notes (history only; the proofs are Sections 0–9)
### Step notes (saved 04:10 PM PT)
(M1) *What the rate means.* In [B10]: quotient <= exp(-2M+...), log n = L about M/sqrt(p). So M = sqrt(p) L, and the rate (log n)^{5/4}(loglog n)^{-1/2} is exactly the choice p^2 (log p)^2 = c L, i.e. M = C p^{5/2} (log p)^2. So the proof of [B10] has to be made quantitative: "M large" must be replaced by L >= C p^2 log^2 p with an absolute C. The Harnack constants e^{Cp} (channels of width 1/p) of [B10, Prop. 6.1] are far too large. A new argument is needed there.
(M2) *New argument ("visibility").* u := l_* - v + C_0 is >= 0 off small discs, subharmonic off a_0, with unit masses at the unvisited tips and at the charges of the free sites, and u(y*) <= C at the maximum point y*. Around every unvisited tip x_l the circular means of u are >= log(s/delta_l). Growth lemma: either u >= cL on a whole circle around x_l, or the means are > e^{cL} at a macroscopic scale; the second case contradicts Harnack with constants e^{Cp^2}, because L >> p^2. The component of {u > cL} at x_l is unbounded or reaches a_0 (maximum principle), so Brownian motion from y* meets it with probability >= c. The free charges cost at most C p^2 w^2 (w = logarithmic width of the annulus around y*). So there is no unvisited tip in the annulus e^{-w} < |z|/|y*| < e^{w} if L >= C p^2 w^2. With w = C log p the potential v is constant up to 0.001 near y*, and the order of the second points follows. This is where p^2 log^2 p comes from.
(M3) *First points.* Farthest points of the finite-stage sets are tips, because the tips are the only points of K_a at which a large disc or a half plane containing K_a can touch. So 𝓕(K) lies in small neighbourhoods of tips for all stages; the tips become dense in the boundary. S = limsup of these neighbourhoods is a G_delta.
(M4) *B14 Claim 2:* p of the order A^2 fixed, bounded turning constant of the comb about p; stable under the iteration. *B15:* teeth with a small fixed opening angle instead of slits; exactness at the tips is an open condition (compactness in Claim 3 of [B10]).

### Step notes (saved 04:21 PM PT): one construction for all three claims
(M5) Teeth = images of the wedges {-a <= Re z <= 0, |Im z| <= theta |Re z|} with a small absolute theta > 0 (theta = 0 is [B10]). Then every finite-stage set is a closed Jordan domain with corners of two fixed angles; for the next stage the corners are rounded (no level sets of Green functions needed). So the three-point constant of the boundaries stays <= C p in the iteration, p about C A^2. This gives B15 with C(A) = C A^2 and hence B14 Claim 2 (bounded turning constant <= C_b + 2).
(M6) Two regimes: (I) p >= p_1(outer part), M = C p^{5/2} log^2 p: B14 Claim 1. (II) p fixed, M large: B14 Claim 2 and B15.
(M7) Order of the second points: after "visibility" there is no unvisited tip in the annulus around y*. Then v is almost radial there; its circular means decrease; if y* is far outside the current layer this contradicts the quadratic growth of the levels. So v is almost constant in a large disc, which contains y* and the lowest free well.
(M8) To check: exactness (Section 5 of [B10]) for wedge teeth; full layers of sites: sum of |log|P_mu|| <= C p log p.


# Proofs

I use the notation of [B9] and [B10]. A result quoted from there is quoted with its number. All changes, in particular the dependence on p, are written out.

## 0. Parameters and the two regimes

*Order of the constants.* B = 3B_0 as in [B9]; a (length of the teeth) and θ∈(0,1/(100a)] (slope of the teeth): absolute; K̃: a closed Jordan domain with C^∞ boundary, K̃∩D(0,2) = ∅, K̃∩[−3,0] = {−3}, the segment is orthogonal to ∂K̃; p even; α = 2/√p, X = 1+B/p, 𝔞 = p·log X∈[B/2,B], m = 2/log X ≤ 4p/B < p/4, ϖ = 1/(100p); G; M ≥ p; N. As in [B9]: r_λ = X^{λ−M}, r̂_ν = X^{1/2}r_ν, the nodes 𝓛 with (Q1)–(Q3), the sites 𝓛_λ = r_λ𝓛 (0≤λ<M), d(c)∈[r_λ/p²,r_λ/p], 𝓢 = ∪𝓛_λ, the layers, R_∞ = 4+2max_{K̃}|z|, r(z) = max(r_0,min(|z|,1)), a_0 = r_0/2. Put L = log N and 𝔴 = C_w·log M (a logarithmic width).
**Regime I** (for B14 Claim 1): p ≥ p_1(K̃), G = C_Gp log p, M ≥ C_9p^{5/2}(log p)². Here C, c>0 are *absolute* constants. If p_1(K̃) is large, all constants that depend on K̃ only are ≤ log p, and they are absorbed.
**Regime II** (for B14 Claim 2 and B15): p ≥ p_0, K̃ arbitrary, G ≥ G_0(p,K̃), M ≥ M_1(p,K̃,G). Here C, c may depend on p, K̃, G, but not on M, N; explicit powers of p have no meaning in this regime. Constants called "absolute" are absolute in both regimes.
We write 𝔢 = Cp log p for error terms.

## 1. The comb and the levels

**The set E.** E is a closed Jordan domain with C^∞ boundary, obtained from
 K̃ ∪ {|arg(−z)| ≤ ϖ, |z| ≤ 3+τ_1} ∪ {|z| ≤ ϖr_0} ∪ ⋃_{0≤λ<M}{(1−ϖ)r_λ ≤ |z| ≤ r_λ, |arg z| ≥ 3α/4}
by rounding the corners on the scale r(z)/p, only in |arg z| < 7α/8 and in |arg(−z)| ≤ 2ϖ, in the same way in all layers (and near −3). Since all sites have |arg z|>α and an angular distance ≥ 2/p from the angle π, we have:
(1.1) For e∈∂E the set ∂E∩D(e,c_Er(e)/p) is a graph over the tangent line at e with slope ≤ 1/1000; after scaling by p/r(e) all its derivatives are bounded. The corridor {|arg z|<α/2, ϖr_0<|z|<2} does not meet E.
(1.2) The sites lie on ∂E, and E∩D(c,2R_c) = {|z| ≤ r_λ}∩D(c,2R_c) for c∈𝓛_λ, R_c := e^{−G/2}d(c).

**Lemma 1.1 (full layers).** Let P(z) = ∏_{c∈𝓛}(z−c). Then Σ_{j≥1}|log|P(X^{−j}e^{it})|| ≤ Cp log p for all t; the same holds with X^{−j+1/2}. Moreover |P(z)| = |z|^p|P(1/z̄)|.
*Proof.* As |P(e^{it})| = 2b^p|T_p(cos(t/2)/b)|, we have |P(z)| = b^p|z|^{p/2}|ω^p+ω^{−p}|, ω+1/ω = (√z+1/√z)/b, |ω| ≥ 1. The function f = p·log|b√z·ω| is harmonic in |z|<1, f(0) = 0, and on |z| = 1 it lies between p·log b ≥ −0.51 and p·log b+p·arcosh(1/b) ≤ 2√p. By Harnack's inequality for f+0.51 we get |f(z)| ≤ min(2√p, 2s/(1−s)), s = |z|. Also |ω|^{−2p} ≤ s^p, because f ≥ p·log b. So |log|P(z)|| ≤ min(2√p,2s/(1−s))+2s^p for s ≤ X^{−1/2}. We insert s = X^{−j} and use 1−X^{−j} ≥ c·min(1,j/p). The last formula holds since |c| = 1 and 𝓛 is symmetric. ∎

**Charges, states, levels** are defined as in [B9, (2.1), (2.2)]: a_c = c(1+ρ_c/r_λ), β, and for a state (λ,S) with filled sites 𝓥 and second points y_c, |y_c−c| ≤ ρ_c/4 (c∈𝓥): ℓ_* = G+Σ_{c free}log|1−z/a_c|−m·log|1−z/a_0|, ℓ = ℓ_*+Σ_{c∈𝓥}log|(z−a_c)/(z−y_c)|, y = −2λ−max_{c∈𝓛_λ∖S}log|v_S(c)|. In [B9, (2.1)] we have −2λ+m·log|1−c/a_0| = m·log|X^{−λ}−2c/r_λ|∈[0,2m], and the last sum there is ≤ 𝔢 by Lemma 1.1. So
 (1.3) |log(ρ_c/d(c))+G| ≤ 𝔢 for all c∈𝓢.

**Lemma 1.2 (levels).** Let 0<ε ≤ e^{−3G} and 𝓝 = {dist(z,E) ≤ εr(z), |z| ≤ R_∞}. If C_G (in regime II: G) is large, then for every state (λ,S) and k ≥ 0:
(a) ℓ_*(c) ≥ y+7k−0.001 for free c∈𝓛_{λ+k}, and |ℓ_*(c)−y| ≤ 0.001 for at least one free c∈𝓛_λ;
(b) ℓ−ℓ_* ≥ −0.04 in 𝓝; |ℓ−ℓ_*| ≤ 0.001 at the points of 𝓝 in the layers ≥ λ with distance ≥ r(z)/p³ from all filled sites, in particular in 𝓝∩D(c,R_c), c free;
(c) ℓ_* ≥ y−0.03 in 𝓝, and ℓ_* ≥ y+G/4 in 𝓝 outside the discs D(c,R_c), c free. If c∈𝓛_{λ+k} is free and z∈𝓝∩D(c,R_c), then ℓ_*(z) ≥ ℓ_*(c)+½log(1+|z−c|²/ρ_c²)−0.001(1+k);
(d) ℓ_* ≥ y+(𝔞/2)k²−𝔢(1+k) at the points of 𝓝 in the layer λ+k;
(e) ℓ_*(z) ≤ y+(𝔞/2)k²+𝔢(1+k) if λ+k ≤ M, r̂_{λ−2} ≤ |z| ≤ r̂_{λ+k} (r̂_M := R_∞; no lower bound for |z| if λ ≤ 1) and |z−a_0| ≥ r_0/4; and ℓ_*(z) ≤ y+M⁵ for all z with log|z| ≤ M, |z−a_0| ≥ r_0/4.
*Proof.* (The constant in 𝔢 may change from place to place. Only in (e) it depends on C_G.) R = 𝓛_λ∖S, v_R = ∏_{c∈R}(1−z/c), P_μ(z) = ∏_{c∈𝓛_μ}(1−z/c), so |P_μ(z)| = |P(z/r_μ)|. Since p^{−2} ≤ |1−c/c′| ≤ 2 for c≠c′ in 𝓛_λ, |y+2λ| ≤ 2p log p ≤ 𝔢.
*Free sites.* Let ℓ°(c) be the value ℓ_*(c) computed with c′ instead of a_{c′} for all free c′≠c. By the definition of ρ_c and (Q1), ℓ°(c) = −2λ−log|v_S(c)| for k = 0 and ℓ°(c) = −2(λ+k)+log|v_R(c)|+Σ_{λ<μ<λ+k}log|P_μ(c)| for k ≥ 1. A factor (1−c/a_{c′})/(1−c/c′) differs from 1 by at most 2p²(ρ_{c′}/|c′|)·min(1,|c/c′|); the sum over all c′ is ≤ p⁴e^{−G+𝔢}(1+k) ≤ 10^{−4}(1+k) in modulus. For k ≥ 1, (Q3) gives log|v_R(c)| ≥ 10−max_R log|v_S| and log|P_μ(c)| ≥ 10, so ℓ°(c) ≥ y+8k. This is (a). Also log|v_R(c)| ≥ −p log p (|1−c/c′| ≥ 1/p), and by Lemma 1.1 Σ_{λ<μ<λ+k}log|P_μ(c)| ≥ Σ_{0<j<k}𝔞j−𝔢. This is (d) at free sites.
*(b)* Let z∈𝓝, c∈𝓥∩𝓛_μ, so |a_c−y_c| ≤ 1.3ρ_c. If |z−y_c| ≥ max(r_μ,|z|)/(2p³), then |log|(z−a_c)/(z−y_c)|| ≤ p³e^{−G+𝔢}r_μ/max(r_μ,|z|). The sum over these c in the layers μ ≤ layer(z) is ≤ p⁶e^{−G+𝔢}. This gives the second statement. If μ > layer(z), we write the term as log|a_c/y_c|+log|(1−z/a_c)/(1−z/y_c)|; here |y_c| ≤ (1+ε)r_μ ≤ |a_c|, because ρ_c ≥ e^{−2G}r_μ. So the sum over these c is ≥ −p⁶e^{−G+𝔢}. At most one c remains, with |z−c|<d(c)/4. If |z−c| ≥ R_c, its term is ≥ −3e^{−G/2+𝔢}. If |z−c|<R_c, let h = r_μ−|z| ≥ −2εr_μ (depth) and t = |z−c|. By (1.2) |z−a_c|² ≥ (1−10^{−3})(t²+ρ_c²) and |z−y_c| ≤ t+ρ_c/4, and (t²+ρ²)/(t+ρ/4)² ≥ 16/17. So the term is ≥ −0.032.
*(c) In D(c,R_c)*, c∈𝓛_{λ+k} free: ℓ_*(z)−ℓ_*(c) = log(|z−a_c|/ρ_c)+h_c(z)−h_c(c), |∇h_c| ≤ p³(1+k)/r_{λ+k}, so |h_c(z)−h_c(c)| ≤ 10^{−4}(1+k); and |z−a_c|² ≥ (1−10^{−3})(|z−c|²+ρ_c²) as in (b).
*In D(c,d(c)/4)∖D(c,R_c)*: log(|z−a_c|/ρ_c) ≥ G/2−2𝔢. The other free sites of the same layer and those of 𝓛_λ change by at most a factor 2 in |z−c′|, which costs ≤ 2p. The full layers outside cost ≤ 2𝔢 (Lemma 1.1). In this disc 𝓝 meets only the arc A_{λ+k}, so |z| ≥ (1−ϖ−ε)r_{λ+k}, and the full free layers inside cost ≤ p·1.1ϖ·k+2𝔢 ≤ 0.02k+2𝔢. So ℓ_*(z) ≥ y+7k−0.02k+G/2−𝔢 ≥ y+G/4.
*Outside the discs D(c,d(c)/4), c free:* let ν be the layer of z. (Q2) and (Q1) give log|v_R(z)| ≥ −max_R log|v_S|−log 24, and log|P_ν(z)| ≥ −log 24 if ν>λ. For λ<μ<ν we have log|P_μ(z)| ≥ 10, and Σ_{μ>ν}log|P_μ(z)| ≥ −𝔢. Finally m·log|1−z/a_0| ≤ 2max(ν,0)+𝔢 (in the layer M we use m·log R_∞ ≤ 𝔢), and replacing a_c by c costs ≤ 0.001(1+(ν−λ)^+). Hence ℓ_*(z) ≥ G+y+2λ−2max(ν,0)+10(ν−λ−1)^+−0.01(ν−λ)^+−𝔢 ≥ y+G−𝔢.
*(d)* In D(c,d(c)/4), c free, it follows from (d) at c and the proof of (c). Elsewhere we replace "≥ 10" by log|P_μ(z)| ≥ 𝔞(λ+k−μ−½)−|log|P(r_μ/z̄)|| and log|v_R(z)| by ≥ −p log(4p), k ≥ 1.
*(e)* The free sites of 𝓛_λ give ≤ 𝔞(k+½)+p, each layer λ<μ≤λ+k gives ≤ 𝔞(λ+k−μ+½)+p (in the layer M: +p·log R_∞ ≤ 𝔢), and the layers μ>λ+k together ≤ 𝔢 by Lemma 1.1. If λ ≥ 2, then |1−z/a_0| ≥ 2X^{λ−3/2}−1 ≥ X^{λ−3/2}, so −m·log|1−z/a_0| ≤ −2λ+3; if λ ≤ 1, it is ≤ m·log 2 ≤ p. The last claim is trivial, since there are pM sites. ∎

## 2. The polynomial and the set K

**Lemma 2.1.** There is an absolute constant C_1 with g_E(z) ≥ e^{−C_1M/√p−Cp}·dist(z,E)/r(z) for |z| ≤ R_∞, and g_E ≥ log 2 for |z| ≥ R_∞.
*Proof.* As [B9, Lemma 3]. For r_0/4 ≤ x ≤ 3/2 the disc D(x,x·sin(α/2)) does not meet E, so ≤ C M/√p Harnack steps with the factor 3 lead from 3/2 to r_0/4, and g_E(3/2) ≥ c(K̃). A channel between two arcs has a width ≥ r/p, so ≤ Cp steps lead from the corridor to every point of it with a distance ≥ cr/p from E. Near ∂E we use an exterior tangent disc of radius cr/p, see (1.1). For |z| ≥ 3/2 the constants depend only on K̃. ∎

By (1.3) dist(a_c,E) ≥ e^{−G−𝔢}r. So g_E ≥ 2η at a_0 and at all a_c, where
 (2.1) log(1/η) = C_1M/√p+C_2p log p, C_2 ≥ 2C_G (regime II: C_1M/√p+C).
As in [B9] β is harmonic in E_η = {g_E<η} and |β| ≤ M⁴ there. Let T = M^{2000}, N = ⌈(M^{κ_1}/η)³⌉ with a large absolute κ_1, χ = e^{−(β+iβ*)}.

**Lemma 2.2** ([B10, Lemma 3.1]). For large M there are a polynomial w of degree N and an analytic function f near the closure of E_{η/2} with (a) w = χ·(f−1) in E_{η/2}, |f|<e^{−T} on E, |f|>e^T on {g_E = η/2}, log|f| = Ng_E−2T+β+O(e^{−T/4}) where |f| ≥ e^{−T}; (b) {|f| ≤ e^ρ} is a closed Jordan domain with analytic boundary for |ρ|<T; (c) an analytic ψ on {|Re ζ|<T} with f∘ψ = e^ζ and image {e^{−T}<|f|<e^T}, ψ(ζ) = ψ(ζ′) iff ζ−ζ′∈2πiNℤ; (d) the zeros of w are the N points x_l = ψ(ζ_l), ζ_l = 2πil, and |w′(x_l)| = e^{−β(x_l)}/δ_l, δ_l = |ψ′(ζ_l)|.
*Proof.* The proof in [B10] (Faber polynomials of E) uses only that E is a continuum with connected complement, T ≥ 4M⁴+12·log N and Nη ≥ T². ∎

**Facts.** (2.2) 3C_1M/√p ≤ L ≤ 3C_1M/√p+Cp log p+C log M, L = log N.
(2.3) {|f| ≤ e^T} ⊂ 𝓝 with ε := e^{−L/2}. [There Ng_E ≤ 4T, so dist(z,E)/r ≤ (4T/N)e^{C_1M/√p+Cp} ≤ 4T/(Nη) ≤ 4TM^{−κ_1}N^{−2/3} ≤ N^{−1/2}.] In both regimes L ≥ 100G for large M, so ε ≤ e^{−3G}, and Lemma 1.2 can be used.
(2.4) ψ is univalent in discs of radius T/2 about points with Re ζ = 0; δ_l ≤ 2εr(x_l), so log(r(x_l)/δ_l) ≥ L/2−1. (2.5) 1/δ_l ≤ N³. (2.6) Every e∈∂E has a distance ≤ C′εr(e) from a point x_l, C′ absolute. [As (3.3)–(3.5) in [B10].]
(2.7) *Flatness.* Let 𝒯 = {|f| = 1}, c_5 = c/p. For y∈𝒯, 0<d ≤ c_5r(y), the set 𝒯∩D(y,10d) is a graph over a line with slope ≤ 1/100; it separates the sides {|f|<1}, {|f|>1} of D(y,10d); and |ψ′| varies on it by a factor ≤ 2. *Proof.* We scale by p/r(y) and divide g_E by its value g_0 at a point at the distance c from ∂E. By (1.1) we get a compact family of positive harmonic functions that vanish on smooth curves, so the gradient is uniformly Hölder continuous up to ∂E and ≥ c there. And |∇β| ≤ M⁴e^{3G}/r on 𝓝, while Ng_0 ≥ Ne^{−C_1M/√p−Cp} ≥ Nη ≥ e^{4G}M^{κ_1}, κ_1 large. So in D(y,10d)∩{|f| ≥ e^{−T}} the gradient of log|f| has almost constant direction and modulus if c is small. ∎

**The set K.** Let 𝖳 = {−s+iυ: 0≤s≤a, |υ|≤θs} (a wedge with tip 0), 𝖪 = {Re ζ ≤ −a} ∪ ⋃_{l∈ℤ}(ζ_l+𝖳), and
 K = {|f| ≤ e^{−a}} ∪ ⋃_{l=1}^Nψ(ζ_l+𝖳), K⁰ = {|f| ≤ e^{−a}}.
So near its boundary K is ψ(𝖪). K is a closed Jordan domain, E ⊂ int K, K ⊂ 𝓝, and ∂K consists of finitely many analytic arcs. The corners are the *tips* x_l with the interior angle 2·arctan θ and the *roots* ψ(ζ_l−a±iθa) with the interior angle 3π/2−arctan θ. (θ = 0 gives the set of [B10].) Since (1−e^{−s})²+e^{−s}θ²s² ≤ 1 for s ≤ a, we have |e^ζ−1| ≤ 1 on 𝖳 and
 (2.8) |f−1| ≤ 1+e^{−a} on K.

**Harnack chains.** (2.9) If h>0 is harmonic in int K⁰, then h ≤ e^{CM}h(z′) on {|f| ≤ e^{−a−1}} for z′ in this set. [≤ CL steps from the boundary to the depth cr/p by (2.5), (2.7); ≤ Cp steps in an arc; ≤ C steps per layer in the spine, whose half-angle is ϖ.]
(2.10) Let s_* = e^{−C_sp log p} (C_s large; regime II: a small constant), such that 100s_*r(c) ≤ ρ_c for all c. Let z, z′ lie both in E or both in D(0,ρ)∖K, |z|,|z′| ≤ ρ/2, |log|z/z′|| ≤ 8𝔴, with distances ≥ s_*r/100 from 𝒯. If h>0 is harmonic at all points of D(0,ρ) whose distance from 𝒯 is ≥ s_*r/1000, then h(z) ≤ e^{Cp𝔴}h(z′). [≤ Cp log p steps to the depth cr/p, ≤ Cp steps in a channel or an arc, ≤ Cp𝔴 steps in the corridor or in the spine.]

## 3. Situations and two estimates from [B10]

Let (x_t) be a Leja sequence of K whose first point x_0 is a tip. As in [B10, Section 4], a *situation* (time t ≥ 1) consists of a state (λ,S), the set σ of the unvisited tips, and one point y_c∈K, |y_c−c| ≤ ρ_c/4, for each filled site c∈𝓥, such that x_0,…,x_{t−1} are the visited tips and the points y_c (each once), and
(S1) if 𝓥 ≠ ∅, all unvisited tips lie in layers ≥ λ+1; (S2) λ ≤ M−2 or σ = ∅.
V = log|w|+Σ_{c∈𝓥}log|(z−y_c)/a_c|+Σ_{l∈σ}log(1/|z−x_l|) equals log|w_t| up to a constant; A = max_KV, v = Σ_{l∈σ}log(1/|z−x_l|)−A, U = ℓ−v, U_* = ℓ_*−v. Then for |f| ≤ e^T
 (3.1) V−A = log|f−1|−U; U ≥ log|f−1| on K; U_l := lim_{ζ→ζ_l}(U∘ψ−log|ζ−ζ_l|) ≥ 0 for l∈σ.
If y* is a maximum point of V on K and not an unvisited tip, then by (2.8) and Lemma 1.2(b)
 (3.2) U(y*) = log|f(y*)−1| ≤ e^{−a}, U_*(y*) ≤ e^{−a}+0.04.
Put 𝔻_l = ψ(D(ζ_l,1)) (l∈σ) and 𝔸_c = {|z−a_c| ≤ ρ_c/2} (c free). These discs are pairwise disjoint.

**Lemma 3.1.** There is an absolute constant C_0 with U_* ≥ −C_0 outside the discs 𝔻_l, l∈σ, and 𝔸_c, c free, in every situation with σ ≠ ∅.
*Proof.* This is [B10, Lemma 4.1]; I repeat it because p and the teeth are different here. g = −U_* = v−ℓ_* is subharmonic outside the unvisited tips and the free a_c, and g → −∞ at a_0 and at ∞ (by (S2) there are at least p>m free sites). So Ŷ = sup g outside the discs is attained at a point z_2 on the boundary of a disc.
*z_2∈∂𝔻_l.* The function h = Ŷ−g∘ψ−log|ζ−ζ_l|+log π is harmonic in D(ζ_l,π) and ≥ 0 for 1 ≤ |ζ−ζ_l|<π, so it is ≥ 0. It equals log π at ψ^{−1}(z_2), and h(ζ_l) ≥ Ŷ+log π−0.001 by (3.1), (S1) and Lemma 1.2(b). Harnack's inequality gives Ŷ+log π−0.001 ≤ ((π+1)/(π−1))log π, so Ŷ<1.1.
*z_2∈∂𝔸_c, c∈𝓛_μ.* Let W⁺ be the component of D(c,R′)∖K that contains a_c, where R′∈[R_c/4,R_c/2] is such that the circle has a distance ≥ 1/10 from all ζ_l in the coordinate ζ. By (1.2) W⁺ ⊂ {|z|>r_μ}. Let b(z) = log|(z−r_μ²/ā_c)/(z−a_c)|. Then b ≥ −0.001 in W⁺, b ≤ log 5.1 on ∂𝔸_c, and g−b is harmonic in W⁺. On ∂W⁺∩∂K we have g ≤ −log|f−1|+0.001 by (3.1). On the circle g ≤ Ŷ+log 10, because g∘ψ+log|ζ−ζ_l| ≤ Ŷ in D(ζ_l,1). The harmonic measure of the circular part at z_2 is ω ≤ C(ρ_c/R′)^{1/2} ≤ e^{−G/8} by Beurling's theorem and (1.3). Let B_τ be the exit point of Brownian motion from z_2. Then E[−log|f(B_τ)−1|; B_τ∈∂K] ≤ C with an absolute C: −log|f−1| ≤ 1 on {|f| = e^{−a}} and ≤ 1+log⁺(1/s) at ψ(ζ_l−s±iθs). Each time the path enters 𝔻_l it hits the tooth there with a probability ≥ c before it leaves ψ(D(ζ_l,2)), and it hits the part s<ϱ of the tooth with a probability ≤ Cϱ^{1/2}. Hence Ŷ ≤ log 5.1+C+ω(Ŷ+3)^+, so Ŷ ≤ C. ∎

**Lemma 3.2 (circular means, [B10, Lemma 4.2]).** Let y∈𝒯, δ_y = |ψ′(ψ^{−1}(y))|, T^{1/20}δ_y ≤ d ≤ c_5r(y), and let y^±∈D(y,d) be points on the two sides of 𝒯 with distances ≥ d/2 from 𝒯. Let 0 ≤ h ≤ e^{M²} be subharmonic in D(y,10d) and harmonic at the points with a distance >8δ_y from 𝒯. Then for z_0∈D(y,5d) the mean of h over {d<|z−z_0|<2d}, and h(z_0), are ≤ C(h(y⁺)+h(y⁻)+1), with an absolute C. *Proof.* The proof in [B10] uses only (2.7). It does not depend on p or on the form of the teeth. ∎

## 4. Exactness for teeth with a small opening angle

**Proposition 4.1.** Let a be a large absolute constant and θ ≤ θ_1(a), θ_1(a)>0 absolute. For large M the following holds in every situation. Let y* be a maximum point of V on K and not an unvisited tip. Then y* = ψ(ζ*)∈∂K, and *every tip x_l with |ζ_l−ζ*| ≤ T^{1/10} has been visited*.

*Proof.* V is subharmonic and not constant, so y*∈∂K; V = −∞ at visited tips. So Re ζ* = −a, or ζ* = ζ_j−s±iθs with 0<s≤a. Suppose that some tip with |ζ_l−ζ*| ≤ T^{1/10} is unvisited. By (S1) the window ψ(D(ζ*,T/8)), whose diameter is ≤ e^{−L/3}r, has a distance ≥ r/p³ from the filled sites. So |ℓ−ℓ_*| ≤ 0.001 in it. Let Ũ = U∘ψ and χ_0 = (V−A)∘ψ = log|e^ζ−1|−Ũ. Then
 (4.1) Ũ ≥ −C_0−0.001 outside D(ζ_l,1), l∈σ; Ũ ≥ log|e^ζ−1| on 𝖪; Ũ_l ≥ 0; χ_0 ≤ 0 on 𝖪, χ_0(ζ*) = 0, χ_0 ≤ |Re ζ|+C.
**I. No unvisited tip has |ζ_l−ζ*| ≤ a⁴.** Suppose there is one.
*(E1) Then there is no visited tip with |ζ_l−ζ*| ≤ a⁴.* Otherwise there are such situations with M_k → ∞, θ_k → 0. As in [B10, (E1)], after translations by multiples of 2πi and for a subsequence, Ũ_k → W locally uniformly away from the unvisited points, W satisfies the hypotheses of [B10, Claim 3] in the form of [B10, Section 2] (with a⁴), and ζ*_k → ζ*_∞, a point of the line Re ζ = −a or of a slit [ζ_j−a,ζ_j]. The functions u_k = Ũ_k−log|e^ζ−1| are ≥ 0 on 𝖪_k and vanish at ζ*_k. They converge to u = W−log|e^ζ−1| in C¹ near ζ*_∞, unless this is a visited tip; but there u_k(ζ*_k) → ∞, which is impossible. By [B10, Section 2] u>0 on the line near ζ*_∞ and on the slits, except at unvisited tips. So ζ*_∞ = ζ_j is an unvisited tip and ζ*_k = ζ_j−s_k±iθ_ks_k, 0<s_k → 0. Since u_k(ζ_j) ≥ 0 = u_k(ζ*_k), the derivative of u_k in the direction −1±iθ_k is ≤ 0 at some point between them. In the limit −∂_ξu(ζ_j) ≤ 0. This contradicts [B10, (2.6)].
*(E2) There is no visited tip with |ζ_l−ζ*| ≤ T^{1/10}.* Let R∈(a⁴,T^{1/10}] be the distance of the nearest one. As in [B10, (E2)], for |η| ≤ 2ϱ, ϱ = κ_5R, η = ξ+iυ, with a small absolute κ_5 and some q_2 ≥ cR^{−2},
 χ_0(ζ*+η) = 𝖺ξ+𝖻υ+½q_2(ξ²−υ²)+Err, |Err| ≤ q_2|η|²/8.
Since χ_0(ζ*−ϱ) ≤ 0, 𝖺 ≥ (3/8)q_2ϱ>0. *On the side of a tooth:* the segment from ζ* to the tip lies in 𝖪, so the derivative of χ_0 in the direction 1∓iθ is ≤ 0, and |𝖻| ≥ 𝖺/θ. But χ_0 ≤ 0 at ζ*−a±iϱ gives |𝖻|ϱ ≤ 𝖺a+q_2ϱ² ≤ 𝖺a+(8/3)𝖺ϱ, so |𝖻| ≤ 4𝖺. This is a contradiction for θ<1/4. *On the line Re ζ = −a, not at a tooth:* 𝖻 = 0. There is an unvisited tip ζ_j = ζ*+a+iυ, |υ| ≤ π, and χ_0(ζ_j) ≥ 𝖺a−q_2(a²+π²) ≥ q_2((3/8)κ_5a⁵−a²−π²)>0, a contradiction.
*(E3) The rest: no visited tip in D(ζ*,2R_1), R_1 = ½T^{1/10}.* We use the two cases of [B10, (E3)]. *Case (i).* There it is shown for ϕ = −χ_0, with numbers r_1 ≥ M^{99}, L_1>0: ϕ ≥ c(x/r_1)L_1 at the distance x ≤ r_1/8 from the line, on the left of ζ*, and the second derivatives of ϕ are ≤ CM^{17}L_1/r_1² in D(ζ*,M^{30}). So ϕ(ζ*+η) = 𝖺′ξ+𝖻′υ+O(|η|²M^{17}L_1/r_1²). η = −2a gives 𝖺′ ≤ −c′L_1/r_1. ϕ ≥ 0 at ζ*−a±iM^{20} gives |𝖻′| ≤ |𝖺′|/10. *On the side of a tooth* ϕ ≥ 0 = ϕ(ζ*) on the segment to the tip, so 𝖺′+θ|𝖻′| ≥ 0, a contradiction. *On the line* 𝖻′ = 0 and ϕ(ζ_j) = a𝖺′+O(a²M^{17}L_1/r_1²)<0 at an unvisited tip, a contradiction. *Case (ii).* The proof in [B10] is valid word by word with (2.9): A−V would be ≤ e^{−M²/2} everywhere inside K⁰, which is impossible near the visited tip x_0. This proves I.
**II.** Now let R∈(a⁴,T^{1/10}] be the distance from ζ* to the nearest unvisited ζ_l. As in [B10, Prop. 6.1, (1a)], for |η| ≤ 2ϱ, ϱ = κ_5R,
 Ũ(ζ*+η) = Ũ(ζ*)+𝖺ξ+𝖻υ+½q_2(ξ²−υ²)+Err, |Err| ≤ q_2|η|²/8, cR^{−2} ≤ q_2 ≤ C/R.
From Ũ ≥ −C_0−1 at η = min(ϱ,q_2^{−1/2}) and Ũ(ζ*) ≤ e^{−a} we get 𝖺 ≥ −CR^{−1/2} ≥ −Ca^{−2}. The points ζ*+ξ_0±iϱ, ξ_0 = −a−Re ζ*∈[−a,0], lie on Re ζ = −a, where Ũ ≥ −2e^{−a}. Adding the two inequalities we get Ũ(ζ*) ≥ −2e^{−a}+𝖺|ξ_0|+(3/8)q_2ϱ²−q_2ξ_0² ≥ cκ_5²−C/a−2e^{−a}. For large a this contradicts (3.2). ∎

**From now on a and θ are fixed** (absolute constants).

## 5. Visibility: no unvisited tips in a large annulus

Consider a situation with σ ≠ ∅. Let u = U_*+C_0+1 = ℓ_*−v+C_0+1 and u⁺ = max(u,0). By Lemma 3.1, u ≥ 1 outside the discs 𝔻_l (l∈σ) and 𝔸_c (c free), and
 (5.1) Δu = 2π(Σ_{l∈σ}δ_{x_l}+Σ_{c free}δ_{a_c}−m·δ_{a_0}).
So u⁺ is subharmonic in ℂ∖{a_0}. Its Riesz measure μ⁺ there has the mass 1 in each 𝔻_l and in each 𝔸_c and no other mass. Let J_l(s) be the mean of u⁺ over |z−x_l| = s. For l∈σ the function u−log|z−x_l| is subharmonic near x_l, and its value at x_l is ≥ C_0+0.99−log δ_l by (3.1), (S1), Lemma 1.2(b). Hence
 (5.2) J_l(s) ≥ log(s/δ_l), if a_0∉D(x_l,s).

**Lemma 5.1 (growth).** There are absolute constants c_3, c_4, κ_3∈(0,1) such that for l∈σ and every s with a_0, a_c∉D(x_l,4s) (c free) one of the following holds: (i) u⁺ ≥ c_4J_l(s) on a circle |z−x_l| = s′ with 0.9s ≤ s′ ≤ 1.1s; (ii) J_l(4s) ≥ 4^{κ_3}J_l(s).
*Proof.* Let 𝒜 = {s/2<|z−x_l|<2s} and n_𝒜 = μ⁺(𝒜). In 𝒜 we have u⁺ = 𝖯−∫_𝒜G_𝒜(·,x)dμ⁺(x), where 𝖯 ≥ 0 is the harmonic function with the boundary values u⁺. As 𝖯 ≥ u⁺, its mean over |z−x_l| = s is ≥ J_l(s), so 𝖯 ≥ c·J_l(s) for 0.9s ≤ |z−x_l| ≤ 1.1s by Harnack. On |z−x_l| = s′ the integral is ≤ ∫_𝒜log(4s/|s′−|x−x_l||)dμ⁺(x); its mean over s′∈[0.9s,1.1s] is ≤ Cn_𝒜. So u⁺ ≥ cJ_l(s)−Cn_𝒜 on one of these circles. If n_𝒜 ≤ c_3J_l(s), we get (i). If not, then J_l(4s)−J_l(2s) = ∫_{2s}^{4s}μ⁺(D(x_l,t))dt/t ≥ c_3·log 2·J_l(s), and J_l is nondecreasing. This is (ii). ∎

**Definition.** Let ϖr_0/2 ≤ |z_b| ≤ R_∞, z_b∉⋃𝔸_c. The point z_b is a *base point* if u(z_b) ≤ C_4 := 4(C_0+2), if there is no unvisited tip in D(z_b,s_*r(z_b)), and if there is a point y′ with |log|y′/z_b|| ≤ 1, dist(y′,𝒯) ≤ s_*r(y′)/100, v(y′) ≥ y−M⁶ and without unvisited tips in D(y′,s_*r(y′)).

**Lemma 5.2.** Let y* be a maximum point of V on K and not an unvisited tip. Then y* is a base point (with y′ = y*).
*Proof.* u(y*) ≤ C_0+2 by (3.2), and v(y*) = ℓ_*(y*)−U_*(y*) ≥ y−1 by Lemma 1.2(c). Suppose that the unvisited tip x_1 next to y* has a distance d_1 < s_*r(y*). By Proposition 4.1, Koebe's theorem and (2.7), d_1 ≥ cT^{1/10}δ_1. By the choice of s_* no point a_c, a_0 lies in D(y*,10d_1). So u is harmonic and ≥ 1 in D(y*,0.9d_1), and u ≤ C in D(y*,d_1/2). We apply Lemma 3.2 to u⁺ with d = d_1/4, the point y∈𝒯 next to y*, and z_0 = x_1. The mean of u⁺ over {d<|z−x_1|<2d} is ≤ C. But by (5.2) it is ≥ log(d/δ_1) ≥ (1/10)log T−C. This is a contradiction for large M. (u⁺ ≤ e^{M²}: −v is at most N(3L+C)+|v(y*)| near E, by (2.5).) ∎

**Lemma 5.3 (good circles).** Let z_b be a base point and q := c_4L/16. For every l∈σ with |log|x_l/z_b|| ≤ 3𝔴+1 there is s_l∈[2δ_l,s_*r(x_l)/30] with u⁺ ≥ q on the circle |z−x_l| = s_l.
*Proof.* Let s_max = s_*r(x_l)/40 and s_min = δ_le^{L/16}. No a_c, a_0 lies in D(x_l,10s_max). For s∈[s_min,s_max] we have J_l(s) ≥ L/16, so c_4J_l(s) ≥ q. If the lemma is false, (ii) holds for all these s, and with (2.4)
 J_l(4s_max) ≥ (s_max/(16s_min))^{κ_3} ≥ exp(κ_3(L/2−L/16−Cp log p)) ≥ e^{κ_3L/4}.
Let ρ_H = |z_b|e^{5𝔴}, H = sup{v(z): |z| ≤ ρ_H, z∉⋃_{j∈σ}𝔻_j}, h = H−v. v is harmonic outside the unvisited tips. So by the maximum principle, Lemma 3.1 and Lemma 1.2(e), H ≤ y+2M⁵. Hence h ≥ 0 outside the 𝔻_j in D(0,ρ_H), and h(y′) ≤ 2M⁶. In D(x_l,10s_max) we have |u−h| = |ℓ_*+C_0+1−H| ≤ M⁶. So with d = 4s_max the mean of h⁺ over {d<|z−x_l|<2d} is ≥ e^{κ_3L/4}−M⁶. By Lemma 3.2 (y = z_0 = x_l) one of two points z^±, on the two sides of 𝒯 with |z^±−x_l| ≤ d and distances ≥ d/2 from 𝒯, satisfies h(z^±) ≥ e^{κ_3L/5}. Let y^±∈D(y′,s_*r/2) be points on the same two sides, with distances ≥ s_*r/8 from 𝒯. As h is harmonic in D(y′,0.9s_*r(y′)), h(y^±) ≤ CM⁶. All 𝔻_j lie in {e^{−1} ≤ |f| ≤ e}. So (2.10) gives e^{κ_3L/5} ≤ e^{Cp𝔴}·CM⁶. This is false, since L ≥ C_{10}p²𝔴², see (5.3) below. ∎

**The size of L.** For every given constant C_{10} (absolute in regime I) we have
 (5.3) L ≥ C_{10}p²𝔴², 𝔴 = C_w·log M,
if C_9, respectively M_1, is large. [L ≥ 3C_1M/√p, and M/(log M)² increases. In regime I, log M ≤ 3log p for M = C_9p^{5/2}(log p)², p ≥ p_1; so L ≥ (C_1C_9/3)p²(log M)² for all M ≥ C_9p^{5/2}(log p)².] The constant C_w is fixed before C_9.

**Proposition 5.4 (visibility).** If z_b is a base point, then all tips x_l with |log|x_l/z_b|| ≤ 𝔴 have been visited.
*Proof.* Suppose that l_1∈σ and |log|x_{l_1}/z_b|| ≤ 𝔴. We use the coordinate log z in the cylinder 𝒵 = ℝ×(ℝ/2πℤ); the height of z is log|z/z_b|. Brownian motion in ℂ∖{0} is, after a change of time, Brownian motion in 𝒵. Let 𝒜* = {|height|<3𝔴}.
*A large component.* Let Q_1 be the component of {z∈ℂ∖{a_0}: u(z)>q/2} that contains the circle |z−x_{l_1}| = s_{l_1} of Lemma 5.3. If Q_1 were bounded and a_0∉Q̄_1, then the maximum principle for the subharmonic function u⁺, which is q/2 on ∂Q_1, would give u⁺ ≤ q/2 in Q_1. So Q_1 is unbounded or a_0∈Q̄_1. Since |x_{l_1}−a_0| ≥ r_0/5, in both cases Q̄_1 contains a continuum 𝒦 whose diameter in 𝒵 is ≥ c and whose heights differ from log|x_{l_1}/z_b| by at most 1.
*The domain.* We have u(z_b) ≤ C_4<q/2, so z_b∉Q̄_1; and z_b∉D̄(x_l,s_l) for the l in Lemma 5.3, because |x_l−z_b| ≥ s_*r(z_b). Let O* be the component of 𝒜*∖(Q̄_1∪⋃D̄(x_l,s_l)) that contains z_b; the union is over all l∈σ with |log|x_l/z_b|| ≤ 3𝔴+1. Then O* meets no disc 𝔻_l, l∈σ. Let B be Brownian motion from z_b and τ its exit time from O*. By (5.1) the only masses of u⁺ in O* are the unit masses in the discs 𝔸_c, c free, and possibly −m at a_0. So
 (5.4) u(z_b) ≥ E[u⁺(B_τ)]−Σ_{c free, 𝔸_c∩𝒜*≠∅}G_{𝒜*₁}(z_b,a_c), 𝒜*₁ = {|height|<3𝔴+1}.
[Riesz' formula in O*, G_{O*} ≤ G_{𝒜*₁}, and ∫_{𝔸_c}G_{𝒜*₁}(z_b,·)dμ⁺ = G_{𝒜*₁}(z_b,a_c) for z_b∉𝔸_c, since u⁺ = u near ∂𝔸_c.]
*The gain.* On ∂O*∖∂𝒜* we have u⁺ ≥ q/2. The path leaves O* through this part if it hits 𝒦 before it leaves 𝒜*. In 𝒵 it reaches the height of 𝒦, which is at most 𝔴+1 in modulus, before it leaves 𝒜* with a probability ≥ ½; and then it hits the continuum 𝒦 before its height has changed by 10 with a probability ≥ c. So E[u⁺(B_τ)] ≥ c_7q with an absolute c_7>0.
*The cost.* G_{𝒜*₁}(z_b,x) ≤ 2𝔴+log⁺(1/dist_𝒵(z_b,x))+C. There are ≤ p(6𝔴/log X+3) ≤ Cp²𝔴 free sites in 𝒜*₁. At most Cp² of the points a_c have a distance ≤ 1 from z_b in 𝒵; for all but one of them this distance is ≥ p^{−3} by (Q1); and |z_b−a_c| ≥ ρ_c/2 for the last one, which gives a term ≤ Cp log p. So the sum in (5.4) is ≤ C(p²𝔴²+p²log p+p log p) ≤ C_8p²𝔴².
Hence C_4 ≥ u(z_b) ≥ c_7c_4L/16−C_8p²𝔴². This contradicts (5.3), if C_{10} is large. ∎

*Remark.* The geometry of K enters only in Lemma 5.3. The width 1/p of the channels costs a factor e^{Cp𝔴} there, but this factor is compared with e^{cL}. This is the reason why L ≥ Cp²𝔴² suffices. The term p²𝔴² is the growth of the levels over 𝔴/log X layers, compare Lemma 1.2(d).

## 6. The order of the second points

**Proposition 6.1.** In a situation let y* be a maximum point of V on K and not an unvisited tip. Then (a) there is a free site c*∈𝓛_λ∖S with |y*−c*| ≤ ρ_{c*}/4, and (b) there are no unvisited tips in the layers ≤ λ+2.
*Consequence.* After the time t there is again a situation: x_t is an unvisited tip, or the second point of a free site c* of the current layer; (S1) follows from (b); if the new first index is M−1, then σ = ∅ by (b) or by (S2). At t = 1 we have the state (0,∅). So **every Leja sequence of K whose first point is a tip consists, for t<n := N+pM, of all N tips and of one point y_c with |y_c−c| ≤ ρ_c/4 for every site c.**

*Proof.* Let y* lie in the layer λ+k*. Let c_1∈𝓛_λ be free with |ℓ_*(c_1)−y| ≤ 0.001. By (2.6), (2.4) there is z_1∈∂K with f(z_1) = −e^{−a} and |z_1−c_1| ≤ Cεr_λ. By (3.1), (3.2) and Lemma 1.2(b)
 (6.1) v(z_1) ≤ ℓ(z_1) ≤ y+0.003, v(y*) ≥ ℓ(y*)−e^{−a}, v(y*) ≥ ℓ_*(y*)−0.05 ≥ y−0.08.
*Step 0. If |v(y*)−v(z_1)| ≤ 0.001, then (a) holds.* We get ℓ(y*) ≤ y+0.004+e^{−a}, so ℓ_*(y*) ≤ y+0.05, and by Lemma 1.2(c) y*∈D(c*,R_{c*}) for a free site c*∈𝓛_{λ+k*}. There |ℓ−ℓ_*| ≤ 0.001, and with x = |y*−c*|/ρ_{c*} Lemma 1.2(a),(c) gives 7k*−0.001(3+k*)+½log(1+x²) ≤ 0.004+e^{−a}. So k* = 0 and x ≤ 1/4.
If σ = ∅, then v is constant, and we are done. Let σ ≠ ∅; so λ ≤ M−2.
*Step 1. The case |y*| ≥ ϖr_λ/2.* By Lemma 5.2 and Proposition 5.4 no unvisited tip has |log|x_l/y*|| ≤ 𝔴. Let H = sup{v(z): |z| ≤ |y*|e^{𝔴−1}, z∉⋃_{j∈σ}𝔻_j} and h = H−v. As in Lemma 5.3, H ≤ y+2M⁵, so h(y*) ≤ 3M⁵.
*(1a) There is no unvisited tip in D(0,|y*|e^{−𝔴}).* Suppose that there is one. If 𝓥 ≠ ∅, it lies in |z| ≥ r̂_λ by (S1). If 𝓥 = ∅, then λ = 0, and it lies in |z| ≥ ϖr_0/2, as all tips. So |y*| ≥ e^{𝔴}ϖr_λ/2. In the annulus {|x|<W}, x = log|z/y*|, W = 𝔴−1, h is harmonic and ≥ 0. Let J(x) be its mean over the circle of height x. J is an affine function, and it is nondecreasing because v is superharmonic in ℂ. The k-th Fourier coefficient of h on the circle of height x is ≤ J(x)/cosh(kt) for t<W−|x|: it is a combination of e^{kx}, e^{−kx}, and at the heights x±t it is ≤ J(x±t). Hence |h−J(x)| ≤ 5J(x)e^{−(W−|x|)} on this circle. For x = 0 we get J(0) ≤ 2h(y*), so J ≤ 4h(y*) ≤ 12M⁵ for |x|<W. For x = −𝔴/2 we get h ≤ J(0)+CM⁵e^{−𝔴/2} ≤ h(y*)+0.001 on |z| = ρ_2 := |y*|e^{−𝔴/2}, if C_w is large. So there
 v ≥ v(y*)−0.001 ≥ ℓ_*(y*)−0.06, and v ≤ ℓ_*+C_0 outside the discs 𝔸_c (Lemma 3.1).
Now ρ_2 ≥ e^{𝔴/2}ϖr_λ/2 ≥ r_λ. Let k_2 ≥ 0 be the smallest integer with ρ_2 ≤ r̂_{λ+k_2}. Then k_2 ≤ k*−𝔴/(4log X), also if y* lies in the layer M, because log R_∞ ≤ 𝔴/10. By Lemma 1.2(d),(e)
 (𝔞/2)(k*²−k_2²) ≤ 𝔢(2+k*+k_2)+C_0+0.06 ≤ 5𝔢k*, but the left side is ≥ (𝔞/2)k*·𝔴/(4log X) = p𝔴k*/8.
Since 𝔢 = Cp log p and 𝔴 = C_w·log M ≥ C_w·log p, this is a contradiction if C_w is large.
*(1b)* So v is harmonic in D(0,|y*|e^{𝔴−1}), and h ≥ 0 there. By Harnack's inequality |v(z)−v(y*)| ≤ Ce^{−𝔴/2}h(y*) ≤ 0.001 for |z| ≤ |y*|e^{𝔴/2−1}. The point z_1 belongs to this disc, because |z_1| ≤ 2r_λ ≤ 400p|y*|. So Step 0 gives (a). As e^{𝔴}|y*| ≥ r̂_{λ+3}, we also have (b).
*Step 2. The case |y*|<ϖr_λ/2 is impossible.* Since |y*| ≥ ϖr_0/2, we have λ ≥ 1 and 𝓥 ≠ ∅, so all unvisited tips lie in |z| ≥ r̂_λ, and all a_c, c free, in |z|>r_λ. By Lemma 1.2(c) ℓ_*(y*) ≥ y+G/4. By (5.1) u is superharmonic in D(0,r_λ), and u ≥ 1 there. Let ρ_3 = r_λ/e. By Harnack for the Poisson kernel 2(C_0+2) ≥ 2u(y*) ≥ (mean of u over |z| = ρ_3). So there is z_b with |z_b| = ρ_3 and u(z_b) ≤ C_4. Let y′ be a tip with |log|y′/z_b|| ≤ 1, |y′| ≤ r_λ/2. With H, h as in Step 1 (radius r_λ), h ≥ 0 is harmonic in D(0,r_λ), h(y*) ≤ 3M⁵, so h(y′) ≤ CM⁵ and v(y′) ≥ y−M⁶. Hence z_b is a base point. By Proposition 5.4 there is no unvisited tip in D(0,ρ_3e^{𝔴}). As in (1b), |v(y*)−v(z_1)| ≤ 0.001. So v(z_1) ≥ ℓ_*(y*)−0.06 ≥ y+G/4−0.06, a contradiction to (6.1). ∎

## 7. The one-step theorem

**Theorem 7.1.** Let K be a set of Section 2 in regime I or II, n = N+pM. For *every* tip x_0, every Leja sequence of K with the first point x_0 satisfies
 (7.1) min_{k<n}|w_n′(x_k)| ≤ exp(−2M+3L+G+1)·‖w_n‖_K, and L ≤ log n ≤ L+1.
*Proof.* By Proposition 6.1, near K and with a constant γ, log|w_n| = γ+log|f−1|−ℓ_1, ℓ_1(z) = G−m·log|1−z/a_0|+Σ_{c∈𝓢}log|(z−a_c)/(z−y_c)|. By (2.6) there is a tip x_k with |x_k| ≤ 2ϖr_0. There |1−x_k/a_0| ≤ 2, and the last sum is ≥ −0.04 (proof of Lemma 1.2(b), all sites filled). So ℓ_1(x_k) ≥ G−m−0.04 ≥ 0, and |w_n′(x_k)| = e^{γ−ℓ_1(x_k)}/δ_k ≤ e^γN³ by (2.5). By (2.6) there is also a point z∈∂K with f(z) = −e^{−a} and |z+e^{iϖ}| ≤ Cε. All sites have a distance ≥ 1/p from it, so the last sum is ≤ 1 there; |1−z/a_0| ≥ X^M; and log|f−1|>0. So ℓ_1(z) ≤ G−mM·log X+1 = G−2M+1 and ‖w_n‖_K ≥ e^{γ+2M−G−1}. This is the first claim. The second one holds since N ≤ n ≤ 2N. ∎

**Corollary 7.2.** (I) There is an absolute constant c_9>0 with the following property. Let K̃ and ρ_0∈(0,1] be given. Then for all even p ≥ p_2(K̃,ρ_0) and M = ⌈C_9p^{5/2}(log p)²⌉ the right side of (7.1) is ≤ ½ρ_0·exp(−2c_9(log n)^{5/4}(log log n)^{−1/2})·‖w_n‖_K.
(II) There are absolute constants C_11, p_0 with the following property. Let A ≥ 1, and let p be the smallest even integer ≥ max(p_0,C_11A²). Let K̃ and ρ_0∈(0,1] be given. Then for G large and all M ≥ M_2 the right side of (7.1) is ≤ ½ρ_0·n^{−A−1}·‖w_n‖_K.
*Proof.* (I) By (2.2) 3C_1M/√p ≤ L ≤ 3C_1M/√p+Cp log p+C log M ≤ 4C_1M/√p for large p. So 3L+G+1 ≤ M/2, and the factor in (7.1) is ≤ e^{−3M/2}. Moreover p² ≤ L ≤ log n ≤ Cp²(log p)², so log log n ≥ 2log p and
 (log n)^{5/4}(log log n)^{−1/2} ≤ C(p²(log p)²)^{5/4}(log p)^{−1/2} = Cp^{5/2}(log p)² ≤ CM.
With c_9 = 1/(2C) the claim follows, since e^{−M/2} ≤ ρ_0/2 for large p.
(II) By (2.2) L ≤ 3C_1M/√p+C log M. If √p ≥ 12C_1(A+4), then (A+4)L ≤ M/4+C log M, and −2M+3L+G+1 ≤ −(A+1)(L+1)−M for large M. ∎

*The numbers n in (7.1) tend to ∞ with p (regime I), respectively with M (regime II).*

## 8. First points and the limit. Proof of B14 Claim 1

**Lemma 8.1 (touching points).** Let K be a set of Section 2 (M large) and let 𝖣 ⊃ K be a closed disc or a closed half-plane. Then every point of K∩∂𝖣 is a tip.
*Proof.* Let x∈K∩∂𝖣. Then x = ψ(ζ_x)∈∂K, ζ_x∈∂𝖪, and 𝖣 lies in a half-plane {Re((z−x)n̄) ≤ 0}, |n| = 1. By (2.4) and Koebe's theorem ψ(ζ) = x+ψ′(ζ_x)(ζ−ζ_x)+O(|ψ′(ζ_x)||ζ−ζ_x|²/T) for |ζ−ζ_x| ≤ R′ := T^{1/4}. So there are n_1, n_2 with n_1²+n_2² = 1 and
 n_1Re(ζ−ζ_x)+n_2Im(ζ−ζ_x) ≤ C|ζ−ζ_x|²/T for all ζ∈𝖪 with |ζ−ζ_x| ≤ R′.
ζ = ζ_x−R′/2 gives n_1 ≥ −CR′/T. The points −a+i(Im ζ_x±R′/2) give |n_2| ≤ 3a/R′. So n_1 ≥ ½. Suppose that ζ_x is not a tip. If ζ_x∈ζ_j+𝖳 and s = −Re ζ_x>0, the point ζ = ζ_j gives s/2−(3a/R′)θs ≤ Cs²/T, which is false. If ζ_x is not on a tooth, then Re ζ_x = −a, and a tip ζ_j with |Im(ζ_j−ζ_x)| ≤ π gives a/2−3aπ/R′ ≤ C(a+π)²/T, which is false. ∎

**Lemma 8.2 (stability).** Let K be (similar to) a set of Section 2, 𝓣 the finite set of its tips, ϰ>0, τ′>0, and suppose that for every x_0∈𝓣 every Leja sequence of K with the first point x_0 satisfies min_{k<n}|w_n′(x_k)| ≤ ϰ‖w_n‖_K. Then there are τ∈(0,τ′) and ϵ>0 such that, with U = {z: dist(z,𝓣)<τ}, for every compact K̂ with a Hausdorff distance ≤ ϵ from K:
(a) every Leja sequence of K̂ whose first point lies in U satisfies min_{k<n}|ŵ_n′(x̂_k)| ≤ 2ϰ‖ŵ_n‖_{K̂}; (b) 𝓕(K̂) ⊂ U; (c) every disc D(t,τ), t∈𝓣, contains a point of the boundary of the unbounded component of ℂ∖K̂.
*Proof.* (a) is [B10, Lemma 8.1], applied to the finitely many tips; this fixes τ. (b) Otherwise there are K̂_i → K and x̂_i∈𝓕(K̂_i)∖U. The discs with centres R_i and radii |x̂_i−R_i| ≥ ½diam K̂_i contain K̂_i. For a subsequence x̂_i → x∈K∖U, and the discs converge to a closed disc or half-plane 𝖣 ⊃ K with x∈∂𝖣. This contradicts Lemma 8.1. (c) ℂ∖K is connected and t∈∂K. So there is a point z_t∉K, |z_t−t|<τ/2, and a path from z_t to ∞ that has a positive distance from K. For small ϵ it does not meet K̂, and K̂ has a point in D(t,τ/2). The segment between this point and z_t contains the boundary point. ∎

**Proposition 8.3 (one step).** Let K′ be a closed disc or (similar to) a set of Section 2, and ϵ′>0. In regime I there are arbitrarily large p, in regime II (p given by Corollary 7.2(II)) arbitrarily large M, and a set K″, similar to a set K of Section 2 with these parameters, such that: (a) the Hausdorff distance of K′ and K″ is ≤ ϵ′, and every point of ∂K″ has a distance ≤ ϵ′ from a tip of K″; (b) with n = n(K″) = N+pM ≥ 1/ϵ′, for every tip x_0 of K″ every Leja sequence of K″ with the first point x_0 satisfies min_{k<n}|w_n′(x_k)| ≤ ½ϰ_n‖w_n‖, where ϰ_n = exp(−2c_9(log n)^{5/4}(log log n)^{−1/2}) in regime I, ϰ_n = n^{−A−1} in regime II.
*Proof.* We round the corners of K′ inside discs of a small radius τ_1 about them and get a closed Jordan domain K′_1 with C^∞ boundary. Let z_*∈∂K′_1 lie outside these discs, e the outer unit normal at z_*, and z = (z′−z_*−3ρ_0e)/(ρ_0e). If ρ_0 ≤ ϵ′/40 is small, K′_1 is in the coordinate z a set K̃ as in Section 0. With this K̃ we take K as in Section 2, and K″ is K in the coordinate z′. As E∖K̃ ⊂ D(0,4) and K ⊂ 𝓝, (a) follows from (2.6). The quotient in (7.1) is multiplied by 1/ρ_0 in the coordinate z′. So (b) follows from Corollary 7.2. ∎

**Proof of B14 Claim 1.** Let K_1 be the closed unit disc. Given K_j, let K_{j+1} be the set K″ of Proposition 8.3 (regime I) for K′ = K_j, ϵ′ = ϵ_{j+1}, and n_{j+1} = n(K_{j+1}). Here ϵ_2 = ½ and, for j ≥ 2, ϵ_{j+1} ≤ min(2^{−j},ϵ_j/2) is so small that Lemma 8.2 holds for K_j, n_j, ϰ = ½ϰ_{n_j}, τ′ = 2^{−j} with ϵ = 2ϵ_{j+1}. Let 𝓣_j be the set of tips of K_j, and τ_j, U_j the number and the set in Lemma 8.2. The K_j converge to a continuum K_∞; its distance from K_j is ≤ Σ_{i>j}ϵ_i ≤ 2ϵ_{j+1}. Let K be the union of K_∞ and the bounded components of ℂ∖K_∞. K is a continuum with connected complement, ∂K ⊂ K_∞ is the boundary of the unbounded component, and ‖P‖_K = ‖P‖_{K_∞} for polynomials P. Let
 S = ∂K ∩ ⋂_{J≥2}⋃_{j≥J}U_j.
(i) *𝓕(K) ⊂ S.* If x∈𝓕(K), then x∈∂K ⊂ K_∞, so x∈𝓕(K_∞), and x∈U_j for all j ≥ 2 by Lemma 8.2(b).
(ii) *S is a dense G_δ in ∂K.* The sets ∂K∩⋃_{j≥J}U_j are relatively open. Let x∈∂K, r>0. There is z_r in the unbounded component of ℂ∖K_∞ with |z_r−x|<r. For large j we have z_r∉K_j, and K_j has a point in D(x,r). So ∂K_j has a point in D(x,r), and there is t∈𝓣_j with |t−x|<r+ϵ_j. By Lemma 8.2(c) D(t,τ_j) contains a point of ∂K. So these open sets are dense, and Baire's theorem gives the claim.
(iii) *The estimate.* Let x_0∈S and let (x_t) be a Leja sequence of K. For t ≥ 1 we have x_t∈∂K ⊂ K_∞, by the maximum principle. So (x_t) is a Leja sequence of K_∞. We have x_0∈U_j for infinitely many j, and for these j Lemma 8.2(a) gives min_{k<n_j}|w_{n_j}′(x_k)| ≤ ϰ_{n_j}‖w_{n_j}‖_K ≤ exp(−c_9(log n_j)^{5/4}(log log n_j)^{−1/2})‖w_{n_j}‖_K. Also n_j ≥ 1/ϵ_j → ∞.
If |x_0| = max_K|z|, then x_0∈𝓕(K) (take R_0 = 0), so x_0∈S. ∎

## 9. Quasicircle constants. Proof of B15 and of B14 Claim 2

For a Jordan curve J let 𝖳(J) be the least C_b such that any two points a_1, a_2∈J are the end points of a subarc of J with a diameter ≤ C_b|a_1−a_2|.

**Lemma 9.1 (one step).** There is an absolute constant C_12 with the following property. Let K′ be as in Proposition 8.3 and κ>0. If in the proof of Proposition 8.3 first τ_1, then ρ_0 is small enough, and then M large enough, then 𝖳(∂K″) ≤ max(𝖳(∂K′)+κ, C_12p).
*Proof.* Let C′ = 𝖳(∂K′). *Far pairs.* There is a homeomorphism Θ: ∂K′ → ∂K″ with |Θ(b)−b| ≤ 2τ_1: the rounding, the comb (which lies in D(z_*,8ρ_0)) and the teeth move the points by less. If a_i = Θ(b_i) and |a_1−a_2| ≥ 8C′τ_1/κ, then a subarc between a_1, a_2 has a diameter ≤ C′|b_1−b_2|+4τ_1 ≤ C′|a_1−a_2|+8C′τ_1 ≤ (C′+κ)|a_1−a_2|.
*Near pairs*, |a_1−a_2|<8C′τ_1/κ. ∂K′ consists of finitely many arcs that are analytic up to their end points, with interior angles 2arctan θ and 3π/2−arctan θ. So there is τ_0>0 such that for every b∈∂K′ the set ∂K′∩D(b,τ_0) is one arc, whose directions differ by ≤ 1/1000 from those of a line or of one of these two angles. Let z_* have a distance >τ_0 from the corners, and 200C′τ_1/κ ≤ τ_0. Then a_1 and a_2 lie on a part of ∂K″ that arises from such an arc. We use the coordinate z of Section 0, in which ∂K̃ is almost straight in D(0,τ_0/(2ρ_0)). Since ρ_0 ≪ τ_1, the constant c_E in (1.1) is absolute also in regime II.
*(1) The curve ∂E.* Let b_1, b_2∈∂E lie on such a part, |b_1| ≥ |b_2|. If |b_1−b_2| ≤ c_Er(b_1)/p, both lie on a graph by (1.1), and the ratio is ≤ 2. Near a rounded corner of K̃, and on ∂K̃ on one side of the comb, the ratio is ≤ C, because we round with one fixed smooth curve for each of the two angles. Let b_1, b_2 lie on the comb (not on ∂K̃). On each of the two sides arg z>0, arg z<0 we run along ∂E from the core outwards: along the spine, around A_0, along the spine, around A_1, and so on. If z comes after z̃, then |z̃| ≤ 1.1|z|. So one of the subarcs between b_1 and b_2 (if they lie on different sides: the one through the core) lies in D̄(0,1.1|b_1|). As |b_1| ≤ 4r(b_1), its diameter is ≤ 9r(b_1) ≤ (9p/c_E)|b_1−b_2|. Finally let b_1∈∂K̃, and let b_2 lie on the comb or on ∂K̃ on the other side of the comb, and let D_0 = 1+|b_1+3|+|b_2+3|. The thickness of the spine at −3 is ≥ 6ϖ·0.9 ≥ 1/(20p). So the subarc that contains (a part of) the boundary of the comb has a diameter ≤ CD_0 ≤ Cp|b_1−b_2|, or b_1, b_2 lie on the same side near the rounded right angle at −3, where the ratio is ≤ C.
*(2) The teeth.* Let a_i = ψ(ζ_i)∈∂K, d = |a_1−a_2|, t_i = ψ(i·Im ζ_i)∈𝒯. If d ≤ c_5r(a_1)/2, we use (2.7). If |ζ_1−ζ_2| ≤ T^{1/4}, ψ is almost affine, and the ratio is ≤ 2𝖳(∂𝖪), an absolute constant. If |ζ_1−ζ_2|>T^{1/4}, the subarc of 𝒯 between t_1 and t_2 is a graph with slope ≤ 1/100, its diameter is ≤ 1.1|t_1−t_2|, the points |a_i−t_i| and the teeth on it have a size ≤ Cδ ≤ CT^{−1/4}|t_1−t_2|; so the ratio is ≤ 2. If d>c_5r(a_1)/2 (and r(a_1) ≥ r(a_2)), we use a homeomorphism ∂E → ∂K that moves e by ≤ Cεr(e) (along the normals of ∂E to 𝒯, then along ψ). As ε ≪ c_5/p, the bound in (1) changes at most by a factor 2. ∎

**Lemma 9.2 (limit).** Let K_j be closed Jordan domains with 𝖳(∂K_j) ≤ C_b that converge in the Hausdorff metric to a compact set K_∞ with diam K_∞>0. Then K_∞ is a closed Jordan domain and 𝖳(∂K_∞) ≤ C_b.
*Proof.* By Ahlfors' theorem K_j = F_j(closed unit disc 𝔻̄) with K_0-quasiconformal maps F_j of the sphere, K_0 = K_0(C_b). Composing with Möbius maps of 𝔻̄ we may assume that F_j(1), F_j(i), F_j(−1) have mutual distances ≥ ½diam K_j. Such maps form a normal family, and the limits are homeomorphisms of the sphere. So F_j → F uniformly for a subsequence, K_∞ = F(𝔻̄), ∂K_∞ = F(𝕋). For a_i = F(ω_i) one of the two arcs I of 𝕋 between ω_1 and ω_2 satisfies diam F_j(I) ≤ C_b|F_j(ω_1)−F_j(ω_2)| for infinitely many j. We let j → ∞. ∎

**Proof of the claim of B15.** Let A ≥ 1 and let p be the number in Corollary 7.2(II); p ≤ CA². We repeat the construction in the proof of B14 Claim 1 with regime II and this fixed p, with ϰ_n = n^{−A−1}. In each step we also apply Lemma 9.1 with κ = 2^{−j}. The unit circle has 𝖳 = 1. So 𝖳(∂K_j) ≤ C_12p+1 for all j. By Lemma 9.2 K_∞ is a closed quasidisc with 𝖳(∂K_∞) ≤ C_12p+1 ≤ C_16A² =: C(A), C_16 absolute. ℂ∖K_∞ is connected, so K = K_∞. The parts (i), (ii), (iii) of the proof in Section 8 do not depend on the regime. So S ⊃ 𝓕(K) is a dense G_δ in ∂K, and for x_0∈S every Leja sequence of K which starts at x_0 satisfies min_{k<n}|w_n′(x_k)| ≤ n^{−A−1}‖w_n‖_K for infinitely many n = n_j. If |x_0| = max_K|z|, then x_0∈𝓕(K) ⊂ S. ∎

**Proof of B14 Claim 2.** The set K just constructed is a continuum with connected complement. Let a_1, a_2∈K. If [a_1,a_2] ⊂ K, we take E = [a_1,a_2]. If not, let a_1′ be the first and a_2′ the last point of [a_1,a_2] in ∂K. Then [a_1,a_1′]∪[a_2′,a_2] ⊂ K, and with a subarc of ∂K between a_1′ and a_2′ we get a continuum in K that contains a_1, a_2 and has a diameter ≤ (𝖳(∂K)+1)|a_1−a_2| ≤ (C_16+1)A²|a_1−a_2|. So the claim holds with c = 1/(C_16+1). ∎

## 10. Points that decide the validity (for a checker)
1. *Lemma 5.3 and Proposition 5.4* are new compared with [B10]. The function u has positive masses at the free charges; they cost p²𝔴². The component Q_1 cannot be compact in ℂ∖{a_0}. The case without good circles is excluded by Harnack with the constant e^{Cp𝔴}.
2. *Proposition 4.1:* a maximum point on the slanted side of a tooth is excluded. θ_1(a) comes from a compactness argument and is not explicit.
3. *Order of the constants in regime I:* B, a, θ, C_G, C_s, C_w, C_10, C_9 (absolute); K̃, ρ_0; p; M. In regime II: B, a, θ; A, p; K̃, ρ_0; G; C_s, C_w, C_10; M.
4. *Lemmas 8.1, 8.2:* they give 𝓕(K) ⊂ S for the limit set, although 𝓕(K) is not known explicitly.
5. *Lemma 9.1:* the constant of the curve does not accumulate in the iteration, because each step changes the curve only on a scale on which it is a line or one of two fixed angles.
6. *Quoted from [B10] without a new proof:* Claims 3, 4 in the form of its Section 2 (used in (E1)), the two cases of (E3), Lemma 4.2, the Faber polynomials (Lemma 3.1), Lemma 8.1. The positivity in Claim 4 there uses a few constants computed in floating point arithmetic, not certified by interval arithmetic. This is inherited here.

## 11. Checks made and not made
*Attempts to refute.*
- Upper bounds: continua are uniformly perfect, and there |w_n′(x_k)| ≥ exp(−C log³n·loglog n)‖w_n‖_K (my report on B7). So the rate in B14 Claim 1 is not excluded.
- Exactness for wedge teeth (grid computations): on the disc (7 runs, N = 31–128, a = 3–6, θ = 0.02–0.6) and on ellipses (20 runs, N = 60–150, a = 4–6, θ = 0.02–0.1, four first tips each) the first N Leja points are exactly the tips. On an ellipse with a = 0.3 and 0.5 another point is taken; so the teeth must be long.
- Lemma 1.1: the sum is ≤ 0.52(p/B)log p for B = 20, 60 and p = 100–6400.
- Lemma 1.2(c), for (p,B) = (36,12), (64,24), (144,24), (256,32), 250 random states each, G = 90: the smallest value of ℓ_*−y found on E outside the wells is 64.9; G/4 = 22.5 is needed. At the free sites the gain per layer was only about log(B/2)−2 there, not 7. This is expected: (Q3) needs B_0 of the size e^{10}, so (a) cannot be tested with small B.
*Reading.* I re-read Sections 0–9 once, line by line, with the aim to find an error. Corrected while writing or then: (2.10) (discs 𝔻_l outside K), the bound for ∇β in (2.7), powers of M in Section 5. I know of no gap. There is no other reader yet.
*Not done.* No numerical test of Sections 5 and 6 or of the complete process (the sets are far too large); no interval arithmetic. Not examined: whether 5/4 is optimal, novelty, the constructor's text.

Finished: Wednesday 30 December 2026, 04:39 PM PT.
