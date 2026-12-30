Curated by Paata Ivanisvili

# N213, line Q: blind reconstruction

Started Wednesday 30 December 2026, 02:57 PST, finished 04:39 PST. Level 1: only the statements file (md5 65ba98f59d69db0890ddd61256b1f02a) and the two rule files were read; no other file about this problem was opened, no key lemmas were requested. The programs of the numerical test (Section 9) are in the folder n213_Q_blind_code next to this file.

## Verdict table

| Claim | Verdict | Level | Where |
|---|---|---|---|
| Q1(a) | PROVED | 1 | Section 6 |
| Q1(b) | PROVED | 1 | Section 7 |
| Q1(c) | PROVED | 1 | Section 7 |
| Q2 | PROVED (λ_0 = λ_0(r,m) explicit, independent of n, g_0, ρ_0) | 1 | Section 4 |
| Q3 | PROVED (exact identity) | 1 | Section 8 |

**Main idea.** Consider V(s) = log∫K_m^r dγ for the chain K_0 = P_{R_0(s)}g, K_j = P_{R_j(s)}(K_{j−1}^r) with affine R_j. Its second derivative is computed exactly along the Markov chain x_m → … → x_0 attached to V: at level j one uses the operator ∂_s−κ_j∂_R−ξ_j·∇_x with a *spatial drift* ξ_j built from the gradients of log K_i, i ≥ j. For one choice of the numbers κ_j, χ_j all uncontrolled terms cancel, and what remains is a sum of variances, of positive terms ≈ ρ_j²𝐄[|∇²log K_j|²+|∇log K_j|²], and of cross terms of size ρ_{j−1}² which are absorbed when ρ_j/ρ_{j−1} is large. With g fixed this is Q2. With g = |P_sf|², p = 2r^{m+1} and R_j(s) = λ^jA_0log(e/t_0)(s+t_0), one more term appears, bounded below by −(2b/R_0(s))|V'(s)|; since ∫ds/R_0(s) = O(1), the slope −V' is almost decreasing. For f ∈ T_d hypercontractivity makes the total decrease of V on [0,τ_p] at least pd/2 (or V(0) is already small), so V decreases by at least c_pdt_0 on [0,t_0]. As exp V(t_0) dominates ‖P_Tf‖_p^p with T ≈ t_0log(e/t_0), Q1(a) follows; (b) and (c) follow from (a).

## 0. Conventions

𝖫 = Δ−x·∇ = −N, P_R = e^{R𝖫}, p_R(x,dy) = the Mehler kernel, so p_R(x,dy)γ(dx) = p_R(y,dx)γ(dy). For matrices A:B = tr(AᵀB), |A|² = A:A, S(a,b) = a·Sb; [𝖫,∂_i] = ∂_i, i.e. ∂_i𝖫φ = 𝖫∂_iφ−∂_iφ; ∇P_Rφ = e^{−R}P_R∇φ; ∂_RP_Rφ = 𝖫P_Rφ = P_R𝖫φ. For a vector field q, 𝖫q is taken componentwise.

Fixed numbers: 1 < r < 2, **b := r−1 ∈ (0,1)** (so 2−r = 1−b), m ≥ 0.

**Class 𝒫.** Smooth functions φ(s,x), s in an interval I, all of whose derivatives in (s,x) are bounded by C(1+|x|)^{C}, locally uniformly in s. 𝒫 is stable under sums, products and derivatives, under φ ↦ P_{R(s)}φ(s,·) for smooth R(s) ≥ 0 (because ∂_s(P_{R(s)}φ) = P_{R(s)}(∂_sφ+R'𝖫φ)), and under φ ↦ φ^a, log φ if φ ≥ δ > 0. Hence all differentiations under integrals and all integrations by parts against γ below are legitimate, without boundary terms.

**The chain.** Let g ∈ 𝒫, g ≥ δ > 0, and let R_j(s) ≥ 0, j = 0,…,m, be affine with slopes ρ_j > 0. Put
K_0 = P_{R_0(s)}g(s,·), K_j = P_{R_j(s)}(K_{j−1}^r) (1 ≤ j ≤ m), F = ∫K_m^r dγ, V(s) = log F(s), u_j = log K_j.
All K_j are in 𝒫 and bounded below by positive constants. Case I: g does not depend on s (Statement Q2). Case II: g(s,·) = |P_sf|²+ε² (Statement Q1).

Fix s. Let **P** be the law of the Markov chain x_m → x_{m−1} → … → x_0 → x_{−1}:
x_m has density K_m^r/F with respect to γ; given x_j the law of x_{j−1} is
μ_{x_j}(dy) = K_{j−1}^r(y)p_{R_j}(x_j,dy)/K_j(x_j) for 1 ≤ j ≤ m, and g(y)p_{R_0}(x_0,dy)/K_0(x_0) for j = 0.
𝐄 is the expectation, E_j and Var_j are the conditional expectation and variance given (x_j,…,x_m). Put
e_j = e^{−R_j}, p_j = ∇u_j(x_j), S_j = ∇²u_j(x_j), Γ_j = |S_j|²+|p_j|², G_j = 𝐄Γ_j.

**Weights.** W_m = 1/F, W_{j−1} = P_{R_j}(W_jK_j^b) for j = m,…,0. By the symmetry of the kernel and induction, x_j has density W_jK_j^r (0 ≤ j ≤ m) and x_{−1} has density W_{−1}g with respect to γ, and the law of x_j given x_{j−1} = y is W_jK_j^b(x)p_{R_j}(y,dx)/W_{j−1}(y). All W_j are smooth, have derivatives of polynomial growth and are bounded below by positive constants (b > 0 and K_j ≥ const > 0).

**Upstream variables.** ω_m = 0, T_m = 0 and, for j = m,…,0,
ω_{j−1} = e_j(b p_j+ω_j) ∈ ℝⁿ, T_{j−1} = e_j²(b S_j+T_j) (symmetric matrix).
So ω_j and T_j are functions of (x_{j+1},…,x_m); explicitly ω_j = bΣ_{i>j}(e_{j+1}⋯e_i)p_i, T_j = bΣ_{i>j}(e_{j+1}⋯e_i)²S_i.

## 1. Moment identities and integrations by parts

**Lemma 1.** For j = m, m−1, …, −1 and all y:
𝐄[ω_j | x_j = y] W_j(y) = ∇W_j(y), 𝐄[ω_j⊗ω_j+T_j | x_j = y] W_j(y) = ∇²W_j(y).

*Proof.* j = m: both sides vanish. Suppose the claim for j. If φ depends on (x_j,…,x_m), then by the Markov property and the formula for the law of x_j given x_{j−1},
𝐄[φ|x_{j−1} = y]W_{j−1}(y) = P_{R_j}(W_jK_j^b 𝐄[φ|x_j = ·])(y). (1)
Now ∇W_{j−1} = e_jP_{R_j}(∇(W_jK_j^b)) and ∇(W_jK_j^b) = K_j^b(∇W_j+bW_j∇u_j) = W_jK_j^b𝐄[ω_j+bp_j|x_j = ·]; (1) gives the first identity. Similarly ∇²W_{j−1} = e_j²P_{R_j}(∇²(W_jK_j^b)) and
∇²(W_jK_j^b) = K_j^b[∇²W_j+b∇u_j⊗∇W_j+b∇W_j⊗∇u_j+W_j(b∇²u_j+b²∇u_j⊗∇u_j)] = W_jK_j^b𝐄[(bp_j+ω_j)⊗(bp_j+ω_j)+bS_j+T_j | x_j = ·];
(1) gives the second identity. ∎

**Lemma 2.** Let 0 ≤ k ≤ m; write u, p, S, ω, T for u_k, p_k, S_k, ω_k, T_k, and w = |∇u|². For φ ∈ 𝒫 (a function of x_k):

(I1) 𝐄[𝖫φ+(rp+ω)·∇φ] = 0;

(I2) 𝐄[ω·𝖫p+rS(ω,p)+S(ω,ω)] = −𝐄[S:T];

(I3) 𝐄[ω·∇(𝖫u+w)] = ½(1−b)𝐄[ω·∇w]−𝐄[S(ω,ω)]−𝐄[S:T]−𝐄[ω·p];

(I4) 𝐄[p·∇(𝖫u+w)] = −𝐄Γ_k+½(1−b)𝐄[p·∇w]−½𝐄[ω·∇w].

For 0 ≤ k ≤ m−1 (so x_{k+1} exists):

(I5) E_{k+1}[r e_{k+1}p_k] = p_{k+1}, e_{k+1}²E_{k+1}[rS_k+r²p_k⊗p_k] = S_{k+1}+p_{k+1}⊗p_{k+1}.

*Proof.* (I1): by Lemma 1 the left side is ∫(ψ𝖫φ+∇ψ·∇φ)dγ = 0 with ψ = W_kK_k^r. (I2): with ψ_i = K_k^r∂_iW_k, Lemma 1 gives
𝐄[ω·(𝖫p+rSp)]+𝐄[S:(ω⊗ω+T)] = Σ_i∫(ψ_i𝖫∂_iu+∇ψ_i·∇∂_iu)dγ = 0,
because Σ_i∇ψ_i·∇∂_iu = K_k^r(r∇W_k·S∇u+∇²W_k:S). (I3): ∇𝖫u = 𝖫p−p, hence 𝐄[ω·∇𝖫u] = 𝐄[ω·𝖫p]−𝐄[ω·p]; insert (I2) and 2S(ω,p) = ω·∇w. (I4): Bochner's formula ½𝖫w = Γ_k+p·∇𝖫u (pointwise at x_k) and (I1) with φ = w give 𝐄[p·∇𝖫u] = −𝐄Γ_k−½𝐄[(rp+ω)·∇w]; add 𝐄[p·∇w]. (I5): ∇K_{k+1} = e_{k+1}P_{R_{k+1}}(∇K_k^r) and ∇²K_{k+1} = e_{k+1}²P_{R_{k+1}}(∇²K_k^r); divide by K_{k+1} and use ∇²K/K = ∇²u+∇u⊗∇u. ∎

## 2. Second derivatives with frozen drift

Let ũ_j(s,R,x) = log P_R(K_{j−1}(s,·)^r)(x) for 1 ≤ j ≤ m and ũ_0(s,R,x) = log P_R(g(s,·))(x); so u_j(s,x) = ũ_j(s,R_j(s),x). For κ ∈ ℝ, ξ ∈ ℝⁿ let D_{κ,ξ} = ∂_s−κ∂_R−ξ·∇_x (constant coefficients). For real numbers κ_j, χ_j put

ξ_j := −χ_j(b p_j+ω_j), Δ_j := (D_{κ_j,ξ_j}² ũ_j)(s,R_j(s),x_j);

here ξ_j is a constant vector during the differentiation, and its value (depending on x_j,…,x_m) is inserted afterwards. Note that ω_{j−1} = e_j(bp_j+ω_j), so e_jξ_j = −χ_jω_{j−1}.

**Lemma 3.** Let 1 ≤ j ≤ m, k = j−1, u = u_k, u' = ∂_su_k(s,x) (total derivative), ω = ω_k, κ = κ_j, χ = χ_j, and
a_j := r[u'−κ(𝖫u+r|∇u|²)+χω·∇u], 𝓙_j := r^{−1}(∂_sa_j−κ𝖫a_j−2κr∇u·∇a_j+χω·∇a_j),
both at the point x_k, where ω is a constant vector in the differentiations. Then
𝐄Δ_j = 𝐄Var_j(a_j)+r𝐄𝓙_j+κ_jχ_j𝐄[(bp_j+ω_j)·p_j]. (2)
Moreover, for every κ ∈ ℝ, with a_{m+1} := r[∂_su_m−κ(𝖫u_m+r|∇u_m|²)] and 𝓙_{m+1} := r^{−1}(∂_sa_{m+1}−κ𝖫a_{m+1}−2κr∇u_m·∇a_{m+1}) at x_m,
V'' = Var(a_{m+1})+r𝐄𝓙_{m+1}. (3)

*Proof.* Let h = K_k^r = e^{ru}, ξ = ξ_j, 𝒜 = ∂_s−κ𝖫−e_jξ·∇ = ∂_s−κ𝖫+χω·∇, acting on functions of (s,y). From ∇P_R = e^{−R}P_R∇, ∂_RP_R = P_R𝖫 we get D_{κ,ξ}(P_Rh) = P_R(𝒜h). In D_{κ,ξ}² the mixed term is 2κξ·∇∂_RP_Rh = 2κe_jP_R(ξ·∇𝖫h), whereas 𝒜² contains κe_j(𝖫ξ·∇+ξ·∇𝖫) = 2κe_jξ·∇𝖫+κe_jξ·∇. All other terms agree, so
D_{κ,ξ}²(P_Rh) = P_R(𝒜²h)−κe_jP_R(ξ·∇h) = P_R(𝒜²h)−κξ·∇P_Rh.
Now 𝒜h = a_jh and 𝒜²h = h(a_j²+∂_sa_j−κ𝖫a_j−2κr∇u·∇a_j+χω·∇a_j) = h(a_j²+r𝓙_j). Dividing by P_Rh = K_j, and using D²log K = D²K/K−(DK/K)²,
Δ_j = E_j[a_j²]−(E_ja_j)²+rE_j[𝓙_j]−κξ_j·p_j.
Take 𝐄 and insert ξ_j. For (3) let 𝒜 = ∂_s−κ𝖫 and h = K_m^r; since ∫𝖫(·)dγ = 0, F' = ∫𝒜h dγ, F'' = ∫𝒜²h dγ, and V'' = F''/F−(F'/F)² gives (3) in the same way. ∎

## 3. The one-step identity

**Choice of the parameters.** κ_0 = 0; χ_0 = 0 in Case I, χ_0 = 1 in Case II; σ_k := ρ_k+κ_k and, for k = 0,…,m,

κ_{k+1} := ((1−b)σ_k−bχ_k)/r, χ_{k+1} := σ_k+χ_k−κ_{k+1}, Λ_k := 2b(1−b)σ_k²−4b²σ_kχ_k−b²χ_k². (5)

**Proposition 4.** For 1 ≤ j ≤ m+1 and k = j−1 (𝓙_{m+1} with κ = κ_{m+1}),
r𝐄𝓙_j = r𝐄Δ_k+Λ_kG_k−r(χ_j²−χ_k²)𝐄[S_k:T_k]−r(χ_j²−χ_k²+κ_jχ_j)𝐄[ω_k·p_k]. (6)

*Proof.* Write κ,χ for κ_j,χ_j; κ',χ',σ',ρ' for κ_k,χ_k,σ_k,ρ_k; u,p,S,ω,T,w as in Lemma 2 (for j = m+1: ω = T = 0). Put
v_R := ∂_Rũ_k = 𝖫u+w, v := ∂_sũ_k−κ'∂_Rũ_k (at R = R_k(s)), B := 𝖫u+rw = v_R+bw.
These are functions of x_k only. If φ is a parameter derivative (∂_s or ∂_R) of ũ_k, then ∂_Rφ = (𝖫+2p·∇)φ, by differentiating ∂_Rũ_k = 𝖫ũ_k+|∇ũ_k|². Hence, R_k being affine with slope ρ',
u' = (∂_s+ρ'∂_R)ũ_k = v+σ'v_R,
(∂_s+ρ'∂_R)²−(∂_s−κ'∂_R)² = σ'∂_R(2(∂_s−κ'∂_R)+σ'∂_R),
(∂_s−κ'∂_R)²ũ_k = Δ_k+2ξ_k·∇v−S(ξ_k,ξ_k), so that with ξ_k = −χ'(bp+ω)
u'' = Δ_k−2χ'(bp+ω)·∇v−χ'²[b²S(p,p)+2bS(p,ω)+S(ω,ω)]+σ'(𝖫+2p·∇)(2v+σ'v_R).
Next, from a_j = r[u'−κB+χω·p], ∂_sB = (𝖫+2rp·∇)u' and ∂_sp = ∇u',
𝓙_j = u''−2κ(𝖫+2rp·∇)u'+2χω·∇u'+(κ𝖫+2κrp·∇−χω·∇)(κB−χω·p).
Take 𝐄. By (I1), 𝐄[𝖫φ] = −𝐄[(rp+ω)·∇φ] for φ = v, v_R, w, B, so
𝐄[(𝖫+2p·∇)φ] = 𝐄[((1−b)p−ω)·∇φ], 𝐄[(𝖫+2rp·∇)φ] = 𝐄[(rp−ω)·∇φ],
𝐄[(κ𝖫+2κrp·∇−χω·∇)B] = 𝐄[(κrp−(κ+χ)ω)·∇B],
and by (I2) (with 2S(p,q) = q·∇w)
𝐄[(κ𝖫+2κrp·∇−χω·∇)(ω·p)] = ½κr𝐄[ω·∇w]−(κ+χ)𝐄[S(ω,ω)]−κ𝐄[S:T].
Collecting, 𝐄𝓙_j = 𝐄Δ_k + the sum of the following terms:

| term (under 𝐄) | coefficient |
|---|---|
| p·∇v | 2(1−b)σ'−2bχ'−2κr |
| ω·∇v | −2σ'−2χ'+2(κ+χ) |
| p·∇v_R | C_1 = (1−b)σ'²−2κrσ'+κ²r |
| ω·∇v_R | C_3 = −σ'²+2(κ+χ)σ'−κ(κ+χ) |
| p·∇w | C_2 = −½b²χ'²+bκ²r |
| ω·∇w | C_4 = −bχ'²−bκ(κ+χ)−½rκχ |
| S(ω,ω) | C_5 = −χ'²+χ(κ+χ) |
| S:T | κχ |

By (5) the first two coefficients vanish. Put Σ := κ+χ = σ'+χ' and ν := κr = (1−b)σ'−bχ'. Replace 𝐄[ω·∇v_R] by (I3) and 𝐄[p·∇v_R] by (I4). The remaining terms and their coefficients are:

* 𝐄Γ_k = G_k: −C_1. Here −rC_1 = 2rνσ'−ν²−r(1−b)σ'² = 2b(1−b)σ'²−4b²σ'χ'−b²χ'² = Λ_k (insert ν and use r−1+b = 2b).

* p·∇w: C_2+½(1−b)C_1. Since (1−b)C_1 = ((1−b)σ'−ν)²−ν²+(1−b)ν²/r = b²χ'²−2bν²/r and 2C_2 = −b²χ'²+2bν²/r, this is 0.

* C_3 = Σ²−(Σ−σ')²−κΣ = χΣ−χ'² = C_5; so the coefficient C_5−C_3 of S(ω,ω) is 0.

* S:T: κχ−C_3 = κχ−χΣ+χ'² = −(χ²−χ'²).

* ω·p: −C_3 = −(χ²+κχ−χ'²).

* ω·∇w: C_4−½C_1+½(1−b)C_3. Twice this number is
−2bχ'²−2bκΣ−rκ(Σ−κ)−(1−b)σ'²+2κrσ'−κ²r+(1−b)(2Σσ'−σ'²−κΣ)
= −2bχ'²−κΣ(2b+r+1−b)+2κrσ'+2(1−b)σ'(Σ−σ')
= −2bχ'²−2rκ(Σ−σ')+2(1−b)σ'χ' = 2χ'((1−b)σ'−bχ'−κr) = 0,
because 2b+r+1−b = 2r and Σ−σ' = χ'.

Multiplying by r we get (6). ∎

**Corollary 5.** For 1 ≤ j ≤ m
𝐄Δ_j = 𝐄Var_j(a_j)+r𝐄Δ_{j−1}+Λ_{j−1}G_{j−1}−(χ_j²−χ_{j−1}²)𝐄[rS_{j−1}:T_{j−1}+(bp_j+ω_j)·p_j],
and V'' = Var(a_{m+1})+r𝐄Δ_m+Λ_mG_m. Consequently
V'' ≥ Σ_{j=0}^m r^{m−j}Λ_jG_j−Σ_{j=1}^m r^{m+1−j}(χ_j²−χ_{j−1}²)𝐄[rS_{j−1}:T_{j−1}+(bp_j+ω_j)·p_j]+r^{m+1}𝐄Δ_0. (7)

*Proof.* For j ≤ m: ω_{j−1} is a function of (x_j,…,x_m), so by (I5)
r𝐄[ω_{j−1}·p_{j−1}] = e_j^{−1}𝐄[ω_{j−1}·p_j] = 𝐄[(bp_j+ω_j)·p_j].
Insert (6) into (2); the terms with κ_jχ_j cancel. For j = m+1 use (3), (6) and ω_m = 0, T_m = 0. Iterate and drop the variances. ∎

(The identity behind (7), with the variances kept, was also checked numerically in dimension 1 for m = 2 and in dimension 2 for m = 1, in both cases; see Section 9.)

## 4. Absorption; proof of Q2

From now on ρ_j = λ^jρ_0. Put η := min{1,(1−b)/(5b)} ∈ (0,1] (depends on r only).

**Lemma 6.** If λ ≥ 7/η and χ_0 ≤ ηρ_0, then for all j ≤ m: ρ_j ≤ σ_j ≤ 2ρ_j, 0 ≤ χ_j ≤ ηρ_j, Λ_j ≥ b(1−b)ρ_j²; and |χ_j²−χ_{j−1}²| ≤ 50ρ_{j−1}² for 1 ≤ j ≤ m.

*Proof.* Induction on the first two statements; j = 0 is clear (σ_0 = ρ_0). Let them hold for j−1. As bη ≤ 1−b, κ_j ≥ 0 by (5), and κ_j ≤ σ_{j−1} ≤ 2ρ_{j−1} = 2ρ_j/λ ≤ ρ_j; so ρ_j ≤ σ_j ≤ 2ρ_j. By (5), χ_j = (2bσ_{j−1}+(1+2b)χ_{j−1})/r, hence 0 ≤ χ_j ≤ 2σ_{j−1}+3χ_{j−1} ≤ 7ρ_{j−1} = 7ρ_j/λ ≤ ηρ_j. Further Λ_j ≥ σ_j²(2b(1−b)−4b²η−b²η²) ≥ σ_j²(2b(1−b)−5b²η) ≥ b(1−b)σ_j². Finally |χ_j²−χ_{j−1}²| ≤ 49ρ_{j−1}²+ρ_{j−1}². ∎

**Lemma 7.** For 1 ≤ j ≤ m and θ > 0
|𝐄[rS_{j−1}:T_{j−1}+(bp_j+ω_j)·p_j]| ≤ θG_{j−1}+C_θΣ_{i=j}^m G_i, C_θ := r²b²m/(4θ)+b(m+1).

*Proof.* |T_{j−1}| ≤ bΣ_{i≥j}|S_i| and |bp_j+ω_j| ≤ bΣ_{i≥j}|p_i|, since e_i ≤ 1. By Cauchy–Schwarz the first term is at most Σ_{i=j}^m rb(G_{j−1}G_i)^{1/2} ≤ Σ_{i=j}^m(θG_{j−1}/m+r²b²mG_i/(4θ)), the second at most bΣ_{i≥j}(G_jG_i)^{1/2} ≤ b(m+1)Σ_{i≥j}G_i. ∎

**Proposition 8.** There is λ_0 = λ_0(r,m) such that for λ ≥ λ_0 and χ_0 ≤ ηρ_0
V'' ≥ ¼b(1−b)Σ_{j=0}^m ρ_j²G_j+r^{m+1}𝐄Δ_0. (8)

*Proof.* In (7) use Lemma 6 and Lemma 7 with θ = b(1−b)/100. The coefficient of G_{j−1} (1 ≤ j ≤ m) coming from Λ_{j−1} and from θ is at least r^{m+1−j}(b(1−b)−50θ)ρ_{j−1}² ≥ ½b(1−b)ρ_{j−1}², that of G_m is at least b(1−b)ρ_m². The remaining negative terms are Σ_{j=1}^m r^{m+1−j}50ρ_{j−1}²C_θΣ_{i≥j}G_i; the coefficient of G_i (i ≥ 1) is at most 50·2^{m+1}C_θΣ_{j=1}^iρ_{j−1}² ≤ 50·2^{m+1}mC_θρ_i²/λ². So (8) holds if λ ≥ 7/η and λ² ≥ 200·2^{m+1}mC_θ/(b(1−b)). ∎

**Theorem (Q2).** Let 1 < r < 2, m ≥ 0, λ ≥ λ_0(r,m) from Proposition 8 (an explicit number depending only on r and m). Then s ↦ log∫K_m^r dγ is convex on (0,∞) for all ρ_0 > 0, n and g_0 as in Statement Q2.

*Proof.* Take g(s,·) = g_0 and R_j(s) = ρ_js. The function g_0 belongs to 𝒫 (it has polynomial growth because its gradient has) and g_0 ≥ const > 0. We are in Case I: κ_0 = χ_0 = 0 and ũ_0(s,R,x) = log P_Rg_0(x) does not depend on s, so Δ_0 = ∂_s²ũ_0 = 0, and χ_0 ≤ ηρ_0 holds. By (8) V'' ≥ 0. ∎

## 5. Case II: g(s,·) = |F_s|², F_s = (P_sf, ε)

Let f be a polynomial with values in a finite-dimensional real Hilbert space H, ε > 0, F = F_s := (P_sf, ε) with values in H⊕ℝ. Then ∂_sF = 𝖫F, g = |F|² = |P_sf|²+ε² ∈ 𝒫, g ≥ ε². Notation: ⟨∇F,∇F⟩ is the n×n matrix with entries ⟨∂_iF,∂_jF⟩ (nonnegative, trace |∇F|²), ⟨F,∇²F⟩ has entries ⟨F,∂_i∂_jF⟩; F, g etc. are evaluated at x_{−1}. Put
𝓔 := 𝐄[|∇F|²/g] = ∫W_{−1}|∇F|²dγ. Recall κ_0 = 0, χ_0 = 1, ξ_0 = −(bp_0+ω_0), e_0ξ_0 = −ω_{−1}.

**Lemma 9.** 𝐄Δ_0 ≥ 4𝐄[T_{−1}:⟨∇F,∇F⟩/g]−𝐄[(bS_0+T_0):(S_0+p_0⊗p_0)]−𝐄[(bp_0+ω_0)·p_0].

*Proof.* Write W = W_{−1}, ω = ω_{−1}, T = T_{−1}, QF := 𝖫F+ω·∇F, 𝒜 = ∂_s+ω·∇ (ω constant). As in Lemma 3 with κ = 0, D_{0,ξ_0}P_R = P_R𝒜, so Δ_0 = E_0[𝒜²g/g]−(E_0[𝒜g/g])². Here 𝒜F = QF, 𝒜g = 2⟨F,QF⟩, 𝒜²g = 2|QF|²+2⟨F,𝒜²F⟩ and 𝒜²F = 𝖫²F+2ω·∇𝖫F+(ω⊗ω):∇²F. By Lemma 1 (j = −1), 𝐄[|QF|²/g] = A_2−∫W𝐄[T|x_{−1}]:⟨∇F,∇F⟩dγ and 𝐄[⟨F,𝒜²F⟩/g] = A_1−∫W𝐄[T|x_{−1}]:⟨F,∇²F⟩dγ with
A_2 = ∫(W|𝖫F|²+2⟨𝖫F,∇W·∇F⟩+∇²W:⟨∇F,∇F⟩)dγ, A_1 = ∫⟨F,W𝖫²F+2∇W·∇𝖫F+∇²W:∇²F⟩dγ.
*Claim:* A_1 = A_2−½∫∇g·∇W dγ. Integrating by parts,
∫⟨F,W𝖫²F+2∇W·∇𝖫F⟩ = ∫⟨𝖫(WF)−2F𝖫W−2∇W·∇F,𝖫F⟩ = ∫W|𝖫F|²−∫𝖫W⟨F,𝖫F⟩, and ⟨F,𝖫F⟩ = ½𝖫g−|∇F|²; since Σ_i(∂_i−x_i)∂_i∂_jW = 𝖫∂_jW = ∂_j𝖫W+∂_jW,
∫∇²W:⟨F,∇²F⟩ = −½∫∇g·∇𝖫W−½∫∇g·∇W−∫∇²W:⟨∇F,∇F⟩.
As −½∫𝖫W𝖫g = ½∫∇𝖫W·∇g, we get A_1 = ∫W|𝖫F|²+∫𝖫W|∇F|²−½∫∇g·∇W−∫∇²W:⟨∇F,∇F⟩. On the other hand 2∫⟨𝖫F,∇W·∇F⟩ = −2∫∇²W:⟨∇F,∇F⟩−∫∇W·∇|∇F|² = −2∫∇²W:⟨∇F,∇F⟩+∫𝖫W|∇F|², so A_2 = ∫W|𝖫F|²+∫𝖫W|∇F|²−∫∇²W:⟨∇F,∇F⟩. This proves the claim. Therefore
𝐄[𝒜²g/g] = 4𝐄[|QF|²/g]+2𝐄[T:(⟨∇F,∇F⟩−⟨F,∇²F⟩)/g]−∫∇g·∇W dγ. (9)
By Cauchy–Schwarz (E_0[𝒜g/g])² = 4(E_0[⟨F,QF⟩/g])² ≤ 4E_0[|QF|²/g]. Next 2⟨F,∇²F⟩ = ∇²g−2⟨∇F,∇F⟩, and T = e_0²(bS_0+T_0) depends only on (x_0,…,x_m), while e_0²E_0[∇²g/g] = ∇²K_0/K_0 = S_0+p_0⊗p_0; so 𝐄[T:∇²g/g] = 𝐄[(bS_0+T_0):(S_0+p_0⊗p_0)]. Finally ∫∇g·∇W dγ = 𝐄[ω·∇g/g] = 𝐄[(bp_0+ω_0)·p_0], because e_0E_0[∇g/g] = p_0. Insert this in (9). ∎

**Lemma 10.** (i) ∇²u_i ≥ −I/(2R_i) (when R_i > 0). (ii) If λ ≥ 2 then T_{−1} ≥ −(b/R_0)I whenever R_i = λ^iR_0.

*Proof.* By Mehler's formula, with e = e^{−R}, P_Rh(x) = (1−e²)^{−n/2}exp(−e²|x|²/(2(1−e²)))∫h(y)exp(−e²|y|²/(2(1−e²)))exp(ex·y/(1−e²))dγ(y). For h > 0 the integral is log-convex in x (Hölder), so ∇²log P_Rh ≥ −(e²/(1−e²))I = −I/(e^{2R}−1) ≥ −I/(2R). (ii) T_{−1} = bΣ_{i=0}^m(e_0⋯e_i)²S_i ≥ −bΣ_iλ^{−i}/(2R_0)I ≥ −(b/R_0)I. ∎

**Lemma 11.** There is C_1 = C_1(r,m) with 𝐄[(bS_0+T_0)(p_0,p_0)] ≤ C_1Σ_{j=0}^mG_j.

*Proof.* Put Y_i = 𝐄[(bS_i+T_i)(p_i,p_i)], Q_i = 𝐄[T_i(p_i,p_i)] (Q_m = 0). We show Y_i ≤ C(r,m)Σ_{j≥i}G_j by downward induction.
*Step A:* 𝐄[(rS_i+T_i)(p_i,p_i)] ≤ G_i. Let Φ = log W_i+ru_i, so that x_i has density e^Φ, and 𝖫_Φ = 𝖫+∇Φ·∇. Bochner's formula and integration by parts give for u = u_i
0 ≤ ∫(𝖫_Φu)²e^Φdγ = ∫(|∇²u|²+|∇u|²−∇²Φ(∇u,∇u))e^Φdγ.
By Lemma 1, ∇²log W_i = ∇²W_i/W_i−(∇W_i/W_i)^{⊗2} = 𝐄[T_i|x_i]+(𝐄[ω_i⊗ω_i|x_i]−𝐄[ω_i|x_i]^{⊗2}) ≥ 𝐄[T_i|x_i]. Hence 𝐄[(rS_i+T_i)(p_i,p_i)] ≤ 𝐄[∇²Φ(p_i,p_i)] ≤ G_i.
*Step B:* since 1−b/r = 1/r, Y_i = (b/r)𝐄[(rS_i+T_i)(p_i,p_i)]+Q_i/r ≤ (b/r)G_i+Q_i/r. For i = m this is the claim.
*Step C:* let i < m. T_i = e_{i+1}²(bS_{i+1}+T_{i+1}) depends only on (x_{i+1},…,x_m), and (I5) gives e_{i+1}²E_{i+1}[p_i⊗p_i] = r^{−2}(S_{i+1}+p_{i+1}⊗p_{i+1})−r^{−1}e_{i+1}²E_{i+1}[S_i]. So
Q_i = r^{−2}Y_{i+1}+r^{−2}𝐄[(bS_{i+1}+T_{i+1}):S_{i+1}]−r^{−1}e_{i+1}²𝐄[(bS_{i+1}+T_{i+1}):S_i].
As |bS_{i+1}+T_{i+1}| ≤ bΣ_{j>i}|S_j|, the last two terms are at most 2b(m+1)Σ_{j≥i}G_j in absolute value. With the induction hypothesis for Y_{i+1} and Step B the claim for i follows. ∎

**Lemma 12.** V' ≤ −2r^{m+1}𝓔. In particular V' ≤ 0.

*Proof.* From K_j = P_{R_j}(K_{j−1}^r): ∂_su_j(x_j) = rE_j[∂_su_{j−1}(x_{j−1})]+ρ_j𝖫K_j/K_j, and ∂_su_0(x_0) = E_0[∂_sg/g]+ρ_0𝖫K_0/K_0. Since V' = r𝐄[∂_su_m], V' = Σ_{j=0}^mr^{m+1−j}ρ_j𝐄[𝖫K_j/K_j]+r^{m+1}𝐄[∂_sg/g].
By (I1), 𝐄[𝖫K_j/K_j] = 𝐄[𝖫u_j+|p_j|²] = −𝐄[(bp_j+ω_j)·p_j]. This is ≤ 0: iterating (I5), E[r^{i−j}e_{j+1}⋯e_ip_j | x_i,…,x_m] = p_i for i > j, so 𝐄[ω_j·p_j] = bΣ_{i>j}r^{−(i−j)}𝐄|p_i|² ≥ 0. Finally ∂_sg = 2⟨F,𝖫F⟩ = 𝖫g−2|∇F|² and
𝐄[∂_sg/g] = ∫W_{−1}(𝖫g−2|∇F|²)dγ = ∫W_0K_0^bP_{R_0}𝖫g dγ−2𝓔 = 𝐄[𝖫K_0/K_0]−2𝓔 ≤ −2𝓔. ∎

**Proposition 13.** Let λ = λ_0(r,m) ≥ 7 from Proposition 8. There is A_0 = A_0(r,m) ≥ 1 such that the following holds in Case II if ρ_0 ≥ A_0, ρ_j = λ^jρ_0 and R_j(s) = ρ_j(s+s_0) with s_0 > 0, s ≥ 0:
V''(s) ≥ −(2b/R_0(s))|V'(s)|. (10)

*Proof.* Let ρ_0 ≥ 1/η; then χ_0 = 1 ≤ ηρ_0 and (8) applies. As ⟨∇F,∇F⟩ is nonnegative with trace |∇F|², Lemma 10 gives 4𝐄[T_{−1}:⟨∇F,∇F⟩/g] ≥ −(4b/R_0)𝓔. As in Lemma 7, |𝐄[(bS_0+T_0):S_0]+𝐄[(bp_0+ω_0)·p_0]| ≤ 2b(m+1)Σ_jG_j. With Lemma 11 and Lemma 9,
𝐄Δ_0 ≥ −(4b/R_0)𝓔−C_2Σ_{j=0}^mG_j, C_2 = C_1+2b(m+1).
Insert this in (8). If also ρ_0² ≥ 4r^{m+1}C_2/(b(1−b)), then (since ρ_j ≥ ρ_0) all G_j-terms together are ≥ 0 and V'' ≥ −r^{m+1}(4b/R_0)𝓔. By Lemma 12, 2r^{m+1}𝓔 ≤ |V'|. ∎

## 6. Proof of Q1(a)

For p = 2 the estimate ‖P_tf‖_2 ≤ e^{−dt}‖f‖_2 is Parseval. Let p > 2 and fix, depending on p only: m ≥ 0 the smallest integer with r := (p/2)^{1/(m+1)} < 2 (so 1 < r < 2 and 2r^{m+1} = p); λ, A_0 from Proposition 13; τ := 1+½log⁺(p−1); C_* := exp((2b/A_0)(1+log(1+τ))) ≥ 1; Λ := 1+λ+…+λ^m.

A function f ∈ T_d takes values in a finite-dimensional subspace H; if the Hilbert space is complex, use the real inner product Re⟨·,·⟩. We use Nelson's theorem (E. Nelson, The free Markoff field, J. Funct. Anal. 12 (1973), 211–227): ‖P_sh‖_q ≤ ‖h‖_{q_0} for 1 < q_0 ≤ q < ∞ and e^{2s} ≥ (q−1)/(q_0−1). It holds for H-valued h because |P_sh| ≤ P_s|h|.

**Proposition 14.** Let f ∈ T_d, 0 < t_0 ≤ 1 and T := t_0+2ΛA_0t_0log(e/t_0). Then ‖P_Tf‖_p ≤ exp(−c'd t_0)‖f‖_p, c' := 1/(4C_*τ).

*Proof.* Let f ≠ 0, ε > 0, F_s = (P_sf,ε), ρ_0 := A_0log(e/t_0) ≥ A_0, R_j(s) = λ^jρ_0(s+t_0), and V = V_ε the function of Case II on [0,τ].
*Upper bound.* P_R is a contraction in every L^q(γ), and (P_Rh)^q ≤ P_Rh^q for q ≥ 1, h ≥ 0. So ∫K_m^rdγ ≤ ∫K_{m−1}^{r²}dγ ≤ … ≤ ∫K_0^{r^{m+1}}dγ ≤ ∫g^{p/2}dγ, i.e.
V(s) ≤ log∫(|P_sf|²+ε²)^{p/2}dγ for 0 ≤ s ≤ τ. (11)
*Lower bound.* By Jensen's inequality K_j ≥ (P_{R_0+…+R_j}g)^{r^j} (induction), so with R_Σ(s) = Σ_jR_j(s) = Λρ_0(s+t_0) and P_R|P_sf|² ≥ |P_{R+s}f|²,
V(s) ≥ log∫|P_{s+R_Σ(s)}f|^pdγ. (12)
At s = t_0: t_0+R_Σ(t_0) = t_0+2Λρ_0t_0 = T.

*Almost monotonicity of the slope.* Let y := −V' ≥ 0 on [0,τ] (Lemma 12). By (10), y' ≤ (2b/R_0(s))y, and
∫_0^τ 2b ds/R_0(s) = (2b/ρ_0)log((τ+t_0)/t_0) ≤ (2b/(A_0log(e/t_0)))(log(1/t_0)+log(1+τ)) ≤ log C_*.
Hence y(s) ≤ C_*y(s') for 0 ≤ s' ≤ s ≤ τ. Averaging over s' ∈ [0,t_0] gives y(s) ≤ (C_*/t_0)∫_0^{t_0}y for s ∈ [t_0,τ], so
V(0)−V(τ) = ∫_0^τy ≤ (1+C_*τ/t_0)∫_0^{t_0}y ≤ (2C_*τ/t_0)(V(0)−V(t_0)). (13)
*Conclusion.* Put M_ε = log∫(|f|²+ε²)^{p/2}dγ, M = log‖f‖_p^p. By Nelson's theorem and f ∈ T_d, ‖P_τf‖_p ≤ ‖P_1f‖_2 ≤ e^{−d}‖f‖_2 ≤ e^{−d}‖f‖_p, so by (11) V_ε(τ) ≤ M−pd+o(1) as ε → 0.
If V_ε(0) ≤ M_ε−pd/2, then V_ε(t_0) ≤ V_ε(0) ≤ M_ε−pd/2 because V' ≤ 0. Otherwise V_ε(0)−V_ε(τ) ≥ M_ε−pd/2−M+pd−o(1) ≥ pd/2−o(1), and (13) and (11) at s = 0 give
V_ε(t_0) ≤ V_ε(0)−t_0(pd/2−o(1))/(2C_*τ) ≤ M_ε−t_0(pd/2−o(1))/(2C_*τ).
As t_0 ≤ 1 ≤ 2C_*τ, the last bound holds in both cases. By (12) and ε → 0, p log‖P_Tf‖_p ≤ M−pdt_0/(4C_*τ). ∎

**Theorem (Q1(a)).** For p ≥ 2 there is c_p > 0 with ‖P_tf‖_p ≤ exp(−c_pdt/log(e/t))‖f‖_p for 0 < t ≤ 1 and ‖P_tf‖_p ≤ exp(−c_pdt)‖f‖_p for t ≥ 1, for all n, d ≥ 1, f ∈ T_d.

*Proof.* Let p > 2, B := 1+2ΛA_0 ≥ 1, so T ≤ Bt_0log(e/t_0) in Proposition 14. Put B' := 16B² and, for 0 < t ≤ 1, X := log(e/t) ≥ 1, t_0 := t/(B'X) ∈ (0,1]. Then log(e/t_0) = X+log X+log B' ≤ (2+log B')X and
T ≤ Bt_0(2+log B')X = tB(2+log(16B²))/(16B²) ≤ t, since 2+log 16+2log B ≤ 5+2B ≤ 16B.
So ‖P_tf‖_p ≤ ‖P_Tf‖_p ≤ exp(−(c'/B')dt/log(e/t))‖f‖_p. For t ≥ 1 write P_t = P_{t−⌊t⌋}P_1^{⌊t⌋}; T_d is invariant under P_1, ‖P_1h‖_p ≤ e^{−(c'/B')d}‖h‖_p on T_d and ⌊t⌋ ≥ t/2, so ‖P_tf‖_p ≤ exp(−(c'/(2B'))dt)‖f‖_p. Take c_p = c'/(2B'). For p = 2, c_2 = 1. ∎

## 7. Proof of Q1(b) and Q1(c)

Let p ≥ 2, f ∈ T_d, κ_p := max(1,(log 2)/c_p) with c_p from Q1(a), and t := κ_p log(ed)/d. Then
‖P_tf‖_p ≤ ½‖f‖_p. (14)
Indeed, if t ≤ 1 then log(e/t) = log(ed/(κ_p log(ed))) ≤ log(ed), so c_pdt/log(e/t) ≥ c_pκ_p ≥ log 2; if t > 1 then c_pdt = c_pκ_plog(ed) ≥ log 2.

**(b)** By (14), ½‖f‖_p ≤ ‖f−P_tf‖_p = ‖∫_0^tP_sNf ds‖_p ≤ t‖Nf‖_p, i.e. ‖Nf‖_p ≥ (1/(2κ_p))(d/log(ed))‖f‖_p. ∎

**(c)** Let p > 2, D(f) := Re∫|f|^{p−2}⟨f,Nf⟩dγ, φ(a) := |a|^{p−2}a, ψ(a) := |a|^{p/2−1}a for a in the (real) Hilbert space H.

*Step 1:* ⟨φ(a)−φ(a'),a−a'⟩ ≤ 2|ψ(a)−ψ(a')|². With α = |a|, β = |a'|, ⟨a,a'⟩ = zαβ, |z| ≤ 1, the left side is α^p+β^p−z(α^{p−1}β+αβ^{p−1}) and |ψ(a)−ψ(a')|² = α^p+β^p−2z(αβ)^{p/2}. If z ≥ 0 use α^{p−1}β+αβ^{p−1} ≥ 2(αβ)^{p/2}. If z < 0, the left side is at most 2(α^p+β^p) because (α^{p−1}−β^{p−1})(α−β) ≥ 0, and |ψ(a)−ψ(a')|² ≥ α^p+β^p.

*Step 2:* let G := ψ(f); it is C¹ (p > 2), G and ∇G have polynomial growth, and |∂_iG| ≤ (p/2)|f|^{p/2−1}|∂_if|. By the symmetry of p_t(x,dy)γ(dx), Step 1 and the spectral theorem (1−e^{−tk} ≤ tk),
∫⟨φ(f),f−P_tf⟩dγ = ½∬⟨φ(f(x))−φ(f(y)),f(x)−f(y)⟩p_t(x,dy)γ(dx) ≤ ∬|G(x)−G(y)|²p_t(x,dy)γ(dx)
= 2∫⟨G,G−P_tG⟩dγ ≤ 2t∫|∇G|²dγ ≤ (p²t/2)∫|f|^{p−2}|∇f|²dγ.

*Step 3:* integrating by parts (φ(f) is C¹),
D(f) = Σ_i∫⟨∂_iφ(f),∂_if⟩dγ = ∫(|f|^{p−2}|∇f|²+(p−2)|f|^{p−4}Σ_i⟨f,∂_if⟩²)dγ ≥ ∫|f|^{p−2}|∇f|²dγ
(the second integrand is read as 0 where f = 0).

*Step 4:* by Hölder and (14), ∫⟨φ(f),f−P_tf⟩dγ ≥ ‖f‖_p^p−‖f‖_p^{p−1}‖P_tf‖_p ≥ ½‖f‖_p^p. Hence ½‖f‖_p^p ≤ (p²t/2)D(f), i.e.
D(f) ≥ (1/(p²κ_p))(d/log(ed))‖f‖_p^p. ∎

With c_p replaced by min(c_p, 1/(2κ_p), 1/(p²κ_p)) all three parts of Q1 hold with one constant.

## 8. Statement Q3: proof

Conventions. P_R = e^{R𝖫}, E[f𝖫g] = E[g𝖫f] (symmetry), all functions live on a finite set, K > 0 (true for R ≥ 0 because h_s > 0). E_Π[φ] = E[Πφ]. Put G = P_R(∂_sh_s)/K and σ = ρ+κ. The total derivative d/ds of a function of (s,R), R = R_0+ρs, is ∂_s+ρ∂_R = D_κ+σ∂_R.

**Step 1 (three identities).** From ∂_RK = 𝖫K, ∂_sK = KG:
∂_R log K = A, ∂_s log K = G, ∂_R² log K = 𝖫²K/K−A², ∂_s∂_R log K = 𝖫(KG)/K−AG.
By symmetry and ΠK^{-1} = K^c/F:

(i) E_Π[M] = (E[K^c𝖫K]−E[K𝖫(K^c)])/F = 0;

(ii) E_Π[∂_R² log K] = E[𝖫(K^c)𝖫K]/F−E_Π[A²] = E_Π[A_cA−A²] = −E_Π[AM];

(iii) E_Π[∂_s∂_R log K] = E[𝖫(K^c)KG]/F−E_Π[AG] = E_Π[A_cG−AG] = −E_Π[GM].

**Step 2 (first form).** F = E e^{(1+c)log K}, hence (log F)' = (1+c)E_Π[(log K)'] and
(log F)'' = Var_Π((1+c)(log K)')+(1+c)E_Π[(log K)''].
Here (1+c)(log K)' = (1+c)(G+ρA) = ζ+ρ((1+c)A−Y) = ζ+ρM = (ζ−κM)+σM, and
(log K)'' = (D_κ+σ∂_R)² log K = D_κ² log K+2σ(∂_s∂_R−κ∂_R²) log K+σ²∂_R² log K.

**Step 3 (collecting).** By (i), Var_Π(ζ−κM+σM) = Var_Π(ζ−κM)+2σE_Π[(ζ−κM)M]+σ²E_Π[M²]. By (ii),(iii) the terms with the factor 2σ are
2σE_Π[M(ζ−κM)]+2σ(1+c)E_Π[−GM+κAM] = 2σE_Π[M(ρY−κM+κ(1+c)A)] = 2σE_Π[M(ρY+κY)] = 2σ²E_Π[MY],
since −M+(1+c)A = cA+A_c = Y; and the terms with the factor σ² are
σ²E_Π[M²]−(1+c)σ²E_Π[AM] = σ²E_Π[M(M−(1+c)A)] = −σ²E_Π[MY].
The sum is σ²E_Π[MY], which is the claim. ∎

(Nothing about the signs of c, ρ, κ was used; for c = 0 read K^c = 1, A_c = 0.) The same computation holds verbatim for P_t on Gauss space for families h_s for which the differentiations under the integral and the symmetry relations used in (i)–(iii) are justified.

## 9. Remarks

**Order and dependence of the constants.** p → m = min{m ≥ 0: (p/2)^{1/(m+1)} < 2} and r = (p/2)^{1/(m+1)}, b = r−1 → η(r) → θ = b(1−b)/100, C_θ(r,m) → λ = λ_0(r,m) → C_1(r,m), C_2(r,m) → A_0(r,m) → τ(p), C_*(p), Λ → c' → B, B' → c_p → κ_p. None of them depends on n, d, f, t_0, ε or the dimension of the Hilbert space. The number ρ_0 = A_0log(e/t_0) depends on t_0; this is the only source of the logarithm.

**Where the logarithm comes from.** The only term in V'' that is not absorbed is −(C/R_0)𝓔; it stems from the lower bound T_{−1} ≥ −(b/R_0)I for the Hessians of log K_j. The factor log(e/t_0) in R_0(s) = A_0log(e/t_0)(s+t_0) makes ∫_0^τds/R_0(s) bounded.

**Numerical test of the algebra (not used in the proofs).** The exact form of (7) (all conditional variances and the exact value (9) of 𝐄Δ_0 kept) was compared with a finite-difference value of V''. Dimension 1, m = 2, r = 1.6, arbitrary slopes, Gauss–Hermite quadrature: in Case II 426.254999 against 426.254992 (step 10^{−3}; the difference scales as the fourth power of the step), in Case I 398.10581 against 398.10573 (step 2·10^{−3}). Dimension 2, m = 1, r = 1.55: 74.99454 against 74.99447 (Case II), 49.54254 against 49.54252 (Case I).

**Literature used.** Mehler's formula, Bochner's formula, Nelson's hypercontractivity theorem (quoted in Section 6), the L² spectral decomposition of N. Nothing else is quoted.

**What was not checked.** Novelty and the relation to the literature on heat smoothing were not examined (not part of this task). Q1 is proved for the Gauss space only, as stated.
