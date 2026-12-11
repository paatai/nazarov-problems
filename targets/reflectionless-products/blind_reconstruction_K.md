# Blind reconstruction K (eleventh pass, level 1) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 (statements only, `blind_statements_K.md`). Paper: `paper/reflectionless-products/main.tex`, version 8.
No git write command was run. Constants are not optimized (owner directive).

## Verdicts

| Statement | Verdict |
|---|---|
| R1 (PLG ⇒ (H1), ν_na ≤ M m_1) | **PROVED** |
| R2 (a) (limits of discrete minimizers are minimizers; convergence of ν_n) | **PROVED** |
| R2 (b) (PLG(M) passes to the limit) | **PROVED** |
| R3 (discrete maximum principle) | **PROVED**, in fact in a stronger form: if the minimal ratio is attained at a gap whose two endpoints have weight m, then the minimal ratio equals 1 (so all ratios equal 1); in particular λ ≥ 1/(1+m) |
| R4 (a) (the reduction) | **PROVED**; the conclusions of Theorem ND hold for *every* minimizer, in particular for the limit minimizer T (checked line by line in the proof of Theorem ND, §R4.1) |
| R4 (b) (the rational-atom reference measure under (LG_κ)) | **PROVED** (with R3 one even gets (DG_{min(κ,1)})) |
| R5 (straddle characterization) | **PROVED** |
| R6 (optional) | **PROVED**, with ρ_β = (1−β)(1−7^{−β})2^{β−1}; the hypotheses λ ≤ λ' ≤ 1 are not needed |

No statement was found FALSE and none needed a correction. The only strengthening found is the one in R3.

## Black boxes used (paper, version 8)

* Definitions of §1 (`k`, restricted growth, ℓ_ν, k-reflectionless, (H1)); every 1-periodic locally finite measure has
  restricted growth (Lemma `lem:periodic`(v)).
* Lemma `lem:periodic` (P = 1): (i) the series for Φ_1 on (0,1); (ii) Φ_1 odd, 1-periodic, Φ_1(½) = 0, Φ_1 = 0 on ℤ;
  (iii) real-analyticity, Φ_1' < 0 on ℝ∖ℤ, Φ_1 > 0 on (0,½), Φ_1 < 0 on (½,1), and (from its proof) termwise
  differentiability of the series on (0,1) to every order.
* Corollary `cor:periodic` (P = 1): a periodic discrete configuration is k-reflectionless iff E(q_0) = … = E(q_{n−1}),
  E(q) = Σ_σ c_σ Φ_1(q − q_σ).
* Lemma `lem:potential` (𝒱 continuous, even, 1-periodic, bounded; the bound (eq:Phinbound) |Φ_1(z)| ≤ 2|z|_ℤ^{−β} + C_0).
* Lemma `lem:periodiccrit` **and its proof** (Steps 1–3 prove ℓ_ν(g) = −½ Π_ν(G_g), G_g = Σ_j g(·+j), for every 1-periodic
  locally finite ν and every g ∈ Lip_c with ∫ g dν = 0; the hypothesis Π_ν = 0 is used only in the last line).
* Lemma `lem:rearr` (a), (b), (c) and its consequences (formula of 𝓘 through T_#ν_⋆; existence by Helly).
* Proposition `prop:minrefl`, Lemma `lem:nomerge`, Lemma `lem:countable`, Theorem `thm:IPs` (IP\*).
* Theorem `thm:ND` **and its proof** (§`subsec:NDproofs`), including the remark after it that (★) is used only in (iv), (v)
  and (ν_⋆)_na ≠ 0 only in the last statement of (iii) and in (v).
* Standard facts: Helly's selection theorem, Tonelli/Fubini, Stone–Weierstrass, portmanteau for usc functions, outer
  regularity of locally finite Borel measures on ℝ.

## Files read

`targets/ROLES.md`; `targets/reflectionless-products/blind_statements_K.md`; `targets/reflectionless-products/constructor_J.md`
(tenth pass, for the setting); `paper/reflectionless-products/main.tex` (version 8): §1 definitions (lines ~100–125),
statements of Theorems IP, IP\*, T\*, ND, PS and the surrounding text (§§1.6–1.8), Lemma `lem:local`, §3 (field, pointwise
criterion, Lemma `lem:periodic`, Corollary `cor:periodic`, Remark `rem:dilation`), and Section 15 (`sec:nowheredense`) in full.
Nothing else (in particular not `constructor_K.md`, `code_K/`, `audit_hostile_K.md`, `AUDIT.md`, `NOTE.md`).
Scratch code: `code_blind_K/r3check.py`, `code_blind_K/r3check2.py` (numerical evidence only, used in no proof).

Notation: π: ℝ → 𝕋 the projection; for a 1-periodic measure ρ on ℝ, "ρ on 𝕋" is the finite measure B ↦ ρ(π^{−1}(B) ∩ [0,1)).
For 1-periodic Borel φ bounded on bounded sets and every half-open interval Q of length 1, ∫_Q φ dρ = ∫_{[0,1)} φ dρ (paper,
start of §15). D_T denotes the (countable, 1-periodic) set of discontinuity points of T ∈ 𝒯.

---

## R1. Punctured linear growth gives (H1), and ν_na ≤ M m_1 — PROVED

Let ν be locally finite and satisfy PLG(M) (periodicity is not needed). Write S = supp ν; ν(ℝ∖S) = 0.

**Step 1 (punctured potential).** Fix t ∈ S and put N_t(r) = ν({τ : 0 < |τ − t| < r}); PLG gives N_t(r) ≤ Mr for 0 < r ≤ 1.
By the layer-cake formula (Tonelli),
∫_{0<|τ−t|<1} |t−τ|^{−β} dν(τ) = ∫_0^∞ ν({0<|τ−t|<1, |t−τ|^{−β} > s}) ds = ∫_0^1 N_t(1) ds + ∫_1^∞ N_t(s^{−1/β}) ds
≤ M + M ∫_1^∞ s^{−1/β} ds = M + Mβ/(1−β) = M/(1−β),
since for s ≤ 1 the set is {0 < |τ−t| < 1} and for s > 1 it is {0 < |τ−t| < s^{−1/β}} with s^{−1/β} < 1, and 1/β > 1.

**Step 2 ((H1)).** Let I be a bounded interval. Since k(0) = 0 and |k(t−τ)| ≤ 1 for |t−τ| ≥ 1, for t ∈ S ∩ I,
∫_I |k(t−τ)| dν(τ) ≤ ∫_{0<|τ−t|<1} |t−τ|^{−β} dν(τ) + ν(I) ≤ M/(1−β) + ν(I).
By Tonelli and ν(I∖S) = 0, ∬_{I×I} |k(t−τ)| dν(t)dν(τ) ≤ ν(I)(M/(1−β) + ν(I)) < ∞.

**Step 3 (ν_na ≤ M m_1).** Let (a,b) be an open interval with 0 < b − a ≤ 1. If (a,b) ∩ S = ∅, ν((a,b)) = 0. Otherwise pick
t ∈ (a,b) ∩ S; then (a,b)∖{t} ⊂ {τ : 0 < |τ−t| < b−a}, so, ν_na having no atoms,
ν_na((a,b)) = ν_na((a,b)∖{t}) ≤ ν((a,b)∖{t}) ≤ M(b−a).
Every open set U ⊂ ℝ is a countable disjoint union of open intervals, and each of them is, up to a countable (ν_na-null) set,
a countable disjoint union of open intervals of length ≤ 1; hence ν_na(U) ≤ M|U|. For a bounded Borel set B and ε > 0
choose an open U ⊃ B with |U| ≤ |B| + ε (outer regularity of m_1); then ν_na(B) ≤ M(|B| + ε). So ν_na(B) ≤ M|B| for bounded B,
hence for all Borel B. ∎

---

## R2. Discrete approximation — PROVED

Throughout, α = Σ_{p∈P} w_p δ_p, α_n = Σ_{p∈P_n} w_p δ_p, so ν_⋆ = α + μ and ν_⋆^{(n)} = α_n + μ_n. On [0,1),
‖α − α_n‖_{TV([0,1))} = Σ_{p∈(P∖P_n)∩[0,1)} w_p → 0. Taking φ ≡ 1, μ_n([0,1)) → μ([0,1)), so sup_n ν_⋆^{(n)}([0,1)) < ∞.
The hypothesis on μ_n says exactly that μ_n → μ weakly as finite measures on the compact space 𝕋.

**Three elementary facts.**

(F1) *Pushforward.* For T ∈ 𝒯, a 1-periodic locally finite ρ and a bounded 1-periodic Borel φ,
∫_{[0,1)} φ d(T_#ρ) = ∫_{[0,1)} φ∘T dρ. Indeed T^{−1}([0,1)) is a half-open interval of length 1 (Lemma `lem:rearr`(a)), φ∘T
is 1-periodic, and ∫_{[0,1)} φ d(T_#ρ) = ∫_{T^{−1}([0,1))} φ∘T dρ = ∫_{[0,1)} φ∘T dρ. Also (Lemma `lem:rearr`, consequences)
𝓘_ρ(T) = ½∬_{[0,1)²} 𝒱(u−v) d(T_#ρ)(u) d(T_#ρ)(v).

(F2) *Continuous convergence of monotone maps.* If T_n, T ∈ 𝒯, T_n → T pointwise, x ∉ D_T and x_n → x, then
T_n(x_n) → T(x). Proof: given ε > 0 choose δ > 0 with T(x−δ) > T(x) − ε and T(x+δ) < T(x) + ε; for large n, x_n ∈ (x−δ, x+δ)
and |T_n(x±δ) − T(x±δ)| < ε, so T(x) − 2ε < T_n(x−δ) ≤ T_n(x_n) ≤ T_n(x+δ) < T(x) + 2ε.

(F3) *Extended continuous mapping lemma.* Let X be a compact metric space, λ_n → λ weakly (finite positive Borel measures),
h_n, h: X → [−H, H] Borel, and E ⊂ X Borel with λ(X∖E) = 0, such that h_n(z_n) → h(z) whenever z ∈ E and z_n → z. Then
∫ h_n dλ_n → ∫ h dλ.
*Proof.* For m ≥ 1 let G_m(z) = inf_{δ>0} sup{h_n(z') : n ≥ m, d(z',z) < δ}. Then G_m ≥ h_n for n ≥ m, |G_m| ≤ H, and G_m is
upper semicontinuous (if G_m(z) < a, some δ gives sup{h_n(z') : n ≥ m, d(z',z) < δ} < a, and then G_m(w) < a for
d(w,z) < δ/2). For z ∈ E, G_m(z) → h(z): from below since G_m(z) ≥ h_m(z) → h(z) (constant sequence); from above because
for every ε > 0 there are N, δ with h_n(z') < h(z) + ε for all n ≥ N, d(z',z) < δ — otherwise one finds n_1 < n_2 < … and
z'_k with d(z'_k, z) < 1/k and h_{n_k}(z'_k) ≥ h(z) + ε, and the sequence z_n = z'_k (n = n_k), z_n = z (otherwise)
contradicts the hypothesis. A bounded usc function is a decreasing limit of continuous functions, so
limsup_n ∫ G_m dλ_n ≤ ∫ G_m dλ (monotone convergence; λ_n(X) → λ(X)). Hence limsup_n ∫ h_n dλ_n ≤ ∫ G_m dλ → ∫ h dλ
(dominated convergence, G_m → h λ-a.e.). Applying this to −h_n, −h gives the lower bound. ∎
Also, if λ_n → λ weakly on X then λ_n⊗λ_n → λ⊗λ weakly on X² (Stone–Weierstrass: finite sums Σ a_i(x)b_i(y) are dense in
C(X²), and λ_n(X)² is bounded).

**(a)** *Compactness.* T_n(0) = 0 and T_n(x+1) = T_n(x)+1 give j ≤ T_n(x) ≤ j+1 on [j, j+1). Helly's theorem on each [−N, N]
and a diagonal argument give a subsequence (not relabelled) with T_n → T pointwise on ℝ, T nondecreasing,
T(x+1) = lim T_n(x+1) = T(x)+1; so T ∈ 𝒯.

*Claim: for every sequence S_n → S pointwise in 𝒯, (S_n)_#ν_⋆^{(n)} → S_#ν_⋆ weakly on 𝕋, and 𝓘_n(S_n) → 𝓘(S).*
Let φ be continuous and 1-periodic. By (F1), ∫_{[0,1)} φ d(S_n)_#ν_⋆^{(n)} = ∫_{[0,1)} φ∘S_n dα_n + ∫_{[0,1)} φ∘S_n dμ_n.
Atomic part: |∫ φ∘S_n dα_n − ∫ φ∘S dα| ≤ ‖φ‖_∞‖α_n − α‖_{TV([0,1))} + |∫ (φ∘S_n − φ∘S) dα| → 0 (the last by dominated
convergence, since S_n → S everywhere and α([0,1)) < ∞). Non-atomic part: apply (F3) on X = 𝕋 with λ_n = μ_n, λ = μ,
h_n = φ∘S_n, h = φ∘S (1-periodic, so functions on 𝕋), E = 𝕋∖π(D_S). Since μ has no atoms and π(D_S) is countable,
μ(𝕋∖E) = 0. If z ∈ E and z_n → z, choose lifts x of z and x_n → x of z_n; x ∉ D_S, so by (F2) h_n(z_n) = φ(S_n(x_n)) →
φ(S(x)) = h(z). Hence ∫ φ∘S_n dμ_n → ∫ φ∘S dμ, and altogether ∫_{[0,1)} φ d(S_n)_#ν_⋆^{(n)} → ∫_{[0,1)} φ∘S dν_⋆ =
∫_{[0,1)} φ d S_#ν_⋆ (F1). Finally (u,v) ↦ 𝒱(u−v) is continuous on 𝕋² (Lemma `lem:potential`), so by (F1) and the product
statement after (F3), 𝓘_n(S_n) = ½∬ 𝒱(u−v) d(S_n)_#ν_⋆^{(n)} d(S_n)_#ν_⋆^{(n)} → ½∬ 𝒱(u−v) dS_#ν_⋆ dS_#ν_⋆ = 𝓘(S).

*Conclusion.* With S_n = T_n: ν_n → ν = T_#ν_⋆ weakly on 𝕋, which is the convergence claimed, and 𝓘_n(T_n) → 𝓘(T). With the
constant sequence S_n = S ∈ 𝒯: 𝓘_n(S) → 𝓘(S). Since 𝓘_n(T_n) ≤ 𝓘_n(S), 𝓘(T) ≤ 𝓘(S) for every S ∈ 𝒯: T minimizes 𝓘. ∎

(Remark: if ν_⋆^{(n)} = 0 for some n, then 𝓘_n ≡ 0 and the argument is unchanged.)

**(b)** *Vague convergence on ℝ.* For f ∈ C_c(ℝ), F = Σ_j f(·+j) is continuous and 1-periodic and, by periodicity,
∫_ℝ f dν_n = ∫_{[0,1)} F dν_n → ∫_{[0,1)} F dν = ∫_ℝ f dν. Hence ν(U) ≤ liminf_n ν_n(U) for every open U ⊂ ℝ
(ν(U) = sup{∫ f dν : f ∈ C_c, 0 ≤ f ≤ 1_U}).

Let t ∈ supp ν and 0 < r ≤ 1. For every j, ν((t − 1/j, t + 1/j)) > 0, so supp ν_n meets (t − 1/j, t + 1/j) for all large n;
hence there are t_n ∈ supp ν_n with t_n → t. For 0 < s < r/2 let U_s = (t − r + s, t − s) ∪ (t + s, t + r − s). When
|t_n − t| < s/2, U_s ⊂ {τ : 0 < |τ − t_n| < r} (if τ ∈ (t+s, t+r−s) then τ − t_n ∈ (s/2, r − s/2), and symmetrically), so
PLG(M) for ν_n at t_n ∈ supp ν_n gives ν_n(U_s) ≤ Mr. Thus ν(U_s) ≤ liminf ν_n(U_s) ≤ Mr, and letting s ↓ 0 (U_s increases
to {0 < |τ − t| < r}), ν({τ : 0 < |τ−t| < r}) ≤ Mr. ∎

---

## R3. Discrete maximum principle — PROVED (stronger form: λ = 1)

**Statement proved.** Let n ≥ 1, c_s = k_s m (k_s ≥ 1 integers, K = 1/m ∈ ℤ, Σ_s c_s = 1), and let the configuration be
k-reflectionless. Put λ = min_s γ_s/μ_s. If the minimum is attained at a gap r with c_r = c_{r+1} = m, then **λ = 1**, hence
every gap has ratio exactly 1; in particular λ ≥ 1/(1+m). Consequently min_s γ_s/μ_s ≥ min{1, λ_*} ≥ min{1/(1+m), λ_*}.

**Preliminaries.** (Since Σ c_s = 1, μ̂_s = μ_s.) Σ_s γ_s = 1 = Σ_s μ_s, so the μ-weighted mean of the ratios is 1; hence
λ ≤ 1, and λ = 1 forces all ratios to be 1. By Corollary `cor:periodic`, E(q_0) = … = E(q_{n−1}) =: e, and
Σ_s c_s E(q_s) = Σ_{s,σ} c_s c_σ Φ_1(q_s − q_σ) = 0 since Φ_1 is odd; so e = 0. Properties of Φ_1 used (Lemma `lem:periodic`):
(P1) odd, 1-periodic, Φ_1(0) = Φ_1(½) = 0, hence Φ_1(1−y) = −Φ_1(y); (P2) Φ_1 > 0 on (0,½); (P3) Φ_1' < 0 on (0,1);
(P4) Φ_1''' < 0 on (0,1): the series of Lemma `lem:periodic`(i) may be differentiated termwise on (0,1) (its proof of (iii)
shows locally uniform convergence of holomorphic terms on complex neighbourhoods), giving
Φ_1'''(y) = −β(β+1)(β+2) Σ_{j≥0}[(y+j)^{−β−3} + (1−y+j)^{−β−3}] < 0. So Φ_1'' is strictly decreasing on (0,1).

*Trivial cases.* n = 1: then c_0 = m = 1, γ_0 = μ_0 = 1, λ = 1. n = 2: then c_0 = c_1 = m = ½, and
E(q_0) = ½Φ_1(q_0 − q_1) = 0 forces q_1 − q_0 = ½ (the only zero of Φ_1 in (0,1), by (P2), (P1)); λ = (½)/(½) = 1.

**Case n ≥ 3.** Let γ = γ_r = λm and R = {σ : σ ≢ r, r+1 mod n}. Every q_σ, σ ∈ R, has a lift in the open arc
(q_{r+1}, q_r + 1) of length 1 − γ; let x_σ = q_r + 1 − q_σ ∈ (0, 1 − γ) for that lift, so that q_{r+1} + 1 − q_σ = x_σ + γ.
The terms σ = r and σ = r+1 of E(q_{r+1}) − E(q_r) are m(Φ_1(γ) − 0) and m(0 − Φ_1(−γ)) = mΦ_1(γ). So E(q_{r+1}) = E(q_r)
reads
  (3.1)  2mΦ_1(γ) = Σ_{σ∈R} c_σ f(x_σ),   f(x) := Φ_1(x) − Φ_1(x+γ),  x ∈ (0, 1−γ).
On (0, 1−γ): f > 0 (P3); f(1−γ−x) = f(x) (P1); f'' = Φ_1''(x) − Φ_1''(x+γ) > 0 (P4), so f is strictly convex, hence
nonincreasing on (0, (1−γ)/2], f(x) = f(min(x, 1−γ−x)), and f(x) ≤ max(f(a), f(b)) for 0 < a ≤ x ≤ b < 1−γ.

*Virtual particles.* Order R by x: σ_1 = r−1, …, σ_{n−2} = r+2 (x increasing). Consecutive x's differ by a gap γ_s, s ≠ r,
which has ratio ≥ λ, i.e. γ_s ≥ λ(c_s + c_{s+1})/2; also x_{σ_1} = γ_{r−1} ≥ λ(c_{r−1} + m)/2 and
(1−γ) − x_{σ_{n−2}} = γ_{r+1} ≥ λ(m + c_{r+2})/2. For σ ∈ R put v_{σ,i} = x_σ + γ(i − (k_σ+1)/2), i = 1, …, k_σ (spacing γ,
mean x_σ, half-spread λ(c_σ − m)/2). Then: within one σ the spacing is γ; between the last point of σ_j and the first of
σ_{j+1} the distance is ≥ λ(c_{σ_j} + c_{σ_{j+1}})/2 − λ(c_{σ_j} − m)/2 − λ(c_{σ_{j+1}} − m)/2 = λm = γ; the first point is
≥ λ(c_{r−1}+m)/2 − λ(c_{r−1}−m)/2 = γ; the last is ≤ 1 − 2γ. So the N = Σ_{σ∈R} k_σ = K − 2 ≥ 1 virtual points
v_1 < … < v_N satisfy v_1 ≥ γ, v_{j+1} − v_j ≥ γ, v_N ≤ 1 − 2γ, hence
  jγ ≤ v_j ≤ 1 − γ − (N+1−j)γ   (1 ≤ j ≤ N),   and Kγ = (N+2)γ ≤ 1.
*Jensen.* f is convex and the v_{σ,i} have mean x_σ, so c_σ f(x_σ) = m k_σ f(x_σ) ≤ m Σ_i f(v_{σ,i}). With (3.1):
  (3.2)  2Φ_1(γ) ≤ Σ_{j=1}^N f(v_j).
*Packing bound.* Let i_j = min(j, N+1−j) ≤ (N+1)/2 = (K−1)/2. Then i_jγ ≤ (K−1)γ/2 ≤ (1−γ)/2, and for
y' = (N+1−i_j)γ = max(j, N+1−j)γ: min(y', 1−γ−y') ≥ min(i_jγ, 1−Kγ+i_jγ) = i_jγ. Hence, by convexity, symmetry and
monotonicity, f(v_j) ≤ max(f(jγ), f((N+1−j)γ)) = f(i_jγ) = Φ_1(i_jγ) − Φ_1((i_j+1)γ). Each i ≤ ⌊N/2⌋ occurs twice and, if N
is odd, i = (N+1)/2 once. Telescoping:
* N = 2J: Σ_j f(v_j) ≤ 2Σ_{i=1}^J [Φ_1(iγ) − Φ_1((i+1)γ)] = 2Φ_1(γ) − 2Φ_1(Kγ/2). With (3.2): Φ_1(Kγ/2) ≤ 0, and
  0 < Kγ/2 ≤ ½, so (P2) gives Kγ = 1.
* N = 2J+1: Σ_j f(v_j) ≤ 2Φ_1(γ) − Φ_1(aγ) − Φ_1(bγ), a = J+1, b = J+2, a + b = K. With (3.2): Φ_1(aγ) + Φ_1(bγ) ≤ 0. But
  Φ_1(aγ) + Φ_1(bγ) = Φ_1(aγ) − Φ_1(1−bγ) ≥ 0 because aγ ≤ 1 − bγ (Kγ ≤ 1) and Φ_1 is decreasing on (0,1) (P3), with equality
  only if aγ = 1 − bγ. So Kγ = 1.
In both cases λ = γ/m = Kγ = 1. ∎

*Consequence.* If the minimum is attained at some gap with both endpoint weights m, it equals 1 ≥ min{1/(1+m), λ_*};
otherwise it is attained at a gap with max(c_s, c_{s+1}) > m (all weights are ≥ m) and equals λ_*. ∎

*Remark (numerical evidence only, `code_blind_K/r3check*.py`).* For β ∈ {0.2, 0.5, 0.8} and 450 random integer weight
patterns with at least one heavy particle (exact reflectionless configurations, residual ≤ 1e−9), the minimal ratio was
never attained at a medium–medium gap; e.g. β = ½, k = (3,1,1,1,1): ratios (0.968, 1.047, 1.032, 1.047, 0.968). This agrees
with the stronger form. No proof uses it.

---

## R4. The reduction — PROVED

### R4.1 Theorem ND holds for every minimizer (the check requested)

The statement of Theorem `thm:ND` says "there is T ∈ 𝒯, a minimizer …", but its proof (§`subsec:NDproofs`) begins
"Let T ∈ 𝒯 minimize 𝓘 (Lemma rearr) and ν = T_#ν_⋆": Lemma `lem:rearr` is used only to know that minimizers exist. Line by line:
(i) uses Lemma `lem:rearr`(a) (any T ∈ 𝒯) and Proposition `prop:minrefl` (hypothesis: T minimizes 𝓘); (ii) uses Lemma
`lem:nomerge` (hypothesis: T minimizes 𝓘; its proof uses Proposition `prop:minrefl` and Theorem IP\* for T_#ν_⋆ and compares
𝓘(T) with 𝓘(T̃), 𝓘(T_δ), using only minimality of T); (iii) uses Lemma `lem:nomerge` and Lemma `lem:rearr`(a); (iv) uses (i),
(ii), IP\* and (★); (v) uses (iv), Lemma `lem:countable` and IP\*. No step uses a property of T other than minimality (no
normalization, no uniqueness, no selection). **Hence (i)–(v) hold for every minimizer T of 𝓘**, and, by the remark after the
proof, (i), (ii) and the first statement of (iii) hold for every minimizer without (★) and without (ν_⋆)_na ≠ 0 (for any
1-periodic locally finite ν_⋆ ≠ 0). [For a discrete ν_⋆^{(n)}: (iii) gives ν_na = T_#(ν_⋆^{(n)})_na = 0.]

### R4.2 Proof of (a)

*Hypotheses of R2(a).* P = set of atoms of ν_⋆: countable, P + 1 = P, w_{p+1} = w_p > 0 by periodicity. There are infinitely
many atoms in [0,1): otherwise some open interval between consecutive atoms would have positive μ-mass (μ ≠ 0 has no atoms),
contradicting (★). With the enumeration (p_i) of P ∩ [0,1), Σ_{p∈(P∖P_n)∩[0,1)} w_p = Σ_{i>n} w_{p_i} → 0 (tail of a series
with sum ≤ M_⋆). μ_n is 1-periodic and locally finite, μ_n|_{[0,1)} = Σ_i μ(I_{n,i}) δ_{x_{n,i}}, and for continuous 1-periodic φ
with modulus of continuity ω_φ, |∫_{[0,1)} φ dμ_n − ∫_{[0,1)} φ dμ| ≤ Σ_i ∫_{I_{n,i}} |φ(x_{n,i}) − φ| dμ ≤ ω_φ(2^{−n}) μ([0,1)) → 0.
So R2(a) applies: (along a subsequence) T_n → T, T minimizes 𝓘, and ν_n → ν = T_#ν_⋆ weakly on 𝕋 (and vaguely on ℝ).

*Structure of ν_n.* ν_⋆^{(n)} ≠ 0 is purely atomic, with finitely many distinct atoms per period (p_1, …, p_n and the
x_{n,i}, which are not atoms of ν_⋆, one per interval I_{n,i}). By R4.1, (ii)–(iii) for the minimizer T_n: T_n is injective on
the atoms, the atoms of ν_n are their images with the same weights, and ν_n has no non-atomic part. T_n being nondecreasing,
ν_n is a discrete configuration Σ_r c_r Σ_j δ_{q_r+j} with total mass M_n := Σ_r c_r = Σ_{i≤n} w_{p_i} + μ([0,1)) ≤ M_⋆, and it is
k-reflectionless by (i).

*PLG for ν_n.* (DG_κ) means γ_s ≥ κμ_s/M_n for all s. Let t = q_0 (relabel) and 0 < ρ ≤ 1. The atoms in (q_0, q_0 + ρ) are
q_1, …, q_j (lifted indices; q_0 + 1 is excluded since ρ ≤ 1), and
ρ > q_j − q_0 = Σ_{i=0}^{j−1} γ_i ≥ (κ/M_n) Σ_{i=0}^{j−1} (c_i + c_{i+1})/2 ≥ (κ/(2M_n)) Σ_{i=1}^{j} c_i = (κ/(2M_n)) ν_n((q_0, q_0+ρ)).
The same holds on (q_0 − ρ, q_0). Hence ν_n({0 < |τ − t| < ρ}) ≤ (4M_n/κ)ρ ≤ (4M_⋆/κ)ρ for every t ∈ supp ν_n (= the set of
atoms): ν_n satisfies PLG(4M_⋆/κ).

*Conclusions.* By R2(b), ν satisfies PLG(4M_⋆/κ); by R1, ν satisfies (H1) and ν_na ≤ (4M_⋆/κ) m_1. T minimizes 𝓘, so ν is
k-reflectionless (Proposition `prop:minrefl`). By R4.1, Theorem ND (iii) and (v) hold for this T: ν|_{A''} = ν_na and
ν_na([x, x+1)) = μ([0,1)) for all x; hence ν(A'' ∩ [0,1)) = ν_na([0,1)) = μ([0,1)) > 0. ∎

### R4.3 Proof of (b)

ν_⋆ is 1-periodic, locally finite (ν_⋆([0,1)) = 2 = M_⋆), μ = m_1 ≠ 0, and (★) holds: an interval of positive length contains
a point of ℚ + ℤ, which is an atom; a degenerate interval of positive mass is an atom. Enumerate the atoms in [0,1) as
r_1, r_2, … (weights 2^{−1}, 2^{−2}, …). Then ν_⋆^{(n)} has per period the atoms r_1, …, r_n (weights 2^{−j} = 2^{n−j}·2^{−n})
and the 2^n medium points x_{n,i} (weights μ(I_{n,i}) = 2^{−n}), and ν_n has their images under T_n, with the same weights
(R4.1); M_n = 2 − 2^{−n} = (2^{n+1} − 1)2^{−n}. Normalize: ĉ_s = c_s/M_n
= k_s m' with m' = 1/(2^{n+1}−1), integers k_s ≥ 1, Σ k_s = 2^{n+1} − 1 =: K' ∈ ℤ. Ratios are scale invariant by definition, and
k-reflectionlessness is invariant under ν ↦ aν (ℓ_{aν}(g) = a²ℓ_ν(g); equivalently Corollary `cor:periodic` is homogeneous),
so R3 applies to the normalized ν_n (k-reflectionless by (i) of R4.1). The particles of normalized weight > m' are exactly the
T_n(r_j), j < n (T_n(r_n) has weight 2^{−n}, i.e. normalized m'). By (LG_κ), λ_* ≥ κ, and 1/(1+m') = (2^{n+1}−1)/2^{n+1} ≥ ¾
for n ≥ 1. R3 gives min ratio ≥ min{1/(1+m'), λ_*} ≥ min{¾, κ}: (DG_{min(κ,3/4)}) holds for every ν_n. (With the stronger
form of R3 even (DG_{min(κ,1)}).) Part (a) then gives a k-reflectionless ν satisfying (H1) with ν(A'' ∩ [0,1)) = 1 > 0. ∎

---

## R5. Straddle characterization — PROVED

Let ν ≠ 0 be 1-periodic and locally finite; regard it as a finite measure on 𝕋 (ν(𝕋) = ν([0,1)) > 0).

**Finiteness.** By (eq:Phinbound) of Lemma `lem:potential`, |Φ_1(z)| |z|_ℤ ≤ 2|z|_ℤ^{1−β} + C_0|z|_ℤ ≤ 2 + C_0 (and the product
is 0 for z ∈ ℤ), so 𝒲_ν ≤ (2 + C_0) ν(𝕋)² < ∞. The set {(u,v,p) : p ∈ Λ(u,v)} ⊂ 𝕋³ is Borel (defined by strict inequalities
between continuous functions of local lifts), and the length of Λ(u,v) is |u−v|_ℤ when |u−v|_ℤ < ½ and 0 otherwise; since
Φ_1(±½) = 0 (Lemma `lem:periodic`(ii)), |Φ_1(u−v)| |Λ(u,v)| = |Φ_1(u−v)| |u−v|_ℤ for all u, v. By Tonelli,
∫_𝕋 X(p) dp = 𝒲_ν < ∞; so X ∈ L¹(𝕋), X ≥ 0, finite a.e.

**The identity.** Let G be 1-periodic and Lipschitz with constant L; G is absolutely continuous with |G'| ≤ L a.e. Fix
x, y ∈ [0,1) and let z ∈ (−½, ½] with z ≡ x − y (mod 1). If |x−y|_ℤ ∈ {0, ½}, then Φ_1(x−y) = 0 (Lemma `lem:periodic`(i),(ii))
and Λ = ∅, so both Φ_1(x−y)(G(x) − G(y)) and |Φ_1(x−y)| ∫_Λ G' vanish. If 0 < z < ½: G(x) − G(y) = G(y+z) − G(y) = ∫_{(y,y+z)} G'
= ∫_𝕋 G'(p) 1[p ∈ Λ(π x, π y)] dp and Φ_1(x−y) = Φ_1(z) > 0. If −½ < z < 0: G(x) − G(y) = −∫_{(y+z,y)} G' = −∫_Λ G' and
Φ_1(z) < 0 (Lemma `lem:periodic`(iii)). In all cases
  Φ_1(x−y)(G(x) − G(y)) = |Φ_1(x−y)| ∫_𝕋 G'(p) 1[p ∈ Λ(x,y)] dp.
The function (x,y,p) ↦ |Φ_1(x−y)| |G'(p)| 1[p∈Λ(x,y)] has integral ≤ L𝒲_ν < ∞ against ν⊗ν⊗dp, so Fubini gives
  Π_ν(G) = ∫_𝕋 G'(p) X(p) dp.   (5.1)

**(b) ⇔ (c).** If X = 𝒲_ν a.e., then Π_ν(G) = 𝒲_ν ∫_0^1 G' = 𝒲_ν(G(1) − G(0)) = 0. Conversely, assume (b). For a Borel set
B ⊂ [0,1), h = 1_B − |B| (extended 1-periodically) is bounded with ∫_0^1 h = 0, so G(x) = ∫_0^x h is 1-periodic and Lipschitz
with G' = h a.e.; (5.1) gives ∫_B X = |B| ∫_𝕋 X = |B| 𝒲_ν for every Borel B. Hence X = 𝒲_ν a.e.

**(b) ⇒ (a)** is Lemma `lem:periodiccrit`.

**(a) ⇒ (b).** The proof of Lemma `lem:periodiccrit` (Steps 1–3; Step 1 needs only a point a with ν({a}) = 0, which exists)
shows, for every 1-periodic locally finite ν and every g ∈ Lip_c(ℝ) with ∫ g dν = 0, that ℓ_ν(g) = lim_N D_N =
−½ Π_ν(G_g), G_g = Σ_{j∈ℤ} g(·+j); the hypothesis Π_ν ≡ 0 enters only in its last equality. Let ν be k-reflectionless and G
1-periodic Lipschitz. Put c = ∫_{[0,1)} G dν / ν([0,1)) and χ(x) = max(0, 1 − |x|), so χ ∈ Lip_c and Σ_j χ(x+j) = 1 for all x.
Let g = (G − c)χ ∈ Lip_c. Then G_g = (G − c) Σ_j χ(·+j) = G − c, and by periodicity
∫ g dν = ∫_{[0,1)} (G − c) Σ_j χ(·+j) dν = ∫_{[0,1)} (G − c) dν = 0. Hence Π_ν(G) = Π_ν(G − c) = −2ℓ_ν(g) = 0 (Π_ν only sees
differences of G). ∎

So (a) ⇔ (b) ⇔ (c), and (5.1) holds for every 1-periodic Lipschitz G.

---

## R6 (optional). An atom gap is controlled by the non-adjacent gaps — PROVED

Setting of R3 (Σ c_s = 1, so ratios are γ_s/μ_s). q_r has weight W = (2p−1)m, q_{r±1} weight m; γ := γ_r = λμ_r = λpm;
γ_{r−1} ≥ λμ_{r−1} = λpm = γ; every gap s ∉ {r−1, r} has γ_s ≥ λ'μ_s. Put h = λ'm. (The hypotheses λ ≤ λ' ≤ 1 are not needed.)

*n = 2* (then q_{r−1} = q_{r+1}, W + m = 1): E(q_r) = mΦ_1(q_r − q_{r+1}) = 0 forces γ = ½, so λ = 1/(2pm) = 1/(W+m) = 1 ≥ ¼.

*n ≥ 3, λ < ¼.* Then γ < pm/4 ≤ ⅛, because pm = (W+m)/2 ≤ ½. As in R3, E(q_{r+1}) = E(q_r) reads
  (6.1)  (W + m)Φ_1(γ) = Σ_{σ∈R} c_σ f(x_σ),
with R, x_σ ∈ (0, 1−γ) and the convex, symmetric, positive f of R3 (the σ = r term is now WΦ_1(γ)). Let c_0 = (1−γ)/2; f is
nonincreasing on (0, c_0]. The point y_0 := x_{r−1} = γ_{r−1} ≥ γ has weight m. For σ ∈ R' = R∖{r−1} spread c_σ into k_σ virtual
points of weight m with spacing h and mean x_σ. Exactly as in R3 (now all the gaps involved have ratio ≥ λ'): the virtual
points v and y_0 are mutually ≥ h apart, every v is ≥ y_0 + h, and every v is ≤ 1 − γ − h (gap r+1 has ratio ≥ λ'; if
R' = ∅, then 1 − γ − y_0 = γ_{r+1} ≥ λ'm = h). Jensen gives
  (6.2)  (W + m)Φ_1(γ) ≤ m [f(y_0) + Σ_v f(v)].
*Riemann sums.* Points in (c_0, 1−γ): their distances w = 1−γ−v to the right end are ≥ h and mutually ≥ h apart, so the i-th
smallest is ≥ ih, and f(v) = f(w) ≤ f(ih) ≤ (1/h)∫_{(i−1)h}^{ih} f (f nonincreasing on (0, c_0], integrable at 0); these
intervals are disjoint in [0, c_0]. Points v ≤ c_0: the i-th one (from the left) is ≥ y_0 + ih ≥ γ + ih, so
f(v) ≤ f(γ+ih) ≤ (1/h)∫_{γ+(i−1)h}^{γ+ih} f, disjoint intervals in [γ, c_0]. For 0 ≤ a ≤ c_0,
∫_a^{c_0} f = ∫_a^{a+γ} Φ_1 − ∫_{c_0}^{c_0+γ} Φ_1 = ∫_a^{a+γ} Φ_1, since Φ_1(1−y) = −Φ_1(y) kills the integral over
((1−γ)/2, (1+γ)/2). Hence the left points contribute ≤ (1/h)∫_γ^{2γ}Φ_1 and the right points ≤ (1/h)∫_0^{γ}Φ_1.
*The point y_0.* If y_0 ≤ c_0, then f(y_0) ≤ f(γ) = Φ_1(γ) − Φ_1(2γ) < Φ_1(γ) (2γ < ½). If y_0 > c_0, then all points are in
(c_0, 1−γ), and y_0 is simply included in the right Riemann sum (it is ≥ h from the right end and from the v's), so
m[f(y_0) + Σ_v f(v)] ≤ (m/h)∫_0^γ Φ_1. In both cases (6.2) gives
  WΦ_1(γ) ≤ (m/h) ∫_0^{2γ} Φ_1 = (1/λ') ∫_0^{2γ} Φ_1,
and with m = γ/(λp): λ ≥ λ' ((2p−1)/p) γΦ_1(γ)/∫_0^{2γ}Φ_1 = λ'(2 − 1/p) ρ_2(γ_r) (∫_0^{2γ}Φ_1 > 0 as 2γ < ½).
So λ ≥ min{¼, λ'(2 − 1/p)ρ_2(γ_r)}.

*Explicit ρ_β.* For y ∈ (0,1), Φ_1(y) = y^{−β} − Σ_{j≥0}[(1−y+j)^{−β} − (1+y+j)^{−β}] ≤ y^{−β} (rearranging the absolutely
convergent series of Lemma `lem:periodic`(i); each bracket is positive), so ∫_0^{2γ}Φ_1 ≤ (2γ)^{1−β}/(1−β). For γ ∈ (0, ⅛],
all terms of the series for Φ_1(γ) are positive, so Φ_1(γ) ≥ γ^{−β} − (1−γ)^{−β} ≥ γ^{−β}(1 − 7^{−β}). Hence
  ρ_2(γ) ≥ ρ_β := (1 − β)(1 − 7^{−β}) 2^{β−1} > 0   for 0 < γ ≤ ⅛. ∎

