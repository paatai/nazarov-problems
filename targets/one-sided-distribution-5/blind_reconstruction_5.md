Curated by Paata Ivanisvili

# N130, fifth text: blind reconstruction (Theorem P, Theorem Q, Corollary R)

Sources used: EX/targets/one-sided-distribution-5/blind_statements_5.md (md5 9f70788dd4cfeeb62c27d7ce89e374c4), opened without its last paragraph "Hints" (NOT read), and my own reports [BR1] = EX/n130_5_blind_reconstruction.md, [BR3] = EX/n130_C3_blind_reconstruction.md, [BR4] = EX/n130_C4_blind_reconstruction.md.
Black boxes: (T) and (T1) as stated. Started 11:10, finished 11:27 Pacific time, 30 December 2026.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Theorem P | **PROVED** (sections 1-5; no project tool except my own reports; F with my cut-off alpha(./R); C_P absolute but very large) | 1 (hints not read) |
| Theorem Q | **PROVED** (section 6; from P and the black boxes (T), (T1)) | 1 |
| Corollary R | **PROVED** (section 7; from Q) | 1 |

## Plan for Theorem P

S = |V f|^2 (Gaussian window), Q_r := {x <= -r, xi <= -r}. "S has the level m on Q_r" means int int_{Q_r} S <= e^{-2m}. Trivial for m = 0. One step r -> 4r gains 9k in the level, until M - const k is reached; h = M/(9k)+2 steps are available.
* Step A (half-plane argument, this is where (omega M)^{1/2} comes from). If S has the level m on Q_r, then for xi in [-2Y,-Y], Y >= 2r, S has the level m - C (omega M (1+L))^{1/2} on {x <= L Y} for every L >= 0. Reason: the part of f in x >= -2r has a Fourier transform that is analytic in the lower half-plane;
  it is e^{-m}-small on the negative axis outside Sigma, and seen from the height T/Y the clusters of Sigma (length omega/Y) have harmonic measure about omega/T. Loss: M omega/T + (1+L)T; optimise in T.
* Step B (gain). With this control of positive x (weight of the size of a square root, so Poisson integrals converge) the averaged density is, for fixed xi, close to a polynomial of degree N = const k in x with RELATIVE error e^{-const k}; the same in xi. The Liouville argument of [BR3] then gives the gain.
* End: Step A once more and F = (1-a(D))[(1-a)f].

(Details below.)

## 1. Theorem P: conventions, reductions, constants

As in my reports: g(t) = 2^{1/4}e^{-pi t^2}, Vf(x,xi) = int f(t)g(t-x)e^{-2 pi i t xi}dt (isometry, V*V = I), S = |Vf|^2, f* = conj(f^), S[f*](xi,x) = S[f](x,xi); "f has the level M with (E,Sigma)" is symmetric under (f,E,Sigma) -> (f*,Sigma,E). alpha: fixed cut-off of Gevrey class 2,
alpha = 1 on (-inf,-2], = 0 on [-1,inf). [BR2] = EX/n130_5b_blind_reconstruction.md. For r > 0 let Q_r := {x <= -r, xi <= -r} and s(r) := int int_{Q_r} S dx d xi (<= 1).

**Reductions.** A >= 1 may be any fixed number (say A = 1): only k >= (omega M)^{1/2} is used. As omega >= M^{-1}log^4 M: k >= log^2 M. As omega <= 10^{-6}M: omega <= 10^{-3}(omega M)^{1/2} <= 10^{-3}k.
In all cases F := (1-alpha(D/R))[(1-alpha(./R))f]; then ||F|| <= 1 and the bound for ||f-F|| holds ([BR1, section 5]). If C_P k >= M, the level M-C_Pk <= 0 is trivial. **So let k < M/C_P.**

**Constants, in this order.** A_0 = 8, Lam = 38, eta = 1/20, C_4 = 2*10^4 as in [BR3] (there A = A_0); K_1 = 8e^{14}, C_16 = 3+6 pi K_1+K_1^{1/2}, C_17 = 20C_16+50, C_P = 400C_17, M_0 last. N := ceil(C_17 k) (degree of polynomials), n = ceil(M). So
  (1.1) (20C_16+50)k <= N <= M/300,  k >= log^2 M,  and any fixed power of M is <= e^{k/8} for M >= M_0.

## 2. Step A: control of positive x from the third quadrant

**Proposition A.** Let r >= r_0/4, 0 <= m <= M, s(r) <= e^{-2m}. Then for all Y >= 2r, L >= 1
  int_{-2Y<=xi<=-Y} int_{x<=LY} S dx d xi <= 130 exp(-2m+10(omega M L)^{1/2}),   and the same with x and xi interchanged.
Proof. By symmetry only the first statement. Note r >= M^3/4. a_r := alpha(./(1.1r)), b_r := 1-a_r: a_r lives on x <= -1.1r, b_r on x >= -2.2r.
*(i)* ||1_{(-inf,-1.2r)}(D)(a_rf)|| <= e^{-m}+e^{-3M}: split f = V*Vf into the parts of Vf on Q_r (norm <= e^{-m}), on {x > -r} (a_r kills it up to e^{-pi(0.1r)^2}), on {x <= -r, xi > -r} (up to e^{-pi(0.1r)^2} its frequencies are >= -1.1r, and a_r moves frequencies by 0.1r only with norm <= Ce^{-cr},
  [BR2, Lemma 1.3] for psi = -a_r', |psi^(s)| <= Ce^{-c(r|s|)^{1/2}}).
*(ii)* Let GG := (-inf,-1.2r)\Sigma, BB := R\GG. As (b_rf)^ = f^-(a_rf)^: ||(b_rf)^1_{GG}|| <= e^{-M}+e^{-m}+e^{-3M} <= 3e^{-m}, and ||(b_rf)^|| <= 1. For t > 0, (b_rf)^(xi-it) := int b_rf(x)e^{-2 pi x t}e^{-2 pi i x xi}dx. G(zeta) := e^{-4.4 pi i r zeta}(b_rf)^(zeta) is in H^2 of the lower
  half-plane (b_rf lives on x >= -2.2r), |G(xi-it)| = e^{-4.4 pi r t}|(b_rf)^(xi-it)|, |G| = |(b_rf)^| on R.
*(iii) Outer function.* mu(xi-it) := int_{BB}P_t(xi-eta)d eta, P_t(u) = t/(pi(t^2+u^2)). Let Th be analytic in the lower half-plane with log|Th| = m(1-mu); |Th| = e^m on GG, = 1 on BB, 1 <= |Th| <= e^m. Then G Th in H^2 with ||G Th||^2 <= 9+1. So for every t > 0
  int_R |G(xi-it)|^2 exp(2m(1-mu(xi-it))) d xi <= 10.                                                    (2.1)
*(iv) Harmonic measure.* Let xi in [-2.1Y,-0.9Y], t = T/Y, 0 < T <= M. Then mu(xi-it) <= 0.4 omega/T + 160 omega M^{-3} + 1.1T/Y^2.
  [-1.2r,inf) has distance >= 0.3Y from xi: contribution <= t/(0.3 pi Y). For Sigma_1 := Sigma cap (-inf,-1.2r) (points with |eta| >= 1.2r >= r_0/4) cut (-inf,-1.2r) into consecutive intervals I with right end -v and |I| = M^3/(40v) (<= 1/10). Two points of Sigma in I have distance <= M^3/|eta|, hence
  < omega/|eta| <= omega/v; so |Sigma cap I| <= omega/v = 40 omega M^{-3}|I|. If dist(xi,I) >= |I|, then P_t(xi-.) varies on I by a factor <= 4; these I contribute together <= 160 omega M^{-3}. The other I lie in an interval around xi of length M^3/(8Y) < M^3/|eta| (|eta| <= 2.2Y); so all points of Sigma
  there have mutual distances < omega/(0.8Y), and they contribute <= 1.25 omega/(pi t Y) <= 0.4 omega/T.
  Since 2m <= 2M, omega <= M, Y >= M^3/2: 2m mu <= 0.8M omega/T+1.
*(v)* By (2.1): int_{-2.1Y}^{-0.9Y}|(b_rf)^(xi-it)|^2d xi <= 28 exp(-2m+0.8M omega/T+8.8 pi rT/Y); and int_R|(b_rf)^(xi-it)|^2d xi <= e^{8.8 pi rT/Y}.
*(vi) Back to S.* With g_t(v) = e^{2 pi v t}g(v), |g_t^(zeta)|^2 = sqrt2 e^{2 pi t^2-2 pi zeta^2}: V(b_rf)(x,xi) = e^{2 pi x t} int [b_rf(y)e^{-2 pi y t}]g_t(y-x)e^{-2 pi i y xi}dy, and Plancherel in x gives
  int_R |V(b_rf)(x,xi)|^2 e^{-4 pi x t}dx = int |(b_rf)^(eta-it)|^2 sqrt2 e^{2 pi t^2-2 pi(eta-xi)^2}d eta.
  Integrate over xi in [-2Y,-Y]; the weight in eta is <= 1, and <= e^{-2 pi(0.1Y)^2} outside [-2.1Y,-0.9Y]; r/Y <= 1/2, t <= 1/10. So int_{-2Y}^{-Y} int_R |V(b_rf)|^2e^{-4 pi x t}dx d xi <= 60 exp(-2m+0.8M omega/T+14T). On x <= LY, e^{-4 pi x t} >= e^{-4 pi LT}. With T := (omega M/L)^{1/2}/6:
  int_{-2Y}^{-Y} int_{x<=LY}|V(b_rf)|^2 <= 60 exp(-2m+0.8M omega/T+14T+12.6LT) <= 60 exp(-2m+10(omega M L)^{1/2}).
*(vii)* int_{-2Y}^{-Y} int_R|V(a_rf)|^2 <= ||1_{(-inf,-1.2r)}(D)(a_rf)||^2+e^{-2 pi(0.8r)^2} <= 5e^{-2m} by (i). As S <= 2|V(a_rf)|^2+2|V(b_rf)|^2, the proposition follows. QED

## 3. Taylor polynomials with a square-root weight

**Lemma 3.1.** Let X > 0, B >= 2 an integer, h in L^1(R) continuous, h^ = 0 outside [-b,b], bX <= B, H := int |h(eta)| exp(-B(1+|eta|/X)^{1/2}) d eta. Let p be the Taylor polynomial of h at 0 of degree N. Then int_{|xi|<=A_0X}|h-p|d xi <= 128 B exp(C_16B-14(N+1)) H.
Proof. *Kernel.* Let s(z) = sin(pi z)/(pi z); |s(u+iv)| <= e^{pi|v|}min(1,1/(pi|u|)). Put l_i := X(i/B)^2 (i >= B), q(z) := prod_{i>=B} s(z/l_i). As sum_{i>=B}1/l_i <= (B^2/X)/(B-1) <= 2B/X, q^ is a probability measure on [-B/X,B/X]. The number of i >= B with l_i <= |u| is >= B(|u|/X)^{1/2}-B; so
|q(u+iv)| <= e^{2 pi B|v|/X} pi^{B-B(|u|/X)^{1/2}} <= e^{2 pi B|v|/X+2.15B} e^{-B(1+|u|/X)^{1/2}}. Let c := b+B/X <= 2B/X and Phi(z) := q(z) sin(2 pi c z)/(pi z). Then Phi^ = 1_{[-c,c]}*q^ = 1 on [-b,b], hence h = h*Phi, and
  |Phi(u+iv)| <= (4B/X) exp(2.15B+6 pi B|v|/X-B(1+|u|/X)^{1/2}).
*Extension.* h(z) = int h(eta)Phi(z-eta)d eta is the entire extension of h. For |z| <= K_1X, (1+|eta|/X)^{1/2} <= (1+|Re z-eta|/X)^{1/2}+K_1^{1/2}; so sup_{|z|<=K_1X}|h(z)| <= (4B/X)e^{C_16B}H. Cauchy's estimates: for |xi| <= A_0X, |h-p| <= 2(A_0/K_1)^{N+1} sup_{|z|<=K_1X}|h|, and A_0/K_1 = e^{-14}.
Integrate over |xi| <= A_0X = 8X. QED

## 4. Step B: the gain

**Proposition B.** Let r >= r_0/2, 0 <= m <= M, s(r) <= e^{-2m}. Then s(5r/2) <= e^{-2m'} with m' = min(m+N, M-13N).
Proof. We use the notation and the proof of [BR3, sections 1-4] with X_0 := 5r/2, X_j = 2^jX_0, I_j = [-2X_j,-X_j], I_j^{(q)}, lambda_j = C_4M/(4X_j), k_j, kap_j, L_k = ||k||_1 <= 2+log(4n), the crosses Z_j, S_j = S1_{Z_j}, Psi_j = S_j*(k_j tensor k_j), and with the present N (used there: N <= M/300, for (k3),(k4)).
All estimates are now made for each j separately; put s_j := ||S_j||_1 <= 1.
*(i) Consequences of Proposition A.* I_j^{(2)} = [-2.1X_j,-0.9X_j] is covered by [-2Y,-Y] with Y = 0.9X_j and Y = 1.05X_j; both are >= 2r. (omega M)^{1/2} <= k. So (interchanged form, 10(1/0.9)^{1/2} < 11)
  (4.1) int_{z in I_j^{(2)}} int_{zeta<=LX_j} S <= 260 exp(-2m+11kL^{1/2})  for L >= 1.
With B := 20k this gives  (4.2) int_{z in I_j^{(2)}} int_R S(z,zeta) exp(-B(1+|zeta|/X_j)^{1/2}) <= 2e^{-2m}:
  zeta <= X_j contributes <= 260e^{-2m+11k-20k}; 2^iX_j < zeta <= 2^{i+1}X_j contributes <= 260 exp(-2m+11k2^{(i+1)/2}-20k2^{i/2}) <= 260 exp(-2m-4k2^{i/2}), i >= 0.
*(ii) Spectrum.* f_0 := f1_{E cup [-r_0/4,inf)}, g_1 := g1_{[-M^{1/2},M^{1/2}]}, S° := |V_1f_0|^2, h_x, r_x as in [BR3, Prop. 2.1] (x in I_j^{(1)}). For z in I_j^{(2)}, |t-z| <= M^{1/2}: 0.85X_j <= |t| <= 2.15X_j, |t| >= 2.1r > r_0/4, so u_z lives on E there. If |y| <= lambda_j/2 = C_4M/(8X_j) < M^3/|t| and t, t+y in E, then
|y| < omega/|t| <= 2omega/X_j =: b_j. So h_x^ = 0 outside [-b_j,b_j], b_jX_j = 2omega <= B.
*(iii) Weighted norm of h_x.* |h_x(xi)| <= int_{|x'|<=eta X_j}|k_j(x')| int S°(x-x',zeta)|k_j(xi-zeta)|d zeta dx'. If |xi-zeta| <= eta X_j, the weight changes by a factor <= e^{B eta} = e^k; for |xi-zeta| > eta X_j use the tail e^{-3.5M}. As S° <= 2S+2|Vf-V_1f_0|^2, ||Vf-V_1f_0||^2 <= 4e^{-2M}, (4.2) gives
  int_{I_j^{(1)}} H_x dx <= L_k^2e^k(4e^{-2m}+8e^{-2M})+2L_ke^{-3.5M} <= 13L_k^2e^{k-2m},   H_x := int|h_x(xi)|exp(-B(1+|xi|/X_j)^{1/2})d xi.
Lemma 3.1: int_{I_j^{(1)}} int_{|xi|<=A_0X_j}|h_x-p_j(x,.)| <= 128B e^{C_16B-14(N+1)} 13L_k^2e^{k-2m} <= 1664 B L_k^2 e^{-2m-13N}   (N >= (20C_16+1)k).
*(iv) The rest r_x for |xi| <= A_0X_j.* The part |x'|,|xi'| <= eta X_j of the smoothing sees S-S° only on W_j = {z in I_j^{(2)}, |zeta| <= 8.05X_j}, where by (4.1) int int S <= 260e^{-2m+32k}. With |S-S°| <= eta_0S+2eta_0^{-1}|Vf-V_1f_0|^2, eta_0 := e^{-13N-32k}, this part is
<= L_k^2(260e^{-2m-13N}+8e^{-2M+13N+32k}); the other parts are <= 4L_ke^{-3.5M}.
*(v)* So, with the same estimate for the second half of e_j (interchanged variables; s(r) is symmetric):
  (4.3) e_j <= eps_0 := M^2(e^{-2m-13N}+e^{-2M+14N})  for every j >= 0 and M >= M_0.
*(vi) Neighbours and telescoping.* [BR3, Prop. 3.1 and (3.2)] hold for each j: |P_j-P_{j+1}| <= Gam'X_j^{-2}(e'_j+e'_{j+1}) <= 4Gam'eps_0X_j^{-2} on [-A_0X_j,A_0X_j]^2 (e'_j = e_j+e^{-2M}s_j <= 2eps_0), and P_J -> 0. The series sum_{j>=i}X_j^{-2} is geometric: |P_i| <= 6Gam'eps_0X_i^{-2} on
[-A_0X_i,A_0X_i]^2. As in [BR3, section 4] (with ||Psi_i||_1 <= L_k^2): for U_i = {x in I_i, |xi| <= 7X_i} and U_i^sym
  int int_{U_i}S, int int_{U_i^sym}S <= 60A_0^2Gam'eps_0+48e^{-2.28M}L_k^2,   Gam' = 11A_0L_k^2(N+1)^{10}Lam^{3N},  Lam^{3N} <= e^{10.92N}.
*(vii) Sum over the scales.* Q_{5r/2} is covered by the U_i, U_i^sym with X_i <= 2X and by {x <= -X'}, {xi <= -X'}, X' := max(2X,X_0). There are <= log_2(X/r_0)+3 <= e^{k/2}+3 such i. Since X'/2 >= X, E and Sigma do not meet (-inf,-X'/2), so f and f^ have norms <= e^{-M} there, and the last two
sets contribute <= 4e^{-2M}+4e^{-pi X'^2/2}. By (1.1), all powers of M, B, L_k, N are <= e^{k/8}. So
  s(5r/2) <= e^{k}e^{10.92N}(e^{-2m-13N}+e^{-2M+14N})+e^{-2.2M} <= e^{-2m-2.08N+k}+e^{-2M+24.92N+k}+e^{-2.2M} <= e^{-2(m+N)}/2+e^{-2(M-13N)}/2,
because N >= 50k and N <= M/300. QED

## 5. End of the proof of Theorem P

*Iteration.* r_i := (5/2)^i r_0/2. s(r_0/2) <= 1 = e^0. Proposition B gives s(r_i) <= e^{-2m_i} with m_0 = 0, m_{i+1} = min(m_i+N, M-13N), i.e. m_i = min(iN, M-13N). Since N >= 9k and h-1 >= M/(9k)+1 >= M/N: s(r_{h-1}) <= e^{-2(M-13N)}. And r_{h-1} <= 4^{h-1}r_0/2 = R/8. So s(R/8) <= e^{-2(M-13N)}.
*Region near the cut.* Proposition A with r = R/8, m = M-13N, L = 1 for Y = 2^iR/2 (i >= 0, Y <= 2X; at most e^{k/2}+3 values; interchanged form for the x-scales), and {x <= -max(2X,R/2)} directly (<= 2e^{-2M}+...):
  int int_{x<=-R/2, xi<=R/2} S <= (e^{k/2}+3) 130 e^{-2(M-13N)+10k}+3e^{-2M} <= e^{-2M+27N},  and the same with x and xi interchanged.
*Cut-off.* As in [BR3, section 5], f = f_1+h_1+h_2 with the parts of Vf on {x <= -R/2, xi <= R/2}, {x > -R/2}, {x <= -R/2, xi > R/2}: ||f_1|| <= e^{-M+13.5N}, and h_1, h_2 contribute <= e^{-2M} to 1_{R_-}(D)[alpha(./R)f] (Gaussian tails e^{-cR^2} and [BR1, Lemma 1(c)], e^{-cR}, R >= M^3). So
  ||1_{R_-}(D)[alpha(./R)f]||, ||1_{R_-}(x)alpha(D/R)f|| <= 2e^{-M+13.5N}.
As in [BR3, section 5]: outside E cap (-2R,0) on R_-, ||F|| <= e^{-M}+4e^{-M+13.5N}; outside Sigma cap (-2R,0) on R_-, ||F^|| <= e^{-M}+2e^{-M+13.5N}. Both are <= e^{-M+14N}, and 14N <= 14(C_17k+1) <= C_Pk. **Theorem P is proved** (F with the cut-off alpha(./R)).

*Remarks.* (a) The condition log_2(X/r_0) <= e^{k/2} is used only for the number of scales. (b) The square root comes from Proposition A only: the harmonic measure omega/T of a cluster against the growth T of the exponential. In Proposition B the clusters enter only through 2omega <= 20k.
(c) (Not needed, checked only in outline.) The same proof should work if M^3/|x| is replaced by C_4M/|x| and r_0 >= M^3 by r_0 >= C M: in (iv) of Proposition A the term 160 omega M^{-3} becomes C omega/(C_4M), so 2m mu changes by O(omega) <= k only.

## 6. Theorem Q

**Constants.** Fix A = 1 and C_P, M_0 of Theorem P. c_Q := min(delta_1/2, (8C_P)^{-2}).
**Preparation.** M large in the sequence, a := 1+|E|, b := 1+|Sigma|, omega := c_QM/(N+1)^2, D := (N+1)^2(J+(N+1)^2)ab <= M/log^5 M. So N+1 <= M^{1/4}, J <= M, a,b <= M/log^5 M. As in [BR4, section 1] shrink the N intervals to disjoint blocks G_r = [p_r,q_r], r = 1,...,N' <= N, numbered downwards, whose end points are N-critical scales
(2^{p_r} >= M^3), with at most J elements altogether, containing all N-critical scales. E(rho) := E cap (-rho,0), Sigma(rho) := Sigma cap (-rho,0); "level m on rho" := level m with (E(rho),Sigma(rho)).

**Step P.** *Let M/2 <= m <= M, let F have the level m on rho, let q be an integer with 2^q >= M^3 such that no N-critical i satisfies i >= q and 2^i < rho. Then a function F' has the level m-C_P(c_Q^{1/2}M/(N+1)+1) on 2^{2h+q+3}, where h <= C_h(N+1), C_h := 3+c_Q^{-1/2}.*
Proof. Theorem P with M := m, this omega, r_0 := 2^{q+2}, E(rho), Sigma(rho). m^{-1}log^4 m <= omega (omega >= c_QM^{1/2}) and omega <= c_QM <= delta_1m. k = ceil((omega m)^{1/2}) <= c_Q^{1/2}M/(N+1)+1, and k >= (omega m)^{1/2} >= c M^{3/4}, so log_2(X/r_0) <= e^{M^{1/2}} <= e^{k/2}. r_0 >= m^3.
If x,y in E(rho) (or Sigma(rho)), |x| >= r_0/4 = 2^q, omega/|x| <= |x-y| <= m^3/|x|, then i with 2^i <= |x| < 2^{i+1} is N-critical, i >= q, 2^i < rho: impossible. h = ceil(m/(9k))+2 <= (m/omega)^{1/2}/9+3 <= (N+1)c_Q^{-1/2}/9+3. The new level refers to (-2R,0), 2R = 2*4^h2^{q+2} = 2^{2h+q+3}. QED

**Step T.** *Let M/2 <= m <= M, let F have the level m on 2^{2h+q+3}, h <= C_h(N+1), 2^p >= M^3, p <= q+1. Then a function F'' has the level m-C_3L on 2^p, L = kappa J'+(kappa^2J'abm^2)^{1/3}, J' = q-p+2h+4, kappa <= 3log M, provided L <= c_3m.*
Proof. (T) with Y = 2^p, E(2^{2h+q+3}), Sigma(2^{2h+q+3}): they lie in (-2^{J'-1}Y,0). 1 <= a,b <= m, Y >= m^3. QED

**Iteration.** F_0 = f has the level M on rho_0 = infinity. For r = 1,...,N': Step P with q = q_r+1, rho = rho_{r-1} (no N-critical i has i > q_r, 2^i < rho_{r-1}, as in [BR4]), then Step T with q = q_r+1, p = p_r; result F_r on rho_r := 2^{p_r}. At the end Step P with q = i_0 := min{i: 2^i >= M^3}, rho = rho_{N'}
(all N-critical scales are >= p_{N'}; none exists if N' = 0). Result: G with a level m_G on 2^{2h+i_0+3}.
*Losses.* Step P is used N'+1 <= N+1 times: together <= C_Pc_Q^{1/2}M+C_P(N+1) <= M/8+C_PM^{1/4}. In Step T, J'_r = |G_r|+2h+4, so sum_r J'_r <= J+N(2C_h(N+1)+4) <= C(J+(N+1)^2). Hence
  sum_r kappa J'_r <= C log M (J+(N+1)^2) <= C D log M <= C M/log^4 M,
  sum_r (kappa^2J'_rabm^2)^{1/3} <= (kappa^2abM^2)^{1/3} N'^{2/3}(sum_r J'_r)^{1/3} <= C (log^2 M * M^2 * D)^{1/3} <= C M/log M      (Hoelder).
So all losses together are <= M/8+o(M) <= M/4, every level that occurs is >= 3M/4, each L_r <= CM/log M <= c_3m, and Steps P and T may be used as stated (induction). In particular m_G >= M/2.

**Weak limit.** G arises from f by n <= 4N+2 <= 4M^{1/4} self-adjoint contractions c(x), c(D) with c: R -> [0,1], c = 1 on [-M^3/2,inf) (1-alpha(./R) = 1 on [-R,inf), R >= M^3; beta = 1 on [-Y/2,inf), Y >= M^3). As in [BR4, section 1], |<G-f,phi>| <= n C_phi M^{-3} -> 0 for Schwartz phi: G -> f weakly.

**End.** Fix B >= 1. (T1) for G, M' = m_G, a, Bb: E(2^{2h+i_0+3}) meets at most 2h+i_0+4 of the intervals [-2^{i+1}a,-2^ia), so J_1 := C(N+1+log M) is admissible. J_1log(2+M') <= C M^{1/4}log^2 M <= c_0M', and J_1 a Bb log^2(2+M') <= CB(N+1)ab log^3 M <= CB D log^3 M <= CB M/log^2 M <= c_0M'.
So there is w with int_{-Bb}^{Bb}|(wG)^|^2 <= e^{-2c_1M'} and w -> 1 pointwise (M'/(Bb) >= log^5 M/(2B) -> infinity). As in [BR4, section 1]: <f,psi> = lim <wG,psi> = 0 for every Schwartz psi with psi^ supported in (-B,B); B is arbitrary, f = 0. **Theorem Q is proved.**

## 7. Corollary R

Suppose that R is false for theta and f. Then there are M -> infinity and E,Sigma,X as in R such that the set K_theta of the integers counted in R has N := #K_theta < M^{theta/4}/log^2 M elements. For M large N+1 <= 2M^{theta/4}/log^2 M, so (N+1)^2 <= M^{theta/2} and c_QM/(N+1)^2 >= c_QM^{1-theta/2}: every N-critical scale lies in K_theta.
So the N-critical scales lie in N one-point intervals, J = N, and (N+1)^2(J+(N+1)^2)(1+|E|)(1+|Sigma|) <= 2(N+1)^4M^{1-theta} <= 32M/log^8 M <= M/log^5 M. (N = 0: J = 0, no critical scales.) The other hypotheses of Q are assumed in R. Theorem Q gives f = 0, a contradiction. **Corollary R is proved.**

## 8. What was used, what was not checked

* The paragraph "Hints" of the statements file was not read (the file was opened with a filter that stops before it). No constructor text, no audit, no sheet was opened.
* Theorem P uses no tool of the project except my own reports: [BR1] (window transform, polynomial lemmas, cut-off F), [BR2, Lemma 1.3], [BR3, sections 1-5] (kernels k_j with k_j*k_{j+1} = k_{j+1}, crosses, comparison of neighbouring scales). These reports have not been checked by anybody else as far as I know; P depends on them.
* Black boxes: (T) for Q, (T1) for Q; not checked. The statements on "moving frequencies" in (T) were not needed.
* The constant A plays no role: the proof of P works for every A >= 1 with the same C_P. C_P is very large (about 10^{12}); no attempt was made to reduce it.
* *The points that decide the validity of P:* (i) (2.1): the outer function gives an L^2 bound on the line Im = -t without a factor Y (the scales go up to X, so such a factor would be fatal); (ii) Proposition A allows x > 0 with the loss (omega ML)^{1/2} only; a weight of this size has a convergent Poisson integral, so
  Lemma 3.1 costs e^{Ck} and not e^{Ck log M}; (iii) the gain: the Taylor error e^{-14N} beats the loss Lam^{3N} = e^{10.92N} of the polynomial inequalities, relative to e^{-2m}; the errors along the chain of scales form a geometric series; (iv) the absolute error e^{-2M+14N} comes only from |S-S°|.
* Order of the constants: K_1, C_16, C_17, C_P, then M_0; for Q: c_Q after C_P. No numerical computation was used. The second reading was my own.
