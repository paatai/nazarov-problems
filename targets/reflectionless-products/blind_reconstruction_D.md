# Blind reconstruction D — reflectionless-products (N060), fourth pass

Level 1 (statements only: `blind_statements_D.md`). Read: `targets/ROLES.md`, `NOTE.md`, `blind_statements_D.md`, and the
paper `paper/reflectionless-products/main.tex` (version 3) for definitions and the previously verified lemmas
(`lem:field`, `lem:pointwise`, `lem:localcrit`, `lem:derivative`, `lem:powerfield`, `lem:screening`, `lem:gap`,
Theorems I, J, K, Proposition M). Not read: `constructor_D.md`, `code_D/`, `audit_hostile_D.md`, `code_hostile_D/`, the
fourth-pass sections of `AUDIT.md`. Code: `code_blind_D/`. Status lines are updated as the work proceeds.

## 0. Conventions and tools used

β ∈ (0,1), σ = β/2 ∈ (0,1/2), k(t) = sign(t)|t|^{-β}, k(0) = 0. Restricted growth: ∫(1+|t|)^{-1-β} dν < ∞.
L is the operator of `lem:derivative`, a positive multiple of (−Δ)^σ; `lem:derivative`(b): ∫ W_ν φ' dt = −∫ Lφ dν for
φ ∈ C_c^∞(ℝ). "σ-harmonic on O" = ∫ Lφ dν = 0 for φ ∈ C_c^∞(O) ⟺ W_ν Lebesgue-a.e. constant on each component of O.

Constants: c_β = sin(πσ)/π, K_β := c_β B(1+σ, σ) = Γ(1+σ)/(Γ(1−σ)Γ(1+2σ)),
D_0 := ∫_0^∞ [s^{-β} − (1+s)^{-β}] s^σ ds = (2β/(2−β)) B(1+σ, σ) (proof of Theorem J in the paper).

**Poisson kernel of an interval** (M. Riesz 1938; Blumenthal–Getoor–Ray, Trans. AMS 99 (1961), Thm A; Landkof,
*Foundations of modern potential theory*, Ch. I §6; Bucur, CPAA 15 (2016), Thm 2.10). For B = (x_0 − r, x_0 + r),
x ∈ B, y ∉ B̄:
  P_B(x,y) = c_β ( (r² − (x−x_0)²) / ((y−x_0)² − r²) )^σ |x − y|^{-1},   ∫_{ℝ∖B} P_B(x,y) dy = 1.
For a bounded interval (α, γ) this reads P(x,y) = c_β ((x−α)(γ−x)/((α−y)(γ−y)))^σ/|x−y| (y outside), and letting γ → ∞,
the **half-line Poisson kernel** of D = (q, ∞) is P_D(x,y) = c_β ((x−q)/(q−y))^σ (x−y)^{-1}, x > q > y. (This is the
normalisation of the paper: (−Δ)^σ with stable index 2σ = β; c_β is the N = 1 constant Γ(1/2)π^{-3/2} sin(πσ).)
Exact hypotheses used (Bucur 2016, Thm 2.10, n = 1, s = σ): g ∈ C(ℝ) with ∫|g|(1+|x|)^{-1-2σ} dx < ∞; then
u_g := ∫_{ℝ∖B} P_B(·,y) g(y) dy on B, u_g := g off B, is continuous on ℝ, C^∞ in B, and (−Δ)^σ u_g = 0 pointwise in B.

**Deny's theorem** (Choquet–Deny, C. R. Acad. Sci. Paris 250 (1960) 799–801; J. Deny, Sém. Brelot–Choquet–Deny 4
(1959/60), exp. 5; for ℝ see also Ramachandran–Lau, *Functional equations in probability theory*, 1991, Ch. 2).
Let μ be a positive Radon measure on ℝ whose support generates ℝ as a closed group (i.e. supp μ is not contained in a
lattice aℤ), and let h ≥ 0 be continuous with h(ξ) = ∫ h(ξ+η) dμ(η) < ∞ for every ξ. Then
h(ξ) = ∫_E e^{λξ} dρ(λ) for a positive measure ρ on E = {λ ∈ ℝ : ∫ e^{λη} dμ(η) = 1}.
(Sign conventions: with σ̌ the reflected measure this is Deny's μ = μ ∗ σ. I could not re-check the exact numbering in
the 1991 book; the statement above is the standard one.)

---------------------------------------------------------------------------------------------------------------

## R3 (gaps under (H1)) — PROVED (no extra hypothesis)

Setting: ν ≠ 0 k-reflectionless with (H1); c = ν-a.e. value of W_ν (`lem:pointwise`); (a,b) a component of ℝ ∖ supp ν.

**(i)** Let b < ∞, ν({b}) = 0. Fix 0 < δ ≤ 1 and split ν = ν_n + ν_f with ν_n = ν|_{[b,b+δ]}. Since ν((a,b)) = 0, ν_f
has no mass in (a, b+δ], so for a < a' < b the function
  W_f(t) := ∫_{ℝ∖[b,b+δ]} [k(t−τ) − k(−τ)1_{|τ|>1}] dν(τ) − ∫_{[b,b+δ]} k(−τ)1_{|τ|>1} dν(τ)
is C^1 on [a', b+δ/2] (differentiate under the integral as in `lem:gap`; distance to supp ν_f ≥ min(a'−a, δ/2) on the
part near the interval, restricted growth at infinity). For admissible t, W_ν(t) = V(t) + W_f(t) with
V(t) := ∫_{[b,b+δ]} k(t−τ) dν(τ) (split of the absolutely convergent integral (eq:field)).

Let 0 < ε < δ and m_ε = ν([b,b+ε]). Since b ∈ supp ν and ν((b−ε,b]) = 0, m_ε > 0. By (H1) (Tonelli), V(t) is finite
for ν-a.e. t ∈ [b,b+ε], and W_ν = c there ν-a.e., so V = c − W_f ν-a.e. on [b,b+ε]. Integrate over [b,b+ε]:
- ∫∫_{[b,b+ε]²} k(t−τ) dν dν = 0 (absolutely convergent by (H1); k odd; the diagonal contributes k(0) = 0);
- for t ∈ [b,b+ε] and τ ∈ (b+ε, b+δ]: 0 < τ − t ≤ τ − b, so k(t−τ) = −(τ−t)^{-β} ≤ −(τ−b)^{-β}.
Hence (Tonelli for the second part, fixed sign)
  c − (1/m_ε) ∫_{[b,b+ε]} W_f dν = (1/m_ε) ∫_{[b,b+ε]} V dν ≤ −∫_{(b+ε, b+δ]} (τ−b)^{-β} dν(τ).
As ε ↓ 0 the left side tends to c − W_f(b) (continuity of W_f), and the right side increases to
−∫_{(b,b+δ]} (τ−b)^{-β} dν(τ) by monotone convergence. Therefore
  ∫_{(b,b+δ]} (τ−b)^{-β} dν(τ) ≤ W_f(b) − c < ∞.
Since ν has no mass in (a,b] and ν({b}) = 0, this gives ∫_{|τ−b|<1}|b−τ|^{-β}dν < ∞: **b is admissible**, and
W_ν(b) = W_f(b) − ∫_{(b,b+δ]}(τ−b)^{-β}dν ≥ c. Finally, for t ↑ b (t in the gap), V(t) = −∫(τ−t)^{-β}dν_n(τ) decreases
monotonically to V(b) (monotone convergence), and W_f is continuous, so **W_ν(b−) = W_ν(b) ≥ c**.

**(ii)** Apply (i) to the reflected measure ν̃(A) = ν(−A). It is k-reflectionless with (H1) (reflection changes the sign of
ℓ_ν, paper Remark rem:K(a)), W_ν̃(t) = −W_ν(−t) (substitute τ ↦ −τ in (eq:field); k odd), so its constant is −c, and
(a,b) becomes the gap (−b,−a) whose right end −a is not an atom. (i) gives −a admissible for ν̃ (⟺ a admissible for ν)
and −W_ν(a) = W_ν̃(−a) = W_ν̃((−a)−) ≥ −c, i.e. **W_ν(a+) = W_ν(a) ≤ c**.

**(iii)** If (a,b) is bounded and neither endpoint is an atom, (i)–(ii) give W_ν(a+) ≤ c ≤ W_ν(b−), while `lem:gap`
(hypotheses: ν ≠ 0, restricted growth, (a,b) a component of ℝ∖supp ν) gives W_ν strictly decreasing on (a,b), hence
W_ν(a+) > W_ν(b−). Contradiction. So ν has an atom at a or at b: Problem prob:gaps has a positive answer under (H1).

Remark. The argument uses (H1) only on a neighbourhood [b, b+δ] of the endpoint (to have V finite ν-a.e. and the
antisymmetry cancellation); with an atom at b it still gives finiteness of the field of ν − ν({b})δ_b at b.

---------------------------------------------------------------------------------------------------------------

## Lemma PR (Poisson representation for σ-harmonic measures) — PROVED from classical facts

**Statement.** Let ν ≥ 0 be locally finite with restricted growth and σ-harmonic on an open set O. Then ν|_O = u dx
with u ∈ C(O), u ≥ 0, and for every bounded open interval B with B̄ ⊂ O and every x ∈ B,
  u(x) = ∫_{ℝ∖B} P_B(x,y) dν(y)   (convergent; atoms of ν outside B̄ are included).

**Proof.** (1) *Mollify.* ρ_ε ≥ 0 smooth, supported in (−ε,ε), ∫ρ_ε = 1, ε ≤ 1; ν_ε = ρ_ε ∗ ν ∈ C^∞(ℝ), ν_ε ≥ 0, and
∫ ν_ε (1+|x|)^{-1-β}dx ≤ 2^{1+β} ∫(1+|τ|)^{-1-β}dν < ∞. For φ ∈ C_c^∞(O_ε), O_ε = {x: dist(x,ℝ∖O) > ε}, Fubini
(justified by `lem:derivative`(a), |Lφ(x)| ≤ C_φ(1+|x|)^{-1-β}, and restricted growth) and the translation invariance
of L give ∫ ν_ε Lφ dx = ∫ L(φ_ε) dν = 0 with φ_ε(τ) = ∫ φ(x) ρ_ε(x−τ) dx ∈ C_c^∞(O).
(2) *Pointwise equation.* For f ∈ C^∞(ℝ) with ∫|f|(1+|x|)^{-1-β} < ∞, Lf(x) = β∫_0^∞u^{-1-β}[2f(x)−f(x+u)−f(x−u)]du
converges for every x, is continuous, and ∫ f Lφ = ∫ (Lf) φ for φ ∈ C_c^∞ (truncate at u > δ, use Fubini, let δ → 0
with the Taylor bound |2f(x)−f(x+u)−f(x−u)| ≤ ‖f''‖_{L^∞(K+[−1,1])}u², u ≤ 1). Hence Lν_ε = 0 pointwise on O_ε.
(3) *Representation for ν_ε.* Let B̄ ⊂ O_ε. With g = ν_ε, Bucur's Theorem 2.10 (hypotheses checked: g continuous,
weighted-integrable) gives u_g ∈ C(ℝ) ∩ C^∞(B) with Lu_g = 0 in B, u_g = ν_ε off B. Then w = ν_ε − u_g is continuous,
vanishes off B, is smooth in B with Lw = 0 there. If w had a positive maximum at x_1 ∈ B, then
Lw(x_1) = β∫u^{-1-β}[2w(x_1)−w(x_1+u)−w(x_1−u)]du > 0 (integrand ≥ 0, and > 0 once x_1 ± u ∉ B); likewise for a negative
minimum. So w ≡ 0: ν_ε(x) = ∫_{ℝ∖B} P_B(x,y) ν_ε(y) dy, x ∈ B.
(4) *ε → 0.* Fix x_0 ∈ O and 0 < r_1 < r_2 with [x_0−2r_2, x_0+2r_2] ⊂ O, and average (3) over r ∈ (r_1,r_2) for
B_r = (x_0−r,x_0+r): for |x − x_0| < r_1/2 and ε small, ν_ε(x) = ∫ P̄(x,y) ν_ε(y) dy, where
P̄(x,y) = (r_2−r_1)^{-1}∫_{r_1}^{r_2} P_{B_r}(x,y)1_{|y−x_0|>r} dr. The singularity ((y−x_0)²−r²)^{-σ} is integrable in r
(σ < 1), so P̄ is bounded and jointly continuous on {|x−x_0| ≤ r_1/2} × ℝ, with P̄(x,y) ≤ C(1+|y|)^{-1-β}. Since
ν_ε → ν vaguely and the tails are uniformly controlled by restricted growth, ν_ε → U(x) := ∫P̄(x,y)dν(y) locally
uniformly near x_0, and U is continuous. Hence ν = U dx near x_0, so ν|_O = u dx with u continuous. Finally, for B̄ ⊂ O
pass to the limit in (3) for each x ∈ B: near ∂B (inside O) ν_ε → u uniformly and P_B(x,·) has the integrable
singularity dist(·,B)^{-σ}; away from B̄, P_B(x,·) is continuous and O((1+|y|)^{-1-β}). ∎

**Consequence (edge lemma E).** If ν is σ-harmonic on (p, p+ℓ), ℓ > 0, then ν({p}) = 0 (and symmetrically at the right
end). Proof: for x ∈ (p, p+ℓ/2) and 0 < δ < x−p, B_δ = (p+δ, 2x−p−δ) has B̄_δ ⊂ (p,p+ℓ), centre x, radius r = x−p−δ, and
  u(x) ≥ ν({p}) P_{B_δ}(x,p) = ν({p}) c_β r^β (δ(2(x−p)−δ))^{-σ} (x−p)^{-1} → ∞ (δ → 0).
Since u(x) < ∞, ν({p}) = 0. ∎

---------------------------------------------------------------------------------------------------------------

## R1 (half-line Martin representation for measures) — PROVED (cited: Lemma PR's classical inputs, Deny's theorem)

Let ν ≥ 0, locally finite, restricted growth, ν((−∞,0)) = 0, σ-harmonic on (0,∞).

1. Lemma PR with O = (0,∞): ν|_{(0,∞)} = u dx, u ≥ 0 continuous. Edge lemma E: ν({0}) = 0. So ν = u dx on ℝ, u = 0 on
   (−∞,0].
2. Fix θ ∈ (0,1). For x > 0, B = (x(1−θ), x(1+θ)) has B̄ ⊂ (0,∞), centre x, radius θx. Lemma PR and y = xs give
   u(x) = ∫_0^∞ K_θ(s) u(xs) ds,  K_θ(s) = c_β θ^β ((s−1)² − θ²)^{-σ} |s−1|^{-1} 1_{|s−1|>θ}
   (P_B(x,xs) = x^{-1}K_θ(s); the half-line y < 0 carries no mass).
3. Put h(ξ) = u(e^ξ) and μ_θ(dη) = K_θ(e^η)e^η dη. Then h ≥ 0 is continuous and h(ξ) = ∫h(ξ+η)dμ_θ(η) for all ξ; μ_θ is a
   positive Radon measure (the edge singularity is ((s−1)²−θ²)^{-σ}, integrable) whose support
   (−∞, log(1−θ)] ∪ [log(1+θ), ∞) generates ℝ. Deny's theorem: h(ξ) = ∫_E e^{λξ}dρ(λ),
   E = {λ: Ψ(λ) = 1}, Ψ(λ) := ∫e^{λη}dμ_θ(η) = ∫_0^∞K_θ(s)s^λ ds.
4. Ψ is finite exactly on (−1, β) (K_θ(0) finite; K_θ(s) ~ c_βθ^β s^{-1-β} at ∞) and strictly convex there (μ_θ is not a
   point mass at 0), so E has at most two points. The measures t_+^{σ−1}dt and t_+^σ dt are σ-harmonic on (0,∞):
   their fields are constant on (0,∞) by `lem:powerfield`(c) (hypothesis −1 < γ < β holds for γ = σ−1, σ), and
   `lem:derivative`(b) converts this into ∫Lφ dν = 0. They have restricted growth. Step 2 at x = 1 for these two
   measures gives Ψ(σ−1) = Ψ(σ) = 1. Hence E = {σ−1, σ}.
5. So h(ξ) = a e^{(σ−1)ξ} + b e^{σξ} with a = ρ({σ−1}) ≥ 0, b = ρ({σ}) ≥ 0, i.e. ν = (a t_+^{σ−1} + b t_+^σ)dt. ∎

Numerical check of step 4 not needed for the proof (it is a consequence of PR), but Ψ(σ−1) = Ψ(σ) = 1 is a useful
normalisation test of the Poisson kernel; see §N.

---------------------------------------------------------------------------------------------------------------

## R2 (half-line classification) — PROVED (uses R1)

Let ν be k-reflectionless with (H1), ν((−∞,0)) = 0, m₁|_{(0,∞)} ≪ ν. By `lem:pointwise` (hypothesis (H1)), W_ν = c
outside a ν-null set N; N ∩ (0,∞) is Lebesgue-null because m₁|_{(0,∞)} ≪ ν. So W_ν = c Lebesgue-a.e. on (0,∞), and by
`lem:derivative`(b), ∫Lφ dν = −c∫φ' = 0 for φ ∈ C_c^∞((0,∞)): ν is σ-harmonic on (0,∞). R1 gives
ν = (a t_+^{σ−1} + b t_+^σ)dt, a, b ≥ 0. If a > 0, then (H1) fails on I = [0,1]: all terms are ≥ 0 and
  a² ∫_0^1∫_0^1 |t−τ|^{-β}(tτ)^{σ−1} dτ dt = 2a² ∫_0^1 t^{-1} dt · ∫_0^1 (1−s)^{-β}s^{σ−1} ds = ∞
(substitute τ = ts on {τ < t}; the integrand is homogeneous of degree (σ−1)+(σ−1)−β = −2). So a = 0, and b > 0 because ν ≠ 0 (m₁|_{(0,∞)} ≪ ν). Conversely
b t_+^{β/2}dt is k-reflectionless with (H1) (Theorem I). ∎

No discrepancy with the statement. (The hypothesis m₁|_{(0,∞)} ≪ ν is used only to pass from "ν-a.e." to
"Lebesgue-a.e."; (H1) is used twice: in `lem:pointwise` and to kill the boundary Martin kernel t^{σ−1}.)

## R4 (finitely many gaps) — PROVED (uses Lemma PR, edge lemma E, R1, R3, `lem:screening`, Theorem K)

Setting: ν k-reflectionless with (H1), supp ν = [0,∞) minus finitely many pairwise disjoint bounded open intervals,
m₁|_{supp ν} ≪ ν. Then supp ν = C_0 ∪ … ∪ C_m (closed intervals, left to right, possibly degenerate), consecutive ones
separated by bounded components of ℝ∖supp ν, C_m = [c_n,∞).

**Step 1 (harmonicity).** As in R2: W_ν = c ν-a.e., hence Lebesgue-a.e. on supp ν; so ν is σ-harmonic on the interior
of every nondegenerate C_j.

**Step 2 (degenerate components).** If C_j = {p}, a neighbourhood of p carries only ν({p})δ_p, and ν({p}) > 0 because
p ∈ supp ν. p is admissible (k(0) = 0, other mass at distance ≥ the adjacent gap lengths), and W_ν(p) = c because {p}
has positive ν-measure.

**Step 3 (no atoms on nondegenerate components).** Interior: Lemma PR (ν has a continuous density there). Endpoints:
edge lemma E applied to the harmonic interval inside C_j.

**Step 4 (consecutive components).** If two consecutive components were nondegenerate, the bounded gap between them would
have no atom at either endpoint (Step 3), contradicting R3(iii). In particular supp ν = [0,a] ∪ [b,∞), 0 < a < b, is
impossible.

**Step 5 (unbounded component).** D = (c_n,∞). If m = 0 this is R2 (translated). Otherwise ν_0 := ν|_{(−∞,c_n)} is
finite, supported in [0, a_n], where (a_n, c_n) is the last gap, g := c_n − a_n > 0. Put
P_Dν_0(x) = ∫P_D(x,y)dν_0(y), P_D(x,y) = c_β((x−c_n)/(c_n−y))^σ(x−y)^{-1}, so 0 ≤ P_Dν_0(x) ≤
c_β g^{-σ} ν_0(ℝ) (x−c_n)^σ (x−c_n+g)^{-1}.
(5a) *Screening.* For y < c_n < t, the affine change τ = c_n + (c_n−y)τ', t = c_n + (c_n−y)t' turns `lem:screening`
(c_β∫_0^∞k(t'−τ')τ'^σ(1+τ')^{-1}dτ' = −(1+t')^{-β}, t' > 0) into ∫_D k(t−τ)P_D(τ,y)dτ = −k(t−y). The bound above gives
absolute convergence uniformly in y ∈ supp ν_0, so by Fubini the measure S := ν_0 + P_Dν_0 dx has ∫k(t−τ)dS(τ) = 0 for
t ∈ D; S has restricted growth (density O(x^{σ−1}) at ∞), hence W_S is constant on D (= −∫k(−τ)1_{|τ|>1}dS, finite
since x^{σ−1−β} = x^{-1-σ}), and S is σ-harmonic on D (`lem:derivative`).
(5b) *Minimality.* ν|_D = u dx (Lemma PR). For x ∈ D and B = (c_n+δ, R) ∋ x, Lemma PR gives
u(x) ≥ ∫_{(−∞,c_n)}P_B(x,y)dν_0(y); the explicit kernel c_β((x−c_n−δ)(R−x)/((c_n+δ−y)(R−y)))^σ/(x−y) tends to P_D(x,y)
as δ → 0, R → ∞; Fatou gives u ≥ P_Dν_0 on D.
(5c) *Martin part.* ν_2 := ν|_{[c_n,∞)} − P_Dν_0 dx = ν − S ≥ 0 (ν({c_n}) = 0 by Step 3), supported in [c_n,∞), with
restricted growth, σ-harmonic on D. R1 (translated) gives ν_2 = (a(x−c_n)_+^{σ−1} + b(x−c_n)_+^σ)dx, a, b ≥ 0, and
(H1) on [c_n, c_n+1] forces a = 0 exactly as in R2 (ν ≥ ν_2). So ν|_{[c_n,∞)} = [P_Dν_0 + b(x−c_n)_+^{β/2}]dx.
(5d) *b > 0.* If b = 0 then ν = S, so ∫_{[1,∞)}τ^{-β}dν < ∞ (density O(τ^{σ−1})). Theorem K (hypotheses: ν ≠ 0
k-reflectionless, supp ν ⊂ [0,∞), this moment condition; no (H1)) gives ν = cδ_p, contradicting [c_n,∞) ⊂ supp ν.

**Step 6 (growth).** ν([0,R]) = ν_0(ℝ) + ∫_{c_n}^R P_Dν_0 + b(R−c_n)^{1+σ}/(1+σ). The middle term is O(R^σ) by the bound
in Step 5, and 0 ≤ R^{1+σ} − (R−c_n)^{1+σ} ≤ (1+σ)c_nR^σ. Hence ν([0,R]) = (b/(1+β/2))R^{1+β/2} + O(R^{β/2}). ∎

No discrepancy. The hypothesis m₁|_{supp ν} ≪ ν is used in Step 1 only; (H1) in `lem:pointwise`, R3 and (5c).

---------------------------------------------------------------------------------------------------------------

## R5 (atoms followed by a half-line) — PROVED (uses R4, `lem:gap`, `lem:pointwise`, Theorem I, (5a))

Normalise by an affine map t ↦ at + e, a > 0 (preserves k-reflectionlessness (paper rem:dilation), (H1),
m₁|_{supp} ≪ ν and the ratio r = (q−p₀)/(q−p₁)): q = 0, p₁ = −1, p₀ = −r, r > 1, D = (0,∞).
Building blocks: H_y := δ_y + P_D(·,y)dx (y < 0) and H_∞ := x_+^σ dx. By (5a) W_{H_y} is constant on D, and by
Theorem I(ii) W_{H_∞} is constant on [0,∞). Put, for x < 0,
  F_y(x) := W_{H_y}(x) − W_{H_y}|_D = k(x−y) − G(x,y),  G(x,y) = ∫_D(τ−x)^{-β}P_D(τ,y)dτ > 0  (k(0) = 0 at x = y),
  Δ_∞(x) := W_{H_∞}(x) − W_{H_∞}(0) = ∫_0^∞[τ^{-β} − (τ−x)^{-β}]τ^σdτ = D_0|x|^{1−σ} > 0 (scaling).
(The formula for F_y: W(x) − W(t) = ∫[k(x−τ)−k(t−τ)]dH_y by `lem:field`(b), and ∫_D k(t−τ)P_D(τ,y)dτ = −k(t−y).)

**Lemma S (signs).** For y < 0: F_y < 0 on (−∞, y], F_y > 0 on (y, 0), F_y(x) → 0 as x → −∞ and as x ↑ 0.
Proof: (−∞,y) and (y,0) are components of ℝ∖supp H_y, so F_y is strictly decreasing on each (`lem:gap`). The density
P_D(·,y) is bounded near 0, so x ↦ ∫_D k(x−τ)P_D(τ,y)dτ is continuous on ℝ and equals −k(x−y) on D; hence F_y(0−) = 0.
As x → −∞, k(x−y) → 0 and G(x,y) → 0 (dominated convergence). F_y(y) = −G(y,y) < 0. ∎
**Scaling.** F_{−ℓ}(x) = ℓ^{-β}F_{−1}(x/ℓ) (P_D(x,−ℓ) = ℓ^{-1}P_D(x/ℓ,−1)). With g(m,ℓ) := G(−m,−ℓ)
= c_βℓ^{-σ}∫_0^∞τ^σ(τ+m)^{-β}(τ+ℓ)^{-1}dτ one has g(1,1) = c_βB(1+σ,σ) = K_β and, numerically checked (§N),
g(m,ℓ) = K_β m^{-β} ₂F₁(β, 1+σ; 1+β; 1−ℓ/m) (Gradshteyn–Ryzhik 3.197.1; not used in the proofs).

**(a) Necessity of the form.** If ν is as in R5(a), R4 (after translating p₀ to 0) gives ν = w₀H_{p₀} + w₁H_{p₁} + bH_∞
with w_i = ν({p_i}) > 0 and b > 0. **Sufficiency.** For any w₀, w₁, b > 0 this measure has support {p₀,p₁} ∪ [0,∞),
restricted growth, (H1) (densities locally bounded; atoms isolated, k(0) = 0) and m₁|_{supp} ≪ ν; its field is
constant on D; so by `lem:pointwise` it is k-reflectionless iff W(p₀) = W(p₁) = W|_D, i.e. iff M(w₀,w₁,b)^T = 0 with
  M = [[F_{−r}(−r), F_{−1}(−r), D_0 r^{1−σ}], [F_{−r}(−1), F_{−1}(−1), D_0]],  signs [[−,−,+],[+,−,+]] (Lemma S).
The cross product of the rows is v = (v_0, v_1, v_2) with v_2 = m_00m_11 − m_01m_10 > 0, v_1 = m_02m_10 − m_00m_12 > 0,
and v_0 = m_01m_12 − m_02m_11 = D_0 Φ(r), where
  **Φ(r) := F_{−1}(−r) − r^{1−σ}F_{−1}(−1) = r^{1−σ}K_β − (r−1)^{-β} − g(r,1).**
Since v ≠ 0, rank M = 2 and ker M = ℝv. Hence a solution with w₀, w₁, b > 0 exists iff Φ(r) > 0, and it is then unique
up to a positive factor.
*Monotonicity.* Each term of Φ is strictly increasing in r (∂_r g(r,1) = −βc_β∫τ^σ(τ+r)^{-1-β}(τ+1)^{-1}dτ < 0);
Φ(1+) = −∞ and Φ(+∞) = +∞ (g(r,1) → 0 by dominated convergence). So Φ has a unique zero r_* = r_*(β), and Φ(r) > 0
iff r > r_*.
*r_* > 2.* Since τ+2 ≤ 2(τ+1), g(2,1) ≥ 2^{-β}K_β, so Φ(2) ≤ K_β(2x − x²) − 1 with x = 2^{-σ} ∈ (2^{-1/2},1), and
0 < 2x − x² < 1. Moreover K_β < 1: f(σ) = logΓ(1−σ) + logΓ(1+2σ) − logΓ(1+σ) has f(0) = f'(0) = 0 and
f'' = ψ'(1−σ) + 4ψ'(1+2σ) − ψ'(1+σ) > 0 (ψ' > 0 decreasing), so K_β = e^{−f(σ)} < 1. Hence Φ(2) < 0 and r_* > 2. ∎
(As β → 0, K_β → 1 and the bound degenerates; numerically r_*(β) → 2, see §N.)

**(b) Every number of atoms.** Claim P(n): there are 0 < ℓ_1 < … < ℓ_n and w_1, …, w_n, b > 0 such that
ν = Σ_j w_jH_{−ℓ_j} + bH_∞ satisfies the n equations Σ_j w_jF_{−ℓ_j}(−ℓ_i) + bD_0ℓ_i^{1−σ} = 0 and the
n × (n+1) matrix M_n of this system has rank n. As in (a), ν is then k-reflectionless with (H1) and
m₁|_{supp} ≪ ν, with support n atoms followed by [0,∞) (exactly n bounded gaps). P(0) is Theorem I; P(1) is Theorem J
(or: m_00 < 0 < m_02).
*Lemma A.* F_{−1}(−s) = c_βD_0 s^{1−σ}(1+o(1)) as s ↓ 0. Proof: 0 is admissible for H_{−1}, F_{−1}(0) = 0, and by
`lem:field`(b) F_{−1}(−s) = [(1−s)^{-β} − 1] + c_β∫_0^∞[τ^{-β}−(τ+s)^{-β}]τ^σ(1+τ)^{-1}dτ; with τ = sθ the integral is
c_βs^{1−σ}∫_0^∞[θ^{-β}−(1+θ)^{-β}]θ^σ(1+sθ)^{-1}dθ → c_βs^{1−σ}D_0 (monotone convergence), and the bracket is O(s). ∎
*Induction step.* Given P(n) with data (ℓ, w, b) and ker M_n = ℝ(w,b), add an atom at −L (L > ℓ_n) with weight
ωL^{1+σ} (ω is the new unknown), and divide the new row by L^{1−σ}. The rescaled (n+1)×(n+2) matrix M̃(L) has entries:
old block F_{−ℓ_j}(−ℓ_i) (unchanged); new column, old rows L^{1−σ}F_{−1}(−ℓ_i/L) → c_βD_0ℓ_i^{1−σ} (Lemma A and scaling);
b-column, old rows D_0ℓ_i^{1−σ}; new row: F_{−ℓ_j}(−L)/L^{1−σ} → 0 (Lemma S), new diagonal entry F_{−1}(−1) = −K_β
exactly, b-entry D_0. The limit M̃(∞) has kernel: −K_βω + D_0b' = 0 and M_n(w', b' + c_βω)^T = 0, i.e.
(w', ω, b') ∝ (w, D_0b'_∞/K_β, b'_∞) with b'_∞ = b/(1 + c_βD_0/K_β) > 0: one-dimensional and strictly positive. The
kernel of a rank-(n+1) matrix of size (n+1)×(n+2) is spanned by its vector of signed maximal minors, which depends
continuously on the entries and is nonzero at M̃(∞). Hence for L large ker M̃(L) is one-dimensional and spanned by a
strictly positive vector: P(n+1) holds. ∎ (So the atoms can be taken at geometrically separated distances ℓ_{j+1} ≫ ℓ_j.)

No discrepancy with the statement. Numerically r_*(0.5) = 2.4039689621 (§N).

---------------------------------------------------------------------------------------------------------------

## R6 (an interval, an atom and a half-line) — PROVED, with the convergence estimates in outline

Setting: 0 < d < p < 1, I = (0,d), D = (1,∞); P_I(x,y) = c_β(x(d−x)/(y(y−d)))^σ|x−y|^{-1} (x ∈ I, y ∉ Ī);
F_y := field of δ_y + P_D(·,y)dx minus its constant value on D (D-screened atom, as in R5 with q = 1).

**Interval screening.** For y ∉ Ī, δ_y + P_I(·,y)dx|_I is σ-harmonic on I, hence (continuous field) its field is
constant on I. Proof: Bucur's Thm 2.10 for smooth bumps g_n ≥ 0 concentrating at y (supported away from Ī) gives
u_{g_n} smooth in I, continuous, Lu_{g_n} = 0 in I, so ∫Lφ d(g_n dx + P_Ig_n dx|_I) = 0 for φ ∈ C_c^∞(I) (as in
Lemma PR (2)); let n → ∞ (Lφ continuous and O((1+|x|)^{-1-β}); P_Ig_n → P_I(·,y) uniformly on I). ∎

**Construction.** For w, b ≥ 0 solve ν_I = P_I[wδ_p + ν_H], ν_H = P_D[wδ_p + ν_I] + b(x−1)_+^σ, i.e.
ν_I = f + 𝒜ν_I with f = P_I[wδ_p + P_D(wδ_p) + b(x−1)_+^σ] and 𝒜μ = P_I[P_Dμ] (μ finite on Ī). For x ∈ I and y ∉ Ī,
P_I(x,y) ≤ c_β4^{-σ}d^β dist(y,Ī)^{-1-β}; for z ∈ Ī and y > 1, P_D(y,z) ≤ c_β(1−d)^{-σ}(y−1)^σ(y−d)^{-1}. Hence
‖𝒜‖ ≤ C_0d^{1+β} (total variation) for d ≤ 1/2, the Neumann series gives a unique ν_I ≥ 0 with
‖ν_I‖ = O((w+b)d^{1+β}) and density O((w+b)d^β), uniformly for p in a compact K ⊂ (0,1) and d < d_0(K).
Put ν = wδ_p + ν_I + ν_H. Then ν = ν|_{ℝ∖I} + P_I[ν|_{ℝ∖I}] on I and ν = ν|_{(−∞,1)} + P_D[ν|_{(−∞,1)}] + b(x−1)_+^σ on D,
so by interval screening (superposed over y, Fubini; the exterior data have restricted growth and lie at distance
≥ min(p−d,1−d) from Ī), by (5a) and Theorem I, W_ν ≡ c_I on I and W_ν ≡ c_H on D. ν has restricted growth, (H1) (bounded
densities, isolated atom), support [0,d] ∪ {p} ∪ [1,∞) if w > 0 (positive Poisson kernels), and m₁|_{supp} ≪ ν. By
`lem:pointwise` it is k-reflectionless iff c_p := W_ν(p) = c_H = c_I, i.e. iff A(p,d)(w,b)^T = 0 for a 2×2 matrix
A(p,d) (the construction is linear in (w,b)).

**Limit d → 0.** Uniformly for p ∈ K: c_p − c_H = wF_p(p) + bD_0(1−p)^{1−σ} + ∫F_y(p)dν_I(y) and the last term is
O(‖ν_I‖); c_I − c_H = wF_p(x) + bD_0(1−x)^{1−σ} + ∫_I k(x−y)dν_I(y) − ∫G(x,y)dν_I(y) (x ∈ I), where the self-field is
≤ (sup density)·2d^{1−β}/(1−β) = O((w+b)d), and F_p(x) → F_p(0) uniformly (F_p is smooth on (−∞,p)). So
A(p,d) → A_0(p) = [[F_p(p), D_0(1−p)^{1−σ}], [F_p(0), D_0]] uniformly on K. Continuity of p ↦ A(p,d) for fixed d follows
from the continuity of P_I(x,p), P_D(x,p) in p with uniform domination, term by term in the Neumann series.
Rescaling x ↦ (x−1)/(1−p) (q ↦ 0, p ↦ −1, 0 ↦ −r, r = 1/(1−p)) gives
  det A_0(p) = −D_0(1−p)^{-β} r^{σ−1} Φ(1/(1−p)),
which by R5 is > 0 for p < p_* = 1 − 1/r_* and < 0 for p > p_*. Given δ > 0 (with K = [p_*−δ, p_*+δ] ⊂ (0,1)), for
d < d₁ the continuous function det A(·,d) has opposite signs at p_* ± δ, so it vanishes at some p ∈ (p_*−δ, p_*+δ).
There the kernel is spanned by (a_22, −a_21) → (D_0, −F_p(0)), and F_p(0) < 0 by Lemma S (0 < p), so for d₁ small
w, b > 0. ∎

Remark. The atom at 0 of the two-atom problem has weight → 0 as r ↓ r_* (v_0 = D_0Φ(r) → 0); this is why a thin
interval, whose (H1)-admissible mass is forced to be O(d^{1+β}), can only appear near the threshold position p_*.
Uniqueness of p for given d is not claimed and not proved.

---------------------------------------------------------------------------------------------------------------

## §N Numerics (evidence only; mpmath, 25 digits; scripts and outputs in `code_blind_D/`)

`rstar.py` (output `rstar_out.txt`):
- K_β = c_βB(1+σ,σ) agrees with Γ(1+σ)/(Γ(1−σ)Γ(1+2σ)) (≤ 3·10^{-26}); g(m,ℓ) by quadrature (log-substituted tail)
  agrees with K_β m^{-β}₂F₁(β,1+σ;1+β;1−ℓ/m) (≤ 3·10^{-26}) at five (m,ℓ) and five β.
- Threshold (unique zero of Φ): r_*(0.05) = 2.0351284, r_*(0.2) = 2.1466428, **r_*(0.5) = 2.4039689621**
  (p_* = 1 − 1/r_* = 0.5840212516), r_*(0.8) = 2.7272227, r_*(0.95) = 2.9261400. Φ(2) < K_β(2^{1−σ} − 2^{-β}) − 1 < 0 at
  all five β (the proof's bound). Φ strictly increasing on a 399-point grid of (1, 21), β = 0.5.
- Independent check of R5(a), β = 0.5: for r = 1.2 r_* and r = 2 r_*, the kernel of M from the closed forms is positive,
  (w₀,w₁,b) = (1.2859, 3.2694, 1) and (8.5669, 3.9081, 1); direct quadrature of W_ν(x) − W_ν(t) for the resulting
  measure (atoms + explicit densities) gives |·| ≤ 2·10^{-7} for x ∈ {p₀, p₁, 0.5, 0.1}, t ∈ {0.5, 3, 20} (quadrature
  accuracy of the singular, slowly decaying integrands; the same code gave O(1) errors before the tail was
  log-substituted). For r = 0.9 r_* the kernel is (−0.514, 2.761, 1): w₀ < 0, as R5(a) predicts.
`checks2.py` (output `checks2_out.txt`), β = 0.5:
- R1 step 4: Ψ_θ(σ−1) = 0.99999998, Ψ_θ(σ) = 1.0000000 for θ = 0.3, 0.7; Ψ_θ(σ − 1/2) = 0.70, 0.52 < 1 (convexity).
- Lemma A: F_{−1}(−s)/s^{1−σ} = 0.5604, 0.556458, 0.5564183 for s = 10^{-2}, 10^{-4}, 10^{-6}; c_βD_0 = 0.5564179.
- R5(b): atoms at −R^{j−1}, j = 1..n, half-line [0,∞): the kernel of the n × (n+1) system is strictly positive for
  n = 2, 3, 4 and R ∈ {3, 6, 20}; for R = 2.2 (< r_*) the second weight is negative in all three cases.
No numerical test of R6 at finite d was run (time box).

---------------------------------------------------------------------------------------------------------------

## Verdict (level 1)

| | result | extra hypotheses | main cited inputs |
|---|---|---|---|
| R1 | proved | none | M. Riesz/BGR Poisson kernel of an interval and Bucur 2016 Thm 2.10 (continuous, weighted-L¹ data); Deny's theorem on ℝ (positive Radon μ with supp generating ℝ, continuous h ≥ 0); `lem:powerfield`, `lem:derivative` |
| R2 | proved | none | R1, `lem:pointwise`, Theorem I |
| R3 | proved | none | `lem:pointwise` ((H1)), `lem:gap`; self-contained averaging argument |
| R4 | proved | none | Lemma PR, edge lemma, R1, R3, `lem:screening`, Theorem K |
| R5 | proved | none | R4, `lem:gap`, Theorem I/J; elementary Gamma-function convexity for r_* > 2 |
| R6 | proved (estimates in outline) | none | R5, Bucur 2016 Thm 2.10 (interval screening), contraction estimate ‖𝒜‖ = O(d^{1+β}) |

No discrepancy with the statements was found. Points a referee should check against the written proof:
(1) R1 needs a regularity step (a σ-harmonic *measure* has a continuous density) before any Martin/Choquet–Deny
argument; here it is done by mollification and radius averaging (Lemma PR). (2) The exclusion of an atom at the
boundary (R1, R4) comes from the blow-up P_{B_δ}(x,p) → ∞ of interval Poisson kernels touching the atom. (3) In R4 the
positivity b > 0 is obtained from Theorem K, not from the value of the constant. (4) In R5(a), w₁ > 0 and b > 0 are
automatic from the sign pattern of M; only w₀ > 0 is a condition, and it is exactly Φ(r) > 0. (5) R6 is the least
detailed part: the uniform convergence A(p,d) → A_0(p) and the continuity in p are stated with the estimates that
drive them but not written out line by line. Not compared with `constructor_D.md` (not read, as instructed).
