Curated by Paata Ivanisvili

# At a maximum of the Gaussian density the s-Riesz field may point inwards: Conjecture M is false for s=2,3,... and near these values (constructor E)

30 December 2026, version 2: the text of 08:38 AM PT (`constructor_X_audited.md`, called constructor_E_M.md in other texts) with all fixes of the hostile audit (`audit_hostile_X.md`, Issues 1 to 9), carried out by the integrator. Status: (a), (b) proved, hostile audit VALID WITH FIXES, blind reconstruction PROVED at level 1 with another example; (c) proved twice, by the auditor (Section 2) and by the blind reader; numerical check for s=2, n=3 (Section 3).

## 0. Statement
1<s<n, nu>=0 on R^n, Theta(z,t)=(2 pi t)^{-s/2} int exp(-|x-z|^2/2t)dnu(x), K(x)=x|x|^{-s-1}, I(nu;t_0)=int int K(x-y).x exp(-|x|^2/2t_0)dnu(y)dnu(x) (principal value: the limit T->oo of (1/2)int int_{|x-y|<T}K(x-y).(X(x)-X(y))dnu dnu, X(x)=x exp(-|x|^2/2t_0). For the measures below the limit exists by symmetry. For a general nu with nu(B(x,r))<=Lambda r^s and with the maximum at (0,t_0) we have int X dnu=0; then replace K(x-y) by K(x-y)-K(-y)1_{|y|>1} for |x-y|>1. This converges absolutely and gives the same number for the measures below.)
**Conjecture M** (constructor_D6.md, Section 7; the same as conjecture (N) of Z in LOG_common.md; in 7.10 of the first text it is reported as false for s=2,4,8, by a numerical test with a smeared plane): if Theta(z,t)<=Theta(0,t_0) for all z in R^n, t>0, then I(nu;t_0)>=0.
> **Theorem X.** (a) Let p be an integer, 2<=p<=n-1. For s=p Conjecture M is false: there is a measure nu for which Theta attains its maximum, and I<0 at every maximum point (z_0,t_0) (I is defined with the centre z_0 in place of 0). In both parts nu(B(x,r))<=C r^s for all balls; in (a) also nu(B(x,r))>=c r^p for x in supp nu. [(a): two Lipschitz graphs with densities between 1/4 and 1. (b): let the centre have the first component x, |x|=R. For r<=R/2 the mass is <=C r^p(1+R^2)^{-tau/2}<=C r^{p-tau}; for r>=R/2 it is <=C int_{|x|<3r}|x|^{-tau}dx<=C r^{p-tau}.] (b) For every such p there is tau_p>0 such that the same is true for p-tau_p<s<p. (c) The same is true for p<s<p+tau_p, s<n.

*In words.* If a p-plane is split into two sheets at distance h in a small spot, the self-repulsion at distances <h is halved there. This is a pressure deficit of first order in h, and the surrounding matter is pushed into the spot. The Gaussian density changes only by O(h^2), so a density bump of size O(h^2) makes the spot the densest place.
*Consequence.* No proof of "no nice zero field exists" for all non-integer s can go through Conjecture M alone; for d=3 it fails for s!=2 close to 2, on both sides. For s=1 the first order term has the good sign, so s near 1 is not excluded. The example is close to a plane; it does not contradict M inside a class of zero fields that are nowhere close to planes, but no reason for M in such a class is known.

## 1. Proof of (a)
Let R^n=R^p x R^{n-p}, e a unit vector of the second factor. For eta, H in C_c^oo(R^p), eta>=0, let nu_h be the sum of the images of (1/2)(1+h^2H)dx under x->(x,+h eta(x)e) and x->(x,-h eta(x)e). P_t is the heat semigroup, P_tf(z)=(2 pi t)^{-p/2}int f(x)exp(-|x-z|^2/2t)dx.
**1.1 The field, first order in h.** *Claim:* I(nu_h;t)=c_p h int eta(x)[|x|^2/t-(p-1)]exp(-|x|^2/2t)dx+O(h^2 log(1/h)), c_p=(1/2)|S^{p-1}|A, A=int_0^oo rho^{p-1}(1+rho^2)^{-(p+1)/2}drho.
*Proof.* Let g(x)=exp(-|x|^2/2t), X=xg. I=(1/2)int int K(x-y).(X(x)-X(y))dnu dnu. For h=0 this is 0. Pairs on the same sheet, the density factor h^2H, and the derivative of eta change the integral by O(h^2log(1/h)). For a pair of points on different sheets over x and y=x+w the vertical distance is b+O(h|w|), b=2h eta(x). Two sheets of density 1/2 give 2 x (1/4) of the following integral over x and w:
(i) *Tangential part:* (1/2)[(|w|^2+b^2)^{-(p+1)/2}-|w|^{-p-1}]w.(X(x+w)-X(x)) over w; the bracket is concentrated at |w|~b, so we may insert w.DX(x)w; the average over directions is |w|^2div X/p. With int_0^oo[1-(1+rho^{-2})^{-(p+1)/2}]drho=pA (partial integration) this is -(1/2)|S^{p-1}|A b div X(x).
(ii) *Vertical part:* (1/2)(|w|^2+b^2)^{-(p+1)/2}b^2g(x)+...; the integral over w is (1/2)|S^{p-1}|A b g(x).
So I=(1/2)int (1/2)|S^{p-1}|A b(x)[g-div X]dx+O(h^2log(1/h)), and g-div(xg)=(1-p+|x|^2/t)g. []
(For another centre z_0 in R^p replace |x| by |x-z_0|. The error is uniform for z_0 in bounded sets and t in compact subsets of (0,oo).)
**1.2 The density, second order in h.** Put Psi(z,t)=P_tH(z)-P_t(eta^2)(z)/(2t). For t>=t_1>0 and small h: Theta((z,y),t)<=Theta((z,0),t)=1+h^2Psi(z,t)+O(h^4), uniformly in z, with strict inequality for y != 0 (for y=ue the mean of exp(-(h eta-+u)^2/2t) over the two signs is exp(-(h^2eta^2+u^2)/2t)cosh(h eta u/t), and log cosh v<=v^2/2).
Suppose (A): supp H^+ lies in {eta>=2 eta_1}, eta_1>0; (B): Psi_*:=sup Psi>0, and Psi<=Psi_*/2 off a compact subset of R^p x (0,oo). *Then for small h Theta attains its maximum, and as h->0 all its maximum points converge to the set of the maximum points of Psi.* It remains to exclude small t. Let t<=t_1.
If H<=0 in B(z,delta_0), then Theta<=1+h^2P_tH(z)<=1+h^2||H||P(|N|>delta_0t^{-1/2})<1+h^2Psi_*/2 for small t_1. Otherwise eta>=eta_1 on B(z,2 delta_0) (delta_0 small), and there the mean over the two signs is at most (1/2)(1+exp(-h^2eta_1^2/2t))<=1-c min(1,h^2eta_1^2/t) for every u, because one of the numbers |u-h eta|, |u+h eta| is at least h eta; so Theta<=1+h^2||H||-(c/2)min(1,h^2eta_1^2/t)<1 for t<=t_1, if t_1 and h are small. []
**1.3 Choice of eta and H.** Let eta, H_1>=0 be radial and smooth, eta=1 on B(0,1), supp eta in B(0,2), supp H_1 in B(0,1), int H_1=1; u>=0 radial, continuous, supp u=B(0,1), int u=1. For large L and fixed delta in (0,1) let H_L=H_1-(1+delta)L^{-p}u(./L)(1-eta_2), eta_2 a cut-off function, eta_2=1 on B(0,1), supp eta_2 in B(0,2) (u smooth). So (A) holds for lambda H_L, lambda>0. Let q_L(z,t)=2tP_tH_L(z)/P_t(eta^2)(z).
As H_L<=||H_1||eta^2, q_L<=2||H_1||t. For t=L^2tau, z=L zeta, L->oo: L^{-2}q_L->Q(zeta,tau)=(2 tau/int eta^2)[1-(1+delta)G(zeta,tau)], G=int u(y)exp(-|y|^2/2tau+y.zeta/tau)dy. G(.,tau) is even and convex, so Q(.,tau) is maximal at zeta=0; G(0,tau) increases from 0 to 1, so tau(1-(1+delta)G(0,tau)) is positive for small tau, negative for large tau, and has a positive maximum; Q is negative for large |zeta| or large tau. The same holds for q_L, uniformly in L: q_L(L zeta,L^2 tau) has the sign of J_1-(1+delta)J_2, J_1=int H_1(x)exp(-|x|^2/2t+x.z/t)dx, J_2=int u(y)(1-eta_2(Ly))exp(-|y|^2/2tau+y.zeta/tau)dy. Let F(r) be the mean of exp(r omega.e) over the unit sphere; it increases with r. All functions are radial, so J_1<=F(|zeta|/(L tau)) and J_2>=F(|zeta|/(L tau))int_{|y|>2/L}u(y)exp(-|y|^2/2tau)dy. The last integral tends to 1 for L, tau->oo; so q_L<0 for tau>=tau_0, L>=L_0 and all zeta. For tau<=tau_0, L>=8: J_1<=exp(|zeta|/(L tau)) and J_2>=c_u exp((|zeta|/4-1/2)/tau), c_u=int of u over {|y|>1/2, y.zeta>|y||zeta|/2}>0; so q_L<0 for |zeta|>=Z_0.
Hence S_L=sup q_L is comparable to L^2, it is attained, and at all points with q_L>=S_L/2 we have t>=cL^2 and |z|<=CL; at the maximum points |z|=o(L). Let lambda>1/S_L be close to 1/S_L. Then Psi=P_t(lambda H_L)-P_t(eta^2)/(2t)=(P_t(eta^2)/2t)(lambda q_L-1) is positive only near the maximum points of q_L; so (B) holds, and all maximum points (z',t') of Psi satisfy t'>=cL^2, |z'|<=L/C_1, C_1 as large as we like.
On supp eta, |x-z'|^2/t'<=(2+L/C_1)^2/(cL^2)<(p-1)/2 for large L and C_1, because p>=2. By 1.1 (with the centre z_0->z', t_0->t') I(nu_h;z_0,t_0)<=-c(L)h+O(h^2log(1/h))<0 for all maximum points and small h. []

## 2. Proof of (b) and of (c)
*s=p-tau.* Fix h, nu_h as in (a), M_h=max Theta>1. Let nu'=(1+|x|^2)^{-tau/2}nu_h, x=the component in R^p. Up to the constant factor (2 pi)^{tau/2} the Gaussian density with exponent s is t^{tau/2}(2 pi t)^{-p/2}int exp(-|X-Z|^2/2t)dnu'. For the plane (h=0) it is at most t^{tau/2}P_t(|.|^{-tau})(0)=E|N|^{-tau}=1+O(tau) for all z, t. The difference of nu_h and the plane has bounded support; so for tau->0 the density of nu' converges to Theta locally uniformly, and off a compact subset of R^n x (0,oo) it is at most 1+C tau+3(M_h-1)/4 (for small t use t^{tau/2}<=1 and 1.2).
So the maximum points converge to those of nu_h, and I converges to its value for nu_h, which is negative. (Near the diagonal |x-y|^{1-s}<=|x-y|^{1-p} for |x-y|<=1, so dominated convergence applies. If I>=0 at some maximum point for a sequence tau->0, a limit point would be a maximum point for nu_h with I>=0.) (Far masses: the density is not constant, but its odd part about x at distance r is O(tau|x|/r), so they contribute O(tau).) []
*s=p+tau.* The first version of this text had only a sketch here. The following proof was written by the hostile auditor (Section 4 of `audit_hostile_X.md`; P_t, η, H, h, ν_h, Θ, K, I as in the text; K_s, I_s for the exponent s) and has been read by the integrator. A second, independent proof, with one density in C_c^oo(R^n) for all |s-p|<tau, is Proposition 5 in `blind_reconstruction_X.md`.

*What is missing in the sketch.* (i) The growth ν(B(x,r)) ≤ Cr^s with C independent of τ. (ii) Small t: 1.2 uses that the profile in the direction e is Gaussian (log cosh v ≤ v²/2, t^{τ/2} ≤ 1); after the convolution it is not, and t^{−τ/2} ≥ 1. (iii) For n = p+1 the only normal direction is e, so the smeared sheets overlap. (iv) The maximum points need not lie on ℝ^p. (v) Near the diagonal |x−y|^{1−s} is not dominated by |x−y|^{1−p}; one needs (i). All this can be repaired:

**Theorem X (c).** *Let 2 ≤ p ≤ n−1. There is τ_p > 0 such that the statement of (b) is true for p < s < p+τ_p, s < n.*

*Proof.* Take η, H, h, ν_h as in (a) (Section 1), with h²‖H‖ ≤ 1/4, M = max Θ > 1, a = hη_1. Let 0 < τ ≤ 1/2, s = p+τ < n, let κ be the probability measure (τ/2)|w|^{τ−1}dw on [−1,1] (so κ(|w|<r) = r^τ), and let ν^τ be the image of ν_h⊗κ under (X,w) → X+we. (For n = p+1 there is no other normal direction than e; for n > p+1 the direction e is as good as any other.) C is independent of τ.

*(1) Growth.* For fixed x the w with (x,±hη(x)+w) ∈ B(Z,r) form an interval of length ≤ 2r, and κ of such an interval is ≤ min(1,r)^τ, because the density is even and decreasing in |w|. So ν^τ(B(Z,r)) ≤ Cr^p min(1,r)^τ ≤ Cr^s.

*(2) Density.* Let f_t(v) = t^{−τ/2}∫e^{−(v−w)²/2t}dκ(w) and Θ^τ(Z,t) = (2π)^{τ/2}(2πt)^{−s/2}∫e^{−|X−Z|²/2t}dν^τ(X). For Z = (z,ue+y'), y' ⊥ e,

 (2.1) Θ^τ(Z,t) = e^{−|y'|²/2t} P_t[(1+h²H)·½(f_t(u−hη)+f_t(u+hη))](z).

f_t is even and decreasing in |v| (convolution of two such functions), and f_t(0) ≤ t^{−τ/2}∫_ℝ e^{−w²/2t}(τ/2)|w|^{τ−1}dw = 2^{τ/2}Γ(1+τ/2) =: m_τ = 1+O(τ) for **all** t > 0. For τ → 0 we have κ → δ_0, f_t(v) → e^{−v²/2t} and Θ^τ → Θ, locally uniformly on ℝⁿ×(0,∞). *There is a compact set Q ⊂ ℝⁿ×(0,∞) with Θ^τ ≤ m_τ(1+(M−1)/2) off Q for all small τ:*
 – t ≥ T: Θ^τ ≤ m_τ(1+h²‖H‖_{L¹}(2πt)^{−p/2}).
 – t ≤ t_2 and H ≤ 0 on B(z,δ_0): Θ^τ ≤ m_τ(1+h²‖H‖P(|N| > δ_0t^{−1/2})).
 – t ≤ t_2 and η ≥ η_1 on B(z,2δ_0) (by 1.2 one of these two cases occurs): for x in this ball one of the numbers |u∓hη(x)| is ≥ a. Splitting κ at |w| = a/2 gives, for t ≤ min(1,a²/4), f_t(a) ≤ t^{−1/4}e^{−a²/8t}+(τ/2)(2π)^{1/2}(2t^{1/2}/a)^{1−τ} ≤ t^{−1/4}e^{−a²/8t}+2τ, which is ≤ 1/4 for small t_2 and τ. So Θ^τ ≤ (5/4)[½(m_τ+¼)+m_τP(|N| > 2δ_0t^{−1/2})] < 1.
 – t_2 ≤ t ≤ T and |Z| large: e^{−|y'|²/2t}, f_t(u∓hη) ≤ t^{−τ/2}e^{−(|u|−h‖η‖−1)²/2t} or P_tH(z) is small.
As max_QΘ^τ → M, for small τ the maximum of Θ^τ is attained, and its maximum points converge to maximum points of Θ (they need not lie on ℝ^p).

*(3) Field.* F(X) = (X−Z)e^{−|X−Z|²/2t}, (Z,t) = (Z_τ,t_τ) → (z_0,t_0); χ_R = χ(·/R) a radial cut-off in x−y ∈ ℝ^p.
 – Far part: for every X ∈ supp ν^τ, |∫(1−χ_R(x−y))K_s(X−Y)dν^τ(Y)| ≤ C/R, because for the plane part dy⊗κ the component along ℝ^p is exactly 0 (odd in x−y), the component along e is ≤ C∫_{|w|>R}|w|^{−s−1}dw, and ν^τ−dy⊗κ has bounded support and total variation ≤ C.
 – Near part: ∬_{|X−Y|<r}|K_s(X−Y)·(F(X)−F(Y))|dν^τdν^τ ≤ C sup_X∫_{|X−Y|<r}|X−Y|^{1−s}dν^τ(Y) ≤ CΣ_k(2^{−k−1}r)^{1−s}(2^{−k}r)^s ≤ Cr by (1).
 – Rest: bounded continuous integrand, rapidly decreasing in X; ν^τ → ν_h vaguely with uniform growth bounds.
Let τ → 0, then r → 0, R → ∞: I_s(ν^τ;Z_τ,t_τ) → I_p(ν_h;z_0,t_0) < 0. By compactness I_s < 0 at all maximum points for small τ. ∎

*Consequence.* With (b): there is τ_p > 0, depending only on p (the example lives in ℝ^{p+1}; further coordinates only lower the density), such that Conjecture M is false for all s < n with |s−p| < τ_p.

## 3. Numerical check [numerical]
Programs code_X/maxdensity_two_sheets.py, code_X/maxdensity_two_sheets_scan.py; the hostile auditor obtained the same values with his own programs (code_audit_X/), with differences up to 5*10^{-5}. s=2, n=3, h=eps, eta=(1-r^2)_+, H=lambda(e^{-r^2/2a}-g(a/b)e^{-r^2/2b}). Exact quadrature for Theta and I (no expansion); the flat plane gives I=2.2e-9.
| a, b, g, lambda | eps | t_0 (maximum at z=0) | Theta(0,t_0)-1 | best value on the grid with z != 0 | I | first order prediction |
|---|---|---|---|---|---|---|
| 0.2, 0.6, 1.2, 4.5 | 0.02 | 0.4995 | 1.582e-5 | 1.552e-5 | -0.02494 | -0.0317 |
| 0.2, 0.6, 1.2, 4.5 | 0.05 | 0.5007 | 9.747e-5 | 9.567e-5 | -0.03809 | -0.0794 |
| 0.2, 0.6, 1.2, 4.5 | 0.10 | 0.5051 | 3.701e-4 | 3.635e-4 | +0.00037 | -0.1607 |
| 0.15, 1.2, 1.5, 3.2 | 0.10 | 0.5423 | 4.949e-4 | 4.888e-4 | -0.01309 | -0.1758 |
(Far from the origin Theta-1->0 from below. The grid: t from 0.0015 to 60, z from 0 to 3.) The second order terms are positive and win for large eps; this is why a search with few smooth blobs does not find the example.

## 4. What remains of the idea [heuristic]
(i) A functional that sees the splitting at first order: the truncated potential int|x-z|^{1-s}w(|x-z|/t^{1/2})dnu instead of the Gaussian density. For the pure kernel |x|^{1-s} and perturbations of a plane (sheets at distance b(x), density f) the first order terms of I and of the maximum condition cancel exactly [the auditor: right if b(0)=0; for b(0)!=0 the left side is infinite to first order]: int R.(s-1)x|x|^{-s-1}dnu=int(V(0)-V(x))|x|^{-s-1}dnu(x)+second order. This is the one-centre form of the teams G, R, S3; it is positive only for min(s,n-s) not too large.
(ii) For large s, s not near an integer, the same mechanism should also destroy Conjecture M: the pressure deficit in |x|^2<s-1 is larger by a factor s^{1/2} than the outward force of a slab V_m x [-l,l] with maximal density at its centre. Not computed.
