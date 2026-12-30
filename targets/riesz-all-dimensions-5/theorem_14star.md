Curated by Paata Ivanisvili

# Theorem 14*: the Wolff energy is controlled by the Riesz transform and by inhomogeneous local density peaks (final text)

30 December 2026. Statement and Proof 1: Section 5 of the hostile audit of D4 (`audit_hostile_D4.md`), read again by the constructor (`constructor_D4_fixes.md`, F2) and by the integrator. Proof 2: the proof of Theorem 14 in the blind report (`blind_reconstruction_D4.md`, Sections 3-5) with a new Lemma 4.1*, written by the integrator; it gives a little more. Theorem 14* replaces Theorems 13 and 14 of `constructor_D4.md`. (int = integral, oo = infinity.)

**Setting.** 1<s<d, mu a finite measure on R^d, theta(x,r)=mu(B(x,r))r^{-s}, (G1): theta<=Lambda for all balls. E(mu)=liminf_{eps->0}int|R_eps mu|^2dmu.

**Definition.** Let C_0,C_1,N,L>=1, x in supp mu, r>0.
(x,r) is a *local (C_1,L)-peak* if theta(x,r)>C_1max(theta(x,r_1),theta(x,r_2)) for some r_1 in [r/L,r) and r_2 in (r,Lr].
A point y in B(x,Nr) is *light* for (x,r) if mu(B(y',t))>C_0mu(B(y,t)) for some y' in supp mu cap B(x,Nr), t in [r/N,Nr].
(x,r) is *almost homogeneous* if its light points have total measure <=mu(B(x,r))/N. (If this holds for N, it holds for every M<=N in place of N. It holds if all balls of the same radius t in [r/N,Nr] with centres in supp mu cap B(x,Nr) have masses comparable with the constant C_0.)
I(mu)=I(mu;C_0,C_1,N,L) is the set of the local (C_1,L)-peaks that are not almost homogeneous. (All these sets are universally measurable.)

**Theorem 14*.** Let 1<s<d, s not an integer, C_0>=1. There is C_1'(s,d,C_0), and for every C_1>=C_1' there are N,L,C>=1 depending only on s,d,C_0,C_1, such that for every finite measure mu with (G1)
(1) int int_0^oo theta^2(dr/r)dmu<=C(E(mu)+Lambda^2mu(R^d)+int int_{I(mu)}theta^2(dr/r)dmu).
**Addition (Proof 2).** (1) holds for every C_1>=1, and without the term Lambda^2mu(R^d).
**Consequence.** If R_mu is bounded on L^2(mu) and int int_{I(mu)}theta^2(dr/r)dmu<oo, then theta(x,r)->0 as r->0 for mu-almost every x, and mu(E)=0 for every E with H^s(E)<oo.

*What it says.* Only radii in [r/L,Lr] enter. Dips of the density of any depth, long monotone ranges, inhomogeneous places without a local peak, and light dust of small total mass near a peak are harmless. So if the inequality of N041 fails for (s,d), then for all C_0, C_1 there are measures for which at least the part 1/(2C) of the Wolff energy comes from local peaks at which light and heavy balls of the same radius lie next to each other. No new pair (s,d) is settled.

## Proof 1 (the auditor's text)
References: Theorem 4 and 4.7 of `targets/riesz-all-dimensions-3/constructor_C.md`; Lemma 5.1, Theorem 14, parts (a)-(c), in `constructor_D4.md`. theta^eta is the smoothed density there, B° an open ball.

*Proof.* Let Lambda=1, C_1' the number of Lemma 5.1 for C_0, C_1''=2^{s+2}C_1. If the theorem fails for C_1, then for j=1,2,... there is mu_j violating the inequality with N=L=C=j; I_j=I(mu_j). As in constructor C, 4.7, there is delta_j>0 with
W_j=int int_{delta_j}^oo theta^eta(x,r)^2(dr/r)dmu_j>=(j/2)(int|R_{delta_j}mu_j|^2dmu_j+mu_j(R^d)+int int_{I_j}theta^2(dr/r)dmu_j),
and the proof of Theorem 4 of C gives a law P, a limit of the laws P_j of nu_{x,r}, (x,r) with the density W_j^{-1}theta^eta(x,r)^2 1_{r>delta_j}. As theta^eta(x,r)<=2^s theta(x,2r),
(5.2) P_j{(x,2r) in I_j}<=4^sW_j^{-1}int int_{I_j}theta^2(dr/r)dmu_j<=2^{2s+1}/j.
*(a)* Let r_1<1<r_2 be rational, f(rho)=theta^eta_nu(0,rho), O={nu: 1>C_1''max(f(r_1),f(r_2))}, open in {f(1)=1}. If nu_{x,r} is in O, then r_2>2 and theta(x,2r)>4C_1max(theta(x,r_1r),theta(x,r_2r)); so (x,2r) is a local (C_1,j)-peak of mu_j if j>=2/r_1, r_2. By (5.2) (0,2) is almost homogeneous for nu_{x,r} (constants C_0, j) outside an event of P_j-measure <=C/j. This property for j implies the one for every M<=j. Let Q_M be the closure of the set of all nu for which (0,2) is almost homogeneous with C_0, M. Then P(O minus Q_M)<=liminf P_j(O minus Q_M)=0. So P-almost every nu in O is in all Q_M.
Such a nu satisfies (G2) with C_0: let y,y' in supp nu, t>0, 0<eps<1, b=nu(B°(y',eps t)), M>=|y|,|y'|,3t,2/t and M>2(nu(B(0,3))+1)/b, and nu_i->nu almost homogeneous at (0,2) with C_0, M. For large i the light points of nu_i have measure <b/2<nu_i(B(y',eps t)), so there is y'_i in supp nu_i cap B(y',eps t) that is not light, and y_i in supp nu_i cap B(y,eps t). Hence nu_i(B(y_i,(1+2eps)t))<=C_0nu_i(B(y'_i,(1+2eps)t)), so nu(B(y,t))<=C_0nu(B(y',(1+3eps)t)); eps->0.
*(b), (c)* as in the proof of Theorem 14, with C_0'=C_0. []

## Proof 2 (after the blind report; every C_1>=1, no term Lambda^2mu(R^d))
Numbers (3.x), Lemmas 3.x, 4.x, 5.x and the notation are those of `blind_reconstruction_D4.md`: m_mu(x,r) and vartheta are the smoothed mass and density, theta<=vartheta<=2^s theta(x,2r); M is the space of the measures nu with m_nu(0,1)=1; mu_{x,r} is the normalized zoom; C_2=2^sC_1; DD is the set of the nu in M with nu(B(y,t))<=C_0nu(B(y',t)) for all y,y' in supp nu, t>0; NN is the set of the nu for which vartheta_nu(0,r)<=C_2max(vartheta_nu(0,r_1),vartheta_nu(0,r_2)) for all r_1<r<r_2.
**The sequence.** Suppose that (1), without the term Lambda^2mu(R^d), is false for some C_0,C_1>=1. Then for every j>=2 there is mu_j with W(mu_j)>j(E(mu_j)+e_j), where W is the left side of (1), I_j=I(mu_j;C_0,C_1,j,j) and e_j=int int_{I_j}theta^2(dr/r)dmu_j<oo. If W(mu_j)=oo, choose tau_j>0 with oo>W_j:=int int_{r>tau_j}vartheta^2(dr/r)dmu_j>j(E(mu_j)+Lambda_j^2mu_j(R^d)+e_j). If W(mu_j)<oo, let tau_j=0; then j(E(mu_j)+e_j)<W_j<=4^sW(mu_j)<oo. P_j is the law of nu=(mu_j)_{x,r}, where (x,r) has the density W_j^{-1}vartheta^2 1_{r>tau_j} with respect to dmu_j dr/r. Lemma 3.1 holds (for tau_j=0 with 0 on the right side of (3.4)), and so do Lemma 3.2 and Proposition 3.3: they use only (3.4), (3.5) and E(mu_j)<=W_j/j. So for a subsequence P_j->P, P-almost every nu is reflectionless, and (3.6) holds.
**Lemma 4.1*.** P(DD union NN)=1.
*Proof.* *Step 1. For every fixed lambda>0: P_j{(x,lambda r) in I_j}->0.* Let a_j=P_j{(x,2r) in I_j}. As vartheta(x,r)<=2^s theta(x,2r), a_j<=4^se_j/W_j<=4^s/j. "(x,2r) in I_j" is a property of nu=(mu_j)_{x,r} at the pair (0,2); let F_j(nu) be its indicator. (3.4) with lambda/2 in place of lambda gives E_j[vartheta_nu(0,lambda/2)^2F_j(nu_{0,lambda/2})]<=a_j+4^s|log(lambda/2)|/j<=C_lambda/j, and F_j(nu_{0,lambda/2})=1 means (x,lambda r) in I_j. So for every delta>0
P_j{(x,lambda r) in I_j}<=P_j(vartheta_nu(0,lambda/2)<=delta)+C_lambda delta^{-2}/j.
The first term is at most C_lambda delta by Lemma 3.2(b) if lambda<=2, and it is 0 for delta<(lambda/2)^{-s} if lambda>2, because vartheta_nu(0,lambda/2)>=(lambda/2)^{-s}. Let j->oo, then delta->0.
*Step 2.* For positive rational numbers r_1<r<r_2 let O={nu in M: r^{-s}nu(U(0,r))>C_1max(theta_nu(0,r_1),theta_nu(0,r_2))}, U the open ball. O is open. Every nu in M minus NN lies in one of these countably many sets: as in the proof of Lemma 4.1 there are real r_1<r<r_2 with theta_nu(0,r)>C_1max theta_nu(0,r_i); theta_nu(0,.) is continuous from the right, so slightly larger rational numbers do it.
*Step 3.* Fix such a set O. For an integer M_0>=1 let H be the set of the nu in M for which the light points for (0,r), with the constants C_0 and M_0 (in place of N), have total measure <=nu(B(0,r))/M_0, and let Q(M_0) be the closure of H. Let nu=(mu_j)_{x,R} be in O, where j>=max(M_0,r/r_1,r_2/r). Then (x,rR) is a local (C_1,j)-peak of mu_j. So either (x,rR) is in I_j, or it is almost homogeneous with C_0, j, hence also with C_0, M_0, and nu is in H. By Step 1 P_j(O minus Q(M_0))->0. This set is open, so P(O minus Q(M_0))=0. So P-almost every nu in O lies in all Q(M_0).
*Step 4. Such a nu is in DD.* Let y,y' in supp nu, t>0, 0<eps<1, b=nu(U(y',eps t))>0. Take M_0 so large that B(y,2t), B(y',2t) lie in B(0,M_0r), (1+2eps)t is in [r/M_0,M_0r], and M_0b>2(nu(B(0,r))+1). There are nu_i in H with nu_i->nu. For large i the light points of nu_i have total measure <b/2<nu_i(U(y',eps t)). So there are y'_i in supp nu_i cap U(y',eps t) that is not light, and y_i in supp nu_i cap U(y,eps t). Hence nu_i(B(y_i,(1+2eps)t))<=C_0nu_i(B(y'_i,(1+2eps)t)), and
nu(B(y,t))<=liminf nu_i(U(y,(1+eps)t))<=C_0limsup nu_i(B(y',(1+3eps)t))<=C_0nu(B(y',(1+3eps)t)).
Let eps->0. []
**End.** Lemma 4.2 (P(DD)=0; here Theorem 1 of part D enters) and Section 5 of the blind report do not use the hypothesis on mu_j again. They give a reflectionless nu != 0 with growth and comparable balls, against Theorem 1 of part D. This proves (1) for every C_1>=1, without the term Lambda^2mu(R^d). []

## Remarks
1. Special cases. No local (C_1,L)-peaks at mu-almost every point: Theorem 13 with a finite window. Comparable balls at all scales, with the constant C_0: I(mu) is empty.
2. The local peaks with r>=diam(supp mu)/L, which every finite measure may have, contribute at most C Lambda^2mu(R^d).
3. Not covered: Example A of the audit (rows of clusters with masses 2^{-i}); for it R_mu is unbounded for another reason.
4. *Credit.* The laws that are invariant under dilations and change of the base point: constructor C (Part "all pairs" of N041); compare Furstenberg, Hochman. The step from limits to inequalities: Jaye and Nazarov.
