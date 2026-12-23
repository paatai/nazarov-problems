Curated by Paata Ivanisvili

# Sketch: N134, measures that maximize the cost (semi-one-sided-maximizers)

Tuesday 22 December 2026, started 10:38 PT. Main problem: N134, item 1 of the coordinator's notes. No second problem. Notation of `targets/semi-one-sided-5/constructor_A.md` (frozen) and `constructor_A2.md` (frozen).

## 1. The reduction (10:55 PT; SURVIVES; Theorem 1 of constructor_A.md, by Danskin's envelope theorem)
F(μ) = e^{2μ(𝕋)}cost_μ(K)², m(M) = max over μ ≥ 0, μ(𝕋) = M. The differential of F is 2e^{2M}∫|v|²dν in every direction ν. Consequences:
F increases when mass is added; m has one-sided derivatives everywhere, m′₊(M) = 2e^{2M}V*(M)², where V*(M) is the largest value of max|v| over the maximizers;
so m(M) = 1 + 2∫₀^M e^{2t}V*(t)²dt exactly. The reduction is an identity, not only an inequality: Conjecture X is EQUIVALENT to an integrated bound for V* at maximizers.
Maximizers: |v| = V on the support; V² − |v|² is a nonnegative trigonometric polynomial of degree ≤ max K, so the maximizer has at most max K atoms.

## 2. Ideas for a bound of max|v| at maximizers (11:00–11:45 PT)
(a) *Dilation identity* (SURVIVES as a tool). Poisson smoothing μ ↦ P_r∗μ keeps the mass, δ ↦ δ(rz), and the constraint set is mapped onto itself by u ↦ u(rz).
So for every μ: ∫|D|(|v|²)dμ = Σq|v̂(q)|². At a maximizer the left side is ∫(V²−|v|²)W_μ dm with W_μ ≥ μ(𝕋)/2, and a bathtub argument gives
U := V²/‖v‖² ≤ max(2, (2πf/M)^{1/2}), f the mean frequency of v. FAILS to give (U) below: f can be of order max K (k-periodic maximizers for K = {k}), and with
max K in place of |K| the bound is weaker than the known D(M, max K).
(b) *Measures with bounded density* (the class of [S5, Theorem 1]). For the maximizer E is a superlevel set of |v|², and d log m/dl = 2∫_E|v|²/‖v‖². One needs that
this fraction stays below a constant < 1. Follows from (U); no independent proof found.
(c) *One head position.* Conjecture X for K = {k} says |δ̂(k)|² ≤ 4M²Σ_{i<k}|δ̂(i)|². Numerically true, with the k-periodic measure as maximizer. The route through
Fejér means needs ∫|δ_{<k}|²(F_k∗μ)dm ≤ M‖δ_{<k}‖², which FAILS (ratio 1.22, `code_A/fejer_test.py`).
(d) *Opposite direction:* maximizers with large U for sparse heads (U ≈ n/M on 1 ≤ M ≤ n would make the logarithm necessary for this method). In 96 cases
U ≤ 1.09(1+(n/M)^{1/2}). Larger values came only from searches that had stopped at worse critical points.

## 3. Target of the report
Theorem 1 (exact formula), Proposition 2, Corollary 3 (equivalence for Conjecture X; two sufficient conditions for N134), Proposition 4 and Corollary 5.
Smallest missing lemma: (U) max|v|² ≤ C(1+(|K|/M)^{1/2})‖v‖² for all maximizers of mass M.

## 4. Second part (12:05–12:45 PT; constructor_A2.md, frozen 12:31)
- (S-min): the minimum of |v| over the support is enough in the comparison argument (at maximizers |v| is constant there). SURVIVES numerically
  (1085 climbs, 1979 local maxima); not proved. For K = {k} it reduces to (m_k): min_{supp μ}|p_k|² ≤ G.
- (m_k) for one atom: PROVED (Laguerre identity: Σ_{i<k}L_i^{(−1)}(x)² − L_{k−1}(x)² = x·(sum of squares)). Hence Conjecture X for one atom and every head {k}.
- (m_k) for several atoms: the self-terms of an atom give the positive sum, the cross terms from other atoms have no sign; the μ-average is G′/2, which can
  be negative (k = 3, two atoms). So one must choose an atom. FAILS so far.
- *Path version* (generalizes the proof of Proposition 9; not in a report). Let ρ = |δ̂(k)|/G^{1/2}. Along any path μ_s from 0 to μ with dμ_s/ds = ν_s ≥ 0:
  dρ/ds ≤ 2ν_s(𝕋) + ∫(u−1)(ρ(u+1)+2)dν_s, u = |p_k|/G^{1/2} for μ_s. So |δ̂(k)|² ≤ 4M²G for μ as soon as there is such a path that adds mass only where |p_k|² ≤ G. For one atom
  the ray works (Proposition 9). For several atoms I found no rule that keeps the condition.
- *Numerics for K = {k}* (`code_A/periodic_k.py`): for k ≤ 7 and M = 0.1, 0.3, 1, 3, 8 the best measure found is the uniform measure on a rotation of the k-th roots of
  unity, with cost² = 1+4M². So Conjecture X for {k} is sharp, and the maximizers seem to be exactly these measures. A proof that maximizers are k-periodic would
  settle the head {k}; at a maximizer this is the case of equality in V² − ‖v‖² ≥ 2|δ̂(k)|/G (constructor_A2.md, Section 4).
