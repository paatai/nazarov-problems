Curated by Paata Ivanisvili

# Hostile audit of R6 (N095, item (29), for all $s>\frac m2+2$)

**Audited:** §9 ("R6") of `targets/upper-tail-finite-smoothness/audit_hostile_A.md`, md5 `60756282245d1a743b4548c3090a7840`, together with the claim that §§2–7, 9, 10 of `constructor_A.md` ("[A]", md5 `df87282ecaf0c9a6d70573834657c1b5`) use only $\gamma=s-\frac m2>2$ and $D+1>s$. Monday 21 December 2026, 17:22–17:40 PT (final version).
The auditor had seen neither file before and has not opened `blind_reconstruction_R6.md` (nor `blind_reconstruction_A.md`).

## 0. Verdict

| part | verdict | remark |
|---|---|---|
| Step 1 (Lemma 5.1 for Gaussian coefficients) | **VALID** | |
| Step 2 (resampling one bump, (E1)) | **VALID WITH FIX** (wording) | (E1) is right; "the field has its original law again" is not: its law has a density $\le p_0^{-1}$ with respect to the original one (G1) |
| Step 3 (the chain) | **VALID WITH FIX** (wording) | the $F^{(n)}$, $n<L$, do not have the law of $F$, and $F_0^{(n)},\zeta_n$ are then not independent; the estimate does not need it (G2) |
| Step 4 (sum over positions, (E2)) | **VALID WITH FIX** (wording) | range of the positions (G3); the sum has to be taken before the supremum in (E1) (G4) |
| Step 5 (union bound) | **VALID** | one superfluous factor (G6), one condition on $W_n$ not written (G7) |
| "§§2–7, 9, 10 of [A] use only $\gamma>2$ and $D+1>s$" | **TRUE of the arguments** | two sentences quote $s>\frac{3m}2$ and need new text (G5); list in §3 |
| **Proposition R6:** Theorems 1–3, Corollary 4 of [A] for all $s>\frac m2+2$ | **VALID WITH FIXES** | all fixes are wording; full corrected proof: `supplement_R6.md` |

I tried to break the proof at every place named in the task and found no gap. The mechanism is sound: each step uses **one** bump, integrates it out *with the full sum over the data that only this step sees*, and then pays the constant $p_0^{-1}$ to return to the law of $F$. Nothing about independence of bumps at different scales is used.
The result is new only for $m\ge3$ (for $m=2$, $\frac m2+2=3=\frac{3m}2$).

## 1. Fixes (exact replacement text for §9 of `audit_hostile_A.md`; all are carried out in `supplement_R6.md`)

- **G1** (Step 2, last sentence). Replace "*After the step the field has its original law again.*" by: "*The law of the new field $F_0+G(\zeta')$ has a density at most $p_0^{-1}$ with respect to the law of $F$. By (E1) the next step can therefore start again from a field with the law of $F$, at the price of the factor $p_0^{-1}$.*"
- **G2** (Step 3). Replace "Put $F^{(L)}=F$, and for $n=L,\dots,1$ apply Step 2 … $F^{(n-1)}=F_0^{(n)}+G_n(\zeta_n')$." by: "*For the ball $B_n$ let $\kappa_n(u,dz)$ be a regular conditional law of $\zeta$ given $F_0+G_n(\zeta)=u$ (Step 2). Put $F^{(L)}=F$ and, for $n=L,\dots,1$, draw $\zeta_n$ from $\kappa_n(F^{(n)},\cdot)$ and, independently, $\zeta'_n$ from the law of $\zeta$ given $|\zeta|\le1$, and put $F^{(n)}_0=F^{(n)}-G_n(\zeta_n)$, $F^{(n-1)}=F_0^{(n)}+G_n(\zeta'_n)$. Let $\Psi_n(u)$ be the mean of $\prod_{l\le n}\Phi_l$ for the chain started at $F^{(n)}=u$. (For $n<L$ the law of $F^{(n)}$ is not that of $F$; only $\mathbb E\Psi_n(F)$ will be used.)*"
- **G3** (Step 4, first sentence). Replace "over **all** positions of the non-roots and all $Q'_i$" by "*over all positions of the non-roots with $B(c_i,2\varrho_i)\subset\mathcal D$, admissible or not, and all $Q'_i$*". (Without the inclusion Step 2 is not available. Admissibility is needed only for the bound of $K_{B_l}(F^{(l)})$ in Step 3, i.e. for the inequality $\mathbb P(A_{c,Q'})\le\sum_{(T,\lambda)}\mathbb E\prod\Phi_l$, not for the summation.)
- **G4** (Step 4). After "Process $n=L,L-1,\dots,1$ with (E1)." insert: "*In stage $n$ the sum over $Q'_n$ and over the $c_j$ with $p(j)=n$ is taken first: $\Psi_{n-1}$ does not depend on them, so $\sum\mathbb E\Psi_n(F)=\mathbb E[(\sum\Phi_n)(F,\zeta)\,\Psi_{n-1}(F_0+G_n(\zeta'))]$, and (E1) is applied to $\Phi=\sum\Phi_n$. (A sum of the suprema in (E1) would not do.)*"
- **G5** (first paragraph, and [A]). In [A] 9.4 replace "and $s_k>\frac{3k}2$ because $s>\frac{3m}2$, $k\le m$" by "*and $s_k-\frac k2=s-\frac m2>2$, so $s_k>\frac k2+2$*"; in the proof of Corollary 4 replace "because $2s-m>2m\ge4>2+2\alpha$" by "*because $2s-m>4>2+2\alpha$*"; in 2.1 "$>m\ge2$" by "$>2$".
- **G6** (Step 5, optional). The factor $2^{mu_i}$ in the number of positions is superfluous: given $Q'_i\ni x_i$ each child's centre has $O_m(1)$ choices, because $|c_j-c(Q'_i)|\le3\delta_j+\sqrt mr_i/M\le4\delta_j$. Then $\varepsilon=\frac\gamma{2(\gamma+m)}$ suffices. (The stated count and $\varepsilon$ are also correct.)
- **G7** (Step 5, last line). For the forest (several roots) one also needs $C_6W_n\le\theta$; it holds for large $M$ since $W_n$ is as small as we like.

## 2. The suspicious places, one by one

**Step 1.** Re-derived. On $\mathcal O_T$, $e^{-|\zeta|^2/2}\le Ce^{-T^2/16}e^{-|\zeta|^2/4}$. Critical points of $g+G$ do not depend on $\zeta_0$, which contributes $2h/\sigma$; the area formula in $\sigma(\zeta_1,\dots,\zeta_m)$; then $\int_B|\det D^2g|\mathbf 1\{|\nabla g|\le n\}\le C(1+K)^m(1+n)^m$, the determinant estimate inside [A] Lemma 5.1 with all $t_q=n$ (re-derived: Laplace expansion, minors as Jacobians in $x_I$ for frozen $x_{I^c}$, Sard and Milnor). The constant depends on $m,D,\sigma$ only.

**Step 2.** *(E1)*: $F_0,\zeta,\zeta'$ are independent; given $F_0$ the factors $\Phi(F_0+G(\zeta),\zeta)$ and $\Psi(F_0+G(\zeta'))$ are independent; the second has mean $\le p_0^{-1}\mathbb E[\Psi(F_0+G(\zeta))\mid F_0]$. Correct. *Regular conditional laws*: $\zeta$ is $\mathbb R^{m+1}$-valued, so a kernel $\kappa(u,dz)$ exists, and any version defined for all $u$ will do; the pointwise inequality of Step 3 holds for *all* values of the $z_n$ and all $|z'_n|\le1$, so no null set has to be discussed (supplement, Lemma 3.1).
*Law after the step*: G1. I looked for a hidden use of independence of $F_0^{(n)}$ and $\zeta_n$ in the chain, or of the tail $e^{-T_n^2/16}$ under the wrong law: there is none, because (E1) is applied to $\mathbb E\Psi_n(F)$ with a fresh $F$ of the original law each time.

**Step 3.** *Supports.* $\operatorname{supp}\chi$ is a compact subset of the open ball $B^\circ(0,2)$, and $x_l\notin B^\circ(c_n,2\varrho_n)$ for $l<n$, so $F^{(l)}=F$ near $x_l$. *Exclusion*: by (c) of Lemma 7.1, $|x_i-x_l|\ge\min(\delta_i,\delta_l)$ for all pairs, so any numbering with nonincreasing $\delta_i$ is allowed; $p(i)<i$ can be achieved as well because $\delta_i\le\delta_{p(i)}$. *Roughness of $F^{(l)}$*: $F^{(l)}-F=\sum_{n>l}(G_n(\zeta'_n)-G_n(\zeta_n))$; the balls of one scale are $3\varrho$-separated (admissibility), so at most $C_m$ doubled balls contain a point, and a bump of radius $2^{-p}\varrho_l$ contributes $C(1+T_n)2^{-p(\gamma-2)}$: the only direct use of $\gamma>2$ in R6. *Labels*: if $\lambda_l>1$, then $\lambda_l^2\le4\cdot2^{-p(\gamma-2)}(1+T_n)^2$ for some $n\in\mathcal I(l,p)$, and for given $n,p$ at most $C_m$ indices $l$ qualify; so $\sum\lambda_l^2\le C\sum(1+T_n)^2$. Correct.

**Step 4.** *What the later factors see.* $\Phi_l$ depends on $c_l$, $Q'_l$, and $c_j$ with $p(j)=l$; the resampling at stage $l$ depends on $c_l$. Hence $\Psi_{n-1}$ depends on $c_i,Q'_i$ ($i\le n-1$) and on the $c_j$ with $p(j)\le n-1$. A child $j$ of $n$ has $j>n$ and $p(j)=n$, so $c_j$ is not among them, nor is $Q'_n$; $c_n$ itself is among them (or is the fixed centre of a root). The field $F^{(n)}$ *does* depend on the $c_j$ with $p(j)=n$ through the earlier resamplings; this is harmless exactly because after (E1) it is replaced by $F$. In stage $j$ the centre $c_j$ is a parameter and the bound does not depend on it. So the bookkeeping is a genuine recursion $\mathcal S_n\le a_n\mathcal S_{n-1}$ (supplement, (4.2)).
*Dropping the relation between labels and positions*: for each admissible position $\lambda=\lambda(T,c)$ lies in the set $\Lambda=\{\sum\lambda_l^2\le C\sum(1+T_n)^2\}$, which does not depend on the position; all terms are $\ge0$; so $\sum_{c}\sum_T\mathbb E\prod\Phi^{T,\lambda(T,c)}\le\sum_{(T,\lambda)\in\Lambda}\sum_c\mathbb E\prod\Phi^{T,\lambda}$. An upper bound, as claimed.
*The case $L=2$ in one line* (parent 1, child 2, labels fixed): $\sum_{c_2,Q'_1,Q'_2}\mathbb E[\Phi_2(F,\zeta_2)\Phi_1(F^{(1)},\zeta_1)]\le Ch_2\sum_{c_2,Q'_1}\mathbb E\,\Phi_1(F,\zeta_1)$ by (E1) and Step 1, for each fixed $c_2$, and $\sum_{c_2,Q'_1}\Phi_1\le C_6\#\{\text{low critical points in }B_1\}$, because $c_2$ occurs in $\Phi_1$ only through $|x-c_2|\le3\delta_2$; so the total is $\le Ch_1h_2$, with no power of $\delta_1/\delta_2$.
*Order of summation*: G4. With the wrong order (supremum over $F_0$ for each position, then the sum) one would lose the number of positions; with the right one, a critical point $x$ is counted once for $Q'_n$ and at most $C_6$ times for each child.

**Step 5.** *Positions*: count re-derived (G6). *Hölder*: $\sum a^{1-\varepsilon}b^\varepsilon\le(\sum a)^{1-\varepsilon}(\sum b)^\varepsilon$ over the admissible positions with $A_{c,Q'}\ne\varnothing$; exponent $\gamma(1-\varepsilon)-2m\varepsilon=\frac\gamma2$ for $\varepsilon=\frac\gamma{2(\gamma+2m)}$. *Independence of $M$*: $p_0,\sigma,C_6$, the constants of Steps 1, 3, 4, $c_1$ and the overlap numbers do not involve $M$; $M$ enters only through $h_i$ and the count $(2^{u_i}M)^m$. *Recursion*: a node with parameter $u$ has, for a non-empty $A_{c,Q'}$, at most $C_6$ children at each of $u+1$ scales; the isomorphism class of a tree is the label of the root and, for each scale, a multiset of classes of subtrees, so $(\sum_{q\le C_6}(CW_n)^q)^{u+1}$ is an upper bound (ordered tuples overcount). $2\theta u$ is absorbed by $\frac\gamma2u\log2$ since $\theta=\frac{\gamma\log2}8$. *Shapes*: the sum over data is at most the sum over (isomorphism classes of shapes) × (positions on one representative); no factor for the numbering is hidden.

## 3. §§2–7, 9, 10 of [A]: every use of $s>\frac{3m}2$

A search of the whole file for $3m$, $\gamma>m$, $\gamma\pm m$, $\beta$, "$s>3$", "$2m\ge4$" and a reading of all proofs give the following complete list.

| lines of [A] | place | kind |
|---|---|---|
| 8, 20, 23 | Claims | statement |
| 27, 37 | summary, §1 | comment (heuristic) |
| 42 | §2.1, "$\gamma:=s-\frac m2>m\ge2$" | definition; replace by "$>2$" |
| 177–187 | §8: $\varepsilon_1,\beta,\theta$, the factor $M^{-\beta}$ | **real use**; replaced by Steps 1–5 |
| 215 | §9.4, $s_k>\frac{3k}2$ | hypothesis of Theorem 2 on the faces; replace (G5) |
| 244 | §10, Corollary 4 | "$2s-m>2m\ge4$"; replace (G5): $2s-m=2\gamma>4$ is all that is needed for item (16) with $\alpha\in(\frac m{m+1},1)$ |
| 246 | §10, finite range | statement; the argument works for every $s>\frac m2+2$ |
| 251, 253, 254, 288, 292, 294, 302–334 | §§11, 14, 15 | statements |

What is really used elsewhere: $\gamma>2$ in Lemmas 3.1 ($\beta_1=\min(\gamma-2,D+1-s)$, convergence of the pieces in $C^2$), 3.2 (variances and Kolmogorov exponent of the second derivatives) and 6.1 ($\sum2^{-p(\gamma-2)}$); $D+1>s$ in 3.1, $D+1>\gamma$ in 3.2; $s>\frac m2+2$ for $H^s\subset C^2$ (§2.2) and for an integer $n_0\in(\frac m2+1,s]$ (9.2; the interval has length $>1$). §§4, 5, 7, 9.1, 9.3, 9.5 and Theorem 3 use only $C^2$ paths, $D$, or Theorem 2. In 9.4 the bounds (S) for $\rho_k$ need $2s>m-k$ only. The order of proof is not circular: Theorem 2 in dimensions $k<m$ does not use §9.

## 4. Tests

- **Kac–Rice in the new range** (`code_audit_R6/pairs3d.py`, evidence only): $m=3$, $s=4\in(3.5,4.5]$, Matérn field of smoothness $\frac52$. Mean number (per unit volume) of pairs of critical points at distance $d$ to $2d$ with $|F(x_1)|\le h_1=d^\gamma$, $|F(x_2)|\le h_2d^\gamma$, divided by $h_1h_2$: $0.26,\ 0.047,\ 0.012,\ 0.0030$ for $d=0.4,\ 0.1,\ 0.025,\ 0.00625$ ($h_2=1$). (E2) says "bounded"; a factor for the positions would be $d^{-3}=16,\dots,4\cdot10^6$.
- **Valleys** (heuristic). $F_0=x_1^2+\dots+x_{m-j}^2$ (a $j$-plane of critical points): after an affine perturbation of size one, critical points created by the rough part at scale $\delta$ need slopes $\lesssim\delta^{\gamma-1}$ in $j$ directions, probability $\delta^{j(\gamma-1)}$, and there are then about $\delta^{-j}$ of them; the mean $\delta^{j(\gamma-2)}$ is bounded as $\delta\to0$ exactly when $\gamma\ge2$. So $\gamma>2$, not $\gamma>m$, is the natural condition for (E2).
- **Degenerate shapes.** Children at the scale of the parent ($u_p=0$ or $v=u_p$): the balls are $3\varrho$-separated, the bump of the child does not touch $B_p$, and $|x_p-c_j|\le3\delta_j$ is still one of $O_m(1)$ choices. Several roots in different cubes $Q_a$: only the common numbering by $\delta$ matters.
- **$\gamma\downarrow2$:** $C_9,C_{10}\to\infty$, $M\to\infty$; no uniformity is claimed. **$\gamma=m$:** nothing happens. **$m=2$:** the statement is that of [A].
- **The range.** Under (S), $C^2$ paths $\iff s>\frac m2+2$ (supplement, §0): "every field of the class with $C^2$ paths" is right.

## 5. Order of the constants

$m,s,A,c_0,C_0\to D,m_K,c_1,r_*,\sigma,p_0\to$ constants of Steps 1–4 $\to\varepsilon,\theta,C'\to M,N_0\to C,c$ of Theorem 2. No circle.

## 6. Novelty and credit

Four web searches (exponential tails for critical points or components of fields of finite smoothness; upper concentration at the natural speed; overcrowding; exponential moments under local nondeterminism), on top of those of audit A of the same day. Nothing for finite smoothness was found: Priya's overcrowding estimates (arXiv:2012.10857) assume that all moments of the spectral measure are finite; Gass–Stecconi need $C^{p+1}$ paths for the moment of order $p$; McAuley (arXiv:2601.04002) has bounds $O(R^{-N})$, for $C^\infty$ covariances. **R6: NEW AS FAR AS WE CAN TELL**, as an extension of item (29). The credits are those of item (29); no new reference is needed. (Optional for dimension one, next to Cuzick: R. N. Miroshin, Teor. Veroyatn. Primen. 22 (1977), 631–641 and 851–856, criteria for finite factorial moments of the number of zeros by local nondeterminism; seen in the abstracts only.)

## 7. Text for the sheet

`code_audit_R6/n095_text_R6.tex`: complete new item (29) and proof paragraph, and old and new text of the five other sentences that change (header, answer box, two in the credit, one in "Still open"). `code_audit_R6/apply_text_R6.py` applies them to a copy of the sheet and checks that each old text occurs exactly once; done in /tmp for the sheet versions 926ac9a7… and c324c125…: 37 pages, no overfull line, no undefined reference. Compared with the draft `code_audit_A/n095_text_R6_variant.tex`: the sentence "after this the field has its original law again" is corrected (G1), the credit no longer speaks of innovations on all scales at once, and Hölder's inequality is mentioned.
*Outside the sheet* the old range also occurs in `problems.yaml` (line 2328, twice: "with s > 3m/2" and "for m >= 3 for spectral densities of order |xi|^(−2s) with m/2 + 2 < s <= 3m/2") and in the README line generated from it.

## 8. Not checked

The proofs of [A] §§3, 4, 7, 9, 10 were re-read for the range of $s$, not audited anew (they have passed an audit and a blind reconstruction). The proof of item (16) was not read. No comparison with the blind reconstruction of R6.
