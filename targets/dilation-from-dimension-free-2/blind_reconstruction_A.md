Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): what the dimension-free dilation inequality gives in a fixed dimension

Statements file: `targets/dilation-from-dimension-free-2/blind_statements_A.md`. A first version (md5 8e763472e08d0b1132e1edf64224da5b) was read at 04:56 PT, Tuesday 22 December 2026, the extended version (md5 2ab261a433b6a37b2eefe928a90882d0) at 05:10 PT. This report covers the extended version. No other file of the folder was opened and no hints were used: **level 1**.
Started 04:56 PT; first version 05:24 PT; final version 05:30 PT.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (a), (b) | **VALID** | Section 4.5 |
| Theorem 2, items 1–5 | **VALID** | Section 2 |
| Theorem 2, item 6 | **VALID** | Section 3 |
| Theorem 2, item 7 | **VALID** | Section 4 |
| Proposition 3, and "A ↦ A_δ has (E)" | **VALID** | Section 5 |
| Corollary 5 | **VALID** | Section 6 |
| Proposition 6 | **VALID**, if "as in Proposition 3" includes the inequality \|A\| ≥ \|A^♭\|^δ\|K\|^{1−δ}. Without it the statement is false (A^♭ = A). | Section 7 |
| Remarks in Section 3 of the statements | **VALID** | Section 8 |

*Known theorems used.* (LC) only in Theorem 2, item 1, and in Corollary 5; (SD) only in Corollary 5. (FG) is not used at all. The following textbook facts are used:
(P1) the image of a log-concave probability measure under an affine map is log-concave (Prékopa's theorem; Saumard–Wellner, *Log-concavity and strong log-concavity: a review*, Statistics Surveys 8 (2014), Theorem 3.3); (P2) if log-concave probability measures on ℝⁿ converge in distribution to a probability measure, then the limit is log-concave (ibid., Proposition 3.6, where the proof is quoted from Dharmadhikari–Joag-Dev, Theorem 2.10); (P3) analytic sets in Polish spaces are universally measurable; (P4) Lebesgue's density theorem. The normalized restriction of a log-concave measure to a convex set of positive measure is log-concave by definition.

## 1. Notation

"Measure" without "probability" means a finite measure. For g ≥ 0, p > 0 let
 h(g,p) = (g+p) − (g+p)^{1−δ}p^δ.
(h1) h(cg,cp) = c·h(g,p) for c > 0. (h2) For fixed p, h(·,p) is ≥ 0, convex (its second derivative is δ(1−δ)(g+p)^{−1−δ}p^δ), and h(0,p) = 0. So it is nondecreasing and superadditive: Σ_ih(g_i,p) ≤ h(Σ_ig_i,p) for finite and, by continuity, for countable families with finite sum.
If μ ≠ 0 is a multiple of a log-concave probability measure on [y,z] and μ([x,z]) > 0, then the condition in the definition of A^♯, multiplied by μ([y,z]), says
 μ(B∩[y,x)) ≤ h(μ([y,x)), μ([x,z])).  (1.1)

## 2. Theorem 2, items 1–5

**Item 1.** A^♯ ⊂ A by definition. Let x ∈ A_δ, x ∈ [y,z], and let ν be log-concave on [y,z]. If x = y, then [y,x) = ∅ and the condition is trivial. Let x ≠ y, let ℓ be the line through y and x, and identify the open interval K' = K∩ℓ with an interval in ℝ such that y < x ≤ z. Put A'' = (A∩K'∩(−∞,x))∪(K'∩[x,∞)). *Then K'∩[x,∞) ⊂ (A'')_δ, computed in K'.* Indeed, let x' ≥ x and x' ∈ [a,b] ⊂ K'. If a ≥ x, then [a,b] ⊂ A''. If a < x, then [a,x] is a segment in K that contains x ∈ A_δ, so mes(A''∩[a,b]) ≥ (1−δ)(x−a)+(b−x) ≥ (1−δ)(b−a). By (LC) in dimension one, ν(A'') ≥ ν([x,z])^δ. Since ν(A'') = 1−ν(B∩[y,x)), this is the condition for x.
**Item 2.** φ maps segments in K onto segments in φ(K), and log-concave measures on them to log-concave measures, bijectively. So the conditions for x and φ(x) are the same.
**Item 3.** K∖A' ⊂ K∖A, so the left side of the condition does not increase; and x ∈ A ⊂ A'.
**Item 4.** Segments in K' are segments in K, and K'∖(A∩K') = B∩K'. So for x ∈ A^♯∩K' the conditions in K' are among those in K.
**Item 5.** Let x̃ ∈ K̃, x = Px̃ ∈ A^♯, x̃ ∈ [ỹ,z̃] ⊂ K̃, and let ν̃ be log-concave on [ỹ,z̃]. Then x̃ ∈ K̃∩P^{−1}(A), and B̃ := K̃∖P^{−1}(A) = K̃∩P^{−1}(B). If Pỹ = Pz̃, then P = x ∈ A on [ỹ,z̃], so B̃∩[ỹ,x̃) = ∅ and the condition is trivial. Otherwise P is injective on [ỹ,z̃]. The image ν of ν̃ is log-concave on [Pỹ,Pz̃], ν̃(B̃∩[ỹ,x̃)) = ν(B∩[Pỹ,x)) and ν̃([x̃,z̃]) = ν([x,Pz̃]). So the condition for x gives the one for x̃. ∎

## 3. Theorem 2, item 6

**3.1 Measurability.** Let 𝒫 be the Polish space of the Borel probability measures on ℝⁿ with the weak topology, and 𝓛 ⊂ 𝒫 the set of the log-concave ones; it is closed by (P2). For a Borel set S ⊂ ℝ^{2n}×ℝⁿ the function (a,ν) ↦ ν({w : (a,w) ∈ S}) is Borel (monotone class argument). So the set of all (x,y,z,ν) ∈ K³×𝓛 with x ∈ A, x ∈ [y,z], ν([y,z]) = 1 and ν(B∩[y,x))+ν([x,z])^δ > 1 is Borel. Its projection to the first coordinate is A∖A^♯. By (P3) this set, and so A^♯, is universally measurable.

**3.2 Segments.** *Let λ be a log-concave probability measure on a segment I = [a,b] ⊂ K. Then λ(A) ≥ λ(A^♯)^δ.* If λ is a point mass, this follows from A^♯ ⊂ A. Otherwise λ has a density on I and no atoms. By inner regularity it is enough to show λ(B) ≤ 1−θ^δ for every compact D_0 ⊂ A^♯∩I with θ = λ(D_0) > 0. Order I from a to b.
(3.1) *If x ∈ D_0, y ∈ [a,x] and 0 < p ≤ λ([x,b]), then λ(B∩[y,x)) ≤ h(λ([y,x)),p).* Choose z ∈ [x,b] with λ([x,z]) = p and use (1.1) for the restriction of λ to [y,z]. In the same way, if y ∈ [x,b] and 0 < p ≤ λ([a,x]), then λ(B∩(x,y]) ≤ h(λ((x,y]),p); here the definition of A^♯ is used with y on the other side of x. (The definition allows this: it speaks of all y, z ∈ K with x ∈ [y,z].)
The set I∖D_0 is a disjoint union of at most countably many intervals ("gaps"): [a,min D_0), (max D_0,b], and intervals (l,r) with l, r ∈ D_0. *For every gap J, λ(B∩J) ≤ h(λ(J),θ).*
– J = [a,min D_0): use (3.1) with x = min D_0, y = a, p = θ ≤ λ([x,b]). The last gap is treated in the same way.
– J = (l,r), θ_− = λ(D_0∩[a,l]), θ_+ = λ(D_0∩[r,b]), θ_−+θ_+ = θ. If θ_− = 0, use (3.1) with x = r, y → l, p = θ. If θ_+ = 0, use the mirror image. If both are positive, choose s ∈ [l,r] with λ((l,s]) = (θ_−/θ)λ(J), so λ((s,r)) = (θ_+/θ)λ(J). By (3.1) at the points l and r, with p = θ_− ≤ λ([a,l]) and p = θ_+ ≤ λ([r,b]), and by (h1),
 λ(B∩J) ≤ h((θ_−/θ)λ(J),θ_−)+h((θ_+/θ)λ(J),θ_+) = (θ_−/θ+θ_+/θ)h(λ(J),θ) = h(λ(J),θ).
Since B∩D_0 = ∅ and the gaps have total measure 1−θ, (h2) gives λ(B) ≤ Σ_Jh(λ(J),θ) ≤ h(1−θ,θ) = 1−θ^δ. ∎

**3.3 The general case.** Let ν be log-concave on K. If ν is a point mass, the claim is trivial. Otherwise ν has a density on an affine subspace E. Points of A^♯∩E satisfy the defining condition for the set A∩E in the relatively open convex set K∩E, so we may assume E = ℝⁿ. Suppose ν(B) > 1−ν(A^♯)^δ; then ν(A^♯) > 0. Let f be the density of ν and U the interior of {f > 0}∩K; U is convex and open, ν(U) = 1, and f is continuous and positive on U. By inner regularity there are a compact convex set C_0 ⊂ U with interior points and disjoint compact sets D_0 ⊂ A^♯∩C_0, B_0 ⊂ B∩C_0 such that, with ν_C := ν(·∩C)/ν(C),
 θ := ν_{C_0}(D_0) > 0 and β := ν_{C_0}(B_0) > 1−θ^δ.
If n = 1, this contradicts 3.2 for λ = ν_{C_0}. Let n ≥ 2. We construct compact convex sets C_0 ⊃ C_1 ⊃ … with interior points and
 ν_{C_j}(D_0) = θ, ν_{C_j}(B_0) ≥ β.  (3.2)
Let Π_0, Π_1, … be an enumeration of the affine subspaces {x_i = s, x_k = s'} with i < k and s, s' rational. If Π_j does not meet the interior of C_j, put C_{j+1} = C_j. Otherwise, let Π_j = {x_i = s, x_k = s'} and H_φ = {(x_i−s)cos φ+(x_k−s')sin φ ≥ 0}. The function ψ(φ) = ν(D_0∩C_j∩H_φ)−θν(C_j∩H_φ) is continuous, because hyperplanes have ν-measure 0, and ψ(φ)+ψ(φ+π) = 0 by (3.2). So ψ(φ) = 0 for some φ. The bounding hyperplane contains an interior point of C_j, so both sets C_j∩H_φ and C_j∩H_{φ+π} have interior points and positive measure. In both of them D_0 has the relative measure θ, and in at least one of them B_0 has relative measure ≥ β. This one is C_{j+1}.
*C_∞ := ⋂C_j has dimension ≤ 1.* Otherwise C_∞ contains a two-dimensional disc Q, and for some i < k the projection x ↦ (x_i,x_k) is injective on the plane of Q. So the image of the relative interior of Q is open in ℝ² and contains a rational point (s,s'), the image of a relative interior point p of Q. Let Π_j be the corresponding subspace. The image of the interior of C_j is the interior of the image of C_j, so it contains (s,s'), and Π_j meets the interior of C_j. Hence Q ⊂ C_{j+1} ⊂ H_φ for the φ chosen in step j. The affine function (x_i−s)cos φ+(x_k−s')sin φ is ≥ 0 on Q and 0 at the relative interior point p, so it vanishes on Q. This contradicts the injectivity.
Let λ be a weak limit of a subsequence of ν_{C_j}. It is log-concave by (P2) and carried by C_∞ ⊂ K, a point or a segment. As D_0 and B_0 are compact, λ(D_0) ≥ θ and λ(B_0) ≥ β. So λ(B) ≥ β > 1−θ^δ ≥ 1−λ(A^♯)^δ, which contradicts 3.2 (for a point mass: a point cannot lie in D_0 and in B_0). ∎

## 4. Theorem 2, item 7, and Theorem 1

The main work is in dimension one, for K = (0,1) and D = (0,u).

### 4.1 Two lemmas on distribution functions

Let ν be a measure on (0,1) with a log-concave density f, and N(ℓ) = ν((0,ℓ)) for 0 ≤ ℓ ≤ 1.

**Lemma 4.1.** N((1−δ)a+δb) ≥ N(a)^{1−δ}N(b)^δ for a, b ∈ (0,1].
*Proof.* Let 0 < ℓ < ℓ' < 1, 0 < s < ℓ. The numbers ℓ and s+ℓ'−ℓ lie between s and ℓ' and have the same sum, so f(ℓ)f(s+ℓ'−ℓ) ≥ f(s)f(ℓ'). Integration over s ∈ (0,ℓ) gives f(ℓ)N(ℓ') ≥ f(ℓ')N(ℓ). So f/N is nonincreasing where N > 0, that is, log N is concave there, and by continuity of N up to ℓ = 1. If N(a) = 0 or N(b) = 0, the claim is trivial. ∎

**Lemma 4.2.** Let 0 < y < v < x ≤ 1 and τ = y(x−v)/(v(x−y)) ∈ (0,1). If N(v) > 0, then
 τN(x)+(1−τ)N(y) ≥ N(x)N(y)/N(v).
For ν = Lebesgue measure there is equality.
*Proof.* We have τ/y+(1−τ)/x = 1/v; multiplication by xy gives the equality for N(ℓ) = ℓ. In general put a = N(y), b = N(v)−N(y). If a = 0, the right side is 0. If a > 0 = b, then f = 0 almost everywhere on (y,v), hence also on (v,1), and N(x) = N(y) = N(v); there is equality. Let a, b > 0. After division by N(x)N(y) the claim is
 τ/N(y)+(1−τ)/N(x) ≥ 1/N(v).  (4.1)
*Log-affine densities.* Let e(t) = Ce^{−σt}. Then 1/N_e(ℓ) = σ/(C(1−e^{−σℓ})) = C^{−1}ρk(σ/ρ) with ρ = 1/ℓ and k(s) = s/(1−e^{−s}) (k(0) = 1). The function k(s) = s/2+(s/2)coth(s/2) is convex, because (t·coth t)'' = 2(t cosh t−sinh t)/sinh³t ≥ 0. Hence ρ ↦ ρk(σ/ρ) is convex on (0,∞) (its second derivative is σ²ρ^{−3}k''(σ/ρ)), and (4.1) for e is Jensen's inequality.
*General case.* Choose e(t) = Ce^{−σt} with ∫_0^ye = a and ∫_y^ve = b; this is possible, because ∫_0^ye^{−σt}dt/∫_y^ve^{−σt}dt takes every positive value. *Then f ≤ e on (v,1).* Suppose f(t_0) > e(t_0) for some t_0 > v. Since f−e has integral 0 over (0,y) and over (y,v), there is t_2 ∈ (0,y) with f(t_2) ≥ e(t_2). The function log(f/e) is concave, ≥ 0 at t_2 and > 0 at t_0, so it is > 0 on (t_2,t_0) ⊃ (y,v), and ∫_y^v(f−e) > 0, a contradiction. So N(y) = N_e(y), N(v) = N_e(v), N(x) ≤ N_e(x). The left side of (4.1) is nonincreasing in N(x), so (4.1) for e implies (4.1) for f. ∎

### 4.2 The weights

Let u' ∈ (0,1), m ≥ 1, r = u'^{1/m}, v_i = r^i (0 ≤ i ≤ m), and q_i = (1−δ)v_{i−1}+δv_i (1 ≤ i ≤ m). So v_i < q_i < v_{i−1}. Define weights π^{(j)} = (π^{(j)}_1,…,π^{(j)}_j) ≥ 0 with sum 1 by π^{(1)} = (1) and
 π^{(j+1)}_i = τ_iπ^{(j)}_i (i ≤ j), π^{(j+1)}_{j+1} = Σ_{i≤j}(1−τ_i)π^{(j)}_i, τ_i = q_{j+1}(q_i−v_j)/(v_j(q_i−q_{j+1})).
Since q_{j+1} < v_j ≤ v_i < q_i for i ≤ j, 0 < τ_i < 1.

**Lemma 4.3.** For every measure ν on (0,1) with log-concave density and 1 ≤ j ≤ m, Σ_{i≤j}π^{(j)}_iN(q_i) ≥ N(1)^{1−δ}N(v_j)^δ. Moreover Σ_{i≤j}π^{(j)}_iq_i = (1−δ+δr)^j.
*Proof.* j = 1: this is Lemma 4.1 with a = v_0 = 1, b = v_1, and q_1 = 1−δ+δr. Step from j to j+1: if N(v_j) = 0, then N(v_{j+1}) = 0 and the claim is trivial. Otherwise, by Lemma 4.2 with x = q_i, v = v_j, y = q_{j+1},
 Σ_{i≤j+1}π^{(j+1)}_iN(q_i) = Σ_{i≤j}π^{(j)}_i(τ_iN(q_i)+(1−τ_i)N(q_{j+1})) ≥ (Σ_{i≤j}π^{(j)}_iN(q_i))·N(q_{j+1})/N(v_j) ≥ N(1)^{1−δ}N(v_j)^δ·N(v_j)^{1−δ}N(v_{j+1})^δ/N(v_j) = N(1)^{1−δ}N(v_{j+1})^δ,
where Lemma 4.1 was used for q_{j+1}. For N(ℓ) = ℓ there is equality in Lemma 4.2, and q_{j+1}/v_j = 1−δ+δr. ∎

Put π_i = π^{(m)}_i and α(t) = Σ_{i: q_i>t}π_i for t ∈ (0,1). Then ∫α dν = Σ_iπ_iN(q_i), so
 ∫α dν ≥ ν((0,1))^{1−δ}ν((0,u'))^δ for all such ν, and ∫_0^1α(t)dt = (1−δ+δu'^{1/m})^m.  (4.2)
α = 1 on (0,q_m), and q_m > u'; α = α_i := π_1+…+π_i on (q_{i+1},q_i), 1 ≤ i < m; α = 0 on (q_1,1). On (0,q_1) we have α ≥ c := π_1 > 0.
(The second number in (4.2) is the bound of (SD) in dimension m for the ratio u', and it tends to u'^δ as m → ∞. Heuristically, α is a one-dimensional trace of the extremal sets in dimension m.)

### 4.3 The set A

Let 0 < u < u' < 1, m and α as in 4.2, and ℓ > 0. Divide each interval (q_{i+1},q_i), 1 ≤ i < m, into equal *cells* Q = (a,a+|Q|) of length ≤ ℓ, and put A_Q = (a,a+α_i|Q|). Let A be the union of (0,q_m] and all A_Q. Then |A| = ∫_0^1α = (1−δ+δu'^{1/m})^m.

**Lemma 4.4.** If ℓ is small enough (depending on δ, u, u', m), then for every measure ν on (0,1) with log-concave density
 ν((0,u'))^δν(A) ≥ ν((0,u))^δ∫α dν.  (4.3)
*Proof.* Let f be the upper semicontinuous version of the density. We may assume ν((0,u)) > 0.
*First case: f is nonincreasing on (q_m,q_1).* Then ν(A_Q) ≥ α_iν(Q) for every cell, because A_Q is the left part of Q. So ν(A) ≥ ∫α dν, and (4.3) holds.
*Second case: f is not nonincreasing on (q_m,q_1).* Let M = f(t_*) be the maximum of f on [q_m,q_1]. Since log f is concave, t_* > q_m and f is nondecreasing on (0,t_*]. Put d = (u'−u)/4 and s_0 = u+2d, so s_0+2d = u' < q_m < t_*. Since f is positive at some point of (0,u) and at t_*, f(s_0) > 0. Let R = M/f(s_0) ≥ 1.
(i) *The loss.* ∫α dν−ν(A) ≤ Σ_Qα_Q|Q|(sup_Qf−inf_Qf) ≤ ℓ·(total variation of f on [q_m,q_1]) ≤ 2ℓM, because f is first nondecreasing and then nonincreasing, with values in [0,M].
(ii) *ν(A) from below.* Let λ_0 = 2δd² (≤ d). For t ∈ [t_*−λ_0,t_*] ⊂ [s_0,q_1] the concavity of log f on [s_0,t_*] and t_*−s_0 ≥ 2d give f(t) ≥ MR^{−(t_*−t)/(t_*−s_0)} ≥ MR^{−λ_0/(2d)} = MR^{−δd}. Up to at most two pieces of cells, [t_*−λ_0,t_*] consists of whole cells and of a part of (0,q_m]; so A contains at least a set of measure c(λ_0−2ℓ) of it. Hence ν(A) ≥ c(λ_0−2ℓ)MR^{−δd} if 2ℓ < λ_0.
(iii) *The gain.* By concavity of log f, its difference quotient on [u,u+d] is at least the one on [s_0,t_*], which is log R/(t_*−s_0) ≥ log R. So f(u+d) ≥ R^df(u), and f(u) > 0. As f is nondecreasing on (0,t_*], ν((0,u)) ≤ uf(u) and ν((u,u')) ≥ ∫_{u+d}^{u+2d}f ≥ d·f(u+d). So ν((0,u'))/ν((0,u)) ≥ 1+(d/u)R^d.
Put z = R^d ≥ 1. By (i) and (ii), ∫α dν ≤ (1+κ_ℓz^δ)ν(A) with κ_ℓ = 2ℓ/(c(λ_0−2ℓ)) → 0 as ℓ → 0. The function ((1+(d/u)z)^δ−1)z^{−δ} is continuous and positive on [1,∞) and tends to (d/u)^δ; let κ_0 > 0 be its infimum. If κ_ℓ ≤ κ_0, then by (iii)
 (ν((0,u'))/ν((0,u)))^δν(A) ≥ (1+(d/u)z)^δν(A) ≥ (1+κ_0z^δ)ν(A) ≥ ∫α dν. ∎

### 4.4 Dimension one

**Proposition 4.5.** For u ∈ (0,1) and ε > 0 there is a Borel set A with (0,u) ⊂ A ⊂ (0,1), |A| ≤ u^δ+ε and
 ν(A) ≥ ν((0,u))^δ for every log-concave probability measure ν on (0,1).  (4.4)
Moreover (0,u) ⊂ A^♯, computed in K = (0,1).
*Proof.* Choose u' ∈ (u,1) with u'^δ ≤ u^δ+ε/2, then m with (1−δ+δu'^{1/m})^m ≤ u'^δ+ε/2 (the left side tends to u'^δ as m → ∞), and then ℓ as in Lemma 4.4. If ν is a point mass, (4.4) is trivial. If ν has a density and ν((0,u)) > 0, then (4.3) and (4.2) give ν(A) ≥ ν((0,u))^δν((0,u'))^{−δ}∫α dν ≥ ν((0,u))^δ.
Let x ∈ (0,u), x ∈ [y,z] ⊂ (0,1), and ν log-concave on [y,z]. If y ≤ x, then [y,x) ⊂ (0,u) ⊂ A, so B∩[y,x) = ∅ and the condition holds. If y > x, then z ≤ x, [x,z] ⊂ (0,u), and by (4.4) ν(B∩[y,x))+ν([x,z])^δ ≤ ν(B)+ν((0,u))^δ ≤ 1. So x ∈ A^♯. ∎

### 4.5 All dimensions

Let P(x) = x_1 on ℝⁿ.
*The cube.* Let A_1 be the set of Proposition 4.5, A = {x ∈ (0,1)ⁿ : x_1 ∈ A_1}, D = {x ∈ (0,1)ⁿ : x_1 ∈ (0,u)}. Then |D| = u and |A| = |A_1| ≤ u^δ+ε. By item 5, D ⊂ A^♯, so |A^♯| ≥ u. If ν is log-concave on (0,1)ⁿ, then its image under P is log-concave on (0,1) by (P1), and (4.4) gives ν(A) ≥ ν(D)^δ. This proves the first part of item 7 and Theorem 1 (a).
*Bounded open convex K ≠ ∅.* P(K) = (a,b) is a bounded interval. Let ω(t) be the (n−1)-dimensional measure of {x ∈ K : x_1 = t} (ω = 1 if n = 1) and ω_max = sup ω < ∞. Let φ be the increasing affine map of (0,1) onto (a,b), and let A_1, u, ε be as in Proposition 4.5, with ω_max(b−a)(u^δ+ε) ≤ η|K|. Put A = K∩P^{−1}(φ(A_1)) and D = K∩P^{−1}(φ((0,u))). D is open and not empty, so |D| > 0. |A| = ∫_{φ(A_1)}ω ≤ ω_max(b−a)|A_1| ≤ η|K|. By items 2 and 5, D ⊂ A^♯. For log-concave ν on K, (4.4) for the image of ν under φ^{−1}∘P gives ν(A) ≥ ν(D)^δ. This proves the second part of item 7 and Theorem 1 (b). ∎

## 5. Proposition 3

*A ↦ A_δ has (E).* Let K = (y,z), x ∈ A_δ, [x,z) ⊂ A, z' > z, A' = A∪[z,z'). Let x' ∈ [x,z') and x' ∈ [a,b] ⊂ (y,z'). If a ≥ x, then [a,b] ⊂ A'. If a < x, then mes(A'∩[a,b]) ≥ mes(A∩[a,x])+(b−x) ≥ (1−δ)(x−a)+(b−x) ≥ (1−δ)(b−a). The mirror image is the same.

*Proof of the proposition.* Let K be a bounded open interval, x ∈ A^♭. It is enough to show mes(A∩[y,x]) ≥ (1−δ)(x−y) for all y ∈ K, y < x, and the mirror image; for a segment [y,z] ∋ x one adds the two inequalities.
Let L = x−y, a = mes(A∩(y,x)), and choose z ∈ K with z > x. By property 4, x ∈ (A∩(y,z))^♭ in (y,z), and by property 3, x ∈ (A_1)^♭ in (y,z) for A_1 = (A∩(y,x))∪[x,z). By (E), for every z' > z the set [x,z') is contained in (A_1∪[z,z'))^♭, computed in (y,z'). The assumed inequality in K = (y,z') gives, with p = z'−x,
 a+p ≥ p^δ(L+p)^{1−δ}, that is, a ≥ p((1+L/p)^{1−δ}−1).
For z' → ∞ the right side tends to (1−δ)L. So a ≥ (1−δ)L. The mirror image follows from the mirror image of (E). ∎

## 6. Corollary 5

*A^♭ ⊂ A_δ for all n, K, A.* Let x ∈ A^♭ and let Δ = [y,z] ⊂ K be a segment with x ∈ Δ, y ≠ z. Let P : ℝ → ℝⁿ be an isometric affine parametrization of the line through y and z, and let I ⊂ ℝ be a bounded open interval with P(I) ⊂ K and Δ ⊂ P(I). By property 5 (with N = 1 and K̃ = I), the point s = P^{−1}(x) lies in (I∩P^{−1}(A))^♭, computed in I. The restriction of the operation to bounded open intervals satisfies all assumptions of Proposition 3. So s ∈ (I∩P^{−1}(A))_δ, and in particular mes(A∩Δ) ≥ (1−δ)mes(Δ). Hence x ∈ A_δ.
*(LC):* ν(A) ≥ ν(A_δ)^δ ≥ ν(A^♭)^δ. *(SD):* if K is bounded and |A^♭| > 0, then |A_δ| ≥ |A^♭| > 0 and |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n} ≥ δ|A^♭|^{1/n}+(1−δ)|K|^{1/n}. ∎

## 7. Proposition 6

Let B = K∖A and let A^♭ ≠ ∅. By Proposition 3, A^♭ ⊂ A_δ, so mes(B∩Δ) ≤ δ mes(Δ) for every segment Δ ⊂ K that contains a point of A^♭. (7.1) By continuity (7.1) holds also for every segment Δ ⊂ K that contains a point of F, the closure of A^♭ in K (enlarge Δ slightly).
– Every component J of the open set K∖F has an endpoint in F, since F ≠ ∅. (7.1) for the segments in the closure of J that contain this endpoint gives |B∩J| ≤ δ|J|. Summation gives |B∖F| ≤ δ|K∖F|.
– By (7.1), B has at no point of F the density 1. So |B∩F| = 0 by (P4).
Hence |K∖A| = |B| ≤ δ|K∖F| ≤ δ|K∖A^♭|. With |K∖A| = |K|−|A| this is |A| ≥ δ|A^♭|+(1−δ)|K|, which is (SD) for n = 1. Neither (LC) nor (SD) was used. ∎

*On the formulation.* The proof uses the inequality |A| ≥ |A^♭|^δ|K|^{1−δ} for all bounded open intervals. If "as in Proposition 3" is read without this inequality, the statement is false: A^♭ := A has the properties 3, 4 and (E), but |K∖A| ≤ δ|K∖A| fails whenever |K∖A| > 0. I propose to write "Let A ↦ A^♭ satisfy all assumptions of Proposition 3, including |A| ≥ |A^♭|^δ|K|^{1−δ}".

## 8. The remarks in Section 3 of the statements

If ν(A) ≥ ν(D)^δ holds for the normalized volume of K, then |A| ≥ |D|^δ|K|^{1−δ}. So |A| ≥ u^δ in Theorem 1 (a), and u^δ cannot be lowered. By the strict inequality between weighted means, δu^{1/n}+(1−δ) > u^{δ/n} for 0 < u < 1, so (SD) with D in place of A_δ would give |A| ≥ (δu^{1/n}+1−δ)ⁿ > u^δ, which is false for small ε in Theorem 1 (a). In Theorem 1 (b) it would give |A| ≥ (1−δ)ⁿ|K|, which is false for small η. So D is not contained in A_δ there.

## 9. Tests (evidence only)

`code_blind_A/check_item6.py` (items 1 and 6, dimension one): 40 random unions A of grid cells, δ ∈ {0.3, 0.5, 0.7}. A^♯ is computed on a grid of 49 points with log-affine measures on grid segments. A_δ ⊂ A^♯ held in all trials, and λ(A) ≥ λ(A^♯)^δ held for all log-affine λ on all grid segments (smallest difference −5·10^{−15}, rounding). In 24 trials the computed A^♯ was larger than A_δ. A first version of this script reported violations; they were caused by cancellation in cumulative sums for negative slopes and disappeared with stable formulas.
`code_blind_A/check_item7.py` (Section 4): the inequality of Lemma 4.2 for random log-concave densities (smallest ratio of the two sides 1.00000003); Lemma 4.3 for nine pairs (δ,u) with m = 12, u' = u+0.05; and ν(A) ≥ ν((0,u))^δ for the set A of Section 4.3 with cells of length 0.002, for log-affine ν on segments with slopes up to 3000 in absolute value and for random log-concave ν. The smallest ratio ν(A)/ν((0,u))^δ over all ν with 10^{−9} < ν((0,u)) < 1−10^{−9} was 1.000000000 (rounded) in all nine cases; it is approached when ν((0,u)) → 1. The measured |A| agrees with (1−δ+δu'^{1/m})^m. (These sets have small m and are not close to optimal.)
A linear program for the smallest ∫α under the conditions for all log-affine measures on the segments (−S,u) gave u^δ up to six digits for δ ∈ {0.2, 0.5, 0.8} and five values of u; this was the starting point of Section 4.

## 10. Literature and disclosures (searched after the proofs were written, 05:26 PT)

The question is from Bobkov–Nazarov, *Sharp dilation-type inequalities with fixed parameter of convexity*, Zap. Nauchn. Sem. POMI 351 (2007), 54–78: (1.3) "becomes (1.1) in the limit as n → ∞. Although it is not clear whether one can go in the opposite direction, …". (1.1) and (1.2) are from Nazarov–Sodin–Volberg, arXiv:math/0108212. Fradelizi (arXiv:0807.0080, Electron. J. Probab. 2009) proves the sharp inequality for s-concave measures independently. I found no paper that answers the question in the opposite direction, and none with statements like Theorems 1 and 2, Proposition 3, Corollary 5 or Proposition 6. So: NEW AS FAR AS I CAN TELL for all of them; the ingredients of Section 3 (bisection, needles) and (P1)–(P4) are standard. I saw the papers in extracts only.
*Disclosures.* In the target folder I opened only the statements file (two versions) and my own files; the existence of my two output names was tested before I wrote. No search result came from a copy of this repository. The numerical exploration for item 7 was started from the first version of the statements, before the extension; the claims about item 7 are the same in both versions.

## 11. Steps to attack hardest

1. Lemma 4.2, general case: the comparison with the log-affine density e that has the same masses on (0,y) and (y,v).
2. Lemma 4.3: the weights do not depend on ν, and the points q_1,…,q_j are all > v_j.
3. Lemma 4.4, second case: the loss (i) is proportional to the maximum M over [q_m,q_1], the lower bound (ii) for ν(A) loses only R^{−δd}, and the gain (iii) is of order R^{δd}. The threshold for ℓ must not depend on ν.
4. Section 3.2, gaps (l,r) with parts of D_0 on both sides: the gap is divided in the ratio θ_− : θ_+.
5. Section 3.3: C_∞ has dimension ≤ 1, although Q could lie on the boundary of C_j.
6. Section 5: property 3 is used after property 4, and the volume inequality is applied in the interval (y,z') with z' → ∞.
