Curated by Paata Ivanisvili

# Hostile audit A: `reflectionless-liouville` (problems N052 and N051)

Audited file: `constructor_A.md`, md5 `24edb823d33b20fa39773432b8f725f8` (last edit noted in it: 16:17 PT); unchanged during the audit. Times PT, Monday 21 December 2026: started 16:24, final version 17:10.
Sources opened (copies in /tmp only): Jaye-Nazarov II (arXiv:1507.08329, PDF and TeX), Jaye-Nazarov I (arXiv:1409.8556), Chen-Kumagai-Wang (arXiv:1609.07594), Chen-Liu-Liu (arXiv:2609.32179), Tolsa (arXiv:2607.16457 and
arXiv:2512.14534), Chen, *On notions of harmonicity* (arXiv:0810.5089), Cozzi-Thompson (arXiv:2604.27628). Not opened: Chen-Kumagai 2003 (cited for priority only).

## 1. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| (2.2) pairing = -(Dirichlet form) | VALID | definition compared with the source; re-derived; numerically exact on finite point masses |
| Theorem A (slabs) | VALID | the route through Chen-Kumagai-Wang and Chen is correct. Section 4 gives a proof of half a page that uses neither and needs less than AD-regularity; the sheet should rest on it |
| Theorem B (near an n-plane, any codimension) | VALID | the H^1 argument is correct, n = 1 included. The projection hypothesis is not needed (Section 5) |
| Theorem C (non-integer s) | VALID | Proposition 3.3 of Jaye-Nazarov II is quoted correctly |
| Supplement (this auditor; Section 5): half-space theorem; no projection hypothesis in B | PROVED HERE; two independent checks positive (Section 5.4) | stronger than A, B, C for AD-regular measures; not part of the audited report, so the coordinator must decide whether these checks suffice |

Novelty: A, B for n >= 2, and C: NEW AS FAR AS WE CAN TELL. B for n = 1: KNOWN (Jaye-Nazarov 2014 in the plane; Tolsa records n = 1 as settled). Method: PARTLY KNOWN (credits in Section 7).

No step fails. The changes proposed in Section 6 concern wording and credits only.

## 2. Line-by-line check of the constructor's proof

**2.1 Definition of the pairing (point 1 of the task).** Jaye-Nazarov II, Section 2.3: for f, phi in Lip_0, <T(f mu),phi>_mu = int int K(x-y) H_{f,phi}(x,y) dmu dmu with H_{f,phi} = (1/2)[f(y)phi(x) - phi(y)f(x)]; for int f dmu = 0 and bounded Lipschitz phi,
<T(f mu),phi>_mu = <T(f mu),psi phi>_mu + int T(f mu)(x)[1-psi(x)]phi(x) dmu(x), with psi in Lip_0 equal to 1 in a neighbourhood of supp f; mu is reflectionless if <T(f mu),1>_mu = 0 for all such f. This is P_e(f) of the report (e-component, phi = 1). The report's "psi equals 1 near supp f" is the
same condition. No L^2(mu) bound is part of this definition.

**2.2 Identity (2.2).** With J = |x-y|^{-s-1} and K_e(x-y) = (v(x)-v(y))J: the second term of P_e(f) is an absolutely convergent double integral (y in supp f, |x-y| >= delta_0 > 0, |v(x)-v(y)| <= 2M), so Fubini and the exchange of x and y are allowed, and it equals
(1/2) int int J(v(x)-v(y))[f(y)(1-psi(x)) - f(x)(1-psi(y))]. Added to the first term this gives (1/2) int int J(v(x)-v(y))(f(y)-f(x)) = -E(v,f). Sign and renormalization are correct. Numerical test with random point masses for (d,s) = (2,1), (3,2), (3,0.5), (3,1.7), (4,2): agreement to 1e-9.

**2.3 Step 1.** A linear functional that vanishes on the kernel of f -> int f dmu is a multiple of it. Correct.

**2.4 Step 2.** The algebraic identity was re-derived. f = u theta^2 is in Lip_0(R^d), because v is linear and theta has compact support; |k| <= M, so |u| <= 2M on E. The kernel bounds (2.1) use only the upper bound mu(B(x,r)) <= C_0 r^s and hold for every s > 0: on dyadic shells
|x-y|^{1-s} is comparable to (2^{-i}R)^{1-s} for s <= 1 as well as for s > 1. Hence int (theta(x)-theta(y))^2 J dmu(y) <= C/R, and (4.2) holds for all 0 < s < d with C = C(s,C_0); nothing happens as s -> d.

**2.5 Step 3 (point 2): the constant is zero.** Both parts are correct: Cauchy-Schwarz with (4.2) at radius 4R, and the far part 2M mu(B_{2R}) C/R. The result |c| <= CM/R holds for 0 < s <= 1 too. Second derivation without (4.2): from |v(x)-v(y)| <= min(|x-y|,2M),
|E(v,theta_R)| <= C(1+M) R^{s-1}(1+log R) for R >= 2, while int theta_R dmu >= c_0 R^s; so c = 0. Remarks: for s < 1, letting R -> infinity in (4.2) already shows that v is constant; for s = 1 the energy is finite and one more truncation argument finishes the proof. Only for s > 1 is a Liouville theorem needed.

**2.6 Step 4.** Closability, Markov property (the unit contraction maps Lip_c(E) into itself), regularity (Lip_c(E) is dense in C_c(E) and is a core), relatively compact balls, mu(E) = infinity: correct.

**2.7 The theorem of Chen, Kumagai and Wang (point 4).** Opened. Theorem 1.20: under VD, RVD and (1.11), (1)-(7) are equivalent; (7) is PI(phi)+J_{phi,<=}+CSJ(phi)+UJS and (6) is EHR+E_phi+UJS. Hypotheses, one by one:
* Section 1.1: (M,d,mu) locally compact, separable, mu Radon with full support, mu(M) = infinity; the authors write "Let us emphasize that we do not assume M to be connected nor (M,d) to be geodesic". So the shape of supp mu is irrelevant.
* VD and RVD (Definition 1.4) for all centres in M and all 0 < r <= R: both follow from (AD), which holds for all radii.
* (1.11) with phi(r) = r, beta_1 = beta_2 = 1; phi(0) = 0, phi(1) = 1.
* CSJ(phi): Remark 1.7, "under VD, (1.11) and J_{phi,<=}, SCSJ(phi) always holds if beta_2 < 2", and SCSJ implies CSJ. For alpha = 1 this is just the Lipschitz cut-off and the bound C/R of 2.4.
* UJS: implied by J(x,y) <= cJ(z,y) for d(x,z) <= d(x,y)/2 (remark after Definition 1.18); correct with c = (3/2)^{s+1}.
* PI(phi) (Definition 1.19, weak form, kappa = 1 allowed): the computation of the report is correct.
* EHR (Definition 1.15, (1.19)): the constants c, theta, eps come first, then x_0, r > 0 and the bounded function u that is harmonic in B(x_0,r). So the constant does not depend on the radius. (Proposition 4.14 there proves PI+J_{phi,<=}+CSJ => EHR directly.)
* The form (1.1) has no factor 1/2; this is immaterial.

**2.8 Step 5 (point 3).** Theorem 2.2 there: for a *bounded* function u and an open set D, u is harmonic in D if and only if it is E-harmonic in D, that is, u is in F_D^{loc}, and E(u,phi) = 0 for all 0 <= phi in F n C_c(D). Checked at the source as well (Chen, arXiv:0810.5089v2): the direction needed is
Theorem 2.7 there (u in F_D^{loc}, locally bounded on D, conditions (2.4)-(2.5), E(u,.) = 0 on C_c(D) n F, then u is harmonic in D; Theorem 2.11 is the equivalence), and "every bounded function u" satisfies (2.4) and, by Lemma 2.3, (2.5). Membership of u in L^2 is not required; "locally in F_D" is, and v theta in Lip_c(D)
with theta = 1 on a given relatively compact U proves it. The passage from Lip_c(E) to F n C_c(D) is correct: (a) E(v,.) is bounded in the norm of F on functions supported in a
fixed compact set (near part: Cauchy-Schwarz with v theta; far part: the kernel at distance >= 1, bounded by C||h||_1), (b) multiplication by chi is bounded on F, so chi f_j -> g in F with all supports in S_1. The splitting g = g^+ - g^- is not needed.

**2.9 Step 6.** Correct; the exceptional sets are mu-null and v is continuous.

**2.10 Theorem B (point 5).** (i) A applies to each coordinate orthogonal to L, so supp mu lies in L' parallel to L, and it is all of L' by the projection hypothesis. (ii) mu = h H^n|_{L'} with 0 < c <= h <= C a.e.: correct. (iii) For phi = fh the pairing is c_n int h R_i phi dx: re-derived (truncation, antisymmetry, L^2 convergence of truncated Riesz
transforms against psi h in L^2; the far term is an absolutely convergent integral because int phi = 0 gives O(|x|^{-n-1})). (iv) Density: f_j h -> a in L^2 with supports in one ball and mean zero, hence in H^1; h in L^infinity gives continuity of phi -> int h R_i phi on H^1. Here h >= c is used, to have a/h in L^2. (v) sum_i R_i^2 = -1 on H^1, so h is
orthogonal to H^1 and therefore constant. For n = 1, R_1 is the Hilbert transform, H^2 = -1, and nothing changes. Cases tried against the statement: finitely many parallel n-planes with weights (the normal field at an extreme plane points outwards, so it is not constant), periodic graphs, a plane with a hole: consistent.

**2.11 Theorem C (point 6).** Jaye-Nazarov II, Proposition 3.3, verbatim: "If s in (d-1,d), then the only nice reflectionless measure for the s-dimensional Riesz transform is the zero measure", where nice means mu(B(x,r)) <= Lambda r^s for *every* ball. In the k-plane L' this bound holds for all balls (double the radius), s in (k-1,k), k >= 2, and the
pairing of R^d restricted to L' is that of R^k. No L^2 bound and no lower bound is needed. Correct.

## 3. What is answered on the sheets (point 7)

* **N052, Question 1.2(b) of Jaye-Nazarov II** ("If s in Z, and mu is s-AD regular, then does mu coincide with a constant multiple of the s-dimensional Hausdorff measure restricted to an s-plane?"): Theorem B answers it positively for AD-regular mu whose support stays within bounded distance of an n-plane (and projects onto it), in every codimension. The
  question stays open.
* **N052, Question 1.2(a)** (nice measures, s not an integer): Theorem C treats only AD-regular measures near a (floor(s)+1)-plane. The question concerns all nice measures, so this is a modest partial result.
* **N051 and Tolsa's Question 4.10**: Tolsa asks for 2 <= n <= d-1 and "polynomial n-growth (or even n-Ahlfors regular)", and his definition includes boundedness of the Riesz transform in L^2(mu) and "R^n mu is constant mu-a.e." in the BMO sense. For such measures the pairing condition of Jaye-Nazarov holds, so Theorem B applies to the "n-Ahlfors regular" version. (Conversely, for AD-regular mu the condition of Section 2.3 says that T1 = 0 in BMO for an antisymmetric kernel, so by the T(1) theorem the L^2 bound is automatic. This is not used.) The
  version with polynomial growth only is not touched by B.
* **Chen-Liu-Liu.** Their Theorem 1.1: reflectionless, growth, mu(B(O,r)) >= a_0 r^n for r >= R_* about *one* point, and finite orthogonal energy (1/2) int int |Pi_{P^perp}(U-V)|^2|U-V|^{-n-1} dmu dmu; conclusion supp mu in b+P. Theorem 1.2: Lipschitz graphs with finite H^{1/2} seminorm and a - a_infinity in L^2. Theorem 1.3: mu flat outside a ball. The report describes them
  correctly. The energy is infinite, for example, for periodic non-constant graphs, which Theorem B covers; on the other hand they do not assume AD-regularity. One should not write that neither hypothesis implies the other: for AD-regular measures and n >= 2 finite orthogonal energy seems to force bounded distance from a translate of P (a point at height H costs energy about H^{n+1}). With the version of
  Theorem A proved in Section 4 the assumptions on the mass are exactly theirs.

## 4. A short self-contained proof of Theorem A

It replaces (C1), (C2) and Steps 4-6 of the report. **Setting:** mu(B(x,r)) <= C_0 r^s for all x and r > 0, and mu(B(x_0,r)) >= a_0 r^s for *one* point x_0 and all r >= r_0. (AD-regular measures satisfy this.) E = supp mu, v = <x,e>, |v| <= M on E, B_R = B(x_0,R), J = |x-y|^{-s-1}, all integrals over E; C, c > 0 depend on s, C_0, a_0 only. theta_R = 1 on B_R, = 0 off B_{2R}, with
Lipschitz constant 1/R. As in 2.4: int (theta_R(x)-theta_R(y))^2 J(x,y) dmu(y) <= C/R for every x.

*Proposition 4. If mu is reflectionless in direction e and v is bounded on E, then v is constant on E.*

1. By (2.2), E(v,f) = a int f dmu on Lip_0, and a = 0 by 2.5 (let R -> infinity through R >= max(2,r_0)). So E(v,f) = 0 for all f in Lip_0(R^d).
2. Suppose v is not constant on E; let u = alpha v + beta with inf_E u = 0, sup_E u = 1. Fix 0 < k <= 1/4 and put w = (k-u)_+, z = (u-k)_+, so u - k = z - w, wz = 0, and 0 <= w <= k on E. The function w theta_R^2 is in Lip_0(R^d), because u is linear. From
   (u(x)-u(y))(w theta^2(x) - w theta^2(y)) = -(w theta(x) - w theta(y))^2 + w(x)w(y)(theta(x)-theta(y))^2 - z(x)w(y)theta(y)^2 - z(y)w(x)theta(x)^2
   and E(u,w theta_R^2) = 0 we get

     2 int int z(y)w(x)theta_R(x)^2 J <= int int w(x)w(y)(theta_R(x)-theta_R(y))^2 J <= 2k int_{B_{2R}} w(x) int (theta_R(x)-theta_R(y))^2 J dmu(y) dmu(x) <= (Ck/R) int_{B_{2R}} w dmu.

   (All integrals converge: if z(y)w(x) != 0, then z(y)+w(x) = |u(x)-u(y)|, so z(y)w(x) <= |u(x)-u(y)|^2/4; far from the diagonal use w <= k.)

3. Let R >= r_0. If mu({u >= 1/2} n B_R) >= mu(B_R)/2, then on that set z >= 1/4, and J >= (2R)^{-s-1} on B_R x B_R, so the left side is at least (c/R) int_{B_R} w dmu. Hence int_{B_R} w dmu <= C_1 k int_{B_{2R}} w dmu, with C_1 independent of k and R. Otherwise mu({1-u >= 1/2} n B_R) >= mu(B_R)/2, and the same
   inequality holds for w~ = (k-(1-u))_+.
4. Fix k <= 1/4 with C_1k < 4^{-s}. I(R) = int_{B_R} w dmu and I~(R) = int_{B_R} w~ dmu are nondecreasing and at most kC_0R^s, and I(R_0), I~(R_0) > 0 for some R_0 >= r_0, since inf_E u = 0, sup_E u = 1 and E = supp mu. For each j, I or I~ grows at least by the factor (C_1k)^{-1} from 2^jR_0 to 2^{j+1}R_0. So after m steps one of them has grown
   at least by (C_1k)^{-m/2}, that is, min(I(R_0),I~(R_0)) (C_1k)^{-m/2} <= kC_0(2^mR_0)^s. Since (C_1k)^{-1/2} > 2^s, this fails for large m. QED

This is a complete proof for all 0 < s < d. No Dirichlet-form theory, Faber-Krahn inequality or pointwise regularity is needed, and the lower mass bound is used only at large scales about one point.
The algebraic identity was also tested numerically (error 1e-16).

## 5. Supplement: a half-space theorem, and Theorem B without the projection hypothesis

NOT part of the audited claims; found while checking the Liouville step. Statements-only brief: `code_audit_A/supplement_statements.md`. In this section mu is s-AD-regular with constants c_0, C_0 at all points of E = supp mu and all radii (so mu(B(x,r)) <= 2^sC_0r^s for all balls); C, c > 0 depend on s, c_0, C_0 only.

**Theorem S (half-space theorem).** Let mu be s-AD-regular and reflectionless in direction e. If <x,e> is bounded below on E, then <x,e> is constant on E.

**Lemma H (no holes).** Let mu be an n-AD-regular measure on an n-dimensional space L' = R^n that is reflectionless for the n-Riesz transform. Then supp mu = R^n.

**Consequences.** Let mu be s-AD-regular and reflectionless.
(i) The closed convex hull of supp mu is an affine subspace V. [Let V be the affine hull. If the closed convex hull is not V, separation gives a unit vector e parallel to V with <x,e> bounded below on E; by Theorem S, E lies in a proper affine subspace of V, a contradiction.]
(ii) If s = n is an integer, then mu = c H^n|_V with dim V = n, or dim V >= n+1. [dim V >= s always: if E lies in an m-plane, covering by C eps^{-m} balls of radius eps gives c_0 <= C eps^{s-m}. If dim V = n, then mu is reflectionless on V = R^n, because functions in Lip_0(V) extend to Lip_0(R^d); use Lemma H, which gives c <= h <= C, and Section 5 of the report.] So for n = d-1 every reflectionless (d-1)-AD-regular measure with support in a half-space is flat. For every n, mu is flat if supp mu lies in the intersection of d-n half-spaces with linearly independent normals, in particular if it stays within
bounded distance of an n-plane; no projection hypothesis is needed.
(iii) If s in (1,d-1) is not an integer, then dim V >= floor(s)+2. [Otherwise mu lives on R^k, k = floor(s)+1, where it is reflectionless, and Proposition 3.3 of Jaye-Nazarov II gives mu = 0.]

**5.1 A test at two scales.** Let x_0 in E, B_R = B(x_0,R), v = <x,e>, theta_r as in Section 4, m_r = int theta_r dmu >= c_0r^s, 0 < r <= R/2, f = theta_r/m_r - theta_R/m_R, psi = theta_{4R}, chi = theta_{4r}; so chi psi = chi. Put g(x) = (psi-chi)(x) m_r^{-1} int J(x,y)theta_r(y) dmu(y). Then
0 <= g <= C|x-x_0|^{-s-1} 1_{4r <= |x-x_0| <= 8R}, and g >= c|x-x_0|^{-s-1} for 8r <= |x-x_0| <= 4R. *If mu is reflectionless in direction e, then*

  | int (v(x)-v(x_0)) g(x) dmu(x) | <= C,  C independent of r and R.                                              (5.1)

Proof. P_e(f) = 0. In P_e(f), written with this psi: the far term is at most int_{|x-x_0|>=4R} CR|x-x_0|^{-s-1} ||f||_1 dmu <= C (mean zero, |K(x-y)-K(x-x_0)| <= CR|x-x_0|^{-s-1}). The theta_R/m_R part of the first term is at most m_R^{-1} int int_{B_{8R}^2} |x-y|^{-s} C|x-y|/R <= C. In the theta_r/m_r part write
psi = chi + (psi-chi): the chi part is at most C for the same reason at scale r; the rest equals, by antisymmetry, m_r^{-1} int int J(x,y)(v(x)-v(y))theta_r(y)(psi-chi)(x), and replacing v(y) by v(x_0) costs at most 2r sup_{y in B_{2r}} int_{|x-x_0|>=4r} J dmu(x) <= C. QED
The proof does not use s < d. (Numerical check, s = 1, support {(t,|t|)} in the plane, e vertical: pairing minus main term stays between -0.25 and -0.13 for the scales tried, while the main term grows like log(R/r).)

**5.2 Proof of Lemma H.** If E != R^n, take z not in E, rho = dist(z,E), x_0 in E with |x_0-z| = rho, e = (x_0-z)/rho. For x in E, |x-z| >= rho gives v(x)-v(x_0) >= -|x-x_0|^2/(2rho). Apply (5.1) with s = n, R = rho, r -> 0. The negative part of v-v(x_0) contributes at most C rho^{-1} int_{B_{8rho}} |x-x_0|^{1-n} dmu <= C. So
int_{8r<=|x-x_0|<=4rho} (v-v(x_0))_+|x-x_0|^{-n-1} dmu <= C uniformly in r. But mu has a bounded density, so for suitable lambda > 1, then eta in (0,2] (depending on n, c_0, C_0), and all t < 2 eta rho/lambda, the set {x in E: t <= |x-x_0| < lambda t, v(x)-v(x_0) > eta lambda t} has measure at least ct^n: the shell has measure
>= (c_0/2)(lambda t)^n if lambda^n = 2C_0/c_0, the slab |v-v(x_0)| <= eta lambda t takes at most C eta (lambda t)^n, and v-v(x_0) < -eta lambda t is impossible on E when lambda t < 2 eta rho. So each shell t = 8r lambda^i contributes at least c, and the integral is at least c log(rho/r) - C: a contradiction. QED

**5.3 Proof of Theorem S.** Translate so that inf_E v = 0. Fix x_0 in E.

*Step 1 (tail).* (5.1) with r = 1, R -> infinity and v >= 0 gives int_{|x-x_0|>=8} v(x)|x-x_0|^{-s-1} dmu <= C(1+v(x_0)). So V(R) = R int v(y)(R+|y-x_0|)^{-s-1} dmu(y) is finite, V(R)/R -> 0 as R -> infinity (dominated convergence), and int_{B_{2R}} v dmu <= CR^sV(R).

*Step 2 (equation).* By Step 1, E(v,f) converges absolutely for f in Lip_0(R^d), and P_e(f) = -E(v,f) for mean-zero f as in 2.2. So E(v,f) = a int f dmu. For 0 < delta < 1, splitting at |x-y| = delta R,
|E(v,theta_R)| <= C delta R^s + C_delta R^{s-1}V(R): for |x-y| < delta R use |v(x)-v(y)| <= |x-y| and |theta_R(x)-theta_R(y)| <= |x-y|/R; for |x-y| >= delta R use |v(x)-v(y)| <= v(x)+v(y). Divide by int theta_R dmu >= c_0R^s and let R -> infinity, then delta -> 0: a = 0. So E(v,f) = 0 for all f in Lip_0(R^d).

*Step 3 (v is small on average at many scales).* Let k > 0, w = (k-v)_+, z = (v-k)_+, I(R) = int_{B_R} w dmu, V_k(R) = R int z(y)(R+|y-x_0|)^{-s-1} dmu(y). As in Section 4 (now with J(x,y) >= (R+|y-x_0|)^{-s-1} for x in B_R; the integrals converge by Step 1),
V_k(R)I(R) <= C_2 k I(2R). Since inf_E v = 0, I(R_0) > 0 for R_0 large. Let R_j = 4^jR_0 and call j *bad* if V_k(R_j) >= 16^sC_2k. For bad j, I(R_{j+1}) >= 16^s I(R_j); since I is nondecreasing and I(R_m) <= kC_0(4^mR_0)^s, at most m/2 + C' of the indices j < m are bad, with C' independent of m. For the other, *good* indices,
V(R_j) <= V_k(R_j) + Ck <= C_3k, with C_3 depending on s, c_0, C_0 only.

*Step 4 (the part of v above a level K).* Let K > 0, k = qK with q in (0,1) to be chosen, p = (v-K)_+, p' = (K-v)_+, R = R_j with j good, theta = theta_R. Now E(v,p theta^2) = 0 and v - K = p - p' give

  int int (p theta(x) - p theta(y))^2 J + 2 int int p'(y)p(x)theta(x)^2 J = int int p(x)p(y)(theta(x)-theta(y))^2 J.          (5.2)

*Right side.* Pairs with both points in B_{4R} contribute at most (C/R) int_{B_{4R}} p^2 dmu. In the other pairs that count, one point is in B_{2R} and the other outside B_{4R}; since p <= v, they contribute at most C(V(R)/R) int_{B_{2R}} p dmu <= (Ck/R) int_{B_{2R}} p dmu.
*First term on the left.* A = {p theta != 0} lies in {v > K} n B_{2R}, so mu(A) <= K^{-1} int_{B_{2R}} v dmu <= CqR^s. If mu(A) = 0, then p = 0 a.e. on B_R and there is nothing to prove. Otherwise, for x in A choose rho with c_0rho^s = 2mu(A); then int_{E\A} J(x,y) dmu(y) >= rho^{-s-1}(c_0rho^s - mu(A)) = (c_0/2)rho^{-1} >= c q^{-1/s}/R. Counting only the pairs with exactly one point
in A, the term is at least (c q^{-1/s}/R) int_{B_R} p^2 dmu.
*Second term.* mu({v > K/2} n B_R) <= CqR^s <= mu(B_R)/2 for small q, so p' >= K/2 on at least half of B_R, and the term is at least (cK/R) int_{B_R} p dmu. Together,

  q^{-1/s} int_{B_R} p^2 dmu + K int_{B_R} p dmu <= C_4 [ int_{B_{4R}} p^2 dmu + qK int_{B_{4R}} p dmu ].

Hence Z(R) = int_{B_R} (p^2 + qKp) dmu satisfies Z(R_j) <= C_4(q^{1/s}+q) Z(R_{j+1}) for good j, and Z(R_j) <= Z(R_{j+1}) for all j. Choose q so small that eta = C_4(q^{1/s}+q) satisfies eta^{1/2} 4^{s+2} < 1; this choice depends on s, c_0, C_0 only. There are at least m/2 - C' good indices j < m, and
v <= v(x_0)+R_m on E n B_{R_m}, so Z(R_0) <= C'' eta^{m/2} 4^{m(s+2)} -> 0 as m -> infinity, with C'' independent of m. So v <= K mu-a.e. on B_{R_0}, hence on E n B_{R_0}, because v is continuous and E = supp mu. Here R_0 can be taken arbitrarily large, and then K > 0 arbitrarily small. So v = 0 on E. QED

**5.4 Checks of Sections 4 and 5** (run inside this audit, 16:50-17:04). (a) A fresh adversarial reader, who saw only these two sections, could not break them and asked for a few clarifications (convergence of the split integrals, the case mu(A) = 0, order of the constants, dim V >= n), all included above. (b) A second fresh reader, who saw only
`supplement_statements.md`, proved all four claims S1-S4 by a different route: S1 through the L^1 decay of the heat semigroup, S2 through a weak Harnack inequality with tail and De Giorgi iteration, S3 by blow-up from S2, S4 by separation. The proof is in `code_audit_A/supplement_blind_proof.md`; I read it and found no gap.

Consistency with known results: Step 2 and the elliptic Harnack inequality for stable-like processes (Chen-Kumagai-Wang, PHI(phi) => EHI) also give Steps 3-4, if Chen's equivalence is used for v unbounded above; the argument above avoids this. Analogue: the half-space theorem of Cozzi and Thompson for nonlocal minimal surfaces (arXiv:2604.27628).

## 6. Changes to the constructor's text (all minor; none affects validity)

1. The sheet should give the proof of Section 4 and mention (C1)-(C2) only as an alternative. Done in `code_audit_A/n052_text.tex`.
2. Sheet item: say that (a) and (b) need no L^2(mu) bound (the classes of N051 and of Tolsa include one), and that n = 1 in (b) is known.
3. Credit missing in the report: Chen-Liu-Liu, Section 3, already write the e-component of the pairing as minus the bilinear form of |U-V|^{-n-1} (Lemma 3.3, for coordinates of finite energy) and remove the mean-zero constant with normalized cut-offs (Lemma 3.2 and the proof of Theorem 1.1), after Jaye-Nazarov II, Section 10. New in the report is the case of infinite energy, that is, the
   Liouville property for bounded coordinates. The sheet text says this.
4. Replace "without a lower bound at small scales" in the comparison with Chen-Liu-Liu by "they need a lower mass bound only at large scales about one point"; do not claim that the hypotheses are incomparable (Section 3).
5. Theorem B, "c_n times the kernels of the Riesz transforms": the kernel of R_i is c_n x_i/|x|^{n+1}, so K_i is c_n^{-1} times it. The value of the constant plays no role.
6. Section 7 of the report (other targets) was not audited.

## 7. Novelty and credits

Searches (21 December 2026): arXiv listings for "reflectionless measure(s)" (12 papers, 2007-2026), "reflectionless" with "Riesz transform" (3), "stable-like" with "Liouville", nonlocal half-space theorems; web searches for flatness of reflectionless measures and Tolsa's Question 4.10; the introduction of Chen-Liu-Liu; Tolsa's arXiv:2512.14534, whose Corollary 1.4 concerns
rectifiability of the set of positive density of codimension-one reflectionless measures with dim_H(mu) <= n+eps_n (no flatness). No source treats reflectionless measures near a plane or in a half-space without a finite-energy hypothesis.

* Theorem A: NEW AS FAR AS WE CAN TELL. Tools known: the reduction to the bilinear form for finite energy (Chen-Liu-Liu, Lemma 3.3); bounded harmonic functions of stable-like processes on s-sets are Hoelder continuous with scale-invariant constants (Chen-Kumagai 2003; Chen-Kumagai-Wang 2020); the extra positive term in the nonlocal Caccioppoli inequality (Caffarelli-Chan-Vasseur, J. Amer. Math. Soc. 24 (2011), 849-869; fractional De Giorgi classes, Cozzi,
  J. Funct. Anal. 272 (2017), 4762-4837); truncated coordinates as test functions and the removal of the mean-zero condition (Jaye-Nazarov II, Section 10, Lemma 10.1 and Proposition 10.2).
* Theorem B: NEW for n >= 2; n = 1 KNOWN. * Theorem C: NEW; it combines Theorem A with Proposition 3.3 of Jaye-Nazarov II. * Section 5: no source found; the searches were brief.
* Analogy, for context only: nonlocal minimal surfaces in a slab or a half-space are hyperplanes (Cozzi-Thompson, arXiv:2604.27628, and the work of Cozzi and Valdinoci quoted there).

## 8. What remains open after A, B, C

N052(b)/N051: supports at unbounded distance from every n-plane (with Section 5: measures whose support is not contained in any half-space of its affine hull, which then has dimension at least n+1). N052(a): general nice measures; for AD-regular ones, supports not near a (floor(s)+1)-plane. Measures that are not AD-regular: only Section 4 applies (the support lies in a hyperplane).

## 9. Files

`code_audit_A/n052_text.tex`, `code_audit_A/n051_text.tex` (sheet texts, two variants: the audited statements, and the stronger ones of Section 5 for later use), `code_audit_A/supplement_statements.md` (statements-only brief), `code_audit_A/supplement_blind_proof.md` (independent proof of S1-S4 from that brief), `code_audit_A/check_identities.py`, `code_audit_A/check_supplement.py` (numerical checks, evidence only).
