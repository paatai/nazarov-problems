Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a bump condition for arbitrary measures

Read in the repository: only `blind_statements_A.md` (the statements). No other file of the folder was opened or listed and no git history was used. The published papers that were consulted are listed in Section 10.

First version saved on Monday, December 21, 2026, 22:09 PT; this version: December 21, 2026, 22:19 PT.

## 0. Verdicts

| Claim | Verdict | Proof | Comment |
|---|---|---|---|
| Theorem 1 | VALID | Sections 2–6 | complete proof; black boxes: pointwise sparse domination and the Three Lattice Theorem |
| Theorem 2 (i) | VALID | 7.1 | c = min(1, 1/(4κ_A)), κ_A from (1.1) |
| Theorem 2 (ii) | VALID | 7.2 | no doubling needed |
| Theorem 2 (iii) | VALID | 7.3 | |
| Theorem 2 (iv) | VALID | 7.4 | easy: even and odd points of Z^n; also true with finite, compactly supported measures |
| Theorem 3 (i) | VALID | 8.1 | no hypothesis on v is needed |
| Theorem 3 (ii) | VALID | 8.2 | the first half needs no hypothesis on v; the monotonicity hypothesis in the converse cannot be dropped |
| Theorem 3 (iii) | VALID | 8.3 | |

*Route for Theorem 1.* (a) For one measure σ and one dyadic lattice, 1/Λ_R(σ) ≤ 1/ψ(⟨σ⟩_R) + ‖s^{1/2}‖²_{A,R}/⟨σ⟩_R; both parts satisfy a σ-Carleson condition along a Lebesgue–Carleson family of cubes (levels of ⟨σ⟩_R for the first part, the maximal function M_A on L²(dx) for the second). The dyadic Carleson embedding theorem for arbitrary σ then gives a one-measure inequality (Lemma 1), and D(μ,ν) < ∞ with the Cauchy–Schwarz inequality gives the bilinear estimate for sparse forms (Proposition 2). (b) The operators T_δ with kernels K_δ are Calderón–Zygmund operators on L²(dx) uniformly in δ (Lemma 3). (c) f dμ and g dν are averaged over a grid of size ε, the sparse domination theorem is applied to the averaged densities, the averages are compared with averages of μ and ν over slightly larger lattice cubes, and ε → 0, which is possible because K_δ is uniformly continuous.

No correction is necessary for the validity of the claims. Clarifications:

- (R1) If D(μ,ν) < ∞, then μ and ν have no common atom: μ({x})ν({x}) > 0 gives ⟨μ⟩_Q⟨ν⟩_Q ≥ μ({x})ν({x})|Q|^{−2} → ∞ when Q shrinks to x, against Theorem 2 (i). So common atoms are allowed in the definitions, but they never occur under the hypothesis of Theorem 1.
- (R2) The proof gives C ≤ C(n,χ)(‖T‖_{L²→L²} + C_K + ‖ω‖_Dini)∏_{i=1,2}(S_{ψ_i} + κ_{A_i})^{1/2} with S_ψ = 1/ψ(1) + Σ_{k∈Z}1/ψ(2^k). So ω(1) may be dropped from C_T. The supremum in D may be restricted to the cubes of one fixed system of 3^n dyadic lattices.
- (R3) In Theorem 3 (ii), (iii) the functions A_1, ψ_2 play no role: A_1 because μ is purely singular, ψ_2 because the second entry of the minimum is already bounded for ν.

## 1. Conventions and elementary facts

"Measure" = positive locally finite Borel measure. Cubes are half-open. For a measure σ and a Borel function h ≥ 0, ⟨hσ⟩_Q = |Q|^{−1}∫_Q h dσ. 𝒟 denotes a dyadic lattice in the sense of Lerner–Nazarov (it contains the children of its cubes, two cubes of 𝒟 have a common ancestor in 𝒟, each compact set lies in a cube of 𝒟); its cubes are half-open, and two of them are nested or disjoint.

**1.1. Young functions.** Let A be a Young function (finite, convex, A(0) = 0, A ≢ 0). Then A(t) ≤ tA(1) for t ≤ 1, so A is continuous, also at 0; A(s) ≤ (s/t)A(t) for s < t, so A and A(t)/t are nondecreasing; A(t) → ∞. Fix t_A > 0 with A(t_A) = 1 and τ_A ∈ (0,1] with A(τ_A) ≤ 1/2, and put

  κ_A = ∫_{τ_A}^∞ A(t)t^{−3}dt.  (1.1)

κ_A < ∞ if and only if ∫_1^∞A(t)t^{−3}dt < ∞.

(a) ⟨|f|⟩_Q ≤ 2t_A‖f‖_{A,Q}. Indeed t ≤ t_A(1 + A(t)) for all t ≥ 0; apply it to |f|/λ with λ > ‖f‖_{A,Q} and let λ ↓ ‖f‖_{A,Q}.

(b) If κ_A < ∞, then A(t) ≤ 1/2 + 2κ_A t² for all t ≥ 0. For t ≤ τ_A this is A(t) ≤ 1/2. For t ≥ τ_A: κ_A ≥ A(t)∫_t^∞u^{−3}du = A(t)/(2t²). Consequently, for every locally integrable s ≥ 0,

  ‖s^{1/2}‖²_{A,Q} ≤ 4κ_A⟨s⟩_Q  (1.2)

(take λ² = 4κ_A⟨s⟩_Q; then ⟨A(s^{1/2}/λ)⟩_Q ≤ 1/2 + 2κ_A⟨s⟩_Q/λ² = 1; if ⟨s⟩_Q = 0, both sides are 0).

(c) (The maximal theorem of Pérez, without doubling.) Let κ_A < ∞, R_0 ∈ 𝒟, 0 ≤ f ∈ L²(R_0,dx), and M_A f(x) = sup{‖f‖_{A,R} : x ∈ R ∈ 𝒟, R ⊂ R_0} for x ∈ R_0. Then ∫_{R_0}(M_A f)²dx ≤ 4κ_A∫_{R_0}f²dx.

Proof. For t > 0 the set Ω_t = {M_A f > t} is the disjoint union of the maximal cubes R_j ⊂ R_0 of 𝒟 with ‖f‖_{A,R_j} > t. By the definition of the norm, ∫_{R_j}A(f/t)dx > |R_j|. On {f ≤ τ_A t} the integrand is ≤ 1/2, hence |R_j| ≤ 2∫_{R_j∩{f>τ_A t}}A(f/t)dx. Summing, |Ω_t| ≤ 2∫_{R_0∩{f>τ_A t}}A(f/t)dx, and with u = f(x)/t

∫_{R_0}(M_A f)² = ∫_0^∞2t|Ω_t|dt ≤ 4∫_{R_0}∫_0^{f(x)/τ_A}tA(f(x)/t)dt dx = 4∫_{R_0}f(x)²∫_{τ_A}^∞A(u)u^{−3}du dx. ∎

**1.2. Carleson sequences.** A sequence λ = (λ_R)_{R∈𝒟}, λ_R ≥ 0, is Γ-Carleson if Σ_{R∈𝒟,R⊂R_0}λ_R ≤ Γ|R_0| for every R_0 ∈ 𝒟.

(d) If λ is Γ-Carleson, F: 𝒟 → [0,∞) and R_0 ∈ 𝒟, then Σ_{R⊂R_0}F(R)λ_R ≤ Γ∫_{R_0}sup{F(R) : x ∈ R ∈ 𝒟, R ⊂ R_0}dx. (Write the left side as ∫_0^∞Σ_{R⊂R_0,F(R)>t}λ_R dt and use the Carleson condition on the maximal cubes with F(R) > t.)

(e) (Carleson embedding for an arbitrary measure σ.) Let a_R ≥ 0, a_R = 0 if σ(R) = 0, and Σ_{R⊂R_0}a_R ≤ C_1σ(R_0) for every R_0 ∈ 𝒟. Then for Borel h ≥ 0, with m_R = σ(R)^{−1}∫_R h dσ,

  Σ_{R: σ(R)>0}m_R²a_R ≤ 4C_1∫h²dσ.

Proof. By monotone convergence it is enough to sum over a finite family F ⊂ {R : σ(R) > 0}; let ∫h²dσ < ∞. Put h^∗(x) = max{m_R : x ∈ R ∈ F} (0 if there is no such R). For t > 0 let R_j be the maximal cubes of {R ∈ F : m_R > t}; they are disjoint with union {h^∗ > t}. So Σ_{R∈F,m_R>t}a_R ≤ C_1σ(h^∗ > t), and Σ_{R∈F}m_R²a_R ≤ C_1∫(h^∗)²dσ. Also tσ(h^∗ > t) ≤ ∫_{h^∗>t}h dσ, hence ∫(h^∗)²dσ ≤ 2∫hh^∗dσ ≤ 2‖h‖‖h^∗‖ in L²(σ), and ‖h^∗‖ < ∞ because F is finite. So ‖h^∗‖ ≤ 2‖h‖. ∎

**1.3. Lattices.** (Lerner–Nazarov, Theorem 3.1 and the lines before it.) There are dyadic lattices 𝒟^{(1)},…,𝒟^{(3^n)} such that every cube Q ⊂ R^n is contained in a cube R ∈ ∪_j𝒟^{(j)} with ℓ(R) ≤ 3ℓ(Q). We fix them.

## 2. The one-measure lemma

**Lemma 1.** Let (ψ,A) be admissible, 𝒟 a dyadic lattice, λ a Γ-Carleson sequence, σ an arbitrary measure. Then for every Borel h ≥ 0

  Σ_{R∈𝒟, σ(R)>0} (⟨hσ⟩_R²/β_R(σ)) λ_R ≤ C(ψ,A) Γ ∫h²dσ,  C(ψ,A) = 8S_ψ + 16κ_A, S_ψ = 1/ψ(1) + Σ_{k∈Z}1/ψ(2^k).

Proof. Let σ = s dx + σ_sing. If σ(R) > 0, then ψ ≥ 1 and (1.2) show 0 < Λ_R(σ) < ∞, so β_R(σ) ∈ (0,∞) and, with m_R as in (e),

  ⟨hσ⟩_R²/β_R(σ) = m_R²⟨σ⟩_R/Λ_R(σ), 1/Λ_R(σ) = max{1/ψ(⟨σ⟩_R), ‖s^{1/2}‖²_{A,R}/⟨σ⟩_R}

(the second entry is 0 if s = 0 a.e. on R, in agreement with the convention "+∞" in the definition). A maximum is at most the sum, so the left side of the lemma is at most Σm_R²(a′_R + a″_R) with

  a′_R = λ_R⟨σ⟩_R/ψ(⟨σ⟩_R), a″_R = λ_R‖s^{1/2}‖²_{A,R} (both replaced by 0 if σ(R) = 0).

By (e) it is enough to prove, for each R_0 ∈ 𝒟, Σ_{R⊂R_0}a′_R ≤ 2S_ψΓσ(R_0) and Σ_{R⊂R_0}a″_R ≤ 4κ_AΓσ(R_0).

*First sum.* For k ∈ Z let 𝒟_k = {R ∈ 𝒟 : R ⊂ R_0, 2^k ≤ ⟨σ⟩_R < 2^{k+1}}. The point 1 = 2^0 where the monotonicity of ψ changes is an endpoint, so ψ is monotone on [2^k,2^{k+1}] and ψ ≥ ψ_k there, where ψ_k = ψ(2^k) for k ≥ 0 and ψ_k = ψ(2^{k+1}) for k ≤ −1; Σ_k1/ψ_k = S_ψ. Let R_j be the maximal cubes of 𝒟_k; they are disjoint and each cube of 𝒟_k lies in one of them. Then

Σ_{R∈𝒟_k}a′_R ≤ (2^{k+1}/ψ_k)Σ_jΣ_{R⊂R_j}λ_R ≤ (2^{k+1}/ψ_k)ΓΣ_j|R_j| ≤ (2/ψ_k)ΓΣ_jσ(R_j) ≤ (2/ψ_k)Γσ(R_0),

because |R_j| ≤ 2^{−k}σ(R_j). Sum over k.

*Second sum.* By (d) with F(R) = ‖s^{1/2}‖²_{A,R} and by (c) with f = s^{1/2} ∈ L²(R_0,dx),

Σ_{R⊂R_0}a″_R ≤ Γ∫_{R_0}(M_A s^{1/2})²dx ≤ 4κ_AΓ∫_{R_0}s dx ≤ 4κ_AΓσ(R_0). ∎

No doubling of A, no monotonicity of tψ(t) and no property of σ was used.

## 3. The dyadic bilinear estimate

**Proposition 2.** Let D(μ,ν) < ∞, 𝒟 a dyadic lattice and λ a Γ-Carleson sequence. For Borel f, g ≥ 0

  Σ_{R∈𝒟}⟨fμ⟩_R⟨gν⟩_Rλ_R ≤ C_0ΓD(μ,ν)^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}, C_0 = (C(ψ_1,A_1)C(ψ_2,A_2))^{1/2}.

Proof. A term with μ(R) = 0 or ν(R) = 0 is zero. For the other cubes 0 < β^{(1)}_R(μ)β^{(2)}_R(ν) ≤ D(μ,ν), so the term is at most

D(μ,ν)^{1/2}·(⟨fμ⟩_R/β^{(1)}_R(μ)^{1/2})·(⟨gν⟩_R/β^{(2)}_R(ν)^{1/2})·λ_R.

Use the Cauchy–Schwarz inequality and Lemma 1 for (f,μ) and (g,ν). ∎

## 4. The truncated operators with respect to Lebesgue measure

Put T_δf(x) = ∫K_δ(x,y)f(y)dy, f ∈ L²(R^n,dx); the integral converges absolutely for every x, because |K_δ(x,y)| ≤ C_K|x−y|^{−n}1_{|x−y|>δ}.

**Lemma 3.** (1) K_δ satisfies the size condition with C_K and the smoothness condition with ω̃(t) = ω(t) + c_1t, c_1 = 2^{n+3}C_K‖χ′‖_∞. (2) K_δ is bounded and uniformly continuous on R^n×R^n. (3) sup_{δ>0}‖T_δ‖_{L²→L²} ≤ C(n)(‖T‖_{L²→L²} + C_K + ‖ω‖_Dini).

Proof. (1) The size condition is clear. Let |x−y| > 2|x−x′|. Then

K_δ(x,y) − K_δ(x′,y) = (K(x,y) − K(x′,y))χ(|x−y|/δ) + K(x′,y)(χ(|x−y|/δ) − χ(|x′−y|/δ)).

In the last term |K(x′,y)| ≤ 2^nC_K|x−y|^{−n}, since |x′−y| ≥ |x−y|/2. The difference of the values of χ is at most ‖χ′‖_∞|x−x′|/δ, and it vanishes if both distances are ≥ 2δ; otherwise |x−y| ≤ 4δ, so it is at most 4‖χ′‖_∞|x−x′|/|x−y|. The same holds in the other variable; add the two. The function ω̃ is increasing and subadditive, ω̃(0) = 0 and ‖ω̃‖_Dini = ‖ω‖_Dini + c_1.

(2) |K_δ| ≤ C_Kδ^{−n}, because K_δ(x,y) = 0 for |x−y| ≤ δ. Let |x−x′| < δ/4. If |x−y| < δ/2, then K_δ(x,y) = K_δ(x′,y) = 0. If |x−y| ≥ δ/2, then |x−y| > 2|x−x′|, and by (1) the difference is at most ω̃(2|x−x′|/δ)(2/δ)^n. This tends to 0 with |x−x′|, because ω is monotone and ∫_0^1ω(t)dt/t < ∞ forces ω(0+) = 0. The same for y.

(3) Fix (depending on n only) a smooth even φ ≥ 0, supported in {|z| ≤ 1/4}, with ∫φ = 1; put φ_δ(z) = δ^{−n}φ(z/δ) and U_δf = φ_δ∗T(φ_δ∗f). Then ‖U_δ‖_{L²→L²} ≤ ‖T‖. For bounded f with compact support, φ_δ∗f = ∫f(y)φ_δ(·−y)dy is an L²-valued integral, so U_δf(x) = ∫k_δ(x,y)f(y)dy with k_δ(x,y) = ∫φ_δ(z−x)T[φ_δ(·−y)](z)dz. Hence |k_δ(x,y)| ≤ ‖T‖‖φ_δ‖_2² = ‖T‖‖φ‖_2²δ^{−n} for all x, y. If |x−y| ≥ δ, the two bumps have disjoint supports and k_δ(x,y) = ∬φ_δ(z−x)K(z,u)φ_δ(u−y)du dz. For such z, u we have |x−u| ≥ (3/4)|x−y| > 2|x−z| and |x−y| > 2|y−u|, so

|K(z,u) − K(x,y)| ≤ |K(z,u) − K(x,u)| + |K(x,u) − K(x,y)| ≤ ((4/3)^n + 1)ω(δ/|x−y|)|x−y|^{−n}.

Therefore |k_δ − K_δ|(x,y) ≤ 3^nω(δ/|x−y|)|x−y|^{−n} for |x−y| ≥ 2δ (there K_δ = K), and |k_δ − K_δ|(x,y) ≤ (‖T‖‖φ‖_2² + C_K)δ^{−n} for |x−y| < 2δ. The integral of this bound in x or in y is at most C(n)(‖T‖ + C_K + ∫_{2δ}^∞ω(δ/r)dr/r) ≤ C(n)(‖T‖ + C_K + ‖ω‖_Dini). By Schur's test T_δ − U_δ is bounded on L² with this norm. ∎

So T_δ is a Calderón–Zygmund operator with kernel K_δ (the representation by the kernel holds at every x, in particular off the support) and constants uniform in δ. The sparse domination theorem (Lerner, Theorem 3.1, see 10.1), applied to T_δ, gives: for every bounded F with compact support there are a family S of cubes and disjoint E_Q ⊂ Q, |E_Q| ≥ η_n|Q|, with

  |T_δF(x)| ≤ C_2Σ_{Q∈S}⟨|F|⟩_Q1_Q(x) for Lebesgue-a.e. x, C_2 = C(n,χ)(‖T‖ + C_K + ‖ω‖_Dini).  (4.1)

## 5. From Lebesgue measure to arbitrary measures

(4.1) cannot be used directly for f dμ: μ may be singular, and ν may be carried by the exceptional null set. We regularize both measures, use (4.1) for the regularized functions, and return to the averages of μ and ν before the bump condition is used. (In this way no comparison of D for the regularized measures with D(μ,ν) is needed; for rapidly growing ψ such a comparison is not obvious.)

Fix δ > 0 and bounded Borel f, g with compact supports. Put B(f,g) = ∫T_{μ,δ}f·g dν = ∬K_δ(x,y)f(y)g(x)dμ(y)dν(x) (absolutely convergent).

**Regularization.** For ε > 0 let G_ε be the grid of the cubes ε(m + [0,1)^n), m ∈ Z^n, and

  f_ε = Σ_{P∈G_ε}|P|^{−1}(∫_P f dμ)1_P, g_ε = Σ_{P∈G_ε}|P|^{−1}(∫_P g dν)1_P.

These are bounded step functions with compact supports, and

  B_ε := ∫T_δf_ε(x)g_ε(x)dx = ∬K_δ^ε(x,y)f(y)g(x)dμ(y)dν(x), K_δ^ε(x,y) = the mean of K_δ over P′×P if x ∈ P′, y ∈ P.

By Lemma 3 (2), sup|K_δ^ε − K_δ| → 0 as ε → 0; since ∫|f|dμ and ∫|g|dν are finite, B_ε → B(f,g).

**The sparse bound.** Apply (4.1) to F = f_ε. The exceptional null set does not matter, because it is integrated against g_ε dx:

  |B_ε| ≤ C_2Σ_{Q∈S}⟨|f_ε|⟩_Q⟨|g_ε|⟩_Q|Q|.  (5.1)

The family S depends on ε; all bounds below do not.

**Return to μ and ν.** For Q ∈ S let Q^♯ = 3Q (concentric) if ℓ(Q) > ε, and Q^♯ = 3P_Q if ℓ(Q) ≤ ε, where P_Q ∈ G_ε contains the center of Q. In both cases

  Q ⊂ Q^♯, ⟨|f_ε|⟩_Q ≤ 3^n⟨|f|μ⟩_{Q^♯}, ⟨|g_ε|⟩_Q ≤ 3^n⟨|g|ν⟩_{Q^♯}.  (5.2)

If ℓ(Q) > ε: each P ∈ G_ε that meets Q lies in 3Q, so ∫_Q|f_ε|dx ≤ Σ_{P∩Q≠∅}∫_P|f|dμ ≤ ∫_{3Q}|f|dμ. If ℓ(Q) ≤ ε: each z ∈ Q differs from the center of Q by at most ε/2 in each coordinate, so the cube P_z ∈ G_ε containing z is P_Q or one of its neighbours; hence z ∈ P_z ⊂ 3P_Q and |f_ε(z)| ≤ ε^{−n}∫_{3P_Q}|f|dμ = 3^n⟨|f|μ⟩_{3P_Q}. The same for g.

By 1.3 choose j(Q) and R_Q ∈ 𝒟^{(j(Q))} with Q^♯ ⊂ R_Q and ℓ(R_Q) ≤ 3ℓ(Q^♯). Then ⟨|f|μ⟩_{Q^♯} ≤ 3^n⟨|f|μ⟩_{R_Q}, and the same for g, ν. (These are inclusions of sets, so mass of μ or ν on faces of cubes causes no problem.) With λ^{(j)}_R = Σ{|Q| : Q ∈ S, j(Q) = j, R_Q = R} we obtain

  |B_ε| ≤ 3^{4n}C_2Σ_{j=1}^{3^n}Σ_{R∈𝒟^{(j)}}⟨|f|μ⟩_R⟨|g|ν⟩_Rλ^{(j)}_R.  (5.3)

The sequences λ^{(j)} are η_n^{−1}-Carleson: if R_0 ∈ 𝒟^{(j)}, then Q ⊂ Q^♯ ⊂ R_Q ⊂ R_0 for every Q that contributes, so Σ_{R⊂R_0}λ^{(j)}_R ≤ Σ_{Q∈S,Q⊂R_0}|Q| ≤ η_n^{−1}Σ_{Q∈S,Q⊂R_0}|E_Q| ≤ η_n^{−1}|R_0|.

## 6. Proof of Theorem 1

By (5.3) and Proposition 2, |B_ε| ≤ CD(μ,ν)^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)} with C = 3^{5n}C_2η_n^{−1}C_0, independent of ε, δ, μ, ν. Let ε → 0:

  |∫T_{μ,δ}f·g dν| ≤ CD(μ,ν)^{1/2}‖f‖_{L²(μ)}‖g‖_{L²(ν)}.

The function T_{μ,δ}f is bounded and continuous by Lemma 3 (2). Take g = conj(T_{μ,δ}f)·1_{[−N,N)^n}; then ∫_{[−N,N)^n}|T_{μ,δ}f|²dν < ∞, and division gives (∫_{[−N,N)^n}|T_{μ,δ}f|²dν)^{1/2} ≤ CD(μ,ν)^{1/2}‖f‖_{L²(μ)}. Let N → ∞. ∎

## 7. Theorem 2

**7.1. (i).** By (1.2), ‖s^{1/2}‖²_{A,Q} ≤ 4κ_A⟨s⟩_Q ≤ 4κ_A⟨σ⟩_Q, and ψ ≥ 1. So Λ_Q(σ) ≥ c_A := min(1, 1/(4κ_A)) if σ(Q) > 0. Hence ⟨μ⟩_Q⟨ν⟩_Q ≤ (c_{A_1}c_{A_2})^{−1}β^{(1)}_Q(μ)β^{(2)}_Q(ν) for all Q (both sides are 0 if μ(Q)ν(Q) = 0). ∎

**7.2. (ii).** Let B(t) = Φ(t²); it is a Young function (a nondecreasing convex function of the convex function t², B(0) = 0, B ≢ 0). Let A(s) = sup_{t≥0}(st − B(t)). Then A(0) = 0, A ≥ 0, A is convex. Since Φ(u)/u is nondecreasing and positive for large u, B(t) ≥ c_0t² for large t with some c_0 > 0, so A is finite. A(s) ≥ s − B(1) > 0 for s > B(1), so A ≢ 0. Thus A is a Young function.

In the supremum only t > 0 with b(t) := B(t)/t ≤ s matter, and b is nondecreasing, so A(s) ≤ s|{t > 0 : b(t) ≤ s}|. By Tonelli

∫_1^∞A(s)s^{−3}ds ≤ ∫_0^∞∫_1^∞1_{b(t)≤s}s^{−2}ds dt = ∫_0^∞dt/max(1,b(t)) = ∫_0^∞min(1, t/Φ(t²))dt ≤ T + ½∫_{T²}^∞du/Φ(u) < ∞

for T large. So (ψ,A) is admissible for every ψ as in the definition.

Let σ = s dx, σ(Q) > 0. Young's inequality ab ≤ A(a) + B(b) gives ⟨s^{1/2}s^{1/2}⟩_Q ≤ 2‖s^{1/2}‖_{A,Q}‖s^{1/2}‖_{B,Q}, and ‖s^{1/2}‖²_{B,Q} = inf{ρ² : ⟨Φ(s/ρ²)⟩_Q ≤ 1} = ‖s‖_{Φ,Q}. Hence

β_Q(σ) ≤ ⟨s⟩_Q²/‖s^{1/2}‖²_{A,Q} ≤ 4‖s‖_{Φ,Q}.

If σ(Q) = 0, both sides are 0. ∎

**7.3. (iii).** Multiply (ii) for (w,Φ_1) and (v,Φ_2). The numbers β are finite, so if one factor β is 0 the product is 0 and the bound holds for that Q in any case. ∎

**7.4. (iv).** Let μ = Σδ_m over m ∈ Z^n with m_1 even, ν = Σδ_m over m ∈ Z^n with m_1 odd, ψ_1 = ψ_2 = (1+|log t|)², A_1 = A_2 = t (admissible: ∫_1^∞t^{−2}dt < ∞). A half-open cube of side < 1 contains at most one point of Z^n, so for it μ(Q)ν(Q) = 0 and the product of the β is 0. A cube of side h ≥ 1 contains at most (h+1)^n ≤ 2^n|Q| points of Z^n, so ⟨μ⟩_Q, ⟨ν⟩_Q ≤ 2^n and β_Q ≤ sup_{0<t≤2^n}t(1+|log t|)² < ∞. Thus D(μ,ν) < ∞. For y = x + e_1 each term of the double sum equals 1, so the sum is infinite. ∎

*Finite measures.* The same is true with finite measures of compact support. For k ≥ 1 let J_k = 2^{−k}e_1 + [0,2^{−k−1})^n, N_k = 2k, h_k = 2^{−k−1}/N_k, and let X_k be the N_k^n points 2^{−k}e_1 + h_km, m ∈ {0,…,N_k−1}^n. Let μ = Σ_kh_k^nΣδ_x over x ∈ X_k with m_1 even, and ν the same with m_1 odd. Then (μ+ν)(R^n) = Σ_k|J_k| < ∞. Let Q contain at least two atoms and let k be the smallest index with Q ∩ X_k ≠ ∅. Then ℓ(Q) ≥ h_k: two atoms of X_k differ by at least h_k in some coordinate, and an atom of X_k and an atom of X_j, j > k, differ by at least 2^{−k} − (3/4)2^{−k} = 2^{−k−2} ≥ h_k in the first coordinate. Each atom x ∈ X_i in Q has i ≥ k and mass h_i^n = |x + [0,h_i)^n|, h_i ≤ h_k; these small cubes are disjoint and lie in the cube of side ℓ(Q) + h_k ≤ 2ℓ(Q) with the same lower corner as Q. So ⟨μ⟩_Q, ⟨ν⟩_Q ≤ 2^n whenever μ(Q)ν(Q) > 0, and D(μ,ν) < ∞ as before. The neighbouring pairs in X_k contribute at least (N_k^n/2)h_k^{2n}h_k^{−2n} = N_k^n/2 to the double sum, which is therefore infinite.

## 8. Theorem 3

**8.1. (i).** L²(δ_0) is one-dimensional, ‖f‖_{L²(μ)} = |f(0)|, T_{μ,δ}f(x) = K(x,0)χ(|x|/δ)f(0) for x ≠ 0, and ν({0}) = 0. (γ)⇒(α): |K(x,0)| ≤ C_K|x|^{−n}, so ‖T_{μ,δ}f‖²_{L²(ν)} ≤ C_K²∫|x|^{−2n}dν‖f‖²_{L²(μ)}. (α)⇒(β): Riesz transforms are Calderón–Zygmund operators, with ω(t) = C_nt. (β)⇒(γ): take f with f(0) = 1; for each j there is N_j with ∫x_j²|x|^{−2n−2}χ(m|x|)²dν ≤ N_j² for all m ∈ N. Let m → ∞ and use Fatou's lemma (χ(m|x|) → 1 for x ≠ 0), then sum over j: ∫|x|^{−2n}dν ≤ ΣN_j² < ∞. ∎

**8.2. (ii).** Let Q_k = [−2^k,2^k)^n, |Q_k| = 2^{(k+1)n}, a_k = 4^{−kn}ν(Q_k).

*(γ) ⟺ Σ_ka_k < ∞.* For x ≠ 0 let k(x) be the least k with x ∈ Q_k. Then 2^{k(x)−1} ≤ |x|_∞ ≤ 2^{k(x)}, and Σ_{k: x∈Q_k}4^{−kn} = 4^{−k(x)n}/(1−4^{−n}) is comparable to |x|^{−2n}, with constants depending on n. Integrate in ν.

*D < ∞ ⇒ (γ).* This follows from Theorem 1 and (i). Directly: μ = δ_0 is purely singular, so β^{(1)}_{Q_k}(μ) = |Q_k|^{−1}ψ_1(|Q_k|^{−1}), and β^{(2)}_{Q_k}(ν) ≥ c_{A_2}⟨ν⟩_{Q_k} by Theorem 2 (i). So

  a_kψ_1(2^{−(k+1)n}) ≤ 4^nc_{A_2}^{−1}D for all k,  (8.0)

and Σ_ka_k ≤ 4^nc_{A_2}^{−1}DΣ_{j∈Z}1/ψ_1(2^j) < ∞. No hypothesis on v is used.

*Upper bound for β(ν).* If 0 ∈ Q, ν(Q) > 0 and A is any Young function, then by (a) and the hypothesis on v

  β_Q(ν) ≤ ⟨v⟩_Q²/‖v^{1/2}‖²_{A,Q} ≤ 4t_A²⟨v⟩_Q²/⟨v^{1/2}⟩_Q² ≤ 4t_A²C_v⟨v⟩_Q.  (8.1)

*(γ) ⇒ D < ∞ under the quasi-monotonicity of (a_k).* By the first step Σa_k < ∞. Put ã_0 = sup_{j∈Z}a_j, ã_k = sup_{j≥k}a_j for k > 0, ã_k = sup_{j≤k}a_j for k < 0. By hypothesis a_k ≤ ã_k ≤ C_0a_k, so Σã_k < ∞. Put θ_k = (ã_k + 2^{−|k|})/(ã_0 + 1). Then 0 < θ_k ≤ 1, Σθ_k < ∞, and θ_k does not increase when |k| increases with a fixed sign. For t > 0 let k(t) be the integer with 2^{k(t)−1} < t^{−1/n} ≤ 2^{k(t)}, and ψ_1(t) = 1/θ_{k(t)}. For t ≤ 1, k(t) ≥ 0 and k(t) does not increase with t, so ψ_1 is nonincreasing on (0,1]; for t ≥ 1, k(t) ≤ 0 and ψ_1 is nondecreasing on [1,∞). For m ∈ Z, k(2^m) = ⌈−m/n⌉ takes each integer value exactly n times, so Σ_m1/ψ_1(2^m) = nΣ_kθ_k < ∞. So (ψ_1,A_1) is admissible, A_1 being any admissible Young function (for instance t); let (ψ_2,A_2) be any admissible pair.

Only cubes Q ∋ 0 with ν(Q) > 0 contribute to D. Let 2^{k−1} < ℓ(Q) ≤ 2^k. Then Q ⊂ (−ℓ(Q),ℓ(Q))^n ⊂ Q_k, |Q|^{−2} ≤ 4^n4^{−kn}, k(|Q|^{−1}) = k, and by (8.1)

β^{(1)}_Q(μ)β^{(2)}_Q(ν) ≤ |Q|^{−1}θ_k^{−1}·4t²_{A_2}C_vν(Q)/|Q| ≤ 4^{n+1}t²_{A_2}C_va_k/θ_k ≤ 4^{n+1}t²_{A_2}C_v(ã_0+1). ∎

*Remark (the exact condition).* For v as in the theorem, D(μ,ν) < ∞ for some admissible pairs if and only if Σ_kã_k < ∞. "If" was just shown. "Only if": by (8.0) and the monotonicity of ψ_1, sup_{j≥k}a_j ≤ C/ψ_1(2^{−(k+1)n}) for k ≥ 0 and sup_{j≤k}a_j ≤ C/ψ_1(2^{−(k+1)n}) for k ≤ −1. Hence the quasi-monotonicity hypothesis cannot simply be dropped: let v(x) = |x|^na(|x|), a(r) = max_{j≥1}j^{−2}2^{−|log_2r−2^j|}. As log_2a is 1-Lipschitz in log_2r, v satisfies the hypothesis ⟨v⟩_Q ≤ C_v⟨v^{1/2}⟩_Q² for Q ∋ 0 (compare v with v at distance ℓ(Q), as in 8.3) and a_k is comparable to a(2^k). So Σa_k ≤ CΣ_jj^{−2} < ∞ and (γ) holds, but ã_k ≥ cj^{−2} for 2^{j−1} < k ≤ 2^j, so Σã_k = ∞ and D(μ,ν) = ∞ for all admissible pairs.

**8.3. (iii).** Let v(x) = φ(|x|), φ(r) = r^n/(1+|log r|). Since 1+|log ρ| ≤ (1+|log r|)(1+|log(ρ/r)|),

  (r/ρ)^n/(1+|log(r/ρ)|) ≤ φ(r)/φ(ρ) ≤ (r/ρ)^n(1+|log(r/ρ)|).  (8.2)

Let 0 ∈ Q, ℓ(Q) = h. Then |x| ≤ √n h on Q, so v ≤ C_nφ(h) on Q. Choose c_n > 0 with |B(0,c_nh)| ≤ h^n/2; on Q∖B(0,c_nh), of measure ≥ |Q|/2, v ≥ c′_nφ(h). So ⟨v⟩_Q ≤ C_nφ(h) ≤ C_v⟨v^{1/2}⟩_Q², and the hypothesis on v holds. By (8.1), for 0 ∈ Q,

β^{(1)}_Q(μ)β^{(2)}_Q(ν) ≤ h^{−n}(1+n|log h|)·C h^n/(1+|log h|) ≤ C n,

and the product is 0 for the other cubes; so D(μ,ν) < ∞. A_1 is irrelevant because μ is purely singular, and of (ψ_2,A_2) only the fact that A_2 is a Young function was used. On the other hand ∫|x|^{−2n}dν = |S^{n−1}|∫_0^∞dr/(r(1+|log r|)) = ∞, so by (i) T_μ is unbounded for at least one Riesz transform. Σ_k1/ψ_1(2^k) = Σ_k1/(1+|k|log 2) = ∞. ∎

(The example v ∈ A_∞ in Theorem 3 is correct: a reverse Hölder inequality ⟨v^r⟩_Q^{1/r} ≤ C⟨v⟩_Q, r > 1, and the log-convexity ‖v‖_1 ≤ ‖v‖_{1/2}^θ‖v‖_r^{1−θ} of the normalized norms give ⟨v⟩_Q ≤ C′⟨v^{1/2}⟩_Q².)

## 9. Borderline cases

1. *σ(Q) = 0.* Such cubes give zero terms in Proposition 2 and in D. If σ(Q) > 0, then 0 < β_Q(σ) < ∞ by Theorem 2 (i), so no division by 0 occurs. D(μ,ν) = 0 only if μ = 0 or ν = 0 (a large cube charges both measures otherwise).
2. *Purely singular σ.* Then a″ = 0 in Lemma 1 and only the packing of the levels {⟨σ⟩_R ~ 2^k} is used.
3. *Mixed σ.* The Orlicz entry contains the norm of s but the average of the whole σ. This is what the proof needs: a″_R = λ_R‖s^{1/2}‖²_{A,R}, and the maximal theorem is applied to the absolutely continuous part only.
4. *No doubling of A or Φ.* Only A(t) ≤ 1/2 + 2κ_At² and the weak-type argument in (c) are used.
5. *Lattices.* The sparse cubes are arbitrary cubes, σ may be non-doubling, and the Carleson embedding is used only inside one dyadic lattice. The cubes Q^♯ are first distributed among 3^n lattices, with bounded loss in ⟨|f|μ⟩ and ⟨|g|ν⟩; only then D(μ,ν) is used, on lattice cubes. The grid G_ε of the regularization and the lattices 𝒟^{(j)} are unrelated; no compatibility is needed, because the passage goes through the arbitrary cubes Q^♯. β_Q is never compared for two different cubes, so jumps or fast growth of ψ do no harm.
6. *ψ near 1.* The monotonicity changes at 1 = 2^0, an endpoint of the level intervals; a jump of ψ at 1 is harmless.
7. *The minimum is not redundant.* Let x_j = 8^je_1, I_j = x_j + [0,1)^n, μ = δ_0 + Σ_{j≥1}2^j1_{I_j}dx, ν = δ_{e_1} + Σ_{j≥1}2^{−j}1_{I_j}dx, ψ_i = (1+|log t|)², A_i = t. No Orlicz bump applies (atoms), and with ψ alone the condition fails, since on I_j the product is ψ_1(2^j)ψ_2(2^{−j}) → ∞. But D(μ,ν) < ∞: if Q meets exactly one of the sets {0}, {e_1}, I_1, I_2, …, namely I_j, and θ = |Q∩I_j|/|Q|, then β_Q(μ) ≤ 2^jθ·θ^{−1} and β_Q(ν) ≤ 2^{−j}; if it meets only an atom, the product is 0; if it meets at least two of the sets and k is the largest index of an I_k that it meets (k = 0 if there is none), then ℓ(Q) ≥ c8^k, μ(Q) ≤ 2^{k+1}, ν(Q) ≤ 2, so both averages are bounded by a constant and β ≤ sup_{0<t≤C}t(1+|log t|)².
8. *Numerical checks* (script `code_blind_A/sanity_checks.py`, not part of any proof): the quadratic form of Lemma 1 for random absolutely continuous, singular and mixed dyadic measures stays below the constant of the lemma (largest observed ratio about 2.2, bound about 88); ‖T_μ‖/D(μ,ν)^{1/2} for the Hilbert kernel and atomic measures stays bounded when the number of atoms grows (50 to 400 atoms); the averages in the finite example of 7.4 are ≤ 1 while the Hilbert–Schmidt sum grows; in Theorem 3 (iii) the supremum stays bounded while the partial integrals grow like the logarithm of the range of |log|x||.

## 10. Literature

The papers named in 10.1 and 10.2 were read in their arXiv versions (completely or in the sections quoted), except Lacey–Spencer, Hytönen and Liaw–Treil, for which only the abstract and the main statements were read.

**10.1. Black boxes, checked in the source.**

- A. K. Lerner, New York J. Math. 22 (2016), 341–349 (arXiv:1512.07247), Theorem 3.1. Hypotheses (Section 2.2 there): T is bounded on L²(R^n), Tf(x) = ∫K(x,y)f(y)dy for all x ∉ supp f, K satisfies the size condition with C_K and the smoothness condition with ω, where ω: [0,1] → [0,∞) is increasing, subadditive, ω(0) = 0 and ‖ω‖_Dini < ∞. Conclusion: for every compactly supported f ∈ L¹(R^n) there is a sparse family S with |Tf| ≤ c_n(‖T‖_{L²→L²} + C_K + ‖ω‖_Dini)Σ_{Q∈S}⟨|f|⟩_Q1_Q a.e. In the proof S = {3Q : Q ∈ F}, the cubes are half-open and η_n = 1/(2·3^n). This agrees with the statements file.
- A. K. Lerner, F. Nazarov, Expo. Math. 37 (2019), 225–265 (arXiv:1508.05639), Theorem 3.1 (Three Lattice Theorem): for every dyadic lattice 𝒟 there are 3^n dyadic lattices 𝒟^{(j)} whose union is {x(Q) + 3(Q − x(Q)) : Q ∈ 𝒟}, x(Q) being the lower corner of Q. If Q is any cube and Q_2 ∈ 𝒟 contains x(Q), ℓ(Q)/2 < ℓ(Q_2) ≤ ℓ(Q), then Q ⊂ x(Q_2) + 3(Q_2 − x(Q_2)); this is the form used in 1.3.

**10.2. What is in print.**

- The question. F. Nazarov, A. Reznikov, S. Treil, A. Volberg, J. Anal. Math. 121 (2013), 255–277 (arXiv:1202.2406), prove the L² joint Orlicz bump theorem (condition as in Theorem 2 (iii)) and ask in Section 5.2 "how one can bump general measures?", with boundedness understood as uniform boundedness of the smooth truncations; they note that Orlicz norms work only for absolutely continuous measures. For all p, absolutely continuous weights: A. K. Lerner, J. Anal. Math. 121 (2013), 141–161 (arXiv:1202.1860). So Theorem 1 for absolutely continuous measures under the hypothesis of Theorem 2 (iii) is known.
- The bump ψ(⟨σ⟩_Q) ("direct comparison bump"). R. Rahm, S. Spencer, Israel J. Math. 223 (2018), 197–204 (arXiv:1609.08214), Theorem 1.2: for weights and sparse operators, 1 < p < ∞, the separated conditions sup_Q⟨w⟩_Q⟨σ⟩_Q^{p−1}α_p(⟨σ⟩_Q) < ∞ and its dual suffice, α_p decreasing on (0,1), increasing on (1,∞), Σ_kα_p(2^k)^{−1/p} < ∞. Improved by A. K. Lerner, Proc. Amer. Math. Soc. 150 (2022), 1197–1208 (arXiv:2008.05866).
- The two packing estimates in the proof of Lemma 1 are in that note, for weights: Proposition 3.3 there is the first sum, Section 5.1 there is the second one, and Section 6.1 there compares exactly the two functionals λ_Q(σ) = ψ(σ_Q) and λ_Q(σ) = σ_Q/‖σ^{1/p}‖^p_{A,Q}. The functional Λ_Q is their minimum; the packing property (3.1) there is stable under minima, because 1/min ≤ sum.
- General measures. R. Rahm, Anal. Math. (2023), DOI 10.1007/s10476-023-0204-8 (arXiv:2101.02123), states direct comparison bumps (Theorem 1.3) for arbitrary locally finite measures, but for fractional sparse operators and p < q only; he points out that Orlicz bumps apply only to measures with densities.
- Entropy bumps (S. Treil, A. Volberg, Adv. Math. 301 (2016), 499–548; M. T. Lacey, S. Spencer, Concr. Oper. 2 (2015), 47–52) do not cover singular measures: if σ_sing(Q) > 0, then ∫_QM(1_Qσ)dx = ∞. (For t > ⟨σ⟩_Q the maximal dyadic R_j ⊂ Q with ⟨σ⟩_{R_j} > t carry σ_sing on Q, and σ(R_j) ≤ 2^nt|R_j|, so |{x ∈ Q : M(1_Qσ) > t}| ≥ σ_sing(Q)/(2^nt); integrate in t.)
- For the Hilbert transform and arbitrary measures there are characterizations by testing conditions (T. P. Hytönen, Proc. London Math. Soc. 117 (2018), 483–526, also with common atoms). They are of a different type.
- Smooth truncations and the meaning of T_μ: C. Liaw, S. Treil, Rev. Mat. Iberoam. 29 (2013), 53–74.

**10.3. The ψ-part of Theorem 1 follows from Rahm–Spencer for weights.** Suppose ⟨μ⟩_Q⟨ν⟩_Qψ_1(⟨μ⟩_Q)ψ_2(⟨ν⟩_Q) ≤ D for all Q that charge both measures, D = 2^d ≥ 1. Put α(t) = min{t^{−1/2}, ψ_1(t)ψ_2(t^{−1/2})} for t < 1, α = 1 on [1,D), α(t) = ψ_1(t)ψ_2(D/t) for t ≥ D. Then α is nonincreasing on (0,1) and nondecreasing on [1,∞), Σ_kα(2^k)^{−1/2} < ∞ by the Cauchy–Schwarz inequality, and ⟨μ⟩_Q⟨ν⟩_Qα(⟨μ⟩_Q) ≤ D for all Q. Indeed let t = ⟨μ⟩_Q, u = ⟨ν⟩_Q; then tu ≤ D. If t < 1 and u ≤ t^{−1/2}, then tuα(t) ≤ 1; if t < 1 and u > t^{−1/2}, then ψ_2(u) ≥ ψ_2(t^{−1/2}); if t ≥ D, then u ≤ D/t ≤ 1 and ψ_2(u) ≥ ψ_2(D/t). The other condition follows by symmetry. These are the hypotheses of Theorem 1.2 of Rahm and Spencer for p = 2.

**10.4. Verdict on novelty.** In print: each of the two entries of Λ_Q as a bump, the joint theorem for each entry separately in the case of weights (10.2, 10.3), and the observation that the ψ-bump makes sense and works for arbitrary measures (Rahm, p < q, sparse operators). Not found in print: the statement for p = q = 2, arbitrary measures and truncated Calderón–Zygmund operators, the cube-by-cube minimum of the two bumps, and the one-atom model of Theorem 3. The proof is a short combination of known tools (Carleson embedding, Pérez's maximal theorem, sparse domination, regularization of both measures); so Theorem 1 is a correct positive answer to the question in Section 5.2 of Nazarov–Reznikov–Treil–Volberg, but for purely singular measures its main ingredient is the known direct comparison bump.
