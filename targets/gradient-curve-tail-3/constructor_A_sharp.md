Curated by Paata Ivanisvili

# N064: the order of decay of the tail of the length of the gradient curve to the sink is exp(−R^{3/2}(log R)^{1/4})

Target `gradient-curve-tail-3`, sharp version. Constructor A. Tuesday 22 December 2026; started 23:15 PT on Monday, this version 00:10 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction). This answers Question 12.2 of [NSV].** For the length ℓ_z of the gradient curve from z to its sink there are absolute constants c > 0, R_0 with P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}) for R ≥ R_0. The project's verified Theorem D gives P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}). So −log P{ℓ_z > R} is of the exact order R^{3/2}(log R)^{1/4}. Not claimed: the existence or value of the limit of −log P{ℓ_z > R}/(R^{3/2}(log R)^{1/4}), and explicit constants in the upper bound.

The file `constructor_A.md` of this folder (weaker bound exp(−cR^{3/2}/log R)) is quoted as [A]; its Lemmas 1, 2, 4, 8, 9 and the computation of its §8, Case 2, are used here. Everything else is proved here.

---

## 1. Claims

> **Notation.** ξ_0, ξ_1, … independent standard complex Gaussian variables (density π^{−1}e^{−|u|²}); f(z) = Σξ_kz^k/√k!; U = log|f|−½|z|². Γ_z is the trajectory of dZ/dτ = −∇U(Z), Z(0) = z. Almost surely it ends at a zero a_z of f after a time τ_z < ∞; ℓ_z is its length. The laws of ℓ_z, τ_z do not depend on z. Λ(R) = −log P{ℓ_z > R}.
>
> **Theorem 1.** There are absolute constants c > 0, R_0 such that P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}) for all R ≥ R_0 and z ∈ ℂ.
>
> **Corollary 2.** There are absolute constants c, R_0' > 0 with cR^{3/2}(log R)^{1/4} ≤ Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for R ≥ R_0'. Equivalently, with absolute constants C, c > 0 and φ(R) = R^{3/2}(log(R+1))^{1/4}: ce^{−Cφ(R)} ≤ P{ℓ_z > R} ≤ Ce^{−cφ(R)} for all R ≥ 1.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved], §§3–9, using [A] and the cited theorems of Khavinson–Neumann and Beurling |
| Corollary 2 | [proved] from Theorem 1 and the verified Theorem D of `paper/gradient-curve-tail/main.tex` |
| Asymptotic constant | not claimed |

**Idea.** A curve of length R in {U ≤ −M} is either fast somewhere (this is excluded by the drop of U) or slow on most of its length: |∇U| ≤ R^{−1/10}. On the slow part f'/f is almost equal to z̄. If the slow part passed many times through a disc of radius √(log R) with few zeros, then a small rational perturbation of f'/f would have too many solutions of z̄ = r(z), against the theorem of Khavinson and Neumann (at most 5n−5 solutions for degree n; the theorem on gravitational lenses). So the slow passes are separated, on average, by √(log R), and the deep region around the curve has area ≥ cR√(log R) and costs MR√(log R); the time costs R²/M; the balance is R^{3/2}(log R)^{1/4}.

## 3. Facts and notation
[NSV] = F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935 (numbers of arXiv:math/0510654v3). C, c > 0 are absolute constants that may change; R is large; **ℒ = log R**. D(z,t) is the open disc, D̄(z,t) the closed one; n(E) is the number of zeros of f in E with multiplicity; ℋ¹ is length. We use the facts (F1)–(F7), the functions ρ, ρ*, V, formulas (3.1), (3.2) and Lemmas 1, 2, 4 of [A]. In short: T_zf(ζ) = f(z+ζ)e^{−ζz̄−|z|²/2} = Σξ_k(z)ζ^k/√k!, ρ = Σ2^{−k}|ξ_k(z)|², ρ* = Σ(2/3)^k|ξ_k(z)|², V = ½log ρ, and U ≤ V ≤ ½log ρ*. If ρ* ≤ e^{2b} on a disc Ω_b, then ϱ := (b−V)^{1/2} is 1-Lipschitz on Ω_b, and for z_0 ∈ Ω_b, s_0 ≥ max(4,ϱ(z_0)), D(z_0,18s_0) ⊂ Ω_b,
 (3.3) n(D(z_0,3s_0)) ≤ 120s_0².

**(KN)** (D. Khavinson, G. Neumann, *On the number of zeros of certain rational harmonic functions*, Proc. Amer. Math. Soc. 134 (2006) 1077–1085, DOI 10.1090/S0002-9939-05-08058-5, Theorem 1; read in arXiv:math/0401188v2.) If r is a rational function of degree n > 1, then #{ζ ∈ ℂ : r(ζ) = ζ̄} ≤ 5n−5.
**(BP)** (Beurling's projection theorem; J. B. Garnett, D. E. Marshall, *Harmonic Measure*, Cambridge 2005, Theorem III.9.2, p. 105; statement checked in lecture notes that follow the book.) If E ⊂ D̄(0,1)∖{0} is closed and E* = {|ζ| : ζ ∈ E}, then ω(ζ,E,D(0,1)∖E) ≥ ω(−|ζ|,E*,D(0,1)∖E*).
**(HL)** (Hardy–Littlewood.) For a measurable A ⊂ ℝ and η > 0, |{σ : |A∩(σ−ϑ,σ+ϑ)| ≥ 2ηϑ for some ϑ > 0}| ≤ 3|A|/η.

**The gradient field.** Off the zeros of f put L = f'/f. Then ∇U(z) = conj(L(z))−z, so
 (3.4) |∇U(z)| = |L(z)−z̄|.
Let X = −∇U. Off the zeros div X = 2. If L'(z) = |L'(z)|e^{−2iα}, then for real a, b
 (3.5) DX(z)[e^{iα}(a+ib)] = e^{iα}[(1−|L'(z)|)a+i(1+|L'(z)|)b].
(Proof: X(z) = z−conj(L(z)), so DX(z)[u] = u−conj(L'(z)u); insert u = e^{iα}(a+ib).)
We use this at points where |L'| is close to 1: then e^{iα} is the direction of a *ridge* of U, along which X changes little, and X expands across the ridge at the rate ≈ 2.

**Parameters.**
 b = 2ℒ, M = R^{1/2}ℒ^{−1/4}, M_1 = R^{3/5}, ε_1 = R^{−1/10}, η_0 = R^{−1/10}, η_1 = R^{−0.12}, Ω_b = D(0,R³).
κ_3 ∈ (0,1/400] is a small absolute constant, fixed in Lemma 4; K ≥ 16 is a large absolute constant, fixed at the beginning of §6. Neither depends on the other.

## 4. The good event and the slow part of the curve
By [A], (F1), let z = 0. Let 𝒴 be the event that (F2) of [A] holds and
 (E1) no gradient curve joins ∂Q(0,R²/4) to ∂Q(0,R²/2); (E2) τ_0 ≤ R²; (E3) ρ* ≤ e^{2b} on D(0,R³); (E4) |ξ_0(w)| ≥ e^{−R²} for w ∈ ℤ[i]∩D(0,R³); (E5) the part of Γ_0 on which U ≤ −M_1 has length ≤ R/8.

**Lemma 1.** P(𝒴^c) ≤ exp(−R^{1.55}).
*Proof.* (E1), (E2), (E4) as in [A], Lemma 10, with probability ≥ 1−e^{−cR²}. (E3): the proof in [A], Lemma 10, gives the bound CR⁶exp(−¼e^{2b}) = CR⁶exp(−R⁴/4). (E5): suppose (E1)–(E4) hold and the part Γ'' of Γ_0 with U ≤ −M_1 is longer than R/8. Apply [A], §8, Case 2, to Γ'' with M_1 in place of M and the present b, which satisfies b ≤ c_2M_1/log M_1 (only this and (E1)–(E4) are used there). The result is that a connected set 𝒢 ⊂ ℤ[i] with |𝒢| ≥ cR/ℒ meets D(0,R³) and |ξ_0| ≤ e^{−cM_1/ℒ} on it (Case 2a), or that an event of probability ≤ CR⁶e^{−cR²} occurs (Case 2b). By [A], Lemma 8, the former has probability ≤ CR⁶exp(−cM_1R/ℒ²) = CR⁶exp(−cR^{1.6}/ℒ²). ∎

**The middle arc.** Let 𝒴 hold and ℓ_0 > R. By (E1), Γ_0 ⊂ D(0,R²). Let x(σ), 0 ≤ σ < ℓ_0, be the parametrization of Γ_0 by arc length; x is injective and U(x(σ)) is strictly decreasing. Suppose that the part of Γ_0 with U > −M has length < R/2. Then the part with −M_1 < U ≤ −M is x([σ_a,σ_b]) (up to end points) with σ_b−σ_a ≥ R−R/2−R/8 = 3R/8. Put Γ^m = x([σ_a,σ_b)).

**Slow, good and regular parameters.** Let F = {σ ∈ [σ_a,σ_b] : |∇U(x(σ))| > ε_1}. As U drops by at most M_1 along Γ^m, ε_1|F| ≤ M_1, so |F| ≤ R^{0.7}. Let
 E_1 = {σ ∈ [σ_a+ℒ²,σ_b−ℒ²] : |F∩(σ−ϑ,σ+ϑ)| < 2η_0ϑ for all ϑ ∈ (0,ℒ²]}, F_1 = [σ_a,σ_b]∖E_1,
 E_2 = {σ ∈ [σ_a+ℒ²,σ_b−ℒ²] : |F_1∩(σ−ϑ,σ+ϑ)| < 2η_1ϑ for all ϑ ∈ (0,ℒ²]},
 E_3 = {σ ∈ E_2 : |∇U(x(σ))| ≥ R^{−3}, dist(x(σ),f^{−1}(0)) ≥ R^{−10}}.
Since F is relatively open, E_1∩F = ∅; so |∇U(x(σ))| ≤ ε_1 for σ ∈ E_1. By (HL), |F_1| ≤ 2ℒ²+3R^{0.7}/η_0 ≤ 4R^{0.8} and |[σ_a,σ_b]∖E_2| ≤ 2ℒ²+12R^{0.8}/η_1 ≤ 13R^{0.92}.
 (4.1) If σ_0 ∈ E_2 and |σ−σ_0| ≤ ℒ²/2, then there is σ' ∈ E_1 with |σ−σ'| ≤ 2η_1ℒ² ≤ R^{−0.119}
(the interval (σ−2η_1ℒ²,σ+2η_1ℒ²) lies in (σ_0−ℒ²,σ_0+ℒ²) and is longer than |F_1∩(σ_0−ℒ²,σ_0+ℒ²)|).
**|E_3| ≥ R/4.** Indeed the points with |∇U| < R^{−3} have length ≤ R^{−3}τ_0 ≤ 1/R. By the proof of [A], Lemma 7, every disc D(w,4), w ∈ D(0,R²+2), contains ≤ 5R² zeros, so there are ≤ CR⁶ zeros in D(0,R²+1), and by Lemma 2 below the points with |∇U| ≥ R^{−3} at distance < R^{−10} from them have total length ≤ CR⁶·R^{−10}·CR² ≤ 1.

## 5. Local structure of the slow part
In §§5–7, 𝒴 holds, ℓ_0 > R, and the middle arc is as in §4.

**Lemma 2 (length in a disc).** Let w ∈ D(0,R²+2) and R^{−10} ≤ t ≤ ℒ. Then ℋ¹({z ∈ Γ_0∩D(w,t) : |∇U(z)| ≥ R^{−3}}) ≤ Ct(n(D̄(w,4t))+ℒ).
*Proof.* This is [A], Lemma 7, for a disc of radius t; we indicate the changes. Let g = T_wf, W(ζ) = U(w+tζ) = log|g(tζ)|−½t²|ζ|², so |∇W(ζ)| = t|∇U(w+tζ)|. For |ζ| ≤ 15, |g(tζ)| ≤ ρ*(w)^{1/2}e^{3t²|ζ|²/4} ≤ e^{Cℒ²} ≤ e^R. By (E4) at a point of ℤ[i] nearest to w, max_{|η|≤1}|g(η)| ≥ e^{−R²}; as log max_{|η|=u}|g(η)| is convex in log u and ≤ R at u = e, it is ≥ −R³ at u = t if t ≥ R^{−10}. (If t > 1 this is trivial.) So there is ζ_1, |ζ_1| ≤ 1, with log|g(tζ_1)| ≥ −R³. Let β_1,…,β_n be the zeros of g(t·) in D̄(0,4), n = n(D̄(w,4t)); Jensen's formula with centre ζ_1 gives n ≤ 2R³. Write g(tζ) = Π(ζ−β_j)k(ζ). Then |k| ≤ e^R on D(0,6), |k(ζ_1)| ≥ e^{−R³}5^{−n} ≥ e^{−5R³}, and k has no zeros in D̄(0,4); Harnack's inequality for R−log|k| gives |k'/k| ≤ CR³ on D̄(0,3). With η = R^{−60} and N = ⌈Cℒ⌉ there is a polynomial Q of degree ≤ N, |k'/k−Q| ≤ η on D̄(0,1). Lemmas 5 and 6 of [A] hold for W_0(ζ) = Σlog|ζ−β_j|+Re∫_0^ζQ+c−½t²|ζ|² with the same proofs (in Lemma 6 of [A] choose L_0(ζ_0) = t²ζ̄_0, L_0'(ζ_0) = ½t²). The rest of the proof of [A], Lemma 7, applies with κ = tR^{−3} ≥ R^{−13}, δ = n+N+1 ≤ 3R³ and gives the length ≤ C(n+ℒ)+CR^{−60}δ³R^{13} ≤ C(n+ℒ) in the variable ζ. ∎

**Lemma 3 (harmonic measure of the slow part).** Let σ_0 ∈ E_1, x_0 = x(σ_0), R^{−1/100} ≤ ρ_o ≤ 1 and n(D̄(x_0,8ρ_o)) ≤ ℒ. The arc x(σ), σ ≥ σ_0, leaves D(x_0,ρ_o) at some σ_1 ≤ σ_0+ℒ²/2. Let E' = {x(σ) : σ_0 ≤ σ ≤ σ_1, |∇U(x(σ))| ≤ ε_1, |x(σ)−x_0| ≥ R^{−1/2}}. If R^{−1/4} ≤ |ζ−x_0| = ϑ ≤ ρ_o/2, then
 ω(ζ,E',D(x_0,ρ_o)∖E') ≥ 1−C(ϑ/ρ_o)^{1/2}−R^{−0.05}.
*Proof.* For R^{−1/2} ≤ u ≤ ρ_o the length of the arc up to its exit from D(x_0,2u) is ≤ C·2u(ℒ+ℒ)+1/R ≤ C_2uℒ, by Lemma 2 and because the points with |∇U| < R^{−3} have total length ≤ 1/R. This proves the first statement. Let E'* = {|x−x_0| : x ∈ E'} and 𝒢 = (R^{−1/2},ρ_o)∖E'*. If v ≥ R^{−1/2} and u ∈ 𝒢∩(v,2v), then all points of the arc at distance u from x_0 are fast (parameters in F). So |𝒢∩(v,2v)| is at most the length of the fast part of the arc before its exit from D(x_0,2v), which is ≤ |F∩(σ_0−C_2vℒ,σ_0+C_2vℒ)| ≤ 2C_2η_0vℒ. By (BP), scaled, the harmonic measure in question is ≥ ω(−ϑ,E'*,D(0,ρ_o)∖E'*). Brownian motion from −ϑ either leaves D(0,ρ_o) before it hits [0,ρ_o), with probability (4/π)arctan((ϑ/ρ_o)^{1/2}), or it first hits [0,ρ_o) in E'*, or it first hits it in [0,R^{−1/2}]∪𝒢. The distribution of the first hitting point of [0,∞) from −ϑ has the density ϑ^{1/2}/(πu^{1/2}(u+ϑ)), so the last event has probability at most
 (2/π)(R^{−1/2}/ϑ)^{1/2}+Σ_{v=2^jR^{−1/2}}ϑ^{1/2}(πv^{1/2}(v+ϑ))^{−1}2C_2η_0vℒ ≤ R^{−1/8}+Cη_0ℒ ≤ R^{−0.05}. ∎

**A bound for L.** If z ∈ D(0,R²+1) and dist(z,f^{−1}(0)) ≥ R^{−1/100}, then |L(z)| ≤ R³: with w ∈ ℤ[i], |w−z| ≤ 1, the proof of [A], Lemma 7, gives |L(z)−w̄| ≤ Σ|z−b_j|^{−1}+126R² with at most 5R² zeros b_j.

**Lemma 4 (zero-free discs).** If the absolute constant κ_3 > 0 is small enough, the following holds. Let σ_0 ∈ E_1, x_0 = x(σ_0), n(D(x_0,R^{−1/2000})) ≤ κ_3ℒ. Then f has no zeros in D(x_0,R^{−1/1000}).
*Proof.* Let K_5 be a large integer. The number of disjoint annuli {ϑ_{in} ≤ |ζ−x_0| < 2^{K_5}ϑ_{in}} with R^{−1/1000} ≤ ϑ_{in}, 2^{K_5}ϑ_{in} ≤ R^{−1/2000}/8, is ≥ ℒ/(1500K_5)−1. If κ_3 ≤ 1/(2000K_5), one of them contains no zero; fix it, ϑ_{out} = 2^{K_5}ϑ_{in}, ρ_o = ϑ_{out}/2, ϑ_* = 2^{−K_5/2}ϑ_{out}. Suppose that D(x_0,R^{−1/1000}) contains a zero. Then the number n_{in} of zeros in D(x_0,ϑ_{in}) satisfies 1 ≤ n_{in} ≤ κ_3ℒ, and ∫_{|ζ−x_0|=ϑ_*}(L−x̄_0)dζ = 2πi n_{in}, so max_{|ζ−x_0|=ϑ_*}|L−x̄_0| ≥ 1/ϑ_*. On the other hand let Φ(ζ) = (L(ζ)−x̄_0)Π((ζ−b_j)/ϑ_{out}), b_j the zeros in D(x_0,ϑ_{in}). Φ is holomorphic in D(x_0,ϑ_{out}), |Φ| ≤ R³+R² on |ζ−x_0| = ρ_o, and by (3.4) |Φ(x)| ≤ |x̄−x̄_0|+ε_1 ≤ ϑ_{out} on the set E' of Lemma 3. On |ζ−x_0| = ϑ_*, |Φ| ≥ |L−x̄_0|2^{−(K_5/2+1)n_{in}}. By Lemma 3 and the two-constants theorem, for some ω ≥ 1−C2^{−K_5/4}−R^{−0.05},
 1/ϑ_* ≤ 2^{(K_5/2+1)κ_3ℒ}ϑ_{out}^{ω}(2R³)^{1−ω}.
Since ϑ_* ≤ ϑ_{out} ≤ R^{−1/2000}, this gives 1 ≤ R^{(K_5/2+1)κ_3+4(1−ω)−(1+ω)/2000}. If K_5 is so large that 4(1−ω) ≤ 10^{−4} and then κ_3 so small that (K_5/2+1)κ_3 ≤ 10^{−4}, this is a contradiction. ∎

**Lemma 5 (regularity).** Let σ_0 and x_0 be as in Lemma 4.
(a) |L''| ≤ 2R^{0.003} on D(x_0,½R^{−1/500}), and ||L'(x_0)|−1| ≤ R^{−0.04}.
(b) If d = min(1,dist(x_0,f^{−1}(0))) ≥ ℒ^{−40}, then |L''| ≤ 8ℒ⁶/d on D(x_0,½dℒ^{−3}).
*Proof.* Put L_c = L−x̄_0. (a) By Lemma 4 we may use Lemma 3 with ρ_o = R^{−1/1000}/16, ϑ = R^{−1/500}. On E', |L_c| ≤ |x−x_0|+ε_1 ≤ 2ρ_o; on D(x_0,ρ_o), |L_c| ≤ 2R³. So on |ζ−x_0| = ϑ, hence on D(x_0,ϑ), log|L_c| ≤ log(2ρ_o)+(CR^{−1/2000}+R^{−0.05})·5ℒ ≤ log(3ρ_o). Cauchy's estimates give |L''| ≤ 8·3ρ_oϑ^{−2} ≤ 2R^{0.003} on D(x_0,ϑ/2). By the proof of Lemma 3 there is x_1 ∈ E' with ½t_2 ≤ |x_1−x_0| ≤ t_2 := R^{−1/20}. By (3.4) L(x_1)−L(x_0) = x̄_1−x̄_0+O(2ε_1), and by Taylor's formula it equals L'(x_0)(x_1−x_0)+O(R^{0.003}t_2²). So L'(x_0) = conj(x_1−x_0)/(x_1−x_0)+O(4ε_1/t_2+2R^{0.003}t_2), which implies the second claim. (b) Use Lemma 3 with ρ_o = d/16, ϑ = dℒ^{−3}: on |ζ−x_0| = ϑ, log|L_c| ≤ log(d/8+ε_1)+(Cℒ^{−3/2}+R^{−0.05})·5ℒ ≤ log d, and Cauchy's estimate gives |L''| ≤ 8dϑ^{−2} = 8ℒ⁶/d on D(x_0,ϑ/2). ∎

**Regular parameters.** Call σ ∈ [σ_a,σ_b] *regular* if |σ−σ_0| ≤ ½ℒ²−1 for some σ_0 ∈ E_2 and n(D(x(σ),2R^{−1/2000})) ≤ κ_3ℒ. Then for all σ' with |σ'−σ| ≤ R^{−0.015}
 (5.1) |∇U(x(σ'))| ≤ 2ε_1; no zeros of f and |L''| ≤ 2R^{0.003} in D(x(σ'),¼R^{−1/500}); ||L'(x(σ'))|−1| ≤ 2R^{−0.04}.
Indeed, by (4.1) there is σ'' ∈ E_1 with |σ'−σ''| ≤ R^{−0.119}; D(x(σ''),R^{−1/2000}) ⊂ D(x(σ),2R^{−1/2000}), so Lemmas 4 and 5(a) apply to σ''; since DX = −D∇U has norm 1+|L'| ≤ 3 on the part of Γ_0 between σ'' and σ', |∇U(x(σ'))| ≤ ε_1+3R^{−0.119} ≤ 2ε_1. On intervals of regular parameters let α(σ) be continuous with L'(x(σ)) = |L'(x(σ))|e^{−2iα(σ)}. By (5.1), |dα/dσ| ≤ |L''|/(2|L'|) ≤ 2R^{0.003}.

**Lemma 6 (the curve follows the ridge).** If σ is regular and |σ'−σ| ≤ ½R^{−0.015}, then |Im(e^{−iα(σ')}x'(σ'))| ≤ R^{−0.003}.
*Proof.* Use the time τ along the curve, ẋ = X(x) =: v, and write e^{−iα}v = p+iq. As v̇ = DX(x)v, (3.5) gives ṗ = (1−|L'|)p+α̇q, q̇ = (1+|L'|)q−α̇p, where, as long as (5.1) holds, |1−|L'|| ≤ 2R^{−0.04} and |α̇| ≤ 2R^{0.003}|v| ≤ R^{−0.09}. Suppose that the claim fails at σ'. Then |q| > R^{−0.003}|v| ≥ R^{−0.003}|p| there. As long as |q| ≥ R^{−0.003}|p|, d|q|/dτ ≥ 1.9|q|; and where |q| = R^{−0.003}|p| ≠ 0, d|p|/dτ ≤ 3R^{−0.04}|p|, so the inequality |q| ≥ R^{−0.003}|p| persists. So |q| grows at least like e^{1.9τ} as long as σ'+(length) ≤ σ+R^{−0.015}, while |q| ≤ |v| ≤ 2ε_1. Hence the length of the curve after σ' in this range is ∫|v|dτ ≤ 2R^{0.003}∫|q|dτ ≤ 2R^{0.003}·2ε_1/1.9 < R^{−0.09}. But this length is ≥ ½R^{−0.015}, a contradiction. ∎

**Lemma 7 (single passes).** Let σ_1, σ_2 be regular and |x(σ_1)−x(σ_2)| ≤ R^{−0.03}. Then |σ_1−σ_2| ≤ 2|x(σ_1)−x(σ_2)|.
*Proof.* Let ϑ = R^{−0.02}, α_1 = α(σ_1), and use the coordinates z = x(σ_1)+e^{iα_1}(ξ+iη). Let γ_i be the arc x([σ_i−3ϑ,σ_i+3ϑ]), i = 1,2. By (5.1), |L'(x(σ_2))−L'(x(σ_1))| ≤ R^{−0.026}, and α varies by ≤ R^{−0.016} on [σ_i−3ϑ,σ_i+3ϑ]; so by Lemma 6 the direction of γ_i is ±1+O(R^{−0.003}) in the coordinates (ξ,η), with a constant sign on each arc. So γ_i contains the graph of a function η_i(ξ), −2ϑ ≤ ξ ≤ 2ϑ, with |η_i'| ≤ CR^{−0.003}, |η_i| ≤ CR^{−0.023}.
If the intervals [σ_i−3ϑ,σ_i+3ϑ] meet, then all parameters between σ_1 and σ_2 belong to them, the direction is ±1+O(R^{−0.003}) between σ_1 and σ_2 with constant sign, and |x(σ_1)−x(σ_2)| ≥ ½|σ_1−σ_2|.
Suppose that they are disjoint. The two graphs are disjoint, because x is injective; let η_1 < η_2, say, Δ = η_2−η_1 and Φ(ξ) = ∫_{η_1(ξ)}^{η_2(ξ)}Re(e^{−iα_1}X)dη. The region between the graphs contains no zeros of f and div X = 2 there, and the flux of X through the graphs vanishes. So Φ' = 2Δ. By (3.5), (5.1) and Taylor's formula, |Re(e^{−iα_1}X)| ≤ 2ε_1+2R^{−0.04}·3ϑ+2R^{0.003}(3ϑ)² ≤ R^{−0.036} between the graphs, so |Φ| ≤ R^{−0.036}Δ and Φ' ≥ 2R^{0.036}|Φ| on [0,ϑ]. If Φ(ξ) > 0 at some ξ ∈ [ϑ/3,2ϑ/3], then Φ(ϑ) ≥ Φ(ξ)exp((2/3)R^{0.016}); if Φ(ξ) < 0, then |Φ(0)| ≥ |Φ(ξ)|exp((2/3)R^{0.016}). As |Φ| ≤ 1 on [0,ϑ], |Φ| ≤ exp(−½R^{0.016}) on [ϑ/3,2ϑ/3], and 2∫_{ϑ/3}^{2ϑ/3}Δ = Φ(2ϑ/3)−Φ(ϑ/3) shows that Δ(ξ_3) ≤ exp(−R^{0.015}) for some ξ_3 ∈ [ϑ/3,2ϑ/3]. Let p_1, p_2 be the points of the two graphs over ξ_3, p_i = x(σ_i'). Then |U(p_1)−U(p_2)| ≤ exp(−R^{0.015}), as |∇U| ≤ 1 on the segment between them. But between σ_1' and σ_2' the curve runs from ξ_3 to an end of one of the graphs, so its length is ≥ ϑ, and by the Cauchy–Schwarz inequality U drops by at least ϑ²/τ_0 ≥ R^{−2.04}. This is a contradiction. ∎

## 6. Counting passes with the theorem of Khavinson and Neumann
Let κ_4 = 1/200, m = ⌈κ_4ℒ⌉, and fix an absolute constant K ≥ 16 with 24/log(K/4) ≤ 1/400. Let κ_3 ≤ 1/400 satisfy Lemma 4. Put K_8 = 210.

**Lemma 8.** Let ℒ^{−40} ≤ s ≤ ℒ^{1/2}, z_0 ∈ D(0,R²+1), n(D̄(z_0,Ks)) ≤ κ_3ℒ. Let J_1,…,J_J be closed intervals of regular parameters with disjoint interiors such that, for each j, x(J_j) ⊂ D(z_0,s) and the end points of the arc x(J_j) have distance ≥ K_8s/m. Then J ≤ 100m.
*Proof.* *Step 1: L is almost rational.* Use the coordinate ζ = z−z_0. Let g = T_{z_0}f; then g'/g(ζ) = L(z_0+ζ)−z̄_0. Let β_1,…,β_n be the zeros of g(s·) in D̄(0,K), n ≤ κ_3ℒ, and g(sυ) = Π(υ−β_j)k(υ). As in the proof of Lemma 2: |g(sυ)| ≤ e^R for |υ| ≤ K+1 and there is υ_1, |υ_1| ≤ 1, with log|g(sυ_1)| ≥ −R³; hence |k| ≤ e^R on D(0,K+1), |k(υ_1)| ≥ e^{−R³}(K+1)^{−n} ≥ e^{−2R³}, and k has no zeros in D̄(0,K); by Harnack's inequality |k'/k| ≤ CR³ on D̄(0,K/2). So k'/k = Σ_jh_jυ^j with |h_j| ≤ CR³(K/2)^{−j}. Let N_h = ⌈24ℒ/log(K/4)⌉ ≤ ℒ/400+1 and Q = Σ_{j≤N_h}h_jυ^j. On |υ| ≤ 2, |k'/k−Q| ≤ CR³(4/K)^{N_h} ≤ CR^{−21}. Therefore
 (6.1) r_0(ζ) := s^{−1}[Σ_j(ζ/s−β_j)^{−1}+Q(ζ/s)] satisfies |L(z_0+ζ)−z̄_0−r_0(ζ)| ≤ R^{−20} for |ζ| ≤ 2s,
and r_0 is the sum of a polynomial of degree ≤ N_h and n simple fractions.
*Step 2: phases.* For q ∈ {m,2m} and z* ∈ {3s,3is} let h(ζ) = ((ζ−z*)/(2s))^q. For |ζ| ≤ s, 2s ≤ |ζ−z*| ≤ 4s, so 1 ≤ |h(ζ)| ≤ 2^{2m} ≤ R^{0.0071}. Let c_* = R^{−0.08}. On J_j let φ(σ) be a continuous argument of x(σ)−z_0−z* and Ψ(σ) = qφ(σ)+α(σ), an argument of h(x(σ)−z_0)e^{iα(σ)}. *Claim: for each j one of the four choices (q,z*) gives |Ψ(σ_j^+)−Ψ(σ_j^−)| ≥ 3π, where J_j = [σ_j^−,σ_j^+].* Let ζ^± = x(σ_j^±)−z_0. If the change of φ is a ≤ 1/10 in absolute value for both z*, then ζ^+ has distance ≤ 4s·sin a from the line through z* and ζ^−, for z* = 3s and z* = 3is. For |ζ^−| ≤ s these two lines form an angle between 50° and 130° (their directions differ by at most arcsin(1/3) < 20° from the directions of the real and of the imaginary axis), so |ζ^+−ζ^−| ≤ 2·4sa/sin 50° ≤ 11sa. So for at least one z* the change of φ is ≥ (1/11)K_8/m. The changes of Ψ for q = 2m and q = m differ by m times the change of φ, i.e. by at least K_8/11 > 6π in absolute value; so one of them is ≥ 3π in absolute value. ∎(Claim)
Fix a choice (q,z*) that serves at least J/4 of the intervals.
*Step 3: many solutions.* Let r(ζ) = r_0(ζ)+c_*h(ζ). Its polynomial part has degree exactly q ≥ m > N_h, so r is rational of degree ≥ 2 and ≤ n+2m ≤ 3m. We show that every interval J_j served by (q,z*) produces a solution of r(ζ) = ζ̄, and that these solutions are distinct. Then (KN) gives J/4 ≤ 15m, and J ≤ 60m.
Trim J_j by R^{−0.02} at both ends. Since |dΨ/dσ| ≤ 2m/(2s)+2R^{0.003} ≤ R^{0.004}, the change of Ψ on the trimmed interval is still > 2π; so there are σ_1, σ_2 in the trimmed interval with Ψ(σ_1) ∈ 2πℤ and Ψ(σ_2) = Ψ(σ_1)±π; we may assume that Ψ stays between these two values between σ_1 and σ_2 and that σ_1 < σ_2 (the other case is the same). Let Y = 2c_*max_{[σ_1,σ_2]}|h(x(σ)−z_0)| ≤ R^{−0.072} and, on the rectangle ℛ = [σ_1,σ_2]×[−Y,Y],
 𝒩(σ,y) = e^{iα(σ)}(r(ζ)−ζ̄), ζ = ζ(σ,y) = x(σ)−z_0+ie^{iα(σ)}y.
By (6.1), r_0(ζ)−ζ̄ = L(z)−z̄+O(R^{−20}), z = z_0+ζ. By (5.1), Taylor's formula at x(σ) and L'(x(σ)) = |L'|e^{−2iα}, L(z)−z̄ = [L(x)−x̄]+|L'|ie^{−iα}y+ie^{−iα}y+O(R^{0.003}y²), where |L(x)−x̄| = |∇U(x)| ≤ 2ε_1. Also h(ζ) = h(x−z_0)(1+O(my/s)) = h(x−z_0)(1+O(R^{−0.07})). So
 (6.2) 𝒩(σ,y) = i(2+O(R^{−0.04}))y+c_*|h(x(σ)−z_0)|e^{iΨ(σ)}(1+O(R^{−0.07}))+O(3ε_1+R^{0.003}Y²).
Here c_*|h| ≥ R^{−0.08}, while 3ε_1+R^{0.003}Y² ≤ 4R^{−0.1}. On the sides y = ±Y: ±Im𝒩 ≥ 1.9Y−0.6Y−4R^{−0.1} > 0, because c_*|h| ≤ Y/2. On the side σ = σ_1, Re𝒩 ≥ ½c_*|h|−R^{−0.04}Y·C−4R^{−0.1} > 0, since |h| varies by at most a factor R^{0.0071} and O(R^{−0.04})Y ≤ CR^{−0.112}. Similarly Re𝒩 < 0 for σ = σ_2. So 𝒩 has no zero on ∂ℛ and its winding number along ∂ℛ is ±1: the four sides are mapped into the half-planes Im < 0, Re < 0, Im > 0, Re > 0, in this cyclic order. Hence 𝒩 has a zero in ℛ, i.e. there is a solution ζ_j of r(ζ) = ζ̄ with |z_0+ζ_j−x(σ)| ≤ Y for some σ in the trimmed interval J_j.
*Distinctness.* If ζ_i = ζ_j, i ≠ j, there are σ, σ' in the trimmed intervals J_i, J_j with |x(σ)−x(σ')| ≤ 2Y ≤ R^{−0.03}; by Lemma 7 |σ−σ'| ≤ 4Y < R^{−0.02}, while the trimmed intervals have distance ≥ 2R^{−0.02}. ∎

**Lemma 9 (discs with few zeros).** There is C_* such that n(D̄(z_0,Ks)) ≤ κ_3ℒ, ℒ^{−20} ≤ s ≤ ℒ^{1/2}, z_0 ∈ D(0,R²+1), implies ℋ¹(x(E_3)∩D(z_0,s/2)) ≤ C_*s.
*Proof.* *Covering.* Let ℒ^{−40} ≤ s' ≤ s, D̄(z',Ks') ⊂ D̄(z_0,Ks). Put ϑ' = K_8s'/m. *Claim: x(E_2)∩D(z',s'/2) is covered by ≤ 200m closed discs of radius ϑ' with centres in D(z',s').* Let σ_0 ∈ E_2, x(σ_0) ∈ D(z',s'/2), and let I be the component of {σ : x(σ) ∈ D(z',s')} that contains σ_0. By Lemma 2 (n(D̄(z',4s')) ≤ κ_3ℒ) the length of Γ_0 in D(z',s') is ≤ Cs'ℒ+1/R < ½ℒ²−1, so I is an open interval around σ_0 of length < ½ℒ²−1, x(I) reaches ∂D(z',s') at both ends, and all parameters in I are regular, because D(x(σ),2R^{−1/2000}) ⊂ D̄(z_0,Ks). Replace I by a closed subinterval I' that contains all σ ∈ I with |x(σ)−z'| ≤ 0.9s', and divide I' from its left end into consecutive closed intervals such that the end points of the corresponding arcs have distance exactly ϑ' and the points of each arc have distance ≤ ϑ' from its left end point (stop at the first σ at which the distance is ϑ'); a last piece remains, whose points have distance ≤ ϑ' from its left end point. As x(I') has diameter ≥ 0.4s' > 2ϑ', there is at least one complete piece in I'. By Lemma 8, applied to finite collections of complete pieces, the total number of complete pieces is ≤ 100m; so the number of components I of this kind is finite and the total number of pieces is ≤ 200m. ∎(Claim)
*Iteration.* Apply the claim with s' = s, then to each disc obtained with s' = s_1 = 3K_8s/m, and so on, 12 times; the centres stay in D(z_0,2s), so the inclusions D̄(z',Ks') ⊂ D̄(z_0,Ks) hold for K ≥ 16. The result: x(E_2)∩D(z_0,s/2) is covered by ≤ (200m)^{12} discs of radius s_{12} = (3K_8/m)^{12}s ≤ sℒ^{−11}, and the sum of their radii is ≤ (600K_8)^{12}s = Cs.
*Points far from the zeros.* Let 𝒟 be one of these discs, and suppose that it contains x_0 = x(σ_0), σ_0 ∈ E_3, with dist(x_0,f^{−1}(0)) ≥ sℒ^{−2}. Let d = min(1,dist(x_0,f^{−1}(0))) ≥ sℒ^{−2} and t = 8s_{12} ≤ dℒ^{−8}. We may assume that σ_0 ∈ E_1: by Lebesgue's density theorem almost every point of F_1 is a density point of F_1 and so does not belong to E_2, i.e. |E_2∖E_1| = 0. By Lemma 5(b) |L''| ≤ 8ℒ⁶/d on D(x_0,t), so L' = L'(x_0)+O(ℒ^{−1}) there, and |L'(x_0)| = 1+O(R^{−0.04}). In the coordinates z = x_0+e^{iα_0}(ξ+iη), α_0 = α(σ_0), the function Im(e^{iα_0}(L(z)−z̄)) has the η-derivative Re(e^{2iα_0}L'(z))+1 = 2+O(ℒ^{−1}) on D(x_0,t), and it is ≤ 2ε_1 in absolute value at x(σ) for regular σ. So two such points in D(x_0,t) with the same ξ have distance ≤ 3ε_1. By Lemma 6 the direction of the curve at such points is ±1+O(ℒ^{−1}) in these coordinates. Let σ_1 ∈ E_2, x(σ_1) ∈ D(x_0,t/4). The arcs through x_0 and through x(σ_1) are graphs over {|ξ| ≤ t/2} (their parameters are regular as long as they stay in D(x_0,t), as in the proof of the claim). They contain points with the same ξ, whose distance is ≤ 3ε_1; by Lemma 7 their parameters differ by ≤ 6ε_1. So the two arcs are parts of one graph. Hence x(E_2)∩𝒟 ⊂ x(E_2)∩D(x_0,t/4) has length ≤ 2t ≤ 16s_{12}. The sum over all discs 𝒟 of this kind is ≤ Cs.
*Points near the zeros.* The other points of x(E_3)∩D(z_0,s/2) lie in the discs D(b,sℒ^{−2}), b a zero in D(z_0,s); there are ≤ κ_3ℒ of these discs, and by Lemma 2 each of them contains a length ≤ Csℒ^{−2}(κ_3ℒ+ℒ) of x(E_3). The sum is ≤ Cs. ∎

**Lemma 10 (all discs).** There are absolute constants C, K' such that for y ∈ D(0,2R²)
 ℋ¹(x(E_3)∩D(y,t)) ≤ Ct(1+(n(D(y,K't))/ℒ)^{1/2})+ℒ^{−19}n(D(y,K't)) if ℒ^{−2} ≤ t ≤ ℒ^{1/2},
 ℋ¹(x(E_3)∩D(y,t)) ≤ Cℒ^{−1/2}(t²+t·n(D(y,K't))^{1/2})+ℒ^{−18}n(D(y,K't)) if ℒ^{1/2} ≤ t ≤ R²,
 ℋ¹(x(E_3)∩D(y,t)) ≤ Ct(n(D̄(y,4t))+ℒ) if R^{−10} ≤ t ≤ ℒ^{−2}.
*Proof.* The third line is Lemma 2. *First line.* Let ℒ^{−2} ≤ t ≤ ℒ^{1/2} and P = x(E_3)∩D(y,t). For p ∈ P let s_p be the supremum of the s ∈ [ℒ^{−20},t] with n(D̄(p,Ks)) ≤ κ_3ℒ; if there is no such s, call p crowded and put s_p = ℒ^{−20}. By Lemma 9 (for s ↑ s_p), ℋ¹(x(E_3)∩D(p,s_p/2)) ≤ C_*s_p if p is not crowded. By the Vitali covering lemma there are p_i ∈ P with disjoint discs D(p_i,s_{p_i}/10) such that the discs D(p_i,s_{p_i}/2) cover P. The number of i with s_{p_i} = t is ≤ C; they contribute ≤ Ct. Let N_j be the number of non-crowded i with 2^{−j−1}t ≤ s_{p_i} < 2^{−j}t. By disjointness N_j ≤ C4^j. Moreover n(D̄(p_i,2Ks_{p_i})) > κ_3ℒ, these discs lie in D(y,(2K+1)t), and those with given j cover a point at most C times; so N_j ≤ C n(D(y,K't))/ℒ. Their contribution is ≤ C_*Σ_j2^{−j}t·C min(4^j,n(D(y,K't))/ℒ) ≤ Ct(n(D(y,K't))/ℒ)^{1/2}. For crowded p_i, n(D̄(p_i,Kℒ^{−20})) > κ_3ℒ, and by Lemma 2 the disc D(p_i,ℒ^{−20}/2) contributes ≤ Cℒ^{−20}(n(D̄(p_i,2ℒ^{−20}))+ℒ) ≤ C'ℒ^{−20}n(D̄(p_i,Kℒ^{−20})); by bounded overlap the sum is ≤ C''ℒ^{−20}n(D(y,K't)) ≤ ℒ^{−19}n(D(y,K't)). *Second line.* Cover x(E_3)∩D(y,t) by ≤ Ct²/ℒ discs D(y_i,ℒ^{1/2}), y_i ∈ x(E_3)∩D(y,t), with bounded overlap of the discs D(y_i,K'ℒ^{1/2}), use the first line for each of them and the Cauchy–Schwarz inequality Σ_in_i^{1/2} ≤ (Ct²/ℒ)^{1/2}(Σ_in_i)^{1/2}, n_i = n(D(y_i,K'ℒ^{1/2})). (Increase K' if necessary.) ∎

## 7. The cost of a deep region
**Lemma 11.** There are absolute constants C, C_0, c > 0 such that for S_0 ≥ 1 the following event has probability ≤ R^Ce^{−cS_0}: ρ* ≤ e^{2b} on D(0,R³), and there is a connected open set G ⊂ D(0,R³−2) that meets D(0,R²) with ϱ² = b−V ≥ C_0ℒ on G and ∫_Gϱ²dm ≥ S_0.
*Proof.* Let 𝒢 = {w ∈ ℤ[i] : S_w∩G ≠ ∅}, a finite connected set (see [A], Lemma 9), and p_w = ⌊ϱ(w)⌋ for w ∈ 𝒢. As ϱ is 1-Lipschitz, |ϱ(w)−ϱ(z)| ≤ 1 for z ∈ S_w. So for C_0 large p_w² ≥ C_0ℒ/4 ≥ 2b, |ξ_0(w)| = e^{U(w)} ≤ e^{V(w)} ≤ e^{b−p_w²} ≤ e^{−p_w²/2}, |p_w−p_{w'}| ≤ 2 for adjacent w, w', and S_0 ≤ Σ_{w∈𝒢}(p_w+2)² ≤ 4T, T := Σ_{w∈𝒢}p_w². Let n = |𝒢|; then n ≤ 4T/(C_0ℒ). For given integers n, T the number of pairs (𝒢,(p_w)) is at most CR⁴·e^{5n}·T·5^n ≤ CR⁴Te^{7n}: choose a point of 𝒢 in D(0,R²+1), the set 𝒢 ([A], (F6)), the value p at the chosen point (≤ T^{1/2}), and the values at the other points along a spanning tree. For a given pair, one of the 100 classes of ℤ[i] mod 10ℤ[i] carries at least T/100 of the sum T; by Lemma 1 of the target `basin-counts-chains` or directly by the bound (2/π)^{n'} for the density of (ξ_0(w))_w, w in this class ([A], (F5)), the probability that |ξ_0(w)| ≤ e^{−p_w²/2} for all w in the class is ≤ 2^{n}e^{−T/100}. Summing over n ≤ T and T ≥ S_0/4, the probability is ≤ CR⁴Σ_{T≥S_0/4}T²exp(8·4T/(C_0ℒ)−T/100) ≤ R^Ce^{−S_0/900}. ∎

**Lemma 12.** Let ρ* ≤ e^{2b} on D(0,R³), w ∈ D(0,R²) and 8 ≤ ϱ = ϱ(w) ≤ 2R. Then, with the sum over the zeros a of f counted with multiplicity,
 b−U(w) ≤ Cϱ²+Σ_{a∈D(w,ϱ/2)}log(ϱ/(2|a−w|)).
*Proof.* Let g = T_wf and A(u) = log max_{|ζ|=u}|g(ζ)|, a convex function of log u. By the proof of [A], Lemma 2 (with s_0 = ϱ), there is ζ_1 with |ζ_1| ≤ 2ϱ+2 =: t and U(w+ζ_1) ≥ V(w)−log 2; so A(t) ≥ V(w)−1. Since U ≤ b, A(e²t) ≤ b+½e⁴t² ≤ b+Cϱ². By convexity A(ϱ/4) ≥ A(t)−½log(4t/ϱ)(A(e²t)−A(t)) ≥ V(w)−C(b−V(w)+ϱ²) ≥ b−Cϱ². Let |ζ_2| = ϱ/4, log|g(ζ_2)| ≥ b−Cϱ². The function H(ζ) = b+ϱ²/8−log|g(ζ)| is ≥ 0 on D̄(0,ϱ/2), because log|g(ζ)| = U(w+ζ)+½|ζ|². By the Poisson–Jensen formula in D(0,ϱ/2), H is the Poisson integral of its boundary values plus the sum of the Green functions with poles at the zeros. At ζ_2 the Poisson kernel is ≥ 1/3 of its value at the centre; so the mean value of H over |ζ| = ϱ/2 is ≤ 3H(ζ_2) ≤ Cϱ². At ζ = 0 the formula gives b−U(w) ≤ H(0) = (mean value)+Σ_alog(ϱ/(2|a−w|)). ∎

**Lemma 13.** Let 𝒴 hold, ℓ_0 > R, and suppose that ϱ(w)² ≥ ℒ³ for all w ∈ Γ^m. Let G = ⋃_{w∈Γ^m}D(w,½ϱ(w)). Then
 ℒ^{1/2}∫_{E_3}(b−U(x(σ)))dσ ≤ C∫_Gϱ²dm.
*Proof.* By (E4), V ≥ U ≥ −R² at the points of ℤ[i], so ϱ ≤ 2R on D(0,2R²) by Lemma 1 of [A]. Let λ(A) = ℒ^{1/2}|{σ ∈ E_3 : x(σ) ∈ A}|. By Lemma 12 the left side is ≤ C∫ϱ²dλ+Σ_a∫_{|w−a|<ϱ(w)/2}log(ϱ(w)/(2|a−w|))dλ(w), where a runs over the zeros of f. Below we use (3.3) in the form n(D(y,Bϱ(y))) ≤ C_Bϱ(y)² for y ∈ D(0,2R²), ϱ(y) ≥ 4 and B ≥ 1.
*First term.* By the Vitali covering lemma there are w_i ∈ x(E_3) such that the discs D(w_i,ϱ_i/20), ϱ_i = ϱ(w_i), are disjoint and the discs D(w_i,ϱ_i/4) cover x(E_3). By Lemma 10 (second line, t = ϱ_i/4 ≥ ℒ^{1/2}) and (3.3), λ(D(w_i,ϱ_i/4)) ≤ C(ϱ_i²+ϱ_i·Cϱ_i)+ℒ^{−17}Cϱ_i² ≤ Cϱ_i². As ½ϱ_i ≤ ϱ ≤ 2ϱ_i on D(w_i,ϱ_i/4), ∫ϱ²dλ ≤ CΣϱ_i⁴ ≤ C∫_Gϱ²dm.
*Second term.* If |w−a| < ½ϱ(w), then |ϱ(a)−ϱ(w)| ≤ ½ϱ(w), so ½ϱ(w) ≤ ϱ(a), |w−a| < ϱ(a) and the integrand is ≤ log(ϱ(a)/|a−w|). So the integral for the zero a is ≤ I_a := ∫_0^{ϱ(a)}λ(D(a,t))t^{−1}dt. Write ϱ = ϱ(a) ≥ ½ℒ^{3/2}. By the definition of E_3, λ(D(a,t)) = 0 for t < R^{−10}. By Lemma 10 and (3.3):
 ∫_{R^{−10}}^{ℒ^{−2}} ≤ Cℒ^{1/2}ℒ^{−2}(n(D(a,1))+ℒ) ≤ Cϱ²;
 ∫_{ℒ^{−2}}^{ℒ^{1/2}} ≤ C∫(ℒ^{1/2}+n(D(a,K'ℒ^{1/2}))^{1/2})dt+ℒ^{−17}n(D(a,K'ℒ^{1/2})) ≤ C(ℒ+ℒ^{1/2}ϱ+ϱ²) ≤ Cϱ²;
 ∫_{ℒ^{1/2}}^{ϱ} ≤ C∫_0^ϱ(t+n(D(a,K'ϱ))^{1/2})dt+ℒ^{−16}n(D(a,K'ϱ)) ≤ Cϱ².
So I_a ≤ Cϱ(a)². Only zeros a in ⋃_{w∈x(E_3)}D(w,½ϱ(w)) occur. By the Vitali covering lemma there are w_i ∈ x(E_3) such that the discs D(w_i,½ϱ_i) are disjoint and the discs D(w_i,(5/2)ϱ_i) cover these zeros. In D(w_i,(5/2)ϱ_i) there are ≤ 120ϱ_i² zeros, and ϱ ≤ 4ϱ_i there. So Σ_aI_a ≤ CΣ_iϱ_i²·ϱ_i² ≤ C∫_Gϱ²dm. ∎

*Remark.* Two features are essential. The factor ℒ^{1/2} on the left comes from the packing Lemma 10. No factor log M is lost on the right, although U can be much smaller than V near clusters of zeros: the loss is integrated over the curve, and the measure λ is not concentrated.

## 8. Proof of Theorem 1
Let z = 0 ([A], (F1)). By Lemma 1 it is enough to bound P(𝒴∩{ℓ_0 > R}).
*(a) Time.* If the part of Γ_0 with U > −M has length ≥ R/2, then by [A], §8, Case 1 (U(0) ≤ b ≤ M), τ_0 ≥ R²/(8M). This has probability ≤ e^{−R²/(4M)} = exp(−¼R^{3/2}ℒ^{1/4}).
*(b) A short middle arc.* Otherwise the middle arc Γ^m of §4 has length ≥ 3R/8 and |E_3| ≥ R/4. Let diam Γ^m < 1 and w = x(σ_a). By Lemma 2 with t = 1, 3R/8 ≤ C(n(D̄(w,4))+ℒ)+1/R, so n(D̄(w,4)) ≥ c_3R. By (3.3) with s_0 = max(4,ϱ(w)), ϱ(w)² ≥ c_4R. On G' = D(w,½ϱ(w)), ϱ ≥ ½ϱ(w), so ∫_{G'}ϱ²dm ≥ cR². By Lemma 11 this has probability ≤ R^Ce^{−cR²}.
*(c) The main case: diam Γ^m ≥ 1.* Let w ∈ Γ^m. As in [A], §8, Case 2a, there is a compact connected set E ⊂ D̄(w,3), diam E ≥ ½, on which U ≤ −M (the closure of Γ^m, or a component of its intersection with D̄(w,3)). By [A], Lemma 4, ϱ(w)² ≥ c_1M/log M ≥ ℒ³. So Lemma 13 applies. G is open and connected (it contains the connected set Γ^m, and each of its discs meets Γ^m), G ⊂ D(0,R³−2), and ϱ² ≥ c_1M/(4 log M) ≥ C_0ℒ on G. Since U ≤ −M on Γ^m,
 ∫_Gϱ²dm ≥ cℒ^{1/2}M|E_3| ≥ c'MRℒ^{1/2}.
By Lemma 11 this has probability ≤ R^C exp(−c''MRℒ^{1/2}) = R^C exp(−c''R^{3/2}ℒ^{1/4}).
Altogether P{ℓ_0 > R} ≤ exp(−R^{1.55})+exp(−¼R^{3/2}ℒ^{1/4})+R^Ce^{−cR²}+R^Cexp(−c''R^{3/2}ℒ^{1/4}) ≤ exp(−cR^{3/2}ℒ^{1/4}) for R ≥ R_0. ∎

**Proof of Corollary 2.** Theorem 1 and Theorem D of `paper/gradient-curve-tail/main.tex` (P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10^{11}) give the first statement. For bounded R both sides of the second statement are bounded from above and from below by positive constants, because R ↦ P{ℓ_z > R} is non-increasing and positive. ∎

## 9. Edge cases and sanity checks
1. *Agreement with the known lower bound.* In the construction of Theorem D the curve follows a spiral with turns 2√(log R) apart, U falls linearly to about −√(R/√log R) and the drift is about R^{−1/2}(log R)^{−1/4}: it is slow in the sense of §4, its passes are separated by ≍ √ℒ as in Lemma 10, and its cost is that of the present proof. No constant can be improved in order.
2. *Circular ridges.* For f = z^n the circle |z| = √n is a slow curve with only the zero 0 near it. This does not contradict Lemma 9: a disc D(z_0,s) contains a length ≤ 2πs of a circle or of a line. (By a theorem of Davis these are the only curves on which z̄ is a rational function; Khavinson–Neumann is used as a quantitative form of this.) A gradient curve cannot run twice along the same circle by Lemma 7.
3. *Many zeros.* For s ≤ √ℒ and n(D(y,K's)) = n ≫ ℒ the length may be larger than Cs; Lemma 10 allows Cs(n/ℒ)^{1/2}. This is harmless, because the measure λ then still has mass ≤ C(t²+tn^{1/2}) in discs of radius t ≥ √ℒ and D(y,ϱ(y)) contains ≤ Cϱ(y)² zeros.
4. *Clusters.* For the cluster g(ζ) = e^{−M}ζ^k, k ≈ 2M/log M, U ≤ −M near w but b−V(w) ≈ M/log M. In [A] this costs a factor log M. In Lemma 13 the same configuration gives ∫(b−U)dλ ≤ C∫ϱ²dm without loss, since λ(D(w,t)) ≤ C(t²+tk^{1/2}).
5. *Fast parts* are not negligible for a curve in {U ≤ −R^{0.9}}, where U can drop much; but such a part of length R/8 has probability ≤ exp(−R^{1.55}) by [A] (event (E5)).
6. *Zeros at tiny distances* from each other are allowed everywhere: Lemma 2 keeps the singular terms exactly, Lemma 4 multiplies by the polynomial with the near zeros, and in Lemma 8 the poles of r_0 are the zeros themselves.
7. *Numerics* (`code_A/check_passes.py`, evidence only): for r(ζ) = ζ+c((ζ−3i)/2)^q (one straight ridge, the real axis) with q = 8, 16, 24 the solutions of r(ζ) = ζ̄ near [−1,1] are as many as the sign changes of the phase predict, and the total number of solutions found is below 5q−5.

## 10. Match with the sheet
Question 12.2 of [NSV]: "Find the order of decay of the tails P{ℓ_z > R} as R → ∞." The sheet's precise restatement: "Determine the order of decay of P{ℓ_z > R} as R → ∞; e.g. find a function φ with ce^{−Cφ(R)} ≤ P{ℓ_z > R} ≤ Ce^{−cφ(R)} for R ≥ 1 (as in [NSV, Theorems 1.3 and 1.5] for the basin diameter and for the distance to the sink)." **Answered: φ(R) = R^{3/2}(log(R+1))^{1/4}** (Corollary 2). In particular the factor (log R)^{1/4} in the project's lower bound is needed, which the sheet lists as open, and the tail is much heavier than that of the distance to the sink, exp(−Θ(R^{8/5})). *Stays open (not asked in the source):* the asymptotic constant.

## 11. Literature and novelty
*Read:* [NSV]; the project's paper `gradient-curve-tail` and [A]; D. Khavinson, G. Neumann (statement and proof of Theorem 1; arXiv:math/0401188v2). *Searches* for ℓ_z: those of the project (6 and 21 December 2026); no result on the length of the gradient curves was found.
*Verdict:* Theorem 1 and Corollary 2: NEW AS FAR AS WE CAN TELL. *Credit:* the balance of time and depth goes back to [NSV], §8, and to the project's paper, where R^{3/2} was predicted; the upper bound for −log P is the project's Theorem D. The theorem of Khavinson and Neumann proves a conjecture of S. H. Rhie on gravitational lenses; its proof uses complex dynamics and extends D. Khavinson, G. Świątek, Proc. Amer. Math. Soc. 131 (2003) 409–414. Its use for counting the passes of a gradient curve seems to be new, as are Lemma 7 (single passes, by the flux of the gradient field) and the comparison Lemma 13.

## 12. Steps an auditor should attack hardest
1. Lemma 8, Step 3: the boundary estimates for 𝒩 on ℛ, the sizes R^{−0.1} (slowness), R^{−0.08} ≤ c_*|h| ≤ R^{−0.0729} (perturbation), R^{0.003} (second derivative of L); the distinctness of the solutions; the degree of r.
2. Lemma 8, Step 2: the claim about the four phases (cancellation between qφ and α is excluded by using q = m and q = 2m).
3. Lemma 4: choice of the zero-free annulus, order of the constants (K_5, then κ_3), use of Beurling's projection theorem in Lemma 3 with gaps.
4. Lemma 6 and Lemma 7: the cone argument, the flux argument, the lower bound R^{−2.04} for the drop of U between two passes.
5. Lemma 9: iteration of the covering claim 12 times; the final step (points far from and near to zeros); regularity of all parameters in the component I.
6. Lemma 10: Vitali covering with stopping radii, the two bounds for N_j, crowded points.
7. Lemma 13: the bound for I_a in the three ranges of t; that only ϱ(w)² ≥ ℒ³ and (3.3) are used.
8. Lemma 11: number of profiles, independence of the probability bound from the smallest values.
9. Lemma 1, (E5): the application of [A], §8, Case 2, with M_1 = R^{3/5} and b = 2ℒ.

## 13. Proposed sheet text
```latex
\textbf{Solution (third pass).} There are absolute constants $C,c>0$ such that, with $\phi(R)=R^{3/2}(\log(R+1))^{1/4}$,
\[
ce^{-C\phi(R)}\le\mathbb P\{\ell_z>R\}\le Ce^{-c\phi(R)}\qquad(R\ge1,\ z\in\mathbb C).
\]
The lower bound is item (iii). \emph{Proof of the upper bound in brief.} Let $M=R^{1/2}(\log R)^{-1/4}$. If the curve is longer than $R/2$ in $\{U>-M\}$, the
travel time is at least $R^2/(8M)$, which has probability $e^{-R^2/(4M)}$. Otherwise a piece of length $cR$ lies in $\{-R^{3/5}<U\le-M\}$, and on most of it
$|\nabla U|\le R^{-1/10}$, i.e.\ $f'/f=\bar z+O(R^{-1/10})$. In a disc of radius $s\le\sqrt{\log R}$ with at most $\kappa\log R$ zeros near it, $f'/f$ is up to $R^{-20}$
a rational function $r$ of degree at most $\kappa'\log R$. If $h(z)=((z-z^*)/2s)^q$ with $q\approx\frac1{200}\log R$, then $r+R^{-0.08}h$ has a fixed point $\bar z=r(z)+R^{-0.08}h(z)$
near every place where a certain phase along the curve passes a multiple of $\pi$, about $q$ of them for every pass through the disc. By the theorem of
Khavinson and Neumann a rational function of degree $n>1$ has at most $5n-5$ such points, so the number of passes is bounded, and an iteration over
$12$ scales shows that the length in the disc is $O(s)$. A flux argument shows that the curve never passes twice through the same ridge. In general the
length in a disc of radius $\sqrt{\log R}$ with $n$ zeros is $O(\sqrt{\log R}+\sqrt n)$. Let $V\ge U$ be the smoothed potential of the previous pass and $\varrho=(b-V)^{1/2}$,
$b=2\log R$. The function $\varrho$ is $1$-Lipschitz, a disc $D(w,\varrho(w))$ contains $O(\varrho(w)^2)$ zeros, and the Poisson--Jensen formula, integrated over the
slow part of the curve with the weight $\sqrt{\log R}$, gives $\int_G\varrho^2\ge cMR\sqrt{\log R}$ for the deep region $G$ around the curve. A union bound over
lattice animals shows that this has probability at most $\exp(-cMR\sqrt{\log R})=\exp(-cR^{3/2}(\log R)^{1/4})$.
```

## Errata after the audit
(Appended by the recorder on 22 December 2026, 00:41 PT. The text above is the audited version, md5 56709cb0397b53fc9f67c06cf9056f55; it is not changed. Numbering as in `audit_hostile_A_sharp.md`.)
- **F1 (Lemmas 2, 8, 9 and "A bound for L", domain).** State them for centres in D(0,3R²) instead of D(0,R²+2) and D(0,R²+1); they are used for centres in D(0,2R²) in Lemma 9 (iteration), Lemma 10 (third line) and Lemma 13. The proofs use only (E3) and (E4) on D(0,R³) and do not change.
- **F2 (Lemma 11).** Instead of the lemma of another target quote (F5) of [A].
- **F3 (Lemma 8, Step 3).** Before (KN) is applied, replace r by r−c with a small c for which r−c is regular, i.e. has no solution with |r'| = 1 (almost every c). The solutions found have index ±1 and persist. So only the regular case of the theorem of Khavinson and Neumann is used.
- **F4 (header).** The proof uses all lemmas of [A], Lemmas 3, 5, 6, 7 and 10 indirectly.
- **F5 (Beurling's projection theorem).** For points z ≠ 0 it follows from g(−|z|,|ζ|) ≤ g(z,ζ) ≤ g(|z|,|ζ|) for the Green function of the disc; see also D. Betsakos, Rocky Mountain J. Math. 31 (2001), Theorem 2.1.
