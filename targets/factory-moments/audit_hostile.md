# Hostile audit — factory-moments (P047-Q2 / N186)

Auditor: hostile auditor (first audit), 2026-12-08. Curated by Paata Ivanisvili.
Audited version: `constructor_A.md` (first pass, file dated 2026-12-08 15:35) and `NOTE.md` (15:36), code `code_A/check_B1.py`.
Scratch code of this audit: `code_hostile/`. `blind_reconstruction.md` was not read.

Status of this file: IN PROGRESS (saved incrementally).

## 0. Reused toolbox from [BF] (`paper/bernoulli-factory/main.tex`) — checked against the TeX

| cited item | what constructor A uses | check |
|---|---|---|
| [BF, Lemma 2.1] (elevation, l. 126–144) | $c^{(n)}_k(P)=\sum_jH_{n,m}(k,j)c^{(m)}_j(P)$, hypergeometric law with mean $k/n$; $\mathcal B^+_m\subset\mathcal B^+_n$; $\preceq_n\Rightarrow\le$ | verbatim |
| [BF, Lemma 2.2] (l. 146–161) | (a) $1/n\le\Delta_n\le n^{-1/2}$; (b) $\Delta_n(y)\le\Delta_n(x)+\lvert y-x\rvert$; (c) $\Delta_n\le\Delta_m\le2\Delta_n$ for $m\le n\le2m$ | verbatim. The squared form $\Delta_n(y)^2\le\Delta_n(x)^2+\lvert y-x\rvert\Delta_n(x)$ is in the *proof* of (b), not in the statement; it is correct (re-derived). |
| [BF, Lemma 2.3] (l. 167–182) | moments $\le C_\beta\Delta^\beta$ for $\beta\ge1$, binomial and hypergeometric ($m\le n$, $x=k/n$, bound in $\Delta_m(x)$) | verbatim |
| [BF, Prop. 2.4] (l. 187–218) | fair-coin Result 3, both directions, any $S\subset[0,1]$ | verbatim |
| [BF, Def. 5.1, Lemma 5.2] (l. 358–382) | QI of order $q$, $n\ge\max\{q,2q-2\}$, (R), (Loc) with $\Delta_n(k/n)/2$, ($\Lambda$) with $\Lambda_q\ge1$ | verbatim (constructor writes "Def. 5.1, Lemma 5.2"; in the TeX they are `def:qi`, `lem:qi` of §5 — numbering consistent with amsart section numbering) |
| [BF, Lemma 6.1] (l. 453–481) | HNP barrier inequality for every exponent $>0$, $\theta\ge\theta_0$, all $m\ge1$, $0\le k\le2m$; $\Delta^\beta\le\varphi\le(\theta+1)\Delta^\beta$ | verbatim (the lemma is stated with exponent "$\alpha>0$"; constructor renames it $\beta$) |
| [BF, Lemmas 7.2, 7.3] (l. 536–563) | filling + rounding | the proof of Lemma 7.2 uses only (a) coefficient range, (b) dyadic consistency, (c) sandwich of Prop. 7.1, plus (d) for the rate; with (d) dropped the conclusion is exactly (F). Re-derived (F) and (0.1): correct, including $\sum_{m=n}^{2n-1}((m+1)^\alpha-m^\alpha)=(2^\alpha-1)n^\alpha$ and the bound $n_0^\alpha$ for $m<n_0$. |

Verdict on the toolbox: **VALID** (all statements match the audited source; (F) is a correct specialization).

Small elementary facts (Δ)(i)–(iii) of §0: re-derived. (i) both entries of the max scale by $\le\sqrt{m/n}$; (ii) from $D^2\le d^2+td$ (case $d<D/2$ gives $td>\frac34D^2$); (iii) $\operatorname{Var}(J/m)=x(1-x)/(2m-1)$ for $H_{2m,m}(k,\cdot)$, $\mathbf E|T|\le(4(2m-1))^{-1/2}\le(2\sqrt m)^{-1}$; Hoeffding's lemma per summand gives $\mathbf Ee^{t|K-np|}\le2e^{nt^2/8}$. **VALID.**
