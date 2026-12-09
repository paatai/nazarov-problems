# Blind statements D — bounded-onb-exponentials (N187), fourth pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_D.md` or any audit
of it. You may use the verified results of the earlier passes (`AUDIT.md`; the final paper `paper/bounded-onb-exponentials/main.tex`,
version 2: definitions of $\mathcal H(\Xi)$ and of a $C$-good pair, Theorem B1 for one exponential, Lemma 3.3 (Jacobi–Anger partial sums),
Proposition B2, Theorem D and the semicircle-weight machinery, eq. (CL)), with citations.

**Setting.** For $n,m\ge1$ and $D\in\mathbb R$, $\Xi_{n,m,D}$ is the multiset consisting of $0$ with multiplicity $n$ and $D$ with multiplicity
$m$, and $\mathcal H(\Xi_{n,m,D})=\mathcal P_{n-1}\oplus e_D\mathcal P_{m-1}$ (polynomials of degree $<n$, plus $e^{2\pi iDx}$ times polynomials of
degree $<m$; for $D=0$ read $\mathcal P_{n+m-1}$), as in the paper. "$C$-good pair" is as in the paper.

**R1 ($m=2$).** For all $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,2,D}$ has a $C$-good pair with $C=8.88$ (an explicit absolute constant; a worse
explicit absolute constant counts as a reconstruction of the qualitative statement).

**R2 ($m=3$).** For all $n\ge1$ and $D\in\mathbb R$, $\Xi_{n,3,D}$ has a $C$-good pair with an absolute constant (claimed $C=5266$).

**R3 (every fixed $m$).** For every $m\ge1$ there is $C(m)<\infty$ such that $\Xi_{n,m,D}$ has a $C(m)$-good pair for all $n\ge1$ and
$D\in\mathbb R$. Consequently (by symmetry of the roles of the two clusters) $\Xi_{n,m,D}$ has a $\tilde C(\min(n,m))$-good pair with
$\tilde C(k)=\max_{j\le k}C(j)$.

**R4 (fixed $m$, separated clusters).** For every $m\ge1$ and $\varepsilon>0$ there is an explicit $C(m,\varepsilon)$ such that $\Xi_{n,m,D}$
has a $C(m,\varepsilon)$-good pair whenever $|D|\ge(1+\varepsilon)(n+m)/\sqrt2$.

For each Ri report: proved (with your proof and your constant), false (with a counterexample), or not reconstructed; state any extra
hypothesis.
