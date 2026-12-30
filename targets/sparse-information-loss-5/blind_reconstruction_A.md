Curated by Paata Ivanisvili

# Blind reconstruction A (N028, all functions with the same weight)

Started: Tuesday 29 December 2026, 3:37 PM PT. Read: only `targets/CHECK_BRIEF.md` and `blind_statements_A.md`.

## Status table (updated as work goes on)

| Claim | Verdict | Level |
|---|---|---|
| 1 | PROVED (Part II), all n ≥ 1, 1 < p < ∞ | 1 |
| 2 | PROVED (Part III), 1 < p < ∞, n ≥ 2 | 1 |
| 3 | PROVED (Part II), even with log(e+N) instead of its square | 1 |
| 4(a) | PROVED (Part IV), 1 < p < ∞ | 1 |
| 4(b) | PROVED (Part IV), without the logarithm for all p ≥ 2 | 1 |
| 4(c) | PROVED (Part V), 1 < p < ∞, first inequality with (log)^{−1/(mp+s)} | 1 |
| 4(d) | PROVED (Part VI) | 1 |
| 5(a) | PROVED (Part III), for p < 2 even with exponent 1/(mp+p−1) | 1 |
| 5(b) | PROVED (Part V), 1 < p < ∞ | 1 |
| 5(c) | PROVED (Part VI) | 1 |

# Part I. Tools

## I.0 Conventions

r = mp, 1/p = m/r, σ^r w = σ. All cubes are half open. Λ_0 = Carleson constant of the given family (the letter Λ = 2^a is kept for the levels).
C, c: constants depending on n, m, p, Λ_0 only. For a cube R: α_R = ⟨w⟩_R⟨σ⟩_R^{r−1} ≥ 1 (Hölder). For a measure μ ∈ {w dx, σ dx}: ⟨h⟩^μ_R = μ(R)^{-1}∫_R h dμ and
M^μ_𝒟 is the dyadic maximal operator; ‖M^μ_𝒟‖_{L^s(μ)} ≤ s′ (1 < s ≤ ∞). f = φσ ⇒ ‖f‖_{L^r(w)} = ‖φ‖_{L^r(σ)}, ⟨f⟩_R = ⟨φ⟩^σ_R⟨σ⟩_R and
 (0.1) ⟨f⟩_R^r w(R) = α_R(⟨φ⟩^σ_R)^rσ(R).
*Carleson embedding.* If μ_R ≥ 0 (R ∈ 𝒟) and Σ_{R⊂Q}μ_R ≤ Bμ(Q) for all Q ∈ 𝒟, then Σμ_R(⟨h⟩^μ_R)^s ≤ B(s′)^s‖h‖^s_{L^s(μ)}, 1 < s < ∞.
A family 𝒫 ⊂ 𝒟 in which the 𝒫-children of every P have total μ-mass ≤ μ(P)/2 satisfies this with μ_P = μ(P), B = 2.

*Splitting lemma* (Lerner–Nazarov, Intuitive dyadic calculus, Lemma 6.6): a Λ_0-Carleson family is, for every integer t ≥ 2, a union of t families with Carleson
constant 1+(Λ_0−1)/t. A family with repeated cubes has multiplicities ≤ Λ_0, so first split it into ≤ Λ_0 families of distinct cubes. Hence we may always assume:
 (0.2) S finite, distinct cubes, Σ_{R′∈S,R′⊊R}|R′| ≤ η|R| (R ∈ S), with a small η = η(n,m,p) > 0 fixed below; E_R := R∖∪_{R′∈S,R′⊊R}R′ are disjoint, |E_R| ≥ (1−η)|R|.
(Finite is enough by monotone convergence.)

*One function.* With ‖f_i‖_{L^r(w)} = 1 and f_i ≥ 0, ∏⟨f_i⟩_R ≤ m^{-1}Σ_i⟨f_i⟩_R^m. So ‖A_{S,m}‖ = sup Φ_S(f,g), Φ_S(f,g) = Σ_{R∈S}⟨f⟩_R^m∫_R g w,
over f, g ≥ 0 with ‖f‖_{L^r(w)} = ‖g‖_{L^{p′}(w)} = 1.

*Finiteness.* w ∈ A_{mp} is the multilinear A_P condition for (w,…,w), so all operators considered are bounded (Lerner–Ombrosi–Pérez–Torres–Trujillo-González 2009),
and they map L¹×…×L¹ to L^{1/m,∞} without weights (Grafakos–Torres 2002). Inequalities proved for bounded f_i with bounded support extend to all f_i ≥ 0 by
monotone convergence whenever only positive integrals are involved.

## I.1 Positive tests (decoupling by random signs)

**Lemma 1.** Let 𝓡 be a finite family of cubes and C_* ≥ 1 ≥ c_* > 0. Constants C below depend on n, m, p, C_*, c_* (polynomially on C_*, 1/c_*).
(T1) For R ∈ 𝓡 let F_R, V_R ⊂ C_*R be measurable and s_R(x−y)_1 ≥ c_*ℓ(R) for x ∈ V_R, y ∈ F_R with a sign s_R. Let f_{1,R} ≥ 0 live on F_R, g_R ≥ 0 on V_R, f_2,…,f_m ≥ 0. Then
 Σ_R|R|^{−m}∫f_{1,R}·∏_{i≥2}∫_{C_*R}f_i·∫g_R w ≤ C‖R_1^{(1)}‖ ‖(Σf_{1,R}²)^{1/2}‖_{L^r(w)}∏_{i≥2}‖f_i‖_{L^r(w)}‖(Σg_R²)^{1/2}‖_{L^{p′}(w)}.
(T2) Let F_R, H_R ⊂ C_*R, s_R(y_2−y_1)_1 ≥ c_*ℓ(R) for y_1 ∈ F_R, y_2 ∈ H_R, f_{1,R} ≥ 0 on F_R, f_{2,R} ≥ 0 on H_R, f_3,…,f_m ≥ 0, g ≥ 0. Then
 Σ_R|R|^{−m}∫f_{1,R}∫f_{2,R}∏_{i≥3}∫_{C_*R}f_i·∫_{C_*R}g w ≤ C(‖R_1^{(1)}‖+‖R_1^{(2)}‖)‖(Σf_{1,R}²)^{1/2}‖_{L^r(w)}‖(Σf_{2,R}²)^{1/2}‖_{L^r(w)}∏_{i≥3}‖f_i‖_{L^r(w)}‖g‖_{L^{p′}(w)}.

*Proof.* By monotone convergence all functions are bounded with bounded support. Let ε_R be independent random signs, T = R_1^{(1)}.
(T1): E∫T(Σε_Rs_Rf_{1,R},f_2,…,f_m)(Σε_Rg_R)w = Σ_Rs_R∫T(f_{1,R},f_2,…,f_m)g_Rw. For x ∈ V_R the integral defining T(f_{1,R},…)(x) converges absolutely
(|x−y_1| ≥ c_*ℓ(R)), its kernel times s_R is ≥ 0, and ≥ cℓ(R)^{−mn} for y_i ∈ C_*R. The left side is ≤ ‖T‖∏_{i≥2}‖f_i‖ (E‖Σε_Rs_Rf_{1,R}‖²)^{1/2}(E‖Σε_Rg_R‖²)^{1/2}; use Khintchine–Kahane.
(T2): T′ = R_1^{(1)}−R_1^{(2)} has the kernel (y_2−y_1)_1|(x−y_1,…,x−y_m)|^{−mn−1}. E∫T′(Σε_Rs_Rf_{1,R},Σε_Rf_{2,R},f_3,…,f_m)g w = Σ_Rs_R∫T′(f_{1,R},f_{2,R},f_3,…)g w.
For y_1 ∈ F_R, y_2 ∈ H_R, and every x, |(x−y_1,x−y_2)| ≥ c_*ℓ(R)/2, so there is absolute convergence, and s_R·kernel ≥ 0 for all x, y_3,…,y_m, and ≥ cℓ(R)^{−mn} on C_*R. ∎
(If the functions f_{1,R} have disjoint supports, or overlap ≤ 2, the square function is comparable with Σ_Rf_{1,R}.)

## I.2 Reduction to a direct and a dual part

S as in (0.2). Levels: S_a = {R ∈ S: 2^a ≤ α_R < 2^{a+1}}, 0 ≤ a ≤ log_2[w], Λ = 2^a. For R ∈ S_a: Λ⟨σ⟩_R^{−(r−1)} ≤ ⟨w⟩_R < 2Λ⟨σ⟩_R^{−(r−1)}. Hence

(2.1) If 𝓒 ⊂ S_a is a class of cubes contained in a cube T with s ≤ ⟨σ⟩_R < 2s for all R ∈ 𝓒, then Σ_{R∈𝓒}w(R) ≤ 2^{r+1}w(T): the numbers ⟨w⟩_R, R ∈ 𝓒, are
comparable (factor 2^r); sum first over the R below a maximal R_max ∈ 𝓒 (Σ|R| ≤ 2|R_max|), then over the disjoint R_max ⊂ T.

κ_a := sup_{Q∈S_a}σ(Q)^{−1}Σ_{R∈S_a,R⊂Q}σ(R).

**Lemma 2.** Let A ≥ 4, f = φσ ≥ 0, g ≥ 0. There is 𝒫 ⊂ S_a such that the 𝒫-children of each P ∈ 𝒫 have total σ-mass ≤ (2/A)σ(P), and
 Φ_{S_a}(f,g) ≤ C_A{(Λκ_a)^{1/p}‖f‖^m_{L^r(w)}‖g‖_{L^{p′}(w)} + Σ_{P∈𝒫}⟨f⟩_P^m g_P w(P)}, where g_P := inf_P M^w_𝒟g.

*Proof.* 𝒫: the maximal cubes of S_a are in 𝒫; the children of P ∈ 𝒫 are the maximal R ∈ S_a, R ⊊ P, with ⟨φ⟩^σ_R > A⟨φ⟩^σ_P or ⟨σ⟩_R < A^{−1}⟨σ⟩_P. The first kind has total σ-mass ≤ σ(P)/A,
the second kind ≤ A^{−1}⟨σ⟩_P Σ|R| ≤ σ(P)/A. π(R) := smallest P ∈ 𝒫 containing R; then ⟨φ⟩^σ_R ≤ A⟨φ⟩^σ_{π(R)}, ⟨σ⟩_R ≥ A^{−1}⟨σ⟩_{π(R)}.
𝒢: the same for g and w: children of G are the maximal R ⊊ G with ⟨g⟩^w_R > A⟨g⟩^w_G or ⟨w⟩_R < A^{−1}⟨w⟩_G; ϖ(R) := smallest G ∈ 𝒢 containing R. Then ⟨g⟩^w_R ≤ A⟨g⟩^w_{ϖ(R)} and
⟨w⟩_R ≥ A^{−1}⟨w⟩_{ϖ(R)}, so ⟨σ⟩_R ≤ A_1⟨σ⟩_{ϖ(R)}, A_1 = (2A)^{1/(r−1)}. So Φ_{S_a}(f,g) ≤ A^{m+1}Σ_R(⟨φ⟩^σ_{π(R)})^m⟨g⟩^w_{ϖ(R)}⟨σ⟩_R^m w(R). π(R) and ϖ(R) are nested.

*Case I: G = ϖ(R) ⊂ π(R).* Then π(R) = π(G). For fixed G, by (2.1) for the classes ⟨σ⟩_R ∈ A_1⟨σ⟩_G(2^{−u−1},2^{−u}], u ≥ 0: Σ_{R}⟨σ⟩_R^mw(R) ≤ CΣ_u2^{−um}⟨σ⟩_G^mw(G) ≤ C⟨σ⟩_G^mw(G). By Hölder this part is
≤ C(Σ_{G∈𝒢}(⟨φ⟩^σ_{π(G)})^r⟨σ⟩_G^rw(G))^{1/p}(Σ_G(⟨g⟩^w_G)^{p′}w(G))^{1/p′}. The last factor is ≤ C‖g‖ (𝒢 is w-Carleson); ⟨σ⟩_G^rw(G) = α_Gσ(G) ≤ 2Λσ(G), and
Σ_G(⟨φ⟩^σ_{π(G)})^rσ(G) ≤ Σ_{P∈𝒫}(⟨φ⟩^σ_P)^rΣ_{R∈S_a,R⊂P}σ(R) ≤ κ_aΣ_P(⟨φ⟩^σ_P)^rσ(P) ≤ Cκ_a‖φ‖^r_{L^r(σ)}.

*Case II: P = π(R) ⊊ ϖ(R).* Then ϖ(R) = ϖ(P). For fixed P consider the classes ⟨σ⟩_R ∈ A^{−1}⟨σ⟩_P[2^u,2^{u+1}), u ≥ 0. There ⟨w⟩_R ≤ 2A^{r−1}2^{−u(r−1)}⟨w⟩_P and Σ|R| ≤ 2|∪R| ≤ 2A2^{−u}|P|, so
Σ_R⟨σ⟩_R^mw(R) ≤ C_AΣ_u2^{um−u(r−1)−u}⟨σ⟩_P^mw(P) ≤ C_A⟨σ⟩_P^mw(P), because r > m. This part is ≤ C_AΣ_P⟨f⟩_P^m⟨g⟩^w_{ϖ(P)}w(P), and ⟨g⟩^w_{ϖ(P)} ≤ g_P. ∎

# Part II. Claim 1 (and Claim 3)

N := max(‖R_1^{(1)}‖,‖R_1^{(2)}‖). S satisfies (0.2) with η ≤ 8^{−n}/4.

## II.1 Separated pieces of one cube

For a cube R let R_w, R_σ be cubes among its 8^n dyadic subcubes of side ℓ(R)/8 with maximal w- resp. σ-measure; w(R_w) ≥ 8^{−n}w(R), σ(R_σ) ≥ 8^{−n}σ(R). c(J) ∈ {1,…,8} is the
column (position in the x_1-direction) of such a subcube J. If |c(J)−c(J′)| ≥ 2, then (x−y)_1 has a constant sign and modulus ≥ ℓ(R)/8 for x ∈ J, y ∈ J′ ("J, J′ are separated").
At most 6 of the 8 columns are excluded by |c−c(R_w)| ≤ 1 or |c−c(R_σ)| ≤ 1; let R_* be a subcube which is separated from R_w and from R_σ.

(3.1) If |F| ≥ c|R|, then (w(F)/w(R))(σ(F)/σ(R))^{r−1} ≥ c^r/α_R. (Hölder: |F| ≤ w(F)^{1/r}σ(F)^{1/r′}.)
(3.2) If F ⊂ 3R and s(x−y)_1 ≥ ℓ(R)/8 for x ∈ F, y ∈ R_σ, then w(F)/w(R) ≤ CN^p/α_R. [(T1), one cube, f_1 = σ1_{R_σ}, f_i = σ1_R, g = 1_F: ⟨σ⟩_R^mw(F)^{1/p} ≤ CNσ(R)^{1/p}; use (0.1).]
(3.3) If F ⊂ C_*R and s(x−y)_1 ≥ ℓ(R)/8 for x ∈ R_w, y ∈ F, then (σ(F)/σ(R))^{1/r′}α_R^{1/p} ≤ C(C_*)N, C(C_*) polynomial. [(T1), f_1 = σ1_F, f_i = σ1_R, g = 1_{R_w}:
|R|^{−m}σ(F)σ(R)^{m−1}w(R) ≤ CNσ(F)^{1/r}σ(R)^{(m−1)/r}w(R)^{1/p′}, and |R|^{−m}σ(R)^{m/r′}w(R)^{1/p} = α_R^{1/p}.]

## II.2 The dual part

**Proposition 4.** For the family 𝒫 of Lemma 2 (with A = 4·8^n) and ‖f‖_{L^r(w)} = ‖g‖_{L^{p′}(w)} = 1, D := Σ_{P∈𝒫}⟨f⟩_P^mg_Pw(P) satisfies
 (i) D ≤ CN^{1+1/m}; (ii) D ≤ CΛ^{1/(mp+1)}N.

*Proof.* F_P := P_*∩E_P, |F_P| ≥ (8^{−n}−η)|P| ≥ c|P|; the F_P are disjoint. a_P := w(F_P)/w(P), b_P := σ(F_P)/σ(P). By (3.1), (3.2): a_Pb_P^{r−1} ≥ c/Λ, a_P ≤ CN^p/Λ, so b_P^{r−1} ≥ cN^{−p}.
H_P := P_σ∖(union of the 𝒫-children of P): disjoint, σ(H_P) ≥ (8^{−n}−2/A)σ(P) ≥ cσ(P). Apply (T2) with F_P, H_P (both in P, separated),
 f_{1,P} = b_P^{−1/r}⟨φ⟩^σ_Pσ1_{F_P}, f_{2,P} = ⟨φ⟩^σ_Pσ1_{H_P}, f_3 = … = f_m = f, and M^w_𝒟g instead of g.
‖Σf_{1,P}‖^r_{L^r(w)} = Σ_P(⟨φ⟩^σ_P)^rσ(P) ≤ C, the same for f_{2,P} (𝒫 is σ-Carleson); ∫f_{1,P} = b_P^{1/r′}⟨f⟩_P|P|, ∫f_{2,P} ≥ c⟨f⟩_P|P|. Hence
 (3.4) Σ_Pb_P^{1/r′}⟨f⟩_P^mg_Pw(P) ≤ CN.
(i): b_P^{1/r′} ≥ cN^{−p/((r−1)r′)} = cN^{−p/r} = cN^{−1/m}.
(ii): Let 0 < τ ≤ 1. The P with b_P^{r−1} ≥ τ contribute ≤ CNτ^{−1/r} (note 1/(r′(r−1)) = 1/r). For the others a_P ≥ c/(Λτ), so w(P) ≤ CΛτw(F_P) and by Hölder they contribute
≤ (Σ_P⟨f⟩_P^rw(P))^{1/p}(CΛτΣ_Pg_P^{p′}w(F_P))^{1/p′} ≤ C(ΛΣ_P(⟨φ⟩^σ_P)^rσ(P))^{1/p}(Λτ∫(M^w_𝒟g)^{p′}w)^{1/p′} ≤ CΛτ^{1/p′}.
If N ≥ Λ take τ = 1: D ≤ CN. If N < Λ take τ^{1/r+1/p′} = N/Λ: D ≤ CN(Λ/N)^{1/(1+r/p′)} = CN(Λ/N)^{1/(1+m(p−1))}. With x := D/N and (i), x^{1+m(p−1)} ≤ CΛ/N, x^m ≤ CN; multiply: x^{1+mp} ≤ CΛ. ∎

## II.3 The direct part

X := sup σ(Q)^{−1}Σ_{R∈S′,R⊂Q}α_Rσ(R) over all dyadic lattices 𝒟′, all finite 2-Carleson families S′ ⊂ 𝒟′ of distinct cubes and all Q ∈ 𝒟′. X < ∞, since σ ∈ A_{r′}
gives σ(E) ≥ c_wσ(R) for E ⊂ R, |E| ≥ |R|/2, so X ≤ C[w]/c_w. By Carleson embedding and (0.1), Σ_{T∈S′}⟨f⟩_T^rw(T) ≤ CX‖f‖^r_{L^r(w)} for all these S′.

**Proposition 5.** There is C_7 = C_7(n,m,p) such that for all S as in (0.2), all a, all Q ∈ S_a and all λ ≥ 1, with Λ = 2^a,
 Λσ(Q)^{−1}Σ_{R∈S_a,R⊂Q}σ(R) ≤ C{G_a + λ^{C_7}G′_a + λ^{−r}X}, where
 G_a = min(N^{p(m+1)/m}, Λ^{1−1/r}[w]^{1/r}N^{p/r}), G′_a = min(Λ^{e_1}N^p, N^{p(1+e_2)}),
 e_1 = min(p,2)/(2(r−1)); e_2 = 1/(r−1) for p ≥ 2, e_2 = 1/(2m−1) for p < 2.

*Proof.* Fix S, a, Q, λ. R ∈ S_a, R ⊂ Q, is called *bad* if ⟨σ1_Q⟩_T > λ⟨σ⟩_R for some cube T ⊃ R (any cube of ℝⁿ), else *good*.

**(a) Bad cubes.** By the three lattice theorem (Lerner–Nazarov, Thm 3.1 and Remark 3.2) there are dyadic lattices 𝒟^1,…,𝒟^{3^n} such that each cube T lies in some T′ ∈ ∪𝒟^ι with ℓ(T′) ≤ 3ℓ(T).
K_0 := 2^{n+2}; 𝒯^{ι,i} := maximal T ∈ 𝒟^ι with ⟨σ1_Q⟩_T > K_0^i, i ∈ ℤ; 𝒯^ι := ∪_i𝒯^{ι,i}. For T ∈ 𝒯^{ι,i}: K_0^i < ⟨σ1_Q⟩_T ≤ 2^nK_0^i = K_0^{i+1}/4, so i is determined by T; if T ⊋ T′ ∈ 𝒯^{ι,i′}, then i′ > i, and
Σ_{T′∈𝒯^{ι,i′},T′⊂T}|T′| ≤ K_0^{−i′}σ(Q∩T) ≤ K_0^{i+1−i′}|T|/4. So 𝒯^ι is 2-Carleson. If R is bad, there are ι and T ∈ 𝒯^ι with R ⊂ T and ⟨σ1_Q⟩_T ≥ c_1λ⟨σ⟩_R, c_1 = 3^{−n}/K_0; choose one such T(R).
For fixed T, (2.1) for the classes ⟨σ⟩_R ∈ (c_1λ)^{−1}⟨σ1_Q⟩_T(2^{−u−1},2^{−u}], u ≥ 0, gives Σ_{R:T(R)=T}⟨σ⟩_R^rw(R) ≤ Cλ^{−r}⟨σ1_Q⟩_T^rw(T). Since Λσ(R) ≤ ⟨σ⟩_R^rw(R),
 ΛΣ_{R bad}σ(R) ≤ Cλ^{−r}Σ_ιΣ_{T∈𝒯^ι}⟨σ1_Q⟩_T^rw(T) ≤ Cλ^{−r}X‖σ1_Q‖^r_{L^r(w)} = Cλ^{−r}Xσ(Q).
(X is defined with finite families; use monotone convergence.)

**(b) Good cubes, up-tree.** Let 𝓡 be the set of good cubes, 𝒯 ⊂ 𝓡: the maximal cubes of 𝓡 are in 𝒯, the children of T ∈ 𝒯 are the maximal R ∈ 𝓡, R ⊊ T, with ⟨σ⟩_R > A⟨σ⟩_T. The R ∈ 𝓡 with
smallest 𝒯-ancestor T satisfy Σσ(R) ≤ A⟨σ⟩_TΣ|R| ≤ 2Aσ(T). So Σ_𝓡σ(R) ≤ 2AΣ_𝒯σ(T). The children T′ of T have Σ|T′| ≤ |T|/A, ⟨w⟩_{T′} ≤ 2A^{−(r−1)}⟨w⟩_T, so Σw(T′) ≤ 2A^{−r}w(T).
Fix A with 2A^{−r} ≤ 8^{−n}/2; then the sets V_T := T_w∖∪(children of T) are disjoint and w(V_T) ≥ cw(T).
For T ∈ 𝒯 let Σ_T be the slab {y: y_1 in the columns c(T_w)−1, c(T_w), c(T_w)+1}, of width 3ℓ(T)/8, let C_1 = C_1(λ) ≥ 20√n and ε_0 = ε_0(λ) be chosen in (c), and Z_T := C_1T∖Σ_T.
𝒯_s := {T: σ(Z_T∩Q) ≤ ε_0σ(T)}, 𝒯_ns := 𝒯∖𝒯_s.

**(c) Slab cubes: Λ Σ_{𝒯_s}σ(T) ≤ CG_aσ(Q), C independent of λ.** Let J_T^± := T_w ± (3ℓ(T)/8)e_1, dyadic cubes in 3T of side ℓ(T)/8. T is determined by J_T^+ (and by J_T^−); for Q′ ∈ 𝒟,
Σ_{J_T^+⊂Q′}|J_T^+| ≤ 8^{−n}·3^n·2|Q′| + 3|Q′| ≤ 5|Q′| (cubes T with ℓ(T) ≤ ℓ(Q′), resp. ℓ(T) = 2,4,8 times ℓ(Q′)). By the splitting lemma we may split 𝒯_s into 16² subfamilies in which both {J_T^+} and
{J_T^−} are 5/4-Carleson. Consider one of them (again called 𝒯_s). E_T^± := J_T^±∖∪{J_{T′}^±: J_{T′}^± ⊊ J_T^±} are disjoint for each sign, |E_T^±| ≥ (3/4)|J_T^±|.

*Left-right trick.* Let h = σ1_{Q∩{σ≤M}}, M so large that h(T∩Σ_T) := ∫_{T∩Σ_T}h ≥ σ(T)/3 for all T ∈ 𝒯_s (possible: σ(T∖Σ_T) ≤ ε_0σ(T) ≤ σ(T)/4), and u := R_1^{(1)}(h,…,h). Fix T ∈ 𝒯_s and write
h = μ_0+μ_1+μ_2 with the parts in C_1T∩Σ_T, in Z_T, and outside C_1T. As T is good, ∫μ_0 ≤ σ(Q∩C_1T) ≤ λC_1^nσ(T); ∫μ_1 ≤ ε_0σ(T). Expand u in 3^m terms, for x ∈ J_T^+∪J_T^−. The points of J_T^± have
distance ≥ ℓ(T)/8 from Σ_T, J_T^+ is on the right and J_T^− on the left of Σ_T.
 – All entries μ_0: the kernel (x−y_1)_1|…|^{−mn−1} is positive on J_T^+ and negative on J_T^−; using only y_i ∈ T∩Σ_T: ≥ c_2⟨σ⟩_T^m on J_T^+, ≤ −c_2⟨σ⟩_T^m on J_T^−, c_2 = c_2(n,m).
 – Entries μ_0, μ_1, both occurring: |kernel| ≤ Cℓ(T)^{−mn}, so the term is ≤ Cε_0(λC_1^n)^{m−1}⟨σ⟩_T^m.
 – All entries μ_1: by the weak type (1,…,1;1/m) of R_1^{(1)} it is ≤ (c_2/16)⟨σ⟩_T^m outside a set Exc_T with |Exc_T| ≤ Cε_0σ(T)/⟨σ⟩_T = Cε_0|T|.
 – At least one entry μ_2: the sum u_far of these terms satisfies for x, x′ ∈ 3T (|∇_xK| ≤ C|·|^{−mn−1})
 |u_far(x)−u_far(x′)| ≤ CΣ_{2^l≥C_1/8}ℓ(T)(2^lℓ(T))^{−mn−1}(∫_{T_l}σ1_Q)^m ≤ CΣ_l2^{−l}(λ⟨σ⟩_T)^m ≤ C_3λ^mC_1^{−1}⟨σ⟩_T^m, T_l ⊃ T the cube with the centre of T and side 2^{l+3}ℓ(T) (T good).
Choose C_1 := C_4λ^m so that the last bound is ≤ (c_2/4)⟨σ⟩_T^m, then ε_0 := c_4λ^{−C_4} so small that the mixed terms are together ≤ (c_2/16)⟨σ⟩_T^m and |Exc_T| ≤ |J_T^±|/8, ε_0 ≤ 1/4. Then
u(x)−u(x′) ≥ c_2⟨σ⟩_T^m for x ∈ J_T^+∖Exc_T, x′ ∈ J_T^−∖Exc_T. So |u| ≥ (c_2/2)⟨σ⟩_T^m on all of J_T^+∖Exc_T or on all of J_T^−∖Exc_T. Let F_T := E_T^+∖Exc_T in the first case, E_T^−∖Exc_T in the second.
Then |F_T| ≥ |J_T^±|/2, ΣI_{F_T} ≤ 2, and with a_T := w(F_T)/w(T), b_T := σ(F_T)/σ(T):

(D4) ΛΣ_{𝒯_s}a_Tσ(T) ≤ Σ⟨σ⟩_T^{mp}w(F_T) ≤ C∫|u|^pw ≤ CN^p‖h‖^{mp}_{L^r(w)} ≤ CN^pσ(Q).
(D5) a_Tb_T^{r−1} ≥ c/Λ, by (3.1).
(D2) Σ_{𝒯_s}b_Tσ(T) ≤ 2σ(3Q) ≤ C([w]/Λ)^{1/(r−1)}σ(Q), because [w] ≥ α_{3Q} ≥ 3^{−nr}α_Q(σ(3Q)/σ(Q))^{r−1}, α_Q ≥ Λ.
(D1) Σ_{𝒯_s}b_T^{(r−1)/(m−1)}σ(T) ≤ C(N^p/Λ)^{m/(m−1)}σ(Q).
*Proof of (D1).* (T1) with F_T and V_T ⊂ T_w (columns at distance 3, both in 3T), f_{1,T} = c_Tσ1_{F_T}, g_T = d_T1_{V_T}, f_i = σ1_Q (i ≥ 2), c_T, d_T ≥ 0, gives, with ⟨σ⟩_T^m = |T|^{−m}σ(T)^m and w(V_T) ≥ cw(T),
 Σ_Tc_Tb_T⟨σ⟩_T^md_Tw(T) ≤ CN(Σc_T^rb_Tσ(T))^{1/r}σ(Q)^{(m−1)/r}(Σd_T^{p′}w(T))^{1/p′}. With d_T = (c_Tb_T⟨σ⟩_T^m)^{p−1} and ⟨σ⟩_T^{mp}w(T) ≥ Λσ(T):
 (3.5) ΛΣ_Tc_T^pb_T^pσ(T) ≤ CN^p(Σ_Tc_T^rb_Tσ(T))^{1/m}σ(Q)^{1−1/m}.
Take c_T = b_T^s, s = (p−1)/(p(m−1)) (here m ≥ 2 is used). Then ps+p = rs+1 = (r−1)/(m−1), and with Y = Σb_T^{(r−1)/(m−1)}σ(T) < ∞: ΛY ≤ CN^pY^{1/m}σ(Q)^{1−1/m}. ∎

Now 1 ≤ C(Λa_Tb_T^{r−1})^{1/m} and Hölder (exponents m, m/(m−1)), (D4), (D1):
 ΛΣσ(T) ≤ CΛ^{1+1/m}(Σa_Tσ(T))^{1/m}(Σb_T^{(r−1)/(m−1)}σ(T))^{(m−1)/m} ≤ CΛ^{1+1/m}(N^p/Λ)^{1/m}(N^p/Λ)σ(Q) = CN^{p(1+1/m)}σ(Q).
In the same way 1 ≤ C(Λa_Tb_T^{r−1})^{1/r} and Hölder (exponents r, r′), (D4), (D2):
 ΛΣσ(T) ≤ CΛ^{1+1/r}(N^p/Λ)^{1/r}([w]/Λ)^{1/r}σ(Q) = CΛ^{1−1/r}[w]^{1/r}N^{p/r}σ(Q). So (c) is proved.

**(d) Non-slab cubes: ΛΣ_{𝒯_ns}σ(T) ≤ Cλ^{C_7}G′_aσ(Q).** For T ∈ 𝒯_ns the left or the right part Z_T′ of Z_T satisfies σ(Z_T′∩Q) ≥ (ε_0/2)σ(T). It is separated from T_w by ≥ ℓ(T)/8.
If 𝒯_ns ≠ ∅, then (3.3) with F = Z_T′∩Q gives (3.6) Λ ≤ λ^CN^p.
*Case p ≥ 2.* For T ∈ 𝒯_ns let now F_T := T_*∩E_T ⊂ T (disjoint, |F_T| ≥ c|T|), a_T, b_T as before. By (3.2), (3.1): a_T ≤ CN^p/Λ, b_T^{r−1} ≥ cN^{−p}. So Σσ(T) ≤ CN^{p/(r−1)}Σσ(F_T) ≤ CN^{p/(r−1)}σ(Q).
With (3.6) (r > 2): ΛN^{p/(r−1)} ≤ λ^C min(N^{p(1+1/(r−1))}, Λ^{1/(r−1)}N^p).
*Case p < 2.* For Q_2 ∈ 𝒟, Q_2 ⊂ Q, let 𝒯_2 = {T ∈ 𝒯_ns: T ⊂ Q_2}, and K := sup_{Q_2}σ(Q_2)^{−1}Σ_{𝒯_2}σ(T) < ∞. With F_T := E_T and a_T ≤ 1, (3.1) gives b_T ≥ cΛ^{−1/(r−1)}, so (3.7) K ≤ CΛ^{1/(r−1)}.
(T1) with f_{1,T} = σ1_{Z_T′∩Q}, g_T = d_T1_{V_T} (V_T ⊂ T_w), f_i = σ1_{Q_2} (i ≥ 2), T ∈ 𝒯_2, C_* = C_1, and the optimal d_T as before:
 ΛΣ_{𝒯_2}σ(T) ≤ λ^CN^p‖(Σ_{𝒯_2}1_{C_1T∩Q})^{1/2}‖^p_{L^r(σ)}σ(Q_2)^{1−1/m}.
Let s = r/2 > 1. For ψ ≥ 0, ‖ψ‖_{L^{s′}(σ)} = 1: C_1T lies in T^♯ ∈ ∪𝒟^ι with ℓ(T^♯) ≤ 3C_1ℓ(T), and σ(T^♯∩Q) ≤ λ(3C_1)^nσ(T) as T is good; so Σ_{𝒯_2}∫_{C_1T∩Q}ψσ ≤ λ^CΣ_{𝒯_2}σ(T)inf_T M̃ψ ≤ λ^C∫(Σ_{𝒯_2}1_T)M̃ψ σ,
M̃ = Σ_ιM^{σ1_Q}_{𝒟^ι}, bounded on L^{s′}(σ1_Q). Also ‖Σ_{𝒯_2}1_T‖_{L^s(σ)} ≤ CKσ(Q_2)^{1/s} (dualize with M^σ_𝒟 and use Σ_{T⊂Q_3}σ(T) ≤ Kσ(Q_3)). Hence ‖(Σ1_{C_1T∩Q})^{1/2}‖^p_{L^r(σ)} ≤ λ^CK^{p/2}σ(Q_2)^{p/r}, p/r = 1/m, and, taking the
supremum over Q_2, (3.8) ΛK ≤ λ^CN^pK^{p/2}. With (3.7): ΛK ≤ λ^CΛ^{p/(2(r−1))}N^p. From (3.8), (3.7): K^{r−1}K^{1−p/2} ≤ CΛK^{1−p/2} ≤ λ^CN^p, so K^{p/2} ≤ λ^CN^{p(p/2)/(r−p/2)} = λ^CN^{p/(2m−1)} and ΛK ≤ λ^CN^{p(1+1/(2m−1))}. ∎

## II.4 Conclusion: proofs of Claims 1 and 3

A general S′ (2-Carleson or Λ_0-Carleson) is a union of ≤ C families with (0.2). For a given Q and a fixed level a, Σ_{R∈S_a,R⊂Q} is the sum over the maximal cubes Q_i ∈ S_a in Q of Σ_{R⊂Q_i}.
So Proposition 5 yields, for *every* choice of numbers λ_a ≥ 1 (0 ≤ a ≤ log_2[w]):
 (3.9) X ≤ C_6Σ_a{G_a+λ_a^{C_7}G′_a+λ_a^{−r}X}, (3.10) 2^aκ_a ≤ C_6{G_a+λ_a^{C_7}G′_a+λ_a^{−r}X}. Moreover X < ∞.

**Proof of Claim 1.** θ := p/(mp+p−1) ∈ (0,1). From G_a ≤ (Λ^{1−1/r}[w]^{1/r}N^{1/m})^θ(N^{p(m+1)/m})^{1−θ} and θ/m+(1−θ)p(m+1)/m = p we get G_a ≤ Λ^{θ(1−1/r)}[w]^{θ/r}N^p = [w]^θ(Λ/[w])^{θ(1−1/r)}N^p.
Further G′_a ≤ Λ^{e_1}N^p. Take λ_a = C_8([w]/2^a)^{ε}, ε = e_1/(2C_7), with C_8 so large that C_6Σ_aλ_a^{−r} ≤ 1/2. Then λ_a^{C_7}G′_a ≤ C[w]^{e_1}(2^a/[w])^{e_1/2}N^p. Sum over a in (3.9) and absorb X:
X ≤ C[w]^{max(θ,e_1)}N^p. By (3.10), 2^aκ_a ≤ C(2^a/[w])^{ε_1}[w]^{max(θ,e_1)}N^p with some ε_1 > 0. By Lemma 2 and Proposition 4(ii)
 ‖A_{S,m}‖ ≤ CΣ_a{(2^aκ_a)^{1/p}+2^{a/(mp+1)}N} ≤ C([w]^{max(θ,e_1)/p}+[w]^{1/(mp+1)})N.
θ/p = 1/(mp+p−1) ≤ γ_1 and 1/(mp+1) ≤ γ_1 = 1/(mp+min(1,p−1)). For p ≥ 2, e_1/p = 1/(p(mp−1)) ≤ 1/(mp+1), since mp(p−1) ≥ 2p ≥ p+1. For p < 2, e_1/p = 1/(2mp−2) ≤ 1/(mp+p−1), since mp ≥ 2p ≥ p+1. ∎ (All n ≥ 1.)

**Lemma 6.** [w] ≤ CN^{p(m+1)/m}; in particular N ≥ c. *Proof.* For any cube R put F = R_*. By (3.2), (3.3), a = w(F)/w(R) ≤ CN^p/α_R, b = σ(F)/σ(R) ≤ C(N^p/α_R)^{r′/p}; by (3.1), c/α_R ≤ ab^{r−1} ≤ C(N^p/α_R)^{1+m}. ∎

**Proof of Claim 3 (with one logarithm instead of two).** L := 1+log_2[w] ≤ C log(e+N) is the number of levels. Take all λ_a = λ, λ^r = 2C_6L. e_2 < 1/m (p ≥ 2: m(p−1) > 1; p < 2: 2m−1 > m), so
λ^{C_7}G′_a ≤ C(log(e+N))^{C}N^{p(1+e_2)} ≤ CN^{p(1+1/m)}. (3.9) gives X ≤ CLN^{p(1+1/m)}, and (3.10) gives 2^aκ_a ≤ CN^{p(1+1/m)} for each a. With Lemma 2 and Proposition 4(i),
 ‖A_{S,m}‖ ≤ CΣ_a{(2^aκ_a)^{1/p}+N^{1+1/m}} ≤ C log(e+N)·N^{1+1/m}. ∎

# Part III. Examples with vanishing kernels: Claims 2 and 5(a)

**Theorem E1.** Let n ≥ 1, m ≥ 2, 1 < p < ∞, and let T_1,…,T_M be m-linear Calderón–Zygmund operators with kernels K_i(x−y_1,…,x−y_m), K_i ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn, and
K_i(s_1u,…,s_mu) = 0 for all s_l > 0, for one unit vector u. For every integer k ≥ 2 there are weights w (type D) and w (type P) and a 2-Carleson family S (a chain of k+1 cubes) with
 max_i‖T_i‖ ≤ Ck^m, ‖A_{S,m}‖ ≥ ck^{m+1}, and c k^{mp+1} ≤ [w] ≤ Ck^{mp+1} (type D), c k^{mp+p−1} ≤ [w] ≤ Ck^{mp+p−1} (type P).

*Consequences.* ‖A‖ ≥ ck·max‖T_i‖ ≥ c[w]^{1/(mp+1)}max‖T_i‖ (type D), resp. ≥ c[w]^{1/(mp+p−1)}max‖T_i‖ (type P), and ‖A‖ ≥ c(max‖T_i‖)^{1+1/m}. This is **Claim 5(a)** (for p < 2 even with the better exponent
1/(mp+p−1)). For n ≥ 2, R_1^{(1)},…,R_1^{(m)} have the kernels z_{i,1}|z|^{−mn−1}, which vanish at (s_1e_2,…,s_me_2). With type D for p ≥ 2 and type P for p < 2 we get **Claim 2** (γ_1 = 1/(mp+min(1,p−1))).

## III.1 The weights

For q > 0 put Θ_q(θ) = t^{−(n−1)−q}[(kt)^{−1/2}+t^{1/2}], t = max(θ,1/k), 0 ≤ θ ≤ 1. Θ_q is decreasing, Θ_q(1) ∈ [1,2], and Θ_q(θ) ≈ Θ_q(θ′) if max(θ,1/k) ≈ max(θ′,1/k).
Let v = −u in type D and v = u in type P, θ(x) = |x/|x|−v|/2 ∈ [0,1] (x ≠ 0). On A_i = {2^{−i} ≤ |x| < 2^{−i+1}} the variable θ has a distribution comparable with 2^{−in}θ^{n−2}dθ (n ≥ 2; for n = 2 there is an
integrable singularity at θ = 1, harmless because Θ_q is ≈ const near 1), resp. 2^{−i}(δ_0+δ_1) (n = 1). Hence, for q > 0 (C depends on q, n),
 (E1) ∫_{A_i}Θ_q(θ(x))dx ≈ 2^{−in}k^q, ∫_{A_i}θ^qΘ_q dx ≤ C2^{−in}, ∫_{A_i}Θ_q^{−κ}dx ≈ 2^{−in} (κ > 0).
Type D: w = |x|^{−n+1/k}Θ_{r′}(θ)^{−(r−1)}, σ = |x|^{(n−1/k)/(r−1)}Θ_{r′}(θ). Type P: σ = |x|^{−n+1/k}Θ_p(θ)^{−1/(r−1)}, w = |x|^{(n−1/k)(r−1)}Θ_p(θ). By (E1), with B_j = ∪_{i≥j}A_i:
 type D: w(A_i) ≈ 2^{−i/k}, w(B_i) ≈ k2^{−i/k}, σ(A_i) ≈ σ(B_i) ≈ k^{r′}2^{−ir′(n−1/(kr))}, ∫_{A_i}θ^{r′}σ ≤ C2^{−ir′(n−1/(kr))};
 type P: σ(A_i) ≈ 2^{−i/k}, σ(B_i) ≈ k2^{−i/k}, w(A_i) ≈ w(B_i) ≈ k^p2^{−ir(n−1/(kr′))}, ∫_{A_i}θ^pw ≤ C2^{−ir(n−1/(kr′))}.
(Exponents: n+(n−1/k)/(r−1) = r′(n−1/(kr)), n+(n−1/k)(r−1) = r(n−1/(kr′)).)

*Characteristic.* Let J be a cube of side ℓ with distance R_J from 0. If R_J ≤ 10nℓ, then J ⊂ B(0,Cℓ) and α_J ≤ C sup_j2^{jnr}w(B_j)σ(B_j)^{r−1}, which is ≈ k·k^{r′(r−1)} = k^{r+1} in type D and
≈ k^pk^{r−1} in type P (all powers of 2^j cancel); for cubes J with B(0,ℓ/3) ⊂ J this is also a lower bound for α_J. If R_J > 10nℓ, then |x| ≈ R_J on J; put ρ′ = ℓ/R_J < 1. θ varies on J by ≤ Cρ′. Either max(θ,1/k) is comparable with a constant on J, and then α_J ≤ C, or ρ′ ≥ c/k, n ≥ 2 and
J ⊂ {θ ≤ Cρ′}. In the latter case ⟨Θ_q⟩_J ≤ Cρ′^{−(n−1)}k^q and ⟨Θ_q^{−κ}⟩_J ≤ CΘ_q(ρ′)^{−κ} ≤ C(ρ′^{n−1+q}ρ′^{−1/2})^κ, so
 (E2) α_J ≤ C(k^{r′}ρ′^{r′−1/2})^{r−1} = Ck^rρ′^{(r+1)/2} (type D), α_J ≤ Ck^pρ′^{p−1/2} (type P).
So [w] ≤ Ck^{r+1}, resp. Ck^{r+p−1}, r = mp.

## III.2 Upper bound max‖T_i‖ ≤ Ck^m

Let T be one of the T_i, f_1,…,f_m ≥ 0 bounded with bounded support (split general f_i in 4 parts), F_{l,i} := (∫_{A_i}f_l^rw)^{1/r}.
*Whitney cubes.* d(x) := c_0|x|max(θ(x),1/k) (for n = 1: d(x) = c_0|x|) is Lipschitz with constant ≤ Cc_0 and positive off 0. For small c_0 = c_0(n) there are disjoint dyadic cubes W with union ℝⁿ∖{0}, 10√nℓ(W) ≤ d ≤ Cℓ(W) on 5W, bounded
overlap of the 5W, and w ≈ const =: w_W on 5W. For x ∈ W, T(f_1,…,f_m)(x) = T(f_11_{3W},…,f_m1_{3W})(x) + Rest(x). By the unweighted bound L^r×…×L^r → L^p and w_W = ∏w_W^{p/r},
 Σ_W∫_W|T(f_11_{3W},…)|^pw ≤ CΣ_W∏_l(∫_{3W}f_l^rw)^{1/m} ≤ C∏‖f_l‖^p. In Rest(x) at least one |x−y_l| ≥ ℓ(W) ≥ c d(x), so, sorting by ρ ≈ max_l|x−y_l|, ρ dyadic,
 |Rest(x)| ≤ CΣ_{ρ≥cd(x)}ρ^{−mn}∫_{|x−y_l|≤ρ ∀l}min(1,g/ρ)∏f_l(y_l)dy, where |K(x−y_1,…,x−y_m)| ≤ C min(1,g/ρ)ρ^{−mn} on {max|x−y_l| ≈ ρ}, with
 (E3) type D: g = |x|+Σ_l|y_l|θ(y_l); type P: g = |x|θ(x)+Σ_l|y_l|.
(E3) holds because K vanishes on V_+ = {(s_1u,…,s_mu): s_l ≥ 0}∖{0} and is C¹ and homogeneous: |K(z)| ≤ C dist(z,V_+)|z|^{−mn−1}. For z_l = x−y_l compare in type D with (|y_l|u)_l:
|x−y_l−|y_l|u| ≤ |x|+|y_l||y_l/|y_l|+u| = |x|+2|y_l|θ(y_l) (v = −u); in type P with (|x|u)_l: |x−y_l−|x|u| ≤ 2|x|θ(x)+|y_l|.

*Scales ρ ≤ c_3|x|, c_3 = c_3(n) small.* Fix the ratio ρ = 2^{−u−i} for x ∈ A_i. Cut A_i in cubes J of side ≈ ρ. For x ∈ J the ρ-term is ≤ C∏⟨f_l⟩_{CJ}, and by Hölder
 ∫_J∏⟨f_l⟩^p_{CJ}w ≤ Cα_{CJ}∏(∫_{CJ}f_l^rw)^{1/m} (because |J|^{−mp}σ(J)^{mp/r′}w(J) = α_J). So the L^p(w)-norm of this part is ≤ C(sup α_{CJ})^{1/p} ≤ Ck^{m}2^{−cu} by (E2) (type D: k^{r/p} = k^m; type P: k ≤ k^m;
for cubes with α ≤ C note 2^{−u} ≥ c/k if n ≥ 2, so there are ≤ C log k such terms, which contribute ≤ C log k ≤ Ck^m; for n = 1 there are ≤ C terms). Sum over u.

*Scales ρ > c_3|x|.* ρ = 2^{−j}, x ∈ A_i, j ≤ i+j_0; then |y_l| ≤ C2^{−j}. Let M_jf = 2^{jn}∫_{B_{j−j_1}}f; in type D M′_jf = 2^{jn}∫_{B_{j−j_1}}min(1,2^j|y|θ(y))f, in type P M′_jf = 2^{jn}∫_{B_{j−j_1}}min(1,2^j|y|)f. Then the sum of these terms is
 ≤ C(P_1+Σ_{l=1}^mP_2^{(l)}), P_2^{(l)}(x) = Σ_{j≤i+j_0}M′_jf_l∏_{q≠l}M_jf_q, P_1(x) = Σ_{j≤i+j_0}2^{j−i}τ(x)∏_qM_jf_q, τ = 1 (type D), τ = θ(x) (type P).

*Type D.* Hölder on A_i and σ(A_i)^{1/r′} ≈ k2^{−i(n−1/(kr))}, (∫_{A_i}θ^{r′}σ)^{1/r′} ≤ C2^{−i(n−1/(kr))} give
 2^{−j/(kr)}M_jf_l ≤ CkΣ_{i≥j−j_1}2^{−(i−j)(n−1/(kr))}F_{l,i}, 2^{−j/(kr)}M′_jf_l ≤ CΣ_{i≥j−j_1}2^{−(i−j)(n−1/(kr))}F_{l,i}.
So the ℓ^r(j)-norms are ≤ Ck‖f_l‖ and ≤ C‖f_l‖. With c_j = M′_jf_l∏_{q≠l}M_jf_q and w(A_i) ≈ 2^{−i/k}: ‖P_2^{(l)}‖^p ≤ CΣ_i2^{−i/k}(Σ_{j≤i+j_0}c_j)^p ≤ Ck^pΣ_j2^{−j/k}c_j^p, because with d_j = 2^{−j/(kp)}c_j this is the convolution with
(2^{−q/(kp)})_{q≥−j_0} on ℓ^p, whose ℓ¹-norm is ≤ Ck. Since 2^{−j/k} = ∏_{q=1}^m2^{−jp/(kr)}, Hölder gives Σ_j2^{−j/k}c_j^p ≤ C(k^{m−1})^p∏‖f_q‖^p. So ‖P_2^{(l)}‖ ≤ Ck^m∏‖f_q‖. In P_1 the factor 2^{j−i} makes the convolution bounded on ℓ^p uniformly in k:
‖P_1‖^p ≤ CΣ_j2^{−j/k}∏(M_jf_q)^p ≤ C(k^m)^p∏‖f_q‖^p.

*Type P.* Now w(A_i) ≈ k^p2^{−iβ}, β = r(n−1/(kr′)) ≥ r(n−1/2) > 0, σ(A_i)^{1/r′} ≈ 2^{−i/(kr′)}. So w(A_j)^{1/r}M_jf_l ≤ Ck^{p/r}Σ_{i≥j−j_1}2^{−(i−j)/(kr′)}F_{l,i}, with ℓ^r-norm ≤ Ck^{1/m+1}‖f_l‖; in M′_j there is the additional factor ≤ C2^{j−i}, so the
ℓ^r-norm of w(A_j)^{1/r}M′_jf_l is ≤ Ck^{1/m}‖f_l‖. As w(A_i) decays geometrically, ‖P_2^{(l)}‖^p ≤ CΣ_jw(A_j)c_j^p ≤ C(k^{1/m}k^{(m−1)(1+1/m)})^p∏‖f_q‖^p = C(k^m)^p∏‖f_q‖^p. Finally ∫_{A_i}θ^pw ≤ C2^{−iβ} ≤ Ck^{−p}w(A_i), so
‖P_1‖^p ≤ Ck^{−p}Σ_jw(A_j)∏(M_jf_q)^p ≤ Ck^{−p}(k^{m+1})^p∏‖f_q‖^p = C(k^m)^p∏‖f_q‖^p. Hence ‖T‖ ≤ Ck^m. ∎

## III.3 Lower bound ‖A_{S,m}‖ ≥ ck^{m+1}

Translate the weight (or choose the lattice) so that the centre, still called 0, has all coordinates 1/3 in the standard lattice. Then the dyadic cube Q_j ∋ 0 of side 2^{−j} satisfies B(0,2^{−j}/3) ⊂ Q_j ⊂ B(0,2√n2^{−j}) (the relative positions of
1/3 in dyadic intervals are 1/3 and 2/3). S := {Q_0,…,Q_k} is 2-Carleson. The masses of Q_j are comparable with those of B_j; in particular [w] has the lower bounds of the theorem.

*Type D.* Choose a constant q_0 with σ(Q_{j+q_0}) ≤ σ(Q_j)/2, f := Σ_{j=0}^k⟨σ⟩_{Q_j}^{−1}σ1_{Q_j∖Q_{j+q_0}}, g = 1_{Q_0}. Then ⟨f⟩_{Q_j} ≥ 1/2, ‖f‖^r_{L^r(w)} ≤ CΣ_j⟨σ⟩_{Q_j}^{−r}σ(Q_j) = CΣ_j2^{−jn}⟨σ⟩_{Q_j}^{−(r−1)} ≤ CΣ_{j=0}^kk^{−r}2^{−j/k} ≤ Ck^{1−r},
w(Q_j) ≥ ck for 0 ≤ j ≤ k, w(Q_0) ≤ Ck. So Φ_S(f,g)/(‖f‖^m‖g‖_{L^{p′}(w)}) ≥ ck²k^{−m(1−r)/r}k^{−1/p′} = ck^{2+m−1/p−1/p′} = ck^{m+1}.

*Type P.* f = σ1_{Q_0}, ‖f‖^{mp}_{L^r(w)} = σ(Q_0) ≤ Ck, and ‖Σ_j⟨σ⟩^m_{Q_j}1_{Q_j}‖^p_{L^p(w)} ≥ cΣ_{j=0}^k⟨σ⟩^{mp}_{Q_j}w(Q_j∖Q_{j+q_0}) (bounded overlap), with q_0 such that w(Q_{j+q_0}) ≤ w(Q_j)/2; this is ≥ cΣ_{j=0}^k(k2^{jn−j/k})^{r}k^p2^{−jr(n−1/(kr′))} ≥ ck^{r+p+1}.
So ‖A_{S,m}‖^p ≥ ck^{mp+p}. ∎

(In III.2 the ratio 2^{−u} is ≥ c/k because ρ ≥ cd(x) ≥ c|x|/k.)

# Part IV. All Riesz transforms, upper bounds: Claims 4(a), 4(b)

Here N := N_2(w) ≥ N_1(w); all results of Part II hold with this N. C, c do not depend on the integer q ≥ q_0(n) below; every dependence on q is written out. (T1), (T2) hold for each direction j in place of 1 (R_j^{(1)}, R_j^{(1)}−R_j^{(2)}).

## IV.1 Separated and concentrated cubes

Divide a cube R in 2^{qn} subcubes of side 2^{−q}ℓ(R), ε_q := 2^{−qn−2}. *R is q-separated* if there are two non-adjacent subcubes J(R), J′(R) (closures disjoint) with w(J(R)) ≥ ε_qw(R), σ(J′(R)) ≥ ε_qσ(R). Then in some direction j the
difference (x−y)_j, x ∈ J(R), y ∈ J′(R), has a constant sign and modulus ≥ 2^{−q}ℓ(R).
*Otherwise R is q-concentrated*: let J_0, J_1 be subcubes of maximal w- resp. σ-mass (≥ 2^{−qn}w(R), 2^{−qn}σ(R)). Non-adjacency to J_0 excludes σ-mass ≥ ε_qσ(R), so σ(R∖3J_0) ≤ σ(R)/4, J_1 ⊂ 3J_0, and in the same way w(R∖3J_1) ≤ w(R)/4. So the cube
R^♭ := 5J_0, ℓ(R^♭) = 5·2^{−q}ℓ(R), has w(R∩R^♭) ≥ (3/4)w(R), σ(R∩R^♭) ≥ (3/4)σ(R).

(4.1) [w] ≤ CN^p. *Proof.* Take a cube R with α_R ≥ [w]/2 and q fixed. If R is concentrated, α_{R^♭} ≥ (2^q/5)^{nr}(3/4)^rα_R ≥ 4α_R for q ≥ q_0: contradiction. If it is separated, (T1) for one cube with f_i = σ1_{J′(R)}, g = 1_{J(R)} gives α_R^{1/p} ≤ CN. ∎

(4.2) *Absorption.* Let 𝓡 be a (0.2)-family of q-concentrated cubes. By the three lattice theorem R^♭ ⊂ R^♯ ∈ ∪_ι𝒟^ι, ℓ(R^♯) ≤ 15·2^{−q}ℓ(R). For fixed ι the family of these R^♯ has multiplicity ≤ C and Carleson constant ≤ Cq: for Q′ ∈ 𝒟^ι the R with
ℓ(R) ≤ ℓ(Q′), R^♯ ⊂ Q′, lie in 3Q′ up to boundedly many neighbours, Σ|R^♯| ≤ C2^{−qn}|Q′|; for each of the ≤ q+C sizes ℓ(R) > ℓ(Q′) with R^♯ ⊂ Q′ there are ≤ C cubes R, Σ|R^♯| ≤ C|Q′|. So the R^♯ split into ≤ Cq 2-Carleson families of distinct cubes.

## IV.2 Direct part

**Proposition 7.** For S as in (0.2), Q ∈ S_a, Λ = 2^a and all q ≥ q_0: Λσ(Q)^{−1}Σ_{R∈S_a,R⊂Q}σ(R) ≤ C{2^{Cq}G′_a + q2^{−qnr}X}, with X, G′_a, e_1 from II.3.

*Proof.* Concentrated R: ⟨σ1_Q⟩_{R^♯} ≥ (3/4)σ(R)/|R^♯| ≥ c2^{qn}⟨σ⟩_R, w(R^♯) ≥ (3/4)w(R). So ΛΣσ(R) ≤ Σ⟨σ⟩_R^rw(R) ≤ C2^{−qnr}Σ_{R}⟨σ1_Q⟩^r_{R^♯}w(R^♯) ≤ Cq2^{−qnr}Xσ(Q), by (4.2) and the definition of X.
Separated R, p ≥ 2: F_R := E_R∖3J′(R), |F_R| ≥ (1−η−(3·2^{−q})^n)|R| ≥ |R|/4, disjoint. Split F_R in 2n parts which are separated from J′(R) in a direction (j,±) by ≥ 2^{−q}ℓ(R); (T1) with f_1 = σ1_{J′(R)}, f_i = σ1_R, g = 1_{part} gives a_R = w(F_R)/w(R) ≤ 2^{Cq}N^p/Λ.
By (3.1), b_R^{r−1} ≥ c2^{−Cq}N^{−p}, b_R = σ(F_R)/σ(R), hence Σσ(R) ≤ 2^{Cq}N^{p/(r−1)}Σσ(F_R) ≤ 2^{Cq}N^{p/(r−1)}σ(Q). By (4.1), ΛN^{p/(r−1)} ≤ CG′_a.
Separated R, p < 2: pass to the up-tree 𝒯 of II.3(b) (formed in the set 𝓡 of separated R ∈ S_a, R ⊂ Q) with A = 2^{Cq} so large that 2A^{−r} ≤ ε_q/2; Σ_𝓡σ(R) ≤ 2AΣ_𝒯σ(T), and V_T := J(T)∖∪(children) are disjoint with w(V_T) ≥ (ε_q/2)w(T).
Then argue as in II.3(d), p < 2, with J′(T) ⊂ T instead of Z_T′∩Q and V_T ⊂ J(T) (split 𝒯 in n classes according to the direction): now Σ_T1_{J′(T)} ≤ Σ_T1_T, and no condition "good" is needed. (3.7), (3.8) hold with 2^{Cq} instead of λ^C. ∎

As in II.4 (now with 2^{q_a} ≈ C_8([w]/2^a)^ε, ε small, C_8 large): X ≤ C[w]^{e_1}N^p and 2^aκ_a ≤ C(2^a/[w])^{ε_1}[w]^{e_1}N^p, ε_1 > 0. So
 (4.3) Σ_a(2^aκ_a)^{1/p} ≤ C[w]^{e_1/p}N; e_1/p = 1/(p(mp−1)) (p ≥ 2), = 1/(2mp−2) (p < 2).

## IV.3 Dual part

Fix S as in (0.2), a, f, g with norm 1, and 𝒫 from Lemma 2 with the *fixed* A = 4; D_a := Σ_{P∈𝒫}⟨f⟩_P^mg_Pw(P). 𝒫 is σ-Carleson with constant 2.

(4.4) For all p: D_a ≤ CΛ^{1/(mp+p′)}N (here take A = 4·8^n in Lemma 2, as in Prop. 4). Indeed the proof of Prop. 4(ii) gives D_a ≤ CN′ if N′ ≥ Λ, D_a ≤ CN′(Λ/N′)^{1/(1+m(p−1))} if N′ ≤ Λ, with N′ = N_1 ≤ N; this is increasing in N′, so it holds with N. If N ≤ Λ, use N ≥ cΛ^{1/p} from (4.1):
N(Λ/N)^{1/(1+m(p−1))} ≤ CNΛ^{(1−1/p)/(1+m(p−1))} = CNΛ^{1/(mp+p′)}.

**Proof of Claim 4(a) for p ≤ 2.** By Lemma 2, (4.3) and (4.4) ‖A_{S,m}‖ ≤ C([w]^{1/(2mp−2)}+[w]^{1/(mp+p′)})N (for p = 2: 1/(4m−2) ≤ 1/(2m+2)). ∎
For p = 2, (4.1) gives also ‖A_{S,m}‖ ≤ C(N^{1+2/(4m−2)}+N^{1+2/(2m+2)}) ≤ CN^{1+1/(m+1)}: this is **Claim 4(b) for p = 2**, without a logarithm (m ≥ 2: 2m−1 ≥ m+1).

**The case p > 2.** Let 𝔸 := sup‖A_{S′,m}‖ over all 2-Carleson families of distinct cubes in all dyadic lattices; 𝔸 < ∞ by Part II. Let q ≥ q_0.

*Concentrated P.* With f^♯ := σM^σ_𝒟φ (‖f^♯‖_{L^r(w)} ≤ C) and P^♯ from (4.2): ⟨f^♯⟩_{P^♯} ≥ |P^♯|^{−1}⟨φ⟩^σ_P(3/4)σ(P) ≥ c2^{qn}⟨f⟩_P and ∫_{P^♯}(M^w_𝒟g)w ≥ (3/4)g_Pw(P). So by (4.2)
 (4.5) Σ_{P conc.}⟨f⟩_P^mg_Pw(P) ≤ C2^{−qnm}Σ_P⟨f^♯⟩^m_{P^♯}∫_{P^♯}(M^w_𝒟g)w ≤ Cq2^{−qnm}𝔸.

*Separated P.* The splitting lemma holds for every measure (take every t-th generation). So the separated P ∈ 𝒫 form ≤ C2^{Cq} classes 𝒬 such that in each class the direction j and the sign are fixed and the smaller cubes P′ ⊊ P, P′ ∈ 𝒬, have total σ-mass
≤ (ε_q/2)σ(P). Put H_P := J′(P)∖∪_{P′∈𝒬,P′⊊P}P′: disjoint, σ(H_P) ≥ (ε_q/2)σ(P). Three facts for a class 𝒬:

(4.6) ‖(Σ_{P∈𝒬}⟨h⟩_P^{2m}1_P)^{1/2}‖_{L^p(w)} ≤ 2^{Cq}N‖h‖^m_{L^r(w)} for h = f, and for h = Σ_{P∈𝒬′}⟨σ⟩_P^{−1}σ1_{H_P}, 𝒬′ ⊂ 𝒬 (then with the sum over P ∈ 𝒬′).
*Proof.* Let h_P := ⟨φ⟩^σ_Pσ1_{H_P} (h = f), resp. h_P := ⟨σ⟩_P^{−1}σ1_{H_P}. ‖Σh_P‖_{L^r(w)} ≤ C‖h‖ and ∫h_P ≥ 2^{−Cq}∫_Ph [for h = f: ∫h_P ≥ (ε_q/2)⟨f⟩_P|P|. For the second h: ∫h_P ≥ (ε_q/2)|P|, which is all that will be used: read the left side of (4.6) with ⟨h⟩_P replaced by
its lower bound ε_q/2]. For x ∈ J(P) the kernel of R_j^{(1)} has a constant sign for y_1 ∈ H_P, so |R_j^{(1)}(h_P,h,…,h)(x)| ≥ 2^{−Cq}|P|^{−1}∫h_P·⟨h⟩_P^{m−1}. By Khintchine (random signs in the first entry)
 ‖(Σ_P|R_j^{(1)}(h_P,h,…,h)|²)^{1/2}‖_{L^p(w)} ≤ CN‖Σh_P‖‖h‖^{m−1}. So (4.6) holds with 1_{J(P)} in place of 1_P. As w(J(P)) ≥ ε_qw(P), for c_P ≥ 0 and 0 ≤ ψ ∈ L^{(p/2)′}(w): Σc_P²∫_Pψw ≤ ε_q^{−1}Σc_P²∫_{J(P)}(M^w_𝒟ψ)w, so
 ‖Σc_P²1_P‖_{L^{p/2}(w)} ≤ Cε_q^{−1}‖Σc_P²1_{J(P)}‖_{L^{p/2}(w)}. ∎

(4.7) Σ_{P∈𝒬}b_P^{1/r′}⟨f⟩_P^mg_Pw(P) ≤ 2^{Cq}N, where F_P := E_P∖3J′(P), a_P = w(F_P)/w(P), b_P = σ(F_P)/σ(P), a_Pb_P^{r−1} ≥ c/Λ. *Proof.* As (3.4): F_P is a union of 2n parts separated from H_P ⊂ J′(P) in a direction; use (T2) with the part of largest σ-mass
(2n subclasses), f_{1,P} = b_P^{−1/r}⟨φ⟩^σ_Pσ1_{part}, f_{2,P} = ⟨φ⟩^σ_Pσ1_{H_P}, f_3 = … = f, M^w_𝒟g. ∎

(4.8) *If a family 𝒬′ satisfies Σ_{P∈𝒬′,P⊂Q}w(P) ≤ Bw(Q) for all Q ∈ 𝒬′ (B ≥ 1), then* ‖(Σ_{P∈𝒬′}g_P²1_P)^{1/2}‖_{L^{p′}(w)} ≤ CB^{1/2} (p ≥ 2).
*Proof.* 𝒬^t := {P ∈ 𝒬′: 2^t ≤ g_P < 2^{t+1}}, U_t = ∪𝒬^t ⊂ {M^w_𝒟g ≥ 2^t}. As p′/2 ≤ 1: ∫(Σg_P²1_P)^{p′/2}w ≤ Σ_t2^{(t+1)p′}∫_{U_t}(Σ_{𝒬^t}1_P)^{p′/2}w ≤ Σ_t2^{(t+1)p′}(Σ_{𝒬^t}w(P))^{p′/2}w(U_t)^{1−p′/2} ≤ B^{p′/2}Σ_t2^{(t+1)p′}w(U_t) ≤ CB^{p′/2}. ∎
Consequently, by Cauchy–Schwarz and (4.6): (4.9) Σ_{P∈𝒬′}⟨f⟩_P^mg_Pw(P) ≤ 2^{Cq}NB^{1/2} for 𝒬′ ⊂ 𝒬 as in (4.8).

*First bound.* 0 < τ ≤ 1: the P ∈ 𝒬 with b_P^{r−1} ≥ τ contribute ≤ 2^{Cq}Nτ^{−1/r} by (4.7). For the others w(P) ≤ CΛτw(F_P), F_P ⊂ P disjoint: (4.8) holds with B = CΛτ (≥ 1 unless there are no such P). With τ = Λ^{−r/(r+2)} the sum is ≤ 2^{Cq}NΛ^{1/(r+2)}.
*Second bound.* For Q ∈ 𝒬 let k_Q := w(Q)^{−1}Σ_{P∈𝒬,P⊂Q}w(P), h := Σ_{P∈𝒬,P⊂Q}⟨σ⟩_P^{−1}σ1_{H_P}. ‖h‖^r_{L^r(w)} ≤ Σ⟨σ⟩_P^{−r}σ(P) = Σw(P)/α_P ≤ Λ^{−1}k_Qw(Q). By (4.6) and Jensen (p/2 ≥ 1)
 (ε_q/2)^mk_Q^{1/2}w(Q)^{1/p} ≤ (ε_q/2)^m‖(Σ_{P⊂Q}1_P)^{1/2}‖_{L^p(w)} ≤ 2^{Cq}N(Λ^{−1}k_Qw(Q))^{1/p}, i.e. k_Q^{1/2−1/p} ≤ 2^{Cq}(N^p/Λ)^{1/p}, k_Q ≤ 2^{Cq}(N^p/Λ)^{2/(p−2)}. So (4.9) for 𝒬′ = 𝒬 gives ≤ 2^{Cq}N(N^p/Λ)^{1/(p−2)}.

Together, for every q ≥ q_0 (p > 2):
 (4.10) D_a ≤ 2^{Cq}N min(Λ^{1/(mp+2)},(N^p/Λ)^{1/(p−2)}) + Cq2^{−qnm}𝔸.

**Proof of Claim 4(a), p > 2.** Choose 2^{q_a} ≈ C_8([w]/2^a)^ε with ε small and C_8 so large that ΣCq_a2^{−q_anm} ≤ 1/2 (including the constants from Lemma 2 and from the reduction to (0.2)). With (4.3): 𝔸 ≤ C([w]^{1/(p(mp−1))}+[w]^{1/(mp+2)})N+𝔸/2, and
p(mp−1) ≥ mp+2 because mp(p−1)−p−2 ≥ 2p(p−1)−p−2 = (2p+1)(p−2) ≥ 0. As 𝔸 < ∞, 𝔸 ≤ C[w]^{1/(mp+2)}N. ∎

**Proof of Claim 4(b), p > 2, even without a logarithm.** The two entries of the minimum in (4.10) are equal for Λ = Λ_0 := cN^{(mp+2)/(m+1)}, with value ≈ N^{1/(m+1)}. Choose 2^{q_a} ≈ C_8max(2^a/Λ_0,Λ_0/2^a)^ε: the sum over a of the first terms in (4.10) is ≤ CN^{1+1/(m+1)}, the second terms are absorbed.
The direct part is ≤ C[w]^{1/(p(mp−1))}N ≤ CN^{1+1/(mp−1)} ≤ CN^{1+1/(m+1)} by (4.3), (4.1), since m(p−1) ≥ 2. So 𝔸 ≤ CN^{1+1/(m+1)}. ∎

# Part V. Examples with odd kernels: Claims 4(c) and 5(b)

**Theorem E2.** Let n ≥ 1, m ≥ 2, 1 < p < ∞, s = max(2,p′), and let T_1,…,T_M be m-linear CZ operators with kernels K_i(x−y_1,…,x−y_m), K_i ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn, K_i(−e,…,−e) = −K_i(e,…,e) for one unit vector e.
For k ≥ k_0 there are a weight w and a 2-Carleson family S such that, with q ≈ log k and Λ = kqμ, k^{r/s} ≤ μ ≤ Ck^{r/s} (r = mp),
 cΛ ≤ [w] ≤ CΛ, max‖T_i‖ ≤ CΛ^{1/p}k^{1/p′−1/s}, ‖A_{S,m}‖ ≥ cΛ^{1/p}k^{1/p′}.

*Consequences.* Let N = max‖T_i‖ (for the Riesz family N_2; all these kernels are odd). ‖A‖ ≥ ck^{1/s}N and [w] ≤ Cqk^{(mp+s)/s}, so ‖A‖ ≥ c([w]/log(e+[w]))^{1/(mp+s)}N: better than the first inequality of 4(c). N ≤ Cq^{1/p}k^{(r/s+1)/p+1/p′−1/s} = Cq^{1/p}k^{(m−1+s)/s},
so k^{1/s} ≥ c(Nq^{−1/p})^{1/(m−1+s)} and ‖A‖ ≥ cN^{1+1/(m−1+s)}(log(e+N))^{−C}. This proves **Claims 4(c) and 5(b)** for all 1 < p < ∞, n ≥ 1.

## V.1 The weight

q := ⌈(r/(s(r−1)))log_2k⌉, δ := 2^{−q}, μ := δ^{−(r−1)}, a := 1/(kq), Λ := μ/a = kqμ. ℓ_i := δ^i. Binary tree 𝕀 of generations 0,…,k: the root ∅ has the centre c_∅ = 0; a node I of generation i < k has the children I_± with centres c_{I±} = c_I±(ℓ_i/4)e.
B_I := {|x−c_I| < ℓ_i/2}. For large k the balls B_{I±} (radius δℓ_i/2) are contained in B(c_{I±},ℓ_i/1000). Pieces of ℝⁿ:
 – Σ_I := B(c_I,ℓ_i/8) (i < k); A_{J,u} := {2^{−u−1}ℓ_i/8 < |x−c_J| ≤ 2^{−u}ℓ_i/8}, J = I_±, u = 0,…,q−3 (so B(c_J,ℓ_i/8) = B_J∪∪_uA_{J,u}); Γ_I := B_I minus Σ_I and the balls B(c_{I±},ℓ_i/8); Ω_I := B_I∖(B_{I+}∪B_{I−}) = Σ_I∪Γ_I∪∪_{±,u}A_{I±,u}.
 – for generation k: A′_{I,u} := {2^{−u−1}ℓ_k/2 ≤ |x−c_I| < 2^{−u}ℓ_k/2}, u ≥ 0; exterior: A^e_u := {2^{u−1} ≤ |x| < 2^u}, u ≥ 0.
The weight:
 w = a2^{−i}|x−c_{I±}|^{−n} on A_{I±,u}; w = a2^{−i}ℓ_i^{−n} on Γ_I; w = a2^{−i}ℓ_i^{−n}max(|x−c_I|/ℓ_i,δ)^{(n+1)(r−1)} on Σ_I (I of generation i < k);
 w = a2^{−k}ℓ_k^{−n}(|x−c_I|/ℓ_k)^{−n+a} on B_I, I of generation k; w = a|x|^{−n/2} for |x| ≥ 1/2.
w on B_I depends only on x−c_I and on the generation; in particular w(B_{I+}) = w(B_{I−}).

*Slow variation.* d(x) := min(|x−c_{I+}|,|x−c_{I−}|,max(|x−c_I|,δℓ_i)) on Ω_I, d(x) := |x−c_I| on B_I of generation k, d(x) := |x| for |x| ≥ 1/2. If |x−x′| ≤ c_0d(x), c_0 small, then d(x′) ≈ d(x) and w(x′) ≈ w(x): inside a piece this is clear; at the
interfaces the values of w and d on both sides are comparable (e.g. at ∂B_J, J = I_±: a2^{−i}ℓ_{i+1}^{−n} up to constants on both sides, d ≈ ℓ_{i+1}).

*Masses.* w(A_{J,u}) ≈ w(Γ_I) ≈ a2^{−i} (J = I_±), w(Σ_I) ≤ Ca2^{−i}, so w(Ω_I) ≤ Caq2^{−i} = C2^{−i}/k; w(B_I) ≈ 2^{−k} for generation k (Σ_ua2^{−ua} ≈ 1); hence w(B_I) ≈ 2^{−i} for generation i (sum over the ≤ k generations below I).
For f ≥ 0 and a piece G with radius ρ_G let avg_G(f) := ρ_G^{−n}∫_Gf, F_G := (∫_Gf^rw)^{1/r}. If w ≈ w_G on G, Hölder gives avg_G(f) ≤ C(w_Gρ_G^n)^{−1/r}F_G. So
 (5.1) avg ≤ C(a2^{−i})^{−1/r}F_G for G = Γ_I, A_{I±,u}; ≤ C(a2^{−k−ua})^{−1/r}F_G for A′_{I,u}; ≤ C(a2^{un/2})^{−1/r}F_G for A^e_u.
 (5.2) avg_{Σ_I}(f) ≤ C(a2^{−i})^{−1/r}(∫_{|z|≤1/8}max(|z|,δ)^{−(n+1)}dz)^{1/r′}F_{Σ_I} ≤ C(a2^{−i})^{−1/r}δ^{−1/r′}F_{Σ_I} = C(Λ2^i)^{1/r}F_{Σ_I} (δ^{−1/r′} = μ^{1/r}), and
 (5.3) ℓ_i^{−n}∫_{Σ_I}f(y)(|y−c_I|/ℓ_i+δ)dy ≤ C(a2^{−i})^{−1/r}F_{Σ_I}, because ∫_{|z|≤1/8}(|z|+δ)^{r′}max(|z|,δ)^{−(n+1)}dz ≤ C (r′ > 1).
 (5.4) For J of generation i: X_J(f) := ℓ_i^{−n}∫_{B_J}f ≤ C(Λ2^i)^{1/r}F̃_J with (Σ_JF̃_J^r)^{1/r} ≤ C‖f‖_{L^r(w)}. *Proof.* By (5.1), (5.2), ∫_{Ω_{J′}}f ≤ Cℓ_{i′}^n(Λ2^{i′})^{1/r}F_{Ω_{J′}} (generation i′ < k), and the same for B_{J′}, i′ = k (aΛ ≥ 1). So
X_J(f) ≤ C(Λ2^i)^{1/r}Σ_{h≥0}δ^{hn}2^{h/r}Σ_{J′⊂J, gen. i+h}F_{J′}, and the inner sum has 2^h terms, so it is ≤ 2^{h/r′}(ΣF_{J′}^r)^{1/r}. With F̃_J := Σ_h(2δ^n)^h(Σ_{J′⊂J,gen. i+h}F_{J′}^r)^{1/r} the claim follows from Minkowski, 2δ^n ≤ 1/2. ∎

## V.2 [w] ≈ Λ

Let Q be a cube with centre x_Q and side ℓ. If ℓ ≤ c_0′d(x_Q), then α_Q ≤ C. Otherwise Q lies in one of the balls ("stations") of V.3 of radius ≈ ℓ, so it is enough to bound α on these balls:
 – B(c_I,ℓ), δℓ_i ≤ ℓ ≤ ℓ_i/8: ⟨w⟩ ≤ Ca2^{−i}ℓ_i^{−n}(ℓ/ℓ_i)^{(n+1)(r−1)}, ⟨σ⟩ ≤ ℓ^{−n}σ(Σ_I); so α ≤ CaΛ(ℓ/ℓ_i)^{r−1} ≤ CΛ;
 – B(c_J,ℓ), J of generation i, cℓ_i ≤ ℓ ≤ Cℓ_{i−1}: w ≤ C2^{−i}; σ(B(c_J,ℓ)) ≤ C{(Λ2^iℓ_i^n)^{1/(r−1)}ℓ_i^n+(a2^{−i})^{−1/(r−1)}ℓ^{nr′}}; so α ≤ C(Λ(ℓ_i/ℓ)^{nr}+1/a) if ℓ ≤ ℓ_{i−1}/8 (for larger ℓ replace J by its parent);
 – B(c_I,ℓ), ℓ ≤ ℓ_k, generation k: α ≤ C/a (power weight |x|^{−n+a}); – B(0,ℓ), ℓ ≥ 1: w ≤ C(1+aℓ^{n/2}), σ ≤ C(Λ^{1/(r−1)}+a^{−1/(r−1)}ℓ^{n+n/(2(r−1))}), so α ≤ Cℓ^{−nr}(1+aℓ^{n/2})(Λ+a^{−1}ℓ^{n(r−1)+n/2}) ≤ C(Λ+1/a).
Since 1/a = kq ≤ Λ, [w] ≤ CΛ. Conversely a cube Q ⊃ B_I of side ≤ 3ℓ_i has ⟨w⟩_Q ≥ c2^{−i}ℓ_i^{−n}, ⟨σ⟩_Q^{r−1} ≥ cσ(Σ_I)^{r−1}ℓ_i^{−n(r−1)} ≈ Λ2^iℓ_i^n: α_Q ≥ cΛ.

## V.3 Upper bound max‖T_i‖ ≤ CΛ^{1/p}k^{1/p′−1/s} =: CN_*

Let T be one of the T_i, K its kernel, κ := K(e,…,e), f_1,…,f_m ≥ 0 bounded with bounded support, ‖f_l‖_{L^r(w)} = 1. Note N_*  ≥ c(kq)^{1/p}k^{m/s+1/p′−1/s} ≥ ck^{1+(m−1)/s}q^{1/p} ≥ kq for k ≥ k_0 (μ^{1/p} ≥ k^{m/s}); this is one place where m ≥ 2 is used.

*Local part.* As in III.2: the maximal dyadic W with 10√nℓ(W) ≤ c_0inf_Wd are disjoint, cover ℝⁿ∖{centres}, satisfy ℓ(W) ≈ d and w ≈ const on 5W, and the 5W have bounded overlap; Σ_W1_WT(f_11_{3W},…,f_m1_{3W}) has norm ≤ C.
*Rest.* For x ∈ W, Rest(x) = ∫_{y∉(3W)^m}K(x−y_1,…,x−y_m)∏f_l dy. Here ρ := max_l|x−y_l| ≥ c_1d(x).

*Main terms.* If x ∈ B_{J±}, J of generation i < k, and all y_l ∈ Σ_J, then |x−y_l| ≥ ℓ_i/10, y ∉ (3W)^m. With z⁰ = ±(ℓ_i/4)(e,…,e), z = (x−y_l)_l: |z−z⁰| ≤ CΣ_l(|y_l−c_J|+δℓ_i), the segment [z⁰,z] stays at distance ≥ cℓ_i from 0, and K(z⁰) = ±(ℓ_i/4)^{−mn}κ. Hence
 ∫_{Σ_J^m}K∏f_l dy = ±4^{mn}κ c_J + O(e_J), c_J := ∏_lavg_{Σ_J}(f_l), e_J := Σ_l{ℓ_i^{−n}∫_{Σ_J}f_l(|y−c_J|/ℓ_i+δ)}∏_{l′≠l}avg_{Σ_J}(f_{l′}).
Let ε_J := ±1 on B_{J±}, 0 elsewhere. With respect to the measure w on B_∅ and the σ-algebras 𝓕_i generated by the B_J of generation i and the Ω_I of generations < i, M := Σ_Jc_Jε_J is a martingale with differences D_i = Σ_{gen J=i}c_Jε_J (𝓕_{i+1}-measurable, mean 0 on each B_J because w(B_{J+}) = w(B_{J−})).
Burkholder's inequality, at most k generations, and Hölder give ‖M‖_{L^p(w)} ≤ C‖(Σ_Jc_J²1_{B_J})^{1/2}‖_{L^p(w)} ≤ Ck^{max(0,1/2−1/p)}(Σ_Jc_J^pw(B_J))^{1/p}; by (5.2) c_J^pw(B_J) ≤ CΛ∏_l(F_{l,Σ_J})^{p}, and p = r/m, so Σ_J ≤ CΛ. As max(0,1/2−1/p) = 1/p′−1/s: ‖M‖ ≤ CN_*.

*Chain lemma.* If sets G_t and numbers c_t ≥ 0 are given and at most κ_c of the G_t contain a given point, then ‖Σc_t1_{G_t}‖^p_{L^p(w)} ≤ κ_c^{p−1}Σc_t^pw(G_t). (Hölder.)
*Mixed terms.* (5.5) Suppose sets G_J ⊂ {w-mass ≤ C2^{−i}} (J of generation i) of overlap ≤ k and numbers c_J ≤ C∏_lc_{l,J}, where c_{l,J} ≤ (Λ2^i)^{1/r}F̂_{l,J} for all l and c_{l,J} ≤ (a2^{−i})^{−1/r}F̂_{l,J} for at least one l, with Σ_JF̂_{l,J}^r ≤ C. Then
 ‖Σc_J1_{G_J}‖ ≤ Ck^{1/p′}(Λ^{(m−1)/m}a^{−1/m})^{1/p} = Ck^{1/p′}Λ^{1/p}μ^{−1/r} ≤ Ck^{1/p′}Λ^{1/p}k^{−1/s} = CN_*. In particular, by (5.2), (5.3), ‖Σ_Je_J1_{B_J}‖ ≤ CN_*.

*All other configurations* are estimated with |K| ≤ Cρ^{−mn}. Let x ∈ ℝⁿ∖{centres}, y ∉ (3W)^m, and let c_2 = c_2(n,c_1) be small.
(E) ρ > c_2, exterior station; (F_J) for a J of generation i, x ∈ B(c_J,Cℓ_i), all y_l ∈ B(c_J,Cℓ_i), ρ ≈ ℓ_i ("full scale"); (A_{J,u}) for J of generation i ≥ 1, ρ ≈ 2^{−u}ℓ_{i−1} ≥ C_3ℓ_i, x and all y_l in B(c_J,Cρ) ⊂ B(c_J,ℓ_{i−1}/8);
(S_{I,v}) for I of generation i < k, ρ ≈ 2^{−v}ℓ_i ≥ cδℓ_i, x, y_l ∈ B(c_I,Cρ) ⊂ Σ_I; (P_{I,u}) for I of generation k, ρ ≈ 2^{−u}ℓ_k, x, y_l ∈ B(c_I,Cρ) ⊂ B_I.
*One of these cases always occurs* (constants depending on c_1, c_2): if |x| ≥ 1/2 or ρ > c_2, take (E) (d(x) = |x| for |x| ≥ 1/2). Otherwise x lies in balls B_{I^{(0)}} ⊃ … ⊃ B_{I^{(j_x)}}, x ∈ Ω_{I^{(j_x)}} or j_x = k; let j ≤ j_x be maximal with ρ ≤ c_2ℓ_j. If j < j_x, then
ρ > c_2ℓ_{j+1}, x ∈ B_J with J = I^{(j+1)}, and we are in (A_{J,u}) or, if ρ ≤ C_3ℓ_{j+1}, in (F_J). If j = j_x < k, then d(x) ≤ ρ/c_1 ≤ (c_2/c_1)ℓ_j, so d(x) = |x−c_J|, J = I^{(j)}_±, and we are in (A_{J,u}) or (F_J), or d(x) = max(|x−c_I|,δℓ_j), I = I^{(j)}, and we are in (S_{I,v}).
If j = j_x = k, we are in (P_{I,u}).

*(S_{I,v}).* avg over B(c_I,Cρ) is ≤ C2^{vn}avg_{Σ_I}(f_l) ≤ C2^{vn}(Λ2^i)^{1/r}F_{l,Σ_I}; w(B(c_I,Cρ)) ≤ Ca2^{−i}2^{−v(n+(n+1)(r−1))}. For fixed v these balls are disjoint, so the p-th power of the norm is ≤ CaΛ2^{v(nr−n−(n+1)(r−1))} = CaΛ2^{−v(r−1)}.
Sum over v: ≤ C(aΛ)^{1/p} ≤ CΛ^{1/p}.

*(P_{I,u}).* As for type D in III.2: with c_u := ∏_lΣ_{u′≥u−C}2^{−(u′−u)n}avg_{A′_{I,u′}}(f_l), Hardy's inequality for the weights 2^{−ua} and (5.1): Σ_Σ_ua2^{−k−ua}(Σ_{u′≤u+C}c_{u′})^p ≤ Ca^{−p}Σ_IΣ_ua2^{−k−ua}c_u^p ≤ Ca^{−p}. So the norm is ≤ C/a = Ckq ≤ CN_*.
(Here Σ_Σ_u means the sum over I of generation k and u ≥ 0.)

*(A_{J,u}).* Put X_{l,J} = X_J(f_l), Ỹ_{l,J,u} = Σ_{u′≥u−C}2^{−(u′−u)n}avg_{A_{J,u′}}(f_l) ≤ C(a2^{−i})^{−1/r}F̂_{l,J,u}, Σ_{J,u}F̂^r_{l,J,u} ≤ C. As ℓ_i/(2^{−u}ℓ_{i−1}) = 2^{−(q−u)}, the averages over B(c_J,Cρ) are ≤ C(2^{−(q−u)n}X_{l,J}+Ỹ_{l,J,u}). Expand the product; 𝓛 = set of the l with X_{l,J}.
 – 𝓛 = {1,…,m}, i.e. all y_l ∈ B_J: then x ∉ B_J, since ρ ≥ C_3ℓ_i; so x ∈ A_{J,u′}, |u′−u| ≤ C, sets which are disjoint for different (J,u′): p-th power ≤ CΣ_{J,u}a2^{−i}2^{−(q−u)nmp}Λ2^i∏F̃^p_{l,J} ≤ CaΛ.
 – 𝓛 = ∅: chain lemma for the balls B(c_J,C2^{−u}ℓ_{i−1}), index (J,u), overlap ≤ Ckq, w-mass ≤ C2^{−i}: norm ≤ C(kq)^{1/p′}a^{−1/p} = Ckq ≤ CN_*.
 – otherwise: for fixed h = q−u ≥ 0 (5.5) with G_J = B(c_J,C2^{−u}ℓ_{i−1}) (disjoint for J of one generation, so overlap ≤ k) and an additional factor 2^{−hn}. Sum over h: ≤ CN_*.

*(F_J).* The averages over B(c_J,Cℓ_i) are ≤ C(X_{l,J}+Ỹ_{l,J,q}) (for J = ∅: ≤ C(X_{l,∅}+Σ_{u≤C}avg_{A^e_u}(f_l)), which obeys the same bounds), and all these are ≤ C(Λ2^i)^{1/r}F̂_{l,J}.
 – x ∉ B_{J+}∪B_{J−}, i < k: x lies in Ω_J or in annuli A_{J,u}, u ≥ q−C (or in A^e_u, u ≤ C, if J = ∅); w-mass ≤ C2^{−i}(1/k+a), bounded overlap: norm ≤ C(Λ/k)^{1/p}. For i = k the w-mass is ≤ C2^{−k}, but all averages are ≤ C(a2^{−k})^{−1/r}F̂: norm ≤ Ca^{−1/p}.
 – x ∈ B_{J±} (i < k) and some y_l ∉ B_J: (5.5) with the factor Ỹ_{l,J,q}: ≤ CN_*.
 – x ∈ B_{J±}, all y_l ∈ B_J, but not all in Σ_J: if some y_l ∈ Γ_J or A_{J±,u}: ℓ_i^{−n}∫_{Γ_J∪∪A_{J±,u}}f_l ≤ CΣ_u2^{−un}(a2^{−i})^{−1/r}F ≤ C(a2^{−i})^{−1/r}F_{l,Ω_J}: (5.5). If some y_l ∈ B_{J±}: ℓ_i^{−n}∫_{B_{J+}∪B_{J−}}f_l ≤ Cδ^n(Λ2^i)^{1/r}(F̃_{l,J+}+F̃_{l,J−}), and
 δ^nΛ^{1/r} ≤ δ^{1/r′}Λ^{1/r} = a^{−1/r}: again (5.5).
 – x ∈ B_{J±}, all y_l ∈ Σ_J: these are the main terms treated above (full contribution over Σ_J^m, plus the errors e_J).

*(E).* ρ ≈ 2^v, v ≥ −C. If x and all y_l are in B_∅ and ρ > c_2, we are in (F_∅). Otherwise x, y_l ∈ B(0,C2^v); the averages are ≤ C(P_{l,v}+Q_{l,v}), P_{l,v} = 2^{−vn}X_{l,∅} ≤ CΛ^{1/r}2^{−vn}, Q_{l,v} = Σ_{u≤v+C}2^{−(v−u)n}avg_{A^e_u}(f_l) ≤ Ca^{−1/r}2^{−vn/(2r)}F̂_{l,v}, Σ_vF̂_{l,v}^r ≤ C.
On B_∅ (w-mass ≤ C) the sum over v ≥ −C of the products is ≤ CΛ^{1/p}. On A^e_{v_0} (w-mass ≈ a2^{v_0n/2}) use ∏_l(P_{l,v}+Q_{l,v}) ≤ CΣ_l(P_{l,v}^m+Q_{l,v}^m), v ≥ v_0−C:
Σ_{v_0}a2^{v_0n/2}(Λ^{1/p}2^{−v_0nm})^p ≤ CaΛ and Σ_{v_0}a2^{v_0n/2}(Σ_{v≥v_0−C}a^{−1/p}2^{−vn/(2p)}F̂_{l,v}^m)^p ≤ CΣ_{v_0}(Σ_{v≥v_0−C}2^{−(v−v_0)n/(2p)}F̂_{l,v}^m)^p ≤ CΣ_vF̂_{l,v}^{mp} ≤ C.
Altogether ‖T‖ ≤ CN_*. ∎

## V.4 Lower bound

For J of generation i ≤ k−1 there is a cube Q_J ⊃ B_J in one of the 3ⁿ lattices 𝒟^ι with ℓ(Q_J) ≤ 3ℓ_i. As in V.2, w(Q_J) ≥ c2^{−i}, ⟨w⟩_{Q_J}⟨σ⟩^{r−1}_{Q_J} ≈ Λ, σ(Q_J) ≤ Cσ(Σ_J). Let f := Σ_J⟨σ⟩_{Q_J}^{−1}σ1_{Σ_J} (disjoint supports), g := 1_{B_∅}.
⟨f⟩_{Q_J} ≥ c, ‖f‖^r_{L^r(w)} ≤ Σ_J⟨σ⟩_{Q_J}^{−r}σ(Q_J) = Σ_Jw(Q_J)/α_{Q_J} ≤ Ck/Λ, Σ_J⟨f⟩^m_{Q_J}∫_{Q_J}g w ≥ cΣ_Jw(B_J) ≥ ck. Choose ι such that the J with Q_J ∈ 𝒟^ι give at least 3^{−n} of the last sum, and S := {Q_J: Q_J ∈ 𝒟^ι}. For large k the cubes Q_J are
distinct, and those of generation i+h meeting Q_J have total measure ≤ C(2δ^n)^h|Q_J|, so S is 2-Carleson. Therefore ‖A_{S,m}‖ ≥ ck/((k/Λ)^{m/r}·C) = cΛ^{1/p}k^{1/p′}. ∎

# Part VI. The second example for p < 2: Claims 4(d) and 5(c)

**Theorem E3.** Let n ≥ 1, m ≥ 2, 1 < p ≤ 2, r = mp, and let T_1,…,T_M be m-linear CZ operators with kernels K_i ∈ C¹(ℝ^{mn}∖{0}), homogeneous of degree −mn, with K_i(−ς_1e,…,−ς_me) = −K_i(ς_1e,…,ς_me) for all signs ς_l = ±1 and one unit vector e.
For k ≥ k_0 there are a weight w and a 2-Carleson family S such that, with q = ⌈(p/2)log_2k⌉, μ = 2^q (k^{p/2} ≤ μ ≤ 2k^{p/2}) and Λ = (kq)^{r−1}μ,
 cΛ ≤ [w] ≤ CΛ, max‖T_i‖ ≤ C(kq)^m, ‖A_{S,m}‖ ≥ c(Λk)^{1/p} ≥ ck^{1/2}q^{−1/p}(kq)^m.

*Consequence.* k^{1/2} ≥ c([w]q^{−(r−1)})^{1/(2r−2+p)}, so ‖A‖ ≥ c[w]^{1/(2mp+p−2)}(log(e+[w]))^{−C}max‖T_i‖: **Claims 5(c) and 4(d)** (the kernels of R_j^{(i)} are odd in all variables, so they satisfy the hypothesis for every e).

## VI.1 The weight

The same tree, balls B_I, pieces Σ_I, Γ_I, A_{J,u}, Ω_I, A′_{I,u}, A^e_u as in V.1, now with δ := 2^{−q} = 1/μ, a := 1/(kq), and with the roles of w and σ exchanged: σ := w^{−1/(r−1)} is given by
 σ = a2^{−i}|x−c_{I±}|^{−n} on A_{I±,u}; σ = a2^{−i}ℓ_i^{−n} on Γ_I; w = (a2^{−i}ℓ_i^{−n})^{−(r−1)}max(|x−c_I|/ℓ_i,δ)^{−n−1} on Σ_I (generation i < k);
 σ = a2^{−k}ℓ_k^{−n}(|x−c_I|/ℓ_k)^{−n+a} on B_I, generation k; σ = a|x|^{−n/2} for |x| ≥ 1/2.
d(x) as in V.1; slow variation as before. On Σ_I, σ ≤ a2^{−i}ℓ_i^{−n}. If σ ≈ σ_G on a piece G of radius ρ_G and σ(G) ≈ σ_Gρ_G^n, then w(G) ≈ σ(G)^{−(r−1)}ρ_G^{nr}. Therefore (J = I_±, I of generation i; constants suppressed):
 σ(A_{J,u}) ≈ σ(Γ_I) ≈ a2^{−i}, σ(Σ_I) ≤ Ca2^{−i}, σ(Ω_I) ≤ C2^{−i}/k, σ(B_I) ≈ 2^{−i}, σ(B_{I+}) = σ(B_{I−}); w(A_{J,u}) ≈ (a2^{−i})^{−(r−1)}(2^{−u}ℓ_i)^{nr}; w(Σ_I) ≈ (a2^{−i})^{−(r−1)}ℓ_i^{nr}μ = Λ2^{i(r−1)}ℓ_i^{nr};
 w(Ω_I∖Σ_I) ≤ C(a2^{−i})^{−(r−1)}ℓ_i^{nr}; for J of generation i+1: w(B_J) ≤ C2^{r−1}δ^{nr}·Λ2^{i(r−1)}ℓ_i^{nr} (i+1 < k: ≈ w(Σ_J), the deeper parts decay geometrically; for i+1 = k use Λ ≥ a^{−(r−1)}).
In particular Σ_{J⊊I}w(B_J) ≤ w(B_I)/2, so {B_J} is w-Carleson and (6.1) ‖Σ_Jc_J1_{B_J}‖^p_{L^p(w)} ≤ CΣ_Jc_J^pw(B_J) (c_J ≥ 0).

*Characteristic.* As in V.2 one checks the station balls: B_I: α ≈ Λ; B(c_J,ρ), J of generation i ≥ 1, ℓ_i/2 ≤ ρ ≤ ℓ_{i−1}/8: α ≤ C(Λ(ℓ_i/ρ)^{nr}+a^{−(r−1)}); B(c_I,2^{−v}ℓ_i) ⊂ Σ_I: α ≤ C2^{vnr}μ2^{−v(n(r−1)+n+1)} = Cμ2^{−v}; generation k: ≤ Ca^{−(r−1)};
B(0,ρ), ρ ≥ 1: w ≤ C(Λ+a^{−(r−1)}ρ^{n(r+1)/2}), σ ≤ C(1+aρ^{n/2}), α ≤ C(Λ+a^{−(r−1)}). So [w] ≈ Λ.

## VI.2 Lower bound

With Q_J ⊃ B_J as in V.4, α_{Q_J} ≈ Λ, σ(Q_J) ≈ 2^{−i}, w(Σ_J) ≥ cw(Q_J). For f_l = σ1_{B_∅}, ‖f_l‖_{L^r(w)} = σ(B_∅)^{1/r} ≤ C, and on Σ_J: Σ_{J′}⟨f⟩^m_{Q_{J′}}1_{Q_{J′}} ≥ c⟨σ⟩^m_{Q_J}. The Σ_J are disjoint and Σ_J⟨σ⟩_{Q_J}^rw(Σ_J) ≥ cΣ_Jα_{Q_J}σ(Q_J) ≥ cΛk
(sum over the generations 0,…,k−1). Choose one of the 3ⁿ lattices as in V.4: ‖A_{S,m}‖ ≥ c(Λk)^{1/p}, and (Λk)^{1/p} = (kq)^{m−1/p}(μk)^{1/p} ≥ (kq)^mq^{−1/p}k^{1/2}. ∎

## VI.3 Upper bound ‖T‖ ≤ C(kq)^m, i.e. ‖T‖^p ≤ C(kq)^r = Ca^{−(r−1)}kq

T, K as before; f_l = φ_lσ ≥ 0, ‖f_l‖_{L^r(w)} = ‖φ_l‖_{L^r(σ)} = 1. 𝓑 := {B(c_J,2^{−u}ℓ_{i−1}/8): J of generation i ≥ 1, 0 ≤ u ≤ q−2} ∪ {B(0,2^v/2): 0 ≤ v ≤ C} (contains all B_J). Two members of 𝓑 are nested or disjoint, so M_𝓑φ := sup_{x∈B∈𝓑}⟨φ⟩^σ_B is bounded on L^r(σ);
a point lies in ≤ Ckq members. Hence (with ⟨·⟩ = ⟨·⟩^σ, and by ∏_lt_l^p ≤ m^{−1}Σt_l^r)
 (6.2) Σ_{B∈𝓑}σ(B)∏_l⟨φ_l⟩_B^p ≤ Ckq, Σ_Jσ(B_J)∏_l⟨φ_l⟩^p_{B_J} ≤ Ck, and Σ_Jσ(B_J)∏_{l′≠l}⟨φ_{l′}⟩_{B_J}^{pm/(m−1)} ≤ Ck, the same for M_𝓑φ_l-minima over B_J.

The local part is bounded as before. For the rest use the cases (E), (F_J), (A_{J,u}), (S_{I,v}), (P_{I,u}) of V.3 (geometry and d are the same).

*Main terms:* J of generation i < k, x ∈ Σ_J, y_l ∈ B_{J+}∪B_{J−} for all l. For y_l ∈ B_{Jς_l}: z⁰_l = c_J−c_{Jς_l} = −ς_l(ℓ_i/4)e, |K(z)−K(z⁰)| ≤ Cℓ_i^{−mn}(|x−c_J|/ℓ_i+δ). With κ_ς := K(−ς_1e,…,−ς_me), κ_{−ς} = −κ_ς, ⟨φ_l⟩_{B_{J±}} =: m_l±d_l, |d_l| ≤ m_l,
 ∫K∏f_l dy = (ℓ_i/4)^{−mn}σ(B_{J+})^mΣ_ςκ_ς∏_l(m_l+ς_ld_l)+O(e_J(x)), e_J(x) = C(|x−c_J|/ℓ_i+δ)ℓ_i^{−mn}∏_l∫_{B_J}f_l.
Expanding the product, the term ∏m_l has the coefficient Σ_ςκ_ς = 0. So the main term is ≤ Cℓ_i^{−mn}2^{−im}Σ_l|d_{l,J}|∏_{l′≠l}m_{l′,J}. As w(Σ_J) ≈ Λ2^{i(r−1)}ℓ_i^{nr}, its p-th power norm is ≤ CΛΣ_lΣ_J2^{−i}|d_{l,J}|^p∏_{l′≠l}m^p_{l′,J}.
With the martingale φ_{l,i} := E_σ[φ_l|𝓕_i] on B_∅ (𝓕_i as in V.3), D_{l,i+1} = φ_{l,i+1}−φ_{l,i}: |d_{l,J}| ≤ (|D_{l,i+1}||_{B_{J+}}+|D_{l,i+1}||_{B_{J−}})/2, m_{l′,J} ≤ C inf_{B_J}M_𝓑φ_{l′}, 2^{−i} ≈ σ(B_{J±}). So the sum is
 ≤ CΛΣ_l∫Σ_{i<k}|D_{l,i+1}|^p∏_{l′≠l}(M_𝓑φ_{l′})^pdσ ≤ CΛk^{1−p/2}Σ_l∫(Σ_i|D_{l,i+1}|²)^{p/2}∏_{l′≠l}(M_𝓑φ_{l′})^pdσ ≤ CΛk^{1−p/2}
by p ≤ 2, Hölder (exponents r/p = m) and Burkholder's inequality in L^r(σ). And Λk^{1−p/2} ≤ C(kq)^{r−1}k ≤ C(kq)^r.
*Errors e_J:* ∫_{Σ_J}(|x−c_J|/ℓ_i+δ)^pw dx ≤ C(a2^{−i})^{−(r−1)}ℓ_i^{nr}∫_{|z|≤1/8}(|z|+δ)^pmax(|z|,δ)^{−n−1}dz ≤ C(a2^{−i})^{−(r−1)}ℓ_i^{nr} (p > 1). So the p-th power is ≤ Ca^{−(r−1)}Σ_J2^{−i}∏⟨φ_l⟩^p_{B_J} ≤ Ca^{−(r−1)}k.

(6.3) *One function on a σ-poor set.* Let J be of generation i, G_t (t = (J,u)) sets of bounded overlap with σ(G_t) ≤ C2^{−i}/k, B_t ∈ 𝓑, σ(B_t) ≤ C2^{−i}, B_t ⊃ B_J. For x ∈ B_J let U(x) := Σ_{t}2^{−h_tnm}ℓ_i^{−mn}∫_{G_t}f_l∏_{l′≠l}∫_{B_t}f_{l′}, where for each J the numbers h_t ≥ 0 take each value ≤ C times (up to an additive constant).
By Hölder U^p ≤ CΣ_t2^{−h_t}(ℓ_i^{−mn}∫_{G_t}f_l∏∫_{B_t}f_{l′})^p. Then ‖Σ_JU1_{B_J}‖^p ≤ CΛk^{1−p} ≤ C(kq)^r. *Proof.* By (6.1) and w(B_J) ≤ CΛ2^{i(r−1)}ℓ_i^{nr} it suffices to sum Λ2^{i(r−1)}2^{−h_t}σ(G_t)^{p/r′}(∫_{G_t}φ_l^rσ)^{p/r}2^{−ip(m−1)}∏_{l′≠l}⟨φ_{l′}⟩^p_{B_t}. Since p/r = 1/m, p/r′ = p−1/m, this is
≤ CΛk^{−p+1/m}(∫_{G_t}φ_l^rσ)^{1/m}(2^{−h_t}2^{−i}∏_{l′≠l}⟨φ_{l′}⟩_{B_t}^{pm/(m−1)})^{1−1/m}. Hölder and (6.2) (for each h the B_t form a family of overlap ≤ Ck) give ≤ CΛk^{−p+1/m}k^{1−1/m}. ∎

*(F_J).* – x ∈ Σ_J, not all y_l in B_{J+}∪B_{J−}: some y_l lies in Ω_J, in an annulus A_{J,u}, u ≥ q−C, or (J = ∅) in A^e_u, u ≤ C: (6.3). – x ∈ Ω_J∖Σ_J, or x in an annulus around J of radius ≈ ℓ_i, or x ∈ B_J and J of generation k: all these sets have w-mass
≤ C(a2^{−i})^{−(r−1)}ℓ_i^{nr} and bounded overlap; the averages over B(c_J,Cℓ_i) are ≤ Cℓ_i^{−n}2^{−i}⟨φ_l⟩_B with a B ∈ 𝓑 (or for J = ∅ a ball B(0,C)), so the p-th power is ≤ Ca^{−(r−1)}Σ_J2^{−i}∏⟨φ_l⟩_B^p ≤ Ca^{−(r−1)}k.
– x ∈ B_{J±}, i < k: by (6.1) and w(B_{J±}) ≤ C max(Λδ^{nr},a^{−(r−1)}δ^{nr})2^{i(r−1)}ℓ_i^{nr} ≤ C(a2^{−i})^{−(r−1)}ℓ_i^{nr}: the same bound.

*(A_{J,u}),* ρ ≈ 2^{−u}ℓ_{i−1} ≥ C_3ℓ_i. – x ∉ B_J: x ∈ A_{J,u′}, u′ ≥ u−C. The terms c_u := (2^{−u}ℓ_{i−1})^{−mn}∏_l∫_{B(c_J,Cρ)}f_l are summed over u ≤ u′+C, and w(A_{J,u′}) decays geometrically in u′; so (Hardy) the p-th power is ≤ CΣ_{J,u}w(A_{J,u})c_u^p
≤ Ca^{−(r−1)}Σ_{J,u}2^{−i}∏_l⟨φ_l⟩^p_{B(c_J,Cρ)} ≤ Ca^{−(r−1)}kq = C(kq)^r by (6.2). – x ∈ B_J: as max_l|x−y_l| ≈ ρ ≥ C_3ℓ_i, some y_l lies in A_{J,u′} with |u−u′| ≤ C: (6.3) with G_t = these annuli (bounded overlap), 2^{h_t} ≈ ρ/ℓ_i.

*(S_{I,v}).* For fixed v disjoint balls; the norm is ≤ C(sup α)^{1/p} ≤ C(μ2^{−v})^{1/p}. Sum: ≤ Cμ^{1/p} ≤ Ck^{1/2}.
*(P_{I,u}).* As type P in III.2 without gain: w(A′_{I,u})^{1/r} ≈ σ(A′_{I,u})^{−1/r′}2^{−un}ℓ_k^n, σ(A′_{I,u}) ≈ a2^{−k−ua}; so w(A′_{I,u})^{1/r}(2^{−u}ℓ_k)^{−n}∫_{B(c_I,C2^{−u}ℓ_k)}f_l ≤ CΣ_{u″≥u−C}2^{−(u″−u)a/r′}F_{l,I,u″}, ℓ^r-norm ≤ C/a. w(A′_{I,u}) decays geometrically in u,
so the p-th power is ≤ C(1/a)^{mp} = C(kq)^r.
*(E).* w(A^e_v) ≈ a^{−(r−1)}2^{vn(r+1)/2}, σ(A^e_v) ≈ a2^{vn/2}. If x ∈ B_∅, some y_l ∈ A^e_v, |v−log_2ρ| ≤ C (otherwise (F_∅)): Rest ≤ CΣ_{v≥−C}2^{−vmn}(a2^{vn/2})^{1/r′}(1+a2^{vn/2})^{(m−1)/r′} ≤ Ca^{1/r′}, p-th power ≤ CΛa^{p−1/m} ≤ C(kq)^{r}.
If x ∈ A^e_{v_0}: the averages over B(0,C2^v), v ≥ v_0−C, are ≤ C(P_v+Q_{l,v}), P_v = 2^{−vn}, Q_{l,v} = 2^{−vn}(a2^{vn/2})^{1/r′}F̂_{l,v}, Σ_vF̂_{l,v}^r ≤ C. As in V.3, with ∏(P+Q) ≤ CΣ_l(P^m+Q_l^m): Σ_{v_0}w(A^e_{v_0})2^{−v_0nr} ≤ Ca^{−(r−1)},
Σ_{v_0}w(A^e_{v_0})(Σ_{v≥v_0−C}Q_{l,v}^m)^p ≤ CΣ_vF̂_{l,v}^r ≤ C, because w(A^e_v)(2^{−vn}(a2^{vn/2})^{1/r′})^{r} ≈ 1. Altogether ‖T‖^p ≤ C(kq)^r. ∎

# Part VII. Consequences, comparison with the statements, literature, self-check

## VII.1 The section "Consequences to be checked"

*Family R_1^{(1)},…,R_1^{(m)}, n ≥ 2.* The exponent γ_1 is admissible by Claim 1 (max(‖R_1^{(1)}‖,‖R_1^{(2)}‖) ≤ N_1). If ‖A‖ ≤ C[w]^γN_1 for all w, S, then Claim 2 with [w_J] → ∞ gives γ ≥ γ_1. So the infimum is γ_1 (attained). ✔
*Family of all R_j^{(i)}, n ≥ 1.* p ≥ 2: 1/(mp+2) by 4(a), 4(c) (s = 2; the logarithm does not change the infimum). ✔ p < 2: lower bounds 1/(mp+p′) (4(c)) and 1/(2mp+p−2) (4(d)), upper bound max(1/(mp+p′),1/(2mp−2)) (4(a)). ✔
1/(mp+p′) ≥ 1/(2mp−2) ⇔ mp ≥ 2+p′, so the infimum is 1/(mp+p′) in that case. ✔

## VII.2 Where the proofs give more (or something else) than the statements

1. Claim 3 holds with log(e+N) instead of (log(e+N))².
2. Claim 4(b) holds without a logarithm for all p ≥ 2 (not only p = 2): (4.10) decays geometrically on both sides of the level 2^a ≈ N^{(mp+2)/(m+1)}.
3. Claim 4(c): the first inequality holds with (log(e+[w]))^{−1/(mp+s)} instead of (log)^{−1}.
4. Claim 5(a), p < 2: also the exponent 1/(mp+p−1) > 1/(mp+1) is reached (type P).
5. m ≥ 2 is really used: in (3.5) (choice of c_T), in (T2) (random signs on two *inputs* f_1, f_2, which leaves g free), and in e_1/p ≤ γ_1. For m = 1, n = 2, p = 2, w = |x_2|^{1−1/k} and R_1 alone, ‖R_1‖ ≈ k^{1/2}, ‖A_S‖ ≈ k, [w] ≈ k, so the analogue of Claim 1 is false for m = 1.

## VII.3 Literature used (statements quoted, not proved)

– A. Lerner, F. Nazarov, Intuitive dyadic calculus: the basics, Expo. Math. 37 (2019), arXiv:1508.05639: Theorem 3.1/Remark 3.2 (three lattices: every cube Q lies in a cube of one of 3ⁿ lattices of side ≤ 3ℓ(Q)), Lemma 6.3 (Λ-Carleson ⇔ 1/Λ-sparse), Lemma 6.6 (a Λ-Carleson family is a
 union of t families with constant 1+(Λ−1)/t). Lemma 6.6 is also used for the measure σ dx; its proof (take the cubes whose generation is ≡ j mod t; the generations have decreasing total measure) works for every measure.
– K. Li, K. Moen, W. Sun, The sharp weighted bound for multilinear maximal functions and Calderón–Zygmund operators, arXiv:1212.1054, Theorem 1.4 and Theorem 3.2: T and A_{S,m} are bounded for A_P weights, p ≥ 1 (only the finiteness is used).
– L. Grafakos, R. Torres, Multilinear Calderón–Zygmund theory, Adv. Math. 165 (2002): unweighted bounds L^{r}×…×L^{r} → L^{p} and L¹×…×L¹ → L^{1/m,∞}.
– Khintchine–Kahane, Burkholder, Hardy inequalities; Carleson embedding; dyadic maximal function for a general measure.

## VII.4 Self-check of the points which decide the validity

Second reading finished Tuesday 29 December 2026, 4:53 PM PT; every displayed exponent was recomputed by hand.

1. *Order of the constants.* Part II: n, m, p, Λ_0 → η, A (Lemma 2, tree 𝒯) → c_2 (main field), C_3 (far field) → λ ≥ 1 → C_1 = C_4λ^m → ε_0 = c_4λ^{−C_4} → C_6, C_7 (polynomial loss in λ, only in the non-slab case) → ε = e_1/(2C_7) → C_8 → λ_a = C_8([w]/2^a)^ε.
 X (Part II) and 𝔸 (Part IV) are finite before they are absorbed. Part IV: q_0(n), then A = 4 in Lemma 2 *before* q (otherwise the constant C_A would destroy the absorption of the concentrated cubes), then ε, C_8, q_a.
2. *Where cancellation could destroy the lower bounds.* (T1), (T2) contain only kernels of constant sign. The only place with a sum of terms of both signs is the field u in II.3(c): the far part is almost constant on 3T (T is good), the near part has opposite signs on J_T^+ and J_T^−, so |u| ≥ c⟨σ⟩_T^m
 on most of one of the two sides. Good/bad is relative to the top cube Q; bad cubes are paid by X with the factor λ^{−r}. The boundary cubes (F_T ⊄ Q) are paid by σ(3Q) ≤ C([w]/Λ)^{1/(r−1)}σ(Q), which does not change the final exponent, because the bound for G_a still increases like a power of Λ.
3. *Exponent check with the examples (m = 2, p = 2, r = 4).* Theorem E1: N_1 ≲ k², ‖A‖ ≳ k³, [w] ≈ k⁵: k = [w]^{1/5} = [w]^{γ_1}, k³ = (k²)^{3/2}. In II.3(c) all inequalities are equalities for this example (type P: b = 1/k, a = k^{−2}, N^p/Λ = 1/k).
 Theorem E2: [w] ≈ k³log k, N_2 ≲ k^{3/2}(log k)^{1/2}, ‖A‖ ≳ k²(log k)^{1/2}: k^{1/2} = (k³)^{1/6}, (k^{3/2})^{4/3} = k². These agree with 4(a), 4(b) (exponents 1/6 and 1+1/3), so the upper and the lower bounds are consistent.
 Theorem E3 (p < 2): [w] ≈ k^{2p−1+p/2} up to logarithms, ‖A‖/N ≳ k^{1/2} up to logarithms: exponent 1/(5p−2) = 1/(2mp+p−2) for m = 2.
4. *Consistency of Claim 1 with power weights.* w = |x|^{−n+1/k}: [w] ≈ k, ‖A‖ ≈ N ≈ k (p = 2). w = |x_2|^{(r−1)(1−1/k)}: [w] ≈ k^{r−1}, ‖A‖ ≈ (k^{r})^{1/p}, N ≥ c[w]^{1/p}, quotient ≤ [w]^{1/(p(r−1))}: this is the exponent e_1/p of the non-slab part for p ≥ 2, and it is < γ_1 exactly because m ≥ 2.

*Not checked:* no numerics; the quoted theorems of VII.3 were not reproved (the statements of Lerner–Nazarov and the title/abstract of Li–Moen–Sun were compared with the arXiv versions). No other file of the project was opened.
