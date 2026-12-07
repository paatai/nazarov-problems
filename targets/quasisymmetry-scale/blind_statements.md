# Blind reconstruction — statements only (target quasisymmetry-scale, problem N083)

Allowed reading: `NOTE.md` §§1–3 only (source, precise questions (a), (b), (b_c), known results), the source `data/src/P034/` and
`data/pdf/P034.txt` (Nazarov–Polterovich–Sodin, Amer. J. Math. 127 (2005); "NPS" — you may use their constructions, in particular the entire
function of NPS §6.1 and their transplantation of it to spherical harmonics, with their proofs), and published literature with precise references
(download to /tmp only). Forbidden: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`, every audit file, and `AUDIT.md`.

Notation. 𝕊² the round unit sphere, 𝐧 the north pole, ℋ_n the real spherical harmonics of degree n, λ_n = n(n+1), B(x, r) the closed geodesic disc,
ratio(f, D) = Area({f > 0} ∩ D)/Area(D). P_n is the Legendre polynomial, j_{0,1} = 2.4048… the first zero of J_0, and ϑ_{n,1} the first zero of
ϑ ↦ P_n(cos ϑ).

## Claims to reconstruct (prove or refute each, with your own proof)

**Q1 (asymmetry at the wavelength scale).** For every c ∈ (0, j_{0,1}) there is n_0(c) such that for every n ≥ n_0(c) there is u_n ∈ ℋ_n with u_n(𝐧) = 0 and
ratio(u_n, B(𝐧, r)) ≤ 17/log n (≤ 35/log λ_n) for every r ≤ c/n. In particular question (b) of `NOTE.md` has the answer YES (radii r_n = c/n ≍ λ_n^{−1/2}).
(The constructor's claimed mechanism, which you need not follow: NPS's transplanted example, with the estimate proved through an exact integral formula
for the transplantation whose kernel is a polynomial, so that the integration path avoids the region where the NPS function is huge; the remaining
order-one distortion is the background −P_n(cos ϑ). Prove Q1 by any correct route, or refute it.)

**Q2 (obstruction to sign-definite backgrounds).** If f ∈ ℋ_n, f ≢ 0, then f is not ≤ 0 on any closed geodesic disc of radius > ϑ_{n,1}, and
ϑ_{n,1} ≤ j_{0,1}λ_n^{−1/2}. Consequently, for a disc D = B(x, r), a geodesic diameter ℓ of D and S = {y : dist(y, ℓ) < w/2}, f cannot be ≤ 0 on D ∖ S when
r > 2ϑ_{n,1} + w/2.

**Q3 (centring is free beyond the wavelength).** Let f ∈ ℋ_n, f ≢ 0, and s > ϑ_{n,1}. If ratio(f, B(y, s)) ≤ ε for some disc B(y, s) (not necessarily
centred at a zero), then there is a zero x of f with ratio(f, B(x, 2s)) ≤ 4ε.

## Output
Write `targets/quasisymmetry-scale/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim,
with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
