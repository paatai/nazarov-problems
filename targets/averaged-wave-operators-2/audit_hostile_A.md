Curated by Paata Ivanisvili

# Hostile audit A: averaged wave operators, second pass (N013)

Audited: `constructor_A.md`, md5 cf789aa6bf67470e4f9640b16f43627b (05:54 PT, 22 December 2026), and `supplement_B3.md`, md5 f7c6dbb23d817f5ea8924e38cbeea96d (06:10 PT). Also read: the sheet, `blind_statements_A.md`, `SKETCH.md`, `MAIN_READY.txt`, the outputs in `code_A/`. No other `blind_*` file was opened. Report begun 05:57 PT, final version 06:32 PT. My code: `code_audit_A/`.

Notation as in the target: $D_N=W_N^--W_N^+$; (c) is the condition $\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A: (a) ⟺ (b) ⟺ (c) ⟺ (d) | **VALID** |
| Corollary A′ (two unitary operators) | **VALID** |
| Corollary A″ (i), (ii) (examples of both kinds) | **VALID** |
| Theorem B (past → I, future → 0; rank $q\in\{3,4,5\}$ and every $r\ge q$) | **VALID** |
| Remark 6.2 (every rank $r\ge5$ in Theorem A) | **VALID** |
| Section 11.4 (rank two, model case) | **VALID**; known (Bessonov) |
| **Supplement, Theorem B₃ (every rank $r\ge3$, same measure)** | **VALID** (Section 4) |

No proof needs a change. Two small text corrections are in Section 6. Items (a) and (b) of the list "Open" on the sheet are settled: (a) in the negative, with an exact criterion for finite rank; (b) in the affirmative, with the optimal rank. The source has no fixed target, so the status of N013 stays **partial**.

## 2. Theorem A, line by line

**Section 3.** (3.1), the kernel $-e^{-i(x+y)/2}k\,G_N(x-y)$ of $D_N(\mathrm{Op}(k))$, both inequalities (3.2) and (3.3) are correct. Under $x\mapsto x+2\pi$ both $G_N$ and $e^{-i(x+y)/2}$ change their sign, so the kernel is well defined on the circle.

**(c) ⟹ (d) ⟹ (a).** Lemma 4.1: for $x,y\in F$ with $2r\le|x-y|\le(K-1)r$ two disjoint balls of positive measure would have total measure at most $\frac32$ of the smaller one. Lemma 4.2: the Fourier series argument gives $\sum|\hat\beta(l)|\le CN/c$; correct also for $N/c<1$. Final estimate: $4\varepsilon$ from the block diagonal part, $8\varepsilon+4C/c$ from the rest. Atoms are allowed.

**(b) ⟹ (c), construction for an arbitrary measure that violates (c).**
- *5.1.* An absolutely continuous part gives an example of rank one. The passage to $\mu_s$ uses $\mu_d(B)/\mu_s(B)\to0$ at $\mu_s$-almost all points; correct.
- *Lemma 5.1.* The residue classes modulo 4 fit on the circle because $M_j$ is even. The claim on arcs with $|I|\le3s_j/q$ uses $|I|<r_j$ and $B(x,2r_j)\subset J$ for $x\in J^*$; both hold for $8r_j\le s_j\le16r_j$, $q>48$. The light arcs disappear exactly because $\mu$ is singular.
- *(5.2)* and *Lemma 5.2.* Correct. The separation in the theorem of Montgomery and Vaughan is $s/\pi$, so the matrix norm is at most $\frac\pi{2s}$. No relation between the masses is used.
- *Lemma 5.3.* The sign argument gives probability at least $\frac14$ at every point of $B_J$; with (5.3) the mean is at least $2\delta_1-o(1)$. In (F3) the distance of the supports in one arc is at least $\frac38\eta s$.
- *Lemma 5.4.* The mean of the diagonal terms cancels because of the random exchange $o_K$; the second moments are at most $C\max_K\mu(K)$. In (J4) the main term is at least $\eta^2\delta_1/\pi^2$, since $\frac\pi2>1$.
- *Lemma 6.1.* $Tf+Sf=h(f-\Lambda f)+\varrho$. $S'f$ is a fixed Hilbert–Schmidt operator applied to $h_i'\rightharpoonup0$. The order of the limits (first $j$, then $i$) is respected, and $C_0$ depends on $\eta$ only.
- *6.2, gluing of infinitely many scales.* (P1)–(P5) can be satisfied one after the other: (P1), (P3) by Lemma 6.1 for finitely many vectors (relatively compact sets), (P2) by (F2), (J2), (P4) by (3.3) and the bound $\frac{\pi^2}{Nd^2}$, where $d$ depends on $j_m$ only.
- *6.3, boundedness and exact form.* The Cotlar–Stein sums converge. I expanded (6.5) again: the terms $t=t'$ give $\sum_lb_l^0(x)a_l^0(y)$, the pairs $(2l-1,2l)$ give exactly the kernels of $S_l$ and $S'_l$, and the other pairs are absolutely summable in the Hilbert–Schmidt norm. $c^{[m]}$ and $b^{[m]}\cdot a^{[m]}$ converge in $L^2(\mu)$, so (6.6) holds and the rank is at most $2+3$.
- *Averages.* At $N=N_m$ the stages before $m$ contribute $2^{-m}$ by (P4), the later ones $2\cdot2^{-l}$ by (P3), and stage $m$ contributes at most $-c_1$.

**Corollaries.** A′: the splitting into $\mu_1',\mu_2',\mu_{12}$ and the vanishing for mutually singular parts are correct; (c) does not change if $\mu$ is replaced by an equivalent measure, as it must be. A″ (i): intervals of length at most $\varepsilon/N$ with gaps at least $c/N$. (ii): the maximal function bound with the factor 11 and the telescoping sum are correct.

## 3. Theorem B, line by line

- *Section 7.* (7.1) and (7.2), the reduction $k=(\Delta a_0)^2+2\Delta a_1\Delta g$ with rank at most five, (7.5). $\mu$ has no atoms, because $x$ is injective, and it is singular.
- *Lemma 8.1.* I derived (8.3) and each of the five terms again, for even and odd $\ell$ and for $m<j$, $m=j$, $m>j$. The value $2/\delta$ of $p_{\ell\ell}$ for even $\ell$ occurs only together with a factor $\delta^2$ or smaller. The diagonal is $2\kappa_m^{-1/2}$ for odd $m$ and comes from $\ell=m-1$ for even $m$.
- *8.2–8.4.* Existence by a Neumann series; the locality with the weight $\delta^{m/2}+\epsilon$ is correct, and only words of even length are compared.
- *Lemma 9.1.* The paraproduct $((\mathbb E_{m-1}f)(s_n)_m,h_m)$ vanishes for $m\le n$, and the pairs with $\ell(\omega,\omega')>m$ vanish by antisymmetry. The constant does not depend on $n$.
- *Section 10, limit along all $N$.* (10.2), the replacement of $G_N$ (total error $C\log(N+1)/N$) and the normalization in (10.3) are correct. The renewal theorem gives convergence for real $N\to\infty$, hence for the full sequence, not only for a subsequence; the constants $c_L$ form a Cauchy sequence. The even levels contribute $\frac12+O(\delta)$ to $c\,\mathbb E\xi_1/\pi$ and the odd ones $O(\delta)$, so $c>0$.
- *10.3.* Every weak limit point $Y$ of $W_N^-$ is a multiplication operator, so $Y^{\mathsf t}=Y$ and $2Y=ic\,I$.

## 4. The supplement: Theorem B₃ (separate verdict: VALID)

- *Decomposition.* $k_3=c'-c+p(q'-q)$ has the symmetric part $-\frac12\Delta p\Delta q$ and the antisymmetric part $-S$. (S.1) holds, because $s_0\frac\delta{\sqrt2}=2$.
- *Lemma S.2, even $\ell$.* The error at $m=\ell$ is $C\delta^2\nu(\nu\delta^2+\delta^2)\le C\delta^2$ for $\nu=\delta^{-1}$. The remaining cases give at least the stated powers.
- *Linearization.* $\sigma_m\theta_m=\frac12$, so the factor for even $m$ is $1-4\sigma_m\theta_m=-1$, and $\mathsf M_0$ is invertible with $\|\mathsf M_0^{-1}\|\le1$. The fixed point argument and the locality with $\mathsf B(g^u+g^{u'},h)$ are correct.
- *(S.4).* The terms with $P_{\ell-1}$ cancel completely, also those with $j>\ell$.
- *Proposition S.3.* I checked all entries of (S.9). For $i=m-1$ the exponent is 2, which is enough. The constant in (S.9) is absolute, so one $\delta$ suffices, although $\sup|\psi_m|\le C_\delta$. In (S.7) the telescoping uses $\mathbb E_{\ell-2}e_\ell=0$, which follows from (S.6).
- *Lemma S.4.* For $l=m$ the cells below level $m$ give $-\int f_mh_m(s_m)_m\,dP$, because $\mathbb E_ms_n=0$ for $n>m$.
- *Proposition S.5.* $U^nX_aU^{-n}-X_a$ has the kernel $\mathcal K_a(e^{int}-1)$ for all $n\in\mathbb Z$. The terms with $s_j$ cancel. $\{n_N=n\}$ depends on the first $n$ digits, so only $(s_n)_n$ matters. Both sums in (S.12) fall under the renewal theorem.
- *Cross-check with the literature.* The commutator of $X_a$ has an antisymmetric kernel, so $D_N(X_a)\to0$ also follows from Bessonov–Kapustin, Theorem, part 1. The commutator of $X_s$ has a symmetric kernel, and part 2 (convergence of $W_N^-+W_N^+$) agrees with (S.2).
- *Rank.* At most three by (S.11), at least three by Bessonov's theorem. The Hilbert–Schmidt correction gives every $r>3$, because $L^\infty(F_1)$ and $L^\infty(F_2)$ have infinite dimension.

## 5. The attack points

| Point | Result |
|---|---|
| (b) ⟹ (c) for arbitrary masses | no hidden regularity of $\mu$; masses may differ by any factor |
| Weak limits along all $N$ | Theorems B and B₃: yes. Theorem A claims only that $D_N(X)\not\to0$ |
| Bessonov 2012, Theorem 1 (source opened) | singular $U_1,U_2$, rank at most two, every regular averaging: $D_N\to0$. No conflict |
| Bessonov–Kapustin 2015 (source opened) | both parts of their theorem agree with Theorems B and B₃. The kernels here are not antisymmetric up to a multiplier; otherwise $D_N\to0$ |
| Kapustin 2012 (rank two, no limit, every $U$ with a singular continuous part) | no conflict: under (c) both averages can oscillate, but together |
| Kapustin 2015, Theorem 1.1 (existence of $X$ ⟺ uniformly bounded regularized operators) | confirmed numerically for both kernels |
| Degenerate cases | atoms, absolutely continuous parts, $\mu_{12}=0$, rank 0: covered |

**Three observations of mine (not checked by anybody else; not needed).**
- **O1.** The proof of (c) ⟹ (a) is uniform: under (c), $\sup_{\|X\|\le1}|(D_N(X)f,g)|\to0$ for fixed $f,g$. This supremum is the trace norm of the kernel $\frac{2}N\sum_{n\le N}\sin n(x-y)\,f(y)\overline{g(x)}$ on $L^2(\mu)$, so the criterion can be tested without any construction.
- **O2.** "In measure" cannot be replaced by "almost everywhere": *if the ratio tends to 1 for $\mu$-almost every $x$, then $\mu$ is purely atomic.* Proof: otherwise, by Egorov's theorem, there are $r_0>0$ and a compact set $F$ of positive measure without atoms with $\mu(B(x,4r))\le\frac32\mu(B(x,r))$ for $x\in F$, $r\le r_0$. If $x\ne y$ are points of $F$ and $r=\frac12|x-y|\le r_0$, then $B(x,r)$ and $B(y,r)$ are disjoint and lie in both balls of radius $4r$, a contradiction as in Lemma 4.1. So $F$ is finite and $\mu(F)=0$, a contradiction. ∎
- **O3.** There are Rajchman measures of both kinds. The second example of Part B violates (c). *A singular Rajchman measure with (c):* the law of $\sum_j\xi_j\lambda^j$, $\lambda=\frac25$, with independent $\xi_j\in\{0,1\}$ and $\eta_j=P(\xi_j=1)=\frac12(\log(j+9))^{-1/2}$. Proof: (d) follows as in A″ (i), because sums that first differ at $j_0$ have distance at least $\frac13\lambda^{j_0}$. Let $\lambda^{-k}\le n<\lambda^{-k-1}$. Then $|\hat\mu(n)|^2\le\exp(-\sum_{j\le k}\eta_j(1-\cos n\lambda^j))$. Write $n\lambda^j/2\pi=m_j+\varepsilon_j$ with $m_j\in\mathbb Z$, $|\varepsilon_j|\le\frac12$. If $|\varepsilon_i|<\frac1{10}$ for $i=j,j-1,\dots,j-L$, then $2m_{i-1}=5m_i$, so $2^L$ divides $m_j$; and $m_j\ne0$, because $n\lambda^j/2\pi\ge\frac1{2\pi}$. Hence $L\le\frac43(k-j+1)$. So at least $c\log k$ indices $j\le k$ have $|\varepsilon_j|\ge\frac1{10}$, and $|\hat\mu(n)|^2\le\exp(-c'\eta_k\log k)\to0$. ∎

## 6. Fixes

**Required (text only).**
- **F1.** `constructor_A.md`, "Status", item 2: "just as for the Riesz projection and Lebesgue measure" has the wrong orientation. For the Riesz projection $P_+$ the averages of the past tend to $0$ and those of the future to $I$ (this is what Section 5.1 of the same file says). Write "just as for $I-P_+$, $P_+$ the Riesz projection, and Lebesgue measure".
- **F2.** Section 10.2: the quoted form of the renewal theorem is for functions on $[0,\infty)$; $\Phi_L$ lives on $\mathbb R$. Add "for directly Riemann integrable functions on $\mathbb R$ this follows from Blackwell's theorem in the same way". The same holds for S5.

**Recommended.** In the literature list add V. V. Kapustin, *Cauchy-type integrals and singular measures*, St. Petersburg Math. J. 24 (2013), 743–757 (rank two, truncated Toeplitz operators; no overlap; text opened). Give credit for the expectation that is refuted: Kapustin 2010, p. 50, expected that the two averaged wave operators coincide whenever both exist (quoted from our paper on Part B; I did not open this source).

## 7. Novelty

**New as far as I can tell:** Theorem A with its corollaries, Theorems B and B₃. Known: rank at most two; the tools (Hilbert's inequality for separated points, Cotlar–Stein, the $T1$ argument, the renewal theorem).

Searches of 22 December 2026: ten arXiv queries (averaged wave operators; wave operators and singular spectrum; singular unitary operators and commutators; almost intertwining; the authors Bessonov and Kapustin); works that cite Kapustin 2010 (7 works, all known to us or unrelated), Kapustin 2012 (one of five seen), Bessonov 2012 (four works in one index, list not retrievable), Bessonov–Kapustin 2015 and Kapustin 2015 (none); three web searches, one of them for the condition (c). In the theory of tangent measures the ratio in (c) is used with almost everywhere convergence; compare O2.

## 8. Numerics (evidence only)

| Script | Result |
|---|---|
| `check_trace_criterion.py` (O1, exact worst case over all $X$) | binary digits with $P(\xi_j=1)=p$: from 2.00 ($p=\frac12$) to 0.13 ($p=0.001$); Cantor measure: 1.45 or more for all tested $N=3^2,\dots,3^7$; Lebesgue measure: 2.00; twelve atoms: tends to 0 |
| `check_one_stage.py` (Section 6, masses with ratios up to $10^{19}$) | norms of $T,S,S'$, $Y$ at most 2.1; $\|Yf\|$ is 4 to 7 times smaller than $\|Tf\|$ when $\mu(J)/s$ is large and $\max\mu(K)$ is small; the form of $D_N$ in (J4) is about 0.43 times the mass of $G$ |
| `check_trees.py` (Theorems B, B₃, depth up to 8, $\delta=0.3,0.1,0.03$) | equations solvable; norms at most 1.1 and 1.2; the kernel of B₃ has exactly three nonzero singular values; logarithmic means of $D_N$ divided by $\pi$: 0.539, 0.513, 0.504 (theory $\frac12$) and $-0.270,-0.257,-0.252$ (theory $-\frac14$) |
| `check_all_N.py` (renewal sums, $\log N$ up to 3040) | the oscillation decreases for incommensurable ratios, slowly; for equal ratios it stays. So the irrationality in 7.1 is essential |
| `check_kapustin2015.py` | the regularized norms are at most 1.21 for all tested $\varepsilon$ and depths up to 10 (B) and 8 (B₃); for the control kernel without the cancellation $X1=0$ they grow with the depth |

## 9. Accepted wording for the sheet

Head, addition to (B): "The conjecture holds for the multiplication by $z$ on $L^2(\mu)$ if and only if $\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$; for every rank $r\ge3$ both averaged wave operators can exist and be different."

```latex
\subsection*{C. For which spectral measures is the conjecture true, and can both averaged wave operators exist and differ?}
Let $\mu\ne0$ be a finite measure on $\mathbb T$ and let $U$ be the multiplication by $z$ on $L^2(\mu)$. $W_N^\pm$ are the averages of
Section~\ref{sec:prev} with $U_1=U_2=U$, and $B(x,r)$ is the open arc of length $2r$ with the centre $x$.
\begin{quote}
\textbf{Criterion.} The following are equivalent:
(a)~$W_N^--W_N^+\to0$ in the weak operator topology for every bounded $X$ on $L^2(\mu)$;
(b)~the same for every bounded $X$ with $\operatorname{rank}(XU-UX)\le5$;
(c)~$\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$.

For two unitary operators $U_1,U_2$ on separable spaces with scalar spectral measures $\mu_1,\mu_2$ the same equivalence holds for
$X:\mathcal H_1\to\mathcal H_2$ and $\operatorname{rank}(XU_1-U_2X)\le5$, if $\mu$ in (c) is replaced by the restriction of $\mu_1+\mu_2$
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
So not every unitary operator with a nontrivial singular continuous part admits an $X$ as in the first statement of Part~B: if its
spectral measure satisfies (c), there is no such $X$ of any rank. If a singular measure does not satisfy (c), there is an example whose
commutator has rank three, four or five. Kapustin expected that the two averaged wave operators coincide whenever both exist
\cite[p.~50]{Ka10}; this is false for every rank $r\ge3$.

\noindent\emph{Outline of the proofs.} At the scale $1/N$ only pairs of points at distances comparable with $1/N$ matter for
$W_N^--W_N^+$. Under (c) there are almost none: up to a small part $\mu$ consists of clusters that are much shorter than $1/N$ and whose
distances are much larger than $1/N$; both averages reproduce the part of $X$ inside the clusters, and the rest is averaged out. If (c) fails,
there are arbitrarily small scales $s$ at which a fixed part of $\mu$ lies in intervals $J$ of length $s$ that split into two separated
parts of comparable measure. The kernel $b(\zeta)a(z)/(z-\zeta)$ with $b=\sum_J\pm(s/\mu(J))^{1/2}\mathbf 1_{B_J}$ and
$a=\sum_J\pm(s/\mu(J))^{1/2}\mathbf 1_{A_J}$ defines a bounded operator for every $\mu$, by Hilbert's inequality. Its values on constants are cancelled
by two further pairs of functions, which are small, because Cauchy integrals of small functions can be large for a singular measure. So
infinitely many scales can be added by the Cotlar--Stein lemma, with a commutator kernel
$c(z)-c(\zeta)+\sum_{i=1}^3b_i(\zeta)(a_i(z)-a_i(\zeta))$. For the last statement $\mu$ lives on a self-similar Cantor set
with two incommensurable contraction ratios. The commutator kernel is $c(z)-c(\zeta)+p(\zeta)(q(z)-q(\zeta))$, where $p,q,c$ solve
equations that make the values of the operator on constants small, and by the renewal theorem the averages have limits without oscillation.
```

"What this says about the question": after "exactly one of the two averaged wave operators exists" add "or that both exist and are different; for finite rank the asymptotic equality holds for all $X$ exactly for the measures with (c)".

"Open" (new list): "(a) Does every singular measure that does not satisfy (c) admit an $X$ with a commutator of rank three for which $W_N^--W_N^+$ does not tend to zero? By Part~C rank five is enough, and by Bessonov's theorem rank two is not. (b) Testing conditions, or other conditions on the spectral measures, for the existence of a bounded $X$ with $XU_1-U_2X=\sum_{j=1}^r(\cdot,a_j)b_j$, for singular $U_1,U_2$ and $r\ge2$."

Do not write that the question of the source is answered, that rank three suffices for every measure without (c), or that the examples of Part C can be taken with $X=I$ (the coupling in Part A gives only the compressions of the averages).

## 10. For the record: statements that become outdated

- Sheet N013: list "Open", items (a) and (b); the paragraph "What this says about the question"; head line. `problems.yaml`, N013, end of `our_status`.
- `paper/almost-intertwiners-singular/main.tex` (final, version 1.1), Section 1.5: both questions of the list (lines 152 and 153) are answered, the first in the negative, the second in the affirmative; line 116 ("it may happen that exactly one …") is still true, but incomplete. Its `STATUS.md` says that the two questions are still open. A dated note would be enough.
