# Blind statements S (nineteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove R1 and R2 yourself, using the verified (unmarked) results of the FINAL paper
`paper/reflectionless-products/main.tex` (version 16) as black boxes with exact labels (in particular the half-line results, Theorem K,
Theorem S and its lemmas (lem:symbol, lem:kernelG), Corollary 21.7, Section 23). Results marked † or ‡ are not black boxes. Do not open
`constructor_S.md`, `code_S/`, `audit_hostile_S.md`, `AUDIT.md`, `NOTE.md` or `STATE.md`. Report: PROVED / PROVED WITH CORRECTION /
NOT RECONSTRUCTED (what is missing) / FALSE (counterexample).

Setting: $0<\beta<1$, $\sigma=\beta/2$; $\nu$ is $k$-reflectionless and supported in $[0,\infty)$; $N(R)=\nu([0,R])$.

## R1 (the half-line growth conjecture)
If $N(R)=o(R^{1+\sigma})$ as $R\to\infty$, then $\nu$ is a single atom.

## R2 (the critical growth)
If $N(R)=O(R^{1+\sigma})$ and $\nu$ is not a single atom, then $N(R)\ge cR^{1+\sigma}$ for some $c>0$ and all large $R$.
