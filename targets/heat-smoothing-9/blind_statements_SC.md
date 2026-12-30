Curated by Paata Ivanisvili

# Blind statements, N213, text SC: tail functions in product spaces, general level d

**Setting.** Omega = Omega_1 x ... x Omega_n is a finite product probability space (for instance {-1,1}^n with the uniform measure), E_i = average over the i-th coordinate, N = sum_i (1-E_i), P_t = e^{-tN}. For A in {1,...,n} let Pi_A be the orthogonal projection of L^2(Omega) onto the functions that depend only on the coordinates in A and have mean 0 in each of these coordinates; N acts as multiplication by |A| on the range of Pi_A. T_d = the space of all real functions f with Pi_A f = 0 for all A with |A| < d. (On {-1,1}^n this is the usual tail space of Walsh polynomials without terms of degree < d, and N w_S = |S| w_S.) ||.||_p is the norm of L^p(Omega), <.,.> the scalar product of L^2.
For p > 1 let R = |f|^{p/2-1} f, r = |R|, alpha = 1-2/p, and
 k_p(f) = <N R, R>/||R||_2^2 (f not 0).

**Prove or disprove each of the following.**

**S1.** For p >= 2, q = p/2 and all real a, b, with R(a) = |a|^{q-1} a and G_p(a,b) = (|a|^p+|b|^p)/2-|(a+b)/2|^p:
 (R(a)-R(b))^2+alpha (|R(a)|-|R(b)|)^2 <= 4 G_p(a,b).
Consequently, on {-1,1}^n and for every f: sum_j (||f||_p^p-||E_j f||_p^p) >= <N R, R>+alpha <N r, r>.

**S2.** There is an absolute constant C such that for every finite product probability space, every p >= 2, every d >= 1 and every f in T_d, f not 0,
 d <= C k_p(f) log(2 ||f||_infinity/||f||_p).

**S3.** There are absolute constants C, c > 0 such that on {-1,1}^n, for every p >= 2, every d >= 1 and every f in T_d, f not 0:
 (a) d <= C k log(2 ||f||_q/||f||_p) with k = k_p(f), q = max(p, C k);
 (b) k_p(f) >= c min(p,d).

**S4.** Let f in T_d, f not 0, k = k_p(f), p >= 2, d >= 2, and for a function g on a product space let I_i(g) = (||R_g||_2^2-||E_i R_g||_2^2)/||R_g||_2^2, R_g = |g|^{p/2-1} g. There is a decision tree (at each node one coordinate is queried; it may depend on the values seen before) of depth at most [d/2] with the following property. For a leaf let f_leaf be the restriction of f to the leaf, a function of the coordinates that have not been queried. The leaves on which f_leaf is in T_{d-[d/2]}, is not 0, has all I_i(f_leaf) < 4k/d and has k_p(f_leaf) <= 8k carry together at least a quarter of E|f|^p.

Not claimed: that k_p(f) >= c_p d for all f in T_d on {-1,1}^n if p > 2 (this is the open conjecture).
