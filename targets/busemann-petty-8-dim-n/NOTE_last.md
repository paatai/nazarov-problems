Curated by Paata Ivanisvili

# NOTE_last: Problem 8 (N113) for n = 7 and beyond, state at the end of the run

Constructor of busemann-petty-8-dim-n, 22 December 2026, @@TIME@@ PT. **No theorem is claimed; n = 7 is not proved.** Notation of `constructor_A2.md`; [proved] = short proof given here, not audited; [numerical] = floating point, inequalities tested on a grid only.

## 1. What closes the part λ̂ < 1.10 (ball and heavy tails) [numerical]
The programme of `constructor_A2.md` fails there because it bounds Var A by ν₄²Var ρ^{n−1}. Five additions remove this; each is an exact relation.
1. *The same direction v* [proved]. Unknown law of (h,x,A,ρ)(v), ρ ≤ h ≤ x, with E F(ρ) = E[J·F(x)] for all F (Lemma 1 there). So E[(A−e)ρ^{n−1}] and E[hρ^a], E[hA] are linear.
2. *Degree 4 apart from degrees ≥ 6* [proved]. Unknown matrices G₂, G₄ ≥ 0, the parts of degree 2 and 4 of the covariance matrix C of f = (ρ^{n−1}, ρ^{−3}, ρ^{n+2}, h); C−G₂−G₄ ≥ 0, and the matrix (E⟨∇f_i,∇f_j⟩) is ≥ 2nG₂+4(n+2)G₄+6(n+4)(C−G₂−G₄).
3. *Signs* [proved; Lemma 13 of busemann-petty-8-small-n for degrees ≥ 6]. The multipliers of R in degrees ≥ 6 lie in [−ν₆,ν₈], so t = R p satisfies ‖t_{≥6}‖² ≤ −(ν₆−ν₈)⟨t_{≥6},p_{≥6}⟩+ν₆ν₈‖p_{≥6}‖²; degrees 2 and 4 are exact in G₂, G₄.
4. *h in the matrices* [proved]. ⟨∇log ρ,∇h⟩ ≥ h−ρ, so E⟨∇ρ^a,∇h⟩ ≥ aE[ρ^a(h−ρ)] for a > 0 and ≤ for a < 0; and (n−1)E[F(ρ)(h−A^π)] ≥ E[ρF′(ρ)(h−ρ)] for F, F′ ≥ 0.
5. *Position* (min(ρ,x₀)^{n−1})₂ = 0 [proved]. It exists: maximize E[ρ_{LK}ⁿΓ(ρ_{LK})] over L ∈ SL(n), Γ(t) = ∫_t^∞min(τ,x₀)^{n−1}τ^{−n−1}dτ; this tends to 0 at infinity, and the proof of Lemma 3 applies. Then A has a part of degree 2 only from ρ > x₀. With m̂ = E min(ρ,x₀)^{n−1}, L = m̂^{(n+2)/(n−1)}, λ = Eρ^{n+2}, |K| = κ_n: L ≤ (n+2)q_u² ≤ L+n(λ−L).

*Evidence.* Random parameter points (λ̂,T,m,e,E h,E ρ^{−3}) that are compatible with the first-moment relations; a point is closed if multipliers with a margin ≥ 10⁻⁵ were found. `code_last/random_n*.txt`:
@@EVID@@
The three hardest points for n = 7 (T = 0.05–0.65) had stayed undecided with ρⁿ in place of ρ^{−3}; with ρ^{−3} they closed for all seven values of E ρ^{−3} that were tried. **The negative power is essential.** Relations 1–4 were tested on bodies of revolution with (min(ρ,x₀)^{n−1})₂ = 0, n = 7 and 9 (`check_relations.txt`): no violation.

## 2. The exact obstruction
**Points close, cells do not yet.** A proof needs finitely many certificates for a set of six parameters. With exact values of the means the margins are 10⁻⁵ to 10⁻³. A version with only two parameters (normalize E min(ρ,x₀)^{n−1} = 1; then A = g·R ρ^{n−1}, N = |K|/κ_n; all other means free, λ̂ ∈ [1,1.15], T ∈ [0,0.1]) closes at the one point tried with this choice of powers, (g,N) = (1,1.02), but in none of four cells of width 0.004–0.01 within 20 seconds, also not with multipliers of the equations that are affine in (g,N). The loss is of first order in the width: the multipliers of the *inequalities* (E h^{−n} ≤ 1/N, E s ≥ N^{(n−1)/n}, …) must vary with (g,N) too.
Also missing: the certificate with a double zero at the ball; a bound for T from stage 1 in the new position; interval arithmetic.

## 3. Best idea for a successor
1. Use the two-parameter normalization and solve the *dual* problem as a semidefinite programme, as in `busemann-petty-5-linear/code_A2/search.py`: one matrix for each degree l = 2, 4, 6, …, 400, all multipliers affine in (g,N), sample points at the corners and at the centre of the cell. For n = 6 Problem 5 needed 124 certificates; with two parameters I would expect a few hundred. [estimate]
2. *Verification is three-dimensional:* Ψ = Ψ₁(h,x,A)+Ψ₂(h,A,ρ), so for each box in (h,A) maximize over x and over ρ separately.
3. *At the ball* take N, g → 1 with μ-multipliers that vanish at the ball (Section 6 of the file on Problem 5). There is much room at second order: h₄ = O(ν₄)·(ρ^{n−1})₄, but h ≥ ρ and E(h−ρ) is of second order.
4. *All n:* no uniform argument. @@NTEXT@@

Programs: `code_last/p8_extended.py`, `random_points.py`, `check_relations.py`.
