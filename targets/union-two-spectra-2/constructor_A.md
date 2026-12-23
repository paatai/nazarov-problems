Curated by Paata Ivanisvili

# N132 (union of two Zygmund spectra), target union-two-spectra-2: constructor report A
22 December 2026, started 06:40 PT; first version 07:45 PT; final version 08:00 PT.

**Status: PARTIAL.** The question of N132 for μ(E) ≤ 1/2 stays open. Proved here:
(1) the clustering that would settle it by the method of the earlier targets does not exist in general, and the obstruction already occurs for pairs
"lacunary sequence ∪ Sidon set" (this answers the combinatorial question of `zygmund-union-2/NOTE_below_half.md`, item 3(e), in the negative);
(2) nevertheless these pairs satisfy the uniform estimate for all sets E, because every function whose frequencies have boundedly many nonzero digits
with respect to a fast growing sequence satisfies a small-ball estimate that does not depend on the dimension.
**Not claimed:** the uniform estimate for all unions with μ(E) ≤ 1/2; any statement for lacunary sequences of a fixed small ratio and all measures; optimal
constants or exponents.

## 1. Claims (self-contained)
Notation. 𝕋 = ℝ/ℤ with normalized Lebesgue measure μ, e(x) = e^{2πix}. For Λ ⊂ ℤ: R(Λ) = sup_{r≠0} #{(λ,λ′) ∈ Λ² : λ−λ′ = r}; C(E,Λ) is the
best constant in ‖f‖² ≤ C∫_E|f|²dμ for f ∈ L²(𝕋) with spec f ⊂ Λ. For d, D ∈ ℕ and a sequence N = (N_1 < N_2 < …) of positive integers put
Σ_{d,D}(N) = {Σ_j k_jN_j : k_j ∈ ℤ, |k_j| ≤ D, at most d of the k_j are nonzero}.

**Theorem 1 (no bounded clustering).** Let Γ = (V,𝓔) be a finite graph without 4-cycles, A = 2|𝓔|/|V| its average degree, r_v (v ∈ V) positive
integers which, in increasing order, grow by a factor ≥ 10 at each step, Λ_2 = {r_v : v ∈ V}, Λ_1 = {r_u + r_v : uv ∈ 𝓔}. Then Λ_1 ∩ Λ_2 = ∅,
R(Λ_1) ≤ 1, R(Λ_2) ≤ 1, and for Λ = Λ_1 ∪ Λ_2:
(a) if Λ is a disjoint union of sets C_α with R(C_α) ≤ R′ and each r ≠ 0 has at most K representations r = λ−λ′ with λ, λ′ in different C_α, then
A ≤ R′ + 2K;
(b) for every map φ: Λ_2 → Λ_1 some r ≠ 0 has at least A − 1 representations r = λ−λ′ with (λ,λ′) ∈ Λ_1×Λ_2, φ(λ′) ≠ λ; for every map
φ: Λ_1 → Λ_2 some r ≠ 0 has at least A/2 representations r = λ−λ′ with (λ,λ′) ∈ Λ_1×Λ_2, φ(λ) ≠ λ′;
(c) if Λ ⊂ ⋃_{j≤J}(G+s_j), then all but at most J² vertices have degree ≤ J²R(G).
Since there are graphs without 4-cycles of arbitrarily large average degree (incidence graphs of finite projective planes), no fixed numbers R′, K, J
suffice for all pairs with R(Λ_1), R(Λ_2) ≤ 1, even with Λ_2 lacunary of any prescribed ratio.

**Theorem 2 (dimension-free small-ball estimate).** For d, D ∈ ℕ there are C, c > 0 depending only on d and D such that the following holds for every n.
Let 𝒦 ⊂ ℤⁿ be a finite set of vectors k with |k_j| ≤ D for all j and at most d nonzero coordinates, and f(z) = Σ_{k∈𝒦}c_kz^k, z ∈ 𝕋ⁿ (z_j = e(θ_j)).
If Σ|c_k|² = 1, then P(|f| ≤ ε) ≤ Cε^c for 0 < ε ≤ 1, where P is the Haar probability measure of 𝕋ⁿ. The estimate is unchanged if f is multiplied
by a monomial z^a, a ∈ ℤⁿ; so it holds for spectra in a Hamming ball of radius d around any a ∈ ℤⁿ, with |k_j − a_j| ≤ D.

**Theorem 3 (uniform estimate for bounded digit sums; fixed level).** For d, D ∈ ℕ and m ∈ (0,1] there are Q ∈ ℕ and F < ∞, depending only on d, D, m
(both bounded by powers of 1/m with exponents depending on d, D), such that: if N_{j+1} ≥ Q N_j for all j, s ∈ ℤ, Λ ⊂ s + Σ_{d,D}(N) and
μ(E) ≥ m, then C(E,Λ) ≤ F. There is no hypothesis on R(Λ) or on the structure of Λ.

**Theorem 4 (one sequence, all levels).** Let N_{j+1} ≥ (2D+2)N_j for all j and log(N_{j+1}/N_j)/j^d → ∞ (for example N_j = 2^{4^j} when D = 1).
Then for every m ∈ (0,1] there is F(m) = F_{N,d,D}(m) < ∞ with C(E,Λ) ≤ F(m) for all s ∈ ℤ, all Λ ⊂ s + Σ_{d,D}(N) and all E with μ(E) ≥ m.

**Corollary 5.** There are Λ_1, Λ_2 ⊂ ℕ with R(Λ_1) = R(Λ_2) = 1, Λ_2 lacunary (ratio ≥ 10), such that
(i) for all R′, K, J the union Λ_1 ∪ Λ_2 has no partition as in Theorem 1(a), no anchoring map (in either direction) with multiplicity ≤ K, and is not
contained in J translates of any G with R(G) ≤ R′; so Theorems 1.2, 1.3 and Lemma 5.1 of `paper/zygmund-union` with clusters of bounded R do not apply;
(ii) sup{C(E, Λ_1 ∪ Λ_2) : μ(E) ≥ m} < ∞ for every m > 0; more precisely, for every κ > 0 it is at most (2/m)exp(C_κlog^{1+2/κ}(C_κ/m)).
The pairs of Theorem 1 with growth ratio ≥ Q(2,1,m) of Theorem 3 satisfy C(E,Λ) ≤ F(2,1,m) for μ(E) ≥ m with constants that do not depend on
the graph.

**Corollary 6 (where counterexamples cannot be).** In the cube model of sheet N132 (spectra in {0,…,n−1}^r, functions on 𝕋^r, fixed n), a family of
unions whose constants at a fixed measure level are unbounded cannot lie in Hamming balls of bounded radius: the number of coordinates in which the
frequencies differ from any fixed point must be unbounded. (The sheet requires, for a counterexample, pairs of frequencies at small relative Hamming
distance; both conditions are necessary.)

**Proposition 7 (quantitative form of Theorem 4).** Let N_{j+1} ≥ (2D+2)N_j and log(N_{j+1}/N_j) ≥ κ_0j^{d+κ} for all j, with κ_0, κ > 0. There are C, c > 0,
depending only on d, D, κ_0, κ, such that for all s ∈ ℤ and all f with spec f ⊂ s + Σ_{d,D}(N) and ‖f‖ = 1
μ{|f| ≤ e^{−t}} ≤ C exp(−c t^{κ/(d+κ)}) for all t ≥ 0. Consequently C(E,Λ) ≤ (2/m)exp(C′log^{(d+κ)/κ}(C′/m)) for Λ ⊂ s+Σ_{d,D}(N), μ(E) ≥ m, and
sup_f∫log^p(1+1/|f|)dμ < ∞ for every p > 0 (over the same f). For d ≥ 2 these sets satisfy R(Σ_{d,D}(N)) = ∞.

## 2. Claim ledger
- Theorem 1 (a), (b), (c): [proved].
- Theorem 2: [proved]. Theorem 3: [proved]. Theorem 4: [proved]. Proposition 7: [proved].
- Corollaries 5, 6: [proved].
- Remark after Proposition 7 (Λ(p) property of Σ_{d,D}(N)): [proved, classical; uses Weissler's hypercontractivity theorem].
- Numerical check (`code_A/smallball_check.py`, output `smallball_check.txt`): P(|f| ≤ 0.1) for quadratic chaos on incidence graphs of projective planes of
  orders 2, 3, 5, 7 with random and adversarially adjusted coefficients stays near 0.02, no trend with the degree: [numerical], evidence only; not used in
  any proof.
- Counterexample to N132 from the graph pairs: [failed] (Theorems 3, 4 exclude it when the growth is fast).

## 3. Tools quoted
(T1) Nazarov's form of Turán's lemma, [N93, Theorem 1.4]: if p(z) = Σ_{k=1}^n c_kz^{m_k}, m_k ∈ ℤ distinct, and e ⊂ 𝕋 is measurable with μ(e) > 0, then
Σ|c_k| ≤ (14/μ(e))^{n−1} sup_e|p|. Consequence: if p ≠ 0 has n ≥ 2 frequencies, then μ{|p| ≤ λ} ≤ 14(λ/‖p‖_2)^{1/(n−1)} for λ > 0
(apply (T1) to e = {|p| ≤ λ}; ‖p‖_2 ≤ Σ|c_k|).
(T2) First-derivative test (van der Corput): if φ ∈ C²[a,b] is real, φ′ is monotone and |φ′| ≥ L > 0 on [a,b], then |∫_a^b e^{iφ}| ≤ 3/L.
(Integrate by parts: ∫e^{iφ} = [e^{iφ}/(iφ′)] − ∫e^{iφ}d(1/(iφ′)); 1/φ′ is monotone of constant sign, so the last integral is at most 1/L.)
(T3) For a real random variable S with characteristic function ψ(t) = E e^{itS}, w ∈ ℝ, λ > 0: P(|S−w| ≤ λ) ≤ 1.1 λ∫_{|t|≤1/λ}|ψ(t)|dt.
Proof: h(x) = (sin(x/2)/(x/2))² = ∫_{−1}^{1}(1−|t|)e^{itx}dt ≥ 0 and h(x) ≥ (2 sin(1/2))² > 0.919 for |x| ≤ 1, so P(|S−w| ≤ λ) ≤ (0.919)^{−1}E h((S−w)/λ)
= (0.919)^{−1}∫_{−1}^{1}(1−|t|)e^{−itw/λ}ψ(t/λ)dt. (This is Esseen's inequality with a worse constant.)
(T4) For every prime q the point–line incidence graph of the projective plane over 𝔽_q is bipartite, (q+1)-regular, with 2(q²+q+1) vertices and
no 4-cycle (two points lie on exactly one line).

## 4. Proof of Theorem 1
*Digit uniqueness.* If N_{j+1} ≥ Q N_j with Q > 2B+1, then k ↦ Σk_jN_j is injective on {k ∈ ℤ^{(ℕ)} : |k_j| ≤ B}: if Σk_jN_j = Σk′_jN_j and j_0 is the
largest index with k_j ≠ k′_j, then N_{j_0} ≤ |k_{j_0}−k′_{j_0}|N_{j_0} ≤ 2BΣ_{j<j_0}N_j ≤ 2BN_{j_0}/(Q−1) < N_{j_0}, a contradiction. (∗)
With the ratio ≥ 10 of the r_v, (∗) holds with B = 1 (ratio > 3 suffices), for the coefficients of integers Σk_vr_v. In particular Λ_1 ∩ Λ_2 = ∅.

*R(Λ_i) ≤ 1.* For Λ_2 this is (∗). Let r = (r_a+r_b)−(r_c+r_e) ≠ 0 with edges ab, ce. The vector 1_a+1_b−1_c−1_e has entries in {−1,0,1} and is
determined by r. If {a,b} ∩ {c,e} = ∅, it determines {a,b} and {c,e}. If b = e, a ≠ c, it is 1_a−1_c and determines a and c, and every representation
of r in Λ_1−Λ_1 has the form (r_a+r_x)−(r_c+r_x) with x adjacent to a and c; there is at most one such x because Γ has no 4-cycle. (The two edges
cannot coincide as r ≠ 0.) So R(Λ_1) ≤ 1.

*Cross differences.* r_v = (r_u+r_v) − r_u for every neighbour u of v. So, for each vertex v, the difference r_v has the deg(v) representations
(a_{uv}, r_u) ∈ Λ_1×Λ_2, u ~ v, where a_{uv} = r_u + r_v. For each edge e = uv this gives the pair (a_e, r_u) with difference r_v and the pair
(a_e, r_v) with difference r_u.

*(a)* Call a pair internal if both its elements lie in one C_α. If both pairs of an edge e = uv are internal, then a_e, r_u, r_v lie in one C_α, and
(a_e, r_u) is a representation of r_v in C_α²; for a given v, the set C_α is the one containing r_v, so there are at most R′ such edges at v. Summing over
v and counting each such edge twice, there are at most R′|V|/2 edges whose two pairs are internal. Every other edge has a pair that is not internal, and for each v
at most K of the pairs with difference r_v are not internal; so there are at most K|V| other edges. Hence |𝓔| ≤ (R′/2+K)|V|, that is, A ≤ R′+2K.

*(b)* Let φ: Λ_2 → Λ_1. For each u at most one of the pairs (a_{uv}, r_u), v ~ u, has φ(r_u) = a_{uv}. So at least 2|𝓔|−|V| of the 2|𝓔| pairs
(a_{uv}, r_u) have φ(r_u) ≠ a_{uv}; the pair (a_{uv}, r_u) has difference r_v, so some v has at least (2|𝓔|−|V|)/|V| = A−1 of them. For φ: Λ_1 → Λ_2, for each
edge e = uv at most one of the two pairs (a_e, r_u), (a_e, r_v) is excused, so at least |𝓔| pairs are not, and some v has at least |𝓔|/|V| = A/2.

*(c)* Let v be a vertex with r_v ∉ {s_j−s_l : j ≠ l}; this excludes at most J² vertices. For each u ~ v choose (j,l) with a_{uv} ∈ G+s_j and
r_u ∈ G+s_l. For a fixed (j,l) the pairs (a_{uv}−s_j, r_u−s_l) are distinct pairs of elements of G with the same difference r_v+s_l−s_j ≠ 0, so there
are at most R(G) of them. Hence deg(v) ≤ J²R(G). ∎

*Remark.* A disjoint union of graphs without 4-cycles has no 4-cycle, and the vertices of infinitely many graphs can be put on one sequence r. So one infinite
pair (used in Corollary 5) shows that no bounds R′, K, J work at all for it.

## 5. One-variable estimate
**Lemma A.** For D ∈ ℕ there is b = b(D) > 0 such that, with γ = 1/(8D), every real trigonometric polynomial
u(θ) = Σ_{1≤|m|≤D}û(m)e(mθ) (û(−m) = conj û(m)) satisfies |∫_0^1 e^{itu(θ)}dθ| ≤ (1+bt²V)^{−γ} for all t ∈ ℝ, where V = ∫u² = Σ|û(m)|².

*Proof.* If V = 0 then u = 0. Otherwise replace t by t√V and assume V = 1. Let 𝒮 be the compact set of all such u with V = 1 and ψ_u(t) = ∫_0^1e^{itu}.
*Small t.* With θ, θ′ independent and uniform, |ψ_u(t)|² = E cos(t(u(θ)−u(θ′))) ≤ 1 − t²E(u(θ)−u(θ′))²/2 + t⁴E(u(θ)−u(θ′))⁴/24. The second moment is 2, and
|u| ≤ Σ|û(m)| ≤ (2D)^{1/2}, so the fourth moment is at most (2(2D)^{1/2})²·2 = 16D. Hence |ψ_u(t)|² ≤ 1 − t² + (2D/3)t⁴ ≤ 1 − t²/2 ≤ (1+t²/2)^{−1} for
|t| ≤ t_0 := (3/(4D))^{1/2}.
*Large t.* We show |ψ_u(t)| ≤ C_D|t|^{−1/(2D)} for |t| ≥ 1. The function v = u′ has frequencies m with 1 ≤ |m| ≤ D and ‖v‖_2 = (Σ4π²m²|û(m)|²)^{1/2} ≥ 2π.
v is real with mean zero and v ≠ 0, so it has n frequencies with 2 ≤ n ≤ 2D, and (T1) gives μ{|v| ≤ λ} ≤ 14(λ/2π)^{1/(n−1)} ≤ 14(λ/2π)^{1/(2D−1)} for
0 < λ < 2π. For such λ the trigonometric polynomial v²−λ² has degree ≤ 2D and mean ≥ 4π²−λ² > 0, and it is negative at the zeros of v (v changes sign), so it is
not zero and has at most 4D zeros on 𝕋; so {|v| > λ} is a union of at most 4D arcs, on each of which v has constant sign. Cutting at the at most 2D zeros of u″ (which is not identically zero) and at the point 0, we get at most 6D+1 intervals on which u′ is monotone and
|(tu)′| ≥ |t|λ. By (T2), |ψ_u(t)| ≤ 14(λ/2π)^{1/(2D−1)} + 3(6D+1)/(|t|λ). For λ = |t|^{−(2D−1)/(2D)} ≤ 1 this is at most C_D|t|^{−1/(2D)}.
*Middle range.* For u ∈ 𝒮 and t ≠ 0 we have |ψ_u(t)| < 1: otherwise e^{itu} is constant a.e., hence everywhere (continuity), so u is constant, hence u = 0,
contrary to V = 1. The function (u,t) ↦ |ψ_u(t)| is continuous, so on the compact set 𝒮×{t_0 ≤ |t| ≤ T} it is at most 1−δ, δ = δ(D,T) > 0.
*Combination.* Let T = max{1, (2C_D)^{4D}}. For |t| ≥ T and 0 < b ≤ 1 we have 1+bt² ≤ 2t², so (1+bt²)^{−γ} ≥ 2^{−γ}|t|^{−1/(4D)}, and
C_D|t|^{−1/(2D)} ≤ 2^{−γ}|t|^{−1/(4D)} because |t|^{1/(4D)} ≥ 2C_D ≥ 2^γC_D. For t_0 ≤ |t| ≤ T, 1−δ ≤ (1+bT²)^{−γ} if b is small. For |t| ≤ t_0,
(1+t²/2)^{−1/2} ≤ (1+bt²)^{−γ} if b ≤ 1/2, because γ ≤ 1/2. ∎

**Lemma A′.** If θ, θ′ are independent and uniform and s = u(θ)−u(θ′) with u as in Lemma A, then |E e^{its}| = |ψ_u(t)|² ≤ (1+(b/2)t²Var s)^{−2γ},
because Var s = 2V.

**Lemma B.** Let 0 < β < 1/2, b > 0, and let s_1,…,s_n be independent real random variables with mean zero, finite variance and
|E e^{its_j}| ≤ (1+bt²Var s_j)^{−β} for all t. Let S = Σs_j and σ² = Var S > 0. Then P(|S−w| ≤ λ) ≤ C(b,β)(λ/σ)^{2β} for all w ∈ ℝ, λ > 0.

*Proof.* Since Π(1+x_j) ≥ 1+Σx_j for x_j ≥ 0, |E e^{itS}| ≤ (1+bt²σ²)^{−β} ≤ min{1, (b^{1/2}σ|t|)^{−2β}}. If λ ≥ σ the claim is trivial for C ≥ 1. If λ < σ,
(T3) gives P(|S−w| ≤ λ) ≤ 2.2λ∫_0^{1/λ}min{1,(b^{1/2}σt)^{−2β}}dt ≤ 2.2λ(b^{−1/2}/σ + b^{−β}σ^{−2β}λ^{2β−1}/(1−2β)) ≤ C(λ/σ)^{2β}, since λ/σ ≤ 1. ∎

## 6. Vector-valued linear and multilinear forms
All Hilbert spaces below are complex and finite-dimensional; constants never depend on them.

**Lemma C.** Let J be a finite set, p_j(z) = Σ_{1≤|κ|≤D}a_{j,κ}z^κ with a_{j,κ} ∈ H (j ∈ J), z_j, z′_j independent uniform on 𝕋,
X = Σ_{j∈J}(p_j(z_j)−p_j(z′_j)). Then E‖X‖² = 2Σ_{j,κ}‖a_{j,κ}‖² and P(‖X‖ ≤ ε) ≤ C_D(ε/(E‖X‖²)^{1/2})^{γ_1} for ε > 0, γ_1 = 1/(4D).

*Proof.* The formula for E‖X‖² is orthogonality. Assume E‖X‖² = 1 and ε ≤ 1. Let g be a standard complex Gaussian vector in H independent of X. For fixed
x ∈ H, |⟨x,g⟩|² has the law of ‖x‖²·Exp(1), so P_g(|⟨x,g⟩| ≤ 2ε) ≥ 1−e^{−4} ≥ 1/2 if ‖x‖ ≤ ε. Hence P(‖X‖ ≤ ε) ≤ 2P(|⟨X,g⟩| ≤ 2ε). Fix g and put
q_j = ⟨p_j,g⟩, a scalar trigonometric polynomial without constant term, of degree ≤ D, and A(g)² = E_z|⟨X,g⟩|² = 2Σ_{j,κ}|⟨a_{j,κ},g⟩|². For |ω| = 1 put
u_{j,ω}(θ) = Re(ω̄q_j(e(θ))), as in Lemma A. The mean over ω of Σ_jVar(u_{j,ω}(θ_j)−u_{j,ω}(θ′_j)) is ½A(g)²; so for some ω = ω(g) the variable
S = Re(ω̄⟨X,g⟩) = Σ_j(u_{j,ω}(θ_j)−u_{j,ω}(θ′_j)) has Var S ≥ ½A(g)². By Lemma A′ and Lemma B with β = 2γ = 1/(4D),
P(|⟨X,g⟩| ≤ 2ε | g) ≤ P(|S| ≤ 2ε | g) ≤ C(ε/A(g))^{1/(2D)}. Moreover A(g)² = ⟨Tg,g⟩ with T = 2Σa_{j,κ}⊗a_{j,κ}^* ≥ 0, tr T = 1. In an eigenbasis,
A(g)² = Σs_iE_i with eigenvalues s_i ≥ 0, Σs_i = 1, and independent E_i ~ Exp(1), so E e^{−tA(g)²} = Π(1+ts_i)^{−1} ≤ (1+t)^{−1} and
P(A(g)² ≤ δ) ≤ e·E e^{−A(g)²/δ} ≤ eδ for δ > 0. Taking δ = ε, P(‖X‖ ≤ ε) ≤ 2eε + 2C(ε/ε^{1/2})^{1/(2D)} ≤ C′ε^{1/(4D)}. ∎

**Lemma D (decoupled forms).** Let B_1,…,B_d be disjoint finite sets, z_j, z′_j (j ∈ ⋃B_i) independent uniform on 𝕋, w_{j,κ} = z_j^κ − (z′_j)^κ for
1 ≤ |κ| ≤ D, and for a function a on Π_i(B_i×{1≤|κ|≤D}) with values in H let
Φ_a = Σ a_{(j_1,κ_1),…,(j_d,κ_d)} w_{j_1,κ_1}⋯w_{j_d,κ_d}. Then E‖Φ_a‖² = 2^dΣ‖a‖² and P(‖Φ_a‖ ≤ ε) ≤ C_{d,D}(ε/(E‖Φ_a‖²)^{1/2})^{γ_d} for ε > 0, with
γ_d = γ_1/2^{d−1}.

*Proof.* E w_{j,κ} = 0 and E w_{j,κ}conj(w_{j,κ′}) = 2 if κ = κ′ and 0 otherwise; different j are independent, and different blocks are independent, so the
products w_{j_1,κ_1}⋯w_{j_d,κ_d} are orthogonal with square norm 2^d. For d = 1 the estimate is Lemma C. Let d ≥ 2 and E‖Φ_a‖² = 1. Group by the first block:
Φ_a = Σ_{j∈B_1,κ}w_{j,κ}Ψ_{j,κ}, where the Ψ_{j,κ} depend only on the variables of B_2,…,B_d. The vector Ψ = (Ψ_{j,κ}) ∈ H′ = ⊕_{j,κ}H is a form Φ_{a′} for
the d−1 blocks B_2,…,B_d with values in H′, and E‖Ψ‖² = 2^{d−1}Σ‖a‖² = 1/2. Fix the variables of B_2,…,B_d. Then
Φ_a = Σ_{j∈B_1}(p_j(z_j)−p_j(z′_j)) with p_j(z) = Σ_κΨ_{j,κ}z^κ, and its conditional mean square is 2‖Ψ‖². By Lemma C the conditional probability of
‖Φ_a‖ ≤ ε is at most C(ε/(√2‖Ψ‖))^{γ_1}. Therefore
P(‖Φ_a‖ ≤ ε) ≤ P(‖Ψ‖ ≤ ε^{1/2}) + C(ε^{1/2}/√2)^{γ_1} ≤ C_{d−1,D}(√2ε^{1/2})^{γ_{d−1}} + Cε^{γ_1/2}. ∎

## 7. Decoupling and proof of Theorem 2
**Lemma E.** Let z and z′ be independent copies of a random vector (z_j)_{j∈[n]} with independent coordinates, [n] = R ⊔ B_1 ⊔ … ⊔ B_d, and for
S ⊂ [d] let Y^S have the coordinates z′_j for j ∈ ⋃_{i∈S}B_i and z_j otherwise. For every measurable F ≥ 0 (bounded),
E Π_{S⊂[d]}F(Y^S) ≥ (E F(z))^{2^d}.

*Proof.* Induction on d; d = 0 is an equality. Let d ≥ 1. Given the coordinates in R, B_2,…,B_d (both copies), the factors with 1 ∉ S depend on (z_j)_{j∈B_1}
and those with 1 ∈ S depend in the same way on (z′_j)_{j∈B_1}. So the conditional expectation is G², where G is the conditional expectation of
Π_{S⊂{2,…,d}}F(Y^S), and E Π_{S⊂[d]}F(Y^S) = E G² ≥ (E G)² = (E Π_{S⊂{2,…,d}}F(Y^S))² ≥ ((E F(z))^{2^{d−1}})², by the case d−1 with R replaced by R ∪ B_1. ∎

*Proof of Theorem 2.* The statement about z^a is clear, since |z^af| = |f|. Let Θ_d(ε) be the supremum of P(|f| ≤ ε) over all n and all f as in the theorem with
parameters d and D and ‖f‖_2 = 1. We show by induction on d that Θ_d(ε) ≤ C_dε^{c_d} for 0 < ε ≤ 1. For d = 0, f is a constant of modulus 1 and
Θ_0(ε) = 0 for ε < 1. Let d ≥ 1, f = f_d + f_{<d}, where f_d contains the frequencies with exactly d nonzero coordinates, and τ = ‖f_d‖_2. We may
assume ε ≤ 1/2.

*Case τ ≥ ε^{1/2}.* Assign the coordinates 1,…,n independently and uniformly to d blocks. A frequency with exactly d nonzero coordinates meets every
block with probability d!/d^d; so some partition [n] = B_1 ⊔ … ⊔ B_d satisfies Σ_{k∈𝒦*}|c_k|² ≥ (d!/d^d)τ², where 𝒦* is the set of frequencies of f that
meet every block. Let Δ = Σ_{S⊂[d]}(−1)^{|S|}f(Y^S) with Y^S as in Lemma E (z, z′ independent uniform on 𝕋ⁿ, R = ∅). For a frequency k write z^k = Π_iM_i
with M_i = Π_{j∈B_i}z_j^{k_j}, and M′_i for z′. Then Σ_S(−1)^{|S|}(Y^S)^k = Π_i(M_i−M′_i), which is 0 if k misses a block. If k meets every block, then, having at
most d nonzero coordinates, it has exactly one nonzero coordinate j_i in each B_i, and the product is Π_iw_{j_i,k_{j_i}}. So Δ is a form Φ_a of Lemma D
with H = ℂ, and E|Δ|² = 2^dΣ_{𝒦*}|c_k|² ≥ c(d)ε. On the event {|f(Y^S)| ≤ ε for all S} we have |Δ| ≤ 2^dε. By Lemma E with F = 1_{|f|≤ε} and Lemma D,
P(|f| ≤ ε)^{2^d} ≤ P(|Δ| ≤ 2^dε) ≤ C(2^dε/(c(d)ε)^{1/2})^{γ_d} = C′ε^{γ_d/2}, so P(|f| ≤ ε) ≤ C″ε^{γ_d/2^{d+1}}.

*Case τ < ε^{1/2}.* By Chebyshev's inequality P(|f_d| > ε^{1/4}) ≤ τ²ε^{−1/2} ≤ ε^{1/2}. Hence P(|f| ≤ ε) ≤ ε^{1/2} + P(|f_{<d}| ≤ 2ε^{1/4}), and
‖f_{<d}‖_2² = 1−τ² ≥ 1/2, so the last probability is at most Θ_{d−1}(2√2ε^{1/4}) (trivial if 2√2ε^{1/4} > 1).
Together, Θ_d(ε) ≤ C_dε^{c_d} with c_d = min{γ_d/2^{d+1}, c_{d−1}/4, 1/2}. ∎

*Vector version (remark).* For f with coefficients in a Hilbert space H, P(‖f‖_H ≤ ε) ≤ C′(ε/‖f‖_{L²(H)})^{c/2}: by the Gaussian argument of Lemma C,
P(‖f‖_H ≤ ε) ≤ 2P(|⟨f,g⟩| ≤ 2ε), and given g Theorem 2 applies to ⟨f,g⟩, whose L² norm A(g) satisfies P(A(g)² ≤ δ) ≤ eδ when ‖f‖_{L²(H)} = 1.

## 8. Transference and proof of Theorem 3
**Lemma F (exact coupling).** Let N_1,…,N_n ∈ ℕ be arbitrary, x uniform on 𝕋, h_j uniform on [0,1/N_j), all independent, η_j = Σ_{i>j}h_i, θ_j = N_j(x−η_j) mod 1
(1 ≤ j ≤ n). For every 0 ≤ J ≤ n the variables x−η_J, θ_{J+1},…,θ_n are independent and uniform on 𝕋. In particular θ_1,…,θ_n are independent and uniform.

*Proof.* Downward induction on J; for J = n, η_n = 0 and x is uniform. Suppose the claim holds for some J ≥ 1 and let y = x−η_J. The variable h_J is
independent of (x, h_{J+1},…,h_n), hence of (y, θ_{J+1},…,θ_n). Given N_Jy mod 1 = t, y is uniform on the N_J points (t+i)/N_J, 0 ≤ i < N_J; so given
t, y−h_J is uniform on 𝕋. Hence θ_J = N_Jy mod 1 and x−η_{J−1} = y−h_J are independent and uniform; they are functions of (y,h_J), which is independent of
(θ_{J+1},…,θ_n), so x−η_{J−1}, θ_J, θ_{J+1},…,θ_n are independent and uniform. ∎

**Lemma G.** Let N_{j+1} ≥ QN_j, Q ≥ 2D+2, let 𝒦 ⊂ ℤⁿ be a finite set of k with |k_j| ≤ D and at most d nonzero coordinates,
f(x) = Σ_{k∈𝒦}c_ke((k·N)x), k·N = Σk_jN_j, and f̃(θ) = Σ_{k∈𝒦}c_ke(k·θ). In the coupling of Lemma F, E|f(x)−f̃(θ)|² ≤ (2πdD/(Q−1))²‖f‖².

*Proof.* By (∗) the numbers k·N, k ∈ 𝒦, are distinct. Since k·θ ≡ (k·N)x − Σ_jk_jN_jη_j mod 1, for fixed h we have
f(x)−f̃(θ) = Σc_ke((k·N)x)(1−e(−Σ_jk_jN_jη_j)), and Parseval's formula in x gives E_x|f−f̃|² = Σ|c_k|²|1−e(−Σk_jN_jη_j)|². Here
0 ≤ N_jη_j < Σ_{i>j}N_j/N_i ≤ Σ_{i≥1}Q^{−i} = 1/(Q−1), so |Σk_jN_jη_j| ≤ dD/(Q−1), and |1−e(t)| ≤ 2π|t|. ∎

*Proof of Theorem 3.* Let C, c be the constants of Theorem 2. Choose ε ∈ (0,1/2] with C(2ε)^c ≤ m/4 and Q ≥ 2D+2 with (2πdD/(Q−1))² ≤ mε²/4; both are powers of m up
to constants. Let f have spectrum in Λ ⊂ s + Σ_{d,D}(N), ‖f‖ = 1. Multiplying by e(−sx) we may take s = 0, and by approximation (partial sums) we may
assume that spec f is finite; then f = Σ_{k∈𝒦}c_ke((k·N)x) with finitely many indices j. By Lemmas F and G and Chebyshev's inequality,
μ{|f| ≤ ε} ≤ P(|f̃(θ)| ≤ 2ε) + P(|f−f̃| > ε) ≤ C(2ε)^c + (2πdD/(Q−1))²ε^{−2} ≤ m/2,
because θ is uniform on 𝕋ⁿ and Σ|c_k|² = 1. If μ(E) ≥ m, then μ(E ∩ {|f| > ε}) ≥ m/2 and ∫_E|f|² ≥ mε²/2. So C(E,Λ) ≤ F := 2/(mε²). (For
infinite spectra: if f_M → f in L² are partial sums, ∫_E|f|² = lim∫_E|f_M|² ≥ (mε²/2)lim‖f_M‖².) ∎

## 9. Proof of Theorem 4
As before, s = 0, spec f is finite and ‖f‖ = 1; let n be large enough that f = Σ_{k∈𝒦}c_ke((k·N)x), 𝒦 ⊂ ℤⁿ. Fix J with 2 ≤ J ≤ n (we may increase n).
Split k = (k′,k″) into the coordinates < J and ≥ J, and N = (N′,N″). In the coupling of Lemma F put x′ = x−η_{J−1}; then x′, θ_J,…,θ_n are independent
and uniform. Let G(x′,θ) = Σ_kc_ke((k′·N′)x′ + k″·θ).

*Step 1 (error).* For fixed h, (k·N)x ≡ (k′·N′)x′ + k″·θ + ψ_k mod 1 with ψ_k = (k′·N′)η_{J−1} + Σ_{j≥J}k_jN_jη_j. So f(x)−G(x′,θ) = Σc_ke((k·N)x)(1−e(−ψ_k)) and,
as in Lemma G, E|f−G|² ≤ (2π sup_k|ψ_k|)². Let ρ_J = max_{j≥J−1}Σ_{i>j}N_j/N_i; then N_jη_j ≤ ρ_J for j ≥ J−1. If k has p nonzero coordinates
with index < J and q with index ≥ J, p+q ≤ d, then |k′·N′| ≤ pDN_{J−1}, so |ψ_k| ≤ pDN_{J−1}η_{J−1} + qD max_{j≥J}N_jη_j ≤ dDρ_J.
Moreover ρ_J ≤ 2max_{j≥J−1}N_j/N_{j+1}, because all ratios N_{i+1}/N_i are ≥ 2D+2 ≥ 4. Let ω(J) = inf_{j≥J}log(N_{j+1}/N_j)/j^d, so ω(J) → ∞ and
ρ_J ≤ 2exp(−ω(J−1)(J−1)^d) when ω(J−1) ≥ 0.

*Step 2 (small ball of G).* Given x′, G(x′,·) = Σ_{k″}b_{k″}(x′)e(k″·θ) is a polynomial as in Theorem 2 with square norm V(x′) = Σ_{k″}|b_{k″}(x′)|²,
b_{k″}(x′) = Σ_{k′}c_{(k′,k″)}e((k′·N′)x′). So P(|G| ≤ 2ε) ≤ P(V(x′) ≤ δ) + C(2ε/δ^{1/2})^c for δ > 0.
V(x′) = ‖W(x′)‖² with W(x′) = Σ_{k′}a_{k′}e((k′·N′)x′), a_{k′} = (c_{(k′,k″)})_{k″}. The number M of different k′ is at most (1+2D(J−1))^d ≤ (2DJ)^d
(each k′ is a sum of d vectors from {0} ∪ {κe_j}), the frequencies k′·N′ are different by (∗), and ∫‖W‖² = Σ|c_k|² = 1. With a standard Gaussian vector g and
the argument of Lemma C, P(‖W‖ ≤ λ) ≤ 2P(|⟨W,g⟩| ≤ 2λ), where ⟨W,g⟩ is an exponential sum with at most M frequencies and square norm A(g)²,
P(A(g)² ≤ t) ≤ et. By (T1), given g, μ{|⟨W,g⟩| ≤ 2λ} ≤ 14(2λ/A(g))^{1/(M−1)} if M ≥ 2 (if M = 1, |⟨W,g⟩| = A(g)). Taking t = λ, P(‖W‖ ≤ λ) ≤ 2eλ + 28(2λ^{1/2})^{1/M}
≤ C_1λ^{1/(2M)} for 0 < λ ≤ 1 with an absolute constant C_1 (trivial if 2λ^{1/2} > 1). So P(V ≤ δ) ≤ C_1δ^{1/(4M)}.

*Step 3 (choice of J).* Let M_J = (2DJ)^d ≥ M; for δ ≤ 1, δ^{1/(4M)} ≤ δ^{1/(4M_J)}. So
μ{|f| ≤ ε} ≤ P(|G| ≤ 2ε) + P(|f−G| > ε) ≤ C_1δ^{1/(4M_J)} + C(2ε/δ^{1/2})^c + (2πdDρ_J)²ε^{−2}. Put δ = (m/(6C_1))^{4M_J} and
ε = ½δ^{1/2}(m/(6C))^{1/c} (C ≥ 1); these depend only on d, D, m and J, not on f. The first two terms are at most m/6 each, and
log(1/ε) ≤ C_2(2DJ)^d log(C_2/m) with C_2 = C_2(d,D). The third term is at
most m/6 if ρ_J ≤ ε(m/6)^{1/2}/(2πdD). Since log(1/ρ_J) ≥ ω(J−1)(J−1)^d − log 2 and ω(J−1) → ∞, this holds for J = J(m) large, depending
only on N, d, D, m. With this J, μ{|f| ≤ ε} ≤ m/2 where ε = ε(N,d,D,m) > 0, so C(E,Λ) ≤ 2/(mε²) for μ(E) ≥ m; infinite spectra by approximation. ∎

*Remark.* The estimate is uniform in Λ ⊂ Σ_{d,D}(N) but not in N. For N_j = 2^{4^j} and D = 1 the hypotheses hold for every d.

*Proof of Proposition 7.* Let s = 0 and let f have finite spectrum. We use the three-term bound of Step 3, valid for every J ≥ 2 and δ ≤ 1, with
δ = ε = e^{−t}, t ≥ log 4 (so 2ε^{1/2} ≤ 1), and J chosen as follows. By Step 1,
ρ_J ≤ 2max_{j≥J−1}N_j/N_{j+1} ≤ 2exp(−κ_0(J−1)^{d+κ}). For J = 1 + ⌈((2t+1)/κ_0)^{1/(d+κ)}⌉ ≥ 2 this is ≤ e^{−2t}, and J ≤ C_4(1+t)^{1/(d+κ)}, so
4M_J ≤ C_5(1+t)^{d/(d+κ)}. Hence
μ{|f| ≤ e^{−t}} ≤ C_1exp(−t/(4M_J)) + C(2e^{−t/2})^c + (2πdD)²e^{−2t} ≤ C_6exp(−c_6t^{κ/(d+κ)}) for t ≥ log 4, since t(1+t)^{−d/(d+κ)} ≥ ½t^{κ/(d+κ)}
for t ≥ 1. All constants depend only on d, D, κ_0, κ; for t < log 4 the bound holds after enlarging the constant. Multiplying by e(−sx) covers
s ≠ 0. Infinite spectra: for partial sums f_M → f a.e. along a subsequence, Fatou's lemma gives μ{|f| < e^{−t}} ≤ liminf μ{|f_M| < e^{−t}}, and ‖f_M‖ → 1; so the
bound holds for μ{|f| < e^{−t′}}, t′ < t, and t′ ↑ t gives it for μ{|f| ≤ e^{−t}}.
The bound for C(E,Λ): let t = (c_6^{−1}log(2C_6/m))^{(d+κ)/κ}, so that C_6exp(−c_6t^{κ/(d+κ)}) = m/2 (C_6 ≥ 1); if μ(E) ≥ m, then |f| > e^{−t} on a part of E of
measure ≥ m/2, so ∫_E|f|² ≥ (m/2)e^{−2t} and C(E,Λ) ≤ (2/m)e^{2t}. The integral bound:
∫log^p(1+1/|f|)dμ = ∫_0^∞μ{|f| < 1/(e^u−1)} pu^{p−1}du, and 1/(e^u−1) ≤ e^{−(u−1)} for u ≥ 1. ∎

*Remark (Λ(p) property).* If N_{j+1} ≥ (2D+2)N_j and the ratios tend to ∞, then Σ_{d,D}(N) is a Λ(p)-set for every p < ∞ (classical). For p = 2s and
all ratios > 2sD+1, (∗) with B = sD, applied to sums k_1+…+k_s of digit vectors, shows that ‖f‖_p = ‖f̃‖_p on 𝕋ⁿ, and ‖f̃‖_p ≤ (p−1)^{dD/2}‖f̃‖_2 by
hypercontractivity of the Poisson semigroup on 𝕋ⁿ (Weissler, J. Funct. Anal. 37 (1980)); if only the ratios from some index on are > 2sD+1, the earlier digits split
f into boundedly many orthogonal pieces e((k′·N′)x)f_{k′} of this kind. Other p follow by monotonicity of the norms. For d ≥ 2, R(Σ_{d,D}(N)) = ∞, because
N_1−N_2 = (N_1+N_j)−(N_2+N_j) for all j ≥ 3. So Proposition 7 gives sets that are not Zygmund spectra and satisfy (b)_p and (c)_p of sheet N127 for every p.

## 10. Proofs of the corollaries
*Corollary 5.* Let q_1 < q_2 < … be the primes, Γ_i the incidence graph (T4) for q_i, with disjoint vertex sets, and Γ their union, which has no
4-cycle. Let N_j = 2^{4^j}, let σ: V → ℕ be a bijection and r_v = N_{σ(v)}; the ratios are ≥ 2^{12}. Define Λ_1, Λ_2 as in Theorem 1. By the proof of Theorem 1,
R(Λ_1) = R(Λ_2) = 1 (they have at least two elements, so R ≥ 1). (i) Restrict a partition, an anchoring or a covering by translates to the elements of Λ that come
from Γ_i; its parameters do not increase (an anchoring value outside this part excuses no pair of Γ_i), and Theorem 1 gives q_i+1 ≤ R′+2K; q_i ≤ K for
φ: Λ_2 → Λ_1 and (q_i+1)/2 ≤ K for φ: Λ_1 → Λ_2; and q_i+1 ≤ J²R(G) as soon as 2(q_i²+q_i+1) > J². These fail for large i. (ii) Λ_1 ∪ Λ_2 ⊂ Σ_{2,1}(N), N_{j+1} ≥ 4N_j and
log(N_{j+1}/N_j)/j² → ∞, so Theorem 4 with d = 2, D = 1 applies; the explicit bound is Proposition 7, because 3·4^jlog 2 ≥ κ_0(κ)j^{2+κ} for all j ≥ 1. The last
statement is Theorem 3 with d = 2, D = 1, s = 0. ∎

*Corollary 6.* If the frequencies of a function on 𝕋^r with spectrum in {0,…,n−1}^r lie in a Hamming ball of radius d around a ∈ {0,…,n−1}^r, then
|k_j−a_j| ≤ n−1, and Theorem 2 gives P(|f| ≤ ε) ≤ C_{d,n}ε^{c(d,n)}; with P(E) ≥ p this gives ∫_E|f|² ≥ (p/2)ε² for ε = (p/(2C))^{1/c}, a bound that depends only on
d, n and p. ∎

## 11. Bearing on the question and what stays open
1. The task asked which pairs could be counterexamples. (a) Two copies of any spectrum at a large shift, lacunary or random: covered by Theorem 1.2 of the paper,
uniformly in the shift. (b) Two arithmetic progressions: an infinite progression in ℤ has R = ∞, and progressions of length L have R = L−1; two of them form a set
of at most 2L frequencies, covered by (T1). (Copies of two fixed short progressions placed along a lacunary sequence lie in boundedly many
translates of that sequence, Theorem 1.2 of the paper.) (c) Union of a lacunary sequence and a Sidon set: Theorem 1 shows that here the cluster method fails, and
Theorems 3, 4 show that the natural examples of this kind, with sufficiently fast growth, satisfy the uniform estimate. The general case of (c), and (c) for a fixed small ratio at small levels m, stays
open. (d) "Finite for each pair but not uniform" is impossible by Theorem 1.1 of the paper.
2. The missing statement of the reverse status audit (a count of the bad directions uniform in the pair of spectra) cannot be proved by splitting the spectrum into
pieces with bounded R and bounded interaction, by Theorem 1. A proof has to use more about the characters than the multiplicities of differences in such a
splitting; for Σ_{d,D}(N) the proof of Theorem 2 uses the independence of the digits.
3. NOTE_below_half.md, Section 4, sketched the cube model of two dissociate spectra Λ_1 = {e_1,…,e_r}, Λ_2 = {e_j + e_{r+t(j)}}. This is contained in Theorem 2
(d = 2, D = 1), and, for integers with fast growth, in Theorems 3 and 4; no hypothesis on the map t is needed.
4. The reverse status audit proposed two tests. For the test case of the paper (a Sidon set A and a displaced copy {a + i(a)}), the instances with A and all
i(a) taken from one sequence N with fast growth lie in Σ_{2,2}(N) and are covered by Theorems 3 and 4; arbitrary A and i stay open. For the cube model with
pairs of points at small relative Hamming distance, Corollary 6 settles the regime in which all frequencies lie in a Hamming ball of bounded radius.
5. Bearing on N127: for d ≥ 2 the sets Σ_{d,D}(N) of Proposition 7 have R = ∞, are Λ(p)-sets for all p < ∞ and satisfy condition (c)_p of that sheet for all
p > 2. The known quantitative results (Nazarov, Sartori) assume R(Λ) < ∞, so this class is outside them; it agrees with direction (i) of the conjecture.
6. Open: the full question for μ(E) ≤ 1/2; Theorem 3 for a fixed ratio Q and all m (does C(E,Λ) stay bounded for μ(E) ≥ m, Λ ⊂ Σ_{2,1}(10^j)?);
unions of a lacunary sequence and an arbitrary Sidon set.

## 12. Literature and verdict
- Theorem 1: NEW AS FAR AS WE CAN TELL. That {r_u+r_v : uv ∈ 𝓔} is a Sidon set for a graph without 4-cycles and fast growing r is elementary; its use for the
clustering question is new here.
- Theorem 2: NEW AS FAR AS WE CAN TELL in this form; the method (decoupling, Cauchy–Schwarz, conditioning on blocks, Esseen's inequality) is standard, for
instance in the work of Costello, Tao and Vu on random symmetric matrices, and experts may know the statement. For log-concave measures the analogue is the
inequality of Carbery and Wright (Math. Res. Lett. 8 (2001)) and Nazarov, Sodin and Volberg (Algebra i Analiz 14 (2002)); a uniform measure on a product of
circles is not log-concave. Glazer and Mikulincer (arXiv:2108.04268) prove dimension-free variance bounds for polynomials under product measures on ℝⁿ and
small-ball bounds for log-concave product measures; recent work on the polynomial Littlewood–Offord problem (Grebennikov, arXiv:2610.08708) bounds
P(|F| ≤ γ) for multilinear F in Rademacher variables by the number of disjoint large top-degree monomials, which says nothing for few monomials. None of these
gives Theorem 2. Dimension-free Remez inequalities on the polytorus of Slote, Volberg and Zhang (arXiv:2305.10828) compare sup norms over
product sets, a different statement. The cube estimate in sheet N127 (6b) requires pairwise Hamming distance ≥ κr and does not cover Theorem 2.
- Theorems 3, 4, Proposition 7: NEW AS FAR AS WE CAN TELL. Replacing e(N_jx) by independent phases is classical; it is used in sheet N127 (6a). The finiteness of C(E,Λ) for
each fixed E is covered by Mikheev's theorem when Λ is a Λ(4)-set; the new point is a bound that depends on E only through μ(E), without a hypothesis on R(Λ).
For d = 1 much more is known: Hadamard sequences of any ratio satisfy Nazarov's bounds (1993, 1995; Sartori, Theorem 4.3), which need R(Λ) < ∞.
- Corollaries 5, 6: NEW AS FAR AS WE CAN TELL.
References: [N93] F. L. Nazarov, Local estimates for exponential polynomials…, Algebra i Analiz 5 (1993), no. 4, 3–66; English transl. St. Petersburg Math. J. 5
(1994), 663–717. `paper/zygmund-union/main.tex` (Theorems 1.1–1.3, Lemma 5.1), `targets/zygmund-union-2/NOTE_below_half.md`.

## 13. Steps an auditor should attack hardest
1. Lemma A: uniformity over the sphere 𝒮, in particular the sublevel estimate for u′ and the number of intervals in (T2); D = 1 as a check (|ψ| = |J_0|).
2. Lemma D: the vector Ψ has values in the larger space H′, and the constant of Lemma C must not depend on H′ (it does not, by the Gaussian argument).
3. Lemma E with 2^d copies, and the claim that Δ keeps only the frequencies meeting every block, each with exactly one coordinate per block.
4. Lemma F: the joint independence, for arbitrary N_j; the growth is used only in Lemma G.
5. Theorem 4, Step 3: that J is chosen before ε and that ε does not depend on n or Λ; in Proposition 7, that J = J(t) is admissible for every t.
6. Theorem 1(a): both pairs internal implies one common cluster; the count of external pairs is per difference r_v.

## 14. Proposed sheet text (LaTeX), for the section "Our progress" of N132
\begin{quote}
(x) \emph{No bounded clustering} (22 December 2026). The question of whether every pair with $R(\Lambda_1),R(\Lambda_2)\le R$ admits a partition of
$\Lambda_1\cup\Lambda_2$ into sets $C_\alpha$ with bounded $R(C_\alpha)$ and boundedly many representations of each difference between different $C_\alpha$
has a negative answer: if $\Gamma$ is a finite graph without $4$-cycles, of average degree $A$, and $r_v$ are integers growing by factors $\ge10$, then
$\Lambda_2=\{r_v\}$ and $\Lambda_1=\{r_u+r_v:uv\in\Gamma\}$ satisfy $R(\Lambda_i)\le1$ and every such partition with bounds $R'$, $K$ has
$A\le R'+2K$. (xi) \emph{Uniform estimate for bounded digit sums.} For $d,D\in\mathbb N$ and $m\in(0,1]$ there are $Q$ and $F$ such that
$C(E,\Lambda)\le F$ whenever $\mu(E)\ge m$, $N_{j+1}\ge QN_j$ and $\Lambda\subset\{\sum k_jN_j:|k_j|\le D,\ \#\{j:k_j\ne0\}\le d\}$, with no
hypothesis on $R(\Lambda)$; if $N_{j+1}\ge(2D+2)N_j$ and $\log(N_{j+1}/N_j)/j^d\to\infty$, a bound depending only on $N$, $d$, $D$ and
$\mu(E)$ holds for all $E$ of positive measure, and if $\log(N_{j+1}/N_j)\ge\kappa_0j^{d+\kappa}$ with $\kappa_0,\kappa>0$, then
$C(E,\Lambda)\le\frac2{\mu(E)}\exp\bigl(C\log^{(d+\kappa)/\kappa}(C/\mu(E))\bigr)$ with $C=C(d,D,\kappa_0,\kappa)$. In particular
there is a pair with $R(\Lambda_1)=R(\Lambda_2)=1$, $\Lambda_2$ lacunary, that has no partition as above for any $R'$, $K$, no anchoring map of bounded
multiplicity and does not lie in boundedly many translates of a set $G$ with $R(G)<\infty$, and for which
$\sup\{C(E,\Lambda_1\cup\Lambda_2):\mu(E)\ge m\}<\infty$ for every $m>0$. The proof uses a small-ball estimate for trigonometric polynomials on
$\mathbb T^n$ with at most $d$ active variables per monomial, with constants independent of $n$. So, in the cube model, a family of counterexamples
must contain frequencies that differ from any given point in an unbounded number of digits.
\end{quote}

Text for N127, "Our progress" (optional):
\begin{quote}
(8) \emph{Sums of fast growing sequences.} Let $d,D\in\mathbb N$, $N_{j+1}\ge(2D+2)N_j$ and $\log(N_{j+1}/N_j)\ge\kappa_0j^{d+\kappa}$ for all $j$, with
$\kappa_0,\kappa>0$, and let $\Lambda=\{\sum k_jN_j:|k_j|\le D,\ \#\{j:k_j\ne0\}\le d\}$. Then $\Lambda$ is a $\Lambda(p)$-set for every $p<\infty$, and
$\mu\{|f|\le e^{-t}\}\le C\exp(-ct^{\kappa/(d+\kappa)})$ for all $t\ge0$ and all $f$ with $\operatorname{spec}f\subset\Lambda$, $\|f\|_2=1$; so $\Lambda$ satisfies
$(c)_p$ for every $p>2$. For $d\ge2$, $R(\Lambda)=\infty$.
\end{quote}

## Errata after the audit (22 December 2026; added by the recorder, nothing above was changed)

The audited text has md5 0a53cba2602eeeda95ed7537b8cf1761. The fixes are those of `audit_hostile_A.md`, Section 2. They concern credits, one hypothesis and quantifiers; no proof changes.

- **E1 (F1), Section 12, item "Theorem 2" (credit).** "A uniform measure on a product of circles is not log-concave" is misleading: in the angles θ_j it is the uniform measure on a cube,
  which is log-concave; what fails is that f is not a polynomial in the θ_j. If the exponentials are replaced by Taylor polynomials, the inequality of Carbery and Wright (Math. Res. Lett. 8 (2001),
  233–248, Theorem 2) gives P(|f| ≤ ε) ≤ C(log 1/ε)^{−c}. This is weaker than Theorem 2, but enough for the qualitative parts of Theorems 3 and 4 (audit, Section 4, item 2). To be cited as well:
  - G. I. Zelenov, Izv. Irkutsk. Gos. Univ. Ser. Mat. 31 (2020), 78–95, Proposition 3 (the analogue for trigonometric polynomials in Gaussian variables), and 37 (2021), 77–92, Remarks 3 and 4, where he
    restricts it to sums with a bounded number of terms, because the proof used Turán's lemma.
  - For linear sums Σa_jz_j (found by the blind reader): D. C. Ullrich, Bull. Amer. Math. Soc. 18 (1988), 52–54 (logarithmic form, vectors a_j), and S. Yu. Favorov, Studia Math. 130 (1998), 101–107
    (negative moments). Ullrich's inequality (5) is the logarithmic form for sums over two or more independent sequences. He applies the inequality for vectors in a space of random variables; this is the
    idea of Lemma D.
  - For polynomials without negative exponents a logarithmic bound also follows from the hypercontractive inequalities for Hardy spaces (Weissler 1980; Bayart 2002; Defant and Mastyło 2016). For product
    measures with bounded densities on ℝⁿ see E. Kosov, arXiv:2608.03922, Corollary 3.4.
- **E2 (F2), Theorem 1.** "Finite graph" means finite simple graph.
- **E3 (F3), Corollary 6 and the last sentence of item (xi) in Section 14.** The statement is for a fixed number n of digits and a fixed level p of P(E): for all n, d, p there is c_0(n,d,p) > 0 with
  ∫_E|f|²dP ≥ c_0‖f‖² for all r, all E with P(E) ≥ p and all f whose frequencies lie in {0,…,n−1}^r and in one Hamming ball of radius d. So for fixed n and p a family of unions with unbounded constants is not
  contained in Hamming balls of bounded radius.
- **E4 (F4, optional), Corollary 5(i).** The statement on anchorings holds for every decomposition Λ = Λ′_1 ⊔ Λ′_2 with R(Λ′_i) ≤ R, not only for the given pair.
- **E5 (blind reconstruction, Section 9), Theorem 4 and Proposition 7.** The hypothesis N_{j+1} ≥ (2D+2)N_j is not needed; the growth of log(N_{j+1}/N_j) is enough.

The text proposed in Section 14 was used in the wording of the audit, with small changes. The optional text for N127 was not entered.
