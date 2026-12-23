Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): three additional statements on bumps for measures

Read in the repository: only `blind_statements_A.md` and my own first report `blind_reconstruction_A.md`. The audit file was not opened. Notation as in the statements file: D(μ,ν) is the bump condition of Theorem 1, ⟨fμ⟩_Q = |Q|^{−1}∫_Q f dμ, all measures are locally finite positive Borel measures, cubes are half-open.

Saved: December 21, 2026, 23:03 PT.

## 0. Verdicts

| Claim | Verdict | Comment |
|---|---|---|
| (A1) transference | VALID | for a finite system of lattices with the covering property (C) of 2.1, as the 3^n lattices of the Three Lattice Theorem; C does not depend on p. For an arbitrary finite system, for instance one lattice, it is false (2.3), so (C) must be part of the statement |
| (A2) one atom | VALID | the hypothesis η_{k+1} ≥ η_k/4 is not needed for the claims; with it the converse is also true: D(μ,ν) < ∞ for some admissible pairs if and only if Ση_k^{1/2} < ∞ (3.4) |
| (A3) one logarithm in total | VALID, both parts | quantitative form: norm ≤ C(n,χ,C_T,ε)K^{1/2}, K = the supremum in (A3); the products are read as 0 if μ(Q)ν(Q) = 0 |

## 1. Facts used

A family S of cubes is η-sparse if there are pairwise disjoint measurable sets E_Q ⊂ Q (Q ∈ S) with |E_Q| ≥ η|Q|. A subfamily S of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{Q∈S,Q⊂R}|Q| ≤ Λ|R| for all R ∈ 𝒟. An η-sparse subfamily of 𝒟 is 1/η-Carleson.

(F1) Let K_δ(x,y) = K(x,y)χ(|x−y|/δ) and T_δF(x) = ∫K_δ(x,y)F(y)dy. K_δ is bounded and uniformly continuous on R^n×R^n, and T_δ is a Calderón–Zygmund operator on L²(dx) with constants uniform in δ (first report, Lemma 3). So by Lerner's Theorem 3.1 (New York J. Math. 22 (2016)), for every bounded F with compact support there is an η_n-sparse family S of cubes with |T_δF| ≤ C_2Σ_{Q∈S}⟨|F|⟩_Q1_Q Lebesgue-a.e., C_2 = C_2(n,χ,C_T).

(F2) A. K. Lerner, F. Nazarov, Expo. Math. 37 (2019), checked in the source: a Λ-Carleson subfamily of a dyadic lattice is 1/Λ-sparse (Lemma 6.3); for m ≥ 2 it is a union of m families that are (1+(Λ−1)/m)-Carleson (Lemma 6.6).

(F3) For a dyadic lattice, a measure σ, a finite family F of its cubes and h ≥ 0 let h^∗(x) = max{σ(Q)^{−1}∫_Q h dσ : x ∈ Q ∈ F, σ(Q) > 0}. Then ‖h^∗‖_{L²(σ)} ≤ 2‖h‖_{L²(σ)} (Doob's inequality, no hypothesis on σ).

## 2. (A1)

**2.1. The system of lattices.** Let 𝒟^{(1)},…,𝒟^{(M)} be dyadic lattices with

(C) every cube Q ⊂ R^n lies in a cube R of one of the lattices with ℓ(R) ≤ c_0ℓ(Q).

The 3^n lattices of the Three Lattice Theorem satisfy (C) with c_0 = 3. Let η_0 ∈ (0,1) be the fixed sparseness and N the supremum in (A1).

**2.2. Proof.** Let f, g be bounded Borel functions with compact supports and B(f,g) = ∫T_{μ,δ}f·g dν = ∬K_δ(x,y)f(y)g(x)dμ(y)dν(x). For ε > 0 let G_ε be the grid of the cubes ε(m+[0,1)^n), m ∈ Z^n, f_ε = Σ_{P∈G_ε}|P|^{−1}(∫_P f dμ)1_P, g_ε = Σ_{P∈G_ε}|P|^{−1}(∫_P g dν)1_P. Then B_ε := ∫T_δf_ε·g_ε dx = ∬K_δ^ε f(y)g(x)dμ(y)dν(x), where K_δ^ε(x,y) is the mean of K_δ over P′×P, x ∈ P′ ∈ G_ε, y ∈ P ∈ G_ε. By uniform continuity B_ε → B(f,g) as ε → 0. By (F1) with F = f_ε (the exceptional null set is integrated against g_ε dx)

  |B_ε| ≤ C_2Σ_{Q∈S}⟨|f_ε|⟩_Q⟨|g_ε|⟩_Q|Q|, S an η_n-sparse family of cubes.

Let Q^♯ = 3Q if ℓ(Q) > ε, and Q^♯ = 3P_Q if ℓ(Q) ≤ ε, where P_Q ∈ G_ε contains the center of Q (3Q, 3P_Q are concentric). In both cases Q ⊂ Q^♯ and every grid cube that meets Q lies in Q^♯. So ∫_Q|f_ε|dx ≤ ∫_{3Q}|f|dμ in the first case, |f_ε| ≤ ε^{−n}∫_{3P_Q}|f|dμ on Q in the second, and in both cases ⟨|f_ε|⟩_Q ≤ 3^n⟨|f|μ⟩_{Q^♯}, ⟨|g_ε|⟩_Q ≤ 3^n⟨|g|ν⟩_{Q^♯}. By (C) choose j(Q) and R_Q ∈ 𝒟^{(j(Q))} with Q^♯ ⊂ R_Q, ℓ(R_Q) ≤ c_0ℓ(Q^♯). For R ∈ 𝒟^{(j)} all Q ∈ S with j(Q) = j, R_Q = R lie in R, so the sum of their measures is at most η_n^{−1}Σ|E_Q| ≤ η_n^{−1}|R|. Therefore

  |B_ε| ≤ (3c_0)^{2n}C_2η_n^{−1}Σ_{j=1}^MΣ_{R∈𝓡_j∪𝓡′_j}|R|^{−1}∫_R|f|dμ∫_R|g|dν,  (2.1)

𝓡_j = {R_Q : Q ∈ S, ℓ(Q) > ε, j(Q) = j}, 𝓡′_j = {R_Q : Q ∈ S, ℓ(Q) ≤ ε, j(Q) = j}.

*𝓡_j.* For R ∈ 𝓡_j choose one Q(R) ∈ S with ℓ(Q(R)) > ε, R_{Q(R)} = R. Then ℓ(R) ≤ 3c_0ℓ(Q(R)), so the sets E_{Q(R)} ⊂ R are disjoint and |E_{Q(R)}| ≥ η_1|R|, η_1 = η_n(3c_0)^{−n}. So 𝓡_j is 1/η_1-Carleson. By (F2) it is a union of m = m(n,c_0,η_0) families that are 1/η_0-Carleson, hence η_0-sparse. The sum over 𝓡_j in (2.1) is at most mN‖f‖_{L^p(μ)}‖g‖_{L^{p′}(ν)}.

*𝓡′_j.* Here 3ε ≤ ℓ(R) ≤ 3c_0ε, so these cubes belong to at most 1+log_2c_0 generations of 𝒟^{(j)}. The cubes of one generation are disjoint, i.e. they form an η_0-sparse family (E_R = R). The sum over 𝓡′_j is at most (1+log_2c_0)N‖f‖_{L^p(μ)}‖g‖_{L^{p′}(ν)}.

So |B_ε| ≤ CN‖f‖_{L^p(μ)}‖g‖_{L^{p′}(ν)} with C = (3c_0)^{2n}C_2η_n^{−1}M(m+1+log_2c_0), independent of ε, δ, p, μ, ν. Let ε → 0. The function h = T_{μ,δ}f is bounded and continuous; take g = |h|^{p−2}h̄1_{[−L,L)^n} (0 where h = 0), divide by (∫_{[−L,L)^n}|h|^pdν)^{1/p′} < ∞ and let L → ∞: ‖T_{μ,δ}f‖_{L^p(ν)} ≤ CN‖f‖_{L^p(μ)}. ∎

(If sparseness is defined by |∪{Q′ ∈ S : Q′ ⊊ Q}| ≤ (1−η_0)|Q|, the proof is the same: a (1+θ)-Carleson family has this property with 1−η_0 = θ.)

**2.3. (C) cannot be omitted.** Let n = 1, let the system consist of one dyadic lattice 𝒟 that contains [0,1), hence all [i,i+1), i ∈ Z. Put c_i = i+1/2, m_i = 2^{−i}, h_i = 4^{−i−1}, μ = Σ_{i≥1}m_iδ_{c_i−h_i}, ν = Σ_{i≥1}m_iδ_{c_i+h_i}. If J ∈ 𝒟 charges both measures, then |J| ≥ 1 (if J contains c_i−h_i and c_i+h_i, it is not contained in a half of [i,i+1)). So for each family S ⊂ 𝒟

Σ_{J∈S}|J|^{−1}∫_Jf dμ∫_Jg dν ≤ Σ_{k≥0}2^{−k}Σ_{|J|=2^k}μ(J)^{1/2}ν(J)^{1/2}‖f1_J‖_{L²(μ)}‖g1_J‖_{L²(ν)} ≤ 2‖f‖_{L²(μ)}‖g‖_{L²(ν)},

and N ≤ 2 for p = 2. But for K(x,y) = 1/(x−y), δ = h_i and f = 1_{{c_i−h_i}} we get ‖T_{μ,δ}f‖_{L²(ν)} ≥ m_i^{1/2}·m_i/(2h_i) = 2^{i+1}‖f‖_{L²(μ)}.

## 3. (A2)

**3.1. Boundedness.** T_{μ,δ}f(x) = K_δ(x,0)f(0), ‖f‖_{L²(μ)} = |f(0)|. If Ση_k < ∞, then ‖T_{μ,δ}f‖²_{L²(ν)} ≤ C_K²|f(0)|²Σ_k4^{kn}·4^{−kn}η_k = C_K²Ση_k‖f‖²_{L²(μ)} for every T. Conversely, the kernel x_1|x|^{−n−1} of the first Riesz transform equals |x|^{−n} at x = 2^{−k}e_1. For δ = 2^{−k_0−1} we have χ(2^{−k}/δ) = 1 for k ≤ k_0, so ‖T_{μ,δ}f‖²_{L²(ν)} ≥ |f(0)|²Σ_{k≤k_0}η_k. So if this one operator is bounded, then Ση_k < ∞.

**3.2. D(μ,ν) < ∞ implies Ση_k^{1/2} < ∞.** Let Q_k = [0,2^{1−k})^n, k ≥ 1. Then μ(Q_k) = 1 and 2^{−j}e_1 ∈ Q_k exactly for j ≥ k, so ν(Q_k) = Σ_{j≥k}4^{−jn}η_j. Put t_k = ⟨ν⟩_{Q_k} = 2^{(k−1)n}ν(Q_k). Both measures are purely singular, so β^{(1)}_{Q_k}(μ) = 2^{(k−1)n}ψ_1(2^{(k−1)n}), β^{(2)}_{Q_k}(ν) = t_kψ_2(t_k), whatever A_1, A_2 are. Since ν(Q_k) ≥ 4^{−kn}η_k,

  D(μ,ν) ≥ 4^{(k−1)n}ν(Q_k)ψ_1(2^{(k−1)n})ψ_2(t_k) ≥ 4^{−n}η_kψ_1(2^{(k−1)n})ψ_2(t_k).

By the Cauchy–Schwarz inequality

  Σ_kη_k^{1/2} ≤ (4^nD(μ,ν))^{1/2}(Σ_k1/ψ_1(2^{(k−1)n}))^{1/2}(Σ_k1/ψ_2(t_k))^{1/2}.

The first sum on the right is at most Σ_{i≥0}1/ψ_1(2^i) < ∞. For the second one, η_{j+1} ≤ η_j gives ν(Q_{k+1}) = Σ_{j≥k}4^{−(j+1)n}η_{j+1} ≤ 4^{−n}ν(Q_k), so t_{k+1} ≤ 2^{−n}t_k ≤ t_k/2, and t_1 ≤ 4^{−n}/(1−4^{−n}) ≤ 1/3. So each interval [2^i,2^{i+1}) contains at most one t_k, only i ≤ −2 occur, and there ψ_2(t_k) ≥ ψ_2(2^{i+1}) because ψ_2 is nonincreasing on (0,1]. Hence Σ_k1/ψ_2(t_k) ≤ Σ_{i≤−1}1/ψ_2(2^i) < ∞. ∎

**3.3. η_k = k^{−2}.** This sequence is nonincreasing, η_{k+1}/η_k = (k/(k+1))² ≥ 1/4, Ση_k < ∞ and Ση_k^{1/2} = Σ1/k = ∞. So all T_μ are bounded, and D(μ,ν) = ∞ for all admissible pairs. ∎

**3.4. Remark (converse).** Let also η_{k+1} ≥ η_k/4 and Ση_k^{1/2} < ∞. Then D(μ,ν) ≤ 4/3 for suitable admissible pairs. Put A_1 = A_2 = t,

- ψ_1(t) = (η_1t)^{−1/2} for t < 1, ψ_1(t) = η_k^{−1/2} for 2^{(k−1)n} ≤ t < 2^{kn}, k ≥ 1;
- ψ_2(t) = (t/η_1)^{1/2} for t ≥ 1, ψ_2(t) = η_1^{−1/2} for t_1 < t ≤ 1, ψ_2(t) = η_k^{−1/2} for t_{k+1} < t ≤ t_k, k ≥ 1.

The monotonicity is clear, and Σ_i1/ψ_1(2^i) < ∞. Since 4^{−kn}η_k ≤ ν(Q_k) ≤ (4/3)4^{−kn}η_k, we have t_{k+1} ≥ 2^{−n}(3/16)t_k, so the number of i with 2^i ∈ (t_{k+1},t_k] is bounded and Σ_i1/ψ_2(2^i) < ∞. Let Q charge both measures, k = the least index with 2^{−k}e_1 ∈ Q, ℓ(Q) = 2^{−k}u. Then u > 1, ν(Q) = ν(Q_k), a := ⟨μ⟩_Q = 2^{kn}u^{−n}, b := ⟨ν⟩_Q = 2^nu^{−n}t_k ≤ 1 and ab = u^{−2n}4^{kn}ν(Q_k) ≤ (4/3)η_ku^{−2n}. Moreover ψ_1(a) ≤ η_k^{−1/2}u^{n/2} (as a < 2^{kn} if a ≥ 1, and by the formula if a < 1). If b ≥ t_k, then ψ_2(b) ≤ η_k^{−1/2}; if t_{k+i+1} < b ≤ t_{k+i} with i ≥ 0, then ψ_2(b) = η_{k+i}^{−1/2} ≤ 2^iη_k^{−1/2}, and b ≤ 2^{−ni}t_k gives u ≥ 2^{i+1}; so ψ_2(b) ≤ uη_k^{−1/2} in all cases. Thus the product of the two β is at most (4/3)u^{1−3n/2} ≤ 4/3. ∎

## 4. (A3)

Let L(Q) = 1 + |log⟨μ⟩_Q| + |log⟨ν⟩_Q| and K = sup{⟨μ⟩_Q⟨ν⟩_QL(Q)^{1+ε} : μ(Q)ν(Q) > 0}.

**4.1. Two-weight testing lemma.** Let F be a finite family of cubes of one dyadic lattice, c_Q ≥ 0, and let μ, ν be arbitrary measures. Suppose that for every R ∈ F

  ∫(Σ_{Q∈F,Q⊂R}c_Qμ(Q)1_Q)²dν ≤ B²μ(R), ∫(Σ_{Q∈F,Q⊂R}c_Qν(Q)1_Q)²dμ ≤ B²ν(R).

Then Σ_{Q∈F}c_Q∫_Qf dμ∫_Qg dν ≤ 34B‖f‖_{L²(μ)}‖g‖_{L²(ν)} for f, g ≥ 0.

This is a special case of a published theorem: S. Treil, *A remark on two weight estimates for positive dyadic operators*, Abel Symp. 9 (2015), 185–195 (arXiv:1201.1455), Theorem 2.1, stated there for arbitrary Radon measures μ, ν and 1 < p < ∞ (for p = 2 first in F. Nazarov, S. Treil, A. Volberg, J. Amer. Math. Soc. 12 (1999); for general p in M. Lacey, E. Sawyer, I. Uriarte-Tuero, arXiv:0911.3437). A short proof for p = 2, along the lines of Treil's:

Remove the cubes with μ(Q)ν(Q) = 0 and let ‖f‖_{L²(μ)} = ‖g‖_{L²(ν)} = 1, m_Q = μ(Q)^{−1}∫_Qf dμ, n_Q = ν(Q)^{−1}∫_Qg dν. Let F_1 = {Q ∈ F : m_Q²μ(Q) ≥ n_Q²ν(Q)}. By symmetry it is enough to bound the sum over F_1 by 17B. Let 𝒢 ⊂ F_1 be the smallest family that contains the maximal cubes of F_1 and, with each R, the family ch(R) of the maximal cubes P ∈ F_1, P ⊂ R, with m_P > 2m_R. For Q ∈ F_1 let π(Q) be the minimal cube of 𝒢 that contains Q; then m_Q ≤ 2m_{π(Q)}. We have Σ_{P∈ch(R)}μ(P) ≤ (2m_R)^{−1}∫_Rf dμ = μ(R)/2, so the sets E_R = R∖∪ch(R), R ∈ 𝒢, which are pairwise disjoint, satisfy μ(E_R) ≥ μ(R)/2 (if m_R = 0, then ch(R) = ∅), and by (F3)

  Σ_{R∈𝒢}m_R²μ(R) ≤ 2Σ_{R∈𝒢}∫_{E_R}(f^∗)²dμ ≤ 8.  (4.1)

Let h_R = Σ_{Q∈F_1,π(Q)=R}c_Qμ(Q)1_Q. Then ‖h_R‖_{L²(ν)} ≤ Bμ(R)^{1/2}, and h_R is constant on each P ∈ ch(R). So ∫h_Rg dν = ∫h_Rg_R dν with g_R = g1_{E_R} + Σ_{P∈ch(R)}n_P1_P. As ch(R) ⊂ F_1, ‖g_R‖²_{L²(ν)} ≤ ∫_{E_R}g²dν + Σ_{P∈ch(R)}m_P²μ(P), and Σ_{R∈𝒢}‖g_R‖² ≤ 1+8 = 9 by (4.1). Therefore

Σ_{Q∈F_1}c_Qμ(Q)m_Q∫_Qg dν ≤ Σ_{R∈𝒢}2m_R∫h_Rg_R dν ≤ 2BΣ_{R∈𝒢}m_Rμ(R)^{1/2}‖g_R‖_{L²(ν)} ≤ 2B·8^{1/2}·3 ≤ 17B. ∎

**4.2. Proof of the positive part.** Let 𝒟 be a dyadic lattice and S ⊂ 𝒟 a 1/2-sparse family, so S is 2-Carleson. For m ∈ Z put

  S_m = {Q ∈ S : μ(Q)ν(Q) > 0, 2^{−m} ≤ ⟨μ⟩_Q⟨ν⟩_Q < 2^{1−m}}.

If Q ∈ S_m, then L(Q)^{1+ε} ≤ K2^m, so |log⟨μ⟩_Q| ≤ X_m − 1 and |log⟨ν⟩_Q| ≤ X_m − 1 with X_m = (K2^m)^{1/(1+ε)} ≥ 1.

*Packing.* For R ∈ 𝒟 and i ∈ Z,

  Σ{μ(Q) : Q ∈ S, Q ⊂ R, 2^i ≤ ⟨μ⟩_Q < 2^{i+1}} ≤ 4μ(R).

Indeed, let R_l be the maximal cubes of this family; the sum is at most 2^{i+1}Σ_lΣ_{Q∈S,Q⊂R_l}|Q| ≤ 2^{i+2}Σ_l|R_l| ≤ 4Σ_lμ(R_l). For Q ∈ S_m at most 2(X_m−1)/log 2 + 2 ≤ 3X_m values of i occur, so

  Σ_{Q∈S_m,Q⊂R}μ(Q) ≤ 12X_mμ(R), and in the same way Σ_{Q∈S_m,Q⊂R}ν(Q) ≤ 12X_mν(R).  (4.2)

*Testing.* Let F ⊂ S_m be finite and R ∈ F. Two cubes of F are nested or disjoint, so (Σa_Q1_Q)² ≤ 2Σ_Qa_QΣ_{Q′⊂Q}a_{Q′}1_{Q′}, and with a_Q = ⟨μ⟩_Q

∫(Σ_{Q∈F,Q⊂R}⟨μ⟩_Q1_Q)²dν ≤ 2Σ_{Q∈F,Q⊂R}⟨μ⟩_QΣ_{Q′∈F,Q′⊂Q}⟨μ⟩_{Q′}⟨ν⟩_{Q′}|Q′| ≤ 2^{2−m}Σ_{Q∈F,Q⊂R}⟨μ⟩_Q·2|Q| = 2^{3−m}Σ_{Q∈F,Q⊂R}μ(Q) ≤ 96·2^{−m}X_mμ(R).

The dual inequality is the same with μ and ν exchanged. So Lemma 4.1 with c_Q = |Q|^{−1} and B² = 96·2^{−m}X_m gives, first for finite subfamilies and then for S_m,

  Σ_{Q∈S_m}|Q|^{−1}∫_Qf dμ∫_Qg dν ≤ 34(96·2^{−m}X_m)^{1/2}‖f‖‖g‖ = CK^{1/(2(1+ε))}2^{−mε/(2(1+ε))}‖f‖_{L²(μ)}‖g‖_{L²(ν)}.

*Summation.* S_m = ∅ unless 2^{−m} ≤ K. The sum of 2^{−mε/(2(1+ε))} over the integers m with 2^{−m} ≤ K is at most C_εK^{ε/(2(1+ε))}. Cubes with μ(Q)ν(Q) = 0 contribute 0. So the bilinear form of S has norm at most C_εK^{1/2} on L²(μ)×L²(ν), for every 𝒟 and every 1/2-sparse S ⊂ 𝒟. By (A1) for p = 2, the 3^n lattices of the Three Lattice Theorem and η_0 = 1/2,

  sup_δ‖T_{μ,δ}‖_{L²(μ)→L²(ν)} ≤ C(n,χ,C_T,ε)K^{1/2}. ∎

(The gain over Theorem 1: the number X_m of levels of ⟨μ⟩_Q enters the squared testing constant once. Lemma 1 of the first report, used for both measures, would give the factor X_m in the norm instead of X_m^{1/2}.)

**4.3. ε = 0.** Take μ = δ_0 and ν = Σ_{k≥1}4^{−kn}k^{−1}δ_{2^{−k}e_1}, i.e. η_k = 1/k in (A2). By 3.1 the first Riesz transform gives an operator that is not bounded, since Σ1/k = ∞. Let Q charge both measures and let k be the least index with 2^{−k}e_1 ∈ Q. By convexity Q contains 2^{−j}e_1 for all j ≥ k, so 4^{−kn}/k ≤ ν(Q) ≤ (4/3)4^{−kn}/k, and ℓ(Q) = 2^{−k}u with u > 1. Hence ⟨μ⟩_Q = 2^{kn}u^{−n}, ⟨ν⟩_Q = c2^{−kn}k^{−1}u^{−n} with 1 ≤ c ≤ 4/3 (c depends on k), and

⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|) ≤ (4/3)k^{−1}u^{−2n}(2+2kn log 2+2n log u+log k) ≤ C_nu^{−2n}(1+log u) ≤ C_n.

So the supremum in (A3) with ε = 0 is finite, and T_μ is unbounded. ∎

**4.4. Remarks.**

- For η_k = k^{−2} in (A2) the supremum in (A3) is finite for ε ≤ 1 (the same computation gives the bound C k^{−2}k^{1+ε}). So (A3) covers pairs with D(μ,ν) = ∞ for all admissible pairs. For purely singular measures and ψ_1 = ψ_2 = (1+|log t|)^{1+ε}, D(μ,ν) < ∞ implies the hypothesis of (A3), because 1+x+y ≤ (1+x)(1+y).
- For weights (absolutely continuous measures) (A3) is contained in Theorem 4.1 of A. K. Lerner, Proc. Amer. Math. Soc. 150 (2022), 1197–1208 (arXiv:2008.05866), for p = 2: with ψ(t) = (1+|log t|)^{1+ε/2} and φ(t) = (1+log t)² the function ν_2 there satisfies ν_2(t) ≤ C_ε(1+|log t|)^{1+ε}, so both separated conditions of that theorem follow. For arbitrary measures I found no published statement; the proof in 4.2 uses only (A1), the testing theorem for Radon measures and the packing estimate, which is Proposition 3.2 of that paper.
- A numerical test (random dyadic cascades for μ, ν, depth 7, random Carleson families) gave ratios norm/K^{1/2} below 0.6 for ε = 1/4, 1/2, 1; it is not part of the proof.
