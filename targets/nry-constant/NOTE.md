# Target nry-constant — the sharp constant in the auxiliary inequality (**) of Nazarov–Ryabogin–Yaskin (P139-Q2)

Status: literature verdict STILL OPEN (catalog/openness/D_convex.md; the main theorem of the paper was later extended by
Myroshnychenko–Ryabogin–Tatarko–Yaskin, arXiv:2611.11635, which does not address (**)). Attack launched 2026-12-05 22:10 PT.
Claim tags: [proved], [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
F. Nazarov, D. Ryabogin, V. Yaskin, *On the maximal distance between the centers of mass of a planar convex body and its boundary*,
arXiv:2305.15646, section "Outline of the proof of the upper bound", p. 4 (TeX in `data/src/P139/`):

> We shall assume without loss of generality that $\theta = e_1$ is the first coordinate vector. Let $\Omega$ be any polygon without
> vertical sides [...]. We shall choose the coordinates on the $x$-axis so that the length $\ell(t)$ of the cross-section
> $E_t=\{(x,y)\in \Omega: x=t\}$ is maximal at $x=0$ and the projection of $\Omega$ to the real axis is $[-1,\omega]$ for some $\omega>0$.
> Put $\Omega_t=\Omega\cap \{(x,y):x\le t\}$ [...]. Let $A(t)$ and $P(t)$ be the area and the perimeter of $\Omega_t$ respectively (note that the
> right vertical side $E_t$ of $\Omega_t$ is included into $P(t)$). Let $c_a(t)$ and $c_p(t)$ be the $x$-coordinates of $c(\Omega_t)$ and
> $c(\partial \Omega_t)$ respectively. Since $\ell:=\ell(0)=\max_t\ell(t)$, there are support lines $L_-$ and $L_+$ to $\partial \Omega$ at the
> endpoints of the cross-section $E_0$ that are parallel [...] In Part 1, we shall establish the inequality $c_p(0)-c_a(0)\le \frac16$. (**)
> [...] Note that (**) by itself is not sharp in the sense that the constant $\frac16$ on the right hand side can certainly be improved a
> bit and we suspect that the best value is actually $\frac{1}{12}$.

## 2. Precise problem
Admissible $Q$: compact convex set in $\{-1\le x\le 0\}$ meeting $\{x=-1\}$, whose intersection with $\{x=0\}$ is a segment $E$ of length
$\ell>0$, contained between two parallel lines through the endpoints of $E$ (the parallel support lines $L_\pm$; they need not be
horizontal). $c_a$, $c_p$ = $x$-coordinates of the centroids of $Q$ (area) and of $\partial Q$ (length measure, $E$ included).
Determine $\kappa:=\sup_Q\,(c_p-c_a)$. Known: $\kappa\le 1/6$ (paper, Part 1); the triangle limit gives $1/12$.

## 3. Known/observed (catalog/papers/P139.md; catalog/openness/D_convex.md)
- [numerical, verified by coordinator by hand] Horizontal strip, wide limit $\ell\to\infty$, trapezoid with $a/b=2/\sqrt3-1$:
  $c_p-c_a\to(2-\sqrt3)/3\approx0.08932>1/12$. So the suspected value $1/12$ is false.
- [numerical, openness checker] A pentagon with rational vertices gives $\approx0.09019$; a sheared limit gives $\approx0.0902866$.

## 4. Claims ledger
- K1 [to prove] explicit admissible $Q$ with $c_p-c_a>1/12$ (exact verification, e.g. rational vertices + interval arithmetic).
- K2 [to prove] exact value of $\kappa$ (reduce to a one-dimensional limiting variational problem and solve it; prove the reduction:
  finite $\ell$ is never better than the limit, or handle it).

## 5. Ledger updates
- 2026-12-05 23:30 PT — constructor A [claimed, audit pending]: K1 explicit hexagon (vertices (−1,10), (−99/100,0), (−1/5,0), (0,20),
  (0,120), (−99/100,21)) admissible with c_p − c_a = 0.0887471… > 1/12 (exact + interval certified). K2: κ = 0.09028658295807028…,
  unique positive root of 360k⁶+1992k⁵+3876k⁴−1890k³+129k²+34k−3 (Galois group S₆), not attained; proof = lifting to the wide-limit
  problem + Markov–Krein moment reduction to 3 variables + interval branch-and-bound certificate (computer-assisted).
  Hostile audit + blind reconstruction launched.
- 2026-12-06 01:00 PT — K1, K2 **[proved — verified]** (AUDIT.md). Next: paper.
