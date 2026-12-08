# Hostile audit — packing-cantor-sums (P058-Q4 / N191)

Auditor role: hostile auditor (see `targets/ROLES.md`). Audited versions: `NOTE.md` v1 (2026-12-08) and `constructor_A.md`
as of 2026-12-08 13:13 (code in `code_A/`). `blind_reconstruction.md` and `constructor_B.md` were not read.
Scratch code: `code_hostile/`.

Status: IN PROGRESS (saved incrementally).

## Verdict table (filled in at the end)

| item | verdict | short reason |
|---|---|---|
| Prop 2.1 | VALID (provisional) | |
| Prop 3.1 | VALID (provisional) | |
| Prop 3.2 | VALID (provisional) | |
| Lemma 4.1 | VALID (provisional) | |
| Lemma 4.2 | VALID (provisional) | |
| Theorem A | pending numerics | proof checked line by line, no error found yet |
| Corollary A | pending | |
| Lemma 6.1 | VALID (provisional) | |
| Lemma 6.2 | VALID (provisional) | |
| Prop 6.3 | VALID (provisional) | |
| Prop 6.4 | pending | |
| ML / ML-E reduction | VALID (provisional) | |

## Detailed checks

### Prop 2.1 ($P^s_0(C_a+C_b)\le4\cdot8^s$)
- Minimal $n\ge1$ with $a^n\le r/4$ gives $a^n>ar/4$ (for $n=1$ because $r/4<1$; for $n>1$ by minimality). Same for $k$.
- $\eta(Q)=2^{-n-k}=(a^n)^{d_a}(b^k)^{d_b}>a^{d_a}b^{d_b}(r/4)^s=\frac14(r/4)^s$. Checked.
- $\Pi(Q)$ is an interval of length $a^n+b^k\le r/2$ containing $x$, so $\Pi(Q)\subset B(x,r)$. Checked.
- Disjoint balls: $\sum(2r_i)^s=2^s\sum r_i^s\le2^s\cdot4\cdot4^s\sum\nu(B_i)\le4\cdot8^s$. Checked.
- The alternative remark ($P^s(f(A))\le\mathrm{Lip}(f)^sP^s(A)$) is also correct: if $B(f(x_i),r_i)$ are disjoint then
  $B(x_i,r_i/L)$ are disjoint, so $P^s_0(fA)\le L^sP^s_0(A)$, and the cover definition passes this to $P^s$.
- Verdict: VALID.

### Prop 3.1 ($s=1\Rightarrow P^1(C_a+C_b)=0$)
- (i) $P^1_0(F)\le\mathcal L(F)$ for compact $F$: correct (balls with $r_i<\mathrm{dist}(F,U^c)$ lie in $U$).
- (ii) $\mathcal L=\mathcal H^1$ on $\mathbb R$ with the normalisation $\sum\mathrm{diam}$: correct.
- (iii) Checked in the arXiv source of math/0610891 (v1, file `art1-4.tex`, downloaded to /tmp only). The preamble declares
  `\newtheorem{theorem}{Theorem}[section]` with lemma/proposition/corollary sharing the counter, so the numbering is: Thm 2.1
  (Main1), Lemmas 2.2–2.6, Cor 2.7, Lemma 2.8 (doubling), Lemma 2.9, Prop 2.10 (upper density $=\infty$ $\nu$-a.e.), Cor 2.11,
  Lemma 2.12 (converse), **Thm 2.13** (homogeneous sets), Thm 2.14, Thm 2.15. Thm 2.13 verbatim: "Let $C_\lambda$ and
  $C_\gamma$ be two homogeneous Cantor sets in the real line with closed convex hull $[0,1]$. Assume that the maps of the
  iterated function systems defining these sets are orientation preserving. If $d_\lambda$ and $d_\gamma$ are the similarity
  dimensions ..., then $\mathcal H^{d_\lambda+d_\gamma}(C_\lambda+C_\gamma)=0$." No dimension hypothesis, no irrationality
  hypothesis. $C_a,C_b$ qualify (maps $ax$, $ax+1-a$; similarity dimension $=d_a$).
- Hidden hypotheses checked: (a) the proof needs, for every $\epsilon$, $n,m$ with $|1-\lambda^n/\gamma^m|<\epsilon$: true
  for irrational $\theta$ (density) and for rational $\theta$ (exact equality, distance $0$). (b) Lemma 2.5 (the Feller
  renewal-type lemma) treats both the non-arithmetic and the arithmetic case of $S=\{\log\lambda_i,-\log\gamma_j\}$, so
  rational $\theta$ is covered. (c) Distinct relatively close squares have disjoint cylinders for small $\epsilon$ (a proper
  prefix changes the ratio by a factor $\le\lambda_{\max}<1$). (d) Cor 2.11 includes the proof that
  $\mathcal H^{s}|_{C_\lambda+C_\gamma}\ll\nu$, so "upper density $=\infty$ $\nu$-a.e." gives $\mathcal H^s$ of the whole sum
  $=0$, not only of a $\nu$-full subset. (e) The Rogers–Taylor density theorem holds for every $s\ge0$, so $s=1$ is fine.
- Verdict: VALID (conditional only on the published Eroğlu theorem, whose hypotheses are met).

### Prop 3.2 (rational ratio $\Rightarrow P^s=0$)
- Self-similarity of $K$ with ratio $\rho=a^p=b^q$: checked ($f_{a,u}(x)=\rho x+x_u$ for $|u|=p$).
- Falconer, Proc. AMS 106 (1989) / Falconer, *Techniques*, Thm 3.2 (implicit theorem): any attractor of an IFS of
  similarities satisfies $\dim_H=\underline{\dim}_B=\overline{\dim}_B$ (the cylinder maps embed $F$ into small balls), with no
  separation hypothesis. So $\dim_PK=\dim_HK$. NPS (main.tex 310–313) quote $\dim_H(C_a+C_b)<d_a+d_b$ for rational $\theta$
  and $s\le1$, citing Peres–Shmerkin.
- Independent self-contained check (recommended as the written proof): the words $u=1^p,v=0^q$ and $u'=0^p,v'=1^q$ give
  $x_u+y_v=1-\rho=x_{u'}+y_{v'}$, an exact coincidence of two of the $2^{p+q}$ maps. Hence $K$ is the attractor of at most
  $2^{p+q}-1$ maps of ratio $\rho$, so $\overline{\dim}_BK\le\log(2^{p+q}-1)/\log(1/\rho)<(p+q)\log2/\log(1/\rho)=s$, and
  $P^s(K)\le P^s_0(K)=0$. This needs neither Peres–Shmerkin nor Falconer, nor $s\le1$.
- Verdict: VALID.

### Lemma 4.1 (correlation-integral criterion)
- Density theorem: Mattila, *Geometry of sets and measures*, Thm 6.11: for Radon $\mu$, any $A$, $0<\lambda<\infty$:
  $\Theta^s_*(\mu,\cdot)\le\lambda$ on $A\Rightarrow\mu(A)\le\lambda P^s(A)$; $\ge\lambda$ on $A\Rightarrow\mu(A)\ge\lambda P^s(A)$,
  with $\Theta^s_*(\mu,x)=\liminf(2r)^{-s}\mu(B(x,r))$. I re-derived both parts (Vitali covering for (1); an open set
  $U\supset A$ and an increasing exhaustion for (2)); constant $1$ in the normalisation of NOTE §2.2. The NOTE only uses
  "some $c>0$". Hypotheses: Radon (finite Borel on $\mathbb R$ suffices), arbitrary $A$. Fine.
- Fatou step, upper semicontinuity of $x\mapsto\nu(B(x,r))$ (closed balls), right-continuity in $r$ (so the liminf can be
  taken over rational $r$, hence $\Theta^s_*$ is Borel): all correct.
- (b): $P^s(\operatorname{supp}\nu)=0\Rightarrow\nu(A_L)=0$ for all $L\Rightarrow\Theta^s_*=\infty$ a.e. $\Rightarrow$ Fatou along
  any sequence. Correct.
- Remark (not needed, but confirms consistency): $P^s|_K\le c\,\nu$ (Lipschitz image of the Ahlfors-regular $E$), so
  $P^s(K)>0$ iff $\Theta^s_*(\nu,\cdot)<\infty$ on a set of positive $\nu$-measure; (a) and (b) are the two halves of this.
- Verdict: VALID.

### Lemma 4.2 (overlap counts)
- $b^{k(n)}\in(ba^n,a^n]$, masses in $(\frac12a^{ns},a^{ns}]$, $\operatorname{diam}\Pi Q\le2a^n$: checked.
- (4.1): upper bound counts rectangles whose (full) projection meets $B(\Pi p,a^n)$; lower bound uses that those rectangles
  project into $B(\Pi p,3a^n)$ and are disjoint on $E$ (strong separation). Checked.
- Reverse Fatou $\eta(\limsup\{M_n\le L\})\ge\limsup\eta(M_n\le L)$ (finite measure), then
  $\Theta^s_*\le2^{-s}L$ on the projection of that event, then density theorem. Checked. $M_n$ is Borel (finitely many
  rectangles, each condition is closed in $p$).
- Verdict: VALID.

(sections for Theorem A, Corollary A, §6 and literature: in progress)
