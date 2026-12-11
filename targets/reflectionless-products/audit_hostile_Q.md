# Hostile audit Q (constructor_Q.md, seventeenth pass)

Audited: `targets/reflectionless-products/constructor_Q.md`, md5 0c15cdbe8adfa7a22b73a1f8bba756c1, against
`paper/reflectionless-products/main.tex` (version 14, FINAL). Scratch: `code_hostile_Q/check_Q.py` (evidence only).
`blind_statements_Q.md` and blind reconstructions of Q were not opened. No git write command was run. Time box 30 min.

## Overall verdict

**VALID WITH FIXES.** No fatal, serious or moderate error was found. Every [proved] claim survives. The fixes F1–F5 below
are references, quantifiers and wording; none changes a statement or a proof step.

| Claim | Verdict |
|---|---|
| Lemma Q.0 (well-posedness under restricted growth alone) | VALID WITH FIXES (F2, wording) |
| Lemma Q.1 (ℓ_ν(g) = −Γ_Ω(g)) | VALID (F1: section reference) |
| Lemma Q.2 (first variation) | VALID |
| Theorem Q, (a)⇔(b)⇔(c) with one c; the weak forms (b₀),(c₀); uniqueness and equality of the constants | VALID WITH FIXES (F3, quantifier) |
| "not a single atom" is not needed in Theorem Q (Remark Q.6) | VALID |
| Remark Q.3, Remark Q.4 | VALID |
| Lemma Q.7 (far field) | VALID |
| Corollary Q, strong form (no same-c / same-mass / goodness hypothesis) | VALID WITH FIXES (F4, wording) |
| Necessity of "not a single atom": δ_{0.1} versus δ_{−0.1} | VALID |
| Further consequences (two bullets) | VALID |
| Consequence in ℝ^d via thm:A | VALID WITH FIXES (F5, wording of the summary sentence) |
| §4.3 rearrangement case [proved]; general quantile route [failed] | VALID (correctly tagged) |

## Checks performed, claim by claim

### Definitions (paper §1.2, §2, eq:WOmega, eq:Gamma, §subsec:goodwindows)
* ℓ_ν(g) = B_ν(g,ψ) + ∫k(gν)(1−ψ)dν with H_{g,ψ}(t,τ) = ½[g(τ)ψ(t) − ψ(τ)g(t)] and k(gν)(t) = ∫k(t−τ)g(τ)dν(τ).
  lem:local(b) (stated for ν locally finite with restricted growth, no reflectionlessness) rewrites it as
  ½∬_{J×J}k(t−τ)[g(τ)−g(t)] + ∫_{ℝ∖J}k(gν). The constructor uses exactly this.
* Γ_Ω(g) = ½∬_{Ω×Ω}k(t−τ)(g(t)−g(τ)) + ∫_Ω gW^Ω. Note the opposite orientation (g(t)−g(τ)) of the pair term.
* "Good window" (finite upper density of both endpoints) and W^Ω on [a,b] are defined in §subsec:goodwindows for any
  locally finite ν. The paper states lem:goodwindow and 𝒥_Ω under the standing hypothesis of §sec:nonperiodic
  (ν reflectionless, not a single atom, c from prop:WI). The constructor extends 𝒥_Ω^{(c)} to arbitrary c ∈ ℝ and to
  good windows of zero mass, where it is identically 0. This is a legitimate definitional extension, and it is stated.

### Lemma Q.0 — VALID WITH FIXES
(1) Admissibility is the dyadic sum of lem:goodwindow(a), which uses nothing but the density bound. For the existence of good
windows: by Lebesgue–Besicovitch (Mattila Thm 2.12, Radon ν against Lebesgue), Lebesgue-a.e. point has finite upper density.
(2) The bounds 0 < k(t−τ) ≤ (a−τ)^{-β} for τ < a ≤ t, and the symmetric bound at b, are correct. For |τ| ≥ R = 2(|a|+|b|)+2,
the segment between t−τ and −τ stays at modulus ≥ |τ|/2, so |κ| ≤ β|t|(|τ|/2)^{-1-β}. Dominated convergence then gives
W^Ω ∈ C[a,b]. **F2:** the sentence "On the remaining bounded set the integrand is bounded" is false as written near a and b.
Replace it with: "On {τ ∉ (a−1,b+1) : |τ| < R} the integrand is bounded by 2. On (a−1,a) and (b,b+1) it is dominated by
(a−τ)^{-β}+1 and (τ−b)^{-β}+1, which are ν-integrable by admissibility."
(3)–(5) Correct. In (5), W^Ω(s) − W^Ω(t) = ∫_{τ∉[a,b]}[k(s−τ) − k(t−τ)]dν > 0 iff ν(ℝ∖[a,b]) > 0. No reflectionlessness is used.
So (b) and (c) are meaningful under restricted growth alone, as claimed.

### Lemma Q.1 (ℓ_ν(g) = −Γ_Ω(g) for g ∈ Lip₀, supp g ⊂ (a,b), ∫g dν = 0) — VALID
* Pair term: J×J and Ω×Ω differ by pairs with a coordinate equal to b, which is ν-null. With the opposite orientation,
  the first term of Γ_Ω is −I. Absolute convergence holds because |k(z)||g(t)−g(τ)| ≤ L|z|^{1−β}.
* Exterior term: for τ ∈ supp g and t ∉ J, |κ(τ,t)| ≤ η^{-β}+1 if |t| < R, and ≤ βR^{2+β}|t|^{-1-β} if |t| ≥ R. This is
  eq:farbound with the roles of the variables exchanged. I rechecked it: |τ| < R−1 and |t| ≥ R give a segment of modulus
  ≥ |t|/R. So Fubini applies on supp g × (ℝ∖J), using restricted growth.
* The renormalizing constants k(−t)1{|t|>1}∫g dν and (∫_Ω k(−τ)1{|τ|>1}dν)∫g dν vanish because ∫g dν = 0, and
  ∫g(τ)k(τ−t)dν(τ) = −k(gν)(t) because k is odd. So ∫_Ω gW^Ω dν = −E, and Γ_Ω(g) = −I − E = −ℓ_ν(g). Signs are correct.
* Comparison with the paper: this is the single-window case of lem:windowfun(b), which is used in the proof of prop:WI,
  is marked \onepass and is stated under the reflectionless standing hypothesis of §sec:noH1. The constructor does not
  rely on it: the proof is self-contained, uses only lem:local(b) and eq:farbound, and needs no admissibility of a or b
  because g vanishes near both endpoints. It is consistent with lem:pointwise under (H1) (ℓ_ν(g) = −∫gW_ν dν, while
  Γ_Ω(g) = ∫_Ω gW_ν dν) and with the defect example of rem:noH1num(a): for A t_+^{σ−1} + B t_+^σ, Lemma Q.1 gives
  ℓ_ν(g) = A²Θg(0) ≠ 0 for mean-zero g with g(0) ≠ 0, consistent with that measure not being reflectionless.
* **F1:** eq:farbound is in §3 (sec:tools, proof of lem:truncated), not §2, and it is an inequality, not a lemma.
  The standing hypothesis of §3 is restricted growth, so the substance is unchanged. Correct the reference in §0, in the
  proof of Lemma Q.1 and in the ledger.
* Numerics (`code_hostile_Q/check_Q.py`, 21 atoms, β = 0.37, Ω = (0,3]): ℓ_ν computed **from the definition of §1.2**
  with an explicit cutoff ψ, not through lem:local(b), gives 8.826081976500614. Computing −Γ_Ω(g) from eq:Gamma and
  eq:WOmega gives 8.826081976500618.

### Lemma Q.2 (first variation) — VALID
For |ε| < ε₀, points of supp g ⊂ [a+η, b−η] move by less than η, and T_ε(x) − T_ε(y) ≥ (x−y)/2. So T_ε is admissible on
both sides of ε = 0. The derivative of V_β(z+εh) is −k(z+εh)h, which is dominated by 2^βL(b−a)^{1−β}. With
V_β′ = −k this gives −(first term of Γ_Ω). The exterior term gives ∫(c−W^Ω)g dν, using U_Ω ∈ C¹[a,b]. Total:
c∫g dν − Γ_Ω(g). Numerics: a central difference gives −3.2290717272, against −3.2290717268 from the formula.

**Directions not vanishing at the endpoints (question raised by the task).** Theorem Q never derives (b) from (c) by first
variation; the route is (c)⇒(c₀)⇒(b₀)⇒(a)⇒(b). For the record:
* if g is Lipschitz on [a,b] with g(a) = g(b) = 0, then |g(x)| ≤ L·min(x−a, b−x). So id + εg is admissible for
  |ε| < 1/(2L), and the same computation gives Γ_Ω(g) = c∫g dν;
* if g(a) ≥ 0 ≥ g(b), only ε ≥ 0 is admissible, and (c) gives only the inequality Γ_Ω(g) ≤ c∫_Ω g dν;
* for g = ±1, neither sign of ε is admissible, so (c) gives nothing directly on that window.

Remark Q.5 says this correctly. *Auditor's remark (not required):* on a good window, the full identity for g Lipschitz on
[a,b] does follow from the interior identity on the same window. Take trapezoids g_n ↑ 1 with ramps (a,a+1/n) and
(b−1/n,b). The pair term of Γ_Ω(g_n − 1) is bounded by three pieces:
* 2^βν((a,a+1/n))∫_Ω(τ−a)^{-β}dν(τ) → 0, by admissibility of a;
* n(2/n)^{1−β}ν((a,a+2/n))² = O(n^{β−2}) → 0, by finite upper density;
* the symmetric pieces at b and the cross-ramp pieces, which → 0.

So far windows are not needed for that step. The constructor does not claim otherwise, so no fix is required.

### Theorem Q — VALID WITH FIXES
* (b)⇒(b₀) and (c)⇒(c₀): correct, with exhausting good windows from Lemma Q.0(1).
* (c₀)⇒(b₀): by Lemma Q.2.
* (b₀)⇒(a): by Lemma Q.1, using only restricted growth. Any g ∈ Lip₀ fits in some (a_n,b_n), and mean zero gives
  ℓ_ν(g) = −c_n∫g dν = 0.
* (a)⇒(b): prop:WI, in its good-window case, which both checks of the seventh pass confirmed (paper l. 511, l. 650,
  rem:blindroutes(b)).
* (a)⇒(c): thm:windowmin, whose standing hypotheses (ν ≠ 0, k-reflectionless, not a single atom) match the present case.
  thm:windowmin itself uses the full window identity (g = 1, t, ∫φ), which is available under (a).
* Uniqueness and equality of the constants: the test function g ∈ Lip₀ with ∫g dν > 0 is correctly built, using
  ν({b}) = 0 and inner regularity. (b), (c) via Lemma Q.2, and prop:WI all force the same c. For ν = 0 every c works,
  which is why ν ≠ 0 is assumed.
* Single atom (Remark Q.6), checked directly:
  * W^Ω ≡ −wk(−p)1{|p|>1} = wk(p)1{|p|>1} = c₀ when p ∈ (a,b), and the self term vanishes because k(0) = 0;
  * U_Ω ≡ c₀a, so every T minimizes; for c ≠ c₀, U_Ω is strictly monotone and id is not a minimizer;
  * when p ∉ [a,b], everything vanishes.

  So the equivalence holds without "not a single atom", and only the uniqueness of the minimizer needs it. VALID.
* **F3 (quantifier):** in (b₀) and (c₀), state "there exist good windows Ω_n = (a_n,b_n] with a_n → −∞, b_n → +∞ and
  constants c_n such that …". The "for every exhausting sequence" reading is also equivalent, by (a)⇒(b), but the text
  should say which reading is meant.

### Remarks Q.3, Q.4 — VALID
Q.4 uses thm:IPs (atoms are isolated), and Φ is C² near p (W^Ω ∈ C^∞(a,b)). The energy change of splitting the atom is
−(w²/4)(2h)^{1−β}/(1−β) + O(h²) < 0. For a single atom the same holds with Φ constant.

### Lemma Q.7 — VALID
The coefficients a_n = (β)_n/n! lie in (0,1]. The tail bound ‖σ‖ρ^N·2ρ/t holds for t ≥ 2ρ. The least nonzero moment M_N
exists, because polynomials are dense in C[a,b] (Riesz representation). The limit at −∞ is −(−1)^N a_N M_N.
Numerics (σ with M_0 = 0, M_1 = 0.45, β = 0.37): |t|^{β+1}F_σ(t) → βM_1 = 0.1665 at both ends (0.16656 at t = 10⁴,
0.16644 at t = −10⁴), with the predicted signs.

### Corollary Q, strong form — VALID WITH FIXES
* Step 0: if ν′ is 0 or a single atom, then ν(D) < ∞, so ν is finite and nonzero, hence a single atom by thm:F (checked:
  "ν ≠ 0 finite k-reflectionless ⇒ ν = cδ_p"). So prop:WI applies to both measures. Also ν({|t|>T}) = ∞ for every T.
* Step 1: Ω₁ ⊂ D is good for ν′ too, since D is open. On D∖Ω₁ the measures are equal and κ(t,·) is absolutely integrable
  (Lemma Q.0(2)). On [a,b], κ(t,·) is bounded, since dist([a₁,b₁],[a,b]) > 0. The subtracted window constants agree.
  So W_ν^{Ω₁} − W_{ν′}^{Ω₁} = F_σ − C(σ). Subtracting the two window identities, with constants c and c′, gives
  ∫g h dν = 0 for all g Lipschitz on [a₁,b₁], with h = F_σ − C(σ) − (c−c′) continuous. Density of Lipschitz functions
  in C[a₁,b₁] gives h = 0 ν-a.e. on Ω₁.
* Step 2: h is one global function on D, independent of the window. So the Lindelöf covering gives h = 0 ν-a.e. on D.
* Step 3: points t_n with h(t_n) = 0 and |t_n| → ∞ exist, because ν charges every {|t|>T}. Since F_σ(t_n) → 0,
  C(σ) + c − c′ = 0.
* Step 4: Lemma Q.7 and ν({|t| ≥ T₀}) = ∞ force σ = 0. Then C(σ) = 0 and c = c′.

**How the hypotheses are removed (question raised by the task).** The strong form does **not** use thm:windowmin or the
uniqueness of the window minimizer at all. Equal masses (σ = 0) and equal constants (C(σ) = 0 ⇒ c = c′) are conclusions,
not hypotheses. The mechanism is that ν is infinite (thm:F), so the window identity tests the difference of the two
exterior fields at points |t| → ∞, where a nonzero compactly supported σ has a non-vanishing far field. Only §4.3 uses
window minimality, under equal masses, and its [failed] tag for split atoms is honest.

The proof uses prop:WI on interior-supported or arbitrary Lipschitz g on good windows Ω₁ ⊂ D. Its global constants c and
c′ are what make h one function on all of D. This is a legitimate dependence on the doubly-confirmed good-window case of
prop:WI.

**F4:** in the "In the form asked" paragraph, state explicitly "with ν ≠ 0 not a single atom". Otherwise the paragraph,
read alone, is contradicted by the δ_{0.1}/δ_{−0.1} example two paragraphs later. Also note that the exceptional case is
exactly "both measures are 0 or single atoms", since ν′ agreeing with a finite ν off a compact set is finite.

**Counterexample δ_{0.1} vs δ_{−0.1} — VALID.** Both are k-reflectionless (prop:B). Both constants are wk(p)1{|p|>1} = 0,
since |p| < 1. The window (−1,1] is good for both (ν vanishes near ±1), each has mass 1 in it, both vanish outside it, and
they are distinct.

**Further consequences — VALID.** Each follows from Corollary Q applied to ν′ = ν+σ, respectively ν′.

### Consequence in ℝ^d — VALID WITH FIXES
For Borel B ⊂ ℝ∖[−T,T], ν(B) = μ([0,1)^{d−1}×B) = ν′(B), because [0,1)^{d−1}×B ⊂ {|x_d|>T}. Also
μ = c𝓗^{d−1}|_{ℝ^{d−1}×{p}} (c ≥ 0) iff ν = cδ_p. Then thm:A and Corollary Q apply, and rem:reduction(b) covers the
version with a common rigid motion. The characterization of reflectionless products by (b)/(c) via thm:A(i)–(iii) is
correct, including ν = 0, where (a), (b) and (c) all hold trivially.

**F5:** the summary sentences ("Two reflectionless product measures that agree outside a slab coincide …" in §0, and
"determined by its restriction to the complement of any slab parallel to its hyperplanes") should say that both measures
are products m_{d−1}⊗ν, m_{d−1}⊗ν′ with respect to the **same** hyperplanes, and that the slab {|x_d| ≤ T} is parallel to
them. The precise statement already does this. If T = 0, replace [−T,T] by [−1,1]: Lemma Q.7 needs a < b, and enlarging
the compact set is harmless. Optionally, "unless one of them" can be replaced by "unless one (equivalently both) of them".

## Required fixes (all minor, fully specified)
* **F1.** eq:farbound: change "§2" to "§3 (sec:tools, proof of lem:truncated)", and describe it as an inequality, not a
  lemma, in §0, in Lemma Q.1 and in the ledger.
* **F2.** In the proof of Lemma Q.0(2), replace "On the remaining bounded set the integrand is bounded" with the
  domination stated above.
* **F3.** In (b₀) and (c₀), fix the quantifier: "there exist good windows Ω_n with a_n → −∞, b_n → ∞ and constants c_n".
* **F4.** In "In the form asked", add "ν ≠ 0 not a single atom". Note that the exception is "both are 0 or single atoms".
* **F5.** In the ℝ^d summary sentences, say "same hyperplanes, slab parallel to them". Handle T = 0 by enlarging the slab.

Not audited: the ledger's statements about which earlier passes confirmed prop:WI (good windows), thm:windowmin, thm:F,
thm:A and prop:B were checked only against the paper's own verification record (l. 511, l. 650, §sec:nonperiodic
preamble), not re-derived.
