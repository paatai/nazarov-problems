Curated by Paata Ivanisvili

# N234, small exceptional sets in Turán's lemma: Setting and Claims (for a blind reconstruction)

## Setting
I = [0,1]; |·| is Lebesgue measure on the line. For n ≥ 1 an *n-term sum* is a function P(t) = Σ_{k≤n} c_k e^{iρ_k t} with real frequencies ρ_k (arbitrary, no condition on their size or on
their gaps) and complex coefficients c_k. G always is a measurable subset of I. The suprema are over sets of positive measure, and P is continuous.

*Quoted theorems that may be used.*
**(N)** (F. Nazarov 1993, Theorem 1.5) There is an absolute constant A ≥ 2 such that for every m-term sum p with real frequencies, every interval J and every measurable E ⊂ J with |E| > 0
 sup_J |p| ≤ (A|J|/|E|)^{m−1} sup_E |p|.
**(H)** (G. Halász 1983, Theorem 1) For f(x) = Σ_{j≤n} b_j e^{λ_j x} with Re λ_j ≥ 0 and 0 < a ≤ 1: |f(0)| ≤ 30 n² e^{6n√a} max_{[a,a+1]} |f|.
**(Ni)** (Nikolskii type inequality for exponential sums, see T. Erdélyi 2017, Theorem 2.1.3) sup_I |P| ≤ (πn/2) ‖P‖_{L²(I)} for all n-term sums P.

## Claims
**Theorem 1.** For every β ∈ (0,1) there are x(β) > 0 and n(β) such that for all n ≥ n(β), every n-term sum P and every measurable G ⊂ I with |G| ≤ x(β):
 sup_I |P| ≤ e^{5βn} sup_{I∖G} |P|.

**Theorem 2.** There are a nondecreasing function B : (0,1) → (0,∞) with B(x) → 0 as x → 0+ and numbers ε_n → 0 such that for all n ≥ 1, all n-term sums P and all measurable G ⊂ I with
0 < |G| < 1:
 sup_{I∖G} |P| ≥ e^{−B(|G|)n − ε_n n} sup_I |P|.

**Corollary 3.** For every q ∈ (0,∞) there are ε_{n,q} → 0 (n → ∞) such that for all n-term sums P and all measurable G ⊂ I with 0 < |G| < 1/2:
 ‖P‖_{L^q(I)} ≤ e^{B(2|G|)n + ε_{n,q} n} ‖P‖_{L^q(I∖G)}.

**Remark (rate; second priority).** There is an absolute constant C such that for 0 < x ≤ 1/10
 limsup_{n→∞} (1/n) log sup{ sup_I|P| / sup_{I∖G}|P| : P an n-term sum, P ≢ 0, |G| ≤ x } ≤ C (log log(1/x) / log(1/x))^{1/2}.

---
# Level 2 information (statements of key lemmas only, no proofs)

Replace P by f with sup_{I∖G}|f| ≤ 1, |G| ≤ x(β). C_0, C_1, C_2, … are absolute; κ, D, c, q, K, r, ρ, x(β) depend only on β and are chosen in a suitable order; everything is for n ≥ n(β). Fix a centre ω_0 (after multiplication by e^{−iω_0t}: ω_0 = 0). Scales w_j = K n e^{qj}, 0 ≤ j ≤ J, with w_J ≥ all |ω|. Ω = [2r, 1−2r].

**Lemma A (filtered sums).** There are sums P_J = f, P_{J−1}, …, P_0, where P_j is obtained from P_{j+1} by a convolution whose symbol is in [0,1], is 1 for |ω| ≤ 2w_j and 0 for |ω| ≥ w_{j+1}; levels 0 = λ_J ≤ λ_{J−1} ≤ … ≤ λ_0 ≤ C_1n with |{t ∈ Ω : log|P_j(t)| > λ_j}| ≤ ρ; numbers z_j = #{frequencies with 2w_j < |ω| < w_{j+2}} with Σz_j ≤ 2n, and, if z_j ≥ 1, numbers M_j ≥ max(z_j, λ_j − λ_{j+1}) with ΣM_j ≤ C_2n, such that the convolution kernel at step j satisfies |ν_j(τ)| ≤ w_j|φ(w_jτ)|·exp(κM_j/16 − (M_jw_j|τ|/H)^{1/2}) with ‖φ‖_1 ≤ e^{κ/16}, H = H(κ), and |P_{j+1} − P_j| ≤ e^{λ_j+C_0z_j} on [0,1]. (The same number M_j in the kernel and as a bound of the jump: the exponent s with M_j = 2^s·(power of 2 near z_j) is chosen by continuity.)

**Lemma B (one step from a coarse scale to the next finer scale costs a loss κM_j in the level and a factor c in the measure).** Let z_j ≥ 1, ℓ ≥ 0, and assume λ_{j−i} + C_0z_{j−i} ≤ ℓ + DM_je^i for all 0 ≤ i ≤ j with z_{j−i} ≥ 1, and n ≤ DM_je^j. If Y ⊂ [r′, 1−r′] is measurable (r ≤ r′ ≤ 2r) and log|P_j| > ℓ on Y, then the set of t ∈ [r′−η_j, 1−r′+η_j] with log|P_{j+1}(t)| > ℓ − κM_j has measure ≥ c|Y|, c = c(β); here η_j = (r/8)e^{−(q−1)j}.

**Lemma C (choice of the level).** Suppose λ_0 ≥ βn. For μ ∈ [βn/2, βn) let j_* be the largest j with λ_j > μ, y_b = μ − λ_b, S_b = Σ_{j_*≤i<b, z_i≥1}M_i for j_* < b ≤ J. Call b (z_b ≥ 1) bad if b = j_* or y_b ≤ C_4M_b. Then there is μ with: y_b ≥ σ_0S_b for all b > j_*; at most N_0(β) bad indices; at every bad b the hypothesis of Lemma B holds with a level ℓ between μ − (D/2)M_b and μ. (At a good b the difference P_{b+1} − P_b is much smaller than the level, so the level set hardly changes.)

**Conclusion (Proposition D).** λ_0 < βn for every centre: otherwise the level set at the finest scale, {|f| > 1} ⊂ G, would have measure ≥ c^{1+N_0}ρ. Then |P_0| ≤ e^{2βn} in the interior of I, because P_0 has exponential type O_β(n) and is ≤ e^{βn} off a small set; f is a sum of at most 2n pieces of this kind (different centres), and (H) covers the ends of I.
