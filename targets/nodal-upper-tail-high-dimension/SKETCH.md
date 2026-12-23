Curated by Paata Ivanisvili

# Sketch: the upper tail in dimension m >= 3 (N095)

Started 22 December 2026, 02:54 PT. Working file, not a proof.

## Expected answer
POSITIVE: the upper tail has the natural speed R^m (n^{m/2}, L^m, T^m) in every dimension m >= 2.
Reason: k components in a unit ball cost about k^{1+1/m} (up to logarithms), not k^{2/m}. The exponent is > 1 for every m.

Heuristics. (i) Upper bound for the cost (lower bound for the probability): make F equal to a small multiple of a polynomial of degree D with D^m
components: D^m coefficients, each costs log(1/eps) ~ D log D: cost k^{1+1/m} log k. (ii) Lower bound for the cost: k peaks y with |F(y)| <= eps, log(1/eps) >= c k^{1/m} log k.
The number of independent conditions is the rank of the evaluations at the peaks on polynomials of small degree t. In exact algebra: if Y is
the set of k isolated critical points of a polynomial of degree T, the standard monomials form a lower set in N^m, so rank_t(Y) >= (t/(mT))^m k.

## Key lemma (robust version of the lower-set argument; no algebraic geometry)
Torus T^m, L_t = span{e^{i b.x}: |b|_oo <= t}, Y finite, phi = sum c_y delta_y, |phi|_(t) = norm of phi on (L_t, L^2),
N(t,eta) = number of singular values >= eta of c -> phi|_{L_t} (|c| = l^2 norm).
LEMMA D. t even: N(3t/2, sqrt2 (t+1)^{m/2} eta^2) <= 4 (3+2 log t)^m N(t,eta).
Proof: I = subspace of L_t of codimension k=N(t,eta) with sum_y |f(y)|^2 <= eta^2 |f|^2. Form B_phi(f,g)=phi(fg) on L_{t/2} x L_t. Its Hilbert-Schmidt norm^2 is
sum_a w(a)|phi^(a)|^2, w(a) = prod min(t+1, 3t/2+1-|a_i|). Split both factors into I and its complement (dimension <= k). On I x I: op norm <= eta^2 |c|.
On the complement: sum over a w-orthonormal basis phi_j of |phi_j(h)|^2 <= sum |h^(a)|^2/w(a) (Bessel), and sum 1/w over a cube is <= (3+2 log t)^m.
Iterate l times: degree t -> (3/2)^l t, log(1/eta) -> 2^l log(1/eta), rank loss (C log T)^{ml}. 2^l > (3/2)^l: the loss per point becomes a small part of the gain.

## Input from F
Gradient of F: grad F(x) - grad F(y) = A(x,y)(x-y). For critical points y != y': det A(y',y) = 0. So L_y = det A(.,y)/det D^2F(y) are Lagrange functions of Y (any analytic F).
Small Hessians: take instead points x in the nodal domain with grad F(x) = xi, |xi| <= delta common to all domains, det D^2F(x) >= c delta^m (area formula).

## Plan
1. One ball: P(k peaks) <= exp(-k^{1+1/m}/polylog). 2. Separated balls: covariance bounds from singular values + Gaussian decay. 3. Excess sum over cells <= eps R^m outside
probability e^{-cR^m}. 4. The rest of the proof of items (26)-(28) of the sheet runs already at the speed of the volume.

## Improved plan (04:00 PT): height classes instead of overloaded balls
- Better one-step form of Lemma D: use n-fold products. N(nt, poly * eta^n) <= C n (C n log(t+2))^m N(t,eta).
- Class h: peaks y with e^{-2h} < |F(y)| <= e^{-h}, h = 2^j h_0. Cubes Q of side r_h = A sqrt(h) (Bargmann-Fock type, strip) or A h (band-limited). In such a cube: K peaks of class h
  give k >= K/(C (log h)^m) points with density loss <= h/8 per point and gain h per point. So P(K_h(Q_i) >= K_i for all i) <= prod exp(-c K_i h/(log h)^m) for separated cubes.
- Hence the number of class-h peaks in RS exceeds eps_h R^m, eps_h = h^{-1/2}(log h)^m, with probability <= exp(-c h^{1/2} R^m). Sum over h = 2^j h_0: all peaks with |F| <= e^{-h_0} are
  at most eps R^m, outside probability e^{-cR^m}. Peaks with |F| > e^{-h_0}: at most C(h_0 + log sup|F|)^m per unit cell (Bezout). No greedy selection of balls.
- Points instead of peaks: phi = chi F, chi = 4r^2-|x-c|^2; for |xi| <= delta every nodal domain in the ball has x with grad phi(x)=xi; random xi: |det D^2 phi(x)| >= (delta/4r)^m for most.
- Subset selection: Fekete points for the k-dimensional space of good singular vectors: Lagrange functions with norm <= 2 sqrt(K)/eta. Hermite: l_x^2, l_x^2 (z-x)_a.

## State at 03:46 PT
- Lemma D also for algebraic polynomials (parity decomposition), checked numerically (code_A/lemmaP.py). So test functions = window x polynomial.
- Bulk: for spectral densities between two Gaussians, targets/natural-upper-tail-bf/constructor_A.md section 11.5 needs only the improved Theorem 2(i) (cells in R^m; the faces are truncated and
  need only means). For the band-limited ensembles, targets/natural-upper-tail-bandlimited/constructor_A.md section 8 needs only the improved Theorem 4(i). Same section 8 should work for Kostlan.
- Decoupling only by test functions: matrix I+E, |E|<=1/2, so det Cov >= prod |G|^{-2} 2^{-2n}. No covariance decay needed.
- Compact cases, classes h >= kappa_1 T: exact algebra. S^m in R^{m+1}, torus in R^{2m}: critical points = zeros of a polynomial system of degree n+3 in R^M, Lagrange functions
  det A(X,x)/det A(x,x) of degree C n exactly; Lemma D in dimension M.
