Curated by Paata Ivanisvili

# Reflectionless measures via the Riesz square-function identity (notes, 21 December 2026, 21:15 PT)

Background results (under review; use them as black boxes and say so): `targets/riesz-square-function/SKETCH.md` and Section 0.1 of `catalog/recheck/sweep2_B.md`. For good pairs (s,d) — min(s,d-s)<=3, or d<=11 — the identity
int |R^s mu|^2 dmu = (1/(2(s-1))) int dmu(x) Q_x(mu),  Q_x(mu)=iint B_x(y,z)dmu(y)dmu(z) >= 0,
holds for smooth compactly supported densities, and Q_x(mu) is a sum of squares of Mellin–spherical coefficients of mu around x; Q_x(mu)=0 only if mu is s-homogeneous about x (with vanishing first spherical moment). A measure that is s-homogeneous about every point of its support is c H^k on a k-plane with k=s.
Equivalently Q_x(mu) = 2 int |X-x|^{-s-1}[U(X)-U(x)-(X-x).grad U(X)]dmu(X), U=|x|^{1-s}*mu, grad U=-(s-1)R^s mu.

Targets (sheets in `problems/`):
1. **N052(a)** (JN19, Question 1.2(a)): for non-integer s, is every reflectionless measure with mu(B(x,r))<=r^s zero? For good pairs, in particular for the first open case d=3, 1<s<2, and for all non-integer s in (1,d-1) when d<=11.
2. **N055** (JN19, Question 10.4, growth at infinity of non-zero reflectionless measures, 1<s<d-1): if N052(a) holds, the question is answered (vacuously) for these pairs. Otherwise improve the exponent: lead 3 in `catalog/recheck/sweep2_B.md`.
3. **N051 / N052(b)** (integer s=n, AD-regular reflectionless measures: must they be flat?), for good integer pairs, in particular codimension one: leads 2 and the block "N051 and N052" of `catalog/recheck/sweep2_B.md` (flatness if U is constant on the support; epsilon-regularity; blow-downs).
4. **N047** (maximum principle below codimension one): Eiderman–Nazarov 2018 derive the maximum principle from the triviality of reflectionless measures by a compactness argument (check exactly what they need and whether their compactness step is verified for 1<=s<d-1).

Difficulties to face honestly:
- The identity is for finite measures; a reflectionless measure has infinite mass. With mu_R=chi_R mu, R^s mu_R = c - R^s(mu-mu_R) on supp mu, which is c + O(|x|/R) in the middle of B_R and has a logarithmic boundary layer near the sphere |x|=R. So the localized identity gives
  int Q_x(mu_R)dmu_R(x) <= C(1+|c_R|^2)mu(B_R), c_R = the renormalized field at the centre; is c_R bounded?
  This is only a Carleson-type bound: on average O(1) non-conical scales per point, not zero.
- Try to improve it: at scales where mu is close to conical about most points of its support, mu is close to a flat measure, i.e. (for non-integer s) has small density; then the errors shrink with the density and the bound can be iterated (self-improvement) down to zero density. Make this rigorous, including the points and scales where it fails.
- Alternatively follow Jaye–Nazarov 2019 (JEMS 21, 549–583) and Jaye–Nazarov–Reguera–Tolsa 2020 (Memoirs AMS 1293): how do they prove Proposition 3.3 (s in (d-1,d): reflectionless => zero)? Is the only missing ingredient for 1<s<d-1 the Wolff energy bound for measures with bounded R^s (now available for good pairs)? Does a reflectionless
  measure with growth automatically have bounded R^s_mu (Jaye–Nazarov 2018, part I)? If yes, N052(a) for good pairs may follow quickly from the Mateu–Prat–Verdera bound (N041).
- For integer s: the Carleson bound gives that an AD-regular reflectionless measure is close to flat at most points and scales; exact flatness needs rigidity (constancy of U on the support, or an epsilon-regularity theorem). In codimension one, stationarity of v=|u-c| and Cheng–Wang, arXiv:2503.23318 (two-valued harmonic functions), may help.

Deliverable: `constructor_A.md` (format of `targets/EIGHTEENTH_PASS_BRIEF.md`), with every claim clearly conditional on the identity (Theorems 1-3 of the riesz-square-function target) where it is used.
