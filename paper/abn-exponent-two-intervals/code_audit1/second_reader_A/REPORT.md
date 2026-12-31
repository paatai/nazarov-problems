Curated by Paata Ivanisvili

# Helper A: line-by-line reading of Sections 2, 3, 4 of main.tex

Read 4:22-4:47 AM PT. Equation numbers as in the compiled paper: (2.4) = split, (3.1) = M_t and N_t, (3.2) = bound for |Z|, (4.1) = theta_E, (4.2) = X_E, (4.3) = variation formula, (4.4) = kernel p_A, (4.5) = crit.
[SI] = paper/abn-short-intervals/main.tex (quoted statements compared with the originals; its proofs read once, not refereed).

**Summary: I tried to refute every statement of Sections 2-4 and did not succeed. All statements are true as printed, with the printed constants. No fatal and no major issue. Two minor issues (a reason is missing or too short; the claims are true), three cosmetic ones.**

## Statements

**Sec. 2.1, facts on delta and A: VALID.** Both minima = 1-||P_S P_E||^2. A(E,S)=A(S,-E) from delta(E,tS)=delta(tS,-E)=delta(S,-tE); A(S,-E)=A(S,E) by conjugation (the spectrum is reflected). Scaling, monotonicity checked. [SI, Lemma 2.1]: same hypotheses, same constants 1 and 2.

**Theorem 2.1 (quoted): VALID.** "A<=|E||S|/2 for all E and all S with at most N components" is kappa_{M,N}<=pi for all M; kappa_{M,N}>=kappa_{1,1}=pi, so it is the hypothesis of [SI, Thm 1.3(c)]. Conclusion identical.

**Theorem 2.2 (quoted): VALID.** Word for word [SI, Thm 1.4].

**(M1), (M2), (M3): VALID.** (M1): [SI, Thm 1.5(a)]; (2.4) by the maximum principle for the bounded difference. (M2): u_G=|Im z|+P[u_G]>=|Im z| gives boundedness from above; near an end point of G the boundary is R\G°, so the upper limits are <=phi(p)-phi(p)-0; the point at infinity is negligible. (M2) contains NO constant: this is needed in Section 3, where U depends on t and f. (M3): [SI, Lemma 5.1(b)] states the convergence on E°; the limit at the points of R\E° (end points by the sub-mean value property) is in its proof, as the text says; then Dini.

**Lemma 2.3: VALID.** [SI, Thm 1.5(b)] with eps_SI=2 pi eps; second part from (M1) and A(E,S)=A(S,E).

**Lemma 2.4: VALID.** log n<=Ct(1+|Im z|), C from max|Sigma|, c_0, C_0, |E||Sigma| only. In the half-disc of radius r=h/2 the half-circle has the measure (2/pi)(sum of the base angles)<=C|z-x|/r (numerically sup = 1.2732 = 4/pi), so log n<=Cht for |z-x|<=h^2 (h^2<=h/2 is ok). Area mean over radius h^2/2: factor 4/(pi h^4), integral <=2h^2 max n^2: |f|<=C h^{-1}e^{Cht}; Cauchy: |f'|<=(2/h^2)C h^{-1}e^{Cht}<=C h^{-4}e^{Cht}. No constant depends on h.

**Lemma 2.5: VALID** (one reason too short: issue 2). D_{G_r} is a subset of C\J, so omega_{G_r}<=omega_{C\J} on J. Both densities correct (mass 1; compared with the conformal map, error 1e-15). sqrt(d(d+|J|))/((s+d)sqrt(s(|J|-s)))<=2(rho dist)^{-1/2} for d,|J|>=rho; the average over r removes the singularity (in the tests about 0.4/rho; for a single r it is unbounded = control). (M2) for max(log|V|,-k), which is its own continuous boundary function; monotone limit k->infinity; Jensen and int w<=1 give the factor 1+C(rho). phi!=0: the affine map sends D_G to D_{G_r}.

**Lemma 3.1(a): VALID.** v_±<=P[b_±]+s_±|Im z| by (M2); mean value over the disc gives b_±<=K b_±+s_± lambda, lambda=4rho/(3pi); s_-+s_+=sigma_1+sigma_2.

**Lemma 3.1(b): VALID, all constants recomputed.**
- The jump of H and of Phi on I is psi, both have continuous boundary values, so H-Phi is holomorphic in D.
- |Phi|<=(1/2pi)[M_t(log 3+pi)+2C+4M_t(log(3rho)+Ct)]<=C t M_t, because t>=1 and M_t>=C_1; |x-s|<=3rho<1, x lies in I. This C does not depend on x_0, f, t, C_2, so C_2 can be chosen afterwards (no circle: Phi does not contain C_2).
- zeta=tc_+-(t/2)(g+s_+)=tc_-+(t/2)(g+s_-); this gives the loss -g|Im z| in BOTH half-planes. In D: P[b]-g|Im z|>=-g rho, so |Phi|<=(1/8)N_t exp(pi t(P[b_±]-g|Im z|)); 1+1/8<=2.
- Means over half-discs: P[b](conj z)=P[b](z), and |Im z| has the mean lambda over each half: q(x_0)<=(1/2)Ky(x_0)-g lambda+log2/(pi t).
- Lower bound: mu>N_t>=8M_t>=8|f(x_0)|, |f_+(x_0)|>=7mu/8, |(H-Phi)(x_0)|>=3mu/4>=mu/2. Sum: 2g lambda-4log2/(pi t), 4log2/pi=0.883<1.
- Direct test (t_balance.py, 700 bits; explicit periodic f_-, f_+ that cancel on an interval; N = 80 sup|f| e^{pi t g rho}): min of t(Ky-y) = 5.0930, and 2tg lambda = 5.0930. So (b) holds and 2g lambda is sharp: a larger constant would have been refuted. (a) holds in all cases (e.g. -3.02 >= -3.40).

**Theorem 1.2 (proof in Section 3): VALID.** int(Ky-y)=0 (Fubini, y has compact support); R = G_{2rho} ∪ Z ∪ {y=0 outside G_{2rho}}; |Z|<=((s1+s2)/(2g)+C/t)|G_{2rho}| for t>1/(g lambda). U depends on t and f, but (M1), (M2), (2.4) have no constants. Exponents (times pi t): f_2: sigma_2 u_U; f_1 on G: sigma_2(u_U-u_G)+sigma_1 u_G. (1/(2 pi t)) log N_t^2 -> C_1h/pi+g rho; the theta-term gives theta. Order of limits: t->infinity for fixed h,rho,theta, then h,rho,theta->0; C_1 comes from Lemma 2.4 and does not depend on h: correct. Test (t_gap.py, 200 bits, 534 random pairs, slope between t=9 and t=12): at most 0.950 of the bound; control interval/interval gives 0.4905 (limit 1/2).

**Lemma 4.1(a): VALID.** (theta')^2 real on R off the end points, O(1/|z-p|), limit 1: Q/R_E, deg Q=2N, N double zeros. Compared with an independent solver of |d/dx|u=1 on E (40 random sets, up to 5 components): difference <=1.4e-11. (4.2): product = integral up to 3e-14.

**Lemma 4.1(b): VALID** (issue 4: one word on harmonicity across E°).

**Lemma 4.1(c): VALID, no circular argument.** First half: xi_i, h_i, p_i are analytic in the end points (nonsingular linear system, simple zeros). Lemma 4.2 needs only this half. Second half: injective differential by Lemma 4.2, bijective by (b), inverse function theorem.

**Lemma 4.1(d): VALID.** On Omega: omega''(remaining slits)<=omega(all slits), omega''((p,p'))>=omega((p,p')); pi y omega(iy,.)->length. 60 random cases: min(|E|-|E''|)=+6.7e-3, min(gap''-gap)=+6e-7.

**Lemma 4.2: VALID** (issue 1: say why dot-theta exists). q is real on R (outside E: theta real; on E°: dot-theta and theta' imaginary because dot p_i=0); q->-dot p at end points; residue at xi_i: i dot h_i/(-i kappa_i)=-dot h_i/kappa_i; q(infinity)=0. Finite differences on 60 random sets: error 3e-6 (control: kappa wrong by 1% gives 3e-2).

**Lemma 4.3: VALID.** Kernel (4.4): the Laplacian on A° is (2/pi)(..)-2pi·pi^{-2}(..)=0 (one interval: agrees with the exact density to 3e-11). w'=(u_A,u_B)+K'w', K'>=K>=0, w'>=0, so w'-w>=K^n(w'-w)->0, since ||K||<=max(sup omega_A(x,B), sup omega_B(y,A))<1 (continuous on compact sets, 0 at end points). Limit tau->tau_0 by M'⊂(M_0)_{tau_0-tau} and (M3). The composition of the shifts is T. 400 random sets: min relative gain +4e-3, one step +1.5e-7 (control, longer gap: -0.19).

**Remark 4.4: VALID.** |d/dx|u_M=1 on M, u_M=0 off M (normal derivative of |Im z|+P[u] is 0 on M). T preserves measure and does not increase distances: yes.

**Lemma 4.5: VALID.** Step 1: degree count against R_M(z-y_0)^4, c>0, signs eps_i correct. Step 2: int fw<0 for f with integral 0 and signs -,+ and w decreasing; B_ii>0, B_ij<0 (i≠j), v_j>0, (Bv)_i=int eps_i p dm>0 since deg p=N-1<N; so max d_j/v_j<0. N=1 ok (p=1). Step 3: differentiation under the integral is allowed, P has a positive distance from M. 400 random sets: all signs as claimed (min B_ii=3.14, max B_ij=-8e-7, min v=6.5e-3, min Bv=5.6e-2, min(-d_j)=+9e-7, xi_i>xi_i^0, (4.5) true).

**Lemma 4.6: VALID, sharp.** Every identity of the proof rederived and tested in 50 digits (max error 7e-44): Lambda, w, F(0)=0, Lambda at r_1, product formula. F is concave because Lambda is linear and (sin a+r)/(1+rs) is concave. The infimum of LHS/RHS is 1 (mu->infinity with g(1-2v/pi_0)=v^2/pi_0), never below.

**Proposition 4.7: VALID.** dot p=1/(kappa(p-x)); dL/deta=(1/kappa)(|P|/A_1-int_M(x-s)^{-2}); kappa<=X_M(x)A_1^{-1/2}<=X_{M_c}(x)A_1^{-1/2}; the bracket is known to be positive before 1/kappa is estimated: order correct. 3000 random sets and an adversarial minimisation: (dL/deta)/(2a(g/L))-1 >= +7.7e-9.

**Theorem 4.8: VALID.** Reduction: L''<=L, g''>=g_i-g_{i-1}, so a(g''/L'')>=a((g_i-g_{i-1})/L); heights >=u_E(y_i). Start of a slit: old lengths decrease by an amount in [0,|new component|], new component <=4eta (z+eta^2/z maps the half-circle onto [-2eta,2eta]); 60 random cases: change/|new|<=0.08, |new|/(4eta)<=0.50. Growth: F'>=dL/deta-2a(g/L)>=0, since L grows and all gaps shrink. Adversarial minimisation (499 starts, 2-5 components, minima rechecked in 40 digits): relative slack >=+2.5e-8 (limit case: far apart); control with 1.02a: -0.02.

**Theorem 1.3 (proof in Section 4): VALID.** The differences of the g_i are >=D in both positions of y_1,y_2; a is increasing.

**Remark 4.9: VALID.** X=1/a(D); slack/p = 3.2e-3, 3.2e-4, 3.2e-5 for p=1e-2, 1e-3, 1e-4 (D=0.3).

**Degenerate cases looked at:** f=0 or V=0 (trivial); zeros of V on R (truncation at -k); E or M one interval, N=1, r=0 or s=0; touching components (united in G_h and in M_0, so (M3) applies); points at end points (u=0); omitted slits between remaining ones (finitely many points p_i, harmonic measure 0); Z empty; a new slit does not split an old bounded gap, because it is always outside.

**False alarms of my own programs, resolved:** (i) t_gap.py first gave a slope above the bound: quadrature with 44 nodes for 45 oscillations; with enough nodes 0.370 < 0.400, stable in the number of nodes. (ii) t_adv.py first gave negative slacks (down to -1.12) for gaps ~1e-5: quadrature with 200 nodes; with 3000 nodes and in 40 digits all eight examples are positive (t_recheck.log).

## Issues

**1. minor, line 311 (proof of Lemma 4.2).** The existence of dot-theta (and the differentiable dependence of S on eta) is used without a reason, and Lemma 4.1(c), where it is proved, quotes Lemma 4.2. There is no circle, but the reader has to find this out.
Old: `Let $\theta=\theta_{E(\eta)}$ and $q=\dot\theta/\theta'$ in $\C_+$, at $\eta=\eta_0$.`
New: `Let $\theta=\theta_{E(\eta)}$ and $q=\dot\theta/\theta'$ in $\C_+$, at $\eta=\eta_0$. The derivative $\dot\theta$ exists, because the $\xi_i$ and the $p_i$ are real-analytic functions of the end points; this part of the proof of Lemma~\ref{l:comb}(c) does not use the present lemma.`

**2. minor, line 197 (proof of Lemma 2.5).** "Bounded and continuous" is not the full reason for the uniform convergence: varsigma_r(y)-y is unbounded in y, so phi∘varsigma_r->phi only uniformly on bounded sets. One also needs that far points have small harmonic measure, uniformly in x (true: omega_G(x,{|y|>T})<=C/T).
Old: `Since $\varphi$ is bounded and continuous, $H_G[\varphi\circ\varsigma_r]\to H_G\varphi$ uniformly on $[p,q]$ as $r\to0$, and $H_G\varphi$ is continuous on $[p,q]$.`
New: `As $r\to0$, the functions $\varphi\circ\varsigma_r$ are uniformly bounded and tend to $\varphi$ uniformly on bounded sets, and $\omega_G(x,\{\abs y>T\})\to0$ as $T\to\infty$, uniformly in $x\in[p,q]$. So $H_G[\varphi\circ\varsigma_r]\to H_G\varphi$ uniformly on $[p,q]$; moreover, $H_G\varphi$ is continuous on $[p,q]$.`

**3. cosmetic, line 145.** u_G is defined on C and unbounded there; the maximum is meant over R.
Old: `We put $m(G)=\max u_G$.`
New: `We put $m(G)=\max_{\R}u_G$.`

**4. cosmetic, line 297 (proof of Lemma 4.1(b)).** Harmonicity of the even extension across the intervals is asserted without the (one-line) reason.
Old: `is positive and harmonic in $D_E$, vanishes on $\R\setminus E^\circ$, and differs from $\abs{\im z}$ by a bounded function.`
New: `is positive and harmonic in $D_E$ (on each component of $E^\circ$ the real part of $\theta$ is constant, so the normal derivative of $\im\theta$ is $0$ there), vanishes on $\R\setminus E^\circ$, and differs from $\abs{\im z}$ by a bounded function.`

**5. cosmetic, line 340 (Lemma 4.5).** P must not touch M (the M_i are to be components of E, and Step 3 uses a positive distance).
Old: `let $P$ be a compact interval on the right of $M$, and $E=M\cup P$.`
New: `let $P$ be a compact interval on the right of $M$ with $P\cap M=\emptyset$, and $E=M\cup P$.`

Each old text occurs exactly once in main.tex (checked by program); a private copy with all five changes compiles without errors (17 pages instead of 16).

## Not checked

- Sections 5-7 and cert_FI.py (not my task). Only the two uses of Lemma 2.5 in Section 5 (Propositions 5.2 and 5.3) were looked at once: type, factor M and the weight w satisfy its hypotheses.
- The proofs in [SI] and Nazarov's theorem: hypotheses and constants compared, proofs not refereed. Bibliography data not verified.
- The numerical tests are not proofs: Section 4 in double precision (random sets up to 6 components) with 40-digit rechecks of the extreme cases; Section 3 and Lemma 4.6 in high precision, but without rigorous error bounds. The verdicts rest on the derivations.
- Lemmas 2.4 and 2.5 were tested numerically only through their harmonic-measure ingredients, not as a whole.

Programs and logs: this folder (comb.py = library; t_var, t_close, t_growth, t_alg, t_adv, t_recheck, t_pl, t_balance, t_gap; patched/ = test compilation).

Status: complete.
