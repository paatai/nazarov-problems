Curated by Paata Ivanisvili

# Blind reconstruction A: the centroid and the circumcentre relative to the diameter in dimension three (N121)

**State of this file: working version, 22 December 2026, 14:00 PT, written before the hints were opened.** Statements: `blind_statements_A.md`, md5 7b58a0f445aec8f18b983f1952d9e62d.

| statement | state at 14:00 PT |
|---|---|
| Statement 1, sharpness of `c_3/2` | proved (facts (b)) |
| Statement 2 | proof found, even for `|p+q| <= 0.2|p-q|`; its rigorous program `code_blind_A/planar.cpp` has passed (14:00 PT); text to be written |
| Statement 1, inequality | reduced to a finite computation (below); the numerical search shows that it holds with a margin; the rigorous program is not written yet |

## Record: what was found without the hints (level 1)
Suppose `o = 0`, `R = 1`, `|g| >= c = (c_3/2)·diam K`, `v = g/|g|`. By Carathéodory there are three contact points `p_1, p_2, p_3` whose triangle meets `{-tv: t >= 0}` (or two antipodal ones: fact (a)). Each of the following excludes a configuration.
- (A) Half-planes through the axis `Rv`. Each section `W` of `K` contains `o`, the point `g` at height `>= c`, and the point `b` of the triangle's boundary in this half-plane. The largest value `U(b;c)` of `∫_W (z-c)ρ` is `max{ρ_b^2 c(2z_b-3c)/24, max_ψ [sin^2ψ/8-(c/3)(1-cos ψ)+T(0,b,u_ψ)]}` (+ a term if `b` is high), `T` the integral over a triangle. If the integral of `U` over all half-planes is negative, the configuration is excluded.
- (B) Half-planes through the line of two contact points at distance `2l`: if all centroids of admissible sections have height `< c_3 l`, the configuration is excluded.
- (C) `16c^2+2(1+3t)c > 8`, `t` the depth of the lowest contact point (inequality of the sheet).
- (D) Statement 2, for nearly antipodal pairs.
- Lower bounds for the diameter: `|p_i-p_j|`, `(8/3)^{1/2}`, and `(2+2δ)^{1/2}`, `δ` the distance of `o` from the triangle.
A numerical search (13:43–13:51 PT) finds no configuration that escapes; the smallest margin is 0.0047 with the constant 0.15 in (D) and 0.0139 with 0.2.
