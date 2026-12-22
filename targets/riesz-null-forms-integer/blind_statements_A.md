Curated by Paata Ivanisvili

# Statements only: the s-Riesz transform and positive quadratic forms (problems N037, N041, N045, N046, N050, N056)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## 1. Definitions

- d >= 2 is an integer, s is real, 1 < s < d. K(u) = u|u|^{-s-1} for u in R^d \ {0}. S = S^{d-1}, and (Y_{lm})_m is an orthonormal basis in L^2(S) of the real spherical harmonics of degree l >= 0.
- "Measure" means non-negative Borel measure on R^d, finite on bounded sets. For a measure mu and eps > 0, R^s_eps mu(x) = int_{|x-y|>eps} K(x-y) dmu(y). R^s_mu is *bounded on L^2(mu)* with norm N if ||R^s_eps(f mu)||_{L^2(mu)} <= N ||f||_{L^2(mu)} for all eps > 0 and all f in L^2(mu) with bounded support.
- mu has *growth* Lambda if mu(B(x,r)) <= Lambda r^s for all x in R^d and r > 0.
- For three distinct points x, y, z put P = |x-y|^2, Q = |x-z|^2, R = |y-z|^2, let M be the largest and m the smallest of |x-y|, |x-z|, |y-z|, and

      p_s(P,Q,R) = K(x-y).K(x-z) + K(y-x).K(y-z) + K(z-x).K(z-y).

- **Definition.** The pair (s,d) is *positive* if there is a function B(P,Q,R), defined for all triples of squared mutual distances of three distinct points and continuous there, with B(P,Q,R) = B(Q,P,R) and the following properties. Write B_x(y,z) = B(P,Q,R).
  - (A1) B(P,Q,R) + B(P,R,Q) + B(Q,R,P) = c p_s(P,Q,R) with a constant c > 0.
  - (A2) |B(P,Q,R)| <= C M^{-s-1} m^{1-s}.
  - (A3) There are continuous, bounded, even functions b_l: R -> R, l = 0,1,2,..., such that for every bounded real function rho with compact support and every x in R^d

        int int B_x(y,z) rho(y) rho(z) dy dz = sum_{l,m} int_R b_l(tau) | int |y-x|^{-s-i tau} Y_{lm}((y-x)/|y-x|) rho(y) dy |^2 dtau,

    and there are constants c_l > 0, N_l > 0 with b_l(tau) >= c_l tau^2 (1+|tau|)^{-N_l} for all l and tau, and b_1(tau) >= c_1 (1+|tau|)^{-N_1} for all tau.

## 2. Claims

**Theorem 1.** The pair (s,d) is positive in each of the following cases (s real, d an integer, 1 < s < d):
 (a) s <= 13 (every dimension d > s);
 (b) d <= 50 (every s in (1,d));
 (c) d - s <= 3.

**Theorem 2.** Let (s,d) be positive, for instance let (a), (b) or (c) hold.
 (i) If mu is a finite measure with growth Lambda and s is not an integer, then

      int int_0^infinity ( mu(B(x,r)) / r^s )^2 (dr/r) dmu(x) <= C ( liminf_{eps->0} int |R^s_eps mu|^2 dmu + Lambda^2 mu(R^d) ),   C = C(s,d).

 (ii) If s is not an integer, mu has no atoms and R^s_mu is bounded on L^2(mu) with norm N, then for every cube Q: int_Q int_0^infinity ( mu(Q cap B(x,r)) / r^s )^2 (dr/r) dmu(x) <= C N^2 mu(Q).
 (iii) If s is not an integer, mu is finite, H^s(supp mu) < infinity, and R^s_mu is bounded on L^2(mu) and mu has growth, then mu = 0.
 (iv) If s = n is an integer, 1 < n < d, mu is n-AD-regular and R^n_mu is bounded on L^2(mu), then mu is uniformly n-rectifiable, with constants that depend only on n, d, the regularity constant and the norm.
 (v) If s = n is an integer, 1 < n < d, E is H^n-measurable with 0 < H^n(E) < infinity and R^n is bounded on L^2(H^n restricted to E), then E is n-rectifiable.

**Theorem 3 (structure of the set of positive pairs).** Let D be the set of all pairs (s,d) (s real, d an integer, 1<s<d) that are positive.
 (i) If (s,d') is in D and s < d < d', d an integer, then (s,d) is in D.
 (ii) If (s',d') is in D, d < d' is an integer and 1 <= j <= d'-d is real with s'-j > 1, then (s'-j, d) is in D.

(So in the coordinates s and d-s the set of positive pairs is stable under decreasing d-s, and under decreasing s by at least 1.)

## 3. Published theorems that may be used as black boxes

For Theorems 1 and 3: none; textbook facts only (Funk–Hecke formula, Gegenbauer polynomials, Beta integrals, Gauss' formula for 2F1 at 1, Stirling's formula, Fourier transform on R). A computer-assisted proof must use exact rational arithmetic and must say precisely what is verified and why it implies the claim.
For Theorem 2: Mattila, *Geometry of sets and measures in Euclidean spaces*, Theorems 6.2 and 6.9 (densities); David–Semmes, *Analysis of and on uniformly rectifiable sets*, Part II, Chapter 2 (the bilateral weak geometric lemma is equivalent to uniform rectifiability); B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112, Theorems 3.1 and 3.2;
J. Azzam, X. Tolsa, Geom. Funct. Anal. 25 (2015), 1371–1412, Theorem 1.1; N. Edelen, A. Naber, D. Valtorta, Math. Z. 310 (2025), no. 3, Paper 45, Theorem 2.11.

## 4. Not claimed

- Nothing for pairs with s > 13, d > 50 and d - s > 3.
- It is not claimed that such pairs are not positive.
- No statement about best constants. In (iv), (v) nothing is said about unbounded operators.
