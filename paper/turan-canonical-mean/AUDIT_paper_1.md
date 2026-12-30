Curated by Paata Ivanisvili

# N129, papers turan-canonical-mean (version 0.9) and turan-measurable-progressions (version 2, draft): paper audit, auditor 1
**Paper 1, turan-canonical-mean: ACCEPT WITH FIXES** (fatal 0, major 0, minor 5, cosmetic 2). main.tex md5 7d781e365fcb6867ed5373b868061aa6, 25 pages, read completely.
**Paper 2, turan-measurable-progressions: ACCEPT WITH FIXES** (fatal 0, major 0, minor 2, cosmetic 1). main.tex md5 5e19e3b3ed585e9d496214c71245ac34, 19 pages, read: Section 11 and all changes against version 1.3.
Started 10:06 AM PT, finished 10:54 AM PT, 30 December 2026. The report of the other auditor was not opened. Nothing was changed in the papers. Programs: folder n129_AUDIT_paper_cm_1_code.

**The most important point is C1:** Theorem 4.1 of paper 1 answers a question that a final paper of the series and sheet N125 call open; paper 1 does not say this and calls the statement "not new".

## Main statements
| statement | proof | result |
|---|---|---|
| Paper 1, Theorem 1.1(a) | Lemma 2.4, Propositions 3.4, 6.2, Lemma 6.1 | VALID |
| Theorem 1.1(b) | Theorem 4.1, Proposition 5.5, Lemma 2.4 | VALID |
| Theorem 1.1(c), constant 9 | Section 7, (7.5)-(7.10), program constant9.py; my own maximum 2.17361, my own bound 2.17715, needed 2.18822 | VALID |
| sentence on 2e after Theorem 1.1 | polynomials | VALID WITH FIX (C2) |
| Theorem 1.2 | Sections 5 and 6 | VALID |
| Theorem 1.3 | Lemmas 8.1-8.4, Proposition 3.6 | VALID |
| Theorem 1.4 | Section 9 | VALID |
| Theorem 4.1 | Proposition 4.3, derived twice | VALID; description in Section 1.6: C1 |
| Paper 2, Theorems 11.1, 11.7, Corollary 11.8 | Lemmas 11.2-11.4, Proposition 11.5 | VALID |


## Part 1. turan-canonical-mean: what was derived again

### Sections 1.1, 1.2, 2, 3
| statement | what I derived again | result |
|---|---|---|
| 1.2, polynomials | log\|b-w\| minus the potential is harmonic off [0,1] with value 0 at infinity | VALID |
| Lemma 2.1 | arg T, leading coefficients, sum of the roots ey+const, (2/pi)arccos(1-s) <= sqrt s, chi ~ -1/z and both boundary values | VALID |
| Lemma 2.2 | chi is real off E and i pi times the density on E; signs | VALID |
| **Lemma 2.3** (a), (b), (c) | int theta = pi N_0/c; bathtub in G; arcosh(1+2N/(c delta)); means over the Cauchy law: factor (2/pi)(pi/sqrt 2)=sqrt 2; \|q-i tau\|^2 >= \|q\|^2+tau^2 because Im q <= 0; in (b) the part E minus A gives -theta log tau; in (c) tau=N/(beta^2 delta) | VALID |
| (2.1)-(2.4), Lemmas 2.4, 2.5 | kappa=theta^2; subharmonic in the component U, boundary point epsilon_1 different from epsilon_0 | VALID |
| Lemmas 3.1, 3.2, (3.1)-(3.3) | against [L5, Lemmas 3.1, 3.2]; Harnack in the disc of radius 4 | VALID |
| Lemma 3.3 | s_0 >= 0 because beta^2 <= \|J\|/delta; tail 2 beta | VALID |
| (3.4), (3.5), Proposition 3.4 | N >= (m+S)/7; 2/3+1.001/pi=0.98530, log 0.9854=-0.01471 | VALID |
| Lemma 3.5 | signs in (a), (b); (c): log\|p-hat(x-iY)\|=U+SY/2, p-hat'/p-hat = d_x+i d_Y; (d): gradient length P_Y/Y, [L5, Lemma 2.1] | VALID |
| **Proposition 3.6** | 1-\|omega\| >= y/(12 kappa); half circles; \|int v\| <= C(kappa s)^{1/2}; phi(1+x) <= 1/x; (3.11): H(0), 1-(2/pi)arctan a; Hardy's lemma, l <= M; B(delta)=y+y/cosh y-tanh y | VALID |
| **the number 0.11** | log(1+e^{-2})=0.1269 for y<=1; (sinh y-y)/cosh y increases (its derivative has the sign of sech y-1+y tanh y >= 0) and is 0.1135 at y=1 | VALID |


### Section 4 (zeros in discs)
| statement | what I derived again | result |
|---|---|---|
| **Lemma 4.2** (simplified) | D(1-nu J)=D-nu; number of monomials binom(m+k,k); (k!)^2 >= (2k)!/4^k; terms k>m: (4e kappa R)^k, sum <= m sqrt(kappa R) with room 0.011 | VALID |
| Proposition 4.3, Step 1 | v(z_2)=eps m by the second bound; Harnack | VALID |
| Step 2 | Phi'+m E_0'=h(x)/x-h(1); x z_0 in the annulus for x_-<=x<=x_+; both tails; everything uniform in m | VALID |
| Step 3 | Rouche in the annulus; winding numbers -1, -m, -(m+1), 0; oscillation of log\|A\|; needs kappa_*<K^{-3/4} | VALID |
| Step 4 | Psi'; 3 eta m\|t\|; 8 eta y(t) with 1.5 < 16/pi^2; J_0=2 pi e^{-(m+1)}(m+1)^m/m!; order eta, K', K, kappa_* | VALID |
| Theorem 4.1 | I_nu(0)=1, symmetry, Newton; complete Reinhardt domain; weights 1-m eta, eta,...; eta may depend on m because only the supremum is contradicted | VALID |


### Section 5 (small spread, small gaps; new arrangement)
| statement | what I derived again | result |
|---|---|---|
| Lemma 5.1 | 2 kappa_* m'/S >= 4; [L3, Corollary 2.2(b)] with l=pi/0.65; added numbers do not make gaps larger | VALID |
| (5.1), (5.2) | basis change; uniqueness of q | VALID |
| Lemma 5.2 | invariance under Moebius maps of g and automorphisms of the disc; area theorem | VALID |
| Lemma 5.3 | antisymmetric element of V tensor V; injectivity also at common zeros; disc 0.0645; strip 0.0360+0.1176=0.1536 | VALID |
| **Lemma 5.4** | weights N theta_j; the three formulas; f(u)=u r, s=0; limit i(lambda-mean)/(N+1); \|lambda-mean\| <= h(N-1)/2; 0.4749<pi/4; the same for Lambda+lambda with N+1 | VALID |
| **Proposition 5.5** | (5.6) from the derivative i sum lambda_j/(m+1) at t=(y,...,y); b<=0.6: 0.511>0.096; b>0.6: log 1.5-0.16>0; x>b: 1-b >= 0.16(1-b); (b) with Lemma 2.5, A=E | VALID |


### Section 6 (small sets, constant 4; new arrangement)
| statement | what I derived again | result |
|---|---|---|
| **Lemma 6.1** | D_k >= (k-m)/m because 3/pi<1; sum log(m/j)<=m; (2.3) with \|x-w\|<delta gives C for every zero; 1.6m against m(1+0.4775(1+2r_0)); C_2 >= 10 C_3 | VALID |
| reduction in case (A) | base point fixed, steps of Proposition 3.4 while S>=3m' | VALID |
| **Lemma 6.3** | Lemma 3.3 twice; theta L <= C_2 | VALID |
| **Lemma 6.4** | width 4r_0+2r<=4r; (m+S)/N<=1/r; M delta/(kappa N) <= C delta^{3/4}e^{sqrt L}; theta log(N_2/N)<=C_2 L^{-1/2}/2; condition of Lemma 2.3(c) | VALID |
| **Lemma 6.5** | t-hat; scaling of (5.5) to [0,b]; log 2+0.16<1 | VALID |
| **Lemma 6.6** | Case 1; Case 2: J_0 in [0,2b], (6.2), scaling by 2b, loss m log 2 on mass theta, k_1 absorbed, (eta/2)log 2 against C theta log(1/theta) | VALID |
| **Proposition 6.2** | (1) eta sqrt L=L^{1/4}; (3) xi>=(1-eta)m/b also at b=1; r/rho_1=rho_1; 1+v^2/8-2 eta; no loss depends on m | VALID |
| Remark 6.7 | the last list is a sublist of a block with the same spread | VALID |


### Section 7 (constant 9; new: treatment of v, Lemma 7.4)
| statement | what I derived again | result |
|---|---|---|
| (7.1), V_m finite | concavity; works for every point x, not only the maximum (used for (7.4), 0<x<1) | VALID |
| **Lemma 7.1** | bounded L^2 norms; compactness of (x,s); x_0<s_0: alpha(h(x_0)-ave h-m+o(1)) with h(x_0)-ave h >= Psi_0; h'(0)=-m; (7.4) in the three ranges; (7.5) | VALID |
| (7.6) | from (3.4), xi=-m | VALID |
| **Lemma 7.2** | K_1, K_2; all integrals by hand and by quadrature (`sec7.py`): 1.0219, 0.00024, 0.1963 (bound 0.5427), 0.1551, 0.5552 (bound 0.6731), 0.1394; norm 1.3074 | VALID |
| (7.8) | far zeros: dm+(S/pi)(rho-3/4); g(3/4)=3.9755; (arsinh 20.3-arsinh 0.1)/pi=1.1474 | VALID |
| **Lemma 7.3** | Fatou, limit mu m int log^+ dt/t^2, both signs of t; convexity with equality for l>=l_0; mu=0 | VALID |
| **Lemma 7.4** | concavity on two halves: 1/12, 7/12, 1/4, 3/4; monotone in mu, B, s; s>=8. Program of the paper: 2.18745. My own check (`lemma74.py`): exact maximum 2.17361 at s=2.09, d=0; own cell bound 2.17715; s>=8: 2.077. Needed: 2.18822 | VALID |
| end of the proof | dTheta/dv <= 0.4502/(5B), 5B >= 2.297; (m-1/5)(v-log 9) <= -0.009+C_eps | VALID |


### Section 8, Lemmas 8.1 to 8.3
| statement | what I derived again | result |
|---|---|---|
| (8.1), (8.2) | int_0^infinity (e^s-1)^{-1/2}ds=pi | VALID |
| Lemma 8.1 | [L4, (4.2)], [L4, Prop. 3.2]: nu-k zeros of the Wronskian, factor (k-1)log(e(S+4nu)/((k-1)rho)) | VALID |
| Lemma 8.2 | [L4, Lemma 6.2] needs at most 2n elements in every step: 3n/2+theta n+q; R, then kappa_1; \|B\| <= A(4e^{-C_4 n})^{1/(2n)}; three times log 2 | VALID |
| **Lemma 8.3** (one reader so far; derived twice) | d <= n'-k, gamma N_0 <= k s_0 n from [L4, Lemma 8.1]; (8.4): subharmonic off the arc, at infinity value 0, concavity of the sine needs gamma<=pi; nodes: spacing 2rho_x/(k-1); eps=gamma rho_x in [L4, Prop. 8.2]: eps(N_0+sum)=rho_x Z_x<=1/8; sum_l 1/((l-1)!(k-l)!)=2^{k-1}/(k-1)!, k^k/k!<=e^k; \|alpha-tau_j\|>=\|alpha-tau_j'\|/2 in all cases; at most two t in [-1,2]; Jensen with the power 1/4; k log n <= kappa_0 n | VALID |


### Lemma 8.4, Theorem 1.3, Theorem 1.4 (one reader so far)
| statement | what I derived again | result |
|---|---|---|
| **Lemma 8.4** | g in H of the intersection of the lists; (1) (N/rho+s_0 n/2)/n per factor; (2) \|K(u)\|<=u^{N-1}/(N-1)!, n^N/N!<=(e/eta)^{eta n}; (3) beta>0, lower bound for beta from Lemma 3.3 depends on eps, delta_0 only, \|X\|>=beta^2 delta_0 by Lemma 2.1(c); (4) order rho, eta, n | VALID WITH FIX (C3: trivial case N=0) |
| **Theorem 1.3** (8.5) | smallest block with multiplicities loses an element in every step; S(p_j)>=K\|B_j\|>=K(order+1); n_1<=3n/2; eta eps n<=eta n_1; kappa_0 n<=eta n_1/2; all four cases; C absolute; n_0 depends on q_0 only through Lemma 8.2 | VALID |
| **Theorem 1.4** | (9.1): n<=2(n-1); pigeonhole for I_1; E_2; four cases at the end; used for the base point 0 only; Cm_0<=eta(n-1) | VALID |
| Remark 9.1 | mean of log(1-a^2cos^2)=2log((1+sqrt(1-a^2))/2); sum over odd k: 1.38629+0.05803+0.02030+0.01029+... | VALID (1.50606) |


### Section 4, derived a second time (because Theorem 4.1 answers a question that a companion paper calls open)
| step | what I derived again | result |
|---|---|---|
| Lemma 4.2 | D^{m+1} prod(1-nu_j J)=prod(D-nu_j); binom(2k,k)<=4^k; sum over k>m with 4e/500; e^{3u}+u<=e^{4u} | VALID |
| Prop. 4.3, Step 1 | sqrt K(sqrt K+1)/(K-1)=sqrt K/(sqrt K-1) -> 1; Harnack; \|g'/g\|=\|grad v\| | VALID |
| Step 2 | I_0=e^m m!/m^{m+1}; range [K^{1/2},K/4]; both tails, uniformly for m>=1 | VALID |
| Step 3 | Rouche; winding numbers -1, -m, 0, sum -(m+1); all nu_j in D(s_0); oscillation eps m | VALID |
| Step 4 | Psi'; 3 pi^2/4=7.40<=8; J_0=2 pi e^{-(m+1)}(m+1)^m/m!; no zeros in K<=\|z\|<=2K | VALID |
| End of the proof | I_nu entire, symmetric, I_nu(0)=1; 1/I_nu on a complete Reinhardt domain, logarithmic convexity, weights 1-m eta, eta; sup argument | VALID |


### Sources of paper 1, compared with the original
| quote | source | result |
|---|---|---|
| [Fr]: one of the two farthest frequencies, geometric mean, constant not specified, complex frequencies | arXiv:2606.24823, abstract, Theorem 1.2 | quoted correctly (for complex frequencies with the factor exp(\|I\| max\|Re\|)) |
| [No, Theorem 1.2] | arXiv:2203.10746v1, Section 1.3 | the statement is there, for all complex A, B in the unit polydisc; but the proof is written only for orders d<=N, and Section 4.7 treats d=N+1, m=0 (issue C1) |
| [Ha, Theorem 7], c=0.025 | Pacific J. Math. 44 (1973), p. 123 | quoted correctly; max{0.025, 0.15 n^(-1/2)}/Delta |
| [Ti] | only through Hayman (Theorem A there: at most n-1 zeros for small R Delta) | the original was not opened |
| [NSV]: moving zeros for polynomials | arXiv:math/0108212, Section 2 | quoted correctly ("Markov-type moving zeroes argument", only mentioned there) |
| [S]: bound for \|E\|/\|I\| near 1 | paper/small-exceptional-sets, Corollary 1.2 | quoted correctly for different frequencies; lists with repetitions by uniform limits. STATUS.md names a wrong folder (issue C7) |
| [L1]: constant 4 for intervals | paper/turan-exact-l2, Theorem 1.3 | quoted correctly |
| [L2]: progression with step >=2.8/\|I\| | Theorem 11.1 of paper 2 | quoted correctly |

Own numerical tests (programs thm12.py, thm12b.py, thm11c.py): Theorem 1.2, lists with n=2,...,5 and gaps <=0.65, about 20 minutes of random starts, E with 1-4 intervals, all b: largest D/(n-1)-log(4/|E|) is -0.00015 for n=2 (refined cells) and negative for n=3,4,5. Theorem 1.1(c), n=2,...,5, sublevel sets: largest base 5.38 < 2e = 5.4366 < 9.


## Part 2. turan-measurable-progressions, version 2
Compared with version 1.3 (md5 3bc8e24497a008cbaaca8afcf536a025): changed are only the abstract (2 sentences), Section 1.1 (last paragraph), one sentence at the start of Section 1.2, the last paragraph of Section 1.2, half a sentence in Section 1.3, the paragraph "General frequencies" in Section 9, the new Section 11 and four references. No theorem or proof of Sections 1-10 is changed.

| statement | what I derived again | result |
|---|---|---|
| Lemma 11.2 | subharmonic in both domains, also at infinity; Fatou with the continuous majorant; upper limit at the circle | VALID |
| Lemma 11.3 | w/(w-zeta)=(1/2)(1-(zeta+w)/(zeta-w)); 1-Phi=-2B/(1-B); moments of B(w) | VALID |
| Lemma 11.4 | r increases; a(pi/2)=log 2, a(pi/4)=log 2+2G/pi; log 2-2G/pi=0.110025; r(0.7)<0.0277 | VALID |
| Proposition 11.5 | q_n by reflection t -> -t; mu<=N mu_0; rearrangement log 1/sin(pi s/(2l)); value \|E\| a(pi\|E\|/(2Nl)) | VALID |
| **Theorem 11.1** | three cases of K (log(4/3.6)=0.10536<0.11; 1.38467<1.38629); zero coefficients; binomials with j-2 and j-1; sum 2^{n-1} | VALID |
| exactness after Theorem 11.1 | sublevel sets of (1+w)^{n-1}, \|I\| a multiple of the period | VALID |
| Remark 11.6 | 2/gm=exp a(D\|I\|/4); threshold D\|I\|=2.79371 | VALID |
| **Theorem 11.7** | Chebyshev for F; k!<=j^k; variation of constants; j -> j log(e(S/(2j)+1/rho)) increases, derivative >= log 4 | VALID |
| **Corollary 11.8** (one reader so far) | m=0: 0.10536(n-1)>=n/20 for n>=2; order eta, rho, kappa_0; (n-m-1)log(4/delta)<=(n-1)log(4/delta); for K=3.6: -0.10536+0.01005<-0.09; -0.09(n-m-1)+n/200+log(m+1)<=-n/20 | VALID |
| quote [L3, Lemma 4.3], constant 102 | paper/turan-constant-four-lists, \|I\|=1, n terms with repetitions, frequencies in [-S/2,S/2], 0<rho<=1/4 | quoted correctly |
| quote [AV, Theorem 1.1] | arXiv:1810.12413 | quoted correctly |
| quote [Pr, proof of Corollary 1] | author's file, p. 2 and Section 3 | quoted correctly |
| quote [N2, Theorem 1.4], 16e/pi=13.84<14 | as in version 1.3 | original not opened; agrees with the quotation in [FM, Theorem 1] (constant 14) |

Own test of Theorem 11.1 (6 values of D|I|, 6000 random sums each, sublevel sets, all coefficients): largest quotient per factor 1.0000 (K=2), 0.956 (K=3.6), 0.934 (K=4). The program check11.py of the paper confirms this.


## Part 3. Issues
No FATAL issue, no MAJOR issue. All replacements below were applied to copies: every old text occurs exactly once, both papers compile with 25 and 19 pages, no warning, no bad box (`fixes.py`).

### Paper 1, turan-canonical-mean
**C1. MINOR, to be fixed before printing (credit; contradiction to a companion paper and to sheet N125).** Section 1.6, "Zeros in discs", lines 129 and 133. The companion paper *The number of zeros of an exponential polynomial in a disc* (paper/exponential-polynomial-zeros, final) asks in Section 4.1 exactly the question that Theorem 4.1 answers, and says that the proof in [No] is given only for the Taylor coefficients of order at most N, and that the step to larger orders could not be completed. I read [No, Sections 4.6, 4.7]: this is right (Theorem 4.9 is for d<=N; Section 4.7 treats d=N+1, m=0). Paper 1 says only "So the statement is not new" and does not cite the companion paper. Sheet N125 (problem.tex, line 84, hypothesis (H)) says "(H) is not counted as proved". I derived Section 4 of paper 1 twice; Theorem 4.1 proves (H). Also, the paraphrase has real frequencies, but the equivalence is true for complex ones, as in Theorem 4.1.
Line 129, old:
```latex
says that a sum of $m+1$ exponentials with frequencies in $[-\sigma,\sigma]$ has at most $m$ zeros in every disc of radius $\kappa_*m/\sigma$. By the formula of Harish-Chandra, Itzykson and Zuber this is equivalent to the statement that
```
new:
```latex
says that a sum of $m+1$ exponentials $e^{\nu_jz}$ with complex $\nu_j$, $|\nu_j|\le\sigma$, has at most $m$ zeros in every open disc of radius $\kappa_*m/\sigma$. This answers the question in \cite[Section~4.1]{L6}. By the formula of Harish-Chandra, Itzykson and Zuber the theorem is equivalent to the statement that
```
Line 133, old:
```latex
for all $N$ and all diagonal matrices $A,B$ of norm at most $1$. This is Theorem~1.2 in a preprint of Novak \cite{No}. So the statement is not new. Our proof is independent
```
new:
```latex
for all $N$ and all complex diagonal matrices $A,B$ of norm at most $1$. Novak states this in a preprint \cite[Theorem~1.2]{No}. The proof there is reduced to bounds for the Taylor coefficients in $z$. They are proved for the orders up to $N$; for larger orders a mechanism is described \cite[Section~4.7]{No}, and we could not complete this step, see \cite[Section~4.1]{L6}. Our proof is independent
```
New entry before `\bibitem[La]{La}`:
```latex
\bibitem[L6]{L6}
Curated by Paata Ivanisvili, \emph{The number of zeros of an exponential polynomial in a disc}, companion preprint, 2026.
```
**C2. MINOR.** Section 1.1, line 70. The number 2e is obtained only if E lies near an end point of I; for E in the middle of I the polynomials give e. Old:
```latex
if $E$ is a short interval with the centre $a$.
```
new:
```latex
if $E$ is a short interval at an end point of $I$ and $a$ is the centre of $E$.
```
**C3. COSMETIC.** Lemma 8.4, proof, line 1034. The case of an empty difference is missing. Old:
```latex
Let $\mu_1,\dots,\mu_N$ be the elements of $\Lambda\setminus\Lambda'$, $1\le N\le\eta n$, and
```
new:
```latex
If $\Lambda\setminus\Lambda'$ is empty, then $\HL\subset H_{\Lambda'}$, and the claim is the hypothesis with $\eta\le\eps$. Otherwise let $\mu_1,\dots,\mu_N$ be its elements, $1\le N\le\eta n$, and
```
**C4. MINOR.** Section 9, line 1079. [S] is written for sums of n exponentials without multiplicities, here all lists are admitted. Old: `By \cite{S} there is a function $\mathcal B$ with` New:
```latex
By \cite[Corollary~1.2]{S}, and by uniform limits for lists with multiple elements, there is a function $\mathcal B$ with
```
**C5. MINOR (credit).** Section 1.6, line 127. Fontes-Merz and Friedland-Yomdin are not named; both generalize (1.1). Old: `The same scheme is used in \cite{L3,L5}. New are the canonical measure and the constants.` New:
```latex
The same scheme is used in \cite{L3,L5}. Extensions of \eqref{eq:nazarov} in other directions are due to Fontes-Merz \cite{FM} (several variables) and to Friedland and Yomdin \cite{FY} (a geometric quantity in place of $|E|$). New are the canonical measure and the constants.
```
New entries, before `[Fr]` and before `[Go]`:
```latex
\bibitem[FM]{FM}
N.~Fontes-Merz, \emph{A multidimensional version of Tur\'an's lemma}, J. Approx. Theory \textbf{140} (2006), no.~1, 27--30.

\bibitem[FY]{FY}
O.~Friedland and Y.~Yomdin, \emph{An observation on the Tur\'an--Nazarov inequality}, Studia Math. \textbf{218} (2013), no.~1, 27--39.
```
**C6. COSMETIC.** Section 1.6, line 139. [L2] is a companion paper too, and [L1] is not used in a proof. Old: `The papers \cite{L1,L3,L4,L5,S} are companion papers. We use from them the exact statements that we quote.` New:
```latex
The papers \cite{L1,L2,L3,L4,L5,L6,S} are companion papers. In the proofs we use from \cite{L3,L4,L5,S} the exact statements that we quote.
```
**C7. MINOR (record, not the paper).** STATUS.md, line 60: [S] is not `paper/turan-small-sets-2`; that paper has only conditional results. New: `[S] paper/small-exceptional-sets, Corollary 1.2 (version 1, md5 e70763daad7cd56437f16b6c62642ae3)`. Line 73 should name the state of the proof in [No] as in C1.

### Paper 2, turan-measurable-progressions
**P1. MINOR (contradicts paper 1).** Section 1.3, "General frequencies", line 132. Old:
```latex
For arbitrary real frequencies Nazarov's constant $316$ is the best one in the literature that we know.
```
new:
```latex
For arbitrary real frequencies Nazarov's constant $316$ is the best one in the literature that we know; in the companion paper \cite[Theorem~1.1]{L4} it is replaced by $9$.
```
**P2. MINOR (conditions are missing).** Section 1.2, last paragraph, line 118. Old:
```latex
Moreover, a small number of arbitrary additional frequencies does not matter, up to a factor $e^{o(n)}$ (Theorem~\ref{thm:adding}).
```
new:
```latex
Moreover, $o(n)$ arbitrary additional frequencies do not matter, up to a factor $e^{o(n)}$, if the spread of all frequencies is $O(n/|I|)$ and $|E|/|I|$ is bounded from below (Theorem~\ref{thm:adding} and Corollary~\ref{cor:almost}).
```
**P3. COSMETIC.** Reference [L4] has no version, but paper 1 cites this paper as version 2. Old: `lemma for measurable sets}, companion preprint, 2026.` New: `lemma for measurable sets}, companion preprint, version~1, 2026.` (if paper 1 is printed as version 1).


## Part 4. Optional improvements
1. Paper 1, Section 1.6 or after Lemma 2.1: with the Hilbert transform H the canonical measure is dw_E = (2/(pi|E|)) cosh((pi/2) H1_E) 1_E dx, because G=(T+1)/(T-1) and log|T| = pi H1_E on E (checked also numerically, 4e-14). So Lemma 2.1(b) contains the theorem of Stein and Weiss (J. Math. Mech. 8 (1959), 263-284) on the distribution of H1_E. One sentence would connect the measure with known objects.
2. Paper 1, Theorem 1.1(c): in my search (n=2,...,5, sublevel sets) the largest base was 5.38 < 2e = 5.4366. The question whether 2e is the best constant in (c) could be asked in Section 9.
3. Paper 1, before (7.8): name Lemma 7.2; it has no reference in the text.
4. Paper 1, last remark: `\cite[Theorem~11.1]{L2}` in place of `\cite{L2}`.
5. Paper 1: c_0 is a constant in Section 1.1, Theorem 1.4 and (9.1), and a point in Section 1.5 and Lemma 6.1. One of them could get another letter.
6. Paper 1, Lemma 6.6, Case 2: the set E cap [0,2b] may contain an isolated point; "up to a null set" is enough.
7. Paper 1, abstract: Theorem 4.1 is of interest without the rest of the paper (it is a complete proof of a statement whose proof in [No] is not complete); one sentence could mention it.
8. Paper 2, proof of Theorem 11.1: "By Lemma 11.4" at the first estimate; the lemma has no reference in the text.
9. Paper 2, Section 9, "General frequencies": [L4] has the constant 4 also for all sets E if the spread is at most kappa(n-1)/|I| or all gaps are at most 0.65/|I|.
10. After publication, consequences for problem N125: a dated note in Section 4.1 of paper/exponential-polynomial-zeros (the answer to the open question is yes, by Theorem 4.1 of paper 1), and on the sheet of N125, problem.tex line 84: hypothesis (H) is then proved, with it the case of two multiple frequencies in the next item (Claeys and Wielonsky).

## Part 5. Credits and formal points
| point | result |
|---|---|
| Turan, Nazarov, Remez, Friedland | named in both papers, statements right (Friedland compared with arXiv:2606.24823) |
| Fontes-Merz, Friedland-Yomdin | missing in both; for paper 1 see C5, for paper 2 not necessary |
| Zygmund | only in the title of [N1] (paper 2); no result of his is used, no citation is needed |
| search for earlier results | outside of the companion papers no source found for the constant 4 on small sets, for an explicit constant below 316 for all sets, or for w_E |
| author line, pdfauthor | "Curated by Paata Ivanisvili" in both papers and both PDF files |
| acknowledgment sentence | exact in both |
| names of companies or products, e-mail addresses | none except in the acknowledgment sentence |
| build | 25 and 19 pages, no warning, no undefined reference, no bad box; the text of the supplied PDF files is that of main.tex |
| bibliography | every entry is cited in both papers |
| cross citation | paper 1 -> paper 2 as version 2 (right); paper 2 -> paper 1 without version (P3); contents consistent after P1 |

## Part 6. Sources that I could not open
[Ti] (only through Hayman, Theorem A), [La], [Vo] (only through the companion paper [L3]), [Go], [Le], [Bo], [Re], [Tu], [Na], [FY]; [FM] only first page and Theorem 2. Of paper 2 I opened only the sources of the new Section 11; the others are unchanged since version 1.3.
