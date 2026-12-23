Curated by Paata Ivanisvili

# NOTE_last: Problem 8 (N113) for n = 7 and beyond, state at the end of the run

Constructor of busemann-petty-8-dim-n, 22 December 2026, 16:43 PT. **No theorem is claimed; n = 7 is not proved.** Notation of `constructor_A2.md`; [proved] = short proof given here, not audited; [numerical] = floating point, inequalities tested on a grid only.

## 1. What closes the part λ̂ < 1.10 (ball and heavy tails) [numerical]
The programme of `constructor_A2.md` fails there because it bounds Var A by ν₄²Var ρ^{n−1}. Five additions remove this; each is an exact relation.
1. *The same direction v* [proved]. Unknown law of (h,x,A,ρ)(v), ρ ≤ h ≤ x, with E F(ρ) = E[J·F(x)] for all F (Lemma 1 there). So E[(A−e)ρ^{n−1}] and E[hρ^a], E[hA] are linear.
2. *Degree 4 apart from degrees ≥ 6* [proved]. Unknown matrices G₂, G₄ ≥ 0, the parts of degree 2 and 4 of the covariance matrix C of f = (ρ^{n−1}, ρ^{−3}, ρ^{n+2}, h); C−G₂−G₄ ≥ 0, and the matrix (E⟨∇f_i,∇f_j⟩) is ≥ 2nG₂+4(n+2)G₄+6(n+4)(C−G₂−G₄).
3. *Signs* [proved; Lemma 13 of busemann-petty-8-small-n for degrees ≥ 6]. The multipliers of R in degrees ≥ 6 lie in [−ν₆,ν₈], so t = R p satisfies ‖t_{≥6}‖² ≤ −(ν₆−ν₈)⟨t_{≥6},p_{≥6}⟩+ν₆ν₈‖p_{≥6}‖²; degrees 2 and 4 are exact in G₂, G₄.
4. *h in the matrices* [proved]. ⟨∇log ρ,∇h⟩ ≥ h−ρ, so E⟨∇ρ^a,∇h⟩ ≥ aE[ρ^a(h−ρ)] for a > 0 and ≤ for a < 0; and (n−1)E[F(ρ)(h−A^π)] ≥ E[ρF′(ρ)(h−ρ)] for F, F′ ≥ 0.
5. *Position* (min(ρ,x₀)^{n−1})₂ = 0 [proved]. It exists: maximize E[ρ_{LK}ⁿΓ(ρ_{LK})] over L ∈ SL(n), Γ(t) = ∫_t^∞min(τ,x₀)^{n−1}τ^{−n−1}dτ; this tends to 0 at infinity, and the proof of Lemma 3 applies. Then A has a part of degree 2 only from ρ > x₀. With m̂ = E min(ρ,x₀)^{n−1}, L = m̂^{(n+2)/(n−1)}, λ = Eρ^{n+2}, |K| = κ_n: L ≤ (n+2)q_u² ≤ L+n(λ−L).

*Evidence.* Random parameter points (λ̂,T,m,e,E h,E ρ^{−3}) that are compatible with the first-moment relations; a point is closed if multipliers with a margin ≥ 10⁻⁵ were found. `code_last/random_n*.txt`:

| n | λ̂ | T up to | closed | not closed |
|---|---|---|---|---|
| 7 | 0.5–1.9 | 0.75 | 153 of 154 | 1 (margin 6·10⁻⁶ only) |
| 8 | 0.7–2.2 | 0.75 | 42 of 45 | 3 undecided |
| 10 | 0.8–1.8 | 0.75 | 11 of 17 | 6 undecided |

(12 seconds per point; "undecided" = time, solver failure or margin below 10⁻⁵.)
The three hardest points for n = 7 (T = 0.05–0.65) had stayed undecided with ρⁿ in place of ρ^{−3}; with ρ^{−3} they closed for all seven values of E ρ^{−3} that were tried. **The negative power is essential.** Relations 1–4 were tested on bodies of revolution with (min(ρ,x₀)^{n−1})₂ = 0, n = 7 and 9 (`check_relations.txt`): no violation.

## 2. The exact obstruction
**Isolated points close; no covering by cells exists yet.** A proof needs finitely many certificates for the set of the six parameters, and the margins at the points are only 10⁻⁵ to 10⁻³.
- *Two parameters.* Normalize E min(ρ,x₀)^{n−1} = 1; then A = g·R ρ^{n−1}, N = |K|/κ_n, all other means are free (as in the programme for Problem 5). n = 7, points (g,N) with λ̂ ∈ [1,1.3], T ≤ 0.15, 7 seconds each (`two_parameters_scan.txt`): closed for g = 1 (6 of 6) and g = 1.02 (5 of 6), but only 2 of 6 for g = 0.98 and 0 of 5 for g = 0.95. So two parameters alone are probably **not** enough.
- *Width of cells* at (g,N) = (1,1.02), λ̂ ∈ [1.03,1.12], T ≤ 0.03 (`two_parameters.txt`): width 0.004 in N is harmless; width 0.001 in g costs 60 % of the margin; width 0.004 in g fails. Reason: g multiplies a non-constant function in the equation, so a certificate for one g loses in first order at another g.
- *Not started for n = 7:* a certificate with a double zero at the ball; a bound for T in the new position from stage 1; interval arithmetic.

## 3. Best idea for a successor
1. Dual semidefinite programme as in `busemann-petty-5-linear/code_A2/search.py`: one matrix condition for every even degree l (this contains 2 and 3 above and is stronger), *all* multipliers affine in the parameters. Parameters g and N, and for g < 1 also cells for λ̂ and E h. First test: does (g,N) = (0.98,1.03) close, and with which extra parameter?
2. The verification is three-dimensional only: Ψ = Ψ₁(h,x,A)+Ψ₂(h,A,ρ), so for each box in (h,A) one maximizes over x and over ρ separately.
3. At the ball there should be much room at second order [heuristic]: linearizing the equation, h has in degree 4 only a part of order ν₄ of that of ρ^{n−1}, but h ≥ ρ, and E(h−ρ) is of second order.
4. No uniform argument in n. For n = 10 the same programme already leaves a third of the points undecided; I do not know whether this is the solver or the method.

Programs in `code_last/`: `p8_extended.py`, `random_points.py`, `check_relations.py`, `p8_two_parameters.py`, `two_parameters_scan.py`, with outputs.
