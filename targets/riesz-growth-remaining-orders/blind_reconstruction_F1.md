Curated by Paata Ivanisvili

# N055, facts F1 and F1′ for s = 3, d ≥ 5, with an effective far field: blind reconstruction

Statements: `blind_inputs/n055_R7_blind_statements.md`, md5 a4f2c6942736b8a609f6e6a929feac7d, opened at 7:37 AM PT, 30 December 2026.

| fact | verdict |
|---|---|
| F1′ (square function bound) | PROVED (Proposition 5; for every centre p, |p| ≤ T/2^{13}) |
| F1 (small gain) | PROVED (Proposition 6) |

**Sources used.** [B] = `n055_s2_blind_reconstruction.md`, Proposition 3 (the inequality ∬|U_rν|²(dr/r)dν ≤ C∫|V|²dν for 1 < s ≤ 3); [G2b] = `n055_G2_blind_reconstruction_2.md`, Sections 2, 3 (s = 2); my own report `n055_G2_blind_reconstruction.md`, Sections 1, 2 (s = 2). All exponents were computed again for s = 3.
**Not opened:** the paper reflectionless-growth-small-order, EX/targets, audit reports.
**Prior knowledge that the coordinator should know.** For the H5 task (about 6:10 AM PT today, allowed there) I read in the paper `reflectionless-growth-all-radii` the density theorem and its proof, which contains the case s ∈ {2,3} of the same two facts. I did not open it again for this text. The scheme below is that of my G2 report, which was written at about 4 AM, before I read that paper; but this reading is not blind with respect to it.

## 0. Conventions for s = 3

C depends on d, Φ, χ, C_f, C_f′, ε′ only; T ≥ T_0, and T_0 may depend on μ, too. χ is Lipschitz. θ ≤ 1. Dyadic shells: ∫_{|x−y|<r}|x−y|^{−2}dμ(y) ≤ Σ_i4^{i+1}r^{−2}(2^{−i}r)³ ≤ 8r. No atoms: μ({x}) ≤ r³. B = B(0,T/8).
Fix p, |p| ≤ T/2^{13}; p need not lie in E. For 0 < R ≤ T/2^{10} let χ_{p,R} = χ((·−p)/R), ν = χ_{p,R}μ, m_R = μ(B(p,2R)), 𝖣(R) = D^e_p(R) = D_T(p,R)+C_f′f(max(|p|,R)), and
 F_r(x) = r^{−3}∫Φ(|y−x|/r)dμ(y), U_r = −r∂_rF_r = r^{−3}∫φ(|y−x|/r)dμ(y), φ = 3Φ+tΦ′, ∫φ(t)t²dt = ∫(t³Φ)′dt = 0,
 𝔽(R) = ∬_0^∞|U_r[ν]|²(dr/r)dν, 𝔽^*(R) = ∫_{B(p,2R)}∫_0^R|U_τ[μ]|²(dτ/τ)dμ.
For x ∈ B(p,2R), τ ≤ R: B(x,4τ) ⊂ B(p,6R), so U_τ[μ](x) = U_τ[χ_{p,6R}μ](x) and 𝔽^*(R) ≤ 𝔽(6R).

**Elementary bounds** (λ ≥ 1, λR ≤ T/8):
 (0.1) D_T(p,λR) ≤ CλD_T(p,R), 𝖣(λR) ≤ Cλ²𝖣(R), μ(B(p,λR)) ≤ Cλ⁴R³𝖣(R).
Let 2^i ≤ λ < 2^{i+1}. If 2^{j+i+1}R ≤ T/4, then θ(p,2^jλR) ≤ 8θ(p,2^{j+i+1}R) and 2^{−j} ≤ 2λ2^{−(j+i+1)}. Otherwise 2^jλR ∈ (T/8,T/4] (one j only), B(p,2^jλR) ⊂ B(0,T/2), so θ(p,2^jλR) ≤ 64θ(0,T/2) and 2^{−j} ≤ 8λR/T. This is the first bound. For the second one f(max(|p|,λR)) ≤ C_fλ²f(max(|p|,R)). The third: (λR)³θ(p,λR) ≤ (λR)³D_T(p,λR) (exponent s+1 = 4).
 (0.2) 𝖣(R) ≥ (R/T)θ(0,T/2) ≥ c_μRT^{−4}, c_μ = 8μ(B(0,1)) > 0 (0 ∈ E, T ≥ 2).

## 1. F1′: the function V

**Lemma 1.** *Let V(x) = ∫_BK(x−y)(χ_{p,R}(y)−χ_{p,R}(x))dμ(y)−χ_{p,R}(x)(q+F(x)) on supp ν. Then V is bounded, ½∬K(x−y)·(f(x)−f(y))dνdν = ∫V·f dν for all Lipschitz f: ℝ^d → ℝ^d, ∫V dν = 0, and 𝔽(R) ≤ C(d,Φ)∫|V|²dν.*
*Proof.* Write χ = χ_{p,R}; supp χ ⊂ B(p,2R) ⊂ B(0,T/16). |K(x−y)||χ(y)−χ(x)| ≤ min{C|x−y|^{−2}/R,|x−y|^{−3}}, so the integral is ≤ C+C log(T/R); q+F is bounded on B(0,T/16). So V is bounded. We have
 χ(x)χ(y)(f(x)−f(y)) = [(χ²f)(x)−(χ²f)(y)]+χ(x)f(x)(χ(y)−χ(x))−χ(y)f(y)(χ(x)−χ(y)).
Integrate against ½K(x−y)dμdμ over B². The bracket gives −∫(q+F)·χ²f dμ by (LE), as χ²f is an admissible field; the two other terms are equal by oddness. All integrals converge absolutely (|K||x−y| = |x−y|^{−2}). This is the formula. f = const gives ∫V dν = 0. The last claim is [B, Proposition 3] with s = 3, d > 3, ψ = φ (∫φt^{s−1}dt = 0, s−1 = 2); its hypotheses are: ν finite, compact support, ν(B(x,r)) ≤ r³, V ∈ L^∞(ν), and the formula. ∎

**Lemma 2.** *Let c_R = q′+∫_{y∈B,|y−p|≥8R}K(p−y)dμ(y). Then V = W_R−χ_{p,R}c_R on E∩supp ν with |W_R| ≤ C and*
 (1.1) |W_R(x)| ≤ C𝖣(R)+CΣ_{i≥0}2^{−i}θ(x,2^{−i}R).
*Proof.* W_R(x) = ∫_{|y−p|<8R}K(x−y)(χ(y)−χ(x))dμ−χ(x){∫_{y∈B,|y−p|≥8R}[K(x−y)−K(p−y)]dμ(y)+(q+F(x)−q′)}; note χ(y) = 0 for |y−p| ≥ 8R, and B(p,8R) ⊂ B.
(i) |x−y| < R: ≤ (C/R)∫_{|x−y|<R}|x−y|^{−2}dμ ≤ (C/R)Σ_i4^{i+1}R^{−2}(2^{−i}R)³θ(x,2^{−i}R) = CΣ_i2^{−i}θ(x,2^{−i}R). |x−y| ≥ R: ≤ R^{−3}μ(B(p,8R)) = 512θ(p,8R) ≤ CD_T(p,R).
(ii) |x−p| ≤ 2R, |y−p| ≥ 8R: |K(x−y)−K(p−y)| ≤ CR|y−p|^{−4}. The shell 2^iR ≤ |y−p| < 2^{i+1}R, i ≥ 3, gives ≤ C2^{−i}θ(p,2^{i+1}R) if 2^{i+1}R ≤ T/4. For the last shell only y ∈ B counts, B ⊂ B(0,T/2), 2^iR > T/8: it gives ≤ CRT^{−4}μ(B(0,T/2)) ≤ C(R/T)θ(0,T/2). Sum: ≤ CD_T(p,R).
(iii) |x| ≤ |p|+2R ≤ 3max(|p|,R). Use the effective field with r = 2max(|p|,R) ≤ T/32: |q+F(x)−q′| ≤ f(r) ≤ 4C_ff(max(|p|,R)) ≤ C𝖣(R).
|W_R| ≤ C, because θ ≤ 1, D_T ≤ 3, f ≤ C_f. ∎

**Lemma 3.** *For 0 < η ≤ 1:* (1.2) ∫|W_R|²dν ≤ C_η𝖣(R)²m_R+Cη𝔽^*(R).
*Proof.* Let x ∈ B(p,2R). Shells and no atoms: θ(x,t) ≤ Σ_{j≥1}2^{−3j}F_{2^{−j}t}(x). So Σ_i2^{−i}θ(x,2^{−i}R) ≤ Σ_{m≥1}2^{−m}(Σ_{j≥1}2^{−2j})F_{2^{−m}R}(x) (put m = i+j; −i−3j = −m−2j) ≤ F_R(x)+2∫_0^R(τ/R)|U_τ(x)|dτ/τ, since F_t = F_R+∫_t^RU_τdτ/τ. Here F_R(x) ≤ R^{−3}μ(B(p,6R)) ≤ C𝖣(R), and for ηR ≤ τ ≤ R, |U_τ(x)| ≤ Cτ^{−3}μ(B(p,6R)) ≤ Cη^{−3}𝖣(R). By Cauchy–Schwarz (∫_0^R(τ/R)dτ/τ = 1) |W_R(x)|² ≤ C_η𝖣(R)²+Cη∫_0^{ηR}|U_τ(x)|²dτ/τ. Integrate over B(p,2R); ν ≤ μ. ∎

## 2. F1′: the constant vector and the iteration

Let P = 80/ε′, m = P+9, Q = 2^m, T_1 = T^{1−ε′/2}, T_2 = T^{1−3ε′/4}; T_1 ≤ T/2^{10}. R is *doubling* if μ(B(p,2R)) ≤ Qμ(B(p,R)) and μ(B(p,R)) > 0.

**Lemma 4.** *Let R ≤ T_2, m_R > 0, and let R′ = 2^jR be the first doubling radius, j ≥ 0; suppose 6R′ ≤ T_1. Then for 0 < η ≤ 1*
 |c_R|²m_R ≤ C_{η,m}𝖣(R)³R³+C_mη2^{−mj}𝔽^*(R′).
*Proof.* (a) m_R ≤ Q^{1−j}μ(B(p,R′)): for j ≥ 1, μ(B(p,2^{i+1}R)) > Qμ(B(p,2^iR)), 1 ≤ i < j (also if the right side is 0); for j = 0 it is doubling.
(b) |c_R−c_{R′}| ≤ ∫_{8R≤|y−p|<8R′}|y−p|^{−3}dμ ≤ 8Σ_{i=3}^{j+2}θ(p,2^{i+1}R) ≤ CΣ_i2^{i}D_T(p,R) ≤ C2^j𝖣(R).
(c) By ∫V dν = 0 at R′: |c_{R′}|μ(B(p,R′)) ≤ |c_{R′}|∫χ_{p,R′}²dμ = |∫W_{R′}dν_{R′}| ≤ (∫|W_{R′}|²dν_{R′})^{1/2}(Qμ(B(p,R′)))^{1/2}, so |c_{R′}|²μ(B(p,R′)) ≤ Q∫|W_{R′}|²dν_{R′}.
(d) By (0.1), μ(B(p,R′)) ≤ C2^{4j}R³𝖣(R), 𝖣(R′)²m_{R′} ≤ C2^{4j}𝖣(R)²·C2^{4j}R³𝖣(R) = C2^{8j}𝖣(R)³R³. So with (1.2)
 |c_R|²m_R ≤ C2^{2j}𝖣(R)²Q^{1−j}2^{4j}R³𝖣(R)+2Q^{2−j}{C_η2^{8j}𝖣(R)³R³+Cη𝔽^*(R′)}.
Q^{−j} = 2^{−mj}, m ≥ 9: the powers 2^{(6−m)j} and 2^{(8−m)j} are ≤ 1. (For s = 2 they are 2^{(5−m)j}, 2^{(7−m)j}.) ∎

**Proposition 5 (F1′, for every centre).** *Let 0 < ε′ < ½. For T ≥ T_0, |p| ≤ T/2^{13}, 0 < R ≤ T^{1−ε′}: 𝔽(R) ≤ C𝖣(R)³R³.*
*Proof.* Let G(R) = 𝔽(R)/(𝖣(R)³R³); 𝖣(R) > 0 by (0.2).
*(a) Doubling radius with 6·2^jR ≤ T_1, R ≤ T_2.* Lemmas 1–4, m_R ≤ CR³𝖣(R), 𝔽^*(ρ) ≤ 𝔽(6ρ), and 𝖣(6·2^jR)³(6·2^jR)³ ≤ C2^{(6+3)j}𝖣(R)³R³ give
 G(R) ≤ C_{η,m}+C_mη{G(6R)+2^{−(m−9)j}G(6·2^jR)}.
Fix η with C_mη ≤ ¼6^{−P}. As m−9 = P, for H(R) := R^{−P}G(R): H(R) ≤ C_*R^{−P}+½sup{H(ρ): 6R ≤ ρ ≤ T_1}.
*(b) No such radius, m_R > 0, R ≤ T_2.* The 2^iR ≤ T_1/6 are at least log_2(T_1/(6R)) many and not doubling, so m_R ≤ C_m(R/T_1)^mT³. *Crude bound for V:* |V| ≤ C+|c_R|, |c_R| ≤ |q′|+C(1+log(T/R)); |q−q′| ≤ C_f (x = 0 ∈ E, F(0) = 0), and |q| ≤ C_μ(1+log T) (test (LE) with a cut-off that is 1 on B(0,1), 0 off B(0,2), times a unit vector: |q|μ(B(0,1)) ≤ C(1+log T)). So |V| ≤ C_μΛ, Λ := 1+log T+log^+(1/R), and with (0.2)
 G(R) ≤ C_μΛ²m_R/(R⁶T^{−12}) ≤ C_{μ,m}Λ²(R/T_1)^{m−6}T^{15} (T_1 ≥ 1).
Since R/T_1 ≤ T^{−ε′/4}, (R/T_1)Λ² ≤ C_μ and ε′(m−7)/4 > 20, G(R) ≤ 1 for T ≥ T_0. If m_R = 0, 𝔽(R) = 0.
*(c) Crude bound for all R ≤ T_1:* G(R) ≤ C_μΛ²·8R³/(R⁶T^{−12}) = C_μΛ²R^{−3}T^{12}; for T_2 ≤ R ≤ T_1 this is ≤ T^{13}.
*(d) End.* Let S(ρ) = sup{H(R): ρ ≤ R ≤ T_1}, finite by (c). By (a), (b) H(R) ≤ (C_*+1)R^{−P}+½S(ρ) for ρ ≤ R ≤ T_2; by (c) H(R) ≤ T_2^{−P}T^{13} for R ≥ T_2. So S(ρ) ≤ max{2(C_*+1)ρ^{−P},T_2^{−P}T^{13}}, and for R ≤ T^{1−ε′}: G(R) ≤ R^PS(R) ≤ max{2(C_*+1),T^{13−Pε′/4}} ≤ 2C_*+3, because Pε′/4 = 20. ∎
For p = 0 this is F1′, for all 0 < R ≤ T^{1−ε′}.

## 3. F1: the small gain

Fix p, |p| ≤ T/2^{13}, and ε′. Let h(r) = rθ(p,r), E(r) = r𝖣(r); so h(r)³ = θ(p,r)³r³ = θ(p,r)²μ(B(p,r)), h ≤ E, and Proposition 5 with ε′/2 in place of ε′ says 𝔽(R) ≤ CE(R)³ for R ≤ T^{1−ε′/2}. (For s = 2 the corresponding quantity is r^{2/3}𝖣(r); for s = 3 the exponent s/3 is 1.)

**(a) Dichotomy.** *There are absolute constants L ∈ ℕ, L ≥ 3, and C, with Λ := 2^L/5, such that for 2^LR ≤ T/8*
 (3.1) h(R)³ ≤ ½h(2^LR)³+C𝖧(R), 𝖧(R) := ∫_{B(p,R)}∫_0^{ΛR}min{1,(τ/R)³}|U_τ(x)|²(dτ/τ)dμ(x).
*Proof.* Let x ∈ B(p,R). As B(p,R) ⊂ B(x,2R), θ(p,R) ≤ 8θ(x,2R) ≤ 8Σ_{j≥1}2^{−3j}F_{2^{1−j}R}(x), and F_t(x) = F_{ΛR}(x)+∫_t^{ΛR}U_τdτ/τ, F_{ΛR}(x) ≤ (ΛR)^{−3}μ(B(x,4ΛR)) ≤ 125θ(p,5ΛR) = 125θ(p,2^LR). Moreover Σ_{j≥1,2^{1−j}R≤τ}2^{−3j} ≤ min{1,(τ/R)³}. So, with an absolute constant C_3,
 θ(p,R) ≤ C_3θ(p,2^LR)+C_3∫_0^{ΛR}min{1,(τ/R)³}|U_τ(x)|dτ/τ.
If the first term is ≥ ½θ(p,R), then h(R)³ ≤ 8C_3³R³θ(p,2^LR)³ = 8C_3³2^{−3L}h(2^LR)³. Otherwise, by Cauchy–Schwarz, θ(p,R)² ≤ C_L∫_0^{ΛR}min{1,(τ/R)³}|U_τ(x)|²dτ/τ for all x ∈ B(p,R); integrate over B(p,R): h(R)³ ≤ C_L𝖧(R). Fix L with 8C_3³2^{−3L} ≤ ½. (If μ(B(p,R)) = 0, h(R) = 0.) ∎

**(b) Summation.** Let 0 < ρ ≤ T^{1−ε′}, R_i = 2^{−i}ρ. *Then Σ_{i≥0}h(R_i)³ ≤ CE(ρ)³.*
*Proof.* For fixed τ, Σ_{i: ΛR_i≥τ}min{1,(τ/R_i)³} ≤ 8/7+log_2Λ+1. As x ∈ B(p,ρ), τ ≤ Λρ in all 𝖧(R_i), Σ_i𝖧(R_i) ≤ C𝔽^*(Λρ) ≤ C𝔽(6Λρ) ≤ CE(6Λρ)³ ≤ CE(ρ)³ (6Λρ ≤ T^{1−ε′/2} for large T; (0.1)). Also Σ_ih(2^LR_i)³ ≤ Σ_ih(R_i)³+Σ_{l=1}^Lh(2^lρ)³ ≤ Σ_ih(R_i)³+CE(ρ)³. The sum Σ_ih(R_i)³ ≤ ΣR_i³ is finite, so (3.1) gives the claim. ∎

**(c) From h to E.** *Σ_{i≥0}E(R_i)³ ≤ C_4E(ρ)³ for all 0 < ρ ≤ T^{1−ε′}, with C_4 > 1 depending on d, Φ, χ, ε′, C_f, C_f′.*
*Proof.* Let r = R_i. The terms of r𝖣(r) are:
- 2^jr = R_{i−j}, j ≤ i: 2^{−j}rθ(p,R_{i−j}) = 2^{−j}2^{−j}h(R_{i−j}) = 4^{−j}h(R_{i−j});
- 2^jr = 2^lρ ≤ T/4, l = j−i ≥ 1: 2^{−i−l}2^{−i}ρθ(p,2^lρ) = 4^{−i}ρ·2^{−l}θ(p,2^lρ), in total ≤ 4^{−i}E(ρ);
- r(r/T)θ(0,T/2) = 4^{−i}ρ(ρ/T)θ(0,T/2) ≤ 4^{−i}E(ρ);
- C_f′rf(max(|p|,r)) ≤ 2^{−i}C_f′ρf(max(|p|,ρ)) ≤ 2^{−i}E(ρ), as f is non-decreasing.
So E(R_i) ≤ Σ_{j=0}^i4^{−j}h(R_{i−j})+3·2^{−i}E(ρ). By Hölder's inequality with the weights 4^{−j}, E(R_i)³ ≤ 8Σ_{j=0}^i4^{−j}h(R_{i−j})³+108·8^{−i}E(ρ)³. Sum over i and use (b). ∎

**(d) Decay. Proposition 6 (F1).** *For every ε′ ∈ (0,½), C_f, C_f′ there are β ∈ (0,¼] and C such that for T ≥ T_0, |p| ≤ T/2^{13}, 0 < r ≤ R ≤ T^{1−ε′}: θ(p,r) ≤ 𝖣(r) ≤ C𝖣(R)(R/r)^{1−β}.*
*Proof.* Let 𝒮(ρ) = Σ_{i≥0}E(2^{−i}ρ)³. By (c), 𝒮(ρ) ≤ C_4E(ρ)³ for all ρ ≤ R, so 𝒮(ρ/2) = 𝒮(ρ)−E(ρ)³ ≤ (1−1/C_4)𝒮(ρ). Hence E(2^{−i}R)³ ≤ 𝒮(2^{−i}R) ≤ (1−1/C_4)^iC_4E(R)³. Define β ∈ (0,¼] by 2^{−3β} = max{1−1/C_4,2^{−3/4}}; then E(2^{−i}R) ≤ C2^{−βi}E(R). For 2^{−i−1}R < r ≤ 2^{−i}R, 𝖣(r) ≤ C𝖣(2^{−i}R) (θ(p,2^jr) ≤ 8θ(p,2^j·2^{−i}R) if 2^{j−i}R ≤ T/4, else the bound by 64θ(0,T/2) with weight ≤ 8r/T as in (0.1); f is monotone). So r𝖣(r) ≤ C(r/R)^βR𝖣(R), which is the second inequality. The first one is the term j = 0 of D_T(p,r). ∎

**What was not needed.** The hypothesis M ≤ C_*T^g, g < 5/3, is not used; T only has to be large, depending on μ, ε′, C_f, C_f′ (through c_μ in (0.2) and C_μ in the crude bound of V). β and C do not depend on μ, p, T or f, only on C_f, C_f′, ε′, d, Φ, χ. No extra hypothesis is needed for F1 or F1′.

## 4. The changed exponents (s = 2 → s = 3), each one checked

| place | s = 2 | s = 3 |
|---|---|---|
| kernel, potential | |v|^{−2}, |v|^{−1} | |v|^{−3}, |v|^{−2} |
| difference of kernels | CR|y−p|^{−3} | CR|y−p|^{−4} |
| shells: θ(x,t) ≤ Σ2^{−sj}F_{2^{−j}t} | 2^{−2j} | 2^{−3j}; the sum over j in Lemma 3 is Σ2^{−(s−1)j} |
| μ(B(p,λR)) ≤ Cλ^{s+1}R^s𝖣(R) | λ³ | λ⁴ |
| Lemma 4, powers of 2^j | 5−m, 7−m | 6−m, 8−m |
| 𝖣³R^s at 6·2^jR | 2^{8j} | 2^{9j}, so m = P+9 |
| dichotomy: 2^{−sL} | 4^{−L} | 8^{−L} |
| scale-invariant quantity r^{s/3}𝖣(r) | r^{2/3}𝖣 | r𝖣 |
| exponent in F1: s/3−β | 2/3−β | 1−β |

*The condition s ≤ 3* is used once, in [B, Proposition 3] (positivity of the form in every dimension d > s); s = 3 is the last admissible value, and d ≥ 5 is not needed for F1, F1′ (d > 3 suffices).

## 5. Check of the quoted inequality at the end point s = 3

Everything rests on [B, Proposition 3] at s = 3, the last admissible order; so I went through its positivity part ([B], Lemma 10) for s = 3. There τ₀ = a−b = e−c = (s+1)/2 = 2.
- l ≥ 2: 0 < A < θ(b+τ₀)−θ(b) = arg(b+iy)+arg(b+1+iy) < π; τ₀ = 2 is allowed, because the subtracted integral is positive.
- l = 0, 1: a = b+2 gives θ(a)−θ(b+1) = arg(b+1+iy), so (7) there holds; for l = 1 the first bracket is negative; for l = 0 it is ≤ |β|y/(y²+1/16) and is dominated by θ(e)−θ(c) ≥ 2arctan(y/e), by the choice |β| < β₁ ≤ (1/64)arctan(2/(d+2)). The lower bound (6) uses only that θ′ decreases.
- The lower bound for m_0 is uniform for β → 0−, which is what the limit κ → 0− needs.
So the end point is covered, for every d > 3. (Evidence only: own program, s = 3, 23 dimensions 4 ≤ d ≤ 200, l ≤ 40, three values of β, 10⁻⁴ ≤ y ≤ 10³: A stays in (0,π), and the bound (8) for l = 0 holds, with positive slack everywhere.)

*Remark on the cut-off.* The statements file says only χ = 1 on B(0,1), χ = 0 off B(0,2). I assume that χ is Lipschitz with values in [0,1]; the constants depend on its Lipschitz constant. For a cut-off that is not Lipschitz the integral defining V need not converge.

**Final verdict (7:43 AM PT): F1′ PROVED, F1 PROVED.** Quoted: [B, Proposition 3] only. No extra hypothesis on μ, M or f.
