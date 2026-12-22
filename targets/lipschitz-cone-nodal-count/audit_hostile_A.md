Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N099: the boundary doubling index can tend to infinity in a $C^1$ domain, $d\ge3$)

- **Audited version.** `constructor_A.md`, 300 lines, md5 `a2762fb7e256bba8d4102bc55e63f142` (checked at the start and at the end).
- **Times (PT), 22 December 2026.** Preliminary version of this report saved at 00:18 (the time "00:35" printed in it was wrong). Second, independent pass through the whole proof, numerics and literature: 00:35–01:40. Final version: see the last line.
- **Independence.** No `blind_*` file was opened. The verdict was formed from `constructor_A.md` alone. For the wording only I then read `constructor_A2.md`, `MAIN_READY.txt`, the statements (not the proofs) of `boundary-doubling-modulus/constructor_A.md`, and the status page of the paper draft.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1–5 | **VALID** |
| Theorem 1 ($d=3$) | **VALID** |
| Theorem 2 ($d\ge4$) | **VALID** |
| Corollary 3 (infinite order; the supremum of the sheet is infinite; strong unique continuation fails) | **VALID** |
| Match with N099 | exact; the Question is answered **negatively for every $d\ge3$, in both readings** (arbitrary and small Lipschitz constant), already for $C^1$ |
| Proposed sheet text (§11) and remarks (§§7–9) | **VALID WITH FIXES** F1–F8 of §7 below; none of them touches the proof |
| Novelty | **new as far as we can tell** |

No gap was found and no step had to be repaired.

## 2. The proof, step by step

Every formula below was derived again, not only read.

| Step | What was checked | Result |
|---|---|---|
| §1 | hypergeometric form of $p_{m,\nu}$; simple roots from $\sin\gamma\,\partial_\nu p\,p'=(2\nu+1)\int p^2\sin$; $\nu_{m,j}(\frac\pi2)=m+2j+1$; (C1)–(C3) | correct |
| Lemma 1 | the singular branch $r^{-1-\nu}$ is excluded by $\int a_Y'^2r^2dr<\infty$; (1.2) and both consequences | correct |
| Lemma 2 (i) | Wronskian with $\sin^m\theta$: $\nu_{m,0}(\gamma)>m$ for all $\gamma<\pi$ | correct |
| Lemma 2 (ii) | Rayleigh quotient with test functions near $\theta=\gamma$; needs $\gamma<\frac\pi2$ and is used only there | correct |
| Lemma 2 (iii) | $Q\le(\nu+\frac12)^2+0.354(\nu+1)^2\le2(\nu+1)^2$ on $[\frac1{\nu+1},1]$; first zero $\ge\min(1,\frac1{\nu+1})$; count of zeros | correct |
| Lemma 2 (iv), (a), (b) | $\nu_{0,j}+\frac12\le\pi(j+2)/\gamma$; strict Jordan inequality; $\pi(j+3)/\gamma-\frac12<2j+1$ for large $j$ | correct |
| Lemma 3, Steps 0–1 | $\rho=r_0/s\ge400$; (3.5); independence of the functionals: Fourier modes in $\varphi$, then distinct exponents for fixed $m$; compactness in $\gamma$ | correct |
| Step 2 | (3.7) on every vertical line; $f_q\in\mathcal F(\gamma',\frac s2)$; (3.8)–(3.11) | correct |
| Step 3 | $\mathsf S_\kappa$ preserves volume and maps $K_\gamma$ onto $K_{\gamma'}$; $\varpi(\vartheta)\to0$ uniformly; (3.12) | correct |
| Step 4 | dual function with $\Vert g\Vert_{6/5}\le C\rho^{-1/2}$; Green's identity gives exactly $(2\nu_Y+1)c_Y$; divergence identity by indices; flux $(V\cdot n)\partial_na\,\partial_nb$; sign and power in (3.6) | correct |
| Step 5 | first $p_*$, then $\vartheta$; the map of a closed ball into itself is continuous; $E_X\ge\frac12$ | correct |
| Step 6, (3.4) | change $\le C(1+\varrho)\lvert q\rvert$ against $\Vert H\Vert\ge c\min(\varrho,\rho)^{3/2}$ in the three ranges; for $r>r_0$ this uses $s\le r_0^3$ | correct |
| Lemma 4 | the powers of $s$; $\nu_+>\nu_X$ exists by (C3) | correct |
| Lemma 5 | every competitor of the dominating mode lies in $\mathcal L$; Phase 2: $X$ is no competitor of $X'$ since $\nu_X(\gamma_*)>\nu_{X'}(\gamma_*)$; Phase 3 cancels $X$ too | correct |
| §5, parameters | index $j$ for odd and even $n$ matches (a) and (b); $l_n\to\infty$; degree of $X_n$ in the half-space is $2j_1+n$; $\mu_n\to\infty$ | correct |
| §5, the function $f$ | slope $\le\tan\delta_n+\delta_n$ on the $n$-th block of scales, so $f\in C^1$, $\nabla f(0)=0$, $\lvert\nabla f\rvert\le\varepsilon$ | correct |
| §5, the function $h$ | the domains agree off $B_{8r_{i+1}}$; comparison with $\varrho/\lvert y\rvert$; $\frac{11}{10}\prod(1+2^{-l-11})-1<\frac18$; $2\log\frac97<1$; the intervals $[\frac{r_{i+1}}2,\frac{r_i}2]$ cover all small $r$ | correct |
| §5, infinite order | $H_h(0,r)\le C_Kr^{2K+3}$; mean value inequality for $\lvert h\rvert$; continuity at $0$ | correct |
| §6 | formula for $H_{\tilde h}$, also for $k=1$ (integrable weight); $N_{\tilde h}\ge K$ | correct |

**Uniformity (the main attack).** The constants in Lemma 3 use only Caccioppoli's inequality in $K_\gamma\cap B_{16}$ with zero boundary values, Sobolev's inequality in $\mathbb R^3$ after extension by $0$, and compactness in $\gamma\in\Gamma$. None of them sees $f$, $r_0$, $s$ or the size $1/s$ of the rescaled domain. The geometry outside the cone enters only through the corrector $\omega\in H^1_0$, whose energy norm is $O(\rho^{-1/2})$ in every domain.

**Other attacks that failed.**
1. *Approximate instead of exact cancellation* would not suffice: at $\frac\pi2$ the mode $X$ decays more slowly than $X'$, so any rest of $X$ would win again. (3.3) gives exact zeros.
2. *Equal exponents* of labels with different $m$ do no harm: independence is separated by the Fourier modes, and "$\nu_Y\le\nu_X$" in the definition of domination includes equality.
3. *$T_q$ is only Lipschitz on the axis*: only $\Vert DT_q-I\Vert_\infty$ is used.
4. *Nodal domains.* By the maximum principle every nodal domain reaches $|y|=1$. In the plane this bounds the frequency; in $\mathbb R^3$ it does not, because many sectors at small scales can be connected further out. No obstruction.

## 3. Own computations

One process, `nice -n 10`; scripts only in `/tmp` (no code folder was assigned). The proof does not use them.

1. **Exponents** (Legendre–Galerkin, a method different from the constructor's). $\nu_{Z_{25}}=54.50166$, $\nu_{S_{25}}=53.02819$ at $\frac\pi2-0.1$; $\nu_{S_{25}}=51.38166$, $\nu_{Z_{26}}=49.79778$ at $\frac\pi2+0.1$. First $j$ with exchanged order in (a)/(b): $7/6$ for $\delta=0.2$, $12/11$ for $0.1$, $21/20$ for $0.05$, $33/32$ for $0.03$; the exchange persisted for all larger $j$ that were tried. So $\delta N$ is about 2 to 3.
2. **Formula (3.6), linear problem.** At $\gamma=\frac\pi2$ against Poisson's integral, 36 pairs $(X,Y)$: relative deviation at most $4.4\cdot10^{-10}$. At $\gamma=\frac\pi2\pm0.05,\pm0.2,\pm0.4$, 7 pairs each, against a solver by collocation in $\cos\theta$ and Fourier transform in $\log r$: at most $4\cdot10^{-9}$. (A first, slow version stopped the frequency integral at 46 and was off by $0.27\,\%$; the new solver reproduces this number with the same cut-off.)
3. **Formula (3.6), true deformed cones.** The Dirichlet problem was solved in $\{z_3>\cot\gamma|z'|+p\psi\}$ for $\gamma=\frac\pi2,\frac\pi2\pm0.2$ (axisymmetric, $X=Z_1$, $Y=Z_0,\dots,Z_3$). $(c_Y(p)-c_Y(-p))/2p$ agrees with (3.6), sign included, with an error that decreases like $p^2$ (at most $1.7\cdot10^{-3}$ at $p=0.02$ and $1.1\cdot10^{-4}$ at $p=0.005$; finest grid, $\gamma=\frac\pi2-0.2$).
4. **(3.3), exact cancellation.** Two bumps, change of angle by $0.002$ at $\frac\pi2,\frac\pi2\pm0.2$: the iteration with the fixed matrix $\mathsf M^\gamma$ converges to a boundary for which the coefficients of two other modes vanish (residuals below $10^{-6}$ after 11 iterations for $X=Z_1$, $3\cdot10^{-12}$ after 7 for $X=Z_2$), and $c_X$ stays within $0.5\,\%$ of $1$. Creating a coefficient $0.002$ at a fixed angle works as well (residual $10^{-11}$). For $X=Z_1$ and steps $0.005$ to $0.02$ the iteration did not converge, because the bumps needed are then too steep. So the smallness of $\vartheta$ in Lemma 3 is a real hypothesis; it costs only more steps per stage.

## 4. Consistency with known theorems

- **$C^{1,\mathrm{Dini}}$ domains** (Adolfsson–Escauriaza, Kukavica–Nyström). $|\nu_Y'|\le C\nu_Y$ follows from $\frac{d}{d\gamma}\log(\nu(\nu+1))=-\frac2{\sin\gamma}\langle\cos\theta\rangle$, which I derived again. So $\delta_n\ge c/n$, and $\nabla f$ is not Dini continuous.
- **Convex domains** (Adolfsson–Escauriaza–Kenig). The cone is alternately narrower and wider than a half-space, so the domain is not convex near $0$.
- **[LMNN, Lemma 4]; sheet, items (1), (3), (4), (5).** In an exact cone $N_h(0,r)$ decreases as $r\to0$, as it must: for $\delta=0.1$ the leading exponent goes $51\to54.50\to53.03\to52$. The increase happens only while the angle changes. The factor $1+C\beta$ per scale allows $N\to N+1$ only if $\sum\beta\ge c/N$; the total change of angle in stage $n$ is at least $c/n$, so there is no conflict. The Euler defects are not summable, so item (5) does not apply.
- **$d=2$; sheet, item (2).** The exponents $\pi j/\gamma$ of a sector never cross.
- **Tolsa.** The bad points form a set of dimension $d-3$, a null set of the boundary.
- **Kriventsov–Li, Theorem 1.3.** The limit exists in $(0,+\infty]$; here it is $+\infty$, a case which they do not exclude.

## 5. Match with the sheet

Take $\Omega=\Omega_f$, $x=0$, $R=1$: $f$ is Lipschitz with constant $\le\varepsilon$, $h\in C(\overline\Omega)$ is harmonic, $h=0$ on $\partial\Omega\cap B$, and $\sup\{N_h(0,r):0<r<\frac1{16}\}=\infty$. This is literally the negation of the Question.

- **Both readings** are answered negatively for $d\ge3$. For $d=2$ the answer is yes (sheet, item (2)).
- **Quasiconvex Lipschitz domains**, which the sheet also lists as open, are answered as well: by its abstract and Definition, the class of Zhu–Zhuge contains all $C^1$ domains. The constructor does not say this.
- **Quantitative bound** $S(h)\le\Phi_{d,L}(\dots)$: impossible for every $d\ge3$ and $L>0$. **For $d=2$ it remains undecided**; the sheet says so, but the constructor's list of open points omits it (F3).
- **Not affected:** the bound $O(r^{-a})$, which is all that the source needs.

## 6. Literature and novelty

arXiv: 46 queries in three rounds. Semantic Scholar: the works citing ten key papers (162 distinct works; titles since 2022 scanned). Web searches, also for older literature (Landis, Gusarov, Kenig–Wang 1998: convex domains only). No paper was found that contains or contradicts the claim. The following sources, checked in their texts, treat the matter as open:

- J. M. Gallegos, Calc. Var. PDE 62 (2023), no. 4, 113 (arXiv:2201.12307), "Further questions": "Can there exist points with vanishing order $\infty$ in $\Sigma$ in the Lipschitz case?" **The theorem answers this published question: yes for $d\ge3$, even in the $C^1$ case.** Neither the sheet nor the constructor mentions it.
- X. Tolsa (arXiv:2004.10721): his proof "does not ensure that the frequency function is locally uniformly bounded (or even pointwise bounded!)".
- Kriventsov–Li (arXiv:2307.10517): their Theorem 1.3 "does not exclude the possibility that $u$ vanishes to infinite order".
- Y. Cai, J. Zhu, J. Zhuge (arXiv:2512.07297, December 2025): for Lipschitz domains "the boundedness of doubling index is still unknown".

Different questions: Bourgain–Wolff, Wang and Qin–Zhan (arXiv:2608.01683) have no open piece of the boundary on which $h=0$; Kenig–Zhao (arXiv:2212.01541) have non-negative functions with a large singular set, not infinite order.

**Verdict: new as far as we can tell.** The credit to Pliś and Miller for the scheme (two families of modes that react differently) is correct and necessary.

## 7. Required fixes (text only)

- **F1** (§11, step lemma). "gives prescribed values to the coefficients" → "gives prescribed values, small relative to the dominating mode, to the coefficients" (Lemma 3 needs $|\tau|\le\vartheta$).
- **F2** (§11). The homogeneous solutions do not "form" two families, they *contain* them (there are also the labels with $m,j\ge1$). State which cone belongs to which case: $K_{\pi/2-\delta}$ if $X$ is zonal, $K_{\pi/2+\delta}$ if $X$ is sectoral.
- **F3** (§§8, 11, "still open"). Add: for $d=2$, a quantitative bound for $S(h)$.
- **F4** (§§8, 11). Add the class of quasiconvex Lipschitz domains.
- **F5** (§§9, 11). Add Gallegos' question with its reference.
- **F6** (§11, bibliography). `KL25` is already on the sheet and must not be added twice; the new entries have to be cited in the text.
- **F7** (§7, item 4, a remark). Read $N_h(0,2^{-l})\le N_h(0,2^{-4})\prod_{i=5}^l(1+C\tau_i)$.
- **F8.** The label "verified" only after the blind reconstruction is positive as well.

`constructor_A2.md`: its nine remarks are correct. Items 5 and 6 are F7 and F1; items 1–4 are useful for the paper (order of the constants, double use of the letters $\omega$ and $k$, closed ball in §6). Items 7–9 (bounded domains with $C^1$ boundary; a bad set of dimension $d-3$; at most $j_1+1$ nodal domains) are true and may be used. The paper draft (state of 01:36 PT) does not yet mention Gallegos' question.

**Sentences of the sheet that become outdated:** the end of "Our progress" in the header ("open: general Lipschitz, even $C^1$, domains …"); after the Question, "both versions are open for $d\ge3$ …"; in Section 2, "we know of no such example …" and "What remains: …"; in Section 3, the end of "Answer (partial)" and the paragraph "Still open".

## 8. Accepted wording for the sheet

Label, only after both checks: `verified (passed hostile audit and blind reconstruction) --- negative answer in every dimension $d\ge3$, already for $C^1$ domains`. The text below was compiled with the preamble of the sheet, without errors or warnings.

```latex
\begin{quote}
\textbf{Answer: no for every $d\ge3$, already for $C^1$ domains with arbitrarily small Lipschitz constant.} For a Lipschitz function $f:\R^{d-1}\to\R$ with $f(0)=0$ let
$\Omega_f=\{|y|<1,\ y_d>f(y')\}$ and $S_f=\{|y|<1,\ y_d=f(y')\}$.

\emph{Theorem.} Let $d\ge3$ and $\varepsilon>0$. There are $f\in C^1(\R^{d-1})$ with $f(0)=0$, $\nabla f(0)=0$, $|\nabla f|\le\varepsilon$ (for $d=3$ also
$f\in C^\infty(\R^2\setminus\{0\})$), and a harmonic function $h\not\equiv0$ in $\Omega_f$, continuous on $\overline{\Omega_f}$, with $h=0$ on $S_f$, such that
$N_h(0,r)\to\infty$ as $r\to0$. Moreover $\sup_{\Omega_f\cap B(0,r)}|h|=O(r^K)$ for every $K$.

So the supremum in the Question is infinite for this $h$ (take $\Omega=\Omega_f$, $x=0$, $R=1$), and strong unique continuation at boundary points fails for $C^1$ domains.
This settles both readings of ``Lipschitz'' (arbitrary or small constant) and also quasiconvex Lipschitz domains, a class that contains all $C^1$ domains \cite{ZZ26}. It also
answers a question of Gallegos \cite[``Further questions'']{Gal23}: for $d\ge3$ points of infinite vanishing order can occur in the Lipschitz case, even in the $C^1$ case. For $d=2$
the answer to the Question is yes, item (2) below. So the Question is settled in all dimensions.

\emph{Proof in brief.} Let $d=3$ and let $K_\gamma$ be the circular cone of half-angle $\gamma$. Its homogeneous solutions $r^{\nu}\Phi$ with zero boundary values contain
two families that react differently to a change of $\gamma$ near $\frac\pi2$: zonal ones, $\nu\approx\pi j/\gamma$, and sectoral ones of order $m$, with $\nu\approx m/\sin\gamma$ for
$\gamma<\frac\pi2$ and $\nu>m$ always. In the half-space let $X$ be a mode of degree $N$ of one family and $X'$ the mode of degree $N+1$ of the other family. For every $\delta>0$ and
$N\ge N(\delta)$ their exponents are in the opposite order in $K_{\pi/2-\delta}$ if $X$ is zonal, and in $K_{\pi/2+\delta}$ if $X$ is sectoral. Step lemma: if $\Omega$ coincides with
$K_\gamma$ near $0$ and $h$ is dominated by one mode at the small scale $s$, then a change of the boundary at the scale $s$, small in $C^1$, replaces $\gamma$ by a nearby $\gamma'$ and
gives prescribed values, small relative to the dominating mode, to the coefficients of any finite set of other modes at the vertex; the linearized problem is onto by Hadamard's
formula and the linear independence of the functions $r^{-\nu_Y}t_Y(\varphi)$ ($Y$ in the finite set, $t_Y$ the angular factor), and Brouwer's theorem solves the nonlinear one. Now go
from $\frac\pi2$ to $\frac\pi2\mp\delta$ in many small steps, keeping $h$ equal to $X$ up to faster decaying modes; create a small multiple of $X'$, which then dominates at smaller scales;
and return to $\frac\pi2$, cancelling $X$ and all other modes of degree at most $N+1$. This raises the degree by one. The boundary data on $|y|=1$ are never changed, and the relative
changes of $h$ on $B_r$ are summable, so that in the limit $N_h(0,r)\to\infty$. Letting $\delta\to0$ with $N\to\infty$ makes the boundary $C^1$. For $d>3$ take the product with $\R^{d-3}$.

\emph{Credit.} The scheme is a boundary version of the examples of Pli\'s \cite{Pl63} and Miller \cite{Mi74} for operators with H\"older continuous coefficients. The theorem is new as
far as we can tell. It is consistent with the positive results for $C^{1,\mathrm{Dini}}$ and convex domains \cite{AE97,KN98,AEK95}, with the limit in $(0,+\infty]$ at conical points
\cite{KL25}, and with Tolsa's theorem \cite{Tol23} that for $C^1$ domains the normal derivative of $h\not\equiv0$ vanishes at most on a null set of $\partial\Omega\cap B$.

\noindent\emph{Still open} (refinements): for $d\ge3$, the sharp condition on the modulus of continuity of $\nabla f$; for $d=2$, a quantitative bound for $S(h)$ (for $d\ge3$ there is none, by
the Theorem); log-spiral vertices with large twist; log-periodic vertices.
\end{quote}
% new bibliography entries (KL25 is already there)
\bibitem{Gal23} J.~M.~Gallegos, \emph{Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant}, Calc.\ Var.\ Partial
Differential Equations \textbf{62} (2023), no.~4, Paper No.~113; arXiv:2201.12307.
\bibitem{Tol23} X.~Tolsa, \emph{Unique continuation at the boundary for harmonic functions in $C^1$ domains and Lipschitz domains with small constant}, Comm.\ Pure Appl.\ Math.\
\textbf{76} (2023), no.~2, 305--336; arXiv:2004.10721.
\bibitem{Pl63} A.~Pli\'s, \emph{On non-uniqueness in Cauchy problem for an elliptic second order differential equation}, Bull.\ Acad.\ Polon.\ Sci.\ S\'er.\ Sci.\ Math.\ Astronom.\
Phys.\ \textbf{11} (1963), 95--100.
\bibitem{Mi74} K.~Miller, \emph{Nonunique continuation for uniformly parabolic and elliptic equations in self-adjoint divergence form with H\"older continuous coefficients}, Arch.\
Rational Mech.\ Anal.\ \textbf{54} (1974), 105--117.
```

The data of `Gal23`, `Tol23`, `Mi74` were checked against Crossref; `Pl63` is not in Crossref and is given as usually quoted. If the complement on the modulus of continuity (`targets/boundary-doubling-modulus`, not audited here) is verified, the first item of "Still open" has to be adapted. Its first theorem (an unbounded index is at least $c/\omega$ at all small scales) is consistent with the construction audited here, where the index is about $n$ and the slope at least $c/n$ in stage $n$.

Final version: 01:40 PT, 22 December 2026.
