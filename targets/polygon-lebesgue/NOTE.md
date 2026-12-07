# N135 / P006-Q1 — Can L_λ/log²λ converge for a polygon with an irrational slope?

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-07). Catalogue: `problems/N135-*/problem.tex`, `catalog/papers/P006.md`
(P006-Q1), `catalog/openness/E1_uncertainty.md` (block "P006-Q1 / P008", status STILL OPEN as of 2026-12-06).
Companion problem: N136 = P006-Q2 (ω = Ω?).

## 1. Source

F. L. Nazarov, A. N. Podkorytov, *On the behavior of the Lebesgue constants for two-dimensional Fourier sums over polygons*,
Algebra i Analiz 7 (1995), no. 4, 214–238 (Russian); English transl. St. Petersburg Math. J. 7 (1996), no. 4, 663–680
(cited below as [NP]). No arXiv version. Text used: the archived English draft `kkr.tex` (Plain TeX, 1573 lines; kept in
/tmp only), read in full. Locations are by section and draft line numbers.

Verbatim ([NP], §0 Introduction, end of item 3), draft lines 476–484):

> In this paper this uncertainty will be partly overcome: we shall prove that $L_{\lambda}$ is always essentially greater than
> $\iint_{[-1/2,1/2]^2} |\widetilde{\mathcal D}_{\lambda}|\,dt\,ds$ unless all the slopes of sides of $W$ are rational, but the
> question whether the limit $\lim_{\lambda\to\infty} L_{\lambda}/\log^2\lambda$ may exist for some polygon $W$ with irrational
> slopes of sides, remains open. As the authors have different opinions of it, we give no conjecture here.

## 2. Precise statement

Notation: $e(x)=e^{2\pi i x}$; $\{x\}$ fractional part; $\|x\|$ distance to the nearest integer;
$D_\lambda(t)=\sum_{v=0}^{\lambda}e(vt)$ (one-sided Dirichlet kernel). For a bounded closed polygon $W\subset\mathbb R^2$
(NP allow non-convex, non-connected $W$; the triangle below has the origin at a vertex):
$\mathcal D_\lambda(t,s)=\sum_{(m,n)\in\lambda W}e(mt+ns)$, $L_\lambda(W)=\iint_{[-1/2,1/2]^2}|\mathcal D_\lambda|$,
$\widetilde{\mathcal D}_\lambda(t,s)=\iint_{\lambda W}e(mt+ns)\,dm\,dn$.
Triangle $W_\alpha=\{(u,v):0\le v\le\alpha u\le\alpha\}$ (sides of slopes $0$, $\infty$, $\alpha$).

$$S_\lambda(\alpha;t)=\sum_{0\le v\le\lambda}\{\alpha v\}e(vt),\qquad I_\lambda(\alpha)=\int_0^1|S_\lambda(\alpha;t)|\,dt .$$

Since $S_\lambda$ depends only on $\lfloor\lambda\rfloor$ and $\log^2\lambda\sim\log^2\lfloor\lambda\rfloor$, we take $\lambda\in\mathbb N$.

- **Q (triangle form, attacked here).** Is there an irrational $\alpha$ for which $\lim_{\lambda\to\infty}I_\lambda(\alpha)/\log^2\lambda$ exists?
- **Q' (polygon form).** Is there a polygon $W$ with at least one side of irrational slope for which $\lim L_\lambda(W)/\log^2\lambda$ exists?
  ("with irrational slopes of sides" is read as "at least one irrational slope"; for $W_\alpha$ exactly one slope is irrational.)
- Link: [NP, §0 item 3) formula (*), re-derived in §1]: $L_\lambda(W_\alpha)=\iint|\widetilde{\mathcal D}_\lambda|+I_\lambda(\alpha)+O(\log\lambda\log\log\lambda)$
  and $\iint|\widetilde{\mathcal D}_\lambda|\sim\frac{6}{\pi^3}\log^2\lambda$. Hence for $W=W_\alpha$, Q' ⟺ Q for that $\alpha$.
- Continued fractions: $\alpha=[a_0;a_1,a_2,\dots]$, convergents $p_n/q_n$, $A_n=\max_{1\le m\le n}a_m$; irrationality exponent
  $\mu(\alpha)=\sup\{M:|\alpha-p/q|<q^{-M}\text{ i.o.}\}$; $\mu(\alpha)=2$ iff $\log q_{n+1}/\log q_n\to1$ iff $\log a_{n+1}=o(\log q_n)$.

## 3. Known results (verified in kkr.tex)

- [NP §0 item 1)] every polygon: $c(W)\log^2\lambda\le L_\lambda\le C(W)\log^2\lambda$.
- [NP §0 item 2)] all slopes rational: $\iint|\mathcal D_\lambda-\widetilde{\mathcal D}_\lambda|\le C(W)\log\lambda$; $\iint|\widetilde{\mathcal D}_\lambda|\sim c(W)\log^2\lambda$,
  $c(W)=\frac{2}{\pi^3}\#\{\text{sides}\}$ if no parallel sides; so the limit exists for rational slopes.
- [NP §0 item 3)] earlier work (reference left blank in the draft): formula (*) above; some special $\alpha$ give no limit.
- [NP §2, Proposition] (lines 639–672): (1) $\alpha=p/q$: $\sup_{\lambda\ge2}I_\lambda/\log\lambda\le C\log q$.
  (2) $\alpha\notin\mathbb Q$: $c\le\varlimsup I_\lambda/\log^2\lambda\le C$, absolute $c,C$. (3) $\varliminf I_\lambda/\log^2\lambda>0$ iff
  $\alpha$ is not Liouville. (4) If $|\alpha-p/q|\le q^{-M}$ for some $M>2$ and infinitely many $p/q$ (i.e. $\mu(\alpha)>2$),
  the limit does not exist. (5) concentration: $\exists E$, $|E|\le e^{-\sqrt{\log\lambda}}$, $\int_{E^c}|S_\lambda|\le C\log^{3/2}\lambda$.
- [NP §2, lines 684–702] a.e. constants $\omega\le\Omega$ of liminf/limsup (ergodicity of $\alpha\mapsto\{2\alpha\}$); ω = Ω open (N136).
- [NP §3] key tools: for $\alpha=p/q$, $S_\lambda=\sum_k\hat\varphi(k)D_\lambda(t+kp/q)$; reduction $|I_\lambda(\alpha)-I_\lambda(p/q)|\le C\log\lambda$
  when $q\le\lambda$, $|\alpha-p/q|\le1/(q\lambda)$; weak type $|\{|S_\lambda|>y\}|\le C\log q/y$.
- [NP §5] for $|\alpha-p/q|\le q^{-M}$, $\lambda=\ell q-1\le q^{M-1}$: $I_\lambda=\frac{4}{\pi^3}\log q\log\ell+\mathrm{const}(q)+o(\log^2q)$.
- [NP §6, Proposition 2] arbitrary polygon: $\iint|\widetilde{\mathcal D}_\lambda|=\frac{1}{2\pi^2}(\sum_j\mathcal M_{\alpha_j}+o(1))\log^2\lambda$;
  $L_\lambda=\iint|\widetilde{\mathcal D}_\lambda|+\sum_j\mathcal M_{\alpha_j}I'_\lambda(\alpha_j)+o(\log^2\lambda)$ where $I'_\lambda$ involves the
  inhomogeneous sums $\sum_{a\lambda\le m\le b\lambda}\{\alpha m+\lambda\nu\}e(mt)$ of parallel sides and satisfies analogues of (1)–(4).
- Later: Kolomoitsev–Lomako, TAMS 370 (2018) (rational slopes: $\frac{2s}{\pi^3}\log^2n+O(\log n)$; irrational: only the
  negative direction known); Kolomoitsev–Liflyand, PAMS 149 (2021): "whether the numbers ω and Ω are equal or not" is open.

## 4. Case split

- (a) $\alpha$ of bounded type ($A=\sup a_n<\infty$), e.g. the golden ratio. Most tractable.
- (b) $\mu(\alpha)=2$ (contains a.e. $\alpha$ and (a)). A positive answer here would also settle N136 (ω = Ω).
- (c) $\mu(\alpha)>2$: no limit [NP (4)]. Rational $\alpha$: $I_\lambda=O(\log\lambda)$.
- (d) Polygon form: $W_\alpha$ via (*) (cited); polygons with the origin inside / several irrational sides via [NP §6]
  need an inhomogeneous version of the triangle result.

## 5. Forbidden / false routes

- Triangle inequality over the "peaks" $\hat\varphi(k)D_\lambda(\cdot+kp/q)$ (NP §3) gives only $\le\frac{4}{\pi^3}\log q\log\lambda$,
  twice the expected constant; any exact asymptotic must use the region where each peak dominates.
- $L^2$ bounds on the full sum are useless ($\|S_\lambda\|_2\asymp\sqrt\lambda$); $L^2$ is only usable after removing peak cores.
- Block recursion $S_{q_{n+1}}=S_{q_n}+e(q_nt)S_{q_{n-1}}+O_{L^1}(1)$ (golden ratio) with the triangle inequality: exponential bounds, useless.
- Numerics alone: relative errors of order $\log\log\lambda/\log\lambda$ at accessible $\lambda$; evidence only.

## 6. Claims ledger (updated by the coordinator)

| id | claim | status |
|---|---|---|
| C1 | Exact formula: for $(p,q)=1$, $S_\lambda(p/q;t)=\frac{q-1}{2q}D_\lambda(t)+\sum_{k=1}^{q-1}\frac{D_\lambda(t-pk/q)}{q(e(k/q)-1)}$ | [to prove] (constructor_A: proof written, Lemma 1 §1; checked numerically) |
| C2 | Bounded type: $I_\lambda(\alpha)=\frac{2}{\pi^3}\log^2\lambda+O_A(\log\lambda\log\log\lambda)$ ⇒ positive answer to Q | [to prove] (constructor_A: proof written, Thms 1–2 and Cor. 3(a), §§2–8; awaiting audit) |
| C3 | $\mu(\alpha)=2$ ⇒ $\lim I_\lambda(\alpha)/\log^2\lambda=\frac{2}{\pi^3}$; with NP (4): for irrational $\alpha$ the limit exists iff $\mu(\alpha)=2$; ω = Ω = $\frac{2}{\pi^3}$ (N136) | [to prove] (constructor_A: proof written, Cor. 3(b)–(d), §8; "only if" is NP (4), cited; awaiting audit) |
| C4 | Polygon: $\lim L_\lambda(W_\alpha)/\log^2\lambda=\frac{8}{\pi^3}$ for $\mu(\alpha)=2$ | [to prove] (constructor_A: proof written, Cor. 4 with Lemmas 7–8 and Prop. 9 in §9.1, which re-prove NP (*) and $\iint|\widetilde{\mathcal D}_\lambda|=\frac6{\pi^3}\log^2\lambda+O(\log\lambda)$; v2 version was conditional on these) |
| C5 | Numerics for the golden ratio / random $\alpha$ consistent with $\frac{2}{\pi^3}$ | [numerical] (constructor_A §10; code and outputs in `code_A/`) |
| C6 | Inhomogeneous sums $\sum_{M_1\le m\le M_2}\{\alpha m+\theta\}e(mt)$: Theorems 1–2 hold uniformly in $\theta$ and the window | [to prove] (constructor_A: proof written, Thms 1′–2′, §9.2) |
| C7 | Polygon, no two sides parallel, $s'$ of $s$ slopes irrational of exponent 2: $L_\lambda/\log^2\lambda\to\frac{2}{\pi^3}(s+s')$ | [to prove] (constructor_A: proof written, Cor. 5 via Lemmas 7, 10, 11 and Prop. 12 in §9.3, which re-prove the needed parts of NP §6 Prop. 2; v3 version was conditional on NP Prop. 2 I–II) |
| C8 | Polygon whose irrational slopes have exponent 2 and lie on ≤ 2 lines each (e.g. convex): $L_\lambda\sim\frac{1}{2\pi^2}(\sum_j\mathcal M_{\alpha_j}+\sum_{\alpha_j\notin\mathbb Q}\mathcal M_{\alpha_j})\log^2\lambda$ | [to prove] (constructor_A: proof written, Prop. 6 with Lemma 5′ in §9.4, using Lemma 7′ (= NP Prop. 2 I) and Prop. 12(b) (= NP Prop. 2 II for exponent-2 slopes) of §9.3; v3 version was conditional on NP Prop. 2 I–II) |
| C9 | General formula for every irrational $\alpha$: $I_\lambda=\frac{2}{\pi^3}[\log^2\lambda-\log^2\frac{\lambda}{q_n}-\sum_{m<n}\log^2\frac{q_{m+1}}{q_m}]+o(\log^2\lambda)$ | [to prove] (conjecture; constructor_A §11 item 1; heuristic only — numerics at accessible λ inconclusive, deficits about 20–60% of predicted, §10) |
| C10 | NP §6 Prop. 2: I for every polygon; II for every polygon whose irrational slopes have exponent 2; general form of (*) for every polygon | [to prove] (constructor_A: proof written, Lemmas 7′, 10, 11 and Prop. 12, §9.3; NP give only an outline; decomposition checked numerically, §10) |
