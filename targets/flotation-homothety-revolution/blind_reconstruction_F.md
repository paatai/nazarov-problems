Curated by Paata Ivanisvili

# Blind reconstruction F (level 1): Claim R

Target `flotation-homothety-revolution`, problem N123, Monday 21 December 2026. Final version.

## Verdict

| Claim | Verdict | What is used |
|---|---|---|
| R (n >= 4, span of the normals of dimension >= n-1) | **VALID**, complete proof below | E1, K = -K, elementary geometry; E2 only when the span is R^n (and there it can be avoided) |
| R for n = 2 with n-1 = 1 (one reflection) | true, trivially contained in E2 | K = -K |
| R for n = 3 with n-1 = 2 | true except possibly in one case: the reflections of K are exactly those of a dihedral group with m mirrors, m odd, m >= 3. This case is **not decided** by E1 and E2 | E1, E2 |

No correction of the statement is needed. The hypothesis is read as: there is one linear image T_0K such that the unit normals v of the orthogonal reflections R_v with R_v T_0K = T_0K span a
subspace of dimension >= n-1. Here R_v x = x - 2<x,v>v, |v| = 1. S(U) denotes the unit sphere of a subspace U.

Idea: the equation enters only through E1. By E1 the unit sphere of the span V of the normals consists of normals. Then -1 on V is a symmetry, and with -I also the reflection in V. So
the span cannot be a hyperplane.

## Step 0. The linear position, and why N is closed

Let G be the group of all g in GL(n) with gK = K. As K is bounded and 0 is an interior point, G and the inverses of its elements are bounded, and G is closed (if g_j K = K and g_j -> g, then gK is
contained in K, and the same holds for g^{-1}). So G is compact, there is a G-invariant inner product, and for a suitable linear S the group S G S^{-1} of the linear symmetries of SK lies in O(n).

*The equation is linearly invariant.* A linear T maps the parts of volume delta that half-spaces cut off from K to the parts of volume |det T| delta cut off from TK, and centroids to
centroids. So B_{|det T| delta}(TK) = T B_delta(K) = lambda TK.

*The dimension of the span is linearly invariant.* Let R_v preserve T_0K and let A = S T_0^{-1}. Then A R_v A^{-1} preserves SK, so it is orthogonal. It fixes A(v^perp) pointwise and maps
Av to -Av. Eigenspaces of an orthogonal map for different eigenvalues are orthogonal, so A R_v A^{-1} = R_w with w = Av/|Av|. Hence the normals of SK contain the normalised images under A
of the normals of T_0K, and they span a space of at least the same dimension.

So from now on **G is contained in O(n)**, N = {v : |v| = 1, R_v in G}, V = span N, d = dim V >= n-1. This position is not changed any more, so E1 can be used repeatedly. Facts:

* N = -N, and N is closed (v -> R_v is continuous and G is closed), hence compact.
* gN = N for g in G, because R_{gv} = g R_v g^{-1}. In particular R_v w is in N for v, w in N.
* -I is in G, since K = -K.

If d = n, then K is an ellipsoid by E2. (Steps 1-3 prove this again from E1 when n >= 3.)

## Step 1. If d >= 3, or if d = 2 and N is infinite, then N contains two orthogonal vectors

*N finite, d >= 3.* The lines Rv, v in N, are finitely many, and they are not contained in one plane. By the Sylvester-Gallai theorem there is a plane P (a subspace of dimension 2) that contains
exactly two of these lines, say Ra and Rb with a, b in N. [Proof: choose a linear form f that vanishes on none of the lines, and replace each line by its point on the affine hyperplane f = 1.
These points are finitely many and not collinear. Among all pairs (p, l), where l is a line through at least two of the points and p is one of the points not on l, take one with the smallest
distance. If l contained three of the points, two of them, x and y, would lie on the same closed side of the foot q of the perpendicular from p to l, with x between q and y or x = q; then the distance
from x to the line py is smaller than |p-q|, a contradiction. So l contains exactly two of the points.]
Now R_a b = b - 2<a,b>a lies in N and in P, so it is one of a, -a, b, -b. As a and b are linearly independent, it is b. So <a,b> = 0.

*N infinite, d >= 2.* N is compact, so for every eps > 0 there are v, w in N with an angle phi in (0, eps). Let p(s) be the point of the unit circle of span(v,w) at the angle s, p(0) = v,
p(phi) = w. As R_{p(s)} p(r) = -p(2s-r) and N = -N, induction shows that p(k phi) is in N for all integers k. For one of these k we have |k phi - pi/2| <= phi/2 < eps. So N contains pairs a_j, b_j
with <a_j, b_j> -> 0, and, as N is compact, a pair a, b with <a,b> = 0.

(Second proof for finite N: N is a root system, and a simple system is a basis of V. If no two of three simple roots a, b, c, taken as unit vectors, were orthogonal, their scalar products would be at
most -1/2, so |a+b+c|^2 <= 3-3 = 0, against linear independence.)

By E1, S(U) is contained in N for the plane U of these two vectors. So N is infinite in all cases; the finite case with d >= 3 is only an intermediate step that leads to a contradiction.

## Step 2. If S(U) is in N, dim U >= 2, and v is in N but not in U, then S(U+Rv) is in N

Let b be the unit vector of U+Rv orthogonal to U with <v,b> > 0. For two different unit vectors u, u' of U the reflection with the normal (u-u')/|u-u'|, which is in S(U), belongs to G, exchanges u
and u' and fixes b. So, for given theta, whether cos(theta) u + sin(theta) b belongs to N does not depend on u in S(U). Let Theta be the set of all theta in [0, pi/2] for which it does. Theta is
closed, contains 0, and contains the angle in (0, pi/2] that belongs to v. Let m = max Theta > 0.

Claim: m = pi/2. Suppose m < pi/2. Fix u in S(U) and w in S(U) orthogonal to u (here dim U >= 2 is used), and put p(s) = cos(s) u + sin(s) b.

* p(m) and w are orthogonal and both in N. By E1 all sin(t) p(m) + cos(t) w are in N; their b-components sin(t) sin(m) take all values in [0, sin m]. So [0,m] is contained in Theta.
* Hence p(s) is in N for |s| <= m, because p(-s) = -(cos(s)(-u) + sin(s) b) and N = -N.
* If m >= pi/4, then |m - pi/2| <= m; so p(m) and p(m-pi/2) are in N. They are orthogonal, and E1 gives b = p(pi/2) in N. So pi/2 is in Theta, a contradiction.
* If m < pi/4, then R_{p(m)} p(-m) = -p(3m) gives p(3m) in N. If 3m <= pi/2, then 3m is in Theta, and 3m > m. If 3m > pi/2, then p(3m) = cos(pi-3m)(-u) + sin(pi-3m) b, so pi-3m is in Theta, and
  pi-3m > pi/4 > m. Both contradict the choice of m.

So b is in N. Every unit vector of U+Rv is cos(theta) u + sin(theta) b with u in S(U), and u and b are orthogonal elements of N; so it is in N by E1.

(The case that v is orthogonal to U is included: then b = v. This matters, because a priori N could be contained in the union of U and its orthogonal complement.)

## Step 3. End of the proof

Let n >= 4 and d >= n-1; then d >= 3. By Step 1 there is a plane U with S(U) in N. Let U be a subspace of the largest dimension with S(U) in N. If U were not V, there would be v in N not in
U, because N spans V, and Step 2 would give a larger subspace. So **S(V) is contained in N**.

Suppose d = n-1, and let e be a unit vector orthogonal to V. Let v_1,...,v_{n-1} be an orthonormal basis of V. The product of the reflections R_{v_i} is in G; it is -1 on V and +1 on Re. As
-I is in G, so is the negative of this product, which is +1 on V and -1 on Re. This is R_e. So e is in N, against the inclusion of N in V.

Hence d = n, and K is an ellipsoid by E2, or directly: S(V) = S^{n-1} is contained in N, so G is transitive on the sphere, and K is a ball in this position. QED

*Remarks.* (i) For d = n-1 one may also stop after S(V) in N: then K = -K is a body of revolution, hence unconditional, and part (b) of the theorem on the sheet applies. (ii) For every n and
3 <= d <= n the proof gives: S(V) is contained in N, K is invariant under all orthogonal maps of V and under -1 on the orthogonal complement of V, and d is not n-1. For 3 <= d <= n-2 nothing here
shows that K is an ellipsoid.

## n = 2 and n = 3

**n = 2, span of dimension >= 1.** If R_v is in G, then -R_v is in G, and in the plane -R_v is the reflection whose normal is orthogonal to v. So the span is R^2, and E2 applies. Nothing new. (The
planar theorem on the sheet needs no reflection at all.)

**n = 3, span of dimension >= 2.** If d = 3, use E2. Let d = 2.

* N infinite: Step 1 (second part) and E1 give S(V) in N, Step 3 works, and K is an ellipsoid.
* N finite. Then N consists of the 2m unit vectors of V at the angles k pi/m (from one of them), for some m >= 2. If m is even, N contains two orthogonal vectors v, w; R_v R_w is -1 on V, so R_e is in
  G already without E1, the span is R^3, and K is an ellipsoid by E2 (so d = 2 does not occur).
* N finite, m odd, m >= 3. Then N has no two orthogonal vectors, E1 says nothing, and the group generated by the known reflections and -I contains no further reflection. E1 and E2 do not decide
  this case. This is the exact place where the proof uses n >= 4: for finite N Step 1 needs d >= 3.

The missing statement for n = 3 is: if K = -K in R^3 satisfies the equation and is invariant under the dihedral group with m mirrors through one axis, m odd, m >= 3, then K is an ellipsoid. This symmetry
class is not covered by E2: the body K_c below for n = 3 has exactly m = 3 mirrors. (It is an example for the symmetry only, not a solution of the equation.) I have neither a proof nor a counterexample. The
method of E1 does not carry over directly: u_1x_2(u)-u_2x_1(u) is odd under these m reflections, but the sum of det(g)(|<gx,u>|-t)_+ over the dihedral group, which is up to the factor 1/2 the
kernel for such functions, is nonnegative on the chamber for m = 2 and takes both signs there for m = 3 and m = 5 (numerical test only, not used above).

## Is the claim trivially contained in E2 or in part (a)?

**No.** E2 needs normals that span R^n, and the bodies in (a) and (b) have such normals. There are bodies K = -K whose normals span a space of dimension n-1 and no linear image of which has normals spanning R^n. Example: n >= 3,
c > 1/n, c not 1, w_0 = c(e_1+...+e_n), w_i = e_i for i = 1,...,n, and K_c the convex hull of the points +-w_0, ..., +-w_n.

* All 2(n+1) points are vertices: any n of the w_i are a basis, and the coefficients of w_0, or of w_i with i >= 1, with respect to the other ones have the sum of absolute values cn > 1, or 1/c+n-1 > 1.
* A linear symmetry g permutes the vertices, g w_i = s_i w_{pi(i)} with s_i = 1 or -1, and maps the relation w_0 - c(w_1+...+w_n) = 0, which is the only one up to a factor, to a multiple of itself. As c is not 1
  and n >= 2, pi(0) = 0 and all s_i are equal. So the linear symmetries are the permutation matrices and their negatives.
* For n >= 3 the reflections among them are the transpositions of coordinates. (If -Q is a reflection for a permutation matrix Q, then Q has the eigenvalue 1 once, so it is an n-cycle, and all other eigenvalues are
  -1; so n = 2.) Their normals e_i-e_j span the hyperplane x_1+...+x_n = 0. All linear symmetries of K_c are orthogonal, so by Step 0 (with S = I) the span for any linear image of K_c has dimension at most n-1.
* The same is true for all smooth bodies that are invariant under this group and close to K_c, since the group of linear symmetries is upper semicontinuous and GL(n) has no small subgroups.

So R excludes solutions in a class that E2, (a) and (b) do not reach. But R is a short corollary of E1: after Steps 1 and 2 (which use the equation, through E1) both E2 and (b) apply. For the special case in which the
group generated by the reflections contains -1 on V (for instance when N contains an orthogonal basis of V), R is contained in E2 for a trivial reason, by the argument in Step 3.

## Degenerate cases checked

* Span a proper subspace: used only through N in V and S(V) in N; the contradiction in Step 3 needs -I in G and codimension one.
* N finite or infinite, reducible or irreducible: Sylvester-Gallai needs only d >= 3; no classification of root systems is used.
* Rank 2 with an odd number of mirrors: the only exception, and it occurs for n = 3 only, because for n >= 4 the rank is at least 3.
* N closed and the orthogonal position: Step 0. Step 2 uses the closedness for max Theta, Step 1 for the limit pair.
* delta: no restriction beyond the one in E1 and E2.

## Files opened

* `targets/flotation-homothety-revolution/blind_statements_F.md`
* `/tmp/work/RULES_BLIND.md`
* `problems/N123-restricted-versions-of-the-homothety-conjecture/problem.tex` (the tool returned the whole sheet; used: the paragraph "Fewer reflections" and the statements (a), (b))

No other file of the repository was opened, no git command was run, no literature search was made. One small numerical test (the symmetry group of K_c for n = 3, 4, and the signs of the kernel above) was run
without writing a file.
