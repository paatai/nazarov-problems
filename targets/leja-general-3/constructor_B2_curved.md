Curated by Paata Ivanisvili

# Addendum to constructor_B2.md: curved sides

Folder leja-general-3, constructor B, Wed Dec 30, 2026. All numbers refer to constructor_B2.md.

**STATUS: PROVED by the constructor as a modification of constructor_B2.md (the changes are listed completely below). Less carefully checked than constructor_B2.md. No audit.**

## Statement

A *C^4 graph* is a finite union of arcs (edges) gamma_e([0,l_e]), gamma_e injective, C^4 on the closed interval, parametrised by arclength, such that two different edges meet only at end points and the one-sided tangents of different
edge ends at a common vertex have different directions. (On a smooth closed curve one puts vertices with the angle pi.)

> **Theorem 2.** Theorem 1 of constructor_B2.md holds if the outer boundary F of K is contained in a C^4 graph: if g_K is Hoelder continuous, 0 < tau <= 1 and all points of the tau-Leja sequence lie on F, then Lambda_n <= C n^C and
> |w_n'(x_k)| >= n^{-C} ||w_n||_K for 0 <= k < n, n >= 2.

So corners may have any angles in (0,2pi), branch points are allowed, cusps are not.

## Changes in the proof

**Section 3.** The proof of Lemma 1 is the same (the complement of a C^4 graph has finitely many faces; cut edges at interior points). Gamma is a C^4 graph all of whose edges border Omega. On each edge |gamma(s)-gamma(t)| ~ |s-t|. The number of
delta-separated points of Gamma in a disc of radius t >= delta is <= C t/delta, so Section 4 is unchanged. r_0 is so small that in B(v,8r_0) the rays are C^4-close to straight radii; there |gamma(t)-v| = t(1+O(t^2)), t = arclength from v.

**Lemma 5.** (b) becomes: *let z in Gamma \ V, r <= 2c_G d(z), and let u > 0 be harmonic on one side of Gamma in B(z,r) with boundary values 0 on Gamma n B(z,r). Then d_n u(z') ~ d_n u(z) for z' in Gamma n B(z,r/2), and
|(d/ds)^k d_n u(z')| <= C r^{-k} d_n u(z), k = 1, 2.* Proof: after scaling by 1/r the arc is C^4-close to a segment; Harnack's inequality, the Hopf lemma and Schauder estimates up to the boundary (u is in C^{3,alpha}).
(a) A curvilinear sector S with angle alpha at v is mapped by (w-v)^{kappa_S} onto a domain whose boundary is C^{1,beta} near 0; by Kellogg's theorem a conformal map of it onto a half-disc has a derivative bounded above and below near 0.
So (a) follows from the case of the half-disc, and (c), (d), (e), (g) follow from (a) as before (the kernel of S' is again comparable to the kernel of the straight sector).
(f) Let h be the boundary function (in arclength) of a conformal map of a C^{3,alpha} subdomain at the scale d(z) on one side of z onto a half-plane. Its kernel is h'(s)h'(t)/(pi(h(s)-h(t))^2) = 1/(pi(s-t)^2) + O(d(z)^{-2}) (Taylor expansion, h in
C^{3,alpha} at the scale d(z)), the difference to the kernel of D is O(d(z)^{-2}), and 1/(s-t)^2 = 1/|z-w|^2 + O(1).

**Section 6.** For z = gamma(s_z) put
    q_z(X) := - (d/ds)^2 log|gamma(s)-X| at s = s_z   ( = Re[ gamma'(s_z)^2/(z-X)^2 - gamma''(s_z)/(z-X) ] ).
As a function of X it is harmonic on the sphere without z, so its normal derivatives on the two sides of a point w != z of Gamma cancel. This is the only property that was used for (6.6). Since gamma is C^4,
log|gamma(s)-gamma(t)| = log|s-t| + E(s,t) with E in C^2, E(s,s) = 0; so on the edge of z
    q_z(gamma(s_z+t)) = t^{-2} + O(1),   and |q_z(X)| <= C d^{-2} for |X-z| >= c_G d.                                       (A.1)
(A f_X)(z) contains the term eps d (d/ds)^2 f_X(gamma(s)) = - eps d q_z(X), as before. The definitions of S_z, chi_z, R_z, a_z, psi_z are unchanged, f'' means the second derivative with respect to arclength.
*Lemma 6* is unchanged (its proof uses only Lemma 5 and the bounds for the derivatives of S_z along e(z)).
*Lemma 7.* In the derivation of (6.5), (6.6) the part of the measure near z has the potential int [ log|s-t| + E(s_z+s,s_z+t) ] m(t)dt with m = (1-chi_z)(density). So L[phi] is replaced by L[phi] + int (d/ds)^2E(s_z+s,s_z+t)|_{s=0} (1-chi_z)phi dt;
the new term is <= C c_* d sup|phi| over |t| <= c_* d, i.e. <= C c_* d^2 (|phi(0)|/d + d sup|phi''| + sup|phi'|), so it is small compared with (m_0/d)phi(0) for phi = mu'(gamma(s_z+.)) and <= (C/d)P(w,z) for phi = P(w,.). (i), (ii), (iv) follow as
before. (iii): by (A.1) q_z >= - C d^{-2} with C independent of c_* on the set where chi_z > 0 (on the edge q_z >= t^{-2} - C >= -C), and a_z >= 1/(2c_*^2); so q_z + a_z d^{-2} - c_1 S_z >= a_z d^{-2}/2 for small c_*.

**Lemma 8.** (a) is unchanged. (b) Where chi_z < 1, |X-z| <= c_* d and q_z(X) >= |X-z|^{-2}/2 by (A.1); so the two cases are treated as before.

**Sections 7-10.** The process is defined in the same way, with the diffusion in arclength. Lemmas 9-11 use only Lemma 5, Lemma 8 and scaling. In Section 9 let w be the arclength coordinate on the edge with X = 0. Then log|w-X| (distance in the plane) =
log|w| + O(w^2) and |w| <= c_3 d_X, so (9.1) holds with an additional error C c_3^2, which is absorbed in C c_3. Everything else, in particular Lemma 15, is unchanged. QED

## What this covers

Boundaries of domains with piecewise C^4 boundary without cusps, all corner angles in (0,2pi) allowed; piecewise C^4 arcs, graphs, and uniformly perfect subsets. Piecewise C^{1,1} curves are not covered by this proof (C^4 is used for (A.1) and for two derivatives of
the kernels); quasicircles are not covered.
