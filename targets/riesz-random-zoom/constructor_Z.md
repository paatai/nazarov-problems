Curated by Paata Ivanisvili

# Reflectionless measures for Riesz transforms: none for exponents slightly larger than an integer (constructor Z)

Started 30 December 2026, 12:16 AM PT. Problems: N052(a) (Question 1.2(a) of Jaye–Nazarov) and N047 (maximum principle).
Tags: [proved] = complete proof in this file (with the quoted results); nothing here is audited yet.

## 0. Result and claim ledger

K_s(v) = v|v|^{−s−1}. A *measure* is a nonnegative Borel measure on ℝ^d, finite on bounded sets. μ is *1-nice* (exponent s) if μ(B(x,r)) ≤ r^s for all x and r>0; θ(x,r) = θ_μ(x,r) = r^{−s}μ(B(x,r)). *Reflectionless* is the notion of Jaye and Nazarov (JN19, §2.3): ⟨R(fμ),1⟩_μ = 0 for all Lipschitz f with compact support and ∫f dμ = 0.

**Good pairs.** ψ = Γ′/Γ. A pair (s,d) with real 1 < s < d is *good* if

(G) ψ(s/2)+ψ((d−s)/2) < ψ(3/2)+ψ((d+1)/2).

This is an open condition on s. It holds if min(s,d−s) ≤ 3, and if d ≤ 11. For integers 2 ≤ n ≤ d−2 the pair (n,d) is good exactly if d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.

**Theorem Z.** Let n, d be integers, 2 ≤ n ≤ d−2, and let (n,d) be good. There is η = η(n,d) > 0 such that for every s with n < s < n+η the only 1-nice reflectionless measure for the s-Riesz transform in ℝ^d is μ = 0.

*Before:* for non-integer s in (1,d−1) this was known only for 1 < s < 4/3+η_d (CI, Theorem 1). For n = 1 the method below gives a right neighbourhood of 1 again. (η is not explicit.)

**Corollary Z′.** For n, d, s as in Theorem Z the maximum principle sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| holds for all μ = ρdx, ρ ≥ 0 continuous with compact support. (Conjecture 1.1 of Eiderman–Nazarov. For these s it is also contained in item 1.17b, [R4], of the sweep report of 29 December, with another proof.)

| Claim | Status | Where |
|---|---|---|
| Z1. Identity without cut-off error (Lemma 1) | [proved]; idea from item 1.17b, Theorem T | §2 |
| Z2. 𝓛W is bounded, uniformly as s→n (Lemma 2) | [proved] | §3 |
| Z3. Multipliers for good pairs, uniform down to s = n, κ = 2 (Lemma 3) | [proved] with CI, §3.3; good pairs: [R5] of 1.17b, proof repeated | §4 |
| Z4. (aP)² ≤ CaQ (Lemma 5) | [proved]; idea from 1.17b | §5 |
| Z5. Lower bound by compactness (Lemma 6) | [proved] with CI, Lemma 6.1 | §6 |
| Theorem Z | [proved] with CI, Prop. 7.2 and Theorem 7 | §7 |
| Corollary Z′ | [proved] with Eiderman–Nazarov's argument | §8 |

CI = Curated by Paata Ivanisvili, *Reflectionless measures for Riesz transforms of non-integer dimension: non-existence for 1<s≤4/3, and growth*, paper/reflectionless-cubic-identity.

**Idea.** Let k = n+1 = ⌈s⌉. CI has a positive form Q_x with the exponents s and s' = s+κ, valid for κ < κ_c = 2(k−s); its errors come from the cut-off at large scales. If one integrates the centre x over the *full* measure μ and only the two other points against Wμ (W a cut-off), then the reflectionless property removes all errors except one, which carries the factor a = 1−κ/2 (this is the trick of 1.17b, where κ→2 for measures that are regular at small scales). At κ = κ_c this factor is a = s−n. So the form is at most C(s−n). But Wμ has compact support, so it is not a k-plane, and the form is at least c > 0. This excludes small s−n.

## 1. Setting and facts that are used

Throughout n, d are as in Theorem Z and k = n+1. Fix ε_0 ∈ (0,½], depending only on n, d, such that (s,d) is good for n ≤ s ≤ n+ε_0; s is always in (n,n+ε_0]. For 1 ≤ κ < κ_c := 2(k−s) (so κ_c ∈ [1,2)) put

s′ = s+κ, σ = s+κ/2, a = 1−κ/2 ∈ (s−n, ½].

Then s′ < 2k−s < n+2 ≤ d, n+½ ≤ σ < k, s′−1 ≥ s > 1. C, c denote positive constants that depend only on n, d and on the fixed cut-offs, **not on s, κ, μ**. W ∈ C_c^∞(B(0,2)) is fixed, 0 ≤ W ≤ 1, W = 1 on B(0,1).

μ is 1-nice and reflectionless with

(1.1) μ(B(0,1)) ≥ ½.

This is no loss of generality if μ ≠ 0: divide μ by Θ = sup θ_μ ∈ (0,1], so that sup θ_μ = 1, and move a ball with θ ≥ ½ to the unit ball by μ ↦ r^{−s}μ(x+r·). All these operations preserve the class. μ has no atoms. Let ρ = Wμ; so ½ ≤ ρ(ℝ^d) ≤ 2^s and supp ρ ⊂ B̄(0,2).

**(F1)** [CI, Proposition 7.2, for s ∉ ℤ. CI assumes "s ≤ 3 or s ≥ d−3 or d ≤ 11", but uses this only for β_l > 0 (see the sentence after (1.4) there); for good pairs this positivity is Lemma 3(i) below, so CI, Sections 3–7, holds for them] For every ball B and every κ < κ_c: ∫_B∫_0^1θ(x,r)²r^{−κ}(dr/r)dμ(x) < ∞. (No uniformity in s, κ, μ is claimed or used.)

Consequences, for every κ < κ_c, by the Cauchy–Schwarz inequality (use F1 for an exponent κ′ ∈ (κ,κ_c)): for μ-a.e. x

(1.2) ∫_0^1θ(x,r)r^{−κ/2}dr/r < ∞, in particular ∫_{|y−x|<1}|y−x|^{−s}dμ(y) < ∞ and ∫_{|y−x|<1}|y−x|^{−σ}dμ(y) < ∞,

and the function x ↦ ∫_0^1θ(x,r)r^{−κ/2}dr/r is in L²(μ|_B) for every ball B.

**(1.3) The field vanishes.** For y, z with ∫_0^1θ(·,r)dr/r < ∞ let D(y,z) = ∫[K_s(y−x)−K_s(z−x)]dμ(x) (absolutely convergent, since the bracket is O(|x|^{−s−1}) at infinity and ∫_{|x|>1}|x|^{−s−1}dμ < ∞). *Then D(y,z) = 0 for μ×μ-a.e. (y,z).* Proof. Let f be Lipschitz with compact support, ∫f dμ = 0. Because ∬_{B×B}|x−y|^{−s}dμdμ < ∞, the integrals in the definition of the pairing may be separated, and by antisymmetry and ∫f dμ = 0

⟨R(fμ),1⟩_μ = −∫f(y)D(y,z)dμ(y) for every fixed z with ∫_0^1θ(z,r)dr/r < ∞.

So D(·,z) is μ-a.e. equal to a constant c(z). As D(y,z) = −D(z,y), c(z) = −c(y) for a.e. pair; hence c = 0 a.e. ∎

## 2. The identity (Lemma 1)

K = K_s, K′ = K_{s′}; P(y) = ∫|y−z|^{1−s′}dρ(z) ∈ [0,∞]; 𝓛W(y) = ∫(W(y)−W(x))|y−x|^{−s−1}dμ(x);

B_x(y,z) = ½{K(y−x)·K′(y−z)+K(z−x)·K′(z−y)}
 + (a/(2(s′−1))){(|y−z|^{1−s′}−|x−z|^{1−s′})|y−x|^{−s−1}+(|y−z|^{1−s′}−|x−y|^{1−s′})|z−x|^{−s−1}},

Q_x(ρ) = ∬B_x(y,z)dρ(y)dρ(z). This is the form of CI, (1.7), symmetrized in y, z.

**Lemma 1.** B_x(y,z) is absolutely integrable with respect to dμ(x)dρ(y)dρ(z), ∫P|𝓛W|dμ < ∞ (also with the absolute value inside the integral 𝓛W), and

(2.1) ∫Q_x(ρ)dμ(x) = (a/(s′−1))∫P·𝓛W dμ.

*Proof.* Put p = |x−y|, q = |x−z|, r = |y−z|. *Size.* If r ≤ min(p,q), the first brace is K′(y−z)·[K(y−x)−K(z−x)] = O(r^{1−s′}p^{−s−1}), and so are the other terms. If p ≤ min(q,r), all terms are O(p^{−s}q^{−s′}+p^{1−s′}q^{−s−1}); the case q ≤ min(p,r) is symmetric. (Here |r^{1−s′}−q^{1−s′}| ≤ Cpq^{−s′}.) These bounds hold also for the two summands of each brace separately, except that in the first case the two products K·K′ have to be taken together. Integrate over dyadic shells around the common end point y (or z) of the two shorter sides; with f(t) = t^{−κ/2}θ(y,t) and t ≤ T the lengths of these sides (T ~ longest side) one gets at most

C∫∬_{t≤T}[(t/T)^{a}+(t/T)^{κ/2}]f(t)f(T)(dt/t)(dT/T)dμ(y) ≤ C_κ∫∫f(t)²(dt/t)dμ(y)

by Schur's test; this is finite by (F1) as long as T ≤ 16 (for t ≥ 1 use θ ≤ 1). For |x| ≥ 8 we have |B_x| ≤ C|x|^{−s−1}|y−z|^{1−s′} on supp ρ×supp ρ, ∬|y−z|^{1−s′}dρdρ ≤ C∫∫_0^4r^{1−κ}θ(y,r)(dr/r)dμ < ∞ by (F1) and κ < 2, and ∫_{|x|≥8}|x|^{−s−1}dμ < ∞. *First brace.* By Fubini's theorem its integral is ½∬K′(y−z)·D(y,z)dρ(y)dρ(z) = 0 by (1.3). *Second brace.* By the symmetry in y, z its integral is (a/(s′−1))∭(|y−z|^{1−s′}−|x−z|^{1−s′})|y−x|^{−s−1}W(y)dμ(y)dμ(x)dρ(z). The function in front of W(y) changes its sign if x and y are exchanged; so we may replace W(y) by ½(W(y)−W(x)), and undoing the symmetrization we get the right side of (2.1). Here |W(y)−W(x)| ≤ Cmin(1,|x−y|), so 𝓛 with absolute values inside is at most C+C∫_0^1θ(y,t)dt/t, and P(y) ≤ C+C∫_0^1r^{1−κ}θ(y,r)dr/r; both are in L²(μ) on balls by (1.2) and (F1), κ < 2. For |y| ≥ 8 see (3.2). ∎

(Check: for random point masses the algebra, that is ∫Q_xdμ = ∫W K·(K′∗ρ)-term + right side of (2.1), summed over distinct triples, holds with error 10^{−16}: `code_Z/check_identity.py`.)

## 3. 𝓛W is bounded (Lemma 2)

**Lemma 2.** |𝓛W(y)| ≤ C for μ-a.e. y ∈ B(0,8). Moreover, for |y| ≥ 8,

(3.2) |𝓛W(y)| ≤ C|y|^{−s−1}, P(y) ≤ C|y|^{1−s′}, and ∫_{|y|≥8}P|𝓛W|dμ ≤ C.

*Proof.* (3.2) is clear, since W(y) = 0 and supp W ⊂ B(0,2); ∫_{|y|≥8}|y|^{−s−s′}dμ ≤ C because s′ > 1. Let y ∈ B(0,8) with ∫_0^1θ(y,t)dt/t < ∞ and D(y,z) = 0 for μ-a.e. z. Fix a radial η ∈ C_c^∞(B(0,2)), 0 ≤ η ≤ 1, η = 1 on B(0,1). Then

𝓛W(y) = ∫[W(y)−W(x)−η(y−x)∇W(y)·(y−x)]|y−x|^{−s−1}dμ(x)+∇W(y)·L(y), L(y) = ∫η(y−x)K(y−x)dμ(x).

The bracket is O(min(|x−y|²,1)), so the first integral is at most C∫_0^1t^{2−s−1+s}dt/t+C∫_1^∞t^{−1}dt/t ≤ C. It remains to show |L(y)| ≤ C. Let Χ = η(·/40). As W ≥ 0, ∫W dμ ≥ ½ and D(y,z) = 0 for a.e. z,

0 = ∫D(y,z)W(z)dμ(z) = (∫W dμ)∫Χ(x)K(y−x)dμ(x)−∬Χ(x)W(z)K(z−x)dμ(x)dμ(z)+O(1);

the last term is the part with 1−Χ(x), where |K(y−x)−K(z−x)| ≤ C|x|^{−s−1}. By antisymmetry the double integral equals ½∬[Χ(x)W(z)−Χ(z)W(x)]K(z−x)dμdμ, and the bracket is at most C|x−z| and vanishes if x or z is outside B(0,80); so it is at most C∬_{B(0,80)²}|x−z|^{1−s}dμdμ ≤ C (growth: ∫_{|x−z|<200}|x−z|^{1−s}dμ(x) ≤ C). Hence |∫Χ(x)K(y−x)dμ(x)| ≤ C. Finally Χ(x)−η(y−x) = 0 for |x−y| < 1 and for |x| > 80, so |L(y)| ≤ C. ∎

*Here the growth exponent s of μ at large distances is used:* for μ = 𝓗^{k} on a k-plane one has 𝓛W ~ 1/(s−n).

## 4. The multipliers near s = n, κ = 2 (Lemma 3)

Let 𝒦 = {(s,κ): n ≤ s ≤ n+ε_0, 1 ≤ κ ≤ 2, s+κ/2 ≤ n+1}. It is compact and contains (n,2); on 𝒦 we have a = 1−κ/2 ∈ [0,½], s′ ≤ n+2 ≤ d and n+½ ≤ σ ≤ n+1 ≤ d−1. For l ≥ 0, ξ ∈ ℝ∖{0} let (CI, (1.8))

β_l(ξ) = C_{s,κ}·ξ Im k_l(ξ), k_l(ξ) = Γ((l+σ+iξ)/2)Γ((l−a−iξ)/2) / [Γ((l+d−σ−iξ)/2)Γ((l+d+a+iξ)/2)],

C_{s,κ} = π^{d/2−1}Γ((d+1−s′)/2)/(2(s′−1)Γ((s′−1)/2)), which lies between two positive constants on 𝒦. (In CI the arguments are written with κ/2 = 1−a.)

**Lemma 3.** For (s,κ) ∈ 𝒦: (i) β_l(ξ) > 0 for all l ≥ 0 and ξ ≠ 0. (ii) β_l(ξ) ≥ c_l min{ξ²,|ξ|^{−d}} with c_l = c_l(n,d) > 0. (iii) β_0(ξ) ≥ c min{ξ²/(a²+ξ²), |ξ|^{−d}} with c = c(n,d) > 0.

*Proof.* β_l is even; let ξ > 0, η = ξ/2 (η has this meaning only in this proof). As in CI, §3.3, let A(u) = Im log Γ(u+iη), T(u) = arg(u+iη) ∈ (0,π), a_l = (l−a)/2, M_1 = (s+1)/2, M_2 = (d+1−s′)/2 ≥ ½. The four real parts are a_l+M_1, a_l, a_l+M_2, a_l+M_1+M_2, and Θ_l = ∫_{a_l}^{a_l+M_2}[A′(u)−A′(u+M_1)]du is an argument of k_l(ξ), A′(u) = Σ_{j≥0}η/((u+j)²+η²).

(i) *We prove 0 < Θ_l < π for every good pair (s,d) and every 0 ≤ κ ≤ 2 with s+κ ≤ d* (this gives also the positivity needed in (F1)). Here a_l ≥ −½, M_1 > 1, M_2 ≥ ½. *Θ_l > 0:* for u > −½ and j ≥ 0 we have |u+j| < u+j+M_1, so each term of A′(u) is larger than the corresponding term of A′(u+M_1). *Θ_l < π:* since A(u+1) = A(u)+T(u),

(4.1) π−Θ_l = [π−T(a_l)−T(a_l+1)]+Ξ_l, Ξ_l = A(a_l+2)+A(a_l+M_1+M_2)−A(a_l+M_1)−A(a_l+M_2),

and the bracket is ≥ 0, because a_l ≥ −½ (CI, (3.5)). So it is enough to show Ξ_l > 0. A is increasing. If M_1 ≤ 2, then Ξ_l ≥ A(a_l+M_1+M_2)−A(a_l+M_2) > 0; if M_2 ≤ 2, then Ξ_l ≥ A(a_l+M_1+M_2)−A(a_l+M_1) > 0. Let M_1, M_2 > 2. Put p_1 = 3/2+κ/4, p_2 = (d+1)/2−κ/4 and let σ_1 ≤ σ_2 be the numbers σ/2, (d−σ)/2 in increasing order. Then Ξ_l = A(p_1+l/2)+A(p_2+l/2)−A(σ_1+l/2)−A(σ_2+l/2), p_1 < σ_1 ≤ σ_2 < p_2, because σ/2−p_1 = M_1−2, (d−σ)/2−p_1 = M_2−2 and p_2−σ_2 = σ_1+½−κ/4 > 0. The function f(κ) = ψ(p_1)+ψ(p_2)−ψ(σ/2)−ψ((d−σ)/2) satisfies f(0) > 0 by (G), and 4f′(κ) = [ψ′(p_1)−ψ′(σ/2)]+[ψ′((d−σ)/2)−ψ′(p_2)] > 0, since ψ′ is decreasing and the order just shown holds for all smaller κ as well as long as M_2 > 2 (M_2 decreases in κ, M_1 does not depend on κ). So f(κ) > 0, that is ∫_{p_1}^{σ_1}ψ′ < ∫_{σ_2}^{p_2}ψ′. By [Riesz transforms of measures as sums of square functions, Lemma 4.2], used in the same way in CI, (3.7), λ(u) = A′(u+l/2)/ψ′(u) is increasing on (0,∞). Hence ∫_{p_1}^{σ_1}A′(u+l/2)du ≤ λ(σ_1)∫_{p_1}^{σ_1}ψ′ < λ(σ_2)∫_{σ_2}^{p_2}ψ′ ≤ ∫_{σ_2}^{p_2}A′(u+l/2)du, which is Ξ_l > 0. In particular 0 < sin Θ_l and β_l(ξ) > 0.

(ii) For fixed l the function ξ Im k_l(ξ) is positive and continuous on 𝒦×(0,∞). *Large ξ:* by Stirling's formula |k_l| ~ η^{s′−d−1} and Θ_l = M_1M_2/η+O(η^{−2}) uniformly on 𝒦, so ξ Im k_l ≥ cξ^{s′−d−1} ≥ cξ^{−d}. *Small ξ, l ≥ 1:* a_l ≥ ¼, all arguments of Γ stay in a compact subset of (0,∞), |k_l| ≥ c, and cη ≤ Θ_l ≤ Cη (lower bound: the terms j = 0). So ξ Im k_l ≥ cξ². For l = 0 (ii) follows from (iii).

(iii) Large ξ as before. Let 0 < ξ ≤ 1. Since Γ(−(a+iξ)/2) = −2Γ(1−(a+iξ)/2)/(a+iξ),

k_0(ξ) = −2G(ξ)/(a+iξ), G(ξ) = Γ((σ+iξ)/2)Γ(1−(a+iξ)/2)/[Γ((d−σ−iξ)/2)Γ((d+a+iξ)/2)],

and G is continuous on 𝒦×[0,1], real and positive for ξ = 0, with Im G(ξ) = ξG_1(ξ), G_1 continuous on 𝒦×[0,1]. Hence

ξ Im k_0(ξ) = (2ξ²/(a²+ξ²))·g(ξ), g = Re G−aG_1.

g is continuous on the compact set 𝒦×[0,1], and g > 0 for ξ > 0 by (i). For ξ = 0 and a = 0, g = G(0) > 0. For ξ = 0 and a > 0: as ξ → 0, |k_0(ξ)| → 2G(0)/a > 0, π−Θ_0 → 0 (both terms in (4.1) tend to 0) and, by (4.1), π−Θ_0 ≥ Ξ_0 with Ξ_0/η → ψ(a_0+2)+ψ(a_0+M_1+M_2)−ψ(a_0+M_1)−ψ(a_0+M_2). This limit is positive: if M_1 ≤ 2 or M_2 ≤ 2, because ψ is strictly increasing on (0,∞), and otherwise because it is f(κ). So lim ξ^{−1}Im k_0(ξ) > 0, that is, g(0) > 0. Therefore g ≥ c > 0. ∎

(Numerical check: (n,d) = (2,4), (2,5), (2,8), (3,5), (3,6), (4,7), (6,8) and others, s−n = 0, 0.02, 0.1, 0.25, l ≤ 200: no sign change; the quotient in (iii) stays away from 0.)

**Lemma 4 (sum of squares).** Let n < s ≤ n+ε_0, 1 ≤ κ < κ_c. For μ-a.e. x we have ∬|B_x|dρdρ < ∞, ∫|y−x|^{−σ}dρ(y) < ∞ and, for every finite set of pairs (l,m),

(4.2) Q_x(ρ) ≥ Σ_{(l,m)}∫_ℝβ_l(ξ)|ĥ_{lm}(ξ;x)|²dξ, ĥ_{lm}(ξ;x) = ∫|y−x|^{−σ−iξ}Y_{lm}((y−x)/|y−x|)dρ(y).

Here Y_{lm} is an orthonormal basis of the spherical harmonics on S^{d−1}. In particular Q_x(ρ) ≥ 0.

*Proof.* The two integrability statements follow from Lemma 1 and (1.2). For *bounded* ρ with compact support CI, Theorem 7(b), is (4.2) with equality for the sum over all (l,m) (here s′ < d). Fix x as above. Let ρ_δ be the restriction of ρ to {|y−x| > δ}, G the group generated by the dilations and rotations about x, and ρ_{δ,ε} = ∫η_ε(g)g_*ρ_δdg with a smooth approximate identity η_ε on G. As G acts transitively on ℝ^d∖{x}, ρ_{δ,ε} has a bounded density with compact support. For |y−x|, |z−x| ≥ δ/2, |B_x(y,z)| ≤ C_δ(1+|y−z|^{1−s′}); the averages of |gy−g′z|^{1−s′} over small g, g′ are at most C_δ|y−z|^{1−s′}, and ∬|y−z|^{1−s′}dρdρ < ∞. By dominated convergence Q_x(ρ_{δ,ε}) → Q_x(ρ_δ) as ε → 0, and Q_x(ρ_δ) → Q_x(ρ) as δ → 0. The numbers ĥ_{lm}(ξ;x) converge in the same way for every ξ. Since all β_l ≥ 0, Fatou's lemma gives (4.2). ∎ (This is [R6] of 1.17b.)

## 5. The potential P (Lemma 5)

**Lemma 5.** Let n < s ≤ n+ε_0, 1 ≤ κ < κ_c. Then (aP(y))² ≤ C·a·Q_y(ρ) for μ-a.e. y ∈ B(0,8), with C independent of s, κ, μ.

*Proof.* Let y be as in Lemma 4, let m be the image of ρ under z ↦ t = log|z−y|, and h = e^{−σt}m; this is a finite measure on (−∞,t_0], t_0 = log 10, and its Fourier transform ĥ(ξ) = ∫e^{−iξt}dh(t) is |S^{d−1}|^{1/2}ĥ_{00}(ξ;y). Since 1−s′+σ = a, P(y) = ∫e^{(1−s′)t}dm(t) = ∫e^{at}dh(t). Fix E ∈ C^∞(ℝ) with E(u) = e^u for u ≤ 3, E(u) = 0 for u ≥ 5 and ∫E = 0. As a ≤ 1 and t_0 ≤ 3, aP(y) = ∫aE(at)dh(t). The Fourier transform of t ↦ aE(at) is Ê(ξ/a); Ê is a Schwartz function (E is smooth, all its derivatives are integrable, and so are those of u^jE) and Ê(0) = 0. So by Plancherel, the Cauchy–Schwarz inequality and Lemmas 3(iii), 4

(aP(y))² ≤ C∫|Ê(ξ/a)|²β_0(ξ)^{−1}dξ·∫β_0|ĥ|²dξ ≤ C∫|Ê(ξ/a)|²[(a²+ξ²)/ξ²+|ξ|^d]dξ·Q_y(ρ) ≤ C·a·Q_y(ρ),

because with ξ = au the integral is a∫|Ê(u)|²[(1+u²)/u²+a^d|u|^d]du, and a ≤ 1. ∎

(To justify Plancherel for the measure h, convolve h with an approximate identity; ĥ is bounded and Ê(·/a) is integrable.)

## 6. A lower bound (Lemma 6)

For φ ∈ C_c^∞(0,∞) and a spherical harmonic Y let S_t^{φY,σ}ρ(x) = t^{−σ}∫φ(|y−x|/t)Y((y−x)/|y−x|)dρ(y). Fix φ_0 ∈ C_c^∞((½,2)), φ_0 ≥ 0, φ_0 ≠ 0, and put φ^σ = φ−φ_0∫φt^{σ−1}dt/∫φ_0t^{σ−1}dt, so that ∫φ^σt^{σ−1}dt = 0. Let (φ_i,Y_i)_{i≥1} be the sequence of CI, §6.2: φ_i runs through a countable set that is dense in C_c^∞(0,∞) in the sense of C³ with supports in a fixed compact set, and Y_i through all Y_{lm}. S_t^{i,σ} := S_t^{φ_i^σY_i,σ}.

**Lemma 6.** There are N ∈ ℕ and c_0 > 0, depending only on n, d, such that for all s ∈ [n,n+ε_0], σ ∈ [n+½,n+1] and all measures λ with supp λ ⊂ B̄(0,2), λ(ℝ^d) ≥ ½ and λ(B(x,r)) ≤ r^s for all x, r:

Σ_{i≤N}∫∫_{1/N}^N|S_t^{i,σ}λ(x)|²(dt/t)dλ(x) ≥ c_0.

*Proof.* If not, there are s_j, σ_j, λ_j with N = j and the sum less than 1/j. Pass to a subsequence: s_j → s_∞ ≥ n, σ_j → σ_∞ ∈ [n+½,n+1], λ_j → λ weakly. Then λ ≠ 0 has compact support and λ(B(x,r)) ≤ r^{s_∞}; so λ has no atoms. For fixed i, S_t^{i,σ_j}λ_j(x) → S_t^{i,σ_∞}λ(x) uniformly on compact sets of (x,t), t > 0; hence S_t^{i,σ_∞}λ(x) = 0 for all i, t > 0, x ∈ supp λ. By density ∫φ(|z−x|)Y((z−x)/|z−x|)dλ(z) = 0 for all x ∈ supp λ, all Y and all φ ∈ C_c^∞(0,∞) with ∫φt^{σ_∞−1}dt = 0. By CI, Lemma 6.1, λ is a multiple of a point mass, or σ_∞ is an integer and λ = c𝓗^{σ_∞} on an affine σ_∞-plane. The first is excluded, since there are no atoms, and the second, since supp λ is bounded. ∎

**Lemma 7.** For n < s ≤ n+ε_0, 1 ≤ κ < κ_c: 𝒬 := ∫Q_x(ρ)dμ(x) ≥ c_1 with c_1 = c_1(n,d) > 0.

*Proof.* Let φ = φ_i^σ, Y = Y_{lm}. For x as in Lemma 4 the function v ↦ S_{e^v}^{φY,σ}ρ(x) is the convolution of the finite signed measure "e^{−σt}∫Y dρ over the sphere of radius e^t" with v ↦ e^{−σv}φ(e^{−v}); the Fourier transform of the first is ĥ_{lm}(·;x), that of the second is φ̃(ξ) = ∫_0^∞φ(t)t^{σ+iξ}dt/t, φ̃(0) = 0, |φ̃(ξ)|² ≤ C_φmin{ξ²,|ξ|^{−d}}. So by Lemma 3(ii) and Lemma 4

∫_0^∞|S_t^{i,σ}ρ(x)|²dt/t = (2π)^{−1}∫|φ̃ĥ_{lm}|²dξ ≤ C_iQ_x(ρ).

C_i is bounded for i ≤ N, uniformly in σ ∈ [n+½,n+1], since φ_i^σ depends continuously on σ. Q_x(ρ) ≥ 0 and ρ ≤ μ. Hence 𝒬 ≥ ∫Q_x(ρ)dρ(x) ≥ cΣ_{i≤N}∫∫_0^∞|S_t^{i,σ}ρ|²(dt/t)dρ ≥ cc_0, by Lemma 6 for λ = ρ (ρ(B(x,r)) ≤ μ(B(x,r)) ≤ r^s, ρ(ℝ^d) ≥ ½). ∎

## 7. Proof of Theorem Z

Let n < s ≤ n+min(¼,ε_0) and suppose that there is a nonzero 1-nice reflectionless measure for the exponent s. Normalize it as in (1.1). Choose κ < κ_c with a = 1−κ/2 = 2(s−n); this is possible, because a > s−n means κ < κ_c, and a ≤ ½ means κ ≥ 1. By (2.1), Lemmas 2 and 5, and (3.2)

𝒬 = (1/(s′−1))∫aP·𝓛W dμ ≤ C∫_{B(0,8)}(CaQ_y(ρ))^{1/2}dμ(y)+Ca ≤ C(a𝒬)^{1/2}+Ca,

where we used μ(B(0,8)) ≤ C and Q_y ≥ 0. (𝒬 < ∞ by Lemma 1.) So 𝒬 ≤ C_2a = 2C_2(s−n). Together with Lemma 7, s−n ≥ c_1/(2C_2). So Theorem Z holds with η = min{¼, ε_0, c_1/(2C_2)}. ∎

## 8. Corollary, remarks, limits of the method

**Proof of Corollary Z′.** On the sheet N047 (after Eiderman–Nazarov, arXiv:1701.04500, proof of Theorem 2.3, and the limit lemma of Jaye–Nazarov) it is shown for each s ∈ (1,d−1): if the only nice reflectionless measure for the exponent s is 0, then the maximum principle holds for s. Apply this with Theorem Z. ∎

**R1 (other pairs).** (G) is used only for the positivity β_l > 0, in (F1) for all κ ∈ (0,κ_c) and in Lemma 3 for κ near κ_c. For pairs that are not good, β_l > 0 fails for κ = 0; then the regularity (F1) is not known.

**R2 (n = 1).** The same proof for n = 1, d ≥ 3 gives a right neighbourhood of 1; CI gives (1,4/3+η_d).

**R3 (what one gets for every s ∈ (n,n+1)).** The proof shows more precisely: if μ is reflectionless with θ_μ ≤ 1, then with a = s−n (let κ ↑ κ_c)

limsup_{κ↑κ_c}∫Q^κ_x(Wμ)dμ(x) ≤ C(s−n).

By CI, Section 10, the left side controls the deviation of Wμ from multiples of 𝓗^{n+1} on (n+1)-planes. So reflectionless measures would have to be nearly (n+1)-planar on average, with an error O((s−n)^{1/2}), at all scales; and this contradicts growth of order s only if s−n is small.

**R4 (why not for all s).** For s ↑ n+1 the factor a tends to 1, and nothing small is left. This is not an artefact: for s = n+1 there are (n+1)-planes, and a nonzero reflectionless measure for s_j ↑ n+1 would converge to a reflectionless measure of integer dimension with growth n+1. Whether these are all flat is Question 4.10 of Tolsa. So the interval to the left of an integer needs a new idea.

**R5 (physical picture).** A piece of μ is extended in at least k = n+1 dimensions (CI, Theorem 5). In a k-plane E a mass in the direction ω pushes the piece together with the strength (s+1)|P_Eω|²−k ≤ s+1−k = s−n. Growth of order s bounds the total far mass, so for small s−n the push cannot balance the self-repulsion of the piece.

**What is quoted.** CI, Prop. 7.2, Theorem 7, §3.3 with Lemma 3.1, Lemma 6.1 (paper final, passed two paper audits); for the corollary the argument on the sheet N047. The trick "centre over the full measure, no cut-off error, factor a, pole of a Γ-factor" is from item 1.17b, Theorem T, of the sweep report; there κ → 2 and the measure is regular at all small scales. New here: for s ∉ ℤ one can go up to κ_c, the factor is then s−n, the remaining terms are bounded uniformly as s ↓ n, and the form is bounded below because Wμ has compact support.

**Where to attack.**
1. Lemma 1: absolute integrability for 1 ≤ κ < κ_c; the separation of the first brace; (1.3).
2. Lemma 2: the constant must not depend on s−n (it uses growth s at infinity and D = 0 a.e.).
3. Lemma 3 (iii) near (s,κ) = (n,2): two small parameters a, ξ.
4. Lemma 6: uniformity in σ up to σ = n+1, where planes are invisible; they are excluded only because supp λ is bounded.
5. The order of the choices in §7: κ depends on s; C_2, c_1 do not.

## 9. Proposed text for the sheets

*N052 (a), after Theorem I:* "**Theorem.** Let 2 ≤ n ≤ d−2 be integers such that the pair (n,d) is good (that is d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12). There is η = η(n,d) > 0 such that for n < s < n+η every reflectionless measure for the s-Riesz transform with μ(B(x,r)) ≤ r^s is 0. So the answer to (a) is yes for s slightly larger than any integer (for n = 1: 1 < s < 4/3+η_d, Theorem I). Open: s ∈ [n+η,n+1) for these n, in particular s slightly smaller than an integer ≥ 2 (and ≤ d−1)."

*N047:* "The maximum principle holds for these s."
