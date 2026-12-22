Curated by Paata Ivanisvili

# SKETCH: N028, one single operator on one weight, dimension n >= 2

22 December 2026 (Pacific time), started 03:55. Main problem: **N028**, item "other single operators on one weight, for instance one Riesz transform for n >= 2 (is a power of [w] lost, as for H alone?)". N017 is not needed.

Notation: N = norm of T on L^2(w), A_S sparse operator, sigma = 1/w, m = multiplier of T (homogeneous of degree 0, smooth on the sphere).

## Ideas

1. **Weights that depend on one variable (survives; this is the main idea).** Let m(e) = m(-e) for a unit vector e. For w(x) = w(x.e) take the Fourier transform in the variables orthogonal to e. At frequency lambda, T is c Id plus a convolution with a kernel lambda k(lambda t), |k| integrable and decreasing: an average at ONE scale. So N <= C [w]^{1/2} for every such weight, whatever its A_infinity constant is. For w = |x.e|^{-1+eps} the sparse operators have norm ~ 1/eps = [w]. So [w]^{1/2} is lost, more than for H (1/4).
2. **Existence of e (survives).** K real: Im m is odd and continuous on a connected sphere, n >= 2. K complex, n >= 3: Borsuk-Ulam. So all these operators behave alike; dimension one is special. (The condition m(e) != m(-e) for all e is Uchiyama's condition for {1,T} to characterize H^1.)
3. **Upper bound (survives).** Random signs: sum over R in S, R in Q, of w(R) is at most C N^2 w(Q). With the testing theorem: norm of A_S <= C [w]^{1/2} N. All p: exponent (1/2) max(1,1/(p-1)).
4. **All Riesz transforms together (survives, p = 2).** They characterize H^1, so N replaces N^2 and the loss is [w]^{1/4}; the example for H can be lifted.
5. **[w] against N (survives).** For H: [w] <= 4N^2. For one Riesz transform in n >= 2 only [w] <= C N^4 is true, because the kernel has zeros: weights (delta + distance)^{+-2} to two half-hyperplanes in the plane x_1 = 0.
6. Opposite direction: "for n >= 2 less is lost than for H" fails by 1.
7. Best power of N alone, norm of A_S <= C N^b for one Riesz transform: 2 <= b <= 3 from 1, 3, 5. Heuristics (cubes where w is spread or concentrated in the direction x_1) suggests 5/2. Not settled.

## Second stage (after the first look at the literature, 04:40 PT)

**A. The right general statement is a dichotomy for finite families.** Let T_1,…,T_m be homogeneous operators with smooth Omega_j and multipliers m_j, and N = max ||T_j|| on L^p(w).
Condition (J): for every unit vector xi there is j with m_j(xi) != m_j(-xi). By Janson and Uchiyama (Acta Math. 148 (1982), Corollaries 1, 2) this holds if and only if
{1, T_1,…,T_m} characterize H^1. Since m_j(xi)-m_j(-xi) = -2 pi i * integral of Omega_j over the half sphere around xi, (J) also says that some T_j 1_D has a logarithm at the boundary point with normal xi.
* If (J) fails: weights of one variable; the loss is [w]^{1/2} (p = 2).
* If (J) holds: int M(w 1_Q) <= C N w(2Q); random lattices (good cubes) give the packing Sum_{R in Q} w(R) <= C N w(Q); the loss is at most [w]^{1/4} (p = 2) when the Omega_j have no common zero.
**B. One inequality behind both cases.** With m = the larger of the two packing constants of w and sigma: ||A_S|| <= C N m^{1/2} for every p. (J): m <= CN. Without (J): m <= CN^2.
Proof idea for p < 2: principal cubes F of sigma; random signs on the cubes R; inside one F the averages of sigma are comparable, so the k-th generation has sigma-mass 2^{-k}, and one may take the coefficients
2^{delta k}; they dominate the number of cubes R that contain a point. So only the number of generations of principal cubes is paid, and with the exponent 1/2.
**C. p != 2 for H.** ||A_S|| <= C ||H||^{3/2} for every p, and the loss is [w]^{1/(p+2)} for p >= 2, [w]^{1/(3p-2)} for p <= 2. The example of the sheet has to be changed: with the weights scaled as for p = 2
the martingale differences cost N^{1/q-1/2}, q = min(p,p'), so the mass at the zeros of H gamma must be smaller by the factor N^{q/2-1}.
**D. To check.** Nieraeth's Theorem A claims sup ||A_S|| <= C||T||^2 for each non-degenerate T; in the proof [w]_2 <= C||T|| is used, the proposition quoted gives only [w]_2 <= C||T||^2, and for one Riesz transform
the first inequality is false (idea 4 above). So for operators with zeros of Omega the quantitative part needs a proof.

## Third stage (05:20 PT): the power of the norm for ONE Riesz transform (idea, to be checked)

Claim: n >= 2, all p: ||A_S||_{L^p(w)} <= C N^2 (1 + log N), N = ||R_1||. (So the power 2 of the example with one-variable weights is right up to one logarithm; [w]_{A_p} may be as large as N^{2p}.)
Take a cube R of S and a cube P of comparable size with 3R in P, and sigma' = sigma 1_Q (testing).
* bad: <sigma'>_{2^k P} > K_0 2^{k/2} <sigma>_R for some k >= 0. Lerner's bound for f -> sum <f>_{2^k R} 1_R (growth k+1) lets us absorb them.
* type 1: the w-heaviest small cube of R and some sigma-heavy small cube of P are separated in the direction x_1: random signs as in Lemma 7, cost N m_sigma^{1/2} <= C N^2.
* type 2: sigma' in P sits in a thin slab |x_1 - t| < eps l. The kernel of R_1 has one sign on each side of the slab, so R_1(sigma' 1_slab) is >= C_1 <sigma>_R on one side and <= -C_1 <sigma>_R on the other side,
  C_1 as large as we want; the far part varies only by C K_0 <sigma>_R. So |R_1 sigma'| >= <sigma>_R / 2 on a set F(R) in P minus smaller cubes, and w(R) <= C N^p w(F(R)). The sets F(R) are disjoint:
  sum <sigma>_R^p w(R) <= C N^{2p} sigma(Q), without any packing constant. The passage from this to (sum <sigma>_R 1_R)^p costs a logarithm.
