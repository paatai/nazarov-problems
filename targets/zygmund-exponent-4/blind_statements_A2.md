Curated by Paata Ivanisvili

# Statements for a blind reconstruction, second set: quantitative Zygmund theorem, multi-scale sets at any number of scales (problem N133)

Only definitions, hypotheses and conclusions. All constants called $C$ are absolute; their values do not matter. Notation and the facts (F1)–(F3) that may be used without proof are those of `blind_statements_A.md`; Statement D there (approximate recurrences) may also be used without proof.

**Statement E.** *There is an absolute constant $C$ with the following property. Let $L\ge1$, $d_1>\dots>d_L>0$ with $1/d_1\in\mathbb N$ and $Q_j:=d_j/d_{j+1}\in\mathbb N$ for $1\le j<L$; let $M\in\mathbb N$, $Md_1\le1$ and $I=[0,Md_1)\subset\mathbb T$. For each $1\le j\le L$ let at most one hole be given in every cell $[kd_j,(k+1)d_j)\subset I$: an interval contained in the cell, at an arbitrary position, of length at most $\rho_jd_j$, $0\le\rho_j\le\frac1{64}$. Let $E$ be $I$ without all these holes, $\mu=|E|>0$, $A=|I|/\mu$, $R\ge1$ and $R(\Lambda)\le R$. If $d_1\le\frac\mu4$ and $Q_j\ge16A$ for $1\le j<L$, then*
$$\log C(E,\Lambda)\le C\,\frac R\mu\Bigl(1+A\sum_{j=1}^L\rho_j+A\sum_{j=1}^{L-1}\frac1{Q_j}\Bigr)\log\frac{2AR}\mu .$$

**Statement F.** *If in Statement E moreover $\sum_j\rho_j\le\frac12$, $\sum_{j<L}Q_j^{-1}\le1$ and $Q_j\ge32$ for all $j<L$, then $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$, whatever the number $L$ of scales and the positions of the holes.*
