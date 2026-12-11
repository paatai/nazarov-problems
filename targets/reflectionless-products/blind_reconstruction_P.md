# Blind reconstruction P (level 1) — reflectionless-products, sixteenth pass

Curated by Paata Ivanisvili

Level 1. Statements: `blind_statements_P.md` (R1–R5). Paper: `paper/reflectionless-products/main.tex`, version 13 (labels cited).

## Verdicts

| Statement | Verdict |
|---|---|
| R1 (equilibrium leaves the wall, no stragglers, uniform approximation on (0,u]) | **PROVED** |
| R2 (finite push at α, f_eq = O((t−α)^{β/2}), boundedness) | **PROVED** |
| R3 (uniqueness lemma) | **PROVED** (in fact under the weaker hypothesis ν₀((c,c+r)) + ν₀((d−r,d)) = o(r^{β/2})) |
| R4 ((H1-loc) at a finite end in A′; (H1) for every k-reflectionless measure) | **PROVED** (rerun of the Section 19–20 arguments with 𝒰 = (0,u*]; the †-lemmas used are re-proved below in condensed form) |
| R5 (self-similar measures satisfy (H1)) | **PROVED**, directly (without R4), and also as an immediate corollary of R4 |

No corrections to the statements were needed.

**Black boxes used (unmarked results of version 13):** definitions of §1.2 (k, restricted growth, admissible points, field `eq:field`, window field `eq:WOmega`); Lemma `lem:derivative`(b); Theorem `thm:F` (only through Lemma `lem:goodwindow`(b)); Theorem `thm:IPs` (only through Lemma `lem:atomid`); Theorem `thm:Ts`(i); Lemma `lem:weyl` (Poisson representation); Lemma `lem:ext`(b),(c) (Poisson extensions); Lemma `lem:goodwindow`; Proposition `prop:windowdiscrete`(a),(c); Theorem `thm:mergewindow`; Lemma `lem:windoweq`(a)–(d) and the identity k∗μ_eq = c − W^Ω a.e. on (α,α′) established in its proof of (c); Theorem `thm:densitywindow` (its proof is rerun, with one change); Lemma `lem:atomid`; Proposition `prop:onesided` (a), the first inequality of (b), and (c) (re-derived in the edge setting; the †-converse in (b) is not used); Lemma `lem:riemannline`; Theorem `thm:onesidedgap` (its proof is rerun); Corollary `cor:H1compact`.
**†-results NOT used as black boxes:** Proposition `prop:edgewall` (re-proved, R1(i)); Lemma `lem:pinned` and Lemma `lem:semidiscrete` (re-proved in condensed form, R4 Step 2); Remark `rem:edge` (not used); Lemma `lem:dirichlet` (its decomposition idea is redone from unmarked lemmas in R2); Corollary `cor:selfsimline`/Proposition `prop:slowgrowth` (not used).

**Files read:** `targets/ROLES.md`; `targets/reflectionless-products/blind_statements_P.md`; `paper/reflectionless-products/main.tex` (§1.2 definitions, the §1 statements of Prop. WI, Thm. IP\*, Thm. T\*, Prop. FE, Lemma `lem:derivative`, Section `sec:gaps` up to Lemma `lem:dirichlet`, Sections `sec:nonperiodic` and `sec:H1near` in full). I did not open `constructor_N.md`, `constructor_O.md`, `blind_reconstruction_N.md`, `blind_reconstruction_O.md` (allowed, not needed), nor any forbidden file (`constructor_P.md`, `code_P/`, `audit_hostile_P.md`, `AUDIT.md`, `NOTE.md`, `STATE.md`). No code is needed for the proofs; `code_blind_P/edge_check.py` is a numerical sanity check only (section near the end).

Notation: σ = β/2, V_β(z) = −|z|^{1−β}/(1−β), ψ(z) = β|z|^{−1−β}; P = V_β∗μ_eq + U_Ω, ℓ the constant of Lemma `lem:windoweq`(b); μ_n = Σ_i c_i δ_{q_i} for q = q^{𝒫_n}, R_n = R_{q^{𝒫_n}}. In the edge setting ν((−∞,x)) = 0 and ν({x}) = 0 (x ∈ A′ is not an atom), so ν(ℝ∖Ω) = ν((b,∞)) and m_Ω = ν((x,b]) > 0 (atoms accumulate at x) does not depend on a; ν((b,∞)) > 0, since otherwise ν would be finite and not a single atom, contradicting Theorem `thm:F`.

---

## R1

### R1(i): α > a for a far enough to the left (re-proof of the †-Proposition `prop:edgewall`)

Every a < x has finite upper density (ν vanishes near a), so Ω = (a,b] is a good window. Since x ∉ A and (−∞,x) is a component of ℝ∖S, Theorem `thm:Ts`(i) gives: x admissible and W_ν(x−) = W_ν(x) ≥ c. For t < s < x, W_ν(t) − W_ν(s) = ∫[k(t−τ) − k(s−τ)]dν(τ) with τ ≥ x > s > t, where k(t−τ) = −(τ−t)^{−β} > −(τ−s)^{−β}; so W_ν is strictly decreasing on (−∞,x), and c₀ := W_ν(x−1) − c > W_ν(x−½) − c ≥ W_ν(x−) − c ≥ 0.
For t ∈ [a,x) every τ ∈ S∩Ω satisfies τ > t, so by `eq:field` and `eq:WOmega`, W^Ω(t) = W_ν(t) + ∫_Ω(τ−t)^{−β}dν(τ) ≥ W_ν(t). Hence U_Ω′ = c − W^Ω ≤ c − W_ν(x−1) = −c₀ on [a,x−1].
Let t ∈ [a,x−1), d = x−1−t. Since s ↦ s^{1−β} is subadditive, |V_β(z) − V_β(z′)| ≤ |z−z′|^{1−β}/(1−β), so
P(t) − P(x−1) ≥ −m_Ω d^{1−β}/(1−β) + ∫_t^{x−1}(W^Ω − c) ≥ c₀d − m_Ω d^{1−β}/(1−β) > 0 if d > M₀ := (m_Ω/(c₀(1−β)))^{1/β}.
Then P(t) > P(x−1) ≥ ℓ, so t ∉ supp μ_eq (P = ℓ there). M₀ does not depend on a. **Hence for a < x − 1 − M₀: α ≥ x−1−M₀ > a.** This is what "a far enough to the left" means below.

### R1(ii): P′ < 0 on [a,α)

On [a,α], each V_β(·−y), y ∈ supp μ_eq ⊂ [α,α′], is convex and U_Ω is strictly convex, so P is strictly convex on [a,α]; P(α) = ℓ (α ∈ supp μ_eq, P continuous) and P ≥ ℓ on [a,b]. A convex function on [a,α] whose minimum is attained at α is nonincreasing. For s ∈ [a,α), P is differentiable (one-sided at a), with
P′(s) = c − W^Ω(s) + ∫(y−s)^{−β}dμ_eq(y),
continuous on [a,α) (dominated convergence: the integrand is ≤ (α−s)^{−β}). P′ is strictly increasing (strict convexity) and ≤ 0, so P′ < 0 on [a,α). For η > 0 put θ(η) := min_{[a,α−2η]}(−P′) > 0.

### R1(iii): no stragglers

Let 𝒫_n have largest cell length → 0. By Lemma `lem:windoweq`(d), R_n → Q_eq uniformly on compact subsets of (0,m_Ω); hence a.e., and by bounded convergence ∫φdμ_n = ∫φ(R_n) → ∫φ(Q_eq) = ∫φdμ_eq for φ ∈ C[a,b]: **μ_n → μ_eq weakly on [a,b].**

*Upper bound.* q₁ ≤ R_n(v) for every v (monotonicity), and R_n(v) → Q_eq(v), so limsup q₁ ≤ inf_{v>0}Q_eq(v) = α.

*Lower bound.* Fix η > 0 with α − 2η > a (if α−2η ≤ a there is nothing to prove for this η since q₁ ≥ a), θ = θ(η). Let χ ∈ C[a,b], 0 ≤ χ ≤ 1, χ = 0 on [a,α−η], χ = 1 on [α−η/2,b], and for s ≤ α−2η let g_s(y) = χ(y)(max(y,α−η) − s)^{−β}. The family {g_s : a ≤ s ≤ α−2η} is bounded by η^{−β} and equicontinuous on [a,b], hence relatively compact in C[a,b] (Arzelà–Ascoli); since μ_n → μ_eq weakly with bounded masses, e_n := sup_s|∫g_s dμ_n − ∫g_s dμ_eq| → 0. Also M_n := μ_n([a,α−η/2]) → 0 (portmanteau: limsup μ_n(F) ≤ μ_eq(F) = 0 for the closed F = [a,α−η/2]).

Suppose q₁ < α−2η and let t ∈ [q₁, α−2η], T = {i : q_i ≤ t} ∋ 1. By Proposition `prop:windowdiscrete`(a), f_i(q) = c for i ∈ T, i ≥ 2 (then a ≤ q₁ < q_i ≤ t < b), and f₁(q) ≤ c. Summing c_i(f_i − c) over T, the internal forces cancel by the oddness of k, and k(q_i − q_l) = −(q_l − q_i)^{−β} for i ∈ T, l ∉ T:
Σ_{i∈T} c_i [W^Ω(q_i) − c] ≤ Σ_{i∈T} c_i Σ_{l∉T} c_l (q_l − q_i)^{−β}.
For i ∈ T: W^Ω(q_i) − c = −P′(q_i) + ∫(y−q_i)^{−β}dμ_eq ≥ θ + ∫(y−q_i)^{−β}dμ_eq. Split (q_l − q_i)^{−β} = χ(q_l)(…) + (1−χ(q_l))(…). Since χ = 0 on [a,t], Σ_{l∉T}c_lχ(q_l)(q_l−q_i)^{−β} = ∫g_{q_i}dμ_n ≤ ∫g_{q_i}dμ_eq + e_n ≤ ∫(y−q_i)^{−β}dμ_eq + e_n. The remaining terms have t < q_l < α−η/2 and q_l − q_i ≥ q_l − t, so they are ≤ R(t) := Σ_{t<q_l<α−η/2} c_l (q_l − t)^{−β}. Dividing by Σ_{i∈T}c_i > 0: **θ ≤ e_n + R(t) for every t ∈ [q₁, α−2η].** Integrating,
(θ − e_n)(α−2η−q₁) ≤ ∫_{q₁}^{α−2η}R(t)dt ≤ Σ_{q_l<α−η/2} c_l (q_l−q₁)^{1−β}/(1−β) ≤ M_n (b−a)^{1−β}/(1−β).
As e_n, M_n → 0: liminf q₁ ≥ α−2η. As η is arbitrary, **q₁ → α.**

### R1(iv): uniform approximation on (0,u]

Let u < m_Ω, ε > 0; choose v₀ ∈ (0,u) with Q_eq(v₀) < α+ε (Q_eq is continuous, increasing, Q_eq(0+) = α). For large n: q₁ ≥ α−ε, |R_n − Q_eq| ≤ ε on [v₀,u] (Lemma `lem:windoweq`(d)). For v ∈ (0,v₀]: R_n(v) − Q_eq(v) ≥ q₁ − Q_eq(v₀) ≥ −2ε and R_n(v) − Q_eq(v) ≤ R_n(v₀) − α ≤ Q_eq(v₀)+ε−α ≤ 2ε. **So sup_{0<v≤u}|R_n − Q_eq| → 0.** By contradiction (a sequence of partitions with cells ≤ h_n → 0 violating it would contradict what was just shown), also ε_u(h) := sup{ |R_{q^𝒫}(v) − Q_eq(v)| : 0 < v ≤ u, 𝒫 with cells ≤ h } → 0 as h → 0. ∎

---

## R3 (proved before R2, which uses it)

**R3′ (σ-harmonic form).** Let ν₀ ≥ 0 be finite, carried by the bounded interval (c,d), σ-harmonic on (c,d) (∫Lφdν₀ = 0 for φ ∈ C_c^∞((c,d))), with ν₀((c,c+r)) = o(r^σ) and ν₀((d−r,d)) = o(r^σ) as r ↓ 0. Then ν₀ = 0.

*R3 ⇒ R3′ hypotheses.* ν₀ is finite with compact support, so it has restricted growth, and W_{ν₀} = G − ∫k(−τ)1_{|τ|>1}dν₀ (a finite constant) at admissible points. G is a.e. constant on (c,d), so ∫W_{ν₀}φ′ = 0 for φ ∈ C_c^∞((c,d)), and Lemma `lem:derivative`(b) gives ∫Lφdν₀ = 0. And ν₀((c,c+r)) ≤ r^β∫_{(c,c+r)}(y−c)^{−β}dν₀ = o(r^β) = o(r^σ), similarly at d.

*Proof of R3′.* By Lemma `lem:weyl`, ν₀|_{(c,d)} = ρdt with ρ ≥ 0 continuous, and for I with Ī ⊂ (c,d), x ∈ I: ρ(x) = ∫_{ℝ∖Ī}P_I(x,y)dν₀(y). Fix x ∈ (c,d) and 0 < ε < ε_x := min(x−c,d−x)/2 (≤ (d−c)/4); take I_ε = (c+ε,d−ε). As ν₀ is carried by (c,d),
ρ(x) = ∫_c^{c+ε}P_{I_ε}(x,y)ρ(y)dy + ∫_{d−ε}^dP_{I_ε}(x,y)ρ(y)dy.
For y ∈ (c,c+ε): (x−c−ε)(d−ε−x) ≤ (d−c)², d−ε−y ≥ (d−c)/2, |x−y| ≥ (x−c)/2, so P_{I_ε}(x,y) ≤ C_x(c+ε−y)^{−σ}; symmetrically at d. Hence ρ(x) ≤ C_x[A(ε)+B(ε)], A(ε) = ∫_c^{c+ε}(c+ε−y)^{−σ}ρ(y)dy, B(ε) the mirror term. Averaging over ε ∈ [η,2η], 2η < ε_x, by Tonelli:
(1/η)∫_η^{2η}A(ε)dε ≤ (1/η)∫_c^{c+2η}ρ(y)∫_{y−c}^{2η}(c+ε−y)^{−σ}dε dy ≤ (2^{1−σ}/(1−σ)) η^{−σ} ν₀((c,c+2η)) → 0,
and the same for B. So ρ(x) = 0 for every x, and ν₀ = 0. ∎

(Sharpness: ρ = (y−c)^{σ−1} near c reproduces itself, A(ε) ≡ B(1−σ,σ); this is the Martin kernel that the finite-push hypothesis excludes, since ∫(y−c)^{σ−1−β}dy = ∞.)

---

## R2

Edge setting, a < x−1−M₀ (so α > a by R1(i)).

**Step 1 (finite push).** By R1(ii), P′(t) ≤ 0 on (a,α): ∫(y−t)^{−β}dμ_eq(y) ≤ W^Ω(t) − c. As t ↑ α, (y−t)^{−β} ↑ (y−α)^{−β} for y > α, and μ_eq({α}) = 0 (no atoms, Lemma `lem:windoweq`(a)). Monotone convergence and the continuity of W^Ω on [a,b] (Lemma `lem:goodwindow`(b)) give **∫(y−α)^{−β}dμ_eq(y) ≤ W^Ω(α) − c < ∞.**

**Step 2 (a global σ-harmonic measure).** Let Λ = μ_eq + ν|_{ℝ∖Ω} = μ_eq + ν|_{(b,∞)}: locally finite, restricted growth, Λ = 0 on (−∞,α), Λ({α}) = 0. For a.e. t ∈ (a,b), W_Λ(t) = k∗μ_eq(t) + W^Ω(t) + K₁ with the finite constant K₁ = ∫_Ωk(−τ)1_{|τ|>1}dν − ∫k(−τ)1_{|τ|>1}dμ_eq (split `eq:field` into the parts on μ_eq and on ν|_{ℝ∖Ω}, and use `eq:WOmega`; t < α′ ≤ b keeps t at positive distance from (b,∞), so μ_eq-admissible points t are Λ-admissible). Since V_β ∈ W^{1,1}_loc with V_β′ = −k and μ_eq is finite, Fubini gives (V_β∗μ_eq)′ = −k∗μ_eq ∈ L¹_loc in 𝒟′(a,b); U_Ω′ = c − W^Ω; and P = ℓ on [α,α′] (Lemma `lem:windoweq`(b)). Hence k∗μ_eq = c − W^Ω a.e. on (α,α′) (this is also the identity in the proof of Lemma `lem:windoweq`(c)). So W_Λ = c + K₁ a.e. on (α,α′); by Lemma `lem:derivative`(b), **Λ is σ-harmonic on (α,α′)**. By Lemma `lem:weyl`, Λ|_{(α,α′)} = ρdt with ρ continuous, and ρ = f_eq there (ν|_{(b,∞)} does not charge (α,α′) ⊂ (a,b]).

**Step 3 (decomposition).** Fix d ∈ (α,α′), κ₀ > 0 with 4κ₀ < d−α and [d−2κ₀,d+2κ₀] ⊂ (α,α′); O = (α,d). The data Λ|_{ℝ∖Ō} = Λ|_{(d,∞)}. Take χ ∈ C_c((d−2κ₀,d+2κ₀)), 0 ≤ χ ≤ 1, χ = 1 on [d−κ₀,d+κ₀]; G = χρ ∈ C_c(ℝ), g_far = (1−χ)Λ|_{(d,∞)}, carried by [d+κ₀,∞). Lemma `lem:ext`(b) (η = κ₀) applies to g_far and Lemma `lem:ext`(c) to G; since G vanishes on (−∞,α] (d−2κ₀ > α), the measure of Lemma `lem:ext`(c) is u_Gdt = χΛ|_{(d,∞)} + P_O[G]1_Odt; adding, Λ|_{ℝ∖Ō} + h1_Odt is σ-harmonic on O, where h = P_O[Λ|_{ℝ∖Ō}] is finite and continuous on O. For x ∈ O and small ε, Lemma `lem:weyl` on I_ε = (α+ε,d−ε) gives ρ(x) ≥ ∫_{ℝ∖Ō}P_{I_ε}(x,y)dΛ(y), and P_{I_ε}(x,y) → P_O(x,y) for y ∉ Ō; Fatou gives h ≤ ρ on O. Hence ν′ := Λ − Λ|_{ℝ∖Ō} − h1_Odt = (ρ − h)1_Odt (no mass of Λ at α, d) is a nonnegative finite measure carried by O, σ-harmonic on O (difference of two measures with restricted growth that are σ-harmonic on O; |Lφ| ≤ C_φ(1+|τ|)^{−1−β} by Lemma `lem:derivative`(a)). Its pushes are finite: ∫(y−α)^{−β}dν′ ≤ ∫(y−α)^{−β}dμ_eq < ∞ by Step 1, and ∫_O(d−y)^{−β}dν′ ≤ sup_{[d−κ₀,d]}ρ·κ₀^{1−β}/(1−β) + κ₀^{−β}ν′(O) < ∞. **By R3′, ν′ = 0, i.e. f_eq = h on (α,d).**

**Step 4 (the bound).** For x ∈ (α,(α+d)/2) and y > d,
P_O(x,y) = c_β[(x−α)(d−x)/((y−α)(y−d))]^σ/(y−x) ≤ c_β(d−α)^σ(x−α)^σ(y−α)^{−σ}(y−d)^{−σ}/(y−x).
On (d,d+κ₀]: (y−α)^{−σ}/(y−x) ≤ C, and ∫_d^{d+κ₀}(y−d)^{−σ}ρ(y)dy ≤ sup_{[d,d+κ₀]}ρ·κ₀^{1−σ}/(1−σ). On [d+κ₀,∞): (y−α)^{−σ}(y−d)^{−σ}/(y−x) ≤ C(1+|y|)^{−1−β}, integrable against Λ (restricted growth). **So f_eq(t) = h(t) ≤ C(t−α)^{β/2} for t ∈ (α,(α+d)/2).** For u < m_Ω, Q_eq(u) ∈ (α,α′) (Lemma `lem:windoweq`(b)) and f_eq is continuous on (α,α′), so **f_eq is bounded on (α,Q_eq(u)]**. ∎

---

## R4

Edge setting, a < x−1−M₀. Choose an atom p_* ∈ (x,b) (atoms accumulate at x), b′, δ with x < b′ < b′+δ < p_*, and a′ ∈ (a,x) (e.g. a′ = x − ½). Then ν((b′+δ,b]) > 0, u₂ := F_Ω(b′+δ) < m_Ω. Put u* = (u₂+3m_Ω)/4, 𝒰 = (0,u*], K_eq = [α,Q_eq(u*)], C_* = sup_{(α,Q_eq(u*)]}f_eq < ∞ (R2), and ε(h) := ε_{u*}(h) → 0 (R1(iv)); set Q_eq(0) := α. Standard partitions 𝒫_n, 𝒫_n^0 as in §`subsec:densitywindow`, with m_n also so small that ε(2m_n) ≤ n^{−2}.

**Step 1 (density bound up to the edge): ν_na ≤ C_*m₁ on (a′,b′).** Rerun the proof of Theorem `thm:densitywindow` with this 𝒰. Step 1 there is R1(iv). Step 2 (runs stretch) uses only Theorem `thm:mergewindow`. Step 3: with a continuity point u″ ∈ (u₂,(u₂+m_Ω)/2) of Q, for large n every unit particle in (a′,b′) has its cell in (0,u″] (a cell meeting [u″,m_Ω) has its particle ≥ R_{q^n}(u″) → Q(u″) ≥ b′+δ); the lower restriction u′ of the paper is not needed since 𝒰 reaches 0. For a run and a component of G, the cells i₁ < … < i_k have closure [s,s′] ⊂ [0,u″]; letting v → s′ inside I_{i_k} and v → s inside I_{i₁} in |R_{q^{0,n}}(v) − Q_eq(v)| ≤ ε_n (v ∈ 𝒰), and using the continuity of Q_eq on [0,m_Ω) with Q_eq(0) = α: q^{0,n}_{i_k} ≥ Q_eq(s′) − ε_n, q^{0,n}_{i₁} ≤ Q_eq(s) + ε_n. As [Q_eq(s),Q_eq(s′)] ⊂ K_eq, s′−s = μ_eq([Q_eq(s),Q_eq(s′)]) ≤ C_*(Q_eq(s′) − Q_eq(s)). The rest of Step 3 and Step 4 are unchanged.

**Step 2 (one-sided gap law up to the edge).** Claim: every atom p ∈ (a′,b′) = (x,b′)∩A satisfies ν((p,p+e)) = 0 or ν((p−e,p)) = 0, e = κ_βw_p/C_*.
Rerun of the proof of Theorem `thm:onesidedgap`. For p = p_j: J_j = (F_Ω(p_j−),F_Ω(p_j)) has F_Ω(p_j−) = ν((x,p_j)) > 0 (there are atoms in (x,p_j)) and F_Ω(p_j) ≤ u₂; since |J∖J_j| < 2m_n, for large n J = J_j^{(n)} ⊂ 𝒰 and 𝒫_n has cells on both sides of J. The two †-lemmas, re-proved:
* *Pinned comparison (`lem:pinned`).* (i) If ρ is strictly increasing, ρ_N ≤ b, ρ_{s₀} = q*_{s₀}, f_i(ρ) ≥ c whenever i ≠ s₀ and ρ_i ∈ (a,b], then ρ ≤ q*. Proof: if D = ρ − q* has max D_s > 0, then s ≠ s₀, a ≤ q*_s < ρ_s ≤ b, so f_s(ρ) ≥ c and f_s(q*) ≤ c (Prop. `prop:windowdiscrete`(a): q*_s < b). For l ≠ s, ρ_s−ρ_l and q*_s−q*_l have the sign of s−l and ρ_s−ρ_l ≥ q*_s−q*_l; k is decreasing on each half-line, so k(ρ_s−ρ_l) ≤ k(q*_s−q*_l); W^Ω(ρ_s) < W^Ω(q*_s). So f_s(ρ) < f_s(q*) ≤ c, contradiction. (ii) symmetric at min D < 0. I checked: entries of ρ outside [a,b] enter only through k, which is defined on ℝ.
* *Semi-discrete problem (`lem:semidiscrete`).* (a) Existence (Helly + continuity of 𝔍 under bounded pointwise convergence) and uniqueness a.e. (strict convexity of the U_Ω-term along R_s = (1−s)R₀+sR₁; convexity of the pair term since R_s(u)−R_s(v) is affine with the sign of u−v and V_β is convex on half-lines). (b) μ_J ≤ C_*m₁: split J into cells of length in [h_k,2h_k]; the discrete minimizers R_k converge a.e. to R̂ along a subsequence (squeeze 𝔍(R̂) ≤ 𝔍(R_k) ≤ 𝔍(R̃_k) → 𝔍(R̂) and uniqueness); refining the other cells and merging them back (Theorem `thm:mergewindow`, the cells inside J never merge, ≥ 3 cells) gives R_k(s′)−R_k(s) ≥ Q_eq(s′)−Q_eq(s)−2ε(2h_k) for s,s′ in different sub-cells of J — here s,s′ ∈ J ⊂ 𝒰, so R1(iv) supplies ε(·) — hence R̂(s′)−R̂(s) ≥ Q_eq(s′)−Q_eq(s) ≥ (s′−s)/C_* on a full-measure subset of J (f_eq ≤ C_* on K_eq ⊃ [Q_eq(s),Q_eq(s′)]), whence μ_J(T) ≤ C_*|T| for intervals T and μ_J ≤ C_*m₁. (c) Strict separation x_L < y₁, y₂ < x_R: if y₂ = x_R, the potential P_J = V_β∗μ_J + Φ satisfies P_J(y) − P_J(x_R) ≤ −c′(x_R−y)^{1−β}/(1−β) + C(x_R−y) < 0 near x_R (V_β∗μ_J is Lipschitz by (b)), contradicting P_J ≥ λ = P_J(x_R); coinciding discrete values are split at cost −Ct^{1−β}+O(t). (d) Force balance at the discrete values, by one-sided variations, which (c) makes admissible. None of (a)–(d) uses where 𝒰 sits, except (b), which needs only J ⊂ 𝒰 and the bound C_* on K_eq.
Steps 1–3 of the proof of Theorem `thm:onesidedgap` (bathtub, super-solution at ζ_R / sub-solution at ζ_L via Lemma `lem:riemannline` and Jensen, translation and pinned comparison) use nothing else and give, for every large n, no particle of q^{𝒫_n} in (ζ*_n, ζ*_n+e) or none in (ζ*_n−e, ζ*_n). Step 4: Prop. `prop:windowdiscrete`(c) (the standard partitions satisfy its hypotheses) gives ζ*_n → p and μ_n → ν|_Ω weakly, so ν((p,p+e)∩(a,b]) = 0 or ν((p−e,p)∩(a,b]) = 0. In the first case p+e ≤ b (else ν((p,b]) = 0, contradicting ν((b′+δ,b]) > 0, p < b′). In the second case ν((p−e,p)) = 0 because ν((−∞,a]) = 0 in the edge setting (this replaces the hypothesis ν((a,a′−δ)) > 0 of the paper).

**Step 3 (finite energy).** Lemma `lem:atomid` gives, for atoms p ∈ (a,b): L(p), R(p) < ∞ and |L(p) − R(p)| ≤ M := max_{[a,b]}|c − W^Ω|. The proof of Proposition `prop:onesided`(b) (first inequality) uses only ν_na ≤ C_*m₁ on (a′,b′) and atoms in (a,b): E((a′,b′)) ≤ 2Σ_{p∈A∩(a′,b′)}w_p(2min{L(p),R(p)} + M) + C_*²∬_{(a′,b′)²}|t−τ|^{−β}dtdτ. The proof of (c) (disjoint empty intervals E_p of length κw_p, κ = κ_β/C_*, Tonelli) uses only Step 2: Σ_p w_p min{L(p),R(p)} ≤ 2(b−a)^{1−β}ν(Ω)/(κ(1−β)). And Σ_p w_pM ≤ Mν(Ω). **So E((a′,b′)) < ∞, and E((x−r,x+r)) < ∞ with r = min(x−a′,b′−x).**

**The right end.** If x = sup S < ∞, x ∈ A′, apply the above to ν̃ = ν∘(−·): with g̃ = g(−·), ψ̃ = ψ(−·), oddness of k gives B_{ν̃}(g,ψ) = −B_ν(g̃,ψ̃) and ℓ_{ν̃}(g) = −ℓ_ν(g̃) = 0, so ν̃ is k-reflectionless, inf supp ν̃ = −x ∈ Ã′, and E is reflection invariant.

**Consequence.** If ν = 0 or a single atom, (H1) is trivial (k(0) = 0). Otherwise the points of E_ν = A′∩{inf S, sup S} are finite ends of S lying in A′; at each, a point b of finite upper density exists (Lemma `lem:goodwindow`(a)), so (H1-loc) holds there, and Corollary `cor:H1compact` gives (H1). **Every k-reflectionless measure satisfies (H1).** ∎

---

## R5

*From R4:* immediate (every k-reflectionless measure satisfies (H1)).

*Direct proof (without R4).* If ν = wδ_p is self-similar then wδ_{p/λ} = λ^κwδ_p forces p = 0; so "not a multiple of δ₀" gives ν ≠ 0, not a single atom. λS = S, so inf S ∈ {0,−∞} and sup S ∈ {0,+∞}; hence E_ν ⊂ {0}, and by Corollary `cor:H1compact` it suffices to show (H1-loc) at 0 when 0 = inf S ∈ A′ (the case 0 = sup S follows by reflection, as in R4). Then 0 ∉ A, (−∞,0) is a component of ℝ∖S, and Theorem `thm:Ts`(i) makes 0 admissible: ∫_{(0,1)}τ^{−β}dν < ∞. With D_j = (λ^{−j−1},λ^{−j}] and ν(λ^{−j}B) = λ^{−jκ}ν(B), ∫_{(0,1]}τ^{−β}dν = Σ_{j≥0}λ^{j(β−κ)}∫_{D₀}τ^{−β}dν, and ν(D₀) > 0 (atoms accumulate at 0, and ν(D_j) = λ^{−jκ}ν(D₀)); hence **κ > β**. Scaling gives E(λ^{−j}B) = λ^{−j(2κ−β)}E(B). Pairs in D_j × D_{j′} with |j−j′| ≤ 1 lie in λ^{−j}(λ^{−2},λ]², and E((λ^{−2},λ]) < ∞ by Corollary `cor:H1compact` ([λ^{−2},λ] ⊂ ℝ∖E_ν); they contribute ≤ 3Σ_jλ^{−j(2κ−β)}E((λ^{−2},λ]) < ∞. Pairs with j′ ≥ j+2 have distance ≥ λ^{−j−1}(1−λ^{−1}) and contribute ≤ 2Σ_jΣ_{j′≥j+2}λ^{−jκ}λ^{−j′κ}ν(D₀)²(λ^{−j−1}(1−λ^{−1}))^{−β} ≤ CΣ_jλ^{−j(2κ−β)} < ∞. So E((−1,1)) = E((0,1)) < ∞. ∎ (This uses only unmarked results; κ > β comes from the admissibility of the edge point, not from the †-Corollary `cor:selfsimline`.)

---

## Numerical sanity check (evidence only, not part of any proof)

`code_blind_P/edge_check.py` (output in `code_blind_P/edge_check.out`; 2 threads, nice 10, about 2 s). Model window problem with external field U(s) = s²/2 and walls far away, so both edges are soft; this is not a k-reflectionless window, it only tests the mechanism of R1 and R2.
* k∗(1−t²)^{β/2}(t)/t on t = ±0.3, ±0.6, ±0.9 is constant to 6 digits (2.075986, 2.221441, 2.642613 for β = 0.3, 0.5, 0.8). So the equilibrium of this model is A(R²−t²)^{β/2}, with exactly the soft-edge exponent β/2 of R2.
* Discrete minimizers with N = 100, 200, 400, 800 equal masses (Newton's method on the force balance): the first particle tends to −R, with N^{1/(1+β/2)}(q₁+R) = 1.087 (β = 0.3), 1.172–1.173 (β = 0.5), 1.369–1.377 (β = 0.8), stable in N, while N(q₁+R) grows. This is the rate predicted by F_eq(t) ≍ (t−α)^{1+β/2}. sup over (0,½] of |R_q − Q_eq| decreases like q₁+R and is attained at the first particle: no stragglers (R1).

## Comparison with the written proof

Not possible at level 1 (the written proof `constructor_P.md` is forbidden to me). The independent reconstruction succeeded for all five statements. Load-bearing points for the auditors: (1) the finite push at α comes from P′ ≤ 0 on (a,α), which needs α > a (R1(i)); (2) R3 is a two-line consequence of the Poisson representation once the end masses are o(r^{β/2}); (3) the straggler argument (R1(iii)) sums the force balances over the particles left of a moving threshold t and integrates in t, so it needs no lower bound on the cell masses; (4) in R4 the only change to the Section 19–20 proofs is 𝒰 = (0,u*] (supplied by R1(iv) and R2) and, in the gap-law limit, ν((−∞,a]) = 0 in place of ν((a,a′−δ)) > 0.
