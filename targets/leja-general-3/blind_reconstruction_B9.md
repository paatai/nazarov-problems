Curated by Paata Ivanisvili

# N162, part B9: blind reconstruction of Claims 1 and 2

Started: Wednesday 30 December 2026, 12:30 PM PT. Input: `blind_inputs/n162_B9_blind_statements.md` (md5 e9d5f9d7..., confirmed).

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Claim 1 (closed Jordan domains with analytic boundary, finite sequences) | PROVED, with τ_0 = e^{−6} (the proof gives e^{−5.7}) – Sections 1–6 | 1 |
| Claim 2 (one continuum, one infinite sequence) | PROVED, with τ_0 = e^{−6}; slightly stronger: Λ_n ≥ n^A/diam K – Section 7 | 1 |

No level 2 request was made.

## Material used
- The statements file. Its remark that τ_0 = e^{−6} is possible was a hint for the size of the constant.
- The paper `paper/leja-superpolynomial-uniformly-perfect/main.tex` (the totally disconnected example), read in full. I take from it: the layers with a common gap, the lemmas (Q1)–(Q3) (quoted), and the scheme "growth – far sites – exhaustion – almost constant" for the order of the second points. Its Section on open questions says why the construction does not apply directly to connected sets.
- Not opened: `EX/targets/leja-general-3`, all other `n162_B8*`, `n162_B9*` files (I saw some of their names in directory listings), the sheet of N162. I also do not open the repository copy `targets/leja-general-3`, because it may contain the same files.
- From my earlier tasks on this target (blind reconstruction A on 29 December, B7 on 30 December) I know the upper bounds and their proofs (descent with Brownian motion, Harnack at separated nodes).

## Working notes (history only; the proofs are Sections 1–7)
Some ideas in these notes were changed later. In particular the bound log 24 in (M4) is not used.

### Step notes (saved 12:58 PM PT)
(M1) For a finite set Z of slots on the boundary of K, w_n = product over Z, let s_i be the spacing at the slot i and suppose |w_n| <= C e^{-b} on K and |w_n'(x_i)| >= c e^{-b(x_i)}/s_i with a superharmonic function b. For a set sigma of remaining slots put V = sum_{sigma} log 1/|z-x_i| - b. The maximum principle outside the discs D(x_i,s_i) and Harnack's inequality at the best disc give max_K log|w_t| <= max_{i in sigma} log|w_t(x_i)| + C. So the connectedness of K is no obstacle for a greedy order on slots; what has to be controlled is the behaviour at infinity (total mass of b) and the end of the process.
(M2) A place where |w_t| is lower by e^{-h} than the maximum needs at least about e^h slots there. So wells of a depth that does not depend on the number M of layers cost only a constant factor.

### Step notes (saved 01:04 PM PT): plan for Claims 1 and 2
(M3) **Building block (idea complete, proof to be written).** E a continuum with connected complement, beta harmonic in {g_E < eta}, chi = exp(-(beta+i beta*)). Q = normalized Fekete polynomial of E of degree N, with |Q| <= |chi|/2 on E and |Q| very large on {g_E = eta/2}. Then w = Q - L (L interpolates chi at the zeros of Q) has the form w = chi (f-1) near E, f = (1+small) Q/chi. K := {|f| <= 1} is connected (every component of {|f|<1} contains a zero of Q, and these lie in E), and it is a closed Jordan domain with analytic boundary. All N zeros of w lie on the boundary of K (f = 1), and |w| <= 2 exp(-beta) on K. Also {|f| < 1/2} is connected, so log f is univalent on discs of radius log 2 around the zeros of w: local geometry with absolute constants (Koebe).
(M4) **Sites.** Second points at points of the boundary with f = -1 near the sites c. No trees of clusters and no short leaves are needed: on the arc of a layer the potential is lower than at the lowest free site by at most log 24 (Lemma "sep" of the paper and |P| <= 2b^p on the arc).
(M5) **Order.** Greedy order on the finite set (zeros of w and sites), not on K. Then show (a) the order of the visits of the sites as in the paper, (b) log|w_t| <= log|w_t(x_t)| + C on all of K, C absolute. For (b): near unvisited zeros by the maximum principle and Harnack, elsewhere the potential of the unvisited zeros is almost constant on circles, and the free sites of the same layer give the bound.
(M6) **Claim 2** by iteration: the analysis at a time t uses only the greedy rule at the time t, so the first points may be prescribed. Limit of the domains in the Hausdorff metric, then fill the holes.

### Step notes (saved 01:11 PM PT): the design
(M7) **Set.** Comb E = spine on the negative real axis together with the arcs A_l = {r_l e^{it}: alpha <= t <= 2 pi - alpha}, alpha = 2/sqrt(p), r_l = X^{l-M}, X = 1+B/p. All arcs have the gap around the positive axis (corridor). For Claim 2 a scaled copy of the previous domain is attached at the end of the spine. The harmonic measure in the depth of the channels costs only a factor that depends on p, not on M.
(M8) **Potential.** beta(z) = G + sum over the sites c of log|1 - z/a_c| - m log|1 - z/a_0|, m = 2/log X, with charges a_c off E at a distance rho_c from c (very small compared with the spacing) and a_0 = r_0/2. The number rho_c is tuned so that c has exactly the level needed for the wave; all other points of E lie higher by about G, G = G(p) large. A filled site leaves only a dipole (a_c, y_c), which is harmless.
(M9) **Order.** Greedy among the zeros of w; a site is taken only if its value exceeds the values of all unvisited zeros by a fixed absolute amount. In the coordinate log f the zeros of w have distance 2 pi, and the maximum principle with Harnack in discs of radius pi gives sup_K log|w_t| <= max over unvisited zeros + 2 (if no site interferes).
(M10) An unvisited zero in a region with n of N_d zeros unvisited makes the potential between the zeros lower by log(N_d/n), and off E lower by at least c n. So sites are not taken before the neighbourhood is exhausted. This replaces "short leaves" and isolated clusters.

### Step notes (saved 01:17 PM PT): final form of the rule, constants
(M11) The second point of a site c is not fixed in advance: it is the maximum point of |w_t| on the part of the boundary of K in a small disc about c (the "well"). So in the wells of the free sites the maximum is known directly.
(M12) Let A_z = max of log|w_t| over the unvisited zeros, A_s = max over the wells of the free sites. Rule: take a site if A_s >= A_z + 3, otherwise a zero. The function g = (potential of unvisited zeros) - (level function with the charges a_c of the free sites) is subharmonic off the unvisited zeros and the points a_c. Harnack in discs of radius pi in the coordinate log f gives g <= A_z + 0.86 there, and the Green function of a half plane gives g <= A_s + log 5 + small near a_c. Result: sup_K log|w_t| <= max(A_z + 2, A_s + log 10) + small <= log|w_t(x_t)| + 5.4. So tau_0 = e^{-6} should be possible.
(M13) Order of the sites: as in the paper (growth, exhaustion, flatness), with one new lemma: a subharmonic h >= 0 that is harmonic off a thin neighbourhood of E has circular means bounded by C(p) times its values off E. (Circles around the centre must cross the spine.)
Status: all steps are clear to me; now the complete text.

# Proofs

## 1. The building block

**Notation.** E is a continuum with connected complement, g = g_E the Green function of Ĉ∖E with pole ∞ (g = 0 on E), c_E = cap E, E_s = {g < s}, Γ_s = {g = s}. φ: {|ω|>1} → Ĉ∖E is the conformal map with φ(∞) = ∞, so g(φ(ω)) = log|ω|. D(z,r) is the open disc.

**Classical facts.** (F1) c_E g(z)² ≤ dist(z,E). [For e∈E the function u ↦ c_E/(φ(1/u)−e) is univalent in |u|<1 and has the form u+…, up to a rotation. By the growth theorem it is ≤ |u|/(1−|u|)² in modulus. With |u| = e^{−g} this gives |z−e| ≥ 4c_E sinh²(g/2).] (F2) diam E ≤ 4c_E. (F3) c_E(1−ρ^{−2}) ≤ |φ′(ω)| ≤ c_E/(1−ρ^{−2}), ρ = |ω|.

**Lemma 1.** There is an absolute constant C_0 with the following property. Let 0<η≤1, let β be harmonic in E_η with |β| ≤ B, B ≥ 1, let χ = e^{−(β+iβ*)} (E_η is simply connected), and let N ≥ (C_0B/η)³ be an integer. Then there are a polynomial w of degree N and an analytic function f in a neighbourhood of the closure of E_{η/2} such that, with T := N^{1/3},
(a) w = χ·(f−1) in E_{η/2}; |f| < e^{−4} on E; |f| > e^T on Γ_{η/2}; and g < N^{−1/3} on {z∈E_{η/2}: |f| ≤ e^T};
(b) K := {z∈E_{η/2} : |f(z)| ≤ 1} is a closed Jordan domain with analytic boundary, and E ⊂ int K;
(c) there is an analytic function ψ in {−4<Re ζ<T} with f(ψ(ζ)) = e^ζ, whose image is {e^{−4}<|f|<e^T}, and ψ(ζ)=ψ(ζ′) if and only if ζ−ζ′ ∈ 2πiNℤ;
(d) the zeros of w are the N different points x_l = ψ(2πil), l = 1,…,N. They lie on ∂K, and |w′(x_l)| = e^{−β(x_l)}/δ_l with δ_l := |ψ′(2πil)|.

*Proof.* *Step 1 (Fekete polynomial).* Let z_1,…,z_N∈E maximize V = ∏_{i<l}|z_i−z_l| and F = ∏(z−z_l). For z∈E and every k we have ∏_{l≠k}|z−z_l| ≤ |F′(z_k)|, so |F(z)| ≤ diam(E)·min_k|F′(z_k)| ≤ 4c_E V^{2/N}. Let r = c_E/N², let μ_l be the normalized length on |z−z_l| = r and μ = N^{−1}Σμ_l. By (F1) the support of μ lies in {g ≤ 1/N}, a set of capacity c_Ee^{1/N}. So the energy of μ is ≥ −log c_E − 1/N. On the other hand N²·energy ≤ N log(1/r) + Σ_{i≠l}log(1/|z_i−z_l|), because log 1/|·| is superharmonic. Hence V^{2/N} ≤ eN²c_E^{N−1} and
 (1.1) |F| ≤ 4eN²c_E^N on E.
The function log(4eN²c_E^N)+Ng−log|F| is harmonic in Ĉ∖E, nonnegative by (1.1), and equal to log(4eN²) at ∞. Harnack's inequality in the disc |u| = e^{−g}<1 gives, since coth(g/2) ≤ 1+2/g,
 (1.2) log|F| ≥ N log c_E + Ng − (2/g)log(4eN²) in ℂ∖E.
Let Q = e^{−B−5}F/(4eN²c_E^N). Then |Q| ≤ e^{−5}|χ| on E, and for η/2 ≤ g < η
 (1.3) log|Q| ≥ Ng − (5/η)log(4eN²) − B − 5 ≥ N(g−η/4) + 2B + 15, if Nη/4 ≥ (5/η)log(4eN²)+3B+20.
The last condition holds if C_0 is large.

*Step 2 (interpolation).* Let Γ = Γ_{3η/4}, J(z) = (2πi)^{−1}∮_Γ χ(ξ)/(Q(ξ)(ξ−z)) dξ and
 L(z) = (2πi)^{−1}∮_Γ (χ(ξ)/Q(ξ))·(Q(ξ)−Q(z))/(ξ−z) dξ, w = Q − L.
L is a polynomial of degree < N, so deg w = N. By Cauchy's formula L = χ − QJ inside Γ. Hence w = χ(f−1) with f = (1+J)Q/χ inside Γ. By (F3) the length of Γ is ≤ 40c_E/η, and by (F3) and Koebe's theorem the distance of Γ from E_{η/2} is ≥ c_Eη²/21. By (1.3) |χ/Q| ≤ e^{−Nη/2−B−15} on Γ. So |J| ≤ 134η^{−3}e^{−Nη/2−B−15} ≤ e^{−15} in the closure of E_{η/2}. Therefore |f| < e^{−4} on E, and |f| ≥ ½e^{Nη/4+B+15} > e^T on Γ_{η/2}, because N^{2/3} ≥ 4/η. If |f(z)| ≤ e^T, z∈E_{η/2}∖E, then |Q(z)| ≤ e^{B+T+1}, and (1.2) gives Ng ≤ (1+2/g)log(4eN²)+2B+T+6. For g ≥ N^{−1/3} this is false if C_0 is large, since B ≤ N^{1/3}/C_0. This proves (a).

*Step 3 (level sets).* For e^{−4} ≤ ρ ≤ e^T let G_ρ = {z∈E_{η/2}: |f|<ρ}. Its closure is a compact subset of E_{η/2}. The zeros of f in E_{η/2} are z_1,…,z_N, since 1+J ≠ 0. They lie in E, and E ⊂ G_ρ is connected. Every component of G_ρ contains a zero of f by the minimum principle. So G_ρ is connected. By the maximum principle the interior of every Jordan curve in G_ρ belongs to G_ρ, so G_ρ is simply connected. f: G_ρ → {|·|<ρ} is proper of degree N, and by the Riemann–Hurwitz formula it has exactly N−1 critical points in G_ρ, for every ρ. So f has no critical point in {e^{−4} ≤ |f| < e^T}. Hence for ρ<e^T the boundary of G_ρ consists of analytic Jordan curves, and since G_ρ is simply connected, it is one curve. K is the closure of G_1; this is (b). The set {e^{−4}<|f|<e^T} is a ring domain, and f maps it properly and without critical points onto a circular ring, so it is a covering of degree N. The universal covering of the circular ring is e^ζ; this gives ψ and (c). On E_{η/2} the zeros of w are the points with f = 1. These are N different points by (c), and deg w = N. From f′(x_l)ψ′(2πil) = 1 we get (d). ∎

*Remark.* The proof uses no property of E except connectedness. All N zeros of w lie on ∂K, and |w| ≤ 2e^{−β} on K.

## 2. The comb, the sites and the charges

**Quoted from the paper on the totally disconnected example** (Section 2 there; I checked these proofs). Let p be even, 0<α<1, b = cos(α/2), pα² ≤ 4, cos(t_r/2) = b·cos(π(r+½)/p), 𝓛 = {e^{it_r}: 0≤r<p} ⊂ {e^{it}: α<t<2π−α}, P(z) = ∏_{c∈𝓛}(z−c), and d_c = sin(π(r+½)/p)/(p·sin(t_r/2)).
(Q1) 1/p² ≤ d_c ≤ 1/p, d_c|P′(c)| = b^{p−1} ≥ ½, |c−c′| ≥ max(d_c,d_{c′}) for c≠c′.
(Q2) If R ≠ ∅ is a subset of 𝓛, v_R = ∏_{c∈R}(z−c) and a = min_{c∈R}d_c|v_R′(c)|, then |v_R(z)| ≥ a/12 outside the discs D(c,d_c/4), c∈R.
(Q3) There is an absolute constant B_0 such that for even p ≥ B_0, every proper subset S of 𝓛, u_S = v_S, R = 𝓛∖S and |z| ≥ 1+B_0/p: max_R|u_S|·|v_R(z)| ≥ e^{10}, and |P(z)| ≥ e^{10}.

**Constants, in the order of their choice.** B = 3B_0 (absolute, large); p even and large; α = 2/√p, X = 1+B/p, a = p·log X ∈ [B/2,B], m = 2/log X ≤ 4p/B < p/4; the outer part K̃; G = G(p,K̃) large; M large; N. The letter C (also C′, c>0) denotes constants that may depend on p, K̃, G, but not on M and N. C_p depends only on p, C_* on p and K̃. "Absolute" constants are named as such.

**The set E.** r_λ = X^{λ−M} for 0≤λ≤M, r̂_ν = X^{1/2}r_ν for −1≤ν≤M−1 (r_{−1} = r_0/X). For 0≤λ<M let A_λ = {r_λe^{it}: α≤t≤2π−α} and 𝓛_λ = r_λ𝓛 ⊂ A_λ (the *sites*), d(c) = r_λd_{c/r_λ}, 𝓢 = ∪𝓛_λ. The outer part K̃ is a closed Jordan domain with analytic boundary and K̃∩D(0,2) = ∅, K̃∩[−3,0] = {−3}, and the segment meets ∂K̃ at a right angle. (For Claim 1 take K̃ = closed disc with centre −5 and radius 2.) Let
 E = K̃ ∪ [−3,0] ∪ A_0 ∪ … ∪ A_{M−1}.
E is a continuum with connected complement. The *corridor* {|arg z|<α, 0<|z|<2} does not meet E. The angle π lies in the middle between two neighbouring nodes, so by (Q1) the discs D(c,d(c)/4) meet E only in A_λ (c∈𝓛_λ). Layer ν is {r̂_{ν−1} ≤ |z| < r̂_ν} (0≤ν<M), layer −1 is {|z|<r̂_{−1}}, layer M is {|z| ≥ r̂_{M−1}}. Let R_∞ = 4+2max_{K̃}|z|, r̂_M = R_∞, r̂_{M+1} = 4R_∞, and r(z) = max(r_0,min(|z|,1)).

**The charges.** a_0 = r_0/2 and a_c = c(1+ρ_c/r_λ) for c∈𝓛_λ, where ρ_c>0 is defined by
 (2.1) log(ρ_c/(r_λ+ρ_c)) = −2λ−G+m log|1−c/a_0|−log(b^{p−1}r_λ/d(c))−Σ_{μ>λ}log|P_μ(c)|, P_μ(z) = ∏_{c′∈𝓛_μ}(1−z/c′).
Since |c/a_0| = 2X^λ, we have m log|1−c/a_0| = 2λ+O(C_p); the last sum is O(C_p), see (2.3). So e^{−G−C_p} ≤ ρ_c/d(c) ≤ e^{−G+C_p}. Let R_c = e^{−G/2}d(c); so ρ_c ≪ R_c ≪ d(c) if G is large. The function
 (2.2) β(z) = G+Σ_{c∈𝓢}log|1−z/a_c|−m log|1−z/a_0|
is harmonic outside the points a_c and a_0, which do not lie in E.

**Elementary bounds.** For a subset S of 𝓛_μ and v_S(z) = ∏_{c∈S}(1−z/c)
 (2.3) |log|v_S(z)|| ≤ C_p|z|/r_μ if |z| ≤ X^{−1/2}r_μ, |log|v_S(z)|−|S|log(|z|/r_μ)| ≤ C_pr_μ/|z| if |z| ≥ X^{1/2}r_μ.
As X^{1/2} ≥ 1+B_0/p, (Q3) holds in the layers μ for |z| ≥ r̂_μ. By (Q1), |∏_{c′∈𝓛_λ, c′≠c}(1−c/c′)| = |P′(c/r_λ)| = b^{p−1}r_λ/d(c).

**States.** A state is (λ,S), 0≤λ<M, S a proper subset of 𝓛_λ; its *filled* sites are 𝓥 = 𝓛_0∪…∪𝓛_{λ−1}∪S, the other sites are *free*. For each c∈𝓥 let a point y_c with |y_c−c| ≤ ρ_c/4 be given (the second point). Let
 ℓ_*(z) = G+Σ_{c∉𝓥}log|1−z/a_c|−m log|1−z/a_0|, ℓ(z) = β(z)−Σ_{c∈𝓥}log|(z−y_c)/a_c|,
so ℓ−ℓ_* = Σ_{c∈𝓥}log|(z−a_c)/(z−y_c)|. Let y = y(λ,S) = −2λ−max_{c∈𝓛_λ∖S}log|v_S(c)|. Then |y+2λ| ≤ C_p.

**Lemma 2.** Let G be large (depending on p, K̃), and let M be large. Let (λ,S) be a state, ε = M^{−20}, and let 𝓝 be the set of all z with dist(z,E) ≤ ε·r(z) and |z| ≤ R_∞.
(a) Let c∈𝓛_{λ+k} be free, k≥0. Then ℓ_*(c) ≥ y+7k−0.001 and ℓ_*(c) ≥ y+(a/2)k²−C(1+k). For at least one free c∈𝓛_λ we have |ℓ_*(c)−y| ≤ 0.001.
(b) ℓ−ℓ_* ≥ −0.04 in 𝓝. If z∈𝓝 has distance ≥ r(z)/C_p from all filled sites and lies in a layer ≥ λ, then |ℓ(z)−ℓ_*(z)| ≤ 0.001. This applies to the points z∈𝓝∩D(c,R_c), c free.
(c) ℓ_* ≥ y−0.03 in 𝓝, and ℓ_* ≥ y+G/4 in 𝓝 outside the discs D(c,R_c), c free. If c∈𝓛_{λ+k} is free and z∈𝓝∩D(c,R_c), then ℓ_*(z) ≥ ℓ_*(c)+½log(1+|z−c|²/ρ_c²)−0.001(1+k).
(d) If k ≥ 0, λ+k ≤ M+1, r̂_{λ−2} ≤ |z| ≤ r̂_{λ+k} (no lower bound for |z| if λ≤1) and |z−a_0| ≥ r_0/4, then ℓ_*(z) ≤ y+(a/2)k²+C(1+k).

*Proof of Lemma 2.* Let R = 𝓛_λ∖S and, for free c∈𝓛_{λ+k},
 ℓ°(c) = G+log(ρ_c/(r_{λ+k}+ρ_c))+Σ_{c′ free, c′≠c}log|1−c/c′|−m log|1−c/a_0|.
We insert (2.1). For k=0, Σ_{c′∈R∖{c}}log|1−c/c′| = log(b^{p−1}r_λ/d(c))−log|v_S(c)|, so ℓ°(c) = −2λ−log|v_S(c)|. For k≥1
 (2.4) ℓ°(c) = −2(λ+k)+log|v_R(c)|+Σ_{λ<μ<λ+k}log|P_μ(c)|.
By (Q3) the first logarithm is ≥ 10−max_R log|v_S| and the others are ≥ 10, so ℓ°(c) ≥ y+8k. By (2.3) the first one is ≥ −C_p and the others are ≥ a(λ+k−μ)−C_pX^{−(λ+k−μ)}, so ℓ°(c) ≥ y+(a/2)k²−C_p(1+k). Finally ℓ_*(c)−ℓ°(c) = Σ_{c′ free, c′≠c}log|(1−c/a_{c′})/(1−c/c′)|. The terms with c′∈𝓛_μ are ≤ C_pe^{−G}X^{−(μ−λ−k)} in modulus if μ ≥ λ+k, and ≤ C_pe^{−G} if μ<λ+k. So |ℓ_*(c)−ℓ°(c)| ≤ C_pe^{−G}(1+k). This proves (a).

(b) Let z∈𝓝 and c∈𝓥∩𝓛_μ. We have |a_c−y_c| ≤ 1.3ρ_c. If |z−y_c| ≥ c_p·max(r_μ,|z|), then |log|(z−a_c)/(z−y_c)|| ≤ C_pe^{−G}r_μ/max(r_μ,|z|). The sum over all such c in the layers μ ≤ layer(z) is ≤ C_pe^{−G}. This gives the second statement. For the first one let c lie in a layer μ > layer(z). Then the term is log|a_c/y_c|+log|(1−z/a_c)/(1−z/y_c)| with |a_c| ≥ |y_c|, so it is ≥ −C_pe^{−G}|z|/r_μ, and the sum over these c is ≥ −C_pe^{−G}. There is at most one more c, with |z−c| < d(c)/4. Then z lies in the εr(z)-neighbourhood of A_μ. If |z−c| ≥ R_c, the term is ≥ −C_pe^{−G/2}. If |z−c| < R_c, let x be the distance of z and c along the arc. Then |z−a_c|² ≥ (1−C_pe^{−G/2}−o(1))(x²+ρ_c²) and |z−y_c| ≤ x+ρ_c/4+C_pεr_μ+x·C_pe^{−G/2}, and (x²+ρ²)/(x+ρ/4)² ≥ 16/17. So the term is ≥ −0.031. Together ≥ −0.04.

(c) *In D(c,R_c)*, c∈𝓛_{λ+k} free: ℓ_*(z)−ℓ_*(c) = log(|z−a_c|/ρ_c)+h(z)−h(c), where h is the sum without the term of c. Its gradient in D(c,R_c) is ≤ C_*(1+k)/r_{λ+k}, so |h(z)−h(c)| ≤ C_*e^{−G/2}(1+k). As in (b), |z−a_c|² ≥ (1−C_pe^{−G/2}−o(1))(|z−c|²+ρ_c²). This is the last claim, and with (a) it gives ℓ_* ≥ y−0.03 in these discs.
*In D(c,d(c)/4)∖D(c,R_c)*, c∈𝓛_{λ+k} free: log(|z−a_c|/ρ_c) ≥ G/2−C_p, and |h(z)−h(c)| ≤ C_p, because | |z|−|c| | ≤ εr_{λ+k} and so by (2.3) the free layers inside contribute at most C_p+2pεk. So ℓ_*(z) ≥ y+G/2−C_*.
*Outside the discs D(c,d(c)/4), c free:* Let ν be the layer of z. By (Q2) and (Q1), |v_R(z)| ≥ (b^{p−1}/12)/max_R|v_S|, so log|v_R(z)| ≥ −max_R log|v_S|−log 24. For λ<μ<ν we have log|P_μ(z)| ≥ 10 by (Q3); for μ=ν it is ≥ −C_p, and for the μ>ν the sum is ≥ −C_p by (2.3). Moreover m log|1−z/a_0| ≤ 2max(ν,0)+C_*, and the replacement of a_c by c changes the sum over the free c by at most C_pe^{−G}(1+(ν−λ)^+). Hence ℓ_*(z) ≥ G+y+2λ+10(ν−λ−1)^+−2max(ν,0)−0.01(ν−λ)^+−C_* ≥ y+G−C_*.

(d) We use log|1−z/a_c| ≤ log(1+|z|/r_μ) for c∈𝓛_μ. The free sites in 𝓛_λ give ≤ ak+C_*, the layers λ<μ≤λ+k give ≤ Σ_{0≤j<k}(aj+C_*) and the other layers give ≤ C_p. For λ ≥ 2 we have |z−a_0| ≥ |z|/2 ≥ ½X^{λ−3/2}r_0, and for λ ≤ 1 we have |z−a_0| ≥ r_0/4; so −m log|1−z/a_0| ≤ −2λ+C_p. ∎

## 3. The Green function of E and the choice of N and K

**Lemma 3.** There are an absolute constant C_1 and numbers κ ≥ 1, c_*>0 that depend only on p and K̃ with g_E(z) ≥ c_*e^{−C_1M/√p}(dist(z,E)/r(z))^κ for |z| ≤ R_∞, and g_E(z) ≥ log 2 for |z| ≥ R_∞.
*Proof.* E lies in the disc of radius R_∞/2, which gives the last claim. *Corridor.* E is contained in the continuum K̃∪[−3,0]∪(closed unit disc), which does not depend on M and has connected complement; so g_E(3/2) ≥ c_*. For 0<x≤3/2 the disc D(x,x sin α) does not meet E, if p is large. By Harnack g_E(x′) ≥ g_E(x)/3 for x(1−½sin α) ≤ x′ ≤ x. Since sin α ≥ 4/(π√p), we come from 3/2 to r_0/4 = X^{−M}/4 in at most (π/2)√p(M log X+C_p)+1 ≤ (π/2)BM/√p+C_p steps. So g_E(x) ≥ c_*e^{−C_1M/√p} for r_0/4 ≤ x ≤ 3/2, with C_1 = (π/2)B log 3. *From the corridor to z.* Let 𝒟_ν be {X^{−3}r_ν<|z|<X³r_ν}∖E for 3≤ν≤M−4, {|z|<X³r_ν}∖E for 0≤ν≤2 and {X^{−3}r_ν<|z|<2R_∞}∖E for M−3≤ν<M. The sets r_ν^{−1}𝒟_ν are finitely many different domains, which do not depend on M. They are connected, since every channel between two arcs is open towards the corridor. In E they are bounded by finitely many analytic arcs that meet at positive angles. So every point z of the middle part of 𝒟_ν can be joined in 𝒟_ν with the point r_ν of the corridor by a Harnack chain of length ≤ C(1+log(r(z)/dist(z,E))). ∎

**Choice of N and K.** The points a_0 and a_c have a distance ≥ r(·)/C from E. So by Lemma 3 there is c_3 = c_3(p,K̃,G)>0 such that g_E ≥ 2η at all these points, where η := c_3e^{−C_1M/√p}. Let z∈E_η. By Harnack's inequality |z−a_c| ≥ ¼dist(a_c,E), and the same holds for a_0; also |z| ≤ R_∞. So β is harmonic in E_η and |β| ≤ CM² there. Let N = ⌈(M^{κ_1}/η)³⌉ with a number κ_1 = κ_1(p,K̃), and let w, f, K, ψ, x_l, δ_l be as in Lemma 1. If κ_1 is large, then for large M:
(3.1) log N ≤ 3C_1M/√p + C log M.
(3.2) {|f| ≤ e^T} ⊂ 𝓝, in particular K ⊂ 𝓝. [On this set g_E < N^{−1/3} ≤ ηM^{−κ_1}; use Lemma 3.]
(3.3) ψ is univalent in the discs D(ζ_0,π), Re ζ_0 = 0, and δ_l ≤ 2εr(x_l). [ψ(D(2πil,π)) does not meet E and contains D(x_l,πδ_l/4) by Koebe's theorem.]
(3.4) For every e∈∂E there is a zero x_l with |x_l−e| ≤ C′εr(e), C′ absolute. [Within the distance 10εr(e) from e there is a point outside 𝓝. So ∂K has a point ψ(iθ) there. The nearest zero ψ(2πil) has a distance ≤ C″δ_l from it by Koebe's distortion theorem.]
(3.5) 1/δ_l ≤ N³. [By (1.1) and the Bernstein–Walsh inequality |Q| ≤ e^{Ng−B−5} in ℂ, so |f| ≤ e^{Ng−4} in E_{η/2}, g = g_E. Let g_0 = g(x_l). Since |f(x_l)| = 1, g_0 ≥ 4/N, and dist(x_l,E) ≥ 16c_E/N² by (F1). In D(x_l,8c_E/N²) we have 0<g ≤ 3g_0 by Harnack, so this disc lies in E_{η/2}, and there g and U = Ng−4−log|f| are harmonic and ≥ 0. (The zeros of f lie in E.) For a harmonic h ≥ 0 in D(z,R) we have |∇h(z)| ≤ 2h(z)/R. So 1/δ_l = |f′(x_l)| = |∇log|f|(x_l)| ≤ (N²/(4c_E))(2Ng_0) ≤ N^{8/3}/(2c_E) ≤ N³, because g_0 < N^{−1/3} and c_E ≥ ¼diam E > ½.]
The function β is the function (2.2), and w = χ(f−1), |χ| = e^{−β}. All x_l lie on ∂K, and ∂K is an analytic Jordan curve.

## 4. Control of the maximum on K

A *situation* consists of a state (λ,S), points y_c∈∂K with |y_c−c| ≤ ρ_c/4 for the filled sites c∈𝓥, and a set σ ⊂ {1,…,N} (the *unvisited zeros* x_l, l∈σ) such that
(S1) if 𝓥 ≠ ∅, then all unvisited zeros lie in layers ≥ λ+1; (S2) λ ≤ M−2 or σ = ∅.
Let u(z) = Σ_{l∈σ}log(1/|z−x_l|) and V = log|w|+Σ_{c∈𝓥}log|(z−y_c)/a_c|+u. So e^V is a constant times the modulus of the monic polynomial whose zeros are the visited x_l and the points y_c, c∈𝓥, and
 (4.1) V = log|f−1|+u−ℓ in {|f| ≤ e^T}.
For a free site c let W_c = {z∈∂K: |z−c| ≤ R_c} (the *well* of c). Let A_z = max_{l∈σ}V(x_l) (−∞ if σ=∅) and A_s = max{V(z): z∈W_c, c free}.

**Proposition 4.** Let G be large (depending on p, K̃) and then M large. In every situation max_K V ≤ max(A_z+1.7, A_s+2.4). Moreover, if σ ≠ ∅, the function g := u−ℓ_* satisfies g ≤ max(A_z+0.90, A_s+1.64) outside the discs 𝔻_l = ψ(D(2πil,2)), l∈σ, and 𝔸_c = {|z−a_c| ≤ ρ_c/2}, c free.

*Proof.* V is subharmonic, so its maximum on K is attained on ∂K.

*The case σ = ∅.* Here V = log|f−1|−ℓ on ∂K, and V ≤ log 2−y+0.07 by Lemma 2(b),(c). Let c∈𝓛_λ be free with |ℓ_*(c)−y| ≤ 0.001. By (3.4) and (3.3) W_c contains a point z with f(z) = −1 and |z−c| ≤ Cεr_λ. There ℓ(z) ≤ y+0.03, so A_s ≥ log 2−y−0.03 and max_K V ≤ A_s+0.1.

*The case σ ≠ ∅.* By (S2) there are at least p > m free sites. g is subharmonic outside the points x_l (l∈σ) and a_c (c free), and g(z) → −∞ for z → ∞. The discs 𝔻_l, 𝔸_c are pairwise disjoint, by (3.3) and since dist(a_c,𝓝) > ρ_c/2. Let O be the complement of their union and Ŷ = sup_O g. By the maximum principle Ŷ = g(z_2) with z_2∈∂𝔻_l, l∈σ, or z_2∈∂𝔸_c, c free. We write g̃ = g∘ψ and ζ_l = 2πil. The function g̃+log|ζ−ζ_l| is harmonic in D(ζ_l,π) for l∈σ. On |ζ−ζ_l| = 2 we have g̃ ≤ Ŷ, so by the maximum principle
 (4.2) g̃(ζ) ≤ Ŷ+log(2/|ζ−ζ_l|) for |ζ−ζ_l| ≤ 2, l∈σ.

*Case 1: z_2∈∂𝔻_l.* The set ψ({2 ≤ |ζ−ζ_l| < π}) lies in O. So h = Ŷ−g̃−log|ζ−ζ_l|+log π is ≥ 0 there, hence in D(ζ_l,π), and h = log(π/2) at the point ψ^{−1}(z_2) with |ζ−ζ_l| = 2. Harnack's inequality gives h(ζ_l) ≤ ((π+2)/(π−2))·log(π/2) < 2.034. By (4.1), V(x_l) = lim(g̃+log|ζ−ζ_l|)−(ℓ−ℓ_*)(x_l) = Ŷ+log π−h(ζ_l)−(ℓ−ℓ_*)(x_l), and |ℓ−ℓ_*|(x_l) ≤ 0.01 by (S1) and Lemma 2(b). So Ŷ ≤ A_z+0.90.

*Case 2: z_2∈∂𝔸_c, c∈𝓛_μ free.* Let W⁺ be the component of {|z−c|<R_c/2}∖K that contains a_c. The arc A_μ ⊂ int K is a cross-cut of this disc. So W⁺ ⊂ {|z|>r_μ}, and W⁺ does not contain a_c^* = r_μ²/ā_c. Let b(z) = log|(z−a_c^*)/(z−a_c)|. Then b ≥ −log(|a_c|/r_μ) ≥ −0.001 for |z| ≥ r_μ, and b ≤ log 5 on ∂𝔸_c because |a_c−a_c^*| ≤ 2ρ_c. The function g−b is harmonic in W⁺: the singularity at a_c cancels, and no zero of w lies in W⁺. Its boundary values are estimated as follows. Let q = −log|1−1/f| on {1 ≤ |f| ≤ e^{20}}.
 – On ∂W⁺∩∂K ⊂ W_c we have V ≤ A_s and |f| = 1, so g = V−log|f−1|+(ℓ−ℓ_*) ≤ A_s+q+0.01.
 – On ∂W⁺∩{|z−c| = R_c/2} we have g ≤ Ŷ outside the discs 𝔻_l. In 𝔻_l∩{|f| ≥ 1}, l∈σ, (4.2) and |1−e^{−ζ}| ≤ |ζ−ζ_l| (Re ζ ≥ 0) give g ≤ Ŷ+log 2+q. Since q ≥ −log 2, we get g ≤ Ŷ+2log 2+q where |f| ≤ e^{20}, and g ≤ Ŷ elsewhere.
Let ω be the harmonic measure of the circular part at z_2. By Beurling's projection theorem ω ≤ C_pe^{−G/4} ≤ 10^{−3}. Let B_t be Brownian motion, τ its exit time from W⁺, and E_1(z) = E_z[q(B_τ); |f(B_τ)| ≤ e^{20}]. *Claim:* |E_1(z_2)| ≤ 10^{−3}. For s ≥ 5 we have |q| ≤ 1.1e^{−s} on |f| = e^s. Let |f(z)| = e^{10}, z∈W⁺, and let τ_1 be the first time when B is on ∂W⁺ or |f(B)| = e^{20}. Since q and log|f| are harmonic, E_zq(B_{τ_1}) = q(z), and |f(B_{τ_1})| = e^{20} has probability ≤ ½. (q has only logarithmic singularities at the boundary, so the first formula is correct.) If B_{τ_1}∉∂W⁺, the path later leaves W⁺ at a point with |f| > e^{10} or returns to {|f| = e^{10}}. So s_1 = sup|E_1| over {|f| = e^{10}} satisfies s_1 ≤ 1.1e^{−10}+2·1.1e^{−20}+½(1.1e^{−10}+s_1), which gives s_1 ≤ 3·10^{−4}. The point z_2 does not lie in {|f| ≤ e^{20}} ⊂ 𝓝, so the claim follows.
Altogether g(z_2)−b(z_2) ≤ (1−ω)(A_s+0.011)+ω(Ŷ+2log 2+0.001)+10^{−3}, and b(z_2) ≤ log 5. For Ŷ ≥ A_s this gives (1−ω)(Ŷ−A_s) ≤ log 5+0.015, so Ŷ ≤ A_s+1.64.

*Conclusion.* This proves the bound for g. Let z = ψ(iθ)∈∂K. By Lemma 2(b) ℓ−ℓ_* ≥ −0.04. If z∉∪𝔻_l, then V(z) ≤ log 2+Ŷ+0.04. If z∈𝔻_l, l∈σ, then (4.2) and |e^{iθ}−1| ≤ |iθ−ζ_l| give the same bound. So max_K V ≤ Ŷ+0.74 ≤ max(A_z+1.64, A_s+2.38). ∎

## 5. The rule and the order of the visits

**Rule.** Let a situation with σ ≠ ∅ or with free sites be given. If A_s ≥ A_z+3.3, the next point is a point y∈W_c, c free, with V(y) = A_s (*the site c is visited*, y_c := y). Otherwise the next point is an x_l, l∈σ, with V(x_l) = A_z.

By Proposition 4 the next point x satisfies
 (5.1) V(x) ≥ max_K V − 5.7.

**Proposition 5.** Let G be large and then M large. If in a situation with the state (λ,S) the rule chooses a point y* in the well of the free site c*, then (a) c*∈𝓛_λ∖S and |y*−c*| ≤ ρ_{c*}/4, and (b) all zeros in the layers ≤ λ+2 have been visited.

*Consequence.* The new configuration is again a situation. Its state is (λ,S∪{c*}) or, if S∪{c*} = 𝓛_λ, (λ+1,∅). (S1) follows from (b). If the new first index is M−1, then the old one was M−2 or M−1, and σ = ∅ by (b) or by (S2). The visit of a zero does not destroy (S1) and (S2). So, starting from (0,∅) with an arbitrary set σ, the rule can be applied until all N zeros and all pM sites are visited. The sites are visited layer after layer.

**Lemma 5.** Let x_ν = r̂_ν >0 (−1≤ν≤M). There are constants c_5>0 and C with the following property for large M. Let −1≤ν≤M, and let h ≥ 0 be subharmonic in D(0,r̂_{ν+1}) and harmonic in D(0,r̂_{ν+1})∖𝓝, h ≤ e^{M²}. Let J(ρ) be the mean value of h on |z| = ρ.
(i) If ν ≤ M−1, then C^{−1}h(x_ν) ≤ J(r̂_ν) ≤ Ch(x_ν)+1.
(ii) For every z_0∈𝓝 in the layer ν there is a probability measure π on D(0,r̂_{ν+1}) with h_1(z_0) ≤ ∫h_1dπ for all subharmonic h_1 in D(0,r̂_{ν+1}), with |z−z_0| ≥ c_5r(z_0) on the support of π, and with ∫h dπ ≤ Ch(x_ν)+1.

*Proof.* We scale by the factor 1/r_ν (1/r_0 for ν = −1, 1 for ν = M). Then only finitely many shapes of E in the region under consideration occur, they do not depend on M, and 𝓝 is contained in {dist(z,E) ≤ ε′} with ε′ ≤ CM^{−20}. *Harnack's inequality* holds with a constant C for positive harmonic functions in D(0,r̂_{ν+1})∖𝓝 and points of the layers ν−1,…,ν+1 (as far as they lie in a smaller disc) with a distance ≥ c from E, because D(0,r̂_{ν+1})∖E is connected. In particular the left inequality in (i) holds: consider the arc |arg z| ≤ α/2 of the circle.
Let 𝒬 be the region {X^{−1/4}r̂_{ν−1} ≤ |z| ≤ X^{1/4}r̂_ν} for 0≤ν<M, {|z| ≤ X^{1/4}r̂_{−1}} for ν=−1, and {X^{−1/4}r̂_{M−1} ≤ |z| ≤ 2R_∞, dist(z,K̃) ≥ τ_0/4} for ν = M, with a small constant τ_0. In 𝒬 the set E consists of arcs, which have end points and which meet at right angles at finitely many points e_j (*corners*). *Claim:*
 (5.2) ∬_𝒬 h dA ≤ C(h(x_ν)+M^{−1}).
We prove it for a slightly larger region 𝒬′ outside small discs D(e_j,s_0) first. For ε′<τ≤τ_1 let 𝒟^τ = {z∈𝒬″: dist(z,E)>τ}, where 𝒬″ is a still larger region of the same kind. h is harmonic in 𝒟^τ and continuous on its closure. The harmonic measure of 𝒟^τ at x_ν (or at another fixed point, by Harnack) has a density ≥ c with respect to length on {dist(z,E) = τ}∩𝒬′∖∪D(e_j,s_0), with c independent of τ: at these points 𝒟^τ contains a tangent disc of a fixed radius, whose centre can be reached with a probability ≥ c. So ∫h|dz| ≤ Ch(x_ν) over this set. We integrate over τ and use Harnack's inequality where dist(z,E) ≥ τ_1. This is the bound for the part with dist(z,E)>ε′. For the strip dist(z,E) ≤ ε′ we use h(z) ≤ (100πε′²)^{−1}∬_{D(z,10ε′)}h dA. We integrate over the strip. A disc of radius 10ε′ meets the strip in a set of area ≤ 1.1·2ε′·20ε′, that is, less than 0.15 of its own area. So the integral I(θ) of h over the strip in the θ-neighbourhood of the region satisfies I(θ) ≤ 0.15·I(θ+10ε′)+Ch(x_ν). After cM^{19} steps we get I(0) ≤ Ch(x_ν)+0.15^{cM^{19}}Ce^{M²}. Finally the mean value of h over |z−e_j| = s increases with s, so ∬_{D(e_j,s_0)}h dA ≤ ∬_{2s_0<|z−e_j|<3s_0}h dA. This proves (5.2).
*(i)* J is nondecreasing, so J(r̂_ν) is at most the mean of J over [r̂_ν,X^{1/4}r̂_ν], and this is ≤ C∬_𝒬 h dA. *(ii)* If ν<M, or if ν = M and dist(z_0,K̃) ≥ τ_0/2, let π be the mean of the normalized lengths on |z−z_0| = s, c_5r(z_0) ≤ s ≤ 2c_5r(z_0), with a small c_5. It has a bounded density with respect to the area on a subset of 𝒬. If ν = M and dist(z_0,K̃) < τ_0/2, let U_s = {dist(z,K̃)<s}, and let π be the mean over s∈[¾τ_0,τ_0] of the harmonic measures of U_s at z_0. This is again a bounded density on a subset of 𝒬. In both cases (5.2) gives ∫h dπ ≤ Ch(x_ν)+1. ∎

*Proof of Proposition 5.* Put v = u−A_s and g_1 = v−ℓ_* = g−A_s. So V−A_s = log|f−1|+v−ℓ. Since V(y*) = A_s, we have
 (5.3) v(y*) = ℓ(y*)−log|f(y*)−1|, hence g_1(y*) ≥ −log 2−0.001 (Lemma 2(b)).
Let c_1∈𝓛_λ be a free site with |ℓ_*(c_1)−y| ≤ 0.001. By (3.3), (3.4) there is a point z_1∈W_{c_1} with f(z_1) = −1 and |z_1−c_1| ≤ Cεr_λ. From V(z_1) ≤ A_s we get
 (5.4) v(z_1) ≤ ℓ(z_1)−log 2 ≤ y+0.003−log 2.
Let c*∈𝓛_{λ+k*}, k* ≥ 0, and x = |y*−c*|/ρ_{c*}.

*Step 0: the end of the proof, if v is almost constant.* Suppose |v(y*)−v(z_1)| ≤ 0.001. By (5.3), Lemma 2(b),(c),(a), v(y*) ≥ ℓ_*(y*)−0.001−log 2 ≥ y+7k*−0.001(3+k*)+½log(1+x²)−log 2. With (5.4) we get 7k*−0.001k*+½log(1+x²) ≤ 0.008. So k* = 0 and x ≤ 0.13. This is (a). If σ = ∅, then v is constant and (b) is trivial. **From now on let σ ≠ ∅; so λ ≤ M−2, and A_z ≤ A_s−3.3.** By Proposition 4
 (5.5) g_1 ≤ 1.64 outside the discs 𝔻_l (l∈σ) and 𝔸_c (c free).

*Step 1: a point off E.* Claim: there is a point z_b with |z_b−y*| ≤ ρ_{c*}/4, dist(z_b,E) = ρ_{c*}/800 and g_1(z_b) ≥ −1.03.
Let l∈σ and ζ_l = 2πil. The function h = 1.64−g_1∘ψ−log|ζ−ζ_l|+log π is harmonic in D(ζ_l,π) and, by (5.5), nonnegative for 2 ≤ |ζ−ζ_l|<π, so it is ≥ 0. Since V(x_l) ≤ A_s−3.3 and |ℓ−ℓ_*|(x_l) ≤ 0.001, h(ζ_l) ≥ 1.64+log π+3.299 > 6.083. By Harnack h ≥ 0.7995·6.083 > 4.863 for |ζ−ζ_l| ≤ 0.35. So g_1∘ψ ≤ −1.02 on |ζ−ζ_l| = 0.35, and V < A_s on ∂K∩ψ(D(ζ_l,0.35)). In particular y* does not lie in the closed discs 𝔻_l′ = ψ({|ζ−ζ_l| ≤ 0.35}), l∈σ. Moreover g_1 ≤ 3.9 in D(y*,ρ_{c*}/4)∖∪𝔻_l′: use (5.5), and h ≥ 0 in the discs 𝔻_l. Let D* = D(y*,ρ_{c*}/4) and s = ρ_{c*}/800. D* contains none of the points a_c, and D* is disjoint from the 𝔸_c. E∩D* is an almost straight arc, and dist(y*,E) ≤ εr(y*). We start a Brownian motion at y* and stop it when it hits ∪_{l∈σ}𝔻_l′, or {dist(z,E) = s}, or ∂D*. The last event (before the others) has a probability ≤ 10^{−6}, because then the path runs through a strip of width 2s over a length ≥ 190s. g_1 is harmonic before the stopping time. If g_1 < −1.03 were true on {dist(z,E) = s}∩D*, we would get g_1(y*) ≤ −1.02(1−10^{−6})+3.9·10^{−6} < −log 2−0.001, a contradiction to (5.3). This proves the claim.
The point z_b does not lie in 𝓝∪⋃𝔸_c. Since ρ_{c*}/2 ≤ |z_b−a_{c*}| ≤ 2R_{c*}, the definition of ℓ_* gives |ℓ_*(z_b)−ℓ_*(c*)| ≤ C(1+k*), as in the proof of Lemma 2(c). So, by Lemma 2(a),
 (5.6) v(z_b) ≥ ℓ_*(z_b)−1.03 ≥ y+(a/2)k*²−C(1+k*).

*Step 2: upper bounds for v.* For λ ≤ μ ≤ M+1 let H_μ be the supremum of v over {|z| ≤ r̂_μ}∖∪_{l∈σ}𝔻_l. Claim:
 (5.7) H_μ ≤ y+(a/2)(μ−λ)²+C(1+μ−λ).
v is harmonic outside the points x_l, l∈σ. So the supremum is attained on |z| = r̂_μ or on some ∂𝔻_l, l∈σ, with |z| ≤ r̂_μ. If 𝓥 ≠ ∅, then these discs lie in |z| ≥ r̂_{λ−1} by (S1); if 𝓥 = ∅, then λ = 0. The circle does not meet the 𝔸_c. So v ≤ 1.64+ℓ_* at these points by (5.5), and Lemma 2(d) gives (5.7).
For given μ let h = max(H_μ−v,0). Since −v is subharmonic in ℂ, h is subharmonic in ℂ. In D(0,r̂_μ)∖𝓝 it is harmonic and equal to H_μ−v. Also h ≤ e^{M²} in D(0,r̂_μ) for large M: h is at most the difference of the supremum of u outside the 𝔻_l and the infimum of u in D(0,4R_∞), and this is ≤ N(3log N+C) by (3.5), since 𝔻_l contains D(x_l,δ_l/2). So Lemma 5 can be applied for ν ≤ μ−1.

*Step 3: k* is bounded.* We show k* < k_0 with a number k_0 that depends only on p, K̃, G. Let k* ≥ 1, λ* = λ+k* ≤ M−1, μ = λ*+1, H = H_μ and h as in Step 2. By (5.6), (5.7) h(z_b) ≤ C(1+k*). By Harnack h(x_{λ*}) ≤ C(1+k*), and by Lemma 5(i) J(r̂_{λ*}) ≤ C(1+k*). J is nondecreasing, so J(r̂_λ) ≤ C(1+k*), however large k* is. By Lemma 5(i) h(x_λ) ≤ C(1+k*), and by Lemma 5(ii) for z_1 we get h(z_1) ≤ ∫h dπ ≤ C(1+k*). On the other hand H ≥ v(z_b), so (5.6) and (5.4) give h(z_1) ≥ H−v(z_1) ≥ (a/2)k*²−C(1+k*). Hence k* is bounded.

*Step 4: exhaustion.* Let k_1 ≥ k_0+2 be an integer. We show: if M ≥ M_1(k_1), then all zeros in the layers ≤ λ+k_1 have been visited. In this step C(k_1), c(k_1)>0 may depend on k_1. Suppose that l∈σ and x_l lies in the layer ν ≤ min(λ+k_1,M). By (S1) ν ≥ λ−1. Let μ = min(λ+k_1,M)+1, H = H_μ ≤ y+C(k_1) and h as in Step 2. Since V(x_l) ≤ A_s and |f′(x_l)| = 1/δ_l, the superharmonic function v+log|z−x_l| has at x_l a value ≤ ℓ(x_l)+log δ_l ≤ y+C(k_1)+log(2εr(x_l)), by Lemma 2(b),(d) and (3.3). Let π be the measure of Lemma 5(ii) for z_0 = x_l. Then
 ∫v dπ ≤ y+C(k_1)+log(2εr(x_l))−log(c_5r(x_l)) ≤ y+C(k_1)−20log M.
Since H ≥ v(z_b) ≥ y−C, we get 20log M−C(k_1) ≤ ∫h dπ ≤ Ch(x_ν)+1. By Harnack (z_b and x_ν lie in the layers λ−1,…,λ+k_1, off E) h(z_b) ≥ c(k_1)log M−C(k_1). But h(z_b) = H−v(z_b) ≤ C(k_1). This is a contradiction if M is large.

*Step 5: v is almost constant.* We use Step 4 with k_1+1 in place of k_1. If λ+k_1+1 ≥ M, then σ = ∅, which was excluded. So λ+k_1+1<M, all zeros in the layers ≤ λ+k_1+1 have been visited, and D(0,r̂_{λ+k_1}) does not meet the discs 𝔻_l, l∈σ. So v is harmonic in D(0,r̂_{λ+k_1}), and with H = H_{λ+k_1} we have h = H−v ≥ 0 in this disc. By (5.7) and (5.6) h(z_b) ≤ C(1+k_1)², where C does not depend on k_1. The points z_b, y*, z_1 lie in |z| ≤ r̂_{λ+k_0} = X^{−(k_1−k_0)}r̂_{λ+k_1}. If X^{−(k_1−k_0)} ≤ ¼, Harnack's inequality gives h ≤ C(1+k_1)² in D(0,½r̂_{λ+k_1}), and so |v(y*)−v(z_1)| ≤ C(1+k_1)²X^{−(k_1−k_0)}. We fix k_1 such that this is ≤ 0.001 (k_1 depends only on p, K̃, G), and then M ≥ M_1(k_1+1). Now Step 0 gives (a), and (b) follows from Step 4, since k_1 ≥ 2. ∎

## 6. The depth at the centre. Proof of Claim 1

Start in the state (0,∅) with a set of n_0+1 ≥ 1 visited zeros x_0,…,x_{n_0} (in any order) and apply the rule until all zeros and all sites are visited. This gives points x_0,…,x_{n−1}, n = N+pM, on ∂K. Let x_n be a maximum point of |w_n| on K; it lies on ∂K. By (5.1)
 (6.1) |w_t(x_t)| ≥ e^{−5.7}‖w_t‖_K for n_0<t≤n.
**Proposition 6.** min_{k<n}|w_n′(x_k)| ≤ exp(−2M+9C_1M/√p+C log M)·‖w_n‖_K, and log n ≤ 3C_1M/√p+C log M.
*Proof.* The second claim is (3.1). At the end all sites are filled, and with a constant γ
 log|w_n| = γ+log|f−1|−ℓ_1 near K, ℓ_1(z) = G−m log|1−z/a_0|+Σ_{c∈𝓢}log|(z−a_c)/(z−y_c)|.
By (3.4) there is a zero x_k of w with |x_k| ≤ C′εr_0. As in the proof of Lemma 2(b) the last sum is ≥ −0.04 at x_k. So ℓ_1(x_k) ≥ 0 if G is large, and |w_n′(x_k)| = e^{γ−ℓ_1(x_k)}/δ_k ≤ e^γN³ by (3.5). On the other hand there is a point z∈∂K with f(z) = −1 and |z+1| ≤ Cε. There the last sum is ≤ C, and |1−z/a_0| ≥ X^M, so ℓ_1(z) ≤ G+C−mM log X = −2M+C and ‖w_n‖_K ≥ 2e^{γ+2M−C}. Since log N³ ≤ 9C_1M/√p+C log M, the claim follows. ∎

**Proof of Claim 1 (τ_0 = e^{−6}).** Let A ≥ 1. Let K̃ be the closed disc with centre −5 and radius 2. We choose p even and so large that p ≥ p_0 and √p ≥ (3A+9)C_1, then G, and then M large. Let n_0 = 0. By (6.1) x_0,…,x_n is a τ_0-Leja sequence of K, all its points lie on ∂K, and K is a closed Jordan domain with analytic boundary (Lemma 1). By Proposition 6
 n^A·min_{k<n}|w_n′(x_k)| ≤ exp(−2M+(9+3A)C_1M/√p+C log M)·‖w_n‖_K ≤ exp(−M+C log M)·‖w_n‖_K ≤ ‖w_n‖_K
if M is large. Also n ≥ N ≥ M ≥ A. ∎

## 7. Proof of Claim 2

**Proposition 7 (one step).** Let K′ be a closed Jordan domain with analytic boundary and x′_0,…,x′_{n′}∈∂K′ different points (n′ ≥ 1) with |w′_t(x′_t)| > e^{−6}‖w′_t‖_{K′} for 1≤t≤n′. Let A ≥ 1 and ϵ>0. Then there are a closed Jordan domain K″ with analytic boundary, a number n″ > n′+A and points x″_0,…,x″_{n″}∈∂K″ with
(a) Hausdorff distance of K′ and K″ ≤ ϵ, and |x″_t−x′_t| ≤ ϵ for t ≤ n′;
(b) |w″_t(x″_t)| > e^{−6}‖w″_t‖_{K″} for 1≤t≤n″;
(c) min_{k<n″}|(w″_{n″})′(x″_k)| ≤ (n″)^{−A}‖w″_{n″}‖_{K″}.
*Proof.* The quotients |w_t(x_t)|/‖w_t‖_K depend continuously on the points and on the compact set K (Hausdorff metric). So there is ϵ_1∈(0,ϵ] such that (b) holds for 1≤t≤n′ whenever the distances in (a) are ≤ ϵ_1. Let z_*∈∂K′ be different from the points x′_t, let e be the outer unit normal at z_*, and for a small ρ>0 let z = (z′−z_*−3ρe)/(ρe) be new coordinates. In these coordinates K′ is a set K̃ with −3∈∂K̃. Since ∂K′ is an analytic Jordan curve, K̃ has the properties required in Section 2 if ρ is small: K̃∩D(0,2) = ∅, K̃∩[−3,0] = {−3}, and the segment is orthogonal to ∂K̃. We fix ρ with 7ρ ≤ ϵ_1. Then we choose p with p ≥ p_0, √p ≥ (3A+9)C_1, then G, then M large, and we take the set K of Section 3 with this K̃. Let K″ be the set K in the old coordinates. E∖K̃ lies in the closed disc of radius 3 about 0, which has distance 0 from −3∈K̃, and K ⊂ 𝓝. So the Hausdorff distance of K″ and K′ is ≤ 7ρ. Let ξ_t∈∂K̃ be the point x′_t in the new coordinates. By (3.4) there are zeros of w at a distance ≤ C′ε from ξ_t; for large M they are different for different t. We take them as the first visited zeros x_0,…,x_{n′}, in this order (n_0 = n′ in Section 6), and continue with the rule. This gives (a), and (b) for t ≤ n′ by the choice of ϵ_1, and for t>n′ by (6.1). In the old coordinates the quotient in Proposition 6 is multiplied by 1/ρ. Since ρ, p, G, A are fixed before M, we get (c) as in the proof of Claim 1, and n″ = N+pM is large. ∎

**Proof of Claim 2 (τ_0 = e^{−6}).** Let K_1 be the closed unit disc, n_1 = 1, x_0^{(1)} = 1, x_1^{(1)} = −1. Suppose that K_j and x_0^{(j)},…,x_{n_j}^{(j)} are constructed such that the assumptions of Proposition 7 hold and, for j ≥ 2,
 min_{k<n_j}|w_{n_j}′(x_k)| ≤ n_j^{−j}‖w_{n_j}‖ (for K_j and the points x_t^{(j)}), n_j ≥ j.
By continuity there is ϵ_{j+1}>0, ϵ_{j+1} ≤ 2^{−j} and ϵ_{j+1} ≤ ϵ_j/2 if j ≥ 2, with the following property. If K̂ is a compact set with Hausdorff distance ≤ 2ϵ_{j+1} from K_j, if x̂_t∈K̂ and |x̂_t−x_t^{(j)}| ≤ 2ϵ_{j+1} (t≤n_j), then |ŵ_t(x̂_t)| ≥ e^{−6}‖ŵ_t‖_{K̂} for 1≤t≤n_j and, for j ≥ 2, min_{k<n_j}|ŵ_{n_j}′(x̂_k)| ≤ 2n_j^{−j}‖ŵ_{n_j}‖_{K̂}. Let K_{j+1}, n_{j+1} and the points x_t^{(j+1)} be given by Proposition 7 with A = j+1 and ϵ = ϵ_{j+1}.
Since Σ_{i>j}ϵ_i ≤ 2ϵ_{j+1}, the sets K_j converge in the Hausdorff metric to a compact set K_∞ with distance ≤ 2ϵ_{j+1} from K_j, and x_t = lim_j x_t^{(j)} exists for every t, with |x_t−x_t^{(j)}| ≤ 2ϵ_{j+1} for t ≤ n_j. K_∞ is a limit of continua and has more than one point, so it is a continuum, and x_t∈K_∞. Let K be the union of K_∞ and the bounded components of ℂ∖K_∞. This is a continuum with connected complement, and ‖P‖_K = ‖P‖_{K_∞} for every polynomial P. By the choice of the ϵ_j, |w_t(x_t)| ≥ e^{−6}‖w_t‖_K for all t ≥ 1, so (x_t) is an infinite τ_0-Leja sequence of K, and min_{k<n_j}|w_{n_j}′(x_k)| ≤ 2n_j^{−j}‖w_{n_j}‖_K for all j ≥ 2. Let A>0. For j ≥ A+1, j ≥ 2, the right side is ≤ n_j^{−A}‖w_{n_j}‖_K. As n_j ≥ j, these are infinitely many n = n_j. For such n let k<n be an index with |w_n′(x_k)| ≤ n^{−A}‖w_n‖_K, and z∈K with |w_n(z)| = ‖w_n‖_K. (The points x_t are different, since w_t(x_t) ≠ 0.) Then Λ_n ≥ |w_n(z)|/(|z−x_k||w_n′(x_k)|) ≥ n^A/diam K. This is more than the claimed bound τ_0n^A/diam K. ∎

## 8. Points that decide the validity (for a checker)
1. *Lemma 1.* All zeros of the first polynomial lie on the boundary of a connected set K, and the potential −log|w| ≈ β on K is prescribed. β may be any harmonic function near E, here a finite sum of logarithms with charges off E. The only price is N ≥ (C·sup|β|/η)³, and η is bounded from below by the corridor.
2. *Proposition 4.* The maximum of |w_t| on the whole connected set K is controlled by the free places. The function g is subharmonic because each second point y_c is paired with a charge a_c. The condition at ∞ is: number of free sites > m. It holds as long as there are unvisited zeros.
3. *Proposition 5, Steps 3 and 4.* The circles around 0 and around the zeros cross K. Lemma 5 bounds the circular means of h by a value off E; without it the argument of the disconnected case could not be used. The number 20 log M in Step 4 comes from the spacing δ_l ≤ 2M^{−20}r and must beat constants that depend on p, K̃, G, k_1; so M is chosen last.
4. *Order of the constants:* B_0, B, C_1, p_0 (absolute); A and K̃ (for Claim 2 this includes the previous domain and ρ); p, depending on A only; G; k_0, k_1, κ_1; M; N.

## 9. Checks made and not made
- After writing I re-read Sections 1–7 line by line with the aim to refute them. Corrected on this occasion: Step 5 of Proposition 5 (an unvisited zero just outside the circle had to be excluded; now Step 4 is used with k_1+1), a missing lower bound for δ_l (now (3.5)), and a constant in Step 1. I know of no gap now. This was my own reading; there is no other reader yet.
- Numerical test of the algebra in Section 2 (p = 16, M = 6, B = 8, G = 14, 400 random states and free sites): the formulas for ℓ_* that follow from (2.1) hold with an error ≤ 2·10^{−4}(1+k), which is the expected size C_pe^{−G}. With B = 8 the gain per layer can be smaller than 2, so B has to be large, as assumed.
- Numerical test of the constant in Proposition 4 in the simplest case (closed disc, w = z^{48}−1, no sites; search over sets of unvisited zeros): largest value of max_K V − A_z found: 0.24; proved bound: 1.6.
- Not tested: Lemma 5, Proposition 5 and the complete process. The sets of the proof are far too large for a computation.
- (Q1)–(Q3) are quoted from the paper named above; I read their proofs there and found them correct. (Q1) was also checked numerically for α = 2/√p, p = 6, 8, …, 58 and p = 100, 200, 400, 1000, 2000.
- Not examined: other values of τ_0, exact Leja sequences (τ = 1), novelty, the constructor's text.

Finished: Wednesday 30 December 2026, 01:35 PM PT.
