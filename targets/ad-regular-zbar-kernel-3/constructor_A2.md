Curated by Paata Ivanisvili

# N053: the kernel conj(z)/z^2 on AD-regular sets. Supplement to constructor_A.md: the densities of a non-flat measure cannot all vanish

Constructor A, third attack, second part. Problem N053. Written Tuesday 22 December 2026, from 11:20 PT. [A] denotes `constructor_A.md` of this folder (frozen, md5 891148217080ec4af2d64287bbd6bf64), [K2] the report `targets/ad-regular-zbar-kernel-2/constructor_A.md`. Notation of [A] is kept.

**Status: PARTIAL.** [A] reduced the problem to AD-regular measures nu with constant densities of all orders whose generating function gamma is entire. Here it is proved that gamma is then of exponential type and is NOT identically zero. So gamma is a non-constant entire function (gamma(0) = 0). The case gamma = 0 is the one that occurs for the area measure of a disc, the building block of Jaye and Nazarov; it is impossible under AD-regularity.
Not claimed: that a non-constant entire gamma is impossible. This remains open; the question N053 is NOT settled. Section 5 lists the routes that were tried for it and the exact points where they stop.

---

# 1. Claims (self-contained)

Definitions: d = d/dz, dbar = d/d(conj z), K(z) = conj(z)/z^2. nu is AD-regular with constant C_0 and unbounded support E = supp nu if C_0^{-1}r <= nu(B(x,r)) <= C_0r for all x in E, r > 0.
C(z) = int[1/(z-w)+1_{|w|>1}/w]dnu(w), u(z) = int[K(z-w)+1_{|w|>1}K(w)]dnu(w) - lambda. nu has *constant densities of all orders* if for some number lambda and some scalar power series gamma(t) = gamma_1t+gamma_2t^2+... one has dbar(tue^{tC})+d(e^{tC}) = t gamma(t)dbar(e^{tC}) as formal power series in t whose coefficients are distributions.

**Theorem 6.** Let nu be AD-regular with unbounded support and with constant densities of all orders. Then gamma is not the zero series. If gamma has no pole (gamma is meromorphic by [A, Theorem 2]), then gamma is a non-constant entire function of exponential type.

**Corollary 7.** Let mu be AD-regular, T_K bounded on L^2(mu), mu not uniformly rectifiable. Then mu has a uniformly non-flat blow-up limit nu with constant densities of all orders whose function gamma is entire, of exponential type and not constant.

In particular the density h of [K2] and all higher densities cannot vanish simultaneously. (For a line gamma is not zero by [A, 3.5]. So only the case of entire gamma has to be treated.)

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 6, Corollary 7 | [proved] | [A]; G. David: purely unrectifiable sets of finite length have analytic capacity zero (only for "C is unbounded near every point of E"; for AD-regular sets already Mattila-Melnikov-Verdera) |
| "gamma is not a non-constant entire function" | [open] | would settle N053 (answer no) |
| Section 5 | plans and failed routes, nothing there is claimed | - |

# 3. Preparations

In this section and the next one nu is as in Theorem 6 and gamma is entire. Omega is the complement of E, d(z) = dist(z,E). On Omega: dbar C = 0, dbar u = -C', |u| <= C [A, (3.1)], |C'| <= C/d, |C''| <= C/d^2. Constants depend only on nu, unless something else is said.

**3.1. The compact family.** Let W be the set of all weak limits of sequences nu_{x_i,r_i}, x_i in E, r_i > 0 (constant sequences are allowed). W is compact, and nu' in W, x in supp nu', r > 0 imply nu'_{x,r} in W. By [A, Lemma 5.1] every nu' in W has constant densities of all orders with the same gamma. We write C_{nu'}, u_{nu'} (with the constant lambda' included), E', Omega', d' for the objects of nu'. If nu_k -> nu' in W, then supp nu_k -> supp nu' locally in the Hausdorff metric, C_{nu_k}' -> C_{nu'}' and, for a subsequence, u_{nu_k} -> u_{nu'} locally uniformly on Omega' [A, end of 4.5].

(3.a) *E' is totally disconnected and Omega' is connected.* If E' contained a continuum with more than one point, it would contain a compact one, K. K has finite length, so it lies in a rectifiable curve, and H^1(K) >= diam K > 0. By [A, Corollary 5] nu' would be D H^1|_L, and gamma would have poles. Hence E' u {infinity} is a totally disconnected compact subset of the sphere (a non-trivial component containing infinity would contain a non-trivial compact continuum in E'), and it does not separate the sphere.

(3.b) *There is c_2 in (0,1) such that for all nu' in W, x in E', r > 0 some closed Jordan polygon J in B(x,r) surrounds x and has distance >= c_2r from E'.* By scaling x = 0, r = 1. For a single nu' such a polygon exists by (3.a). If the uniform statement failed for nu_k in W with constants 1/k, a polygon for a limit nu' would serve for nu_k, k large, with a fixed constant.

(3.c) *C_{nu'} is not constant on any open subset of Omega'* (otherwise C_{nu'} is constant on Omega', so a.e., and nu' = 0). So by compactness (normal families; normalize a nearest point of E' to 0 and d'(z) to 1):
 - the number of zeros of C_{nu'}' in B(z,d'(z)/2) is at most M;
 - for A >= 1 the number of points z' with C_{nu'}(z') = C_{nu'}(z), |z'-z| <= A d'(z), d'(z') >= d'(z)/A is at most N(A);
 - call z *eps-regular* if C_{nu'}' has no zero in B(z,eps d'(z)). For eps-regular z: |C_{nu'}'(z)| >= c_eps/d'(z). (If C_{nu_k}'(z_k) -> 0 at normalized eps-regular points z_k -> z, then by Hurwitz C_{nu'}' = 0 near z for a limit nu', a contradiction.)
 - there is rho_1 > 0 such that for every z in Omega' the component O_z of {zeta : |C_{nu'}(zeta)-C_{nu'}(z)| < rho_1} containing z lies in B(z,d'(z)/4). (Choose a circle |zeta-z| = r, r in (d'(z)/8,d'(z)/4), on which |C_{nu'}-C_{nu'}(z)| >= rho_1; it exists by compactness.) So C_{nu'} : O_z -> {|w-C_{nu'}(z)| < rho_1} is a proper map, and *every path in the w-plane that avoids the critical values can be lifted to Omega', starting at any given point over its initial point*: a piece of diameter < rho_1 is lifted inside O_z.

(3.d) *C is unbounded in Omega ∩ B(x,r) for all x in E, r > 0.* Let J in B(x,r) be a polygon as in (3.b), A the part of E inside J. If C were bounded in Omega ∩ B(x,r), then C_A(z) = int_A dnu(w)/(z-w) would be bounded near A, hence bounded in the complement of A, and C_A(z) = nu(A)/z+... at infinity with nu(A) > 0. So A would have positive analytic capacity. But H^1(A) is finite and H^1(A ∩ Gamma) = 0 for all rectifiable curves Gamma [A, Corollary 5]; so A has analytic capacity zero [D98].

**3.2. The law on curves in Omega.** Put g' := -u-conj(z)C'. This function is holomorphic on Omega. By [A, Lemma 3.1] the form lambda_t = e^{tC}d(conj z)-t(u-gamma(t))e^{tC}dz is exact for small t, and lambda_t = d(conj(z)e^{tC})+te^{tC}(g'+gamma(t))dz on Omega. So
(3.1) int_b e^{tC}(g'+gamma(t))dz = 0 for all closed curves b in Omega and all complex t
(for small t this is the exactness of lambda_t, divided by t; the left side is entire in t).

**3.3. Exponential type.** Choose a Jordan polygon b in Omega with nu(inside b) > 0. P(t) = int_be^{tC}dz and G(t) = int_be^{tC}g'dz are entire of exponential type, P'(0) = int_bC dz = 2 pi i nu(inside b) is not 0, and gamma = -G/P by (3.1). For the Nevanlinna characteristic, T(r,gamma) <= T(r,G)+T(r,P)+O(1) = O(r); as gamma is entire, log max_{|t|=r}|gamma| <= 3T(2r,gamma)+O(1) = O(r). So gamma has exponential type.

# 4. Proof of Theorem 6: gamma is not zero

Suppose gamma = 0. By (3.1), t = 0, g' has a single valued primitive g on Omega.

**4.1. All moments of (C,g) vanish.** For a closed curve b in Omega, zeta, t complex and j = 0,1,2,... let
    I_j(b;zeta,t) = int_b (g+zeta C)^j e^{tC} (g'+zeta C')dz.
**Lemma 4.1.** I_j(b;zeta,t) = 0 for all j, b, zeta, t.
*Proof.* j = 0: by (3.1) with gamma = 0, and because e^{tC}C'dz is exact. Let j >= 1 and let the lemma be true for j-1 and all smaller indices. For t not 0, integration by parts gives
    dI_j/dzeta = j int_b (g+zeta C)^{j-1}Ce^{tC}(g'+zeta C')dz + (1/t)int_b(g+zeta C)^jd(e^{tC}) = j dI_{j-1}/dt-(j/t)I_{j-1} = 0.
So I_j(b;zeta,t) does not depend on zeta. (4.1)
Let now b be a Jordan polygon, A the part of E inside b, and sigma > 0 small. Let F be the union of the closed squares S of the grid of side sigma such that 3S meets A. If sigma is small, F lies inside b and is far from E \ A; if p is a boundary point of F, then dist(p,A) >= sigma (otherwise every closed square S containing p has a point of A in 3S, and p is an interior point of F). F consists of at most C_b/sigma squares. *Every component of F has diameter at most C sigma*: let x in A have distance at most 3 sigma from a component F_1, r = 9 sigma/c_2, and J as in (3.b); the points of F_1 have distance at most 3 sigma < c_2r from A, so F_1 does not meet J, and F_1 has a point in B(x,3 sigma), which lies inside J; so F_1 lies in B(x,r).
The oriented boundary of F is a sum of at most C_b/sigma closed polygons b_i of length at most C sigma, and b - sum b_i has winding number 0 about every point of E. By Cauchy's theorem I_j(b;zeta,t) = sum_iI_j(b_i;zeta,t). Fix i, let x_i in A with dist(x_i,b_i) <= 3 sigma, z_i in b_i, and G_i = g+conj(x_i)C. On b_i, d >= c sigma, and
    |G_i'| = |g'+conj(x_i)C'| = |u+(conj z-conj x_i)C'| <= C,   |C-C(z_i)| <= C [A, (3.2)],   |C(z_i)| <= C_b(1+log(1/sigma)) [A, (3.3)].
Let delta = G_i-G_i(z_i); |delta| <= C sigma on b_i. For l < j, int_{b_i}delta^le^{tC}G_i'dz is a linear combination of the numbers I_m(b_i;conj(x_i),t), m <= l, so it is 0. Expanding (G_i(z_i)+delta)^j we get, with (4.1),
    |I_j(b_i;zeta,t)| = |I_j(b_i;conj(x_i),t)| = |int_{b_i}delta^je^{tC}G_i'dz| <= C sigma^{j+1}e^{|t||C(z_i)|+C|t|}.
So |I_j(b;zeta,t)| <= C_{b,t}sigma^{j-C_b|t|}, which tends to 0 with sigma if |t| < 1/(2C_b). As I_j is entire in t, it is 0 for all t. A general closed curve is homologous in Omega to an integer combination of Jordan polygons. QED

With zeta = 0 and the expansion in t: int_bC^ig^jdg = 0 for all i,j >= 0, and, by d(C^{i+1}g^j) = (i+1)C^ig^jdC+jC^{i+1}g^{j-1}dg,
(4.2) int_b C^ig^jdC = 0 for all i,j >= 0 and all closed curves b in Omega.

**4.2. The pair (C,g) separates branches.** A *branch* over a disc D is a holomorphic function P : D -> Omega with C(P(w)) = w. Two branches are different if they are not identical; then P(w) is not P'(w) for all w in D.

**Lemma 4.2.** Let P, P' be different branches over a disc D. Then g(P(w)) = g(P'(w)) holds only for a discrete set of w in D.
*Proof.* Suppose that g o P = g o P' on D. Let S = -g'/C' = conj(z)+u/C', a meromorphic function on Omega. Differentiation gives S(P(w)) = S(P'(w)). Let 𝒫 be the set of all pairs (P(w),P'(w)) that arise by analytic continuation of the two branches along paths which avoid the (countably many) critical values of C. For all pairs (p,p') in 𝒫: p is not p', C(p) = C(p'), S(p) = S(p').
*Step 1. Let eps > 0. There is K such that |p-p'| <= Kd(p) and d(p)/K <= d(p') <= Kd(p) for all pairs in 𝒫 with p, p' both eps-regular.* For eps-regular z we have |S(z)-conj z| = |u/C'| <= C_epsd(z). So |p-p'| <= C_eps(d(p)+d(p')), and it is enough to bound d(p')/d(p) and d(p)/d(p'); by symmetry we consider the first quotient. Suppose that there are such pairs (p_k,p_k') with d(p_k')/d(p_k) -> infinity. Let x_k in E be a nearest point to p_k', and nu_k = nu_{x_k,d(p_k')} in W; for a subsequence nu_k -> nu' in W. In the new coordinates p_k' -> q' in Omega', d'(q') = 1, and p_k -> x in E', because d(p_k)/d(p_k') -> 0 and |p_k-p_k'| <= 2C_eps in these coordinates.
Let C_k be C in the new coordinates minus C(p_k'), and S_k(zeta) = (S(x_k+d(p_k')zeta)-conj x_k)/d(p_k') = conj zeta+u_k/C_k'. Then C_k -> C_* := C_{nu'}-const and u_k -> u_{nu'} locally uniformly on Omega', C_*'(q') is not 0 by Hurwitz's theorem, and S_k -> S_* := conj zeta+u_{nu'}/C_*' near q'. By (3.c) and |C''| <= C/d^2 (inverse function theorem) there is rho > 0, independent of k, such that the inverse branches of C_k with values p_k and p_k' at 0 exist on |w| < rho, take values that are (eps/2)-regular, and map this disc into discs of radii Cd_k(p_k) and C about p_k and p_k'; here d_k(p_k) = d(p_k)/d(p_k') -> 0. The corresponding pairs belong to 𝒫 for all w outside a countable set.
The first branch converges to x, and S_k = conj zeta+O(d_k) at its values; so S_k tends to conj x there. The second branch converges to the inverse branch q'(w) of C_*, and S_k tends to S_*(q'(w)). Hence S_* = conj x on an open set, and so on Omega' (connected). But |S_*(zeta)-conj zeta| <= C d'(zeta) at eps_0-regular points zeta, eps_0 = min(eps,1/(8M+8)), and every disc B(y,r), y in E', contains such points (in B(z,d'(z)/4) the discs of radius 2eps_0d'(z) about the at most M zeros in B(z,d'(z)/2) do not cover everything). So conj y = conj x for all y in E', a contradiction.
*Step 2. There is K' such that |p-p'| <= K'd(p), d(p') >= d(p)/K' for all pairs in 𝒫.* Let O, O' be the components of {|C-C(p)| < rho_1} which contain p and p' (3.c). They contain at most 2M zeros of C'. If eps is small (depending on M, rho_1 and sup d|C'|), there is w_1, |w_1-C(p)| < rho_1/2, whose distance from the values of C at these zeros is at least C_6eps, C_6 > 2 sup d|C'|, and we may join C(p) to w_1 in the disc by a path avoiding the critical values. The pair (p,p') is continued to a pair (p_1,p_1'), p_1 in O, p_1' in O'. Both are eps-regular: if q were a zero of C' in B(p_1,eps d(p_1)), then |C(q)-w_1| <= 2 eps sup d|C'| < C_6 eps, and q in O. Now |p-p_1| <= d(p)/4, |p'-p_1'| <= d(p')/4, and Step 1 gives the claim.
*Step 3.* For p in Omega such that C(p) is not a critical value let H(p) = {p' : (p,p') in 𝒫}. By Step 2 and (3.c), H(p) has at most N(K') elements. Continuation along paths in Omega that avoid the countable set C^{-1}(critical values) shows that H(p) is not empty for all these p and that its cardinality N >= 1 is constant. (Omega is connected.) Let T be the set of all p in Omega for which there is a zero q of C' with C(q) = C(p), |q-p| <= 2K'd(p), d(q) >= d(p)/(2K'), or C'(p) = 0. T is closed and discrete in Omega.
Near a point p_* of Omega \ T the solutions p' of C(p') = C(p), |p'-p| <= 2K'd(p), d(p') >= d(p)/(2K') that satisfy the bounds of Step 2 are given by finitely many holomorphic functions h_i(p), and the set of the indices i with h_i(p) in H(p) does not depend on p (connect by paths which avoid the countable set). So the coefficients a_i(p) of the polynomial prod_{p' in H(p)}(Y-p') = Y^N+a_1(p)Y^{N-1}+...+a_N(p) extend to holomorphic functions on Omega \ T; they are bounded near the points of T, hence holomorphic on Omega. If p -> x in E, then p' -> x for all p' in H(p) by Step 2. So a_i extends continuously to the plane with a_i(x) = (-1)^i binom(N,i)x^i on E. A closed set of sigma-finite length is removable for continuous functions which are holomorphic off the set; so a_i is entire. As E has accumulation points, a_i(p) = (-1)^i binom(N,i)p^i everywhere, that is prod(Y-p') = (Y-p)^N. So p' = p for p' in H(p), a contradiction. QED

**4.3. End of the proof.** Let b be a smooth Jordan curve in Omega, A its part of E inside, A not empty, and m = max_b|C|. By (3.d) there are p_0 in Omega inside b and p_1 in Omega outside b with |C(p_0)| > m, |C(p_1)| > m. Join p_0 to p_1 by a smooth path p(tau), 0 <= tau <= 1, in Omega; w(tau) = C(p(tau)). By a small perturbation of the path (and of b) we may assume: w(tau) is never a critical value of C; the path w crosses the curve C(b) only finitely many times, at tau_1 < ... < tau_n, transversally and at points C(zeta_k), where zeta_k in b is the only point of b over C(zeta_k) and C(b) is smooth there. For l = 0,1,2,... let
    G_l(w) = (1/2 pi i)int_b g^ldC/(C-w),  w not in C(b).
For |w| > m expand in powers of 1/w: by (4.2), G_l(w) = 0. When w crosses C(b) at C(zeta_k), the function G_l changes by the analytic function +-g(Z_k(w))^l, where Z_k is the branch of C^{-1} with Z_k(C(zeta_k)) = zeta_k, and the sign eps_k does not depend on l (Plemelj; g^l dC/(C-w) has the density g(Z_k)^l near this point). We continue the zero function (the germ of G_l at w(0)) along the path. Since w(tau) avoids the critical values, the branches Z_k can be continued along w(tau), tau_k <= tau <= 1, and near w(1)
    G_l(w) = sum_{k=1}^n eps_kg(Z_k(w))^l,  l = 0,1,2,....
But |w(1)| > m; so the left side is 0. (4.3)
If zeta_k = p(tau_k), then Z_k is, along the path, the branch P with P(w(tau)) = p(tau); at the end it is the branch P over a neighbourhood of w(1) with P(w(1)) = p_1. The sign eps_k is then the sign of the crossing of p(tau) through b (C is conformal near zeta_k), and as p leads from the inside of b to the outside, the sum of these signs is +1 or -1. If zeta_k is not p(tau_k), then Z_k is different from P. Collect equal branches: (4.3) becomes
    0 = +-g(P(w))^l+sum_i n_ig(P_i(w))^l,  l = 0,1,2,...,  with finitely many branches P_i, pairwise different and different from P.
By Lemma 4.2 there is w near w(1) such that g(P(w)) is different from all the g(P_i(w)). Choose a polynomial q with q(g(P(w))) = 1 and q(g(P_i(w))) = 0 for all i. The linear combination of the relations gives 0 = +-1, a contradiction. So gamma is not zero. As gamma(0) = 0, gamma is not constant. With 3.3 this proves Theorem 6. Corollary 7 follows from [A, Theorem 3]. QED

*Remark (check against the disc).* For the area measure of the disc |z| < R one has gamma = 0, C = pi R^2/z and g = -C^2/(2 pi) outside the disc, S = R^2/z. (4.2) is true. Omega has no point near which C is unbounded; here the lower bound of the AD-regularity is used, in (3.d) and in (3.b), (3.c).

# 5. What is left, and what was tried [no claims in this section]

**(Q'')** *Let nu be AD-regular with unbounded support, uniformly non-flat, with constant densities of all orders, gamma a non-constant entire function of exponential type. Show that nu does not exist, or construct it.* If there is no such nu, the answer to N053 is no.

**5.1. Why the proof of Theorem 6 does not extend.** For general gamma the first step gives dI_1/dzeta = gamma P/t-d(gamma P)/dt, P = int_be^{tC}dz, which is not 0. The higher moments contain integrals of conj(w)^2, conj(w)Phi_s(w), ... against the finitely additive measures Q -> int_{bd Q}e^{tC}dz. These are new unknowns. They can be eliminated for the first moments: with Phi_s = primitive of se^{sC}(g'+gamma(s)+zeta C')dz and kappa(s,t) = (s-t)gamma(s+t)+t gamma(t)-s gamma(s) one has the exact identity int_b Phi_s dPhi_t = -kappa(s,t)int_b z dPhi_{s+t} (its dependence on zeta was tested numerically, relative error 1e-12, `code_A/checks2.py`). For higher moments I could not eliminate them.

**5.2. The scale invariance suggested in the task.** gamma does not change when nu is replaced by nu_{x,r}. Only rotations and multiplication of nu by constants act on gamma. So blow-ups do not make gamma simpler.

**5.3. A plan which looks promising (each step is only a plan).**
(i) Jacobian identity. For small s+t and then by continuation, int phi dPhi_t ^ conj(dPhi_s) is a boundary term, and dPhi_t ^ conj(dPhi_s) = e^{tC+conj(sC)}[t conj(s)(u-gamma(t))conj(u-gamma(s))-1]dz ^ d(conj z). With s = -t the exponential has modulus 1, and stationary phase produces at every zero p of C' the term |C''(p)|^{-1}(u(p)-gamma(t))conj(u(p)-gamma(-t)), with a positive weight. Expected consequence: gamma(t) and gamma(-t) are never both large; so gamma is unbounded on a half circle of directions and tends to a constant b on the opposite one.
(ii) On the axis between the two half circles (after a rotation t = ir) positivity gives a function F(t) = (gamma(t)-b)conj(gamma(conj t)-b)e^{-2 beta t} which is >= 0 for t > 0, tends to a negative number for t = +-ir, r -> infinity, and is bounded in the right half plane. This is impossible.
*Missing for (i):* a bound for the boundary term on the level lines of Re(e^{i phi}C), uniform over infinitely many scales. I have only a sketch (truncation at scale e^{-cr}, occupation time of the martingale of the means of C, choice of a good level).
*Missing for (ii):* the case in which C' has zeros of different multiplicities. If u(p) = b at all zeros of the highest multiplicity, the leading terms cancel, and one needs a finer asymptotic formula that is uniform for zeros of C' which nearly coincide. If all zeros of C' were simple for all blow-up limits, (ii) would need no such formula. **This is the smallest gap that I can name.**

**5.4. Routes that fail.**
(a) *Isolating one critical point.* Continue w -> int_b dz/(w-C) to a critical value so that only one branch comes from inside b. This cannot be arranged in general: a critical value may be totally ramified (as +-1 for the cosine).
(b) *A tiny cell at the landing point of one gradient line.* One writes 0 = int_b e^{tC}(g'+gamma)dz as a sum over the zeros of C' whose gradient lines cross b and hopes that all terms but one are small. Test: for t = 0 the same formula holds for every measure, since int_b d(conj z) = 0, and the conclusion would be absurd. The error: the descending lines of a zero of C' at a small scale can return to large scales.
(c) *All moments z^k at infinity* (gamma large plays the role of the pole in [A, Section 3]). In a direction phi in which gamma grows exponentially, let b be a cycle and let it be pushed below the lowest possible level of Re(e^{i phi}C); it then touches this level at zeros q_1,...,q_k of C', for generic phi all with the same critical value. The law and the identities of 5.1 (for products of at most three functions z, Phi_s) seem to give sum_i a_iq_i^j = 0 for j = 0,1,2, a_i not 0; so k >= 4: *every cell at every scale would be surrounded by at least four zeros of C' with exactly the same critical value.* All j together would give a contradiction. For j >= 3 the unknown functionals have a gauge freedom, and I could not control them.
(d) *Counting.* For a rational function C exactly half of the zeros of C' create a new cycle in the sublevel sets of Re(e^{i phi}C). By Euler's formula for planar graphs, k >= 4 for all cycles makes this proportion smaller than one half. For an infinite support this is no contradiction, because there can be zeros of C' that create a cycle neither for phi nor for phi+pi.

# 6. Bearing on the question; literature

By Corollary 7 an example for N053 has a uniformly non-flat blow-up limit with a non-constant entire gamma. The example of Jaye and Nazarov is modelled on the disc, for which u = 0 and all densities vanish. So no AD-regular set can imitate that mechanism exactly in the limit: some density must be different from 0.
*Literature.* As in [A, Section 8]. [D98] G. David, Unrectifiable 1-sets have vanishing analytic capacity, Rev. Mat. Iberoamericana 14 (1998), 369-479, doi 10.4171/RMI/242. The passage from vanishing moments to analytic continuation of branches in 4.3 is in the spirit of J. Wermer, The hull of a curve in C^n, Ann. of Math. 68 (1958), 550-561, but the proof given here is elementary and does not use that theorem. Verdict: Theorem 6 NEW AS FAR AS WE CAN TELL. (Data of the two articles checked against Crossref.) Numerical sanity checks of the algebra in 4.1 and of the disc example: `code_A/checks2.py`, `checks2.out`; evidence only.

# 7. What an auditor should attack

1. Lemma 4.1: that I_j does not depend on zeta, and that zeta may then be chosen differently on each cell; the bound |g'+conj(x_i)C'| <= C; the exponent sigma^{j-C|t|}.
2. Lemma 4.2, Step 1: the limit of the pairs (p_k,p_k') when d(p_k')/d(p_k) -> infinity; Step 3: H(p) is defined by continuation along paths, and the coefficients a_i are single valued.
3. Section 4.3: the signs of the crossings, and that the branches Z_k with zeta_k not equal to p(tau_k) are different from P.
4. (3.d), where the theorem of David is used.

# 8. Proposed addition to the sheet (LaTeX)

\emph{Theorem H.} Let $\nu$ be as in Theorem F, not contained in a line. Then the entire function $\gamma$ is of exponential type and is not constant; in particular the densities of $\nu$ do not all vanish. (For the area measure of a disc, on which the construction of Jaye and Nazarov is modelled, $\gamma=0$.) \emph{Idea of the proof.} If $\gamma=0$, let $g'=-u-\bar zC'$. The numbers $\int_\Gamma(g+\zeta C)^je^{tC}d(g+\zeta C)$ do not depend on $\zeta$; on a small cell at $x$ take $\zeta=\bar x$, for which $g+\zeta C$ has small oscillation. So they vanish, and $\int_\Gamma C^ig^jdC=0$ for all $i,j\ge0$ and all closed curves $\Gamma$ off the support. Following a branch of $C^{-1}$ from the inside to the outside of $\Gamma$ one gets a linear relation between the powers of finitely many different branches of $g\circ C^{-1}$, which is impossible.
