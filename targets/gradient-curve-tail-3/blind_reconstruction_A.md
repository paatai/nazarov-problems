Curated by Paata Ivanisvili

# Blind reconstruction A — target `gradient-curve-tail-3` (problem N064)

Written blind on December 21, 2026, 22:52–23:06 PT, before opening the paper `paper/gradient-curve-tail` and without opening any constructor or audit file. Files used: the rules file, the text of the task, my own report `gradient-curve-tail-2/blind_reconstruction_A.md`, and arXiv:math/0510654v3.

**Statement.** There are absolute constants c > 0, R_0 with P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for all z ∈ ℂ, R ≥ R_0.

**Verdict: VALID.** Complete proof below. Compared with Part II of my earlier report (exponent 3/2 with (log R)^{−5/2}) three losses are removed: (1) only O(1) dyadic scales of |∇U| matter, because time and drop of U are both bounded (Section 4); (2) the counting of bad squares loses only powers of the logarithm of the local complexity (Lemma 2); (3) the cost of a low arc is proportional to depth × (area + number of zeros) without a logarithmic loss (Proposition 4).

## 0. Notation and set-up

f is the Gaussian entire function, U = log|f| − ½|z|², 𝒵 its zero set, ν the counting measure of 𝒵, D(a,t), D̄(a,t) discs. F := (f'/f)'. For w ∈ ℂ, f_w(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2} = Σ_k ζ_k^{(w)}ζ^k/√(k!); f_w is a Gaussian entire function, log|f_w(ζ)| − ½|ζ|² = U(w+ζ), and for fixed w the ζ_k^{(w)} are independent N_C(0,1). F is the same function for f and for f_w (up to the translation). By translation invariance z = 0. Z(τ), 0 ≤ τ < τ_0, is the trajectory from 0; dU/dτ = −|∇U|², d(length)/dτ = |∇U|, and P{τ_0 > t} = e^{−2t}.

L = log R. **K = R^{1/2}L**, T = R²/(64K). C, c are absolute constants that may change; "for large R" means R ≥ R_0, absolute. Λ = ℤ[i] ∩ D(0,R+1), D_λ = D(λ,1), n_λ = ν(D(λ,4)).

*Exceptional events.* E_1 = {U(0) > L}, P(E_1) = e^{−R²}. E_2 = {τ_0 > T}, P(E_2) = e^{−2T} = exp(−R^{3/2}/(32L)). 𝒢 = {|ζ_k^{(λ)}| ≤ R(k+1) for all k ≥ 0 and |ζ_0^{(λ)}| ≥ e^{−R²}, for all λ ∈ Λ}, P(𝒢^c) ≤ CR²e^{−R²}. On 𝒢, for λ ∈ Λ, t ≥ 0,
 M_t := max_{|z|≤t}|f_λ| ≤ CR(1+t)⁴e^{t²/2}, |f_λ(0)| ≥ e^{−R²}, (0.1)
so f_λ has N_8 ≤ 2R² zeros in D(0,8), and ∫_0^{2π}|log|f_λ(8e^{iθ})||dθ ≤ CR² (Jensen).

If ℓ_0 > R, let Γ* be the initial arc of the trajectory of length exactly R. Then Γ* ⊂ D̄(0,R), Γ* ∩ 𝒵 = ∅.

## 1. Near-critical values

**Lemma 1.** Let D_0 = D(z_0,ϱ) contain no zero of f and let |F(z) − F(z_0)| ≤ ¼(1+|F(z_0)|) in D_0. Then for every δ > 0 and every arc Γ of a gradient curve of U, length(Γ ∩ D_0 ∩ {δ/2 < |∇U| ≤ δ}) ≤ 252ϱ.

*Proof.* In D_0, D²U = M(F) − Id with M(F) symmetric, trace 0, eigenvalues ±|F|, real-linear in F. Let a = 1+|F(z_0)|. D²U(z_0) has the eigenvalue −a = −‖D²U(z_0)‖, and ‖D²U(z) − D²U(z_0)‖ = |F(z) − F(z_0)| ≤ a/4. Choose coordinates with (0,1) an eigenvector for −a. Then ∂₂₂U ≤ −¾a and ‖D²U‖ ≤ (5/4)a in D_0. Let W = {z ∈ D_0 : |∇U| ≤ δ} ≠ ∅. Claim: |U(W)| ≤ 126ϱδ. In D_0, |∇U| ≤ δ + (5/2)aϱ. If δ ≥ aϱ, then osc_{D_0}U ≤ 7ϱδ. If δ < aϱ, cover the projection of D_0 to the first axis by at most 3ϱa/δ intervals X of length δ/a. If (x,y), (x',y') ∈ W, x,x' ∈ X, y' > y, then −2δ ≤ ∂₂U(x',y') − ∂₂U(x,y) ≤ (5/4)δ − ¾a(y'−y), so y' − y ≤ (13/3)δ/a, the two points have distance ≤ 5.4δ/a, and the values of U differ by at most 5.4(δ/a)(δ + (5/4)5.4δ) ≤ 42δ²/a. Hence |U(W)| ≤ (3ϱa/δ)(42δ²/a) = 126ϱδ. Finally, with Θ = {τ : Z(τ) ∈ Γ ∩ D_0, δ/2 < |∇U| ≤ δ}, since U is strictly monotone along Γ, length = ∫_Θ|∇U|dτ ≤ (2/δ)∫_Θ|∇U|²dτ = (2/δ)|U(Z(Θ))| ≤ (2/δ)|U(W)| ≤ 252ϱ. ∎

## 2. The local covering

**Lemma 2.** On 𝒢 let λ ∈ Λ and m = n_λ + L. There is a family 𝒬_λ of dyadic squares Q (centre z_Q, side s_Q = 2^{−k}) in λ + [−1,1]², with disjoint interiors, covering λ + [−1,1]² up to 𝒵, such that
 (i) f has no zero in D(z_Q,4s_Q), and |F(z) − F(z')| ≤ ¼(1+|F(z')|) for all z, z' ∈ D(z_Q,2s_Q);
 (ii) for every k the number of Q ∈ 𝒬_λ with s_Q = 2^{−k} is ≤ C min(4^k, m²(1+log m)⁴);
 (iii) |∇U| ≤ CR²/s_Q on Q.
Consequently G_λ := Σ_{Q∈𝒬_λ}s_Q ≤ Cm(1+log m)² ≤ C(1+n_λ)L².

*Proof.* Translate λ to 0; f stands for f_λ, n for n_λ.
 *Step 1.* Let P = ∏(z−a_i) over the n zeros of f in D(0,4), f = Pf̃. Then FP² = P''P − P'² + P²(f̃'/f̃)' is analytic in D(0,4), so w = log(|P|² + |FP²|) is subharmonic there, and ψ := log(1+|F|) = w − 2log|P| off 𝒵. Choose r_1 ∈ (3.7,3.9) such that |z| = r_1 has distance ≥ 0.1/(N_8+1) from 𝒵. The Poisson–Jensen formula in D(0,8), differentiated, gives for |z| ≤ 4
 |f'/f(z)| ≤ Σ_{|a|<8}|z−a|^{−1} + CR², |F(z)| ≤ Σ_{|a|<8}|z−a|^{−2} + CR². (2.1)
 So |F| ≤ CR⁶ on |z| = r_1 and w ≤ B := Cm in D_1 = D(0,r_1). As P is monic, there is z_* with |z_*| ≤ 1, w(z_*) ≥ 2log|P(z_*)| ≥ 0. Let μ = Δw/2π, g the Green function of D_1, w = h_1 − ∫_{D_1}g(·,ζ)dμ(ζ), h_1 ≤ B harmonic. Then ∫g(z_*,ζ)dμ(ζ) ≤ B, so μ(D(0,3)) ≤ CB. Let μ_2 = μ|_{D(0,3)} + 2Σ_{|a_i|<3}δ_{a_i}; |μ_2| ≤ C_2m. In D(0,3)
 ψ(z) = ∫_{D(0,3)}log|z−ζ|d(μ − 2Σ_{|a_i|<3}δ_{a_i})(ζ) + h_2(z), h_2 harmonic, |∇h_2| ≤ C_1m on D(0,2). (2.2)
 (h_2 = h_1 − ∫_{D(0,3)}(g(z,ζ)+log|z−ζ|)dμ(ζ) − ∫_{3≤|ζ|<r_1}g(z,ζ)dμ(ζ) − 2Σ_{|a_i|≥3}log|z−a_i|; use Harnack's inequality for the positive harmonic functions B − h_1 in D_1 and g(·,ζ), |ζ| ≥ 3, in D(0,3), whose values at z_* are ≤ B, respectively have dμ-integral ≤ B.)
 *Step 2.* Let η > 0 be a small absolute constant. A dyadic square Q ⊂ [−1,1]² of side s is *quiet* if (Q1) sC_1m ≤ η and (Q2) Σ_{j≥0}2^{−j}μ_2(D(z_Q,2^js)) ≤ η. *Quiet squares satisfy (i).* Let J be the power of 2 in (½η^{−1/2},η^{−1/2}]; J ≥ 16, and Js ≤ ¼. By (Q2) μ_2(D(z_Q,Js)) ≤ Jη ≤ √η < 2, so there is no zero of f in D(z_Q,Js). There ψ = p + h, p(z) = ∫_{D(z_Q,Js)}log(|z−ζ|/s)dμ(ζ), h harmonic, and by (2.2), (Q1), (Q2) |∇h| ≤ Cη/s on D(z_Q,Js/2). So |h − κ| ≤ Cη on D(z_Q,4s), κ = h(z_Q). With η_2 = √η log(2J), p ≤ Cη_2 on D(z_Q,4s), and the mean of |p| over D(z_Q,s) is ≤ Cη_2. Hence, with A_0 = exp(κ + C(η+η_2)) ≥ 1, we have 1+|F| ≤ A_0 on D(z_Q,4s) and 1+|F(z_1)| ≥ A_0(1−ε_1) for some z_1 ∈ D̄(z_Q,s), where ε_1 → 0 as η → 0. Let b = A_0 − 1. If b ≤ ε_1A_0, then |F(z)−F(z')| ≤ 2ε_1A_0 ≤ 2ε_1/(1−ε_1). Otherwise the Schwarz–Pick lemma for F/b in D(z_Q,4s) (pseudohyperbolic distance of z ∈ D(z_Q,2s) and z_1 at most 2/3) gives |F(z)−F(z_1)| ≤ 4ε_1A_0. In both cases |F(z)−F(z')| ≤ 8ε_1A_0 and 1+|F(z')| ≥ A_0(1−5ε_1), and (i) follows if η is small.
 *Step 3.* Let k_1 be the least k with 2^{−k}C_1m ≤ η, and for k ≥ k_1 let N_k be the number of squares of side 2^{−k} which are not quiet. For such a square μ_2(D(z_Q,2^js)) > η2^j/(2(j+1)²) for some j ≥ 0. For fixed j the number of these squares is ≤ (2(j+1)²/(η2^j))Σ_Qμ_2(D(z_Q,2^js)) ≤ C(j+1)²2^j|μ_2|, and only j with 2^j ≤ 2(j+1)²|μ_2|/η occur. So N_k ≤ Cm²(1+log m)⁴, and N_k ≤ 4·4^k.
 *Step 4.* Let 𝒬_λ be the set of maximal quiet squares of levels k ≥ k_1. They cover [−1,1]²∖𝒵, since for x ∉ 𝒵 the sum in (Q2) is ≤ C∫s/(s+|x−ζ|)dμ_2(ζ) → 0 as s → 0. There are ≤ 4·4^{k_1} ≤ Cm² of them of level k_1 and ≤ 4N_{k−1} of level k > k_1. This is (ii). (iii) follows from (2.1) and dist(Q,𝒵) ≥ 3s_Q. Finally Σ_k2^{−k}min(4^k,X²) ≤ 4X with X = m(1+log m)². If n ≤ L⁴, then m ≤ (1+n)L and (1+log m)² ≤ C(1+log L)² ≤ CL; if n > L⁴, then m ≤ 2n and 1+log m ≤ CL, because n ≤ 2R². So G_λ ≤ C(1+n)L². ∎

## 3. The very low part of the curve is short

**Lemma 3.** On 𝒢∖E_2 the part of Γ* in {U ≤ −R³} has length ≤ 2.

*Proof.* Let E be this part; it is an arc. Let s_0 = exp(−R^{1/2}). *diam E < s_0:* otherwise there are λ ∈ Λ and a connected compact E' ⊂ E ∩ D(λ,2) with diam E' ≥ s_0. Let P_8 be the monic polynomial with the zeros of f_λ in D(0,8), of degree N_8 ≤ 2R². The capacity of E' is ≥ s_0/4, so max_{E'−λ}|P_8| ≥ (s_0/4)^{N_8} ≥ exp(−3R^{5/2}). By the Poisson–Jensen formula in D(0,8), log|f_λ(z)| ≥ log|P_8(z)| − N_8log 10 − CR² for |z| ≤ 2. So U ≥ −4R^{5/2} somewhere on E', a contradiction.
 Let q ∈ E, λ ∈ Λ, |q − λ| ≤ 1/√2. Then E ⊂ D(q,s_0) ⊂ λ+[−1,1]². The part of E with |∇U| < R^{−3} has length ≤ TR^{−3} ≤ 1. For the rest use dyadic values δ ≥ R^{−3} and Lemma 1. If a square Q ∈ 𝒬_λ with s_Q ≥ 4s_0 meets D(q,s_0), then D(q,s_0) ⊂ D(z_Q,2s_Q), and Lemma 1 with D_0 = D(q,s_0) gives length ≤ 252s_0 for each δ, and by (iii) (which holds on D(z_Q,2s_Q) with another C) there are at most C(L + log(1/s_0)) values of δ. If all squares meeting D(q,s_0) have s_Q < 4s_0, then by Lemma 1 with D_0 = D(z_Q,2s_Q) and (ii), (iii) the length is at most Σ_{2^{−k}<4s_0}CR⁵·504·2^{−k}·C(L+k) ≤ s_0R⁶. In both cases the length is ≤ 1 for large R. ∎

## 4. The relevant level and the relevant size of the gradient

Suppose ℓ_0 > R, and that 𝒢 holds and E_1, E_2 do not occur. The part of Γ* in {U > −K} has length ≤ (T(U(0)+K)⁺)^{1/2} ≤ (2KT)^{1/2} = R/√32 < R/5 (Cauchy–Schwarz and L ≤ K). By Lemma 3, the arcs
 Γ_j = Γ* ∩ {−2^{j+1}K < U ≤ −2^jK}, 0 ≤ j ≤ j_* := ⌈log₂(R³/K)⌉ ≤ CL,
have total length ≥ R − R/5 − 2 ≥ ¾R. Since Σ_j 1/(4(1+j)²) < ¾, there is j with
 ℓ_j := length(Γ_j) ≥ R/(4(1+j)²). (4.1)
Fix such a j, K_j = 2^jK, a = ℓ_j/(4T), b = 4K_j/ℓ_j. As ∫_{Γ_j}|∇U|dl ≤ K_j and ∫_{Γ_j}dl/|∇U| ≤ T, the parts of Γ_j with |∇U| > b and with |∇U| ≤ a have length ≤ ℓ_j/4 each. So {a < |∇U| ≤ b} ∩ Γ_j has length ≥ ℓ_j/2. Moreover b/a = 16K_jT/ℓ_j² ≤ 4·2^j(1+j)⁴, so C(1+j) dyadic intervals (δ/2,δ] cover (a,b].
 Let V_j = {λ ∈ ℤ[i] : Γ_j ∩ D_λ ≠ ∅} ⊂ Λ. By Lemmas 1 and 2, for each δ the part of Γ_j in D_λ with δ/2 < |∇U| ≤ δ has length ≤ Σ_{Q∈𝒬_λ}504s_Q = 504G_λ. So ℓ_j/2 ≤ C(1+j)Σ_{λ∈V_j}G_λ, and
 Σ_{λ∈V_j}(1+n_λ) ≥ S_j := cR/((1+j)³L²). (4.2)

## 5. The cost of a low arc

**Proposition 4.** There are absolute constants C_0, c such that for R ≥ R_0, K̂ ≥ C_0L, S ≥ C_0L the following holds. The event that 𝒢 occurs and that there is a compact connected set E ⊂ D̄(0,R) ∩ {U ≤ −K̂} (U = −∞ on 𝒵) with Σ_{λ∈V(E)}(1+n_λ) ≥ S, V(E) = {λ ∈ ℤ[i] : E ∩ D_λ ≠ ∅}, is contained in an event of probability ≤ exp(−cS·min(K̂,S)).

*Proof.* *Depth.* Let x ∈ Λ, ϱ ≥ 1, and let E meet D(x,ϱ), E ⊄ D(x,3ϱ), 400ϱ² ≤ K̂. Then
 |f_x| ≤ e^{−K̂/10} on D(0,ϱ/2). (5.1)
 Indeed E − x contains a connected set E' in {ϱ ≤ |z| ≤ 3ϱ} joining the two circles; cap E' ≥ ϱ/2. Let m_{E'} be its equilibrium measure, G the Green function of D(0,6ϱ), v = ∫G(·,ζ)dm_{E'}(ζ). For |z|,|ζ| ≤ 3ϱ, G(z,ζ) ≤ log(7.5ϱ) − log|z−ζ|, so v ≤ log 7.5 + log 2 < 2.71 on D̄(0,3ϱ) by Frostman's theorem; for |z| ≤ ϱ/2 the pseudohyperbolic distance of z and ζ in D(0,6ϱ) is ≤ 0.56, so v(z) ≥ 0.57. By the maximum principle the harmonic measure of E' in D(0,6ϱ)∖E' at z is ≥ 0.57/2.71 > 1/5. On E', log|f_x| ≤ −K̂ + 9ϱ²/2. By the two-constants theorem and (0.1), log|f_x(z)| ≤ −K̂/5 + 9ϱ²/10 + log⁺M_{6ϱ} ≤ −K̂/5 + 19ϱ² + CL ≤ −K̂/10, if C_0 is large.

*A Gaussian bound.* If x_1,…,x_I ∈ ℂ, k_i ≥ 1 are integers and |x_i − x_{i'}| ≥ 12(√k_i+√k_{i'}) for i ≠ i', then
 P{|ζ_l^{(x_i)}| ≤ ε_i, 0 ≤ l < k_i, i ≤ I} ≤ ∏_i(2ε_i²)^{k_i}. (5.2)
 Indeed, with d = x_i − x_{i'}, |E f_{x_i}(z)conj f_{x_{i'}}(w)| = e^{−|d|²/2}|exp(zw̄ − zd̄ + w̄d)|. By Cauchy's inequalities on |z| = √k_i, |w| = √k_{i'}, the covariances of ζ_l^{(x_i)}, l < k_i, and ζ_{l'}^{(x_{i'})}, l' < k_{i'}, are at most exp(√(k_ik_{i'}) + (√k_i+√k_{i'})|d| − |d|²/2) ≤ e^{−|d|²/4}. As k_{i'}e^{−|x_i−x_{i'}|²/4} ≤ (36π)^{−1}∫_{D(x_{i'},6√k_{i'})}e^{−|y−x_i|²/9}dA(y) and these discs are disjoint, the off-diagonal row sums of the covariance matrix are ≤ ¼. So the density is ≤ (4/3)^mπ^{−m}, m = Σk_i.

*Two cases.* V = V(E) is connected in the graph on ℤ[i] with edges |λ−λ'| < 2 (E is connected and covered by the discs D_λ, λ ∈ V). Let θ = 67, A = 16θ, V_c = {λ ∈ V : n_λ ≥ A}, m_0 = ⌈S/(4(1+A))⌉ > 49. Either (a) |V| ≥ m_0, or (b) |V| < m_0, and then Σ_{V∖V_c}(1+n_λ) ≤ S/4, so Σ_{V_c}n_λ ≥ S/4.
 *Case (a).* If E ⊂ D(λ,3), λ ∈ V, then |V| ≤ 49. So (5.1) holds with x = λ, ϱ = 1 for all λ ∈ V, in particular |ζ_0^{(λ)}| = |f_λ(0)| ≤ e^{−K̂/10}. V contains a connected set V_1 with m_0 elements; V_1 contains a set V_2, determined by V_1, with |V_2| ≥ cm_0 and mutual distances ≥ 24. There are ≤ CR²64^{m_0} possible V_1. By (5.2) the probability is ≤ CR²64^{m_0}(2e^{−K̂/5})^{cm_0} ≤ exp(−cK̂S), if C_0 is large.
 *Case (b).* For x ∈ V_c let ϱ(x) = sup{ϱ ≥ 4 : ν(D̄(x,ϱ)) ≥ θϱ²}. The value 4 is admissible, and by Jensen's formula and (0.1) ν(D̄(x,ϱ)) ≤ log(M_{eϱ}/|f_x(0)|) ≤ ½e²ϱ² + 4log(1+eϱ) + L + C + R² < θϱ² for ϱ ≥ R. So 4 ≤ ϱ(x) < R, ν(D̄(x,ϱ(x))) ≥ θϱ(x)², ν(D̄(x,ϱ)) < θϱ² for ϱ > ϱ(x). Choose greedily, in the order of decreasing radii, a disjoint subfamily D(x_i,3ϱ_i), i ≤ I, of the discs D(x,3ϱ(x)), x ∈ V_c. Each D(x,4), x ∈ V_c, lies in some D(x_i,7ϱ_i), and each zero lies in ≤ 81 discs D(x,4). So S/4 ≤ 81Σ_iν(D(x_i,7ϱ_i)) ≤ CΣϱ_i². With k_i = ⌊ϱ_i²/16⌋ ≥ ϱ_i²/32,
 Σ_ik_i ≥ cS, |x_i − x_{i'}| ≥ 3(ϱ_i+ϱ_{i'}) ≥ 12(√k_i+√k_{i'}). (5.3)
 *Type 1:* E ⊄ D(x_i,3ϱ_i) and 400ϱ_i² ≤ K̂. By (5.1) |f_{x_i}| ≤ e^{−K̂/10} on D(0,ϱ_i/2), so |ζ_l^{(x_i)}| ≤ √(l!)(ϱ_i/2)^{−l}e^{−K̂/10} ≤ e^{−K̂/10} for l < k_i. 
 *Type 2:* all other i. Then ϱ_i² ≥ c·min(K̂,S): if E ⊂ D(x_i,3ϱ_i), then S ≤ Σ_{λ∈V}(1+n_λ) ≤ Cϱ_i² + 81ν(D(x_i,3ϱ_i+5)) ≤ Cϱ_i², since 3ϱ_i+5 ≤ 5ϱ_i. Let N_i = ν(D̄(x_i,ϱ_i)) ≥ θϱ_i². Divide f_{x_i} by the Blaschke product of its zeros in D̄(0,ϱ_i) with respect to D(0,q_0ϱ_i), q_0 = 3e; each factor is ≤ 2q_0/(q_0²−1) ≤ e^{−1} on D̄(0,ϱ_i). So |f_{x_i}| ≤ M_{q_0ϱ_i}e^{−N_i} ≤ CR⁵exp(½q_0²ϱ_i² − N_i) ≤ CR⁵e^{−N_i/2} ≤ e^{−N_i/4} there, because θ ≥ q_0² and N_i ≥ c·min(K̂,S) ≥ cC_0L. So |ζ_l^{(x_i)}| ≤ √(l!)ϱ_i^{−l}e^{−N_i/4} ≤ e^{−4θk_i} for l < k_i.
 In (5.2) the factor of i is ≤ (2e^{−K̂/5})^{k_i} for type 1 and ≤ (2e^{−8θk_i})^{k_i} ≤ exp(−ck_i·min(K̂,S)) for type 2. Summing over all finite sets of triples (x_i,k_i,type) with (5.3), x_i ∈ Λ, k_i ≤ R², the probability of case (b) is at most
 exp(−cS·min(K̂,S))·Σ_{I≥0}(1/I!)(CR²Σ_{k≥1}e^{−ck·min(K̂,S)})^I ≤ 2exp(−cS·min(K̂,S)),
 since min(K̂,S) ≥ C_0L. ∎

## 6. End of the proof

If ℓ_0 > R, then, up to a null set, E_1 ∪ E_2 ∪ 𝒢^c occurs, or 𝒢 occurs and for some 0 ≤ j ≤ j_* the closure of Γ_j is a set E as in Proposition 4 with K̂ = K_j = 2^jK and S = S_j. Here S_j ≥ cR/L⁵ and K_j ≥ R^{1/2}L are ≥ C_0L. If K_j ≤ S_j, then
 S_jK_j ≥ c2^j(1+j)^{−3}RK/L² ≥ cR^{3/2}/L;
otherwise S_j² ≥ cR²/L^{10}. There are ≤ CL values of j. So
 P{ℓ_0 > R} ≤ e^{−R²} + exp(−R^{3/2}/(32L)) + CR²e^{−R²} + CL·exp(−cR^{3/2}/L) ≤ exp(−c'R^{3/2}/log R). ∎

*Measurability.* All events on the right side are explicit events on finitely or countably many coefficients; the existence of curves is used only on the left side of inclusions. *Independence* is used only for the coefficients ζ_k^{(x)} with one centre x; for several centres (5.2) controls the covariance matrix.

*Where the logarithm is lost.* Cost of time R²/K, cost of the low arc K·(area + zeros), and (area + zeros) ≥ R/L² from Lemma 2. So R²/K = KR/L² gives K = R^{1/2}L and R^{3/2}/L. The bound G_λ ≤ C(1+n_λ)L² is not sharp; the exact order is discussed in `exact_order_B.md`.
