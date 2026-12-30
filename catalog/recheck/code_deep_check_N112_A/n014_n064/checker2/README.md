Curated by Paata Ivanisvili

# The second verifier for the dimensions n = 14, 15, ..., 40

`verify2_cov.py` checks the certificates for the fifth Busemann-Petty problem in dimension n (covariance position alone) a second time, independently of the first verifier.
"n=.. OK2" means: every convex body K = -K in R^n such that h_K(u) vol_{n-1}(K cap u^perp) is constant is an ellipsoid, given the theorems listed in Section 4.

## 1. Files and use

| file | content |
|---|---|
| verify2_cov.py | the verifier (one program for all n; the program itself accepts every n >= 14) |
| selftest2.py | numerical test of every inequality on explicit bodies, called by `-selftest` |
| negtest2.py | wrong certificates must be refused |
| fourth2.py | exact check of the constant 28.223 (fourth cumulant), own certificate |

    python3 verify2_cov.py [-d DATADIR] n [n ...]              one line per dimension: "n=.. OK2 ..." or "n=.. NOT VERIFIED: reason"
    python3 verify2_cov.py [-d DATADIR] all 14 40 log.txt      all dimensions 14..40 for which there are data, lines appended to log.txt, summary at the end
    python3 verify2_cov.py -selftest [n [beta ...]]            default n = 16, 24, 40
    python3 negtest2.py DATADIR n [k]                          k records of the dimension n
    python3 fourth2.py

DATADIR contains n<n>_certs.jsonl (leaves), n<n>_state.json (root rectangle), n<n>_pre.jsonl (preliminary certificates, may be missing), each plain or compressed with the ending .xz.
Default: data/ or ../data/ beside the program, else data/ or the current folder.  Needed: python-flint; numpy (choice of auxiliary numbers, which are then tested exactly, and the tests);
fourth2.py also needs scipy and clarabel (only to find the certificate, which is then rounded and tested exactly).  The exit code is 0 only if everything is verified.

The line of the log gives the number of leaves by type (empty, sdp, ball), of preliminary certificates (pre) and of radial pieces, the number of cells of the cover test, the smallest proved constant a,
the final bound V0 and the ratio (< 1) of the local criterion in the ball box, and under "uses" how often each external input entered (Section 4).

## 2. What is independent and what is shared

Independent: no import and no common function; every constant (L_0, H_0, the majorants F_k, cap constants, transport and parallel-body constants, a-priori bounds, the ranges of the means) is computed by own
formulas; the three tests, the cover test, the chain of preliminary certificates and the local criterion are different algorithms:

* Every inequality is ONE object with three parts, point(x), spec(j) and mean; the tests only add these parts.  A wrong sign or factor in one part is visible in the self-test, where the three parts are compared
  with direct quadrature (Funk transform, Laplacian, latitude averages and kernels computed on the sphere, not by multipliers).
* Pointwise test: on a segment [a,b] every monomial x^e is replaced by the Bernstein coefficients of its Taylor polynomial, enlarged by the Lagrange remainder; the matrix is then a convex combination of ball
  matrices, each tested by elimination; bisection, with new majorants for the smaller pieces.  (First verifier: exact polynomials and the substitution x = (a+bs)/(1+s).)
* Majorants F_k of the moments Phi_2k: all 4097 members of the comparison family are computed once (moments by a product of two power series), then running maxima.  On a segment F_k is replaced by its value at the
  right end or, if the record contains "ul", by a line c0+c1 x, c1 >= 0, with c0+c1 t_(j-1) >= F_k(t_j) at 12 subdivision points; this is enough because F_k and the line are nondecreasing.  Own choice of the lines.
* Spectral test: P_j(xi) from the explicit average E(xi+i sqrt(1-xi^2)U)^j instead of the recurrence; variable start of the tail.
* Cover test: recursive bisection of the (C,s)-rectangle instead of a sweep.
* The exclusion of large C (right side of the root rectangle for n >= 25) and the constants 28.223 and 5.568 were derived and computed again.

Shared: the data files and their format; the list of inequalities, i.e. the mathematical method (an error in the derivation of an inequality would affect both; all derivations were repeated by hand, and all
inequalities are tested on explicit bodies); the external theorems of Section 4; the libraries python-flint and numpy.

Because the constants are computed in another way, they differ slightly from those of the program that produced the certificates.  Every r <= min rho, every R >= max rho and every number above the upper end
of <D_k> is admissible; where a tight certificate needs it, r or R is weakened by 1 or 2 units of 1e-7, or a larger upper end of <D_k> is searched and tested exactly.  The log counts these cases.

## 3. The method in short

Position: K = -K, C_K = (n+2)Cov = s^2 Id, h Funk(rho^m) = 1, m = n-1.  x = 1/rho, f = rho^m, y = 1/h = Funk f, g = rho^(n+2), q = rho^n, D = rho^(n+4)/v^2, t = Lap y, Y = Pi_2 f; <f> = <y> = iota, <q> = 1/C,
<g> = s^2/C, Pi_2 g = 0.  A box is L <= C <= H, u <= s <= v, with an interval for iota or for <m(x)>.
Radial functions R = (f,g,D,E_1..E_M), M <= 4: steps f theta(x) or D_k = rho^(n+2k)/v^(2k-2).  Pointwise variables d = y-i0, t, Y, phi = K_2 D-c0, kappa = iota-i0.  Each inequality reads
    <point(x;1,d,t,Y,phi,kappa)> >= mean(1,iota-i0,<g>,<D>,<E_1>..) + sum_{j>=2} tr(spec(j) G_j),        G_j = Gram matrix of the degree-j parts of R,
with equality for the product identities <AB> = <A><B>+sum_j <A_j,B_j>.  Verified: the sum T of all points is negative definite for every x in [1/R,1/r]; the sum of the spectral parts is >= q e_f e_f' for every even
j >= 2 (V-mode: q r_j^2, G-mode: 0); the sum of the means is >= a on the range of the means.  Hence 0 >= a+q(functional): a > 0 excludes the box, a < 0 bounds the functional.

Notes on single inequalities.
1. kappa is a constant function: <kappa F> = kappa <F>; no spectral part.  Products of kappa-(il-i0) >= 0 or (ih-i0)-kappa >= 0 with nonnegative functions may be used pointwise.
2. |Pi_4 D|^2 <= 28.223 n . n(n+2)(n+4)(n+6)/24 . ((n+1)v^2/(n(n+2)(n+3)L))^2: X = T rho theta/((n+1)^(1/2)s), T ~ Gamma(n), theta ~ rho^n dsigma/<rho^n>, has a density proportional to exp(-|x|_K), is even,
   isotropic and log-concave; the trace-free part of E X^(4) is that of the fourth cumulant; |Pi_4 D|^2 = N_4 k_4 |<D STF theta^(4)>|^2 with N_4 = n(n-1)(n+1)(n+6)/24, k_4 = (n+2)(n+4)/((n-1)(n+1)).
3. Steps: 0 <= E <= f, 0 <= <E> <= iota.  D_k: u^(2k)/(v^(2k-2)H) <= <D_k> (Jensen), <D_k> = <K_k D_k> <= max U_k.
4. phi: mean <D>-c0, degree-j part lambda_(2,j) D_j, 0 <= phi+c0 <= U_2(x); <((phi+c0)/D) V'BV> >= sum_(j>=0) lambda_(2,j) tr(B G_j) for B >= 0.
5. Slab: m(x) = f(rho/s0-1)^2(rho/s0+2)/2 >= 0; a leaf with mu = [m1,m2,s0] treats the solutions with m1 <= <m> <= m2 (m2 >= 9: no upper bound); bounds proved on a slab are inherited only by sub-slabs with the same s0.
6. Field "ul" = 1 (linear majorants).  The bound K_k D_k <= U_k = (v^2/L) F_k(x) enters the pointwise test.  Without "ul", F_k is replaced on every radial segment by its value at the right end; with "ul" = 1 by a
   line c0+c1 x that lies above F_k.  The field is only a switch: the lines are not in the data files, each verifier computes its own.  A verifier that ignores the field stays correct but is too weak for such records.
   The upper end of the range of <D_k> is not affected.

The exclusion C >= C_hi (n >= 25).  Normalisation <rho^m> = 1, z = Funk f = c/h, A = <rho^n>, c = C A, d = z-1, X = <x>, V = <d^2>, G = <|grad d|^2>, r = min rho.
 (i) xu+grad x and hu+grad h are boundary points of K^o and K, so grad x.grad z >= xz-z^2/c; |grad x|^2 <= r^-2-x^2.
 (ii) X <= (1+V)/c+<grad x.grad d-(x-X)d> <= (1+V)/c+((r^-2-X^2)(G+V))^(1/2), and X >= 1, so 1 <= (1+V)/c+((r^-2-1)(G+V))^(1/2).
 (iii) 1 <= A <= s, n log s-log A <= (entropy bound), r >= s L_0(C_hi), c >= C_hi A.
 (iv) Upper bounds of G, V: kernel of Funk^2, -Lap of it = gamma(-1+(n-4.5)t^2+t^4 L(q)/q^3); t^2-part 1/n+delta_2; t^4-part by Hoelder with <rho^(n+4)(e.u)^4> <= 6(n+1)As^4/(n(n+2)(n+3));
      V <= n(n+2)delta_2/(2m^2)+G/(4(n+2)).
 (v) On a subdivision of {1 <= A <= s} the right side of (ii) is < 1.

The constant 5.568.  For even isotropic log-concave X:  Var|X|^2 <= 4n(1+J) <= 5.568 n, 72 J <= 28.223.
 (i) For centred F with centred gradient, Var F <= sum_i |d_iF|_*^2, |.|_* the dual norm of |grad w|_2: solve Lu = F, L = Lap-grad U.grad; E(Lu)^2 >= sum_i E|grad d_iu|^2 (Bochner, U convex); E F^2 = -sum_i E d_iF d_iu.
 (ii) F = |x|^2-n, d_iF = 2x_i.  With the Stein kernel T (E X_i w = E sum_j T_ij d_jw, E T = Id, E|T-Id|^2 <= nJ): |x_i|_*^2 <= E sum_j T_ij^2, so Var|X|^2 <= 4E|T|^2 <= 4n(1+J).
 It bounds E|X|^4 only.  It is used for the upper end of <D> and for one scalar multiplier (pe); the 2x2 block (p11,p12,p22), which needs a bound for all forms alpha|X|^2+beta<QX,X> at once, keeps the constant 8.

## 4. External inputs

Always: Letwin's bound Var<MX,X> <= 8 tr M^2 for isotropic log-concave X (arXiv:2607.24164), the Brunn-Minkowski, Blaschke-Santalo and isoperimetric inequalities (sphere), harmonic analysis on the sphere.
Under "uses" in the log:

| entry | input |
|---|---|
| entropy cut | h_ent-(1/2)log det Cov >= 1.2296 n for even log-concave laws (arXiv:2612.41854, Prop. "ent"); used to discard empty boxes |
| C>=..: gradient bound | the exclusion of large C above (contains the entropy bound) |
| B>=1-.35e | the transport constant (arXiv:2612.41854, l. 2383-2399) |
| 28.223 n | the fourth cumulant bound (Prop. "fourth"), numbers checked by fourth2.py |
| Var\|X\|^2 <= 5.568 n | the constant 5.568 above (contains the fourth cumulant bound) |
| r,R weakened by 1e-7; larger upper end of <D_k> | no external input; see the end of Section 2 |

The derivations of the entropy bound and of the transport constant are not repeated here; they are part of the main proof text.

## 5. Program versions and results

| n | program (first digits of the sha256) | result |
|---|---|---|
| 14-37 | 5007b060 (previous version) | OK2 for every n |
| 38 | f6578841 (this version) | not yet decided (run in progress, 29 December 2026, 22:05 Pacific time) |
| 39 | f6578841 (this version) | OK2 |
| 40 | f6578841 (this version) | not yet decided (29 December 2026, 22:05 Pacific time) |

Difference between the two versions:
1. the field "ul" is read, and linear majorants of F_k are used where it is set;
2. the numbers F_k come from a table of all members of the comparison family instead of single evaluations.  The method is the same, but the supremum is no longer allowed to be a little too large; in a comparison
   (n = 14, 27, 39, four kernels, 40 values of x each) the new values were equal or smaller by at most 6e-4 (relative);
3. if a radial segment has to be divided in the pointwise test, the majorants of F_k are computed again for the smaller piece (previous version: the value for the whole segment was kept).  This applies to all records.
Everything else is unchanged: signs, gradient blocks, spectral test, constant block, cover test, preliminary certificates, local criterion, sides of the root rectangle.
The dimensions 14-37 have not been run again with this version.

Tests.  With the previous version: negative tests passed for n = 20, 27, 31, 36; for n = 34 one line was flagged, caused by the test itself (artificial multipliers that were not small enough); self-test passed for
n = 16; for n = 24 and 40 lines were flagged, traced to rounding and to fixed tolerances in the test program.  Both test programs were corrected afterwards; the corrected self-test and the case n = 34 have not been
run again, and no test program has been run with this version.
