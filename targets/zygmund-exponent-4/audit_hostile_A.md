Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (multi-scale dust, first report)

Target `zygmund-exponent-4`, problem N133. Object: `constructor_A.md`, md5 `0ab722f300847d65e66a4d826f675eec`; statements `blind_statements_A.md`. FINAL VERSION, 22 December 2026, 12:16 PT (first version 11:58 PT; since then only the test results in Section 4, the reference to `theorem_X.md` in Section 5 and one remark in Section 7 were added; the verdicts did not change). The second report `constructor_A2.md` is audited in `audit_hostile_A2.md`.

Not opened before this version was final: `blind_hints_A.md`, `blind_hints_A2.md`, `blind_statements_A2.md`, `blind_reconstruction_A.md`, `code_blind_A/`. Read: the two constructor files, the statements, `code_A/`, the sheet N133, Problem 8.4 in `paper/zygmund-exponent/main.tex`, and Theorem 1.4 of Nazarov 1993 in the original (page image).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (filling $N$ unknown positions, loss $(C_0(n+1))^{2N-1}$) | **VALID** |
| Theorem 2 (dust, arbitrary positions, $L$ scales) | **VALID** |
| Corollary 3 (a) | **VALID** |
| Corollary 3 (b), every placement | **VALID** |
| Corollary 3 (b), random positions, probability $\ge1-9d_1/\lvert I\rvert$ | **VALID**; the probability can be improved to $1-13\,d_1/((n+1)^2\lvert I\rvert)$ (Section 5) |
| Proposition 4 | **VALID** |
| "Settles Problem 8.4" | **VALID WITH FIXES**: only for ratios $Q\ge n$ (Section 6, F1) |
| Proposed sheet text | **VALID WITH FIXES** F2, F3 |

I found no gap in any proof. All fixes concern wording. Novelty: new as far as I can tell (Section 7).

## 2. Line-by-line check

**Facts used.** (F1): for $T=\mathbf 1_{E'}$ compressed to $L^2_\Lambda$ the off-diagonal part has Hilbert–Schmidt norm squared at most $R\sum_{r\ne0}|\hat{\mathbf 1}_{E'}(r)|^2\le R|E'|$, so at most $R|E'|/(|E'|/2)^2=4R/|E'|$ eigenvalues are smaller than $|E'|/2$. Right. (3.1): $a\mapsto P_V\sum a_kv_{kt}$ is a linear map $\mathbb C^{n+1}\to V$ with $\dim V\le n$, so there is a unit vector in its kernel; the rest is Cauchy–Schwarz and $E'+kt\subset B$. Right. (F2): checked against the page image of the original: Theorem 1.4 is stated for $p(z)=\sum_{k=1}^nc_kz^{m_k}$, $m_k\in\mathbb Z$, a measurable $E\subset\mathbb T$, with $\sum|c_k|\le\{\frac{16e}\pi\frac1{\mu(E)}\}^{n-1}\sup_E|p|$ and normalised measure. Exactly the form used. (F3) is \eqref{eq:arcs} of the sheet with $K=1$.

**Lemma 1.**
- If $l\in W$, some $j\in G$ has $l\le j\le l+n$, so every $l+k$ has distance $\le n$ from $j$ and lies in $G\cup\partial G$. If $l\notin W$, $(a\star v)_l=0$. So (4.1) contains all terms. Each $j\in\partial G$ occurs in at most $n+1$ sums.
- $\sum_l(a\star v)_le^{2\pi il\theta}=q(e^{-2\pi i\theta})V(\theta)$: right.
- $1=\int|q|^2\le(n+1)|S|+\frac12$, so $|S|\ge\frac1{2(n+1)}$; $|S'|\ge\frac12|S|$ (if $\int_S|V|^2=0$, then $V=0$, because $V$ is a trigonometric polynomial that vanishes on a set of positive measure).
- $\frac{16e}{\pi|S'|}\le\frac{64e(n+1)}\pi=C_0(n+1)$; $\frac2{|S|}\int_S|V|^2\le4(n+1)\cdot2\|a\star v\|^2$; with (4.1) the constant is $16(n+1)\le C_0(n+1)$. So the exponent is $2N-2+1$.
- *Approximate recurrence.* The error $g$ enters only through $\|a\star v\|_2$. No division by a value of $q$ is made outside $S$. Nothing is assumed about the roots of $q$. *Unit vector.* It is used twice, in $\int|q|^2=1$ and in $|q|^2\le n+1$; no lower bound for $a_0$ or $a_n$ is needed. *Close or distant positions.* (F2) does not depend on the frequencies. The sums over $W$ and $\partial G$ depend on $G$, not the constant.

**Lemma 5.** With $\delta_j=\frac{d_j}4$, $\rho_j\le\frac1{64}$, $Q_j\ge8$:
(i) two links of one hole give $|h|\ge\frac12d_j$; right, also for the wrap-around, since there are at least 4 cells.
(ii) $2\delta_j+2\rho_jd_j=0.53125\,d_j$, times $\frac87$: $0.6072\le0.61$.
(iii) $0.16+\frac{0.61}8=0.2363<\frac14$ and $0.16+\frac{0.65}8=0.2413<\frac14$. The two cases (level of $c$ smaller than $r$; equal to $r$) are complete, and a level-$r$ hole of another cluster that is so near is linked to $g_K$, hence in the same group. So it does no harm that groups of the same level are not compared.
(iv) right; the measure of the $\eta$-neighbourhood of a closed arc without the arc is at most $2\eta$.

**Step 1.** By induction, up to null sets, even $A_{r+1}=I\setminus U_r$ holds. For $s>r$ the points of $\hat H_K$ are within $0.65\,d_{s+1}\le0.082\,d_s$ of $g_K$, so (iii) with root level $s$ applies.

**Step 2.** $2\bigl(\frac{0.61}{8A}+\frac1{128A}\bigr)\bigl(\frac14+\frac87\bigr)A\mu=0.2342\,\mu\le\frac\mu2$. Here all three conditions $Q_j\ge8A$ (for $j=r<L$), $d_1\le\frac\mu4$ and $A\ge1$ are used. With $Q_j\ge8$ only, the first term would be $\asymp|I|/Q_r$, which exceeds $\mu$ for large $A$. So a condition $Q_j\gtrsim A$ is needed for this argument.

**Step 3.** Hull length $\le(\frac14+\frac1{32}+\frac{1.3}8)d_r=0.44375\,d_r$. No wrap-around: $\frac12d_r+0.444\,d_r\le0.24<1$. $\hat H_K$ has at most two arcs, so $|G|\le\frac{|\hat H_K|}t+2\le N_r$. For $l\in\partial G$: $|l|t\le0.4516\,d_r<\frac12d_r$, so $l\notin G$ really means $x+lt\notin\hat H_K$; the distance to $g_K$ is at most $\frac{0.65}8d_r+\frac{d_r}{128}=0.0891\,d_r\le0.16\,d_r$; Lemma 5 (iii) gives $x+lt\notin U_r$. $w\le57\,An+n\le58An$. The integration over $x$ uses only that translations preserve the measure; $t$ and $a$ do not depend on $x$, so no measurability problem occurs. All exceptional sets are countable unions of translates of null sets.

**Step 4.** $\sum_r(N_r+1)\log(C_0(n+1))$ is the only place where the scales are summed; $N_r+1=256An(\rho_r+1.3/Q_r)+3$, $n\le8R/\mu$. Right. The remaining arc has length $\ge|I|-1.22\,d_1\ge0.695\,\mu$.

**Corollary 3.** (a) right. (b) $R=\frac{n\mu}8$, $\sum\rho_j\le1$, $\sum_{j<L}\frac1{Q_j}\le1$: right. Random positions: the hole covers a given point with probability at most $\frac{\rho_j}{1-\rho_j}\le\frac{64}{63(n+1)}$; $n(y+y^2)\le1.0321$ for $n\ge63$; $e^{-1.04}=0.3535$. Independence of the parts of $E$ in different $d_1$-cells: right, since all holes in a $d_1$-cell are determined by that cell. $\operatorname{Var}|E|\le\frac{|I|d_1}4$, deviation $\frac{|I|}6$: probability at most $\frac{9d_1}{|I|}$. Right. $A\le6$, $8A\le48\le n$. Right.

**Proposition 4.** A position in $\partial G_x$ outside $E$ would belong to $G_x$; right. $F$ is measurable: whether $|G_x|\le N$, $G_x\subset[-w,w]$ depends only on the pattern of $E$ at the positions $|l|\le w+n$. The factor $2(w+n)+1$ is right.

## 3. The points named for the attack

1. *Turán bound in Lemma 1*: right, see above. The machine search for the worst constant (Section 4) finds $(\text{constant})^{1/2N}\le0.64\,(n+1)$, far below the bound.
2. *Summation over scales*: right. The term $L$ is a real cost of this proof (one polynomial factor per scale); it is removed in the second report.
3. *Measurability and averaging over progressions*: no averaging over $t$ in this report; the step is fixed for each scale.
4. *$Q_j\ge8A$*: used in Step 2 only (in Lemma 5 and Step 3 $Q_j\ge8$ is enough).
5. *Probability estimate*: right, but weak for $|I|\asymp d_1$; see Section 5.

*What the theorem says for large $A$.* The bound is useful only if $E$ is dense in the short arc $I$. If $A\sum_j(\rho_j+1/Q_j)\gtrsim R/\mu$, it is weaker than the known $CR^2/\mu^2$. As $\sum_j\rho_j\ge1-\frac1A$ always, $A\sum_j\rho_j$ is comparable to $A$ for $A\ge2$.

## 4. Own numerics (evidence only)

`code_audit_A/lemma1_constant.py` (60 digits): the exact best constant in Lemma 1 (largest generalised eigenvalue) for $n=1,2,3,5,8$, $N\le5$, for adversarial $a$ (a root of order $n$ at $1$; roots of unity; clusters of roots; random) and five arrangements of $G$. All ratios are below the bound. The worst arrangement is always that of consecutive positions, with $(\text{constant})^{1/2N}/(n+1)$ between $0.14$ and $0.64$.

`code_audit_A/clusters_exact.py` (integers and fractions, own code): Lemma 5 (i)–(iv), Step 1, the measure in Step 2, and $|G|\le N_r$ and the known neighbours in Step 3, for $L\le4$, $Q_j\in\{9,10,13,16\}$, with adversarial placements (holes at cell walls, chains at distance exactly $\frac{d_j}4$ and just above). 60 configurations with up to 4471 holes, 829 filled clusters: all assertions hold. Largest values: chain of attached holes $0.549\,d_{s+1}$ (bound $0.61$), measure lost in Step 2 $0.030\,\mu$ (bound $0.5$). *Limit of this test:* in all these sets $A\le1.06$, because holes of relative size at most $\frac1{64}$ at four scales cannot give more. The dependence on $A$ was checked by hand only.

`code_audit_A/random_measure.py`: the variance of $|E|$ for random dust with ratio 2 in four cases is at most $0.07$ times the bound used in Section 5.

## 5. Addition: a better probability (now part of `theorem_X.md`, Corollary X2; checked by nobody else at the time of writing)

**(P)** *Let $n\ge63$, $L\le n$, $\rho_j\le\frac1{n+1}$, integer ratios $Q_j\ge2$, and let the positions of the holes be independent and uniform in their cells. Then $\mathbb P(|E|<\frac16|I|)\le\frac{13\,d_1}{(n+1)^2|I|}$.*

*Proof.* Let $X_j$ be the measure of $I$ without the holes of the scales $d_1,\dots,d_j$ and $\mathcal F_j$ the information about these holes. A point is covered by the hole of its $d_j$-cell with probability at most $\frac{\rho_j}{1-\rho_j}\le\frac1n$, so $X_j\ge(1-\frac1n)X_{j-1}+D_j$ with $D_j=X_j-\mathbb E[X_j|\mathcal F_{j-1}]$. Given $\mathcal F_{j-1}$, the measures removed in the $\frac{|I|}{d_j}$ cells are independent with values in $[0,\rho_jd_j]$, so $\mathbb E D_j^2\le\frac{|I|}{d_j}\cdot\frac{(\rho_jd_j)^2}4$. By induction $X_L\ge(1-\frac1n)^L|I|+S$, $S=\sum_j(1-\frac1n)^{L-j}D_j$. The $D_j$ are orthogonal, so $\mathbb ES^2\le\frac{|I|}{4(n+1)^2}\sum_jd_j\le\frac{|I|d_1}{2(n+1)^2}$. As $(1-\frac1n)^n\ge0.3649$ for $n\ge63$, $X_L<\frac16|I|$ implies $S<-0.198\,|I|$, and Chebyshev's inequality gives the claim. $\square$

So for $|I|\ge24d_1$ the probability in Corollary 3 (b) is at least $1-\frac1{(n+1)^2}$. It tends to 1 as $n\to\infty$ for a fixed ratio $|I|/d_1$, which is what "with high probability" in Problem 8.4 asks. The bound $1-9d_1/|I|$ does not give this (for $|I|=24d_1$ it is $\frac58$).

## 6. Required fixes (wording)

- **F1.** Problem 8.4 puts no lower bound on the ratio $Q$ and asks for uniformity in $Q$. So Corollary 3 answers it for $Q\ge n$ only. (For $48\le Q\le n$ Theorem 2 gives $C(n+\frac{n^2}Q)\log n$, which is $o(n^2)$ if $Q/\log n\to\infty$. For bounded $Q$ it gives nothing.) Write "answers Problem 8.4 for ratios $Q\ge n$", not "settles Problem 8.4".
- **F2.** The sheet text omits conditions. "For every fixed placement with $|E|\ge|I|/A$ the bound is $O(An\log(2An))$" needs $Q_j\ge\max(n,8A)$, $d_1\le\frac\mu4$, $n\ge63$, $n\mu\ge8$. The random statement needs $n\ge63$, $d_1\le|I|/24$, $n|I|\ge48$.
- **F3.** The new text for "Still open" ("dust with more than about $n$ irregular scales or with bounded ratios of consecutive scales") must agree with the version of the theorem that is recorded; see `audit_hostile_A2.md`.

## 7. Literature and novelty

*Searched on 22 December 2026*: arXiv (14 queries: lacunary with Logvinenko–Sereda; Zygmund, lacunary, uncertainty; Turán–Nazarov; Remez for exponential polynomials; Sidon and uncertainty; missing values of recurrences; annihilating pairs, lacunary; gaps and uniqueness; observability from measurable sets; Kovrizhkin), OpenAlex citations of Kovrizhkin 2003 (8 items) and of Saucedo–Tikhonov 2026 (none), two web searches (quantitative Zygmund theorem and Cantor-type sets; filling of unknown values of a recurrence by Turán's lemma). Nothing on sets with holes at many scales for Zygmund spectra, and no form of Lemma 1. One automatic summary of a web search says that Nazarov proved the bound $\exp(C/|E|^2)$ to be sharp by Cantor-type sets. I did not find this in the sources it names (thesis and 2003 paper of Kovrizhkin, searched for the words sharp, optimal, Cantor), and Nazarov's own remark after Corollary 3.7, quoted on the sheet, gives only the exponent $1-\varepsilon$, on arcs. So it does not change the status.

- **Lemma 1**: elementary consequence of Turán's lemma and Parseval's formula. I do not know a source. Status: *new as far as I can tell; short*.
- **Theorem 2, Corollary 3, Proposition 4**: *new as far as I can tell*. The relation step and the filling from fine to coarse are Nazarov's scheme and the scheme of the sheet; the report says so.

## 8. Accepted wording for the sheet

If the second report is recorded, use the text in `audit_hostile_A2.md`. If only this report is recorded, the theorem as proposed in Section 11 of `constructor_A.md` is accepted, and the paragraph after it must read:

> So for $\sum_j\rho_j\le\frac12$, $L\le R/\mu$ and $Q_j\ge\max(16,L)$ the power $1$ holds up to one logarithm. Problem 8.4 of the paper quoted at the end of this section concerns holes of relative size $\frac1{n+1}$ at $L\le n\asymp R/\mu$ scales. If $n\ge63$, $n\mu\ge8$, $d_1\le\frac\mu4$ and all ratios are at least $\max(n,8A)$, then $\log C(E,\Lambda)\le CAn\log(2An)$ for every placement of the holes. If the positions are independent and uniform, $n\ge63$, $n|I|\ge48$, $d_1\le|I|/24$ and all ratios are at least $n$, then with probability at least $1-9d_1/|I|$ we have $\log C(E,\Lambda)\le Cn\log n$ for all $\Lambda$ with $8R(\Lambda)\le n\mu$. For bounded ratios the problem is not answered by this theorem.
