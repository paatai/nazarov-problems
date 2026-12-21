Curated by Paata Ivanisvili.

# Blind reconstruction A — target `trig-lower-tail` (problem N095(b)), claims Y1–Y4

**Level 1** (hypotheses and claimed conclusions only; no level-2 lemma statements were requested or used).
Started 2026-12-21 06:29 PT.

## Reading record (every file opened)
Repository files:
- `targets/ROLES.md`
- `targets/trig-lower-tail/blind_statements_A.md` (my brief)
- `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (the sheet, read twice; the second time it
  also contained an item (12); items (1)–(12) read for context only — none of them is used in the proofs below)

Directory listings only (names, no file opened): `problems/`, `targets/`, `targets/trig-lower-tail/`,
`targets/nodal-concentration-bf/`, `targets/kostlan-lower-tail/`, `targets/rm-lower-tail/`, `targets/trig-variance/`,
`paper/nodal-concentration-bf/`, and the shared tool-output folder. In that folder I read only my own literature fetches,
in place (nothing copied, moved or deleted), and ran four full-text searches over it for literature strings ("principal
obstacle", "Is it possible to extend the exponential", "1303.3035", and the NS16 sentence quoted in §7); the only lines
displayed were Question 7 of Sodin's notes and one bibliography entry (Gayet–Welschinger, JLMS 90 (2014)). At the end I
ran `git status --short` once (read-only; it lists untracked file names, among them `audit_hostile_A.md` of this target,
which I did not open).
**Not opened:** `targets/trig-lower-tail/constructor_A.md`, `code_A/`, `code_audit_A/`, `AUDIT.md` (they appeared in the
listing), any forbidden folder, any `*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, any git history. I did not open the
verified files behind items (1)–(11) or `targets/trig-variance/` either (allowed, but not needed).

Literature (all copies kept in `/tmp` or the shared tool-output folder, none in the repository):
- Nazarov–Sodin 2016 [NS16], arXiv:1507.02017v1: §1.1 (Theorem 1, (ρ1)–(ρ4)), §1.2–1.5 (Definitions 1–8, Theorems
  2–3, §1.4.1, §1.5.2), §1.6.3, §2.1, Appendix C (C.1–C.2).
- Nazarov–Sodin 2009 [NS09], arXiv:0706.2409 (abstract, Lemma 4.1 and the concentration argument after it).
- Sodin, *Lectures on random nodal portraits* (2016 lecture notes), §4.2–4.3 (Theorem 6, Lemma 15, Question 7).
- Rozenshein, arXiv:1604.00638 (abstract, §1.3, §4–5 headings); Lakshmi Priya, arXiv:2012.10302 (abstract, §1–4
  headings); Rivera–Vanneuville arXiv:1711.05009 and Beliaev–Muirhead–Rivera arXiv:1811.08169 (grep for torus /
  trigonometric / band-limited; BMR20 also Corollaries 1.6 and 2.18); McAuley arXiv:2601.04002 (abstract);
  Gayet–Welschinger arXiv:1303.3035 (abstract); Breiding–Keneshlou–Lerario arXiv:1909.11052 (abstract); Beliaev–Wigman
  arXiv:1606.05766 (abstract); Muirhead–Wigman arXiv:2406.09659 (abstract); Wigman's survey arXiv:2206.10020 (grep);
  Nguyen–Zeitouni arXiv:1912.12051 (abstract); the OpenAlex list of the 164 works citing NS16 (titles). Details in §7.

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| **Y2**, m = 2, both cutoffs | **VALID** — own complete proof | §1–§4 |
| **Y2**, every m ≥ 2, both cutoffs | **VALID** — the same proof (it never uses the value of m) | §1–§4 |
| **Y3** | **VALID** — own complete proof, in the stronger form P{N(f_L) = 0} ≥ e^{−C′L^m}, C′ = C′(m) | §5 |
| **Y1** | **VALID** — ν_Λ > 0 by NS16 Thm 1 + (ρ4) (checked, with an explicit measure); E N(f_L) = (ν_Λ+o(1))V_L by NS16 Thm 3, tameness checked for the ball (and the cube); the lower half is also reproved independently in §4 | §6 |
| **Y4** | **NEW AS FAR AS WE CAN TELL** — with a caveat: the mechanism is the lower-tail half of the Nazarov–Sodin 2009 concentration-of-measure argument | §7 |

**How Y2 is proved (one paragraph).** The ensemble is a standard Gaussian vector ξ ∈ ℝ^D, D = #Λ_L ≍ L^m, pushed
through a linear map that is an isometry onto L²(𝕋^m) up to a constant (Parseval). Tile the rescaled torus by cubes of a
large fixed side T and count, in each cube, the components of Z(f) that sit inside a *stable* sublevel component
{|g| < μ} (gradient nonvanishing there), truncated at M per cube. This truncated stable count Φ(ξ) is lower
semicontinuous and can only lose ≤ M per cube where a perturbation is ≥ μ in sup norm; a perturbation of Euclidean size
t√D has L² mass ≤ t² per unit volume, and band limitation turns this into sup-norm smallness outside ≤ C t² μ^{−2}V_L
cubes. So {N < (ν−ε)V_L} lies outside the t√D-neighbourhood of A = {Φ ≥ (ν−3ε/4)V_L}. The only probabilistic input is
γ_D(A) ≥ p_0 > 0 uniformly in L, which follows from the *mean* alone by a reverse Markov inequality (Φ ≤ M·#cubes), and the
mean comes from NS16 Theorem 1 for the limit field plus convergence in law. Gaussian isoperimetry then gives
γ_D(A_{t√D}^c) ≤ e^{−ct²D}. No decay of correlations, no variance bound and no independence are used.

---

## 1. Setting, notation and elementary facts

Fix m ≥ 1 (the proofs never use m ≥ 2) and B ∈ {[−1,1]^m, closed unit ball}. For L ≥ 1, Λ_L = ℤ^m ∩ LB, D = #Λ_L,
Λ_L^+ as in the brief, so Λ_L ∖ {0} = Λ_L^+ ⊔ (−Λ_L^+) and D = 1 + 2#Λ_L^+.

*Coefficient space.* ℝ^D with coordinates ζ = (ζ_0, (ζ_k, ζ′_k)_{k∈Λ_L^+}) and standard Gaussian measure γ_D. Put
  f[ζ](x) = D^{−1/2}(ζ_0 + Σ_{k∈Λ_L^+} √2(ζ_k cos k·x + ζ′_k sin k·x)),
so f_L = f[ξ], ξ ~ γ_D, and ζ ↦ f[ζ] is linear.

*Rescaling.* 𝕋_L = ℝ^m/2πLℤ^m with Lebesgue measure, vol 𝕋_L = (2πL)^m = V_L; g[ζ](u) = f[ζ](u/L), g_L = g[ξ]. We also view
g[ζ] as a 2πL-periodic function on ℝ^m. Since u ↦ u/L is a homeomorphism 𝕋_L → 𝕋^m mapping Z(g[ζ]) onto Z(f[ζ]),
**N(f[ζ]) = N(g[ζ])** (number of connected components of the zero set in the respective torus).

(F1) *Parseval.* ∫_{𝕋_L}|g[ζ]|² du = V_L|ζ|²/D. (The D functions 1, √2 cos(k·u/L), √2 sin(k·u/L), k ∈ Λ_L^+, are
orthonormal in L²(𝕋_L, du/V_L), since the k ∈ Λ_L^+ are nonzero and k ≠ ±k′ for k ≠ k′.)

(F2) *Band limitation.* g[ζ](u) = Σ_{k∈Λ_L} c_k e^{i(k/L)·u} with k/L ∈ B ⊂ [−1,1]^m, and every ∂^α g[ζ] has the same form.
For fixed x and j, t ↦ f[ζ](x + t e_j) is a real trigonometric polynomial of degree ≤ ⌊L⌋ (because |k_j| ≤ L on LB).

(F3) *Stationarity.* For a ∈ ℝ^m, g[ζ](· + a) = g[R_a ζ], where R_a is the orthogonal map of ℝ^D that fixes ζ_0 and rotates
each pair (ζ_k, ζ′_k) by the angle k·a/L. Since γ_D is rotation invariant, g_L(· + a) has the same law as g_L (as random
elements of C^∞(𝕋_L)). The covariance is E g_L(u)g_L(v) = κ_L(u − v), κ_L(w) = D^{−1}Σ_{k∈Λ_L} e^{i(k/L)·w}.

(F4) *Derivative moments.* E|∂^α g_L(u)|² = D^{−1}Σ_{k∈Λ_L} Π_j (k_j/L)^{2α_j} ≤ 1 for every α and u.

(F5) *Riemann sums.* For φ bounded and Lipschitz on ℝ^m, L^{−m}Σ_{k∈Λ_L} φ(k/L) → ∫_B φ. (Cells P_k = k/L + [−1/(2L), 1/(2L))^m
have volume L^{−m}; replacing φ(k/L) by its cell average costs ≤ Lip(φ)√m/(2L) per unit mass; and the symmetric
difference of ∪_{k∈Λ_L}P_k and B lies in the √m/(2L)-neighbourhood of ∂B, whose volume → 0 for the cube and the ball.)
Hence L^{−m}D → |B| and κ_L(w) → k_Λ(w) = |B|^{−1}∫_B e^{iλ·w}dλ for each w; the same holds for each derivative ∂^ακ_L
(take φ(λ) = (iλ)^α e^{iλ·w}).

(F6) *Dimension.* For L ≥ 1: D ≤ (2L+1)^m ≤ (3L)^m, and D ≥ c_B L^m with c_B = 1 (cube: D = (2⌊L⌋+1)^m) and c_B = m^{−m/2}
(ball: it contains the cube of half-side L/√m, and 2⌊s⌋ + 1 ≥ s for s ≥ 0).

### The limit field and what is used from NS16
F = F_Λ is the centred stationary Gaussian field on ℝ^m with covariance k_Λ. In the convention of NS16 (covariance
∫e^{2πiλ·x}dρ(λ)) its spectral measure ρ is the image of the normalized Lebesgue measure on B under λ ↦ λ/2π:
(ρ1) compact support, (ρ2) no atoms, (ρ3) spt ρ = B/2π has interior points, so it is not in a hyperplane. We use:

- **[NS16, §1.1.1]** under (ρ1), F has a version in C^{2−}(ℝ^m) = ∩_{α<1}C^{1+α}(ℝ^m). We fix such a version.
- **[NS16, Theorem 1]** there is ν = ν_Λ ≥ 0 such that for every bounded open convex S ∋ 0,
  E N_S(R;F)/vol S(R) → ν, where N_S(R;F) is the number of components of Z(F) contained in S(R) = RS.
  We use it only with S = (−1/2, 1/2)^m. (Positivity, (ρ4), is checked in §6; Y2 does not need ν > 0.)

Covariance of the 1-jet: Var F(x) = 1, E F(x)∂_jF(x) = −∂_j k_Λ(0) = 0 (k_Λ is even), and
E ∂_iF(x)∂_jF(x) = −∂_i∂_j k_Λ(0) = |B|^{−1}∫_B λ_iλ_j dλ = σ_B δ_ij with σ_B = 1/3 (cube), 1/(m+2) (ball).
So (F(x), ∇F(x)) ~ N(0, diag(1, σ_B I_m)), with density bounded by p_* = (2π)^{−(m+1)/2}σ_B^{−m/2}.

---

## 2. Deterministic lemmas

Throughout, Ω is ℝ^m or 𝕋_L, and Q ⊂ Ω is an open cube of side T (when Ω = 𝕋_L we assume T < 2πL, so that Q̄ is isometric,
through the covering map, to a closed Euclidean cube; all local statements are made in that chart). C^1(Q̄) is the
separable Banach space of functions that are C^1 on Q with g, ∇g extending continuously to Q̄, with
‖g‖_{C^1(Q̄)} = max(sup_{Q̄}|g|, sup_{Q̄}|∇g|). For a function g on Ω, N_Q(g) is the number of connected components of
Z(g) ⊂ Ω that are contained in Q.

### Lemma 1 (local sup norms are controlled by the global L² norm)
Fix ψ ∈ 𝒮(ℝ^m), real and even, with ψ̂(λ) := ∫ψ(v)e^{−iλ·v}dv = 1 on [−1,1]^m (take ψ̂ ∈ C_c^∞ real, even, = 1 on [−1,1]^m),
and A = A(m) with |ψ(v)| ≤ A(1+|v|)^{−m−2}.

(a) If h(u) = Σ_j c_j e^{iλ_j·u} is a finite sum with λ_j ∈ [−1,1]^m, then h(u) = ∫h(u − v)ψ(v)dv, and for every compact
K ⊂ ℝ^m, sup_K|h|² ≤ ‖ψ‖_1 A ∫_{ℝ^m}|h(y)|²(1 + dist(y,K))^{−m−2}dy.

(b) Let T ≥ 1 and n ≥ 1 with nT ≤ 2πL, and Q_j = Tj + (0,T)^m ⊂ 𝕋_L for j ∈ J = {0,…,n−1}^m. There is C_1 = C_1(m) with
  Σ_{j∈J} sup_{Q̄_j}|g[ζ]|² ≤ C_1 V_L |ζ|²/D   for every ζ ∈ ℝ^D.

*Proof.* (a) ∫e^{iλ·(u−v)}ψ(v)dv = e^{iλ·u}ψ̂(λ) = e^{iλ·u} for λ ∈ [−1,1]^m. Cauchy–Schwarz with the measure |ψ(u−y)|dy gives
|h(u)|² ≤ ‖ψ‖_1∫|h(y)|²|ψ(u−y)|dy, and |u − y| ≥ dist(y,K) for u ∈ K.
(b) h = g[ζ] is as in (a) by (F2). Lift Q_j to Q̃_j = Tj + (0,T)^m ⊂ ℝ^m and apply (a) with K = closure of Q̃_j; fold the
integral by 2πL-periodicity:
  Σ_j sup_{Q̄_j}|h|² ≤ ‖ψ‖_1 A ∫_{[0,2πL)^m}|h(y)|² Σ_{j∈J}Σ_{p∈2πLℤ^m}(1 + dist(y, Q̃_j − p))^{−m−2} dy.
The cubes Q̃_j − p are pairwise disjoint (nT ≤ 2πL) and have side T ≥ 1. For any y and any family of pairwise disjoint open
cubes of side T ≥ 1, the cubes at distance < i+1 from y lie in B(y, i+1+√m T), so there are at most
ω_m(i+1+√m)^m ≤ ω_m(1+√m)^m(i+1)^m of them; hence the inner double sum is ≤ ω_m(1+√m)^m Σ_{i≥0}(i+1)^{−2} =: C(m).
Conclude with (F1); C_1 = ‖ψ‖_1 A C(m). ∎

### Stable sublevel components
For g ∈ C^1(Q̄) and μ > 0 let O^μ_Q(g) = {x ∈ Q : |g(x)| < μ}, and let 𝒰^μ_Q(g) be the set of connected components U of
O^μ_Q(g) such that
  (a) Ū ⊂ Q,  (b) U ∩ Z(g) ≠ ∅,  (c) ∇g(x) ≠ 0 for every x ∈ Ū.
Put **S^μ_Q(g) = #𝒰^μ_Q(g)** ∈ {0,1,2,…,∞}. It depends only on g|_{Q̄}.

*Fact 0.* For U ∈ 𝒰^μ_Q(g): ∂U ≠ ∅, ∂U ⊂ {|g| = μ}, and Ū is connected. (If y ∈ ∂U then y ∈ Q; if |g(y)| < μ, a small ball
around y lies in O^μ_Q(g) and meets U, hence lies in U, so y ∈ U, impossible for open U; so |g(y)| ≥ μ, and ≤ μ by
continuity. ∂U ≠ ∅ since U is a nonempty bounded open subset of ℝ^m in the chart.)

### Lemma 2 (persistence)
Let g ∈ C^1(Q̄), U ∈ 𝒰^μ_Q(g), and h continuous on Ū with |h| < μ on ∂U. Then (i) g + h ≠ 0 on ∂U and (ii) g + h has a
zero in U. Consequently, if g ∈ C^1(Ω), h ∈ C(Ω) and sup_{Q̄}|h| < μ, then **N_Q(g + h) ≥ S^μ_Q(g)**; in particular
N_Q(g) ≥ S^μ_Q(g).

*Proof.* (i) On ∂U, |g| = μ > |h|. (ii) If g + h ≠ 0 on U, then by (i) g + h ≠ 0 on the connected set Ū, so it has a
constant sign, say g + h > 0 on Ū. For y ∈ ∂U, g(y) = ±μ and |h(y)| < μ, so g(y) = +μ. Take x_0 ∈ U with g(x_0) = 0; the
minimum of g over the compact Ū is ≤ 0 < μ, so it is attained at a point of U, an interior minimum, where ∇g = 0 — this
contradicts (c). The case g + h < 0 is the same with the maximum.
For the consequence, pick for each U ∈ 𝒰^μ_Q(g) a zero z_U ∈ U of g + h and the component C_U of Z(g+h) ⊂ Ω through it.
C_U is connected, meets U and misses ∂U, so C_U ⊂ U (otherwise C_U ∩ U and C_U ∖ Ū separate it). Thus C_U ⊂ Q, and the
C_U are pairwise distinct because the U are pairwise disjoint. ∎

### Lemma 3 (lower semicontinuity)
If g_n → g in C^1(Q̄), then liminf_n S^μ_Q(g_n) ≥ S^μ_Q(g). Hence S^μ_Q : C^1(Q̄) → {0,…,∞} is lower semicontinuous (so
Borel), and so is min(S^μ_Q, M) for every M.

*Proof.* Let U_1,…,U_K be distinct elements of 𝒰^μ_Q(g) (K finite). It suffices to show S^μ_Q(g_n) ≥ K for large n.

Step 1 (local structure at ∂U). Let U ∈ 𝒰^μ_Q(g), y ∈ ∂U, say g(y) = μ (−μ is symmetric). As ∇g(y) ≠ 0, the inverse function
theorem applied to x ↦ (g(x) − μ, P(x − y)), P the orthogonal projection onto ∇g(y)^⊥, gives an open N_y ∋ y, N_y ⊂ Q, and a
C^1 diffeomorphism Ψ: N_y → (−a,a)^m with g∘Ψ^{−1}(z) = μ + z_1; take a < μ, so g > 0 on N_y. Then
O^μ_Q(g) ∩ N_y = Ψ^{−1}{z_1 < 0} is connected and meets U, hence ⊂ U; and {|g| ≤ μ} ∩ N_y = Ψ^{−1}{z_1 ≤ 0} ⊂ Ū.
So **|g| > μ on N_y ∖ Ū**.

Step 2 (closures are disjoint). If U ≠ U′ in 𝒰^μ_Q(g) and y ∈ Ū ∩ Ū′, then y ∈ ∂U ∩ ∂U′ (an open set disjoint from U′
does not meet Ū′). By Step 1, O^μ_Q(g) ∩ N_y ⊂ U, while U′ ⊂ O^μ_Q(g) meets N_y; so U ∩ U′ ≠ ∅, a contradiction.

Step 3 (isolating neighbourhoods). Fix i. Cover the compact ∂U_i by finitely many B(y_l, r_l/2) with B(y_l, r_l) ⊂ N_{y_l}
and put ρ_i = min_l r_l/2. If 0 < dist(z, Ū_i) < ρ_i, a nearest point y ∈ Ū_i lies on ∂U_i (an interior point of U_i is not
nearest), y ∈ B(y_l, r_l/2) for some l, so z ∈ B(y_l, r_l) ∖ Ū_i and |g(z)| > μ by Step 1. Choose ε_i ∈ (0, ρ_i) so small
that W̄_i := {dist(·, Ū_i) ≤ ε_i} ⊂ Q, ∇g ≠ 0 on W̄_i, and the W̄_i (i ≤ K) are pairwise disjoint (Step 2; compactness).
Let W_i = {dist(·,Ū_i) < ε_i}. Then η_i := min_{∂W_i}|g| − μ > 0 and α_i := min_{W̄_i}|∇g|/2 > 0. Finally U_i contains a zero
x_i of g with ∇g(x_i) ≠ 0, so for small s > 0 the points x_i^± = x_i ± s∇g(x_i) and the segment between them lie in U_i and
β_i := min(g(x_i^+), −g(x_i^−)) > 0.

Step 4. If ‖g_n − g‖_{C^1(Q̄)} < min_i min(η_i, α_i, β_i), then for each i: g_n changes sign on [x_i^−, x_i^+] ⊂ U_i, so it
has a zero z_i ∈ U_i; let V_i be the component of O^μ_Q(g_n) containing z_i. On ∂W_i, |g_n| > |g| − η_i ≥ μ, so V_i misses
∂W_i, and being connected and meeting W_i, V_i ⊂ W_i. Hence V̄_i ⊂ W̄_i ⊂ Q, |∇g_n| > α_i > 0 on V̄_i, and z_i ∈ V_i ∩ Z(g_n):
V_i ∈ 𝒰^μ_Q(g_n). The V_i are distinct since the W_i are disjoint. ∎

### Lemma 4 (the stable count recovers the count)
Let g ∈ C^1(ℝ^m) and Q a bounded open cube with ∇g ≠ 0 on Z(g) ∩ Q̄. Then N_Q(g) < ∞ and S^μ_Q(g) = N_Q(g) for all
sufficiently small μ > 0.

*Proof.* Finiteness: if Γ_1, Γ_2, … were infinitely many distinct components of Z(g) contained in Q, points x_i ∈ Γ_i would
accumulate at some x_* ∈ Z(g) ∩ Q̄; as ∇g(x_*) ≠ 0, Z(g) ∩ N is connected for a small box-neighbourhood N of x_* (implicit
function theorem), so infinitely many x_i lie in one component — a contradiction.
Let Γ_1,…,Γ_N be the components of Z(g) contained in Q. By compactness there is μ_1 > 0 with ∇g ≠ 0 on {|g| ≤ μ_1} ∩ Q̄
(else points with |g| ≤ 1/k, ∇g = 0 would accumulate at a critical zero). For μ ≤ μ_1 let U_i^μ be the component of O^μ_Q(g)
containing Γ_i; it decreases as μ ↓ 0. K_i := ∩_μ Ū_i^μ is compact and connected (a decreasing intersection of continua is
a continuum: if K_i = P ⊔ P′ with P, P′ closed nonempty, separated by disjoint open O ⊃ P, O′ ⊃ P′, the compact sets
Ū_i^μ ∖ (O ∪ O′) are nonempty — Ū_i^μ is connected and meets O and O′ — and decreasing, so their intersection
K_i ∖ (O ∪ O′) is nonempty, absurd). K_i ⊂ Z(g) ∩ Q̄ and K_i ⊃ Γ_i, so K_i = Γ_i ⊂ Q. Hence (nested compact sets) Ū_i^μ ⊂ Q
for small μ; and for i ≠ i′, U_i^μ ≠ U_{i′}^μ for small μ (otherwise K_i ⊃ Γ_{i′}), and once distinct they stay distinct
as μ decreases. So for small μ the U_i^μ are N distinct elements of 𝒰^μ_Q(g) (condition (c) holds as Ū_i^μ ⊂ {|g| ≤ μ_1} ∩ Q̄),
i.e. S^μ_Q(g) ≥ N; and S^μ_Q(g) ≤ N_Q(g) = N by Lemma 2. ∎

---

## 3. Probabilistic lemmas

### Lemma 5 (no critical zeros of F; Bulinskaya-type)
For every compact K ⊂ ℝ^m, P{∃x ∈ K : F(x) = 0, ∇F(x) = 0} = 0.

*Proof.* Fix α ∈ (m/(m+1), 1); F ∈ C^{1+α} (NS16 §1.1.1). Let Y = (F, ∇F) and R_K = sup_K|∇F| + [∇F]_{α,K} < ∞ a.s. Cover K by
≤ C_K δ^{−m} cubes q of side δ ≤ 1/√m with centres x_q. If Y(x) = 0 for some x ∈ q, then |Y(x_q)| ≤ 2R_K(√mδ)^α. Using the
density bound p_* (§1),
P{∃x ∈ K: Y(x) = 0} ≤ P{R_K > R} + C_K δ^{−m} p_* ω_{m+1}(2R(√mδ)^α)^{m+1} → P{R_K > R} as δ → 0, since α(m+1) > m; let
R → ∞. ∎

### Lemma 6 (local convergence in law)
For every open cube Q ⊂ ℝ^m (identified with a cube in 𝕋_L for large L), the laws of g_L|_{Q̄} on C^1(Q̄) converge weakly, as
L → ∞ along any sequence, to the law of F|_{Q̄}.

*Proof.* Tightness: by Lemma 1(a) applied to ∂^α g_L (band-limited by (F2)), Tonelli and (F4),
E sup_{Q̄}|∂^α g_L|² ≤ ‖ψ‖_1 A ∫(1+dist(y,Q̄))^{−m−2}dy < ∞ for |α| ≤ 2, uniformly in L; by Arzelà–Ascoli the sets
{‖g‖_{C^2(Q̄)} ≤ R} are relatively compact in C^1(Q̄), so Chebyshev gives tightness. Finite-dimensional distributions:
centred Gaussian with covariances κ_L(u−v) → k_Λ(u−v) by (F5). Any subsequential limit is therefore a law on C^1(Q̄) with the
finite-dimensional distributions of F. The Borel σ-algebra of the separable space C^1(Q̄) is generated by the evaluations
g ↦ g(u) (derivatives are limits of difference quotients and norms are suprema over countable dense sets), so a law on
C^1(Q̄) is determined by its finite-dimensional distributions; the law of F|_{Q̄} (C^{1+α} version) is such a law. By
Prokhorov the whole sequence converges to it. ∎

### Lemma 7 (choice of T, M, μ)
Let δ > 0. There are T ≥ 1, M ∈ ℕ and μ ∈ (0,1], depending only on m, B, δ, with
  E min(S^μ_{Q_T}(F), M) ≥ (ν − 3δ)T^m,  Q_T = (0,T)^m.

*Proof.* By Lemmas 4–5, a.s. N_Q(F) = lim_{k→∞} S^{1/k}_Q(F) for every cube Q, a limit of Borel functions of F|_{Q̄} ∈ C^1(Q̄)
(Lemma 3); so N_Q(F) is a random variable whose law depends only on the law of F|_{Q̄}. By stationarity of F,
E N_{(0,T)^m}(F) = E N_{(−T/2,T/2)^m}(F), and by NS16 Theorem 1 with S = (−1/2,1/2)^m this is (ν + o(1))T^m. Choose T ≥ 1 with
E N_{Q_T}(F) ≥ (ν − δ)T^m; then M with E min(N_{Q_T}(F), M) ≥ (ν − 2δ)T^m (monotone convergence); then, since
min(S^μ_{Q_T}(F), M) → min(N_{Q_T}(F), M) a.s. as μ ↓ 0 (Lemmas 4, 5), μ with E min(S^μ_{Q_T}(F), M) ≥ (ν − 3δ)T^m (bounded
convergence). ∎

### Lemma 8 (the same for g_L)
With T, M, μ from Lemma 7 there is L_1 = L_1(m, B, δ) ≥ T such that E min(S^μ_{Q_T}(g_L), M) ≥ (ν − 4δ)T^m for L ≥ L_1.

*Proof.* φ = min(S^μ_{Q_T}(·), M) is lower semicontinuous on C^1(Q̄_T) with values in [0, M] (Lemma 3). If X_L → X in law,
liminf E φ(X_L) ≥ E φ(X): write E φ(X) = ∫_0^M P{φ(X) > s}ds, use the portmanteau inequality for the open sets {φ > s}, and
Fatou. With Lemma 6, liminf_{L→∞} E φ(g_L) ≥ E φ(F) ≥ (ν − 3δ)T^m; this holds along every sequence L → ∞, hence for all
large real L. ∎

---

## 4. Proof of Y2 (every m ≥ 1, in particular m = 2 and every m ≥ 2; both cutoffs)

**Theorem (Y2).** For every ε > 0 there are c, C > 0, depending only on m, B and ε, such that
P{N(f_L) < (ν_Λ − ε)V_L} ≤ Ce^{−cL^m} for all L ≥ 1.

*Proof.* If ε ≥ ν the event is empty. Let 0 < ε < ν and δ = ε/8. Take T, M, μ from Lemma 7 and L_1 from Lemma 8, and let
L ≥ L_2 := max(L_1, T, mTν/(2πδ)). Put n = ⌊2πL/T⌋ (so n ≥ 2 and T < 2πL), and the cubes Q_j = Tj + (0,T)^m ⊂ 𝕋_L,
j ∈ J = {0,…,n−1}^m. They are pairwise disjoint, n^mT^m ≤ V_L, and n^mT^m ≥ (2πL − T)^m ≥ V_L(1 − mT/(2πL)) ≥ V_L(1 − δ/ν).

*The functional.* Φ(ζ) := Σ_{j∈J} min(S^μ_{Q_j}(g[ζ]), M), ζ ∈ ℝ^D. Since ζ ↦ g[ζ]|_{Q̄_j} ∈ C^1(Q̄_j) is linear, Φ is lower
semicontinuous (Lemma 3), integer-valued, and 0 ≤ Φ ≤ Mn^m ≤ MT^{−m}V_L.

*Its mean.* S^μ_{Q_j}(g) = S^μ_{Q_0}(g(· + Tj)), and g_L(· + Tj) has the law of g_L (F3). With Lemma 8,
E Φ(ξ) = n^m E min(S^μ_{Q_0}(g_L), M) ≥ n^m(ν − 4δ)T^m ≥ (ν − 4δ)(1 − δ/ν)V_L ≥ (ν − 5δ)V_L.

*The good set.* A := {ζ : Φ(ζ) ≥ (ν − 6δ)V_L}. As Φ is integer-valued and lower semicontinuous, A = {Φ > ⌈(ν−6δ)V_L⌉ − 1} is
open. Reverse Markov: E Φ ≤ (ν − 6δ)V_L + MT^{−m}V_L γ_D(A), hence
  **γ_D(A) ≥ p_0 := δT^m/M**, a constant independent of L (p_0 < 1/5 because M ≥ E min(S, M) ≥ (ν − 3δ)T^m > 5δT^m).

*Deterministic step.* Let t := (2δμ²/(C_1M))^{1/2} (C_1 from Lemma 1). Let ζ ∈ ℝ^D and a ∈ A with |ζ − a| ≤ t√D, and
h := g[ζ − a] = g[ζ] − g[a]. By Lemma 1(b),
  Σ_j sup_{Q̄_j}|h|² ≤ C_1V_L|ζ − a|²/D ≤ C_1t²V_L,
so J_bad := {j : sup_{Q̄_j}|h| ≥ μ} has #J_bad ≤ C_1t²V_L/μ² = 2δV_L/M. For j ∉ J_bad, Lemma 2 (with Ω = 𝕋_L) gives
N_{Q_j}(g[ζ]) = N_{Q_j}(g[a] + h) ≥ S^μ_{Q_j}(g[a]) ≥ min(S^μ_{Q_j}(g[a]), M). Components contained in disjoint cubes are
distinct, so
  N(g[ζ]) ≥ Σ_j N_{Q_j}(g[ζ]) ≥ Φ(a) − M·#J_bad ≥ (ν − 6δ)V_L − 2δV_L = (ν − ε)V_L.
Hence, with r := t√D and the open set A_r := A + r·B̄_2^D,
  {ζ : N(f[ζ]) < (ν − ε)V_L} ⊂ ℝ^D ∖ A_r.

*Gaussian isoperimetry* (Borell 1975; Sudakov–Tsirelson 1974): γ_D(A_r) ≥ Φ_N(Φ_N^{−1}(γ_D(A)) + r), Φ_N the standard normal
distribution function. With a_0 := −Φ_N^{−1}(p_0) > 0 and r ≥ 2a_0: γ_D(ℝ^D ∖ A_r) ≤ 1 − Φ_N(r − a_0) ≤ 1 − Φ_N(r/2) ≤ e^{−r²/8}.
By (F6), r² = t²D ≥ t²c_BL^m. So for L ≥ L_3 := max(L_2, (4a_0²/(t²c_B))^{1/m}),
  P{N(f_L) < (ν − ε)V_L} ≤ e^{−c L^m},  c := t²c_B/8,
and for 1 ≤ L < L_3 the bound holds with C := e^{cL_3^m}. All of T, M, μ, t, p_0, L_1, L_2, L_3 depend only on m, B, ε. ∎

*Remarks.* (1) The event is contained in the Borel set ℝ^D ∖ A_r, so the bound holds for the outer probability; no
measurability of N(f_L) is needed. (2) Nothing about the decay of k_Λ was used. k_Λ decays like |w|^{−(m+1)/2} for the ball
and does not decay along the axes for the cube (k_Λ(w) = Π_j sin w_j/w_j), so k_Λ ∉ L¹(ℝ^m) for both cutoffs, and arguments
that need a summable covariance (such as the covariance row sum in the Borell–TIS step of items (1) and (11) of the sheet)
do not apply directly. The speed is the dimension D of the coefficient space, which is ≍ L^m. (3) The proof gives, with
h = 0, E N(f_L) ≥ E Φ(ξ) ≥ (ν − 5δ)V_L for L ≥ L_2, i.e. **liminf E N(f_L)/V_L ≥ ν_Λ** — an independent proof of the lower
half of Y1.
(4) *Side remark, outside the claims and not audited.* The same proof, with Borell's isoperimetric inequality in the
Cameron–Martin space H of F instead of ℝ^D, gives P{N_S(R;F) < (ν − ε)vol(RS)} ≤ Ce^{−cR^m} for every stationary Gaussian
field F on ℝ^m satisfying (ρ1)–(ρ3) whose spectral measure has a **bounded, compactly supported density** ρ — for example
the limit field F_Λ itself. Indeed every h ∈ H is band-limited to spt ρ and, by Plancherel,
∫_{ℝ^m}|h|² ≤ (2π)^m‖ρ‖_∞‖h‖²_H (normalization of the covariance as ∫e^{iλ·x}ρ(λ)dλ), which replaces (F1); the mean input is
NS16 Theorem 1 directly (no convergence in law needed), and the cubes of side T inside RS cover all of it but O(R^{m−1}).
This is consistent with the sharpness statement in item (11) of the sheet, whose kernels (1+|x|²)^{−β/2}, β ≤ m, have
spectral densities unbounded at the origin.

---

## 5. Proof of Y3

**Proposition (Y3, stronger form).** For every m ≥ 1, both cutoffs and every L ≥ 1, P{N(f_L) = 0} ≥ e^{−C′L^m} with
C′ = 3^m + (8m)^m log(1/p) + log 6, p := P{|Z| ≤ 1/4} (Z ~ N(0,1); p ≈ 0.197). Hence for every ε′ ≥ 0,
P{N(f_L) ≤ ε′V_L} ≥ e^{−C′L^m}, and, with Y2, −∞ < liminf L^{−m}log P{N(f_L) < (ν−ε)V_L} ≤ limsup … < 0 for 0 < ε < ν.

*Proof.* Write f_L = D^{−1/2}ξ_0 + R with R(x) = D^{−1/2}Σ_{k∈Λ_L^+}√2(ξ_k cos k·x + η_k sin k·x), independent of ξ_0. (If D = 1
then R ≡ 0 and the claim is trivial.)
*Bernstein + net.* By (F2) and Bernstein's inequality for trigonometric polynomials of degree ≤ ⌊L⌋,
|∂_jR| ≤ L‖R‖_∞ for each j, so |∇R| ≤ √m L‖R‖_∞. Let N = ⌈2πmL⌉ and G = {2πa/N : a ∈ {0,…,N−1}^m} ⊂ 𝕋^m. Every x ∈ 𝕋^m is
within Euclidean distance √mπ/N of a point y ∈ G, so |R(x) − R(y)| ≤ (πmL/N)‖R‖_∞ ≤ ‖R‖_∞/2; hence ‖R‖_∞ ≤ 2 max_G|R|.
*Šidák's inequality* (Šidák 1967; Khatri 1967): for a centred Gaussian vector, P(∩_i{|X_i| ≤ c_i}) ≥ Π_i P(|X_i| ≤ c_i).
Since Var R(y) = (D−1)/D ≤ 1,
  P(E_2) ≥ p^{#G} ≥ p^{(8mL)^m},  E_2 := {max_G|R| ≤ 1/4} ⊂ {‖R‖_∞ ≤ 1/2},
using #G = N^m ≤ (2πmL + 1)^m ≤ (8mL)^m.
*The constant term.* E_1 := {ξ_0 ≥ √D}: P(E_1) ≥ φ(√D)√D/(1 + D) ≥ e^{−D/2}/(2√(2π)√D) ≥ e^{−D}/6 ≥ e^{−(3L)^m}/6 by (F6).
On E_1 ∩ E_2, f_L ≥ 1 − 1/2 > 0 everywhere, so Z(f_L) = ∅ and N(f_L) = 0. By independence,
P{N(f_L) = 0} ≥ P(E_1)P(E_2) ≥ e^{−C′L^m}. ∎

(No association, Gaussian correlation inequality or Cameron–Martin shift is needed: the constant mode ξ_0 is an
independent coordinate, and band limitation reduces the sup norm to a finite net where Šidák applies.)

---

## 6. Proof of Y1

**(a) ν_Λ > 0.** NS16 Theorem 1 gives ν > 0 under (ρ4): a finite compactly supported Hermitian measure μ with
spt μ ⊂ spt ρ and a bounded domain 𝒟 with Fμ|_{∂𝒟} < 0 and Fμ(u_0) > 0 for some u_0 ∈ 𝒟, where Fμ(x) = ∫e^{2πiλ·x}dμ.
Here spt ρ = B/2π ∋ 0 is a convex body with 0 in its interior, so (ρ4) holds by NS16 Appendix C.2 (Majer's criterion: a point
of spt ρ in the interior of the convex hull of spt ρ; "in particular … when 0 ∈ spt ρ"). Explicitly: take s ∈ (0, 1/2π],
μ = ½Σ_{j=1}^m(δ_{se_j} + δ_{−se_j}) − (m − ½)δ_0 (real and symmetric, so Hermitian; support in B/2π), so
Fμ(x) = Σ_j cos(2πs x_j) − (m − ½), and 𝒟 = (−1/(4s), 1/(4s))^m: Fμ(0) = ½ > 0, and on ∂𝒟 some cos(2πs x_j) = 0, so
Fμ ≤ (m − 1) − (m − ½) = −½ < 0. Both cutoffs. ∎

**(b) E N(f_L) = (ν_Λ + o(1))V_L.** *Lower half:* §4, Remark (3) (independent). *Upper half and full asymptotics:* NS16
Theorem 3 (manifold version) on X = 𝕋^m = ℝ^m/2πℤ^m with ϕ ≡ 1 (§1.5.2). Hypotheses:
- Index set. Λ_L depends on L only through L^♭ = ⌊L⌋ (cube) or L^♭ = √⌊L²⌋ (ball, as |k|² ∈ ℤ), so f_L = f_{L^♭}; the
  ensemble is indexed by the countable set ℕ or {√n : n ∈ ℕ} (accumulating only at ∞), and V_L/V_{L^♭} → 1.
- Normalization: K_L(x,x) = 1.
- Charts and invariance: the charts π_a(u) = a + u mod 2π on (−π,π)^m have translations as transition maps (uniformly
  bounded distortions), and the translations act transitively and preserve the law of f_L; by NS16 §1.4.1 (last
  paragraphs) and the preamble of §2 it suffices to check tameness at one point of one chart. At x = 0:
  K_{0,L}(u,v) = κ_L(u − v).
- (i) local uniform controllability: ‖K_L‖_{L,Q,2} = max_{|α|≤2} D^{−1}Σ_{k∈Λ_L}(k/L)^{2α} ≤ 1, and
  C_{x,L} = D^{−1}Σ_{k∈Λ_L}(k/L)(k/L)^T → σ_B I, so liminf det C_{x,L} = σ_B^m > 0 (by (F5));
- (ii) translation-invariant limit: κ_L(u − v) → k_Λ(u − v) pointwise (F5);
- (iii) the limiting spectral measure (normalized Lebesgue on B/2π) has no atoms.
So the ensemble is tame for **both** cutoffs. The local limit at every point is F_Λ, so ν̄ ≡ ν_Λ, n_∞ = ν_Λ·vol, and
NS16 Theorem 3 gives E N(f_L) = (ν_Λ·(2π)^m + o(1))(L^♭)^m = (ν_Λ + o(1))V_L. (For the cube this is NS16 §2.1, whose torus is
ℝ^m/ℤ^m with e^{2πiν·x}; the scaling x ↦ 2πx and NS16 §1.1.4, ν(F(T·)) = |det T|ν(F), match the constants.) ∎

The upper half is the only part of Y1–Y3 that rests on a cited theorem beyond NS16 Theorem 1; its hypotheses are checked
above.

---

## 7. Y4 — novelty: **NEW AS FAR AS WE CAN TELL**

*What was found.*
- Exponential concentration of the component count at speed dim H_L is in print only for **eigenfunction** ensembles:
  spherical harmonics [NS09], arithmetic random waves on 𝕋^d (Rozenshein, IMRN 2017, arXiv:1604.00638; Laplace
  eigenfunctions with |k| = L exactly, not our ensemble), and monochromatic waves / RSH / ARW on balls (Lakshmi Priya,
  AIHP 2026, arXiv:2012.10302, explicitly restricted to solutions of Δf + f = 0).
- NS16 §1.6.3: "We were unable to prove the exponential concentration for other ensembles considered here" (these
  include the trigonometric ensemble of §2.1). Sodin's 2016 lecture notes, Question 7: "Is it possible to extend the
  exponential concentration result to random functions that do not solve the Helmholtz equation? … The principal
  obstacle are small nodal domains."
- General stationary fields on ℝ^m: lower-tail bounds of polynomial or stretched-exponential speed (Rivera–Vanneuville
  2019; Beliaev–Muirhead–Rivera 2020), super-polynomial two-sided bounds (McAuley, arXiv:2601.04002, Jan. 2026). Neither
  RV19 nor BMR20 mentions the torus trigonometric ensemble (grep for "trigonometric", "torus", "band-limited": no
  relevant hit). BMR20 Corollary 1.6 needs covariance decay and, for κ(x) ≤ c|x|^{−α}, gives only c s^{2d−α+δ} — vacuous for
  F_Λ (α = (m+1)/2 for the ball; no axial decay for the cube); its manifold version (§2.2.2, Corollary 2.18, speed
  n^{d/(d+2)}) is stated only for Kostlan: "Rather than work in full generality, here we work only with the Kostlan
  ensemble". McAuley 2026 (as quoted on the sheet) says the eigenfunction methods "rely heavily on specific properties of
  Laplace eigenfunctions" and that for general fields only weaker lower bounds are known.
- m = 1 (not the claim): Nguyen–Zeitouni (AIHP 2024, arXiv:1912.12051) prove two-sided exponential concentration for the
  number of real roots of one-variable random trigonometric polynomials.
- Gayet–Welschinger (arXiv:1303.3035, JLMS 2014: lower estimates for expected Betti numbers), Beliaev–Wigman and
  Sarnak–Wigman (band-limited ensembles, which contain the ball-cutoff torus ensemble; Sarnak–Wigman from memory, not
  re-opened) give expectations / limit laws, not tails; Muirhead–Wigman (arXiv:2406.09659) concerns the giant component
  of excursion sets on the sphere; Breiding–Keneshlou–Lerario (arXiv:1909.11052) and Diatta–Lerario concern the rarity of complicated topology for
  Kostlan polynomials (counts far above the mean), not lower tails on the torus.
- OpenAlex: the titles of all 164 works citing NS16 (W2964120864) were scanned; none indicates a lower tail (or any tail)
  for the trigonometric ensemble on 𝕋^m, m ≥ 2.

*Searches done.* Web searches for: "exponential concentration number of nodal components random trigonometric polynomials
torus lower tail"; "Gayet Welschinger probability number of connected components … exponentially small"; "nodal domains
band-limited random functions concentration exponentially small probability fewer components"; "lower concentration /
lower deviation number of nodal domains random trigonometric polynomials several variables Gaussian isoperimetry";
McAuley 2026; "band-limited … number of nodal components exponential concentration lower tail 2024 2025"; plus the
OpenAlex citing-works list of NS16 and full-text greps of RV19, BMR20, Rozenshein, Lakshmi Priya, Sodin's notes, NS09.

*Caveat (important for the credit line).* The proof of Y2 is the **lower-tail half of the Nazarov–Sodin 2009
concentration-of-measure argument** (Gaussian isoperimetry + persistence of stable components + local L²→sup control). In
NS09 and in Sodin's notes, the lower-deviation step only needs the exceptional set to have probability < 1/4
(Sodin's notes, proof of Theorem 6: "P(V_{+ρ}) ≤ ½ + C(ε)e^{−c(ε)n} < ¾ for large n"). The eigenfunction properties enter
there through the mean-value property (L²→sup, Lemma 16 of the notes), the length and area estimates (few large components,
boundedly many components per disc, Lemmas 17–18) and the bound on the exceptional set (Lemma 19). For the lower tail,
band limitation (Lemma 1), truncation at M per cube, conditions (a)–(c) of the stable count and the reverse-Markov bound
γ_D(A) ≥ p_0 replace all of them. So the result is new as far as we can tell, but an expert could regard it as a routine
adaptation of NS09; the write-up should credit NS09 for the mechanism and should not claim a new method. The two-sided
statement (upper tail) remains open and is what NS16 §1.6.3 and Sodin's Question 7 refer to.

---

## 8. Comparison with the written proof
Level-1 rules forbid opening `constructor_A.md`, so I cannot compare here. For the coordinator/auditor, the load-bearing
ingredients of this reconstruction are: (i) the stable sublevel count S^μ_Q with conditions (a)–(c) and its two properties —
persistence under sup-small perturbations (Lemma 2) and lower semicontinuity in C^1 (Lemma 3); (ii) Lemma 1 (band
limitation: Σ_cubes sup|h|² ≤ C_1‖h‖²_{L²}); (iii) the reverse-Markov bound γ_D(A) ≥ δT^m/M, which replaces any
decorrelation/variance estimate; (iv) NS16 Theorem 1 for the limit field on cubes, transported by convergence in law in
C^1 (Lemmas 6–8); (v) Gaussian isoperimetry in ℝ^D with D ≍ L^m. If the written proof instead follows items (1)/(11) of
the sheet (finite-range approximation, Hoeffding over residue classes, Borell–TIS with a covariance row sum), note that
k_Λ ∉ L¹ for both cutoffs (§4, Remark (2)), so that route needs a different remainder bound.

## 9. Numerics (evidence only; not used in any proof)
`code_blind_A/nodal_count_sim.py` (one core, `nice -n 10`, 21 s; output `code_blind_A/results.txt`, 1.4 kB): m = 2, both
cutoffs, the field synthesized by FFT on a 16L × 16L grid, nodal domains labelled with periodic identifications, and
N_est = #domains − 1 (exact up to ±1 on 𝕋²). Grid error, checked against a 32L grid on the same fields: ≤ 2% of N on average.

| cutoff | L = 4 | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|
| cube: mean N/V_L | 0.00614 | 0.00472 | 0.00443 | 0.00430 | 0.00411 | 0.00408 |
| cube: sd(N/V_L)·√V_L | 0.063 | 0.060 | 0.063 | 0.059 | 0.062 | 0.059 |
| cube: P̂{N/V_L < 0.8·mean} | 0.43 | 0.21 | 0.15 | 0.061 | 0.023 | 0 (of 400) |
| ball: mean N/V_L | 0.00404 | 0.00321 | 0.00299 | 0.00302 | 0.00301 | 0.00298 |
| ball: sd(N/V_L)·√V_L | 0.047 | 0.050 | 0.048 | 0.048 | 0.049 | 0.050 |
| ball: P̂{N/V_L < 0.8·mean} | 0.53 | 0.28 | 0.17 | 0.11 | 0.023 | 0.015 |

(1000 samples for L ≤ 16, 400 for L = 24, 32.) The means stabilize (Y1; ν_Λ ≈ 0.0041 for the square and ≈ 0.0030 for the
disc, grid estimates), the fluctuations are of order √V_L, and the lower deviations thin out as L grows. Simulation cannot
probe the large-deviation speed in Y2; it is consistent with it.

## 10. Weakest points (for the hostile audit)
1. **Lemma 3 (lower semicontinuity of S^μ_Q).** It carries both the measurability of Φ and A and the passage of the mean
   bound to the limit (Lemma 8). The delicate part is Step 1–3: the implicit-function description of O^μ near ∂U and the
   isolating neighbourhoods W_i; condition (c) (∇g ≠ 0 on the *closure* Ū) is what makes it work.
2. **The cited inputs:** NS16 Theorem 1 (used for S = cube, allowed by its statement), NS16 §1.1.1 (C^{2−} version of F,
   used in Lemma 5 with Hölder exponent α > m/(m+1)), and, for the upper half of Y1 only, NS16 Theorem 3 with the
   one-point tameness reduction of §1.4.1.
3. **Lemma 6:** identification of the limit law on C^1(Q̄) through finite-dimensional distributions.
4. **Y4** is a literature judgement; the main risk is that the lower-tail half of NS09 has been written down for general
   band-limited/trigonometric ensembles somewhere I did not find (e.g. a thesis or lecture notes).
5. The constants c, C in Y2 are non-constructive (T, M, μ, L_1 come from limits), which the brief allows; measurability of
   N(f_L) is never needed (outer probability), but if the written proof states the bound for P it should say why N(f_L) is
   measurable.
6. §4 Remark (4) (fields on ℝ^m with bounded compactly supported spectral density) is a side observation, sketched only,
   and is not part of the verdicts.

Finished 2026-12-21 06:58 PT.
