Curated by Paata Ivanisvili

# N104, D3: hostile audit of `n104_D3_audit_version/constructor.md` (md5 819f63e610b14709c93263ee77160b27)

Role: hostile auditor. Started 30 December 2026, 11:25 PT. Finished 11:42 PT. No other audit, panel file or blind reconstruction of this target was opened. Programs: `n104_D3_audit_hostile_code/`.

## 0. Verdicts

| claim | verdict |
|---|---|
| Theorem 1, Corollary 1 (Propositions 1, 1*, 2, Lemmas A, B, C) | **VALID** |
| weak form (D*) | **VALID** (r is fixed before k → ∞, so N ≤ (n+r+1)k) |
| Theorem 2, Corollary 2 | **VALID** |
| Theorem 2' (Appendix, Lemma D) | **VALID WITH FIXES** (one cosmetic line, C2) |
| Theorem 3 (a)–(e) | **VALID**; (S) is false on every cone Γ_ε and for every δ |
| Theorem 4 | **VALID WITH FIXES** (one cosmetic line, C1) |
| Proposition 3 | **VALID** |
| the sentence "(1.1) cannot be left out" | true for the class of homogeneous measures; without meaning for the volume alone; the wording has to be changed (C3, C4) |

No fatal issue. Nothing is used silently in Theorem 1: the only input about μ is (D) for caps and the homogeneity; μ may vanish on a part of the cone.

## 1. Log of the steps

### 1.1 Theorem 1: Propositions 1, 1*, 2 read line by line (11:32 PT)

| step | what I checked | result |
|---|---|---|
| definition of the core | A_δ through all segments Δ ∋ x in K, or only through segments with the end point x: Δ = [x,y]∪[x,y'], add the two inequalities; conversely [x,y] is one of the Δ | equivalent |
| Prop. 1: K | {(x,t): x ∈ U_t} = conv(U_0×{0} ∪ U_1×{1}); radius 1+ct/m affine in t; compact, has interior points, lies in Γ×R^{m+1} because Γ is convex | convex body, correct |
| Prop. 1: core of the cap | heights are affine along a segment. For height t ≤ η < z and t' > z the part above z has the relative length (t'−z)/(t'−t) = 1−(z−t)/(t'−t), increasing in t' and in t (as t' > z); maximum (1−z)/(1−η) = δ_0. For t' ≤ z nothing is outside. Both ends of Δ arbitrary: see first line. Also t ≤ η < z gives x ∈ A | {t ≤ η} ⊂ A_{δ_0}, correct |
| Prop. 1: measure | μ_{m+1}(K∩{t≤τ}) = ω_m∫_0^τS(t)(1+ct/m)^m dt; ω_m cancels because the exponents add up to 1 | correct |
| Prop. 1: limits | order: η, c fixed, m → ∞ (uniform convergence to e^{ct}); then η fixed, c → ∞ (ce^{−cτ}V(τ) → S(τ), S bounded and continuous; cz = δ_0cη+(1−δ_0)c is exact); then η → 0 (continuity of S at 0 and at 1−δ_0). No interchange is needed | correct |
| continuity of S | 1_{U_{t'}} → 1_{U_t} off ∂U_t, ∂U_t is a null set, p ∈ L¹ on the compact set conv(U_0∪U_1) ⊂ Γ | correct, p may vanish |
| all λ | (1−λ)U_s+λU_t = U_{(1−λ)s+λt} needs convexity of U_0, U_1 only; the set of good λ is closed under mixing and closed (continuity of S; cases S = 0 are trivial), contains 0, 1, δ_0, 1−δ_0 | correct |
| Prop. 1*: choice of the interval | component of {f<ℓ}; f = log S may be −∞ inside, f, ℓ equal and finite at the ends | correct |
| Prop. 1*: tilt | g_c(a_c) ≥ 0 gives (ℓ−f)(a_c) ≤ c, so a_c → 0; M = g_c(a) ≤ ca < c = g_c(1) | correct |
| Prop. 1*: N against k | r is fixed first, m = rk, N = kn+rk+1 ≤ (n+r+1)k. So c_N^{1/k} = (c_N^{1/N})^{N/k} → 1 as k → ∞ for this r. Only then r → ∞ | correct; this is where c_N^{1/N} → 1 is used, and N is comparable with k |
| Prop. 1*: core and limit | (1−u)/(1−½) = δ_0; k-th roots tend to max over [a,½], [a,u], [a,1] (all of positive length since a < ½); M ≥ δ'M+(1−δ')c is impossible for δ' < 1 | correct |
| Prop. 2 | μ(U/u) = 1 by homogeneity; (1) with λ = v/(u+v); α ≥ n from balls B(x,r), B(x,2r) at a Lebesgue point | correct |

### 1.2 Theorem 1: Lemmas A, B, C and the end of the proof

| step | what I checked | result |
|---|---|---|
| Lemma A | hyperplanes through a codimension 2 plane E_j; h(θ)+h(θ+π) = total, so some H_j halves ∫(1_C−z)dμ (μ has a density); one half keeps ∫(1_F−c')dμ > 0, hence has positive measure. If dim I ≥ 2, a coordinate projection of I has interior, a rational interior point gives a contradiction | correct; no inequality for μ is used |
| Lemma B, (4) | (3) is applied to K_j∩{s∈J}, K_j∩{s∈J'}, which are convex and have positive measure for large j; closed/open sets on the right sides of the weak limits | correct; (3) for convex bodies is enough |
| Lemma B, atoms, density | 2^{−α}m_0 on arbitrarily many disjoint intervals; G^{1/α} concave, so ν has a density; intervals [u,u+ar], [u',u'+a'r] with a = ψ(u)^{1/(α−1)}; α = 1: ψ constant | correct |
| Lemma C (a) | T(r)^{1/α} concave from αβT ≤ φ*^α; T(0) = 1 | correct (recomputed) |
| Lemma C (b)–(d) | layer cake from an end point in C; gaps away from the mode cost δν(J); gap at the mode: Case 1 with h = ψ(b_0−), J' is a top set; Case 2 only if one end of J_0 is an end of the interval; (6) and monotonicity of Φ_α(r)−δr | correct |
| end of the proof | the restriction of A_δ to sub-bodies is avoided: only compact C ⊂ A_δ, F ⊂ K∖A and \|F∩[x,y]\| ≤ δ\|x−y\| (x ∈ C, y ∈ K) are used, and this passes to every sub-body and to the needle; C∩F = ∅ excludes point masses | correct |
| silent use of Brunn–Minkowski or of (S)? | (1) ⇐ (D) only; (3) ⇐ (1)+homogeneity; Lemma B ⇐ (3). In Lemma C only \|I+I'\| = \|I\|+\|I'\| for intervals. Quoted facts: measurability of projections, regularity, weak compactness, rearrangement | nothing is used silently |

### 1.3 Theorem 2 (Section 6) (11:38 PT)

| step | what I checked | result |
|---|---|---|
| (a) tubes | {(u,Y) : a ≤ u ≤ b, \|Y\| ≤ u} is convex and (u,Y) ↦ w+uv+ρY is affine and injective (v ∉ E); for a = 0 the tube is a cone with the tip w. {u ≤ τ} is a half-space cut, so K_ρ∩{u≤τ} is a body and {u ≤ z} its cap | correct |
| (a) core, limit ρ → 0 | (τ−z)/(τ−η) = δ; W(η) > 0 for η > a, so μ(A_δ) > 0 and (S) may be applied; common factor const·ρ^{n−1} cancels after the power 1/α | correct |
| (a) concavity of h | continuous h with h(δη+(1−δ)τ) ≥ δh(η)+(1−δ)h(τ) for all η < τ and one δ: if a chord lies above h somewhere, take the component of {h < g}; contradiction at z | correct; one δ is enough |
| (b) | W(τ) ~ p(w)τ^n/n, h(τ)/τ nonincreasing ⇒ n ≤ α; α = n: ∂_vp(w) ≤ 0 for all v, also for −v ⇒ p constant; n = 1: p = cx^{α−1}, α ≥ 1. If Γ = R^n then p(0) > 0 forces α = n | correct |
| (c) expansion | recomputed: E = p_2/(2(α−2)p_0)−p_1²/(2(α−1)p_0²); constants of integration are o(τ^{α−2}) since α > n ≥ 2 | correct |
| (c) sign | h/σ−τ is concave with a finite limit κ at ∞, so it is nondecreasing, ≤ κ, so E ≤ 0, i.e. p_0p_2 ≤ ((α−2)/(α−1))p_1² ≤ p_1² | correct |
| (c) all directions | v ∈ Γ and w ∈ R^n are arbitrary (w+uv = u(v+w/u) ∈ Γ for large u) ⇒ (log p)'' ≤ 0 along every line at every point | correct |
| conclusion | p log-concave ⇒ densities of all μ_{k,m} log-concave ⇒ (1.2) on K (normalized restriction) for every δ and A: this is (D), and (D*) with c_N = 1 | correct; (1.2) is quoted correctly |

So for a positive smooth p: (S) for one δ and caps ⇒ p log-concave ⇒ (D) for all δ, A ⇒ (Theorem 1) (S) for all δ, A. Cross-check with the literature: p log-concave and homogeneous of degree α−n ⇒ p^{1/(α−n)} concave ⇒ μ|_K is 1/α-concave (Borell) ⇒ (S) is (1.5) of [BN07] with κ = 1/α. The statements of Theorems 1 and 2 are therefore consistent with known theorems.

### 1.4 Appendix: Lemma D, Theorem 2'

| step | what I checked | result |
|---|---|---|
| (11) | subtracting c(x−α_0)(α_1−x) moves the minimum inside and leaves the quadratic gain c(x−x̂)² | correct |
| (i) | monotone quotient uQ(x_0−1/u)/h(u) from the concavity of h, h' = (uQ)^D/(αh^D); u−U = uU(y−x̂); lower bound of h(U) from (11) with q = Q_0+s/U, qU−s = Q_0U; bound s+O(U^{1−α}), α ≥ 2. The limsup does not depend on U | correct. This step excludes convex kinks: for Q = 1+κ\|x\|, D = 1, x_0 = 1/U one finds 2WW''−W'² ≈ 2κU > 0 after u = U, by hand |
| (ii) | h/σ−τ ≤ s/Q_0 against the term cD∫(Q_0u+s)^{D−1}du/u → ∞ (D ≥ 1) | correct |
| (a), (b) | Lebesgue point with cones of fixed opening; n = 1 on R: h'(0) = 0 if α > 1; α = 1 both monotonicities | correct |
| (c) | sections u(x+w/u+ρB); D = α−1 ≥ 1 because α ≥ n ≥ 2; {P > 0} convex: h' = 0 at one point with h > 0 stops h | correct |
| (d) | gluing of the g_e; points of one ray need α ≥ n; opposite rays do not occur for Γ ≠ R^n; for Γ = R^n continuity on {p̂ > 0} and p̂(0) = limsup | correct |

### 1.5 Theorem 3

| part | what I checked | result |
|---|---|---|
| (S) false for every ε, δ | \|x\|^d is positive and smooth on Γ_ε (0 ∉ Γ_ε); at v, direction w ⟂ v: p_1 = 0, p_2 = d\|v\|^{d−2}\|w\|² > 0, so E > 0; the tubes lie in Γ_ε for large a, however small ε is. Numerically (50 digits): explicit violating caps for ε = 0.3, 0.05, 0.001, d = 0.5, 2, 7, δ = 0.02, 0.5, 0.98 and for tubes of finite width | correct for every ε ∈ (0,π/2), every δ, caps |
| (a) | (cos ε)^d\|x\|^d ≤ x_1^d ≤ \|x\|^d; (1.2) for the density Π(x^{(j)}_1)^d | correct, all dimensions |
| [FG04] | Theorem 2 there: s ∈ [−∞,½], f u.s.c. on a compact convex K, maximum at δ_x with f(x) ≥ 0 or at an s-affine ν on a segment. Used with s = 1/N, N ≥ 2, f = (1_C−z)p, functional ∫(1_F−c')p | quoted and used correctly |
| (8), (9) | angle < 2ε ≤ 0.32, tan(π/4+0.32) = 1.98 < 2, \|I'\| ≤ 10εh | correct |
| Lemma U | min(δ,1−δ) ≤ 2δ(1−δ), θe^{2θ} ≤ 0.123, Taylor coefficients of 1−(1−t)^δ positive | correct |
| Lemma W | recomputed all constants (4θe^{5θ} ≤ 0.66; 8e^θ ≤ 8.9); L' bounded above on J_1 since a > 0; sup over [s,y_1) by continuity | correct |
| (b) | \|s−s_0\| ≥ (h/2)((N−1)/d)^{1/2} on I'; total Lipschitz constant ≤ 0.02+0.04 | correct |
| (c), (d) | (d) uses (c) for r ≥ 1−τ and (a) for r < 1−τ; both examples satisfy the conditions on G | correct, all dimensions |
| (e) | (δy−x')/(x−x') ≤ δy/x ≤ δ; strict convexity of exp | correct |

### 1.6 Theorem 4, Corollary 2, Proposition 3

Theorem 4: (iii) ⟹ (1), (iv) ⟹ (1) use only that Ω is convex; (1) ⟹ (i) with cubes x+[0,r]^n; (v), (vi) recomputed. Correct (see C1 for one missing line). Proposition 3: first part is Theorem 3(b) with M = N; second part recomputed: L'' ≥ d/2 on I, λ ≥ λ_0, ∫_0^4v²e^{−v}dv = 1.52 ≥ 1, 4λ²e^{−λε} ≤ 64ε²log²(1/ε) < d; numerically (log Q)''(τ_1) > 0 and a violated cap for d = 1, 2, 5, ε = 0.1, 0.02, 0.005 at N = ⌈C_dε^{−2}log²(1/ε)⌉. Correct.

### 1.7 Numerical tests (`n104_D3_audit_hostile_code/`)

`check_lemmaC.py`: 10 928 random cases of Lemma C by linear programmes with exact cell masses (α from 1.0001 to 60, δ from 0.01 to 0.99): smallest slack −8·10^{−15} (rounding); 36 equality cases (cones) with error 4·10^{−16}. `check_theorems23.py`: the violations of (S) above; the example of Section 11 (2.302·10^{−4}, confirmed); the bodies of Proposition 1 for |x|²dx in a narrow cone violate (D) for the tested m = 10⁵, 10⁶, 10⁷, 10⁹ (ε = 0.3) and m = 10⁶, 10⁷, 10⁹ (ε = 0.1), and not for m = 1000. So the limits m → ∞, then c → ∞ behave as claimed.

`check_lemmasUWD.py`: Lemmas U and W on 9 755 adversarial gaps (steep, flat and kinked log-densities, δ from 0.02 to 0.98): no violation; largest (ν(F)−δt)/t² = 0.80 (proved: 10). Lemma D: for a convex kink h' increases somewhere, for concave Q it does not.

## 2. The points that decide the validity: own derivations

**2.1 What (1.1) says for caps.** Let K be a convex body, g affine with max_K g = τ, A = {g ≤ z}, η = (z−(1−δ)τ)/δ. Then A_δ = {g ≤ η} *exactly*: "⊃" is the computation in Proposition 1; if g(P) > η, a segment from P to a point with g = τ has the part (τ−z)/(τ−g(P)) > δ outside of A. With V(t) = μ_m(K∩{g ≤ t}) the inequality (1.1) for this cap is V(δη+(1−δ)τ) ≥ V(η)^δV(τ)^{1−δ}. As K may be cut at any height,
   *(D) for caps and one δ_0 ⇔ V is log-concave for all m, all K ⊂ Γ×R^m, all g; (S) for caps and one δ ⇔ V^{1/α} is concave for all K ⊂ Γ (m = 0).*
So for caps the operation A ↦ A_δ is trivial, and both inequalities are statements about volumes of half-space cuts.

**2.2 Proposition 1, second derivation (smooth S).** Let V_c(τ) = ∫_0^τS(t)e^{ct}dt be log-concave for all c > 0. Then (log(Se^{cτ}))' ≤ Se^{cτ}/V_c(τ), i.e. (log S)'+c ≤ Se^{cτ}/V_c. Repeated integration by parts gives V_c = e^{cτ}(S/c−S'/c²+S''/c³+O(c^{−4})) for τ > 0, hence Se^{cτ}/V_c = c+(log S)'−(log S)''/c+O(c^{−2}). The first two terms cancel, and (log S)'' ≤ O(1/c) → 0. So S is log-concave. This confirms Proposition 1 independently of the choice of η and z. It also shows (heuristically) how many dimensions are needed: with finite m the factor (1+ct/m)^m adds about −c²/m to (log S)'', and the lower end of the integral contributes e^{−cτ}. So a defect (log S)'' = κ > 0 is seen only if c²/m < κ and c ≳ log(1/κ), i.e. for m ≳ κ^{−1}log²(1/κ). With κ ~ ε² this is the bound N ~ ε^{−2}log²(1/ε) of Proposition 3, with the logarithm.

**2.3 Theorem 1 as a chain.** (D) for caps ⇒ (2.1, 2.2) multiplicative Brunn–Minkowski inequality (1) for μ and convex bodies ⇒ (homogeneity) (3) ⇒ needles have 1/α-concave weights (Lemma B) ⇒ (S) (Lemma C). The first arrow is the only place where (1.1) enters, the second the only place where the scaling enters; the last two are the known proof of (1.3) [BN07, Fra09], here complete and with (3) for convex bodies as the only input.

## 3. The claim "(1.1) cannot be left out"

*Proved.* For every homogeneous measure μ these are equivalent: (D); (D) for caps and one δ_0; (D*) for caps; (S); (S) for caps and one δ; the multiplicative Brunn–Minkowski inequality (1) for convex bodies in Γ; log-concavity of p. So within this class (D) is necessary for (S). An argument that works for all homogeneous μ and does not use (D), or something equivalent to it, would prove (S) for |x|^ddx on narrow cones, which is false. By Theorem 3 the hypothesis (D) can also not be weakened to a constant c < 1, to an exponent δ' > δ_0, to first order, or to dimensions ≤ M.

*Not proved, and not provable in this form.* For the volume alone (1.1), (1.3) and the Brunn–Minkowski inequality are theorems, so "(1.1) is needed" has no truth value. Concretely: Steps 2–4 stay a complete proof of (1.3) if Proposition 1 is replaced by a quotation of the Brunn–Minkowski inequality. So for the volume (1.1) *can* be left out, at the price of the Brunn–Minkowski inequality. The progress over the earlier derivation on the sheet is this: there (1.1) could be replaced by the definition of A_δ, and Brunn–Minkowski was quoted in addition; here (1.1) is the only inequality that is used, and what it can be replaced by is not a triviality but an inequality equivalent to it in the class above. Also not proved: that a derivation for the volume needs all dimensions (Theorem 3(b) and Proposition 3 are about other measures), or that every derivation has to pass through Brunn–Minkowski.

*What (1.1) contributes.* Only its restriction to caps, that is 2.1: log-concavity of half-space cuts, a classical corollary of the Brunn–Minkowski inequality in which the dilation A ↦ A_δ plays no role. The set A of (1.3) is never put into (1.1); it enters only in Lemma C, through the definition of A_δ. In short: (1.1) contains the Brunn–Minkowski inequality, and that contains (1.3).

No contradiction with Theorem "dual" of the sheet (every bound for all A with C ⊂ A_δ is an average of the definition): that average is found there with the help of the Brunn–Minkowski inequality, which here comes from (1.1).

## 4. Issues, with the complete text of each fix

| no. | place | issue | weight |
|---|---|---|---|
| C1 | Theorem 4, (1) ⟹ (i) | finiteness of liminf p_r not mentioned | cosmetic |
| C2 | Theorem 2', first line | existence of an exactly homogeneous version of p | cosmetic |
| C3 | introduction, text after Theorem 2, Section 12 | "cannot be left out" without the restriction to homogeneous measures | to be fixed (wording of the main claim) |
| C4 | Section 12, item 10.1 | "yes, by homogeneity": the reduction to segments and the role of Brunn–Minkowski are not mentioned; "is needed in unboundedly many dimensions" is proved for the class, not for the volume | to be fixed (wording) |

No fatal issue and no gap was found.

**Fix C1.** Add: "Let p̂ = liminf p_r. If p̂(x) = ∞, then p̂ = ∞ on [x,y) for every y with p̂(y) > 0. The points (x+y)/2 with p̂(y) > 0 form a set of positive measure, which contradicts p ∈ L¹_loc. So p̂ is finite everywhere."
**Fix C2.** Add: "For fixed r we have p(rx) = r^{α−n}p(x) for almost all x. By Fubini, on almost every ray the function r ↦ r^{n−α}p(rx) is almost everywhere equal to a constant c(x). Let p̃(x) = c(x) on these rays and p̃ = 0 on the others. Then p̃ = p a.e. and p̃(rx) = r^{α−n}p̃(x) for all r > 0 and all x."
**Fix C3.** (Section 10, item 2 of the text already says it correctly; the other places should agree with it.) Replace "So the hypothesis cannot be left out: it is equivalent to the conclusion." by: "So for the class of homogeneous measures the hypothesis is necessary as well as sufficient. For the volume alone all these inequalities are theorems, and the statement that (1.1) is needed has no meaning; there (1.1) can be replaced by the Brunn–Minkowski inequality for convex bodies, which the proof derives from (1.1)." The same sentence after Theorem 2, and in Section 12 in place of "and (1.1) cannot be left out".
**Fix C4.** In Section 12: "*Answer:* yes. (1.1), used for caps in all dimensions, contains the Brunn–Minkowski inequality for convex bodies: its multiplicative form comes from (1.1), the additive form by homogeneity. From it (1.3) follows by the usual reduction to segments." In 10.1: "for the class of homogeneous measures (1.1) is needed in unboundedly many dimensions".

## 5. Closing paragraphs

**5.1 Does Theorem 1 with Theorem 2 answer the question as it is asked?** The source says of the way from (1.1) to (1.3) only that "it is not clear whether one can go in the opposit direction", and compares the two inequalities with the Brunn–Minkowski inequality and its log-concave variant. Theorem 1 for the volume is a complete and correct proof of (1.3), for all bodies, all sets and all δ, in which (1.1) is the only inequality that is used; the exponent 1/n comes from homogeneity exactly as for the Brunn–Minkowski inequality. So for the precise restatement on the sheet the answer is *yes*, and the comparison made in the source is literally the mechanism. Three reservations belong to the answer. (i) The change of scale is applied to two auxiliary bodies, not to K, A, A_δ; after it the proof is the known reduction to segments. (ii) (1.1) is used in all dimensions and only for caps. (iii) For the volume alone one can always replace (1.1) by the Brunn–Minkowski inequality; Theorem 2 gives the statement a content by passing to homogeneous measures, where (1.1) in all dimensions is necessary and sufficient. Whether this wider reading is what the authors had in mind cannot be decided from one sentence. Of the "wish" at the end of the sheet the first alternative is fulfilled in the sense of Section 3: here (1.1) is not replaceable by the definition of A_δ (for caps the definition gives nothing), and the exponent comes from a change of scale. A proof without a decomposition into segments is still open.

**5.2 Novelty and credit (short search, 30 December 2026).** [BN07] (introduction and Sections 2, 5, 6 read, the rest searched by key words) and [Fra09] (searched by key words) contain no converse and no characterization. A few web searches found no earlier form of (iii) ⟹ (i) in Theorem 4, of Propositions 1, 1*, 3 or of Theorem 3. Known and to be credited: that the Brunn–Minkowski inequality is the log-concavity of t ↦ |K∩{g = t}| (Prékopa; see the introduction of D. Cordero-Erausquin and B. Klartag, *Interpolations, convexity and geometric inequalities*, arXiv:1109.3652); the passage from the multiplicative to the additive form by homogeneity; log-concave and homogeneous ⇒ p^{1/(α−n)} concave ⇒ μ is 1/α-concave (Borell; Brascamp–Lieb; used for homogeneous weights by Cabré, Ros-Oton and Serra and in [MR14]). With these facts and (1.5) of [BN07] Theorem 1 is a short corollary of (iii) ⟹ (i); the text proves everything directly, which is needed for its purpose. The new points are elementary but, as far as I can see, not in the literature: the tilt by bodies of revolution (Proposition 1), its version with powers and an arbitrary exponent δ' < 1 (Proposition 1*), the converse from tubes at infinity (Theorem 2), and the measures |x|^ddx on narrow cones as counterexamples to weaker hypotheses (Theorem 3).

**5.3 Not checked.** The panel files (not opened, as instructed), [NSV02] itself ((1.2) is quoted as in [BN07]), and the constructor's programs (replaced by my own).
