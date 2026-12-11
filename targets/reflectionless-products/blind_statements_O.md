# Blind statements O (fifteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R4 yourself. You may use the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 12) as black boxes, citing exact numbers/labels — in particular the definitions (§2),
Theorem IP*, Proposition FE, Proposition WI in its verified case (good windows), the field $W_\nu$ and $W^\Omega$, and the unmarked results of
Section 19 (good windows, window minimality, the discrete window problems with the corrected convergence, the grounded monotone harmonic
measure, window merging, the continuum window equilibrium, Theorem 19.12 (density bound) with its constant $C_*$, Theorem 19.13, Corollary
19.14). Results or remarks marked † or ‡ (e.g. the one-sided atom gap law and the pinned comparison of Section 19, if marked †) are NOT
black boxes; prove what you need. Do not open `constructor_O.md`, `code_O/`, `audit_hostile_O.md`, `AUDIT.md`, `NOTE.md` or `STATE.md`. Report
for each statement: PROVED (with your proof), PROVED WITH CORRECTION, NOT RECONSTRUCTED (what is missing), or FALSE (counterexample).

## Setting

$\nu$ is a $k$-reflectionless measure on $\mathbb R$ (not periodic in general), not a single atom; $S=\operatorname{supp}\nu$, $A$ its atoms (weights $w_p$),
$A'=\bar A\setminus A$; $\kappa_\beta=(1-\beta)^{1/\beta}$; $E(I)=\iint_{I\times I,\,t\ne\tau}|t-\tau|^{-\beta}\,d\nu(t)\,d\nu(\tau)$; (H1-loc) at $x$ means $E((x-r,x+r))<\infty$
for some $r>0$. For a good window $\Omega=(a,b]$ and an atom $p\in(a,b)$: $L(p)=\int_{(a,p)}(p-y)^{-\beta}d\nu(y)$, $R(p)=\int_{(p,b]}(y-p)^{-\beta}d\nu(y)$.

## R1 (atom identities)
For a good window $\Omega=(a,b]$ and an atom $p\in(a,b)$ of weight $w$: $L(p)<\infty$, $R(p)<\infty$, and $L(p)-R(p)=c-W^\Omega(p)$ (with $c$ the
constant of Proposition WI); equivalently $p$ is admissible and $W_\nu(p)=c$.

## R2 (one-sided empty intervals give (H1-loc))
Let $x\in A'$ with $\inf S<x<\sup S$. Suppose there are $r>0$ and $\kappa>0$ such that every atom $p\in(x-r,x+r)$ satisfies
$\nu((p,p+\kappa w_p))=0$ or $\nu((p-\kappa w_p,p))=0$. Then (H1-loc) holds at $x$.

## R3 (a one-sided gap law for every atom)
In the setting of Theorem 19.12 of the paper (a good window $\Omega=(a,b]$, $a<a'<b'<b$ and $\delta>0$ such that $\nu$ charges $(a,a'-\delta)$ and
$(b'+\delta,b]$, and the constant $C_*$ of that theorem), every atom $p\in(a',b')$ of weight $w$ satisfies
$\nu((p,p+\kappa_\beta w/C_*))=0$ or $\nu((p-\kappa_\beta w/C_*,p))=0$.

## R4 ((H1-loc) away from the ends of the support)
(a) (H1-loc) holds at every $x\in A'$ with $\inf S<x<\sup S$.
(b) Consequently $E(K)<\infty$ for every compact $K\subset\mathbb R\setminus(A'\cap\{\inf S,\sup S\})$; in particular $\nu$ satisfies (H1) whenever $S$ is
unbounded above and below, or whenever $\inf S,\sup S\notin A'$.
