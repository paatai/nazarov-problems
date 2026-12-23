Curated by Paata Ivanisvili

# NOTE_last: Problem 8 (N113) for n ≥ 7, state at the end of the run

Constructor of busemann-petty-8-dim-n, 22 December 2026, 16:42 PT. **No theorem is claimed; n = 7 is not proved.** Notation of `constructor_A2.md`. [proved] = short proof given here, not audited. [numerical] = floating point, inequalities tested on a grid only.

## 1. Four additions to the programme of `constructor_A2.md`
1. *Same direction v* [proved]. Law of (h,x,A,ρ)(v), ρ ≤ h ≤ x, with E F(ρ) = E[J·F(x)] for all F. Then E[Aρ^a], E[hρ^a], E[hA] are linear.
2. *Degrees separated, with signs* [proved]. G₂, G₄ ≥ 0: parts of degree 2 and 4 of the covariance matrix C of (ρ^{n−1}, ρ^{−3}, ρ^{n+2}, h). C−G₂−G₄ ≥ 0, and the matrix of the E⟨∇f_i,∇f_j⟩ is ≥ 2nG₂+4(n+2)G₄+6(n+4)(C−G₂−G₄). In degrees ≥ 6 the multipliers of R lie in [−ν₆,ν₈], so ‖Rp‖² ≤ −(ν₆−ν₈)⟨Rp,p⟩+ν₆ν₈‖p‖² there (Lemma 13 of the other group, one step further).
3. *h in these matrices* [proved]. ⟨∇log ρ,∇h⟩ ≥ h−ρ; so E⟨∇ρ^a,∇h⟩ ≥ aE[ρ^a(h−ρ)] for a > 0, and ≤ for a < 0.
4. *Position* (min(ρ,x₀)^{n−1})₂ = 0 [proved]. Maximize E[ρ_{LK}ⁿΓ(ρ_{LK})] over L ∈ SL(n), Γ(t) = ∫_t^∞min(τ,x₀)^{n−1}τ^{−n−1}dτ. As ρⁿΓ(ρ) ≤ min(ρ,x₀)^{n−1}, this tends to 0 at infinity, and Lemma 3 applies. A then has a part of degree 2 only from ρ > x₀.

**Effect** [numerical]. Random values of (λ̂,T,m,e,E h,E ρ^{−3}), T ≤ 0.75, compatible with the first-moment relations; "closed" = multipliers with margin ≥ 10⁻⁵ found in 12 seconds (`code_last/random_n*.txt`):
n = 7, 0.5 ≤ λ̂ ≤ 1.9: 153 of 154 (the last one with margin 6·10⁻⁶). n = 8, 0.7 ≤ λ̂ ≤ 2.2: 42 of 45. n = 10, 0.8 ≤ λ̂ ≤ 1.8: 11 of 17.
So the region λ̂ < 1.10, ball and heavy tails, is no longer special. The negative power matters: two points for n = 7 that stayed undecided with ρⁿ in place of ρ^{−3} closed with it. Relations 2 and 3 hold on test bodies of revolution (`check_relations.txt`).

## 2. The exact obstruction
**Isolated points close; there is no covering by cells.** The margins are only 10⁻⁵ to 10⁻³, and there are six parameters.
- *Two parameters are probably not enough.* Normalize E min(ρ,x₀)^{n−1} = 1, so A = g·Rρ^{n−1}, N = |K|/κ_n, all other means free. n = 7, λ̂ ∈ [1,1.3], T ≤ 0.15, 7 seconds per point: closed 6 of 6 for g = 1, 5 of 6 for g = 1.02, 2 of 6 for g = 0.98, 0 of 5 for g = 0.95 (`two_parameters_scan.txt`).
- *Cells must be narrow in g.* At (g,N) = (1,1.02): width 0.004 in N is harmless, width 0.001 in g costs 60 % of the margin, width 0.004 in g does not close (`two_parameters.txt`). g multiplies a non-constant function, so the loss is of first order.
- *Not started for n = 7:* the certificate with a double zero at the ball, a bound for T in the new position, interval arithmetic.

## 3. Best idea for a successor
The dual semidefinite programme of `busemann-petty-5-linear/code_A2/search.py` with the relations above: one matrix condition for every even degree, *all* multipliers affine in the parameters (g, N, and if necessary λ̂, E h). First test: (g,N) = (0.98,1.03). The verification is only three-dimensional, because Ψ = Ψ₁(h,x,A)+Ψ₂(h,A,ρ): in each box for (h,A) maximize over x and over ρ separately. There is no uniform argument in n; for n = 10 I cannot tell whether the solver or the method is at its limit.
