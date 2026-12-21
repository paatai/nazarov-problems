Curated by Paata Ivanisvili

# N127, direction (ii): uniform log-integrability of every order does not imply the Λ(q) property for q > 4

Problem id: **N127** (Target I of the fifteenth pass). Constructor A. Started 14:15 PT, first save 14:29 PT, first complete proof 14:42 PT,
final version 15:03 PT, Monday 21 December 2026.

**Status: PROVED (counterexample to direction (ii) of N127 for every pair (p,q) with p > 2, q > 4; the range 2 < q ≤ 4 stays open).**
Notation of the sheet: (b)_p means that Λ is a Λ(p)-set, (c)_p means K_p(Λ) < ∞ (uniform log^{(p−2)/2}-integrability). Direction (ii) is
"(c)_p ⇒ (b)_{p−ε} for all 0 < ε < p−2".
**Theorem 1.** For every q > 4 there is a set Λ of positive integers such that K_p(Λ) < ∞ for **every** p > 2 (even
μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0 and all f with spec f ⊂ Λ, ‖f‖₂ = 1), but Λ is **not** a Λ(q)-set. In addition every integer
has at most one representation λ+λ' with λ ≤ λ' in Λ, so R(Λ) = 1 (Λ is a Zygmund spectrum) and Λ is a Λ(4)-set.
Hence "(c)_p ⇒ (b)_q" fails for all p > 2 and q > 4, and part (ii) of the conjecture is false for every p > 4 (take q ∈ (4,p)).
The new ingredient is **Theorem 2**: finite sets F ⊂ {0,…,n−1}^r whose points differ pairwise in at least κr coordinates and whose
λ_4-constant is bounded satisfy a small-ball estimate P(|f| ≤ ε) ≤ 8λ⁴ε^γ with γ = γ(n,κ) > 0, uniformly in the dimension r.

**Not claimed:** anything about direction (ii) for 2 < q ≤ 4 (so nothing about N127 for 2 < p ≤ 4); anything about direction (i) beyond the special
class of Theorem 2; one single Λ that is not Λ(q) for every q > 4; any sharp constant or the optimal decay rate in Theorem 1.

## 1. Claim ledger

| no. | claim | tag |
|---|---|---|
| T1 | for each q > 4 a set Λ ⊂ ℕ with K_p(Λ) < ∞ for all p > 2, R(Λ) = 1, λ_4(Λ) ≤ 2^{1/4}, λ_q(Λ) = ∞ | [proved] |
| T2 | F ⊂ {0,…,n−1}^r, pairwise Hamming distance ≥ κr, λ_4(F) ≤ λ ⇒ P(\|f\| ≤ ε) ≤ 8λ⁴ε^γ (γ = κ/(4(n−1)log 3)) for f ∈ L²_F, ‖f‖₂ = 1 | [proved] |
| C2.1 | under the hypotheses of T2: K_p(F) ≤ C(p,n,κ)(1+log λ_4(F))^{(p−2)/2}, every p > 2 | [proved] |
| L4 | F ⊂ {0,…,n−1}^r, q > 2 ⇒ λ_q(F) ≥ (#F)^{1/2}(2n^{1/q})^{−r} | [proved] (known in substance) |
| L5 | the explicit sets: thinned graphs {(x,x²) : x ∈ 𝔽_{n^l}} ⊂ {0,…,n−1}^{2l} | [proved] (construction classical) |
| G | gluing of finite sets with a uniform power small-ball estimate into one Λ ⊂ ℕ (exact coupling along a divisibility chain) | [proved] |
| R9 | for all p, q > 2: if λ_q(F) ≤ Ψ(C) for all finite F with K_p(F) ≤ C, then Ψ(C) ≥ exp(cC^{2/(p−2)}) for large C | [proved] |
| R10 | if Theorem 2 holds with λ_{q₀} in place of λ_4 for some q₀ ∈ (2,4), then direction (ii) fails for every q > q₀ | [conditional on (ML), §6] |
| N | sanity checks of L1, T2, L4, L5 and the coupling, small parameters (`code_A/checks.py`, output `code_A/checks_out.txt`) | [numerical] |

## 2. Setting and precise statements

𝕋 = ℝ/2πℤ, μ = normalized Lebesgue measure, log₊ = max(log,0). For p > 2 put s = (p−2)/2. For Λ ⊂ ℤ let L²_Λ = {f ∈ L²(𝕋) : f̂(k) = 0 for k ∉ Λ},

 λ_p(Λ) = sup{‖f‖_p/‖f‖₂ : 0 ≠ f ∈ L²_Λ}, K_p(Λ) = sup{∫_𝕋 log^s(1+1/|f|)dμ : f ∈ L²_Λ, ‖f‖₂ = 1}, R(Λ) = sup_{k≠0}#{(λ,λ') ∈ Λ² : λ−λ' = k}.

For finite F ⊂ ℤ^r the same quantities are defined with functions f(z) = Σ_{m∈F}c_mz^m, z = (z_1,…,z_r) ∈ 𝕋^r (|z_j| = 1), Haar probability measure P on
𝕋^r and expectation E; ‖f‖₂² = Σ|c_m|². The *Hamming distance* of m, m' ∈ ℤ^r is the number of coordinates in which they differ. A polynomial "with exponents in
{0,…,n−1}^k" is a function Σ_{a∈{0,…,n−1}^k}g_az^a on 𝕋^k.

**Theorem 1.** Let q > 4. There are a set Λ of positive integers and constants C, c > 0 (depending on q) such that
(a) μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0 and all f ∈ L²_Λ with ‖f‖₂ = 1; hence K_p(Λ) < ∞ for every p > 2;
(b) every integer has at most one representation λ+λ' with λ ≤ λ', λ, λ' ∈ Λ; hence R(Λ) = 1 and ‖f‖₄ ≤ 2^{1/4}‖f‖₂ for f ∈ L²_Λ;
(c) sup{‖f‖_q : f ∈ L²_Λ, ‖f‖₂ = 1} = ∞, i.e. Λ is not a Λ(q)-set.

**Theorem 2.** Let n ≥ 2, 0 < κ ≤ 1, r ≥ 1 and let F ⊂ {0,…,n−1}^r be such that any two distinct points of F have Hamming distance ≥ κr. Let λ = λ_4(F). Then
for every f ∈ L²_F with ‖f‖₂ = 1 and every 0 < ε ≤ 1

 P(|f| ≤ ε) ≤ 8λ⁴ε^γ, γ = κ/(4(n−1)log 3).

**Corollary 2.1.** Under the hypotheses of Theorem 2, K_p(F) ≤ C(p,n,κ)(1+log λ_4(F))^{(p−2)/2} for every p > 2.

*Heuristics.* Λ(q) fails because of values |f| ~ e^{cr} on sets of measure e^{−c'r}. Values |f| ~ e^{−cr} on sets of measure e^{−c'r} cost only r^se^{−c'r} in
∫log^s(1/|f|). In one variable (intervals, progressions) the two effects are linked by zeros of high order; in high dimension they decouple, and
Theorem 2 excludes the dangerous intermediate small values.

## 3. Proof of Theorem 2

**Lemma 1 (one variable).** Let n ≥ 2, β = 1/(2(n−1)) and P(z) = Σ_{a=0}^{n−1}A_az^a ≢ 0. If z is uniform on the unit circle, then
E|P(z)|^{−β} ≤ 3(Σ_a|A_a|²)^{−β/2}.

*Proof.* Let d ≤ n−1 be the degree of P. If d = 0, |P| = |A_0| and the claim is trivial. Otherwise P(z) = A_dΠ_{i≤d}(z−ζ_i), ζ_i = |ζ_i|e^{iφ_i}
(any φ_i if ζ_i = 0). Put D = |A_d|Π_i max(1,|ζ_i|) and p_i(z) = (z−ζ_i)/max(1,|ζ_i|), so |P| = DΠ_i|p_i|. For |z| = 1:
* |p_i(z)| ≤ (1+|ζ_i|)/max(1,|ζ_i|) ≤ 2, so (Σ|A_a|²)^{1/2} = ‖P‖₂ ≤ ‖P‖_∞ ≤ 2^dD.
* |p_i(z)| ≥ ½|z−e^{iφ_i}|. If |ζ_i| ≤ 1: |z−e^{iφ_i}| ≤ |z−ζ_i|+(1−|ζ_i|) ≤ 2|z−ζ_i|, since |z−ζ_i| ≥ 1−|ζ_i|. If ρ = |ζ_i| > 1: |p_i(z)| = |z/ρ−e^{iφ_i}| ≥ 1−1/ρ and
  |z−e^{iφ_i}| ≤ |z−z/ρ|+|z/ρ−e^{iφ_i}| ≤ (1−1/ρ)+|p_i(z)| ≤ 2|p_i(z)|.
By Hölder's inequality with d factors and rotation invariance, E Π_i|p_i|^{−β} ≤ Π_i(E|p_i|^{−dβ})^{1/d} ≤ 2^{dβ}E|z−1|^{−dβ} ≤ 2^{dβ}(E|z−1|^{−1/2})^{2dβ},
the last step because dβ ≤ 1/2. Since |e^{iθ}−1| = 2|sin(θ/2)| ≥ 2|θ|/π for |θ| ≤ π, E|z−1|^{−1/2} ≤ (1/π)∫₀^π(2θ/π)^{−1/2}dθ = 2^{1/2}. Hence
E|P|^{−β} ≤ D^{−β}2^{2dβ} ≤ (2^{−d}‖P‖₂)^{−β}2^{2dβ} = 2^{3dβ}‖P‖₂^{−β} ≤ 2^{3/2}‖P‖₂^{−β}. ∎

**Lemma 2 (k variables).** Let β = 1/(2(n−1)), k ≥ 0 and let g ≢ 0 be a polynomial on 𝕋^k with exponents in {0,…,n−1}^k. Then E|g|^{−β} ≤ 3^k‖g‖₂^{−β}.

*Proof.* Induction on k; for k = 0, |g| is constant. (A nonzero polynomial vanishes only on a null set: by Fubini and induction, since a nonzero
one-variable polynomial has finitely many zeros.) Write g = Σ_{a=0}^{n−1}z_k^aA_a(z_1,…,z_{k−1}), σ_a = ‖A_a‖₂, σ² = Σσ_a² = ‖g‖₂². For almost all
(z_1,…,z_{k−1}) not all A_a vanish, and Lemma 1 gives E_{z_k}|g|^{−β} ≤ 3(Σ_a|A_a|²)^{−β/2}. Let w_a = σ_a²/σ² for the a with σ_a > 0 (the other A_a are 0). The function
t ↦ t^{−β/2} is convex on (0,∞), so by Jensen's inequality (Σ_a|A_a|²)^{−β/2} = σ^{−β}(Σ_aw_a|A_a|²/σ_a²)^{−β/2} ≤ σ^{−β}Σ_aw_a(|A_a|/σ_a)^{−β}. Integrate over
z_1,…,z_{k−1} and use E|A_a|^{−β} ≤ 3^{k−1}σ_a^{−β} (induction): E|g|^{−β} ≤ 3·3^{k−1}σ^{−β}Σw_a = 3^k‖g‖₂^{−β}. ∎

*Proof of Theorem 2.* If |F| = 1, then |f| = 1. Let |F| ≥ 2, f = Σ_{m∈F}c_mz^m with Σ|c_m|² = 1, and
g = |f|² = Σ_{h∈ℤ^r}ĝ(h)z^h, ĝ(h) = Σ_{m−m'=h}c_mc̄_{m'}. Then ĝ(0) = 1 and Σ_h|ĝ(h)|² = ‖g‖₂² = ‖f‖₄⁴ ≤ λ⁴. If h ≠ 0 and ĝ(h) ≠ 0, then h = m−m' with m ≠ m' in F, so
supp h := {j : h_j ≠ 0} has at least κr elements.

For J ⊂ {1,…,r} write z = (z_J,z_{J^c}) and let V_J(z_{J^c}) = E_{z_J}|f|². For fixed z_{J^c}, f is a polynomial in z_J with exponents in {0,…,n−1}^J, and
its norm in L²(𝕋^J) is V_J(z_{J^c})^{1/2}. By Lemma 2 (with k = |J|) and Chebyshev's inequality, for every z_{J^c} with V_J(z_{J^c}) > 1/4

 P_{z_J}(|f| ≤ ε) ≤ ε^βE_{z_J}|f|^{−β} ≤ 3^{|J|}ε^βV_J^{−β/2} ≤ 2·3^{|J|}ε^β. (3.1)

Integration over z_J removes exactly the frequencies h with J∩supp h ≠ ∅, so V_J = 1+Σ_{h≠0, J∩supp h=∅}ĝ(h)z^h and, by Parseval,
Var V_J = Σ_{h≠0, J∩supp h=∅}|ĝ(h)|². Now let J be a uniformly random k-element subset of {1,…,r}, 0 ≤ k ≤ r. For S ⊂ {1,…,r}, |S| = w ≥ κr,
P(J∩S = ∅) = Π_{i=0}^{k−1}(r−w−i)₊/(r−i) ≤ (1−w/r)^k ≤ e^{−κk}, because (r−w−i)/(r−i) ≤ (r−w)/r. Averaging over J, the mean of Var V_J is at most e^{−κk}Σ_h|ĝ(h)|² ≤ e^{−κk}λ⁴; so
there is a set J with |J| = k and Var V_J ≤ e^{−κk}λ⁴. For this J, P(V_J ≤ 1/4) ≤ P(|V_J−1| ≥ 3/4) ≤ (16/9)e^{−κk}λ⁴, and with (3.1)

 P(|f| ≤ ε) ≤ 2λ⁴e^{−κk}+2·3^kε^β for every integer 0 ≤ k ≤ r. (3.2)

Let k₀ = β log(1/ε)/(2log 3), so 3^{k₀} = ε^{−β/2}. If k₀ ≤ r, take k = ⌊k₀⌋: 3^kε^β ≤ ε^{β/2} and e^{−κk} ≤ e^{κ}e^{−κk₀} ≤ e·ε^{κβ/(2log 3)} = e·ε^γ. If k₀ > r, take J = {1,…,r} in (3.1): V_J = ‖f‖₂² = 1, so
P(|f| ≤ ε) ≤ 2·3^rε^β ≤ 2ε^{β/2}. As γ = κβ/(2log 3) ≤ β/2 and λ ≥ 1, in both cases P(|f| ≤ ε) ≤ 2eλ⁴ε^γ+2ε^{β/2} ≤ (2e+2)λ⁴ε^γ ≤ 8λ⁴ε^γ. ∎

*Proof of Corollary 2.1.* Let L = γ^{−1}log(8λ⁴) (≥ 0). By Theorem 2, P(|f| < e^{−u}) ≤ min(1,e^{−γ(u−L)}), so
E log₊^s(1/|f|) = ∫₀^∞su^{s−1}P(|f| < e^{−u})du ≤ L^s+∫_L^∞su^{s−1}e^{−γ(u−L)}du ≤ C(s,γ)(1+L)^s; finally log(1+1/t) ≤ log 2+log₊(1/t). ∎

## 4. Large values, and the finite sets

**Lemma 4.** Let ∅ ≠ F ⊂ {0,…,n−1}^r, q > 2 and f_F = Σ_{m∈F}z^m. Then ‖f_F‖_q ≥ |F|(2n^{1/q})^{−r}, so λ_q(F) ≥ |F|^{1/2}(2n^{1/q})^{−r}.

*Proof.* Let φ(z) = n^{−1}(Σ_{i=0}^{2n−1}z^i)(Σ_{i'=0}^{n−1}z^{−i'}). For 0 ≤ a ≤ n−1, i−i' = a is solvable for every i' ∈ {0,…,n−1} with i = a+i' ≤ 2n−2, so φ̂(a) = 1. By the Cauchy–Schwarz
inequality ‖φ‖₁ ≤ n^{−1}(2n)^{1/2}n^{1/2} = 2^{1/2}, and ‖φ‖_∞ ≤ 2n. With 1/q+1/q' = 1, ‖φ‖_{q'} ≤ ‖φ‖_∞^{1/q}‖φ‖₁^{1/q'} ≤ 2^{1/q+1/(2q')}n^{1/q} = 2^{1/2+1/(2q)}n^{1/q} ≤ 2n^{1/q}. Put ψ(z) = Π_jφ(z_j); then ψ̂(m) = 1 for m ∈ F,
so |F| = ∫f_Fψ̄ ≤ ‖f_F‖_q‖ψ‖_{q'} = ‖f_F‖_q‖φ‖_{q'}^r. And ‖f_F‖₂ = |F|^{1/2}. ∎

**Lemma 5.** Let q > 4, κ = 1/4−1/q, ϑ = κ/2, and let n be an odd prime with n^ϑ ≥ 2^{5/2}. For every even r = 2l there is F_r ⊂ {0,…,n−1}^r such that
(i) m₁+m₂ = m₃+m₄ with m_i ∈ F_r implies {m₁,m₂} = {m₃,m₄};
(ii) distinct points of F_r have Hamming distance ≥ κr;
(iii) ‖f_{F_r}‖_q ≥ 2^r|F_r|^{1/2}, so λ_q(F_r) ≥ 2^r.

*Proof.* Let 𝔽 be the field with n^l elements. A basis of 𝔽 over ℤ/nℤ identifies x ∈ 𝔽 with its coordinate vector in {0,…,n−1}^l; let S = {(x,x²) : x ∈ 𝔽} ⊂ {0,…,n−1}^{2l}, |S| = n^{r/2}. If four points
of S satisfy m₁+m₂ = m₃+m₄ in ℤ^r, then reduction mod n gives x₁+x₂ = x₃+x₄ and x₁²+x₂² = x₃²+x₄² in 𝔽; subtracting from the square of the first equation, 2x₁x₂ = 2x₃x₄, and x₁x₂ = x₃x₄ because n is
odd. So {x₁,x₂} and {x₃,x₄} are the root multisets of the same polynomial T²−σT+π, hence equal, and (i) holds for S and for every subset. Let F_r ⊂ S be maximal with (ii). By maximality every point of S
has Hamming distance < κr from some point of F_r, and at most Σ_{i<κr}C(r,i)(n−1)^i ≤ 2^rn^{κr} points of {0,…,n−1}^r have distance < κr from a given point. So |F_r| ≥ n^{r/2}(2n^κ)^{−r}, and Lemma 4 gives
‖f_{F_r}‖_q|F_r|^{−1/2} ≥ |F_r|^{1/2}(2n^{1/q})^{−r} ≥ (n^{1/4−κ/2−1/q}2^{−3/2})^r = (n^ϑ2^{−3/2})^r ≥ 2^r. ∎

**Uniform estimate for F_r.** Let f ∈ L²_{F_r}. By (i), for each s at most one unordered pair satisfies m+m' = s, so
‖f‖₄⁴ = ‖f²‖₂² = Σ_s|Σ_{m+m'=s}c_mc_{m'}|² = Σ_m|c_m|⁴+Σ_{{m,m'},m≠m'}4|c_m|²|c_{m'}|² ≤ 2(Σ_m|c_m|²)². Hence λ_4(F_r)⁴ ≤ 2, and Theorem 2 gives, for all even r,

 P(|f| ≤ ε) ≤ 16ε^γ (f ∈ L²_{F_r}, ‖f‖₂ = 1, 0 < ε ≤ 1), γ = κ/(4(n−1)log 3) ∈ (0,1), depending on q only. (4.1)

So already for finite sets: K_p(F_r) is bounded in r for every p > 2, while λ_q(F_r) ≥ 2^r → ∞.

## 5. Gluing: proof of Theorem 1

**5.1. The set.** Fix q > 4 and n, κ as in Lemma 5. For j ≥ 1 let r_j = 2j and E_j = F_{r_j} ⊂ {0,…,n−1}^{r_j}. Block j has variables w_j, y_{j,1},…,y_{j,r_j}. List all variables in one sequence
z_1,z_2,…: block 1 = (w_1,y_{1,1},…,y_{1,r_1}), then block 2 = (w_2,y_{2,1},…), and so on; L_j is the position of w_j, so block j is {l : L_j ≤ l < L_{j+1}}, L_1 = 1. Let M_j = |E_1|+…+|E_j|, M₀ = 0,

 δ_j = ½exp(−(M_j+j)²), which decreases in j, with δ_j ≤ 1/2.

Choose integers 1 = Q_1 < Q_2 < … with Q_l | Q_{l+1} and q_l := Q_{l+1}/Q_l ≥ 2n, one after another, so large that
(α) 2πn|E_i|^{1/2}/q_l ≤ 2^{−l−2}δ_i for l in block i;
(β) for j ≥ 2: 2πM_{j−1}^{1/2}N_{j−1}/Q_{L_j} ≤ δ_j/4, where N_{j−1} is the largest element of Λ_1∪…∪Λ_{j−1} and

 Λ_j = {Q_{L_j}+Σ_{i=1}^{r_j}h_iQ_{L_j+i} : h ∈ E_j}, Λ = ⋃_{j≥1}Λ_j ⊂ {1,2,…}.

(N_{j−1} depends only on Q_l with l < L_j, so (β) is a lower bound for q_{L_j−1} = Q_{L_j}/Q_{L_j−1}. The sets E_j and the numbers M_j, δ_j are fixed beforehand.)
Every λ ∈ Λ is Σ_ld_lQ_l with digits d_l ∈ {0,…,n−1}: for λ ∈ Λ_j the digit at L_j is 1, the digits at L_j+1,…,L_j+r_j form h ∈ E_j, all other digits are 0. Since q_l ≥ 2n, sums Σd_lQ_l with digits
0 ≤ d_l ≤ 2n−2 < q_l have a unique mixed-radix representation. So different (j,h) give different λ, and every f ∈ L²_Λ with finite spectrum can be written

 f(x) = Σ_jw_jf_j(y^{(j)}) with z_l = e^{iQ_lx}, f_j ∈ L²_{E_j}(𝕋^{r_j}), ‖f‖₂² = Σ_j‖f_j‖₂² (finite sums; w_j, y^{(j)} are blocks of the z_l). (5.1)

**5.2. Proof of (b).** Let λ_1+λ_2 = λ_3+λ_4 with λ_i ∈ Λ. All digits of the sums are ≤ 2n−2, so the digit vectors satisfy d(λ_1)+d(λ_2) = d(λ_3)+d(λ_4). The digits at the positions L_j show that {j(λ_1),j(λ_2)} = {j(λ_3),j(λ_4)} as
multisets of blocks. If the blocks of λ_1, λ_2 are different, restrict the equation to each block: the element in each block is determined by its digits, so {λ_1,λ_2} = {λ_3,λ_4}. If all four are in block j, the digits
at L_j+1,…,L_j+r_j give h₁+h₂ = h₃+h₄ in ℤ^{r_j}, and Lemma 5(i) gives {λ_1,λ_2} = {λ_3,λ_4}. This proves the first claim of (b). If 0 ≠ k = λ_1−λ_3 = λ_4−λ_2, then λ_1+λ_2 = λ_3+λ_4 and λ_1 ≠ λ_3, so λ_1 = λ_4 and
λ_2 = λ_3, i.e. the two representations of k coincide: R(Λ) = 1. The L⁴ bound for finite spectrum follows as in §4; for general f ∈ L²_Λ use partial sums and Fatou's lemma. ∎

**5.3. Coupling.** Let x be uniform on 𝕋 and U_0,U_1,U_2,… independent uniform on [0,1], independent of x. Put z_l = e^{iQ_lx}. Fix j ≥ 1 and let

 ẑ_l = z_le^{2πiU_l/q_l} (l ≥ L_j), x̂ = x+2πU_0/Q_{L_j} mod 2π.

*Claim.* x̂ is uniform on 𝕋, each ẑ_l is uniform on the unit circle, and x̂, ẑ_{L_j}, ẑ_{L_j+1}, … are independent.
*Proof.* Two facts: (1) if ζ is uniform on the circle and a ≥ 1, then conditionally on ζ^a the point ζ is uniform on the a solutions of ζ^a = const (the law of ζ is invariant under multiplication by a-th roots of unity, which fixes
ζ^a); (2) if in addition U is uniform on [0,1] and independent, then ζe^{2πiU/a} is uniform on the circle conditionally on ζ^a, because (K+U)/a is uniform on [0,1] when K is uniform on {0,…,a−1}.
For l ≥ L_j let 𝒢_l be the σ-algebra generated by z_l, U_l, U_{l+1}, …; since z_{l'} = z_l^{Q_{l'}/Q_l} for l' ≥ l, ẑ_{l'} is 𝒢_l-measurable for all l' ≥ l. Conditionally on 𝒢_{l+1}, i.e. on z_{l+1} = z_l^{q_l} and on
U_{l+1}, U_{l+2}, … (which are independent of (x,U_l)), fact (2) with a = q_l shows that ẑ_l is uniform on the circle. So ẑ_l is independent of 𝒢_{l+1} ∋ ẑ_{l+1}, ẑ_{l+2}, …; by downward induction (from any finite level M) the
variables ẑ_l, L_j ≤ l ≤ M, are independent and uniform. In the same way, conditionally on 𝒢_{L_j}, x is uniform on the Q_{L_j} solutions of e^{iQ_{L_j}x} = z_{L_j}, so x̂ is uniform on 𝕋 and independent of 𝒢_{L_j}. ∎

*Error estimate.* Let f be as in (5.1), ‖f‖₂ ≤ 1. Let f_<(x) = Σ_{i<j}w_if_i(y^{(i)}) as a function of x (a trigonometric polynomial with spectrum in Λ_1∪…∪Λ_{j−1}), and let f_≥(z) = Σ_{i≥j}w_if_i(y^{(i)}) as a function of (z_l)_{l≥L_j}. Then, surely,

 |f(x)−f_<(x̂)−f_≥(ẑ)| ≤ δ_j. (5.2)

Proof: f(x) = f_<(x)+f_≥(z). For the first part, f_< has at most M_{j−1} terms, frequencies ≤ N_{j−1}, and coefficients with Σ|c_ν|² ≤ 1, so |f_<(x)−f_<(x̂)| ≤ Σ|c_ν||ν||x−x̂| ≤ M_{j−1}^{1/2}N_{j−1}2π/Q_{L_j} ≤ δ_j/4 (it is 0 for j = 1). For the second part,
a monomial of block i is a product of powers of the z_l (l in block i) with exponents ≤ n−1 (exponent 1 for w_i); all |z_l| = |ẑ_l| = 1, so it changes by at most nΣ_{l∈block i}|z_l−ẑ_l| ≤ nΣ_{l∈block i}2π/q_l. The coefficients of block i have ℓ¹-norm ≤ |E_i|^{1/2}‖f_i‖₂ ≤ |E_i|^{1/2}. By (α) and δ_i ≤ δ_j,
|f_≥(z)−f_≥(ẑ)| ≤ Σ_{i≥j}Σ_{l∈block i}2πn|E_i|^{1/2}/q_l ≤ Σ_l2^{−l−2}δ_j ≤ δ_j/4. ∎

**5.4. Proof of (c).** Let f = |E_j|^{−1/2}Σ_{λ∈Λ_j}e^{iλx}, ‖f‖₂ = 1. Apply (5.2) with this j (f_< = 0): f_≥(ẑ) = |E_j|^{−1/2}ŵ_jf_{E_j}(ŷ^{(j)}) with independent uniform variables, so by Lemma 5(iii)
‖f‖_{L^q(μ)} ≥ ‖f_≥(ẑ)‖_{L^q}−δ_j = |E_j|^{−1/2}‖f_{E_j}‖_{L^q(𝕋^{r_j})}−δ_j ≥ 2^{2j}−1/2 → ∞ (j → ∞). ∎

**5.5. Small balls for independent blocks.**

**Lemma 6.** There is an absolute constant C₂ such that for finitely many numbers b_i ≥ 0 with G = (Σb_i²)^{1/2} > 0, independent w_i uniform on the unit circle, every ω ∈ ℂ and 0 < ε ≤ G,
P(|ω+Σ_ib_iw_i| ≤ ε) ≤ C₂(ε/G)^{1/2}.

*Proof.* Scale so that G = 1. If ε ≥ 1/32, the bound holds with C₂ ≥ 6. Let ε < 1/32.
*Case 1: some b_i ≥ ε^{1/2}.* Condition on the other variables: w_i must lie in a disc of radius ρ = ε/b_i ≤ ε^{1/2} < 1/5. The part of the circle in this disc is an arc; it contains no antipodal points (distance 2 > 2ρ), so
its length θ is ≤ π, and its end points have distance 2sin(θ/2) ≤ 2ρ, so θ ≤ πρ (sin(θ/2) ≥ θ/π). The probability is θ/(2π) ≤ ρ/2 ≤ ε^{1/2}.
*Case 2: all b_i < ε^{1/2}.* Group the indices successively into blocks B with v_B = Σ_{i∈B}b_i² ∈ [9ε²,9ε²+ε) and a remainder with sum < 9ε². The number N of blocks satisfies N(9ε²+ε)+9ε² ≥ 1, so N ≥ (1−9ε²)/(ε(1+9ε)) ≥ 1/(2ε). Put
Y_B = Re Σ_{i∈B}b_iw_i. Then EY_B² = v_B/2 and EY_B⁴ ≤ E|Σ_{i∈B}b_iw_i|⁴ = 2v_B²−Σ_{i∈B}b_i⁴ ≤ 2v_B². Let Y'_B be an independent copy and Z = Y_B−Y'_B: EZ² = v_B and EZ⁴ ≤ 8·2·EY_B⁴ ≤ 32v_B². By the Paley–Zygmund inequality
P(Z² > ½EZ²) ≥ ¼(EZ²)²/EZ⁴ ≥ 1/128. Since 4ε² < v_B/2, for every real a: P(|Y_B−a| ≤ ε)² = P(|Y_B−a| ≤ ε, |Y'_B−a| ≤ ε) ≤ P(|Z| ≤ 2ε) ≤ 1−1/128. So with Q(Y;l) := sup_xP(x ≤ Y ≤ x+l),
Q(Y_B;2ε) ≤ (1−1/128)^{1/2} ≤ 1−1/256. *Rogozin's inequality* [Rog; as stated in Kesten, Math. Scand. 25 (1969), 133–144, Theorem 1]: there is an absolute C such that for independent X_1,…,X_N and 0 < l_1,…,l_N ≤ 2L,
Q(ΣX_i;L) ≤ CL(Σ_il_i²(1−Q(X_i;l_i)))^{−1/2}. With L = l_i = 2ε: Q(ΣY_B;2ε) ≤ C(N/256)^{−1/2} ≤ C'ε^{1/2}. Adding the remainder (independent of the blocks) and the constant Re ω does not increase Q, so
P(|ω+Σb_iw_i| ≤ ε) ≤ P(|Re(ω+Σb_iw_i)| ≤ ε) ≤ C'ε^{1/2}. ∎

**Lemma 7.** There are C₁, γ₁ > 0 depending only on q such that for every finite sum X = Σ_{i≥j}ŵ_if_i(ŷ^{(i)}), f_i ∈ L²_{E_i}, σ² := Σ‖f_i‖₂² > 0, with all ŵ_i, ŷ_{i,t} independent and uniform, every ω ∈ ℂ and 0 < ε ≤ σ:
P(|ω+X| ≤ ε) ≤ C₁(ε/σ)^{γ₁}.

*Proof.* Scale so that σ = 1; drop the zero f_i. Put σ_i = ‖f_i‖₂, b_i = |f_i(ŷ^{(i)})|, G² = Σb_i². Conditionally on ŷ the law of ω+X is that of ω+Σb_iw_i with independent uniform w_i (absorb the arguments of f_i(ŷ^{(i)}) in the phases). If G² ≥ ε, then ε ≤ ε^{1/2} ≤ G, and
Lemma 6 bounds the conditional probability by C₂(ε/G)^{1/2} ≤ C₂ε^{1/4}. It remains to bound P(G² < ε). By (4.1), P(b_i/σ_i ≤ t) ≤ 16t^γ for 0 < t ≤ 1, so
E(b_i/σ_i)^{−γ/2} = ∫₀^∞P(b_i/σ_i < v^{−2/γ})dv ≤ 1+∫₁^∞16v^{−2}dv = 17. By Jensen's inequality for the convex function t ↦ t^{−γ/4} with weights σ_i² (Σσ_i² = 1),
E(G²)^{−γ/4} = E(Σσ_i²(b_i/σ_i)²)^{−γ/4} ≤ Σσ_i²E(b_i/σ_i)^{−γ/2} ≤ 17, so P(G² < ε) = P((G²)^{−γ/4} > ε^{−γ/4}) ≤ 17ε^{γ/4}. As γ < 1, the total is at most (17+C₂)ε^{γ/4}. ∎

**5.6. Proof of (a).** *Tool* (Turán–Nazarov inequality for trigonometric polynomials, [N93, Theorem 1.4], as quoted on the sheet of N129): if p(x) = Σ_{k=1}^Nc_ke^{iν_kx} with distinct integers ν_k and E ⊂ 𝕋 is measurable with μ(E) > 0, then
Σ_k|c_k| ≤ (14/μ(E))^{N−1}sup_E|p|; in particular sup_𝕋|p| ≤ (14/μ(E))^{N−1}sup_E|p|.

First let f ∈ L²_Λ have finite spectrum, ‖f‖₂ = 1. For u < 8 the claim holds after enlarging C; let u ≥ 8. Since δ_j → 0, there is a smallest j with δ_j ≤ e^{−u}. Split f = f_<+f_≥ at block j as in 5.3 and let σ² = Σ_{i≥j}‖f_i‖₂² (the squared L²-norm of f_≥, both on 𝕋 and in
the independent variables).

*Case I: σ ≥ e^{−u/2}.* On the probability space of 5.3, x is uniform on 𝕋, so by (5.2) μ{|f| ≤ e^{−u}} = P(|f(x)| ≤ e^{−u}) ≤ P(|f_<(x̂)+f_≥(ẑ)| ≤ 2e^{−u}). By the Claim of 5.3, x̂ is independent of ẑ, so conditioning on x̂ and Lemma 7 (applicable since
2e^{−u} ≤ e^{−u/2} ≤ σ) give μ{|f| ≤ e^{−u}} ≤ sup_ωP(|ω+f_≥(ẑ)| ≤ 2e^{−u}) ≤ C₁(2e^{−u}/σ)^{γ₁} ≤ C₁2^{γ₁}e^{−γ₁u/2}.

*Case II: σ < e^{−u/2}.* Then j ≥ 2, since for j = 1 f_< = 0 and σ = 1. By minimality δ_{j−1} > e^{−u}, i.e. (M_{j−1}+j−1)² < u−log 2, so f_< has N ≤ M_{j−1} < u^{1/2} terms. Also ‖f_<‖₂² = 1−σ² ≥ 1/2. By Chebyshev's inequality
μ{|f_≥(e^{iQ_lx},…)| ≥ e^{−u/4}} ≤ σ²e^{u/2} ≤ e^{−u/2}; outside this set |f| ≤ e^{−u} implies |f_<| ≤ e^{−u}+e^{−u/4} ≤ 2e^{−u/4}. Let E = {|f_<| ≤ 2e^{−u/4}} and suppose μ(E) > 0. The tool gives 2^{−1/2} ≤ ‖f_<‖₂ ≤ sup|f_<| ≤ (14/μ(E))^{N−1}2e^{−u/4}. For N = 1 this
says 2^{−1/2} ≤ 2e^{−u/4} ≤ 2e^{−2}, which is false, so μ(E) = 0. For N ≥ 2, with a := 2^{3/2}e^{−u/4} ≤ 2^{3/2}e^{−2} < 1 and 1/(N−1) > u^{−1/2}, μ(E) ≤ 14a^{1/(N−1)} ≤ 14a^{1/√u} ≤ 14·2^{3/(2√8)}e^{−√u/4} ≤ 21e^{−√u/4}. So μ{|f| ≤ e^{−u}} ≤ e^{−u/2}+21e^{−√u/4}.

In both cases μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} with C, c > 0 depending only on q (through C₁, γ₁).

General f ∈ L²_Λ, ‖f‖₂ = 1: the symmetric partial Fourier sums S_Nf have spectrum in Λ, ‖S_Nf‖₂ → 1, and along a subsequence S_Nf → f a.e. At such a point with |f(x)| ≤ e^{−u} we have |S_Nf(x)|/‖S_Nf‖₂ < 2e^{−u} for all large N of the subsequence. Fatou's lemma gives
μ{|f| ≤ e^{−u}} ≤ liminf μ{|S_Nf|/‖S_Nf‖₂ ≤ e^{−(u−log 2)}} ≤ Ce^{−c√((u−log 2)₊)} ≤ C'e^{−c√u}. Finally, for p > 2 and s = (p−2)/2,
∫log₊^s(1/|f|)dμ = ∫₀^∞su^{s−1}μ{|f| < e^{−u}}du ≤ ∫₀^∞su^{s−1}C'e^{−c√u}du < ∞, and log(1+1/t) ≤ log 2+log₊(1/t). So K_p(Λ) < ∞. ∎

## 6. Remarks: what happens for 2 < q ≤ 4

**Remark 9 (at least an exponential loss, for all q > 2) [proved].** Let F = {0,1}^d ⊂ ℤ^d. Testing with Π_j(1+z_j) gives λ_q(F) ≥ (‖1+z‖_q/√2)^d, and ‖1+z‖_q > ‖1+z‖₂ = √2 for q > 2, because |1+z| is not constant. By Lemma 2 (n = 2, β = 1/2) P(|f| ≤ e^{−u}) ≤ 3^de^{−u/2} for
f ∈ L²_F, ‖f‖₂ = 1, so K_p(F) ≤ C_pd^{(p−2)/2} (d ≥ 1). Hence, for any p, q > 2: if a function Ψ satisfies λ_q(F) ≤ Ψ(C) for all finite F with K_p(F) ≤ C, then Ψ(C) ≥ exp(c_{p,q}C^{2/(p−2)}) for all large C (take the largest d with C_pd^{(p−2)/2} ≤ C). For q > 4 Theorem 1 shows that no such Ψ exists.

**Remark 10 (what would settle 2 < q ≤ 4) [conditional].** *Missing lemma (ML).* For some q₀ ∈ (2,4): for all n ≥ 2, κ ∈ (0,1] and λ < ∞ there are A, γ > 0 such that P(|f| ≤ ε) ≤ Aε^γ whenever r ≥ 1, F ⊂ {0,…,n−1}^r has pairwise Hamming distance ≥ κr and λ_{q₀}(F) ≤ λ,
f ∈ L²_F, ‖f‖₂ = 1, 0 < ε ≤ 1. *Consequence:* if (ML) holds, then for every q > q₀ there is Λ ⊂ ℕ with K_p(Λ) < ∞ for all p > 2 which is not a Λ(q)-set; so (ML) for q₀ arbitrarily close to 2 would refute direction (ii) for every pair 2 < q < p.
Proof of the consequence: Bourgain's theorem (Acta Math. 162 (1989), 227–245, Theorem 1; for complex exponentials see the exposition of Jung, Langowski, Ortiz and Vu, arXiv:2504.18533, Theorem 1.3 and Proposition 1.5), applied to the n^r characters z^m, m ∈ {0,…,n−1}^r, gives S with
|S| ≥ c n^{2r/q₀} and λ_{q₀}(S) ≤ C(q₀). Thinning S to pairwise Hamming distance ≥ κr as in Lemma 5 gives F ⊂ S with |F| ≥ c(n^{2/q₀}/(2n^κ))^r, λ_{q₀}(F) ≤ C(q₀), and Lemma 4 gives λ_q(F) ≥ c(n^{1/q₀−κ/2−1/q}2^{−3/2})^r → ∞ for κ small and n large (fixed). With
these sets in place of the F_r, §5 works verbatim (it uses only (4.1) and λ_q(E_j) → ∞, not Lemma 5(i)).
*Where the present proof stops.* In the proof of Theorem 2, V_J−1 is the mean over z_J of G = |f|²−1, and G has all frequencies of support ≥ κr. In L² (i.e. q₀ = 4) Parseval gives the decay e^{−κk} for a random J of size k. If only ‖G‖_{q₀/2} ≤ C is known, q₀/2 ∈ (1,2), one needs that, for random J,
this averaging makes G small in probability as k → ∞, uniformly in r. This is a decay statement for a noise-type operator on a tail space of L^{q₀/2} at the short time k/r; such statements are of the kind studied in the heat-smoothing problem (target `heat-smoothing-real`, N213), and there the range 1 < p < 2 is the delicate one. We
do not know whether (ML) is true.

**Remark 11 (comparison with the classical examples).** Rudin's Λ(4)-sets that are not Λ(4+ε) (J. Math. Mech. 9 (1960), Theorem 4.8) contain, for infinitely many N, at least cN^{1/2} elements of some N-term progression. By the progression bound |Λ∩P| ≤ C|P|^{2/p} that follows from (c)_p (Mandelbrojt's theorem on arcs plus dilations; also Theorem 3(a) of
`targets/lambda-p-log-integrability/constructor_A.md`, under review), they violate (c)_p for every p > 4, so they say nothing about direction (ii). The set of Theorem 1 satisfies |Λ∩P| ≤ C_η|P|^η for every η > 0 and all progressions P, but it fails the analogue of Rudin's test for boxes {b+Σ_ia_iQ_{l_i} : 0 ≤ a_i < n} of growing dimension (Lemma 4). Log-integrability of all orders
does not see these multidimensional progressions; the Λ(q) property does.

## 7. How this bears on N127

* *Direction (ii)* is false for every p > 4: for every q ∈ (4,p) there is Λ with (c)_{p'} for all p' > 2 and without (b)_q. It fails even inside the class of Zygmund spectra with R(Λ) = 1 (Nazarov's class; log^{1/2−ε} was known there for all such sets).
* *Direction (ii) for 2 < p ≤ 4*, i.e. whether (c)_p implies Λ(q) for some/all 2 < q < p ≤ 4 (more generally for q ≤ 4), is open; the natural candidates and the missing lemma are in Remark 10.
* *Direction (i)* is untouched in general. Inside the class {F ⊂ {0,…,n−1}^r with pairwise Hamming distance ≥ κr} (n, κ fixed) Theorem 2 gives more: (b)_4 implies (c)_p for all p, with bounds.
* The word "almost equivalent" in the conjecture therefore cannot hold as stated; for p > 4 only implication (i) can survive.

## 8. Literature

*Read in this session (saved outside the repository).*
* W. Rudin, *Trigonometric series with gaps*, J. Math. Mech. 9 (1960), 203–227 (DOI 10.1512/iumj.1960.9.59013): Theorem 3.5 (progression test), Theorem 4.5(b) (bounded r_s(E,n) ⇒ Λ(2s)), Section 4.7 (sets F(s,p), for s = 2 after Erdős–Turán), Theorem 4.8 (Λ(2s)-sets that are not Λ(2s+ε)).
* H. Kesten, Math. Scand. 25 (1969), 133–144 (DOI 10.7146/math.scand.a-10950): Theorem 1 = Rogozin's inequality, attributed to B. A. Rogozin (1961; DOI 10.1137/1106010); independence of the constant from the number of summands.
* F. Nazarov, A. Nishry, M. Sodin, arXiv:1301.0529: log-integrability of all orders for Rademacher Fourier series Σξ_ka_ke^{2πikθ}; a different (random) system, not about Λ(p)-sets.
* H. Jung, B. Langowski, A. Ortiz, T. Vu, arXiv:2504.18533: Theorems 1.2, 1.3 and Proposition 1.5 (Bourgain's theorem and its use for exponentials), used only in Remark 10.
* A. Defant, M. Mastyło, arXiv:1508.05556, Theorem 3.1: sharp dimension-dependent comparison of ‖P‖_p (p > 0) with the Mahler measure for polynomials in many variables with given partial degrees; related to Lemma 2 in spirit.
* The sheets of N127, N129 (for [N93, Theorem 1.4]), and the earlier report `targets/lambda-p-log-integrability/constructor_A.md` (its statements are not used in the proofs, only mentioned in Remark 11).

*Searched (21 December 2026).* Web: "Λ(p) sets log-integrability small values Kislyakov conjecture Nazarov counterexample"; "small ball probability trigonometric polynomials error-correcting code Hamming distance Λ(4) negative moments"; "Λ(p) uniform lower bound measure |f| small L^0 norm Mahler measure lacunary Sidon"; "negative moments multivariate polynomial torus bounded degree each variable"; "log-integrability Λ(p) uniform counterexample Kislyakov Nazarov 2024 2025 2026". OpenAlex: the source [N92] has one recorded citing work. No statement of Theorem 1 or Theorem 2, and no example separating log-integrability from Λ(q), was found.

*Verdicts and credit.*
* Theorem 1 (the answer to direction (ii) for q > 4): NEW AS FAR AS WE CAN TELL.
* Theorem 2, Corollary 2.1: NEW AS FAR AS WE CAN TELL. The mechanism (condition on a random set of coordinates, second moment of the conditional expectation, negative moments in the remaining variables) is in the spirit of the random-restriction method; the test family (subsets of {0,1}^r) and the question were suggested by the coordinator's brief.
* Lemmas 1–2: elementary; comparable bounds are known (Mahler, Arestov, Defant–Mastyło), our constants are not needed to be good. Lemma 4: Rudin's argument for progressions, applied to boxes. Lemma 5: (x,x²) is the classical Erdős–Turán construction (used by Rudin for Theorem 4.8); the thinning is elementary.
* Gluing (§5): gluing along sparse sequences is a standard device; the exact coupling and the small-ball part are new as far as we can tell. Remark 9: elementary.

*Numerical checks (evidence only, `code_A/checks.py`, 23 s on 2 cores).* The constant in Lemma 1 (observed maximum 1.55 ≤ 3 for n ≤ 13, including P = (z−1)^{n−1}); the variance formula for V_J in one random example; ‖φ‖_{q'} ≤ 2n^{1/q};
the B₂ property and the thinning for the graphs {(x,x²)} with (n,l) = (3,2), (5,2), (3,3), (7,2), (5,3); the coupling (uncorrelated ẑ-monomials, |z_l−ẑ_l| ≤ 2π/q_l); and, for f with spectrum in these graphs (all-one, half-supported and random coefficients),
P(|f| ≤ e^{−u}) ≈ 0.12, 0.018, 0.0025, 0.0004 for u = 1, 2, 3, 4, i.e. close to the complex Gaussian value ≈ e^{−2u}.

## 9. Steps an auditor should attack hardest

1. Proof of Theorem 2: V_J is the exact conditional mean of |f|², its nonzero frequencies are exactly the h ≠ 0 of |f|² with J∩supp h = ∅, and all of these have |supp h| ≥ κr; the averaging over random J (P(J∩S = ∅) ≤ (1−w/r)^k) and the choice of one J for the given f; Lemma 2 is applied for fixed z_{J^c}, with the exact L²(𝕋^J)-norm V_J^{1/2}.
2. Lemma 1: the bound |p_i(z)| ≥ ½|z−e^{iφ_i}| in both cases, Hölder with exponent dβ ≤ 1/2, and that the constant 3 does not depend on n.
3. Lemma 5: the exponent count |F_r| ≥ n^{r/2}(2n^κ)^{−r} and n^{1/4−κ/2−1/q} = n^{κ/2}; (4.1) needs γ independent of r (γ depends on n and κ, hence only on q).
4. §5.1–5.3: the order of choice of the Q_l ((α) and (β) are lower bounds for ratios q_l depending only on earlier Q's and on the fixed sets E_j); the coupling claim, in particular that x̂ is independent of all ẑ_l, l ≥ L_j; the error estimate (5.2).
5. §5.6, Case II: j is minimal, so f_< has fewer than √u terms, and the Turán–Nazarov constant enters as 14^{N−1} with N−1 < √u; Case I uses the small-ball estimate with an arbitrary shift ω (Lemma 6 is stated with ω for this reason).
6. The uniqueness of digits (0 ≤ digits of sums ≤ 2n−2 < q_l) in 5.1–5.2.

## 10. Proposed sheet text (LaTeX, for `problems/N127-*/problem.tex`)

Replace the line `\textbf{Our progress:}` by
`\textbf{Our progress:} Direction (ii) is false for $q>4$: a set with uniform log-integrability of every order that is not a $\Lambda(q)$-set; see the last section. [status after the audits]`
(if the results of `targets/lambda-p-log-integrability` are recorded as well, merge the two entries). In "Our progress":

```latex
\subsection*{Direction (ii) fails for $q>4$}
\begin{theorem*}
Let $q>4$. There is a set $\Lambda$ of positive integers such that $K_p(\Lambda)<\infty$ for every $p>2$, but $\Lambda$ is not a
$\Lambda(q)$-set. Moreover $\mu\{|f|\le e^{-u}\}\le Ce^{-c\sqrt u}$ for all $u\ge0$ and all $f$ with $\mathrm{spec}\,f\subset\Lambda$,
$\|f\|_2=1$, and every integer has at most one representation $\lambda+\lambda'$ with $\lambda\le\lambda'$ in $\Lambda$; in particular
$R(\Lambda)=1$ and $\Lambda$ is a $\Lambda(4)$-set.
\end{theorem*}
\noindent So (c)$_p$ $\Rightarrow$ (b)$_q$ is false for all $p>2$, $q>4$, and part (ii) of the conjecture fails for every $p>4$. For
$2<q\le4$ it remains open.

\emph{Proof in brief.} (1) \emph{Small balls.} Let $F\subset\{0,\dots,n-1\}^r$ have pairwise Hamming distance at least $\kappa r$ and
$\|f\|_4\le\lambda\|f\|_2$ for $\mathrm{spec}\,f\subset F$. For $\|f\|_2=1$ and a set $J$ of coordinates let $V_J$ be the mean of $|f|^2$ over $z_J$. A
negative-moment estimate for one-variable polynomials of degree $<n$, iterated over $J$, gives
$\mathbf P_{z_J}(|f|\le\varepsilon)\le2\cdot3^{|J|}\varepsilon^{1/(2(n-1))}$ where $V_J>1/4$. All frequencies of $|f|^2-1$ have support of
size at least $\kappa r$, so for a random $J$ of size $k$ the variance of $V_J$ is on average at most $e^{-\kappa k}\lambda^4$; hence for some $J$,
$\mathbf P(V_J\le1/4)\le2e^{-\kappa k}\lambda^4$. With $k\asymp\log(1/\varepsilon)$ this gives
$\mathbf P(|f|\le\varepsilon)\le8\lambda^4\varepsilon^{\gamma}$, $\gamma=\kappa/(4(n-1)\log3)$, for all $r$.
(2) \emph{Large values.} Testing against a product of de la Vall\'ee-Poussin-type kernels, $\sup\|f\|_q/\|f\|_2\ge|F|^{1/2}(2n^{1/q})^{-r}$
for every $F\subset\{0,\dots,n-1\}^r$.
(3) \emph{Sets.} For an odd prime $n$, the graph $\{(x,x^2):x\in\mathbb F_{n^l}\}\subset\{0,\dots,n-1\}^{2l}$ (Erd\H{o}s--Tur\'an) has $n^{r/2}$ points,
$r=2l$, and distinct pairs have distinct sums, so $\lambda=2^{1/4}$. Thinning it to Hamming distance $\kappa r$, $\kappa=\frac14-\frac1q$, loses at most a
factor $(2n^\kappa)^r$; for $n=n(q)$ large, (2) gives $\sup\|f\|_q/\|f\|_2\ge2^r$, while (1) holds uniformly in $r$.
(4) \emph{Gluing.} Let $Q_1\mid Q_2\mid\cdots$ grow very fast and put the sets for $r=2,4,6,\dots$ into consecutive blocks of digits of the expansions
$\sum_ld_lQ_l$, each block with an extra digit $1$ at its first place. Given $e^{iQ_{l+1}x}$, the point $e^{iQ_lx}$ is uniformly distributed on
the roots of $\zeta^{Q_{l+1}/Q_l}=e^{iQ_{l+1}x}$, so rotating it by an independent random angle in $[0,2\pi Q_l/Q_{l+1}]$ makes the variables $e^{iQ_lx}$
exactly independent and changes $f$ very little. Hence $f$ behaves like $\sum_jw_jf_j$ with independent uniform phases $w_j$ and independent $f_j$, and
a small-ball estimate for sums of independent uniform phases (Rogozin's inequality), together with the Tur\'an--Nazarov inequality
\cite[Theorem~1.4]{N93} for the first blocks, gives the bound for $\mu\{|f|\le e^{-u}\}$.

\emph{Remarks.} (a) The classical $\Lambda(4)$-sets that are not $\Lambda(4+\varepsilon)$ \cite[Theorem~4.8]{Rud} have, for infinitely many $N$, at least
$cN^{1/2}$ elements in some $N$-term arithmetic progression, which contradicts (c)$_p$ for $p>4$ (Mandelbrojt's theorem quoted above, applied after a dilation); boxes of growing dimension
replace progressions here.
(b) For $2<q\le4$ the same method would work, with finite sets obtained from Bourgain's theorem \cite{Bou}, if the $L^4$ hypothesis in (1) could be
replaced by an $L^{q_0}$ hypothesis with some $q_0<q$; this is open. (c) For all $p,q>2$: if $\sup\{\|f\|_q/\|f\|_2:\mathrm{spec}\,f\subset F\}\le\Psi(C)$ for all finite $F$ with $K_p(F)\le C$, then
$\Psi(C)\ge\exp(cC^{2/(p-2)})$ for large $C$ (test $F=\{0,1\}^d$).

% (coordinator: add the project's disclosure sentence here, as required by targets/ROLES.md)

% bibliography entries
\bibitem{Rud} W.~Rudin, \emph{Trigonometric series with gaps}, J.\ Math.\ Mech.\ \textbf{9} (1960), 203--227.
\bibitem{Rog} B.~A.~Rogozin, \emph{On the increase of dispersion of sums of independent random variables}, Theory Probab.\ Appl.\ \textbf{6} (1961), DOI 10.1137/1106010.
\bibitem{Kes} H.~Kesten, \emph{A sharper form of the Doeblin--L\'evy--Kolmogorov--Rogozin inequality for concentration functions}, Math.\ Scand.\ \textbf{25} (1969), 133--144.
\bibitem{Bou} J.~Bourgain, \emph{Bounded orthogonal systems and the $\Lambda(p)$-set problem}, Acta Math.\ \textbf{162} (1989), 227--245.
```
(The sheet uses unnumbered environments; if `theorem*` is not defined there, add `\newtheorem*{theorem*}{Theorem}` to the preamble.)
