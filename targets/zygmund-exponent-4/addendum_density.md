Curated by Paata Ivanisvili

# Addendum to `theorem_X.md`: Problem 8.4 for every placement, without probability

Target `zygmund-exponent-4`, problem N133, 22 December 2026, 12:26 PT. **Status: one author, not yet checked by a second reader.** Notation of `theorem_X.md`, Section 1.

**Lemma D.** *Let $n\ge63$, $L\le n$, $\rho_j\le\frac1{n+1}$ and integer ratios $Q_j\ge2$. Then $|E|\ge\frac15|I|$ for every placement of the holes.*

*Proof.* Let $\mu_j$ be the measure of $I$ without the holes of the scales $d_1,\dots,d_j$; $\mu_0=|I|$. Let $0\le k<j\le L$, and let $H$ be the union of the (closed) holes of the scales $d_1,\dots,d_k$. A hole of scale $d_j$ removes measure from the set with measure $\mu_{j-1}$ only if its cell $c$ is not contained in $H$. Such a half-open cell $c$ either does not meet $H$; there are at most $\frac{\mu_k}{d_j}$ cells of this kind. Or it contains an end point of a hole of one of the scales $d_1,\dots,d_k$; as different cells are disjoint, there are at most $2\sum_{i\le k}\frac{|I|}{d_i}\le\frac{4|I|}{d_k}$ cells of this kind (none for $k=0$). So
$$\mu_{j-1}-\mu_j\le\rho_jd_j\Bigl(\frac{\mu_k}{d_j}+\frac{4|I|}{d_k}\Bigr)\le\frac1{n+1}\Bigl(\mu_k+4|I|\,\frac{d_j}{d_k}\Bigr),$$
where the last term is absent for $k=0$. Take $k=\max(j-8,0)$. If $k\ge1$, then $\frac{d_j}{d_k}\le2^{-8}$. Between $\mu_k$ and $\mu_{j-1}$ there are at most $7$ scales, and each of them removes at most $\frac{|I|}{n+1}$, so $\mu_k\le\mu_{j-1}+\frac{7|I|}{n+1}$. Hence
$$\mu_j\ge\Bigl(1-\frac1{n+1}\Bigr)\mu_{j-1}-\frac{|I|}{n+1}\Bigl(\frac7{n+1}+\frac1{64}\Bigr).$$
We iterate this $L\le n$ times. As $(1-\frac1{n+1})^n=(1+\frac1n)^{-n}\ge e^{-1}$ and $n+1\ge64$,
$$\mu_L\ge\Bigl(e^{-1}-\frac7{64}-\frac1{64}\Bigr)|I|\ge0.24\,|I| .\qquad\square$$

**Corollary.** *Let $n\ge63$, $L\le n$, $\rho_j\le\frac1{n+1}$, integer ratios $Q_j\ge2$, $d_1\le\frac1{20}|I|$ and $n|I|\ge5$. Then for every placement of the holes $A\le5$ and*
$$\log C(E,\Lambda)\le C\,n\log n\qquad\text{for all $\Lambda$ with }R(\Lambda)\le n\mu(E),$$
*uniformly in the ratios.*

*Proof.* By Lemma D $\mu\ge\frac15|I|$, so $A\le5$, $n\mu\ge1$ and $d_1\le\frac\mu4$. Let $R=n\mu\ge1$, so $\frac R\mu=n$, and $\sum_j\rho_j\le\frac L{n+1}\le1$. If $n+1\ge\frac5{c_0}$, then $\rho_j\le\frac{c_0}A$, and Theorem X gives $\log C(E,\Lambda)\le Cn(1+5\log2n)$. If $n+1<\frac5{c_0}$, the general bound $C\frac{R^2}{\mu^2}=Cn^2$ is at most $\frac{5C}{c_0}n$. $\square$

So the answer to Problem 8.4 is positive for every placement, not only with high probability; the statement (P) on random positions is then not needed. (The condition $R(\Lambda)\le n\mu$ contains the case $n=\lfloor8R/\mu\rfloor$ of the paper, since $R<\frac{(n+1)\mu}8$ there.) For $L\le Kn$ the same proof, with $\max(j-m,0)$ in place of $\max(j-8,0)$, gives $|E|\ge\bigl(e^{-K}-K\frac{m-1}{n+1}-4K2^{-m}\bigr)|I|$ for every $m\ge1$, which is at least $\frac12e^{-K}|I|$ for $n\ge n_0(K)$.

*Test (evidence only).* `code_audit_A2/density_every_placement.py`, exact integers, ratios 2 and 3, holes placed greedily so that they remove as much as possible: the inequality for $\mu_{j-1}-\mu_j$ holds in all 3680 cases ($j\le11$, all $k<j$).
