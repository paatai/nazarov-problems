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
