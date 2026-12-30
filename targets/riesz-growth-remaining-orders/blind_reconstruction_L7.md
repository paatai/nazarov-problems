Curated by Paata Ivanisvili

# N055, L7 (growth on flat scales) for non-integer s > 5 in all dimensions: blind reconstruction

Started: 30 December 2026, 07:21 AM PT. Statement: L7 of EX/blind_inputs/n055_H5_level2.md. Not opened: EX/integration/n055*, EX/merge/*, constructor texts, other blind reports. The statements in n055_H3_level2.md and n055_H4_level2.md were read.

**Verdict: L7 is PROVED (level 2), for every non-integer s > 5, d > s+1, all ε, ε_4 > 0 and al ∈ (0,1).** No condition on (s,d) is needed.

| Step | Content | Verdict |
|---|---|---|
| 1 | if L7 fails, there is a non-zero zero-field limit ν on ℝ^k with growth ρ^{s-al} | PROVED (with L2) |
| 2 | no planar blow-ups of ν (Lemma 2.1, from S4-thin) | PROVED |
| 3 | lower bound for the cubic form, uniform across the critical exponent κ = -2g | PROVED |
| 4 | upper bound and induction: h_κ(χ_ρν) <= Cρ^{s-κ-3al} for all κ < 2(k-s) | PROVED |
| 5 | published Liouville theorem on ℝ^k: ν = 0, a contradiction | PROVED |

## 1. Reduction to a Liouville statement

**Conventions.** s > 5, s ∉ ℤ, s < d-1; m = ⌊s⌋, k = m+1, g = s-m ∈ (0,1). ℛ, θ, E_μ, D_T, FF, "ε-flat", "T-flat for (c_0,C_0)", "zero field", D_p(R) as in the level 2 list; here T is only a scale, μ is fixed. For κ ∈ (-2,2) and a measure ω on ℝ^k, h_κ(ω) = ∬_0^∞(r^{-s}ω(B(x,r)))²r^{-κ}(dr/r)dω(x). *Used:* S4-thin and L2 (as in `n055_S4thin_blind_reconstruction_1.md`), and the published papers [CI] = `reflectionless-cubic-identity`, [SO] = `reflectionless-growth-all-radii`. No condition on (s,d) is used; the positivity is needed only in ℝ^{k+1}.

**Proposition 1.** *Suppose that L7 fails for some ε, ε_4 > 0, al ∈ (0,1). Then there are T_j → ∞, ν_j ∈ ℛ and a measure ν ≠ 0 on a k-dimensional subspace ≅ ℝ^k with ν_j → ν weakly (after rotations) and constants c_0 ∈ (0,1), C_0, A' such that:*
(1.1) ν_j is T_j-flat for (c_0,C_0), 0 ∈ supp ν_j; for some I_j → ∞, ν_j(B(0,2^i)) <= A'2^{i(s-al)}, E_{ν_j}(B(0,2^i)) <= A'2^{i(s+1-2al)} (0 <= i <= I_j), and ∫_{|y|>=2^{I_j}}|y|^{-s-1}dν_j → 0. *In particular L2 applies to (ν_j) and ν.*

*Proof.* For a sequence T → ∞, FF(h) > T^{ε_4}FF(t')(t'/h)^{al}. Choose r_T ∈ [h,t'] with FF(r)r^{al} <= 2FF(r_T)r_T^{al} for all r ∈ [h,t']. Then with J = t'/r_T
(1.2) FF(r_T) >= ½T^{ε_4}J^{al}FF(t'), FF(ρr_T) <= 2ρ^{-al}FF(r_T) for 1 <= ρ <= J.
From the definition FF(r) <= C(t'/r)^{s+1}FF(t') for r <= t'; so CJ^{s+1} >= ½T^{ε_4}, and J → ∞. Put ν_T(F) = μ(r_TF)/(r_T^sFF(r_T)) ∈ ℛ.
*Growth.* For 1 <= ρ <= J: ν_T(B(0,ρ)) = ρ^sθ_μ(0,ρr_T)/FF(r_T) <= 2ρ^{s-al}, and E_{ν_T}(B(0,ρ)) = ρ^{s+1}·(ρr_T)^{-s-1}E_μ(B(0,ρr_T))/FF(r_T)² <= 4ρ^{s+1-2al}. Let 2^I be the largest power of 2 that is <= J.
*Tail.* ∫_{|y|>=2^I}|y|^{-s-1}dν_T <= (r_T/FF(r_T)){∫_{t'/2<=|x|<T/8}|x|^{-s-1}dμ+a} <= CJ^{-1}(D_T(t')+at')/FF(r_T) <= CJ^{-1}FF(t')/FF(r_T) → 0.
*Flatness.* FF(r_T) >= (r_T/T)θ_μ(0,T/2) >= cT^{-s-1} with c = c(μ) > 0, as r_T >= h >= 1. So θ of ν_T is <= 1/FF(r_T) <= T^{s+2}. The scale r_T is ε-flat over L, dim L <= k; enlarge L to dimension k. So |y_N-b| <= T^{-ε} for y ∈ supp ν_T, |y| <= T^{ε/4}, and (1.1) holds with c_0 = min(ε,½), C_0 = s+2.
*ν ≠ 0.* By L2 a subsequence converges to a measure ν on a k-dimensional subspace, and the energies converge. Divide the definition of FF(r_T) by FF(r_T):
 1 = Σ_{2^ir_T<=T/4}2^{-i}2^{-is}ν_T(B(0,2^i))+(terms from T/2 and a)+E_{ν_T}(B(0,1))^{1/2}.
The terms with 2^i <= J are <= 2·2^{-i}; those with 2^i > J, the term with θ(0,T/2) and ar_T/FF(r_T) are together <= CJ^{-1}FF(t')/FF(r_T) → 0. If ν were 0, every ν_T(B(0,2^i)) and E_{ν_T}(B(0,1)) would tend to 0, a contradiction. ∎

**The family 𝓕.** For ρ >= 1 let ν^ρ(F) = ρ^{al-s}ν(ρF), 𝓕 = {ν^ρ : ρ >= 1}. *C denotes constants that may depend on ν, s, k, al, but not on ρ, nor on κ.* By L2 and scaling, for ν' ∈ 𝓕, R >= 1:
(F1) ν'(B(0,R)) <= CR^{s-al}; zero field. (F2) θ_{ν'}(p,r) <= CD_p(R)(R/r)^{1-β}, E_{ν'}(B(p,R)) <= CD_p(R)²R^{s+1} for 0 < r <= R, D_p formed with ν'; so θ_{ν'}(p,r) <= C_R/r for |p| <= R, r <= 1. (F3) ∬_{B(0,R)²,|x-y|≤r}|x-y|^{1-s}dν'dν' <= C_Rr^z, 0 < r <= 1, with some z ∈ (0,1).

**Proposition 2 (what is to be shown).** *For every κ_1 < 2(k-s): sup{h_{κ_1}(χ_Rν') : ν' ∈ 𝓕} < ∞ for every R >= 1.* Section 5 derives L7 from it.

## 2. No planar blow-ups

**Cut-off and exponents.** χ_0 radial Lipschitz, 0 <= χ_0 <= 1, χ_0 = 1 on B(0,1), supp χ_0 ⊂ B(0,2). δ := 1/(4(s+1)), M := an integer >= (m+2)/δ, χ := χ_0^M. For ν' ∈ 𝓕 put ω = χν'. For κ ∈ (-2,2): σ = s+κ/2, D_r(x) = r^{-σ}ω(B(x,r)), so θ_ω(x,r)²r^{-κ} = D_r(x)². The critical exponent is κ = -2g, where σ = m. For the square functions S^{i,σ}_t see [CI, Section 6.2].

**Trivial pairs** (for |κ+2g| <= ¼ only). Let 0 < r_* <= 1. A pair (x,r), x ∈ supp ω, is trivial if r >= r_*, or χ_0(x) < r^δ, or ω(B(x,r)) < r^{m+1/2}. *The integral of D_r(x)² over the trivial pairs with respect to dω(x)dr/r is <= C(r_*).* Indeed |σ-m| <= 1/8; for r >= r_* use D_r <= Cr^{-σ}; if χ_0(x) < r^δ, r <= 1, then χ <= (Cr^δ)^M on B(x,r) and D_r <= Cr^{δM-σ} <= Cr; in the third case D_r <= r^{3/8}.

**Lemma 2.1.** *Let A_0 >= 1. There are N ∈ ℕ and η_0, r_*, δ_1 ∈ (0,¼) such that for all ν' ∈ 𝓕, |κ+2g| <= δ_1 and all pairs (x,r) that are not trivial and for which λ := ω(x+r·)/ω(B(x,r)) satisfies*
(2.1) λ(B(0,t)) <= A_0t^{σ+1/4} for t >= 1; there is a Borel set G ⊂ B(0,1), λ(G) >= ½, with λ(B(y,t)) <= A_0t^{σ-1/4} for y ∈ G, 1/N <= t <= 1,
*we have* (2.2) Σ_{i<=N}∫_{B(0,N)}∫_{1/N}^N|S^{i,σ}_tλ(y)|²(dt/t)dλ(y) >= η_0.

*Proof.* Otherwise there are, for n = 1,2,…, ν'_n = ν^{ρ_n}, κ_n → -2g, pairs (x_n,r_n) with r_n → 0, not trivial, and λ_n with (2.1) for N = n and with the sum (2.2) for N = n less than 1/n. As in [CI, Lemma `lem:compact`], a subsequence converges weakly to some λ, λ(closed B(0,1)) >= 1, all S^{i,m}_tλ vanish on supp λ, and by [CI, Lemma `lem:rigid`] λ is a point mass or λ = c𝓗^m|_P, c > 0, P an affine m-plane in ℝ^k. A point mass is excluded by (2.1) for G, as there (σ_n-¼ >= m-3/8 > 0). *So λ = c𝓗^m|_P.* We show that this contradicts S4-thin.

**(i) Remove the cut-off.** Let w_n = χ(x_n)/ω_n(B(x_n,r_n)) <= r_n^{-m-1/2} and λ'_n := w_nν'_n(x_n+r_n·). For fixed R, |χ_0(x_n+r_ny)/χ_0(x_n)-1| <= CRr_n^{1-δ} → 0 on B(0,R). So λ'_n → c𝓗^m|_P weakly, too.

**(ii) Tails.** *∫_{|y|>=1}|y|^{-s-1}dλ'_n <= C.* Let t_n = c_1r_n^δ with a small c_1, so that χ_0 >= ½χ_0(x_n) on B(x_n,t_n). Then λ'_n <= 2^Mλ_n on B(0,t_n/r_n), and by (2.1) this part of the integral is <= CΣ_{i>=0}2^{i(σ_n+1/4-s-1)} <= C, because σ_n+¼-s-1 <= -g-½. The rest is at most
 w_nr_n^{s+1}∫_{|x-x_n|>=t_n}|x-x_n|^{-s-1}dν'_n <= Cr_n^{-m-1/2}r_n^{s+1}t_n^{-s-1} = C'r_n^{g+1/2-δ(s+1)} → 0 (use (F1)).

**(iii) Energies.** With D formed for λ'_n, D_0(R) = Σ_j2^{-j}(2^jR)^{-s}λ'_n(B(0,2^jR)) <= CR∫min(R^{-s-1},|y|^{-s-1})dλ'_n <= C_R by (ii) and (i). (F2) is invariant under dilations, translations and multiplication by constants, so E_{λ'_n}(B(0,R)) <= CD_0(R)²R^{s+1} <= C_R for every R.

**(iv) Go back to ℛ.** For fixed n let j → ∞ in λ_{n,j} := w_nρ_n^{al-s}ν_j(ρ_n(x_n+r_n·)) ∈ ℛ. By Proposition 1 and L2, λ_{n,j} → λ'_n weakly, the energies of almost all balls converge, and so do the tails ∫_{|y|>=R}|y|^{-s-1}dλ_{n,j} (growth up to 2^{I_j}, and the last condition in (1.1)). Moreover sup θ_{λ_{n,j}} <= w_nr_n^sρ_n^{al}T_j^{C_0} <= T_j^{C_0+1}, and supp λ_{n,j}∩B(0,T_j^{c_0/8}) lies in the T_j^{-c_0}/(ρ_nr_n) <= T_j^{-c_0/2}-neighbourhood of an affine k-plane, for j >= j(n). Choose j = j(n) so large that this holds, T_{j(n)} >= n, λ_{n,j(n)} is 1/n-close to λ'_n (in a metric of the weak convergence), ∫_{|y|>=1}|y|^{-s-1}dλ_{n,j(n)} <= ∫_{|y|>=1/2}|y|^{-s-1}dλ'_n+1, and E(B(0,R)) of λ_{n,j(n)} is <= E_{λ'_n}(B(0,2R))+1 for R = 1,…,n.
So the measures λ_{n,j(n)} satisfy (1), (2), (3) of S4-thin with T_{j(n)} → ∞ and the constants C_0+1, c_0/2, and they converge weakly to c𝓗^m|_P. This contradicts S4-thin. ∎

## 3. The cubic form: lower bound, uniform across κ = -2g

**Parameters.** Let 0 < κ_1 < 2(k-s) < 2 and choose η > 0 with 8η < min{2-κ_1, z, 2-2g}; b_0 := 2-8η, so b_0 > 2-z and b_0 > 2g. I := [-b_0,κ_1]∖{0}. For κ ∈ I the orders s and s+κ lie in a compact subset of (1,k+1), because s-2 > 3 and s+κ_1 < 2k-s < k+1; and |κ| <= 2-8η. *C does not depend on κ ∈ I and ν' ∈ 𝓕.*
Regard ω = χν' as a measure on ℝ^k×{0} ⊂ ℝ^{k+1}; ϖ_ε is a mollifier on ℝ^{k+1} as in [CI, Section 4], ω_ε = ω∗ϖ_ε. Put
 E_r = ∫D_r²dω, H_ε = ∫_ε^∞E_rdr/r (< ∞), H_0 = h_κ(ω), w(t) = min{t^η,t^{-η}}, Ω_ε = ∫_0^∞w(r/ε)E_rdr/r ∈ [0,∞],
 J_ε = ∫(K_s∗ω_ε)·(K_{s+κ}∗ω_ε)dω_ε.

**Proposition 3.1.** H_ε <= C{J_ε+Ω_ε+1} for κ ∈ I, 0 < ε <= 1, ν' ∈ 𝓕.
*Proof.* This is [CI, Proposition `prop:comp`]; its proof is written with D_r, E_r, H_ε and σ only. I list what is used there and why it holds here.
(a) *Positivity.* [CI, Theorem `thm:identity`] in ℝ^{k+1} for the lower order min(s,s+κ) and the difference |κ|. The form J_ε is symmetric in the two orders, and σ is their mean. Part (c) needs that the upper order is >= (k+1)-3; it is >= s > k-1. The multipliers β_l are positive and continuous in the two orders, with uniform asymptotics for ξ → 0 and ξ → ∞ on compact sets of orders ([CI, proof of Lemma `lem:lower`]; the number a_0 = -½+|κ|/4 there is <= -2η). So [CI, (`eq:sfJ`)] holds with constants that do not depend on κ: Σ_{i<=N}∬_0^∞|S^{i,σ}_rω_ε|²(dr/r)dω_ε <= C_NJ_ε.
(b) *Step 1 (from ω_ε to ω)* has the error C_i∫_ε^∞(ε/r)²E_{C_ir}dr/r <= C_i'Ω_ε. *Step 2 (bad pairs)* does not contain κ; one uses H_ε < ∞, and A_0 depends on k only.
(c) *Step 3 (good pairs).* For a good pair (x,r), r >= Nε, the measure λ = ω(x+r·)/ω(B(x,r)) satisfies (2.1). If |κ+2g| <= δ_1, use Lemma 2.1 for the pairs that are not trivial; the trivial pairs contribute at most C. If |κ+2g| > δ_1, then σ stays in a compact subset of (m-1,k)∖{m} (s-b_0/2 > s-1 > m-1 and s+κ_1/2 < k), which contains no integer; so the limit measure in the proof of [CI, Lemma `lem:compact`] is a point mass and is excluded by (2.1), since σ-¼ > 0. Hence (2.2) holds with some N, η_0 for all κ ∈ I (take the larger N and the smaller η_0; (2.2) is monotone in N). *(d) Step 4* does not change. ∎

*This is the only place where S4-thin enters. Without it the constant in (c) would tend to ∞ for κ → -2g, because 𝓗^m on m-planes has vanishing square functions for σ = m.*

## 4. The cubic form: upper bound

F_ε = K_{s+κ}∗ϖ_ε∗ϖ_ε∗ω (a bounded Lipschitz field on ℝ^k×{0}), J_ε^0 = ½∬K_s(x-y)·(F_ε(x)-F_ε(y))dωdω; it converges absolutely by (F3).

**Lemma 4.1.** |J_ε-J_ε^0| <= CΩ_ε for κ ∈ I.
*Proof.* This is [CI, Lemma `lem:moll`] (θ <= 1 is used there only for the finite energy). *Pairs with |a-b| >= 4ε* contribute at most C∫dω∫_ε^∞∫_ε^∞(ε/t)(t/r)^{κ/2}min{1,t/r}D_tD_r(dt/t)(dr/r); the derivation holds for both signs of κ. For t, r >= ε
(4.1) (ε/t)(t/r)^{κ/2}min{1,t/r} <= (ε/t)^η(ε/r)^ηmin{t/r,r/t}^η:
for t >= r divide by the right side; the quotient is (ε/r)^{1-2η}(t/r)^{κ/2+2η-1} <= 1, as κ <= 2-4η; for t < r it is (ε/t)^{1-2η}(t/r)^{1+κ/2-2η} <= 1, as κ >= -2+4η. By Schur's test this part is <= C∫_ε^∞(ε/r)^{2η}E_rdr/r <= CΩ_ε. *Pairs with |a-b| < 4ε* contribute at most C∫I(a){D_{4ε}(a)+∫_0^{8ε}D_r(a)(r/ε)^{1+κ/2}dr/r}dω(a), I(a) = ∫_ε^∞D_r(a)(ε/r)^{1+κ/2}dr/r. As 2+κ-η > 0, the Cauchy–Schwarz inequality with the weights (ε/r)^η and (r/ε)^η bounds this by CΩ_ε. ∎

**Lemma 4.2 (use of the zero field).** *Let κ ∈ I, 4η <= b < 2, b <= 2-κ-4η, 0 < ε <= 1. Then* |J_ε^0| <= C{H_ε(1+𝔅_b)}^{1/2}, 𝔅_b := h_{-b}(χ_0(·/300)ν').
*Proof.* (a) V^χ(x) := ∫K_s(x-y)(χ(y)-χ(x))dν'(y) converges absolutely for ω-a.e. x and lies in L¹(ω), by (F1), (F3). For bounded Lipschitz fields X on ℝ^k the zero field condition for χ²X gives, as in [SO, (`eq:Vchi`)],
(4.2) ½∬K_s(x-y)·(X(x)-X(y))dωdω = ∫X·V^χdω.
(b) For x, y' ∈ B(0,2), ϱ = |x-y'| (I write y' for the second point): |V^χ(x)-V^χ(y')| <= Cϱ{N(x,ϱ)+N(y',ϱ)}, N(x,ϱ) = ∫_ϱ^∞θ_{ν'}(x,t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ_{ν'}(x,t)dt. Indeed, over |y-x| < 2ϱ both integrands are at most C|x-y|^{1-s}, C|y'-y|^{1-s}; over |y-x| >= 2ϱ their difference is [K_s(x-y)-K_s(y'-y)](χ(y)-χ(x))+(χ(x)-χ(y'))K_s(y'-y) = O(ϱ|x-y|^{-s}).
(c) F_ε(x) = ∫𝖫(x-y)dω(y) with the odd kernel 𝖫 = K_{s+κ}∗ϖ_ε∗ϖ_ε, |𝖫(v)| <= C(ε+|v|)^{-s-κ}. By (4.2) and since 𝖫 is odd, J_ε^0 = ½∬𝖫(x-y')·(V^χ(x)-V^χ(y'))dω(x)dω(y'). By (b), summing over the shells |x-y'| ~ r (the pairs with |x-y'| < ε are treated like r = ε),
 |J_ε^0| <= C∫∫_ε^{16}r^{1-κ/2}D_r(x)N_1(x,r)(dr/r)dω(x) <= CH_ε^{1/2}(∫∫_0^{16}r^{2-κ}N_1(x,r)²(dr/r)dω(x))^{1/2}, N_1(x,r) = ∫_{r/4}^∞θ_{ν'}(x,t)dt/t+r^{-1}∫_0^{12r}θ_{ν'}(x,t)dt.
Let Θ(x) = ∫_0^{200}θ_{ν'}(x,t)²t^bdt/t. By the Cauchy–Schwarz inequality and (F1), N_1(x,r)² <= Cr^{-b}Θ(x)+C for r <= 16 (here 0 < b < 2). Since 2-κ-b >= 4η, the last double integral is <= C(1+∫Θdω) <= C(1+𝔅_b). ∎

## 5. Induction over κ, and the end

**Proof of Proposition 2.** We may assume κ_1 > 0. By 3.1, 4.1, 4.2 and absorption of H_ε^{1/2} there is C_* >= 1, independent of κ ∈ I, b, ν', with
(5.1) H_ε <= C_*{Ω_ε+1+𝔅_b} for 0 < ε <= 1, if 4η <= b <= 2-κ-4η, b < 2.
*Absorption ([CI, Proposition `prop:finite`]).* Let τ_0 := η²/(16C_*). **If κ ∈ I, 0 < τ <= τ_0, h_{κ-τ}(ω) < ∞ and 𝔅_b < ∞ with b as in (5.1), then h_κ(ω) <= C_*(1+𝔅_b).** Suppose first that H_0 = ∞. Then for ε <= ε_1 (some ε_1 <= 1) H_ε >= 2C_*(1+𝔅_b), so H_ε <= 2C_*Ω_ε. Multiply by ε^τ and integrate dε/ε over (0,ε_1). With Z = ∫_0^∞E_rmin(r,ε_1)^τdr/r ∈ (0,∞) (finite because h_{κ-τ}(ω) < ∞) the left side is Z/τ. As ∫_0^{ε_1}ε^τw(r/ε)dε/ε <= (3/η)min(r,ε_1)^τ for τ <= η/2, the right side is <= 6C_*Z/η < Z/τ, a contradiction. So H_0 < ∞; then ∫_0^∞Ω_εdε/ε = (2/η)H_0 < ∞, so Ω_ε → 0 along a sequence ε → 0, and (5.1) gives the claim.

*Start: κ = -b_0.* By (F2) θ_ω(x,r) <= C/r, and by (F3) ∫θ_ω(x,r)dω(x) <= r^{-1}∬_{|x-y|<r}|x-y|^{1-s}dωdω <= Cr^{z-1}, for r <= 1. So h_{-b_0}(ω) <= C∫_0^1r^{b_0-2+z}dr/r+C <= C, because b_0 > 2-z.
*Steps.* Let κ^{(0)} = -b_0 < κ^{(1)} < … < κ^{(L)} = κ_1 be numbers in I with differences <= τ_0. Let 𝖧_l be the supremum of h_κ(χν') over ν' ∈ 𝓕 and κ ∈ {κ^{(0)},…,κ^{(l)}}; 𝖧_0 < ∞. Suppose 𝖧_{l-1} < ∞ and let κ = κ^{(l)}, b = max{-κ^{(l-1)},4η}. Then b < 2 and b <= 2-κ-4η: if b = -κ^{(l-1)} >= 4η, then κ+b <= τ_0 <= 2-4η; if b = 4η, use κ <= κ_1 <= 2-8η. *𝔅_b is bounded on 𝓕:* χ = 1 on B(0,1), and by the scaling 𝓕 ∋ ν' ↦ (ν')^{600} ∈ 𝓕, 𝔅_b <= C·h_{-b}(χ·(ν')^{600}), and h_{-b} <= h_{κ^{(l-1)}}+C, because -b <= κ^{(l-1)} (compare the weights for r <= 1; the part r >= 1 is <= C). So 𝔅_b <= C(1+𝖧_{l-1}), and the claim above gives 𝖧_l < ∞. After L steps 𝖧_L < ∞. The same scaling gives the statement for all cut-offs χ_R. ∎

**End of the proof of L7.** Suppose that L7 fails, and let ν be as in Proposition 1. Let κ_0 = κ_0(k,s) < 2(k-s) be the number in the published Liouville theorem [SO, Theorem `t:L`], which holds for every integer k >= 2 and k-1 < s < k. Take κ_1 ∈ [κ_0,2(k-s)), κ_1 > 0. We check its hypotheses with λ = al, A = 1-β, κ = κ_1.
- (L1) ν(B(p,r)) <= C_1ρ^{-al}(ρ/r)^{1-β}r^s for |p| <= ρ, 0 < r <= ρ, ρ >= 1: this is L2 with R = ρ, because D_p(ρ) = Σ_j2^{-j}θ_ν(p,2^jρ) <= CΣ_j2^{-j}(2^jρ)^{-al} <= Cρ^{-al}.
- (L2) h_{κ_1}(χ_ρν) <= C_1ρ^{s-κ_1-3al} for ρ >= 1: by scaling h_{κ_1}(χ_Rν^ρ) = ρ^{3al-s+κ_1}h_{κ_1}(χ_{Rρ}ν), and the left side is bounded by Proposition 2.
- (L3) is the zero field condition.

So ν = 0. This contradicts ν ≠ 0 in Proposition 1. **Hence L7 holds for every non-integer s > 5, d > s+1, all ε, ε_4 > 0 and all al ∈ (0,1).** ∎

## 6. Self-check

**Quoted.** S4-thin (proved in my report `n055_S4thin_blind_reconstruction_1.md`, accepted); L2 of the level 2 list (used as given, also in that report); published: [CI] (identity, square functions, rigidity, compactness, comparison, mollification, absorption), [SO, Theorem `t:L`]. L1 and L3 to L6 are not used directly. Nothing is taken from the conditional statements L9 (H3 list) or L3 (H4 list); the first is replaced by Proposition 2, the second is not needed.

**Where the condition (C) of the H3 list (s <= 5, or s >= d-3, or d <= 15) was used, and why it is not needed here.** It gave the bounds of L1 there, that is, positivity in ℝ^d. Here positivity is used only for the limit ν on ℝ^k ⊂ ℝ^{k+1}, where it holds for all s ∈ (k-1,k); the dimension d enters only through L2 and S4-thin.

**Checks made.**
1. 𝓗^m on an m-plane P in ℝ^k satisfies (F2) in the form θ <= C/r, (F3) and the zero field condition. It has h_κ = ∞ exactly for κ >= -2g. So the crossing of κ = -2g cannot follow from the bounds (F1)–(F3) alone, and S4-thin is really needed; it enters only in Lemma 2.1.
2. (4.1) holds for |κ| <= 2-4η, both signs. The two orders s, s+κ exchange their roles at κ = 0; κ = 0 itself is avoided by the choice of the steps.
3. The order of the constants: κ_1, z → η, b_0 → A_0 → N, η_0, r_*, δ_1 (Lemma 2.1) → C_* → τ_0 → the finite chain κ^{(l)}. C_* does not depend on the bound reached at the previous step, only the right side of (5.1) does.
4. Lemma 2.1 is applied to blow-ups of ω = χν', but S4-thin needs measures in ℛ. The power χ = χ_0^M makes the cut-off almost constant on B(x,Rr) unless the pair is trivial (steps (i), (ii)).
5. Uniformity in ρ is obtained for the family 𝓕 of dilations of one measure ν; the constants may depend on ν, which is harmless, since the conclusion is ν = 0.

**Points to attack.** The tail bound (ii) in Lemma 2.1; the choice j(n) in (iv); the claim that [CI, Proposition `prop:comp`] holds for negative κ (3.1(a)–(c)); Lemma 4.2(c) for b close to 2.

**Finished:** 30 December 2026, 07:30 AM PT.

