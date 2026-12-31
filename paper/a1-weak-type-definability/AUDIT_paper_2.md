Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 5 (issues 1, 3, 4, 5, 6). Cosmetic: 1 (issue 2). All proofs were checked line by line, both parts and the appendix; both numbers of Theorem 1.3 were recomputed with the published programs and compared with own programs.
Two of the minor issues (4, 5) are formal gaps in the certificate of the second number, at the levels 1e-17 p and 5e-11; I closed both by own runs, and the number 1.26915 does not change. They have to be repaired before the paper says that "all rounding errors are controlled".

Paper: `n027_paper_def_audit_version/main.tex`, md5 4a938b22511df498bfd294b378610353, 37 pages, "The best constant in the weighted weak-type inequality has no formula" (N027).
Paper audit 2, 30 December 2026, begun 16:26 PT; last save 18:44 PT. The report of the other auditor was not opened.

# Paper audit 2 of "The best constant in the weighted weak-type inequality has no formula"

## Statements

| Statement (number in the PDF) | verdict | remark |
|---|---|---|
| Theorem 1.1 (a) (not definable in an o-minimal expansion), (b) (not in a Hardy field) | VALID | given Theorem 1.3; Miller's dichotomy, Rosenlicht-Singer |
| Theorem 1.2 (asymptotics with P, Lipschitz, period 1) | VALID | Theorems 3.1 and 5.1, Lemma 2.6 |
| Theorem 1.3 (two numbers) | VALID | computer-assisted; Theorems 4.1 and 6.1; both runs repeated |
| Proposition 2.1 (Y1)-(Y5) with Appendix A | VALID | all six steps |
| Lemmas 2.2, 2.3, Proposition 2.4, Lemmas 2.5, 2.6 | VALID | |
| Theorem 3.1, Lemmas 3.2-3.5 | VALID | o(1) uniform along every sequence with convergent phase; subsequences give the full statement |
| Theorem 4.1, Lemmas 4.2, 4.3, Remark 4.4 | VALID | programs read line by line, runs identical |
| Theorem 5.1, Corollary 5.2, Proposition 5.3, Remark 5.4 | VALID | |
| Lemmas 5.5, 5.6, Corollary 5.7, Proposition 5.8, Lemmas 5.9, 5.10 | VALID | |
| Lemma 5.11 (expansion) | VALID WITH FIX | last sentence (error term for p = 0), issue 3 |
| Lemmas 5.12-5.16, Proposition 5.17, Lemma 5.18 | VALID | |
| Theorem 6.1, Lemmas 6.2-6.4, Proposition 6.5, Lemmas 6.6-6.8 | VALID | |
| Section 6.7 (what the programs verify) | VALID WITH FIX | issues 4, 5 (gaps at the level 1e-17 p and 5e-11, closed by own runs), 6 |
| Remark 6.9, Section 7, Remark 7.1 | VALID | Remark 6.9: its two other certificates were not repeated |

## Issues

(Classes: fatal / major / minor / cosmetic. Line numbers of main.tex with the md5 above.)

**1 (minor, credit). Section 1.5, line 101: "Lower bounds are in [NRVV15, NRVV18, IV17, Os21], following ideas of [LNO] for the Hilbert transform."** [NRVV15] (June 2015) and [NRVV18] (arXiv December 2016) are older than [LNO] (arXiv 1710.07700, October 2017), use Bellman functions, and give only a power of the logarithm smaller than 1 (Q (log Q)^(1/3)/515 for Q >= 4 in [NRVV18]). Only [IV17] says that it follows [12] = [LNO] (abstract and Section 2). The companion paper [Ex] has it right. Replacement for the sentence: `Lower bounds with a smaller power of the logarithm are in \cite{NRVV15,NRVV18}; the order $Q\log Q$ is in \cite{IV17}, following ideas of \cite{LNO} for the Hilbert transform, and in \cite{Os21}.`

**2 (cosmetic). Numerical values without error bounds: line 90 ("Numerically 1.26891 <= P <= 1.26922"), line 1471 ("The computed values lie between 1.26891 and 1.26922"), line 512 ("1.26922 and 1.26891").** 1.26922 is the value at log2(5/4), but this is not the maximum: in my computation P is larger than at log2(5/4) = 0.3219 by 1.2e-5 at the phase 0.25 (with the h of the certificate and with my own h) and by 1.3e-5 at 0.275. And these values belong to the lattice with 256 points per octave; my own h (all chords) gives values that are larger by about 4e-5 at equal resolution (16, 24, 32, 48 points per octave). So the last digit is not reliable. Replacements: line 90 `Numerically $P$ takes its values between about $1.2689$ and $1.2693$, and the graph of $P$ is close to that of a sinusoid.`; line 1471 `The computed values lie between about $1.2689$ and $1.2693$, and the graph is close to that of a sinusoid.`; line 512 `The computed values without error bounds are about $1.2692$ and $1.2689$.`

**3 (minor). Lemma 5.11, last sentence, and its proof: "If p = 0, the error term is O(kappa delta A(u) l^C / Lambda + delta^4)".** This is not true under the hypotheses of the lemma: the term (kappa^2/4) k(u)^2 = kappa delta k(u)^2/(4 Lambda) has no factor u (example: k(u) = 1-u, d_0 = u = Lambda^(-1/2)). It is true where it is used: in Section 5.7 d_0 = u_c/2 >= l^(-4)/4, and in (5.34) k-natural(u) <= C l u for u <= u_f/2. Replacements: in the lemma `If $p=0$ and $k(u)^2\le\ell^Cu$, the error term is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.`; in the proof `for $p=0$ they contain a factor $u$ or are $O(\kappa^2k(u)^2)$, except for squares of $O(\delta^2)$.`; before (5.34) `For $u\ge\Lambda^{-1/2}$ Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$, and $k^\natural(u)^2\le\ell^Cu$.`

(Lines for issue 3: 825, 832, 1078.)

**4 (minor, certificate and text). Section 6.7, "Contact" (line 1416), and `upper_outer.cpp`: two statements about W are not what the program verifies.** Both concern (D), the numbers are of size 1e-17, and I closed both gaps by an own computation (section "Runs").
(a) "The program checks that W satisfies (6.7) ... with a margin for the rounding errors in f." This is true at the points of X (margin 1.49e-16 in units p(1-u)/D). At the inserted nodes (t_* and the eight points) outside the contact set there is no margin; the program tolerates a violation up to 3e-17, and its log shows -9.2e-18. In exact arithmetic the condition really fails there, by up to 8.7e-18.
(b) For the pairs with y_{i+1}y_J closer than 1e-5 to a level (18 pairs for Phi and 18 for F; the counter 34 in the log of Phi counts most of them twice) lambda is closer to 1 than (1+1e-5)^(-1), down to 1-lambda = 1.6e-6. For these lambda the condition (6.7) is not evaluated; the program only prints that the margin is then smaller by the factor (1-lambda)/1e-5, that is about 2.4e-17, which is less than its own rounding bound.
Repair: insert the function `repairW` (appendix of this report) after the test of W and at the place where lambda = p_b/P is used. In the paper replace the two sentences "The program checks that $W$ satisfies ... (On the axes the two functions are equal.)" by `The program checks that $W$ satisfies \eqref{eq:latconc} at the nodes with $xy\ge\frac1{30}p_1$, and that $W$ is larger than the computed level function for $\lambda p_1$ in the cells with $\frac1{30}p_1\le xy\le\frac1{10}p_1$. (On the axes the two functions are equal.) At the points of $X$ there is a margin for the rounding errors in $f$. At $t_*$ and at the eight points, if they do not belong to $\mathcal C$, there is equality up to rounding errors; there we first replace the value of $W$ by the value for which there is equality, if this is larger. This changes $W$ by less than $10^{-17}p$, and \eqref{eq:latconc} is checked with $113$ bits after this change.` And replace "This gives (D), with $\lambda=(1+10^{-5})^{-1}$ or closer to $1$." by `This gives (D), with $\lambda=(1+10^{-5})^{-1}$. For a few pairs $y_{i+1}y_J$ is so close to a level $p_1$ that $\lambda=y_{i+1}y_J/p_1$ is closer to $1$, $1-\lambda\ge1.6\cdot10^{-6}$; for them \eqref{eq:latconc} has been checked with this $\lambda$.`

**5 (minor, certificate). `upper_inner.cpp`: the inequality (6.17) is not checked at the beginning of the steps.** Section 6.7 says that it "has to be checked at the two ends of the step only". The numbers k0 are computed from J0, then the slopes k1 are changed, and the last evaluation can give a slightly larger J0 (the overshoot term depends on k0, k1). After the last evaluation only the end tau = D is compared. On 2696 of the 15886 steps k0 is smaller than the last evaluation requires, by at most 7.3e-9 (step t = 0.7319). Total cost, if the missing amount is paid in the neutral mode: 4.6e-11. Repair (two lines, appendix); the repaired program gives G_0(2^-11) <= 0.3460788321 and again P(log2 7/4) <= 1.26914523. The text of the paper then needs no change (0.346078833 is still right).

**6 (minor, ancillary files).** (a) `h64.bin` is listed in README.md but is not in certificates/. (It is in the target folder n027_def_final_version/code_E; its sha256 is the one in README.) Without it the second number cannot be verified. (b) The quick test in Section 1 of README.md writes its output to `h64.bin`: `./lower_outer 64 12 h64.bin 3 1 1; ./lower_inner h64.bin ...`. This overwrites the data file of Section 2. Replace both names there by `h64low.bin`. (c) `upper_outer_Phi.log` was made with an older version of the program (md5 6f67741d..., the shipped file has 742e8192... and one more test, "between the nodes"). My run of the shipped version gives the same numbers, and "between the nodes 2.80e-03", 0 violations; replace the log by one of the final version.

## Runs and own computations

Machine: 8 cores, g++ 13.3, programs compiled with the commands of the README; source files identical with certificates/ (md5 compared).

| run | result | published |
|---|---|---|
| lower_outer 256 + lower_inner, b = 5/4 | G_0 >= 0.2651865855; 1.26919141 | the same |
| lower_inner, b = 7/4 | G_0 >= 0.3460389846; 1.26887898 | the same |
| upper_outer, Phi, levels 0..738 (33 min) | 0 violations; 1220346125 cases, 517212554 rectangles, 92 exception lines = 50 pairs, smallest slack 3.400e-15 p | the same (log of an older version, issue 6) |
| upper_outer, F, levels 1..738 (20 min) | 0 violations; 1189431269 cases, 3.414e-15 p | the same |
| upper_outer, F, 320 levels per octave, 0..12 | 0 violations | the same |
| upper_inner with my own phi.bin, b = 7/4 | G_0 <= 0.3460788320; P <= 1.26914523 | the same |

**Repairs of issues 4 and 5, own runs.** (i) Condition (6.7) for W evaluated with 113 bits for all level functions (1078 for Phi, 1077 + 31 for F): margin at the points of X at least 1.478e-16; at the inserted nodes violation up to 8.7e-18; after raising W there (by at most 4.3e-18 p) (6.7) holds at every node. For the pairs with lambda closer to 1, with their own lambda: margin at least 2.42e-17 in exact arithmetic, before and after the raise. So (D) and the conditions with W are proved for all pairs (the slack 3.4e-15 p of the pair conditions is not touched by 4.3e-18 p). (ii) Repaired upper_inner: G_0(2^-11) <= 0.3460788321, P <= 1.26914523.

**Own crude computation (own programs, no common code).** h by value iteration on the lattice 2^(-i/m) with full concave envelopes in rows and columns; limit problem (2.14) by Heun steps in t, J from (2.15), tail added.

| m | P(log2 5/4) | P(log2 7/4) | difference |
|---|---|---|---|
| 16 | 1.269383 | 1.269072 | 3.11e-4 |
| 24 | 1.269314 | 1.269003 | 3.11e-4 |
| 32 | 1.269267 | 1.268957 | 3.10e-4 |
| 48 | 1.269218 | 1.268908 | 3.10e-4 |
| h of lower_outer (256), my march, finest steps | 1.269217 | 1.268905 | 3.12e-4 |

The decrease with m is the interpolation error of the coarse lattice in the march (the same with the h of the certificate). At equal resolution my h gives 4e-5 more than the lower bound h of the certificate, as it must. The certified lower bounds 1.269190 and 1.268878 are below, the upper bound 1.269145 is above. Scan over the phase: maximum near 0.27, minimum near 0.80, form close to a sinusoid, max - P(log2 5/4) = 1.3e-5.

**Own direct computation of C(Q) for small kappa (tests Theorem 1.2 itself; uses only (Y1)-(Y5)).** Value iteration for y and all x_p on the lattice +-2^(-i/m), levels p = 2^(-l/m) down to x_c^2; x_c = C(Q)/(2Q) - 1 read from the zero of y(u,.) for small u. Calibration: Q = 1.05, m = 8 gives x_c = 3.7090e-3; the certified lower bound of [Ex], C(1.05) >= 2.107784, is x_c >= 3.7067e-3. Not rigorous.

| Lambda (kappa) | T - Lambda, m = 4 | m = 6 | m = 8 | extrapolated | minus P(Lambda) | c = T^2 - Lambda^2 - 2 Lambda P |
|---|---|---|---|---|---|---|
| 4.00 (2^-6) | 1.576 | 1.594 | 1.601 | 1.61 | 0.34 | 5.3 |
| 5.53 (2^-8) | 1.572 | 1.593 | 1.602 | 1.62 | 0.35 | 6.5 |
| 8.85 (2^-12) | 1.503 | 1.534 | 1.547 | 1.57 | 0.30 | 7.8 |
| 12.37 (2^-16) | 1.426 | 1.471 | - | 1.52 | 0.25 | 8.5 |
| 19.70 (2^-24) | 1.319 | 1.384 | - | 1.46 | 0.19 | 9.5 |

(Extrapolated with the observed order, about m^(-1.6).) The difference T - Lambda - P decreases, and c grows more and more slowly; this agrees with T = Lambda + P(Lambda) + o(1), P about 1.27, and with a correction of the size (c - P^2)/(2 Lambda). (For kappa = 2^-16 the correction is still 0.25, about 800 times the oscillation 3.1e-4 of P; so the oscillation itself cannot be seen in values of C(Q) that are accessible to such a computation.)

## Question, credits, earlier papers

* **Question.** The passage "It would be natural now ... too difficult for us" is verbatim in arXiv:1612.03958 (12 December 2016), Section 3.2; "[...]" stands for the displayed formula for C(Q). It is not in the published article (I searched its full text). The two quotations from p. 2095 of the article are verbatim, and B is there the function after the reduction of variables. The inequality of the source is (1.1): dyadic, d = 1, |eps_J| <= 1, one-sided level set {... >= lambda}, dyadic A_1 characteristic sup <w>_J / inf_J w. **The paper answers exactly this case** (and signs eps_J = +-1 by [MTS]). What is answered: no formula for the constant; the paper says clearly that single values and large Q are not covered.
* **Credits.** Right except issue 1. Checked with the texts: [NRVV15] (powers of the logarithm below 1), [NRVV18] (Q(log Q)^(1/3)/515, Q >= 4; upper bound quoted there from [LOP]), [IV17] (abstract and Section 2: "follow [12]" = [LNO]), [LNO] (Hilbert transform), [RSS] (abstract: exp, Gamma on (0,oo), zeta on (1,oo)). The bibliographic data agree with Crossref / arXiv (for [Os21] and [Dr] Crossref gave only title, author and year; volume and pages were not checked).
* **[Ex]** is described correctly: least solution of ordered obstacle problems, recursion with explicit rate, 2Q + (1/6+o(1))(Q-1)^2 log2^2(1/(Q-1)), constant 4/(8-e) at infinity, non-definability of the Bellman function in five variables, and the open question on Q -> C(Q). **[MTS]** is used correctly (same constant for signs and for |eps_J| <= 1).
* **Not opened** (no access or book): [Mi], [Ros], [Dr], [DrM], [Spei], [LOP], [Os17], [Os21]. The statements that are used from [Mi] and [Ros] are the known ones; the closure property quoted from [Ros] follows also from the theorem on y' = F(y) for one step and Zorn's lemma.

## Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; sentence "The proofs in this paper were generated using Grok Bot using Grok Build." present; no other names of companies or products, no e-mail addresses in main.tex and certificates/. My compilation: 37 pages, no undefined references, no warnings, only Type 1 fonts. First line "Curated by Paata Ivanisvili" in all programs, logs and in README.md.

## Optional improvements

1. Section 2.1, definition of a jump: add `(the case $z_+=z_-=z$ is allowed)`. The contact relations (5.11) and Step 5(ii) of Appendix A use it.
2. Section 5.1, criterion: say that g itself is biconcave with (2.4) and g(t,t) >= 0 (in all applications it is; "x_0[g] = g" needs it). Replacement for "one has to find biconcave functions $g_p\ge g$": `one has to find a biconcave function $g$ with \eqref{eq:bdry} and $g(t,t)\ge0$, and biconcave functions $g_p\ge g$`.
3. [Ex], open question (1) ("we do not know whether the function C is definable") is answered by this paper; a sentence with a reference could be added there when both are public.

## Appendix: patches for issues 4 and 5

**upper_inner.cpp** (issue 5). After `if(!ok){printf("no convergence at t=%g\n",ta);return 1;}` insert

    kmax(J0,c0,j0,rd,kn); D a0=0; for(int m=0;m<=K;m++)a0=mx(a0,-(k0[m]-kn[m])); // the condition at tau=0 with the J0 of the last evaluation; the missing amount is paid in the neutral mode

and replace `pay=1.01*ta*ep0/eta[j0];` by `pay=-(-1.01*ta*ep0/eta[j0]-a0);`.

**upper_outer.cpp** (issue 4). Before `static double tq=0;` insert the function

    // Condition (6.7) for W=(1-la)Phi+la f, 113 bits, f = stored level function. At the inserted nodes (t*, the eight points) outside the contact set W is first raised to the value for which there is equality.
    // Returns the smallest margin at the other nodes with uv>=P/30, in units p(1-u)/D (negative: failure); also negative if (6.7) fails at an inserted node by more than the rounding of 113-bit numbers.
    static R repairW(const Lev&G,R la_){ const Q la=la_; static thread_local VQ W; W.assign((size_t)N*N,(Q)0); VI en(N,0); for(int i=1;i<N;i++)en[i]=min(N-1,nd(4*G.p/y[i])+2); auto low=[&](int i,R f){int j=nd(f*G.p/y[i]);return j<1?1:j;};
      auto C=[&](int i,int j){return i>=N-1||j>=N-1||j>G.ct[i];}; for(int i=1;i<N;i++){ const R*r=&G.Y[(size_t)i*N]; for(int j=max(0,low(i,1/60.L)-2);j<=min(N-1,en[i]+1);j++)W[(size_t)i*N+j]=C(i,j)?bq(i,j):(1-la)*bq(i,j)+la*(Q)r[j]; }
      vector<VQ> sc(N); { VQ a(N+3),c(N+3); for(int i=1;i<N-1;i++){ changes(nullptr,i,min(en[i],N-2),a); changes(&G,i,en[i],c); sc[i].resize(N+3); for(int j=0;j<N+3;j++)sc[i][j]=(1-la)*a[j]+la*c[j]; } }
      for(int pass=0;pass<2;pass++)for(int i=1;i<N-1;i++)if((ins[i]!=0)==(pass==1))for(int j=low(i,1/40.L);j<=min(en[i],N-2);j++)if(ins[j]&&!C(i,j)){ const Q*w=&W[(size_t)i*N]; const Q v=max(w[j],(w[j+1]/hq[j]+w[j-1]/hq[j-1]+sc[i][j])/(1/hq[j]+1/hq[j-1])); W[(size_t)i*N+j]=W[(size_t)j*N+i]=v; }
      R mr=1e300L; for(int i=1;i<N-1;i++)for(int j=low(i,X0);j<=min(en[i],N-2);j++){ if((G.fam&&i<=js&&j<js)||(C(i,j-1)&&C(i,j)&&C(i,j+1)))continue; const Q*w=&W[(size_t)i*N]; const R mu=(R)(-((w[j+1]-w[j])/hq[j]-(w[j]-w[j-1])/hq[j-1]+sc[i][j])*(Q)min(h[j],h[j-1])/((Q)G.p*(1-yq[i]))); if(ins[j]&&!C(i,j)){ if(mu<-1e-28L)return mu; } else mr=min(mr,mu); } return mr; }

In `solve`, before the last `#pragma omp critical(ed)` (the line with `defmax=max(defmax,de)`), insert

    { const R q=repairW(G,la); if(!(q>0))S.bad("contact certificate, 113 bits",-q,fmt("k=%d fam=%d",k,fam)); }

and in `prep`, after `z.cm=c2; z.r=z.b1;z.lar=z.pb/z.b1->p;`, insert

    { const R q=repairW(*z.b1,z.lar); if(!(q>0))T.bad("contact certificate, 113 bits, lambda=p_b/P",-q,fmt("u=%.6Le v+=%.6Lf",y[a],y[J])); }

An equivalent version was run on all levels (section "Runs"); this version was tested on the levels 556..588: 0 violations.

## Sections (log)

### 16:31 PT. Sections 1 to 3 (first pass, every step derived again)

* **Section 2.** (Y1)-(Y3), (Y5) derived from the definition of U (appendix: see below). Lemma 2.2: Z is C^1 across uv = ql and u = ql, biconcave, Z >= E_1; f(l) = 0.0404 > 0, B(l) = 0, B' = log2(x/l); both kinds of jumps. (2.9) for all x. Lemma 2.3. Prop. 2.4 (needs y <= 1, true). (2.15), (2.17): sum 2^(-i/2) = 2.414 < 2.5. Lemma 2.5(a)-(e): all constants, max of [0.053+(4.2+log2(2+rho))/4+rho]/(1+rho) = 1.353 at rho = 0, so 1.603 <= 1.61. Lemma 2.6. **No error found.**
* **Section 3.** (3.1)-(3.5) with g_1 = A^2/4 + tB; Lemma 3.2(a): equality at s = t, one-sided derivatives, factor 1/chi'; (b), (c). Lemma 3.3 in both ranges (for eta >= 1 uniform in t down to 0), terms M A eta cancel. Lemmas 3.4, 3.5 (Gronwall, eta > Lambda^4 moved down by octaves). Vertex: t_1 = Lambda^(-1/2), delta^2 t_1^3 = kappa delta t_1, V_0 <= |v_*(t_1)|. Limit of the data by monotone convergence. **Theorem 3.1: VALID** (given Prop. 2.1).
* **Lemmas 4.2, 4.3.** Top octave: b 2^24 >= 2.097e7, losses <= 7.6 < 8 <= eps_0 eta = 10.7. End: loss (6.3+x) tau^2/2 = 1.96e-7 for tau = 2^-12. **VALID.**

### 16:33 PT. Section 4 and the programs lower_outer.cpp, lower_inner.cpp

* **lower_outer.cpp** read line by line: lattice points are exact dyadic numbers, all sums and products of nonnegative numbers, rounded down; p = u v+ rounded down is allowed (h_p is monotone in p); weights of the interpolation both rounded down (sum <= 1); (i)-(iv) as in Section 4.1; the kind VH uses only (2.7) and concavity; rounding mode checked in every thread. **Correct.**
* **lower_inner.cpp** read line by line: interval operations with negated upper ends; Taylor models (f, f', f''); eta_j >= t^2/4 on the whole step (factor 1+1e-14); datum (4.3) with weights in t; neutral mode m: the omitted term t m/eta_top <= m+/eta_top is contained in the subtracted interval; inclusion test strict, continuity argument right; lower ends only at the end of a step; recentring downward. 3906 = 1+61*64+1 lines. **Correct.**
* **Runs repeated** (7 threads, 2 min 39 s; 22 s; 22 s): G_0 >= 0.2651865855, 6 G_0 - log2 b >= 1.26919141; b = 7/4: 0.3460389846, 1.26887898: every digit as published. With the end term (1.957e-7 < 2e-7): P(log2 5/4) >= 1.269190185. **Theorem 4.1: VALID**; Remark 4.4(1): 1.2688777 >= 1.26887, right.

### 16:34 PT. Section 7 and Appendix A

* **Section 7.** (7.1) from Theorems 3.1, 4.1, 5.1, 6.1 along the two residue classes; no limit in [-oo, oo]; (1.2) changes T^2 by o(Lambda), so T by o(1). (a) Miller's dichotomy at 0+ (x = 1/kappa): T ~ log2(1/kappa) excludes c kappa^r + o(kappa^r); Lambda is definable from exp, log; monotonicity theorem. (b) kappa = 1/(x+1), T' = (T^2)'/(2T), Lambda' = Lambda/((x+1)(1+Lambda log 2)), derived again; any maximal Hardy field has the closure property. Remark 7.1 right. **Theorem 1.1: VALID**, given Theorems 5.1 and 6.1.
* **Appendix A.** Steps 1 to 6 derived again: sign eps_I = +1 (b fixed) or -1 (a fixed); means over J containing E are <= s; raising of the means from the leaves; (Y3) with weights (2Q-s, 2-s/Q), (s, 1); (Y4): (i) leaves, (ii) F(z,s)/s, (iii) both cases of w_1 > Q; (Y5) with a+b = 2c. **Proposition 2.1: VALID.**

**16:43 Sections 5.1-5.4 read line by line (main.tex l.515-788).** All computations redone by hand.
Criterion of 5.1: follows from (Y4). Remark 5.4: (D1)-(D3) with omega = beta = l^10/Lambda checked (Cauchy-Schwarz for t' >= t/2, the quadratic term for t' <= t/2).
Lemma 5.6: F*, G* are C^1 across s = u; (5.2); h_2, h_3 (h_3'' = eps + 12u/eps, upward jump of h_3' at u_*, h_3(1) = h_2(1) <= eps); values at u = 1; identity (u-v)v/(1-v) = 1-u+v-(1-u)/(1-v); all slopes at v = 0, v = u, v = u_*; diagonal; jumps with the two reductions; the entropy lemma (f, g, g'). VALID.
(5.8), (5.9) and Corollary 5.7(a)-(d) VALID (T_0 u^ v^ = uv + tau[1-(1-u)(1-v)/T_0]; subadditivity of x(3+log 1/x); case -tau_* < v <= 0; (d) by concavity along the diagonal).
Proposition 5.8: Step 0 (uv >= kappa l where y > W), Step 1, Cases 1-4 of Step 2, and (5.14) VALID. In Case 3 the terms of order u zeta, delta u zeta and kappa A v cancel as stated.
Lemma 5.9(a)-(e) VALID (monotonicity and convexity of c_rho, D_rho >= rho(1-t^5)/5, the majorant J^, late start).

**16:51 Sections 5.5-5.7 read line by line (l.789-1012).**
Lemma 5.10: F[Sigma,p] recomputed in both zones (values, u- and v-derivatives at v = v_B, second derivatives, diagonal, u = 1), (b), (c). VALID. Lemma 5.11: expansion recomputed, (1/4)[u int A'^2 + A^2] = g_1 and (1/2)[u int A'k' + Ak] = u K + u^2 k/2. VALID for d_0 >= l^{-C}; see Issue on the error term for p = 0.
Lemma 5.12: (A) (5.22), (5.23), (B) top / bottom / sides, (C), (D)(i)-(v), Nsharp for u' < 0 and u' > 1. VALID. (5.25) follows from (3.6) with eta = 1 and Lemma 3.4 (constants independent of the sequence, subsequence argument, shift O(delta^2)).
Section 5.7: (5.26), (5.27), choice (i)-(v) possible, consequence A(s) => A(s - varsigma) without accumulation (same right side), Lemma 5.13 Steps 1-4, including zone a for v < v_B(1). VALID.

**16:55 Sections 5.8 and 5.9 read line by line (l.1014-1170). Section 5 is complete: Theorem 5.1 is VALID.**
Lemma 5.14 (deep region): second derivative of g gamma, slopes across the diagonal, strip 8b_0^2 <= nu <= 9b_0^2 (both slopes compared), p = 0 and p > 0. VALID.
(5.33): x_c from 1 = int phi', all terms recomputed (delta^2/12 from int A'^2 = 1/3, cross term kappa delta int k, q). Concavity of Sigma-natural at d_0. (f1)-(f3) VALID ((f1): the logarithm in k-natural' is square integrable, so C U^2 is right although k' reaches C_9 Lambda near d_0).
Lemma 5.15, Lemma 5.16(a) in its three parts, (b), (c), Proposition 5.17 (all classes of jumps) and the end of the proof of Proposition 5.3 VALID.
Lemma 5.18: (1) Lipschitz bound 3 x^{1/2}, (2), (3) (L^1 equicontinuity). Data (D1)-(D3), step argument for beta'^2 <= Lambda beta, constant 1/8 <= 1/7, int beta -> 0. VALID.

**17:00 Section 6, text (l.1172-1441) read line by line; programs still to be compared.**
Lemma 6.2. Phi: gamma, Gamma (segment of the tangent of A at t_*), e >= 0 on every cell, table of V (V_i < y_i/7, V in X, right end points are midpoints of cells), growth (6.5) for all real u, Phi <= F at the eight points and at t_*. Lemma 6.3(a),(b) (jump of slopes, remark on omega in the last cell, small v by scaling). Corner functions phi_p, C_p, (6.9), theta. Lemma 6.4: sets U_1, U_2, U_2*, U_3 cover, overlaps, both kinds. VALID.
Proposition 6.5: (6.12)-(6.14) recomputed (identity ((1-t)sqrt g - t sqrt g')^2, J_0 = midpoint defect of Psi), special case k = J-1, second condition of (E), Step 2 (cases (1)-(3) complete), Step 3. VALID.
Lemma 6.6 (0.0899 - 22/256 > 0; both regimes of phi_q; gain 11 against 5), Lemma 6.7 (convexity between nodes, eta beyond the top octave, eps_0), Lemma 6.8 (tail 4.32e-6). VALID.
Arithmetic: 6(0.346078833 + 4.4e-6) - log2(7/4) = 1.2691445 <= 1.26915.

**17:10 Programs `upper_outer.cpp` (md5 742e8192...) and `upper_inner.cpp` (d5a092e6...) read completely and compared with Section 6.7.**
upper_outer: nodes, gamma, e, V, V*, B with 113 bits, formula (6.3); slope defects with rounding bound and c theta; prescribed corner; kinds (alpha)/(beta) and the exchanged kind; pair condition with increments of c theta on the safe side; identities (i)-(iv); (E) in both forms and the special case k = J-1; exceptions (mid points above V_a, y_a above all V below v+, level > 2 pbar (1+1/m)^2 ...); band test for neighbouring levels is enough (the difference for general lambda is theta'[(1-mu)B + mu Y_k - Y_{k+1}]). All correct, with two points at the 1e-17 level that the program does not prove (see Issues): inserted nodes, and the pairs with lambda closer to 1.
upper_inner: Taylor models, directed rounding, overshoot terms, straddling rho = 0, top octave, payment for the defect of convexity, tail. Correct, with one unchecked end (tau = 0; see Issues). Own run with phi.bin of my own run of upper_outer: G_0 <= 0.3460788320, P(log2 7/4) <= 1.26914523, identical with the published log.
