Curated by Paata Ivanisvili

# N130, target one-sided-distribution-5, second text: blind reconstruction (F, H, D, E, G, I)

Sources used: EX/blind_inputs/n130_5b_blind_statements.md (md5 e04eff4cf93b1e6aeb624bd96fc74433), my own first report EX/n130_5_blind_reconstruction.md (cited as [BR1]) and, for D, E, G, I, the statements of the allowed tools (list in section 10).
Started 08:52, finished 09:08 Pacific time, 30 December 2026.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Proposition F | **PROVED** (sections 1-4, no tool of the project; even S(T,S;0.43M)) | 1 |
| Theorem H | **PROVED** (sections 1-3, 5, no tool of the project; norms <= e^{-0.44M}) | 1 |
| Theorem D | **PROVED** (section 6; from F and the allowed Propositions 7, 8 and Lemma 9 as black boxes) | 1 |
| Theorem E | **PROVED** (section 7; from D; the end of the argument is written out) | 1 |
| Corollary G | **PROVED** (section 8; from E; eps(K) = min(1/4, c_E/(8K^3))) | 1 |
| Theorem I | **PROVED** (section 9; from H and the allowed Theorem 1 as a black box) | 1 |

No hint was asked or received.

## Plan for F and H

As in [BR1]: Psi = |V f|^2 averaged with k_lambda in both variables. New: pieces longer than delta M/r are allowed, but in each dyadic block they have total length <= delta M/D_0.
1. At the scale L >= D_0 call x "L-good" if all pieces that meet a window of width w (about M/lambda, much smaller than D_0) around x have length <= 2 delta M/L. An interval of length L contains fewer than L/D_0 pieces
   longer than 2 delta M/L; so the L-bad points have a small proportion in every interval of length L (this is the role of D_0), and at the scale L = D_0 there are no bad points.
2. For L-good x, Psi(x,.) is close to a polynomial of degree theta M on every interval of length const L; the same in the other variable. With Remez' inequality one gets for every box B = I x I' of side L a polynomial P_B close to Psi
   on (good x) x I' and I x (good xi).
3. Chains of boxes B = B_0, B_1, B_2, ... with sides L, 2L, 4L, ...; P_{B_i}-P_{B_{i+1}} is small with an error that is NOT accumulated, because both polynomials are compared with Psi itself. At the top the polynomial is 0.
4. The number of scales (<= log_2 X <= e^{M/10}) enters once as a factor in F; in H the box I' is fixed near the corner and the sum over the scales converges geometrically, so no X is needed.

(Details below.)

## 1. Constants and tools for F and H

Notation as in [BR1]: 1_Y(D) Fourier multiplier; f* = conj(f^), (f*)^ = conj(f); g(t) = 2^{1/4}e^{-pi t^2}; V f(x,xi) = int f(t)g(t-x)e^{-2 pi i t xi}dt, an isometry L^2(R) -> L^2(R^2), V*V = I, |Vf(x,xi)| = |Vf*(xi,x)|;
and [BR1, Lemma 2(b)]: *if a in L^2(R^2) lives on {x in X} (resp. {xi in X}) and dist(X,Y) >= d, then ||1_Y V*a|| (resp. ||1_Y(D)V*a||) <= e^{-pi d^2}||a||.*
FH(M,lambda,R_*) for (f,E,Sigma) is the same as FH(M,lambda,R_*) for (f*,Sigma,E). Statement S(T,S;m) for f is S(S,T;m) for f* (the two inequalities are interchanged; P_{<S} = 1_{(-inf,S)}(D)).

**Constants, in this order:** A = 4; theta = 1/1000; delta = theta e^{-2/theta}/(8 pi e A) (absolute); C_1 = 2000 (absolute; any larger value is allowed too); M_0 = M_0(eps) last. N := floor(theta M).
n := ceil(M); k(x) = c_n (sin(pi x/2n)/(pi x/2n))^{2n}, int k = 1, k_lambda(x) = lambda k(lambda x). From [BR1, 7.1]: k >= 0, k_lambda^ = 0 outside [-lambda/2,lambda/2], int_{|x|>=r} k_lambda <= 12e^{-2.28M} if lambda r >= 2n.
w := M^{1/2}+2n/lambda <= 5M/lambda <= (5/C_1)D_0 (window width).  For an interval I with centre c_I and length L put I^* := [c_I-AL,c_I+AL].

**Lemma 1.1.** Let |I| = L, G in I measurable, |G| >= 3L/4, p in P_N (polynomials of degree <= N). Then sup_{I^*}|p| <= 3L^{-1}(44A)^N ||p||_{L^1(G)}, so ||p||_{L^1(I^*)} <= 6A(44A)^N||p||_{L^1(G)}.
There is a linear Pi_G: L^1(G) -> P_N with Pi_G p = p (p in P_N) and ||Pi_G u||_{L^1(G)} <= 9*121^N ||u||_{L^1(G)}.
Proof. Let s = ||p||_{L^1(G)}, G_2 = {x in G: |p| <= 2s/|G|}; |G_2| >= |G|/2 >= 3L/8. Remez: sup_I|p| <= T_N(2L/|G_2|-1) 2s/|G| <= (4L/|G_2|)^N 8s/(3L) <= 3L^{-1}11^N s. Chebyshev: sup_{I^*}|p| <= T_N(2A) sup_I|p| <= (4A)^N sup_I|p|.
Pi_G = orthogonal projection of L^2(G) onto P_N, kernel sum l_m(x)conj(l_m(y)); for x in I, sum|l_m(x)|^2 = max{|p(x)|^2: ||p||_{L^2(G)} = 1} <= (3L^{-1}11^N|G|^{1/2})^2 <= 9L^{-1}121^N; so the kernel is <= 9L^{-1}121^N and the L^1 norm is <= 9*121^N. QED

**Lemma 1.2 (local Taylor polynomials).** Let L > 0, h in L^1(R) continuous, h^ = 0 outside [-b,b], b <= 2 delta M/L, M >= M_0, c real. Let p be the Taylor polynomial of degree N of h at c. Then
  int_{|xi-c|<=AL} |h-p| d xi <= e^{-1.9M} int |h(eta)| min(1, L^2/(eta-c)^2) d eta.
Proof. Fix Phi_0 with Phi_0^ in C_c^infinity, = 1 on [-1,1], = 0 outside [-2,2]. Integrating by parts, |Phi_0^{(m)}(s)| <= C_0(m+1)^2(4 pi)^m/(1+s^2) with an absolute C_0. Let b' = max(b,1/L), Phi(s) = b'Phi_0(b's). Then h = h*Phi, so
|h^{(N+1)}(t)| <= C_0(N+2)^2(4 pi b')^{N+1} int |h(eta)| b'/(1+b'^2(t-eta)^2) d eta. Now int_{|t-c|<=AL} b'/(1+b'^2(t-eta)^2) dt is <= pi, and for |eta-c| >= 2AL it is <= 2AL*4/(b'(eta-c)^2) <= 8AL^2/(eta-c)^2 (b' >= 1/L);
so it is <= 16A^2 min(1,L^2/(eta-c)^2) for all eta. With int_{|xi-c|<=AL}|h-p| <= (AL)^{N+1}/(N+1)! int_{|t-c|<=AL}|h^{(N+1)}| the left side is at most
(4 pi A L b')^{N+1}/(N+1)! * 16A^2C_0(N+2)^2 * int|h| min(1,...). As Lb' <= max(2 delta M,1) and N+1 > theta M: (4 pi ALb')^{N+1}/(N+1)! <= (4 pi e A max(2 delta M,1)/(theta M))^{N+1} <= e^{-2(N+1)/theta} <= e^{-2M}
(choice of delta; M >= 4 pi e A e^{2/theta}/theta). Finally 16A^2C_0(N+2)^2e^{-2M} <= e^{-1.9M}. QED

**Lemma 1.3 (off-diagonal decay).** Let chi = 1_{(-inf,tau]}*psi, psi a bounded probability density with compact support. Let Y_0,Y_1 in R be measurable with |xi-eta| >= d > 0 for xi in Y_0, eta in Y_1, and let u^ = 0 a.e. outside Y_1. Then
||1_{Y_0}(D)(chi u)|| <= ||u|| int_{|s|>=d} |psi^(s)|/(2 pi|s|) ds. The same holds for chi(D) with x and xi interchanged (use f*).
Proof. As [BR1, Lemma 1(c)]: chi_eps(x) = e^{eps(x-x_1)}chi(x), x_1 = sup supp chi; chi_eps^(xi) = (2 pi i xi-eps)^{-1} int psi(x-tau)e^{eps(x-x_1)-2 pi i x xi}dx up to a sign, bounded by 1/(2 pi|xi|), and it tends to a function of modulus |psi^(xi)|/(2 pi|xi|); let eps -> 0 in
(chi_eps u)^(xi) = int_{Y_1} chi_eps^(xi-eta)u^(eta)d eta (dominated convergence, |xi-eta| >= d) and use Young's inequality. QED

## 2. The averaged density, the grid, good points

Assume FH(M,lambda,R_*), M >= M_0. S = |Vf|^2, Psi = S*(k_lambda tensor k_lambda); so Psi >= 0, int int Psi <= 1.
*Exact localisation.* f_0 := f 1_{E cup [-R_*/4,inf)}; f-f_0 = f1_{(-inf,-R_*/4)\E}, so ||f-f_0|| <= e^{-M}. g_1 := g1_{[-M^{1/2},M^{1/2}]}, u_z(t) := f_0(t)g_1(t-z), G_z := |u_z^|^2 * k_lambda,
  Psi_2(x,.) := int_{|x'|<=2n/lambda} k_lambda(x')G_{x-x'} dx'.
As in [BR1, Prop. 1, Steps 1-3] (error 4e^{-M} from f_0,g_1 and 12e^{-2.28M} from |x'| > 2n/lambda):
  (2.1) int int_{R^2} |Psi-Psi_2| <= 5e^{-M},  int int Psi_2 <= 1.
  (2.2) If x <= -R_*/2 and all pieces J_n that meet [x-w,x+w] have length <= l, then the spectrum of Psi_2(x,.) lies in [-l,l].
Proof of (2.2): for |x'| <= 2n/lambda, z = x-x', u_z lives on [x-w,x+w], which is contained in (-inf,-R_*/4) (w <= R_*/100), hence on E. int G_z(xi)e^{2 pi i y xi}d xi = k_lambda^(-y) int u_z(t+y)conj(u_z(t))dt vanishes for |y| > lambda/2; if |y| <= lambda/2 and
the integrand is not 0, then t,t+y lie in pieces at a distance <= lambda/2, hence in one piece J_n, which meets [x-w,x+w]; so |y| <= l.
The same for f*: there is Psi_2'(x,xi) with (2.1) and: if xi <= -R_*/2 and all pieces J'_n of Sigma that meet [xi-w,xi+w] have length <= l, then the spectrum of Psi_2'(.,xi) lies in [-l,l].

**Grid.** i_* := min{i >= 0: 2^{-i}R_* <= D_0}, L_0 := 2^{-i_*}R_*, L_i := 2^iL_0. So D_0/2 < L_0 <= D_0 and L_{i_*} = R_*. D_i := the set of the intervals [-(m+1)L_i,-mL_i], m >= 1, contained in (-inf,-R_*]. For I in D_i: |x| >= max(R_*,L_i) on I.
*Successor* I -> I~ in D_{i+1}: the element of D_{i+1} that contains I, if there is one; otherwise I~ := [-4L_i,-2L_i]. The second case occurs only for I = [-2L_i,-L_i], i >= i_* (if i < i_*, then -R_* is a multiple of L_{i+1}; if i >= i_*, m >= 2, the dyadic parent
has the index floor(m/2) >= 1). Always: I cup I~ in I^*, I^* in (I~)^*, I in (I~)^* (|c_I-c_{I~}| <= 3L_i/2, A = 4). The j-th successor is called I_j.
  (2.3) For I'' in D_j the number of I in D_0 with I_j = I'' is <= 2*2^j.
Proof: if I'' is not [-2L_j,-L_j] or j <= i_*, only dyadic descendants occur: 2^j. For I'' = [-2L_j,-L_j], j > i_*, the predecessors in D_{j-1} are the two halves of I'' and [-2L_{j-1},-L_{j-1}]; so the number is <= 2^j+2^{j-1}+...+1.

**Good points.** For I in D_i let G_I = {x in I: all pieces of E that meet [x-w,x+w] have length <= 2 delta M/L_i}, G'_I the same for Sigma.
  (2.4) |I\G_I| <= L_i/4, |I\G'_I| <= L_i/4; and G_I = G'_I = I for I in D_0.
Proof. Let I = [-(m+1)L,-mL], L = L_i, r = mL-w. w <= (5/C_1)D_0 <= (10/C_1)L <= L/100; so r >= 0.99 max(R_*,L) and I+[-w,w] is contained in [-4r,-r]. A piece that meets I+[-w,w] and is longer than 2 delta M/L (>= delta M/r) is counted in condition 3 of FH for r or for 2r.
So these pieces have total length <= 2 delta M/D_0, and their number is < L/D_0 if there is one. For L = L_0 <= D_0 there is none. For i >= 1, I\G_I is covered by the sets J_n+[-w,w] of these pieces: |I\G_I| <= 2 delta M/D_0+2wL/D_0 <= 1+(10/C_1)L <= L/4.

**One-variable polynomials and errors.** Let B = I x I', I,I' in D_i, L = L_i. For x in G_I let p_B(x,.) be the polynomial of Lemma 1.2 for h = Psi_2(x,.), c = c_{I'} (allowed by (2.2)); for xi in G'_{I'} let q_B(.,xi) be the polynomial for h = Psi_2'(.,xi), c = c_I. Put
  e(B) := int_{G_I} int_{I'^*} |Psi-p_B| d xi dx + int_{G'_{I'}} int_{I^*} |Psi-q_B| dx d xi.
  (2.5) sum_{B in D_i x D_i} e(B) <= eps_1 := 100e^{-M}  for every i >= 0.
Proof. The first summand is <= int_I int_{I'^*}|Psi-Psi_2| + e^{-1.9M} int_I int Psi_2(x,eta) min(1,L^2/(eta-c_{I'})^2) d eta dx. The intervals I tile, a point eta lies in at most 9 of the I'^*, and sum_{I'} min(1,L^2/(eta-c_{I'})^2) <= 6.
So the sum of the first summands is <= 45e^{-M}+6e^{-1.9M} <= 50e^{-M}. The second summands: the same.

## 3. One polynomial for each box; chains of boxes

Kappa_1 := 1300A(44A)^N 121^{2N}, Kappa_2 := 5(44A)^{2N}Kappa_1. As N <= M/1000 and 3 log 176+4 log 11 < 25.2: Kappa_2 <= 6500A e^{0.0252M}.
For B = I x I' in D_i x D_i put P_B := Pi_{G_I}^x Pi_{G'_{I'}}^xi (Psi restricted to G_I x G'_{I'}), a polynomial of degree <= N in each variable.

  (3.1) ||Psi-P_B||_{L^1(G_I x G'_{I'})} <= 100*121^{2N} e(B).
  (3.2) int_{G_I} int_{I'^*}|Psi-P_B| + int_{G'_{I'}} int_{I^*}|Psi-P_B| <= Kappa_1 e(B).
Proof. Let u = 121^N. Pi^xi p_B = p_B, so ||Psi-Pi^xi Psi|| <= (1+9u)||Psi-p_B||, and ||Psi-Pi^x Psi|| <= (1+9u)||Psi-q_B|| in L^1(G_I x G'_{I'}). Hence ||Psi-P_B|| <= ||Psi-Pi^x Psi||+||Pi^x(Psi-Pi^xi Psi)|| <= (1+9u)^2 e(B) <= 100u^2e(B).
For x in G_I, p_B(x,.)-P_B(x,.) in P_N; Lemma 1.1 on I' gives int_{G_I}int_{I'^*}|p_B-P_B| <= 6A(44A)^N int int_{G_I x G'_{I'}}|p_B-P_B| <= 6A(44A)^N(1+100u^2)e(B). Add int_{G_I}int_{I'^*}|Psi-p_B| <= e(B). The second term: the same with q_B.

**Chains.** For B = I x I' let B~ = I~ x I'~ and B_j = I_j x I'_j (B_0 = B).
  (3.3) |P_B-P_{B~}| <= Kappa_2 L_i^{-2}(e(B)+e(B~)) on I^* x I'^*.
Proof. On G_{I~} x G'_{I'} both polynomials are close to Psi: I' is contained in (I'~)^*, so (3.2), first term, for B~ gives ||Psi-P_{B~}|| <= Kappa_1e(B~); I~ is contained in I^*, so (3.2), second term, for B gives ||Psi-P_B|| <= Kappa_1e(B). Hence
||P_B-P_{B~}||_{L^1(G_{I~} x G'_{I'})} <= Kappa_1(e(B)+e(B~)). Lemma 1.1 in x (interval I~, length 2L_i) and in xi (interval I', length L_i): on (I~)^* x I'^*, |P_B-P_{B~}| <= (3/2L_i)(3/L_i)(44A)^{2N}Kappa_1(e(B)+e(B~)). And I^* is in (I~)^*. QED
  (3.4) |P_B| <= Kappa_2 sum_{j>=0} L_{i+j}^{-2}(e(B_j)+e(B_{j+1})) on I^* x I'^*.
Proof. By (3.1), ||P_{B_j}||_{L^1(G x G')} <= int int Psi+100*121^{2N}eps_1, independent of j; by Lemma 1.1 twice sup_{I_j^* x I'_j^*}|P_{B_j}| <= const*L_{i+j}^{-2} -> 0 (M fixed). As I^* x I'^* lies in I_j^* x I'_j^*, P_B = sum_j(P_{B_j}-P_{B_{j+1}}) there. QED
The errors are not accumulated along the chain: each difference is measured against Psi.

## 4. Proof of Proposition F

If X < R_*: then E cap (-inf,T) and Sigma cap (-inf,S) are empty, ||f1_{(-inf,T)}|| <= e^{-M}, ||P_{<S}f|| <= e^{-M}, and S(T,S;M) is trivial. Let X >= R_*.

*Top scales.* i_X := min{i: L_i >= 2X}; i_X > i_*, i_X <= log_2 X+2 (L_0 >= 1). For i >= i_X and I in D_i: x+w <= -L_i+L_i/100 < -X for x in I, so f_0 = 0 on [x-w,x+w] and Psi_2(x,.) = 0. So for B in D_i x D_i we may take p_B = q_B = P_B = 0: (2.5) and (3.2) remain true,
hence also (3.3) for all i < i_X, and (3.4) becomes a finite sum over 0 <= j < i_X-i.

*Summation.* D_0 x D_0 tiles {x <= -R_*, xi <= -R_*}, and G_I = I for I in D_0. By (3.2), (3.4), (2.3) (at most 4*4^j boxes B in D_0 x D_0 have a given B_j) and (2.5)
  int int_{x<=-R_*, xi<=-R_*} Psi <= sum_{B in D_0 x D_0} (Kappa_1e(B)+L_0^2 sup_B|P_B|) <= Kappa_1eps_1+Kappa_2 sum_{j<i_X} 4^{-j}(4*4^j+4*4^{j+1})eps_1 = (Kappa_1+20 i_X Kappa_2)eps_1
  <= 6500A e^{0.0252M}(1+20(e^{M/10}+2))*100e^{-M} <= e^{-0.87M}.                                          (4.1)
Since k_lambda has mass >= 1-12e^{-2.28M} on [-R_*,R_*], as in [BR1, Prop. 3]:
  int int_Q |Vf|^2 <= 2e^{-0.87M},   Q := {x <= -2R_*, xi <= -2R_*}.                                       (4.2)

*Sharp cut-offs.* Let T,S <= -7R_* as in F. T is not in the interior of a piece, so there is [u,v] containing T, v-u >= lambda, v <= -R_*/4, with (u,v) cap E empty: a gap next to T, or the gap that contains T (gaps between pieces have length >= lambda; if the next
piece on the right does not exist, take v = -R_*/4 and v-T >= 6R_*; if none exists on the left, u = -inf). Choose [s,s+lambda] in [u,v] cap [T-lambda,T+lambda] and chi := 1_{(-inf,s+lambda/2]}*psi, psi := ((n/lambda)1_{[-lambda/2n,lambda/2n]})^{*n}:
0 <= chi <= 1, chi = 1 on (-inf,s], chi = 0 on [s+lambda,inf), |psi^(y)| = |sin(pi lambda y/n)/(pi lambda y/n)|^n <= (n/(pi lambda|y|))^n. As |1_{(-inf,T)}-chi| <= 1_{[u,v]}, ||f1_{(-inf,T)}-chi f|| <= e^{-M}.
Write f = V*Vf = f_1+h_1+h_2 with the parts of Vf on Q, on {x > -2R_*}, on {x <= -2R_*, xi > -2R_*}.
* ||f_1|| <= sqrt2 e^{-0.435M}. * chi lives on (-inf,-6R_*], so ||chi h_1|| <= e^{-16 pi R_*^2}.
* h_2 = h'+h'', (h'')^ = 1_{(-inf,-3R_*)}h_2^, ||h''|| <= e^{-pi R_*^2}; by Lemma 1.3 with Y_0 = (-inf,S), Y_1 = [-3R_*,inf), d = R_*:
  ||P_{<S}(chi h')|| <= int_{|y|>=R_*} (n/(pi lambda|y|))^n dy/(2 pi|y|) = (1/(pi n))(n/(pi lambda R_*))^n <= (2/(pi C_1))^n <= e^{-2M}   (lambda R_* >= C_1M >= C_1n/2).
So ||P_{<S}(f1_{(-inf,T)})|| <= e^{-M}+sqrt2 e^{-0.435M}+e^{-16 pi R_*^2}+e^{-pi R_*^2}+e^{-2M} <= 2e^{-0.435M} <= e^{-M/10}.
The second inequality of S(T,S;m) is the first one for (f*,Sigma,E;S,T). **Proposition F is proved**, even S(T,S;0.43M).

## 5. Proof of Theorem H

Now R = R_* = D_0; so i_* = 0, L_0 = R, L_i = 2^iR, D_i = {[-(m+1)L_i,-mL_i]: m >= 1}, and nothing is assumed about X. Let I'_0 = [-2R,-R], I'_j = [-2L_j,-L_j] (its successors), I'_0^* = [-5.5R,2.5R].
All points of the intervals in D_0 are good. By (3.2) and (3.4) for B = I x I'_0, I in D_0 (|I'_0^*| = 8R), then (2.3) (at most 2*2^j intervals I in D_0 have a given I_j) and (2.5):
  int_{x<=-R} int_{I'_0^*} Psi <= sum_{I in D_0} (Kappa_1e(I x I'_0) + 8R^2 sup_{I^* x I'_0^*}|P_B|) <= Kappa_1eps_1 + 8Kappa_2 sum_{j>=0} 4^{-j}(2*2^j+2*2^{j+1})eps_1 = Kappa_1eps_1+96Kappa_2eps_1 <= e^{-0.9M}.
(Because I'_0 is fixed, only 2^j and not 4^j boxes flow into one box: the series converges and the number of scales does not appear.) k_lambda has mass >= 1-12e^{-2.28M} on [-R/4,R/4]; so, with the symmetry f -> f*,
  (5.1) int int_{x<=-5R/4, |xi|<=2R} |Vf|^2 <= 2e^{-0.9M},   int int_{xi<=-5R/4, |x|<=2R} |Vf|^2 <= 2e^{-0.9M}.

*Decay of the cut-off.* phi(x) = R^{-1}phi_1(x/R), phi_1 fixed; Gevrey class 1/(1-eps/2) gives |phi_1^(s)| <= C exp(-c|s|^{1-eps/2}). As R >= C_1M^{1+eps}/lambda >= M, for d >= R/10
  int_{|s|>=d} |phi^(s)|ds/(2 pi|s|) <= C int_{R^2/10}^inf exp(-c v^{1-eps/2})dv <= e^{-2M}  for M >= M_0(eps), because (R^2/10)^{1-eps/2} >= (M^2/10)^{7/8}.
So Lemma 1.3 applies to a (tau = -3R/2, psi = phi) with the bound e^{-2M} for all distances d >= R/10. Recall: a = 1 on (-inf,-1.508R], a = 0 on [-1.492R,inf), 0 <= a <= 1.

(5.2) || 1_{(-1.51R,0)}(D)(af) || <= 2e^{-0.45M}.
Proof. f = f_1+h_1+h_2 with the parts of Vf on {x <= -5R/4, |xi| <= 2R}, {x > -5R/4}, {x <= -5R/4, |xi| > 2R}. ||f_1|| <= sqrt2 e^{-0.45M}. ||a h_1|| <= e^{-pi(R/5)^2} (supp a has distance >= 0.24R from (-5R/4,inf)).
h_2 = h'+h'', (h'')^ = 1_{|xi|<7R/4}h_2^, ||h''|| <= e^{-pi R^2/16}; h'^ lives on {|xi| >= 1.75R}, at distance 0.24R from (-1.51R,0): Lemma 1.3 gives e^{-2M}. Sum <= 2e^{-0.45M}.

(5.3) || 1_{(-7R/4,0)}(x) a(D)[(1-a)f] || <= 2e^{-0.45M}.
Proof. T_b := 1_{(-7R/4,0)}a(D)(1-a), a contraction. f = f_1+h_1+h_2 with the parts of Vf on {xi <= -5R/4, |x| <= 2R}, {xi > -5R/4}, {xi <= -5R/4, |x| > 2R}. ||T_bf_1|| <= sqrt2 e^{-0.45M}.
h_1 = h'+h'', (h'')^ = 1_{(-inf,-11R/8)}h_1^, ||h''|| <= e^{-pi R^2/64}; h'^ lives on [-1.375R,inf), so a(D)h' = 0 and a(D)[(1-a)h'] = -a(D)1_{(-inf,-1.49R)}(D)(ah'), of norm <= e^{-2M} by Lemma 1.3 (distance 0.115R).
h_2 = h'+h'', h'' = 1_{|x|<15R/8}h_2, ||h''|| <= e^{-pi R^2/64}; (1-a)h' = 1_{[15R/8,inf)}h', because 1-a = 0 for x <= -1.508R and = 1 for x > 0; by Lemma 1.3 (x-form, distance 15R/8) ||1_{(-7R/4,0)}a(D)(1_{[15R/8,inf)}h')|| <= e^{-2M}.
(5.4) || 1_{(-inf,-7R/4]}(x) a(D)[(1-a)f] || <= e^{-2M}: (1-a)f lives on [-1.508R,inf), distance 0.24R, Lemma 1.3 (x-form).

*Conclusion.* ||F|| <= 1 is clear. f-F = af+a(D)f-a(D)(af) and a = 0 on [-R,inf) give the bound for ||f-F||.
*Frequency side:* F^ = (1-a(xi))(f^-(af)^) is 0 for xi <= -1.508R; on (-1.51R,0)\Sigma it is <= |f^|+|(af)^|. So its norm on R_-\(Sigma cap (-2R,0)) is <= e^{-M}+2e^{-0.45M}.
*Space side:* F = (1-a)f-a(D)[(1-a)f]. (1-a)f is 0 for x <= -1.508R and <= |f| on (-1.508R,0)\E: norm <= e^{-M}. The second term has norm <= 2e^{-0.45M}+e^{-2M} on R_- by (5.3),(5.4).
Both norms are <= 3e^{-0.45M} <= e^{-M/20}. **Theorem H is proved** (with e^{-0.44M}).

## 6. Theorem D

**Tools (statements only, from targets/one-sided-distribution-4B/constructor_B.md; the proofs were not read).** Setting: ||f|| <= 1, |E| <= a, |Sigma| <= b, both integrals <= e^{-2M}. c_d = 1/100, c_e = 1/10, c_0 = 2^{-16}, m_0 absolute.
U(E) = set of all x that lie in an open interval I with |E cap I| > c_d|I|.
* *Prop. 7.* -inf <= T' < T < 0, -inf <= S' < S < 0, T not in U(E), S not in U(Sigma), m_0 <= m <= M, |E cap (T',T)| |Sigma cap (S',S)| <= c_0; then S(T',S;m) and S(T,S';m) imply S(T,S;m/3).
* *Prop. 8.* (a) J = (alpha,beta) a component of U(E), beta < 0, |J| <= c_e|beta|, S not in U(Sigma), S finite, m_0 <= m <= M, m >= 3*10^4 b|J|; then S(alpha,S;m) implies S(beta,S;m/3). (b) The same with (T,E,a) and (S,Sigma,b) interchanged.
* *Lemma 9.* |E| <= a, alpha_0 > 0, A_0 >= 2000a: there are N <= 2a/alpha_0+1 and T_0 > ... > T_{N-1} > T_N = -inf, T_0 in [-A_0-200a,-A_0], T_i not in U(E) for i < N, and each gap (T_{i+1},T_i) is of type (A): |E cap (T_{i+1},T_i)| <= alpha_0, or of
  type (B): T_{i+1} finite, the gap is a component of U(E) of length <= min(200a,c_e|T_i|).

**Three remarks on U(E)** (E as in D; the same for Sigma).
(U1) If x < -R_*/4 is not in U(E), then x is not in the interior of a piece J_n (there E has density 1 near x).
(U2) A compact interval contained in U(E) has length <= 200a: cover it by finitely many intervals I with |E cap I| > |I|/100 such that no point lies in more than two of them; its length is <= sum|I| <= 100 sum|E cap I| <= 200a.
(U3) Let E_1 := E cap (-9R_*,0). For x in [-8R_*,0): x in U(E) iff x in U(E_1). (If x in I, |E cap I| > |I|/100, then |I| < 100a <= R_*/20, so I lies in (-9R_*,inf) and E cap I = E_1 cap I.)

**Chains.** A chain for (E,alpha) is t_0 > t_1 > ... > t_l (< 0; t_l = -inf allowed), finite t_i not in U(E), each gap of type (A) with alpha or of type (B). A point t not in U(E) can be inserted into a chain between t_l and t_0: it lies in a gap of type (A), and both new
gaps are of type (A).
* *Full chain:* Lemma 9 gives a chain for (E,alpha) from [-A_0-200a,-A_0] to -inf with at most 2a/alpha+1 gaps. (If a = 0: -A_0 and -inf.)
* *Short chain:* there is a chain for (E,alpha) from [-A_0-200a,-A_0] to a point of [-8R_*,-7R_*] with at most 2a_1/alpha+1 gaps.
  Proof: Lemma 9 for E_1 (|E_1| = a_1) gives T_0 > ... > T_N = -inf (if a_1 = 0, take N = 1, T_0 = -A_0; then U(E_1) is empty and the gap is of type (A)); T_0 >= -1.1R_*. Let i be the last index with T_i > -7R_*. If T_{i+1} >= -8R_*, stop at T_{i+1}. Otherwise the gap (T_{i+1},T_i) is longer than R_* > 200a_1, so of type (A); by (U2) there is
  t in [-8R_*,-7R_*] not in U(E) (R_* >= 2000(a+b)); replace T_{i+1} by t and stop. By (U3) all this is a chain for E.

**Lemma 6.1 (induction over corners).** Let t_0 > ... > t_l be a chain for (E,alpha), s_0 > ... > s_r a chain for (Sigma,beta), alpha beta <= c_0, 0 < m_* <= M, 3^{-(l+r)}m_* >= max(m_0, 1.2*10^7(1+ab)). If S(t_l,s_j;m_*) for all j and S(t_i,s_r;m_*) for all i, then
S(t_0,s_0;3^{-(l+r)}m_*).
Proof. We show S(t_i,s_j;3^{-(l-i)-(r-j)}m_*) by induction on (l-i)+(r-j). For i = l or j = r it is assumed (S(T,S;m) becomes weaker if m decreases). Let i < l, j < r and m = 3^{1-(l-i)-(r-j)}m_*; then S(t_{i+1},s_j;m), S(t_i,s_{j+1};m) hold.
If (t_{i+1},t_i) is of type (B), use Prop. 8(a); if (s_{j+1},s_j) is of type (B), use Prop. 8(b); here |J| <= 200a resp. 200b and m >= 1.2*10^7(1+ab) >= 3*10^4*200 a^+b^+, where a^+ = a+eta, b^+ = b+eta are positive upper bounds, eta <= 1/(1+a+b).
If both gaps are of type (A), then |E cap (t_{i+1},t_i)| |Sigma cap (s_{j+1},s_j)| <= alpha beta <= c_0: Prop. 7. QED

**Proof of Theorem D.** p := (a b_1)^{1/2}, p' := (a_1 b)^{1/2}, eta := 1/(1+a+b) (so eta b_1 <= 1, eta a_1 <= 1), a^+ = a+eta, b^+ = b+eta. Chunk sizes:
  alpha := a^+/(1+p), beta := c_0(1+p)/a^+;   beta' := b^+/(1+p'), alpha' := c_0(1+p')/b^+;   so alpha beta = alpha'beta' = c_0,
  a/alpha <= 1+p,  b_1/beta = b_1a^+/(c_0(1+p)) <= (p^2+1)/(c_0(1+p)) <= (1+p)/c_0,  b/beta' <= 1+p',  a_1/alpha' <= (1+p')/c_0.
Four chains:
* T-chain t: full chain for (E,alpha), at most 2(1+p)+1 gaps; t-chain t': short chain for (E,alpha'), at most 2(1+p')/c_0+1 gaps. Let T_0 be the smaller one of the two starting points; T_0 in [-A_0-200a,-A_0], T_0 not in U(E). In both chains insert T_0 if necessary and drop all
  points > T_0; now both chains start at T_0. Insert into t' all points of t between the last point of t' (which is in [-8R_*,-7R_*]) and T_0. Now t' has at most 2(1+p')/c_0+2(1+p)+2 gaps and contains every t_i > -7R_*.
* S-chain s: short chain for (Sigma,beta), from s_0 in [-A_0-200b,-A_0] to s_r in [-8R_*,-7R_*], r <= 2(1+p)/c_0+1. S-chain s': full chain for (Sigma,beta') with s_r inserted, only the points <= s_r are kept: s'_0 = s_r > ... > -inf, at most 2(1+p')+2 gaps.
Let n_1 = number of gaps of t' plus of s', n_2 = number of gaps of t plus of s. Then n_1+n_2 <= C_3(1+p+p'), C_3 absolute (C_3 = 5/c_0 is enough).
Let m_1 = 3^{-n_1}M/10, m_2 = 3^{-n_2}m_1. With C_D := max(C_3 log 3+log 10, 1.2*10^7, m_0) we have m_2 >= M exp(-C_D(1+p+p')) = M' >= C_D(1+ab) >= max(m_0,1.2*10^7(1+ab)). So Lemma 6.1 may be used twice.
*Region II (S <= -7R_*, all T).* Chains t' and s', m_* = M/10. For s'_j = -inf the statement is trivial. If t' = last point (<= -7R_*) and s'_j is finite, s'_j <= s_r <= -7R_*: Proposition F gives S(t'_last,s'_j;M/10), because by (U1) the points are not in the interior of pieces.
  Lemma 6.1 (applied to the part of the chain t' from t'_last up to any chosen point) gives S(t'_i,s_r;m_1) for every point t'_i of the chain t'.
*Region I (T from -inf up to T_0, S from s_r up to s_0).* Chains t and s, m_* = m_1. For t_i = -inf trivial. For S = s_r: if t_i <= -7R_* is finite, Proposition F gives S(t_i,s_r;M/10); if t_i > -7R_*, then t_i is a point of t' and Region II gives S(t_i,s_r;m_1).
  Lemma 6.1 gives S(T_0,s_0;m_2), hence S(T_0,s_0;M').
T_0 and s_0 lie in [-A_0-200(a+b),-A_0]. **Theorem D is proved** (from Proposition F and the three quoted tools).
Why not (a_1b_1)^{1/2}: the T-chain of Region I has to go to -inf, because S(T,S;m) for S > -7R_* is known a priori only for T = -inf; so it consumes the whole measure a against b_1; Region II consumes b against a_1.

## 7. Theorem E

**Lemma 7.1 (corners -> uniqueness; my write-up of the allowed "end of the proof of Theorem B").** Let ||f|| <= 1, M_k -> infinity, T_k,S_k -> -infinity, |T_k|,|S_k| <= log^3 M_k, m_k >= M_k^{1/2}, and S(T_k,S_k;m_k) for all k. Then f = 0.
Proof. g_k := (1-P_{<S_k})(f1_{(T_k,inf)}). As P_{<S}(f1_{(T,inf)}) = P_{<S}f-P_{<S}(f1_{(-inf,T)}), S(T_k,S_k;m_k) gives
  ||f-g_k|| <= ||f1_{(-inf,T_k)}||+||f^1_{(-inf,S_k)}||+e^{-m_k} -> 0,   ||g_k 1_{(-inf,T_k)}|| = ||1_{(-inf,T_k)}P_{<S_k}(f1_{(T_k,inf)})|| <= 2e^{-m_k},   g_k^ = 0 on (-inf,S_k),  ||g_k|| <= 1.
So G_k(z) := e^{-2 pi i S_k z}g_k(z) is in H^2 of the upper half-plane, |G_k| = |g_k| on R. Let z = x+iy, P_y the Poisson kernel (<= 1/(pi y)), omega = int_{-inf}^{T_k}P_y(x-t)dt. From log|G_k(z)| <= int P_y(x-t)log|G_k(t)|dt and Jensen's inequality on (-inf,T_k) and on (T_k,inf)
  2 log|G_k(z)| <= omega log(4e^{-2m_k}/(pi y omega)) + (1-omega) log(1/(pi y(1-omega))) <= log(1/(pi y))+log 8-2 omega m_k,  so |G_k(z)| <= 2y^{-1/2}e^{-omega m_k}.
Let y_k = 1/|S_k|, X_k = m_k^{1/2} (>= |T_k|, >= y_k for k large). For |x| <= X_k: omega >= (1/pi)arctan(y_k/(2X_k)) >= y_k/(8X_k). Since |e^{2 pi i S_kz}| = e^{2 pi} on Im z = y_k,
  sup_{|x|<=X_k}|g_k(x+iy_k)| <= 2e^{2 pi}|S_k|^{1/2} exp(-m_k^{1/2}/(8|S_k|)) =: eps_k -> 0,   ||g_k(.+iy_k)|| <= e^{2 pi}.
Let kappa in L^2 with kappa^ in C_c^infinity; |kappa(x+iy)| <= C_kappa/(1+x^2) for 0 <= y <= 1. By Parseval int g_k kappa = int g_k^(xi)kappa^(-xi)d xi = int g_k(x+iy_k)kappa(x+iy_k)dx (the factors e^{-2 pi xi y_k}, e^{2 pi xi y_k} cancel), so
|int g_k kappa| <= pi C_kappa eps_k+e^{2 pi}C_kappa(int_{|x|>X_k}(1+x^2)^{-2}dx)^{1/2} -> 0. Hence int f kappa = 0 for a dense set of kappa, f = 0. QED

**Proof of Theorem E.** Put c_E := (8C_D)^{-2}. Suppose that f is not 0 and that there are M_k -> infinity and E_k,Sigma_k,lambda_k,R_k,X_k as in D (FH(M_k,lambda_k,R_k), E_k,Sigma_k in (-X_k,0), log_2 X_k <= e^{M_k/10}) with
(1+a)(1+b_1)+(1+a_1)(1+b) < c_E log^2 M_k (a,b,a_1,b_1 belong to k). FH contains ||f|| <= 1. Then a,b < c_E log^2 M_k and (ab_1)^{1/2}+(a_1b)^{1/2} <= 2c_E^{1/2}log M_k = log M_k/(4C_D). So for k large
  M'_k = M_k exp(-C_D(1+(ab_1)^{1/2}+(a_1b)^{1/2})) >= e^{-C_D}M_k^{3/4} >= M_k^{1/2} >= C_D(1+c_E^2 log^4 M_k) >= C_D(1+ab),
and A_0 := 2000(a+b)+log M_k <= C_1M_k <= D_0 <= R_k. (So the two conditions in Theorem D hold automatically; it does not matter whether "as in Theorem D" includes them.) Theorem D gives T_k,S_k in [-A_0-200(a+b),-A_0] with S(T_k,S_k;M'_k);
log M_k <= |T_k|,|S_k| <= 2200(a+b)+log M_k <= log^3 M_k for k large. Lemma 7.1 with m_k = M'_k: f = 0, a contradiction. **Theorem E is proved** (c_E absolute, M_f depends on f and eps).

## 8. Corollary G

Let K >= 1, eps = eps(K) := min(1/4, c_E/(8K^3)); delta, C_1 = C_1(eps), M_0(eps), c_E from the theorems for this eps. We may assume ||f|| <= 1 (divide by max(1,||f||); the integrals do not increase). Let M be a large member of the sequence,
lambda := M^{-eps}, D_0 = C_1M^{1+eps}/lambda = C_1M^{1+2eps}, i_1 := ceil(4KC_1M^{2eps}/delta)+6, R_* := 2^{i_1}.
*FH(M,lambda,R_*) holds.* D_0 <= R_* for M large. 1. is assumed. 2.: E cap (-inf,-1) is a union of intervals at mutual distances >= lambda. 3.: let r >= R_*/4, 2^i <= r < 2^{i+1}; so i >= i_1-2 and [-2r,-r] lies in [-2^{i+2},-2^i]. For j >= i-1 (large)
a piece cannot contain the block [-2^{j+1},-2^j], because |E cap block| <= K/j < 2^j. So all pieces that meet [-2r,-r] lie in [-2^{i+3},-2^{i-1}] and have total length <= K(1/(i-1)+1/i+1/(i+1)+1/(i+2)) <= 4K/(i-1) <= 4K/(i_1-3) <= delta M^{-2eps}/C_1 = delta M/D_0.
(This bounds all pieces, whatever their length.) 4. is the same for Sigma. Also log_2 X <= M^K <= e^{M/10}.
*Measures.* E lies in (-2,0) and the blocks 1 <= i < log_2 X <= M^K: a <= K+K(1+log M^K) <= K^2 log M+2K. As 9R_* < 2^{i_1+4}: a_1 <= K+K(1+log(i_1+3)) <= 2 eps K log M+C(K). The same for b, b_1. So
  (1+a)(1+b_1)+(1+a_1)(1+b) <= 2(K^2 log M+2K+1)(2 eps K log M+C(K)+1) = 4 eps K^3 log^2 M+O_K(log M) <= (c_E/2)log^2 M+O_K(log M) < c_E log^2 M
for M large in the sequence. If f were not 0, this would contradict Theorem E. **Corollary G is proved.**

## 9. Theorem I

Tool: Theorem 1 of targets/one-sided-distribution-3/constructor_A.md, condition (T1) (statement only; it is the same statement as in the first text). The argument is [BR1, section 6] with Theorem H in place of Theorem A.
Fix B >= 1. For M large in the sequence let F be the function of Theorem H for (M,lambda,R), R = D_0 = R_* = C_1M^{1+eps}/lambda, E^0 = E cap (-2R,0), Sigma^0 = Sigma cap (-2R,0), and
  M_1 = M/20,  a = 1+|E^0|,  b = B(1+|Sigma^0|),  J = 2+log_2(2R) <= 3+kappa log_2 M.
Theorem H: ||F|| <= 1, int_{R_-\E^0}|F|^2 <= e^{-M/10} = e^{-2M_1}, int_{R_-\Sigma^0}|F^|^2 <= e^{-2M_1}. (T1): a <= M <= 2R and E^0 lies in [-2R,0], so J_{E^0}(a,inf) <= 2+log_2(2R/a) <= J.
(1.2): J log(2+M_1) <= C_kappa log^2 M <= c_0M_1 and J ab log^2(2+M_1) <= C_kappa B log^3 M * M/log^5 M = C_kappa B M/log^2 M <= c_0M_1 for M large.
Theorem 1 gives w = w_M: R -> [0,1], w >= 1-e^{-c_1M_1} on {|x| <= c_1M_1/b}, int_{-b}^{b}|(wF)^|^2 <= e^{-2c_1M_1}. M_1/b >= log^5 M/(20B) -> infinity, so w_M -> 1 pointwise. R >= C_1M -> infinity, so ||f-F|| -> 0 by Theorem H.
Hence w_MF -> f in L^2, and int_{-B}^{B}|f^|^2 = lim int_{-B}^{B}|(w_MF)^|^2 = 0 (b >= B). B is arbitrary: f = 0. **Theorem I is proved.** (Any power > 3 of the logarithm is enough.)

## 10. Remarks; what was used, what was not checked

* *eps is not needed in F, D, E.* Sections 1-4 use only D_0 >= C_1M/lambda with the absolute C_1 = 2000. So F, D, E hold with D_0 := C_1M/lambda in the far hypothesis. H needs in addition only R >= C_1M and a cut-off of Gevrey order < 2.
* *Where the hypotheses of FH enter.* Gaps >= lambda: (2.2) (two points at a distance <= lambda/2 lie in one piece) and the sharp cut-offs in section 4. Condition 3: only (2.4) (few bad points at every scale L >= D_0, none at L = L_0). E,Sigma in (-X,0) and log_2 X <= e^{M/10}: only the number of
  scales in (4.1). Smallness of delta: only Lemma 1.2.
* *Constants.* theta, delta, C_1, C_D, c_E are absolute; M_0 depends on eps (only through phi in H); M_f on f and eps; eps(K) on K.
* *Standard facts used:* Remez' inequality sup_I|p| <= T_N(2|I|/|E|-1) sup_E|p| for measurable E in I; Chebyshev's growth inequality; Young, Jensen, Parseval; log|G| <= Poisson integral of log|G| for G in H^2 of the half-plane.
* *Black boxes (statements only):* for D, E, G: Propositions 7, 8 and Lemma 9 of constructor_B.md (Lemma 6 was not needed); for I: Theorem 1 of constructor_A.md. I did not check them. I read the section titles, the statement of Theorem C with the setting (1.1), single lines of the conventions (section 2), the definition of U(E) with the statement of Lemma 1, the numbers c_0, c_d, c_e, the four
  statements of section 5, the statement of Lemma 9 and section 7 (end of the proof of Theorem B) of constructor_B.md, and from constructor_A.md only the page with the statements of the theorems. No proof of Propositions 7, 8 or of Lemma 9 was read, no audit, and nothing of target 5.
* *Reading of the statements.* In Theorem E the normalisation ||f|| <= 1 is part of FH; the conditions M' >= C_D(1+ab), 2000(a+b) <= A_0 <= R_* follow for large M if the inequality of E fails, so both readings of "as in Theorem D" are covered.
* No numerical computation was used. The second reading was my own.
