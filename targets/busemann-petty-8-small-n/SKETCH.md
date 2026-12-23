Curated by Paata Ivanisvili

# SKETCH: Problem 8 of Busemann and Petty (N113) in small dimensions

Last change: 22 December 2026, 16:30 PT. Notation: `constructor_A2.md`, Section 1 and 3.

## State

| n | state | file |
|---|---|---|
| 3 | proved | `targets/volume-product-intersection-body/` |
| 4 | proved, audited | `constructor_A.md`, `code_A/` (frozen) |
| 5 | proved, audited, blind reconstruction done | `constructor_A2.md`, `code_A2/` (frozen) |
| 6 | proved, audited, blind reconstruction done, recorded | `constructor_A3.md`, `code_A3/` (frozen) |
| 7 | **not proved.** Light tails close in tests; missing: spiky bodies | `NOTE_last.md`, `code_A4/` (exploratory), `SKETCH_7.md` |
| ≥ 8 | not done | `SKETCH_7.md` |

(The section on n = 6 of earlier versions of this file is superseded by `constructor_A3.md`. (M4) and (M5) below are not needed there.)

## Lemmas for n ≥ 6 (derived on paper, checked numerically, NOT audited)

**(M) Master inequality.** K a solution, any linear position, Eρ^{n−1} = 1, z = ρ^{n−1}, T = |∇log ρ|, sec α = (1+T²)^{1/2}, s₀ = N^{1/n}, x = h/s₀, A = E a^{n+1}, t = a−1. Let M(a), P ≥ 0, γ be functions with
 a^{n+1}(1−x+P(x))+(1−x^{−n})/n ≤ M(a)−γ(x) for all values (a,x) that can occur. (H)
Then 1+EΨ ≤ v·(1+E M(a)−Eγ(x)), where Ψ = z(sec α−1)+z sec α·P(ρcos α/s₀).
*Proof.* E x a^{n+1} = (v/V)A, E x^{−n} ≤ 1. Integrate (H): e₀ := A(1+π)−(v/V)A ≤ e := E M−Eγ, π = E[a^{n+1}P(x)]/A. So (1+π)V/v = 1+e₀/((v/V)A), and (v/V)A = E x a^{n+1} ≥ E[x a^{n+1}+(x^{−n}−1)/n] ≥ ((n+1)/n)E aⁿ−1/n ≥ 1. As e₀ ≥ 0 (V ≥ v, π ≥ 0), (1+π)V/v ≤ 1+e. Finally V = E[z sec α], and Vπ = (nκ_n)^{−1}∫P(h/s₀)dS_K = E[z sec α·P(ρcos α/s₀)], because dS_K = nκ_nV(a^{n+1}/A)dσ and h(ν) = ρcos α at the point ρ(w)w with the normal ν. ∎

**(M1) Effective inradius.** With k(x) = r₁/(r₁+x) and g(x) = min over 0 ≤ T ≤ ((x/r)²−1)^{1/2} of [sec α−1+sec α·P(x/(s₀sec α))−k(x)T²]: Ψ ≥ |∇ω(ρ)|²+ρ^{n−1}g(ρ), ω'(x)² = k(x)x^{n−3}. One can take r₁ = (0.8…1)·s₀ instead of the inradius r = (3λ/(n+2))^{1/2}; the loss g is small near ρ = 1.

**(M2) Free linear term.** M(a) = δ+βt+C″t² is allowed, and E M = δ+C″E t², because E t = 0. For a fixed value τ of E t² the best (δ,β,C″) is a small linear program in a. For n = 6, λ = 1.5: C″ = 1.4–2.4, δ = 0.037, β = 0.11–0.29 instead of C' = 5.0–5.6 (this is the gain that closes λ ≥ 1.4).

**(M3) Broad effect.** If μ = σ{ρ > X} > 0, then h ≥ X cos θ on the θ-neighbourhood of this set, so σ{h > y} ≥ σ(cap of radius β(μ)+arccos(y/X)), σ(cap β(μ)) = μ (Lévy). [For even sets two caps of measure μ/2 are better, by the isoperimetric theorem in real projective spaces; not needed.] As a function of μ the right side is concave; on [μ_min,μ_max] it is at least its chord, which is linear in the distribution of ρ. So E γ(h/s₀) = ∫σ{h > s₀y}dγ(y) enters the linear program through extra variables H_i ≥ (chord_ij).

**(M4) Convexity rows.** If ρ(w) = X, then ρ ≥ r/cos(arccos(r/X)−θ) at distance θ from w. So for X' < X, σ{ρ > X'} ≥ σ(cap of radius β(μ)+arccos(r/X)−arccos(r/X')). Again a chord.

**(M5) Tail cells.** Extra cells for b = E(Q−Q(1.4))₊, and, for small b, the splitting of `constructor_A2.md`, Section 6.

## n ≥ 7

(M)+(M1)+(M2) alone: n = 7: −0.04 … −0.09 at λ = 1.2, −0.10 … −0.13 at λ = 1.5; n = 8: −0.14 … −0.22 at λ = 1.2. The loss is now in M: C″ is 8–16 at λ = 1.2, against (n+1)/2 for small t, because of values a ≈ 1.3–1.5, which can occur only on tiny sets. What is needed: a bound for E(t²; t > 0.2), or for sup t, that is better than E t² ≤ ν_4²E y²+….
**A route without linear programming, for all n (proposal, not done).** Use (M) in the position with (ρ^{n−1})_2 = 0 ((M) holds in every linear position). Let F = ρ^{(n−1)/2}, d = n−1, q = 2(d+1)/d.
1. The left side of (M) is at least 1+(1−small)·½E[zT²] = 1+(1−small)(2/(n−1)²)E|∇F|², and v = ‖F‖_q², E F² = 1.
2. *Beckner's inequality for even functions* (J. Dolbeault, M. J. Esteban, M. Loss, Interpolation inequalities on the sphere: linear vs. nonlinear flows, Ann. Fac. Sci. Toulouse 26 (2017), Theorem 5.6; arXiv:1509.09099; statement checked): E|∇F|² ≥ (d/(q−2))·[1+(d²−4)(2*−q)/(d(d+2)+q−1)]·(‖F‖_q²−‖F‖_2²), 2* = 2d/(d−2). Here the bracket is 1+2(d+2)/(d²+1), and d/(q−2) = (n−1)²/2. So v−1 ≤ ½E[zT²]/[…], and the share χ = 2(d+2)/(d²+2d+5) of ½E[zT²] is left for Var a: χ = 0.35, 0.30, 0.26, 0.21, 0.10 for n = 6, 7, 8, 10, 20.
3. With p = (−Δ)^{−1}R²(z−1) (degrees ≥ 4): Var a = E∇z·∇p ≤ (n−1)(E zT²)^{1/2}(E z|∇p|²)^{1/2}. If E z|∇p|² ≤ W·(ν_4²/(4(n+2)))·Var a, then Var a ≤ (9W/(4(n+1)²(n+2)))E[zT²].
4. So it is enough that C″·9W/(4(n+1)²(n+2)) < χ/2 (up to the small terms and δ). With C″ = (n+1)/2: W < 8.7, 9.7, 10.6, 12.3, 21 for n = 6, 7, 8, 10, 20; C″ is larger in reality, so about half of this. For the ball W = 1. The weight is now z = ρ^{n−1} alone, without the factor 1+ρ/r of the first version of this idea.
What is missing: an explicit W (moments of polynomials of degree 4 with respect to zdσ, higher degrees by positive kernels), and the control of large values of t in C″.

## Second identity (near the ball, all n)

(1/n)E[x^{−n}−1+n(x−1)]+(1−v/V) ≤ −E[(x−1)(f−1)], f = a^{n+1}/A. The linear part of the right side is −(n+1)Σ_kλ_kE[x_ky_k]; degree 4 helps (λ_4 > 0), so only degrees ≥ 6 remain, with the ratio 15/((n+3)(5n+25)).
