# Blind reconstruction — zygmund-union, claims B1–B6

**Level: 1.** I used only the setting and the statements B1–B6 given in the task message.
Sources read: `targets/ROLES.md`; `NOTE.md` §§1–3 (lines 1–45) only; Nazarov's archived English draft `paper.tex`
(5506 lines, downloaded to /tmp, not stored in the repository). Not read: `constructor_A.md`, `NOTE.md` §§4–6, `code_A/`,
`audit_hostile.md`, `AUDIT.md`. So I made **no comparison with the written proof**; that is left to the coordinator.

Status: COMPLETE (proofs §§3–10, numerics §11, verdicts §0 and §12).

## 0. Verdicts

| claim | verdict | key idea of the reconstructed proof |
|---|---|---|
| B1 | **VALID** | Glue near-extremal finite examples as D_j·(block_j + c_j) with D_{j+1} > 2 D_j L_j. A difference r > 0 then comes either from one block (D_j divides r, at most R representations) or from two blocks (D_j does not divide r, at most 1 representation). So R is preserved exactly. |
| B2 | **VALID** | Clusters {γ + s_j}_j of size ≤ J. Turán's lemma on each cluster gives the diagonal part c_J(μ)‖f‖². The off-cluster part is Hilbert–Schmidt with ‖·‖²_HS ≤ J²Rμ. This gives a lower bound on a subspace of bounded codimension; Nazarov's expansion scheme (Prop. N) and the Λ(4) bound for large E finish. |
| B3 | **VALID** | Near-coincident pairs (\|λ−λ′\| < max/K) form a matching. The cross-cluster representation function is ≤ R′(q0). Same scheme with clusters of size ≤ 2. |
| B4 | **VALID** | Split by residues mod D to reduce to D = 1. Scale-L lemma: outside ≤ 8LR exceptional frequencies, Λ1∪Λ2 is a matching at scale L, and Fejér mean + Λ(4) give a lower bound on a subspace of codimension ≤ 8LR. Run Nazarov's scheme inside the class of ≤k-arc sets: inner sets E♭_t, an explicit lower bound for ψ, and white intervals with partition size P ≤ k. |
| B5 | **VALID** (even σ_ess ⊂ [μ−s, min(1, μ+s)]) | Scale-L lemma: the compression of T_E to a cofinite set of frequencies has numerical range in [μ−s−ε_L, μ+s+ε_L], with ε_L → 0. Weyl's theorem. |
| B6(a) | **VALID** | ⇐: few large singular values of X_E plus Hilbert–Schmidt diagonal blocks give hypothesis (N2) of Prop. N. ⇒: test functions g − Ug (polar decomposition X_E = U\|X_E\|) on the large-singular-value subspace. |
| B6(b) | **VALID** (sup is attained) | Bathtub principle: for fixed f the optimal E is a sublevel set {\|f\|² ≤ c}, a union of ≤ N arcs because \|f\|² − c is a real trigonometric polynomial of degree ≤ N. Then F1 (finite sub-spectra). |

All of B2, B3, B4 and B6(a)⇐ use Nazarov's Corollary 3.5′. B4 also uses the internal structure of its proof (white
intervals, and the freedom in choosing the partition length); see [N-c] in §2, where this is checked line by line.

## 1. Conventions and elementary facts

I work on T = R/Z with Lebesgue measure μ; the map t ↦ t/2π identifies the task's R/2πZ (normalized measure) with it and
changes nothing (spectra, measures, constants). e_r(x) = e^{2πirx}; χ̂_E(r) = ∫_E e_{−r} dμ; s(E) = sup_{r≠0}|χ̂_E(r)|.
For Λ ⊂ Z: P_Λ = orthogonal projection onto L²_Λ; T_E = P_Λ χ_E P_Λ on L²_Λ, so ⟨T_E f,f⟩ = ∫_E|f|² and
⟨T_E e_λ, e_λ′⟩ = χ̂_E(λ′−λ). N_Λ(r) = #{(λ,λ′) ∈ Λ²: λ−λ′ = r}, R(Λ) = sup_{r≠0} N_Λ(r).
C(E,Λ) = sup{‖f‖²/∫_E|f|² : 0 ≠ f ∈ L²_Λ} ∈ [1, ∞] (x/0 = ∞). 𝒜_k = unions of at most k closed arcs.
W.l.o.g. R ≥ 1 (Z_0 consists of sets with at most one element, for which everything is trivial).
"Rotation" means f ↦ f(· + t); it preserves L²_Λ.

**F0 (monotonicity).** C(E,Λ) is non-increasing in E and non-decreasing in Λ. R is non-decreasing in Λ, so subsets of
Z_R-sets are Z_R-sets. Since μ is non-atomic, sup{C(E,Λ): μ(E) ≥ m} = sup{C(E,Λ): μ(E) = m}.

**F1 (finite sub-spectra).** C(E,Λ) = sup{C(E,Λ′): Λ′ ⊂ Λ finite}.
*Proof.* "≥" is F0. For f ∈ L²_Λ the partial sums f_N = Σ_{λ∈Λ,|λ|≤N} f̂(λ)e_λ tend to f in L². So ‖f_N‖² → ‖f‖² and
∫_E|f_N|² → ∫_E|f|², and the Rayleigh quotient of f is the limit of the quotients of the f_N. (If ∫_E|f|² = 0 these
quotients tend to ∞.) ∎

**F2 (symmetries).** (i) C(E, Λ+c) = C(E,Λ) for c ∈ Z, because f ↦ e_c f maps L²_Λ isometrically onto L²_{Λ+c} and keeps |f|.
(ii) Let D ∈ N, F ⊂ T measurable, E = {x : Dx ∈ F}. Then μ(E) = μ(F), and C(E, DΛ′+c) = C(F, Λ′) for every Λ′ ⊂ Z.
Indeed, f ∈ L²_{DΛ′+c} iff f(x) = e_c(x) g(Dx) with g ∈ L²_{Λ′}; then ‖f‖ = ‖g‖, and
∫_E|f|² = ∫ χ_F(Dx)|g(Dx)|² dx = ∫_F |g|², since x ↦ Dx preserves μ. (iii) R(DΛ′+c) = R(Λ′).

**F3 (disjointness).** L²_{Λ1∪Λ2} = L²_{Λ1∪(Λ2∖Λ1)} and Λ2∖Λ1 ∈ Z_R. So for unions we may assume Λ1 ∩ Λ2 = ∅;
then ‖g+h‖² = ‖g‖² + ‖h‖² for g ∈ L²_{Λ1}, h ∈ L²_{Λ2}.

**F4 (Λ(4) bound and the large-set endpoint).**
(a) If Γ ∈ Z_R and g ∈ L²_Γ, then ‖g‖_4⁴ ≤ (1+R)‖g‖_2⁴.
(b) If Λ ⊂ Γ_1 ∪ … ∪ Γ_J with Γ_j ∈ Z_R and f ∈ L²_Λ, then ‖f‖_4² ≤ J√(1+R)‖f‖_2². Hence
|∫ u|f|² dμ| ≤ J√(1+R)‖u‖_2‖f‖_2² for every u ∈ L²(T). Also C(E,Λ) ≤ 2 whenever μ(T∖E) ≤ 1/(4J²(1+R)).
*Proof.* (a) For a trigonometric polynomial g = Σ c_γ e_γ we have |g|² = Σ_r b_r e_r with b_0 = ‖g‖_2² and
b_r = Σ_{γ−γ′=r} c_γ c̄_γ′. By Cauchy–Schwarz, |b_r|² ≤ N_Γ(r) Σ_{γ−γ′=r}|c_γ|²|c_γ′|² ≤ R Σ_{γ−γ′=r}|c_γ|²|c_γ′|². Hence
Σ_{r≠0}|b_r|² ≤ R‖g‖_2⁴ and ‖g‖_4⁴ = ‖ |g|² ‖_2² = Σ_r|b_r|² ≤ (1+R)‖g‖_2⁴. For general g, use partial sums, an a.e.
convergent subsequence, and Fatou.
(b) Write Λ = ⊔ Λ_j with Λ_j ⊂ Γ_j, and f = Σ f_j with the f_j orthogonal. Minkowski and (a) give
‖f‖_4 ≤ (1+R)^{1/4} Σ‖f_j‖_2 ≤ (1+R)^{1/4} J^{1/2} ‖f‖_2. Then |∫u|f|²| ≤ ‖u‖_2‖f‖_4², and
∫_{T∖E}|f|² ≤ μ(T∖E)^{1/2}‖f‖_4² ≤ ½‖f‖_2². ∎ (This is the Λ(4) remark of NOTE §3.)
For Λ = Λ1 ∪ Λ2 with Λ_i ∈ Z_R (J = 2): **C(E,Λ) ≤ 2 if μ(E) ≥ μ_*(R) := 1 − 1/(16(1+R))**, and
|∫u|f|²| ≤ 2√(1+R)‖u‖_2‖f‖².

**F5 (Turán lower bound for Gram matrices).** Let ν_1,…,ν_J be distinct integers, μ(E) = m > 0 and a ∈ C^J. Then
∫_E |Σ_j a_j e_{ν_j}|² ≥ c_J(m) Σ|a_j|², where **c_J(m) := (m/2)(m/28)^{2(J−1)}** (decreasing in J, increasing in m).
Consequently **s(E) ≤ μ(E) − c_2(μ(E)) < μ(E)** for every E with μ(E) > 0.
*Proof.* Theorem 1.4 (draft l. 1114–1127): if p(z) = Σ_{k=1}^n c_k z^{m_k} with integers m_1 < … < m_n and E ⊂ T is
measurable, then Σ|c_k| ≤ (14/μ(E))^{n−1} sup_E|p|. Let p = Σ a_j e_{ν_j} ≠ 0; then ∫_E|p|² > 0, because p has finitely
many zeros. Put e := {x ∈ E : |p(x)|² ≤ (2/m)∫_E|p|²}. By Chebyshev, μ(E∖e) ≤ m/2, so μ(e) ≥ m/2. Theorem 1.4 on e gives
Σ|a_j| ≤ (28/m)^{J−1}((2/m)∫_E|p|²)^{1/2}, and Σ|a_j|² ≤ (Σ|a_j|)². (This is the argument of Lemma 3.3, l. 3503–3517.)
For the consequence, take r ≠ 0 and write χ̂_E(r) = |χ̂_E(r)|e^{iθ}. Since ∫_E e_r = conj(χ̂_E(r)), we get
∫_E|1 − e^{iθ}e_r|² = 2μ(E) − 2|χ̂_E(r)|. By F5 with J = 2 (frequencies 0 and r) this is ≥ 2c_2(μ(E)). ∎

**F6 (Hilbert–Schmidt counting).** Let Q be a bounded self-adjoint operator whose matrix entries in an orthonormal basis
have square sum ≤ H. Then Q is compact and Σσ_i² ≤ H. The eigenvectors with eigenvalues |σ| > η span a space V with
dim V ≤ H/η², and |⟨Qg,g⟩| ≤ η‖g‖² for every g ⊥ V.

## 2. What is used from Nazarov's draft (exact statements, line numbers of `paper.tex`)

**[N-a] Definition** (l. 2916–2927), circle version (l. 3879–3885). For n ∈ N and τ, κ > 0, f ∈ L²(T) belongs to
EP^n_loc(τ,κ) if for every t ∈ (0,τ) there are a_0(t),…,a_n(t) ∈ C with Σ|a_k(t)|² = 1 and
‖Σ_k a_k(t) f(· + kt)‖_{L²(T)} ≤ κ. (On T the shift is f_{kt}(z) = f(e^{2πikt}z), i.e. f(x+kt) additively.)

**[N-b] Corollary 3.5′** (l. 3889–3900). Let μ(Ẽ ∖ e^{2πinτ}Ẽ) = ν, f ∈ EP^n_loc(τ,κ) and ∫_{T∖Ẽ}|f|² ≤ κ̃². Then
there is Ẽ′ ⊂ Ẽ with μ(Ẽ′) ≥ ν/2 and ∫_{(T∖Ẽ)∪Ẽ′}|f|² ≤ (A‴n³μ(Ẽ)²/ν²)^{2n}(κ̃² + κ²). The standing hypotheses of
the periodic transfer (l. 3826–3843) are τ ≤ 1 and 0 < μ(Ẽ) < 1, and we use ν > 0. A‴ is absolute (w.l.o.g. ≥ 1).
Additively, e^{2πinτ}Ẽ = Ẽ + nτ. Nazarov states that §§3.1–3.2 carry over verbatim to the periodic setting (l. 3802–3824);
the task allows this to be used.

**[N-c] Structure of the proof of Corollary 3.5′ (used only in B4).** The proof of Corollary 3.5 (l. 3531–3591,
3611–3683) and its periodic adaptation (l. 3826–3876) give the following. Assume the hypotheses of [N-b] with ν > 0.
Put γ := ν/(8μ(Ẽ)) (≤ 1/8, since ν ≤ μ(Ẽ)) and M_0 := 8nμ(Ẽ)/ν (≥ 8n).
- (i) If M_0 τ > 1, then ‖f‖²_{L²(T)} ≤ (A‴n³μ(Ẽ)²/ν²)^{2n}(κ̃² + κ²). (l. 3854–3876: the single period is white, and
  one takes Ẽ′ = Ẽ.)
- (ii) If M_0 τ ≤ 1, let P be any integer with 1 ≤ P ≤ 1/(M_0τ) and put M′ := 1/(Pτ). Then M′ ≥ M_0 ≥ 1, M′τ ≤ 1 and
  1/(M′τ) = P ∈ N. Partition T into P closed arcs J of length 1/P. Call J *white* if μ(J∖Ẽ) ≥ γ|J| and *black*
  otherwise (l. 3531–3545). Let W := ∪{white J}. Then:
  - (ii-1) ∫_W |f|² ≤ (A″n²M′/γ)^{2n}(κ̃² + κ²). This is inequality (∗∗), l. 3580–3591. Its proof uses the §3.2
    approximation on intervals of length ≤ M′τ with M′ ≥ 1 (l. 2957–2972, 3434–3480; the error function Φ does not
    depend on M′), and Lemma 3.3 (l. 3491–3502) on each white J with e = J∖Ẽ, μ(e) ≥ γ|J|.
  - (ii-2) μ(Ẽ ∩ W) ≥ ν/2. This is Lemma 3.4 (l. 3611–3637; hypotheses γ < 1/2, |t| ≤ nτ) with M′ in place of M:
    ν ≤ μ(Ẽ∩W) + (2γ + 2n/M′)μ(Ẽ) ≤ μ(Ẽ∩W) + ν/4 + ν/4, since M′ ≥ M_0.

  Nazarov's own choice (l. 3848–3853) is a P with M′ ∈ [M_0, 2M_0]; this yields [N-b] with Ẽ′ = Ẽ ∩ W. The proof
  uses only three things: M′ ≥ M_0 (for ii-2), M′ ≥ 1 (approximation), and M′τ ≤ 1 with 1/(M′τ) ∈ N (periodicity of
  the white/black sets, correction c), l. 3840–3846). So every P as above is admissible. A″ is absolute.

**[N-d] Proof of Theorem 3.6** (l. 3907–4262). Ingredients: the Zygmund identity
∫_E|f|² = μ(E)‖f‖² + ⟨Q_E f,f⟩ with ‖Q_E‖²_HS = Σ_{r≠0} N_Λ(r)|χ̂_E(r)|² ≤ R(Λ)μ(E)(1−μ(E)) (l. 3913–3946); the
subspace V_E (l. 3985–4015); the near-linear dependence of shifts (l. 4024–4073); the choice of τ through the first s
with ψ(s) ≥ μ(E)/(2n) (l. 4080–4130); the expansion (l. 4132–4160); and the iteration (l. 4161–4262). Only l. 3936–3946
uses (3.1). Proposition N below is this proof with (3.1) replaced by hypothesis (N2).

## 3. Proposition N (abstract form of Nazarov's scheme)

**Proposition N.** Let Λ ⊂ Z, μ_* ∈ (0,1) and K_* ≥ 1. For each m′ ∈ (0,1) let N(m′) ∈ Z_{≥0} and K(m′) ≥ 1, such that:
- (N1) C(E,Λ) ≤ K_* whenever μ(E) ≥ μ_*;
- (N2) for every m′ ∈ (0,1) and every measurable E′ with μ(E′) = m′ there is a subspace V ⊂ L²_Λ with
  dim V ≤ N(m′) and ‖g‖² ≤ K(m′)∫_{E′}|g|² for all g ∈ L²_Λ, g ⊥ V.

Then for every E with μ(E) = m ∈ (0, μ_*): **C(E,Λ) ≤ K_* 𝒲^{⌈4n/m⌉}**, where
n := max{1, N(m/2), ⌈1/(2(1−μ_*))⌉} and 𝒲 := (4A‴n⁵/m²)^{2n}(1 + (n+1)K(m/2)). So C(E,Λ) is bounded by a function of
μ(E) that depends only on μ_*, K_* and the functions N, K.

*Remark (monotonicity is automatic).* If μ(E″) ≥ m/2, pick E′ ⊂ E″ with μ(E′) = m/2 (μ is non-atomic). The subspace V
given by (N2) for E′ then works for E″ with the same constant, because ∫_{E″}|g|² ≥ ∫_{E′}|g|².

*Proof.* Fix f ∈ L²_Λ. We build sets E = E_0 ⊂ E_1 ⊂ … with μ(E_{j+1}) ≥ μ(E_j) + m/(4n) and
∫_{E_{j+1}}|f|² ≤ 𝒲 ∫_{E_j}|f|², for as long as μ(E_j) < μ_*.

*One step.* Let G := E_j, m_j := μ(G) ∈ [m, μ_*), κ̃² := ∫_G|f|². Put ψ(s) := μ(G∖(G+s)) = μ(G) − μ(G∩(G+s)). Then:
- ψ is continuous (continuity of translation in L¹) and ψ(0) = 0;
- ∫_0^1 ψ = m_j − m_j² (Fubini: ∫_0^1 μ(G∩(G+s))ds = μ(G)²);
- with G̃ := T∖G, μ(G̃∖(G̃+s)) = μ(G̃) − (1 − 2μ(G) + μ(G∩(G+s))) = ψ(s);
- μ(G∖(G−u)) = μ(G) − μ((G+u)∩G) = ψ(u).

Since 1 − m_j > 1 − μ_* ≥ 1/(2n), we have ∫_0^1 ψ > m_j/(2n). So σ := min{s ∈ [0,1] : ψ(s) ≥ m_j/(2n)} exists,
σ > 0, ψ(σ) = m_j/(2n), and ψ < m_j/(2n) on [0,σ). Put τ := σ/n ∈ (0,1]. (This is l. 4108–4130.)

*(EP) f ∈ EP^n_loc(τ,κ) with κ² := K(m/2)(n+1)κ̃².* Let t ∈ (0,τ) and G_t := ∩_{i=0}^n (G − it). For 1 ≤ i ≤ n we have
it ∈ (0,σ), so μ(G∖(G−it)) = ψ(it) < m_j/(2n). Hence μ(G_t) > m_j/2 ≥ m/2 (l. 4098–4106).
The functions f_{it} := f(·+it) lie in L²_Λ, and ∫_{G_t}|f_{it}|² ≤ ∫_{G−it}|f(x+it)|²dx = κ̃². By (N2) and the Remark
there is V with dim V ≤ N(m/2) ≤ n. Since n+1 unknowns face at most n linear conditions, there is a ∈ C^{n+1} with
Σ|a_i|² = 1 and g := Σ a_i f_{it} ⊥ V. Pointwise Cauchy–Schwarz gives |g|² ≤ Σ_i|f_{it}|², so
‖g‖² ≤ K(m/2)∫_{G_t}|g|² ≤ K(m/2)(n+1)κ̃² = κ². This holds for every t ∈ (0,τ); that is [N-a].

*(Expand)* Apply [N-b] to Ẽ := T∖G. The hypotheses hold: τ ≤ 1; 0 < μ(Ẽ) < 1;
ν := μ(Ẽ∖(Ẽ+nτ)) = ψ(σ) = m_j/(2n) > 0; ∫_{T∖Ẽ}|f|² = κ̃². We obtain Ẽ′ ⊂ Ẽ with μ(Ẽ′) ≥ m_j/(4n) ≥ m/(4n) and
∫_{G∪Ẽ′}|f|² ≤ (A‴n³μ(Ẽ)²/ν²)^{2n}(κ̃²+κ²) ≤ (4A‴n⁵/m²)^{2n}(1 + (n+1)K(m/2)) κ̃² = 𝒲κ̃²
(using μ(Ẽ) ≤ 1 and ν ≥ m/(2n)). Put E_{j+1} := G ∪ Ẽ′.

*Iteration.* μ grows by at least m/(4n) per step. So after J ≤ ⌈4n(μ_*−m)/m⌉ ≤ ⌈4n/m⌉ steps μ(E_J) ≥ μ_*, and (N1)
gives ‖f‖² ≤ K_*∫_{E_J}|f|² ≤ K_*𝒲^J ∫_E|f|². As 𝒲 ≥ 1, the claim follows. (If κ̃ = 0 the same chain gives
‖f‖ = 0.) ∎

## 4. Two lower-bound lemmas

**Lemma H (clusters + Hilbert–Schmidt).** Let Λ ⊂ Z be partitioned into clusters (C_α), |C_α| ≤ J. Write λ ∼ λ′ when
they lie in the same cluster, and assume
N′(r) := #{(λ,λ′) ∈ Λ² : λ−λ′ = r, λ ≁ λ′} ≤ R′ for every r ≠ 0.
Then for every E′ with μ(E′) = m′ ∈ (0,1) there is a subspace V ⊂ L²_Λ with dim V ≤ 4R′m′/c_J(m′)² and
∫_{E′}|g|² ≥ (c_J(m′)/2)‖g‖² for all g ∈ L²_Λ, g ⊥ V. So (N2) holds with N(m′) = ⌊4R′m′/c_J(m′)²⌋ and
K(m′) = 2/c_J(m′).

*Proof.* Let D := ⊕_α P_{C_α}T_{E′}P_{C_α} be the cluster-block-diagonal part of T_{E′} (on L²_Λ), and Q′ := T_{E′} − D.
Both are bounded and self-adjoint. The matrix entries of Q′ are χ̂_{E′}(λ′−λ)·1[λ ≁ λ′], so their square sum is
Σ_{r≠0} N′(r)|χ̂_{E′}(r)|² ≤ R′Σ_{r≠0}|χ̂_{E′}(r)|² = R′m′(1−m′). Writing g = Σ_α g_α (orthogonal; each g_α is a
trigonometric polynomial with ≤ J frequencies), F5 gives ⟨Dg,g⟩ = Σ_α∫_{E′}|g_α|² ≥ c_J(m′)‖g‖². Apply F6 to Q′ with
η = c_J(m′)/2: V := span of eigenvectors of Q′ with |eigenvalue| > η has dim ≤ 4R′m′(1−m′)/c_J(m′)². For g ⊥ V,
∫_{E′}|g|² = ⟨Dg,g⟩ + ⟨Q′g,g⟩ ≥ (c_J − c_J/2)‖g‖². ∎

(Zygmund–Nazarov's l. 3936–4015 is the special case J = 1, R′ = R(Λ), where Turán is replaced by the exact diagonal
μ(E′).)

**Lemma C (scale-L structure of a union of two Z_R sets).** Let Λ1, Λ2 ∈ Z_R be disjoint, Λ = Λ1 ∪ Λ2, L ∈ N. Put
B_i := {λ ∈ Λ_i : ∃λ″ ∈ Λ_i with 0 < |λ−λ″| ≤ 2L}, B := B_1 ∪ B_2 and Λ⁰ := Λ∖B. Then:
1. |B| ≤ 8LR. In particular V_L := L²_B = span{e_λ : λ ∈ B} has dim ≤ 8LR, and V_L does **not** depend on any set E.
2. For every measurable E with μ(E) > 0 and every g ∈ L²_{Λ⁰} = L²_Λ ⊖ V_L:
   (μ(E) − s(E) − ε_L(E))‖g‖² ≤ ∫_E|g|² ≤ (μ(E) + s(E) + ε_L(E))‖g‖²,
   where ε_L(E) := 2√(1+R)‖χ_E − σ_Lχ_E‖_2 and σ_Lχ_E = Σ_{|r|≤L}(1 − |r|/(L+1))χ̂_E(r)e_r is the Fejér mean.
   By F5 the lower bound is ≥ (c_2(μ(E)) − ε_L(E))‖g‖².
3. If E ∈ 𝒜_k, then ‖χ_E − σ_Lχ_E‖_2 ≤ 2k/(π√L), so ε_L(E) ≤ 4k√(1+R)/(π√L).

*Proof.* 1. Each λ ∈ B_i is the first entry of an ordered pair (λ,λ″) ∈ Λ_i² with λ−λ″ ∈ {±1,…,±2L}. There are at most
4L·R such pairs, so |B_i| ≤ 4LR.

2. *Matching.* Let λ ≠ λ′ ∈ Λ⁰ with |λ−λ′| ≤ L. They cannot both lie in Λ_i, since then both would be in B_i. If
λ ∈ Λ1∩Λ⁰ had two partners λ′_1 ≠ λ′_2 ∈ Λ2∩Λ⁰ at distance ≤ L, then 0 < |λ′_1−λ′_2| ≤ 2L and λ′_1 ∈ B_2, a
contradiction. The same holds with Λ1 and Λ2 swapped. So the graph on Λ⁰ with edges {λ,λ′}, 0 < |λ−λ′| ≤ L, is a
matching.

*Smoothed form.* φ := σ_Lχ_E is a real trigonometric polynomial with φ̂(0) = μ(E), φ̂(r) = 0 for |r| > L,
|φ̂(r)| ≤ |χ̂_E(r)| ≤ s(E) for r ≠ 0, and φ̂(−r) = conj φ̂(r). For a trigonometric polynomial g = Σ_{λ∈Λ⁰}c_λe_λ,
∫φ|g|² = Σ_{λ,λ′}c_λc̄_λ′φ̂(λ′−λ) = μ(E)‖g‖² + Σ_{edges {λ,λ′}} 2Re(c_λc̄_λ′φ̂(λ′−λ)).
Each edge term is bounded by s(E)(|c_λ|² + |c_λ′|²), and each vertex lies in at most one edge, so
|∫φ|g|² − μ(E)‖g‖²| ≤ s(E)‖g‖². Equivalently, the matrix of T_φ on L²_{Λ⁰} is a direct sum of 1×1 blocks (μ(E)) and
Hermitian 2×2 blocks with eigenvalues μ(E) ± |φ̂(λ′−λ)|.

*Error.* By F4(b) with J = 2, |∫(χ_E − φ)|g|²| ≤ 2√(1+R)‖χ_E − φ‖_2‖g‖². Both sides of the resulting inequalities are
continuous on L², so they extend from trigonometric polynomials to all of L²_{Λ⁰}.

3. For an arc [a,b], ∫_a^b e_{−r} = (e_{−r}(a) − e_{−r}(b))/(2πir), so |χ̂_E(r)| ≤ k/(π|r|) for E ∈ 𝒜_k. Hence
‖χ_E − σ_Lχ_E‖_2² = Σ_{r≠0} min(1, |r|/(L+1))²|χ̂_E(r)|² ≤ Σ_{1≤|r|≤L} (r²/(L+1)²)·k²/(π²r²) + Σ_{|r|>L} k²/(π²r²)
≤ 2k²/(π²L) + 2k²/(π²L), using Σ_{r>L} r^{−2} ≤ 1/L. ∎

## 5. B1 (weak ⇔ strong) — VALID

**Claim.** If (S)_R fails, there are Λ1, Λ2 ∈ Z_R and m > 0 with sup{C(E,Λ1∪Λ2) : μ(E) ≥ m} = ∞.
(The converse is trivial, so (S)_R ⇔ "(W) holds for every pair in Z_R".)

*Proof.* Put F*(m) := sup{C(E,Λ1∪Λ2) : Λ_i ∈ Z_R, μ(E) = m} ∈ (0,∞]. If F* < ∞ everywhere, F* witnesses (S)_R.
So failure of (S)_R gives m_0 with F*(m_0) = ∞.

*Finite near-extremal blocks.* For every j ∈ N there are Λ1^{(j)}, Λ2^{(j)} ∈ Z_R and E_j with μ(E_j) = m_0 and
C(E_j, Λ1^{(j)}∪Λ2^{(j)}) > j. By F1 there is a nonzero trigonometric polynomial p_j with spectrum in
Λ1^{(j)}∪Λ2^{(j)}, ‖p_j‖ = 1 and ∫_{E_j}|p_j|² < 1/j. Put A_j^{(1)} := spec p_j ∩ Λ1^{(j)} and
A_j^{(2)} := spec p_j ∖ A_j^{(1)} ⊂ Λ2^{(j)}. These are finite, disjoint, and lie in Z_R by F0. Translate by
c_j := 1 − min(A_j^{(1)}∪A_j^{(2)}): the sets A_j^{(i)} + c_j lie in [1, L_j], where L_j := max(A_j^{(1)}∪A_j^{(2)}) + c_j.

*Gluing.* Let D_1 := 1 and D_{j+1} := 2D_jL_j + 1. Put Λ_i := ∪_j D_j(A_j^{(i)} + c_j) for i = 1, 2.
Since x ↦ D_jx preserves μ, the set E′_j := {x : D_jx ∈ E_j} has μ(E′_j) = m_0. The function
f_j(x) := e_{D_jc_j}(x)p_j(D_jx) has spectrum in Λ1∪Λ2, ‖f_j‖ = 1, and ∫_{E′_j}|f_j|² = ∫_{E_j}|p_j|² < 1/j (F2(ii)).
Hence C(E′_j, Λ1∪Λ2) > j for all j, so sup{C(E,Λ1∪Λ2) : μ(E) ≥ m_0} = ∞.

*R is preserved: R(Λ_i) ≤ R.* Fix i and write A_j := A_j^{(i)} + c_j ⊂ [1,L_j] and Λ := ∪_j D_jA_j. Then
D_jA_j ⊂ [D_j, D_jL_j], and D_jL_j < D_{j+1}/2. So the blocks are disjoint and increasing, and D_iL_i < D_j/2 for all
i < j. Let r > 0 and let (λ,λ′) ∈ Λ² with λ − λ′ = r, λ ∈ D_jA_j, λ′ ∈ D_iA_i. Then i ≤ j.
- If i = j: r = D_j(a−a′) with a > a′, so D_j | r and r ∈ [D_j, D_jL_j].
- If i < j: r = D_ja − D_ia′ ∈ (D_j − D_j/2, D_jL_j). Moreover 0 < D_ia′ ≤ D_iL_i < D_j, so D_j ∤ r.

So in both cases r ∈ (D_j/2, D_jL_j]. These intervals are disjoint for different j, so r determines j.
- If D_j | r, only same-block pairs occur, and there are at most N_{A_j}(r/D_j) ≤ R of them.
- If D_j ∤ r, only cross pairs occur. Then D_ja = r + D_ia′ ∈ [r+1, r + D_j/2), an interval of length < D_j, which
  contains at most one multiple of D_j. So a is determined. Next v := D_ja − r = D_ia′ ∈ [D_i, D_iL_i] determines i
  (these ranges are disjoint), and a′ = v/D_i. So there is at most one pair.

Negative r follow by symmetry. Hence R(Λ_i) ≤ max(R, 1) = R. ∎

(Numerical check of the R-bound on random blocks: §11.)

## 6. B2 (translates) — VALID

**Claim.** Let Γ ∈ Z_R, let s_1,…,s_J ∈ Z be distinct, and let Λ ⊂ ∪_j(Γ+s_j). Then C(E,Λ) ≤ F_{R,J}(μ(E)), with
F_{R,J} independent of Γ and of the shifts. In particular, if Λ1 ∈ Z_R and Λ2 ⊂ Λ1 + r, then
C(E,Λ1∪Λ2) ≤ F_R(μ(E)) := max(F_{R,1}, F_{R,2})(μ(E)), uniformly in r.

*Proof.* *Clusters.* For λ ∈ Λ let j(λ) := min{j : λ − s_j ∈ Γ} and γ(λ) := λ − s_{j(λ)} ∈ Γ. Let the clusters be
C_γ := {λ ∈ Λ : γ(λ) = γ}. Two distinct elements of C_γ have different j(λ), so |C_γ| ≤ J. A cross-cluster pair
(λ,λ′) with λ−λ′ = r gives (j,j′,γ,γ′) := (j(λ), j(λ′), γ(λ), γ(λ′)) with γ ≠ γ′ and γ − γ′ = r − s_j + s_{j′}, and this
map is injective. For fixed (j,j′) there are at most N_Γ(r − s_j + s_{j′}) ≤ R pairs (γ,γ′) with γ ≠ γ′. Hence
N′(r) ≤ J²R. Lemma H then gives (N2) with N(m′) = ⌊4J²Rm′/c_J(m′)²⌋ and K(m′) = 2/c_J(m′).

*Endpoint.* Λ ⊂ ∪_j(Γ+s_j) and Γ+s_j ∈ Z_R. By F4(b), (N1) holds with μ_* = 1 − 1/(4J²(1+R)) and K_* = 2.

*Conclusion.* By Prop. N, for μ(E) = m < μ_*: C(E,Λ) ≤ 2𝒲^{⌈4n/m⌉} with
n = max{1, ⌊2J²Rm/c_J(m/2)²⌋, 2J²(1+R)} and 𝒲 = (4A‴n⁵/m²)^{2n}(1 + 2(n+1)/c_J(m/2)). For m ≥ μ_*, C ≤ 2.
This F_{R,J} depends only on (R, J, m).

*Special case.* If r ≠ 0, then Λ1 ∪ Λ2 ⊂ (Λ1+0) ∪ (Λ1+r) with J = 2. If r = 0, use J = 1. ∎

Remark. This is stronger than needed: Λ need not be a union of two Z_R sets in any natural way, and R(Λ) itself may be
infinite. For example, the difference s_2 − s_1 is represented once for each γ.

## 7. B3 (two lacunary sequences) — VALID

**Claim.** If Λ1, Λ2 ⊂ N have consecutive ratios ≥ q0 > 1, then C(E,Λ1∪Λ2) ≤ F_{q0}(μ(E)).

*Proof.* By F3, replace Λ2 by Λ2∖Λ1, which is still q0-lacunary. Any two distinct elements of a q0-lacunary sequence
have ratio ≥ q0.

*(a) R(Λ_i) ≤ R_0 := ⌊1 + log(q0/(q0−1))/log q0⌋.* If λ − λ″ = r > 0 with λ, λ″ ∈ Λ_i, then λ″ ≤ λ/q0, so
r ≥ λ(1 − 1/q0), i.e. λ ∈ (r, rq0/(q0−1)]. A q0-lacunary sequence has at most 1 + log(b/a)/log q0 elements in an
interval (a,b], and λ″ = λ − r is then determined.

*(b) Matching.* Let K := 1 + ⌈1/(√q0 − 1)⌉ ≥ 2, so (K/(K−1))² ≤ q0. Call (λ,λ′) ∈ Λ1×Λ2 *close* if
|λ−λ′| < max(λ,λ′)/K. If (λ,λ′) is close, then λ′ ∈ (λ(K−1)/K, λK/(K−1)), an open interval whose endpoint ratio is
≤ q0. So it contains at most one element of Λ2. Symmetrically, each λ′ has at most one close partner. So close pairs
form a matching. The clusters are the close pairs and the remaining singletons, so J = 2.

*(c) N′(r) ≤ R′(q0) := 2R_0 + 4(1 + log K/log q0).* Cross-cluster pairs inside Λ1 or inside Λ2 contribute ≤ 2R_0.
A cross-cluster pair (λ,λ′) ∈ Λ1×Λ2 with λ−λ′ = r ≠ 0 is not close, so max(λ,λ′) ≤ K|r|. Since min(λ,λ′) ≥ 1, also
max(λ,λ′) > |r|. If the maximum is λ, then λ ∈ Λ1 ∩ (|r|, K|r|]: at most 1 + log K/log q0 choices, each determining λ′.
The same bound holds if the maximum is λ′. So there are ≤ 2(1 + log K/log q0) such pairs, and as many again with the
roles of Λ1 and Λ2 swapped.

*(d) Conclusion.* Lemma H gives (N2) with J = 2 and R′ = R′(q0). F4(b) gives (N1) with μ_* = 1 − 1/(16(1+R_0)) and
K_* = 2. Prop. N yields F_{q0}, which depends only on q0 and m. ∎

Remark. B3 does not reduce to B2: the differences λ − λ′ of matched pairs may all be different. What B2 and B3 share
is a partition into bounded clusters with a bounded cross-cluster representation function.

## 8. B4 (bounded arc complexity) — VALID

**Claim.** For all R, k there is F_{R,k} such that C(E,Λ1∪Λ2) ≤ F_{R,k}(μ(E)) for all Λ1, Λ2 ∈ Z_R and every
E = {x : Dx ∈ F} with D ∈ N and F ∈ 𝒜_k.

**Step 0 (reduction to D = 1).** Let Λ := Λ1∪Λ2 and, for ρ ∈ {0,…,D−1}, Λ_ρ := Λ ∩ (DZ+ρ). Write f ∈ L²_Λ as
f = Σ_ρ f_ρ with spec f_ρ ⊂ Λ_ρ. The function χ_E(x) = χ_F(Dx) has spectrum in DZ, while f_ρ f̄_{ρ′} has spectrum in
DZ + (ρ−ρ′). So ∫_E f_ρ f̄_{ρ′} = 0 for ρ ≠ ρ′ (check on trigonometric polynomials, then pass to the limit). Hence
∫_E|f|² = Σ_ρ∫_E|f_ρ|². By the mediant inequality, C(E,Λ) = max_ρ C(E,Λ_ρ). By F2(ii),
C(E,Λ_ρ) = C(F, Λ′_ρ) with Λ′_ρ := (Λ_ρ − ρ)/D = Λ′_{1,ρ} ∪ Λ′_{2,ρ}, where Λ′_{i,ρ} := (Λ_i∩(DZ+ρ) − ρ)/D ∈ Z_R
(F2(iii), F0). Also μ(E) = μ(F). So it suffices to treat E = F ∈ 𝒜_k. By F3 we may also take Λ1 ∩ Λ2 = ∅.

Fix R, k and m := μ(E) ∈ (0,1). If m ≥ μ_* := 1 − 1/(16(1+R)), then C ≤ 2 by F4. Assume m < μ_*. Put:
- L := ⌈(8k√(1+R)/(π c_2(m/2)))²⌉, n := 8LR, V := V_L (Lemma C; dim V ≤ n);
- ν_* := (1/12)·min(π²m²/k², 1)·m(1−μ_*).

**Step 1 (lower bound for ≤k-arc sets, uniform in the set).** If E′ ∈ 𝒜_k, μ(E′) ≥ m/2 and g ∈ L²_Λ ⊖ V, then
∫_{E′}|g|² ≥ (c_2(m/2)/2)‖g‖².
*Proof.* By Lemma C(2,3), ∫_{E′}|g|² ≥ (c_2(μ(E′)) − 4k√(1+R)/(π√L))‖g‖². Here c_2(μ(E′)) ≥ c_2(m/2), and the choice
of L makes the error term ≤ c_2(m/2)/2. ∎

**Step 2 (lower bound for ψ).** Let G ∈ 𝒜_k with μ(G) = m_j ∈ [m, μ_*) and ψ_G(s) := μ(G∖(G+s)). Then:
- (a) ψ_G(s) ≤ k s for all s ≥ 0;
- (b) there is s ∈ (0, m_j/(2k)] with ψ_G(s) ≥ ν_*.

*Proof.* (a) Write G = ∪_{i≤c}[a_i,b_i] with c ≤ k disjoint arcs. A point x ∈ [a_i,b_i] with x ≥ a_i + s satisfies
x − s ∈ G, so G∖(G+s) ⊂ ∪_i[a_i, a_i+s).
(b) Parseval gives μ(G∩(G+s)) = Σ_r|χ̂_G(r)|²cos 2πrs, so ψ_G(s) = Σ_{r≠0}|χ̂_G(r)|²(1 − cos 2πrs). The series converges
absolutely, so it may be integrated termwise. With s_0 := m_j/(2k):
(1/s_0)∫_0^{s_0} ψ_G = Σ_{r≠0}|χ̂_G(r)|²(1 − sinc(2πrs_0)), where sinc x = sin x/x.
Now 1 − sinc x ≥ min(x²,1)/12 for all real x:
- for |x| ≤ π, the alternating series x²/3! − x⁴/5! + … has decreasing terms (ratio ≤ π²/20), so its sum is
  ≥ x²/6 − x⁴/120 ≥ (x²/6)(1 − π²/20) ≥ x²/12;
- for |x| > π, 1 − sinc x ≥ 1 − 1/π > 1/12.

Since |r| ≥ 1, the average is ≥ (1/12)·min(4π²s_0², 1)·Σ_{r≠0}|χ̂_G(r)|² = (1/12)·min(π²m_j²/k², 1)·m_j(1−m_j) ≥ ν_*
(as m_j ≥ m and 1 − m_j > 1 − μ_*). Since ψ_G is continuous with ψ_G(0) = 0, it reaches its average on (0, s_0]. ∎

**Step 3 (one expansion step inside 𝒜_k).** Let G ∈ 𝒜_k with μ(G) = m_j ∈ [m, μ_*), f ∈ L²_Λ and κ̃² := ∫_G|f|².
Then either ‖f‖² ≤ 𝒲κ̃², or there is W ∈ 𝒜_k with μ(W) ≥ m_j + ν_*/4 and ∫_W|f|² ≤ 𝒲κ̃². Here
𝒲 := (128A″n³/ν_*²)^{2n}·(A‴)^{2n}·(1 + 2(n+1)/c_2(m/2)) (with A″, A‴ ≥ 1; this dominates both cases below).

*Proof.* Take s from Step 2(b), ν := ψ_G(s) ≥ ν_*, and τ := s/n ≤ 1. By Step 2(a), ks ≥ ν.
- *Inner sets.* Write G = ∪_{i≤c}[a_i,b_i]. For t ∈ (0,τ) put G♭_t := ∪_{i : b_i−a_i ≥ nt}[a_i, b_i − nt]. Then
  G♭_t + it ⊂ G for 0 ≤ i ≤ n, and G♭_t ∈ 𝒜_k. Arcs shorter than nt are dropped and every other arc loses nt, so
  μ(G♭_t) ≥ m_j − c·nt > m_j − ks ≥ m_j/2 ≥ m/2 (using nt < s ≤ m_j/(2k)).
- *f ∈ EP^n_loc(τ,κ) with κ² := 2(n+1)κ̃²/c_2(m/2).* For t ∈ (0,τ) we have
  ∫_{G♭_t}|f(·+it)|² ≤ ∫_G|f|² = κ̃². Since n+1 > dim V, choose a ∈ C^{n+1}, Σ|a_i|² = 1, with
  g := Σa_if(·+it) ⊥ V. Then g ∈ L²_Λ, and by Step 1 and pointwise Cauchy–Schwarz,
  ‖g‖² ≤ (2/c_2(m/2))∫_{G♭_t}|g|² ≤ (2/c_2(m/2))(n+1)κ̃².
- *Expansion.* Apply [N-c] to Ẽ := T∖G, with ν = μ(Ẽ∖(Ẽ+nτ)) = ψ_G(s) (§3 identities), γ = ν/(8μ(Ẽ)) ≥ ν/8 and
  M_0 = 8nμ(Ẽ)/ν ≤ 8n/ν.
  - Case (i), M_0τ > 1: ‖f‖² ≤ (A‴n³/ν²)^{2n}(κ̃²+κ²) ≤ 𝒲κ̃².
  - Case (ii): take P := min(k, ⌊1/(M_0τ)⌋) ≥ 1 and M′ = 1/(Pτ). If P = ⌊1/(M_0τ)⌋, then P ≥ 1/(2M_0τ) and
    M′ ≤ 2M_0 ≤ 16n/ν. If P = k, then M′ = n/(ks) ≤ n/ν. The union W of the white arcs is a union of ≤ P ≤ k arcs,
    so W ∈ 𝒜_k. By (ii-1), ∫_W|f|² ≤ (A″n²·(16n/ν)·(8/ν))^{2n}(κ̃²+κ²) ≤ 𝒲κ̃².

  *Measure of W.* By (ii-2), μ(W∩Ẽ) ≥ ν/2. A black J has μ(J∩Ẽ) > (1−γ)|J|, so Σ_{black}|J| < μ(Ẽ)/(1−γ). Hence
  μ(G∖W) = Σ_{black}μ(J∖Ẽ) < γμ(Ẽ)/(1−γ) ≤ (8/7)γμ(Ẽ) = ν/7. Therefore
  μ(W) = μ(W∩G) + μ(W∩Ẽ) ≥ (m_j − ν/4) + ν/2 = m_j + ν/4 ≥ m_j + ν_*/4. ∎

**Step 4 (iteration).** Start from G_0 := E. While μ(G_j) < μ_*, apply Step 3. Either it terminates with
‖f‖² ≤ 𝒲∫_{G_j}|f|², or it produces G_{j+1} := W ∈ 𝒜_k with μ(G_{j+1}) ≥ μ(G_j) + ν_*/4 and
∫_{G_{j+1}}|f|² ≤ 𝒲∫_{G_j}|f|². The constants L, n, V, ν_*, 𝒲 are fixed once m is fixed, and Step 2 is uniform over
m_j ∈ [m, μ_*). So after at most ⌈4/ν_*⌉ steps μ(G_J) ≥ μ_*, and F4 gives
**C(E,Λ) ≤ F_{R,k}(m) := 2𝒲^{⌈4/ν_*⌉}**, which depends only on (R, k, m). Together with Step 0 this is B4. ∎

*Why the modification is needed (where a naive attempt gets stuck).* Plugging Lemma C directly into Prop. N fails. The
sets G_t = ∩_{i≤n}(G − it) have up to (n+1)k arcs. Lemma C's codimension 8LR then grows at least linearly in n (one
needs L ≳ (n+1)k(1+R)/c_2² even with the sharp ‖χ − σ_Lχ‖_2² ≲ (#arcs)·log L/L). But Prop. N needs n ≥ codimension.
The inner sets G♭_t (≤ k arcs) remove this circularity. Choosing P ≤ k in [N-c](ii) keeps the iterates in 𝒜_k, so
the increment ν_*/4 does not degrade along the iteration. (With Nazarov's P ≈ 1/(2M_0τ), the arc count of the iterate
is ≤ ν/(8μ(Ẽ)s) ≤ k/(8μ(Ẽ)), which can exceed k when μ(Ẽ) < 1/8.)

## 9. B5 (fixed E: essential spectrum) — VALID

**Claim.** For fixed E with μ(E) > 0 and Λ1, Λ2 ∈ Z_R, σ_ess(T_E) ⊂ [μ(E) − s(E), 1], where T_E = P_Λχ_EP_Λ on
L²_{Λ1∪Λ2}.

*Proof (gives the sharper inclusion σ_ess(T_E) ⊂ [μ(E) − s(E), min(1, μ(E) + s(E))]).* T_E depends only on Λ1∪Λ2, so
by F3 assume Λ1 ∩ Λ2 = ∅. Fix L ∈ N and let B, Λ⁰ be as in Lemma C, and P⁰ := P_{Λ⁰}. Then
T_E − P⁰T_EP⁰ = (I−P⁰)T_E + P⁰T_E(I−P⁰) has finite rank, because I − P⁰ projects onto L²_B and dim L²_B ≤ 8LR. By
Weyl's theorem (compact perturbations do not change σ_ess) and since L²_B is finite-dimensional,
σ_ess(T_E) = σ_ess(T⁰), where T⁰ := P⁰T_E|_{L²_{Λ⁰}}. By Lemma C(2) the numerical range of the self-adjoint T⁰ lies in
[μ(E) − s(E) − ε_L(E), μ(E) + s(E) + ε_L(E)], hence so does σ(T⁰) ⊃ σ_ess(T⁰). Fejér means converge in L², so
ε_L(E) = 2√(1+R)‖χ_E − σ_Lχ_E‖_2 → 0 as L → ∞. Intersecting over L and using 0 ≤ T_E ≤ I gives the claim. ∎

Remarks. (1) μ(E) − s(E) ≥ c_2(μ(E)) > 0 by F5. So T_E has only finitely many eigenvalues (with multiplicity) below
(μ(E) − s(E))/2, and C(E,Λ1∪Λ2) < ∞ iff no nonzero f ∈ L²_{Λ1∪Λ2} vanishes a.e. on E. This is a qualitative Zygmund
theorem for unions modulo uniqueness; it is consistent with the Mikheev route quoted in NOTE §3.
(2) The bound is sharp in general: if infinitely many matched pairs (λ, λ+d) occur with |χ̂_E(d)| = s(E), the points
μ(E) ± s(E) lie in σ_ess. Numerically, the extreme eigenvalues of high-frequency truncations sit at μ ± s up to 10^{−10}
(§11).

## 10. B6 (reformulations) — VALID

### B6(a)

**Claim.** (S)_R holds iff there are N_R(m) < ∞ and δ_R(m) > 0 such that, for all disjoint Λ1, Λ2 ∈ Z_R and all E with
μ(E) = m, the operator X_E = P_{Λ2}χ_EP_{Λ1} : L²_{Λ1} → L²_{Λ2} has at most N_R(m) singular values (counted with
multiplicity, i.e. rank of 1_{(m−δ,∞)}(|X_E|)) greater than m − δ_R(m).

*Notation.* For disjoint Λ1, Λ2, write f = g + h with g ∈ L²_{Λ1}, h ∈ L²_{Λ2}. Then
∫_E|f|² = ⟨A_1g,g⟩ + ⟨A_2h,h⟩ + 2Re⟨X_Eg,h⟩, where A_i = P_{Λi}χ_EP_{Λi} = mI + Q_i and
‖Q_i‖²_HS = Σ_{r≠0}N_{Λi}(r)|χ̂_E(r)|² ≤ Rm(1−m) (the Zygmund identity [N-d], l. 3913–3946).

*(⇐)* Shrinking δ only weakens the hypothesis, so assume δ := δ_R(m′) ≤ m′/2. Let μ(E′) = m′ and let
H_+ := 1_{(m′−δ,∞)}(|X_{E′}|)L²_{Λ1}, so dim H_+ ≤ N_R(m′). For g ⊥ H_+ we have ‖X_{E′}g‖ = ‖|X_{E′}|g‖ ≤ (m′−δ)‖g‖.
By F6 with η = δ/2, let V_i ⊂ L²_{Λi} be spanned by the eigenvectors of Q_i with |eigenvalue| > δ/2; then
dim V_i ≤ 4Rm′/δ². Put V := (H_+ + V_1) ⊕ V_2. If f = g + h ⊥ V, then g ⊥ H_+ + V_1 and h ⊥ V_2, so
∫_{E′}|f|² ≥ (m′ − δ/2)(‖g‖² + ‖h‖²) − 2(m′−δ)‖g‖‖h‖ ≥ (m′ − δ/2 − (m′−δ))‖f‖² = (δ/2)‖f‖².
Thus (N2) holds with N(m′) = N_R(m′) + ⌊8Rm′/δ_R(m′)²⌋ and K(m′) = 2/δ_R(m′). F4 gives (N1) with μ_* = 1 − 1/(16(1+R))
and K_* = 2. Prop. N gives (S)_R. (Non-disjoint pairs reduce to disjoint ones by F3.)

*(⇒)* Assume (S)_R with F_R. Testing f = e_λ shows F_R(m) ≥ 1/m. Put δ := η := 1/(4F_R(m)) ≤ m/4. Let μ(E) = m and
let H_+ be as above with threshold m − δ > 0. Let n_i := #{eigenvalues of Q_i with |σ| > η} ≤ Rm(1−m)/η² (F6). Suppose
dim H_+ > n_1 + n_2. Let X_E = U|X_E| be the polar decomposition; U is isometric on ran|X_E| ⊃ H_+ (|X_E| is invertible
on H_+ because m − δ > 0). Then there is 0 ≠ g ∈ H_+ with g orthogonal to the top-n_1 eigenvectors of Q_1 and Ug
orthogonal to the top-n_2 eigenvectors of Q_2 (n_1 + n_2 linear conditions). For f := g − Ug we have ‖f‖² = 2‖g‖²,
⟨X_Eg, Ug⟩ = ⟨|X_E|g, g⟩ ≥ (m−δ)‖g‖², ⟨Q_1g,g⟩ ≤ η‖g‖² and ⟨Q_2Ug,Ug⟩ ≤ η‖g‖². Hence
∫_E|f|² ≤ 2(m+η)‖g‖² − 2(m−δ)‖g‖² = (η+δ)‖f‖², i.e. C(E,Λ1∪Λ2) ≥ 1/(η+δ) = 2F_R(m) > F_R(m), a contradiction.
So the condition holds with **δ_R(m) = 1/(4F_R(m))** and **N_R(m) = ⌊32Rm(1−m)F_R(m)²⌋**. ∎

### B6(b)

**Claim.** For finite Λ ⊂ [a, a+N], sup{C(E,Λ) : μ(E) ≥ m} is attained (or approached) by unions of at most N arcs.
Hence (S)_R holds iff, for every m, the constants for unions of k arcs are bounded uniformly in k.

*Proof.* For 0 ≠ f ∈ L²_Λ, u := |f|² = Σ_{|r|≤N} b_r e_r is a nonzero nonnegative real trigonometric polynomial of degree
≤ N (differences of Λ lie in [−N,N]). Define Φ(f) := inf{∫_E u : μ(E) ≥ m}.
- *Bathtub.* If u is constant, every E with μ(E) = m (an arc, say) attains Φ(f). Otherwise each level set {u = c} is
  finite (u − c is a nonzero trigonometric polynomial), so c ↦ μ{u ≤ c} is continuous. Pick c with μ{u ≤ c} = m. For
  μ(E) ≥ m we have ∫_E u − ∫_{\{u≤c\}} u = ∫_{E∖\{u≤c\}} u − ∫_{\{u≤c\}∖E} u ≥ c(μ(E∖\{u≤c\}) − μ(\{u≤c\}∖E)) ≥ 0.
  So E_f := {u ≤ c} attains Φ(f).
- *Arc count.* z^N(u − c) restricted to |z| = 1 is a polynomial of degree ≤ 2N, so u − c has ≤ 2N zeros on T counted
  with multiplicity. A non-degenerate component arc of {u ≤ c} uses two distinct boundary zeros, and an isolated point
  is a zero of multiplicity ≥ 2. So {u ≤ c} has ≤ N components; dropping the isolated points (measure 0) leaves a
  union of ≤ N closed arcs.
- *Attainment.* sup_{μ(E)≥m} C(E,Λ) = sup_{‖f‖=1} 1/Φ(f) (swap the two suprema). Φ is continuous, since
  |Φ(f) − Φ(g)| ≤ ‖ |f|² − |g|² ‖_1 ≤ ‖f−g‖_2‖f+g‖_2. Also Φ > 0 on the unit sphere of the finite-dimensional L²_Λ,
  so it attains a positive minimum at some f_*. Then C(E_{f_*}, Λ) ≥ 1/Φ(f_*) = sup, so the sup is attained by
  E_{f_*} ∈ 𝒜_N with μ(E_{f_*}) = m.
- *Equivalence.* Let G_R(m,k) := sup{C(E,Λ1∪Λ2) : Λ_i ∈ Z_R, E ∈ 𝒜_k, μ(E) ≥ m}. "⇒" is trivial. For "⇐", fix
  Λ_i ∈ Z_R and E with μ(E) ≥ m. By F1, C(E,Λ1∪Λ2) = sup over finite Λ′ ⊂ Λ1∪Λ2 of C(E,Λ′). Each finite Λ′ lies in
  some [a, a+N] and equals (Λ′∩Λ1) ∪ (Λ′∩Λ2) with both parts in Z_R. By the above,
  C(E,Λ′) ≤ sup_{μ(E″)≥m} C(E″,Λ′) = max over E″ ∈ 𝒜_N of C(E″,Λ′) ≤ G_R(m,N). Hence
  C(E,Λ1∪Λ2) ≤ sup_k G_R(m,k). ∎

Combined with B4 (G_R(m,k) < ∞ for each k), the open problem (S)_R is exactly the question of uniformity in k.

## 11. Numerical sanity checks [numerical; evidence only]

Script: `code_blind/sanity_checks.py` (numpy; deterministic seed; runs in ≈ 20 s). Exact closed forms are used for
χ̂ of arc unions, and frequencies go up to 3^{33}. All assertions passed:
- **B1 gluing:** 30 random gluings of 6 blocks, each a random finite set with R ≤ 2. The glued Λ1, Λ2 always had
  R = 2 exactly (never 3).
- **B2 clusters:** max N′(r)/(J²R) = 0.56 ≤ 1 (J = 3, R = 2, random Γ and shifts).
- **B3 clusters:** close pairs were always a matching (asserted). Max N′(r) = 9, against the bound R′(1.3) ≈ 49.5.
- **F5 (Turán Gram bound):** λ_min(Gram)/c_J(m) ≥ 1.8·10³ over 200 random cases (the constant 28 is very
  conservative).
- **Lemma C:** on L²_{Λ⁰} (Λ1 = {2^j}, Λ2 = perturbed 2^j, random arc unions, L = 8),
  λ_min(T_E) − (μ − s − ε_L) ≥ 0.42 > 0.
- **Step 2 of B4:** average of ψ over [0, m/(2k)] divided by the lower bound is ≥ 4.36 over 300 random arc unions.
- **B5:** on 28-dimensional high-frequency truncations (frequencies ≈ 3^{20}–3^{33}), all eigenvalues lie in
  [μ−s, μ+s] up to 5·10^{−11}, and the extreme eigenvalues equal μ ± s (sharpness).
- **B6(b):** sublevel sets of measure m of |f|² (deg ≤ N) had ≤ N arcs in 200 random cases (max ratio 1.0).

## 12. Final verdicts, dependencies and caveats (level 1)

| claim | verdict |
|---|---|
| B1 weak ⇔ strong | **VALID** |
| B2 translates | **VALID** |
| B3 two lacunary sequences | **VALID** |
| B4 bounded arc complexity (uniform in D) | **VALID** |
| B5 essential spectrum ⊂ [μ−s, 1] | **VALID** (even ⊂ [μ−s, min(1, μ+s)]) |
| B6(a) singular-value reformulation | **VALID** |
| B6(b) ≤N-arc extremizers; (S)_R ⇔ uniformity in k | **VALID** (sup attained) |

Dependencies and points a hostile auditor should check:
1. **Nazarov's Corollary 3.5′ ([N-b])** is used as a black box in Prop. N (B2, B3, B6(a)⇐). That includes Nazarov's
   claim that §§3.1–3.2 carry over to the periodic setting (l. 3802–3824), which the task allows. The hypotheses
   checked are τ ≤ 1, 0 < μ(Ẽ) < 1, ν > 0 and f ∈ EP^n_loc(τ,κ) for *every* t ∈ (0,τ).
2. **B4 uses the proof of Corollary 3.5′ ([N-c])**, not only its statement. It needs:
   - the white set W itself (a union of P partition arcs);
   - the freedom to choose any integer P ∈ [1, 1/(M_0τ)].

   I checked that the proof uses only M′ ≥ M_0, M′ ≥ 1 and M′τ ≤ 1 with 1/(M′τ) ∈ N (l. 3531–3591, 3611–3637,
   3826–3876). If an auditor disputes this, the smallest missing lemma is exactly [N-c](ii). Its proof is (∗∗) plus
   Lemma 3.4 with M′ in place of M.
3. **Prop. N** differs from Nazarov's proof of Theorem 3.6 in only three places:
   - the hypothesis (N2) replaces the Hilbert–Schmidt bound from (3.1);
   - the endpoint (N1) replaces "n(E) = 0 for μ(E) ≥ 4R/(4R+1)";
   - the dimension count n ≥ ⌈1/(2(1−μ_*))⌉ is added (Nazarov uses R ∈ Z at l. 4128–4130 for the same purpose).
4. The constants are explicit but astronomically large (tower-free, roughly exp(poly(1/m)·log) for B2, B3, B4). No
   claim of sharpness is made.
5. In B6(a), "singular values greater than m − δ" is read as the rank of the spectral projection 1_{(m−δ,∞)}(|X_E|),
   which also counts essential spectrum.
6. No comparison with the written proof (`constructor_A.md`) was made, as instructed. The coordinator should compare
   mechanisms. In particular, it should check whether the written proof of B4 runs into the circularity described at
   the end of §8 (arc count of ∩_{i≤n}(E − it) versus the codimension), and how it resolves it.
