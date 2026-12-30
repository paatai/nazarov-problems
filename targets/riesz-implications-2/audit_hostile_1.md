Curated by Paata Ivanisvili

# N058, hostile audit no. 1 of targets/riesz-implications-2/constructor_A.md (md5 f3926023b2bca9d035a0153f7f3658e1)

Start time (Los Angeles): Tuesday 29 December 2026, 10:24 PM
End time (Los Angeles): Tuesday 29 December 2026, 10:50 PM. Status: COMPLETE (two readings of the text; Sections 3 to 6 and the used parts of constructor_A2.md, constructor_A3.md derived again line by line)

## 0. Verdict table
| statement | verdict |
|---|---|
| Section 3.1, Lemma 1, Lemma 2 | VALID |
| Lemmas 3, 4, 5 | VALID |
| Proposition 6; Theorem 1 for $s\notin\Z$ (complete at the end of Section 5) | VALID |
| 6.1 to 6.3, (6.1) to (6.6) | VALID |
| Lemma 7 | VALID WITH FIXES (support of $\psi_l$ for $s\ge5$, one line, Issue 2) |
| Lemma 8, 6.5 to 6.8 | VALID (one reordering in 6.7, Issue 4) |
| **Theorem 1**, all $0<s<d$, $N\ge4$ | **VALID WITH FIXES** (Issues 2, 4; nothing in the statement changes) |
| Section 2: positivity of $(s,d)$ enters [A3], Sections 3, 4, 5(a) only through Lemma 2 | VALID (erratum G3 confirmed) |
| **Theorem 2** | **VALID** for $s>1$ (Theorem A′, Lemma 7.2, Propositions 3, 4, 5(a) rederived) and $0<s<1$ (rederived); for $s=1$ by the earlier audited text |
| **Corollary 3** | **VALID** (with the quoted $T1$ theorem) |
| The claim "answers the question for all pairs, (iv) not used" | true in the literal sense; the text must state how close Theorem 1 is to (iv) (Issues 1, 3) |

No fatal error found. Order of the constants in Section 6: $M$ (sequence), $C$ in Lemma 8, $\varepsilon$, $C_\varepsilon$, $j(\varepsilon)$; in 6.7 $C$, $M$, then $i$, then $j(i)$. Consistent.

## 1. Step table (own derivation of every line)

### Part A. Sections 3.1 to 3.3
| step | what I derived / tried to break | result |
|---|---|---|
| 3.1(a),(b) | $|k|\le1$, support in $B(0,1)$; $k(y+b\cdot)\in\mathcal K$ gives $b^{-s}|\int k\,d\nu|\le A_\nu(y,b)$; for $t\le t'\le2t$ the dilated kernel has norm $\le2^N$, so $A_\nu(x,t)\le2^{N+s}A_\nu(x,t')$ | OK |
| 3.1(c), (3.1), (3.2) | $\int_0^\infty(-s\eta-\varrho\eta')\varrho^{s-1}d\varrho=-[\varrho^s\eta]_0^\infty=0$ for $s>0$; $g$ is smooth at $0$ because $\eta=1$ on $[0,1]$; $\beta$ lives in $(\frac12,1)$, so $m(\omega)\beta(\varrho)$ is $C^N$ | OK |
| 3.2, reduction to $\Lambda=1$ | both sides cubic; the right side is finite because the left one is strictly larger; $W_j\ge j\mu_j(\R^d)>0$; $W_j<\infty$ from $A\le\min(1,t^{-s}\mu_j(\R^d))$; $A_{\mu_j}$ is continuous in $(x,t)$ ($\mathcal K$ is relatively compact in $C_c$), so the law and $(x,t)\mapsto\nu_j$ are measurable; $\theta\ge A>0$ on the support of the law | OK |
| scaling of $A,\theta,R$ | $G_{\nu_j}(y,\rho)=G_{\mu_j}(x+ty,\rho t)/\theta_{\mu_j}(x,t)$ checked for all three (for $R$ the factor $t$ of $x-y$ gives the exponent $-s-1$) | OK |
| Lemma 1, exchange of the points | with $y=(y'-x)/t$ the second quantity is exactly the displayed double integral ($\theta$ and $t^s$ cancel); Fubini on the closed set $\{|x-y'|\le Rt\}$; $B(y',Rt)$ is covered by $C_d$ balls $B$ of radius $Rt/2$, $x\in B\Rightarrow B\subset B(x,Rt)$, so each $B$ contributes $\le1$. $C_d$ is the covering number of $B(0,1)$ by balls of radius $\frac12$: no dependence on $R$, $\rho$, $t$, $\mu$ | OK |
| Lemma 1, scales $\tau<\delta_j$ | after $\tau=\rho t$ the range is $\tau>\rho\delta_j$; the part $\rho\delta_j<\tau<\delta_j$ costs $W^{-1}\log^+(1/\rho)\mu(\R^d)\le j^{-1}\log^+(1/\rho)$ because $A_\mu\le1$; for $|R|$ the whole half line is used and nothing is lost | OK |
| Lemma 1(iii) | $(1+C\int_1^R)^2\le2+2C^2\log R\int_1^RA^2$, and $\alpha_j\le1$ | OK |
| 3.3 tightness, continuity | $E\nu_j(B(0,R))\le C_R$; joint continuity of $A_\nu(y,\rho)$, $R_\rho\nu(y)$, $\theta_\nu(y,\rho)$ in $(\nu,y)$ (relatively compact families of kernels with a common support); all quantities of Lemma 1 are functionals of $\nu_j$ alone, so Skorokhod's theorem may be used | OK |
| Lemma 2 | charged spheres: only $\limsup\nu_j(B(0,2R))\le\nu(B(0,2R))$ (closed ball) and $\int\chi G_{\nu_j}^2d\nu_j\to\int\chi G_\nu^2d\nu$ ($\chi$ continuous) are used, both hold; $\nu_j(B(0,2))\ge1$ and $\nu(B(0,2))\ge1$ from $\theta(0,1)=1$; the point $0$ is treated by the first half of Lemma 1(ii), it need not lie in $\operatorname{supp}\nu$; (b) by Chebyshev, $P(\theta_\nu(0,2^i)>(1+i)^2)\le C(1+i)^{-2}$ | OK |

### Part B. Sections 4 and 5
| step | what I derived / tried to break | result |
|---|---|---|
| derivatives of $I_\rho$, (4.1) | $\nabla I_\rho=-\rho^{-2}\int(x-z)\phi=-\rho^{s-1}R_\rho\nu$; $D^2I_\rho=-\rho^{-2}\int[\phi\,\mathrm{Id}-\psi\,\omega\otimes\omega]$; for $x\in V$ all $\omega\in V$, trace over $V$ gives $k\phi-\psi$ | OK |
| Lemma 3, (4.2) | needs only $R_\rho\nu=0$ at $0$ and at a basis $y_1,\dots,y_k\in\operatorname{supp}\nu$ of $V$ (0 need not be in the support); $|kJ_\rho-\rho\partial_\rho J_\rho|(0)\le C_\nu\rho^{-1}\nu(B(0,3\rho))\le C_\nu\rho^{-1}J_{3\rho}(0)$ because $\phi(1)=1$; so $|g'|\le C_\nu\rho^{-2}g(3\rho)$. Iteration: $g\le C\rho^a$ gives $g\le C(1+\rho^{a-1})$ (a logarithm if $a=1$), after finitely many steps $g$ is bounded, $|g'|\le C\rho^{-2}$ | OK |
| Lemma 3, $G>0$ | if $G=0$, then $h(\rho)=\sup_{t\ge\rho}g$ satisfies $h(\rho)\le C_\nu\rho^{-1}h(\rho)$, so $g=0$ for large $\rho$ and $\nu=0$; other points $x\in V$: Lipschitz bound $O(\rho^{k-1})$; $k=0$: $\nu=c\delta_0$ | OK |
| Lemma 4 | contradiction argument for the cone condition with $\|P_{T'^\perp}|_{T_y}\|<\frac12$; Lipschitz constant $1/\sqrt3$; $\lambda$-a.e. positive (possibly infinite) derivative with respect to Lebesgue measure on $\R^m$; $m=0$: isolated points; $m=d$: trivial | OK |
| Lemma 5 | $D^2I_\rho(y)v=0$ for limit directions, hence on $T_y=V$; (4.1) gives $J_\rho(y)=c(y)\rho^s$, Lemma 3 gives $c(y)=G$; then $\nu\le C\mathcal H^s|_V$, density $c$ on $F$, and $c\int_F\phi=c\int_V\phi$ at every $y\in\operatorname{supp}\nu$ and every $\rho$ forces $|V\setminus F|=0$ | OK |
| Prop. 6, Step 1 ($\rho\to\infty$) | by (5.1) and Lemma 3 $A_\nu(y,2\rho)\ge c(k-s)G\rho^{k-s}(1+o(1))$ for all $y\in V$; Lemma 2(c) holds for each fixed $\rho$ with the same $C_d$ ($\epsilon_j(\rho)\to0$ first); Fatou along $\rho_n\to\infty$ | OK |
| Step 2 ($\rho\to0$) | Cauchy–Schwarz costs $\log\frac1\rho$ twice, the lower bound is $c_y\rho^{m(y)-s}$: polynomial against logarithm. Measurability of $m(\cdot)$ is not needed: use the Borel set where $f_\rho/\log\frac1\rho\to\infty$ | OK |
| Step 3 | $s\le m(y)\le k\le s$; impossible for $s\notin\Z$; for $s\in\Z$ a linear plane through $0$, on which every $k\in\mathcal K$ integrates to $0$ | OK |
| Step 4 ($\alpha=0$) | $\alpha_j^2X_j\to0$ in probability; $A_\nu(\cdot,\rho)=0$ on $\operatorname{supp}\nu\cup\{0\}$; $J_\rho(0)=c(0)\rho^s$ with $c(0)>0$, so $k=s$ by Lemma 3; Lemma 5 | OK |
| $s\notin\Z$: complete at the end of Section 5? | yes: $\{\alpha>0\}$ is excluded by Steps 1 to 3 and $\{\alpha=0\}$ by Step 4 | OK |

**Remark (simplification).** Since $\alpha_j\le1$, Lemma 1(i) gives Lemma 2(c) also without the factor $1_{\alpha>0}\alpha^{-2}$. So Steps 1 and 2 hold on the whole probability space, and with Lemma 5 they give $k=m(y)=s$ and $\nu=c_0\mathcal H^s|_V$, $\alpha=0$ almost surely. Step 4 and the distinction of the cases $\alpha>0$, $\alpha=0$ can be deleted.

### Part C. Section 6 (integer s), 6.1 to 6.4 and Lemma 7
| step | what I derived / tried to break | result |
|---|---|---|
| 6.1, $E X_j\le C$ | $(\mathfrak a^{i,m})^2\le(i+m+5)\sum_lA(\cdot,2^l)^2$, each term $\le C_d(1+j^{-1}m\log2)$ in mean (radius $2^i$, scale $2^l$: here the independence of $C_d$ of $R$, $\rho$ is used), so $EX_j\le C\sum(1+i+m)^{-4}(1+m)\le C\sum_n(n+1)^{-2}$ | OK |
| 6.1, one deterministic sequence | Fatou along the subsequence for which $Y_{j,i}\to0$ a.s. for all $i$ (diagonal choice) gives $\liminf X_j<\infty$ a.s.; fix the point, pass to a subsequence with $X_j\le M$: (6.2) holds for all $i,m$ with one $M$; (6.3) without the normalization because $\nu_j(B(0,2^i))$ is bounded in $j$ for fixed $i$ | OK |
| 6.2, (6.4) | $(z-y)\cdot\nabla\psi+s\psi=\varrho^{1-s}\partial_\varrho(\varrho^s\psi)$ on every ray from $y$; exact for every $y\in\R^d$; $\operatorname{supp}k_y\subset B(0,2^i)\subset B(y,2^{i+1})$; the second base point $0$ enters only through $A_{\nu_j}(0,2^{i+1})$, which is bounded by the first term of (6.2). No use of $0\in\operatorname{supp}\nu_j$ (it is true a.s., since $x\in\operatorname{supp}\mu_j$) | OK |
| 6.3, choice of $V_j$ | $T_{a,j}\to e_a$, so $V_j^\perp=\operatorname{span}T_{a,j}$ has dimension $d-s$ and $|P_{V_j^\perp}y|\le2\sum_a|y\cdot T_{a,j}|$ for large $j$; $\mathcal K$, (6.1)–(6.3) are invariant under rotations about $0$ (operator norm in $||\cdot||_N$) | OK |
| (6.5) | (6.2) with $m=0$, Chebyshev | OK |
| 6.3 at the scale $2^i$, (6.6) | $\nu_j^{(i)}=2^{-is}\nu_j(2^i\cdot)$ has $A_{\nu_j^{(i)}}(y,\rho)=A_{\nu_j}(2^iy,2^i\rho)$; the same $\psi_a$ on the unit ball give the constant of the case $i=0$; only $j(i)$ depends on $i$; the factor $(1+i)^6$ comes from (6.2) | OK |
| 6.4, Lemma 7 | $q-(q|_V)^\sim=O(\min(1,|P^\perp z|))$, first order in $h_j$, controlled in $L^1$ by (6.5); $\mathrm{dev}_j(\tilde q_1)=0$ removes the mean; $\mathrm{dev}_j((\partial_v\psi)^\sim)=v\cdot\int\nabla\tilde\psi\,d\nu_j$ exactly; (6.4) at $\nu_j$-almost all $y\in B(0,1)$ and the non-degenerate second moment give $|PT|\le C(i)\alpha_j$ | OK, support of $\psi_l$ to be corrected (issue 2) |

### Part D. Lemma 8 and 6.5 to 6.8
| step | what I derived / tried to break | result |
|---|---|---|
| Lemma 8(a) | $m_q\beta$ is $C^N$ ($\beta$ lives in $(\frac12,1)$), $q-m_q\beta$ has radial cancellation about $0$, so it is seen only through $A_{\nu_j}(0,8)\le C\alpha_j$ and has integral $0$ over $V\ni0$ | OK |
| Lemma 8(b), partition | every $z$ with $|Pz|\le4$, $|P^\perp z|\le\frac\varepsilon2$ is at distance $\le\varepsilon\sqrt{5}/2<2\varepsilon$ from some $p_B$; remainder $\le\varepsilon^N\cdot C\varepsilon^{-2}\alpha_j^2$; its integral over $V$ is $0$ | OK |
| (6.7) | $\#B\le C\varepsilon^{-s}$, disjoint balls of measure $\ge c\varepsilon^s$ ($p_B$ depend on $\varepsilon$ only, so $j(\varepsilon)$ exists), Cauchy–Schwarz, $\int_{B(0,8)}\mathfrak c_j^2\le C(1+\log\frac1\varepsilon)^6$ with $C$ from $i=3$ | OK |
| change of centre | $||m_B||_{C^N(S)}\le C\varepsilon^{N+s}$: a derivative in $\omega$ gives $\varrho\nabla$, $\varrho\le3\varepsilon$; the bracket $r_B-m_B\beta_{3\varepsilon}$ is $C\varepsilon^N$ times an admissible kernel at the scale $3\varepsilon$; telescoping (3.2) from $3\varepsilon$ to $1$ uses only the scales $2^l$, $-m\le l\le0$; equal integrals over $V+P^\perp y$; the shift to $V$ costs $|P^\perp y|\,||\nabla r_B||_\infty\varepsilon^s$ | OK |
| (6.8), constant in front of $\Theta_j$ | $q'$ is supported in $B(0,8)$ and $||q'||_{C^N}\le C\varepsilon^{-s}\varepsilon^{N+s}$; by (a) this gives $C\varepsilon^N(\alpha_j+\Theta_j)$ with $C$ independent of $\varepsilon$ and $j$; the threshold $j(\varepsilon)$ does not depend on $q$ | OK |
| Lemma 8(c) | $q-q^\varepsilon$ is in the class of (ii) up to a constant ($|\beta|=N$: trivial bound), $q^\varepsilon$ costs $C\varepsilon^{-1}$ in Lemma 7; $\Theta_j<\infty$, $C\varepsilon^N\le\frac12$: absorption is legitimate, order of the constants: $C$, then $\varepsilon$, then $j$ | OK |
| 6.5 | $F_j\to F$ by the compact embedding $C^{N+2}_c\subset C^{N+1}_c$; $h\in L^2_{loc}$ by lower semicontinuity; $\phi_w$ is constant near $0$, so $\phi_w(|u|)$ is smooth in $|u|^2$; (6.9) by Cauchy–Schwarz on $\operatorname{supp}w$ | OK |
| 6.6 | on $|P^\perp y|,|P^\perp z|\le1$ the integrand is $\mathcal G(Py,Pz)+O(|P^\perp(y-z)|^2)$ (no first order term, because $\Psi$ is tangential and $\phi_w$ is a function of $|u|^2$); all errors $O(\alpha_j^2)$ by (6.5); $F_j\otimes F_j$ is bounded on $C_c^\infty(V\times V)$; $\mathcal G_1=\Phi_w*\operatorname{div}\Psi$; $F$ kills all $q$ with $\int q=0$, $F(q_1)=0$, so $F=0$ | OK |
| 6.7, equation for $h$ | cut-offs and replacement cost $O(\alpha_j)$ after division by $\alpha_j$ (order of the two operations: issue 3); the weak limits of $P_*(\zeta h_j\nu_j)$ and $\lambda_j$ are tested on $\Psi(u)\phi_w(|u-v|)\in C_c$, products converge; $\phi_w*h=m_wh$ for all $w$, so $h$ is smooth and harmonic | OK |
| 6.7, growth and $a=0$ | mean of $|h-L_i|^2$ over $V\cap B(0,2^i)$ is $\le CM(1+i)^62^{2i}$ with $C$ independent of $i$; interior estimate $|D^2h|\le C(1+i)^32^{-i}\to0$; the equation at the base point ($R^w\nu_j(0)=o(\alpha_j)$) gives $a=0$ | OK |
| 6.8 | $\int k_jd\nu_j=\mathrm{dev}_j(k_j)$ because $0\in V$; Lemma 8(ii) for $k_j-k_j*\kappa_\varepsilon$ uniformly in $j\ge j(\varepsilon)$; first order Taylor term $\int(h_j\cdot\nabla)k_j^\varepsilon$; $\int_Vk(w+\tau Lw)dw=0$ for all $\tau$ (graph of $\tau L$ is a linear $s$-plane), derivative at $\tau=0$; $\frac12\le C\varepsilon^{N-2}+o(1)$ is absurd | OK |

### Part E. Section 2: from Theorem 1 to Theorem 2 (s > 1)
I read constructor_A3.md, Sections 2 to 5, and constructor_A2.md, Sections 2, 3, 4.1, 7, completely and rederived what is used.
| step | what I derived / tried to break | result |
|---|---|---|
| (2.1) | $|\sum c_mY_{lm}|_{C^N(S)}\le C(1+l)^{C}$ for $|c|=1$; $\operatorname{supp}\eta\subset(\frac1{16},16)$; 3.1(b) at the scale $16t_i$; the intervals $[16t_i,32t_i)$ are disjoint, so the sum over all $i\in\mathbb Z$ is $\le C(1+l)^C\iint A_\nu^2$. This includes $l=1$ (Lemma 2 of [A3] uses the condition $\int\eta\varrho^{s-1}=0$ for every $l$) | OK |
| [A2] identities (3.1), (3.2) | checked in exact arithmetic by normal ordering in $U(\mathfrak{sl}_2)[E]$ (`n058_audit1_code/check_sl2_identities.py`); independent derivation by hand from $(u^2+\mu)((v-2)^2+\mu)-(v^2+\mu)((u-2)^2+\mu)=(4\mu+1)(u-v)$ if $[u,v]=u-v$, $\mu=-(E+s)^2$, $(u,v)=(-L_x,L_y)$ and cyclic | OK |
| [A2] Theorem A′ | rederived: $(7.1)$ from $L_v=\operatorname{Re}v\,\partial_\xi+\operatorname{Im}v\,\partial_\eta-\frac12v'(\xi)\partial_\Lambda$; $\rho=O(e^{2(s-1)\Lambda})$, this is the only place where $s>1$ enters; moments of the remainder vanish; decay of $g_y$ ($|w-1|^s$) and of $g_z$ ($|w'-1|^{-s}$). The dimension $d$ and the positivity of $(s,d)$ do not occur | OK |
| [A2] Lemma 7.2 | $((E+s)^2-L_x^2)G=(pq)^{-s}\partial_u\partial_{u'}[(pq)^sG]$; expansion in zonal functions of $S^{d-1}$ and in products; each factor has $\int a'=0$; $d$ enters only through the zonal functions | OK |
| [A3] Proposition 3 | uses Theorem A′, Lemma 7.2, then Lemma 2 for the sum over $i$; $\mathcal U_{l,i}\le C(1+l)^C\Lambda$ for $t_i<16\delta$ is not even needed with (2.1) | OK with $\mathcal E$ |
| [A3] Proposition 4 | Step 3 rederived with the map $(X,Y,Z)\mapsto(X+2\varsigma Z+\varsigma^2Y,Y,Z+\varsigma Y)$ (determinant 1, $XY-Z^2$ invariant); (4.1), (4.2) recomputed; term III: profiles $-sg-\varrho g'$, so Lemma 2 again; Step 6: $X,Y,Z$ in the variables at $y$, $C^{N'}$ norm $\le Ce^{(s+2N'-K_0-1)\mu}$ | OK with $\mathcal E$ |
| [A3] Section 5(a) | all harmonics of degree $n$ with one $\psi$; $2\int_0^\infty\int_{\delta e^\mu}^\infty$; Minkowski over $n,m_0$ | OK with $\mathcal E$ |
| where is positivity used in 3, 4, 5(a)? | only in Lemma 2 (through Lemma 1): twice, in Proposition 3 and in the term III of Proposition 4. Besides Lemma 2 only $\Lambda^2\nu(\R^d)\le\mathcal Q_\delta$ is used, which holds for $\mathcal E$. Erratum G3 is correct | confirmed |
| Theorem 2, $s>1$ | $\int|T_{K,\delta}\nu|^2d\nu\le C\mathcal E$, $M$, $C$ depend on $s,d,\varphi$ only | VALID |

### Part F. 0 < s <= 1, and Corollary 3
| step | what I checked | result |
|---|---|---|
| $0<s<1$ | inequality (A) of the sheet rederived completely: symmetrization error on $\{r\le\delta<p,q\}$; $|\mathrm{Sym}\,KK|\le CL^{-2s}$; Plancherel in $\log p$ with $m(\tau)=\int v^{s-i\tau}\varphi$, $m(0)>0$; $\mathrm{Sym}F_\varepsilon\ge cL^{-2s}$ (first $\rho$, then $\varepsilon$). Valid also for $d=1$ (the file states it for $d\ge2$) | OK |
| $s=1$ | constructor_A.md, Sections 5 to 11, read line by line; recomputed: (5.0) to (5.3), the lower bounds in Proposition 5.1, Lemma 7.1, the symbol $W$ of Lemma 8.2, the comparison in Lemma 8.3, $e$ and $o$ in Proposition 9.1, the absorption in Proposition 10.1; no error found, but this is not a second full audit. The statement needed here is Theorem 2 of that file, word for word | OK, relies on the earlier audit |
| growth | iteration of the claim with $\gamma_k=4^{-k-1}$ rederived; holds for every $s>0$; non-atomic is used exactly here; the constant is $C(s,d,\varphi)\mathcal N$ | OK |
| testing on cubes | $\nu=1_Q\mu$ is finite, has growth $C\mathcal N$, $\int S_\nu^2d\nu=\int_Q|\mathcal S_\mu1_Q|^2d\mu\le\mathcal N^2\mu(Q)$ | OK |
| $T1$ theorem | antisymmetric kernel, growth of real order $s$, testing on all cubes: Tolsa, Adv. Math. 164 (2001), Theorem 1.3 (real exponents), and the forms of Nazarov, Treil and Volberg; norm $\le C\mathcal N$ by the scaling $\mu\mapsto\mu/\mathcal N$ | OK (quoted) |
| (iii)⇒(i)⇒(ii), (ii)⇒(iii)⇒(i) | kernels of (i) and (ii) are multiples of elements of $\mathcal K(s,M)$ | OK |

## 2. Issues (none is fatal)

**Issue 1 (to be fixed; presentation, important for the answer to the source's question).** The text does not say how close Theorem 1 is to (iv). (a) $|k|\le1$ gives $A_\nu(x,t)\le t^{-s}\nu(B(x,t))$, so $\iint A_\nu^2\frac{dt}td\nu$ is at most the Wolff energy; for $s\notin\Z$ the *statement* of Theorem 1 is therefore contained in Theorem 3.1 of the source ($\sum_QD_\mu(Q)^2I_\mu(Q)\le C\sum_Q\mathcal S^A_\mu(Q)$ for every measure with growth), and only the proof is new. (b) Conversely Lemma A of Section 3 below: $\iint A_\nu^2$ controls the Wolff energy ($s\notin\Z$) and the Jones energy ($s\in\Z$) by a compactness argument at one scale.
*Replace the second bullet of Section 7 by:* "The energies (iv) are not used and not estimated. But Theorem 1 is not weaker than (iii)⇒(iv). Since $A_\nu(x,t)\le t^{-s}\nu(B(x,t))$, the left side of Theorem 1 is at most the Wolff energy; for $s\notin\Z$ the statement of Theorem 1 is contained in [JNT18, Theorem 3.1], and its proof is new. Conversely, a compactness argument at one scale and (6.4) show that $\iint A_\nu^2\frac{dt}td\nu$ controls the Wolff energy for $s\notin\Z$ and the Jones energy for $s\in\Z$. What is avoided is every use of (iv), in particular the theorems (iv)⇒(i) of Mateu–Prat–Verdera and Girela-Sarrión."

**Issue 2 (to be fixed; one line).** Lemma 7: if one integrates one variable after the other, the $\psi_l$ live in the cube $[-2^i,2^i]^s$, which is not contained in $B(0,2^{i+1})$ for $s\ge5$.
*Replace* "$\psi_l\in C_c^{N+1}(V\cap B(0,2^{i+1}))$" *by* "$\psi_l\in C_c^{N+1}(V\cap B(0,2^{i+b}))$, where $b=b(s)\ge1$ is an integer with $2^b\ge\sqrt s$ (all functions live in the cube $[-2^i,2^i]^s$; or keep the text and use Bogovskii's operator for the ball)", *and* "$A_{\nu_j}(y,2^{i+3})+A_{\nu_j}(0,2^{i+3})$" *by* "$A_{\nu_j}(y,2^{i+b+2})+A_{\nu_j}(0,2^{i+b+2})$ ((6.4) with $i+b+1$ in place of $i$)", *and* "use (6.2), (6.5)" *by* "use (6.2) with $i+b$ in place of $i$, and (6.5)". Nothing else changes, because $C(i)$ is arbitrary.

**Issue 3 (to be fixed; wording for $s\le1$).** Section 1, "The proof estimates neither ... are the averages $A_\nu$" is true only for $s>1$. For $s<1$ the quoted inequality (A) compares both sides with $L^{-2s}$, the density of the Wolff energy (erratum F1 of the quoted file); for $s=1$ the curvature stands in between.
*Replacement:* "For $s>1$ the proof estimates neither the Wolff energy nor the Jones energy (condition (iv)); the only quantities between $S_\nu$ and $T_{K,\delta}\nu$ are the averages $A_\nu$. For $0<s\le1$ Theorem 2 is quoted from the sheet: there the number $L^{-2s}$, which is the density of the Wolff energy ($s<1$), and the square of the Menger curvature ($s=1$) stand between the two sides."
*In the proposed sheet text replace* "in which the energies (iv) are not used." *by* "in which the energies (iv) are not used (for $s<1$ see the remark on $L^{-2s}$ after Theorem 2)."

**Issue 4 (cosmetic).** 6.7, order of the reductions: after $\phi_w(|y-z|)$ is replaced by $\phi_w(|Py-Pz|)$ the set of pairs is no longer bounded.
*Replacement:* "First discard the pairs with $|P^\perp y|>1$ or $|P^\perp z|>1$: they contribute $O(\alpha_j)$, since $|h_j|\le\alpha_j|h_j|^2$ where $|P^\perp\cdot|>1$. The remaining pairs lie in a bounded set, and there $|\phi_w(|y-z|)-\phi_w(|Py-Pz|)|\le C\min(1,\alpha_j^2|h_j(y)-h_j(z)|^2)\le C\alpha_j|h_j(y)-h_j(z)|$, so the replacement costs at most $C\alpha_j\iint|h_j(y)-h_j(z)|^2d\nu_jd\nu_j=O(\alpha_j)$. Finally insert $\zeta(|P^\perp y|)\zeta(|P^\perp z|)$, again at the cost $O(\alpha_j)$."

**Issue 5 (credit; to be fixed).** Lemma 3 is a sharper form of the growth lemma of Mattila and Preiss as adapted in the source ([JNT18], Lemmas 4.2 to 4.4: same Taylor expansion at a basis of points of the support, same trace; conclusion there $|k-\frac{rI'(r)}{I(r)}|\le C/r$ at doubling radii and growth faster than $R^{k-\epsilon}$). Lemma 5 plays the role of [JNT18], Lemma 4.6, with a different proof. *Add to Section 9:* "Lemma 3 is a version of the growth lemma of Mattila–Preiss (J. London Math. Soc. 52 (1995)) and [JNT18, Lemmas 4.2–4.4]; new here is that the bounds at all scales, which come from the weight $A^2$, make this lemma and its counterpart at small scales (Lemma 4) sufficient."

**Issue 6 (cosmetic).** Section 2, first line: the inequality is *Theorem 2* (not Theorem 1) of constructor_A.md; it is stated there for $d\ge2$. *Replace* "constructor_A.md`, Theorem 1)" *by* "constructor_A.md`, Theorem 2; for $d=1$, $0<s<1$, the proof in Section 4 there holds without change)".

**Issue 7 (simplification, optional).** Since $\alpha_j\le1$, Lemma 2(c) holds without $1_{\alpha>0}\alpha^{-2}$. Then Steps 1 and 2 of Proposition 6 hold almost surely on the whole space, Lemma 5 gives $\nu=c\mathcal H^s|_V$ and $\alpha=0$; Step 4 is superfluous. For $s\notin\Z$ Steps 1 and 2 alone are the contradiction.

**Issue 8 (cosmetic).** (6.2) to (6.6) hold after finitely many $j$ are discarded ($V_j$ is $s$-dimensional only for large $j$). Say so once in 6.1.

## 3. The points that decide the validity, own lemma, tests

**3.1 The weight (Lemma 1, Proposition 6).** With the law $W^{-1}A_\mu(x,t)^2$ the factor $\alpha_j^{-2}A_{\nu_j}(y,\rho)^2=A_\mu(x+ty,\rho t)^2/A_\mu(x,t)^2$ cancels the weight completely; what is left is $W^{-1}\iint A_\mu(y',\rho t)^2[\int_{B(y',Rt)}\mu(B(x,Rt))^{-1}d\mu(x)]d\mu(y')\frac{dt}t$, and the bracket is at most the covering number $C_d$. So every average with cancellation, at every scale $\rho$, has mean square at most $C_d$ relative to the one at the base point. A limit in which all averages of degree one vanish has density $\sim\rho^{k-s}$ at infinity and $\gtrsim\rho^{m(y)-s}$ at small scales, and $|\theta(\rho)-\theta(1)|\le C\int A$; bounded means exclude $k>s$ and $m(y)<s$. I found no way around this, and no hidden uniformity: $\rho$ is fixed when $j\to\infty$, then $\rho\to0$ or $\infty$ with the constant $C_d$.

**3.2 Compactness for the normalized deviation (Lemmas 7, 8).** The danger is that the deviation, divided by $\alpha_j$, loses mass to small scales, so that the limit sees nothing although $A_{\nu_j}(0,1)=\alpha_j$. Lemma 7 gives compactness only on $C^{N+1}$. Lemma 8 closes the gap of one derivative: a bump $r_B$ of size $\varepsilon^N$ at the scale $\varepsilon$ is replaced, at the cost of averages with cancellation about a *typical* point $y_B$ of the bump (scales $3\varepsilon$ to $1$, only $\log\frac1\varepsilon$ many, mean square $\le C(1+\log\frac1\varepsilon)^6\alpha_j^2$), by a function at the scale $1$ with the same $\int\varrho^{s-1}d\varrho$ on every ray; there are $C\varepsilon^{-s}$ bumps and each gives $\varepsilon^{N+s}$. The factor in front of $\Theta_j$ is $C\varepsilon^N$ with $C$ independent of $\varepsilon$. This is correct, and $N>2$ is what is needed.

**3.3 Positivity in constructor_A3.md.** It enters through Lemma 2 only (Proposition 3 and the term III of Proposition 4). Everything else is an identity for functions of triangles (Theorem A′, $s>1$, any $d$), a statement about one vertex (Lemma 7.2), or growth.

**3.4 Lemma A (auditor; how strong Theorem 1 is).** *Let $0<s<d$. There is $C=C(s,d,N)$ such that for every finite measure $\nu$ with growth: if $s\notin\Z$, then $\iint_0^\infty(\frac{\nu(B(x,t))}{t^s})^2\frac{dt}td\nu\le C\iint_0^\infty A_\nu^2\frac{dt}td\nu$; if $s\in\Z$, then $\iint_0^\infty\beta_\nu(B(x,t))^2(\frac{\nu(B(x,t))}{t^s})^2\frac{dt}td\nu\le C\iint_0^\infty A_\nu^2\frac{dt}td\nu$.*
*Proof.* Let $x\in\operatorname{supp}\nu$; scale to $x=0$, $t=1$; $C_0=2^{1+s}16^s$. If $\nu(B(0,16))>C_0\nu(B(0,1))$, then $\theta_\nu(0,16)-\theta_\nu(0,\frac12)\ge2^s\nu(B(0,1))$, and (3.1) gives $\nu(B(0,1))\le C\int_{1/2}^{16}A_\nu(0,2\tau)\frac{d\tau}\tau$. If $\nu(B(0,16))\le C_0\nu(B(0,1))$, let $D^2=A_\nu(0,16)^2+\nu(B(0,16))^{-1}\int_{B(0,16)}A_\nu(y,16)^2d\nu(y)$. *Claim:* $\nu(B(0,1))\le CD$ if $s\notin\Z$, $\beta_\nu(B(0,1))\nu(B(0,1))\le CD$ if $s\in\Z$. Otherwise there are $\nu_n$ with $\nu_n(B(0,1))=1$ and $D_n\to0$, and a weak limit $\nu$ on the open ball of radius $16$ with $\nu(B(0,1))\ge1$ and $A_\nu(y,\rho)=0$ for $\rho\le4$, $y\in(\operatorname{supp}\nu\cap B(0,4))\cup\{0\}$. By 6.2, $y\cdot\int\nabla\psi\,d\nu=0$ for $\psi\in C_c^\infty(U)$, $U$ the open ball of radius $2$, and $y\in U\cap\operatorname{supp}\nu$; so in $U$ the measure is invariant under translations along the span $W$ of $U\cap\operatorname{supp}\nu$, that is, $\nu=c\mathcal H^k|_W$ in $U$, $k=\dim W$, $c>0$; and $J_\rho(0)=c(0)\rho^s$ for $\rho\le2$ gives $k=s$. This is impossible for $s\notin\Z$. For $s\in\Z$ the construction of 6.3 gives $s$-planes $V_n\ni0$ with $\operatorname{dist}(y,V_n)\le C(A_{\nu_n}(y,4)+A_{\nu_n}(0,4))$ on $B(0,1)$, so $\beta_{\nu_n}(B(0,1))\le CD_n$, a contradiction. Integrate over $(x,t)$ with the covering argument of Lemma 1. $\square$
*Consequence.* Theorem 1 and Lemma A give the inequalities of Theorems 1.1 and 1.2 of the source (with the additional term $\Lambda^2\nu(\R^d)$, harmless for $\nu=1_Q\mu$): the text contains a short new proof of (iii)⇒(iv) for all pairs. This should be said, as a by-product and as a limitation (Issue 1).

**3.5 Tests by hand.**
* *Plane:* $\nu=\mathcal H^s|_V$: $R_\rho\nu=0$, $J_\rho=G\rho^s$, $A_\nu(y,\rho)=0$ for $y\in V$. For the unit disc of $V$: $A_\nu(x,t)=0$ if $t<\operatorname{dist}(x,\partial)$, $\le C(\operatorname{dist}(x,\partial)/t+t)$ if $\operatorname{dist}(x,\partial)\le t\le1$ (a half plane seen from its edge is invisible for $\mathcal K$), $\le Ct^{-s}$ for $t\ge1$, so $\iint A_\nu^2\le C\nu(\R^d)$, while $S_\nu^2\sim\log\frac1{\operatorname{dist}(x,\partial)}$ is integrable and the Wolff energy is infinite. Consistent with Theorem 1.
* *Parallel planes* $\sum_{v\in\Z^{d-s}}\mathcal H^s|_{V+v}$: $R_\rho\nu=0$ on the support; $k=d>s$, $m(y)=s$; excluded by Step 1 only ($\rho\to\infty$). *Lattice in $V$:* $k=s$, $m=0$; excluded by Step 2 only ($\rho\to0$). So both steps are necessary, and both work.
* *Two crossing planes* (cut off): $A_\nu(y,t)\sim|R_t\nu(y)|\sim\min(1,\operatorname{dist}(y,V_2)/t)$ for $t\ge\operatorname{dist}(y,V_2)$, square integrable in $\frac{dt}t$ uniformly in $y$.
* *Linear regime:* for $(x+\epsilon h)_\#(1+\epsilon f)\mathcal H^s|_V$ with frequency $\xi$ both square functions are $\epsilon^2(|f|^2+|\xi|^2|h|^2)$ up to constants; affine $h$ and constant $f$ are invisible for both. This is the content of 6.6 and 6.7.

**3.6 Tests by program** (`n058_audit1_code/test_square_functions.py`, `test_noninteger.py`; $A_\nu$ replaced by the maximum over 14 to 20 kernels with radial cancellation, per unit mass; only the growth in the generation $n$ matters):
| measure | $\iint A^2$ | $\int S^2$ | Wolff |
|---|---|---|---|
| segment, 1000 points, scales $\ge0.004$ | 0.0014 | 1.27 | 19.3 |
| graph of $0.02\sin60x$ | 0.0041 | 2.32 | 15.7 |
| lattice $32\times32$, $s=1$ | 0.0014 | 0.81 | 2.6 |
| four corner Cantor measure, $s=1$, $n=1,\dots,5$ | 0.0018, 0.0026, 0.0034, 0.0042, 0.0050 | 0.44, 0.82, 1.20, 1.58, 1.96 | 1.2 to 3.7 |
| eight corner Cantor measure in $\R^3$, $s=2$, $n=1,2,3$ | 0.0015, 0.0017, 0.0019 | 1.03, 1.77, 2.47 | 0.9 to 2.1 |
| four corner Cantor measure, $s=1.5$, $n=1,\dots,5$ | 0.0028, 0.0037, 0.0043, 0.0049, 0.0055 | 1.14, 1.79, 2.39, 2.98, 3.58 | 1.4 to 6.1 |

Constant increments per generation for both square functions, bounded values for the flat examples although the Wolff sum grows; $\int|T_K\nu|^2d\nu$ for an oscillating odd kernel stays below $0.3(\int S^2+\Lambda^2)$. No contradiction to Theorems 1 and 2. The identities (3.1), (3.2) of constructor_A2.md are exact (`check_sl2_identities.py`).

## 4. Does it answer the question?

**Opinion (three sentences, no vote).** Read literally, yes: for every pair $0<s<d$ the text, together with the files it quotes, proves (iii)⇒(i)⇒(ii) and (ii)⇒(iii)⇒(i) without using or estimating the energies; the second half (from the averages $A_\nu$ to all odd kernels, $s>1$) is algebra of triangles without any plane, and planes and distances to planes occur only inside the proof of Theorem 1 for integer $s$, as limit objects of the zooms ($V_j$, $h_j$, (6.5), (6.6)). A strict referee can nevertheless say that the first half is (iii)⇒(iv) in other words, because $\iint A_\nu^2\frac{dt}td\nu$ is comparable to the Wolff energy for $s\notin\Z$ ($A_\nu\le t^{-s}\nu(B(x,t))$ and Lemma A) and controls the Jones energy for $s\in\Z$ (Lemma A), and because for $0<s<1$ the quoted inequality (A) goes through the density $L^{-2s}$ of the Wolff energy. For integers $s\ge2$ this objection has little weight, since the deep known step (iv)⇒(i) (Girela-Sarrión, corona decompositions) is really avoided; for non-integer $s$ the gain is a new and short proof rather than a new route, and the paper should state the comparison with (iv) openly instead of leaving it to the referee.

**All pairs?** Yes: $0<s<1$ and $s=1$ by the sheet, non-integer $s>1$ by Sections 3 to 5 and 2, integers $s\ge2$ by Sections 3 to 6 and 2. For the new pairs the constants are not explicit (compactness), and (ii)⇒(i) goes through (iii): it uses all kernels of the random sign argument, not the Riesz transform alone. The implication "Riesz transform bounded ⇒ (i)" is not proved here for the new pairs. This must be said in the sheet, because its present status line says that in (ii)⇒(i) the $s$-Riesz transform alone suffices (true only for the positive pairs and $s\le1$).

**Novelty and credit.** Two web searches (29 December 2026) and the source itself: no proof of (iii)⇒(i) that avoids (iv) for the open pairs was found. For $s\notin\Z$ the statement of Theorem 1 follows from [JNT18, Theorem 3.1]; its proof seems to be new. For integers $s$ I found no reference for the statement of Theorem 1 (it presumably also follows from growth and the Jones energy through a corona decomposition); the direct proof and the combination with the algebra of constructor_A2/A3 seem to be new. Credit to add: Mattila–Preiss and [JNT18, Section 4] for the growth lemma (Issue 5); Chousionis–Prat–Tolsa for the comparison of differences of densities with the Wolff energy (already quoted).

**Not checked.** The T1 theorem is quoted, not proved. For $s=1$ I read constructor_A.md, Sections 5 to 11, line by line and recomputed the main formulas (Part F), but this is not a second full audit of that file.
