Curated by Paata Ivanisvili

# Blind reconstruction, N054, third round (statements file cauchy-transform-zero-3/blind_statements_A.md)

Started: Tue Dec 29 11:34:07 PM PST 2026 (Pacific). Level 1.

Read: the statements file, the sheet N054 (problem.tex). Quoted from the sheet, for arbitrary complex measures: item (1) (points of zero linear density with C(nu) = 0 form a |nu|-null set) and item (2) (structure on {C_* nu < oo}).

## Status table (final, 23:50 PT, December 29, 2026; level 1 = statements only)
| statement | status |
|---|---|
| Theorem 1 (a), both directions, no hypothesis on nu | PROVED ("if" needs no structure theorem; "only if" uses items (1), (2) of the sheet) |
| Theorem 1 (b) | PROVED |
| Theorem 2, exactly the same large atoms | PROVED, C absolute (from (ii)) |
| Theorem 3 (a), infinite families | PROVED (step-by-step construction) |
| Theorem 3 (b), (c) | PROVED ((b) from (iv), (iv) read as: outside a proper subvariety of the quadric) |
| Theorem 4 (a), (c) | PROVED ((c) from (i)) |
| Theorem 4 (b), finite and infinite families | PROVED (Calderon's theorem for small constants, Tychonoff's fixed point theorem) |
| Theorem 5 | PROVED (from 4(b), 4(c), (iii)) |

No statement was found false and no statement was changed. Wording: by the setting a solution is not 0, so in Theorem 5 "every solution ... is 0" should read "there is no solution ...".

## Tests in simple cases
- One atom: C(nu)(z) = 0, solution; the residue in 1(b) is 0. Two atoms: C(nu)(z_1) = m_2/(z_1-z_2) is not 0, never a solution.
- Three atoms at 0, 1, t: solution iff m_1/t + m_2/(t-1) = 0 and sigma = 0; for given distinct points take m_1 = t, m_2 = 1-t, m_3 = -t(1-t). So any three points carry a solution, also three points on a line (4(a)). For given masses with sigma = 0: t = m_1/(m_1+m_2) (m_1+m_2 is not 0, because sigma = 0).
- Four atoms with sigma(J) = 0 and sigma(I) = 0 for some |I| = 3: then d(a+b+c) = 0, so (a,b,c) = a(1,w,w^2), d arbitrary. For masses a_i = 1, w, w^2 and d not in {1,w,w^2} the points z_i = 1/(a_i-d), z_4 = 0 give a solution; for d in {1,w,w^2} there is none. So 3(c) is right.
- Density on a segment (arcsine): (C nu)^2 = 1/(z^2-1) has a limit at inner points, C nu has the two limits +-, so 1(a) is right there. Area measure on a set: C nu is continuous (bounded density), so it has a limit and the condition in 1(a) fails; C(nu) = 0 only on a null set. Atom 0 plus density on [-b,-a] u [a,b]: (z^2-e)/(z((z^2-a^2)(z^2-b^2))^{1/2}); all conditions of Theorem 1 hold.
- Purely unrectifiable 1-set: by the blow-up argument below (C nu)^2 has an approximate limit and C nu has none only at |nu|-null many points; consistent with 4(c).

---
# Proof of Theorem 1
Notation: B(x,r) closed discs, T_r = |nu|(B(x,r))/r, nu^{(r)}(S) = nu(x+rS)/r, h_r(z) = (Cc nu)(x+rz), where Cc nu(z) = int dnu(w)/(z-w). K(z,u) = 1/(z-u) + 1_{|u|>1}/u, so |K| <= C|u|^{-2} for |z| <= R, |u| > 2R+1. Then
 (1.1) h_r(z) = C_r nu(x) + int K(z,u) dnu^{(r)}(u), dbar h_r = pi nu^{(r)}.
If |nu^{(r_j)}|(B(0,R)) <= MR for all R >= 1 and nu^{(r_j)} -> nu_oo weakly (test functions with compact support), then int K(.,u)dnu^{(r_j)} -> int K(.,u)dnu_oo in L^1_loc (the tails are small uniformly; Cauchy transforms of bounded measures on a disc are precompact in L^1_loc).
Let f = dnu/d|nu|, |f| = 1. For |nu|-a.e. x: |nu|(B(x,r))^{-1} int_{B(x,r)}|f-f(x)|d|nu| -> 0 (differentiation theorem of Besicovitch). Only such x are used; then every limit nu_oo is f(x)mu with mu >= 0.

**Part (a), "if".** Let x be such a point, nu({x}) = 0, (Cc nu)^2 with approximate limit L in C at x, Cc nu without approximate limit. *Claim: C_r nu(x) -> 0.* (No structure theorem is used.)

*Step 1: limsup T_r < oo.* Otherwise, for large A let r_A be the largest r with T_r >= A. It exists, because T_r <= ||nu||/r and because r -> |nu|(B(x,r)) is right-continuous; T_{r_A} = A, T_r < A for r > r_A, and r_A -> 0 as A -> oo. Put nu_A = nu^{(r_A)}/A: |nu_A|(B(0,1)) = 1, |nu_A|(B(0,R)) <= R for R >= 1. A subsequence converges weakly to nu_oo = f(x)mu, mu >= 0, mu(B(0,1)) >= 1. h_{r_A}/A -> 0 in measure on every disc, because |Cc nu|^2 <= |L|+1 on B(x,Rr_A) off a set of area o(r_A^2). By (1.1) (divided by A) the numbers C_{r_A}nu(x)/A converge, say to c, and c + int K dnu_oo = 0 a.e. Apply dbar: nu_oo = 0, a contradiction.

*Step 2: the blow-ups.* Now T_r <= M for all r > 0. h_r^2 -> L in measure on discs and the last term of (1.1) is precompact in L^1_loc, so C_r nu(x) is bounded. Let r_j -> 0. For a subsequence nu^{(r_j)} -> f(x)mu weakly, h_{r_j} -> h in L^1_loc, h^2 = L a.e., dbar h = pi f(x) mu.
If L = 0, then h = 0, mu = 0 for every such sequence, so h_r -> 0 in L^1(B(0,1)) and Cc nu has the approximate limit 0 at x: excluded. So L = q^2, q not 0, h = qs with s = +-1 a.e., and s_x + i s_y = 2 dbar s = (2 pi f(x)/q) mu. So the distributional gradient of s is e*lam, with the fixed unit vector e = f(x)|q|/q and lam = (2 pi/|q|) mu >= 0. Hence s depends only on t = <z,e> and is nondecreasing in t: s is constant or s = sgn(t-c_0). So with kap = |q|/pi:
 (1.2) every limit mu is 0 or kap H^1 on the line {<z,e> = c_0}; e and kap do not depend on the sequence.
*Step 3: liminf T_r > 0 and the line passes through 0.* If T_r -> 0, then all limits mu are 0 and h_r - C_r nu(x) -> 0 in L^1(B(0,1)). Moreover |C_r nu(x)-C_{r'}nu(x)| <= 2T_{2r} for r <= r' <= 2r, so C_r nu(x), whose square tends to q^2 not 0, converges to q or to -q, and Cc nu has an approximate limit: excluded. So limsup T_r > 0. Take r_i -> 0 with T_{r_i} >= c > 0: the limit has mu(B(0,1)) >= c, so it is not 0 and |c_0| <= 1, hence mu(open B(0,2)) = 2 kap (4-c_0^2)^{1/2} >= 2*3^{1/2} kap, and 2T_{2r_i} >= 2 kap for large i. (*)
Suppose t_j -> 0 and T_{t_j} -> 0. By (*) there are arbitrarily small r with T_r >= kap; let rho_j be the largest r <= t_j with T_r >= kap/2 (it exists as in Step 1, and rho_j < t_j). For a subsequence the limit at the scales rho_j has mu(B(0,1)) >= kap/2, so as in (*) T_{2rho_j} >= kap for large j. So 2rho_j > t_j, and |nu|(B(x,t_j)) >= |nu|(B(x,rho_j)) >= kap rho_j/2 >= kap t_j/4, a contradiction to T_{t_j} -> 0. So m_0 := liminf T_r > 0. Then every limit satisfies mu(B(0,R)) >= m_0R for all R > 0; so mu is not 0 and c_0 = 0.

*Step 4: end.* By (1.2) and Step 3 all subsequences have the same limits: mu = kap H^1 on {<z,e> = 0}, h = q sgn<z,e>. So h_r -> h in L^1(B(0,1)), nu^{(r)} -> f(x)mu. The mean over |z| <= 1 of 1/(z-u) is -conj(u) for |u| <= 1 and -1/u for |u| > 1. So the mean of h_r over B(0,1) is C_r nu(x) - int_{|u|<=1} conj(u) dnu^{(r)}(u). The mean tends to the mean of h, which is 0, and the integral tends to f(x) int_{|u|<=1}conj(u)dmu = 0 (mu is symmetric and does not charge |u| = 1). So C_r nu(x) -> 0. QED ("if")

**Part (a), "only if".** Let C(nu) = 0 |nu|-a.e. on N = {x : nu({x}) = 0}. If C(nu)(x) exists then C_* nu(x) < oo (|C_r nu| <= ||nu||/r). By item (2) of the sheet nu|_N = g H^1|_E + (a part at whose points nu has zero linear density), E countably rectifiable, g in L^1(H^1|_E), g not 0 on E; by item (1) of the sheet the last part is 0. The measure nu - gH^1|_E is singular to H^1|_E, so it has zero linear density at H^1-a.e. x in E; hence at H^1-a.e. x in E: nu^{(r)} -> g(x)H^1|_{tau R}, |nu|^{(r)} -> |g(x)|H^1|_{tau R} (tau a unit tangent vector). By (1.1) and int_R(1/(z-t)+1_{|t|>1}/t)dt = -i pi sgn(Im z),
 h_r(z) - C_r nu(x) -> -i pi (g(x)/tau) sgn Im(z/tau) in L^1(B(0,1)). (1.3)
As C_r nu(x) -> 0, (Cc nu)^2 has the approximate limit -pi^2 g(x)^2/tau^2, while Cc nu is close to two different numbers +-i pi g(x)/tau on two halves of B(x,r); so it has no approximate limit. QED
*Remark.* The deep part, items (1),(2), is used only here. Statement (i) of the input speaks of solutions; here nu need not satisfy the equation at its atoms, so the form of the sheet for arbitrary nu is needed.

**Part (b).** For |zeta-z| < r: Cc nu_r(zeta) = m/(zeta-z)+H(zeta), m = nu({z}), H(zeta) = int_{|w-z|>r}dnu(w)/(zeta-w) holomorphic, H(z) = C_r nu(z). So (Cc nu_r)^2 = m^2/(zeta-z)^2 + 2mH(zeta)/(zeta-z)+H^2 has the residue 2mC_r nu(z). As m is not 0, C(nu)(z) = 0 iff these residues tend to 0. The last sentence of Theorem 1 is (a) and (b) together. QED
**Theorem 1: PROVED (level 1).**

# Proof of Theorem 2 (from (ii); C is an absolute constant)
Let m_j = nu({z_j}), let 0 < e' <= eps, e' <= (1/4)min|m_j|, e' <= eps^2/||nu||. By (ii) there is an elementary solution nu'' with ||nu-nu''|| < e'. F := Cc nu''. m_j'' := nu''({z_j}) satisfies |m_j''-m_j| < e' <= |m_j''|/3, so z_j is a pole of F. Let c_1,...,c_I be the other poles, n_i = nu''({c_i}); as the c_i are not among the z_j, sum|n_i| <= eps+e' <= 2eps. The constant term of F at every z_j is C(nu'')(z_j) = 0.

**Factors.** Phi_{p,k}(z) = (z-p)/((z-p)^2-k^2)^{1/2}, cut along the segment [p-k,p+k], k in C, value 1 at oo; for |z-p| > |k|: log Phi_{p,k} = -(1/2)log(1-k^2/(z-p)^2). For small d, s > 0 put
 G = F P, P = prod_i Phi_{c_i,d} prod_j Phi_{z_j+s,k_j} Phi_{z_j-s,k_j'}, x_j = k_j^2/s^2, y_j = k_j'^2/s^2.
G is R'/rho', where rho' belongs to the arcs of nu'' and to the new short segments; it has simple poles only at the z_j (the poles c_i are cancelled); its boundary values on all arcs are opposite, and G = O(1/z). So G is the Cauchy transform of a measure nu' with the atoms z_j and densities (inverse square root singularities at end points at most), C(nu') = 0 on the arcs. nu' is a solution with nu'({z_j}) = m_j if for all j: m_j''P(z_j) = m_j and P'(z_j) = 0 (the constant term of FP at z_j is m_j''P'(z_j)).

**Solving the 2J equations.** With 1+th_j = m_j/m_j'', |th_j| <= 1/3, they read
 -(1/2)log(1-x_j)-(1/2)log(1-y_j)+E_j = log(1+th_j), x_j/(1-x_j)-y_j/(1-y_j)+sE_j^* = 0,
where E_j, E_j^* (value and derivative at z_j of the logarithms of the other factors) are holomorphic in (x,y) and O(d^2+s^2) for |x|,|y| <= 3/4, with constants that depend on nu''. For E = E^* = 0 the solution is x_j = y_j = x_j^0 = th_j/(1+th_j), |x_j^0| <= 1/2, and the Jacobian of the left sides is block diagonal with determinants -(1-x_j^0)^{-3}. So for small d, s there is a solution with |x_j-x_j^0|+|y_j-x_j^0| = O(d^2+s^2). All new segments are disjoint from each other and from the old arcs, since |k_j| < 0.75 s.

**Estimate.** Let d, s -> 0 (nu'' fixed).
- Atoms z_j: sum|m_j-m_j''| <= e'. Atoms c_i: removed, <= 2eps. Old arcs: P -> 1 uniformly there, contribution o(1).
- Segment at c_i: total variation (1/pi) int |G_+||dz| -> |n_i|, because G = (n_i+O(d))(1+o(1))((z-c_i)^2-d^2)^{-1/2}. Sum <= 2eps+o(1).
- Segment at z_j+s (same at z_j-s): there |F| <= |m_j''|/(s-|k_j|)+C <= 4|m_j''|/s+C, the partner factor is at most 2 in modulus, the others are 1+o(1), and int_{-k}^{k} |t|(k^2-t^2)^{-1/2}dt = 2k. So the total variation is <= C|m_j''||k_j|/s + o(1) <= C|m_j''||th_j|^{1/2}+o(1) <= C|m_j|^{1/2}|m_j-m_j''|^{1/2}+o(1). By Cauchy-Schwarz the sum over j is <= C(||nu|| e')^{1/2}+o(1) <= C eps.
Hence ||nu-nu'|| <= e'+||nu''-nu'|| <= C eps with an absolute constant C, if d, s are small. QED
**Theorem 2: PROVED (level 1)**, C absolute. (For J = 0 only the factors at the c_i are used.)

# Proof of Theorem 3
**(a) J infinite.** J = N, m_j -> 0. We place the masses one after the other; w_n is the position, M_n the mass placed at step n, e_n(i) = sum_{l<=n, l not i} M_l/(w_i-w_l) for i <= n. Let every i in N occur infinitely often as i(n) in a list with i(n) < n (n >= 2).
*Odd steps n:* take the unused mass of smallest index and put it so far away that |M_n|/|w_l-w_n| <= 2^{-n} for all l < n.
*Even steps n:* let i = i(n), e = e_{n-1}(i). If e = 0, do the same as in an odd step. If e is not 0, choose an unused mass M_n so small that xi = M_n/e satisfies |xi| <= 2^{-n}min_{l,k<n, l not k}|w_l-w_k| and |M_n|/|w_l-w_i| <= 2^{-n-1} for l < n, l not i; put w_n = w_i+xi (a *correction* of i). Then M_n/(w_i-w_n) = -e, so e_n(i) = 0, and |M_n|/|w_l-w_n| <= 2^{-n} for l < n, l not i.
All masses are used, the points are distinct. Let nu = sum M_n delta_{w_n}; fix i. Every atom w_n, n > i, that is not a correction of i contributes at most 2^{-n} to C(nu)(w_i) in modulus.
(1) i is corrected at infinitely many times n_1 < n_2 < ... . The distances d_k = |w_{n_k}-w_i| decrease to 0, and at time n_k all other atoms placed so far have a distance > d_k from w_i. Let d_{k+1} <= r < d_k. Then C_r nu(w_i) consists of all atoms placed up to time n_k, with the sum e_{n_k}(i) = 0, of no later correction (their distances are <= r), and of some of the other later atoms, with a sum <= 2^{-n_k}. So |C_r nu(w_i)| <= 2^{-n_k} -> 0.
(2) i is corrected finitely often. Then the series for C(nu)(w_i) converges absolutely to lim e_n(i), and e_{n-1}(i) = 0 at infinitely many n; so C(nu)(w_i) = 0.
So nu is a solution. QED (No sign condition: also for all m_j > 0. The sum sigma(J) need not be 0, because sum m_jz_jC(nu)(z_j) is not absolutely convergent as a double sum.)

**(b).** |J| = 1: C(delta_z)(z) = 0. |J| = 2: C(nu)(z_1) = m_2/(z_1-z_2). n >= 2 atoms: 0 = sum_j m_jz_jC(nu)(z_j) = sum_{j<k} m_jm_k(z_j-z_k)/(z_j-z_k) = sigma(J).
*Existence.* n >= 3, sigma(J) = 0, sigma(I) not 0 for 2 <= |I| < n. The quadric V = {sigma = 0} in C^n is irreducible (the form has the matrix (11^T-1)/2 of rank n >= 3), so by (iv) there are m^{(t)} -> m in V with solutions z^{(t)}; normalize z_1^{(t)} = 0, diameter 1, and let z^{(t)} -> z. If the z_j are not distinct, let I = {i : z_i = z_{i_0}}, 2 <= |I| < n. Then
 0 = sum_{i in I} m_i^{(t)}(z_i^{(t)}-z_{i_0}^{(t)})C(nu^{(t)})(z_i^{(t)}) = sigma_{m^{(t)}}(I) + sum_{i in I, k not in I} m_i^{(t)}m_k^{(t)}(z_i^{(t)}-z_{i_0}^{(t)})/(z_i^{(t)}-z_k^{(t)}) -> sigma_m(I),
a contradiction. So the z_j are distinct, and by continuity they give a solution for m. QED

**(c).** n = 3: sigma(I) = m_im_j is not 0 for pairs, so (b) applies (explicitly z = 0, 1, m_1/(m_1+m_2)). n = 4, sigma(J) = 0: if sigma(I) is not 0 for all |I| = 3, use (b). Otherwise, say, sigma({1,2,3}) = 0; then m_4(m_1+m_2+m_3) = 0, so m_1+m_2+m_3 = 0 and m_1,m_2,m_3 are the roots of t^3 = m_1m_2m_3. Up to order and a common factor m = (a_1,a_2,a_3,d), (a_i) = (1,w,w^2), w = e^{2 pi i/3}, d not 0. Let z_4 = 0, u_i = 1/z_i. C(nu)(z_4) = 0 means sum a_iu_i = 0. As sum a_i = sum a_i^2 = 0, this means u_i = alpha+beta a_i, beta not 0. Multiplying C(nu)(z_i) = 0 by z_i: sum_{k not i} a_ku_k/(u_k-u_i) + d = 0, that is -a_i + u_i sum_{k not i} a_k/(u_k-u_i) + d = 0. Here sum_{k not i}a_k/(a_k-a_i) = 2+a_i sum_{k not i}1/(a_k-a_i) = 2-1 = 1 (for p = t^3-1: sum_{k not i} 1/(a_i-a_k) = p''(a_i)/(2p'(a_i)) = 1/a_i). So u_i = beta(a_i-d). Conversely these u_i satisfy all equations. They are admissible iff all a_i-d are not 0. So there is a solution (one, up to z -> az+b) iff d is not 1, w, w^2, and (1,w,w^2,d) with such d is (1,1,w,w^2) up to order and a factor. QED
**Theorem 3: PROVED (level 1).**

# Proof of Theorem 4
**(a).** If E has three points, an affine map sends 0, 1, t (t not 0, 1) to them, and the masses t, 1-t, -t(1-t) give a solution (direct check). If E has at most two points, a solution with two atoms on E would be m_1delta+m_2delta: excluded by Theorem 3(b).
**(c).** By (i) nu = atoms + gH^1|_S, S a countable union of rectifiable curves. As nu is carried by E, g = 0 H^1-a.e. off E; and H^1(S cap E) = 0. So the density part is 0.

**(b), Lemma A.** There are absolute constants eta_0 > 0, C with: let gamma = {z(t) = t+i phi(t)}, phi Lipschitz with constant <= eta_0, A' in R compact, |A'| > 0, A = z(A'), l = H^1(A), b(z) = int_A dw/(z-w).
(1) For a.e. x in A, b has the non-tangential boundary values b_+- (x) = b_0(x) -+ pi i from above/below, b_0 = principal value, and int_A e^{(5/8)|b_0|}|dw| <= C l.
(2) Let h be holomorphic in an open U containing A, Psi = h(alpha cosh(b/2)+lam sinh(b/2)). Then Psi_+ = -Psi_- a.e. on A, g := (i/pi)Psi_+ is in L^1(A), and Psi - Cc(g dw|_A) extends holomorphically to U.

*Proof of (1).* Put s = (phi(x)-phi(t))/(x-t), Hf(x) = pv int f(t)dt/(x-t), T_gamma f(x) = pv int f(t)dt/(z(x)-z(t)), D = T_gamma-H. D has the kernel sum_{k>=1}(-is)^k/(x-t). By Calderon (Proc. Nat. Acad. Sci. 74 (1977)) ||D|| <= C eta_0 on L^2 if eta_0 is small; size and smoothness constants of the kernel are <= C eta_0. So by Calderon-Zygmund theory ||D||_{p->p} <= C eta_0 p, p >= 2, and the limits b_0 -+ pi i exist a.e. (Plemelj). Now b_0(z(x)) = T_gamma(z'1_{A'}) = H1_{A'}+T, T = H(i phi'1_{A'})+D(z'1_{A'}), so int|T|^k dx <= (C eta_0 k)^k|A'| for k = 2,3,..., and int_{A'}e^{10|T|}dx <= C|A'| for small eta_0 (k^k/k! <= e^k). By Stein-Weiss |{|H1_{A'}| > y}| = 2|A'|/sinh y, so int_{A'}e^{(3/4)|H1_{A'}|}dx <= C|A'|. Hoelder (exponents 6/5 and 6) gives (1).
*Proof of (2).* cosh(b_+-/2) = -+ i sinh(b_0/2), sinh(b_+-/2) = -+ i cosh(b_0/2), so Psi_+ = -Psi_-; g is in L^{5/4}(A) by (1). Let A_n in U cap gamma be finite unions of closed arcs decreasing to A, b_n, Psi_n, g_n the corresponding functions. e^{+-b_n/2} = prod((z-a)/(z-a'))^{+-1/2} has only inverse square root singularities, so Cauchy's formula gives, for a cycle Gam in U around A_1 and z inside Gam, z not in A_n:
 Psi_n(z) = (1/2 pi i)int_Gam Psi_n(w)dw/(w-z) + int_{A_n} g_n(w)dw/(z-w).
As n -> oo: b_n -> b off A; b_{n,0} -> b_0 in L^2(dx), so a.e. for a subsequence; the g_n1_{A_n} are bounded in L^{5/4} by (1) and H^1(A_n\A) -> 0; so g_n1_{A_n} -> g1_A in L^1. The formula holds for Psi, g, A, and its first term is holomorphic inside Gam. QED

**(b), choice of points and sets.** E meets a rectifiable curve in positive length; almost all of the curve lies on countably many C^1 graphs with small constants. So after a rotation (rotations map solutions to solutions) there are gamma as in Lemma A and a compact E_0 in E cap gamma, H^1(E_0) > 0. Let E_1 = {x in E_0 : H^1(E_0 cap B(x,r)) > 0 for all r > 0}; it has full measure in E_0. Choose distinct z_j in E_1; if J is infinite, let z_j -> z_oo in E_1, z_j not z_oo. So every z_j is isolated:
 r_j := min(1, inf_{i not j}|z_j-z_i|) > 0, G_j := |m_j|^{-1} sum_{i not j}|m_i|/|z_j-z_i| < oo, U_j := 2G_j+1.
Let k_0 > 0 be a small absolute constant, tau_j = k_0 2^{-j} min(1, eps/(1+sum|m_i|)). Choose s_j <= r_j/16 with U_j^2 s_j <= tau_j r_j^2 and with positive length of E_0 in the annulus {s_j/2 <= |w-z_j| <= 2s_j}; then a compact subset A_j of E_0 in this annulus with diam A_j <= k_0 s_j and 0 < l_j := H^1(A_j) <= tau_j s_j^2. Put
 b_j(z) = int_{A_j}dw/(z-w), Phi_j = cosh(b_j/2)+lam_j sinh(b_j/2), lam_j = 2u_j/b_j'(z_j), P = prod_c Phi_c, M(z) = sum_i mm_i/(z-z_i), mm_i = m_i(1+mu_i), F = MP.
As dw has almost constant direction on gamma and diam A_j <= k_0s_j: |b_j'(z_j)| = |int_{A_j}dw/(z_j-w)^2| >= l_j/(8s_j^2). So |lam_j| <= 16U_js_j^2/l_j if |u_j| <= U_j.

**The equations.** F must have at z_j the residue m_j and the constant term 0:
 (E1) mm_jP(z_j) = m_j, (E2) (P'/P)(z_j) + (1/mm_j) sum_{i not j} mm_i/(z_j-z_i) = 0.
Let X = {(mu,u) : |mu_j| <= 1/4, |u_j| <= U_j for all j}, compact and convex in a product of planes, and let R_j = (P'/P)(z_j)-u_j. Define S(mu,u) = (mu',u') by
 1+mu_j' = 1/P(z_j), u_j' = -(1/m_j)(1+mu_j)^{-1} sum_{i not j} m_i(1+mu_i)/(z_j-z_i) - R_j.
A fixed point solves (E1), (E2).
*Claim: on X, |P(z_j)-1| <= 1/5, |R_j| <= 1 and all products and sums converge uniformly.* Then |mu_j'| <= 1/4, |u_j'| <= (4/3)(5/4)G_j+1 <= U_j, S is continuous for the product topology and maps X into X; by Tychonoff's theorem S has a fixed point.
*Proof.* |b_c(z)| <= l_c/dist(z,A_c), |b_c'(z)| <= l_c/dist(z,A_c)^2.
(e1) If dist(z,A_c) >= s_c/2, then |b_c| <= 2l_c/s_c <= 1 and |Phi_c(z)-1| <= |b_c|^2+|lam_c||b_c| <= 4tau_c+32U_cs_c <= 36tau_c. This holds at z = z_j for all c, because |z_j-z_c| >= r_c >= 16s_c for j not c. So |P(z_j)-1| <= exp(36k_0)-1 <= 1/5.
(e2) c not j: dist(z_j,A_c) >= r_c/2, so |Phi_c'(z_j)| <= (1/2)(4l_c/r_c^2)(1+2|lam_c|) <= 2l_c/r_c^2+64U_cs_c^2/r_c^2 <= 66tau_c, and |Phi_c(z_j)| >= 1/2; the sum over c is <= 132k_0.
(e3) c = j: Phi_j'(z_j) = (1/2)b_j'sinh(b_j/2)+u_jcosh(b_j/2); the first term is <= (1/2)(4l_j/s_j^2)(2l_j/s_j) <= 4tau_j, and |u_j||cosh(b_j/2)/Phi_j-1| <= 2U_j|lam_j sinh(b_j/2)| <= 64U_j^2s_j <= 64tau_j. So |R_j| <= 1 for small k_0. QED

**(b), end of the proof.** Fix the fixed point (mu,u), so all mm_j, lam_j. On A_j: F = F^{(j)}Phi_j, F^{(j)} = M prod_{c not j}Phi_c holomorphic near A_j. For N >= 1 let F_N = M_NP_N be the function with only the indices <= N (same mm_i, lam_i), F_N^{(j)} likewise.
*Bounds.* For z in A_j and c not j: dist(z,A_c) >= (3/4)|z_j-z_c| >= s_c/2, so by (e1) all partial products prod_{c not j}Phi_c are <= 2 in modulus. Also |M_N(z)| <= (5/4)(2|m_j|/s_j+2|m_j|G_j) <= 5|m_j|/s_j, as G_js_j <= 1. So |F_N^{(j)}|, |F^{(j)}| <= 10|m_j|/s_j on A_j, and F_N^{(j)} -> F^{(j)} uniformly on A_j. By Lemma A(1), int_{A_j}|Phi_{j,+}||dw| <= (1+|lam_j|)C l_j <= C(l_j+U_js_j^2).
*Representation for finite N.* Let beta_j^N = (i/pi)F_{N,+}dw|_{A_j} (j <= N), nu_N = sum_{j<=N}(mm_jP_N(z_j)delta_{z_j}+beta_j^N). By Lemma A(2), and since F_N has a simple pole at z_j with the residue mm_jP_N(z_j), the function F_N-Cc nu_N is entire; it tends to 0 at oo; so F_N = Cc nu_N.
*N -> oo.* mm_jP_N(z_j) -> m_j by (E1), with modulus <= 2|m_j|. ||beta_j^N|| <= (10|m_j|/(pi s_j))C(l_j+U_js_j^2) <= C|m_j|tau_j, and beta_j^N -> beta_j := (i/pi)F_+dw|_{A_j} in total variation. By dominated convergence nu_N -> nu := sum_j m_jdelta_{z_j}+beta, beta = sum beta_j, in total variation, and ||beta|| <= C sum|m_j|tau_j <= C k_0 eps < eps. So Cc nu_N -> Cc nu in L^1_loc, while F_N -> F locally uniformly off the closed null set {z_oo} u U_j({z_j} u A_j). Hence F = Cc nu a.e., and off this set everywhere.
*nu is a solution.* At z_j: the rest nu-m_jdelta_{z_j} lives at a positive distance from z_j, so C(nu)(z_j) = Cc(nu-m_jdelta_{z_j})(z_j) = constant term of F at z_j = mm_jP'(z_j)+P(z_j)sum_{i not j}mm_i/(z_j-z_i) = 0 by (E2). On A_j: nu-beta_j lives at a positive distance from A_j (r_j <= |z_j-z_oo|), so by Plemelj's formula for beta_j C(nu)(x) exists for a.e. x in A_j and is (F_+(x)+F_-(x))/2 = F^{(j)}(x)(Phi_{j,+}(x)+Phi_{j,-}(x))/2 = 0. beta has no atoms and is carried by U A_j, a subset of E. QED
**Theorem 4: PROVED (level 1)**, from (i), Calderon's theorem for small constants and Theorem 3(b) (|J| = 2, trivial part). One can even take z_j -> one point of E.

# Proof of Theorem 5
(As a solution is by definition not 0, the claim reads: "there is no solution on E with exactly the masses mm iff ...".)
*If.* Let E be purely unrectifiable and nu a solution on E with exactly the masses of the family. By 4(c) nu = sum m_kdelta_{z_k}, z_k in E distinct. If the family is empty, nu = 0. Otherwise C(nu)(z_j) = 0 for all j, which was excluded.
*Only if.* If E is not purely unrectifiable: for the empty family (iii) gives a solution without atoms on E; for a non-empty family 4(b) gives a solution on E with exactly these atoms. If E is purely unrectifiable, the family is not empty and there are distinct z_j in E with C(sum m_kdelta_{z_k})(z_j) = 0 for all j, then sum m_kdelta_{z_k} is a solution, not 0. QED
**Theorem 5: PROVED (level 1).**

# Self-check
- *Numerics for 4(b)*: atoms 0, 1, 2.3 with masses 1, -0.7+0.4i, 2 (sigma is not 0), every A_j two intervals of total length 1.5l at distance s from z_j; the map S iterated. (s,l) = (1e-2,1e-4), (1e-3,1e-5), (1e-4,1e-6): ||beta|| = 0.023, 0.018, 0.018 (the bound is C sum|m_j|(l_j/s_j+U_js_j)); |C(nu)(z_j)| computed directly from the masses and the density: 1e-9, 2e-8, 6e-6 (rounding grows with 1/s); |F-Cc nu| at test points <= 1e-9.
- *Simulation for 3(a)*: m_j = 2^{-j} (all positive), 22 steps with 12000 digits: after the corrections of atom 1 at the steps 4, 8, 16 the values |C_r nu(w_1)| are 1.2e-2, 6.7e-4, 4.2e-6, below 2^{-n} as proved.
- *3(c)*: z_i = 1/(a_i-d), z_4 = 0 checked for four values of d (error 1e-14).
- *Points where an error was most likely.* (1) In 1(a) "if", T_r could be small at some scales: excluded in Step 3; the drift of the constant C_r nu(x) for T_r -> 0 is slow, so the sign of C nu cannot change infinitely often. (2) In Theorem 2 the correcting arcs have the variation (|m_j||m_j-m_j''|)^{1/2}, not |m_j-m_j''|; so nu'' must be chosen with ||nu||e' <= eps^2. (3) In 4(b) no summability of m_i/(z_j-z_i) uniform in j is needed, because s_j is chosen after all points. (4) In 3(a) a correction must not disturb the corrections of other atoms: ensured by the factor 2^{-n} and by |xi| < 2^{-n} times all earlier distances.
- *Quoted*: (i)-(iv) of the input; items (1), (2) of the sheet for arbitrary complex measures; Calderon 1977 (small Lipschitz constant); Calderon-Zygmund theory; Stein-Weiss formula for |{|H1_A| > y}|; Plemelj-Privalov formulas on Lipschitz graphs; covering of rectifiable curves by C^1 graphs; Tychonoff's fixed point theorem.

Finished: 23:50 PT, December 29, 2026.
