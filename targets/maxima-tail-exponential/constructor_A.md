Curated by Paata Ivanisvili

# Constructor A — target `maxima-tail-exponential` (problem N067(b)): the tail of the number of basins at a local maximum is exponential

Started 02:22 PT, finished 02:58 PT, December 22, 2026. Status: claimed, audit pending.

## 1. Result box

> f is the Gaussian entire function, U = log|f| − ½|z|², M(p) the number of basins of the gradient flow whose closure contains the local maximum p, A(p) the set of points whose gradient curve starts at p, P⁰ the Palm probability of the local maxima.
>
> **Theorem 1.** P⁰{M ≥ m} ≥ e^{−Cm} for all m ≥ 1, with an absolute constant C.
>
> With the verified upper bound of `targets/basin-counts-chains` this is the order of decay: **e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm}**, that is, −log P⁰{M ≥ m} ≍ m. This answers part (b) of N067. (Known before: e^{−Cm log m} ≤ P⁰{M ≥ m} ≤ Ce^{−cm}.)
>
> **Theorem 2.** e^{−Ca} ≤ P⁰{|A(p)| ≥ a} ≤ Ce^{−ca} for a ≥ 1.
>
> **Theorem 3 (deterministic).** For every a ≥ 1 there is an entire function F with Fock norm² ≤ Ca and a connected compact set S with |S| ≥ a such that every entire f which is close to F near S (in a sense that costs a factor e^{−Ca} in probability) has no zeros and exactly one critical point in S, a nondegenerate maximum p at bounded distance from 0, and S∖{p} ⊂ A(p). (Exact form: `blind_statements_A.md`.)

*Main idea.* A *crest* is a curve along which U is almost constant and across which U = −(distance)²; e^{z²/2} has the crest ℝ. A long crest needs small slopes and is expensive per unit length; this gave the factor log m before. Here many crests are arranged as a tree: side crests branch off a crest, side crests of the side crests branch off these, and so on. Every passage from a crest to a side crest costs a drop of U of a fixed size δ. The new point is that these drops need not lead to great depth: *the root of the tree is put at the height δJ, J the number of generations, and the crests of the last generation at height 0.* Great height is expensive (|f|e^{−|z|²/2} = e^{δi} costs e^{2δi} per unit area), but there are few high crests: a crest of generation i serves an area of order (2K)^i with a length of order (2K)^{i/2}, K the number of side crests on each side. So the total cost is of the order of the area as soon as (2K)^{1/2} > e^{2δ}. The difficulty is that a crest with 2K > e^{4δ} side crests must still be monotone, so each side crest may disturb it by less than e^{−4δ}. This is achieved by two devices: a start function for the side crests whose trace on the main crest is e^{−(2+ε)δ} (Section 4), and a choice of phases by which the disturbance is purely imaginary to first order, so that only its square e^{−(4+2ε)δ} counts (Section 5.3).

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 3 | [proved], §§4–7 |
| Theorem 1, lower bound; Theorem 2, lower bound | [proved] from Theorem 3, §8 |
| Upper bounds | from `targets/basin-counts-chains`, Theorem 2 (verified there) and |A(p)| ≤ πM(p) |
| Order of N067(b) | [proved] (lower bound new, upper bound verified before) |
| Constants | not explicit |
| N066 (neighbours of a basin) | nothing claimed |

## 3. Notation

|g|_♭(z) = |g(z)|e^{−|z|²/2}, U_g = log|g|_♭. For w ∈ ℂ and |τ| = 1 put (𝒯_{w,τ}g)(z) = g(τ̄(z−w))·exp(zw̄−|w|²/2); then |𝒯_{w,τ}g|_♭(z) = |g|_♭(τ̄(z−w)). For an entire function g put g*(z) = conj g(z̄); |g*|_♭(z) = |g|_♭(z̄).

φ(u) = (2π)^{−1/2}e^{−u²/2} and Φ(z) = ∫_{−∞}^zφ, entire functions. Moving the path of integration, for real a, b,

(3.1) |φ(a−ib)| = φ(a)e^{b²/2}, |Φ(a−ib)| = |∫_{−∞}^aφ(t−ib)dt| ≤ e^{b²/2}Φ(a).

X is a large parameter, which will finally be a fixed absolute constant; we assume X²/20 ∈ ℕ. C, c > 0 are absolute constants independent of X, C_X depends only on X. "For X large" is used finitely often. Fixed notation:

n = X²/10 (an even integer), t_1 = (2 log X)^{1/2}, t_2 = t_1+1, **δ = (X+t_1)²**, **K = ⌈e^{4.1X²}⌉**, κ_* = e^{−4.2X²}.

So X² ≤ δ ≤ 1.01X² for X large. *Ascending flow* means the flow of ∇U, *inward* always refers to it. For an analytic function M without zeros and U = −y²+log|M(ζ)|, ζ = x+iy, m = M'/M:

(3.2) U_x = Re m, U_y = −2y−Im m; critical points: M'+2iyM = 0.

## 4. The start function

Let α = 0.95, ν = 0.1, e_0 = 1/5.7 (so 2αe_0 = 1/3 = ν/0.3), and

θ(w) = −α[(w−1−e_0)²−e_0²] + ν log((1.3−w)/0.3), ϑ(u,v) = Re θ(u+iv) = −α[(u−1−e_0)²−v²−e_0²] + 0.05 log(((1.3−u)²+v²)/0.09).

Since X²ν = n is an even integer, ω(ζ) := ω_0 exp(−α[(ζ−X−e_0X)²−e_0²X²])·((1.3X−ζ)/(0.3X))^n is entire, |ω(Xw)| = ω_0e^{X²ϑ(w)} for all w, ω(Xw) = ω_0e^{X²θ(w)} off [1.3,∞), and ω ≥ 0 on ℝ. The constant ω_0 > 0 is chosen such that ∫_ℝω = 1. Let

Ψ(ζ) = ∫_{−∞}^ζω, λ = ω/Ψ, ℓ = log ω.

Ψ is entire, real and increasing on ℝ, from 0 to 1.

**Lemma 4.1.** (a) θ(1) = θ'(1) = 0, θ''(w) = −1.9−0.1(1.3−w)^{−2}. (b) ϑ(u,0) ≤ −0.1 for u ≥ 1.3 and ϑ(u,0) ≤ −u²/10 for u ≥ 2. (c) ϑ(0,v) ≤ −1.13+0.98v². (d) ϑ(u,v)−v² ≤ 0.15−0.03(v²+u_−²), u_− = max(0,−u). (e) y²−v²+ϑ(y,v) ≤ −0.02−0.01v² for |y| ≤ 0.51. (f) If u ≥ 0 and |v| ≤ u/20, then ϑ(1+u,v) ≤ −min(0.8u²,0.065), and ϑ(1+u,v) ≤ −(1+u)²/10 if u ≥ 1. (g) ∂_uϑ ≥ 1 for u ≤ 0.51, and ∂_uϑ ≤ 2.5 for |u| ≤ 0.1. (h) ϑ(−u,v) ≤ −1.9−0.95u² for u ≥ 0.49, |v| ≤ 0.51.

*Proof.* (a) θ'(1) = 2αe_0−ν/0.3 = 0. (b) For u > 1.3, g(u) = ϑ(u,0) is concave on (1.3,∞) with critical point u = 1.3+e_0, because e_0(e_0+0.3−e_0) = 0.3e_0 = ν/(2α); the value is −α(0.09−e_0²)+ν log(e_0/0.3) = −0.0563−0.0536 < −0.1. For u ≥ 2, h = g+u²/10 is concave with h(2) = −0.6167+0.0848+0.4 < 0 and h'(2) = −1.5667+0.1429+0.4 < 0. (c) ϑ(0,v) = −α(1+2e_0)+αv²+ν log(13/3)+0.05 log(1+v²/1.69) ≤ −0.95−0.3333+0.1467+(0.95+0.0296)v². (d) By log z ≤ z/28−1+log 28 with z = ((1.3−u)²+v²)/0.09, the logarithmic term is ≤ 0.1167+0.0199((1.3−u)²+v²). So ϑ−v² ≤ −0.95(u−1−e_0)²+0.0199(1.3−u)²−0.0301v²+0.0293+0.1167. The first two terms are together ≤ 0.001, and ≤ −0.9(1+|u|)² for u ≤ 0. (e) y²−v²+ϑ(y,v) = 0.05y²+2.2333y−1.2833−0.05v²+0.05 log(((1.3−y)²+v²)/0.09) (use 2α(1+e_0) = 2.2333, α(1+2e_0) = 1.2833). This is increasing in y for |y| ≤ 0.51, as its derivative is ≥ 2.18−0.1/0.79. At y = 0.51 it is ≤ −0.1313−0.05v²+0.05[(0.6241+v²)/(0.09·13.9)−1+log 13.9] ≤ −0.1313+0.0250+0.0816−0.01v². (f) We have ϑ(1+u,v) = −0.95(u²−v²)+u/3+0.05 log L, L = (1−u/0.3)²+v²/0.09 ≤ L_u := (1−u/0.3)²+u²/36. For u ≤ 0.25 put q = u/0.3 ≤ 5/6; then log L ≤ 2log(1−q)+q²/(400(1−q)²) ≤ −2q−q²+0.09q², so ϑ ≤ −0.9476u²−0.5u² ≤ −0.8u². For u ≥ 0.25 put a(u) = −0.9476u²+u/3, which decreases; L_u is convex, so on an interval log L_u is at most its larger value at the end points. On [0.25,0.35]: ≤ 0.0242+0.05 log 0.0313 < −0.14. On [0.35,0.45]: ≤ 0.0007+0.05 log 0.256 < −0.067. On [0.45,0.52]: ≤ −0.0418+0.05 log 0.546 < −0.07. On [0.52,0.6]: ≤ −0.0829+0.0006. On [0.6,0.8]: ≤ −0.141+0.05 log 2.80 < −0.08. On [0.8,1]: ≤ −0.339+0.05 log 5.48 < −0.2. For u ≥ 1: a(1)+0.05 log 5.48 < −0.52 < −0.4, and the derivative of a(u)+0.05 log L_u is ≤ −1.895u+0.334+0.15 < −(1+u)/5. (g) ∂_uϑ = −1.9(u−1−e_0)−0.1(1.3−u)/((1.3−u)²+v²), and the last fraction is in [0,1/(1.3−u)]. (h) The logarithmic term is ≤ 0.05[2.42+log((1.3+u)²+0.27)] ≤ 0.121+0.1 log(1.5+u) ≤ 0.171+0.1u, and −0.95[(u+1+e_0)²−v²−e_0²] ≤ −0.95u²−2.23u−1.31+0.28; at u ≥ 0.49 the sum is ≤ −0.95u²−1.9. ∎

**Lemma 4.2.** For X large: (a) ½ ≤ ω_0 ≤ 0.8, Ψ(X) ≥ 0.3. (b) |Ψ(ζ)| ≤ e^{X²ϑ(ζ/X)} for Re ζ ≤ 0.51X. (c) |Ψ(ζ)|e^{−y²} ≤ Ce^{0.15X²−0.03(y²+x_−²)}, ζ = x+iy ∈ ℂ. (d) If x ≥ X and |y| ≤ (x−X)/20, then |ω(ζ)| and |1−Ψ(ζ)| are ≤ 2e^{−0.8(x−X)²}+2Xe^{−0.065X²} for x ≤ 2X and ≤ e^{−x²/10} for x ≥ 2X. (e) If x ≥ 10X² and |y| ≤ 3X² with |y| ≤ x/4, then |1−Ψ(ζ)| ≤ e^{−x²/2}.

*Proof.* (a) For |t| ≤ 1 and X large −3.2 ≤ θ'' ≤ −1.9 near w = 1, so ω_0e^{−1.6t²} ≤ ω(X+t) ≤ ω_0e^{−0.95t²}; ∫_{−1}^1e^{−1.6t²}dt = 1.29…, so ω_0 ≤ 0.8, and Ψ(X) ≥ ½·0.64. By (a) and (b) of Lemma 4.1, 1 = ∫ω ≤ ω_0(∫e^{−0.95t²}dt+CXe^{−0.1X²}) ≤ 1.9ω_0. (b) By (g) |ω(x'+iy)| ≤ |ω(x+iy)|e^{−X(x−x')} for x' ≤ x ≤ 0.51X, and Ψ(x+iy) = ∫_{−∞}^xω(x'+iy)dx'; so |Ψ(ζ)| ≤ |ω(ζ)|/X. (c) Integrate |ω(x'+iy)| over x' ∈ (−∞,x]; by the proof of Lemma 4.1(d) the exponent contains −0.9(x'/X−1−e_0)²X² and, for x' < 0, −0.9(1+|x'|/X)²X². (d) 1−Ψ(ζ) = ∫_x^∞ω(x'+iy)dx', and the half-line stays in the region of Lemma 4.1(f). (e) In this region ϑ(u,v) ≤ −0.95((u−1.2)²−v²)+0.03+0.05 log(12u²) ≤ −0.6u². ∎

**Lemma 4.3.** Let X large, X/2 ≤ x ≤ X+t_2 and |y| ≤ 2/X. (a) 0 < λ(x) ≤ 1.2X, λ decreases, 1.95X ≤ 2x+λ(x) ≤ 2.2X; λ(x) ≤ 3e^{−0.95(x−X)²} for x ≥ X. (b) λ is analytic near x+iy, |λ(x+iy)−λ(x)| ≤ 8|y|; Im λ(x+iy) has the sign of −y, and |Im λ(x+iy)| = (1+o(1))|y||λ'(x)|, uniformly as X → ∞. (c) If x ≥ X+t_1−1, then |λ(x+iy)| ≤ X^{−1.5} and |λ(x+iy)−λ(x)| ≤ X^{−1}|y|.

*Proof.* On (−∞,1.1X] we have −ℓ''(x) = 1.9+0.1(1.3−x/X)^{−2} ∈ [1.9,4.4], and |ℓ'''| ≤ C/X in the complex 1-neighbourhood of this half-line. λ' = λ(ℓ'−λ). For ζ near x put

J(ζ) = Ψ(ζ)/ω(ζ) = ∫_0^∞e^{A(ζ,u)}du, A(ζ,u) = ℓ(ζ−u)−ℓ(ζ) = −∫_0^uℓ'(ζ−s)ds.

For real x let p = ℓ'(x), β = −ℓ''(x). Then A(x,u) = −pu−½βu²+O(u³/X), and A(x,u) ≤ −pu−0.95u². If p ≥ 0, the part u ≥ log X of the integrals below is negligible; if p < 0, then x−X ≤ t_2, |p| ≤ 4.4t_2, and the part u ≥ 5t_2 is negligible. In the remaining range u³/X = o(1). Hence, with J_0 = ∫_0^∞e^{−pu−βu²/2}du, J = J_0(1+o(1)) and ∫ue^{A}du = (1+o(1))∫ue^{−pu−βu²/2}du, uniformly. Integration by parts gives β∫ue^{−pu−βu²/2}du = 1−pJ_0. With z = p/√β, J_0 = β^{−1/2}/h(z), where h(z) = φ(z)/Φ(−z) is the hazard rate of the normal law, h' = h(h−z) ∈ (0,1); so

(4.1) λ(x)²∫_0^∞ue^{A(x,u)}du = (1+o(1))h'(z) ≤ 1+o(1).

(a) Integrating by parts, 1−pJ = ∫_0^∞(ℓ'(x−u)−p)e^{A}du ≥ 0, so λ ≥ ℓ' and λ' ≤ 0; and 1−pJ ≤ 4.4∫ue^Adu, so −λ' = (1−pJ)/J² ≤ 4.5. Hence ℓ' ≤ λ ≤ ℓ'+4.5/λ. For ½ ≤ w = x/X ≤ 1, 2x+ℓ'(x) = X(2w+θ'(w)) and 2w+θ'(w) = 0.1w+2.2333−0.1/(1.3−w) decreases from 2.158 to 2. So 1.99X ≤ 2x+λ ≤ 2.16X+5 for X/2 ≤ x ≤ X, and λ(X/2) ≤ 1.2X. For x ≥ X, λ(x) ≤ ω(x)/Ψ(X) ≤ 3e^{−0.95(x−X)²} ≤ 3, and 2X ≤ 2x+λ ≤ 2X+2t_2+3.

(b) A(x+iy,u) = A(x,u)+iyb(u)+O(y²u/X) with b(u) = −∫_0^uℓ''(x−s)ds ∈ [1.9u,4.4u]. As |y| ≤ 2/X, |y|u = o(1) in the relevant range, so |J(x+iy)−J(x)| ≤ 4.5|y|∫ue^{A(x,u)}du(1+o(1)) = o(J(x)), J(x+iy) ≠ 0, and Im J(x+iy) = y(1+o(1))∫b(u)e^{A(x,u)}du = y(1+o(1))(1−pJ(x)), because b(u) = ℓ'(x−u)−p. As −λ'(x) = (1−pJ)/J², this gives the statement on Im λ = −Im J/|J|². By (4.1) |λ(x+iy)−λ(x)| ≤ 4.6|y|λ(x)²∫ue^{A}du ≤ 5|y|. (c) λ(x) ≤ 3e^{−0.95(t_1−1)²} = 3X^{−1.9}e^{1.9t_1−0.95} ≤ X^{−1.7}, and λ(x)²∫ue^Adu = λ(x)·(∫ue^A/∫e^A) ≤ λ(x)(x−X+1+o(1)) ≤ X^{−1.5}. ∎

## 5. The tree of crests

**5.1. Geometry.** For j ≥ 0 let D_j = X⌈20X√(j+1)⌉. Define lengths L_i, half-widths H_i and, for i ≥ 1, junction points x^{(i)}_1 < … < x^{(i)}_K by

H_0 = 0, L_0 = X³, and for i ≥ 1: H_i = L_{i−1}, x^{(i)}_l = H_{i−1}+D_{i+1}+(l−1)(2H_{i−1}+D_i), L_i = x^{(i)}_K+H_{i−1}+D_i.

All these numbers are multiples of X (X³ is, as X² ∈ ℕ). N_i := L_i/X, so N_i ≥ X². We have L_1 = KD_1+D_2, and for i ≥ 2, 2KL_{i−2} ≤ L_i = 2KL_{i−2}+KD_i+D_{i+1} ≤ 3KL_{i−2} for X large, because D_{i+1} ≤ L_{i−2}/2. Hence

(5.1) L_i ≤ C_X(3K)^{i/2}, L_i ≤ e^{2.2X²(i+1)} (i ≥ 0).

(The second estimate: L_0 = X³, L_1 ≤ e^{4.2X²}, and 3K ≤ e^{4.2X²}.)

**5.2. Amplitudes and crest functions.** Let 𝒥_i = {x^{(i)}_l/X : l ≤ K} ⊂ ℕ for i ≥ 1, 𝒥_0 = ∅, and

κ^{(i)}_j = (1+j)^{−2}+N_i^{−1}+κ_*Σ_{j'∈𝒥_i}e^{−0.02X²(j−j')²} (0 ≤ j < N_i), κ^{(i)}_{N_i} = 1,

R_i(z) = Σ_{j=0}^{N_i}κ^{(i)}_jΦ(j−z/X), **G_i(z) = e^{z²/2}Ψ(z)R_i(z).**

The segment [0,L_i] is called the crest of G_i. Since Kκ_* ≤ 2e^{−0.1X²}, Σ_jκ_j^{(i)} ≤ 1+π²/6+1+0.01 < 4.

**Lemma 5.1.** Let X be large, 0 ≤ x ≤ L_i−X, j(x) an integer nearest to x/X with j(x) ≤ N_i−1, z = x+iy. (a) 0.8 ≤ R_i(x) ≤ 4, −R_i'(x) ≥ 0.35κ^{(i)}_{j(x)}/X; hence −R_i'(x)/R_i(x) ≥ 0.08κ^{(i)}_{j(x)}/X. (b) |R_i(z)| ≤ e^{y²/2X²}R_i(x) for all x ∈ ℝ, and R_i(x) ≤ 4e^{−(x−L_i)²/2X²} for x ≥ L_i. (c) For |y| ≤ 0.51X: |R_i(z)| ≥ ½, and r := R_i'/R_i satisfies |r(z)| ≤ 1/X, |r'(z)|, |r''(z)| ≤ C/X²; so |Im r(z)| ≤ C|y|/X². (d) If i ≥ 1, j' ∈ 𝒥_i and |z−j'X| ≤ 1.2X, then |R_i'(z)| ≤ X^{−2.9}.

*Proof.* (a) R_i(x) ≥ Φ(1) and R_i' = −X^{−1}Σκ_jφ(j−z/X) with φ(½) > 0.35. (b) (3.1) and Φ(−a) ≤ e^{−a²/2}. (c) We have −R_i'(x) = X^{−1}Σ_jκ_jφ(j−x/X). For 0 ≤ x ≤ 2X this is ≤ 0.5/X (κ_0, κ_1, κ_2, … are 1, ¼, 1/9, … up to O(X^{−2})), and R_i(x) ≥ 1.1. For 2X ≤ x ≤ L_i−X it is ≤ 0.3/X, and R_i(x) ≥ 0.84. By (3.1), |R_i'(x+iy)| ≤ e^{y²/2X²}|R_i'(x)| ≤ 1.14|R_i'(x)|; so |R_i(z)| ≥ R_i(x)−0.51·1.14·X|R_i'(x)| ≥ 0.8, respectively ≥ 0.66, and |r(z)| ≤ 1/X in both cases. The bounds for the derivatives are obtained in the same way, each derivative giving a factor X^{−1}. As r is real on ℝ, |Im r(z)| ≤ |y| sup|r'|. (d) x^{(i)}_1 ≥ D_2 ≥ 28X², so j' ≥ 28X; near j' we have κ_j ≤ CX^{−2}+N_i^{−1}+2κ_* ≤ CX^{−2}, and the other terms (small j, and j = N_i, for which L_i−x_l ≥ D_i) carry factors φ(j−z/X) with |j−Re z/X| ≥ 10X. ∎

**Lemma 5.2.** |G_i|_♭(ζ) ≤ e^{X²/4}exp(−dist(ζ,[0,L_i])²/(2X²)) for all ζ ∈ ℂ, X large.

*Proof.* |e^{ζ²/2}|_♭ = e^{−y²}. By Lemma 4.2(c) and Lemma 5.1(b), |G_i|_♭(ζ) ≤ Ce^{0.15X²}exp(−0.03(y²+x_−²)+y²/(2X²)−(x−L_i)_+²/(2X²)). ∎

**5.3. The functions F_i.** Let 𝒯_{i,l} = 𝒯_{w,τ} with w = x^{(i)}_l, τ = i (imaginary unit), so that 𝒯_{i,l} moves the positive real axis to the half-line x^{(i)}_l+i[0,∞). Put

F_0 = G_0, **F_i = G_i + s_i, s_i = i·e^{−δ}Σ_{l=1}^K[𝒯_{i,l}F_{i−1}+(𝒯_{i,l}F_{i−1})*]** (i ≥ 1).

All F_i are entire. G_i* = G_i, and (i(h+h*))* = −i(h+h*), hence

(5.2) G_i* = G_i, s_i* = −s_i; *s_i takes imaginary values on ℝ*, and |F_i*|_♭(z) = |F_i|_♭(z̄).

For J ≥ 0 let **F = F^{(J)} = e^{δJ}F_J**. Unfolding the recursion, F is a sum of functions G_c, one for each *crest* c. The crests form a tree: one root of generation J, and each crest of generation i ≥ 1 has 2K *children* of generation i−1, for every junction point an *up child* 𝒯_{i,l}(…) and a *down child* (𝒯_{i,l}(…))*; the up and the down child at the same junction are *twins*. So there are (2K)^{J−i} crests of generation i. For a crest c of generation i there is an isometry g_c of ℂ (a composition of the motions z ↦ x_l+iz and of reflections z ↦ z̄) with

(5.3) |G_c|_♭(g_c(ζ)) = A_c|G_i|_♭(ζ), A_c = e^{δi} ≥ 1.

Let Σ_c = g_c([0,L_i]). *Two crests are called adjacent if they are equal, or parent and child, or twins.*

**Lemma 5.3.** If c, c' are not adjacent and have generations i, i', then dist(Σ_c,Σ_{c'}) ≥ D_{max(i,i')}.

*Proof.* All crests of F_i lie in the rectangle [0,L_i]×[−H_i,H_i]: by induction the child at the l-th junction with its descendants lies in [x_l−H_{i−1},x_l+H_{i−1}]×[0,L_{i−1}] or in the mirror image. Moreover the descendants of a child c_1 (generation i−1) of a crest c (generation i), c_1 itself excluded, have distance ≥ x^{(i−1)}_1−H_{i−2} = D_i from the line containing Σ_c. So the claim holds if c' is a descendant of c, but not a child. If neither is a descendant of the other, let c_0, of generation j > max(i,i'), be their last common ancestor. If they belong to children at different junctions of c_0, their distance is ≥ 2H_{j−1}+D_j−2H_{j−1} = D_j. If they belong to twins, then one of them, say c', is not itself a twin, so it has distance ≥ D_j from the line containing Σ_{c_0}, and c lies on the other side of this line. ∎

**Lemma 5.4.** Let X be large, c a crest of generation i and dist(z,Σ_c) ≤ 2X. Then Σ|G_{c'}|_♭(z) ≤ e^{−100X²(i+1)}, the sum over all crests c' not adjacent to c.

*Proof.* The crests of generation j, grouped into pairs of twins, form segments with mutual distances ≥ 1. So at most C(k+1)² of them meet the disc of radius k around z. By Lemmas 5.2, 5.3 and δ ≤ 2X², with D = D_{max(i,j)}−2X ≥ 18X²√(max(i,j)+1), the crests of generation j contribute at most Σ_{k≥D−1}C(k+1)²e^{2X²j+X²/4−k²/(2X²)} ≤ e^{2X²j+X²/4−150X²(max(i,j)+1)}. Sum over j. ∎

**5.4. The local form of F near a crest.** For every crest c_1, of generation i_1, the sum of the functions of c_1 and of all its descendants is a constant multiple of a function obtained from F_{i_1} by motions 𝒯 and reflections *; so, after a reflection of the plane if necessary, and up to a factor B with |B|_♭ = const·(the effect of a motion), it is F_{i_1} = G_{i_1}+s_{i_1} in the coordinate z_1 = g_{c_1}^{−1}(z).

Let c be a crest of generation i, not the root, c_1 its parent, x_l = x_l^{(i+1)} the junction. If c is a down child, we apply a further reflection: F_{i+1}* = G_{i+1}−s_{i+1}, and in F_{i+1}* the child c is at the place of an up child, because s_{i+1} is symmetric under h ↔ h*. So in all cases c appears as the term ±ie^{−δ}𝒯_{i+1,l}F_i in G_{i+1}±s_{i+1}. Put z_1 = x_l+iζ, ζ = x+iy. Then 𝒯_{i+1,l}F_i(z_1) = e^{z_1x_l−x_l²/2}F_i(ζ), and since z_1²/2 = z_1x_l−x_l²/2−ζ²/2, G_{i+1}(z_1) = e^{z_1x_l−x_l²/2}e^{−ζ²/2}(ΨR_{i+1})(x_l+iζ). Dividing by ±ie^{−δ}e^{z_1x_l−x_l²/2}e^{ζ²/2}, and using |e^{z_1x_l−x_l²/2}|e^{−|z_1|²/2} = e^{−|ζ|²/2} and |e^{ζ²/2}|e^{−|ζ|²/2} = e^{−y²}, we get

(5.4) |F|_♭(z) = A_c e^{−y²}|M(ζ)|, M = ΨR_i + s̃ + P + n,

- P(ζ) = ∓i·e^{δ−ζ²}(ΨR_{i+1})(x_l+iζ), the parent;
- s̃(ζ) = e^{−ζ²/2}·i e^{−δ}Σ_l[𝒯_{i,l}G_{i−1}+(𝒯_{i,l}G_{i−1})*](ζ), the children of c (s̃ = 0 if i = 0); *s̃* = −s̃, so s̃ is imaginary on ℝ*;
- n, the twin of c and all crests that are not adjacent to c.

If the sign in P is +, we replace ζ by ζ̄ and all functions by g ↦ g*; then ΨR_i does not change, s̃ becomes −s̃, and P becomes −ie^{δ−ζ²}(ΨR_{i+1})(x_l−iζ). So we may always assume

(5.5) M = ΨR_i ± s̃ + P + n, **P(ζ) = −i·e^{δ−ζ²}ρ(ζ)**, ρ(ζ) = (ΨR_{i+1})(x_l±iζ).

The coordinate ζ = x+iy obtained in this way is called the *coordinate of c*. If c is the root, take the original coordinate; then (5.4) holds with P = 0 and without a twin.

**Lemma 5.5.** Let X be large, x ≥ X/2−1, |y| ≤ 0.51X, and x ≤ L_i. (a) |n(ζ)| ≤ e^{−90X²(i+1)}+e^{−X²−x²/8X²}. (b) For x ≤ 2X², |P(ζ)| ≤ 5e^{δ−x²+y²+x²/2X²}; for x ≥ 2X², |P(ζ)| ≤ e^{−X²/8−x²/16X²}. If x ≤ 1.1X and |y| ≤ 2/X, then ρ = ρ_0(1+O(X^{−1.5})) with ρ_0 = R_{i+1}(x_l) ∈ [0.8,4], and |ρ'/ρ| ≤ X^{−2.5}. (c) |s̃(ζ)| ≤ e^{−X²}; and for |y| ≤ 2, |s̃(ζ)| ≤ E(x) := e^{−2.12X²−0.018 d(x)²}, d(x) = min_l|x−x^{(i)}_l|.

*Proof.* (a) Non-adjacent crests: Lemma 5.4, A_c ≥ 1 and e^{y²} ≤ e^{X²/3}. The twin contributes to M the function ie^{−δ}e^{−ζ²/2}(…), of modulus |ΨR_i|(−ζ̄) (it is the mirror image of c in the line x = 0). For x ≤ 2X² this is ≤ 4e^{y²/2X²}e^{X²ϑ(−x/X,y/X)} ≤ 5e^{−1.9X²−0.95x²} for x ≥ 0.49X, by Lemma 4.2(b), 4.1(h); for x ≥ 2X² use Lemma 5.2: e^{y²}e^{X²/4−x²/2X²} ≤ e^{−X²−x²/8X²}. (b) x_l±iζ has real part ≥ 27X² and imaginary part ±x; for x ≤ 2X², Lemma 4.2(e) and 5.1(b) give |ρ| ≤ 1.1·4·e^{x²/2X²}. For x ≥ 2X² use Lemma 5.2 for the parent: |P| ≤ e^{y²}e^{δ+X²/4−x²/2X²} with δ ≤ 1.01X², y² ≤ 0.27X². The last statement follows from Lemma 5.1(d), R_{i+1}(x_l) ≥ 0.8 and Lemma 4.2(e). (c) At ζ = x_l+t+iy, l-th junction of c, the first term of the l-th bracket gives e^{−δ}|e^{η²}Ψ(η)R_{i−1}(η)| with η = −i(t+iy) = y−it, because −(ζ−x_l)² = η². By Lemma 4.2(b), 4.1(e) and 5.1(b) this is ≤ 4e^{−δ}exp(−0.02X²−0.01t²+t²/2X²); the second term is the same with −y. Since δ ≥ X² and the junctions have distances ≥ D_1, the first claim follows. For |y| ≤ 2, Lemma 4.1(c),(g) give y²−t²+X²ϑ(y/X,−t/X) ≤ 4−1.13X²−0.02t²+5X. ∎

## 6. The set S and the ascending flow

**6.1. Definition of S.** Let c be a crest of generation i, not the root. In the coordinate ζ = x+iy of c (5.4) put

y_+(x) = (0.1/X)(2−x/X), y_−(x) = −(1.1/X)(1+(X+t_2−x)/(10X)) (X/2 ≤ x ≤ X+t_2),

*neck* 𝒩_c = {X/2 ≤ x ≤ X+t_2, y_−(x) ≤ y ≤ y_+(x)},

*strip* 𝒲_c = {X+t_2 ≤ x ≤ L_i−X, −h_−(x) ≤ y ≤ h_+(x)}, h_±(x) = min(X/2, |y_±(X+t_2)|+(x−X−t_2)/25),

and S_c = 𝒩_c ∪ 𝒲_c. For the root let S_c = 𝒲_c = {X+3/2 ≤ x ≤ L_J−X, |y| ≤ h(x)} with h(x) = 0.1/X for x ≤ X+t_2 and h(x) = min(X/2, 0.1/X+(x−X−t_2)/25) for x ≥ X+t_2. We identify these sets with their images in the plane, and S = S^{(J)} is the union of all S_c.

If c is a child of c_1 at the junction x_l, then the side {x = X/2} of 𝒩_c lies on the line at distance X/2 from the crest of c_1, that is, on the boundary of 𝒲_{c_1}: there h_± = X/2, because x_l ≥ 28X² > 15X. So S is connected. By Lemma 5.3 and the choice of D_j the sets S_c are otherwise disjoint. Every crest of generation 0 contributes an area ≥ X·(X³−16X) ≥ X³, so

(6.1) |S^{(J)}| ≥ (2K)^J.

**6.2. Perturbations.** Put ε_c = e^{−10X²(i+1)} for a crest c of generation i. Let S_c⁺ be the closed ¼-neighbourhood of S_c, and

(6.2) *let f be an entire function with |f−F|_♭ ≤ ε_c on S_c⁺ for all crests c.*

In the coordinate of c we write, as in (5.5), |f|_♭ = A_ce^{−y²}|M_f(ζ)|, where now M_f = M+(contribution of f−F). By A_c ≥ 1 the additional term has modulus ≤ ε_ce^{y²} on S_c⁺. We include it in n. So from now on M stands for M_f, U = U_f, and by Lemma 5.5(a)

(6.3) M = ΨR_i ± s̃ + P + n, |n(ζ)| ≤ e^{−9X²(i+1)}+e^{−X²−x²/8X²} on S_c⁺.

By Cauchy's estimate on discs of radius 0.2/X, |n'| is at most 5X times such a bound. The statements on U below are those of (3.2).

**Proposition 6.1 (neck).** Let X be large, c not the root. On 𝒩_c M has no zeros and U has no critical points. On the upper side y = y_+(x) and on the lower side y = y_−(x) of 𝒩_c the ascending flow points into 𝒩_c, strictly.

*Proof.* Write C = ΨR_i, a = P'/P, b = C'/C = λ+r, Δ = P/C, w = Δ/(1+Δ), d = |Δ|. By (5.5) and Lemmas 5.1(c), 5.5(b)

a = −2ζ+r_P, |r_P| ≤ X^{−2.5}, |r| ≤ 1/X, |Im r| ≤ C|y|/X²,

a−b = −Λ−iμ, Λ = 2x+Re(b−r_P), μ = 2y+Im(b−r_P).

On 𝒩_c, |y| ≤ 1.17/X. By Lemma 4.3, Λ ∈ [1.94X,2.21X], and |2y+Im b| ≤ 8|y|, |μ| ≤ 10/X. As (log Δ)' = a−b, arg Δ changes along vertical lines at the rate −Λ. On the real axis arg Δ = −π/2+arg ρ = −π/2+O(X^{−1.5}). So

(6.4) arg Δ(x+iy) = −π/2−ψ+O(X^{−1.5}), ψ/y ∈ [1.94X,2.21X].

For y_−(x) ≤ y ≤ y_+(x) ≤ 0.15/X we have −2.6 ≤ ψ ≤ 0.34, so arg Δ ∈ [−1.92,1.04], Re Δ ≥ −0.35d, and

(6.5) |1+Δ| ≥ 0.93, |1+Δ| ≥ 0.93d, |w| ≤ 1.1.

*Size of Δ.* d = e^{δ−x²+y²}|ρ|/(|Ψ||R_i|), and |ρ| ≥ 0.79, |R_i(ζ)| ≤ 4.1, |Ψ(ζ)| ≤ ∫_{−∞}^x|ω(x'+iy)|dx' ≤ e^{2.3y²}Ψ(x) ≤ 1.1, because X²(ϑ(u,v)−ϑ(u,0)) ≤ 0.95y²+0.05y²/(1.3−u)² ≤ 2.3y². Hence

(6.6) d ≥ 0.17e^{(X+t_1)²−x²}; so d ≤ 3 implies x ≥ X+t_1−2/X, and x ≤ X implies d ≥ X³.

*Reduction.* By (6.5), |P+C| ≥ 0.93 max(|P|,|C|). For x ≤ X+t_1, |P| ≥ 0.79e^{(X+t_1)²−x²} ≥ 0.79; for x ≥ X+t_1, |C| ≥ (Ψ(X)−0.01)·0.8 ≥ 0.23. So |P+C| ≥ 0.2 on 𝒩_c, and M = P+C+n_1 with n_1 = n±s̃, |n_1|+|n_1'| ≤ e^{−X²/2}. So M ≠ 0, and M'/M = m+O(e^{−X²/3}), m = (P'+C')/(P+C) = b+w(a−b). Therefore

(6.7) U_x = Re b−Λ Re w+μ Im w+O(e^{−X²/3}), U_y = Λ Im w−(2y+Im b)(1−Re w)−Im r_P·Re w+O(e^{−X²/3}).

(For U_y: Im m = Im b−Λ Im w−μ Re w and μ = 2y+Im b−Im r_P.)

*The case d ≥ 1.* We claim U_x ≤ −0.2X on the two sides. If x ≤ X, then w = 1+O(X^{−3}) and U_x = Re a+O(1) ≤ −0.9X. If x ≥ X, then |b| ≤ 3.1, and Re w = (d²+Re Δ)/|1+Δ|² ≥ (d²−0.35d)/(1+d)² ≥ 0.16, so U_x ≤ 3.1−0.16·1.94X+11/X+O(e^{−X²/3}).

*Upper side.* We have to show U_y−y_+'U_x < 0, y_+' = −0.1/X². Here ψ ∈ [0.17,0.34], so sin(arg Δ) ≤ −0.9 and Im w = d sin(arg Δ)/|1+Δ|² ≤ −0.9d/|1+Δ|²; 0.09/X ≤ y ≤ 0.15/X.
(A) d ≥ 1. |1−w| = 1/|1+Δ|, d/|1+Δ| ≥ ½, so U_y ≤ |1+Δ|^{−1}(−0.9·1.94X·½+1.2/X)+3X^{−2.5} ≤ 3X^{−2.5}, and −y_+'U_x ≤ −0.02/X. The sum is negative.
(B) 2X^{−2} ≤ d ≤ 1. Now |λ| ≤ X^{−1.5} and, by Lemma 4.3(c), |2y+Im b| ≤ 3y ≤ 0.45/X. If d ≤ 0.1, U_y ≤ −0.9·1.94X·d/1.21+0.5/X+3X^{−2.5} ≤ −2.3/X; if d ≥ 0.1, U_y ≤ −0.9·1.94X·0.08+1/X ≤ −0.1X. And |y_+'U_x| ≤ (0.1/X²)(2/X+1.1·2.21X+11/X) ≤ 0.5/X. The sum is negative.
(C) d < 2X^{−2}. Then Im w ≤ 0, |w| ≤ 3X^{−2}, 2y+Im b ≥ 1.9y, so U_y ≤ −1.8y+X^{−2.5}·X^{−1} ≤ −0.15/X, and |y_+'U_x| ≤ (0.1/X²)(2/X+7/X). The sum is negative.

*Lower side.* We have to show U_y−y_−'U_x > 0, y_−' = 0.11/X². Here −1.17/X ≤ y ≤ −1.1/X, ψ ∈ [−2.6,−2.13], arg Δ ∈ [0.55,1.04], so sin(arg Δ) ≥ 0.5, Re Δ > 0, |1+Δ| ≥ 1, Im w ≥ 0.5d/|1+Δ|², 0 < Re w < 1.
(A) d ≥ 1. U_y ≥ |1+Δ|^{−1}(0.5·1.94X·½−8·1.17/X)−3X^{−2.5} ≥ −3X^{−2.5}, and −y_−'U_x ≥ 0.02/X. The sum is positive.
(B) 8X^{−2} ≤ d ≤ 1. |2y+Im b| ≤ 3|y| ≤ 3.6/X. If d ≤ 0.1: U_y ≥ 0.97X·8X^{−2}/1.21−3.6/X−… ≥ 2/X; if d ≥ 0.1: U_y ≥ 0.97X·0.08−4/X. As −Λ Re w ≤ 0, −y_−'U_x ≥ −(0.11/X²)(2/X+10/X). The sum is positive.
(C) d < 8X^{−2}. 2y+Im b ≤ −1.9|y|, 1−Re w ≥ 0.9, Im w ≥ 0, so U_y ≥ 1.7|y|−X^{−2.5} ≥ 1.8/X, and −y_−'U_x ≥ −X^{−2}·C/X. The sum is positive.

*No critical points.* By (3.2) a critical point in 𝒩_c satisfies P(a+2iy)+C(b+2iy)+n_1'+2iyn_1 = 0; as a+2iy = −2x+r_P,

(6.8) Δ·(2x−r_P) = b+2iy+O(e^{−X²/2}/|C|).

Since |C| ≥ e^{−0.4X²} on 𝒩_c (|Ψ(ζ)| = |ω(ζ)||J(ζ)| ≥ ½Ψ(x) ≥ ½Ψ(X/2) = ½ω(X/2)/λ(X/2), and θ(½) > −0.31), the error is ≤ e^{−0.1X²}. The right side is ≤ 1.3X, so d ≤ 1.4, hence x ≥ X+t_1−1. There b = λ+r, |λ| ≤ X^{−1.5}, and by Lemma 5.1(a),(c) Re r ≤ −0.08·0.25/X+C/X³ ≤ −0.019/X. So the right side has real part ≤ −0.018/X, and its imaginary part is 2y(1+O(1/X))+O(e^{−0.1X²}). Since |arg(2x−r_P)| ≤ X^{−3}, we get, with (6.4),

−d sin(ψ+O(X^{−1.5})) = Re Δ ≤ −0.008/X², −d cos(ψ+O(X^{−1.5})) = Im Δ = (y/x)(1+O(1/X))+O(X^{−3}·d)+O(e^{−0.1X²}).

The first relation and −2.6 ≤ ψ ≤ 0.34 give ψ ≥ −CX^{−1.5}, d ≥ 0.02/X². If ψ ≥ 0, then y ≥ 0 and the left side of the second relation is ≤ −0.9d ≤ −0.018/X², while the right side is ≥ −X^{−2.9}·d−…; a contradiction. If −CX^{−1.5} ≤ ψ < 0, then 0 > y ≥ −CX^{−2.5}, so the right side is O(X^{−3.5}), again a contradiction. ∎

**Proposition 6.2 (strip).** Let X be large and c any crest. On 𝒲_c, for the root on 𝒲_c∩{x ≥ X+t_2}, M has no zeros and U has no critical points. On the sides y = h_+(x), y = −h_−(x) (y = ±h(x) for the root), x ≥ X+t_2, and on the right side x = L_i−X, the ascending flow points strictly into 𝒲_c.

*Proof.* Let X be so large that t_2 ≥ 4. On the 0.1-neighbourhood of 𝒲_c∩{|y| ≤ X/2} we have |y| ≤ 1.1/X+0.11+(x−X−t_2)/25 ≤ (x−X)/20, because t_2/25 ≥ 0.16 and x−X ≥ t_2−0.1. So Lemma 4.2(d) applies there. Put M_0 = ΨR_i, M = M_0(1+σ), σ = (±s̃+P+n)/M_0, g = M_0'/M_0 = λ+r.

*Size of the terms.* (i) By Lemma 4.2(d), in this neighbourhood |ω(ζ)|, |1−Ψ(ζ)| ≤ 2e^{−0.8(t_2−0.1)²}+2Xe^{−0.065X²} ≤ X^{−1.6} for x ≤ 2X (0.8(t_2−0.1)² ≥ 1.6 log X+t_1), and ≤ e^{−x²/10} for x ≥ 2X. So |Ψ| ≥ 0.9, |M_0| ≥ 0.4, and |λ|, |λ'|, |λ''| ≤ X^{−1.5} (Cauchy). (ii) |P|+|P'| ≤ e^{−X}. More precisely, for x ≤ 2X² Lemma 5.5(b) gives the exponent δ−x²+y²+x²/2X²; write x = X+t_1+τ, τ ≥ 1; for x ≤ 3X it is ≤ −2Xτ−τ²+(τ+t_1)²/300+5 ≤ −Xτ−2 log X, and for 3X ≤ x ≤ 2X², where δ ≤ 0.113x² and y² ≤ 0.03x², it is ≤ −x²/2. For x ≥ 2X², |P| ≤ e^{−X²/8−x²/16X²}. (iii) |s̃|, |s̃'| ≤ e^{−X²/2}, |n|, |n'| ≤ e^{−X²/2} by Lemma 5.5(c), (6.3). So |σ|, |σ'| ≤ e^{−X/2}, and M ≠ 0.

*The sides.* M'/M = g+σ'/(1+σ). |Im g(ζ)| ≤ X^{−1.5}·1{x ≤ 2X}+e^{−x²/11}+C|y|/X² by (i) and Lemma 5.1(c). On the sides |y| ≥ 0.09/X, so |Im g|+2|σ'| ≤ 0.2|y|, and U_y·sgn y ≤ −1.8|y| ≤ −0.16/X. Also |U_x| ≤ |g|+2|σ'| ≤ 1.1/X, and the sides are graphs with slopes of modulus ≤ 1/25. Since 1.1/(25X) < 0.16/X, the flow points inward.

*The right side.* Let x = L_i−X, b = y/X, |b| ≤ ½. Then R_i(z) = Φ(1−ib)+O(X^{−2}) and −XR_i'(z) = φ(1−ib)+O(X^{−2}), since κ_j ≤ CX^{−2} for the j < N_i with |N_i−j| ≤ X and the other terms are negligible. φ(1−ib) = φ(1)e^{b²/2}e^{ib}, |Φ(1−ib)−Φ(1)| ≤ 0.5·0.242·e^{1/8} ≤ 0.14, so |arg φ(1−ib)−arg Φ(1−ib)| ≤ ½+0.17 and −Re r ≥ X^{−1}(0.242/0.99)cos(0.67)−CX^{−3} ≥ 0.1/X. The other contributions to U_x are ≤ e^{−X/2}+e^{−x²/11}. So U_x < 0.

*No critical points.* For real x with X+t_2 ≤ x ≤ L_i−X and j = j(x), Lemma 5.1(a) gives r(x) ≤ −0.08κ_j/X, and 0 ≤ λ(x) ≤ 0.04κ_j/X: κ_j ≥ (2+x/X)^{−2} always; λ(x) ≤ 1.2ω(x), and ω(X+t) ≤ 0.8e^{−0.95t²} ≤ X^{−1.9} for t_2 ≤ t ≤ X/4, ω(x) ≤ 3e^{−0.05X²} for 1.25X ≤ x ≤ 2X, ω(x) ≤ e^{−x²/10} for x ≥ 2X (Lemma 4.2(d)). Hence

(6.9) g(x) ≤ −2q(x), q(x) := 0.02κ^{(i)}_{j(x)}/X.

Let ζ = x+iy ∈ 𝒲_c be a critical point. From U_y = 0, 2y = −Im g(ζ)−Im(σ'/(1+σ)), and |Im g(ζ)| ≤ |y| sup|g'| ≤ ½|y|; so |y| ≤ 2|σ'(ζ)| ≤ e^{−X/3}. Let S_k = S_k(x) = sup_{|y'| ≤ 1}|∂_ζ^k(s̃/M_0)(x+iy')|, k = 0,1,2 (|M_0(x+iy')| ≥ 0.4 for |y'| ≤ 2: for x ≤ 1.1X because |ω(x+iy')| ≤ e^{2.3y'²}ω(x) ≤ X^{−1.8}, for x ≥ 1.1X by Lemma 4.2(d)), and N_0 = |P|+|P'|+|n|+|n'| at ζ. s̃/M_0 is imaginary on ℝ, by (5.2), so its derivative is imaginary on ℝ too, and |Re(s̃/M_0)'(ζ)| ≤ |y|S_2. Therefore

|Re(σ'/(1+σ))(ζ)| ≤ |y|S_2+C(S_0+N_0)(S_1+N_0)+CN_0, |y| ≤ C(S_1+N_0), Re g(ζ) ≤ g(x)+Cy²,

(6.10) U_x(ζ) ≤ −2q(x)+C(S_0+S_1+S_2)²+CN_0.

By Lemma 5.5(c) and Cauchy's estimates, S_0+S_1+S_2 ≤ CE(x)e^{0.04 d(x)+1} ≤ Ce^{−2.12X²−0.017d(x)²}, so the square is ≤ Ce^{−4.24X²−0.034d(x)²}. If i ≥ 1, let j' ∈ 𝒥_i be such that d(x) = |x−j'X| and k = |j(x)−j'|. Then d(x) ≥ X(k−½)_+ and κ_{j(x)} ≥ κ_*e^{−0.02X²k²} = e^{−4.2X²−0.02X²k²}. For all integers k ≥ 0,

0.04+0.034(k−½)_+²−0.02k² ≥ 0.02 (values for k = 0,1,2,3: 0.04, 0.0285, 0.0365, 0.0725; increasing for k ≥ 2),

hence C(S_0+S_1+S_2)² ≤ Ce^{−0.02X²}κ_{j(x)} ≤ ½q(x). If i = 0, s̃ = 0. As to N_0: κ_{j(x)} ≥ N_i^{−1} and (5.1) give q(x) ≥ 0.02/L_i ≥ e^{−2.3X²(i+1)}, and q(x) ≥ 0.02(2+x/X)^{−2}/X; comparing with (6.3), (ii) we see CN_0 ≤ ½q(x). So U_x(ζ) ≤ −q(x) < 0, a contradiction. ∎

**Proposition 6.3 (root).** Let c be the root and 𝒲' = 𝒲_c∩{x ≤ X+t_2} = [X+3/2,X+t_2]×[−0.1/X,0.1/X]. For X large M has no zeros in 𝒲'; on the left side the ascending flow points into 𝒲', on the sides y = ±0.1/X it points into 𝒲', and every critical point of U in 𝒲' is a nondegenerate local maximum.

*Proof.* Now P = 0 and there is no twin, so |σ|, |σ'|, |σ''| ≤ e^{−X²/2} by Lemma 5.5(c) (the junctions are far away) and (6.3), and |M_0| ≥ 0.2. On the left side λ(x) ≥ ω(X+3/2) ≥ ½e^{−1.6·9/4} ≥ 0.01 and |r| ≤ 1/X, and |λ(ζ)−λ(x)| ≤ 8|y| ≤ 1/X; so U_x > 0. For t = x−X ∈ [3/2,t_2] we have −ℓ'(x) ∈ [1.9t,3.2t] and λ(x) ≤ 0.8e^{−0.95t²}/Ψ(X+3/2) ≤ e^{−0.95t²} (Ψ(X+3/2) ≥ 1−0.8∫_{3/2}^∞e^{−0.95t²}dt−e^{−0.05X²} ≥ 0.95), so 0 ≤ −λ'(x) = λ(λ−ℓ') ≤ e^{−0.95t²}(1+3.2t) ≤ 0.7. By Lemma 4.3(b), |Im λ(x+iy)| ≤ 0.8|y|. So on y = ±0.1/X, U_y·sgn y ≤ −2|y|+0.8|y|+C|y|/X²+e^{−X²/3} < 0. Let ζ be a critical point in 𝒲'. As above |y| ≤ e^{−X²/3}·C, and U_x = 0 gives g(x) = λ(x)+r(x) = O(e^{−X²/3}), so λ(x) ≥ −r(x)−… ≥ 0.01/X by Lemma 5.1(a). Now U_xx−iU_xy = (M'/M)' = g'+O(e^{−X²/3}), U_yy = −2−U_xx, and g'(x) = λ(ℓ'−λ)+r' ≤ −1.9·(3/2)·0.01/X+C/X² < 0, |g'(x)| ≤ 0.7+C/X², Im g'(ζ) = O(|y|). So the Hessian is negative definite. ∎

## 7. Proof of Theorem 3

Fix X, once and for all, so large that everything in Sections 4–6 holds. From now on C may depend on this X. Let a ≥ 1, and let J ≥ 0 be minimal with (2K)^J ≥ a; so (2K)^J ≤ 2Ka. Let F = F^{(J)}, S = S^{(J)}, and let S_1,…,S_r be the sets S_c, ε_j the numbers ε_c = e^{−10X²(i_c+1)}.

**(iii)** is (6.1) and the connectedness of S.

**(iv)** Let f satisfy (6.2). By Propositions 6.1–6.3 f has no zeros in S, and every critical point of U in S lies in the part 𝒲' of the root strip and is a nondegenerate local maximum. In particular the critical points in S are isolated, so finite in number, and they satisfy |p| ≤ 2X.

*S is invariant under the ascending flow.* The boundary of the compact set S is contained in the union of the sides of the necks and strips named in Propositions 6.1–6.3: the lines x = X+t_2 are inside S_c, and the side {x = X/2} of a neck 𝒩_c is contained in the boundary of the parent's strip 𝒲_{c_1}, so its relative interior is in the interior of S. At each point q ∈ ∂S, ∇U(q) points strictly into one of the sets E ∈ {𝒩_c,𝒲_c,𝒲'} that contain q: at the two end points of the side {x = X/2} this holds for E = 𝒲_{c_1}, by Proposition 6.2; at the points where a side changes its slope (for x = X+t_2, where a side of 𝒩_c or 𝒲' meets a side of 𝒲_c, and where h_± reaches X/2) and at the corners on the right sides and on the left side of 𝒲', ∇U points strictly to the inner side of both lines, hence into S_c. So an ascending curve that is at q ∈ ∂S at time t_0 is in S for t_0 ≤ t ≤ t_0+η. Hence an ascending curve that starts in S stays in S.

As S contains no zeros of f and is compact, ascending curves that start in S exist for all positive times. The limit set of such a curve is a nonempty connected set of critical points in S, so it is one point, a nondegenerate local maximum. So S is the disjoint union of the sets of attraction (in S) of the finitely many critical points in S; these sets are relatively open in S. S is connected, so there is exactly one critical point p in S, and every ascending curve that starts in S converges to p. In other words the gradient curve through any point of S∖{p} starts at p.

**(i)** By (5.3) and Lemma 5.2, |F|_♭(z) ≤ e^{X²/4}Σ_cA_ce^{−d_c(z)²/2X²}, d_c(z) = dist(z,Σ_c). By Lemma 5.3, if two crests of generations j < j' that are not adjacent have distance ≤ k from z, then D_{j'} ≤ 2k; so the crests with d_c(z) ≤ k belong to at most C(1+k²) generations, and in each generation there are at most C(k+1)² of them. So Σ_ce^{−d_c(z)²/2X²} ≤ C for all z, and by the Cauchy–Schwarz inequality

∫|F|_♭² dA ≤ C Σ_cA_c²∫e^{−d_c²/2X²}dA ≤ CΣ_cA_c²(L_{i_c}+1) ≤ CΣ_{i=0}^J(2K)^{J−i}e^{2δi}L_i ≤ C(2K)^JΣ_i(e^{2δ}(3K)^{1/2}/(2K))^i,

using (5.1). Since K ≥ e^{4.1X²}, e^{2δ}(3K)^{1/2}/(2K) ≤ e^{2δ−2.05X²} = e^{−0.05X²+4Xt_1+2t_1²} ≤ ½ for X large. So ∫|F|_♭²dA ≤ C(2K)^J ≤ Ca.

**(ii)** Let ϱ_c = 4X(i_c+1)^{1/2}; then ϱ_c² = 16X²(i_c+1) ≥ log(1/ε_c). S_c⁺ is contained in the ϱ_c/2-neighbourhood of Σ_c, so it is covered by at most L_{i_c}/ϱ_c+2 ≤ L_{i_c} discs of radius ϱ_c, and

Σ_cL_{i_c}ϱ_c⁴ ≤ CΣ_i(2K)^{J−i}(i+1)²L_i ≤ C(2K)^JΣ_i(i+1)²((3K)^{1/2}/(2K))^i ≤ Ca. ∎

## 8. Probability: Theorems 1 and 2

**Lemma 8.1.** Let ε_j ∈ (0,1), and let S_j⁺, j ≤ r, be compact sets such that S_j⁺ is covered by q_j discs of radius ϱ_j ≥ 1 with ϱ_j² ≥ log(1/ε_j). Then P{|f|_♭ ≤ ε_j on S_j⁺ for all j} ≥ exp(−CΣ_jq_jϱ_j⁴).

*Proof.* Let D(w,ϱ) be one of the discs and ε the corresponding number. By translation (fact 4) f(w+z)e^{−zw̄−|w|²/2} = Σ_kξ_k(w)z^k/√k!, where (ξ_k(w))_k is a sequence of independent standard complex Gaussian variables, and |f|_♭(w+z) ≤ Σ_k|ξ_k(w)||z|^ke^{−|z|²/2}/√k!. Let k_0 = ⌈40ϱ²⌉ and consider the conditions

(8.1) |Re ξ_k(w)| ≤ η_k, |Im ξ_k(w)| ≤ η_k, with η_k = ε/(4(k_0+1)) for k ≤ k_0, η_k = e^{k/4} for k > k_0.

They imply |f|_♭ ≤ ε on D(w,ϱ): r^ke^{−r²/2}/√k! ≤ 1 for all r, k, so the terms k ≤ k_0 give at most ε/2; for k > k_0 and |z| ≤ ϱ, |z|^k/√k! ≤ (eϱ²/k)^{k/2} ≤ (e/40)^{k/2} ≤ e^{−1.3k}, so these terms give at most 2Σ_{k>k_0}e^{−1.05k} ≤ 4e^{−40ϱ²} ≤ ε/2. The product of the probabilities of the conditions (8.1) is ≥ (cε/ϱ²)^{2(k_0+1)}·Π_{k>k_0}(1−2e^{−e^{k/2}})² ≥ exp(−Cϱ⁴), because log(1/ε) ≤ ϱ². The conditions (8.1) for all discs together are conditions |X_i| ≤ c_i on a centred Gaussian family; by Šidák's inequality (for finitely many conditions, then by monotone limits) the probability that all hold is at least the product. ∎

**Proof of the lower bounds.** Let a ≥ 1, F, S, S_j, ε_j from Theorem 3, and ℬ = {g entire: |g|_♭ ≤ ε_j on S_j⁺ for all j}, ℬ = −ℬ. If F = Σa_kz^k/√k!, then Σ|a_k|² = (1/π)∫|F|_♭²dA ≤ Ca. By the shift inequality and Lemma 8.1

P{f ∈ F+ℬ} ≥ e^{−Ca}P{f ∈ ℬ} ≥ e^{−C'a}.

If f ∈ F+ℬ has the almost sure properties of fact 2, then by Theorem 3(iv) U has a local maximum p with |p| ≤ C_0 and |A(p)| ≥ |S| ≥ a. With Q = [−C_0,C_0]² we get

P⁰{|A(p)| ≥ a} = (3π/|Q|)·E #{p ∈ Q : |A(p)| ≥ a} ≥ (3π/|Q|)e^{−C'a} ≥ e^{−C''a}.

For a = πm, fact 3 gives M(p) ≥ |A(p)|/π ≥ m on the same event, so P⁰{M ≥ m} ≥ e^{−Cm}. ∎

**Upper bounds.** P⁰{M ≥ m} ≤ Ce^{−cm} is fact 1; and |A(p)| ≤ πM(p) gives P⁰{|A(p)| ≥ a} ≤ P⁰{M ≥ a/π} ≤ C'e^{−c'a}. ∎

## 9. Remarks

1. *Why the root may be high.* The older construction (one long crest at height 0) needs slopes ≤ C/L over a length L, which costs log L per unit area. The heuristics recorded in `basin-counts-chains`, Section 8, suggested that branching does not help, because each branching costs a drop bounded below, so that m basins would be reached only at depth log m. This overlooks that the maximum p itself can be as high as δJ = c log m: P⁰ sees this only as one event, and |f(p)|e^{−|p|²/2} = e^{δJ} has the affordable cost e^{2δJ} ≤ m^{1−c'}.
2. *Why (2K)^{1/2} > e^{2δ}.* A crest of generation i with its descendants covers a rectangle L_i×2L_{i−1}, so L_iL_{i−1} ≈ (2K)^i, and its own cost e^{2δi}L_i must be small compared with this area for large i.
3. *Role of the phases.* On a crest, |1+iσ| = 1+O(σ²) for real σ. With real (constructive) interference of the side crests the disturbance of the main crest would be of first order, e^{−2.13X²}, and no crest could carry more than e^{2.13X²} side crests; e^{4X²} are needed. The factor i shifts the passage from the side crest to the main crest sideways by about π/(4X), see (6.4).
4. *Role of ν.* With ν = 0 (a Gaussian start function) one gets at best the trace e^{−δ−αX²}, whose square is e^{−4X²+…}: not enough. The zero of order n of ω at 1.3X, on the side crest and behind its start, improves the exponent from α < 1 to 1.136.

## 10. Edge cases and checks

- J = 0: F = G_0 is one crest of length X³; S is its strip; p lies near X+(2 log X/3)^{1/2}.
- The constant C in Theorem 1 is enormous (it contains 2K ≈ e^{4.1X²} with X at least several hundred). Only the order of the exponent is claimed.
- Consistency with the upper bound: the event of Theorem 3 has probability ≤ Ce^{−c|S|} by fact 1; indeed every unit area of S costs a constant factor.
- The interval condition for K: 2K ≥ e^{4δ}·(large) and Kκ_* small require 4 < 4.1 < 4.2 and δ/X² → 1; the disturbance requires 4.2 < 2·2.12.
- Numerics (evidence only; `code_A/check_start.py`, `check_neck.py`, outputs in `code_A/output.txt`): the numbers of Lemma 4.1 (θ(0) = −1.13670, the bump behind 1.3: −0.1099, sup(ϑ−v²) = 0.1005, the wedge and strip bounds) and, for X = 30, 60, 120, 300 and ratios ρ/R_i = 0.3, 1, 5, the flow on the boundary of the neck and the absence of zeros of ∇U in it: |∇U| ≥ 0.22/X on a grid of the neck, inward components ≥ 0.1/X on the upper and 0.11/X on the lower side.
- `check_flow.py` (X = 10, one main crest, two pairs of side crests at 150 and 300, δ = 147.6): ascending curves that start in the strips of an up child and of a down child follow the side crest, are shifted sideways by 0.064 (up child: to the right; down child: to the left; the prediction is about π/(2·2.1X) = 0.075), rise through the neck from U = −146.6 to U ≈ 0.3–0.5, and then follow the main crest towards the root with slowly increasing U. (X = 10 is far too small for the estimates; δ and the necks are already of the right kind.)

## 11. Match with the sheet

Sheet N067, part (b): "Determine the order of decay of P⁰{M > m} as m → ∞" (Nazarov–Sodin–Volberg, §12.3: "It is also interesting to look at the decay of the tails of M."). **Answered**: −log P⁰{M > m} is of order m. Together with part (a) (E⁰M < 8, verified earlier) both parts of N067 have an answer. Not answered: the existence and value of lim m^{−1}log P⁰{M > m}. N066 (tail of the number of neighbours of a basin) is not touched: there N separatrices have to converge to one zero, and the present construction makes many curves start at one maximum.

## 12. Literature and novelty

Read: Nazarov–Sodin–Volberg (2007) in full, the project's targets `basin-counts-chains`, `maxima-basin-tails`, papers `gef-basins`, `basin-tails`. No bound for the tail of M is in print (searches of the project of 6, 21 and 22 December 2026: works citing [NSV] and Abreu 2022; "connectivity of the cosmic web"; Morse–Smale complexes of Gaussian fields). The crest e^{z²/2} (or z^ne^{z/R}) is from [NSV], Section 9; superpositions of coherent states along curves are standard. The tree of crests with heights growing towards the root, the start function with zeros behind the start, and the imaginary phases seem to be new. Verdict: Theorems 1–3 (lower bounds) NEW AS FAR AS WE CAN TELL.

## 13. Where an auditor should attack

1. Section 5.4 and (5.5): the local form, in particular the factor −i in P, the statement that s̃ is imaginary on the crest for *all* children together, and the reduction of down children and of the sign to one case.
2. Proposition 6.1: the sign discussion on the two sides of the neck in the cases (A)–(C), and "no critical points".
3. Proposition 6.2, (6.10): second order in s̃, first order only in P, n; the comparison of (S_0+S_1+S_2)² with κ_j (exponents −4.24X²−0.034d² against −4.2X²−0.02X²k²).
4. Lemma 4.1 (c), (e), (f), (h) and Lemma 4.2: these numbers carry the construction.
5. Lemma 5.3–5.5: that nothing else is near a crest; twins; the far range x ≥ 2X² of the parent's function.
6. Section 7: invariance of S at the corners, and the use of connectedness for the uniqueness of p.
7. Lemma 8.1: Šidák's inequality for infinitely many conditions at several centres.

## 14. Proposed text for the sheet

```latex
\textbf{Part (b): the tail is exponential (third pass; claimed, audit pending).} There are absolute constants $C,c>0$ such that for
every $m\ge1$
\[
e^{-Cm}\ \le\ \P^0\{M\ge m\}\ \le\ Ce^{-cm},
\]
so $-\log\P^0\{M\ge m\}$ is of order $m$. (The upper bound was proved before; the lower bound replaces $e^{-Cm\log m}$.)
\emph{Proof in brief.} If $A(p)$ is the set of points whose gradient curve starts at the maximum $p$, then $M(p)\ge|A(p)|/\pi$. So it suffices
to find, with probability at least $e^{-Ca}$, a maximum with $|A(p)|\ge a$. One takes $f$ close to a function $F$ whose modulus
$|F|e^{-|z|^2/2}$ is concentrated on a tree of line segments (crests): every crest of generation $i$ has height $e^{\delta i}$ and carries $2K$ side
crests of generation $i-1$. The ascending curves lead from the side crests to the main crests and finally to the root $p$. A crest of
generation $i$ costs $e^{2\delta i}$ per unit length, but it has length about $(2K)^{i/2}$ and serves an area of about $(2K)^i$; so the total cost is
proportional to the area if $(2K)^{1/2}>e^{2\delta}$. That $2K>e^{4\delta}$ side crests do not produce new maxima on the main crest is achieved by a
suitable start function of the side crests and by a phase factor $i$, which makes their effect on the main crest of second order.
```

## Errata after the audit (22 December 2026)

Status: verified, see `AUDIT.md`; the line "claimed, audit pending" at the top describes the state of 02:58 PT. The text above is unchanged. The hostile audit asks for three corrections; none affects a claim.

- **F1 (Lemma 5.5(a), twin, x ≥ 2X²).** The estimate e^{y²}e^{X²/4−x²/2X²} ≤ e^{−X²−x²/8X²} fails by 0.0101X² in the exponent for x just above 2X². It is not needed: the bound 5e^{−1.9X²−0.95x²} for the twin follows from Lemmas 4.2(b) and 4.1(h) for all x ≥ 0.49X.
- **F2 (Section 10).** "X at least several hundred" describes the numerics, not the proof. Lemma 4.3(c), as it is written, needs log X ≥ 182. The constant C of Theorem 1 is absolute, but not explicit and extremely large.
- **F3 (Section 5.4).** Instead of "up to a factor B with |B|_♭ = const·(the effect of a motion)" read: in the coordinate z_1, |·|_♭ of the sum of the functions of c_1 and its descendants is a constant times |F_{i_1}|_♭.
- In the text proposed for the sheet (Section 14) the words "third pass; claimed, audit pending" are dropped.
