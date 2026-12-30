Curated by Paata Ivanisvili

# N053, Theorem Y: second blind reconstruction (level 1)

Started: Tue Dec 29 09:50:47 PM PST 2026.
Input: only EX/blind_inputs/n053_Y_blind_statements.md (level 1). IN PROGRESS.

## 1. Reformulation and strategy (level 1)

E = supp ν, Ω = ℂ∖E. Suppose γ is entire. By (J) it is non-constant and of exponential type, γ(0) = 0. By (I) E contains no rectifiable piece of positive length; so E is totally disconnected and (David; Mattila–Melnikov–Verdera) every compact part of E is removable for bounded analytic functions.

**1.1. Holomorphic form of the law.** G := −u − z̄C′ is holomorphic in Ω. Since e^{tC}(t u dz − dz̄) = −d(z̄e^{tC}) − tG e^{tC}dz in Ω, the law is equivalent to
  (1) ∫_b (G + γ(t)) e^{tC} dz = 0 for every closed curve b ⊂ Ω and every t ∈ ℂ.

**1.2. A bound for γ.** For every closed b ⊂ Ω integration by parts gives ∫_b G e^{tC}dz = −∫_b u e^{tC}dz + t^{−1}∫_b e^{tC}dz̄. So by (U)
  (2) |γ(t)|·|∫_b e^{tC}dz| ≤ (A + 1/|t|) ∫_b |e^{tC}||dz|.
Here b may be chosen depending on t. **Consequence:** if for some constant c > 0 and all t on three rays from 0 whose angles are < π there are closed curves b_t ⊂ Ω with
  (3) |∫_{b_t} e^{tC}dz| ≥ c ∫_{b_t} |e^{tC}||dz|,
then γ is bounded on these rays, so by Phragmén–Lindelöf (exponential type, sectors of opening < π) and Liouville γ is constant: contradiction to (J). Theorem Y follows from (3).

**1.3. Saddle points.** Let C′(z_c) = 0, θ real. If z_c can be joined with itself by a closed curve b ⊂ Ω on which Re(e^{iθ}C) < Re(e^{iθ}C(z_c)) except at z_c and which passes from one valley of z_c to another one, then Laplace's method gives γ(re^{iθ}) → −G(z_c), r → ∞. So it is enough to find such a pair for three directions. (Check: for unit masses at the integers C = π cot πz, γ = π cot πt − 1/t; bounded on every non-real ray.)

## 2. Plan for (3): minimax levels of Re(e^{iθ}C)

Fix ν, a closed curve b ⊂ Ω that surrounds a part Q of E, and θ. M_b(θ) := inf over closed b′ ⊂ Ω homologous to b of max_{b′} Re(e^{iθ}C). If the infimum is attained and the maximum is taken at finitely many critical points of C (saddles) in Ω, Laplace's method gives the asymptotics of ∫_b e^{tC}dz and ∫_b G e^{tC}dz on the ray, hence γ(re^{iθ}) = O(r^k).
**Possible loss of compactness:** saddles tending to E or to ∞. *Idea to exclude it (log growth against power growth):* C changes by O(1) per scale (|C′(z)| ≤ const/dist(z,E)), so |C| = O(log) through many scales. A component U of {Re(e^{iθ}C) > M} which passes from scale 1 to scale δ near x ∈ E without touching E there carries the positive harmonic function Re(e^{iθ}C) − M with boundary values 0; harmonic measure forces it to be ≤ δ^{const} in the middle scales; in a blow-up limit C would be constant on a continuum, impossible.
**Second difficulty:** cancellation between several saddles with the same critical value.

**2.1. Exact identities found on the way** (all closed b ⊂ Ω, all s, t; F_t′ = (G+γ(t))e^{tC} single-valued; Λ_t = z̄e^{tC} + tF_t has ∂̄Λ_t = e^{tC}, ∂Λ_t = −t(u−γ(t))e^{tC}):
  st∫_b F_s dF_t = (s+t)κ(s,t)∫_b F_{s+t} dz, κ(s,t) = tγ(t) − sγ(s) − (t−s)γ(s+t)
(proved for small s, t by covering with O(1/σ) cells on which the forms have periods O(σ^{2−ε}), then for all s, t because both sides are entire). Formal consequences (triple products) give no contradiction: every γ is algebraically consistent. So analysis is needed.

## 3. Second plan: a point N with |γ(N)| huge is an approximate pole

**3.1. Wedge calculus (proved).** Let S be the class of the single-valued functions z, z̄, Λ_t (t ∈ ℂ). For f₁, f₂ ∈ S and closed b = ∂Δ off E, ∫_b f₁df₂ = ∫_{Δ∖E} df₁∧df₂ for small parameters (cells give O(σ^{2−ε}), number of cells O(1/σ)); as functionals of b both sides continue analytically in the parameters. With E_t = e^{tC}, dΛ_t = E_t(dz̄ + t(γ(t)−u)dz):
  dz∧dΛ_t = E_t dz∧dz̄, dΛ_s∧dΛ_{s′} = E_{s+s′}[sγ(s) − s′γ(s′) − (s−s′)u] dz∧dz̄.
Elimination of ∫uE_t gives, for t = s+s′,
  (4) ∫_b Λ_s dΛ_{s′} + ((s−s′)/t)∫_b z̄ dΛ_t = −κ(s,s′)∫_b z dΛ_t.
**3.2. Consequence (proved).** Let L_b(N) = inf ∫_{b′}|e^{NC}dz|, b′ homologous to b. By (2), |∫_b e^{NC}dz| ≤ (A+1)L_b(N)/|γ(N)| for |N| ≥ 1. The case s → 0 of (4) is ∫_b F_N(G + γ(N) − Nγ′(N))dz = 0. So if |γ(N)| → ∞ and |γ(N) − Nγ′(N)| → ∞, the first moment ∫_b z e^{NC}dz is o(L_b(N)) as well. This holds along a sequence N → ∞ for every non-constant entire γ except γ(t) = ct (for that γ, κ ≡ 0).
**3.3. What would finish the proof.** (a) all moments: ∫_b z^k e^{NC}dz = o(L_b(N)), k = 0, 1, 2, …; (b) compactness: after a choice of b′ almost optimal, e^{NC}dz|_{b′}/L_b(N) has a non-zero weak limit supported by finitely many saddle points z_j. Then Σa_jz_j^k = 0 for all k, so all a_j = 0, contradiction.
Status: k = 0, 1 proved. For k = 2 one adds to S the single-valued primitive of the exact form in (4); one gets a linear system for the area integrals ∫zE_t, ∫z̄E_t, … whose coefficients contain γ; I have no structural argument for all k. For a true pole the induction of Theorem G does it, because the error terms with 1/γ(N) vanish.
**3.4. γ(t) = ct** is a separate case (all κ(s,s′) = 0), to be treated like γ = 0 in Theorem J.

**3.5. Second moment (identity proved, checked pointwise by machine with random γ and random values).** R_{s,s′}: dR_{s,s′} = Λ_s dΛ_{s′} + ((s−s′)/t)z̄dΛ_t + κ(s,s′)z dΛ_t, t = s+s′, is exact by (4), so R_{s,s′} is single-valued. For T = s+s′+r, s″ = s′+r, modulo boundary integrals over b of products of z, z̄, Λ, R:
  0 ≡ c₁∫_Δ zE_T + c₂∫_Δ z̄E_T, c₁ = −[κ(s′,r)κ(s,s″) + κ(s,s′)κ(t,r)], c₂ = κ(s′,r)(s−s″)/T − ((s′−r)/s″)κ(s,s″) − ((s−s′)/t)κ(t,r) + ((t−r)/T)κ(s,s′).
At points N of maximum modulus with γ(N+w)/γ(N) → e^{aw}, T = N, and s, r bounded: c₁/c₂ ≈ ½Nγ(N)(e^{−as}+e^{−ar}), not constant in (s,r) if a ≠ 0. So two choices of (s,r) give ½∫_b z²dΛ_N = ∫_Δ zE_N = O(L_b(N)), i.e. ∫_b z²e^{NC}dz = O(L_b(N)/|Nγ(N)|) = o(L_b(N)). (For a = 0 the next order in N^{−1} is needed; not written out.)

## 4. State at the end of level 1

Theorem Y is NOT PROVED at level 1. Exact gaps in the plan of Section 3:
 (g1) the moments k ≥ 3 (a structural induction that replaces the pole in Theorem G by a point with |γ(N)| huge);
 (g2) compactness of almost optimal curves b′: the relevant saddle points stay in a compact part of Ω (idea in Section 2, not carried out); or any other lower bound of the type max_{k≤k₀}|∫_b z^k e^{NC}dz| ≥ cL_b(N);
 (g3) the special case γ(t) = ct, for which κ ≡ 0.
Alternative that would avoid (g1): for three directions θ a closed curve whose top level is reached at one saddle only (Section 1.3); then γ is bounded.
No counterexample and no inconsistency of the statement was found: formally (triple products) every γ is consistent, so a proof must use analysis or geometry of E.

**Corollaries, given Theorem Y (proved).** *Corollary 2:* by (G) γ is meromorphic in ℂ; by Theorem Y it is not entire, so it has a pole, and (G) says that ν is a constant multiple of length on a line. Conversely such measures have constant densities of all orders by (L). *Corollary 1:* if μ were not uniformly rectifiable, (F) would give a blow-up limit ν with constant densities of all orders, AD-regular with unbounded support, and supp ν not in a line; this contradicts Corollary 2. A uniformly rectifiable AD-regular μ is carried by a rectifiable set, so its support is not purely unrectifiable.

| statement | verdict at level 1 |
|---|---|
| Theorem Y | NOT PROVED (partial results: Sections 1–3) |
| Corollary 1 | PROVED from (F) and Theorem Y; open without it |
| Corollary 2 | PROVED from (G) and Theorem Y; open without it |

LEVEL 2 REQUESTED at the time below.
Tue Dec 29 10:51:21 PM PST 2026

---

# Level 2

Started: Tue Dec 29 10:55:16 PM PST 2026. Input: EX/blind_inputs/n053_Y_level2_for_reader_2.md. The level 1 part above is unchanged.

## L.0 Conventions and standard facts

Suppose γ is entire. E = supp ν, X = ℂ∖E, C = C_ν, u = u_ν − λ, δ(z) = dist(z,E), p = p_φ = Re(e^{iφ}C). From AD-regularity |C′(z)| = |∫dν(w)/(z−w)²| ≤ C₁/δ(z); E is a closed set without isolated points, of σ-finite length and zero area.
**(a)** *E is purely unrectifiable:* otherwise ν is a multiple of length on a line by (I), and γ has poles by (L). Hence E is totally disconnected (a nondegenerate continuum of finite length is rectifiable), E∪{∞} is totally disconnected in the sphere, X and D∖E (D a domain) are connected, and compact parts of E have analytic capacity 0 (Mattila–Melnikov–Verdera; David).
**(b)** *𝒦.* Let ν_k = r_k^{−1}ν(x_k + r_k·), x_k ∈ E, r_k > 0. A subsequence converges weakly to an AD-regular ν_∞; the supports converge locally in the Hausdorff sense; C_{ν_k}, u_{ν_k} converge, up to additive constants that converge, in L^p_loc (p < ∞) and locally uniformly off supp ν_∞. As u is bounded by A (fact (U)) and (0.1) is covariant under similarities z ↦ x + rz, every coefficient of (0.1) passes to the limit: ν_∞ has constant densities of all orders with the same γ. So (a) holds for ν_∞. ν_∞ is not zero and C_{ν_∞} is not constant on X_∞ = ℂ∖supp ν_∞ (∂̄C_{ν_∞} = πν_∞, and the support has zero area); as X_∞ is connected, C′_{ν_∞} has only isolated zeros.
**(c)** (Besicovitch–Federer) For almost every unit vector n the projection {⟨n,w⟩: w ∈ E} has measure 0. So for a.e. n and a.e. a ∈ ℝ the line {⟨n,w⟩ = a} misses E. In particular every x ∈ E has arbitrarily small parallelograms D ∋ x with ∂D∩E = ∅.
**(d)** The law. G = −u − z̄C′ is holomorphic in X and −∫_b Ge^{tC}dz = γ(t)∫_b e^{tC}dz for all closed b ⊂ X, t ∈ ℂ (Section 1.1). At t = 0: ∫_b G dz = 0, so G = g′ with g holomorphic and single-valued in X.

## L1. PROVED

*There is c₀ > 0 with ∫_σ|C′||dz| ≥ c₀ for all z ∈ X and all paths σ from z to the circle |w−z| = δ(z)/4.* Suppose not: z_k, σ_k with ∫_{σ_k}|C′||dz| → 0; cut σ_k at its first point on the circle. Let x_k ∈ E be nearest to z_k, r_k = δ(z_k), rescale as in (b), z_k′ = (z_k−x_k)/r_k → z_∞, |z_∞| = 1 = dist(z_∞, supp ν_∞). The integral is invariant under the rescaling. C′_{ν_∞} has finitely many zeros in B(z_∞,1/3), so |C′_{ν_∞}| ≥ m > 0 on a ring ρ₁ ≤ |w−z_∞| ≤ ρ₂ < 1/4. For large k, |C′_{ν_k}| ≥ m/2 there and the rescaled path crosses a ring of width ≥ (ρ₂−ρ₁)/2; so the integral is ≥ m(ρ₂−ρ₁)/4, a contradiction. ∎
*Consequence 1.* Let Q ⊂ X be compact, L > 0. The set Q_L of points that can be joined to Q by a path σ ⊂ X with ∫_σ|C′||dz| ≤ L has compact closure in X: start on σ at y₀ ∈ Q and let y_{j+1} be the first point of σ after y_j with |y_{j+1}−y_j| = δ(y_j)/4. Every step costs ≥ c₀, so there are ≤ L/c₀ steps; in each of them (and in the last incomplete one) δ changes by a factor in [3/4,5/4]. So δ is bounded below and |z| is bounded on Q_L.
*Consequence 2 (lifting).* For z ∈ X and a segment or ray I = {C(z)+e^{iα}x} there is a path ℓ with C(ℓ(x)) = C(z)+e^{iα}x, ℓ(0) = z. Locally this is clear, also at zeros of C′ (C = C(z)+h^m, h conformal). A maximal lift on [0,x*), x* < ∞, has ∫|C′||dz| < ∞, so it stays in a compact set K ⊂ X; its limit points for x → x* form a connected subset of K on which C is constant, i.e. one point, and the lift can be continued. ∎

## L2. PROVED

An ascending line from z is a lift ℓ: [0,∞) → X of the ray C(z)+e^{−iφ}x; then p(ℓ(x)) = p(z)+x. Existence: L1, Consequence 2.
*End.* C(ℓ(x)) → ∞ and C is bounded on compact subsets of X, so ℓ(x) leaves every compact subset of X. The set of limit points of ℓ(x), x → ∞, is a connected compact subset of E∪{∞}, hence one point e(ℓ).
*Limits.* Let ℓ_k be ascending lines from z_k → z ∈ X. For fixed L the arcs ℓ_k([0,L]) lie in one compact set K ⊂ X (Consequence 1). They are equicontinuous: for small ρ > 0 one has ∫_σ|C′||dz| ≥ m(ρ) > 0 for every path σ in X from a point y ∈ K to the circle |w−y| = ρ (same proof as L1, by compactness of K), while ∫|C′||dz| over ℓ_k([x,x′]) is |x−x′|. By Arzelà–Ascoli and a diagonal argument a subsequence converges locally uniformly on [0,∞), and the limit is an ascending line from z. ∎
*Trapping principle (used often).* Let D be a bounded domain with ∂D∩E = ∅, q ∈ D∖E and p(q) > max_{∂D}p. Then every ascending line from q stays in D and has its end in D∩E. (p increases along the line, so it cannot meet ∂D; the end is in the closure of D and in E∪{∞}, and ∂D∩E = ∅.)
*Stability of ends.* If ℓ_k → ℓ as above and e(ℓ) ∈ E, D ∋ e(ℓ) is a small parallelogram with ∂D∩E = ∅, then e(ℓ_k) ∈ D for large k of the subsequence: choose x₁ with ℓ(x₁) ∈ D, p(ℓ(x₁)) > max_{∂D}p; the same holds for ℓ_k(x₁), k large; use the trapping principle.

## L3. PROVED

*sup p = ∞ on D∖E for every bounded Jordan domain D (or parallelogram) with D∩E ≠ ∅ = ∂D∩E.* Suppose p ≤ M on D∖E. Then f = exp(e^{iφ}C) is bounded and holomorphic on D∖E. D∩E is compact of analytic capacity 0, so f extends holomorphically to D, f ≢ 0. E has no isolated points, so there is x ∈ D∩E with f(x) ≠ 0. In a disc B ∋ x with f ≠ 0 on B let h be a holomorphic branch of log f. On the connected set B∖E the continuous function e^{iφ}C − h has values in 2πiℤ, so it is constant and C extends holomorphically to B. As E has zero area and C ∈ L¹_loc, πν = ∂̄C = 0 in B, contradicting x ∈ supp ν. ∎

## L4. PROVED (for fixed φ; ρ and a depend on ν and φ)

Suppose that for every k the statement with ρ = a = k fails for some z_k ∈ X. Rescale about the nearest point x_k ∈ E with r_k = δ(z_k): ν_k → ν_∞ ∈ 𝒦, z_k′ → z_∞, |z_k′| = 1. Let C_k(z) = C(x_k+r_kz) − C(z_k), p_k = Re(e^{iφ}C_k); then p_k(z_k′) = 0 and C_k → C_∞ := C_{ν_∞} − C_{ν_∞}(z_∞) locally uniformly on X_∞, p_k → p_∞.
By (c) there are disjoint parallelograms D₁, D₂ that meet E_∞ = supp ν_∞ with ∂D_i∩E_∞ = ∅. By L3 for ν_∞ there are q_i ∈ D_i∖E_∞ with p_∞(q_i) > max_{∂D_i}p_∞. Let τ ⊂ X_∞ be a curve from q₁ to q₂. For large k: ∂D_i∩E_k = ∅, q_i ∉ E_k, τ∩E_k = ∅, p_k(q_i) > max_{∂D_i}p_k, and p_k ≥ min_τp_∞ − 1 on τ. By the trapping principle for ν_k, the ascending lines of p_k from q_i have ends in D_i; so their ends are different. All this happens in a fixed disc about z_k′, with p_k ≥ −a on τ for a fixed a. Scaling back, the statement holds at z_k with constants independent of k: contradiction for large k. ∎

## Generic directions

Let Z = {C′ = 0} ⊂ X; it is countable. For ζ ∈ Z let m = m(ζ) ≥ 2 be the order of the zero of C − C(ζ) at ζ. φ is called *generic* if
(G1) e^{iφ}(C(ζ)−C(ζ′)) ∉ ℝ ∪ iℝ for all ζ, ζ′ ∈ Z with C(ζ) ≠ C(ζ′) (excludes countably many φ);
(G2) every bounded ascending line ℓ that starts at a point of Z satisfies ∫_1^∞|ℓ′(x)|²x dx < ∞.
Under (G1) an ascending (or descending) line contains at most one point of Z: two of them would have values that differ by a real multiple ≠ 0 of e^{−iφ}. So from ζ ∈ Z there start exactly m(ζ) ascending lines, and from a point z ∉ Z exactly one, or it runs into one ζ ∈ Z and continues in m(ζ) ways. Two points of Z with the same height p have the same value of C.
*(G2) holds for almost every φ.* Fix ζ ∈ Z, w₀ = C(ζ), and N ∈ ℕ. For directions φ with (G1) the m ascending lines from ζ form a map (x,ϑ) ↦ z(x,ϑ), C(z(x,ϑ)) = w₀+xe^{iϑ}, ϑ ∈ [0,2πm) = "angle on the m-fold cover". It is injective for x > 0: if two of these points coincide, x and ϑ mod 2π coincide, and the lift of the segment from w₀+xe^{iϑ} back to w₀ is unique (no point of Z inside), so both lines have the same germ at ζ. On the set of (x,ϑ) whose line lies in B(0,N) the image has area ≤ πN², and the area element is |z′(w)|²x dx dϑ, |∂_xz| = |z′(w)|. By Fubini ∫_0^∞|∂_xz|²x dx < ∞ for almost all these ϑ. Take the union over ζ and N. ∎

## L5. PROVED (the statement is right; here with b = P̃ ∩ {⟨n,z⟩ > a₀})

Fix a generic φ. By (c) there is an open parallelogram P̃ with ∂P̃∩E = ∅ ≠ P̃∩E. Put m_P = max_{∂P̃}p. By L3 there are z_k ∈ P̃∖E with p(z_k) → ∞. Then δ(z_k) → 0 and dist(z_k,∂P̃) stays bounded below (p is bounded on the part of the closure of P̃ away from E). With ρ, a from L4 let z = z_k be such that B(z,ρδ(z)) ⊂ P̃ and p(z) − a > m_P. L4 gives ascending lines ℓ₁, ℓ₂ with ends e₁ ≠ e₂ in P̃∩E, and a curve τ ⊂ P̃∖E between their starting points with p > m_P on τ. By (c) choose a unit vector n and a₀ such that the line {⟨n,w⟩ = a₀} misses E and ⟨n,e₂⟩ < a₀ < ⟨n,e₁⟩ (interchange e₁, e₂ if necessary). Let b = P̃∩{⟨n,w⟩ > a₀}, an open convex polygon with ∂b∩E = ∅; e₁ ∈ b, e₂ ∉ b. Let ω(e) = 1 for e ∈ E∩b and ω(e) = 0 for the other points of E∪{∞}. Call ζ ∈ Z *mixed* if p(ζ) > m_P and ω is not constant on the ends of the ascending lines from ζ.
*(i) Mixed points lie in P̃, with all ends in P̃.* A line from ζ ∉ P̃ with p(ζ) > m_P never enters P̃, so ω = 0 at all its ends; for ζ ∈ P̃ use the trapping principle.
*(ii) There are only finitely many mixed points.* One of the lines from ζ meets ∂b, at a parameter x ≤ L := max_{∂b}p − m_P. So ζ ∈ (∂b)_L, a set with compact closure in X (L1). The zeros of C′ are isolated in X.
*(iii) The function ω̃.* Let μ ≥ m_P, Y = {z ∈ X: p(z) > μ}, and let V ⊂ Y be the set of points from which some ascending line passes through a mixed point. For z ∈ Y∖V let ω̃(z) = ω(e(ℓ)) for an ascending line ℓ from z. *This does not depend on ℓ:* two different ascending lines from z separate at a point ζ ∈ Z on both of them (possibly z itself), p(ζ) ≥ p(z) > m_P, and after ζ they meet no further point of Z (G1); ζ is not mixed, so ω is the same at all ends. *ω̃ is locally constant on Y∖V, if V is closed in Y:* let z_k → z in Y∖V. If z ∉ P̃, then z is not in the closure of P̃ (p > m_P), and ω̃ = 0 near z by the argument of (i). If z ∈ P̃, suppose ω̃(z_k) ≠ ω̃(z) for infinitely many k. By L2 a subsequence of ascending lines from z_k converges to an ascending line ℓ from z, e(ℓ) ∈ P̃∩E; since ∂b∩E = ∅, the stability of ends (with D ⊂ b or D∩b = ∅) gives ω̃(z_k) = ω(e(ℓ)) = ω̃(z) for large k, a contradiction.
*(iv) Mixed points exist.* If there were none, then V = ∅ for μ = m_P, and ω̃ would be constant on the connected set ℓ₁∪τ∪ℓ₂ ⊂ {p > m_P}. But ω̃ = ω(e₁) = 1 on ℓ₁ and ω̃ = ω(e₂) = 0 on ℓ₂.
So M₀ := max{p(ζ): ζ mixed} exists and M₀ > m_P. Let ζ₁,…,ζ_J be the mixed points with p = M₀. By (G1) C(ζ_j) = w₀ for all j. ∎

**Notation.** m_j = m(ζ_j). Let h_j be a conformal map near ζ_j with h_j(ζ_j) = 0, e^{iφ}(C − w₀) = h_j^{m_j}. The ascending lines from ζ_j are ℓ_j^i, h_j(ℓ_j^i(x)) = e^{2πi·i/m_j}x^{1/m_j} (small x), i ∈ ℤ/m_j, in counterclockwise order; e_j^i = e(ℓ_j^i) ∈ P̃∩E. The descending line v_j^i (lift of w₀ − e^{−iφ}x) with h_j(v_j^i(x)) = e^{2πi(i+1/2)/m_j}x^{1/m_j} lies between ℓ_j^i and ℓ_j^{i+1}. Put n_j^i = ω(e_j^{i+1}) − ω(e_j^i) ∈ {−1,0,1}. For every j, Σ_i n_j^i = 0, and not all n_j^i are 0.

## L6. PROVED (with ε = c)

Choose c > 0 such that M₀−c > m_P, no mixed point has its height in [M₀−c, M₀), and M₀−c is not the height of a point of Z. Take μ = M₀−c in (iii): Y = {p > M₀−c}. If an ascending line from y ∈ Y passes through a mixed point ζ, then p(ζ) ≥ p(y) > M₀−c, so ζ = ζ_j for some j and y lies on a descending line from ζ_j. So V = ∪_{j,i} v_j^i([0,c)), a finite union of analytic arcs, closed in Y (by (G1) the descending lines from ζ_j are unique lifts and avoid Z∖{ζ_j}). Hence ω̃ is defined and locally constant on Y∖V.
*Jump of ω̃ across v_j^i.* Let y₀ = v_j^i(x₀), 0 < x₀ < c. If y → y₀ from the left side of v_j^i (oriented away from ζ_j), the ascending lines from y converge (L2, along subsequences) to an ascending line from y₀, i.e. to v_j^i traversed back to ζ_j and then some ℓ_j^k. In the coordinate H = h_j^{m_j} = e^{iφ}(C−w₀) the line from y is H(y)+x; near ζ_j its argument increases from slightly more than π to 2π on the sheet between ℓ_j^i (argument 0) and ℓ_j^{i+1} (argument 2π), so k = i+1. From the right side k = i. By the stability of ends ω̃ has the left limit ω(e_j^{i+1}) and the right limit ω(e_j^i); the jump (left minus right) is n_j^i.
*Compact support.* Let θ = 1_b − ω̃ on Y∖V, θ = 0 off Y. If θ(y) ≠ 0, an ascending line from y joins b to its complement, so it meets ∂b at a parameter ≤ L′ = max_{∂b}p − M₀ + c. So θ vanishes off a compact set K ⊂ X (L1).
*Stokes.* In a neighbourhood of K the level set ∂Y = {p = M₀−c} is a finite union of analytic arcs (no critical points), and so are V and ∂b. θ is constant on the faces of this finite graph. Let η be a holomorphic 1-form on X. As dη = 0, Stokes on every face gives Σ∫(θ_left − θ_right)η = 0, i.e. with ∂b positively oriented, v_j^i oriented away from ζ_j, ∂Y with Y on the left,
  ∫_{∂b∩Y}η − Σ_{j,i} n_j^i∫_{v_j^i([0,c])}η + ∫_{∂Y∩K}θη = 0.
Let F be holomorphic on X, η = e^{tC}dF, t = re^{iφ}. Then |e^{tC}| = e^{rp} ≤ e^{(M₀−c)r} on ∂b∖Y and on ∂Y, and tC(v_j^i(x)) = tw₀ − rx. Therefore
  (6) ∫_{∂b} e^{tC}dF = e^{tw₀}∫_0^c e^{−rx} d(Σ_{j,i} n_j^i F(v_j^i(x))) + O_F(e^{(M₀−c)r}), r > 0. ∎

## L7. PROVED

Put R_↑(x) = Σ n_j^iℓ_j^i(x) (x ≥ 0), R_↓(x) = Σ n_j^iv_j^i(x) (0 ≤ x ≤ c). R_↑(0) = R_↓(0) = Σ_jζ_jΣ_in_j^i = 0. As x → ∞, R_↑(x) → S := Σ n_j^ie_j^i ∈ ℂ. With a_j^i = ⟨n,e_j^i⟩ − a₀ we have ω(e_j^i) = 1 iff a_j^i > 0 (all ends lie in P̃, a_j^i ≠ 0), and ⟨n,S⟩ = Σ_{j,i}(ω(e_j^{i+1})−ω(e_j^i))a_j^i. A non-zero term has either ω(e_j^i) = 0, ω(e_j^{i+1}) = 1 and equals a_j^i < 0, or ω(e_j^i) = 1, ω(e_j^{i+1}) = 0 and equals −a_j^i < 0. Since every ζ_j is mixed, ⟨n,S⟩ < 0. So S ≠ 0 and R_↑ ≢ 0: *saddle points on the same level cannot cancel each other.*
R_↑ is real-analytic on (0,∞) (no points of Z), so R_↑ ≢ 0 near 0. Near 0 both functions are convergent series in x^{1/N₀}, N₀ = lcm(m_j), and R_↓ is obtained from R_↑ by x^{1/N₀} → e^{πi/N₀}x^{1/N₀}. So R_↓ ≢ 0: R_↓(x) = αx^κ(1+o(1)), α ≠ 0, κ > 0 rational. ∎

## L8. PROVED

Let φ be generic, t = re^{iφ}. (6) with F = z and Watson's lemma (R_↓′ = ακx^{κ−1}(1+o(1)) near 0): ∫_{∂b}e^{tC}dz = e^{tw₀}(αΓ(κ+1)r^{−κ}(1+o(1)) + O(e^{−cr})), so |∫_{∂b}e^{tC}dz| ≥ c₁r^{−κ}e^{M₀r} for r ≥ r₁. (6) with F = g: |∫_{∂b}Ge^{tC}dz| ≤ C₂e^{M₀r}, because the arcs v_j^i([0,c]) are compact in X. By the law (d), |γ(re^{iφ})| ≤ C₃r^κ for r ≥ r₁, with C₃, κ depending on φ.
Generic φ have full measure; take three of them with gaps < π, and K₀ ≥ their exponents κ. γ has exponential type by (J). In each of the three closed sectors apply Phragmén–Lindelöf (opening < π, order 1) to γ(t)(t−t₁)^{−K₀}, t₁ outside the sector: |γ(t)| ≤ C(1+|t|)^{K₀} in ℂ. So γ is a polynomial. ∎

## L9. PROVED

Let γ(t) = Σ_{l≤q}γ_lt^l, φ generic, and b, ζ_j, … as above. Put 𝒢_↑ = Σn_j^ig(ℓ_j^i), 𝒢_↓ = Σn_j^i(g(v_j^i) − g(ζ_j)), and D = e^{iφ}d/dx = d/dw on the ray w = w₀+e^{−iφ}x (Σ_in_j^i = 0, so 𝒢_↑(0) = 0).
*Step 1:* 𝒢_↓ + Σ_lγ_le^{ilφ}∂_x^lR_↓ = 0 for small x > 0. By (6) and (d),
  ∫_0^c e^{−rx}d𝒢_↓ + γ(re^{iφ})∫_0^c e^{−rx}dR_↓ = O(r^qe^{−cr}).
If f = Σ_{α>0}f_αx^α (α ∈ N₀^{−1}ℤ) is convergent near 0, ∫_0^c e^{−rx}df ∼ Σf_αΓ(α+1)r^{−α}. Write R_↓ = Σρ_αx^α, 𝒢_↓ = Σσ_αx^α, ρ_α = σ_α = 0 for α ≤ 0. The coefficient of r^{−α} is σ_αΓ(α+1)[α>0] + Σ_lγ_le^{ilφ}ρ_{α+l}Γ(α+l+1)[α+l>0] = 0. For α ∉ {−1,−2,…} division by Γ(α+1) gives σ_α + Σ_lγ_le^{ilφ}ρ_{α+l}(α+l)(α+l−1)⋯(α+1) = 0: the coefficient of x^α in the claim. For α ∈ {−1,−2,…} the coefficient of x^α in ∂_x^lR_↓ is 0 automatically (a factor 0 for α+l > 0).
*Step 2:* 𝒢_↑ + γ(−D)R_↑ = 0 for all x > 0. The substitution x^{1/N₀} → e^{−πi/N₀}x^{1/N₀} turns R_↓, 𝒢_↓ into R_↑, 𝒢_↑ and ∂_x^l into (−1)^l∂_x^l (compare coefficients of x^α). This gives the identity near 0; both sides are real-analytic on (0,∞), as the ascending lines avoid Z.
*Step 3:* Dℓ_j^i = 1/C′(ℓ_j^i) and G = −u − z̄C′, so D g(ℓ_j^i) = −u(ℓ_j^i)Dℓ_j^i − conj(ℓ_j^i). Applying D to Step 2:
  (7) conj(R_↑) = −Σ n_j^iu(ℓ_j^i)Dℓ_j^i + Dγ(−D)R_↑, x > 0 (the formula of L9).
*Step 4 (means).* Let χ ∈ C_c^∞((1,2)), ∫χ = 1, χ_T(x) = χ(x/T)/T, T → ∞. ∫conj(R_↑)χ_T dx → conj(S). For l ≥ 0, |∫D^{l+1}R_↑χ_T dx| ≤ sup|R_↑|·∫|χ_T^{(l+1)}|dx = O(T^{−l−1}); R_↑ is bounded because all lines stay in P̃. By (U) and (G2) (the lines are bounded),
  |∫Σn_j^iu(ℓ_j^i)Dℓ_j^iχ_T dx| ≤ (A‖χ‖_∞/T)Σ∫_T^{2T}|∂_xℓ_j^i|dx ≤ (A‖χ‖_∞(log 2)^{1/2}/T)Σ(∫_T^{2T}|∂_xℓ_j^i|²x dx)^{1/2} → 0.
So S = 0, a contradiction to L7. ∎

## Conclusion of level 2

**Theorem Y is PROVED (level 2).** If γ were entire, it would be a polynomial by L8, and L9 contradicts L7. L9 covers every polynomial, also γ = ct and constants. ∎
**Corollary 2 is PROVED:** by (G) γ is meromorphic; it is not entire, so it has a pole and ν is a constant multiple of length on a line (converse: (L)). **Corollary 1 is PROVED:** otherwise (F) gives a blow-up limit with constant densities of all orders and support not in a line, against Corollary 2. A uniformly rectifiable measure has no purely unrectifiable support.

**The points asked for.** *Multiplicities of the zeros of C′:* arbitrary m_j ≥ 2 throughout (m_j ascending and m_j descending lines, series in x^{1/m_j}). *Saddles near E or near infinity:* excluded by L1: a mixed point has an ascending line that meets the fixed compact set ∂b at a bounded |C′|-distance (L5 (ii)); the same argument gives the compact support of θ in L6. Non-mixed critical points may accumulate at E; they are harmless. *Several saddles on the same level:* no cancellation, because every mixed saddle contributes a negative number to ⟨n,S⟩ (L7). This was gap (g1)/(k ≥ 2) of level 1, gap (g2) is L1, gap (g3) is L9.

| key statement | verdict | remark |
|---|---|---|
| L1 | PROVED | also "segments and rays can be lifted" |
| L2 | PROVED | with trapping principle and stability of ends |
| L3 | PROVED | needs analytic capacity 0 of compact purely unrectifiable pieces of E |
| L4 | PROVED | ρ, a may depend on ν and φ; that is enough |
| L5 | PROVED | sign in L7 is for b = P̃∩{⟨n,z⟩ > a₀}; for the other side ⟨n,S⟩ > 0 |
| L6 | PROVED | error term also contains the bound of F on a compact set; ε = c |
| L7 | PROVED | R_↑ (ascending) and R_↓ (descending) are continuations of each other in x^{1/N₀} |
| L8 | PROVED | uses the exponential type from (J) |
| L9 | PROVED | "almost every φ" is condition (G2); the lines are bounded because they stay in P̃ |

**Facts used:** (G) (γ meromorphic), (I)+(L) (E purely unrectifiable), (J) (only: exponential type), (U), the exact law, (F) for Corollary 1. Classical: Besicovitch–Federer projections; purely unrectifiable compact sets of finite length have analytic capacity 0 (Mattila–Melnikov–Verdera for AD-regular sets; David); Phragmén–Lindelöf; Watson's lemma. I did not re-prove (F), (G), (I), (J), (L), (U).

**Numerical check** (`n053_Y_blind_2_code/check_L6.py`): formula (6) with F = z for 15 random configurations of 4–7 point masses, simple saddles: integral over ∂b divided by the leading term n⁰(v⁰−v¹) is 1 + O(1/r) (error ≤ 0.03 at r = 20, ≤ 0.01 at r = 60), so the signs n_j^i are right; ⟨n,S⟩ < 0 in all cases. `check_k2.py`: the identities of Section 3.5.

Level 2 finished: Tue Dec 29 11:04:43 PM PST 2026.
