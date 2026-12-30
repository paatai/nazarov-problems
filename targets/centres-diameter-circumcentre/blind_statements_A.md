Curated by Paata Ivanisvili

# Statements for the blind reconstruction (N121, target `centres-diameter-circumcentre`, Part 1)

Prove or refute each statement. Nothing about the proof is given here. Published theorems may be quoted with exact references.

## Setting

K is a convex body (compact, convex, with interior points) in R^d, d >= 2; g is its centroid, B(o,R) the smallest ball that contains K, D = diam K. A contact point is a point of K with distance R from o. Delta_d is the supremum of |g-o|/diam K over all convex bodies K in R^d.
For m >= 1 let Delta^m = {w in R^{m+1} : w_j >= 0, sum w_j = 1} with Lebesgue measure dw, and let T_m be the set of all concave functions T : Delta^m -> [0,infinity), not identically 0, with T(w)^2 <= sum_{0<=i<j<=m} w_i w_j for all w. For 1 <= m <= d-1 let

  h_{m,d} = (d-m)/(d-m+1) * sup_{T in T_m} ( int T^{d-m+1} dw / int T^{d-m} dw ),   h*_d = max_{1<=m<=d-1} h_{m,d}.

May be quoted: |g-o| <= c_d R for every convex body K in R^d, where c_d is the sharp constant, and c_d is approached by the bodies {(x,z) in R x R^{d-1} : (x,|z|) in F, <z,e> >= |z| cos eps}, eps -> 0, F = convex hull of [-1,1] x {0} and {x^2+y^2 <= 1, y >= (d+1)c_d/d}.

## Claims

**Theorem 1.** Let p_0,...,p_n be contact points of K with o in their convex hull, and let v be a unit vector with <p_j-o,v> = 0 for all j. Then <g-o,v> <= h*_d diam K. (Consequently |g-o| <= h*_d diam K if g-o is orthogonal to all p_j-o.)

**Theorem 2.** The constant h*_d in Theorem 1 is optimal for every d >= 2, and Delta_d >= h*_d.

**Corollary 3.** (a) h_{1,d} = c_d/2. (b) h_{m,d} > (d-m)/(d-m+1) (m/(2(m+2)))^{1/2}. (c) h_{m,d} <= (d-m)/(d-m+1) (m/(2(m+1)))^{1/2}.

**Corollary 4.** For c >= 0 the function T_c(w) = min{ (sum_{i<j} w_iw_j)^{1/2}, min_j w_j/c } (for c = 0: only the first term) belongs to T_m.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
