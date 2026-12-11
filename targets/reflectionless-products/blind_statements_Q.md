# Blind statements Q (seventeenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R3 yourself. You may use the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 14) as black boxes, citing exact labels — in particular the definition of
$k$-reflectionless measures (§2: restricted growth and $\ell_\nu(g)=0$ for $g\in\mathrm{Lip}_0$ with $\int g\,d\nu=0$), $\Gamma_\Omega$ (eq:Gamma), $W^\Omega$
(eq:WOmega), Proposition WI (window identity, verified case), Theorem F, Theorem windowmin and the window results of Section 19, Theorem A.
Results marked † or ‡ are not black boxes. Do not open `constructor_Q.md`, `code_Q/`, `audit_hostile_Q.md`, `AUDIT.md`, `NOTE.md` or
`STATE.md`. Report for each statement: PROVED (with your proof), PROVED WITH CORRECTION, NOT RECONSTRUCTED (what is missing), or FALSE
(counterexample).

## Setting
$\nu\ne0$ is a locally finite measure on $\mathbb R$ with restricted growth ($\int_{|t|\ge1}|t|^{-1-\beta}d\nu<\infty$). A point $e$ has finite upper density if
$\nu([e-h,e+h])\le Mh$ for small $h>0$; a good window is $\Omega=(a,b]$ with both endpoints of finite upper density. For $c\in\mathbb R$ and a good window,
$E^{(c)}_\Omega(T)=\frac12\iint_{\Omega^2}V(T(x)-T(y))\,d\nu\,d\nu+\int_\Omega U_c(T)\,d\nu$ with $V(z)=-|z|^{1-\beta}/(1-\beta)$ and $U_c(s)=cs-\int_a^sW^\Omega(u)\,du$, for
nondecreasing $T:\Omega\to[a,b]$.

## R1 (variational characterization)
For $\nu$ as above, the following are equivalent:
(a) $\nu$ is $k$-reflectionless;
(b) there is $c\in\mathbb R$ such that $\Gamma_\Omega(g)=c\int_\Omega g\,d\nu$ for every good window $\Omega=(a,b]$ and every $g$ Lipschitz on $[a,b]$;
(c) there is $c\in\mathbb R$ such that for every good window $\Omega$, $\mathrm{id}$ minimizes $E^{(c)}_\Omega$ over nondecreasing $T:\Omega\to[a,b]$.
(Check that $W^\Omega$ and good windows make sense under restricted growth alone, and whether the hypothesis "not a single atom" is needed
anywhere.)

## R2 (rigidity)
If $\nu$ and $\nu'$ are $k$-reflectionless, $\nu$ is not a single atom, and $\nu=\nu'$ outside some compact set, then $\nu=\nu'$ (and the constants of
Proposition WI coincide). The exclusion of single atoms is necessary.

## R3 (product measures)
Let $d\ge2$, $s\in(d-1,d)$. If $\mu,\mu'$ are reflectionless for the $s$-Riesz transform in $\mathbb R^d$, both invariant under the translations parallel
to a hyperplane $L$, and $\mu=\mu'$ outside a slab $\{x:|\langle x,n\rangle|\le R\}$ ($n\perp L$), then $\mu=\mu'$, unless one of them is a weighted
hyperplane parallel to $L$.
