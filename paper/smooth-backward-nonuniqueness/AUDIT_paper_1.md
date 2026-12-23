Curated by Paata Ivanisvili

# Paper audit 1 of `paper/smooth-backward-nonuniqueness` (problem N181)

Paper: "Smooth counterexamples to backward uniqueness for a degenerate evolution equation and for parabolic equations", 20 pages, 27 references.
Audited: `main.tex`, md5 4c720432e6a3a5f05c6cca2bc77a2d24, the same at the end (00:05 PT on 22 December 2026). I first read the version with md5 12bb80a739f69311b781e11e1b9d4785 completely; then I checked every difference between the two versions (19 lines, all wording or notation, all correct). The files of the other paper auditor were not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 5. **Every theorem, corollary, proposition, lemma and remark is correct as printed, and every proof is complete.** I re-derived all of them line by line, including everything that had been checked only once.

The most important minor point is credit (m1): the positive half of Theorem 1.4 is known in substance (Tanabe 1967), and the paper does not say so. The negative half, the answer to the question of Lions and Malgrange, is new as far as I can tell. All points are repaired by `code_audit1/fixes.diff`.

## 2. Parts that had been checked only once, or are new in the paper

| Part | Result | What was checked |
|---|---|---|
| Proposition 4.1 | **proof complete and correct** | $\lvert Y\rvert\le\pi+2\kappa<6$; no zeros from (W1), (W2) also for $\frac{5\pi}6\le\lvert x\rvert\le\pi$; (4.3) by Cauchy in $y$; $\lvert u\rvert\ge\frac12\lvert W(\tau,Y(x^\flat))\rvert$ on complex discs; (4.4). The constants $C_n$ in (4.4) do not depend on $m$ or $t_*$, because $q$ depends on $t$ only through $\tau=t_*-t$. In Step 3 they depend on $t_*$, as stated |
| Lemma 4.2 | **complete and correct** | (a) Fubini; (b) both cases, $i=\lceil\Gamma\rceil\le2\Gamma$ and $m_l^{1/l}$ nondecreasing. Apart from Leibniz' rule this is the only place in Section 4 where the log-convexity of $M_l/l!$ is used |
| (4.5) and Lemma 4.3 | **complete and correct** | the replacement $\min(\lambda_l,\lambda_1l^{3/2})$ keeps all hypotheses and does not enlarge the class; (i) from $L(\sigma)<\mu\Rightarrow\sigma<\frac6\kappa\omega(\mu)$; (ii) density $\ge cu^{-1/4}$; (iii) $\frac23(2^{3/2}-1)=1.219\ge1$ |
| Lemma 4.4 | **complete and correct** | critical point: the disc $\lvert w\rvert\le2^{-6}$ is mapped into itself, contraction factor $\frac12$; (4.11): $g'(\chi)\ge0.38\min(\chi,1)$, so $c'=0.19$ is safe, and the bound holds pointwise in $\alpha$, hence for every probability measure; perturbation $\le17\varpi$; (4.13): the limit has modulus in $[2.24,2.90]$ and the convergence is uniform by the common majorant $e^{-c\min(\varsigma^2,\lvert\varsigma\rvert)}$; (4.9): $4\eta$ from (4.10) and $\eta$ from the gradient bound for the harmonic function $\log\lvert\mathcal J(\xi,\cdot)\rvert$ ($\mathcal J$ is holomorphic in $z$ by (4.12), and (4.13) bounds the function); so there is no additive constant; $\arcsin\frac13<\frac\pi8$; part (b) |
| Subsection 4.5, Theorem 1.3 for all classes, "no zeros" | **complete and correct** | the choice of $\tau_1$ (new after the third reading) is possible because $r(\tau)$ is decreasing and $\Omega'(r)\ge\nu([2,r])/(2r)$; (W1) with $1+5\eta\le3$; (W2) with $\frac{4\kappa}\pi-20\eta\ge\kappa$; (W3); (W4) from (4.6) and Lemma 4.2(b) with $\Gamma=\sqrt r$ |
| Theorem 1.1 through Theorem 1.3; Lemmas 3.1, 3.2 | **complete and correct** | Faà di Bruno with $\binom{l-1}{k-1}$ terms and $m_k\le\max(1,m_1^{-1})^lm_l$; [Ho, Theorem 1.3.5] with $a_0=\frac12$; polarization; only analytic inner functions occur; $\lVert P_0\rVert\le3\kappa+\sup\lvert q\rvert$; integration by parts |
| Proposition 2.2 with $f_0\ne0$ | **complete and correct** | $\Phi$ is constant near $y_0$ and $1/y_0$; $\lVert D\mathcal G\rVert\le\lvert f_0\rvert/a_0+2r\sup\lVert\Phi'\rVert+\Lambda\sup\lVert P\rVert$; both equations; decay |
| Theorem 1.5(c), Section 7 | **complete and correct** | $\lvert f_0\rvert\le\frac c8a_0$; Lemma 7.1; (7.5); all supports; $\langle e,\psi\rangle=1$; first part of $f\otimes\psi$: $e^{-c_1\mu_k/k^2}$; second part: growth $e^{\mu_k}$ against $\varepsilon_0e^{-3\mu_{k-1}}\le\varepsilon_0e^{-2\mu_k}$, since $\varrho\le\frac32$; constants do not depend on $k_0$, $\varepsilon_0$, so the order "first $k_0$, then $\varepsilon_0$" is right; $\lVert P\rVert\le2c$; decay exponent $-\frac38+\frac\varrho8\le-\frac15$ |
| Remark 2.3(a), (b) | **correct** | (a) the change of $\Phi$ below $y_0$ is harmless because $e=0$ there; (b) $C(0)$, $C(1)$, $C'(1)$ do not depend on $\delta_0$; smoothness of the direct sum; scaling; bound $2\varepsilon_n$ |
| Remark 4.5 | **correct** | (W1)-(W4) with $R=1/\tau$, $\varrho=\theta\tau$, $c=\frac\pi{18}$ |
| Last sentence of Theorem 1.4 and the inequality after its proof | **correct** | (5.5) is the form of (1.4), its class, its coercivity, $u'\in L^2(0,T;H)$ |
| Examples after Theorem 1.5 | **correct** | including $\bigoplus2^{-n}I_{\mathbb R^n}$ (gap $\frac13>\frac14$) and $\operatorname{diag}(e^{-n^p})$ |

## 3. The other results

- **Section 2** (the negative answer): correct. (2.3), (2.6)-(2.9), $\operatorname{Re}g\le-6\pi s$, three cases for "no zeros", smoothness at $t=t_*$, the cut-off for $t<0$.
- **Proposition 5.1, Theorem 1.4**: correct. The energy estimate (5.2), smoothness across $t=T$, the induction (5.4) with $\delta'=\frac l{l+1}\delta$, and the use of the Denjoy-Carleman theorem after $t=\delta+e^x$. Both implications are proved.
- **Theorem 1.5(a)**: correct. Lemma 6.1 (Jensen, Blaschke product, Harnack), Lemma 6.2, Proposition 6.3 (monotone $\hat t$, absorption, exponents, overlap at most 3). **Theorem 1.5(b)**: correct.
- **Corollary 1.2**: [Iv2, Corollary B$_M$] is the statement that is used. [Iv1, Theorem 1.3, Section 6] and [Iv2, Corollary C] are quoted correctly.
- Nothing goes beyond the sheet except the points explained in `STATUS.md` (all classes and "no zeros" in Theorem 1.3, Theorem 1.5(b), Remark 2.3); each of them is proved in the paper.

## 4. The question of Lions and Malgrange, and earlier examples

- **Lions-Malgrange 1960** (full text). The quotation of Problem 3.4 (p. 285) is verbatim; it stands among problems that the authors call unsolved to their knowledge. Theorem 1.1 there needs $a=a_0+a_1$, both $C^1$ in $t$, $a_0$ Hermitian and coercive, $\lvert a_1(t;u,v)\rvert\le C\lVert u\rVert\lvert v\rvert$; this also gives the remark on real-valued $b$. The conditions on $u$ are (1.1)-(1.4) there. So Theorem 1.4 answers the question as it was asked: no for $C^\infty$ and Gevrey forms.
- **Earlier answers.** Johnsen (Remark 11) treats only forms that do not depend on $t$, and Problem 27 of [OP] still asks the question for sectorial $A(t)$. I found no example with smooth coefficients for a parabolic equation. For *quasi-analytic* classes the positive answer is known in substance: m1.
- **Pliś 1960** (full text). The description in Subsection 1.3 is right: constant Jordan blocks, other coefficients of class $C^m$, $(m+3)$-fold characteristics, and the mechanism slow decay, fast decay, passage to the next block. Only the frequencies $\zeta_n>0$ and $\frac12\zeta_n>0$ occur, and $\lambda(t)/\zeta_n$ is $C^m$ and flat to order $m$ at $t=0$. So the remark on (1.9) is right, after a projection to these modes and a scaling of the basis of each block. Pliś 1961 is not freely accessible; Alinhac and Matsumoto do describe it.
- **Miller 1974, Mandache, Del Santo-Prizzi 2005** (last two: full text). Their leading coefficients are symmetric and not Osgood continuous in time, so they do not touch the question. Mandache should be cited (m2). The non-self-adjoint example in a later note of Del Santo and Prizzi (arXiv:math/0601340, Remark 2) also has a leading coefficient that is not Osgood continuous.
- **Non-uniqueness for quasi-homogeneous operators** (Alinhac, seminar 1980-81, exp. 16): it needs a real zero of the symbol and the variable $t$ of least weight; parabolic operators are excluded.
- **Bibliography.** 16 entries were compared with Crossref; [Al], [LM], [NZ], [OP] and [Pl1] with the papers themselves; [Ly] and [Ty] with library data: no error. The three new entries were checked in the same way.

## 5. Issues (all MINOR) and exact replacements

All replacements together: `code_audit1/fixes.diff` (`patch -p1` in the paper folder). Tested on a copy: applies, three runs of pdflatex, no warnings, no overfull or underfull boxes, 20 pages.

**m1. Credit for the positive half of Theorem 1.4.** H. Tanabe, J. Math. Soc. Japan 19 (1967), 521-542, Theorem 3.3: if the resolvents of sectorial operators $A(t)$ satisfy $\lVert\partial_t^n(\lambda-A(t))^{-1}\rVert\le K_0K^nM_n/\lvert\lambda\rvert$ in a sector, then every solution of $u'+A(t)u=0$ satisfies $\lVert u^{(n)}(t)\rVert\le H_0H^nM_n\lVert u(s)\rVert(t-s)^{-n}$. His introduction says that "quasi-analytic cases are equally treated". Besides the inequality of Lemma 3.1(a), the only real condition on $M$ is $M_{j+k}\le d^{\,j+k}M_jM_k$; it holds for $M_l=l!\,(\log(l+e))^l$. Coercive forms of class $C\{M\}$ satisfy the resolvent bounds: differentiate $(\lambda+\mathcal A(t))^{-1}$, $\mathcal A(t)\colon V\to V'$, and use its norms $C\lvert\lambda\rvert^{-1/2}$ from $H$ to $V$ and from $V'$ to $H$. With Denjoy-Carleman this is (i)$\Rightarrow$(ii) for such $M$. The analytic case is Kato and Tanabe, Osaka J. Math. 4 (1967), 1-4. The paper calls "the equivalence" new and mentions none of this. The proof in Section 5 stays useful: it is short, needs no extra condition on $M$, and covers degenerate equations.

```latex
OLD (m1a): For forms that do not depend on $t$ the answer is yes \cite[Remark~11]{Jo}.
NEW (m1a): For forms that do not depend on $t$ the answer is yes \cite[Remark~11]{Jo}, and also for forms that are analytic in $t$, because then the solutions are analytic in $t$ \cite{KT}. More generally, Tanabe \cite[Theorem~3.3]{Ta} proved that the solutions of $u'+A(t)u=0$ are of class $C\{M\}$ on $[\delta,T]$ for every $\delta>0$, if the sectorial operators $A(t)$ are of class $C\{M\}$ in the sense of bounds for their resolvents, and if $M_{j+l}\le C^{j+l}M_jM_l$ for all $j,l$; quasi-analytic classes are included. With the Denjoy--Carleman theorem this gives the implication (i)$\Rightarrow$(ii) in Theorem~\ref{thm:LM} for such $M$. Proposition~\ref{prop:forms} below needs no such condition on $M$, and it covers degenerate equations.
```

```latex
OLD (m1b): As far as we know, Theorems~\ref{thm:main} and~\ref{thm:pde}, the equivalence in Theorem~\ref{thm:LM}, and Theorem~\ref{thm:A}(a) and~(c) are new.
NEW (m1b): As far as we know, Theorems~\ref{thm:main} and~\ref{thm:pde}, the implication (ii)$\Rightarrow$(i) in Theorem~\ref{thm:LM}, and Theorem~\ref{thm:A}(a) and~(c) are new.
```

```latex
OLD (m1c): \bibitem{Ku}
NEW (m1c): \bibitem{KT}
T.~Kato and H.~Tanabe, \emph{On the analyticity of solution of evolution equations}, Osaka J. Math. \textbf{4} (1967), 1--4.

\bibitem{Ku}
```

```latex
OLD (m1d): \bibitem{Ty}
NEW (m1d): \bibitem{Ta}
H.~Tanabe, \emph{On regularity of solutions of abstract differential equations of parabolic type in Banach space}, J. Math. Soc. Japan \textbf{19} (1967), 521--542.

\bibitem{Ty}
```

**m2. Mandache.** N. Mandache (1996, 1998), Theorem 1, constructs the counterexample also for the parabolic equation, with coefficients that are Hölder continuous in time with every exponent less than 1, and for every modulus $\omega$ with $\int_0^1dt/\omega(t)<\infty$. So one half of "the exact condition" is his; [DP] has both halves.

```latex
OLD (m2a): if the coefficients are only H\"older continuous in time \cite{Mi}; the exact condition
NEW (m2a): if the coefficients are only H\"older continuous in time \cite{Mi}, even with every exponent less than $1$ \cite{Ma}; the exact condition
```

```latex
OLD (m2b): \bibitem{Mat}
NEW (m2b): \bibitem{Ma}
N.~Mandache, \emph{On a counterexample concerning unique continuation for elliptic equations in divergence form}, Math. Phys. Anal. Geom. \textbf{1} (1998), 273--292.

\bibitem{Mat}
```

**m3. The kinetic operator.** In [NZ, Section 4] $A=\xi_1/\langle\xi\rangle$ belongs to the equation before the "further reductions" that lead to the form (1.1); these change $A$.

```latex
OLD (m3): up to unitary equivalence this is the operator $A$ of \cite[Section~4]{NZ}.
NEW (m3): up to unitary equivalence this is the operator $A$ of \cite[Section~4]{NZ}, before the further reductions that are mentioned there.
```

**m4. What [KR] contains.** By its abstract: if the coefficients are in quasi-analytic classes and the data do not grow too fast, the solutions are quasi-analytic. The present sentence can be read differently.

```latex
OLD (m4): Solutions of parabolic differential equations that are quasi-analytic in time are studied in \cite{KR}.
NEW (m4): For parabolic differential equations with coefficients in quasi-analytic classes, the quasi-analyticity of solutions is studied in \cite{KR}.
```

**m5. Remark 4.5 is mentioned nowhere.** A pointer after the elementary example tells the reader that the simple function $q$ already has Gevrey order 2.

```latex
OLD (m5): where all its derivatives vanish.

The next result
NEW (m5): where all its derivatives vanish; for small $t_*$ it is of Gevrey order $2$ in $t$ (Remark~\ref{rem:gevrey2}).

The next result
```

## 6. Numerical checks (`code_audit1/`, one process)

- `check_elementary.py`: the equation (1.4) with $q$ from (2.8) at 50 random points, relative residual $10^{-51}$; (2.6); $\lvert u\rvert$ is never below 0.46 times its larger term.
- `check_nu.py`: Lemma 4.2(a), (b) and Lemma 4.3 for four sequences, one almost quasi-analytic, one with jumps of $\lambda_l/l$; 16000 random cases of (b), no violation.
- `check_W.py`: (4.10), (4.11), (4.13) for 1500 random probability measures; $W$ computed from its contour integral (without (4.12)) for the measures of Lemma 4.3: the error in (4.9) is at most $2.2\,\eta\sqrt{r_0}\lvert y-y'\rvert$ (allowed: 5), and (W1), (W2), (W4) hold with room to spare.
- `check_sec67.py`: all constants of Lemma 6.2 on 400 random matrices; Lemma 7.1(b) for $i\le39$; the full construction of Section 7 with four blocks and approximate eigenvectors: relative residual of $(Ae)'=-(I-P)e$ is $10^{-32}$, $\langle e,\psi\rangle=1$ to 60 digits.

## 7. Remarks that need no change

- **Open question (2), negative half.** One cannot reduce it to Theorem 1.1 by passing to a smaller class. Let $j_k=2^{2^k}$ and $M_l/M_{l-1}=j_kk^2$ for $j_{k-1}<l\le j_k$. Then $M$ is log-convex and $\sum M_{l-1}/M_l<\infty$. But if $N$ is strongly log-convex and $N_l\le C^{l+1}M_l$, then $n_l=N_l/l!$ satisfies $n_{j_k}\le C(C'k^2)^{j_k}$, so $n_l/n_{l-1}\le C''k^4$ for $l\le\frac12j_k$ by log-convexity, and $\sum N_{l-1}/N_l\ge\sum_kc\,2^kk^{-4}=\infty$. So the question is a real one, and the paper is right to call it open.
- **Companion paper [Iv2]** (`paper/smooth-backward-uniqueness`) treats regularity in time in Denjoy-Carleman classes and does not cite Tanabe 1967 either; one sentence there would be fair.

## 8. Form

Author line, pdfauthor and the acknowledgment sentence are as required. No claim goes beyond the theorems, novelty is claimed with "as far as we know", and there is no internal jargon. All labels resolve, and every reference is cited. The original compiles without warnings.
