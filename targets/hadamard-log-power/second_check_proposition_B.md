Curated by Paata Ivanisvili

# Second check of Proposition B (by-product for N133), `audit_hostile_A.md`, Section 7

Object: `targets/hadamard-log-power/audit_hostile_A.md`, md5 f0f828fcd9bb981be9ab42e71f088a41, lines 107–116. Work: 22 December 2026, from 01:17 PT.

**Statement.** Λ ⊂ ℤ, L²_Λ = {f ∈ L²(𝕋) : spec f ⊂ Λ}, C(E,Λ) is the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|², f ∈ L²_Λ, and R(Λ) = sup_{r≠0} card{(λ,λ') ∈ Λ² : λ−λ' = r}. A set E' with |E'| > 0 has at most N bad directions if there is a subspace V ⊂ L²_Λ, dim V ≤ N, with ∫_{E'}|g|² ≥ (|E'|/2)‖g‖² for all g ∈ L²_Λ, g ⊥ V.

**Proposition B.** If every E' has at most N(|E'|) bad directions, N non-increasing, then log C(E,Λ) ≤ CΣ_{j≥0, ν_j≤1}(N(ν_j/4) + log(2/ν_j))², ν_j = 2^j|E|. Hence (i) log C(E,Λ) ≤ CR(Λ)²/|E|² if 1 ≤ R(Λ) < ∞, and (ii) log C(E,Λ) ≤ C(p)R(Λ)²K⁴/|E|^{4/p} if moreover ‖g‖_p ≤ K‖g‖_2 for all g with spectrum in {λ−λ' : λ ≠ λ'}, p > 2.

## 1. Own proof (written down before the printed proof was read)

*What I had seen before:* the statement, and by accident the first line of the printed proof (n ≈ 2N(|E|/4) + 2log(2/|E|), c_0 = 1/(16n), the words δ_*, E_1, E_2, "as in Proposition 5.2"). The proof below is a different one. It gives N(ν_j/2) in place of N(ν_j/4).

Notation: functions and sets on 𝕋 = ℝ/ℤ are extended 1-periodically; ‖·‖ is the norm of L²(𝕋); C denotes absolute constants. The only black box is **Nazarov's lemma** (Algebra i Analiz 5 (1993), Theorem 1.5): if p(s) = Σ_{l≤m}c_le^{iα_ls} with real α_l, I is an interval and G ⊂ I, |G| > 0, then sup_I|p| ≤ (A|I|/|G|)^{m−1}sup_G|p|.
Applied to {s ∈ G : |p|² ≤ (2/|G|)∫_G|p|²} it gives

(1.1)  ∫_I|p|² ≤ (C_0|I|/|G|)^{2m}∫_G|p|².

### Lemma 1 (one window, arbitrary subsets)

Let f ∈ L²(𝕋), f ≠ 0, 0 < δ ≤ 4, n ≥ 1, κ ≥ 0, and suppose that for all s_0,…,s_n ∈ [0,δ] there is a ∈ ℂ^{n+1}, |a| = 1, with ‖Σa_kf(·+s_k)‖ ≤ κ. Let E ⊂ 𝕋, 0 < γ ≤ 1, Y = {y ∈ 𝕋 : |{s ∈ [0,δ] : y+s ∈ E}| ≥ γδ}. Then

    (1/δ)∫_Y∫_0^δ|f(y+s)|² ds dy ≤ (C/γ)^{Cn}(∫_E|f|² + κ²).

*Proof.* Let v_s = f(·+s) ∈ L²(𝕋), and let D_m(s_1,…,s_m) be the Gram determinant of v_{s_1},…,v_{s_m} (D_0 = 1). It is continuous.

*(a)* If s_0,…,s_n ∈ [0,δ], some |a_i| ≥ (n+1)^{−1/2}, so the distance of v_{s_i} from the span of the others is at most (n+1)^{1/2}κ, and D_{n+1}(s_0,…,s_n) ≤ (n+1)κ²·max_iD_n(s_0,…,ŝ_i,…,s_n). Let m ≤ n be maximal with D_m ≢ 0 on [0,δ]^m; m ≥ 1. If m < n, then D_{m+1} ≡ 0. So in all cases, for all points in [0,δ],

(1.2)  D_{m+1}(s_0,…,s_m) ≤ (n+1)κ²·max_iD_m(s_0,…,ŝ_i,…,s_m).

*(b)* Let G ⊂ [0,δ], |G| ≥ γ'δ, 1 ≤ l ≤ m+1, s_2,…,s_l fixed. Then

(1.3)  ∫_0^δD_l(s,s_2,…,s_l) ds ≤ (C_0/γ')^{2l}∫_GD_l(s,s_2,…,s_l) ds.

Indeed ⟨v_s,v_{s'}⟩ = Σ_λ|f̂(λ)|²e^{2πiλ(s−s')}, and by the Cauchy–Binet formula D_l(s_1,…,s_l) = (1/l!)Σ_{λ_1,…,λ_l}Π|f̂(λ_i)|²·|det(e^{2πiλ_is_k})|². As a function of s_1 every determinant is an exponential sum with at most l real frequencies; use (1.1) for each term.

*(c) Fixed nodes.* Let s* ∈ [0,δ]^m be a maximum point of D_m, W = span{v_{s*_k}}, w_1,…,w_m an orthonormal basis of W consisting of fixed linear combinations of the v_{s*_k}, and ρ(y) = Σ|w_i(y)|², so ∫_𝕋ρ = m. For s ∈ [0,δ] let Σ_kβ_k(s)v_{s*_k} be the projection of v_s to W and e*_s(y) = f(y+s) − Σβ_k(s)f(y+s*_k). By Cramer's rule and the Cauchy–Schwarz inequality for Gram determinants,
|β_k(s)|² ≤ D_m(s* with s*_k replaced by s)/D_m(s*) ≤ 1, and ‖e*_s‖² = D_{m+1}(s,s*)/D_m(s*) ≤ (n+1)κ² by (1.2). So η(y)² := (1/δ)∫_0^δ|e*_s(y)|² ds satisfies ∫_𝕋η² ≤ (n+1)κ².

*(d) Nodes that depend on y.* Let y ∈ Y, G_y = {s ∈ [0,δ] : y+s ∈ E}, i(y) = ∫_{G_y}|f(y+s)|² ds, and let G be the set of all s ∈ G_y with |f(y+s)|² ≤ 4i(y)/(γδ) and |e*_s(y)|² ≤ 4η(y)²/γ. Then |G| ≥ γδ/2. By (1.3), D_m does not vanish almost everywhere on G^m, so there is σ ∈ G^m with D_m(σ) ≥ ½sup_{G^m}D_m > 0. For s ∈ [0,δ] let Σ_jb_j(s)v_{σ_j} be the projection of v_s to the span of the v_{σ_j}, and e_s = v_s − Σ_jb_j(s)v_{σ_j}. As in (c), and by (1.3) and (1.2) (all points in G),

    ∫_0^δ|b_j(s)|² ds ≤ ∫_0^δD_m(σ with σ_j replaced by s) ds/D_m(σ) ≤ (2C_0/γ)^{2m}∫_GD_m(σ with σ_j replaced by s) ds/D_m(σ) ≤ 2δ(2C_0/γ)^{2m},
    ∫_0^δ‖e_s‖² ds = ∫_0^δD_{m+1}(s,σ) ds/D_m(σ) ≤ (2C_0/γ)^{2m+2}∫_GD_{m+1}(s,σ) ds/D_m(σ) ≤ 2δ(n+1)κ²(2C_0/γ)^{2m+2}.

*(e) Evaluation at y.* By the definition of e*, for every y and s

    f(y+s) = Σ_jb_j(s)f(y+σ_j) + u_s(y) + e*_s(y) − Σ_jb_j(s)e*_{σ_j}(y),   u_s = Σ_k[β_k(s) − Σ_jb_j(s)β_k(σ_j)]v_{s*_k} ∈ W.

Here u_s = e_s − e*_s + Σ_jb_j(s)e*_{σ_j}, so ‖u_s‖ ≤ ‖e_s‖ + (1+Σ_j|b_j(s)|)(n+1)^{1/2}κ, and |u_s(y)|² ≤ ‖u_s‖²ρ(y), because u_s ∈ W; this bound holds for every choice of σ. Since σ_j ∈ G, |f(y+σ_j)|² ≤ 4i(y)/(γδ) and |e*_{σ_j}(y)|² ≤ 4η(y)²/γ. We square, integrate over s ∈ [0,δ] and use (d):

    (1/δ)∫_0^δ|f(y+s)|² ds ≤ (C/γ)^{Cn}(i(y)/δ + κ²ρ(y) + η(y)²)   (y ∈ Y).

Finally we integrate over Y; ∫_𝕋i(y) dy = δ∫_E|f|², ∫ρ ≤ n, ∫η² ≤ (n+1)κ². (Only the last inequality is integrated, so σ need not depend measurably on y.) ∎

### Lemma 2 (one step)

Let E ⊂ 𝕋, 0 < |E| ≤ 1, f ∈ L²_Λ, f ≠ 0, I = ∫_E|f|², n = max(1,⌊N(|E|/2)⌋). Then either ‖f‖² ≤ (Cn/|E|)^{Cn}I, or there are an integer j ≥ 0 and a set E⁺ ⊃ E with

    |E⁺| ≥ |E|(1 + c2^j/((j+1)²n)),   ∫_{E⁺}|f|² ≤ exp(Cn(j+1) + C log(2n/|E|))·I,   2^j ≤ C(j+1)²n/|E|.

*Proof.* Let ω(s) = |E∖(E−s)|. This is continuous, ω(0) = 0 and ω(s+s') ≤ ω(s)+ω(s'). Let δ_* be the largest δ ∈ [0,1] with ω ≤ |E|/(16n) on [0,δ]. Then ω ≤ |E|/(4n) on [0,4δ_*]. For s_0,…,s_n ∈ [0,4δ_*] the set E' = ∩_k(E−s_k) has measure at least |E| − (n+1)|E|/(4n) ≥ |E|/2, so it has at most n bad directions, and there is a unit vector a such that
g = Σa_kf(·+s_k) ∈ L²_Λ is orthogonal to V_{E'}. Hence ‖g‖² ≤ (4/|E|)∫_{E'}|g|² ≤ (4/|E|)Σ_k∫_{E'}|f(x+s_k)|² dx ≤ κ² := 4(n+1)I/|E|. So Lemma 1 can be used for every δ ≤ 4δ_*.

*If δ_* = 1,* use Lemma 1 with δ = 1, γ = |E|, Y = 𝕋. This is the first alternative.

*If δ_* < 1,* then ω(δ_*) = |E|/(16n). Let B = {x ∈ E : x+δ_* ∉ E}, |B| = |E|/(16n), and α(x) = (1/(2δ_*))|{s ∈ [−δ_*,δ_*] : x+s ∈ E}|. For almost every x ∈ B we have α(x) > 0. Let B_j = {x ∈ B : 2^{−j−1} < α(x) ≤ 2^{−j}}. There is j with |B_j| ≥ c(j+1)^{−2}|B|. Let N_j be the union of the arcs (x−δ_*,x+δ_*), x ∈ B_j.
Let δ = 4δ_*, γ = 2^{−j−2}, and Y as in Lemma 1. If x ∈ B_j and y ∈ [x−2δ_*,x−δ_*], then [y,y+δ] ⊃ [x−δ_*,x+δ_*], and this interval contains E-mass > 2^{−j}δ_* = γδ; so y ∈ Y. If z ∈ [x−δ_*,x+δ_*], then z ∈ [y,y+δ] for all these y. So θ(z) := (1/δ)∫_0^δ1_Y(z−s) ds ≥ 1/4 on N_j ∪ (B_j+δ_*), and by Lemma 1

    ∫_{N_j∪(B_j+δ_*)}|f|² ≤ 4∫_𝕋θ|f|² = (4/δ)∫_Y∫_0^δ|f(y+s)|² ds dy ≤ (C2^j)^{Cn}(1+4(n+1)/|E|)I.

Let E⁺ = E ∪ N_j ∪ (B_j+δ_*). *Gain.* B_j+δ_* is disjoint from E, so |E⁺∖E| ≥ |B_j|; this suffices for j ≤ 1. Let j ≥ 2. If 2δ_* < 1, a compact part of N_j is covered by finitely many of the arcs, and in a minimal subcover no point lies in three arcs; hence |E∩N_j| ≤ 2^{−j}·2|N_j|. If 2δ_* ≥ 1, then N_j = 𝕋 (up to one point) and |E| ≤ 2δ_*α(x) ≤ 2^{1−j}. In both cases
|E∩N_j| ≤ 2^{1−j}|N_j| ≤ ½|N_j|. Since B_j ⊂ E∩N_j, it follows that |N_j| ≥ 2^{j−1}|B_j| and |N_j∖E| ≥ 2^{j−2}|B_j|. So |E⁺∖E| ≥ c2^j(j+1)^{−2}|E|/n, and 2^{j−1}|B_j| ≤ |N_j| ≤ 1 gives the bound for 2^j. ∎

### Conclusion

Start with E and apply Lemma 2 repeatedly. Let ν = ν_i, n_ν = max(1,N(ν/2)), and consider the steps that start from sets with measure in [ν,2ν). A step with index j multiplies the measure by at least 1+x_j, x_j = c2^j/((j+1)²n_ν), and costs (in log of the constant) at most K_j = Cn_ν(j+1) + C log(2n_ν/ν). For all steps in this range except the last one, 1+x_j < 2, and Σlog(1+x_j) ≤ log 2, so Σx_j ≤ 1. Their total cost is at most
max_jK_j/x_j ≤ C max_j(j+1)²2^{−j}n_ν[n_ν(j+1)+log(2n_ν/ν)] ≤ Cn_ν(n_ν+log(2n_ν/ν)). The last step costs at most Cn_ν(j+1)+C log(2n_ν/ν) with j ≤ C log(2n_ν/ν). Together at most C(N(ν/2)+log(2/ν))². The process stops, because every step multiplies the measure by a factor bounded away from 1 and the measure is at most 1; the final application of the first alternative costs Cn log(Cn/|E|), which is of the same order. Hence

    log C(E,Λ) ≤ CΣ_{i≥0, ν_i≤1}(N(ν_i/2) + log(2/ν_i))².                                   (1.4)

This is Proposition B, since N(ν/2) ≤ N(ν/4).

**(i)** The compression of multiplication by χ_{E'} to L²_Λ has the matrix (χ̂_{E'}(λ−λ')) in the basis of the exponentials, with diagonal |E'|. The Hilbert–Schmidt norm of the off-diagonal part satisfies Σ_{λ≠λ'}|χ̂_{E'}(λ−λ')|² ≤ R(Λ)Σ_{r≠0}|χ̂_{E'}(r)|² ≤ R(Λ)|E'|. So at most R(Λ)|E'|/(|E'|/2)² = 4R(Λ)/|E'| eigenvalues are smaller than |E'|/2, N(ν) = 4R(Λ)/ν, and (1.4) is at most
CΣ_i(R/ν_i + log(2/ν_i))² ≤ C(R²/|E|² + log³(2/|E|)) ≤ CR²/|E|².

**(ii)** Now only r ∈ D := {λ−λ' : λ ≠ λ'} occur, and Σ_{r∈D}|χ̂_{E'}(r)|² = sup|∫χ_{E'}g|² over g with spectrum in D (up to a reflection; D = −D) and ‖g‖_2 ≤ 1, hence ≤ K²|E'|^{2−2/p}. So N(ν) = 4RK²ν^{−2/p}, with RK² ≥ 1, and (1.4) is at most C(p)(R²K⁴|E|^{−4/p} + log³(2/|E|)) ≤ C(p)R²K⁴|E|^{−4/p}. ∎

All constants are absolute (in (ii) they depend on p only); Λ enters only through N.
