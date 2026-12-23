Curated by Paata Ivanisvili

# Riesz square-function identity for all pairs (s,d): constructor A (WORKING NOTES, started 21 December 2026, 21:04 PT; last save 23:50 PT)

STATUS: CLOSED, not finished and never audited (note of 22 December 2026, 21:36 PT). The work went on in `targets/riesz-null-forms-integer`, and its `AUDIT.md` has the verified range: (s,d) has a positive form for min(s,d−s) ≤ 14 in every dimension, for all real s if d ≤ 57 and for all integers s if d ≤ 59. The results below (s ≤ 5 in every dimension; d = 12; s ≤ s_d + 2 for d ≥ 13) lie in this range. A form for all pairs does not exist: there is none if s ≥ 62 and d−s ≥ 36, or if s ≥ 32 and d−s ≥ 60 (Theorems 4–6 there). The notes below are unchanged.

## STATE NOTE (22 December, 00:16 PT)
- PROVED (algebra checked by computer algebra; write-up pending): s=5 and every d>=6 has a positive form (N1-N3 and part (a) below).
- NUMERICAL: the null-form linear programme is feasible in all bad pairs tried so far (coordinator: d<=30); own family: d=12, 13 for all s; d=infinity for s=4,5,6,8.
- OPEN: a proof for all pairs; a rigorous proof for non-integer s in the bad range.
- An own mistake to avoid: a pure null form can never be strictly positive, so an "exponential scale" (max-plus) test does not decide existence.

## Working notes (to be replaced by the final report)

### Notation (null-form family found by the auditor of the first target, pushed further by the coordinator; re-derived here)
P=|x-y|^2, Q=|x-z|^2, R=|y-z|^2, H=(s+1)/2, Delta=(d+2)/2, x_l=(l-1)/2, y_l=(l+d+1)/2, eta=tau/2,
G_u=Gamma(x_l+u+i eta)/Gamma(y_l-u-i eta), c(n)=Gamma(Delta-n)/Gamma(n-1) (c(1)=0), E(u,v)=c(u+v) Im(conj(G_u) G_v).

N1. (null forms) L_x := P d_P - Q d_Q + (P-Q) d_R  (generator of y->e^{h/2}y, z->e^{-h/2}z about x=0; it is d/dt on the cylinder PQ=1, t=log(p/q)... P=e^t).
For every fully antisymmetric function lam(P,Q,R): B^lam_x(y,z):=L_x(R lam) is symmetric in y,z and Sym B^lam=0 identically.
Proof: Sym = R L_x lam - Q L_y lam + P L_z lam + lam[(P-Q)-(P-R)+(Q-R)], and R L_x - Q L_y + P L_z = 0 as a first order operator (coefficients of d_P, d_Q, d_R vanish). [proved]
N2. (multipliers) the half kernel P^{-H+u}Q^{-H+v}R^{1-(u+v)} has multiplier pi^{d/2} c(u+v) G_u conj(G_v) (Riesz composition formula, valid for 1<u+v<Delta, otherwise by continuation; u+v=1 is a pure power, multiplier 0).
lam=antisym(P^{-H+u}Q^{-H+v}R^{-H+w}), u+v+w=H, gives +-2 tau pi^{d/2}[E(u,v)+E(v,w)+E(w,u)];  the good kernel B0 gives 2 tau pi^{d/2} E(0,H).
N3. recursion G_{u+1}=m_u G_u, 4 m_u = X+(2u-1)(d-1-2u)+i tau(d-4u), X=lambda_l+tau^2, lambda_l=l(l+d-2).

### (a) s=5, every d>=6  [algebra verified by sympy, code_A/s5_exact.py]
B0 plus the null form of (0,1,2) (coefficient 1) has multiplier 2 tau pi^{d/2} * Gamma(D)|G_0|^2 (tau/2) D (1/4)[(X-1)^2+2(d-2)+2 d tau^2] > 0, D=(d-4)/2.
Physical space: on the cylinder the total is -Phi_tt with Phi=4c^2/R-2c log R, R=2cosh t-2c (verified), i.e. Phi=sum (2c)^n Phi_n, Phi_1=-log(2cosh t), Phi_n=(n/(n-1))(2cosh t)^{-(n-1)}: positive definite in every dimension.

### (b) ONE-STEP LOWERING (found 00:25 PT; independently of the audit lead that the coordinator relayed at 00:14)
Triple (0,1,H-1), coefficient kappa=(d-2s+2)/d. Since c(1)=0, G_1=m_0 G_0, G_H=m_{H-1} G_{H-1}:
  E(0,H)+kappa[E(0,1)+E(1,H-1)+E(H-1,0)] = Im( conj(G_0) G_{H-1} Z ),  Z = c(H)[m_{H-1}+kappa conj(m_0)] - kappa c(H-1),
and with c(H-1)/c(H)=(d-s+1)(s-3)/4 the imaginary part of Z vanishes identically for this kappa:
  Z = c(H) (d-s+1) (X+(s-2)^2) / (2d) > 0,   X = l(l+d-2)+tau^2.
Hence  multiplier(B0_s + kappa N_(0,1,H-1)) = [Z/c(H-1)] * multiplier(B0_{s-2})   (same l, tau, d), Z/c(H-1)>0 for s>3.
[algebra: sympy, code_A/lowerK.py, lower2.py; numerics: code_A/lower.py, 400 random cases, relative error 1e-17]
CONSEQUENCE: positivity (with condition (iii)) holds for every pair (s,d) such that (s-2,d) is good in the sense of the first target:
all 1<s<=5 in every dimension (N041 for non-integer s in (3,5) and N046/N050/N037 for n=4,5, all d), all of d=12, and for d>=13 all s<=s_d+2.
Not covered by one step: s_d+2 < s < d-s_d (e.g. d=13: 6.58<s<8.42).
Two steps with Z real: unique coefficients (also with all triples i+j<=3), but then Z(X=0)<0 for large d. So "Z real" is too rigid for two steps.

### odd s = 2H-1 (H integer), integer triples: total/|G_0|^2 is a polynomial in (X,tau^2) (code_A/odd_cert.py)
s=7 (H=4), only triple (0,1,3), weight k; after division by (d-6)/256 * tau:
X^3 (k+2) + X tau^2 (d^2 k-2d^2+24d-32) - X^2 (6dk-12d-19k+58) + tau^2 (4d^3k-4d^3-31d^2k+54d^2+64dk-136d-32) - X(15d^2k-14d^2-100dk+112d+157k-230) + (4d^3k-4d^3-47d^2k+70d^2+170dk-284d-175k+290).

### Earlier results of this file (own family, before switching)
- multiplier formula for |x-y|^{-s-k} int |z-x-lam(y-x)|^{-(s-k)} d eta(lam) checked by direct integration (30 cases, ratio 1.0000).
- fractional planes: every admissible B has b_l(0)=0 for even l.
- [numerical] B0+eps B^{(k)} with one k in (2,3) is positive for d=12 (k=5/2, eps in [0.0025,0.055], all s in [3,9]) and d=13 (k=2.35, eps in [0.028,0.054], all s in [3,10]).
- [numerical] LP with polynomial functionals: s=d/2 feasible with fine-grid validation for d<=18; within solver tolerance for d<=28.
- [numerical] d=infinity (one kernel for all d): feasible for s=4,5,6,8 with richer families.
