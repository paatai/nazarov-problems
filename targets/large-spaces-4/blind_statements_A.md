Curated by Paata Ivanisvili

# Statements (target large-spaces-4, constructor A)

Statements only. Prove or refute each of them from the definitions below. The constructor's report and the hints file are not to be read before the reconstruction is finished.

## Definitions

- |x|_2 is the Euclidean norm of x in R^m, and B_2^m the Euclidean unit ball. For x, y in R^m, x y is the coordinatewise product, |x| = (|x_1|, ..., |x_m|), and x >= 0 means x_j >= 0 for all j. A sign vector is an element of {-1,1}^m.
- K is a compact convex symmetric subset of B_2^m (it may have empty interior). h_K(x) = max{ <x,v> : v in K }.
- d(K) = min over b >= 0, |b|_2 = 1, of max{ sum_j b_j |v_j| : v in K }.
- L(K) = max over a >= 0, |a|_2 = 1, of the least lambda >= 0 such that some v in lambda K satisfies |v_j| >= a_j for all j.
- A norm N on R^m has martingale cotype 2 with constant M if sum_k E N(W_{k+1} - W_k)^2 <= M^2 sup_k E N(W_k)^2 for every martingale (W_k)_{k >= 0} on a finite probability space with values in R^m.

One has d(K) <= 1 <= L(K).

## Theorem 1

There are absolute constants 0 < c_0 < 1 < C such that for all m, all K as above and all eps with 0 < eps <= c_0 and d(K) >= 1 - eps:

(a) L(K) <= C ( 1 + ( ln(em) e^{-c_0/sqrt(eps)} )^kappa ), where kappa = ln 2/ln(3/2);

(b) L(K) <= 1 + C eps^{1/8} if ln(em) <= exp( c_0 eps^{-1/4} ).

## Theorem 2

For every eps in (0,1) and every positive integer N there are m and a compact convex symmetric K in B_2^m with d(K) = L(K) = 1 such that for all sign vectors tau^1, ..., tau^N in {-1,1}^m there is b >= 0, b != 0, with h_K(tau^i b) <= eps |b|_2 for all i <= N.

(You may use: for all integers n >= 2, q >= 2, g >= 2 there is a finite n-uniform hypergraph with chromatic number > q and without Berge cycles of length <= g. A Berge cycle of length k >= 2 consists of distinct vertices x_1, ..., x_k and distinct edges E_1, ..., E_k with x_i, x_{i+1} in E_i for i < k and x_k, x_1 in E_k. Chromatic number > q means that every map from the vertices to q colours is constant on some edge.)

## Proposition 3

Let N be a norm on R^m with N(x) <= |x|_2 for all x and N(e_j) >= c for all j, where 0 < c <= 1, and let K be the body with h_K = N. Suppose that Lambda >= 2/c and L(K) > Lambda. Then there are a vector a >= 0 with |a|_2 = 1 and, on a finite probability space with a filtration, a bounded stopping time nu, a process Z_0, Z_1, ... whose values have coordinates +-a_j, and a predictable process D_0, D_1, ... with N(D_k) <= 3, such that: Z_{k+1} differs from Z_k in exactly one coordinate for k < nu; W_k = Z_{min(k,nu)} - D_k is a martingale; N(W_k) <= 4 for all k; and sum_k E N(W_{k+1} - W_k)^2 >= c^2 Lambda.

Consequently, if N has martingale cotype 2 with constant M >= 1, then L(K) <= 16 M^2/c^2.
