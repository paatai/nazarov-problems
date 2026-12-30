Curated by Paata Ivanisvili

# Hostile audit of the texts in n045_ZD7_audit_version/ (Theorem Z1, Corollary Z2, Theorem N, Lemma 6.1)

Texts: constructor_E_Z.md (md5 3a2176cfeb44f4b5e8951b800dce9bf7) = [Z]; constructor_D6_v2.md (e3da28be53fa7833fe71ba79a549a01c) = [D6]; constructor_D7.md (f04fc8effe7f9605a68de60688c19b88) = [D7]. Started 30 December 2026, 11:42 Pacific time. STATUS: FINAL, 12:15 Pacific time.

## 0. Verdicts
| Statement | Verdict | Main point |
|---|---|---|
| [Z] Lemma 1.1, 1.2 (compactness, choice of T, c_1) | VALID | uniform growth, density 1 forced by the maximum property |
| [Z] Lemma 2.1 (energy of the heights) | VALID | excludes thick planes |
| [Z] Lemma 2.2 (decay 4/5), 2.3 | VALID | no loss of compactness; degree <1.9; T=oo gives flat |
| [Z] Sections 3, 4, Lemma 4.1 | VALID | one-sided bound + mean = L^1 bound |
| [Z] Section 5 (splitting, signs) | VALID | reference for (5.1) is missing in [D6] v2: Lemma E (fix Z-1) |
| [Z] Section 6 (small scales), Lemma 6.1 | VALID | error h^{3/2}=T^{-6/5} |
| [Z] Section 7 (R_2, R_3) | VALID | no mixed moments, C<=1 |
| [Z] Section 8, Theorem Z1 | **VALID** (fix Z-1) | s=k is really forced; order of constants without circle |
| [Z] Corollary Z2 (a), (b), (c) | **VALID** | consistent with N041, N045, N052; no new pair (s,d) |
| [D6] v2 Lemma B1 | VALID | unchanged |
| [D6] v2 Theorem C, steps (1), (2) (and (3)) | **VALID WITH FIXES** (D6-1, D6-2) | the extension of (Z) to Gaussian fields was lost in version 2; status sentence on (M*) wrong |
| [D7] Theorem N | **VALID WITH FIXES** (N-1, N-2) | for every fixed pair (r,W) there is s_0(r,W); d>=3s; pairs depending on s are not excluded; condition delta>1/2 can be dropped |
| [D7] Lemma 6.1 | **VALID** | n = dimension of the space |

## 1. Theorem Z1, step by step
Every line of Sections 1 to 8 of [Z] was rederived. Result: **no gap in the proof**; one dangling reference (fix Z-1), some cosmetic points.
**Order of the constants (no circle):** (k,d) -> beta=4/5 -> omega_0 (Lemma 2.2, 2.3) -> c_1 (Lemma 1.2) -> T, C_0 (2.3), c_0, C_3, C_4 (6.1) -> C in (8.2) (independent of tau_0, tau_1) -> eta -> tau_0, tau_1 -> index j.
| Step | What I checked | Result |
|---|---|---|
| (1.1), (1.2) | nu(B(z,r))<=(e/s)^{s/2}r^s<=e^{1/2}r^s; e^{L/2}-1<=L for L<=1; case delta<0 | correct |
| (1.3) | tr M=delta+h_G^2, M>=0 because C<=1 | correct |
| scaling | (nu_r)_{r'}=nu_{rr'}, b_{nu_r}(z,t)=b_nu(rz,r^2t) | correct |
| Lemma 1.1 | limit lives on V, density rho_0<=1 a.e. (Lebesgue points), Gaussian mean 1, so rho_0=1; tails uniform for s_j<=k+1/100. So "kappa_k small" gives closeness to V **with constant density**, only through compactness and the maximum property | correct |
| 1.2, Lemma 1.2 | r^{abs(delta)}=1+o(1) for r<=T because T<=1/abs(delta); Delta>=-o(1), so both terms are small; c_1 depends on omega_0 only | correct |
| Lemma 2.1 | K.psi=abs(x-y)^{-s-1}(p-p').psi since psi is orthogonal to W; identity and absorption (1/2, 2) recomputed: factor 1/8; far part: exponent -2s-4+k+3+beta+s=-1/5+delta<0 | correct |
| Lemma 2.2 (1)-(4) | weak limit vF with v in L^2(w); K_1 part <=C m^{1+1/s}; normal force of the flat limit c_k x_nor/abs(x_nor) for abs(x_nor)>=rho/4 (K_1, K_2 radial cut-offs); means A_rho; passage to (2.2) with the tail exponent -2s-4+k+3+beta | correct |
| Lemma 2.2 (5)-(7) | test functions with Fourier transform 0 near 0; degree<(3+beta)/2=1.9, so affine; minimality for all t gives v orthogonal to affine maps, v=0; r_*^{1+beta}=r_*^{9/5}<r_*^{8/5} | correct |
| 2.3 | T=oo: delta=0, H(nu)=0, W contains 0 and C=projection, so W=V, nu=F; decay (2.3) by comparing planes at scales r, 2r | correct |
| (3.2), (3.3) | sum over dyadic balls; exponent (delta-1)/2-k/2-1=-(s+3)/2; th(x,tau)<=C th(x,tau') for tau<=tau'<=4tau | correct |
| (4.1)-(4.4) | semigroup, one-sided bound + mean gives L^1 bound; t_0-tau>=3.5 gives the weight e^{-abs(x')^2/7}; delta<0: 1-2^{-abs(delta)/2}>=abs(delta)/4, so abs(delta)<=C h^2 | correct |
| Lemma 4.1 | 8^{-k/2} int psi d(.,1/8); variances 1/alpha-1/8<3 for alpha>=1/3 | correct |
| (5.1)-(5.6) | absolute convergence for tau->0, oo; J[lambda,F]=0; completing the square; own numerics (`z1_algebra.py`): (5.3), (5.4) to 1e-10; boundary terms of the partial integration vanish also for delta<0 | correct |
| leading term | own test on nu=c abs(x)^{-delta}H^k (maximum at 0, not a zero field), k=2, 3: integral/(1-delta)P=0.96, 0.975, 0.983 and 0.970, 0.980, 0.985 for delta=0.1, 0.05, 0.025 (`z1_leading.py`) | confirmed |
| (6.1), (6.2) | A_tau (numerics to 1e-10), deconvolution at time tau/2 (variances 1/(1+tau), 1 > 1/2), only th(x,tau) appears, C_4>=2C_3, bracket >=0 by C_3 tau>=tau/2 | correct |
| Lemma 6.1 (a) | Bi(nu,nu)=Bi(nu,F)-Bi(F,gamma)+Bi(gamma,gamma); positive definite part; determinants tau-3tau^2/16 etc. (numerics); Sig=O(tau): the operator depends smoothly on tau^{1/2} and the function vanishes to second order | correct |
| Lemma 6.1 (b) | En is non-increasing in sg (Fourier); steps 4^l tau with th'(4^l tau)<=C h^2(4^l tau)^{-1/2}; loss C tau_a only at the scale h | correct |
| 6.2 | the exponents: h^{3/2} (from tau about h), h^2 log(1/h), h^{1/2}log(1/h)E, h^{2-4abs(delta)}<=h^{3/2} | correct |
| 7.1-7.3 | no mixed moments (C block diagonal), abs(M)<=C E; expansion in tau^{-1/2}; linear term in x_nor pairs only with y_nor on supp nu; covariance (1,1;1,1+tau)-tau_0/8>0 (numerics) | correct |
| Section 8 | P>=c Delta(t_0)_+, P>=c delta (delta>=0), P>=-C T^{-8/5} (delta<0, by abs(delta)<=C T^{-8/5}); (A), (B1), (B2); 6/5>1 is what is needed: any decay rate >2/3 in (2.3) would do | correct |
**Is s=k really forced?** Yes: if delta != 0, then T<=1/abs(delta)<oo, and P+S>=c/T against P+S<=C T^{-6/5}. For s<k the term P>=c delta says that the unavoidable loss of density at large scales pushes outwards; for s>k the maximum property at t=1/2 gives abs(delta)<=C h^2=C T^{-8/5} (the measure must be thick), so T<=C abs(delta)^{-5/8} is much smaller than 1/abs(delta): case (A) cannot occur, and (B1), (B2) give the contradiction.
**Why thick planes do no harm.** Two sheets at the distance h would give an error of first order h, much larger than 1/T. They are excluded by (3.2): the energy of two sheets is about h, but zero fields satisfy the bound C h^2. So the equations for normal fields (Lemma 2.1) are essential; for measures that satisfy only the one matrix identity of [D6], Section 5, nothing like Theorem Z1 is claimed.

## 2. Corollary Z2, consistency with the sheets N041, N045
**Compactness for s_j->s.** Theta(0,1)=1 and the maximum property give nu_j(B(x,r))<=2r^{s_j} for all balls: the growth constant is uniform. So (i) a subsequence converges weakly; (ii) Gaussian integrals have uniform tails, hence Theta_{nu_j}(z,t)->Theta_nu(z,t) for all (z,t), Theta_nu(0,1)=1: no mass is lost at infinity, nu != 0, and the maximum stays at (0,1); (iii) the matrices C(nu_j) converge, so kappa_k(nu_j)->kappa_k(nu); (iv) (Z) passes to the limit: correct psi by a small multiple of a bump, pairs with abs(x-y)<rho give <=C rho (int_{abs(x-y)<rho}abs(x-y)^{1-s_j}dnu_j<=C rho uniformly for s_j>=1+c), points abs(y)>R give <=C/R, and K_{s_j}->K_s uniformly off the diagonal. All correct.
**(a)** If (Z*)_{k,d} holds and nu_j != 0 are zero fields with s_j->k, s_j != k, then the limit is flat, kappa_k(nu_j)->0, and Theorem Z1 gives s_j=k: contradiction. VALID. "N045 holds for these s" follows from [D6] v2, Theorem C(a). **(b)** VALID: integers by (a) (every integer in (1,d) satisfies 2<=k<=d-1), non-integers by (ii). **(c)** VALID, it is Theorem Z1.
**Contrapositive (useful form):** zero fields with s_j->k, s_j != k, would produce a zero field of the integer exponent k with a density maximum that is *not flat*.
**Consistency.** On N052 all statements near integers are statements of non-existence: Theorem V (d-1-eta<s<d-1) and Jaye-Nazarov (d-1<s<d) agree with (a) for k=d-1, where (Z*) is known (Theorem 1' there); Theorem IV (n<s<n+eta(n,d)) agrees with the conclusion of (a). For the non-integer pairs settled on N041, N045 the conclusion "N045 holds" is known already. According to the sheets (Z*)_{k,d} itself is not known for 2<=k<=d-2, also not for the settled pairs, so Z2(a) adds no pair (s,d). No contradiction found. N041 (uniform constants) does not follow from Z2, and the text does not claim it.

## 3. [D6] version 2
| Item | Result |
|---|---|
| Lemma B1 | VALID (unchanged; rederived in the first audit) |
| Theorem C, step (1) | VALID; "compactness of this class" is still without proof or reference (text in fix D6-2) |
| step (2) | VALID: for s not an integer (Z)_{s,d} holds if and only if there is no nice zero field; upper density 0 and Mattila, Theorem 6.9 give N045 |
| step (3) | VALID; Preiss' theorem with the normalization r^{-n} should get the short proof of the first audit (fix D6-2) |
| "for zero fields I(nu)=0" (Section 5) and "(Z) extends to X" (used in [Z], (5.1)) | true, but **the proof has disappeared**: in version 1 it was step (2) of Theorem C, in version 2 step (2) is something else. Fix Z-1 |
| Remark 2 (other densities) | needs phi continuous on R^d minus {0}; for general phi the supremum need not be attained by the limit |
| Section 5.1, ledger | the sentence "for the open pairs with s<30 or d-s<30 it is not decided" is wrong: (40,60), hence all integers s>=40, d-s>=20, is also refuted in the first audit with the same rigour; fix D6-1 |

## 4. Theorem N
**Quantifiers.** For every pair (r,W) (r, W>=0 bounded, integrable, not 0, W->0 at +oo, W=O(e^{delta l}) at -oo, delta>1/2) there is s_0(r,W) such that for all integers s>=s_0 and all d>=3s there is nu=nu(s,r,W). So: *no pair fixed in advance works for all (s,d)*. Not excluded: pairs (r_s,W_s) that depend on s (the constructor says so in Remark 3), codimensions d-s<2s, and a fixed pair for s<s_0. The s_0 of this proof is very large (much larger than e^{A+L}); for a special pair the failure can start earlier (Gaussian pair: s about 20 to 30, first audit; the profile of 4.4 of [D7]: thousands, by the constructor's numerics). In particular Theorem N does not exclude the method for any given pair (s,d) of the open range.
| Step | What I checked | Result |
|---|---|---|
| (a) h=1 | P_t1_Gamma=1/2+2(..)(..)<=1/2+a/pi; convexity on [0,alpha]^3; rays from 0 hit faces whose vertices have F<=1.34; numerics: max F=1.5, (3/2-F)>=0.16 min(1,sum a) | correct |
| (b) | Theta(z,t)<=H(t)Theta^{h=1}(z,t)+C_K s^{-1/2}abs(z)^2/t; the second derivative in a direction e depends on a projection of N to <=4 dimensions, the rest is chi^2 with density O(s^{-1/2}) | correct (N-4) |
| (c) | constants: C' depends on r only; abs(z)^2<=C eps t at every maximum; window for t*; comparison with z=0 inside the window | correct; for t outside the window and z != 0 one more line is needed (N-1) |
| own, cross | formula rederived from K=c int z tau^{-(s+3)/2}e^{-abs(z)^2/2tau}dtau | correct |
| (d) | c_0=0.441 (numerics), independent of s and t | correct |
| (e) | density of abs(x+sqrt(tau)N)^2 at 1; int dtau/tau over the peak =(zeta s)^{-1/2}; int own_+dt/t<=C | correct, but the displayed majorant is not integrable for tau->oo (N-2) |
| (f) | E_t abs(x)^2e^{-abs(x)^2/2tau}=st(1+t/tau)^{-s/2-1}; cross<=C s^{1/2}exp(-c min(st/tau_2,s)) | correct; numerics: 2cross=14, 8.5, 1.0, 0 at log(t/tau_2)=-8, -6, -4, -2 for s=200 |
| (g) | order eps -> A, L -> s; s^{1/2-delta}->0 | correct |
**Free strengthening (own proof): the condition W=O(e^{delta l}), delta>1/2, can be dropped.** Let in addition h=0 on [0,R_0), log(R_1^2/R_0^2)=B, tau_0=R_0^2/s. In the middle the loss of D(0,t) grows by rho(B) only; H=0 for t<tau_0 only lowers D(0,t) for small t; for abs(z)^2<=C eps t and scales t'<tau_0/2 one has abs(z)<<R_0 for large s, so Theta(z,t')-Theta(0,t')<=e^{-cs tau_0/t'}min(1,abs(z)^2/t'), and the r-integral of this is <=e^{-c's}abs(z)^2/t, which the negative term of the middle scales absorbs; so (a)-(c) remain true (K is now C eps e^{L+B+C'}). For t<tau_0/2 own and cross are O(e^{-cs tau_0/t}); at R_0 the density jumps upwards, so the inner edge contributes <=0 to own; for t>=tau_0/2 cross(t)<=C s^{1/2}exp(-c s e^{-A-L-B})->0. Hence I<0 for every bounded integrable W>=0, W != 0, with W->0 at +oo. (With this the title of Section 5 is literally true for such pairs and d>=3s.)

## 5. Lemma 6.1 of [D7]
VALID. LU=0 (p=1-s: p(p+n-1)+(s-n)p=p(p+s-1)=0), LT=-((n-s)/y^2)T by differentiating LU=0, div G=((n-s)/y)T-T_y, LP/2=T LT+abs(grad T)^2+c(abs(D_z^2U)^2+abs(grad_z T)^2), abs(D_z^2U)^2>=(div G)^2/n, minimum gamma/(1+gamma)q^2 with gamma=c/n; the condition is gamma>=1/(n-s-1). Here n is the dimension of the space. For general nice nu the vector G is defined only up to a constant (limit along a subsequence); this is harmless, since L annihilates affine functions of z. Own test (`lemma61_check.py`, 20000 random measures for each of 4 pairs (n,s)): LP>=0 always for c=n/(n-s-1); for n=8, s=2 and 0.8c negative values occur, so the size of c matters.

## 6. Issues with complete fixes
**Z-1 (to be fixed, small: missing reference, needed for (5.1) and for "I(nu)=0" in [D6] v2).** Insert:
> **Lemma E.** Let nu be a zero field of exponent s in (1,d), a>0, X: R^d->R^d with abs(X(x))<=A e^{-a abs(x)^2}, abs(X(x)-X(y))<=A abs(x-y)e^{-a abs(x)^2} for abs(x-y)<=1, and int X dnu=0. Put Q_tau=∬(x-y).X(x)e^{-abs(x-y)^2/2tau}dnu dnu. Then int_0^oo tau^{-(s+3)/2}Q_tau dtau=0, and all integrals converge absolutely.

*Proof.* Let L(X)=(1/2)∬_{abs(x-y)<1}(X(x)-X(y)).K(x-y)dnu dnu+∬X(x).[K(x-y)1_{abs(x-y)>=1}-K(-y)1_{abs(y)>=1}]dnu dnu. The first integrand is O(abs(x-y)^{1-s}e^{-a abs(x)^2}); the bracket is O(abs(x)abs(y)^{-s-1}) for abs(y)>2abs(x)+2 and <=2 otherwise; so L converges absolutely, also if int X dnu != 0, and it is linear. For Lipschitz Y with compact support and int Y dnu=0, L(Y) is the left side of (Z), because the subtracted term integrates to 0 for every y. Let chi>=0 be a Lipschitz bump with int chi dnu>0, eta a cut-off function, X_T=eta(./T)X, v_T=int X_T dnu/int chi dnu->0. Then 0=L(X_T-chi v_T)=L(X_T)+O(abs(v_T)), and L(X_T)->L(X) by dominated convergence. So L(X)=0. Finally K(z)=c int_0^oo tau^{-(s+3)/2}z e^{-abs(z)^2/2tau}dtau; for tau<=1 symmetrization gives abs(Q_tau)<=C tau^{1+s/2}, for tau>=1 int X dnu=0 gives abs(Q_tau)<=C tau^{s/2}, and the same bounds hold for the integrals over abs(y)<R, uniformly in R. So Fubini on abs(y)<R and R->oo give L(X)=c int tau^{-(s+3)/2}Q_tau dtau. []
**Z-2 (cosmetic).** The equation (Z) and the property (Z*)_{s,d} of [Z] are called "zero field" and "property (Z)_{s,d}" in [D6] v2; add one line. The header of [Z] should quote version 2 (Lemma B1, Theorem C, step (1), Theorem C(a)) and Lemma E.
**Z-3 (cosmetic, Lemma 2.2 (2)).** Say K_1=chi K with an even scalar cut-off chi; then K_2(z-y) is parallel to z-y, and the terms with phi_0 have no normal component in the limit.
**D6-1 (to be fixed: status).** Ledger and Section 5.1: "(M*)_{s,d} is false for all integers s>=30, d-s>=30 and s>=40, d-s>=20; numerically also for d=80, 30<=s<=65, and for (24,72), (20,100), (60,75). Not decided in the open range: s<30, or d-s<20, or 30<=s<40 with d-s<30."
**D6-2 (small).** Insert the two short proofs of fix F5 of the first audit (n045_D6_audit_hostile.md, Section 7): weak compactness of the class of zero fields with constant Lambda, and Preiss' theorem for Tan_n with the normalization r^{-n}. In Remark 2 add "phi continuous on R^d minus {0}". In the definition of I(nu) add "for all x" after "for abs(y)>1 with K(x-y)-K(-y)" (also for abs(x-y)<1; this was fix F1).
**N-1 (small gap in (c)).** Add: "Let log t>log tau_3+C' and abs(z)^2<=C eps t. At least half of the r-mass belongs to scales t'>tau_3; there abs(z_j+sqrt(t')N)>R_3 with probability 1-o(1) (s->oo), so h<=1-eps and Theta(z,t')<=(1-eps)(3/2)+o(1) by (a). At the other scales Theta<=3/2. So D(z,t)<=(3/2)(1-eps/2+o(1))int r, less than D(0,t) in the middle. For log t<log tau_1-C' the same holds, since abs(z)^2<=C eps t is much smaller than R_1^2=s tau_1." (The text treats only z=0 there, and its constant K is not bounded for t->oo.)
**N-2 (small, (e)).** Add: "For s tau>=4 use that the density of abs(x+sqrt(tau)N)^2 at 1 is <=(2tau)^{-s/2}/Gamma(s/2)<=C s^{1/2}(e/(s tau))^{s/2}; so this range contributes e^{-cs}." (The displayed majorant tends to w tau^{-1/2}e^{-cs} for tau->oo, and int dtau/tau diverges.) For the jumps at R_1, R_3 points x lie on both sides; the same bound holds, with G(w)<=C e^{-cs zeta'/(w+zeta')} for w=1+zeta'>1.
**N-3 (cosmetic).** At the edge of the layers abs(log(t/tau_i))<=C s^{-1/2}log s the error is e^{-c log^2 s}, not exponentially small; this is enough.
**N-4 (cosmetic, (b)).** Add: "for a unit vector e condition on the projection of N to span(e,e_1,e_2,u)".
**N-5 (statement).** Write "all maximum points of D have z=0; let (0,t*) be one of them" instead of "strict maximum at a point (0,t*)"; add to the title and to the table in Section 7 "for d>=3s, with s_0 depending on (r,W)".

## 7. What the results say about the sheets; novelty; not checked
**Sheets.** Theorem Z1 and Corollary Z2 settle no pair (s,d) of N041, N045, N050. They are unconditional structure results for N052: a zero field with s near an integer k has its density maximum at a place that is not close to any k-plane; zero fields for s_j->k force a non-flat zero field for k. They suit N052 (and N045 as a remark). Theorem N is a statement about a method: one weight pair, chosen before the dimension, cannot prove a trace inequality for all measures with a density maximum in all pairs with d>=3s. It does not touch zero fields, nor pairs of weights adapted to s.
**Novelty (short search, 30 December 2026).** Known: L. Chen, H. Liu, H. Liu, arXiv:2609.32179 (flatness if the measure is flat outside a compact set, or has finite orthogonal energy, with a lower mass bound at large scales); Jaye and Nazarov (tools); Theorems IV, V and the AD-regular Theorem B on N052. I found no result that needs closeness to a plane at one scale only. Theorem Z1, Z2: new as far as this search shows. The decay of heights by the energy of the normal components is known (preprint DOI 10.83295/x64v-efgw and [D2]); new are the uniformity for s near k without a lower mass bound and the sign of both leading terms. Lemma 6.1: elementary (P-function computation); I did not search for it.
**Not checked.** The numerical parts of [D7] (Sections 1 to 4, Remark 2 after Theorem N); Theorem X of riesz-random-zoom; [D5]. Programs of this audit: `n045_ZD7_audit_code/`.
