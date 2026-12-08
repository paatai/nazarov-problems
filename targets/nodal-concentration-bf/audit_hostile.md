# Hostile audit — nodal-concentration-bf (P100-Q3 / N095)

Auditor role: hostile auditor (2026-12-08). Version audited: `NOTE.md` (locked note, first pass) and `constructor_A.md`
(first pass, 2026-12-08), as committed in `fc82b603`. Scratch code: `code_hostile/`.
Status: IN PROGRESS (saved incrementally).

## 0. Summary of verdicts (filled in at the end)
(pending)

## 1. Sources re-checked by the auditor (not taken from the note)
- NS 2016, arXiv v1 TeX `data/src/P100/main.tex`, lines 203–244: Theorem 1 exactly as quoted in (F3): hypotheses (ρ1) ∫|λ|⁴dρ<∞,
  (ρ2) no atoms, (ρ3) not supported on a linear hyperplane; conclusion a.s. and L¹ convergence of N_S(R;F)/vol S(R) to ν for
  every bounded open convex S ∋ 0; N_S(R;F) = number of components of Z(F) **contained in** S(R) (lines 204–206). ✔
- NS 2016 §4.1 (lines 1269–1300), "Almost surely, zero is not a critical value": proof uses C^{2−} smoothness and a bounded
  density of (f,∇f); this is the Bulinskaya fact cited in (F4). ✔
- NS 2016 measurability (lines 1771–1798): counts of components contained in an open set are lower semicontinuous on
  C¹_* (functions for which 0 is a regular value). ✔ (used below for the closed-square counts, see §3 item M.)
- NS 2016 App. C (lines 3740–3778): if spt ρ is not contained in a quadric, then (ρ4) holds, so ν>0.
  Remark: under (W1)–(W3), β>2 gives q∈L¹, so q̂ is continuous and ≢0, hence ≠0 on an open set; so **ν>0 automatically**
  under (W1)–(W3). The note's "ν>0 holds e.g. if q̂≠0 on an open set" is therefore always the case (not an error).
- RV19 TeX (`/tmp/nbf/d_1711.05009`, lines 335–347): Thm 1.4(1) gives exactly C₀exp(−c₀s) for |κ|≤Ce^{−c|x|²}; (2) gives
  C₀s^{4−α+δ}; line 349: concentration for BF/Kostlan "is not known (neither from below nor from above)". ✔
- BMR20 TeX (`/tmp/nbf/d_1811.08169/updated.tex`, lines 330–347): Cor. 1.6 gives c₄exp(−γ s^{dα/(d+α)}) for every γ>0 when
  κ≤c₂e^{−β|x|^α}; for BF (d=α=2) this is speed s¹. ✔
- McAuley arXiv:2601.04002 (Jan 2026) TeX lines 139–145: "For general Gaussian fields, somewhat weaker lower concentration
  bounds were proven [rv19,bmr20]" with exp(−c′R^{dα/(d+α)}); Cor. 2.x gives only O(R^{−N}) two-sided. ✔
So the note's §3 (known results, exponents) is accurate.

## 2. Standard facts (F1)–(F8)
- **(F1) Kolmogorov–Chentsov / C² version — VALID.** E|Z_α(x)−Z_α(y)|² = ‖∂^αk(·+x−y)−∂^αk‖₂² ≤ |x−y|²‖∇∂^αk‖₂² is
  correct for |α|≤2 (needs derivatives of order ≤3 in L²). Gaussianity gives all moments, Kolmogorov gives continuous versions
  of Z_α=(∂^αk)∗W, and the L²-identity ∂^αk(x+he_i−·)−∂^αk(x−·)=∫₀^h ∂^{α+e_i}k(x+te_i−·)dt, applied through the isometry W and
  extended from rational (x,h) by continuity, gives Z_α∈C¹ with ∂_iZ_α=Z_{α+e_i}. (The note states the conclusion and the key
  estimate; the derivative identification is one routine line.)
- **(F2) independence — VALID.** Jointly Gaussian, mutually uncorrelated families generate independent σ-algebras; supp q_r ⊂
  B̄_{2r}, so F_r(x) depends on W|_{B̄(x,2r)}; sets at mutual distance >4r have disjoint 2r-neighbourhoods. The continuous version
  is measurable w.r.t. the completed σ-algebra (countable dense set + continuity), which suffices.
- **(F3) NS LLN — VALID.** (ρ1): ∫|λ|⁴|q̂|² = (2π)^{−4}Σ_{i,j}‖∂_i∂_jq‖₂² (ordered pairs; the note's "c Σ_{|α|=2}" is correct up
  to the harmless multiplicity convention). (ρ2): |q̂|²dλ is absolutely continuous. (ρ3): a nonzero L¹ density is not carried
  by a hyperplane. The form used — E N_{S□}(t;F)/t² → ν with "contained in the open square" — is exactly NS's.
  E N_S(R;F)<∞ for every R (monotone in R for convex S∋0, finite for large R by L¹-convergence), as needed in Prop. 1(2).
- **(F4) Bulinskaya + compactness consequence — VALID.** (F(0),∇F(0)) has covariance diag(‖q‖², (4π²∫λ_iλ_j|q̂|²)) which is
  non-degenerate because |q̂|² is not carried by a line; (F,∇F):ℝ²→ℝ³ is C¹. The decreasing-events/compactness argument for
  P{Crit_μ(F;Q)≠∅}→0 is correct.
- **(F5) Borell–TIS — VALID** as stated (Adler–Taylor Thm 2.1.1; countable index set, a.s. finite sup). The strict/non-strict
  inequality at the threshold is immaterial (take limits).
- **(F6) Hoeffding's lemma — VALID.**
- **(F7) Sobolev H²⊂C⁰ on unit squares — VALID as stated, but MISAPPLIED in Lemma 1 (gradient part); see §3, Lemma 1.**
  The covering remark (a square of side s≥1 is a union of unit squares contained in it, also for non-integer s) is correct.
- **(F8) convex geometry — VALID.** vol{x∈K: d(x,∂K)≤t} = ∫₀^t per(K_{−u})du ≤ t per K (inner parallel bodies are convex
  subsets of K); Steiner in the plane: vol(K+B̄_t)=vol K+t per K+πt².
