Curated by Paata Ivanisvili

# Sketch: N134, measures that maximize the cost (semi-one-sided-maximizers)

Tuesday 22 December 2026, started 10:38 PT. Main problem: N134, item 1 of the coordinator's notes. No second problem. Notation of `targets/semi-one-sided-5/constructor_A.md` (frozen) and `constructor_A2.md` (frozen).

## 1. The reduction (10:55 PT; SURVIVES, proof written in constructor_A.md)
F(μ) = e^{2μ(𝕋)}cost_μ(K)², m(M) = max over μ ≥ 0, μ(𝕋) = M. The differential of F is 2e^{2M}∫|v|²dν in every direction ν. Consequences:
F increases when mass is added; m has one-sided derivatives everywhere, m′₊(M) = 2e^{2M}V*(M)², where V*(M) is the largest value of max|v| over the maximizers;
so m(M) = 1 + 2∫₀^M e^{2t}V*(t)²dt exactly. The reduction is an identity, not only an inequality: Conjecture X is EQUIVALENT to an integrated bound for V* at maximizers.
Maximizers: |v| = V on the support; V² − |v|² is a nonnegative trigonometric polynomial of degree ≤ max K, so the maximizer has at most max K atoms.

## 2. Ideas for a bound of max|v| at maximizers (11:00–11:40 PT)
(a) *Dilation identity* (SURVIVES as a tool). Poisson smoothing μ ↦ P_r∗μ keeps the mass, δ ↦ δ(rz), and the constraint set is mapped onto itself by u ↦ u(rz).
So for every μ: ∫|D|(|v|²)dμ = ⟨Dv,v⟩ = Σ q|v̂(q)|², D = z d/dz. At a maximizer the left side is ∫(V²−|v|²)W_μ dm with W_μ ≥ μ(𝕋)/4, and a bathtub
argument gives U := V²/‖v‖² ≤ max(2, (2π⟨Dv,v⟩/(M‖v‖²))^{1/2}). FAILS to give anything new: ⟨Dv,v⟩/‖v‖² can be of order max K (k-periodic maximizers), and with
max K in place of |K| the bound is the trivial D(M, max K).
(b) *Restricted class* μ = lχ_E dm (the class of Theorem 1). Maximizer: E = top β-level set of |v|²; d log m/dl = 2∫_E|v|²/‖v‖². Needs anti-concentration of
|v|² (fraction on E ≤ γ < 1). Same difficulty as (a): it follows from U ≤ const.
(c) *n = 1.* Conjecture X for one head position says |δ̂(k)|² ≤ 4M²Σ_{i<k}|δ̂(i)|². Numerically the maximizer is the k-periodic measure (equality).
Cauchy–Schwarz on kδ̂(k) = −2Σqμ̂(q)δ̂(k−q) loses a factor k/3. Open.
(d) Opposite direction: look for maximizers with large U for sparse heads with large max K (U ≈ n/M on [1,n] would make the logarithm necessary for this
method). Numerics so far: U ≤ 0.91(1+√(n/M)).
