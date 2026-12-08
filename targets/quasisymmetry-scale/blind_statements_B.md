# Blind reconstruction B — statements only (target quasisymmetry-scale, problem N083, second pass)

Allowed reading: `NOTE.md` §§1–5; the FINAL paper `paper/quasisymmetry-scale/main.tex` (verified first pass: question (b) of NPS §7.2 is YES for every c < j_{0,1};
you may cite its lemmas — the transplantation formula T_n, the contour-deformation estimate, Proposition B); published literature (download to /tmp only).
Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, every audit file, `AUDIT.md`, the earlier `blind_reconstruction.md`.

Notation (as in the paper). 𝓗_n = real spherical harmonics of degree n on 𝕊², λ_n = n(n+1); B(x, r) geodesic disc; ratio(f, D) = Area({f > 0} ∩ D)/Area(D); 𝐧 the north pole.
j_{ν,1} = first positive zero of the Bessel function J_ν (j_{0,1} ≈ 2.405, j_{1,1} ≈ 3.832). For each radius r the harmonic may depend on r (for a single nonzero u, the ratio on
B(𝐧, r) tends to ½ as r → 0, so "one u for all r" is impossible).

## Claims to reconstruct (prove or refute each, with your own proof)

**W1 (beyond j_{0,1}: one diameter).** For every c < j_{1,1} there is n_0(c) such that for n ≥ n_0 and every r ∈ (0, c/n] there is u ∈ 𝓗_n ∖ {0} with u(𝐧) = 0 and
ratio(u, B(𝐧, r)) ≤ 4.04/log n (≤ 8.1/log λ_n). (Orientation only: the claimed construction uses a background which, rescaled, is ∝ −|J_1(|Y|) sin φ| — negative off a
thin strip along one diameter — produced from an entire "jump function" S ≈ sgn Im ζ, glued from erf-type functions, inside the paper's transplantation and
contour-deformation framework.)

**W2 (every c > 0).** For every c > 0, with k(c) = min{k ≥ 1 : j_{k,1} > c}, for n ≥ n_0(c) and every r ≤ c/n there is u ∈ 𝓗_n ∖ {0} with u(𝐧) = 0 and
ratio(u, B(𝐧, r)) ≤ 4.04 k(c)/log n. In particular the refined question (b_c) has a positive answer for EVERY c > 0 (with C = 8.1 k(c) ≍ c).

**W3 (growing radii).** There are c_n → ∞ and u_n ∈ 𝓗_n ∖ {0} with u_n(𝐧) = 0 and ratio(u_n, B(𝐧, c_n/n)) ≤ 4.04 log log n / log n → 0 (not with a fixed C).

**W4 (star obstruction; sharpness of j_{k,1}).** Let f ∈ 𝓗_n ∖ {0}, x ∈ 𝕊², n > c/π. If the positive set of f in B(x, c/n) lies within rescaled distance w of a union of rays from x
whose largest angular gap is α ≤ π, then c ≤ w/sin(α/2) + j_{π/α,1}(1 + o(1)) as n → ∞. In particular for k diameters (α = π/k) the threshold j_{k,1} cannot be exceeded with veins of
width o(1).

**W5 (fixed backgrounds).** If u_n ∈ 𝓗_n and U_n(Y) = u_n(exp_x(Y/n))/m_n (m_n > 0) converge in L¹(D(0, c)) to b, and ratio(u_n, B(x, c/n)) → 0, then c ≤ j_{0,1} unless b ≡ 0.

Decide each claim. Pay attention to: uniformity in r ∈ (0, c/n]; the exact bounds for the jump function (erf/erfc estimates) and their effect on the area of the positive set;
the background sign on the whole cap; the role of Barta-type eigenvalue comparison in W4; constants.

## Output
Write `targets/quasisymmetry-scale/blind_reconstruction_B.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with the key
idea), then complete proofs or counterexamples. Code (if any) in `code_blindB/` (single-threaded, < 1 MB). Numerics are evidence only.
