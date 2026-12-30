Curated by Paata Ivanisvili

# INTEGRATION — target `positivity-volume-smooth` (problem N084, part (b), smooth metrics; 29 December 2026, PT)

Summary: new paper `paper/positivity-volume-smooth` (Parts I and II merged), new version of the sheet N084 (new Theorem 3; the former Theorem 3 is now Theorem 4), one sentence for the sheet N086. Verdicts and credits: `AUDIT.md`. All files are in `exchange/integration/n084b/` with the paths of the repository. The status of the problem is not decided here; the proposal below keeps "partial".

## (a) Proposed fields in `problems.yaml`

### N084

`our_status` (complete new field):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: part (b), on eigenfunctions in dimension n ≥ 3. (1) Real-analytic metrics: on a compact real-analytic Riemannian manifold, for every eigenfunction with eigenvalue λ and every geodesic ball D whose concentric half meets {f > 0}, the set {f > 0} fills at least the fraction a(log λ)^(1−n) of D; the order is sharp on the round sphere (new as far as we can tell, searches up to 22 December 2026). (2) Smooth metrics (29 December 2026): the logarithmic bound is false in every dimension n ≥ 3. Every neighbourhood of the round metric on S^n in the C^∞ topology contains a smooth metric with eigenfunctions f_j, eigenvalues λ_j → ∞, and metric balls D_j of radius comparable to λ_j^(−1/2), centred at zeros of f_j, in which {f_j > 0} fills at most the fraction λ_j^(−c), with c = c(n) > 0. New as far as we can tell (searches up to 29 December 2026); the method comes from two unrefereed manuscripts of September 2026 on Yau''s conjecture (see N086). (3) For every smooth metric the fraction is at least a(log λ)^(−n) λ^(−(n−2)/4); the best earlier bound was λ^(−(n−1)/2) (Mangoubi 2008). So the optimal bound for the class of all smooth metrics lies between two negative powers of λ, in contrast to dimension two. Part (a), on harmonic functions, is solved in the literature: Z. Wang, preprint of 22 September 2026 (unrefereed; automated assistance disclosed by the author), Theorem 1.6 and Proposition 6.6; proof checked independently twice by this project. If u is harmonic in a ball of ℝⁿ, n ≥ 3, with u(0) = 0 and doubling exponent β, the positivity set has relative volume at least c_n (log(3 + β))^(1−n), and the order is sharp. The priority for part (a) is Wang''s; our proofs of it are later (21 December 2026) and use no statement of the preprint. Open: the optimal exponent for smooth metrics; given or generic smooth metrics and classes between real-analytic and smooth; balls that are large compared with the wavelength'
```

`short_title` (complete new field):

```yaml
  short_title: 'How small a part of a ball can the positivity set of a Laplace eigenfunction fill, dimension n ≥ 3: at least a(log λ)^(1−n) for real-analytic metrics (sharp); for smooth metrics a negative power of λ can occur'
```

`status_refs`: keep the present entries (with the entry on Sogge and Zelditch proposed in `targets/centres-revolution-positivity/INTEGRATION.md`) and add

```yaml
  - label: 'B. Georgiev, M. Mukherjee, Calc. Var. Partial Differential Equations 58 (2019) — report the belief that the volumes of the positivity and the negativity set in a ball are comparable up to λ^(−ε); false for smooth metrics in dimension n ≥ 3 by our result'
    url: https://doi.org/10.1007/s00526-019-1541-0
    locator: §4.3.3
  - label: 'Smooth counterexamples to Yau''s nodal upper bound in dimensions three and four; Power-law violations of Yau''s nodal upper bound (two manuscripts without named human authors, 6 October 2026; preprints; automated assistance disclosed by the authors) — the method behind our examples for smooth metrics'
    url: https://doi.org/10.83295/duty-da3s
    locator: §§2–6; second manuscript DOI 10.83295/pfjx-26d3, §§3–5
```

`papers`: `positivity-volume-analytic`, `positivity-volume-smooth`. `target`: at present `positivity-volume-analytic`; the new targets are `positivity-volume-smooth` (Theorem 3) and `centres-revolution-positivity` (Theorem 4). `keywords`, to be added: smooth metrics; counterexamples; complex waves; small-ball estimates. `progress`, `result`: unchanged ("partial").

### N086

No change of a field. One sentence for the sheet, see (e).

## (b) Dated lines for `catalog/openness/C2_nodal.md`

Block P034-Q4 (N084):

- 2026-12-29 (19:04 PT): status unchanged (PARTIALLY SOLVED (preprint)). **New own result on sheet N084 (Theorem 3; `targets/positivity-volume-smooth/AUDIT.md`; `paper/positivity-volume-smooth`): for smooth metrics the answer to the eigenfunction counterpart is not logarithmic.** For every n ≥ 3 every C^∞ neighbourhood of the round metric on S^n contains a smooth metric with eigenfunctions f_j, λ_j → ∞, and balls D_j of radius ≈ λ_j^(−1/2)/128 centred at zeros of f_j with Vol({f_j > 0} ∩ D_j) ≤ λ_j^(−c) Vol(D_j), c = c(n) > 0. With the lower bound a(log λ)^(−n) λ^(−(n−2)/4) (Theorem 4 of the sheet) the optimal exponent for the class of smooth metrics is between c(n) and (n − 2)/4. Nothing on this in the literature (searches of 29 December 2026); Georgiev and Mukherjee (Calc. Var. 58 (2019), §4.3.3) report the opposite expectation. Open: the exponent; given or generic smooth metrics; Gevrey classes; balls much larger than the wavelength.

Block P034-Q6 / P067-Q13 / P132-Q3 (N086), optional:

- 2026-12-29 (19:04 PT): status unchanged. The method of the two manuscripts for n ≥ 3 was used by this project for another question: smooth metrics on S^n, n ≥ 3, with eigenfunctions whose positivity set fills only a negative power of λ of balls at the wavelength scale (sheet N084, Theorem 3).

## (c) Files

All new or changed files are in `exchange/integration/n084b/` (same relative paths as in the repository).

| File | Change |
|---|---|
| `paper/positivity-volume-smooth/main.tex`, `main.pdf`, `STATUS.md` | new paper (31 pages), draft, paper audit pending |
| `paper/positivity-volume-smooth/reader_report_part1.md`, `reader_report_part2.md` | reports of two fresh readers on the first version of the text (all points carried out); not for the paper auditors before their own audit |
| `targets/positivity-volume-smooth/AUDIT.md`, `INTEGRATION.md` | new |
| `problems/N084-optimal-lower-bound-for-vol-u-0-in-terms-of-doub/problem.tex`, `problem.pdf` | complete new version; made from the version with md5 ef504d41f7d35999c2e407fb9f9ba540 |

The other files of the target (`constructor_*.md`, `audit_hostile_*.md`, `blind_*.md`, `BRIEF.md`) are in `exchange/targets/positivity-volume-smooth/`, not changed by me; they have to be copied to `targets/positivity-volume-smooth/`.

## (d) Not done, and points for the coordinator

1. **Paper audits.** The paper is a merged proof: it takes the shorter argument from the constructors and the blind reconstructions, so some steps are combinations that no earlier reader has seen in this form. STATUS.md lists these places (12 items) and what to attack first (12 items). Two fresh readers have read the merged text once and found no gap; two paper audits are still needed.
2. **The former Theorem 3 of the sheet is kept.** The task said that the block "smooth metrics, Theorem 3" has to be replaced. The old theorem is a *lower* bound, a(log λ)^{−n}λ^{−(n−2)/4}, valid for every smooth metric. The new theorem is an *upper* bound for special metrics. They complement each other and give c(n) ≤ α_n ≤ (n−2)/4. So the new block contains both; the old theorem is now Theorem 4, with its outline and credit unchanged. References to "Theorem 3 (smooth metrics)" in `targets/centres-revolution-positivity/AUDIT.md`, `INTEGRATION.md` and in the line of 29 December (16:10 PT) for the catalog mean the present Theorem 4.
3. **The lower bound has no paper.** Section 1.3 of the new paper mentions it and says that its proof will be published separately. If this is not wanted, there are two ways: an appendix of about five pages in the new paper (the proofs C1 and C2 of `targets/centres-revolution-positivity/blind_reconstruction_A.md`), or deletion of the last four sentences of the paragraph "Lower bounds for smooth metrics", of the half sentence in Section 18.2 (1), and nothing else.
4. **Reference in the task.** "Shiffman–Zelditch 2011" is C. D. Sogge, S. Zelditch, Math. Res. Lett. 18 (2011), 25–37.
5. **The two manuscripts of September 2026** could not be opened from this machine. Titles, dates and abstracts were checked in the DOI registry; the lemma numbers are those of the two checks of this project.
6. **Other places** where the text should be updated later: `README.md`, `REPORT.md`, `OPEN_STATUS.md` (new entry for the paper; N084 partial), Section "What remains open" of `paper/positivity-volume-analytic` and of `paper/local-asymmetry-sharp` (both say that for smooth metrics and n ≥ 3 the problem is open), and the last sentence of the abstract of `paper/positivity-volume-analytic`. I did not touch these files.
7. No git command that writes was used.

## (e) LaTeX blocks

### Sheet N086 (one sentence)

At the end of the list "What remains open" in Section 2, or after item (iii):

```latex
\item[(iv)] \emph{Another use of the method.} The method of \cite{AI34,AIpl} also gives, for every $n\ge3$, smooth metrics on $\mathbb S^n$, arbitrarily close to the round one, with eigenfunctions $f_j$, $\lambda_j\to\infty$, whose
positivity set fills at most the fraction $\lambda_j^{-c}$, $c=c(n)>0$, of balls of radius comparable to $\lambda_j^{-1/2}$ centred at zeros of $f_j$ (this project; sheet of problem N084, Theorem~3).
```

### Sheet N084, the new block

It replaces everything between (and including) the comment lines "BEGIN: smooth metrics, Theorem 3" and "END: smooth metrics, Theorem 3".

```latex
% ===== BEGIN: smooth metrics, Theorems 3 and 4 (29 December 2026; Theorem 4 is the former Theorem 3 of this sheet) =====
\textbf{Part (b), smooth metrics: a power of $\lambda$ is lost.} \emph{Theorem 3.} Let $n\ge3$. There is a number $c=c(n)>0$ with the following property. Every neighbourhood of the round
metric on $\mathbb S^n$ in the $C^\infty$ topology contains a smooth metric $g$ for which there are eigenfunctions $f_j$ with eigenvalues $\lambda_j\to\infty$ and metric balls $D_j$ centred at
zeros of $f_j$, with radii $\varrho_j$ such that $\varrho_j\sqrt{\lambda_j}\to\frac1{128}$, with
\[
\operatorname{Vol}(\{f_j>0\}\cap D_j)\ \le\ \lambda_j^{-c}\,\operatorname{Vol}(D_j)\qquad\text{for all }j .
\]
The metric is one fixed smooth metric, and the $f_j$ are exact eigenfunctions of it. An eigenfunction takes both signs near each of its zeros, so the balls $D_j$ are admissible in part~(b). Hence the bound of
Theorem~1 is false for smooth metrics in every dimension $n\ge3$, and so is every bound $a\lambda^{-o(1)}$. More precisely, let $\alpha_n$ be the infimum of all $\alpha\ge0$ such that for every closed smooth
$(M^n,g)$ the ratio in part~(b) is at least $a(M,g)\lambda^{-\alpha}$ for all $f_\lambda$, $\lambda\ge1$, and all admissible $D$. Then $\alpha_2=0$ by \cite[Thm.~1.4]{NPS}, while
\[
0<c(n)\ \le\ \alpha_n\ \le\ \tfrac{n-2}4\qquad(n\ge3)
\]
by Theorem~3 and by Theorem~4 below. The value of $\alpha_n$ is open. The number $c(n)$ that comes out of the proof is extremely small and was not computed. The metrics of Theorem~3 are round on an open set, so
they are not real-analytic, and there is no conflict with Theorem~1.

\emph{Proof in brief.} \emph{(1)~Envelopes.} Let $H$ be large. A complex wave $e^{HS}$ with $\nabla S\cdot\nabla S=0$ whose modulus touches $e^{H\varphi}$ from below at a given point exists, with a strict
inequality near the point, if and only if
\[
D^2\varphi(\nu,\nu)+D^2\varphi(v,v)>0\quad\text{for \emph{one} unit vector }v\perp\nu=\nabla\varphi/|\nabla\varphi|
\]
there (for the eigenvalue equation the inequality is similar). For $n=2$ this says that $\varphi$ is subharmonic. For $n\ge3$ it allows more.

\emph{(2)~Islands.} An \emph{island} is a compact set on whose boundary $\varphi$ is constant and outside of which $\varphi$ is larger. One island is made in a cube in which $\varphi$ is almost linear and has a
small positive second derivative $s_1$ in one direction orthogonal to $\nabla\varphi$: one adds the potential $as_1R^2((|x|/R)^{1/2}-1)$, smoothed and cut off, whose Hessian has a largest eigenvalue that is twice
the modulus of the smallest one. To prepare such cubes one adds a periodic function of $x\cdot e_2$, where $e_2$ is orthogonal to $\nabla\varphi$ and to an old good direction $v$; this is possible because
$n\ge3$. Then the rest of the cube is divided into small cubes, and the procedure is repeated. A potential, the sum of $|Q|s_Q^{-\varepsilon}\ell_Q^{-\varepsilon/14}$ over all cubes $Q$ of side $\ell_Q$ and quality
$s_Q$, does not increase. It follows that for every small $\tau$ there is a function on a fixed domain whose islands fill the domain up to a set of volume at most $C\tau^{c}$, with all derivatives controlled by powers
of~$\tau$.

\emph{(3)~A large parameter at the wavelength scale.} Let $w_N=\operatorname{Re}(x_1+ix_2)^N$ on $\mathbb S^n$ and $r=|x_1+ix_2|$. Inside a tube $\{r<t\}$ the envelope $N\log r$ of $w_N$ is replaced by the larger function
$N(\log t-1+(r/t)^{1/2})$. In coordinates $y=(y',y'')\in\mathbb R^2\times\mathbb R^{n-2}$ near a point of the sphere $\{r=0\}$, in which the wavelength is of order one, it equals
$\mathrm{const}+H|y'|^{1/2}$ with $H\asymp N^{1/2}$. Here the function of~(2) with $\tau=N^{-1/40}$ is inserted.

\emph{(4)~The function.} Let $U$ be the sum of $w_N$ outside the tube, of the functions $-N^{\Gamma}e^{\Phi_i}v_0$ on the islands, where $v_0>0$ is one positive solution near $\{r=0\}$ and $\Phi_i$ is the value of the envelope
on the boundary of the island, and of a random sum of localized waves below the envelope; at the saddle points of $\varphi$ the waves are replaced by corrected functions $e^{\beta Z-\varsigma Z^2/2}$,
$Z=x_e+ix_{e'}$. Then $U$ solves the equation up to a relative error $N^{-D}$ with $D$ as large as we like, it is negative on all islands, and $|U|+|\nabla U|\ge N^{-B}\cdot(\text{envelope})$ with $B$ independent of~$D$.

\emph{(5)~Exact eigenfunctions, one metric.} Because of the last inequality $U$ is an exact solution of an equation with a conductivity and a density that are very close to~$1$. Division of $U$ by a positive function close to~$1$ turns it into
an eigenfunction, with the same signs, of a metric that is as close to the given one as we like. A further small change makes the eigenvalue simple. Then the property persists for all nearby metrics, and nested neighbourhoods give one
metric for infinitely many eigenvalues.

\emph{Credit.} The method (envelopes with a strict inequality for second derivatives and corrugations that preserve it, random sums of complex waves, exact correction of the metric, a simple eigenvalue, nested neighbourhoods) is that
of two unrefereed manuscripts on Yau's conjecture \cite{CE26,PL26}, which are described on the sheet of problem N086. New are the islands and the iteration that fills a domain with them, the envelope $r^{1/2}$ near the sphere $\{r=0\}$, the waves at
the saddle points, the correction in all dimensions $n\ge3$, and the conclusion about signs. All steps are proved in full, and no statement of \cite{CE26,PL26} is used. Theorem~3 is new as far as we can tell (searches up to
29~December 2026). It contradicts what was expected: Georgiev and Mukherjee write that ``it is believed that the sets of positivity and negativity should have volumes which are comparable up to a factor of $1/\lambda^\epsilon$ for small
$\epsilon>0$'' \cite[\S4.3.3]{GM}; the same expectation is mentioned in \cite[\S3.1.2]{Muk}.

\textbf{Part (b), smooth metrics: a lower bound.} \emph{Theorem 4.} Let $n\ge3$ and let $(M^n,g)$ be a closed smooth Riemannian manifold. There is
$a=a(M,g)>0$ such that for every $\lambda\ge3$, every real $f_\lambda\not\equiv0$ with $\Delta_gf_\lambda+\lambda f_\lambda=0$ and every metric ball $D$ with
$\{f_\lambda>0\}\cap\frac12D\ne\varnothing$,
\[
\operatorname{Vol}(\{f_\lambda>0\}\cap D)\ \ge\ \frac a{(\log\lambda)^n}\,\lambda^{-(n-2)/4}\,\operatorname{Vol}(D).
\]
The best earlier power was $\lambda^{-(n-1)/2}$ \cite{Man08}. We do not expect that the exponent is optimal; by Theorem~3 it cannot be replaced by~$0$.

\emph{Outline of the proof.} (1)~\emph{Reduction.} It is enough to consider balls of radius $\eta\lambda^{-1/2}$ about points $y$ with $f_\lambda(y)\ge0$. In rescaled coordinates the metric
differs from the Euclidean one by $O(\lambda^{-1})$, with all derivatives, and the frequency is at most $C_g\sqrt\lambda$. After passing to a smaller concentric ball, at a harmless cost, the
frequency about all centres near $y$ is comparable to one number $N\le C_g\sqrt\lambda$.

(2)~\emph{One sphere.} The derivative of the frequency with respect to the radius is, up to lower order terms, twice the variance of the Dirichlet-to-Neumann operator in the state
$\varphi=f_\lambda|_S$, and this operator differs from $(-\Delta_S)^{1/2}$ by a bounded one. So on most spheres $S$ the function $\varphi$ is concentrated in a band of frequencies of width $CN^{1/2}$.
Sogge's bounds for spectral clusters \cite{Sog88} with $p=\frac{2n}{n-2}$, summed over the band, and H\"older's inequality give $\|\varphi\|_2\le CN^{(3n-4)/8}\|\varphi\|_1$. If $f_\lambda\ge0$ at a point
near the centre, the mean value property gives $\|\varphi^+\|_1\ge c\|\varphi\|_1$, and by the Cauchy--Schwarz inequality $\{f_\lambda>0\}$ fills at least the fraction $\beta=cN^{-(3n-4)/4}$ of $S$.
This alone gives the exponent $\frac{3n-4}8$ in place of $\frac{n-2}4$.

(3)~\emph{Many spheres.} Take all spheres of one radius $r$ with centres $z$ near $y$. Suppose that a point $x$ belongs to the good part of $\{f_\lambda>0\}$ on the spheres for a set of centres with
directions $\Theta\subset\mathbb S^{n-1}$ as seen from $x$. As $f_\lambda$ grows from each of these centres at the rate $N$, it is exponentially small compared with $f_\lambda(x)$ on suitable spheres
through $x$, except on the set of the points $x+Y$ with $\langle Y,\kappa-\theta\rangle\le C\frac{\log N}N$ for all $\theta\in\Theta$; here $\kappa$ is a point of the convex hull of $\Theta$. By the Blaschke--Santal\'o
inequality this set has at most the measure $C(\frac{\log N}N)^{n-1}/|\Theta|$. Double counting of the pairs $(x,z)$ gives
$|\{f_\lambda>0\}|\ge c\,\beta^2N^{n-1}(\log N)^{-n}=c'N^{-(n-2)/2}(\log N)^{-n}$.

\emph{Credit.} Sogge and Zelditch \cite[Proposition~2]{SZ11} used the same $L^p$ bounds and H\"older's inequality for a lower bound of $\|f_\lambda\|_1/\|f_\lambda\|_2$; for $D=M$ this gives
$\operatorname{Vol}\{f_\lambda>0\}\ge c\,\lambda^{-(n-1)/4}$. Theorem~4 is new as far as we can tell. A complete proof is in the folder named below, not yet in a paper.
% ===== END: smooth metrics, Theorems 3 and 4 =====
```

### Sheet N084, all other changes

**Change 1** (insert)

New:

```latex
% Curated by Paata Ivanisvili
```

**Change 2** (replace)

Old:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction); part~(b) solved for real-analytic metrics --- on every metric ball $D$ such that
$\{f_\lambda>0\}$ meets $\frac12D$, the ratio is at least $a(M,g)(\log\lambda)^{1-n}$, and this order is optimal for the class of real-analytic manifolds --- and
open for all other smooth metrics; there the ratio is at least $a(M,g)(\log\lambda)^{-n}\lambda^{-(n-2)/4}$ (Theorem~3; the best earlier power was $\lambda^{-(n-1)/2}$). Part~(a) was solved first by Wang \cite{Wang}; we have later proofs (21~December 2026) that use no statement of
```

New:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction). \emph{Part~(b), real-analytic metrics:} on every metric ball $D$ such that
$\{f_\lambda>0\}$ meets $\frac12D$, the ratio is at least $a(M,g)(\log\lambda)^{1-n}$, and this order is optimal for the class of real-analytic manifolds (Theorem~1).
\emph{Part~(b), smooth metrics:} in every dimension $n\ge3$ the optimal bound for the class of all smooth metrics lies between two negative powers of $\lambda$. There are smooth metrics on $\mathbb S^n$, arbitrarily close to the round
one, with a sequence of eigenfunctions and balls for which the ratio is at most $\lambda^{-c}$, where $c=c(n)>0$ (Theorem~3), and for every smooth metric the ratio is at least
$a(M,g)(\log\lambda)^{-n}\lambda^{-(n-2)/4}$ (Theorem~4; the best earlier power was $\lambda^{-(n-1)/2}$). The optimal exponent is open. \emph{Part~(a)} was solved first by Wang \cite{Wang}; we have later proofs (21~December 2026) that use no statement of
```

**Change 3** (replace)

Old:

```latex
\item \emph{Openness.} Part~(b) is open for smooth metrics that are not real-analytic; we found nothing in the literature that settles it (22~December 2026).
```

New:

```latex
\item \emph{Expected answer in part (b).} Georgiev and Mukherjee \cite[\S4.3.3]{GM} report the belief that the volumes of $\{f_\lambda>0\}$ and $\{f_\lambda<0\}$ in $D$ are comparable up to a factor $\lambda^{-\epsilon}$, for small
$\epsilon>0$; similarly \cite[\S3.1.2]{Muk}. For smooth metrics and $n\ge3$ this is false on balls of radius comparable to $\lambda^{-1/2}$ (Theorem~3 below).
\item \emph{Openness.} In the literature we found nothing that settles part~(b) for smooth metrics that are not real-analytic (searches up to 29~December 2026). See Theorems~3 and~4 below for what is known now.
```

**Change 4** (replace)

Old:

```latex
verified (passed hostile audit and blind reconstruction) --- part~(b) solved for real-analytic metrics, open for all other
smooth metrics, with a better power of $\lambda$ than before (Theorem~3); part~(a) is solved in \cite{Wang}, and a later proof of our own follows here.
```

New:

```latex
verified (passed hostile audit and blind reconstruction) --- part~(b): the optimal order for real-analytic metrics (Theorem~1); for smooth metrics two-sided bounds by negative powers of~$\lambda$, that is, a counterexample to
the logarithmic bound in every dimension $n\ge3$ (Theorem~3) and a better lower bound than before (Theorem~4), with the exponent open; part~(a) is solved in \cite{Wang}, and a later proof of our own follows here.
```

**Change 5** (replace)

Old:

```latex
\noindent\emph{Still open:} part~(b) for smooth metrics that are not real-analytic. The best bound we know there is Theorem~3, and we do not know whether
$(\log\lambda)^{1-n}$ is the optimal order as in the real-analytic case. The proof of Theorem~1 uses the holomorphic extension of $w$ in step~(iii). Also not settled here: whether the power of the logarithm is
```

New:

```latex
\noindent\emph{Still open:} (1)~the best exponent $\alpha_n$ for smooth metrics, $c(n)\le\alpha_n\le\frac{n-2}4$, for every $n\ge3$; (2)~what is true for a given or a generic smooth metric that is not real-analytic, for classes between real-analytic
and smooth (Gevrey, quasi-analytic), and whether every closed manifold of dimension $n\ge3$ carries metrics as in Theorem~3 (they exist on $\mathbb S^n$ and on products of $\mathbb S^n$ with closed manifolds); (3)~balls whose radius is large compared
with $\lambda^{-1/2}$, in particular whether for a smooth metric, $n\ge3$, and a fixed ball the ratio is bounded from below for large~$\lambda$; (4)~for real-analytic metrics, whether the power of the logarithm is
```

**Change 6** (replace)

Old:

```latex
\texttt{targets/centres-revolution-positivity/AUDIT.md}, Part~C (Theorem~3).
```

New:

```latex
\texttt{targets/positivity-volume-smooth/AUDIT.md} (Theorem~3; the complete proof is in \texttt{paper/\allowbreak positivity-\allowbreak volume-\allowbreak smooth}),\\
\texttt{targets/centres-revolution-positivity/AUDIT.md}, Part~C (Theorem~4, which was Theorem~3 in the previous version of this sheet).
```

**Change 7** (insert)

After the line `arXiv:1009.3573.…`

New:

```latex
\bibitem{GM} B.~Georgiev, M.~Mukherjee, \emph{Some remarks on nodal geometry in the smooth setting}, Calc.\ Var.\ Partial Differential Equations \textbf{58} (2019), no.~3, Paper No.~93;
arXiv:1608.05344.
\bibitem{Muk} M.~Mukherjee, \emph{Mass non-concentration at the nodal set and a sharp Wasserstein uncertainty principle}, arXiv:2103.11633v4 (30~September 2021), preprint (version~5 of 27~November 2026, with another title,
does not contain \S3.1.2).
\bibitem{CE26} \emph{Smooth counterexamples to Yau's nodal upper bound in dimensions three and four}, manuscript without named human authors, dated 23~September 2026, public since 6~October 2026,
DOI 10.83295/duty-da3s; not refereed; automated assistance disclosed by the authors.
\bibitem{PL26} \emph{Power-law violations of Yau's nodal upper bound}, manuscript without named human authors, same source and dates,
DOI 10.83295/pfjx-26d3; not refereed; automated assistance disclosed by the authors.
```

