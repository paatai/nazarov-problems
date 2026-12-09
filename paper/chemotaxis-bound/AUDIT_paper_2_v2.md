# Paper audit 2 (independent), version 2: `paper/chemotaxis-bound/` (problem N178)

- **Auditor:** paper auditor 2, independent. I read no other auditor's report: not `AUDIT_paper_1.md`, `AUDIT_paper_2.md` or `AUDIT_paper_1_v2.md`, and not `code_audit1_v2/`.
- **Date:** 2026-12-09.
- **Audited:**
  - `main.tex`, md5 `4ce1ea32dbc62d7b2949cef80911dda9` (1100 lines, source commit e49f59f6), re-checked unchanged at the end;
  - `main.pdf`, md5 `9fffb679da8b29afda2fb072f40a53af` (24 pp.).
- **Reading order:**
  1. the paper on its own, as a referee;
  2. then `STATUS.md` and `targets/chemotaxis-bound/AUDIT.md` ("Coordinator's verdict, second pass");
  3. then `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` and `blind_statements_B.md`.
- **Scratch code:** `code_audit2_v2/`.
  - `constants_interval.py` with output `constants_interval_out.txt`: 105 interval-arithmetic checks, 0 failures.
  - `apply_fixes.py`, which applies the required fixes below with uniqueness checks.

## Verdict: **PASS WITH FIXES**

The mathematics of the second pass is correct.
- I re-derived every proof in Section 7 and Section 10.2, and every constant passes interval arithmetic.
  - Section 7 covers Theorem F, Lemmas 7.1–7.3, Theorem 7.5, Lemmas 7.6–7.8, Proposition 7.9, Theorem G, Lemma 7.11, Proposition 7.12, Theorem 7.13, Corollary H and Corollary 7.15.
  - Section 10.2 covers Proposition 10.3 and Lemma 10.4.
- I found no fatal or serious error.
- The four required fixes concern:
  - **R1:** the scope of one sentence of the abstract (the hypothesis $\gamma\ge100$ is missing);
  - **R2:** an unproved asymptotic in Remark 7.4(b);
  - **R3:** the citation for (D2): [FOT] does not contain the identification of the Dirichlet form;
  - **R4:** a numerical comparison that is false as printed.

None changes a theorem. With R1–R4 applied (`code_audit2_v2/apply_fixes.py`), the paper builds cleanly in a scratch copy: 24 pp., no undefined references, no overfull boxes.

---

## Required fixes

Each old text occurs exactly once in `main.tex`; `apply_fixes.py` asserts this.

### R1. Abstract: scope of the plateau bound (line 45)

- Theorem G is proved only for $\gamma\ge100$, but the abstract states $\rho\le(320+34\gamma^{1/4})\|\rho_0\|_1$ with no restriction on $\gamma$.
- "Bounded uniformly in $\gamma$" also needs the time restriction, since the kernel blows up as $t\to0$ for every $\gamma$.
- The lower bound (Corollary H) needs $\gamma\ge4\cdot10^{20}$, so "attained" should say "for large $\gamma$".

Old:
```latex
For radial data the transition kernel of $|x|$ at the edge of the flat top is bounded uniformly in $\gamma$, by a one-ball resistance estimate; with bounds for the arrival times this gives $\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $t\ge1$ and $|x|\le1/\sqrt2$, and this order $\gamma^{1/4}$ is attained inside the flat top.
```
New:
```latex
For radial data the transition kernel of $|x|$ at the edge of the flat top is bounded uniformly in $\gamma>0$ and $t\ge1$, by a one-ball resistance estimate; with bounds for the arrival times this gives $\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $\gamma\ge100$, $t\ge1$ and $|x|\le1/\sqrt2$, and for large $\gamma$ this order $\gamma^{1/4}$ is attained inside the flat top.
```

### R2. Remark 7.4(b): the small-$u$ asymptotic is stated without proof (line 586)

- The claim "$e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, as for any diffusion with continuous coefficients" is asserted without proof or reference. The phrase "continuous coefficients" is also too weak a hypothesis for a general claim; here $b$ is Lipschitz.
- Only a lower bound of order $u^{-1/2}$ is needed for "cannot be removed", and it has a three-line proof (Cauchy–Schwarz plus the central limit at small times).
- The large-$u$ limit is also stated without proof; one sentence via the spectral theorem and (D2) fixes that.
- The replacement proves both and labels the sharp asymptotic as standard and not used.
- Checked:
  - $q_u(x,x)=\|q_{u/2}(x,\cdot)\|^2\ge(\int_Jq_{u/2}\,dm)^2/m(J)$;
  - $e^{-H(0)}m(J)\le\int_Jr\,dr=2r_1\sqrt u$, since $H\le H(0)$;
  - $(R_{u/2}-r_1)/\sqrt u\Rightarrow N(0,1)$, because $dR=b\,dt+\sqrt2\,d\beta$ and $b$ is bounded on $[r_1/2,\infty)$;
  - $\P(|N|<1)=0.682689>0.68$ and $0.68^2/2=0.2312\ge0.23$;
  - the null space of the generator is $\{f\in\mathcal D(\cE):\cE(f,f)=0\}$, that is, the constants in $L^2(m)$, which are nonzero iff $\gamma>8$;
  - $e^{-tA}\to\Pi_{\ker A}$ strongly;
  - $\int q_1(r_1,\cdot)\,dm=1$, since $R$ is conservative.

Old:
```latex
(b) Both terms in Theorem~\ref{thm:F} have the right order. If $\gamma>8$, then $e^{H(0)}q_u(r_1,r_1)\to e^{H(0)}/m((0,\infty))\in(0,4)$ as $u\to\infty$; for $\gamma\le8$ the limit is $0$. As $u\to0$, $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, as for any diffusion with continuous coefficients, so the factor $u^{-1/2}$ cannot be removed.
```
New:
```latex
(b) Both terms in Theorem~\ref{thm:F} have the right order. If $\gamma>8$, then $e^{H(0)}q_u(r_1,r_1)\to e^{H(0)}/m((0,\infty))\in(0,4)$ as $u\to\infty$; for $\gamma\le8$ the limit is $0$. Indeed, for $u>2$ we have $q_u(r_1,r_1)=\|P^R_{u/2-1}f\|^2_{L^2(m)}$ with $f:=q_1(r_1,\cdot)$ and $\int f\,dm=1$, and as $v\to\infty$ the operators $P^R_v$ converge strongly to the orthogonal projection onto the null space of the generator, which by (D2) consists of the constant functions in $L^2(m)$. As $u\to0$, the Chapman--Kolmogorov equations and the Cauchy--Schwarz inequality give $q_u(r_1,r_1)\ge\P_{r_1}(R_{u/2}\in J)^2/m(J)$ for $J:=(r_1-\sqrt u,r_1+\sqrt u)$. Here $m(J)\le2r_1\sqrt u\,e^{H(0)}$, because $H\le H(0)$, and $\P_{r_1}(R_{u/2}\in J)\to\P(|N|<1)>0.68$ for a standard normal variable $N$, because $b$ is bounded on $[r_1/2,\infty)$. Hence $e^{H(0)}q_u(r_1,r_1)\ge(0.23+o(1))(r_1\sqrt u)^{-1}$, so the factor $u^{-1/2}$ cannot be removed. (The standard small-time asymptotics give $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$; this is not used.)
```

### R3. The citation for (D2) (line 507), and a new bibliography entry

- [FOT] (2nd ed., 2011) has no chapter or section on one-dimensional diffusions. Its contents are: basic theory, potential theory, scope of Dirichlet forms, Hunt processes, additive functionals, transformations, construction.
- It does not identify the Dirichlet form of a general one-dimensional diffusion with scale $s$ and speed $m$.
- Fukushima himself writes that this identification "was shown only quite recently" (Stoch. Proc. Appl. 120 (2010)).
- The precise statement is Fukushima, J. Math. Soc. Japan 66 (2014), Theorem 2.4(i). It says that the Dirichlet form of the minimal diffusion on $L^2(I;m)$ is $(\cE^0,\mathcal F^0)$ of its (2.7), where $\mathcal F^0$ imposes $u(r_i)=0$ only at approachable ends ($|s(r_i)|<\infty$).
- With no killing and $s(0+)=-\infty$, $s(\infty)=\infty$, this is exactly the paper's (D2):
  - $\int(du/ds)^2ds=\int u'^2m\,dr$;
  - $L=m^{-1}(mf')'=\frac d{dm}\frac d{ds}$.
- (D1) is in [IM, §4.11], which gives $0\le p(t,a,b)=p(t,b,a)$, jointly continuous, with the Chapman–Kolmogorov equations. See also O5 on "positive".

Old (line 507):
```latex
We use two standard facts~\cite[\S4.11]{IM}, \cite{FOT}.
```
New:
```latex
We use two standard facts: (D1) is in~\cite[\S4.11]{IM}, and (D2) is the case of~\cite[Theorem~2.4]{Fu} with no killing and no approachable end ($|s|=\infty$ at both ends); see~\cite{FOT} for the general theory.
```
And insert the entry before [GJY] (bibliography, line 1074). Old:
```latex
\bibitem[GJY]{GJY}
```
New:
```latex
\bibitem[Fu]{Fu}
M.~Fukushima, \emph{On general boundary conditions for one-dimensional diffusions with symmetry}, J. Math. Soc. Japan \textbf{66} (2014), no.~1, 289--316.

\bibitem[GJY]{GJY}
```
(Data checked against the published article, DOI 10.2969/jmsj/06610289; Theorem 2.4 is on p. 297.)

### R4. Section 10.2: false comparison as printed (line 1002)

- The sentence says the sup is "$0.1995$, below $(2\sqrt{2\pi})^{-1}=0.19947$", but $0.1995>0.19947$.
- The script `code/radial_kernel/besq_density_sup_out.txt` (rerun, identical) gives $0.19946$ for $\mu=12500$. The other three values, $0.19014$, $0.19799$ and $0.19846$, round correctly.

Old:
```latex
is $0.1901$, $0.1980$, $0.1985$ and $0.1995$, below $(2\sqrt{2\pi})^{-1}=0.19947$
```
New:
```latex
is $0.1901$, $0.1980$, $0.1985$ and $0.19946$, below $(2\sqrt{2\pi})^{-1}=0.19947$
```

---

## Optional suggestions

- **O1. Remark 7.10(d), line 744.**
  - It says "The blind reconstruction proved Theorem G with the better bound …". `AUDIT.md` records "The blind's better constants are blind-only", and Remark 7.14 says of the analogous claim "This argument was not checked by the audit".
  - For consistency, replace `obtained by a layer-cake argument.` with `obtained by a layer-cake argument. This argument was not checked by the audit.`
  - Section 1.8's "we state the constants checked by the audit" already covers this, so the change is optional.
  - Remark 7.4(e) needs no label: I checked the blind's linear-averaging bound myself.
    - It gives $q_t(x,x)\le\max\{2/m(B),4\theta/t\}$.
    - Then $\lambda=\frac12$ for $u\ge x^2/4$ and $\lambda=\sqrt u/x$ otherwise give exactly $\max\{8x^{-2},4x^{-2}+4x^{-1}u^{-1/2}\}$.
- **O2. Lemma 7.8, line 682.** $\delta_0\gamma^{3/2}$ at $\gamma=100$ is $18.97547$. The printed "18.976" is a valid upper bound but not the rounded value. Suggest `from $18.9755$ at $\gamma=100$`.
- **O3. Remark 7.4(d).**
  - In `kernel_check.py` the grid spacing for $\gamma\le10^2$ is $1$–$2\cdot10^{-3}$, so for $u\le10^{-6}$ the values are not grid-converged. The hostile audit says so; the paper does not.
  - They are far below the bound. Suggest adding "(for $\gamma\le10^2$ and $u\le10^{-6}$ the grid does not resolve $\sqrt u$)".
- **O4. Remark 7.10(c).** At $\gamma=10^4$, `hitting_check_out.txt` gives $\E_1\tau=0.4533\,\gamma^{-1}\log\gamma$ on the coarse grid and $0.4564$ on the fine grid. Quote "$0.45$" or "$0.453$–$0.456$" rather than "$0.453$".
- **O5. (D1), line 509.**
  - "positive" is not in [IM, §4.11], which gives $\ge0$. Positivity is true for a regular diffusion but is not used.
  - In Lemma 7.3, $\psi(t)=\|f_t\|^2>0$ because $\int f_t\,dm=1$, and the proof only uses $\psi>4/m(B)$.
  - Either drop "and positive" or give a reference.
- **O6. Lemma 7.3, proof.** Say that the resistance inequality is applied to the continuous representative of $f_t\in\mathcal D(\cE)$, which is $q_t(x,\cdot)$ by (D1).
- **O7. Pinpoints, line 281.** Replace `(compare~\cite{Ku,BCK})` with `(compare~\cite[Proposition~4.1]{Ku} and~\cite[Section~3.1]{BCK})`.
  - Kumagai's Prop. 4.1 is the on-diagonal bound with $\psi(t)=\|f_t\|^2=p_{2t}(x,x)$. It is stated under (UVD), which the one-ball step does not use.
  - BCK §3.1, "On-diagonal upper heat kernel estimate", contains Proposition 3.2 (preprint numbering), stated without volume doubling.
- **O8. Lemma 10.4, line 1011.** [IM, §4.11] gives the Green function for $\alpha>0$. The $\alpha=0$ function $s(x\wedge y)-s(a')$ of the killed transient process follows by letting $\alpha\downarrow0$. Say so, or also cite [RY, Ch. VII, §3].
- **O9. Section 10.2, line 972.**
  - "By [RY, Ch. XI]" covers dimensions $\delta\ge0$.
  - For $\delta=2-2\mu<0$ killed at $0$, the formula follows from the $\mathrm{BESQ}^{2+2\mu}$ density by the $h$-transform with $h(y)=y^\mu$, which I checked. It is also treated in [GJY].
  - Suggest "By~\cite[Ch.~XI]{RY} and an $h$-transform (see also~\cite{GJY})".
- **O10. Section 10.2, line 1002.**
  - "As $\mu s\to\infty$ the bound in the proof is $(C_2/\sqrt2+o(1))\gamma^{1/2}$" holds for $h$ chosen with $\mu h\to\infty$ and $h=o(s)$.
  - With the proof's $h=1/\mu$ there is an extra $C_2\pi^{-1/2}$, which is not $o(\gamma^{1/2})$ at fixed $\gamma$. Suggest adding "(with $h$ such that $\mu h\to\infty$ and $h=o(s)$)".
- **O11. Bibliography, if house style allows.** The full data, verified, are:
  - [FOT]: "2nd revised and extended ed., de Gruyter Studies in Mathematics, Vol. 19, Walter de Gruyter, Berlin, 2011";
  - [IM]: "Die Grundlehren der mathematischen Wissenschaften, Band 125, Academic Press, New York, and Springer-Verlag, Berlin, 1965" (§4.11 is pp. 149–161).

  The present entries are correct under the stated rule of omitting publishers (`STATUS.md`).

---

## 1. Theorem F and the $\gamma^{1/4}$ bounds: re-derivation

- **Model (Section 7.1).**
  - $m=re^{H}$, $s'=1/m$ and $L=m^{-1}(mf')'=f''+bf'$ with $b=(\log m)'$. This matches $dR=b\,dt+\sqrt2\,d\beta$ (Lemma 2.1(f)).
  - $s(0+)=-\infty$ and $s(\infty)=\infty$ for all $\gamma>0$, since $1/m=r^{\gamma/4-1}$ on $[1,\infty)$.
  - $m((0,\infty))<\infty$ iff $\gamma>8$.
  - Lemma 7.1 and (17)–(18): (18) holds for $m$-a.e. $y<a$ by the strong Markov property at $\tau_a$ and Tonelli. Continuity (D1) upgrades the a.e. bounds to every point, as used.
- **Lemma 7.2.** Cauchy–Schwarz on $f(x)-f(y)=\int f'm^{1/2}m^{-1/2}$. Correct.
- **Lemma 7.3.**
  - $\psi(t)=q_{2t}(x,x)=\|f_t\|^2$, with $f_t=P_{t/2}f_{t/2}\in\mathcal D(L)$ and $\psi'=-2\cE(f_t)$ by the spectral theorem.
  - $f_t(x)\le f_t(y)+\sqrt{\theta\cE}$ gives $f_t(x)^2\le2f_t(y)^2+2\theta\cE$, since $f_t\ge0$. Average with $\int_Bf_t^2\le\psi$, and use $f_t(x)=\psi(t/2)\ge\psi(t)$.
  - On $\{\psi>4/m(B)\}$, $(1/\psi)'\ge1/(2\theta)$. Integrating on $[\varepsilon,t_*]$ and letting $\varepsilon\to0$ gives the claim. Correct.
- **Theorem F.**
  - $B\supset(xe^{-\lambda},x]$ (strictly inside the scale ball), and $m(B)\ge\frac12e^{H(0)}x^2(1-e^{-2\lambda})$.
  - Lemma 7.3 with $2t=u$ gives $e^{H(0)}q_u\le\max\{8/(x^2(1-e^{-2\lambda})),4\lambda/u\}$.
  - $1/(1-e^{-y})\le1+1/y$ (from $e^y\ge1+y$), and $\lambda=\sqrt u/x$ gives $8/x^2+4/(x\sqrt u)$.
  - At $x=r_1$ this is $16+4\sqrt2u^{-1/2}$, exactly. Uniform in $\gamma>0$: only $H\equiv H(0)$ on $[0,r_1]$ is used.
  - The route avoiding (D2) (killed Sturm–Liouville on $(a,N)$, monotone limits) is valid; it is the blind reconstruction's Lemma 1.
- **Theorem 7.5.**
  - $|H'(r)|\le\gamma(r-r_1)$ on $[r_1,\infty)$: on $[r_1,1]$ via $(r+r_1)/(2r)\le1$; on $[1,\infty)$ via $\gamma/4\le\gamma(1-r_1)=0.2929\gamma$.
  - Hence $H\ge H(0)-K^2/2$ on $(0,a_K]$. Correct.
- **Lemma 7.6.**
  - Step 1: $b'\ge-2-\gamma$ on $(r_1,1)$ and $b'\ge0$ on $(1,\infty)$, so $V\ge b'/2\ge-(\gamma/2+1)$.
  - Step 2:
    - Novikov holds ($\bar b$ bounded).
    - Optional stopping: $\P_x(\tau\in A)=E_Q[\Lambda_\tau;\tau\in A]$, using $\{\tau\in A\}\in\mathcal F_{\tau\wedge T_*}$.
    - Itô for $\Phi\in C^{1,1}$, with the Lebesgue-null time at $1$.
    - Brownian first-passage density $d(4\pi t^3)^{-1/2}e^{-d^2/4t}$ for $x+\sqrt2\beta$.
  - Step 4: $\max_dde^{-cd^2}=(2ec)^{-1/2}$ gives $\gamma\psi_\gamma(\gamma t)$. $\psi_{35}(\frac12)=0.89138\le0.8915$, with continuity in $t$.
  - (b) as a measure statement:
    - Markov at $t-t_0$, on $\{\tau>t-t_0\}$ where $R_{t-t_0}>r_1$;
    - (a) on $A-(t-t_0)\subset[t_0,t_0+h]$;
    - countable additivity over $[t+kh,t+(k+1)h)$, with $\P_x(\tau>t+kh-t_0)\le\P_x(\tau>t-t_0)$.

    Correct.
  - (c) gives a Radon–Nikodym density $f_1\le0.9\gamma$ a.e. The paper uses it only in this form: (g2) and the bathtub.
  - Step 5: $1/70=0.0142857\le d^2/6=0.0142977$ (tight but true), $e^{1/4+1/70}=1.3025$, prefactor $0.30614\le0.307$, $\max\gamma^{1/2}e^{-0.0237\gamma}=2.78588$, and $0.307\cdot2.786=0.8553\le0.86$.
- **Lemma 7.7.**
  - $L\varphi=-1$, optional stopping and limits; $b\le\sqrt2-\kappa(r-r_1)$ on $[r_1,1]$.
  - The two integral bounds hold. $m(1)\le m(z)$ needs $\kappa\Lambda_0=\gamma/4\ge2\sqrt2$.
  - Split at $\zeta_c=2\sqrt2/\kappa$. The three terms are bounded by $7.1e^{1/\kappa}\kappa^{-3/2}$ ($2\sqrt2\sqrt{2\pi}=7.0898$), $(\log\gamma-1.73)/(0.8535\gamma)$ ($\log4\sqrt2=1.73287$) and $1.18/(\gamma-8)$ ($4(1-r_1)=1.17157$).
  - Remainder: $\gamma\cdot$rest $=0.16662\le0.17$ at $\gamma=100$, and decreasing (each term).
- **Lemma 7.8.**
  - $Y=R^2/2$ is $\mathrm{BESQ}^{2-\gamma/4}$ for $R\ge1$, and $T_0\sim y_0/(2G_\mu)$ by [GJY] ($\delta=2-2\mu$).
  - $T_0=T_{1/2}+S$ with $S\sim1/(4G_\mu)$ independent.
  - Stirling gives the density bound $\sqrt{\mu/2\pi}/v$.
  - $\E S=1/(4(\mu-1))$ and $\Var S=1/(16(\mu-1)^2(\mu-2))$; $\sqrt2\,\mathrm{sd}\le\E S$ iff $\mu\ge4$, so $J\subset[u,\infty)$; Chebyshev gives $\frac12$.
  - $\delta_0\gamma^{3/2}$ decreases (log-derivative $1.5/\gamma-1/(\gamma-8)-0.5/(\gamma-16)<0$) from $18.97547$ to $16$.
- **Proposition 7.9.** All steps checked:
  - $G\le\lambda^{-1/2}+g_\lambda$;
  - Fubini;
  - (g1);
  - (g2): the $L^1$ modulus of $y^{-1/2}\mathbf 1_{(0,\lambda)}$ is exactly $4\sqrt h$ for $h\le\lambda$;
  - (g3): $1.35/0.245=5.510$;
  - the window argument (left end $\ge1-\frac38-0.018976=0.6060$, and $(2/0.606)\cdot0.14105\cdot2=0.9310$);
  - $\lambda=1/(1.88\sqrt\gamma)\le\frac18$;
  - $2\sqrt{1.88}=2.7423$, $3.6\sqrt{19}=15.692$, $11.1\cdot0.461/\sqrt{1.88}=3.7320$, total $22.19$;
  - case $r_0\le1$: $(\sqrt2+3.9\log\gamma)\gamma^{-1/4}\le6.125$, decreasing for $\gamma>38$;
  - bathtub $2\sqrt{0.9\gamma}$.
- **Theorem G.**
  - Proposition C is used within its hypotheses: $\delta=r_1/2\le r_1$, $t-\varepsilon\ge\frac18=\delta^2$, integrable $\rho_\varepsilon$ by Lemma 2.1(b).
  - (17), Remark 7.4(c) and $64+8\sqrt2=75.31\le76$.
  - $(16+4\sqrt2\alpha)(64+8\sqrt2\alpha)\le(40+8.5\alpha)^2$: the difference is $576+136.94\alpha+8.25\alpha^2$.
  - (18) with $a=r_1$ holds a.e., then extends by continuity.
  - Division by $2\pi$: $33.82\le34$; unconditional form $8.28+2.570\gamma^{1/2}$.
- **Lemma 7.11.**
  - $\frac\gamma4d(d+2e)\le\frac{\gamma e^2}2+\frac{3\gamma d^2}8$ via $2ed\le2e^2+d^2/2$.
  - $c(t_0)=\gamma/8$ and $B_a(t_0)=(2^{3/2}/\sqrt\pi)e^{-1/4+1/(2\gamma)}e^{K^2/2}\gamma$, which is $1.2490157\,e^{K^2/2}\gamma<1.25\,e^{K^2/2}\gamma$ at $\gamma=100$.
  - (c): $d\ge1-r_1-0.1=0.1929$ and $t_0\le0.005\le d^2/6$. $\tau_a\le\tau$ by path continuity.
- **Proposition 7.12.**
  - $\sqrt2\cdot1.875/0.495=5.357\le5.4$, $5\sqrt{19}=21.79\le21.8$, $2\cdot1.875/0.245=15.31\le15.4$, $15.4\cdot0.461/\sqrt{1.88}=5.178\le5.2$, and $2.75+27\le30$.
  - Case $r_0\le1$: $\le(0.447+7.86)e^{K^2/2}\gamma^{1/4}$.
- **Theorem 7.13.** Case analysis checked:
  - $r_0=r$;
  - $r_0>r$, via (18) with $a=r$, Remark 7.4(c) on $[r_1,a_K]$ and Proposition 7.12 with $a=r$;
  - $r_0<r$, via (17) and Remark 7.10(a) or the previous case.

  Further, $4\sqrt2\cdot30=169.71\le170$, $16/2\pi=2.55\le3$ and $170/2\pi=27.06\le28$. For $K=2$: $342.167\le342.2$ and $1562.748\le1562.8$.
- **Corollary H.**
  - $K\gamma^{-1/2}\le0.1$.
  - Layer area $\pi(4r_1\gamma^{-1/2}+4\gamma^{-1})\le8.886\gamma^{-1/2}$.
  - Layer mass $0.098241\le0.0983$ at $4\cdot10^{20}$, decreasing in $\gamma$.
  - Strip area $2\pi r_1\cdot7\sqrt{12}=107.735\le107.8$.
  - $\mu'\ge1.7068\cdot10^{10}$, $e^{-0.8532}=0.42605$, $0.4261+0.066563+\dots=0.49266\le0.4927$, $(1-0.34723)(1-0.4927)=0.33115$, $0.232/107.8=2.152\cdot10^{-3}$.
  - Lower semicontinuity and continuity in $B_{r_1}$ are used correctly; the data are radial.
- **Corollary 7.15.** $320\cdot100^{-1/4}+34=135.193\le135.2$ and $\log\frac\pi2+2\log135.2=10.26509\le10.3$. The result is conditional on Remark 5.2, as labelled; the data are nonnegative.
- **Proposition 10.3.**
  - Markov property, the flux identity (integration of the backward equation), the $\mathrm{BESQ}^0$ comparison and reflection give $\Phi'(h)\le2\mu+(\pi h)^{-1/2}$.
  - Constants: $2(2\sqrt{\gamma/8}+\pi^{-1/2})/\sqrt\gamma=1.52705\le1.53$ and $2(1+\sqrt{2/\pi}/\sqrt\gamma)=2.159577\le2.16$ at $\gamma=100$ (tight; decreasing).
  - The series bound for $I_\mu$ and Stirling give $(2\sqrt{2\pi\mu})^{-1}$ on $x\le2(\mu+1)$.
  - $C_F=\max\{0.3052,0.42552\}\le0.43$.
- **Lemma 10.4.**
  - $|H'|$ increases on $[r_1,1]$, and $h_*\ge\kappa(a'-r_1)=0.42678\gamma(a-r_1)$.
  - $1/(0.4267r_1)=3.3143\le3.32$; $|H'((1+r_1)/2)|=0.13388\gamma$.
  - $\min\{0.1338,1/(4a)\}\max\{0.8535,a/2\}\ge0.1142$ in all three ranges of $a$, and $1/0.114=8.77\le9$.

## 2. Constants by interval arithmetic

- `code_audit2_v2/constants_interval.py` encloses each quantity in an mpmath interval at 40 digits and passes a check only if the whole enclosure satisfies the stated inequality. Exact equalities are checked in exact form.
- **105 checks, 0 failures** (`constants_interval_out.txt`). Values for the constants named in the brief:

| constant | exact value | used as |
|---|---|---|
| $1562.8$ ($34+28e^4$) | $1562.7482$ | $\le1562.8$ |
| $342.2$ ($320+3e^2$) | $342.1672$ | $\le342.2$ |
| $1.25$ (Lemma 7.11) | $1.2490157$ at $\gamma=100$ | $<1.25$ |
| $18.976$ ($\delta_0\gamma^{3/2}$, $\gamma=100$) | $18.975469$ | upper bound; see O2 |
| $10.3$ | $10.265093$ | $\le10.3$ |
| $C_F$ | $\max\{1.53C_2,2.16C_2'\}=0.42552$ with $C_2'=0.197$ | $\le0.43$ |
| $16+4\sqrt2$ | exact from $8/r_1^2$ and $4/r_1$ | — |
| $320+34\gamma^{1/4}$ | $\max\{320,\,12.10,\,6.37+33.82\gamma^{1/4}\}$ | $\le320+34\gamma^{1/4}$ |
| $0.0983$ (layer mass) | $0.0982406$ | $\le0.0983$ |
| $107.8$ | $107.735$ | $\le107.8$ |
| $2.16$ (Prop. 10.3) | $2.159577$ | $\le2.16$ |

## 3. Remark 7.4(b)

See R2. The small-$u$ asymptotic was unproved and its stated hypothesis ("continuous coefficients") was loose. The replacement gives a complete proof of the lower bound that the remark actually needs, a one-line proof of the large-$u$ limit, and labels the sharp constant $(r_1\sqrt{4\pi})^{-1}$ as standard and unused. Remark 7.4(d) gives $0.40$ for $\sqrt u\,e^{H(0)}q_u(r_1,r_1)$; this matches $(r_1\sqrt{4\pi})^{-1}=0.39894$.

## 4. Bibliography (new entries)

| entry | verified against | status |
|---|---|---|
| [BCK] | CPAM 58 (2005), no. 12, 1642–1677; the text (§3.1 "On-diagonal upper heat kernel estimate") | correct |
| [Ku] | Publ. RIMS 40 (2004), no. 3, 793–818; the text (§4.1, Prop. 4.1, the $\psi(t)=\|f_t\|^2$ argument) | correct |
| [FOT] | publisher's record: 2nd rev. and ext. ed., de Gruyter Stud. Math. 19, Berlin/New York, 2011 (hardcover Dec 2010) | correct under the no-publisher rule; does not support (D2), see R3 |
| [IM] | MR0199891: Grundlehren 125, Academic Press / Springer, 1965; §4.11 (pp. 149–161) has the jointly continuous symmetric density $p\ge0$ | correct under the no-publisher rule; supports (D1); see O5 and O8 |
| [Fu] (new, R3) | J. Math. Soc. Japan 66 (2014), no. 1, 289–316, DOI 10.2969/jmsj/06610289; Theorem 2.4 | replacement entry given in R3 |

The [BKRS] entry names a society (AMS) as publisher; it is unchanged from the FINAL version 1.

## 5. Scope of the statements

- **Theorems and corollaries.** Theorem F is for all $\gamma>0$. Theorem G and Theorem 7.13 are for $\gamma\ge100$ and $t\ge1$. Corollary H is for radial data, $\gamma\ge4\cdot10^{20}$ and $1\le T\le10^{-4}\gamma^{1/2}$. Corollary 7.15 is for nonnegative radial data, granting Remark 5.2. These hypotheses are stated exactly and match the proofs.
- **Restated forms.** The display after Corollary H restricts to $\gamma\ge4\cdot10^{20}$, and the $t\ge1$ restriction is kept everywhere. The radial restriction of the lower bound is explicit in Corollary H, in the display and in the abstract. The only scope defect is the abstract (R1).
- **Audit-only markers.** Every statement marked (†) is audit-only in `AUDIT.md`. Theorems F and G and Corollary H are unmarked and were verified by both checks.
- **Section 1.8** matches `AUDIT.md`:
  - "three arithmetic slips" are M1, M2 and M4;
  - nonnegative data is M7;
  - Conjecture 10.2 is M6;
  - the blind's constants are as in `blind_reconstruction_B.md`: $\max\{320,5.1+7.0\gamma^{1/4}\}$, $5.2\gamma^{1/4}$ by layer cake, and $\gamma\ge10^8$ with $4.9\cdot10^{-3}$.
- **Hostile audit findings.** All nine (M1–M9 of `audit_hostile_B.md`) are incorporated in the paper:
  - 0.307;
  - 0.606, 0.94, 1.88 and 22.2;
  - the $\gamma\le8$ limit and $j_{1,1}=j'_{0,1}$;
  - 3.32 and 0.1338;
  - $1.7\cdot10^{10}$;
  - the two missing bounds named;
  - nonnegative data;
  - sharpness attributed to Corollary H;
  - $0.471\gamma$ from the independent solver.
- **Numbering.** The constructor's Theorems K, P and P′, Corollary LB and Lemmas H, E and W are the paper's Theorem F, Theorem G, Theorem 7.13, Corollary H, Lemma 7.6, Lemma 7.7 and Lemma 7.8. The statements match, with the hostile fixes applied.

## 6. Scripts

All scripts added in version 2 were rerun in a scratch copy (`/tmp/a2v2code`) with the commands in `code/README.txt`. The outputs are **byte-identical** to the stored ones:
- `radial_kernel/`: `rim_kernel_output`, `besq_density_sup_out`, `transit_green_out`, `lemmaF_out`, and `lemmaF_out_1e4_b` (the de Hoog run at $\gamma=10^4$, about 8 min);
- `radial_kernel_indep/`: `constants_check_out`, `kernel_check_out`, `hitting_check_out`, `prop_a_check_out`, `e2e_check_out`;
- `model/out_model_check`.

`solver_I/` and `solver_II/` are unchanged since version 1 (`git diff fdbdb59f e49f59f6`). Every number quoted in the paper from these outputs matches:
- Remark 7.4(d): $0.241$, gap $29.26$;
- Remark 7.10(c): $0.595/0.604$, $0.598/0.884$, $511.2/660.0$, $0.549/0.451/0.452/0.471$;
- Section 10.2: $0.048$–$0.141$, then $0.19014/0.19799/0.19846/0.19946$ (see R4), $0.1962$, $1.32$–$1.55$ and $4.0$–$4.5$.

## 7. Author line, acknowledgment, build

- **Author and metadata.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 39).
  - `pdfauthor={Curated by Paata Ivanisvili}` (line 6); `pdfinfo` reports "Author: Curated by Paata Ivanisvili".
  - pdfcreator and pdfproducer are empty.
- **Acknowledgment** (line 1058), exactly: "This work was done with Grok Bot and Cursor agents."
- **Company names.** None, apart from the mandated acknowledgment. The bibliography names no commercial publisher.
- **Clean build** in a scratch copy:
  - 24 pp.;
  - no errors, undefined references or overfull boxes;
  - the text of the stored `main.pdf` is identical to the scratch build;
  - the copy with R1–R4 applied also builds cleanly at 24 pp.
- `main.tex` was not edited, and no git writes were made.

---

## Confirmation round (version 2, revision 1)

- **Date:** 2026-12-09.
- **Checked:**
  - source commit ca574f5f, `main.tex` md5 `2b14d8f966ed2d885bb6d92e447ba8b8`, identical to `git show ca574f5f:…`;
  - `main.pdf` md5 `0d3546f92c4082dc09624b781b27787c`, 24 pp.
- I read `REVISIONS.md` but not the other auditor's report.

### Verdict: **PASS**

### My required fixes

- I applied `code_audit2_v2/apply_fixes.py` to the version 2 source (e49f59f6) and diffed the result against revision 1.
- **R1** (abstract), **R2** (Remark 7.4(b)), **R3a** ((D2) cited to [Fu, Theorem 2.4]) and **R3b** (the [Fu] entry) are byte-identical to the texts in my report.
- **R4** is superseded by the five-digit version: $0.19014$, $0.19799$, $0.19846$ and $0.19946$, below $(2\sqrt{2\pi})^{-1}=0.199471$.
  - The four values match `code/radial_kernel/besq_density_sup_out.txt`, which I reran earlier with byte-identical output.
  - $(2\sqrt{2\pi})^{-1}=0.1994711$.
  - The comparison is now true as printed.
- All four are resolved.

### The other changes

`git diff e49f59f6 ca574f5f -- paper/chemotaxis-bound/main.tex` changes exactly seven places: the abstract, §1.8, the (D2) sentence, Remark 7.4(b), Lemma 7.8, the Section 10.2 paragraph, and the new [Fu] entry. Nothing else in the text changed. The fixes not mine:

- **§1.8.**
  - "every step and constant *of the proofs it was given*" is a correct narrowing.
  - The new sentence lists details "neither check saw … in this form":
    - the measure form of Lemma 7.6(b);
    - the a.e. form of (18) and its use in Theorems G and 7.13;
    - the constant $10.3$ in Corollary 7.15;
    - the formula for $C_F$ in Proposition 10.3;
    - the scaling for $a>1$ in Remark 10.6.
  - This agrees with `constructor_B.md`, which has "$+C$" for the delay and only "$C_F\le0.43$".
  - All labels resolve.
  - Each of the first four details was re-derived in §1 of this report.
  - The scaling in the conditional sketch is also sound: $\tilde Y_t=Y_{a^2t}/a^2$ maps hitting $a^2/2$ to hitting $\frac12$, and $f\le C_F\gamma^{1/2}/s$ is invariant under $s\mapsto a^2s$.
- **Lemma 7.8.** $\delta_0\gamma^{3/2}$ at $\gamma=100$ is $18.975469$, so "$18.975$" is the correct rounding. The proofs use only $\delta_0\le19\gamma^{-3/2}$, which is unaffected.
- **After Proposition 10.3, the factor-2 correction.**
  - Verified. The proof's case $s\ge2/\mu$ with $h=1/\mu$ uses $s-h\ge s/2$ and gives $sf(s)\le2C_2(2\sqrt\mu+\pi^{-1/2})$.
  - Since $2\sqrt\mu=\gamma^{1/2}/\sqrt2$, its leading term is $\sqrt2\,C_2\gamma^{1/2}=2\cdot(C_2/\sqrt2)\gamma^{1/2}$. Numerically, the ratio to $(C_2/\sqrt2)\gamma^{1/2}$ is $2.160$, $2.016$ and $2.0002$ at $\gamma=10^2$, $10^4$ and $10^8$. So the old sentence was off by a factor 2.
  - For general $0<h<s$ the same steps give $sf(s)\le\frac s{s-h}C_2\mu^{-1/2}(2\mu+(\pi h)^{-1/2})$.
  - With $h=o(s)$ and $\mu h\to\infty$ (for example $h=\sqrt{s/\mu}$, possible as $\mu s\to\infty$), this is $(1+o(1))\,2C_2\sqrt\mu+o(1)=(C_2/\sqrt2+o(1))\gamma^{1/2}$, using $\gamma^{1/2}\ge10$.
  - Numerically, at $\mu s=10^{12}$ it is $0.14106$, $0.141049$ and $0.141048$ times $\gamma^{1/2}$, against $C_2/\sqrt2=0.1410474$.
  - The new sentence is correct.

### Build

- The scratch build (`/tmp/a2v2r1/build`, three pdflatex passes) has:
  - no errors or warnings, and no undefined references or over/underfull boxes;
  - 24 pp.;
  - text identical (`pdftotext -layout`) to the stored `main.pdf`.
- `pdfauthor` and `\author` are "Curated by Paata Ivanisvili", and pdfcreator and pdfproducer are empty.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents.", and no company names appear.
- No git writes were made.
