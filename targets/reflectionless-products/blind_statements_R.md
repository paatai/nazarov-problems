# Blind statements R (eighteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R3 yourself. You may use the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 15) as black boxes, citing exact labels (the definitions, the half-line results, Theorem 19.13,
Corollary 21.7 ((H1) for every reflectionless measure) and Remark 21.9, Section 22, Proposition G, the field formulas). Results marked † or ‡
are not black boxes. Do not open `constructor_R.md`, `code_R/`, `audit_hostile_R.md`, `AUDIT.md`, `NOTE.md` or `STATE.md`. Report for each
statement: PROVED (with your proof), PROVED WITH CORRECTION, NOT RECONSTRUCTED (what is missing), or FALSE (counterexample).

## Setting
$0<\beta<1$, $\sigma=\beta/2$; $k(t)=\operatorname{sign}(t)|t|^{-\beta}$. For a measure $\nu$ supported in $[0,\infty)$ let $N(R)=\nu([0,R])$.

## R1 (closure under vague limits)
If $\nu_n$ are $k$-reflectionless, $\nu_n\to\nu$ vaguely, and the tails are uniformly small, $\sup_n\int_{|t|>T}|t|^{-1-\beta}d\nu_n(t)\to0$ as $T\to\infty$, then $\nu$ is
$k$-reflectionless.

## R2 (regularly varying growth)
Let $\nu$ be $k$-reflectionless and supported in $[0,\infty)$, and suppose $N$ is regularly varying at infinity with index $\kappa$. Then $\nu$ is a single atom, or
$\kappa=1+\sigma$, or $\kappa=1+\beta$. In particular, if $N$ is regularly varying with index $\kappa<1+\sigma$, then $\nu$ is a single atom.

## R3 (no intermediate power growth)
There is no $k$-reflectionless measure supported in $[0,\infty)$ with $cR^\kappa\le N(R)\le CR^\kappa$ for all large $R$ (some $0<c\le C$), where $\beta<\kappa<1+\sigma$.
(Optional: the same for $\kappa=\beta$.)
