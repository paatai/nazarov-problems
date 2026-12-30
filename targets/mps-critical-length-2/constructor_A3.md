Curated by Paata Ivanisvili

# N138: the inequality at the critical length is TRUE for frequencies in ℤ ∪ (½+ℤ) (Constructor A, second theorem)

Time: Tuesday 29 December 2026, written from 17:25 PT. Companion of `constructor_A.md` (there: the inequality is false for general 1-separated sets).

**Status line: PROVED (complete proof below).** This decides the case that the sheet calls "the simplest case that we cannot decide": n runs of L consecutive elements, alternately in ℤ and in ½+ℤ.
There the inequality holds with an absolute constant, for all complex coefficients, for every 1-separated subset of θ+½ℤ, with the rank weights 1/j and without any condition on the gaps.

## 1. Claims

e(x) = e^{2πix}, I = [−½, ½].

**Theorem 3.** There is an absolute constant c > 0 with the following property. Let θ ∈ ℝ, let λ_1 < … < λ_N be elements of θ+½ℤ with λ_{j+1}−λ_j ≥ 1, and let a_1, …, a_N ∈ ℂ. Then
  ∫_I |Σ_{j=1}^N a_j e(λ_j t)| dt ≥ c Σ_{k≥0} 2^{−k/2} (Σ_{2^k≤j<2^{k+1}} |a_j|²)^{1/2} ≥ c Σ_{j=1}^N |a_j|/j.

**Theorem 4 (critical length, exponents between 1 and 2).** For every 1 < s < 2 there is C_s with the following property. For all λ_j ∈ θ+½ℤ and a_j as in Theorem 3
  (Σ_j |a_j|^{s'})^{1/s'} ≤ C_s (∫_I |Σ_j a_j e(λ_j t)|^s dt)^{1/s},  1/s+1/s' = 1.
(For s = 2 this is false for these sets, by Ingham's example; for s = 1 it is Ingham's inequality of 1950.)

## 2. Notation and standard facts

As in `constructor_A.md`, §4, we may replace I by (0,1). Multiplication of f by e(−θτ) shows that we may assume θ = 0; so Λ = {λ_1 < … < λ_N} ⊂ ½ℤ = ℤ ∪ (½+ℤ) is 1-separated.
For S ∈ L¹(0,1) let Ŝ(y) = ∫_0^1 S(τ)e(yτ)dτ. C denotes absolute constants, C_p constants that depend on p only. For ϑ ∈ {0,½} the functions e(xτ), x ∈ ϑ+ℤ, are an orthonormal basis of L²(0,1).

(PP) Let 1 < p < ∞, let J be an interval of length σ ∈ {1,2}, h ∈ L²(J), H(y) = ∫_J h(τ)e(yτ)dτ. If (H(n/σ))_{n∈ℤ} ∈ ℓ^p, then ‖H‖_{L^p(ℝ)} ≤ C_p‖(H(n/σ))_n‖_{ℓ^p} and ‖(H(ϑ+n/σ))_n‖_{ℓ^p} ≤ C_p‖(H(n/σ))_n‖_{ℓ^p} for all real ϑ.
 (Plancherel–Pólya. For σ = 1, J = (0,1): H(m+ϑ) = Σ_n H(n)κ_ϑ(m−n) with |κ_ϑ(l)| = |sin πϑ|/(π|l+ϑ|), a discrete Hilbert transform, bounded in ℓ^p uniformly in ϑ by M. Riesz.)
(PP') If moreover H ∈ L^p(ℝ), 1 ≤ p < ∞, then Σ_{n∈ℤ} sup_{|y−n|≤2}(|H(y)|^p+|H'(y)|^p) ≤ C_p‖H‖_{L^p(ℝ)}^p.
(HY) Hausdorff–Young for the two bases: ‖Σ_{x∈ϑ+ℤ}c_xe(−xτ)‖_{L^{r'}(0,1)} ≤ ‖c‖_{ℓ^r}, 1 ≤ r ≤ 2. (R) The conjugate function is bounded in L⁴(ℝ/ℤ). (HL) The Hardy–Littlewood maximal operator 𝓜 is bounded in L^{4/3}(ℝ).

## 3. The key estimate at the critical length

**Lemma 1.** Let 1 < p < ∞. For all g ∈ L²(0,1) and E(ξ) = ∫_0^1 g(τ)e(−ξτ)dτ:  Σ_{ξ∈½ℤ}|E(ξ)|^{2p} ≤ C_p Σ_{ξ∈½ℤ}|E(ξ)E(ξ+½)|^p.

*Proof.* For x ∈ ℝ let N(x)² = ∫_ℝ|E(ξ)|²/(1+(ξ−x)²)dξ and u(x) = ∫_{x−1}^{x+1}|E|²dξ.

(i) |E(z)| ≤ CN(x) for z ∈ ℂ, |z−x| ≤ ½. Indeed z ↦ E(z)sin(π(z−x))/(π(z−x)) is the Fourier transform of a function that is supported in an interval of length 2 and has the L² norm ≤ CN(x); so it is ≤ CN(x)
for |z−x| ≤ ½, and |sin(πw)/(πw)| ≥ ½ for |w| ≤ ½ (the product formula ∏(1−w²/n²) gives ≥ ∏(1−1/(4n²)) = 2/π).

(ii) For every κ > 0 there is c = c(κ,p) > 0 such that u(x) ≥ κN(x)² implies ∫_{x−1}^{x+1}|E(ξ)E(ξ+½)|^pdξ ≥ cN(x)^{2p}. By translation (which multiplies g by a character) and homogeneity let x = 0, N(0) = 1. Suppose that there are such
functions E_j with N_j(0) = 1, u_j(0) ≥ κ, for which the integrals tend to 0. Since N_j(x)² ≤ C(1+x²)N_j(0)², (i) shows that the E_j are bounded on compact subsets of the strip |Im z| < ½, uniformly in j. By Montel's theorem a subsequence
converges, locally uniformly in the strip, to an analytic function E_∞. Then ∫_{−1}^1|E_∞|² ≥ κ and ∫_{−1}^1|E_∞(ξ)E_∞(ξ+½)|^pdξ = 0. So E_∞(ξ)E_∞(ξ+½) = 0 for −1 < ξ < 1, and E_∞ ≡ 0 by the uniqueness theorem, a contradiction.

(iii) For x ∈ ℤ we have N(x)² ≤ Σ_{j∈ℤ}k_ju(x+j) with k_j = sup{1/(1+s²): j ≤ s ≤ j+1}, κ_0 := Σk_j < ∞. So ‖N²‖_{ℓ^p(ℤ)} ≤ κ_0‖u‖_{ℓ^p(ℤ)}. (E is bounded and in L²(ℝ), so u ∈ ℓ^p(ℤ).) Let κ = 1/(2κ_0). The sum of u(x)^p over all x ∈ ℤ with
u(x) < κN(x)² is at most κ^pκ_0^p‖u‖_p^p ≤ ½‖u‖_p^p. For the other x we use u(x) ≤ 2N(x)² and (ii). Hence
  ‖u‖_{ℓ^p(ℤ)}^p ≤ C_pΣ_{x∈ℤ}∫_{x−1}^{x+1}|E(ξ)E(ξ+½)|^pdξ = 2C_p∫_ℝ|E(ξ)E(ξ+½)|^pdξ.
By (i) and (iii) Σ_{ξ∈½ℤ}|E(ξ)|^{2p} ≤ C_pΣ_{x∈ℤ}N(x)^{2p} ≤ C_p‖u‖_p^p. Finally E(ξ)E(ξ+½) = ∫(g∗g_1)(τ)e(−ξτ)dτ with g_1 = g·e(−·/2), and g∗g_1 ∈ L²(0,2). So (PP) with σ = 2 bounds ∫_ℝ|E(ξ)E(ξ+½)|^pdξ by C_pΣ_{ξ∈½ℤ}|E(ξ)E(ξ+½)|^p. ∎

**Lemma 2.** Let 1 < p < ∞, let Λ ⊂ ½ℤ be finite and 1-separated, f = Σ_{λ∈Λ}a_λe(λτ) and φ(ξ) = ∫_0^1f(τ)e(−ξτ)dτ. Then ‖a‖_{ℓ^{2p}(Λ)} ≤ C_p‖(φ(n))_{n∈ℤ}‖_{ℓ^{2p}}.

*Proof.* Let F(τ) = Σa_λe(λτ) for all τ ∈ ℝ; F has the period 2. Put a_ξ = 0 for ξ ∈ ½ℤ∖Λ, g(τ) = F(τ+1) on (0,1), and E as in Lemma 1. For ξ ∈ ½ℤ
  a_ξ = ½∫_0^2F(τ)e(−ξτ)dτ = ½(φ(ξ)+e(−ξ)E(ξ)), hence |E(ξ)| = |2a_ξ−φ(ξ)|.
**Since Λ is 1-separated, at most one of ξ and ξ+½ lies in Λ; so a_ξa_{ξ+½} = 0 for all ξ ∈ ½ℤ.** Therefore
  |E(ξ)E(ξ+½)| = |(2a_ξ−φ(ξ))(2a_{ξ+½}−φ(ξ+½))| ≤ 2|a_ξφ(ξ+½)|+2|a_{ξ+½}φ(ξ)|+|φ(ξ)φ(ξ+½)|.
Write ‖·‖ for the norm of ℓ^{2p}(½ℤ). By the Cauchy–Schwarz inequality and Lemma 1, ‖E‖² ≤ C_p(4‖a‖‖φ‖+‖φ‖²). As 2‖a‖ ≤ ‖φ‖+‖E‖, we get ‖a‖² ≤ C_p(‖a‖‖φ‖+‖φ‖²), so ‖a‖ ≤ C_p‖φ‖.
By (PP) with σ = 1, ϑ = ½ the norm of φ over ½+ℤ is at most C_p times its norm over ℤ. ∎

*Proof of Theorem 4.* Let 2p = s'. By Hausdorff–Young ‖(φ(n))_{n∈ℤ}‖_{ℓ^{s'}} ≤ ‖f‖_{L^s(0,1)}. ∎

**Lemma 3 (interpolation).** Let 1 < r < 2, let Λ_1 ⊂ ½ℤ be finite and 1-separated, and β: Λ_1 → ℂ. There is S ∈ L²(0,1) with Ŝ(λ) = β_λ for λ ∈ Λ_1 and ‖Ŝ‖_{L^r(ℝ)} ≤ C_r‖β‖_{ℓ^r}.

*Proof.* Let q = r' = 2p > 2. For f = Σ_{λ∈Λ_1}a_λe(λτ) and φ as in Lemma 2 the sequence (φ(n))_{n∈ℤ} is in ℓ² ⊂ ℓ^q, and |Σa_λβ_λ| ≤ ‖a‖_{ℓ^q}‖β‖_{ℓ^r} ≤ C_r‖(φ(n))‖_{ℓ^q}‖β‖_{ℓ^r}. So (φ(n))_n ↦ Σa_λβ_λ is a well-defined bounded linear functional on a
subspace of ℓ^q(ℤ). By the Hahn–Banach theorem there is s ∈ ℓ^r(ℤ), ‖s‖_{ℓ^r} ≤ C_r‖β‖_{ℓ^r}, with Σ_nφ(n)s_n = Σa_λβ_λ for all such f. As r < 2, S(τ) = Σ_ns_ne(−nτ) is in L²(0,1), and ∫_0^1fS dτ = Σ_ns_nφ(n) = Σa_λβ_λ. With f = e(λτ) this is Ŝ(λ) = β_λ.
Since Ŝ(n) = s_n, (PP) gives the bound for ‖Ŝ‖_{L^r(ℝ)}. ∎

## 4. Bounded rational functions with poles in a prescribed set; clusters

**Lemma 4.** For every finite nonempty 𝓕 ⊂ ℤ there are numbers 0 ≤ w_n ≤ 1 (n ∈ 𝓕) with Σ_{n∈𝓕}w_n ≥ #𝓕/8 and |V(y)| ≤ C(1+1/dist(y,𝓕)) for all y ∈ ℝ∖𝓕, where V(y) = Σ_{n∈𝓕}w_n/(y−n).

*Proof.* Let E = ∪_{n∈𝓕}[n−¼, n+¼], |E| = #𝓕/2, and U(z) = ∫_E dt/(t−z) for z ∉ E. For Im z > 0 we have 0 < Im U(z) = ∫_E Im z/|t−z|² dt < π. So ω = e^{U/2} lies in the open first quadrant, and f = (ω−1)/(ω+1) satisfies |f| < 1 and
Im f = 2Im ω/|ω+1|² > 0. On ℝ∖E the functions U and f are real, f is analytic in ℂ∖E (put f(z̄) = conj f(z)), |f| ≤ 1 on ℝ∖E, and f(z) = −(|E|/4)/z+O(|z|^{−2}) at ∞. So f is in H² of the upper half-plane, and
f(z) = (1/π)∫_ℝ Im f(t+i0)dt/(t−z) = ∫_E ρ(t)dt/(t−z) with a density 0 ≤ ρ ≤ 1/π on E. Comparison at ∞ gives ∫_Eρ = |E|/4 = #𝓕/8. Let w_n = ∫_{n−1/4}^{n+1/4}ρ dt ≤ 1.
Let y ∈ ℝ, dist(y,𝓕) ≥ ⅜. For n ∈ 𝓕 and |t−n| ≤ ¼ we have |t−y| ≥ |n−y|−¼ ≥ ⅓|n−y|, so |∫_{n−1/4}^{n+1/4}ρ(t)[1/(t−y)−1/(n−y)]dt| ≤ C(n−y)^{−2}. Hence |V(y)+f(y)| ≤ CΣ_{n∈𝓕}(n−y)^{−2} ≤ C and |V(y)| ≤ C.
If |y−n_0| < ⅜ for some n_0 ∈ 𝓕, let V_0(y) = V(y)−w_{n_0}/(y−n_0). Then |V_0| ≤ C at the point n_0+⅜, and |V_0'| ≤ Σ_{n≠n_0}(y−n)^{−2} ≤ C on [n_0−⅜, n_0+⅜]. So |V_0(y)| ≤ C. ∎
(f is the extremal function for the analytic capacity |E|/4 of a linear set E, Pommerenke.)

**Lemma 5.** Let Λ_0 ⊂ ℝ be finite, nonempty and 1-separated. There are disjoint intervals Q_1, Q_2, …, Q_i = [α_i, β_i), whose union contains Λ_0, such that α_i ∈ Λ_0, |Q_i| = 16·#(Λ_0∩Q_i), and
  #(Λ_0∩[α_i−ℓ, α_i)) ≤ ℓ/16 for all i and all ℓ > 0.

*Proof.* Let α_1 = min Λ_0 and let β_1 be the smallest β > α_1 with #(Λ_0∩[α_1,β)) = (β−α_1)/16. It exists: the difference (β−α_1)/16−#(Λ_0∩[α_1,β)) is negative for β close to α_1, positive for large β, and it is continuous in β except for jumps downwards.
Then let α_2 = min(Λ_0∩[β_1,∞)), and so on. For α_i < x < β_i we have #(Λ_0∩[α_i,x)) > (x−α_i)/16, hence #(Λ_0∩[x,β_i)) < (β_i−x)/16. The interval [α_i−ℓ, α_i) is the union of complete intervals Q_j, of at most one interval [x,β_j) with α_j < x < β_j, and of a set
without elements of Λ_0. Adding up we get the last claim. ∎

## 5. The block functions

Let r(λ_j) = j, J_k = {λ ∈ Λ: 2^k ≤ r(λ) < 2^{k+1}} for k ≥ 0, and Λ_{≤k} = J_0∪…∪J_k; #Λ_{≤k} < 2^{k+1}. For b: Λ → ℂ let ‖b‖_X = sup_k 2^{k/2}(Σ_{λ∈J_k}|b_λ|²)^{1/2}.

**Proposition 6.** Let J_k ≠ ∅ and let b: J_k → ℂ with (Σ_{J_k}|b_λ|²)^{1/2} ≤ 2^{−k/2}. There is T_k ∈ L^∞(0,1) with T̂_k = b on J_k, T̂_k = 0 on Λ∖J_k, and with an absolute constant B:
 (a) |T_k| ≤ B; (b) ‖T_k‖_{L⁴(0,1)} ≤ B2^{−k/4}; (c) (Σ_{x∈ϑ+ℤ, x≥min J_m}|T̂_k(x)|^{4/3})^{3/4} ≤ B2^{−k/4}2^{−2(m−k)/3} for ϑ ∈ {0,½} and all m > k with J_m ≠ ∅.

*Proof. Step 1: free integers.* Apply Lemma 5 to Λ_0 = Λ_{≤k}; let 𝒬 be the set of the intervals Q = [α,β) obtained. So Σ_{Q∈𝒬}|Q| ≤ 16·2^{k+1}, |Q| ≥ 16, #(Λ_{≤k}∩Q) ≤ |Q|. Fix Q = [α,β) ∈ 𝒬. As α ∈ Λ_{≤k}, all elements of Λ below α belong to Λ_{≤k}.
Let 𝓕_Q be the set of all integers n ∈ [α−2|Q|, α−|Q|) with |n−λ| ≥ 1 for all λ ∈ Λ. For λ ∈ ½ℤ at most two integers n satisfy |n−λ| < 1, and such λ lie in [α−3|Q|, α) (for the n considered), which contains at most 3|Q|/16 elements of Λ. So
#𝓕_Q ≥ |Q|−1−3|Q|/8 ≥ |Q|/2, and Λ∪𝓕_Q ⊂ ½ℤ is 1-separated. Let V_Q be the function of Lemma 4 for 𝓕_Q, and ρ_Q(y) = 1+dist(y,Q)/|Q|. Then
  V_Q(y) ≥ 1/48 for y ∈ Q,  |V_Q(y)| ≤ C ρ_Q(y)^{−1}(1+1/dist(y,𝓕_Q)) for y ∈ ℝ∖𝓕_Q.   (1)
For y ∈ Q all terms are positive and V_Q(y) ≥ (|Q|/16)/(3|Q|). For y ∈ [α−4|Q|, β) the second bound is Lemma 4, for the other y it follows from |V_Q(y)| ≤ #𝓕_Q/dist(y,[α−2|Q|, α−|Q|]) and #𝓕_Q ≤ 2|Q|.

*Step 2: functions for one cluster.* Let b_Q = b on J_k∩Q and b_Q = 0 elsewhere. Lemma 3 with r = 3/2, Λ_1 = Λ∪𝓕_Q and β = b_Q/V_Q on J_k∩Q, β = 0 on the rest of Λ_1, gives S_Q ∈ L²(0,1) with ‖Ŝ_Q‖_{L^{3/2}(ℝ)} ≤ C‖b_Q‖_{ℓ^{3/2}}. Let E_Q = V_QŜ_Q. As Ŝ_Q vanishes on 𝓕_Q and
V_Q has simple poles there, E_Q is an entire function; E_Q = b_Q on Λ. If n ∈ 𝓕_Q and |y−n| ≤ 1, then |Ŝ_Q(y)| ≤ |y−n|sup_{|s−n|≤1}|Ŝ_Q'(s)|. So by (1), for all real y and with an integer n(y) nearest to y,
  ρ_Q(y)|E_Q(y)| ≤ C(|Ŝ_Q(y)|+sup_{|s−n(y)|≤2}|Ŝ_Q'(s)|).
By (PP') and Hölder's inequality (#(J_k∩Q) ≤ |Q|)
  ‖ρ_QE_Q‖_{L^{3/2}(ℝ)}+‖ρ_QE_Q‖_{ℓ^{3/2}(ϑ+ℤ)} ≤ C‖b_Q‖_{ℓ^{3/2}} ≤ C|Q|^{1/6}‖b_Q‖_{ℓ²}.   (2)
E_Q is bounded on ℝ, E_Q ∈ L²(ℝ), and |E_Q(z)| ≤ C'|Ŝ_Q(z)| for large |z|. So by the theorem of Paley and Wiener E_Q = T̂_{k,Q} with T_{k,Q} ∈ L²(0,1). Let T_k = Σ_{Q∈𝒬}T_{k,Q}. As every λ ∈ J_k lies in exactly one Q, T̂_k = b on J_k and T̂_k = 0 on Λ∖J_k.

*Step 3: (a).* We have ∫_ℝρ_Q^{−3} ≤ 2|Q|. So by (2) ∫_ℝ|T̂_k| ≤ Σ_Q‖ρ_QE_Q‖_{3/2}‖ρ_Q^{−1}‖_3 ≤ CΣ_Q|Q|^{1/6+1/3}‖b_Q‖_2 ≤ C(Σ_Q|Q|)^{1/2}(Σ_Q‖b_Q‖_2²)^{1/2} ≤ C2^{k/2}2^{−k/2} = C, and |T_k| ≤ ∫_ℝ|T̂_k|.

*Step 4: a dual estimate.* Let X ∈ ℝ∪{−∞}, let j_0 ≥ 0 be an integer such that dist(Q,[X−½,∞)) ≥ 2^{j_0}|Q| for all Q ∈ 𝒬, or j_0 = 0. We claim that
  (Σ_{x∈ϑ+ℤ, x≥X}|T̂_k(x)|^{4/3})^{3/4} ≤ C2^{−k/4}2^{−2j_0/3}.   (3)
Let g ≥ 0 be a finitely supported function on {x ∈ ϑ+ℤ: x ≥ X} with ‖g‖_{ℓ⁴} = 1, let g̃ = g(x) on [x−½,x+½), and N = (𝓜(g̃³))^{1/3}. By (HL) ‖N‖_{L⁴(ℝ)} = ‖𝓜(g̃³)‖_{4/3}^{1/3} ≤ C‖g̃³‖_{4/3}^{1/3} = C. Let Q^{(j)} = {y: dist(y,Q) ≤ 2^j|Q|}. Since g̃ = 0 on Q^{(j)} for
j < j_0 (if j_0 ≥ 1) and ρ_Q ≥ 2^{j−1} outside of Q^{(j−1)}, and since ρ_Q(x) ≥ ½ρ_Q(y) for |x−y| ≤ ½,
  Σ_x g(x)³ρ_Q(x)^{−3} ≤ CΣ_{j≥j_0}2^{−3j}∫_{Q^{(j)}}g̃³ ≤ CΣ_{j≥j_0}2^{−3j}·2^j|Q|·inf_Q N³ ≤ C2^{−2j_0}|Q| inf_Q N³.
Hence by (2) and Hölder's inequality (exponents 4/3 and 4, then 3 and 3/2)
  Σ_x g(x)|T̂_k(x)| ≤ Σ_Q‖ρ_QE_Q‖_{ℓ^{3/2}}‖gρ_Q^{−1}‖_{ℓ³} ≤ C2^{−2j_0/3}Σ_Q|Q|^{1/6+1/3}‖b_Q‖_2 inf_Q N ≤ C2^{−2j_0/3}Σ_Q|Q|^{1/4}‖b_Q‖_2(∫_QN⁴)^{1/4}
   ≤ C2^{−2j_0/3}(Σ_Q|Q|^{1/3}‖b_Q‖_2^{4/3})^{3/4}‖N‖_{L⁴} ≤ C2^{−2j_0/3}(Σ_Q|Q|)^{1/4}(Σ_Q‖b_Q‖_2²)^{1/2} ≤ C2^{−2j_0/3}2^{k/4−k/2}.
This proves (3).

*Step 5: (b) and (c).* (3) with X = −∞, j_0 = 0 and (HY) give (b). For (c) let X = min J_m, m > k. If m ≤ k+8, use j_0 = 0. Let m ≥ k+9. Between max Λ_{≤k} and X there are at least 2^m−2^{k+1} elements of Λ, so X−max Λ_{≤k} ≥ 2^{m−1}. Every Q ∈ 𝒬 has its left end point in Λ_{≤k}
and |Q| ≤ 2^{k+5}. So dist(Q,[X−½,∞)) ≥ 2^{m−1}−2^{k+5}−½ ≥ 2^{m−2} ≥ 2^{m−k−7}|Q|, and (3) with j_0 = m−k−7 gives (c). ∎

## 6. Proof of Theorem 3

Let b: Λ → ℂ with ‖b‖_X ≤ 1. For every k with J_k ≠ ∅ let T_k be the function of Proposition 6 for the restriction of b to J_k (T_k = 0 if J_k = ∅); so |T_k| ≤ B. Let 0 < ε ≤ 1.

*Damping factors (McGehee, Pigno, Smith).* Let x_k = |T_k|/B ∈ [0,1], and let h_k be the function on ℝ/ℤ with real part x_k whose Fourier series contains only e(sτ) with s ≥ 0 and has a real constant term. By (R) and (b), ‖h_k‖_{L⁴} ≤ C2^{−k/4}.
Let G_k = exp(−εΣ_{l>k}h_l). The harmonic extensions of the x_l to the disc are ≥ 0. So G_k is the boundary function of a bounded analytic function of z = e(τ), G_k−1 = Σ_{s≥0}γ_{k,s}e(sτ), |G_k| = exp(−εΣ_{l>k}x_l) ≤ 1, and, since |e^{−w}−1| ≤ |w| for Re w ≥ 0,
  ‖G_k−1‖_{L⁴} ≤ εΣ_{l>k}‖h_l‖_{L⁴} ≤ Cε2^{−k/4}.
Let Φ = Σ_kT_kG_k. As x ≤ (1−e^{−εx})/(1−e^{−ε}) on [0,1], |Φ| ≤ BΣ_kx_k exp(−εΣ_{l>k}x_l) ≤ B(1−e^{−ε})^{−1}Σ_k(1−e^{−εx_k})exp(−εΣ_{l>k}x_l) ≤ B/(1−e^{−ε}) ≤ 2B/ε.

*Errors.* For λ ∈ J_m we have Φ̂(λ)−b_λ = Σ_kd_k(λ) with d_k(λ) = ∫_0^1T_k(G_k−1)e(λτ)dτ. Let ϑ ∈ {0,½} and let ‖·‖_m be the ℓ² norm over J_m∩(ϑ+ℤ).
For k ≥ m: by Bessel's inequality ‖d_k‖_m ≤ ‖T_k(G_k−1)‖_{L²} ≤ ‖T_k‖_{L⁴}‖G_k−1‖_{L⁴} ≤ Cε2^{−k/2}.
For k < m: expand T_k = Σ_{x∈ϑ+ℤ}T̂_k(x)e(−xτ) in L²(0,1). For λ ∈ J_m∩(ϑ+ℤ), d_k(λ) = Σ_{s≥0}γ_{k,s}T̂_k(λ+s) contains only T̂_k(x) with x ≥ λ ≥ min J_m. So d_k(λ) = ∫_0^1T_k^>(G_k−1)e(λτ)dτ with
T_k^> = Σ_{x∈ϑ+ℤ, x≥min J_m}T̂_k(x)e(−xτ), and by Bessel, (HY) and (c)
  ‖d_k‖_m ≤ ‖T_k^>‖_{L⁴}‖G_k−1‖_{L⁴} ≤ C2^{−k/4}2^{−2(m−k)/3}·ε2^{−k/4} = Cε2^{−m/2}2^{−(m−k)/6}.
The sum over all k is ≤ Cε2^{−m/2}. Hence ‖b−Φ̂|_Λ‖_X ≤ C_1ε with an absolute constant C_1.

*Iteration.* Let ε = min{1, 1/(2C_1)}. We have shown: for every b with ‖b‖_X ≤ 1 there is Φ_b ∈ L^∞(0,1) with ‖Φ_b‖_∞ ≤ C_2 and ‖b−Φ̂_b|_Λ‖_X ≤ ½. By homogeneity we can apply this to b^{(0)} = b, b^{(i+1)} = b^{(i)}−Φ̂_{b^{(i)}}|_Λ, ‖b^{(i)}‖_X ≤ 2^{−i}. The sum
Φ = Σ_iΦ_{b^{(i)}} satisfies ‖Φ‖_∞ ≤ 2C_2 and Φ̂ = b on Λ.

*Conclusion.* For f = Σ_{λ∈Λ}a_λe(λτ) and every b with ‖b‖_X ≤ 1 we get |Σa_λb_λ| = |∫_0^1fΦ dτ| ≤ 2C_2∫_0^1|f|dτ. With b_λ = 2^{−k/2}conj(a_λ)/(Σ_{J_k}|a|²)^{1/2} on J_k this is
  Σ_k2^{−k/2}(Σ_{λ∈J_k}|a_λ|²)^{1/2} ≤ 2C_2∫_0^1|f|dτ,
and Σ_{2^k≤j<2^{k+1}}|a_j|/j ≤ 2^{−k}·2^{k/2}(Σ_{2^k≤j<2^{k+1}}|a_j|²)^{1/2}. ∎

## 7. Remarks

1. *What is new in the mechanism.* The earlier schemes need block functions with ‖T_k‖_2 ≤ C2^{−k/2}. For many alternating runs this is false by a factor √log L (`constructor_A2.md`, and Ingham's example for L²). The proof above works in L⁴ and ℓ^{4/3}, ℓ^{3/2}, where a jump by ½ is not
critical (exponent −½ of the generating function is admissible in ℓ^r for r < 2). The bounds are uniform in the pattern of the runs because of the identity a_ξa_{ξ+½} = 0 (Lemma 2). In the continuous limit this is the remark that the square of an analytic function that is real on one part
of ℝ and imaginary on the rest is real on ℝ.
2. *Relation to `constructor_A.md`.* The counterexample needs jumps 2−a_k with a_k → 0. Together: the inequality at the critical length is false for general 1-separated sets and true for 1-separated subsets of θ+½ℤ.
3. For Λ ⊂ θ+ℤ Theorem 3 is the theorem of McGehee, Pigno and Smith (with ℓ² means over dyadic blocks, which their proof also gives).
4. *Not decided here:* other finite sets of cosets, for example runs in ℤ, ⅔+ℤ, ⅓+ℤ with gaps 5/3.

## 8. Claim ledger

| Claim | Status |
|---|---|
| Lemmas 1–5, Proposition 6, Theorem 3, Theorem 4 | [proved] above, from the standard facts (PP), (PP'), (HY), (R), (HL), the theorems of Montel, Hahn–Banach and Paley–Wiener |
| sup‖a‖_4/‖φ‖_4 for n alternating runs of length L stays below 1.8, while the ℓ² quotient grows with L | [numerical], `code_A/lemmaB_check.py` |

## 9. Steps that an auditor should attack hardest

1. Lemma 1(ii),(iii): compactness with a constant that does not depend on E; absorption of the windows with u(x) < κN(x)².
2. Lemma 1, last line: (PP) at the critical sampling rate for σ = 2 and 1 < p < ∞ (we use p = 3/2 only).
3. Lemma 2: a_ξ = ½(φ(ξ)+e(−ξ)E(ξ)) and a_ξa_{ξ+½} = 0.
4. Proposition 6, Step 1: left of a cluster there are only elements of Λ_{≤k}, with density ≤ 1/16 at every scale. Step 4: the sum over clusters of very different sizes.
5. Section 6, k < m: only T̂_k(x) with x ≥ min J_m enters, for both cosets.
