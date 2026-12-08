STATUS (2026-12-08 06:36 UTC): hostile audit IN PROGRESS (second save). Line-by-line checks of §§1–6 done;
independent numerics done (`code_audit/`, all consistent); literature check in progress.

# Hostile audit (with literature check) — target semi-one-sided (P005-Q5, N134)

Author: Curated by Paata Ivanisvili.

Audited version: `constructor_A.md`, STATUS line of 2026-12-08 05:58 UTC (pass 1), with `code_A/` as of 06:03 UTC.
Source used for every citation: the author's English draft of Nazarov's paper, `data/pdf/arch_paper.tex` (5506 lines;
identical line numbers to the copy `/tmp/p005/paper.tex` used by the constructor). Q5 itself is not claimed and is not audited.

## Preliminary verdicts (to be finalized)

All main statements survive the line-by-line check so far. Defects found up to now (all minor, fixes below):
1. Lemma 4.0(ii): the displayed identity omits $\log 2$: it should read
   $\log\frac{\mu_N}{2}=\log(1-\frac t2)+(\frac1t-1)\log(1-t)=-1+\sum_{j\ge2}\dots\ge-1$.
2. (L\*) as stated is false for $n=0$ (constant function $1$ with $\rho^2=\frac12$ gives $|c_N|=1>\rho^\vartheta$); state it
   for $n\ge1$ (or with $C^{n+1}$). Nothing downstream changes.
3. Proposition 4.2 / 5.2 / Theorem D define $\delta$ by equality but Theorem B uses them with $\delta'\ge\delta$; state them
   for every $\delta$ with $\delta_E+\int\ldots\le\delta\le\frac1{20}$ (resp. $\frac12$). The proofs already give this.
