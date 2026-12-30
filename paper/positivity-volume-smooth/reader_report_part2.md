Curated by Paata Ivanisvili

*Report of a fresh automated reader on Part 2 (Sections 11 to 17) and Sections 1, 2, 18 of the first version of `main.tex` (md5 d1038f0a89dabbaf8e63f72aca6f9946), 29 December 2026, made on the order of the integrator before the paper audits. Line numbers refer to that version. All proposals were carried out in the present version. The scripts are not kept. Paper auditors should not read this file before they have finished their own audit.*

# Referee report on PART 2 (Sections 11-17) of main_v1.tex, plus Sections 1, 2, 3.2, 18

Assumed without proof: Theorem 4.2 with Definition 4.1 exactly as printed. Scripts: /tmp/check/part2/.
Severity scale: FATAL / GAP TO FIX / MINOR / TYPO.
The report was written step by step. The tables "statement - what was checked - verdict" are in Steps 1-9; the numbered list of issues with replacement texts, the clarity remarks and the verdict are at the end.
The file main_v1.tex was not changed. No other file about the problem was read.

## Step 1. Section 11

| statement | what was checked | verdict |
|---|---|---|
| (11.1), eigenvalue, gradient of w_N | re-derived; checked numerically for n=3,4,5 (t1_sec11.py) | correct |
| \|grad r\|, \|grad theta\|, orthogonality, Delta r^2 = 4-2(n+1)r^2 | re-derived; numerically | correct |
| Sigma connected | S^{n-2}, n>=3: yes (used in Lemma 14.1 for the first eigenfunction) | correct |
| Prop 11.1 statement | consistent with what Sections 14-16 prove and with what Section 17 uses (interval r_-<r_+, g=g_* on r>=r_-, output g'=g_* on r>=r_+) | correct |
| order r_-<t_1<t_2<t<t_3<t_4<t_5<t_6<r_+ and t_6<2t | t>1/6, t_6<1/3 | correct; g=g_* on r>=t_1 is used in Lemma 14.2(b), and it holds because t_1>r_- |
| "large N" also guarantees tau=N^{-1/40}<=tau_* and tau<=1/100 | yes, N>=max(100,1/tau_*)^{40} | correct |

No issue in Section 11.

## Step 2. Section 12

| statement | what was checked | verdict |
|---|---|---|
| G = T^t T, block triangular; y' = (N/s0) T_1 x'; matrix of g~ is T^{-t} g T^{-1} | algebra, numerically (t3_sec12.py) | correct |
| (12.2) for \|y\|<=10; lambda_0 in [s0^2, 2 s0^2] | needs N>=n-1; y-derivatives give powers of s0/N | correct |
| modified radius rr, (12.3) | rr=F(xi(x),x), F homogeneous of degree 1 in xi, so (12.3) holds in every chart; rr=r for r>=1/7<t_1 | correct |
| (12.4), 1/4 N^{1/2}<=H<=N^{1/2}, (12.5) | H/N^{1/2} in (0.433,0.613); F_t-log decreasing on (0,4t) | correct |
| (12.6), smoothness of Phi | only (P1) is used; G_0 lies in \|x\|<=1/14 for large N | correct |
| Lemma 12.1 | Hessian of a function of s re-derived: -1/2(1-r^2)-r^2+(1-r^2)=1/2-3r^2/2>=1/3; perturbation argument; numerically for random metrics near g_*, n=3,4 (minimum 0.34 against the needed 0.125) | correct; eta_0 depends only on n, uniformly in t in [1/6,1/3] |
| Lemma 12.2 (a),(b), disjointness | (P2),(P3),(P4) suffice; also the cases i=0, \|b''\|>1, and l=0 | correct |
| Lemma 12.3, covering by Cases A, B, C | A: outside {\|y'\|,\|y''\|<3/2}; inside: y not in Q_0 -> B; y in Q_0, \|y-p_k\|>=tau for all k -> B; 0<\|y-p_k\|<tau -> C; y=p_k is critical | every regular centre is covered |
| Case A | \|grad Phi\|>=3N/4, b^2>=9/41>1/16; K ~ N rr^{1/2} in [cN^{1/2},CN]; margin constant | correct |
| Case B | H tau^2=N^{9/20}, K in [cN^{17/40},CN^{1/2}], error terms H^{-2}tau^{-5} and 1/(N tau) << tau because H^2 tau^6=N^{17/20}, N tau^2=N^{19/20}; mu~tau^2; K mu^3 >= cN^{11/40} | correct |
| Case C | K ~ HA_k d^2 >= cN^{2kappa}; margin constant; rho>=cN^{-13/10} | correct |
| (c) | Lemma 12.2(b) with 2c_4<=c_3 | correct; the inclusion in {rr>0} is not commented on in the proof (see issue) |
| (12.9) | H A_k in [N^{19/40}/4, N^{21/40}] | correct |

Only (P1)-(P4) as printed in Definition 4.1 are used.

## Step 3. Section 13

| statement | what was checked | verdict |
|---|---|---|
| Lemma 13.1 | algebra; 20000 random cases (t4_sec13.py); the bound for \|Q\| does not contain mu | correct |
| Lemma 13.2 | N lowers the X_2-degree, telescoping sum; symbolic test in degrees 0-3; norm uniform for b in [1/4,1] | correct |
| Lemma 13.3 | eikonal and transport recursion; mu enters neither the coefficients nor C; localization at radius R_1 mu; exponents: K^2 K^J (K mu)^{-(L-J)/2}, L>=J+2(J+D+2)/eps gives K^{-D}; cut-off region exp(-cK mu^3); prescribed jets: P.(e+ibv)=0, P.m_l=0; explicit construction with random data for n=3 (t5_waves.py): vanishing orders and jets as claimed, also for mu=K^{-(1-eps)/3} -> 0 | correct |
| Lemma 13.4 | conjugation identity, L_0 a_l^0=0, right inverse R_0 (symbolic test, n=4, degree <=3d+2), size of E, telescoping, order J_2, J_3 -> kappa_0; exponents -2/5+1/10=-3/10, so (R_0 E)^{J_3} <= N^{-3J_3/10} | correct; J_2, J_3 are chosen before kappa_0 (contrary to the list in Section 3.2, see issue) |
| Lemma 13.5 | remainder tau^{-1}H^{-1/2}N^kappa=N^{-33/200}; 20000 random cases: Psi-Re f>=c_0\|X\|^2/4 without remainder; C_5=2 works | correct |
| Prop 13.6 (W1),(W2) | powers: 7/2 per derivative at regular centres, 13/10+kappa at critical ones; 3+3J/2 and 2+13J/10 are smaller than 3J+10 | correct |
| (W3) regular | first column (1,0,...,0), minor K(1+O(1/K)); factor rho^{-n}>=1 | correct |
| (W3) critical | Re/Im of beta(e+ie') = g_1 e+g_2 e'; minor 1+O(N^{2kappa-1/10}), 2kappa<=1/50 | correct |
| (W4) | Lemma 12.3(c), B(p_k,2tau) subset Omega | correct |

## Step 4. Section 14

| statement | what was checked | verdict |
|---|---|---|
| Lemma 14.1 | barrier B: 1<=B<=9/8, (-Delta-Lambda)B>=15N^2/4; sign in Green's formula; mu_1>0; maximum principle; 1<=v_0<=B | correct; the radius s0/N of the balls for the interior estimates is slightly too large for g != g_* (see issue) |
| (14.1), (14.2), cut-offs | d_N~N^{-9/20}(log N)^2 << tau; N/d_N<=N^{3/2}; collars disjoint because 2d_N<=c_3 tau/2; H tau^2 d_N=(log N)^2 | correct |
| Lemma 14.2 (a) | n(5n+10)+2=Gamma-6, constant absorbed; (W4) gives e^Phi<=e^{Phi#} on supports | correct |
| Lemma 14.2 (b) | cut-off of w_N lives where r^N<=e^{-cN}e^Phi and where g=g_*; collar error N^Gamma e^{-(log N)^2/2}; number of centres N^{Gamma-8} | correct |
| Lemma 14.2 (c) | U<=-(1-N^{-6})M e^{Phi_i} | correct |
| Lemma 14.2 (d) | all transitions of indicator functions; constant 5<=8 | correct, but the references inside the proof are incomplete (see issue) |
| Prop 14.3, outside E_1 | islands; E minus E_1; rr>t_3: the three sets and E_1 cover the sphere | correct |
| Prop 14.3, one point | determinant changes by N^{5n+9-(5n+10)}=N^{-1}; small-ball bound eps^{n+1}e^{-(n+1)Phi} | correct |
| Prop 14.3, union bound | exponent nm+(n+1)(Gamma+1-B')=-1 for every n (exact check n=3..8); net change N^{Gamma+8-m}=N^{-B'-1} | correct |
| B depends only on n | only (W1) for j<=2, (W3), the number of centres and Lemma 14.2(b) for j<=2 enter; J, D, kappa enter only through the threshold for N | correct |

## Step 5. Section 15

| statement | what was checked | verdict |
|---|---|---|
| (15.2) | algebra; high-precision numerical test (t6_sec15.py) | correct |
| derivative counts, (15.3) | \|D^j Y\|<=C N^{2Gamma+4j+8}W^2 needs D^{j+1}U, j<=J; sigma-1 in C^{J-1} needs R in C^J: both are contained in (15.1); W cancels | correct |
| Lemma 15.2 | equivalence of (15.4) with Mh=N(h); norm of M^{-1}: H^{l-2}->H^l at most 1; Lipschitz constant CN^{2-m}<=C/N for m>=3; N(0) of size N^{-m-1} | correct |
| Lemma 15.3 | determinant and inverse; numerical test with non-flat g | correct |
| (15.5), sigma_1=beta_1^{n/(n-2)} | algebra; numerically | correct |
| repair in the annulus | \|a\|^2=r^{-2}-cos^2>=t_5^{-2}-1; b, P_perp with N^j; det A=sigma_1^{n-2}; varsigma_1=1 near both ends; loss N^k; m=P+k+3 | correct |
| Remark 15.4 | also for n=2: beta=1 on r>=t_4, so v=1 there and no repair is needed | correct |

## Step 6. Section 16

| statement | what was checked | verdict |
|---|---|---|
| (16.2), measure zero | \|\|v~-1\|\|_{C^1}<=1/N | correct |
| zero near I_0 | Harnack on B(y_1,rho/4), gradient estimate on B(y_2,rho/8); N/rho<=N^{3/2}; 2N^{2Gamma+2} against N^{2Gamma+5}/4 | correct |
| volume | ball of radius 1/8 in \|y'\|,\|y''\|<1/2; positive set in {y in Omega}; V>0 | correct |
| Lemma 16.2 | expansion of the determinant | correct |
| Prop 16.3 (i)-(iii) | f''=0 needs N>=2; b_K(v,v)=(n-2)/(n-1) int chi\|p\|^4; limit argument | correct |
| proof of Prop 11.1, order of choices | (n) -> eta_0, Gamma, B; g, t_i, O -> k, P -> J, D' -> D=D'+Gamma -> kappa -> Taylor numbers -> N | no circularity; O has to be open (see issue) |

## Step 7. Section 17

| statement | what was checked | verdict |
|---|---|---|
| Lemma 17.1 | continuity of the spectrum, C^infinity convergence, convergence of indicator functions | correct |
| iteration | r^{(0)}=1/6, r^{(j)}<1/3; closed balls in a complete metric; limit lies in all B_j | correct; N_0 is not defined (typo) |
| exponent c=c_V/84 | N^{-c_V/41}<=N^{-c_V/42}(1+o(1)) | correct |

## Step 8. Order of the constants (Section 3.2, Part 2)

Real dependencies, as found in the proofs:
n -> eta_0, Gamma, B (Prop 14.3 uses only Gamma, the exponents of (W1) for j<=2, (W3) and the number of centres);
g, O, r_-, r_+ -> t_i, t -> c_3 (from C_2), c_4 (from g, t_4-t_3, c_3, c_0, C_j), \bar K_j -> k, P -> J=J(n,k), D'=D'(n,k,P,B,Gamma), D=D'+Gamma
-> J_2, J_3 (Lemma 13.4) -> kappa=kappa_0 -> D_0, L, J_1 (Lemma 13.3 with eps=kappa/2) -> N -> tau=N^{-1/40}, the profile, the islands, H, d_N, the random coefficients.

There is no circle. But the printed list is not in this order: kappa (item 4) depends on the Taylor numbers J_2, J_3 (item 5). See issue 1.

## Step 9. Sections 1, 2, 18

| statement | what was checked | verdict |
|---|---|---|
| Cor 1.2 from Theorem 1.1, NPS and (1.2) | alpha_2: rescale the metric to pass from lambda>=1 to lambda>=3; lower bound for alpha_n by contradiction | correct |
| Remark 1.3 | product balls, doubling | correct |
| "takes both signs near every zero" | strong maximum principle and unique continuation | correct |
| \|\|f\|\|_1 bound implies Vol{f>0}>=a' lambda^{-(n-1)/4} | int f_+=\|\|f\|\|_1/2, Cauchy-Schwarz | correct |
| "maximum outside D_j" | follows from the quoted inner radius theorem and (1.3) for large j | correct |
| \|f_j\| <= e^{-lambda_j^{1/5}} max on a fixed proportion of D_j | Lemma 12.2(a) at distance c_3 tau from I_0 gives Phi-Phi_0>=cN^{19/40}, and 19/40>2/5 | true for u of Section 16; for the limit functions f_j the balls B_j have to be small (issue 8) |
| real-analytic metrics, "no conflict" | see issue 9 | conclusion true, reason incomplete |
| Section 2.1, "exactly if" (2.1) | necessity by the trace identity, sufficiency by Lemma 13.1 and Cauchy-Kovalevskaya | correct (for grad phi != 0) |
| Section 2.2, eigenvalues of Hess \|x\|^{1/2} | ratio -1/2 | correct |
| Section 2.4: N log r is larger for all r>t; other exponents gamma in (0,1) | F_t<log on (t,12t); general exponent: gamma-(1+gamma)r^2>0 | correct |
| Section 2.5, identity with f=R/(Lambda U^2+\|grad U\|^2) | same as (15.2) | correct |
| Section 2.7, "used in three places" | n>=3 is also used in the exponents of Section 15 | imprecise (issue 10) |
| Section 18.1 | no local maximum of phi in Omega by (P3),(P4); W(x_0)>=e^{Phi_0}; beta<=CN^{1/2} | correct |
| Section 18.2(3), "a fixed power of 1/N_j" | incompatible with C^infinity convergence if the power is the same for all j | wording to be corrected (issue 11) |

---

# FINAL LIST OF ISSUES

No FATAL issue. No GAP that touches the proof of Theorem 1.1. All items below are MINOR or TYPO. Items 1-7 concern Part 2 and Section 3.2, items 8-13 the introduction, Section 2 and Section 18.

## 1. MINOR - Section 3.2, list for Part 2, items (4) and (5)
*Reason.* The section says that every constant depends only on earlier entries of the list. This is false for kappa. In Lemma 13.4 the numbers J_2, J_3 of Taylor terms and correction steps are chosen first, and kappa_0 depends on them through (q_*+d_*+J+5)kappa_0<=1/10. Only the numbers L, J_1 of Lemma 13.3 come after kappa (eps=kappa/2). There is no circularity in the proof. Also c_3, c_4, \bar K_j are missing in the list.
*Replacement* (whole paragraph "Part 2."):
```latex
\emph{Part 2.} (1)~The size $\eta_0$ of the neighbourhood of $g_*$ and the exponents $\Gamma$ and $B$; they depend only on $n$. (2)~In every step of the iteration: the metric $g$, the numbers $t_1<\dots<t_6$ and $t$, the small constants $c_3,c_4$ and the bounds $\bar K_j$ of Section~\ref{s:envelope}, and the numbers $k,P$ that describe how close the new metric has to be to $g$. (3)~The numbers $J$ and $D$ of derivatives and of powers of $N$ (Proposition~\ref{prop:exact}). (4)~The numbers $J_2,J_3$ of Taylor terms and of correction steps for the waves at the saddles, and after them the small exponent $\kappa$ (Lemma~\ref{lem:saddlewaves} and Proposition~\ref{prop:waves}). (5)~The numbers $L,J_1$ for the waves at the regular centres; they depend on $\kappa$ (Lemma~\ref{lem:regularwaves} with $\epsilon=\kappa/2$). (6)~$N$, and with it $\tau=N^{-1/40}$. In particular $B$ does not depend on $J$, $D$ and $\kappa$.
```

## 2. MINOR - Section 16.3, first sentence (and the use of Proposition 16.3 at the end)
*Reason.* In Proposition 11.1 the set O is only "a neighbourhood of g". At the end of the proof Proposition 16.3 is applied to h=\hat g, and one needs that O\cap D(eta_0) contains a neighbourhood of \hat g. This holds if O is open. (In Section 17 the proposition is applied to an open set, so nothing is lost.)
*Replacement* of the first sentence:
```latex
We may assume that $\cO$ is open; otherwise we replace $\cO$ by its interior, which contains $g$. Then $\cO\cap\cD(\eta_0)$ is open in the $C^\infty$ topology and contains $g$. So there are $k,P\ge1$ such that $\|\hat g-g\|_{C^k}\le N^{-P}$ implies $\hat g\in\cO\cap\cD(\eta_0)$ for all large $N$.
```

## 3. MINOR - Lemma 14.1, last sentence of the proof
*Reason.* For g different from g_* one has only |grad r|_g<=1+C eta_0. So a ball of g-radius s_0/N about a point with r=3s_0/N can leave the tube {r<4s_0/N}.
*Replacement:*
```latex
Since $|\nabla r|\le1+C(n)\eta_0$, the distance from $\{r\le3s_\circ/N\}$ to $\partial\cT_N$ is larger than $\frac12s_\circ/N$ if $\eta_0$ is small. So the derivatives are bounded by interior elliptic estimates on balls of radius $\frac12s_\circ/N$, after scaling to the unit ball.
```

## 4. MINOR - Lemma 12.3(c), end of the proof
*Reason.* The inclusion B_g(z,rho) in {rr>0} is a part of (c), and it is used for (W1), but the proof does not mention it. Also centres are defined by rr(z)<=t_3, while the claim is about r.
*Replacement* of the last sentence ("If $c_4$ is small in comparison ..."):
```latex
In all cases $\varrho\le c_4\rr(z)$, because $\rr(z)\ge s_\circ/(8N)$ and $\tau\le\frac18$. Since $\rr$ is Lipschitz with a constant that depends only on $n$, the ball $B_g(z,\varrho)$ lies in $\{\rr>0\}$ if $c_4$ is small. Finally $\rr(z)\le t_3$ implies $r(z)\le t_3$, because $\rr=r$ on $\{r\ge\frac17\}$ and $t_3>\frac17$. So $B_g(z,\varrho)\subset\{r<t_4\}$ if $c_4$ is small in comparison with $t_4-t_3$.
```

## 5. MINOR - Lemma 14.2(d), proof
*Reason.* (i) For the Lipschitz constant of Phi# the text refers to the proof of Lemma 12.3, which treats only regular centres with rr<=t_3. The points near the saddles and the region t_3<rr<=t_4 are not covered by this reference. (ii) (14.2) is a statement about points of I_i^+, but it is used at a point x' outside I_i^+. (iii) The constant 8 is not explained. The statement is correct.
*Replacement* of the whole proof of (d):
```latex
(d) On $\{r\ge\frac12t_1\}$ the function $N\log r$ has Lipschitz constant at most $CN$. The function $\Phi^\sharp$ has Lipschitz constant at most $CN^2$ in a neighbourhood of $\{r\le t_4\}$. Indeed, it is constant on the islands. Outside the islands we have $|\nabla\Phi|\le2NF_t'(\rr)\le CN^{3/2}$ where $y\notin Q_0$, by Lemma~\ref{lem:tube} and $\rr\ge s_\circ/(8N)$, and $|\nabla\Phi|\le CNH|\nabla\varphi|\le CNH\tau^{-1}\le CN^2$ where $y\in Q_0$, by (P3) and (P4). So $r^N$ and $e^{\Phi^\sharp}$ change at most by a factor $2$ between $x$ and $x'$. We compare the three parts of $W(x)$ in \eqref{eq:W} with $W(x')$. If the corresponding indicator function is $1$ also at $x'$, then the part at $x$ is at most twice the part at $x'$. Otherwise there are three cases. If $r(x')<t_1\le r(x)$, then $r(x)^N\le2r(x')^N\le2e^{\Phi(x')}$, and if $r(x)\le t_4<r(x')$, then $e^{\Phi^\sharp(x)}\le2e^{\Phi(x')}\le2r(x')^N$, both by \eqref{eq:cross}. If $x\in I_i^+$ and $x'\notin I_i^+$, then the distance from $x'$ to $I_i$ is between $d_N$ and $3d_N$. By Lemma~\ref{lem:nearislands}(a) the point $x'$ lies in no island, and $Me^{\Phi_i}\le N^\Gamma e^{-(\log N)^2/2}e^{\Phi(x')}\le e^{\Phi^\sharp(x')}$. In all cases each of the three parts of $W(x)$ is at most $2W(x')$, and (d) follows.
```

## 6. MINOR - Lemma 13.3 (statement) and Proposition 13.6 (regular centres)
*Reason.* (i) The functions z_l depend on m_3,...,m_n, but the basis is introduced after the functions. (ii) Lemma 13.3 needs K>=K_0; the proof of Proposition 13.6 does not say why this holds.
*Replacement* for the text of the lemma:
```latex
Let numbers $\bar K_j$, $J,D\in\N$ and $\epsilon\in(0,1)$ be given. There are $R_1\in(0,\frac12]$ and $K_0,C\ge1$ with the following property. Let normalized data with margin $\mu$ be given, let $K\ge K_0$ with $K\mu^3\ge K^\epsilon$, and let $e,v,m_3,\dots,m_n$ be an orthonormal basis. Then there are functions $z_1,\dots,z_n\in C_c^\infty(B(0,R_1\mu);\C)$ with
\begin{equation}\label{eq:wavebounds}
\begin{aligned}
&|\partial^\alpha z_l|\le CK^{|\alpha|}e^{K\psi}&&(|\alpha|\le J+2),\\
&\bigl|\partial^\alpha\bigl(\Delta_h+K^2(1-b^2)\bigr)z_l\bigr|\le CK^{-D}e^{K\psi}&&(|\alpha|\le J),
\end{aligned}
\end{equation}
and, with errors that are bounded by $C$ and $C/K$,
\begin{equation}\label{eq:wavejets}
\begin{gathered}
z_1(0)=1,\qquad\nabla z_1(0)=K\sP+O(1);\qquad z_l(0)=0\quad(2\le l\le n),\\
\nabla z_2(0)=e+ibv+O(K^{-1}),\qquad\nabla z_l(0)=m_l+O(K^{-1})\quad(3\le l\le n).
\end{gathered}
\end{equation}
```
*Replacement* of the second sentence of "Regular centres." in the proof of Proposition 13.6:
```latex
Since $K\le N^2$, we have $K\ge K\mu^3\ge N^\kappa\ge K^{\kappa/2}$. In particular $K$ is larger than the number $K_0$ of Lemma~\ref{lem:regularwaves}, if $N$ is large.
```

## 7. TYPO - three places
(a) Section 17, proof of Theorem 1.1: N_0 is used for j=1 (\bar N=N_{j-1}+1) but not defined. Replace "Put $r^{(j)}=\dots$, so $r^{(0)}=\frac16$, and $g_0=g_*$." by
```latex
Put $r^{(j)}=\frac13(1-2^{-j-1})$, so $r^{(0)}=\frac16$, and let $g_0=g_*$ and $N_0=0$.
```
(b) Section 13.2, first sentence: "the construction of the last section" is the construction of Section 13.1. Replace by
```latex
At a saddle point of $\varphi$ the gradient of the envelope vanishes, and the construction of the last subsection does not work.
```
(c) Section 15, first line, says that [A1, Section 4] treats n=3; Section 1.4 says that [A1] treats n=3 and n=4. Make the two sentences consistent, for example
```latex
The scheme of this section is the one of \cite[Section~4]{A1}, where the case $n=3$ is treated in detail. Put
```

## 8. MINOR - Section 1.3, "Real-analytic metrics and harmonic functions", last sentence
*Reason.* The factor e^{-lambda_j^{1/5}} is correct for the functions u of Section 16: on I_0 one has |u|<=4N^{2Gamma}e^{Phi_0}; at distance c_3 tau from I_0 one has Phi>=Phi_0+c H tau>=Phi_0+cN^{19/40}, and 19/40>2/5; then (14.5) and the gradient estimate give the maximum. But it is not proved for the f_j. The statement S(h;N,eps) contains only the volume inequality. One needs that the balls B_j are small.
*Replacement:*
```latex
In our examples, if the balls $\mathcal B_j$ in Section~\ref{s:proofmain} are chosen small enough, the function $|f_j|$ is smaller than $e^{-\lambda_j^{1/5}}\max_{D_j}|f_j|$ on a fixed proportion of $D_j$, namely on the first island. (Compare the envelope on $\partial I_0$ and at distance $c_3\tau$ from $I_0$; see Lemma~\ref{lem:nearislands}(a) and \eqref{eq:lower}.) At such places a change of the metric that is as small as a power of $\lambda_j^{-1}$ is not negligible.
```

## 9. MINOR - Section 1.2, "Such a metric can be real-analytic only if it has constant curvature, so there is no conflict with [Iv2]"
*Reason.* The step from "constant curvature" to "no conflict" is missing. If g had constant curvature, it would be isometric to g_*, hence real-analytic, and (1.3) would contradict [Iv2]. One has to exclude this case. This is easy, because the lambda_j are simple eigenvalues, while all positive eigenvalues of g_* are multiple.
*Replacement* in Section 1.2:
```latex
The metrics of Theorem~\ref{thm:main} coincide with $g_*$ on a non-empty open set, and the eigenvalues $\lambda_j$ in the proof are simple. A real-analytic metric on $\Sn^n$ that coincides with $g_*$ on a non-empty open set has constant curvature. So it is isometric to $g_*$, and all its positive eigenvalues are multiple. Hence the metrics of Theorem~\ref{thm:main} are not real-analytic, and there is no conflict with \cite{Iv2}.
```
and in Section 17, definition of S(h;N,eps) (the proof of Lemma 17.1 already gives the simplicity):
```latex
\emph{there are a simple eigenvalue $\lambda\in(\Lambda_N-1,\Lambda_N+1)$ of $-\Delta_h$, a real function $f\not\equiv0$ with $-\Delta_hf=\lambda f$ and a point $x$ with $f(x)=0$ and}
```

## 10. MINOR - Section 2.7, "It is used in three places"
*Reason.* n>=3 is also used in Section 15, through the exponents (n+2)/(n-2) and n/(n-2) and Lemma 15.3, as Remark 15.4 says.
*Replacement* (add after the third place):
```latex
(The exponents $\frac{n+2}{n-2}$ and $\frac n{n-2}$ of Section~\ref{s:exact} also need $n\ge3$, but that section has a simple analogue for $n=2$; see the remark at its end.)
```
and change "It is used in three places" to "It is used in an essential way in three places".

## 11. MINOR - Section 18.2(3), "The $j$-th one is only as small as a fixed power of $1/N_j$"
*Reason.* If the power were the same for all j, corrections that vary on scales that are powers of 1/N_j would in general not converge in C^infinity. In the proof k and P depend on j (they are determined by B_{j-1}).
*Replacement:*
```latex
The $j$-th one is bounded only by a power $N_j^{-P_j}$, where the exponent $P_j$ is fixed before $N_j$ and may grow with $j$, and it varies on scales that are powers of $1/N_j$.
```

## 12. MINOR - Section 1.3 ("Nodal sets", "Lower bounds for smooth metrics") and Section 18.2(1): unproved statements written as facts
*Reason.* (i) "For n>=3 the upper bound of order sqrt(lambda) that Yau conjectured is false for smooth metrics [A1,A2]" rests on manuscripts that Section 1.4 calls "not refereed". (ii) The bound with the exponent (n-2)/4 is announced without proof, and Section 18.2(1) lists it under "We know that".
*Replacement* for (i):
```latex
According to the manuscripts \cite{A1,A2}, which are not refereed, the upper bound of order $\sqrt\lambda$ that Yau conjectured is false for smooth metrics if $n\ge3$.
```
*Replacement* for (ii), second sentence of 18.2(1):
```latex
We know that $0<c(n)\le\alpha_n\le\frac{n-1}2$. By the result announced in Section~\ref{ss:literature}, whose proof is not contained in this paper, the upper bound can be replaced by $\frac{n-2}4$.
```

## 13. MINOR - Abstract, "In dimension at least three such a function can have compact sublevel components"
*Reason.* This is not special for n>=3. In the plane the condition says that phi is subharmonic, and |x|^2 has compact sublevel sets; Section 2.3 and Remark 10.2 say themselves that one island is possible for n=2. Special for n>=3 is that the islands can fill almost everything.
*Replacement:*
```latex
Such a function can have compact sublevel components, which we call islands. In dimension at least three the islands can fill a cube up to a set of very small volume.
```
*Also* the first sentence of the abstract ("on smooth manifolds of dimension at least three the sign ... can be extremely unbalanced") can be read as a statement about every manifold. Proved is it for metrics on S^n and on products S^n x M'; Section 18.2(4) asks the general question. *Replacement* of the first sentence:
```latex
We show that for smooth Riemannian metrics in dimension at least three the sign of a Laplace eigenfunction can be extremely unbalanced in balls whose radius is comparable to the wavelength.
```

# CORRECT, BUT ONE SENTENCE WOULD HELP

(H1) Lemma 12.2(a), after "At this point $\nabla\varphi$ is a positive multiple of the outer normal $\mathbf n_l$ of $I_l$":
```latex
(for $l\ge1$ by (P2) and (P3), for $l=0$ because $\varphi=|y'|^{1/2}$ on $I_0\cap G_0$)
```
(H2) Lemma 12.3, Case A, after "does not meet $\{y\in Q_0\}$":
```latex
(in the units of $y$ the distance from $y$ to $Q_0$ is at least $\frac13|y'|$ if $|y'|\ge\frac32$ or $|y''|\ge\frac32$, and the radius of the ball is comparable to $c_4|y'|$)
```
(H3) Lemma 12.3, first line of the proof: "The constants $\bar K_j$ depend on $g$, $c_4$ and the constants $c_0,C_j$ of the profile, but not on $N$, $\kappa$ and $z$."
(H4) Proposition 14.3, "In both cases it follows that $r>t$": add
```latex
because $r^N\le e^\Phi$ for $t_1\le r\le t$ by \eqref{eq:cross}
```
(H5) Lemma 16.1, Harnack step: add
```latex
Harnack's inequality is used in $B(y_1,\frac\varrho4)$ and the gradient estimate in $B(y_2,\frac\varrho8)\subset B(y_1,\frac\varrho4)$; moreover $N/\varrho\le N^{3/2}$.
```
(H6) Section 2.4, bracket "(Any exponent in $(0,1)$ ...)": the claim is true; the bound is $r^2<\gamma/(1+\gamma)$ for the exponent $\gamma$, and one could state it.
(H7) Section 2.1, "a random sum of such waves has the size $e^{H\varphi}$ everywhere": say "has, up to powers of $H$, the size"; and \eqref{eq:J0} is a condition only at points with $\nabla\varphi\ne0$ (the saddles are treated in another way, Section 2.5).
(H8) Section 18.1, last two sentences: \cite[(5.1)]{Ma} is quoted for balls of radius at most a small multiple of $\lambda^{-1/2}$, and $\frac1{128}$ may be larger than this multiple. Add
```latex
(If $\frac1{128}$ is not small enough for \cite[(5.1)]{Ma}, one applies it to a smaller concentric ball. The bound for the doubling exponent is the same, and the fraction changes only by a constant factor.)
```

# VERDICT

Given Theorem 4.2 (with Definition 4.1 as printed), the proof of Theorem 1.1 in Sections 11-17 is complete and correct. Every exponent was recomputed, every centre is covered by a case, B depends only on n, and the choice of the constants is not circular. The issues above are local and do not change any statement of Part 2.

# APPENDIX: scripts in /tmp/check/part2/
t1_sec11.py (formulas of Section 11), t2_exponents.py (all powers of N, exact fractions), t3_sec12.py (chart, matrix T, Lemma 12.1, (12.5)), t4_sec13.py (Lemmas 13.1, 13.2, 13.4, 13.5), t5_waves.py (explicit waves of Lemma 13.3), t6_sec15.py (identities of Section 15, Lemma 15.3), t7_saddle.py (Lemma 13.4 with a true perturbation of the metric: the error decreases with J_3 until the Taylor error of order J_2 dominates, and then with J_2, as in the proof), patch_test.py (all LaTeX replacements of issues 1-13 were applied to a copy in part2/compile/ and the copy compiles; the original file was not touched).
