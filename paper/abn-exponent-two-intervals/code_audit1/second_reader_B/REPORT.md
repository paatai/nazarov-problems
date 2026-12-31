Curated by Paata Ivanisvili

# Helper B: hostile line-by-line reading of Sections 5, 6, 7 of main.tex and of cert_FI.py

Started 4:22 AM PT. (Saved in stages, not strictly after every single lemma; status line at the end of the file.)
Results of Sections 1-4 and the quoted theorems of [SI] are taken as given (statements only).
Programs and outputs: this folder (truth.py, own_interval.py, own_float.py, mutate_cert.py, step65.py, logic.py, fuzz.py, finite_t.py, shrink.py, extra.py; outputs in *_out.txt, finite_t_*.txt, extra_*.txt).

## Statements

### Section 5

**Preamble (exponent on S, number Y, rule "exponent on Sigma <= b => A <= b", lines 450-455): VALID.**
C in (5.2) depends on E, Sigma, eps (and b) only. int_{tSigma}|f^|^2 = t int_Sigma |f^(t eta)|^2 d eta <= C t e^{2 pi t(b+eps)} E_t(f) because |Sigma|=1; so delta(E,tSigma) >= (1+Ct e^{2 pi t(b+eps)})^{-1} and the limsup is <= b+eps (b>=0). Every use was traced (5.2, 5.3, 5.5(C), 6.5): constants come from Lemma 2.3, Lemma 2.5 (C=C(G,l,phi,eps), uniform in t, M, V), Theorem 2.2 (same K for all f); none depends on f or t. In 5.5(C) and 6.5 the auxiliary width varsigma is fixed after eps, before t. Y itself is admissible: take b<Y+eps/2.

**Lemma 5.1: VALID.** F=P_{tSigma}f; ||f-F||^2=E_t(f); F=F-f off E gives int_{E^c}|F|^2<=E_t(f); Lemma 2.3 with B=1+k; |S|<=1; 2E_t(f) is absorbed since the exponent is >=0.

**Prop 5.2: VALID** (cosmetic: supremum over an empty E cap I_i). |g_i|^2<=|E cap I_i| int|f_i|^2; Z=|g|^2-2Re(g conj h)+2 sum_{i<j}Re(g_i conj g_j) re-derived; Z entire, |Z|<=C(f)e^{2 pi t l|Im z|}; off Sigma int|g|^2 d eta=E_t/t<=E_t; 2 sqrt(w)<=1+w; lambda^(i)+lambda^(j)<=lambda_1+lambda_2 for i<j; Lemma 2.5 with G=Sigma, phi=0 (so G need not be an interval). K=0 and K=1 (lambda_2=0) are fine. (b): Lemma 2.5 with l=|I_0|>0.

**Prop 5.3: VALID.** int|f^|^2 rho<=E_t+q E_t<=2E_t; rho(t xi + .) has the monotonicity required in Theorem 2.2 for every xi in Sigma_1, also at the end points; int_{R\Sigma_1}w=1/t; Lemma 2.5 with the interval G=Sigma_1, l=1, phi=l, M=C_eps t e^{2 pi t eps}Q; the factor t costs a third eps; modulation g -> g e(t xi x) checked; K may depend on t, not on g.

**Prop 5.4: VALID.** E_t(F 1_E)<=1; (5.4), (5.5) with 2.5 eps+sigma_1 eps<=4 eps; Z=Re(F conj(F_1-F_2)) and W=F_iF'-F_i'F re-derived; spectra of |F_1|^2,|F_2|^2 in [-t s1,t s1], of W in an interval of length t(s1+s2)<=2t s1; |W(x_0)|>=pi t M((s_j+2k)sqrt(theta)-s_j)>0 since x/(x+2k) increases and s_j<=s1. Constant depends on k, not on f, t.

**Prop 5.5: VALID.** (A) (1+k)(1-d)/2<=1/2. (B) (q+(1-q)d+(1-q)(1-d))/2=1/2. (C) u=a_0 sin(phi)=(1-q)y/(1+y^2); T -> {|Im|>=1/rho}, 1/rho^2=(1+k)/(q+k); omega=(2/pi)atan(rho y); y->infinity gives H_*<=1/2, so Sigma_2 is covered too. (The uniform limit varsigma->0 is stated without the one-line reason: cosmetic.)

**Prop 5.6: VALID.** |I|<=|E cap I|+2D<=l; w=l-|E\I|>=2D; variation of gamma on R is <w, so |hull R|<|E\I|+w=l; components of R are consecutive, I, hull R and the other components (length<=1<l) are disjoint and cover E. Theorem 1.3 is used only for x_0,y_1,y_2 with gamma(y_i)>D, and between y_1,y_2 >=w/2>=D (same side) or >2D (other side). Cases E in I (K=0), no y_2, handled. (5.7) is exactly what is needed. Random test of the grouping (60000 sets, all four cases occur): no violation.

**Numerical attempt to refute 5.2, 5.3, 5.4 and A<=1/2 (finite_t.py, shrink.py; 330-bit arithmetic, real operators):** for 767 pairs (E with 1-3 components, Sigma two intervals) the exponents sup_f |f^(t eta)|^2/E_t(f) and 1/delta were computed for t=8,16 and compared with the bounds. 5.2(a), 5.4 and A<=1/2 hold with positive margin; 5.2(b) and 5.3 up to -0.011 and -0.003, less than one factor t (0.0138), and in the retests with t up to 48 these margins shrink towards 0 or become positive, as for a power of t. No contradiction.

### Section 6

**Preamble (U, U_*, Lambda): VALID.** U(-k/2)^2-U(k/2)^2=k(1-2q)>=0; vertex of U^2 at q-1/2<=0<k/2.

**Lemma 6.1: VALID.** Reduction to (6.3), monotonicity in rho, rho^2>=q re-derived. q<=1/10: numerator identity checked by hand and symbolically (difference 0), >=0 for s<=1/2-q; middle range: s>=2/5, 10s^2-9s+1 is -1 at 2/5 and -1/8 at 3/4; s>=3/4: atan(sqrt.1)/sqrt.1=0.96853, pi/2/0.968=1.6227, 1.63 sqrt.1=0.5155<0.72. 1/10<=q<=1/2: cert part 0 is right (q_0 for the quotient, q_0 in beta, q_1 and s_0 on the right side); own natural interval extension without corner evaluation: true on [3/32,1/2]x[0,1] (53419 boxes); controls beta=1-0.45q and 1-0.35q fail as they should.

**Lemma 6.2: VALID.** n<=n_1: Theorem 1.3 (last statement) for Sigma, D=k, max_{Sigma_1}u_Sigma>=(1-q)/2. Second bound: Omega\T_0 is contained in D_Sigma because 1-q+k/2>=R; Green function formula and G<=log(2R/|x-s|) re-derived (both signs of xs); capacity k/4; V<=log(8R/k)=log(8tau+4) on T_0; Lambda>=log(8tau+4); G(x,s)+G(x,-s) via z->z^2, monotone in s^2, gives V>=arcosh(R/x). True harmonic measure (elliptic periods) on 8604 parameter pairs: omega>=arcosh(R/x)/log(8tau+4) everywhere, u_Sigma<=U-U_* arcosh(R/x)/Lambda everywhere, n<=n_1, n<=n_2 everywhere.

**Lemma 6.3: VALID WITH FIX** (statement true, one sentence of the proof is false as printed if m=k and H'>rho^2, see issue 5; the conclusion survives because the interval is then the single point d_0). For m<k: q+(1-q)d_0=max(q,H')>=H', both conditions affine, end points suffice; Z'(k/(1+k))=max{H',rho^2}. Random test: 200000 parameter sets, no violation.

**Prop 6.4: VALID.** All displayed formulas re-derived and tested (error 3e-14). The program verifies exactly the inequalities of the text:
- tau<=1: h=lower bound of (rho/q)H, N=upper bound of (rho/q)n_1; h-lN>0 (1st), 2a(1+tau)>=1+k (2nd), 4a(1+tau)(h-lN)/h>=1+k or 4a max{..}>=1 (3rd), 2ah>=m, 4a(h-lN)>=m (4th, 5th) with m=min{rho/tau (only if tau_0>0),(1+k)(h-rho)_+/(1-q)} rounded up. The constant H' on the box is legitimate (Lemma 6.3 is pointwise in (q,k) and only needs H'<=H_*).
- tau>=1: strong form with m=k; else unmultiplied (6.4) with H'=h sqrt(q_0) constant, rho^2 at (q_0,k_0), m at (q_1,k_1).
- Monotonicity used by the program, each checked: r/atan r; k(1+t)/(1+k); (1+2k)/(1+k); (1+2k)/sqrt(1+k); q(1+t)/(t+q) up in q, down in t; (t+q)/(1+t) up in both; (q+k)/(1+k) up in both; t((1+k)/(k(1+t)))^{1/2} up in t, down in k; Lambda up; atan(sqrt(q)y)/atan sqrt q down in q for y>=1.
- Parameter ranges: [0,1/2]x[0,1/2], [0,1/2]x[1/2,1], q in [0,1/2] with tau in [1,3],[3,30],[30,1000]: no hole; the early exit q_0/t_1>1/2 never occurs. Halves share the same floating-point end point, so no gap by rounding. beta at 1/10 (0.1 is not binary) is treated on the safe side.
- Rerun: identical output (10597, 104, 425 boxes).
- Own program own_interval.py (ball containing the whole box, H'=underline H itself, no corner evaluation): all five inequalities true on all five ranges with the printed D (233+117+619+197+249 boxes). Controls: n' times 1.05 and 1.1 fails. The same check without FLINT (own_float.py, own interval class on doubles with outward rounding): all true (227+113+633+207+239 boxes, and (6.3) with 45011 boxes); control n' times 1.1 fails. cert_FI.py is also CERTIFIED with 40, 53 and 200 bits. Mutated copies of cert_FI.py fail when they must (n_1 times 1.1, D=0.1 for large tau, n_2 omitted, beta=1 in part 0); room: about 5% in n'.
- Fuzz test: 30112 accepted random boxes with random D, (5.7) then checked at points of the box: 0 violations; 7600 of the rejected boxes contain true violations.
- True H_* and true n (floating point, 8604 pairs, 401 values of d): (5.7) holds with the printed D.

**Prop 6.5: VALID.** Step 1: gamma>D off I, u_E<=d/(2a(D))<=e_0/(1+k), Prop 5.2(b). (6.5): u_{Sigma_1}=U-H_{Sigma_1}[U]. Step 2: arcosh 2=1.3170>=1.3; 3/16/(sqrt(15/16)+sqrt(3/4))=0.10222>=0.1; a_1R-U_*^2=k/2+k^2/4-qk>=0. Step 3: both cases of U<=1.001U_*; 0.2002; a(0.009)/sqrt(0.009)=1.97346; sqrt(10)/3.94=0.8026<=0.81; Lambda(1000)=8.98795<9, 1000*0.09^{3/2}=27 exactly, second branch 55.0; 0.81/27=0.03; total 0.2302<=0.24. Step 4: density formula re-derived and integrated numerically (error 2e-9), first quarter [-k/2,-k/2+(q+k)/4] lies in [-k/2,R/4]; 0.022364<=0.0224; 0.0224^2/2=0.000251<=0.0003; y>=0.99880; omega/sqrt q>=0.55328 (minimum at q=1/2) and U<=(1+k)/2, so **U(xi)>1/2 is handled**: 0.26*0.55*0.7=0.1001, k/2<=0.1cq iff tau c>=5, and tau c>=90. Step 5: (1+k)(1-0.76c)<=1 as k<=1/(2tau)<=0.76c. Direct test with the true u_Sigma for tau=10^3..10^6 and 13 values of q: max b<1/2, l<1/2, Steps 2 and 3 hold with room.

### Section 7

**End of the proof of Theorem 1.1: VALID.** Scaling A(E,Sigma)=|E||Sigma|A(E/|E|,Sigma/|Sigma|); k>=1/2: Theorem 1.2 gives (1-q+q/(2k))/2<=1/2; the cases k<1/2, q<=1000k and q>=1000k cover everything; Theorem 2.1 with N=2; C(E,Sigma)=C(Sigma,-E) checked by the substitution f -> f^. (Theorem 1.2 is proved in Section 3, not in Section 7.)

## Issues

No fatal and no major issue found in Sections 5, 6, 7 or in cert_FI.py. One minor issue (number 5, one sentence, harmless) and five cosmetic ones (optional). Each old text occurs exactly once in main.tex; with all six replacements the paper compiles without warnings (17 instead of 16 pages).

**1. cosmetic, line 466 (Prop 5.2).** The number sup_{E cap I_i}u_E is not defined if I_i does not meet E. In both applications all intervals meet E.
OLD:
```latex
Let $E$ be covered by disjoint intervals $I_0,\dots,I_K$ of lengths at most $\ell$, and let
```
NEW:
```latex
Let $E$ be covered by disjoint intervals $I_0,\dots,I_K$ of lengths at most $\ell$ that all meet $E$, and let
```

**2. cosmetic, line 544 (Prop 5.5(C), used again in Prop 6.5).** The uniform convergence is stated without a reason. It is true: the changed part of the boundary function lives at distance >= k+q from Sigma_1.
OLD:
```latex
As $\varsigma\to0$ this tends to $u_{\Sigma_1}+Y\omega_{\Sigma_1}(\cdot,T)$, uniformly on $\Sigma_1$.
```
NEW:
```latex
As $\varsigma\to0$ this tends to $u_{\Sigma_1}+Y\omega_{\Sigma_1}(\cdot,T)$, uniformly on $\Sigma_1$, because at the points whose distance from $\Sigma_1$ is at least $k+q$ the density of $\omega_{\Sigma_1}(\xi,\cdot)$ is bounded uniformly in $\xi\in\Sigma_1$.
```

**3. cosmetic, line 544 (Prop 5.5(C)).** The computation is for xi in the open interval; the end points are not mentioned (in Prop 6.5 they are).
OLD:
```latex
So the exponent on $\Sigma_1$ is at most $\frac12$ if $Y\le H_*$.
```
NEW:
```latex
So the exponent on $\Sigma_1$ is at most $\frac12$ if $Y\le H_*$; at the end points of $\Sigma_1$ this follows by continuity.
```

**4. cosmetic, line 610 (Lemma 6.2).** The maximum principle in the unbounded domain needs that V is bounded and has the boundary values 0 on the two half-lines and at infinity. True, not said.
OLD:
```latex
By the maximum principle in $\Omega\setminus T_0$ we get
```
NEW:
```latex
The function $V$ is bounded and harmonic in $\Omega\setminus T_0$ and tends to $0$ at $\partial\Omega$ and at $\infty$. By the maximum principle in $\Omega\setminus T_0$ we get
```

**5. minor, line 632 (Lemma 6.3).** If m=k and H'>rho^2 (not a rare case: with H'=underline H it is about 73% of the range 0.001<q<1/2, 0.05<tau<1000 in the variables (q, log tau), and the program uses it), then d_0=k/(1+k), the interval [d_0,k/(1+k)] is one point, and there Z'(d)=H'>q+(1-q)d. So the printed sentence is false in this case. The proof survives, since the point d_0 is already done.
OLD:
```latex
On $[d_0,\frac k{1+k}]$ the function $\mathcal Z'(d)=q+(1-q)d$ is linear, so it suffices to consider the end points.
```
NEW:
```latex
If $m=k$, then $d_0=\frac k{1+k}$ and we are done. Otherwise $\mathcal Z'(d)=q+(1-q)d$ is linear on $[d_0,\frac k{1+k}]$, so it suffices to consider the end points.
```

**6. cosmetic, line 658 (Prop 6.4).** The program does not evaluate the factor 1-q(1-s)+(k/2)(1+s) with k=q/tau at one corner: it bounds the two summands at different corners (q_0, respectively q_1/tau_0). In the same way 1-q+k is bounded by 1-q_1+q_0/tau_1. The program is right, the description is not exact.
OLD:
```latex
The other functions are built from factors that are monotone in each variable, and each factor is bounded by its value at a corner of the box.
```
NEW:
```latex
The other functions are built from factors and summands that are monotone in each variable, and each of these is bounded by its value at a corner of the box.
```

## Not checked

- Sections 1 to 4 and the quoted results of [SI], [N93] were used as black boxes. Of the companion paper I only compared the statements of Theorems 1.3(c), 1.4, 1.5 and Lemma 2.1 with the way they are quoted (they agree), and I read the proof of Theorem 1.4 there. Theorem 1.3 of this paper was only tested numerically (3540 random sets, no violation), not proved again.
- own_float.py assumes that math.atan, asinh, acosh have a relative error below 1e-14 (they are widened by this amount); own_interval.py and cert_FI.py trust python-flint 0.9.0.
- truth.py, step65.py (second half), finite_t.py are floating-point or non-rigorous tests, not proofs.
- The other programs in the code folder (check_FI.py, check_geometry.py) were not opened.
- Disclosure: when I started I displayed the report of the other helper once. It was then an empty skeleton (only "in progress"), so no finding of another reader is used here. No file named internal_*, *AUDIT* or *audit* was opened. The notes of the main auditor was not opened.

Status: complete. Finished 4:43 AM PT, equation numbers corrected 4:44 AM PT.
