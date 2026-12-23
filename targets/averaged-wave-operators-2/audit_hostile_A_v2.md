Curated by Paata Ivanisvili

# Hostile audit A of the final version: averaged wave operators (N013)

Audited: `constructor_A_v2.md`, md5 6923084c56540f50c7b9ebb6c7a4045c, and, as a separate item, `supplement_C.md`, md5 0441c7c6ac48d8b44fe140616ff4dd23. 22 December 2026, 07:07–07:22 PT. This report continues `audit_hostile_A.md` (md5 19737a73…), which stays valid for the unchanged parts. It also covers `supplement_A3.md` (md5 1e78f4b8…), whose text is Section 6 of the final version; there is no separate report on it. No `blind_*` file was opened except the statements files. Code: `code_audit_A/check_A3.py`. Section 10 (added 07:30 PT) is the audit of `supplement_D.md`, md5 f12e81962403884347aa277c76257f33; code: `code_audit_A/check_D.py`. Section 11 (added 07:36 PT) is the audit of `supplement_E.md`, md5 1841d9b0cd685dd1c0104cc0d241f9fb; code: `code_audit_A/check_E.py`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem A** with rank $\le3$ in (b); every rank $r\ge3$ for singular $\mu$ without atoms that violates (c) | **VALID** |
| Corollaries A′ and A″ with 3 in place of 5 | **VALID** |
| **Theorem B**, every rank $r\ge3$ | **VALID** |
| Assembly of the final version | **correct**; all labels resolve |
| **Supplement C**: Theorem C and Corollary C′ (separate item) | **VALID** |
| **Supplement D**: Theorem D, Corollaries D1, D2, Proposition D3 (separate item, Section 10) | **VALID** |
| **Supplement E**: Theorem E, the classical Cantor measure (separate item, Section 11) | **VALID** |

No proof needs a change. Required are the two text corrections F1 and F2 of my first report, which are still in the file (Section 6). Three is optimal in both theorems by Bessonov's theorem.

## 2. How the final version was compared with the audited texts

- I compared the 336 paragraphs of the final version with `constructor_A.md` and the supplements A3 and B3. 225 are identical up to numbering. I read all others. Most of them differ only in notation ($p_{\ell j}\to\varpi_{\ell j}$, $\Phi\to\Upsilon$, no $a_0$).
- `supplement_B3.md` has a new md5 (89274656…) since my first audit. I rebuilt the old file from my reading: with the old S10 it has exactly the md5 that I audited (f7c6dbb2…). So only the sheet text S10 changed.
- *New wording that I checked line by line:* 7.2 (kernel of rank three from the start), (7.5) for symmetric functions, 8.2, 8.5 (locality with $\bar{\mathsf B}$), 9.3, (9.4), the value of $c_s$ in 10.2 (for even $\ell$: $\Delta p,\Delta q=\kappa_\ell^{1/2}(\sigma+O(\delta))$, mean $-\frac14+O(\delta)$), 12.1, 12.3, Remark 6.7. All correct.
- Nothing of the old Sections 5.2–6 (rank five) is used any more. The new Section 6 needs only Section 3 with (3.3), Section 4, 5.1 with (5.1), Lemma 5.1 and Remark 6.7. The weak limit $w$, the cut-off functions and the fields of the old version have disappeared, and no statement refers to them.

## 3. The new proof of (b) ⟹ (c) with rank three (Section 6), line by line

- **6.1.** (6.1.1): $\Phi^*e_{-1}=-e^{-iw}$, so both forms of the perturbation agree. Lemma 6.1 (a): $a_n$ and $c_n-iC_n$ satisfy the same recursion in both directions. (b), (c): correct, with $\kappa=-1/G_\mu$. Lemma 6.2 (a): I derived the formula for $\kappa_n$ again, with the case $n=1$. (c): both sides are the squared Hilbert–Schmidt norm of $[U^N,\Phi\varphi\Phi^*]$.
- **Rank.** $\Phi^*(XU-UX)\Phi=(TM-MT)+(TR-RT)$ with $\operatorname{rank}R=1$: at most $1+2$. With Bessonov's theorem exactly three.
- **Lemma 6.3 (c).** I derived the signs and the telescoping again. The bracket is $2(|P_{n+1}|^2-|P_{n-1}|^2)$, so the sum is $\frac2N(\Pi_{N+1}+\Pi_N-\Pi_1-\Pi_0)$ with $\Pi_0=0$. Since $\alpha,\beta\ge0$, there is no cancellation between scales.
- **(6.1.4), (6.1.5).** The factor $\frac15$ holds because $\frac2{\pi^2}>\frac15$ and $1-r\ge\frac12$. $\mathcal P_\mu\mathcal P_\nu\le1$ is correct.
- **Lemma 6.4.** Case 1: all error terms are at most $C\mathcal P_\nu\le C\rho_J/\mathfrak m_J^2$, so a large $K_1$ is enough. Case 2: the product of the sines is positive. Case 3: the contradiction is $\frac{\eta b}{125\varepsilon}=\frac{126}{125}>1$. The hypothesis (6.2.1) is used in (6.2.3) only.
- **Lemma 6.5.** (6.3.1)–(6.3.4) are correct, and $C_3$ does not depend on $L_1$. So the order of the constants $\eta,\delta;K;K_1,b,\varepsilon;\varepsilon_2,c_1,C_3;\varepsilon_1;L_1$ is consistent. Case II: $r_J>2L_1s$ by the right-continuity of $F$; this makes (6.3.4) available at $r=2L_1s$ and gives $\mathfrak m_J\le C\rho_J$. (i)–(v) hold in both cases.
- **Lemma 6.6.** Comparison with the conjugation operator; the errors for arcs of very different size are controlled by the maximal function. Correct.
- **6.5.** One stage: the removed arcs have measure at most $\frac{3\delta}8+o(1)$; the covering argument uses (iv). $\sum r_J\to0$ and $\nu(\mathcal G_j)\to0$ follow from (v) and from $\mathcal P_\mu\to\infty$ $\mu$-almost everywhere. Stages: (1)–(4) can be satisfied in the given order; the supports of different stages have positive distances, so $\alpha^{[M]}$ and $\beta^{[M]}$ have disjoint closed supports, and Lemma 6.3 applies to $T^{(M)}$. $\frac2N\Pi_1\le\frac1{2N}$. The final estimate is $\liminf\ge2c_*$.

**Finite models** (`check_A3.py`, my own discretization; the labels there are those of `supplement_A3.md`, R1 = 6.1 and so on).
1. Random measures with 6, 15, 40 atoms: $\Phi$ unitary, (6.1.1), $G_\mu G_\nu=1$, (6.1.3), Lemma 6.3 (c): errors at most $10^{-15}$. $XU-UX$ has exactly three nonzero singular values; with 50 digits the fourth is $1.7\cdot10^{-50}$, the third $3.9$.
2. Lemma 6.5 with its own definitions, 18 families of arcs, masses of neighbouring arcs very different: $\int(\alpha_J^2+\beta_J^2)d\nu\le8r_J$, Hilbert–Schmidt norms at most $1.0$, $\frac2N\Pi_N\ge0.0018\,\mu(J)$, norms in Lemma 6.6 at most $0.45$.
3. Trees with two to four stages: $\|X\|\le0.13$ independently of the number of stages, rank three, and $-\operatorname{Im}(D_{N_m}(X)1,1)$ equals the formula. It is between $0.009$ and $0.035$ times the mass of the arcs used at every stage that has admissible arcs. In two of the six trees the later stages have none: a finite measure has only one atom of $\nu$ in each gap.

## 4. Theorem B in the final version

The proof is the one that I audited (Sections 3 and 4 of `audit_hostile_A.md`), now without the detour over rank five. The independent tree computation of my first audit used exactly the kernel (7.3): norms at most $1.2$, three singular values, and the logarithmic mean of $D_N$ divided by $\pi$ tends to $-\frac14$ as $\delta\to0$.

## 5. Supplement C (separate item)

- **Windows.** The Fourier coefficients of the periodized function are $r\hat\Theta(rn)$, and $\sum r|\hat\Theta(rn)|\le C_\Theta$. (C2) passes to bounded $X$, since $\Theta_r$ is a norm convergent series of weakly continuous maps.
- **Lemma C.** $\Psi(v)=\int_v^\infty\psi u^{-2}du$; the replacement of $[u/r]$ by $u/r$ costs at most $4r\int|\psi|u^{-2}du$, which is finite because $\psi u^{-2}=-\Psi'$. The constant $-\frac i\pi\int_0^\infty\Theta\frac{ds}s$ is correct. *Cross-check with Theorem B:* there the mean of the window at the scale $r$ is $\frac{c_s}\pi\int_0^\infty\Theta\frac{ds}s$ by the renewal theorem, which is Lemma C for $Y=ic_sI$.
- **Theorem C.** If $I\sim I'$, then $r_j<|x-y|<Kr_j$ for all $x\in I'$, $y\in I$, because $\Theta$ vanishes outside $1+2\tau<|s|<K-2\tau$. Only $x_{I'}$ has to be in the good set. The sum is at most $Cj^{-1/2}\mu(\mathbb T)$. The full sequence $N\to\infty$ is used, as the statement says.
- **Corollary C′.** For $\lambda<\frac13$ no two points of the support have a distance in $[r_\ell,Kr_\ell]$. (i) follows from Corollary A″ (ii) and Theorem A, (ii) from Theorem C with $A=\mathbb T$.
- *Cosmetic:* in the example after Lemma C the convolution kernel is $\frac1{2\pi}\Theta(\frac tr)(\frac12+\frac i2\cot\frac t2)$; the first part has norm $O(r)$ and should be mentioned.
- New as far as I can tell. It answers in part which measures allow two different limits, and the proposed text C6 is accurate.

## 6. Fixes

**Required, text only (both already in my first report).**
- **F1.** "Status", item 2: for the Riesz projection $P_+$ the averages of the past tend to $0$ and those of the future to $I$ (see 5.1). Write "just as for $I-P_+$, $P_+$ the Riesz projection, and Lebesgue measure".
- **F2.** 10.2 and 12.2: the quoted renewal theorem is for functions on $[0,\infty)$. Add "for directly Riemann integrable functions on $\mathbb R$ it follows from Blackwell's theorem in the same way".

**Recommended.**
- **R1.** 6.1: $\nu$ has atoms (one in every gap of $\operatorname{supp}\mu$). In Lemma 6.1 (d) and in $\tilde C_\varphi$ the function $(\varphi(w)-\varphi(x))\cot\frac{w-x}2$ has to be read as its continuous extension, with the value $2\varphi'(x)$ at $w=x$. One sentence is enough; the recursion holds for this extension.
- **R2.** Lemma 6.6 uses $B_J$ for $\bar B(x_J,r_J)$; in 5.1 and 6.2 $B_J$ is another set.
- **R3 (credit).** Operators that are simple in the spectral representation of a perturbation $V$ of $U$ of rank one were used by Kapustin: for bounded $q$ the operator $q(V)$ commutes with $V$, so its commutator with $U$ has rank at most two, and it can have no averaged wave operators (*Cauchy-type integrals and singular measures*, St. Petersburg Math. J. 24 (2013), 743–757, Section 4; there he refers to his paper of 2012). The new step here is an operator with $\operatorname{rank}(TV-VT)=1$. Say this in Section 15 and on the sheet.
- **R4.** Section 15 mentions an index with a number of titles and answers that a reader cannot identify; do not take this sentence over to the sheet.
- **R5.** If Theorem C is recorded, the remark at the end of Section 14 ("(c) has to fail at all small scales") should refer to it, since Theorem C says more.

## 7. Novelty

Theorem A with rank three, Theorem B for every $r\ge3$ and Theorem C are **new as far as I can tell** (searches: Section 7 of `audit_hostile_A.md`; in addition Section 4 of Kapustin 2013 was read for R3). Known: ranks one and two, the dual measure with $G_\mu G_\nu=1$ (Clark, Aleksandrov; Aronszajn, Donoghue), the tools.

## 8. The questions of the source, one line each

1. *What can be said about $Z$ if it almost intertwines two singular unitary operators?* **Answered** for compact defects: $Z$ is a multiple of an overlap $J_2^*J_1$ of reducing subspaces of two unitary operators with a compact difference (sheet, Part A).
2. *The same if "almost" means "up to a rank-one operator".* **Answered** in the literature: $Z$ is an exact intertwiner plus a Cauchy transform (Kapustin 2005, 2010); existence: Poltoratski 2000.
3. *What replaces the wave operator $\tilde Z$ for singular operators?* **Answered** for the averages: rank one, one limit for past and future (Kapustin); rank two, the limits may fail to exist, but only together (Kapustin, Bessonov); rank $r\ge3$, asymptotic equality holds for all $X$ exactly under (c) (Theorem A), and the two limits can differ (Theorem B).
4. *Criteria for the boundedness of the transforms that occur.* Rank one: **answered** (two-weight theorems). Rank $r\ge2$: a criterion by one analytic matrix function (Part A); testing conditions on the spectral measures are **open**.

**Solved or partial? I recommend "partial".** For "solved": Kapustin's conjecture and the items (a), (b) of the sheet are decided for every rank and every spectral type, and the case of rank one, which the source singles out, is understood. Against it: (1) the source asks "what can be said" and fixes no target, so no theorem can be matched with it word for word. (2) It names one concrete direction, criteria of boundedness; for rank $\ge2$ our criterion asks for the existence of a function and cannot be checked on the measures. (3) One more precise question in the literature is not touched: whether the commutators with a kernel that is symmetric up to a multiplier span all commutators for which the averaged wave operators exist (Bessonov–Kapustin, arXiv:1504.03820, after their Theorem). (4) Parts A to C are ours and not refereed. An exact label is: "partial: Kapustin's conjecture is settled for every rank and every spectral type; testing conditions for rank $\ge2$ are open". Counted by the four questions above, three are answered, and the fourth is open for $r\ge2$.

## 9. Accepted wording for the sheet

It replaces Section 9 of `audit_hostile_A.md`; Section 10 there (statements that become outdated) stays valid.

```latex
\subsection*{C. For which spectral measures is the conjecture true, and can both averaged wave operators exist and differ?}
Let $\mu\ne0$ be a finite measure on $\mathbb T$ and let $U$ be the multiplication by $z$ on $L^2(\mu)$. $W_N^\pm$ are the averages of
Section~\ref{sec:prev} with $U_1=U_2=U$, and $B(x,r)$ is the open arc of length $2r$ with the centre $x$.
\begin{quote}
\textbf{Criterion.} The following are equivalent:
(a)~$W_N^--W_N^+\to0$ in the weak operator topology for every bounded $X$ on $L^2(\mu)$;
(b)~the same for every bounded $X$ with $\operatorname{rank}(XU-UX)\le3$;
(c)~$\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$.
If $\mu$ is singular, has no atoms and does not satisfy (c), then for every $r\ge3$ there is a bounded $X$ with
$\operatorname{rank}(XU-UX)=r$ for which $W_N^--W_N^+$ does not tend to zero; for $r\le2$ there is none, by Bessonov's theorem.

For two unitary operators $U_1,U_2$ on separable spaces with scalar spectral measures $\mu_1,\mu_2$ the same equivalence holds for
$X:\mathcal H_1\to\mathcal H_2$ and $\operatorname{rank}(XU_1-U_2X)\le3$, if $\mu$ in (c) is replaced by the restriction of $\mu_1+\mu_2$
to the set where the densities of both $\mu_1$ and $\mu_2$ are positive. If this restriction is zero, the averages always tend to zero.

\smallskip
\textbf{Examples.} Let $\xi_1,\xi_2,\dots$ be independent, $\xi_j\in\{0,1\}$, $0<P(\xi_j=1)\le\frac12$, $P(\xi_j=1)\to0$ and
$\sum_jP(\xi_j=1)=\infty$. The law of $e^{ix}$, $x=2\pi\sum_j\xi_j2^{-j}$, is singular, has no atoms and satisfies (c). A singular measure $\mu$ with
$\liminf_{r\to0}\log\mu(B(x,r))/\log r>0$ on a set of positive $\mu$-measure does not satisfy (c).

\smallskip
\textbf{Two different averaged wave operators.} There is a singular probability measure $\mu$ on $\mathbb T$ without atoms such that for
every $r\ge3$ there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$ and
\[
W_N^-\to I,\qquad W_N^+\to0\qquad(N\to\infty)
\]
in the weak operator topology. For $r\le2$ this is impossible for singular $\mu$, by Bessonov's theorem.
\end{quote}
So not every unitary operator with a nontrivial singular continuous part admits an $X$ as in the first statement of Part~B. If its
scalar spectral measure satisfies (c), there is no such $X$, whatever the rank is; otherwise there is one with a commutator of rank three.
Kapustin expected that the two averaged wave operators coincide whenever both exist \cite[p.~50]{Ka10}; this is false for every rank $r\ge3$.

\noindent\emph{Outline of the proofs.} At the scale $1/N$ only pairs of points at distances comparable with $1/N$ matter for
$W_N^--W_N^+$. Under (c) there are almost none: up to a small part $\mu$ consists of clusters that are much shorter than $1/N$ and whose
distances are much larger than $1/N$; both averages reproduce the part of $X$ inside the clusters, and the rest is averaged out. Let (c) fail,
let $\mu$ be a singular probability measure without atoms, and let $\nu$ be the spectral measure of the perturbation $V=U-2(\cdot,\bar z)1$ of $U$ and of the
vector $1$. If $T$ is bounded and $TV-VT$ has rank one, then $TU-UT$ has rank at most three. (Kapustin used functions of $V$, whose
commutators with $U$ have rank at most two.) In the spectral representation of $V$ let $T$ have the kernel
$i\beta(\zeta)\alpha(z)/(1-\zeta\bar z)$ with $\alpha,\beta\ge0$. Then $-\operatorname{Im}((W_N^--W_N^+)1,1)$ is, up to $O(1/N)$, an
integral of non-negative terms. At a scale where (c) fails, local operators of this kind have bounded norms and make a contribution of
fixed size. They live on sets whose $\nu$-measure tends to zero, because the Herglotz functions of $\mu$ and $\nu$ have the product~$1$.
So infinitely many scales can be added by the Cotlar--Stein lemma. For the last statement $\mu$ lives on a self-similar Cantor set with two
incommensurable contraction ratios. The commutator kernel is $c(z)-c(\zeta)+p(\zeta)(q(z)-q(\zeta))$, where $p,q,c$ solve equations that
make the values of the operator on constants small, and by the renewal theorem the averages have limits without oscillation.
```

*Head*, addition to (B): "The conjecture holds for the multiplication by $z$ on $L^2(\mu)$ if and only if $\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$. For every rank $r\ge3$ both averaged wave operators can exist and be different."

In the bracket on functions of $V$ add the reference to Kapustin 2013 (see R3).

*"Open"* (new list): "(a) Testing conditions, or other conditions on the spectral measures, for the existence of a bounded $X$ with $XU_1-U_2X=\sum_{j=1}^r(\cdot,a_j)b_j$, for singular $U_1,U_2$ and $r\ge2$. (b) A question of Bessonov and Kapustin \cite{BK15}: do the commutators whose kernels are symmetric up to a multiplier span all commutators for which the averaged wave operators exist?" If Theorem C is recorded, add: "(c) For which $\mu$ is there a bounded $X$ for which both averaged wave operators exist and differ?", and after the last statement of Part C the text C6 of `supplement_C.md`.

Do not write that the question of the source is answered completely, or that the examples of Part C can be taken with $X=I$ (the coupling in Part A gives only compressions of the averages).

## 10. Supplement D: the form of the operators with a commutator of finite rank

| Claim | Verdict |
|---|---|
| Lemma D0 ($\sum_j\bar a_jb_j=0$ $\mu$-almost everywhere) | **VALID**; known (Kapustin 2010, Theorem 6.1, for trace class commutators) |
| Theorem D, formula (D1) and the converse (rank $\le r+1$) | **VALID** |
| Corollary D1 (existence) | **VALID**; a reformulation, not a test |
| Corollary D2 (bounded symbols) | **VALID**; own proof below, also for non-singular $\mu$ |
| Proposition D3 (rank two) | **VALID**, complete, also with atoms and for rank one; known (Bessonov 2012); own proof below |

**The points that I was asked to check.**
- *$RKR$ in Lemma D0.* With $R=(I-\bar\zeta U)^{-1}$ and $\theta=(U-\zeta)R$ all operators except $X$ commute, so $R^{-1}(X\theta-\theta X)R^{-1}=(I-\bar\zeta U)X(U-\zeta)-(U-\zeta)X(I-\bar\zeta U)$. The terms $\zeta X$ and $\bar\zeta UXU$ cancel, and $(1-|\zeta|^2)K$ remains, exactly. The multiplication by the unimodular $\omega$ changes neither rank nor norm, and $\omega(1-\bar\zeta e^{ix})^{-2}=|1-\bar\zeta e^{ix}|^{-2}$; so the trace is exactly the Poisson integral of $q\mu$, bounded by $2r\|X\|$. Only here is the singularity of $\mu$ used.
- *Domains.* $\Phi^*$ maps $\mathcal P$ into bounded functions, so $\mathcal P$ and $V\mathcal P\subset\mathcal P$ lie in the domain of $\alpha_j(V)$ for every $\alpha_j\in L^2(\nu)$, and $\alpha_j(V)Vp=V\alpha_j(V)p$. The single terms $b_j\cdot\alpha_j(V)p$ are only in $L^1(\mu)$; their sum is in $L^2(\mu)$, because $Xp$ and $(X1)p$ are. The operator $\Delta$ is well defined on $\mathcal P\subset L^2(\mu)$, also if $\mu$ has finite support.
- *(D2), (D3).* I derived signs and constants again. In terms of kernels (D3) says: $\alpha_j(V)U-U\alpha_j(V)$ has the kernel $\overline{a_j(y)}-e^{i(y-x)}\overline{a_j(x)}$. By Lemma D0 the sum over $j$ with the factors $b_j(x)$ is $k(x,y)$; this is the whole proof of (D1).
- *Converse.* The range of the commutator on $\mathcal P$ is contained in the span of $b_1,\dots,b_r$ and $\sum_jb_j\Phi\alpha_j$, so the rank is at most $r+1$.
- *Reduction in D3.* The entries of the infinite matrix have commutators of rank at most two, and $D_N$ acts entrywise. Points outside $S$ do not matter, because $KU^nf=0$ for $f$ supported in $\{a=0\}$, and $K^*U^{-n}g=0$ for $g$ supported in $\{b=0\}$. On atoms the integrand vanishes.

**Own proof of D2** (no Proposition D3, no singularity). Let $Jf=e_{-1}\bar f$. This is an antiunitary involution with $JUJ=U^*$ and $J(\cdot,1)1J=(\cdot,e_{-1})e_{-1}$; hence $JVJ=(I-2(\cdot,e_{-1})e_{-1})U^*=U^*(I-2(\cdot,1)1)=V^*$, and $J\alpha(V)J=\alpha(V)^*$ for $\alpha\in L^\infty(\nu)$. For $T=\alpha(V)$ we get $J(U^nTU^{-n})J=(U^{-n}TU^n)^*$, that is $W_N^+(T)=(JW_N^-(T)J)^*$. Let $W_{N_\nu}^-(T)\to Y$ weakly. Then $Y=y(U)$ and $(Jy(U)J)^*=\bar y(U)^*=Y$. So $W_{N_\nu}^+(T)\to Y$, and $D_N(T)\to0$. As $m(U)$, $b_j(U)$ commute with $U$, $D_N(X)=\sum_jb_j(U)D_N(\alpha_j(V))\to0$. ∎

**Own proof of D3** (no estimate of kernels; after the reduction and with $S$, $\gamma$, $\kappa$, $\eta$ as in the supplement). Let $E\subset S$ be a Borel set on which $1/\gamma$ is bounded, and $T=\mathbf 1_E\gamma^{-1}(U)\,X\,\mathbf 1_E$. $TU-UT$ has the antisymmetric kernel $\mathbf 1_E(x)\kappa(x,y)\mathbf 1_E(y)$. For the transposed operator $T^{\mathsf t}U-UT^{\mathsf t}=-(TU-UT)^{\mathsf t}=TU-UT$. So $T-T^{\mathsf t}$ commutes with $U$; it is a multiplication operator, equal to its transpose and to minus its transpose, hence $0$. From $T=T^{\mathsf t}$ we get $W_N^+(T)=W_N^-(T)^{\mathsf t}$, and all weak limit points are multiplication operators; so $D_N(T)\to0$. Since $D_N(T)=\mathbf 1_E\gamma^{-1}(U)D_N(X)\mathbf 1_E$, $\eta=0$ on $E$, and $S$ is a countable union of such sets. ∎ (This is the method of Bessonov and Kapustin 2015.)

**Numerical check** (`check_D.py`, random discrete measures with up to 25 atoms, $r\le5$): (D1), (D2), (D3), the trace formula, $JVJ=V^*$ and $J\alpha(V)J=\alpha(V)^*$ hold up to $2\cdot10^{-13}$; in the converse the rank is exactly $r+1$ for random data.

**Credits (required for the sheet).**
- *Truncated Toeplitz operators.* For $a_1=e_{-1}$, $b_1=f$, $a_2=e_{-1}\bar f$, $b_2=-1$ the function $\alpha_1$ is constant, and (D1) reads $X=g(U)+h(V)$. For finite-dimensional model spaces this is known: J. A. Cima, W. T. Ross and W. R. Wogen, *Truncated Toeplitz operators on finite dimensional spaces*, Oper. Matrices 2 (2008), 357–369, Theorem 1.18 (every truncated Toeplitz operator is $p(U_{\alpha_1})+q(U_{\alpha_2})$ for two Clark operators; text opened). They refer to Section 12 and Theorem 7.1 of D. Sarason, *Algebraic properties of truncated Toeplitz operators*, Oper. Matrices 1 (2007), 491–526, for the origin.
- *D2.* The commutator of $\alpha(V)$ is antisymmetric up to the multiplier $e_1$, so D2 for one term is also contained in Bessonov–Kapustin 2015, Theorem, part 1; bounded functions of a perturbation of rank one were used by Kapustin (R3 above).
- Theorem D for arbitrary finite rank and arbitrary singular $\mu$ is **new as far as I can tell**; it is elementary.

**Wording.** Replace "the counterexamples come only from sums in which singularities of the single terms cancel" by the exact statement: "for every counterexample at least one of the functions $m,b_j,\alpha_j$ in (D1) is unbounded". (In the example of Theorem B the functions $a_j$, $b_j$ of the commutator are bounded.)

**Effect on Section 8.** Question 1 gets a second, explicit answer for finite rank and simple spectrum. Corollary D1 asks for the existence of a function $m$, so it is no testing condition; question 4 stays open for $r\ge2$, and I still recommend "partial".

**Accepted wording for the sheet** (as (iv) in Part A or at the end of Part C):

```latex
\textbf{A formula for commutators of finite rank.} Let $\mu$ be a singular probability measure on $\mathbb T$, let $U$ be the
multiplication by $z$ on $L^2(\mu)$, $V=U-2(\cdot,\bar z)1$, and let $\nu$ be the spectral measure of the unitary operator $V$ and of the
vector $1$. Let $\Phi:L^2(\nu)\to L^2(\mu)$ be the unitary operator that maps $1$ to $1$ and the multiplication by the variable to $V$, and
$\alpha(V)=\Phi\alpha\Phi^*$ for a function $\alpha$. If $X$ is bounded and $XU-UX=\sum_{j=1}^r(\cdot,a_j)b_j$, then
\[
Xp=(X1)\,p+\sum_{j=1}^rb_j\cdot\alpha_j(V)p\qquad\text{for all trigonometric polynomials }p,
\]
where $\alpha_j=\overline{\Phi^*A_j}\in L^2(\nu)$ and $A_j=\tfrac12za_j-(za_j,1)1$. Conversely, if a bounded $X$ has on trigonometric polynomials the form $m(U)+\sum_{j=1}^rb_j(U)\alpha_j(V)$ with $m,b_j\in L^2(\mu)$ and
$\alpha_j\in L^2(\nu)$, then $\operatorname{rank}(XU-UX)\le r+1$. So the bounded operators that commute with $U$ up to an operator of finite rank
are exactly the bounded finite sums of products of a function of $U$ and a function of $V$. If the functions $m$, $b_j$, $\alpha_j$ are all bounded, then $W_N^--W_N^+\to0$ weakly; hence for every
counterexample to Kapustin's conjecture at least one of them is unbounded. For truncated Toeplitz operators on finite-dimensional model
spaces such a decomposition is due to Cima, Ross and Wogen.
```

## 11. Supplement E: the classical Cantor measure

**Verdict: Theorem E is VALID.** No step needs a change. New as far as I can tell.

**Reduction to $X^{\mathsf t}=-X$.** $U^nX^{\mathsf t}U^{-n}=(U^{-n}XU^n)^{\mathsf t}$, so $D_N(X^{\mathsf t})=-D_N(X)^{\mathsf t}$, and $Y^{\mathsf t}=Y$ because $Y$ is a multiplication operator. The antisymmetric part has the same limit $Y$. Correct.

**Step 1.** $Q_\ell$ is a direct sum of blocks, so $\|Q_\ell\|\le\|X\|$. (E2) holds for $n\ge\ell>j$, because $\varphi$ is constant on the cells of level $\ell-1$ and commutes with $Q_\ell$.

**Step 2, the attack points.**
- *The function $q$.* For $t=1+\sum d_m3^{-m}$ the integer next to $3^it$ is congruent to $d_i$ modulo 3 (for $i=0$ it is 1). The $3^i+1$ jumps lie in $3^{-i}(\mathbb Z+\frac12)\subset3^{-n}(\mathbb Z+\frac12)$, because $3^{n-i}$ is odd.
- *Count of the exceptional pairs.* An interval that meets the $\varepsilon$-neighbourhood of a jump $t_0$ has its centre at $t_0\pm\frac12\cdot3^{-n}$ or $t_0\pm\frac32\cdot3^{-n}$. The balanced ternary representation is unique. Next to $t_0$ the digits $d_{i+1},\dots,d_n$ are $(1,\dots,1)$, $(1,\dots,1,0)$, $(-1,\dots,-1)$ or $(-1,\dots,-1,0)$, so at most one of them is $0$. With at most $i$ zeros among $d_1,\dots,d_i$ this gives at most $4(3^i+1)2^{i+1}$ pairs for each $v$, uniformly in $n$ and $\ell$.
- *$3^{n/4}$ against $2^{-n}$.* Each pair contributes at most $2^{-\ell-n}\|R_\ell\|\sup|\varphi|$, and there are $2^{\ell-1}$ words $v$; so the sum is at most $C_i2^{-n}\|R_\ell\|\sup|\varphi|$. Since $\|\Theta'\|_2^2\le C_i\varepsilon^{-1}$, $\|\hat\Theta\|_{L^1}\le C_i3^{n/4}$, and $3^{1/4}<2$. (In fact $\|\hat\Theta\|_{L^1}$ grows only like $n$.) The order of the limits is right: $\ell\to\infty$ for fixed $n$, where Lemma C applies to a fixed $\Theta$, then $n\to\infty$.
- *(C2) for a constant.* If $\Theta(\frac\cdot r)$ is equal to $d_i$ on all differences between two cells, then $P_w\Theta_r[Q_\ell]P_{w'}=d_iP_wQ_\ell P_{w'}$: clear for Hilbert–Schmidt operators, in general by weak density as in (C2).

**Step 3.** $D=1,-1,0$ on the unit intervals around $3k+1$, $3k+2$, $3k+3$. The product is $\Gamma(\frac16)\Gamma(\frac56)/\Gamma(\frac12)^2=2$, so $S_m\to\log2$.

**Step 4.** For fixed $m$ and $n\to\infty$ (E3) is used for the finitely many $i<m$ only, and $B_n\to0$; so $T_m(n)\to\frac{\mathbf i}{2\pi}S_m\int y\varphi\,d\mu$. Bessel's inequality is used for fixed $k$, with the orthonormal functions $2\tilde\omega_{k+m}$ and $\|H_k\|\le2\|X\|$; the bound $\|X\|^2\sup|\varphi|^2$ does not depend on $k$ and $L$. For fixed $L$ the sum is finite, so $k\to\infty$ may be taken first; then $L\to\infty$ gives a contradiction unless $\int y\varphi\,d\mu=0$. Correct.

**Numerical check** (`check_E.py`): $S_{13}=0.693148$. Exact enumeration of all digit strings for $i\le3$, $n\le9$: no wrong value of $D$ outside the exceptional strings; the number of exceptional pairs (for open neighbourhoods) is $2\cdot4^i$ for every $n$. $2^{-n}\|\hat\Theta\|_{L^1}$ decreases. The identities of Steps 1 and 4 hold for a random antisymmetric matrix on $2^9$ points up to $10^{-17}$.

**A consequence that the supplement does not state (mine, not checked by anybody else).** *The necessary condition of Theorem C is not sufficient.* It holds for the classical Cantor measure with $E=\mathbb T$, although by Theorem E the two limits never differ. Proof: let $1<K\le3$ (this is enough) and $t=3^\ell r\in[\frac12,\frac32)$. The interval $(t,Kt)$ contains an interval of length $c(K)$ that lies in $[\frac12,\frac32]$ or in $[\frac32,\frac92]$. These are the sets of the scaled distances $3^\ell|x-y|$ of the pairs whose first difference is at the place $\ell$ or $\ell-1$, and every point of them occurs. So there are $n=n(K)$ and, in every cell $C_v$ of level $\ell-1$ or $\ell-2$, two cells $C_w$, $C_{w'}$ of measure at least $2^{-n}\mu(C_v)$ with $r<|x-y|<Kr$ for all $x\in C_w$, $y\in C_{w'}$. Since $\mu(B(x,r))\le C\mu(C_v)$, all $x\in C_w$ satisfy $\mu(B(x,Kr))>(1+c'(K))\mu(B(x,r))$. If $\mu(A)>0$, then for small $r$ most of $A$ lies in cells $C_v$ that are almost filled by $A$, so $A$ contains a fixed part of these points. ∎ This answers the question in Section C4 of `supplement_C.md` in the negative.

**Accepted wording for the sheet** (it replaces the text C6 of `supplement_C.md`):

```latex
\textbf{When can the two averaged wave operators differ?} Suppose that $W_N^-$ and $W_N^+$ converge weakly to different limits for some
bounded $X$ on $L^2(\mu)$. Then $\mu$ has neighbours at all scales: for every $K>1$ there is $\varepsilon>0$ with
\[
\liminf_{r\to0}\,\mu\{x\in\operatorname{supp}\mu:\ \mu(B(x,Kr))>(1+\varepsilon)\mu(B(x,r))\}>0 .
\]
Let $0<\lambda\le\frac13$ and let $\mu$ be the law of $\sum_{i\ge1}\omega_i\lambda^i$ with independent $\omega_i\in\{0,1\}$,
$P(\omega_i=1)=\frac12$; for $\lambda=\frac13$ this is the classical Cantor measure. Then Kapustin's conjecture fails on $L^2(\mu)$ for commutators
of rank three, but whenever both averaged wave operators exist for a bounded $X$ on $L^2(\mu)$, they coincide. For $\lambda<\frac13$ the
displayed condition fails. For the classical Cantor measure there is another obstruction: if the limits were different, $X$ would
move the sum of the digits by a fixed mean amount on every scale, which is impossible for a bounded operator.
```

If this is recorded, the last item of the list "Open" reads: "For which $\mu$ is there a bounded $X$ for which both averaged wave operators exist and differ, for example for the homogeneous Cantor measures with $\frac13<\lambda<\frac12$?" My recommendation "partial" does not change.

