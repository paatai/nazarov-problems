Curated by Paata Ivanisvili

# NOTE_last: Problem 8 of Busemann and Petty (N113) in ℝ⁷ — not proved

22 December 2026, 16:30 PT. All numbers are floating point on single test cells (`code_A4/`, exploratory): lower bounds of E F, positive = closed. **No covering, no verification, no theorem.** Notation of `constructor_A3.md`.

**1. Set-up that works for light tails.** (a) *Position:* for every continuous G ≥ 0 with ∫^∞G(z)z^{−n−1}dz < ∞ every body has a linear image with G(ρ/s₀)₂ = 0 (proof of Lemma 3 in `busemann-petty-8-dim-n/constructor_A2.md`). I use G(z) = z^{n+2} up to x₀, then linear in z^{n−1}, constant from x_t = 1.6–1.75 on. Parameters: λ̂ = s₀^{n+2}E G/N, the tail τ = Eρ^{n+2}/N−λ̂ ≥ 0, and N. (b) *Moments:* the second moments of the marginals are (n+2)q_u² = λ̂+n⟨Mu,u⟩, M ≥ 0, tr M = τ; a convex function of M is largest for rank one, so Eρ^{n+p} ≤ c_pN·E_u(λ̂+nτu₁²)^{p/2}, p > 2. (c) Lemma 13 (`SKETCH_7.md`) for y truncated at x_t, several Faber–Krahn levels for the far part, Lemma 12 as an extra gain only where ρ is still near s₀.
*Result:* the degree 2, the main loss before, is almost gone. Tested cells with τ ≤ 0.06 close, except the one that contains the ball: λ̂ = 1.2: D₁−D_T = 0.13; λ̂ = 1.1: 0.12; λ̂ = 1.0: between 0 and +0.002. τ = 0.1 is the border at λ̂ = 1 (+0.0003 in small cells, slightly negative in larger ones; at λ̂ = 1.1, 1.2 still 0.09, 0.06). At the ball F ≥ 0.8(x−1)² for |λ̂−1|, τ ≤ 5·10⁻⁴ (tested for |x−1| > 0.012), but not for τ ≤ 2·10⁻³: a covering needs very small cells there. For n = 8 this version fails at the ball.

**2. The exact obstruction: spiky bodies.** Missing for n = 7: *there is no solution with λ̂ ≈ 1 and τ ≥ 0.1.* Values for λ̂ = 1.0, x₀ = 1.0, the two cells with the smallest N (of five):

| τ | 0.1 | 0.2 | 0.3 | 0.4 | 0.8 |
|---|---|---|---|---|---|
| value | +0.0003 | −0.007, −0.014 | −0.063, −0.074 | −0.17, −0.15 | −0.95, −0.78 |

(For τ ≥ 0.4 the parameter search is not converged; these values are uncertain by about 0.05.) Worst distribution for τ = 0.2: ρ/s₀ ≈ 0.80 (25 %), 1.02 (75 %), and 1.83 on a set of measure 0.001. There, per unit mass: energy +28, degree 2 of ω −16, **sections −62**, volume −23. The isotropic position does not help: it closed at λ = 1.8, 2.0, 2.4, but not at 1.4, 1.5, 1.65 (−0.02 … −0.05 for the smaller N), and heavy tails are its worst cells there (small N; λ = 1.1: −0.05; λ = 1.35: −0.12). So a stage with another position does not remove these bodies.

**3. Best idea.** The section term is C″E t² with C″ ≈ 15–17. This constant is needed only for t ≈ 0.5, but a spike makes small t on a broad band, where about (n+1)/2 = 4 is right. *Prove a bound for E M(a) with a small constant for the part R y_f of t that comes from the far points.* Test with the constant 6 there (hypothetical): τ = 0.2: −0.001, +0.018; 0.3: −0.019, +0.010; 0.4: −0.005; but 0.6: −0.15, −0.08; 0.8: −0.5. So this gives τ ≤ 0.4 at best, and **something else is needed for τ ≥ 0.5; I have no candidate.** (At λ̂ = 1 such a body has (n+2)(det Cov K)^{1/n}(|K|/κ_n)^{−2/n} ≥ 1.18, because the product of the eigenvalues of (n+2)Cov K is at least λ̂^{n−1}(λ̂+nτ). So an upper bound 1.18 for this quantity, for solutions, would do; the isotropic stage gives about 1.7.)
*Tried without success:* (i) Convexity rows ((M4) of `SKETCH.md`): at τ = 0.2 at most +0.01, no gain at τ = 0.4. (ii) Busemann's intersection inequality for star bodies, E|t|ⁿ ≤ (E|y|^{n/(n−1)})^{n−1}, allows a term θt₊ⁿ in M, but the a priori bound of the right side is too large (E|y|^{7/6} ≤ 0.36 … 0.8). A version for functions without degree 2 would be the right tool.

**4. Order for a successor.** The bound of 3; then τ ≥ 0.5; only then the covering in (λ̂,τ,N), the cells at the ball, and a second program as in `code_A3/verify_n6.py`. Start: `code_A4/test_cells.py` (example in its header).
