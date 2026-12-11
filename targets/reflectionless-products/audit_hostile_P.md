# Hostile audit P — constructor_P.md (sixteenth pass): (H1-loc) at a finite end of the support

Curated by Paata Ivanisvili

Auditor: hostile auditor P, 2026-12-11. Audited version: `constructor_P.md`, md5 `f4a811a525f579a6c3854e97f2e47b5f` (version 2,
346 lines), against `paper/reflectionless-products/main.tex` (version 13). Labels and markers (unmarked / †) are those of the paper.
`blind_statements_P.md` and any blind reconstruction of P were not opened. Scratch code: `code_hostile_P/`. Time box 45 min.

## Verdict summary

| Claim | Verdict |
|---|---|
| §1 set-up (x ∉ A, F(x) > 0, good window) | VALID |
| P.1 (edge straddle bounds, weights, growth, far pairs, band criterion) | VALID (one cosmetic remark) |
| P.2 (counting criterion) | VALID WITH FIXES (F2.1, F2.2; both in the "sufficient condition" sentences) |
| P.3 ((E2) no stragglers; uniform convergence on (0,u]) | VALID |
| P.4 (Π(α) ≤ F(α)) | VALID (numerically sharp: equality at a model soft edge) |
| Lemma P.7 (constant field + two one-sided pushes finite ⇒ ν₀ = 0) | VALID (numerically confirmed on the Martin kernels) |
| P.8 ((E1′), f_eq = O((t−α)^{β/2})) | VALID |
| Theorem P.5 (H1-loc at a finite end in A′; hence (H1) for every k-reflectionless ν) | VALID WITH FIXES (F5.1–F5.3; none touches the proof of (H1-loc)) |
| P.6 (self-similar ⇒ (H1); Theorem S without (H1)) | VALID |
| `code_P/softedge.py` | REPRODUCED (β = 0.5 table matches digit for digit) |

**No fatal error found.** The proof of "(H1-loc) at x = inf S ∈ A′" survives a line-by-line check, including the two new edge facts
(E2) = P.3 and (E1′) = P.8 and every place where the interior proofs (thm:densitywindow, lem:semidiscrete†, thm:onesidedgap,
prop:onesided) used mass of ν on the left of the window. **Statement established by this audit: every k-reflectionless measure
satisfies (H1).** The protocol still requires an independent blind reconstruction before the paper may state it as confirmed.
**Required correction of a consequence (F5.1):** it is *not* true that "(H1) can be dropped from every statement of the paper that
assumes it". It can be dropped exactly where (H1) is imposed on a measure that is k-reflectionless. Where (H1) is a hypothesis on a
general measure it cannot be dropped, and Proposition G (t₊^{β/2−1}dt) is a counterexample in each case (details in F5.1).

## 1. Set-up (constructor §1)

Checked: x ∈ A′ ∖ A by thm:IPs; ν((−∞,x]) = 0; ν((x,p)) > 0 for all p > x. F(x) > 0: for τ ∈ S ∩ Ω, τ ≥ x, so
W_ν(x) = W^Ω(x) − ∫_Ω(τ−x)^{−β}dν (eq:field, eq:WOmega, ν({x}) = 0), the integral is finite (x admissible, thm:Ts(i)) and positive,
and W_ν(x) ≥ c (thm:Ts(i)). Hence F(x) = W^Ω(x) − c > 0. Also W^Ω on [a,b] does not depend on a < x (ν has no mass in (−∞,x)), so
the order of choices (b first, then a < x − 1 − M₀ with M₀ = M₀(m_Ω)) in the set-up of P.5 is consistent.

Cosmetic: when inf S > −∞, automatically sup S = +∞ (S bounded would make ν finite, hence a single atom by Theorem F). So
E_ν has at most one point, and "the mirror case x = sup S" is always the *other* sign case, never simultaneous. Harmless.

## 2. P.1 — VALID

(a) lem:windowstraddle(iii) holds at every p ∈ (a,b) (stated so in the paper). Z_Ω(t) = ∫_{[x,t)}F dν ≤ F(x)ν([x,t)) since F is
decreasing and F(x) > 0 (where F < 0 the integrand is still ≤ F(x)). (b) From lem:atomid: w_pL(p) = Z_Ω(p) − X_Ω(p) ≤ Z_Ω(p),
X_Ω ≥ 0. L(p) over (a,p) equals the integral over [x,p). (c) L(p) ≥ (p−x)^{−β}ν([x,p)) and ν([x,p)) > 0. (d) The straddling pairs
y ∈ [x,t), y′ ∈ (t,2t−x] lie in Ω when t ≤ (x+b)/2, and y′−y ≤ 2(t−x); the dyadic sum needs r2^{−j} ≤ b−x, i.e. r ≤ b−x. Correct.
(e) For y′−x > 2(y−x): y′−y > (y′−x)/2; then (d) with ρ = (y′−x)/2. The stated constant 2^βF(x)/(1−2^{−β}) is larger than
needed (F(x)/(1−2^{−β}) suffices) — harmless.
Band criterion: the near pairs with y′−x ∈ [r2^{−j}, r2^{−j+1}) have y−x ≥ r2^{−j−1}, so they lie in B_j × B_j; each pair lies in at
most two bands. Correct. Remark: the parenthetical "each E(B_j) < ∞ by cor:H1compact" is not needed for the "iff"; and it needs B̄_j
to avoid E_ν, which holds (E_ν = {x} by the cosmetic remark of §1).

## 3. P.2 — VALID WITH FIXES

The main bound E((x−r,x+r)) ≤ 4F(x)Σ_I + 2Mν(Ω) + E_na(I) is correct: atom–anything pairs ≤ Σw_p(L+R) (I ⊂ (a,b]), twice by
symmetry; L+R ≤ 2L + M by lem:atomid (L − R = −F(p)); P.1(b); Σw_p ≤ ν(Ω). The Tonelli identity Σ_I = ∫_I N′dν and the dyadic bound
via P.1(d) are correct for γ < β.

* **F2.1.** "For atoms p₁ > p₂ > … → x (no other accumulation point in I) it reads Σ_i i w_i < ∞" is wrong when ν_na ≠ 0 near x:
  ν([x,p_i)) = Σ_{l>i}w_l + ν_na([x,p_i)), so the condition reads Σ_l (l−1)w_l + Σ_i ν_na([x,p_i)) < ∞. Fix: add the second sum
  (by Step A of P.5 it is ≤ C₀Σ_i(p_i − x)), or assume ν_na = 0 near x.
* **F2.2.** "it holds if p_i − x ≤ C i^{−1/γ} with γ < β (by P.1(c))": the pointer is wrong. P.1(c) alone (w_i ≤ F(x)(p_i−x)^β)
  gives Σ i w_i < ∞ only for γ < β/2. The claim is true for γ < β by the route stated in the proof (N(t) ≤ C′(t−x)^{−γ}, then
  P.1(d)). Fix: replace "(by P.1(c))" with "(by the bound on N(t) and P.1(d))".

P.2 is superseded by P.5 and is not used in it, so these fixes do not affect the main result.

## 4. P.3 — VALID

* Weak convergence μ_n → μ_eq on [a,b] from pointwise R_n → Q_eq (lem:windoweq(d), unmarked) by dominated convergence. OK.
* Upper bound: q₁ ≤ R_n(u) → Q_eq(u) ↓ α. OK.
* (4.1)–(4.2): for t < α ≤ y, (V_β*μ_eq)′(t) = ∫(y−t)^{−β}dμ_eq (differentiation under the integral, y − t ≥ α − t > 0), U_Ω′ = −F, so
  P′ = Π − F on [a,α). P is strictly convex on [a,α] (V_β(·−y) convex on (−∞,y], U_Ω strictly convex) and continuous on [a,b],
  P ≥ ℓ = P(α), hence P′ < 0 on [a,α). δ_ε > 0 is a minimum of a positive continuous function on a compact set. α > a is
  prop:edgewall† (re-checked in §8 below). OK.
* (4.3) re-derived: forces f_i ≤ c for i ∈ I_t (q_i < t < α < b, strict order, only q₁ can equal a), internal pairs cancel by
  oddness of k, cross pairs have k(q_i−q_l) = −(q_l−q_i)^{−β}. The direction of the inequality is right (F > 0 pushes right,
  the right group repels to the left).
* The adversarial case "one straggler of vanishing mass c₁ → 0" (compatible with weak convergence) is excluded because the
  inequality is per unit mass: if I_t = {1}, then Φ_n(t) = 0 and δ_ε − η_n ≤ 0, a contradiction. The argument does not rely on mass.
* Splitting of l ∉ I_t: for q_l ≥ α − ε/2 and q_i ≤ α − ε, q_l − q_i ≥ ε/2, so (q_l−q_i)^{−β} = φ_{q_i}(q_l), and ∫φ_s dμ_eq = Π(s) for
  s ≤ α − ε/2. Arzelà–Ascoli: {φ_s} is uniformly bounded and uniformly Lipschitz, hence precompact in C[a,b], and weak convergence of
  measures of fixed mass m_Ω is uniform on compact subsets of C[a,b]. OK.
* Integration over t: only q_l ∈ (α−2ε, α−ε/2) contribute, each at most c_l∫₀^{2ε}u^{−β}du; portmanteau on the closed set
  [a, α−ε/2] with μ_eq([a,α−ε/2]) = 0. OK.
* Uniformity: max(A,B) − min(C,D) ≤ |A−B| + (B−D) + |C−D| with A = R_n(u′), B = Q_eq(u′), C = q₁, D = α. OK.
* The derived ε₀(h) → 0 (sup over all partitions of mesh ≤ h) follows by contradiction from P.3, which holds for every sequence of
  partitions with mesh → 0. OK.

## 5. P.4 — VALID

Π(t) ≤ F(t) for t < α by (4.2); (y−t)^{−β} ↑ (y−α)^{−β} for y > α as t ↑ α, μ_eq({α}) = 0, monotone convergence; F continuous.
**Numerics** (`code_hostile_P/test_P7_P4.py`, `check_lambda_b08.py`): for f = (1−y²)^{β/2} on (−1,1), (k*f)(t) = λt (equilibrium for
U = λt²/2, soft edges at ±1) and Π(−1) = λ = F(−1) to 13–15 digits (β = 0.5: 2.22144146908; β = 0.8: 2.6426127993553, closed form
2σπ/sin(πσ)). So P.4 is sharp: equality holds at a soft edge (P′ is continuous at α there), and strict inequality holds left of α
(F − Π = 0.0589, 0.235, 0.950 at t = −1.001, −1.01, −1.1 for β = 0.8).

## 6. Lemma P.7 — VALID

* Tonelli/Fubini: ∫_c^{c+s}∫|t−y|^{−β}dν₀dt ≤ ν₀(ℝ)·2s^{1−β}/(1−β) < ∞. G is finite a.e. OK.
* For y ∈ (c,c+2s): |I_s(y)| ≤ 2(s/2)^{1−β}/(1−β) ≤ 2s^{1−β}/(1−β). For y ≥ c+2s and t ∈ (c,c+s): t − y < 0, k(t−y) = −(y−t)^{−β},
  s^{−1}|I_s(y)| ≤ (y−c−s)^{−β} ≤ 2^β(y−c)^{−β} (as y − c − s ≥ (y−c)/2), and s^{−1}|I_s(y)| → (y−c)^{−β}. The near part is
  ≤ (2^{1+β}/(1−β))∫_{(c,c+2s)}(y−c)^{−β}dν₀ → 0 since R₀ < ∞. Dominated convergence for the far part. So c₀ = −R₀. Mirror: on
  (d−s,d), y ≤ d−2s gives k(t−y) = +(t−y)^{−β}, so c₀ = +L₀. Hence R₀ = L₀ = 0 and ν₀ = 0. Every step checked.
* Each half only needs its own integrability condition, so the lemma in fact proves: R₀ < ∞ ⇒ c₀ = −R₀, and L₀ < ∞ ⇒ c₀ = +L₀.
* **Numerical test of exactly these two identities** on the Martin kernels of (−1,1), σ = β/2 (the measures that *do* have a constant
  field on an interval and vanish outside it): for u_d = (1+y)^σ(1−y)^{σ−1} (R₀ = π/sin πσ < ∞, L₀ = ∞) the field is constant and
  equals −R₀ (β = 0.5: −4.442879… at six points vs R₀ = 4.442880; β = 0.8: −3.30326… vs 3.30327). For u_c = (1+y)^{σ−1}(1−y)^σ it
  equals +L₀. For (1−y²)^{σ−1} = (u_c+u_d)/2 the field is 0 and R₀ = L₀ = ∞ (P.7 not applicable, as it must be). Control: u = 1
  has a non-constant field. The Remark after P.7 (the hypotheses exclude exactly the Martin kernels) is therefore accurate.

## 7. P.8 — VALID

* (i) eq:WOmega: W_{μ̃}(t) = W^Ω(t) + (k*μ_eq)(t) + C with C = ∫_Ω k(−τ)1_{|τ|>1}dν − ∫k(−τ)1_{|τ|>1}dμ_eq finite. From the proof of
  lem:windoweq(c) (unmarked): P′ = −k*μ_eq + c − W^Ω in D′(a,b) and P = ℓ on U = (α,α′), so k*μ_eq = c − W^Ω a.e. on U, and
  W_{μ̃} = c + C a.e. on U. μ̃ = μ_eq + ν|_{(b,∞)} is locally finite with restricted growth, which is the standing assumption of
  lem:derivative and of Section 13 (line 1845); by lem:derivative(b), ∫Lφ dμ̃ = −∫W_{μ̃}φ′ = 0 for φ ∈ C_c^∞(U). OK.
* (ii) The first two paragraphs of the proof of lem:dirichlet† re-checked line by line with ν → μ̃, O = (α,α+h), U = (α,α′):
  lem:weyl (unmarked, for any σ-harmonic locally finite measure with restricted growth) gives ρ = f_eq on U (U ⊂ Ω since
  a < α < α′ ≤ b); lem:edge gives μ̃({α}) = μ̃({d}) = 0; I_ε = (α+ε, α+h−ε) has Ī_ε ⊂ U; Fatou gives ρ ≥ h_O. Second paragraph:
  c = α is a gap endpoint for every η (μ̃ = 0 on (−∞,α)), so χ_c = 0; d = α+h ∈ U with [d−2κ,d+2κ] ⊂ U for 4κ < h and α+3h < α′;
  g_far is carried by ℝ∖(c−η′, d+η′); lem:ext(b) needs only ∫(1+|y|)^{−1−β}dg_far < ∞ (restricted growth); lem:ext(c) applies to
  G_d = χ_dρ ∈ C_c(ℝ). (H1) appears only in the third paragraph (via lem:pointwise and Theorem F), which P.8 replaces. OK.
* ν₀ = (f_eq − h_O)1_O dt ≥ 0 is the difference of two measures σ-harmonic on O; σ-harmonicity is linear. lem:derivative(b) applied
  to the finite compactly supported ν₀ gives W_{ν₀} a.e. constant on O; G = W_{ν₀} + const. OK.
* (iii) ν₀ ≤ μ_eq|_O (h_O ≥ 0), R₀ ≤ Π(α) < ∞ (P.4); L₀ < ∞ because f_eq is bounded on [α+h/2, α+h] and (d−y)^{−β} ≤ (h/2)^{−β} on
  (α, α+h/2). Lemma P.7 gives f_eq = h_O on O. OK.
* (iv) Kernel bounds re-derived: for t ∈ (c,c+h/2), y > d: d − t ≤ h, y − c = (y−d)+h ≥ max(h, y−d), y − t ≥ max(h/2, y−d). This
  gives 2c_βh^{−1}(t−c)^σ(y−d)^{−σ} on (d,d+h) and c_βh^σ(t−c)^σ(y−d)^{−1−β} beyond. The data of h_O lie in (d,∞), with bounded
  density f_eq on (α+h, α+2h) ⊂ (α, α′−h), and with restricted growth beyond. So f_eq(t) ≤ C′(t−α)^{β/2}. OK.
* The exponent β/2 agrees with the classical soft edge of 1-D Riesz gases with kernel −|z|^{1−β} (density (R²−t²)^{(s′+1)/2} with
  s′ = β−1), and with the numerics of `code_P`.

## 8. Theorem P.5 — VALID WITH FIXES

Every use in the interior proofs of "mass of ν on the left of the window" was located and checked.

* **Set-up.** u₂ < m_Ω, u₃ < m_Ω, C₀ = sup_{(α,Q_eq(u₃)]} f_eq < ∞ by P.8 and the continuity of f_eq on (α,α′) (lem:windoweq(c)).
  ε₀(h) → 0 by P.3. OK.
* **Step A** (rerun of thm:densitywindow). In the original proof, u₁ > 0 serves only to make 𝒰 compact in (0,m_Ω), which gives
  ε(h) → 0 (lem:windoweq(d)) and C_* < ∞. These are replaced by P.3 and P.8. Step 2 uses thm:mergewindow, which holds for every
  good window and every partition with N ≥ 3 cells (proof read: regularization by εV_β(·−a)+εV_β(·−b), Theorem HMwindow for any
  exterior measure λ ≠ 0 on (−∞,a] ∪ [b,∞)). No two-sided mass is needed, and possible particles at the wall a are covered.
  Step 3: u″ ∈ (u₂,(u₂+m_Ω)/2) ⊂ 𝒰₀ (since (u₂+m_Ω)/2 < u₃), Q(u″) ≥ b′+δ, and the case s = 0 uses Q_eq(0) := α and
  q^{0,n}_{i₁} = R(u) ≤ Q_eq(u) + ε_n for u ↓ 0 in the first cell. μ_eq([Q_eq(s),Q_eq(s′)]) = s′ − s also for s = 0. Step 4 is unchanged.
  Particles of q^n in (a,x) (stragglers) are allowed by the argument: the bound μ^u_n(G) ≤ C₀(|G| + 2r′(n+1)ε_n) counts them. OK.
* **Step B** (rerun of thm:onesidedgap through lem:semidiscrete† and lem:pinned†). The uses of ν((a,a′−δ)) > 0 in the paper are:
  (1) J ⊂ 𝒰 with cells of 𝒫_n on both sides of J; (2) ε(2h_k) on 𝒰 in lem:semidiscrete(b); (3) Step 4, second alternative.
  (1): J ⊂ (ν([x,p_j)) − 2m_n, F_Ω(p_j) + 2m_n) ⊂ 𝒰₀ for large n. A cell left of J exists for large n: either an atom cell J_i^{(n)},
  i ≤ n, lies left of J, or the piece (0, ν([x,p_j))) has length ≥ m_n and is split into unit cells. (2): the cells of 𝒫_k^0 have
  length ≤ 2h_k, so the bound ε₀(2h_k) holds on 𝒰₀ ⊃ J, and [Q_eq(s),Q_eq(s′)] ⊂ K̄₀. (3): ν((p−e,p) ∩ (a,b]) = 0 together with
  ν((−∞,a]) = 0. lem:semidiscrete(a),(c),(d) and lem:pinned use no two-sided mass. lem:pinned(i) allows entries below a, which
  occur when the configuration ρ is shifted to the left. lem:semidiscrete(c) handles x_L = a, because the variational inequality
  P_J ≥ λ on [x_L,x_R] does not see the wall. OK.
* **Step C** (prop:onesided(b), first inequality, and (c) on (a,b′)). Only lem:atomid, ν_na ≤ C₀m₁ on (a,b′), the disjointness of the
  E_p, E_p ⊂ (a,∞) for right-type atoms, and the Tonelli bound for left-type atoms (whose E_p may extend below a, where ν = 0) are
  used. OK.
* **Conclusion.** r = min(x−a, b′−x); reflection for x = sup S (k odd); cor:H1compact; single atoms trivially satisfy (H1). OK.

**† inputs.** The constructor does not re-prove lem:pinned†, lem:semidiscrete† or prop:edgewall†; it uses them. This audit re-read
all three proofs in full, in the form used: pinned (i),(ii); semidiscrete (a)–(d), including the merging chain with N ≥ 3 and the
outer-regularity step; edgewall, including W_ν strictly decreasing on (−∞,x), U_Ω′ ≤ −c₀ on [a,x−1], the Hölder bound
|V_β(z)−V_β(z′)| ≤ |z−z′|^{1−β}/(1−β) and the threshold d > M₀. No error was found. So each now has two checks in the form used
(the paper's single check and this audit). The first two paragraphs of the proof of lem:dirichlet† were checked in §7.

Fixes (none affects the proof of (H1-loc)):
* **F5.1 (overclaim in Remark (3) of §5; also the task's paraphrase "all (H1)-conditional results become unconditional").**
  Theorem P.5 gives "k-reflectionless ⇒ (H1)". So (H1) can be dropped only from statements in which it is imposed on a
  k-reflectionless measure, e.g. Theorems S and V and the statements listed at main.tex l.557. It **cannot** be dropped where (H1) is
  a hypothesis on a general measure. In each of the following cases ν = t₊^{β/2−1}dt (Proposition G: W_ν = 0 on (0,∞), not
  k-reflectionless) is a counterexample to the version without (H1):
  * the converse direction of lem:pointwise ("W_ν constant ν-a.e. ⇒ k-reflectionless");
  * the last sentence of lem:HS ("if ν satisfies (H1) then a = 0");
  * Remark V(b);
  * lem:dirichlet for a general σ-harmonic ν (with O = (0,1), c = 0 a gap endpoint: (a)–(b) would force ν = O(x^σ) near 0).

  Required rewording: "every statement of the paper that assumes (H1) **for a k-reflectionless measure** holds without it."
* **F5.2 (Step B(1), wording).** The reason cells exist on the left of J should be stated as in the bullet above. As written,
  "F_Ω(p_j−) = ν([x,p_j)) > 0" is necessary but the deduction is left implicit.
* **F5.3 (status bookkeeping).** thm:onesidedgap is unmarked in the paper because its blind reconstruction used a *different* route
  (rem:blindR3). The edge rerun follows the write-up route through lem:semidiscrete† and lem:pinned†, so the dependency list of P.5
  should mark Step B as resting on these † lemmas (as the constructor's list does). The paper must not cite the edge version as
  resting on unmarked results only.

## 9. P.6 — VALID

S is invariant under t ↦ λt, so inf S ∈ {−∞,0}, sup S ∈ {0,∞} and E_ν ⊂ {0}. K₀ = {λ^{−2} ≤ |t| ≤ λ} is a compact subset of ℝ∖E_ν.
ν is not a single atom (κ > 0). So cor:H1compact (unmarked) gives E(K₀) < ∞ in place of prop:FE. The rest of the (H1) part of the
proof of cor:selfsimline† was re-checked: E(K_j) = λ^{j(2κ−β)}E(K₀); adjacent shells lie in K_j × K_j; non-adjacent shells satisfy
|t−τ| ≥ λ^{j−1}(1−λ^{−1}); N(r) ≤ Cr^κ; summability needs 2κ > β. Correct. Dependence: for κ ≥ β only this part is used. For
β/2 < κ < β the statement also uses the first part of cor:selfsimline† (κ > β/2, via prop:slowgrowth† and Theorem S for κ < β), as
the constructor says. Theorem S without (H1) for κ ≥ β is then immediate; even more directly, lem:selfsim(b) plus
cor:H1compact on [1,λ²] gives it, as in the proof of cor:SH1free.

## 10. Numerics

* `code_P/softedge.py 0.5` re-run (nice 10, one BLAS thread): q₁+R = 0.02920 / 0.01667 / 0.00947 / 0.00533 and exponents
  0.777 / 0.787 / 0.795 / 0.801 for N = 100…800, identical to the constructor's table. Caveats: R is fitted on a grid of step 0.001,
  which is about 10% of q₁+R at N = 800, and the model uses smooth quadratic confinement with an inactive wall. So it illustrates
  only the absence of stragglers and the dist^{β/2} edge; it does not test the real exterior field.
* `code_hostile_P/test_P7_P4.py` (β = 0.5, 0.8) and `check_lambda_b08.py`: see §§5–6. Outputs: `out_P7_P4_b05.txt`,
  `out_P7_P4_b08.txt`, `out_lambda_b08.txt`, `out_softedge_b05.txt`. The β = 0.8 field values in `out_P7_P4_b08.txt` carry ~10⁻⁵
  quadrature error near the kernel singularity. The substitution in `check_lambda_b08.py` removes it (λ = Π(−1) to 15 digits).
  Numerics are evidence, not proof.

## 11. Conclusion

Theorem P.5 is correct as proved: (H1-loc) holds at every finite end of S that lies in A′. With cor:H1compact, **every
k-reflectionless measure satisfies (H1)**, and by Theorem A so does the second factor of every reflectionless product measure.
The proof's new ingredients are P.3, P.4, P.7 and P.8, all VALID. It also relies on the † lemmas lem:semidiscrete, lem:pinned and
prop:edgewall and on the first two paragraphs of lem:dirichlet†; all of these were re-checked here in the form used. Before the
paper states the result as confirmed, the protocol still requires a blind reconstruction (the second check). Fix F5.1 is mandatory
for any write-up of the consequences. F2.1, F2.2, F5.2 and F5.3 are minor.
