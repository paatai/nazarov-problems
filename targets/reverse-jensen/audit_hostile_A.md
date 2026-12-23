Curated by Paata Ivanisvili

# Hostile audit A of `targets/reverse-jensen/constructor_A.md` (problem N174)

Monday 21 December 2026, started 16:17 PT. First version with a verdict table saved 16:29 PT, this version 16:37 PT.
Audited file: `constructor_A.md`, md5 `63b746a5ef9836388625b5710d4a3920` (checked again at 16:32 PT: unchanged).
Source: M. Frazier, F. Nazarov, I. Verbitsky (**FNV**), J. London Math. Soc. (2) 90 (2014), 903–918, arXiv:1403.3945v1; TeX source opened and read completely, numbering compared with the published text.
The files of the blind reconstruction were not opened.

## 0. Result

**No error was found in any proof.** I tried to break each step by hand and with independent programs. The fixes below concern the class of processes, one reference, the wording of "conditioned to hit $y$", credits, and the text for the sheet. All are minor and are given with exact replacement text in Section 7.

| Statement | Verdict | Novelty |
|---|---|---|
| Lemma 1 (supersolution ⇒ supermartingale) | VALID | known in substance |
| Lemma 2 (tail integral) | VALID (atoms are covered) | elementary |
| Lemma 3 (metrization, no symmetry) | VALID | KNOWN (Frink; Heinonen Prop. 14.5; FNV Lemma 2.4) |
| Theorem A (Khas'minskii's lemma with a scale) | VALID WITH FIXES (F1) | PARTLY KNOWN: for a monotone scale and a constant local gauge see Bogdan–Hansen–Jakubowski 2013, Theorem 3.2. New: motion against the scale, variable gauge $\psi$ |
| Theorem B (one-sided, non-symmetric) | VALID | NEW AS A STATEMENT, as far as we can tell; FNV's argument can be adapted to give it (Section 6) |
| Theorem C, contains (1.10) | VALID WITH FIXES (F1, F2) | the inequality is KNOWN (FNV); the supermartingale proof is NEW AS FAR AS WE CAN TELL |
| Corollary E1 (exit from an open set) | VALID | new as a statement, as far as we can tell |
| Corollary E2 (non-symmetric) | VALID | as Theorem B |
| Corollary E3, E5 | VALID | immediate from FNV's theorem |
| Corollary E4 | VALID | PARTLY KNOWN, as Theorem A |
| Proposition D | VALID (also verified exactly) | NEW AS FAR AS WE CAN TELL, elementary |
| Remark 6.2 (kernel form, all $0<\alpha<n$) | VALID | short new proof of a known bound |

**N174:** answered YES in the natural sense of the question (a proof of the type of Khas'minskii's lemma, by a supermartingale of the conditioned process, under exactly the hypotheses of the source). Whether this counts as "probabilistic" is a matter of definition; the sheet must say so. A pathwise proof is not given. See Section 5.

## 1. Theorem A, step by step

**(2.1).** Case (a): Fubini and the simple Markov property at fixed $t$; $q(Z_t)$ is $\mathcal F_t$-measurable because the filtration is completed and $q$ is universally measurable. Case (b): $\tau_u<\zeta\iff u<A_\zeta$, the image of Lebesgue measure on $(0,A_\zeta)$ under $u\mapsto\tau_u$ is $dA$ (continuity of $A$), $H_{\tau_u}$ is $\mathcal F_{\tau_u}$-measurable ($H$ is progressive). Correct.

**Lemma 1.** (2.2) is the product rule for $e^{A}(1+\Gamma)$ with $d\Gamma=-\Psi(Z)\,dA$; all terms are finite because $A_\zeta\le\Gamma_0<\infty$ a.s. The subtraction in the expectation is allowed: the second integral has mean $\le e^nE_w\Gamma_0<\infty$. $\tau=t\wedge\inf\{s:A_s\ge n\}$ has $A_\tau\le n$ by continuity, and Fatou's lemma is applied to nonnegative variables. The passage from
$E_w[e^{A_t}(1+\Gamma_t)]$ to $E_w[M_t]$ is the Markov property on $\{t<\zeta\}$; on $\{t\ge\zeta\}$ both are $e^{A_\zeta}$. The conditional inequality uses $E_v[M_t]\le\Phi(v)$ for **all** $v$, also where $\Phi(v)=\infty$. Correct. Nothing is needed about a limit of $\Phi(Z_t)$ at $\zeta$: the value at $\zeta$ is put in by hand, and $\Phi\ge1$ makes the jump harmless.

**(3.1), first weak point.** Let $w\in E_0$, $\psi(w)<\infty$, $s\ge\xi(w)$, $\Pi(s)<\infty$. I re-derived both parts.
* $\xi(z)\le s+\delta$: the value $s+\delta$ is admissible in the infimum for $\Psi(z)$. The factor is $e^{\lambda(s+\delta-\xi(z))}=e^{\lambda(s-\xi(w))}\cdot e^{\lambda\delta}e^{-\lambda(\xi(z)-\xi(w))}$, so (H2) applies exactly and gives $e^{\lambda(s-\xi(w))+\Pi(s+\delta)}(\psi(w)-1)$. It does not matter if $\Pi(\xi(z))=\infty$ for such $z$ (motion far back).
* $\xi(z)>s+\delta\ (\ge\xi(w)+\delta)$: the value $\xi(z)$ is admissible, and (H1) allows to replace $U(w,dz)$ by $\pi(dz)$. Then Lemma 2 for the finite image measure $\nu$, with $\nu((t,\infty))=\Pi(t)$ for $t\ge s$.
* Sum: $e^{\Pi(s+\delta)}+e^{\lambda(s-\xi(w))+\Pi(s+\delta)}(\psi(w)-1)\le\psi(w)e^{\lambda(s-\xi(w))+\Pi(s+\delta)}$, because $e^{\lambda(s-\xi(w))}\ge1$.
* *Atoms.* The tail in $\Psi$ and in Lemma 2 is open, so a level set of positive $\nu$-mass is counted once; in Lemma 2 the sets "$t_j<t_i$ for all $i\ne j$" are disjoint, and ties only make the inequality strict. A test with many ties and with $\delta=0$ (Section 8) gave no violation beyond rounding.
* The infimum is really needed: with $\psi(w)e^{\Pi(\xi(w))}$ alone the small steps **back** over a level of large mass are not controlled by the discount.

**The start at $x$, second weak point.** $\Psi(x)=\infty$ is only a convention on $E\setminus E_0$. $\Phi(x)=1+\int\Psi\,U(x,dz)$ sees only $E_0$, since $U(x,E\setminus E_0)=0$; with (H0), $\Psi\le\psi e^{\Pi(\xi)}$ and Lemma 2 ($s=-\infty$) one gets $\Phi(x)\le e^{\Pi(-\infty)}$. Lemma 1 needs only $\Phi\le\Psi$ on $E$ and $\Phi(x)<\infty$. The path may even return to $E\setminus E_0$; it collects no mass there,
and $P_x(\Phi(Z_t)=\infty,t<\zeta)=0$ because $E_x[M_t]\le\Phi(x)$. For $M_0=\Phi(x)$ one needs $P_x(Z_0=x)=1$ (normality), which (S) does not say: fix F1.

## 2. Theorem B and the metrization lemma

*Lemma 3.* The induction is correct: $p$ is the largest index with $\sum_{i<p}\le R/2$; both remaining chains have fewer than $n$ steps, so by induction each distance is $\le K^2(R/2)^\beta=R^\beta$, because $2^\beta=K^2$; two applications of the inequality with max give $K^2R^\beta$. The cases $p=0$, $p=n-1$, $R=0$ are fine. Symmetry is not used. The exponent $\beta=2\log_2K$ and the constant $K^2$ agree with FNV Lemma 2.4 ($K=2\kappa$ there).
Tested on 4000 random non-symmetric matrices: no violation.

*Measurability, third weak point.* $\{D(x,\cdot)<t\}$ is a countable union of projections of Borel sets of a Lusin space, hence analytic, hence universally measurable. $U$ maps universally measurable functions to such functions: $U(w,\cdot)\ll\mu$ with $\mu$ $\sigma$-finite, so a universally measurable function may be replaced by a Borel function that is equal to it $\mu$-a.e., **for all $w$ at once**. In Theorem C the kernel of $U^h$ is even Borel. Correct.

*Proof of B.* $\mu\{d(x,\cdot)=0\}=0$ if the right side is finite, hence $U(w,\{d(x,\cdot)=0\})=0$ for every $w$ (an integral over a $\mu$-null set, whatever $1/d(w,\cdot)$ is there). (H2) with equality from $\phi=f+\gamma U\phi$, $e^{\lambda\delta}=\gamma$. (H1): $D(x,z)\le D(x,w)+D(w,z)$ is the right direction for non-symmetric $d$, and only the upper bound for $U(w,\cdot)$ is used. (4.1): $D^{-\beta}\le K^2/d$. The constant is as stated.

## 3. Theorem C and the source

**The Doob transform.** For a Borel right process $X$ and a Borel excessive $h$, $P^h_t(w,dz)=h(w)^{-1}P_t(w,dz)h(z)$ is the semigroup of a Borel right process on $E_h=\{0<h<\infty\}$: R. K. Getoor, J. Glover, *Riesz decompositions in Markov process theory*, Trans. Amer. Math. Soc. 285 (1984), 107–132, Section 5 (opened). The two papers that the report cites (Chen 2002, Section 3.1; Chen–Song 2002, Section 2; both opened) state this under strong duality and refer to Getoor–Glover. The report's phrase
"right-continuous strong Markov process" does not contain "Borel resolvent" and "no branch points": fix F1. Only the simple Markov property of $P^h$ is used, since $A=\int q$ is of type (a). $P^h_w(\zeta>0)=1$, because $P_th(w)\uparrow h(w)$. The lifetime may be infinite (it can be for Martin kernels); this is allowed. $\mathfrak m\{h=\infty\}=0$ is proved correctly (needs $G>0$).

**$G(x,x)=\infty$.** Then $d_h(x,x)=0$, so $x\notin E_0$, and Section 1 applies. If $G(x,x)<\infty$, then $x\in E_0$, and nothing is special.

**Ptolemy.** (5.1) is FNV Lemma 2.2; I checked the four cases again. $d_h(u,w)=m(y)^2\varrho(u,w)/(\varrho(u,y)\varrho(w,y))$ is correct, and so is the passage to limits $h=\lim c_jG(\cdot,y_j)$ (the inequality is used for three fixed points, where the $h_j$ are finite for large $j$). $U^h=J^{-1}TJ$ is correct because $\omega(E\setminus E_h)=0$.

**Does Theorem C contain (1.10) under exactly the hypotheses of the source?** FNV Theorem 1.2 assumes: $\Omega\subseteq\mathbb R^n$ open and connected, $n\ge2$; the Green kernel $G$ of $(-\Delta)^{\alpha/2}$ on $\Omega$ is quasi-metrically modifiable; $0\le q\in L^1_{loc}$; $\|T\|_{L^2(\omega)}<1$.
* $\alpha=2$: **yes, exactly.** $E=\Omega$, $X$ = Brownian motion with generator $\Delta$ killed on leaving $\Omega$ (FNV's "properly rescaled time"), $\mathfrak m$ = Lebesgue measure; $G=\int_0^\infty p_\Omega(t,\cdot,\cdot)dt$ is Borel, symmetric, positive, and $G(\cdot,y)$ is excessive for every $y$. Points are polar, so the $h$-process with $h=G(\cdot,y)$ is Brownian motion conditioned to hit $y$ before leaving $\Omega$, and $\zeta$ is the hitting time of $y$, as in the source.
  $q$ may be changed on a Lebesgue null set, so finiteness of $q$ is no restriction. The constant depends on $\kappa$ and $\|T\|$ only, as the source requires. The case $x=y$ is empty ($G(x,x)=\infty$). If $E_{x,y}[A_\zeta]=\infty$ there is nothing to prove.
* $0<\alpha<2$: **yes**, for the isotropic $\alpha$-stable process killed on leaving $\Omega$; the same remarks apply. (The source displays (1.9)–(1.10) for $\alpha=2$ and says that similar formulas hold for $0<\alpha<2$.)
* $\alpha>2$: the source claims (1.8) also there ($\mathbb R^n$, balls, half-spaces) and says that "there seems to be no probabilistic interpretation". This is right: for $2<\alpha<n$ the kernel $|x|^{\alpha-n}$ is strictly superharmonic, so the potential of a thin spherical shell is larger at the centre than on the shell; the maximum principle fails, and there is no Markov process with this Green function. So (1.10) has no meaning there. Remark 6.2 gives (1.8) as an inequality
  for kernels; the iteration $\Psi\ge1+U\Psi\ge\dots\ge\sum_{k\le n}U^k1$ is correct. This part is analytic, and the report says so.

## 4. Corollaries and Proposition D

**E1, fourth weak point.** The combination is legitimate. The quasi-metric enters only in (H1) and needs only an **upper** bound for the kernel of the killed process, $U_V(w,B)\le\int_{B\cap V}\mu(dz)/d_h(w,z)$; the norm enters only in (4.1), for the operator $U_V$ itself on $L^2(V,\mu)$, and $U_V=h^{-1}T_Vh$ because $\{t<\tau_V\}\in\mathcal F_t$. The price is on the right side: $\int_V\mu(dz)/d_h(x,z)$ is the mean of **all** mass collected in $V$ up to $\zeta$, also after the first exit. The report's statement
has this; its text for the sheet does not (F6). Test: 3000 random chains, 1103 of them with $\|T\|>1$, no violation.

**E2.** $d/d^0\in[a^{-3},a^3]$, so the constant $4\kappa^2a^6$ is right; the conjugation $S_\gamma(U^h)=J^{-1}S_\gamma(T)J$ does not need symmetry. **E3.** $T$ for $\vartheta q/\|T\|$ on $L^2(\vartheta\omega/\|T\|)$ has norm $\vartheta$. **E4.** (H2) with equality for the constant. **E5.** Correct, since $X_t\in E_h$.

**Proposition D.** All formulas were verified **exactly** in rational arithmetic (`code_audit_A/exact_prop_D.py`; $L=1,2,3,6,12,24,30,36,45$): $G(\cdot,y)\equiv1/\Lambda$, $G=G^0+\Lambda^{-1}$, the resolvent formula for $G^0$, $G^0(x,v_j)=G^0(v_0,v_j)/(L+1)$; $b$ with $\|T\|=\rho$ was located up to $2^{-40}$ by an exact test of positive definiteness of $\rho\,\mathrm{diag}(1/\omega_i)-G$, and $b\in[\rho/7,2\rho]$. The gauge was computed by solving the linear system exactly.
With 60 digits for large $L$ (`prop_D_large_L.py`):

| $\rho$ | $L$ | $E_{x,y}[A_\zeta]$ | $E_{x,y}[e^{A_\zeta}]$ |
|---|---|---|---|
| 0.2 | 300 / 1000 | 0.0173 / 0.0172 | 90.3 / $2.9\cdot10^{12}$ |
| 0.5 | 100 / 300 | 0.0443 / 0.0433 | 127 / $2.3\cdot10^{10}$ |
| 0.9 | 36 / 100 | 0.0866 / 0.0797 | 109.1 / $9.1\cdot10^{7}$ |

So the mean stays bounded and the gauge explodes for every $\rho$, as claimed. Here $y$ is not polar, and the Doob transform with $h=G(\cdot,y)$ (constant) runs until the **last** visit to $y$. This does not matter: if the chain is stopped when it first hits $y$, then the mean is $\le b$, $\|T\|$ is $<5.9b$ and $\ge b/2$, and estimate (3) uses only $A_{T_y}$; so the same example works (F2).

## 5. The question of the source: solved or partly solved?

The source, after (1.9): "This probabilistic approach yields the lower bound (1.7) with $c=1$, by applying Jensen's inequality in (1.9). On the other hand, the upper estimate (1.8), which can be rewritten as [(1.10)] seems to be new. **It would be interesting to see if it has a probabilistic proof.**" Nothing else is said about what is wanted.

*Is the proof only FNV's estimate of the iterated kernels in other words?* No. FNV bound each $K_j$ pointwise: a chain of points is split at the places where the future minimum of $D(x,\cdot)/D(y,\cdot)$ jumps, and one sums over all subsets and all $j$. Here no iterate is bounded, there are no chains, and there is no summation. The decisive step is a one-step inequality, $1+U\Psi\le\Psi$, for a function of the present position; it is not circular, since $\Psi$ is defined without the gauge and nothing is assumed about the gauge.
*What is common with FNV:* the function $f$, the operator $\sum\gamma^kU^k$ (FNV's $S$) with the same use of Cauchy–Schwarz ($\int\psi\,d\pi=c\langle f,Sf\rangle$ is FNV's $\|fSf\|_{L^1}$), the scale, and the bound for the kernel in a big step (their inverse Ptolemy inequality; here, after the $h$-transform, the triangle inequality). So the geometric and spectral input is FNV's; the mechanism that turns it into an exponential is new.

*Is it probabilistic?* For: it is a statement about the conditioned process and its additive functional; each ingredient has a meaning for paths (discounted gauge, first-step analysis, comparison of occupation from different starting points, supermartingale with initial value $\le e^{C E A_\zeta}$ and final value $e^{A_\zeta}$); Khas'minskii's lemma and the gauge theorems are proved by the same means (Markov property, first-step analysis, supersolutions), and those proofs are called probabilistic. It also gives a supermartingale and conditional statements (E1, E5), not only the final inequality.
Against: the process enters only through Lemma 1. By Remark 6.2 the same computation, read for kernels, is a purely analytic proof by a supersolution. In contrast to Jensen's inequality for the lower bound (which gives $c=1$ and needs no geometry), probability gives nothing here that the kernel form would not give. There is no path decomposition.

**My judgement: SOLVED, with the sense of "probabilistic" stated.** The inequality is proved completely, under all hypotheses of the source and for all $\alpha\le2$, by a method that a probabilist would recognize as Khas'minskii's. "Partly solved" would be right only for a stricter question (a pathwise proof, for example by last exits from $\{\xi\le k\}$), which the source does not ask. The status line should be "answer YES, in the sense of a supermartingale argument", never a bare "solved".

## 6. Novelty: searches and credits

*Citing works.* OpenAlex was not available today (daily quota). Another citation index (Semantic Scholar) lists 34 entries for FNV, about 26 different works. Three from 2026 are not mentioned in the report; I opened their TeX sources: arXiv:2610.32821 (loop-erased random walks; uses FNV Corollary 3.3 as a black box in its Lemma on the "chordal gauge"), arXiv:2611.22870 (uses Green function estimates of Frazier–Verbitsky based on FNV), arXiv:2605.07283 (quotes FNV for examples of kernels). No probabilistic proof there, nor in
arXiv:1509.09005, 1511.03188, 1802.07173, 2011.04083 (TeX sources searched for probabilistic remarks). M. Frazier's survey in La Matematica 3 (2024), 1565–1587 is expository according to its abstract; its full text is not freely available and was not read. arXiv listing for "conditional gauge": nothing relevant after FNV. Web searches (probabilistic proof, reverse Jensen, supermartingale, Khas'minskii with unbounded mean, Portenko, John–Nirenberg for processes): nothing.

*Closest earlier results; the report does not mention them.*
* **K. Bogdan, W. Hansen, T. Jakubowski**, *Localization and Schrödinger perturbations of kernels*, Potential Anal. 39 (2013), 13–28, Theorem 3.2 (opened): $A_1\subset\dots\subset A_k$ absorbing for $K$, $S_j=A_j\setminus A_{j-1}$, $K1_{S_j}f\le\eta f$ on $S_j$ with $\eta<1$, $K1_{S_j}f\le\beta f$ on $A_k$. Then $\sum_mK^mf\le\frac1{1-\eta}\bigl(1+\frac\beta{1-\eta}\bigr)^{j-1}f$ on $S_j$. They present it as a strengthening of Khas'minskii's lemma. This is the shape of Theorem A/E4 (constant local gauge $\frac1{1-\eta}$, times an exponential of local gauge × mass still to come)
  for a scale along which the motion is **monotone**. Theorem A goes beyond it: motion against the scale is allowed (discount and infimum), and the local gauge may vary and be unbounded; both are essential for (1.10). (For a constant $\psi$ the proof of Theorem A needs (H1) only for the sets $\{a<\xi\le t\}$, because $e^{\Pi(\xi)}$ is then integrated as a decreasing function of $\xi$. In this form E4, with $\xi=-j$ on $S_j$, $\delta=0$, $\pi(S_i)=\beta$ and $\lambda\to\infty$, contains their theorem with $\exp\frac{(j-1)\beta}{1-\eta}$ in place of the product.)
* **K. Bogdan, T. Jakubowski, S. Sydor**, *Estimates of perturbation series for kernels*, J. Evol. Equ. 12 (2012), 973–984, arXiv:1201.4538, Theorem 1 (opened): $KqK\le[\eta+Q(s,t)]K$ on space-time, $Q$ superadditive, gives $\widetilde K\le K(1-\eta)^{-1-Q/\eta}$; earlier versions: Bogdan–Hansen–Jakubowski, Studia Math. 189 (2008), 235–254; Jakubowski, Potential Anal. 31 (2009), 45–55. Again time is the scale.
* **M. Cranston, T. R. McConnell**, *The lifetime of conditioned Brownian motion*, Z. Wahrsch. Verw. Gebiete 65 (1983), 1–11: decomposition of the $h$-process by the level sets $\{h=2^m\}$, for the mean lifetime. An early use of scales along the conditioned path.
* W. Hansen, Math. Ann. 334 (2006), 643–678, and the conditional gauge theorems (Zhao; Cranston–Fabes–Zhao; Chen; Chen–Song): comparability of Green functions, constants depending on $q$; no exponential of the mean. Stummer–Sturm: conditions uniform in the starting point. These are different.

*Theorem B and FNV's method.* The one-sided form is not stated in FNV, but their proof can be adapted. For $\int U(x,dz_1)U(z_1,dz_2)\cdots$ take $F=D(x,\cdot)$, $\Phi(m)=\min_{k\ge m}F(z_k)$, $M=\{m:\Phi(m+1)\ge\tau\Phi(m)\}$. At $m\in M$ use $U(z_m,dz_{m+1})\le\mu(dz_{m+1})/d(z_m,z_{m+1})\le c_\tau F(z_{m+1})^{-\beta}\mu(dz_{m+1})$ and leave the other factors as they are; between two jumps $F(z_{m_k+1})^{-\beta/2}\le\tau^{\beta l/2}F(z_{m_{k+1}})^{-\beta/2}$; then sum as in FNV.
Only upper bounds are used. So the sheet should not present B as something that only the new method gives.

## 7. Fixes (exact text)

**F1 (class of processes, reference).** (i) In (S): replace "is a right-continuous strong Markov process on $E$ with lifetime $\zeta\in(0,\infty]$ (usual completed right-continuous filtration)" by "is a right process on $E$ (right-continuous paths, strong Markov property, $P_w(Z_0=w)=1$ for all $w$, and a semigroup that maps universally measurable functions to universally measurable functions) with lifetime $\zeta\in(0,\infty]$ and the usual completed right-continuous filtration". (Not "Borel right process" here: the process killed at $\tau_V$ in E1 is a right process, but its resolvent need not be Borel. Only its simple Markov property is used.) (ii) In Theorem C: replace "a right-continuous strong Markov process on a Lusin space $E$" by "a Borel right process on a Lusin space $E$ (right-continuous, strong Markov, no branch points, Borel measurable resolvent)".
(iii) In Section 5, Step 1: replace "(Doob's $h$-transform; its existence as a right process on $E_h$ is standard, see Chen 2002, Section 3.1, or Chen–Song 2002, Section 2)" by "(Doob's $h$-transform; for a Borel right process and a Borel excessive function $h$ this is a Borel right process on $E_h$, see Getoor–Glover, Trans. Amer. Math. Soc. 285 (1984), 107–132, Section 5)".

**F2 (meaning of the conditioning).** In Theorem C replace "let $P_{x,y}$ be the law of $X$ started at $x$ and conditioned to hit $y$ (Doob transform with $h=G(\cdot,y)$)" by "let $P_{x,y}$ be the law of the Doob transform of $X$ with $h=G(\cdot,y)$, started at $x$. If $\{y\}$ is polar, as for Brownian motion and for stable processes in $\mathbb R^n$, $n\ge2$, this is $X$ conditioned to hit $y$, and $\zeta$ is the hitting time of $y$; if $\{y\}$ is not polar, as in Proposition D, $\zeta$ is the time of the last visit to $y$". At the end of Section 7 add: "The example also works if
the chain is stopped when it first hits $y$: then $b/2\le\|T\|<5.9b$, the mean is at most $b$, and (3) is unchanged."

**F3 (what is not done with the iterates).** In "What is done" replace "The iterated kernels are not estimated pointwise and there is no combinatorics of chains." by "No bound for an iterated kernel is proved or used, and there is no combinatorics of chains; the series $\sum_k\gamma^kU^kf$ enters only as a whole, as the discounted gauge $\psi$, and only its average is estimated, by the $L^2$ hypothesis."

**F4 (credits).** In "Not claimed" (ii) replace "new, as far as we can tell, are the proof, Theorem A, the one-sided and non-symmetric form B (with E1, E2) and Proposition D" by "new, as far as we can tell, are the proof, Theorem A for a scale that is not monotone along the path and with a variable local gauge, the one-sided and non-symmetric form B (with E1, E2; FNV's argument can be adapted to give it too) and Proposition D. For a monotone scale and a constant local gauge, results of the type of Theorem A are due to Bogdan–Hansen–Jakubowski
(Potential Anal. 39 (2013), 13–28, Theorem 3.2) and Bogdan–Jakubowski–Sydor (J. Evol. Equ. 12 (2012), 973–984); level sets of $h$ along the $h$-process were used by Cranston–McConnell (1983)". Add the three papers to Section 9, and change the verdict for Theorem A there to "PARTLY KNOWN".

**F5 (search record).** In Section 9 add: "Three citing works of 2026 (arXiv:2605.07283, 2610.32821, 2611.22870) use or quote FNV's estimates; none contains a probabilistic proof."

**F6 (text for the sheet).** Replace Section 11 by `code_audit_A/n174_text.tex`. Reasons: E1 was stated without saying which mean stands on the right; $\Phi\le\Psi$ needs the convention $\Psi(x)=\infty$; the class of processes; no word about the sense of "probabilistic" and about what remains; no credit to earlier localized versions of Khas'minskii's lemma; the example was only mentioned.

**Optional addition (proved here, two lines).** *If $1/G$ is an ultrametric (FNV Remark 2.8), then (1.8) holds with $C=(1-\|T\|)^{-1}$, and this constant is best possible.* Proof: the four cases of (5.1) with $\max$ in place of $2\kappa\max$ show that $d_h$ is an ultrametric; now Remark 4.2 of the report ($\delta=0$, $\gamma=1$, $\pi=\mu/d_h(x,\cdot)$) gives $\int\psi\,d\pi=\langle f,\sum_kU^kf\rangle\le(1-\|T\|)^{-1}E_{x,y}[A_\zeta]$. If $q$ lives on one point $z$, then $\mathcal G/G=1+\frac1{1-\|T\|}\frac{G_2}G$, and $G_2/G$ can be arbitrarily small.
(In a test on 4000 random tree kernels the ratio reached $0.9999$.) This was not among the claims given to the blind reconstruction, as far as I know; it is only a comment at the end of the text file.

## 8. Computations (folder `code_audit_A/`, evidence except where "exact" is said)

* `exact_prop_D.py` (output `.out`): Proposition D in rational arithmetic, see Section 4. **Exact.** `prop_D_large_L.py`: large $L$, 60 digits.
* `sanity_theorem_A_C.py`: 5881 random kernels with general $\xi$ (many ties), $\lambda\in[0,2]$, $\delta=0$ or $>0$, $\psi$ from (H2) with equality, the smallest $\pi$ allowed by (H1): $\max(1+U\Psi)/\Psi-1=2.9\cdot10^{-15}$. 1199 random chains conditioned to die at $y$: the generator form of the supermartingale property, $(L^h+q)\Phi+(\text{killing rate})\le0$, holds with relative error $3\cdot10^{-16}$, and $\log\Phi(x)\le C\,E_{x,y}[A_\zeta]$.
* `sanity_B_E1_E2.py`: Lemma 3 (4000 random non-symmetric matrices); Theorem B (3943 cases, 1040 with $\|U\|>1$ and spectral radius $<1$); E1 (3000 cases, 1103 with $\|T\|>1$); E2 (3000 non-symmetric chains); ultrametric kernels (4000). No violation.
* The two scripts of the report were run in a copy: same output as reported.

## 9. The text for the sheet

`code_audit_A/n174_text.tex`: blocks *status*, *previous* (two items: one new, one replaces "Most recent confirmation of openness"), *progress*, *bib* (three new entries, checked against Crossref). It uses only macros of the sheet, needs no change in the preamble, and was compiled in a copy of the sheet under /tmp (5 pages, no errors, no undefined references; the only overfull box is one that the present sheet already has). It contains a complete proof in one page. The words "passed hostile audit and blind reconstruction" presuppose a positive blind reconstruction.
Suggestion for `our_status`: "verified (…) — answer YES, in the sense of a supermartingale argument: (1.10) is proved for all 0 < α ≤ 2 under the hypotheses of the source by an explicit supermartingale of the conditioned process; a symmetric Markov chain shows that a geometric hypothesis is needed". The literature status stays "STILL OPEN" (no published answer).

Nothing is left unfinished, except that the full text of the 2024 survey and OpenAlex's list could not be opened today.
