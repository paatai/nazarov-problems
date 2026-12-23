Curated by Paata Ivanisvili

# Hostile audit A — N187: `constructor_A.md` (flat orthonormal bases, frequency sets of spread O(N))

Audited file: `constructor_A.md`, md5 `7d3526b3a95f3f037f1d00aa210f027b` (same as in `MAIN_READY.txt`). The statements in `blind_statements_A.md` agree with it. No blind reconstruction, no `code_blind_*` and no second constructor file was read. Work: 21 December 2026, 21:45–23:04 PT.

## 0. Verdicts

| Item | Verdict |
|---|---|
| Theorem 1 (flat orthonormal basis for a Bessel family with $\lvert a_y\rvert\le1$) | **VALID** |
| Theorem 2 (absorption) | **VALID** |
| Theorem 3 (multisets of $N$ frequencies with diameter at most $KN$) | **VALID** |
| Corollary 4 (two clusters) | **VALID** |
| §8 remarks and numerics | VALID WITH FIXES (F3, F4) |
| §10 literature and novelty | VALID WITH FIXES (F1, F2, F5): a whole circle of papers is missing |
| §12 proposed sheet text | VALID WITH FIXES (F6) |
| Novelty | Theorems 1 and 3 and Corollary 4: new as far as I can tell, with the credits of F1. Theorem 2: known, as the text says. |

I found no fatal and no serious error. Every line of the constructor's §§2–7 was checked by hand. I also proved the crucial Lemma 4.2 a second time, by a shorter argument with a better constant (§5 below).

## 1. Required fixes

None of them touches a statement or a proof. In this section, section numbers refer to the constructor's file, unless "below" is added.

**F1 (literature, important).** §10 does not mention the known theory that is closest to Theorem 1. Add:

- *Olevskii's problem.* For $B=1$, Theorem 1 says: every real symmetric or Hermitian matrix $0\le G\le I$ of rank $N$ is the Gram matrix of functions $f_y$ on $(0,1)$ that are constant on the $N$ intervals $((j-1)/N,j/N)$ and bounded by an absolute constant. (Put $f_y=N^{1/2}\langle a_y,v_j\rangle$ on the $j$-th interval.) A. M. Olevskii asked whether *some* functions $f_y\in L^\infty(0,1)$, bounded by an absolute constant, have the Gram matrix $G$ (*Fourier Series with Respect to General Orthogonal Systems*, Springer 1975, p. 58; quoted after the papers that follow). The question was repeated as open by B. S. Kashin and S. J. Szarek (C. R. Acad. Sci. Paris 336 (2003), 931–936; Proc. Steklov Inst. Math. 243 (2003), 227–233), by G. Pisier (Bull. Amer. Math. Soc. 49 (2012), 237–323, Remark 3.7) and by B. S. Kashin (Russian Math. Surveys 77:1 (2022), 171–173, who solved the off-diagonal version). It was solved with the best constant 1 in the preprint L. Liehr, M. A. Taylor, P. Yu, *Grothendieck's theorem for Bessel sequences*, arXiv:2608.12280 (12 August 2026).
- *Flat vectors that see every direction.* K. Ball, M. Prodromou, *A sharp combinatorial version of Vaaler's theorem*, Bull. London Math. Soc. 41 (2009), 853–858. Their Theorem 1: every subspace $E\subset\mathbb R^n$ carries a probability measure on $E\cap[-1,1]^n$ with $\int v\otimes v\ge\mathrm{Id}_E$. Their Theorem 3: if $\sum|x_i|^2=d$ in $\mathbb R^d$, then some unit vector $v$ has $|\langle v,x_i\rangle|\le d^{-1/2}$ for all $i$. So one flat vector is known with constant 1. Proposition 4.1 also follows from their Theorem 1 if one accepts $CB'/r$ in (a); then (b) even holds with $c|\tilde a_y|^2/r$, without logarithms. New in Proposition 4.1 is the *logarithmic* dependence on $B'$ in (a). It is what makes the series over the halvings converge.
- Replace "The passage from one flat vector to a basis with control of the remaining kernel (Lemma 4.2, Lemma 5.1) was not found in the literature" by: "A whole orthonormal basis (equivalently: $N$ atoms in Olevskii's problem) was not found in the literature."

**F2 (two questions called "unanswered").** Both questions in the first bullet of §10 have the answer *no* as they are stated.

- Mathematics Stack Exchange 5082593: let $E\subset\mathbb C^d$ have dimension $k=\lfloor\log d/\log25\rfloor\ge1$ and let the $v_i$ contain a $\frac12$-net of the unit sphere of $E$ (at most $25^k\le d$ vectors). For every unitary $U$ some coordinate functional has norm at least $(k/d)^{1/2}$ on $UE$. So some entry of some $Uv_i$ is at least $\frac12(k/d)^{1/2}\ge c(\log d)^{1/2}d^{-1/2}$. This is the lower bound of Kashin and Szarek (2003).
- MathOverflow 156854: fine nets of spheres again. A formally checked counterexample was posted in a public web archive on 28 November 2026.

Correct text: "As stated, both questions have a negative answer. Theorem 1 gives positive results: a positive answer to the question on Mathematics Stack Exchange for families with a bounded Bessel constant, and, for the question on MathOverflow, $\sum_j\|v_j\|_\infty^2\le C$ for every subspace $U$ with an absolute constant $C$ (take $a_y=P_Ue_y$, $B=1$)."

The net also belongs in §8.3. With $d$ vectors in $\mathbb C^d$, as above, it shows that (ii) is needed even if $\#Y=N$. With $k=N$ it makes §8.3 quantitative: $B\le\#Y\le25^N$ and $C_1(B)\ge\frac12\sqrt N\ge c(\log B)^{1/2}$, so $C_1(B)$ must grow at least like $(\log B)^{1/2}$.

**F3 (§8.4).** "A Haar-random orthonormal basis gives $C(\log\#Y)^{1/2}N^{-1/2}$" is wrong for small $Y$: one unit vector already gives $(\log N)^{1/2}$. Write $C(\log(2N\#Y))^{1/2}N^{-1/2}$.

**F4 (§8.7).** For $n=24$ and $n=48$ the script works only with the numerically visible part of the space: dimension 46 and 83 instead of 48 and 96 (`two_cluster.txt`). Say so. The full spaces, computed for $n\le36$ with up to 132 digits, behave in the same way (§6 below).

**F5 (references).** Gluskin: *Extremal properties of orthogonal parallelepipeds and their applications to the geometry of Banach spaces*, Math. USSR-Sb. 64 (1989), 85–96. Giannopoulos (Studia Math. 122 (1997), 225–234) treats signed sums $\sum\varepsilon_ju_j$, not "one flat vector in a subspace"; for the latter cite Ball–Prodromou, Theorem 3.

**F6 (sheet text).** Use the wording of §8 below. It adds the credits and the words "finitely many" and moves the smallest open test case. The constructor's text does not say that the old paragraph "Still open" and the header line of the sheet have to be changed.

**Optional.** *O1:* replace Lemma 4.2 by the shorter version of §5 below. *O2:* hypothesis (i) follows from (ii) up to a factor, since $|a_y|^4\le\sum_z|\langle a_y,a_z\rangle|^2\le B|a_y|^2$. So the case $B=1$ of Theorem 1 already gives, with an absolute constant $C$: *if finitely many $a_y\in\mathbb F^N$ satisfy $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v$, there is an orthonormal basis with $|\langle v_j,a_y\rangle|\le C(B/N)^{1/2}$.* Equivalently: *every $N$-dimensional subspace of $\mathbb F^n$ has an orthonormal basis of vectors with $\|v_j\|_\infty\le CN^{-1/2}$.* This is the cleanest form of the result.

## 2. Line by line: Theorem 2 and the Gaussian facts

**Lemma 2.1.** Column norms are $(q2^{-l})(2^l/q)=1$. The supports have even length since $l\le k-1$. Row sums $\sum_{j=1}^k2^{-j/2}<\sqrt2+1$. Correct.

**Lemma 2.2.** $x_j>\frac12$ is strict, so $q_j\ge1$. The count $\sum(q_j-1)<\sum2x_j\le D/2<\#\mathcal S$ allows disjoint sets $T_j$. Row sums $2A+(\sqrt2+1)\sqrt2A=(4+\sqrt2)A$. Correct, also for $D=1$, $A=0$ and $\mathcal L=\emptyset$. With a fixed rule for the choice of the $T_j$ the matrix depends only on $(s_j)$. It is real orthogonal, so it may be used over $\mathbb C$. **Theorem 2 follows.**

**(3.1), (3.2).** Both Laplace transforms are correct for real and for complex variables with $\mathbb E|\gamma|^2=1$. The exponent in (3.2) is $5-\frac12\log2=4.653$.

**(E1).** Šidák's inequality is quoted correctly, for arbitrary covariance. The short proof is complete, also for degenerate $X''$ (log-concavity of the measure and $\mathcal C-(\lambda t+(1-\lambda)t')b\supset\lambda(\mathcal C-tb)+(1-\lambda)(\mathcal C-t'b)$).

**Lemma 3.1.** In the complex case the disc contains the square with half-side $(T/8)^{1/2}$, and real and imaginary parts have variance $v_y/2$; so the exponent $T/(8v_y)$ is right. $T\ge8\log16=22.18$. The step $e^{-T/(8v_y)}\le v_ye^{-T/8}$ takes care of any number of tiny vectors: only $\sum v_y\le B'd'$ enters, never $\#Y$. Correct.

## 3. Line by line: Theorem 1

**Lemma 4.2, Step 1.** There are $\lfloor\log_2(16B')\rfloor+1\le\mathcal L$ windows, and the last one ends below $\frac1{16}$. Both sides of (4.2) are correct. $6\mathcal L-(1+15.06+\log_2\mathcal L+\mathcal L-5)\ge11.6$ for $\mathcal L\ge5$. The chain for a bad level needs $\beta(l)=\beta(i)$, which holds inside a class. The final factor is $\frac{128}3\cdot400/34134=0.49999$, so the constant 34134 must not be rounded down.

**Step 2.** $\#Z\le0.0091\,d_i$; $\operatorname{tr}(E_iP_{V'})\ge0.9875\,d_i$; $k_0\ge0.96\,d_i$, so $k_0\ge1$; $\mathbb P(\Omega_3^c)\le(5.67c_0)^{k_0/2}\le e^{-4.8d_i}$. At $d_i=1$ the comparison is $0.6065>0.0183$, and the ratio improves with $d_i$. So conditioning on $\Omega_1$, whose probability may be as small as $e^{-d_i/2}$, is compatible with $\Omega_2$ and $\Omega_3$. All three events are even. For $y\in Z$ the new vector is orthogonal to $P\tilde a_y$, so (i) is inherited. Correct.

**Step 3.** $E_iw=E_iS_i$ because $w_{i'}\perp U_i$ for $i'>i$. $|w|^2\le C_*(1+\frac1{400})d_J\le2C_*r$. $\frac3{64}\cdot\frac1{12}=\frac1{256}$. Correct.

**Proposition 4.1.** A compact and a closed convex set are separated; $p\ge0$ is forced; the convex combination is finite. $u$ exists since $e^{-r/2}>e^{-5.5r}$. $|w^s|\le\frac12|u|$ gives $2C_*r\le|w^s\pm u|^2\le18C_*r$. (a) holds for *every* point of the support, as the proof of Lemma 5.1 needs. $r=1$ is fine.

**Lemma 5.1.** $r_i>r/2$ for $i\le n-1$. $\log_2(32B/\kappa_i)=\mathcal L(\kappa_i)$. If $X_i>(1-\theta)\kappa_0$, then $|\tilde a_y|^2=X_i/\kappa_i>\frac12$ and (b) applies. The switch from $\xi$ to $\eta$ is decided at time $i$, so the conditional expectations are correct; all measures have finite support. Markov: $0.63-\frac14\ge\frac13$. $\theta\kappa_0\le n\lambda/4$ since $n\ge r/2$. By (5.2) at most $2Br/\kappa_0$ vectors matter in the union bound, and $\log(2Br/\kappa_0)<\mathcal L+\log_2r$. Correct.

**End of the proof, and the last steps.** The process stops, because the condition fails at $r_s=1$. The count of the $s$ with $\mathcal L_s\in[x_0+k,x_0+k+1)$ is correct. For the last space, $r_\sigma\le18C_7^2\mathcal L_\sigma^8$ and the contribution $r_\sigma\kappa_\sigma$ is bounded by $F_2(B)$. The last vectors may be as bad as $\max_y|\langle v,a_y\rangle|\asymp1$; only the absorption repairs them. This is legitimate, because Lemma 2.2 needs nothing but the average. If $N$ is too small for Lemma 5.1, then $\sigma=0$ and $F_2(B)$ alone gives the bound. **Theorem 1 is proved**, with a constant that does not depend on $N$, $\#Y$ or $\mathbb F$. The remark $C_1(B)=O(\log^4(8B))$ is correct.

## 4. Line by line: Theorem 3 and Corollary 4

**Lemma 6.1.** Correct for multisets. Only translation invariance and $\dim H(\Xi)=N$ are used.

**(E2), (E3).** Only an absolute constant is needed in Turán's lemma; the form with $4e$ and exponent $n-1$ agrees with the quotation on sheet N129. (E3) is standard.

**Lemma 6.2.** For $|t|>\delta$: $4e|J'|/|J|=2e(|t|+\delta)/\delta$. The Poisson kernel is at most $4y/t^2$ for $|x_0|\le\delta/2$, and the integral is $C/\delta$ by scaling. The term $\Lambda y$ comes from $|g|=e^{-\Lambda y}|f|$. The lower half-plane is treated by $\overline{f(\bar z)}$. Cauchy: $\varrho^{-1}\le3(\Lambda+N/\delta)$. The passage to multisets is uniform on compact sets, with derivatives. Correct. Erdélyi's Theorem 8.1 was checked in arXiv:1602.02315; it is quoted correctly.

**Lemmas 6.3, 6.4.** Correct; $F\in H(\Xi)$ also for multisets.

**§7, net.** $d_{j_*}\ge\frac1N>\frac12d_{j_*}$. The intervals of $S_j$ are longer than $h_j$, so $|Q|\in(\frac12h_j,h_j]$ is possible. For $N=1$, $j_*=0$ and $\{d\ge1\}\subset S_0$.

**(1)** $\|a_y\|^2\le\frac12d_j\le\frac34$. **(2)** The enlarged intervals stay in $3I$ and are disjoint for $j\ge1$ (the left one lies in $x\le-\frac1{16}$). $\frac12Kd_j^2+d_j\le\frac98K+\frac32$. A point lies in at most three $S_j^*$. So $B=9(c_1^{-1}+8C_B^2c_1)(K+1)$ is correct and depends only on $K$. **(3)** The weight $d(x)$ puts the maximum inside. If $d(x_0)\le1/N$, (7.1) suffices; otherwise the derivative bound at scale $\frac18d_j$ gives $|f(y)|\ge\frac{4M}{5d_j}$, and (7.2) holds even with $\frac52$ in place of 3. So the passage from finitely many $y$ to all $x$ is complete. **(4)** Correct. **Theorem 3 and Corollary 4 are proved.** Clusters, multiplicities and small $N$ need no separate treatment, because Lemmas 6.1–6.3 do not see them.

## 5. A second proof of the key lemma (auditor's own)

It confirms Lemma 4.2 independently. It replaces $c/\mathcal L^3$ by $c/\log(2B')$ and needs neither the windows $\beta$, nor the trace estimate (4.4), nor the choice of sign. Notation of §4 of the constructor: $S=400$, $T=8\log(16B')$.

**Lemma.** Let $Q\ge0$ be an operator on $R$ with $\|Q\|\le1$ and $\operatorname{tr}Q=\tau>0$. Put $g=\lceil\log_2(8SB')\rceil$. There is $w\in R$ with $|w|^2\le2C_*r$, $|\langle w,\tilde a_y\rangle|^2\le T$ for all $y$, and $\langle Qw,w\rangle\ge\frac{c_0}{4g}\tau$.

*Proof.* For $l\ge0$ let $E_l$ be the spectral projection of $Q$ for $(2^{-l-1},2^{-l}]$, $d_l=\operatorname{rank}E_l$, $q_l=\operatorname{tr}(QE_l)$. So $2^{-l-1}d_l<q_l\le2^{-l}d_l$ if $d_l\ge1$, and $\sum q_l=\tau$. Some residue class $\mathfrak L$ mod $g$ has $\sum_{\mathfrak L}q_l\ge\tau/g$. Call $l\in\mathfrak L$ with $d_l\ge1$ *bad* if $d_l<SB'\sum_{i\in\mathfrak L,\,i<l}d_i$. For a bad $l$, $q_l\le2^{-l}d_l\le2SB'\sum_{i\in\mathfrak L,\,i<l}2^{-(l-i)}q_i$. The differences $l-i$ are multiples of $g$. So the bad levels carry at most $4SB'2^{-g}\le\frac12$ of $\sum_{\mathfrak L}q_l$. The other levels $l_1<\dots<l_J$ satisfy $\sum q_{l_i}\ge\tau/(2g)$ and, with $d_i:=d_{l_i}$, $d_i\ge SB'\sum_{i'<i}d_{i'}$.

Choose $w_i\in\operatorname{ran}E_{l_i}$ successively such that $S_i=w_1+\dots+w_i$ satisfies $|\langle S_i,\tilde a_y\rangle|^2\le T$ for all $y$, and $c_0d_i\le|w_i|^2\le C_*d_i$. Given $S_{i-1}$: the ranges are orthogonal, so $|S_{i-1}|^2\le C_*d_i/(SB')$, and $Z=\{y:|\langle S_{i-1},\tilde a_y\rangle|^2>T/4\}$ has at most $4C_*d_i/(TS)\le d_i/100$ elements. Let $V'$ be the orthogonal complement of $\{E_{l_i}\tilde a_y:y\in Z\}$ in $\operatorname{ran}E_{l_i}$; so $0.99d_i\le\dim V'\le d_i$. Let $G$ be a standard Gaussian vector in $V'$. By Lemma 3.1, $|\langle G,\tilde a_y\rangle|\le\frac12\sqrt T$ for all $y$ with probability at least $e^{-d_i/2}$. By (3.2), $|G|^2>C_*d_i$ has probability at most $e^{-4.6d_i}$. By (3.1), $|G|^2<c_0d_i$ has probability at most $(ec_0/0.99)^{0.495d_i}\le e^{-5.4d_i}$. So some value $w_i$ of $G$ has all three properties. For $y\in Z$, $\langle w_i,\tilde a_y\rangle=\langle w_i,E_{l_i}\tilde a_y\rangle=0$. For $y\notin Z$ add the two halves.

Let $w=S_J$. Then $|w|^2\le C_*(1+\frac1S)d_J\le2C_*r$. The ranges are orthogonal and invariant under $Q$, so $\langle Qw,w\rangle=\sum_i\langle Qw_i,w_i\rangle\ge\sum_i2^{-l_i-1}c_0d_i\ge\frac{c_0}2\sum_iq_{l_i}\ge\frac{c_0}{4g}\tau$. $\square$

With $Q=\sum_{y\in Y_1}p_y\langle\cdot,\tilde a_y\rangle\tilde a_y$ and $\tau\ge\frac14$ this is Lemma 4.2. The separation argument, applied to all $Q$ of trace 1, even gives a finitely supported measure $\mu$ on unit vectors with (a) and $\int\langle\cdot,e\rangle e\,d\mu(e)\ge\frac c{r\log(2B')}\mathrm{Id}_R$. This is a Ball–Prodromou theorem with a logarithm in place of $B'$. Lemma 5.1 then holds with $\mathcal L^{-1}$ in place of $\mathcal L^{-3}$ and under $r\ge C\mathcal L^2(\mathcal L+\log_2r)$, and $C_1(B)=O(\log^2(8B))$.

*Further cross-check.* For $\mathbb F=\mathbb R$ and $B'\le23$, Lemma 4.2 also follows from Ball–Prodromou, Theorem 4, with $\frac14$ in place of $\kappa_*$. Apply it to the vectors $\tilde a_y/\sqrt{2B'}$ and $(\mathrm{Id}-\frac1{2B'}\sum_y\tilde a_y\otimes\tilde a_y)^{1/2}f_k$ with an orthonormal basis $(f_k)$. This gives $|\langle w,\tilde a_y\rangle|^2\le2B'\le T$, $|w|^2\le2r$ and $\langle Qw,w\rangle\ge\operatorname{tr}Q$.

## 6. The attack points of the task, and numerics

**Which theorem supplies the basis?** Not Banaszczyk, Marcus–Spielman–Srivastava or Kashin. The only outside tool in Theorem 1 is Šidák's inequality, used with its exact hypotheses. The rest is separation of convex sets, an exponential Markov inequality and Haar matrices.

**Extreme cases of Theorem 1.** *Repeated vectors* add no constraint; the proof does not notice this, but the constant may depend on $B$. *Bessel condition only on average:* there can be about $B$ large vectors near one direction and about $BN$ in total; both facts enter only through $\sum v_y\le B'd'$ and (5.2). *$N=1,2$:* trivial, since $C_1(B)$ is large. *Many tiny vectors:* Lemma 3.1. *Dependence on $B$:* necessary (F2). *Real scalars:* no Hadamard matrix is needed.

`flat_opt.py` minimises $\sqrt N\max_{j,y}|\langle v_j,a_y\rangle|$ over $O(N)$ or $U(N)$ by descent. In every family the value found does not grow with $N$. A random basis grows like $(\log N)^{1/2}$.

| family ($\lvert a_y\rvert\le1$) | $B$ | real, $N=8,\dots,128$: found | random, $N=128$ | complex, $N=8,\dots,64$: found |
|---|---|---|---|---|
| orthonormal basis | 1 | 1.00–1.13 | 4.19 | 1.00 |
| basis + Hadamard basis | 2 | 1.26–1.31 | 4.21 | 1.00–1.09 |
| basis + Hadamard + random unitary | 3 | 1.41–1.42 | 4.14 | 1.16–1.17 |
| $N$, $2N$, $4N$ random unit vectors | 2–9 | 1.15–1.18, 1.31–1.36, 1.50–1.51 | 4.10–4.38 | 1.01, 1.10, 1.23 |
| four perturbed copies of a basis | 5.4–5.6 | 1.34–1.38 | 3.98 | 1.14–1.15 |
| basis + $16N$ vectors of norm $\frac14$ | 2.3–2.5 | 1.00–1.13 | 3.82 | 1.00 |
| blocks of 4 with all signs | 2 | 1.00–1.21 | 4.19 | 1.00–1.05 |

`successive.py` runs the scheme of the constructor's §5 (choose $e_1,e_2,\dots$ one after the other, then absorb) with a heuristic sampler. For $N=32,\dots,256$ the sum $\sum_j\max_y|\langle e_j,a_y\rangle|^2$ lies between 0.8 and 4.2 and increases slowly; for a random basis it lies between 1.8 and 12.0 and grows. One family shows why (b) of Proposition 4.1 is needed: for one unit vector together with many small ones, the naive flat choice *avoids* the large vector, and $\kappa(R)$ is still 0.70 when $\dim R=1$.

**Theorem 3.** `expsum_check.py` orthonormalises $H(\Xi)$ with 60–180 digits, so clusters are fully resolved, and checks (7.1), (2) and (7.2) of the constructor's §7 with the net constant $\frac14$ in place of $c_1$.

| $\Xi$ | $K$ | $N$ | Bessel constant of the net | (7.1), allowed 1 | $\sup_I\lvert u_j\rvert$ found | random, largest $N$ |
|---|---|---|---|---|---|---|
| one cluster (polynomials) | 0 | 4–64 | 1.4–1.5 | ≤ 0.32 | 0.58–0.60 | 1.48 |
| two clusters $n+n$ | 0.25, 1 | 6–72 | 1.8, 2.6 | ≤ 0.45 | 0.59–0.67 | 1.68 |
| two clusters $n+n$ | 3 | 6–72 | 4.5–4.9 | ≤ 0.37 | 0.69–0.72 | 1.80 |
| cluster + two single points | 1, 3 | 8–62 | 2.6, 4.9 | ≤ 0.36 | 0.60–0.66 | 1.67 |
| $0$ and $\pm2^i$ with multiplicity $2^i$ or $2^i/2$ | 0.5–1 | 5–63 | 2.1–2.6 | ≤ 0.38 | 0.59–0.64 | 1.60 |
| random symmetric sets | 0.5, 2 | 8–64 | 2.0–3.7 | ≤ 0.48 | 0.59–0.73 | 2.11 |
| two clusters, *large distance* (outside the uniform claim) | 10, 30 | 6–48 | 12.8, 35 | ≤ 0.38 | 0.70–0.74 | 1.71 |

For the larger $N$ the Bessel constant equals $\frac98K+\frac32$ to three digits. This is the main term of the estimate (2) for the net constant $\frac14$, so it does not depend on $N$ and is linear in $K$. The ratio in (7.2) was 0.67 throughout (allowed: 1). No basis can have all suprema below $(\max_IK(x,x)/N)^{1/2}$, which is 0.47–0.60 here. The last row suggests, but does not prove, that the large-distance case also has a positive answer. (A first run with too few quadrature nodes showed a false violation of (7.1) in the last row. The files contain only the corrected runs; an independent quadrature confirms orthonormality up to $10^{-11}$.)

`constants_check.py` re-checks 35 numerical inequalities of the proof and 4 of §5 above; all hold. The constructor's two scripts, run again, reproduce their stored output exactly.

## 7. Literature and novelty

*Searches (21 December 2026):* arXiv listing search (about 40 queries on titles and abstracts, six authors); about 30 web searches (flat, incoherent, delocalized or spread bases, Gram matrices of bounded functions, vector balancing, Vaaler, line bundles); citation lists of Nazarov–Oberlin–Thiele (41 entries; by title none concerns bases), Kashin (2022), Ball–Prodromou, arXiv:2608.12280, arXiv:1405.5417 and arXiv:1506.05694. The arXiv API and one citation index were over their limits and were not used.

*Opened:* arXiv:2608.12280 (in full); Ball–Prodromou (authors' preprint); both papers of Kashin–Szarek; Kashin (2022) in the text shown by a search engine; Pisier's Remark 3.7. Further:

- arXiv:2611.10402, Proposition 3.4: for linear functions on the sphere every orthonormal basis loses $(\log N)^{1/2}$ in the mean of the maximum. No contradiction: a net on that sphere has exponentially many points.
- arXiv:2611.41316, 2612.12442, 2610.29946, 2610.14160, 1506.05694: explicit or localized systems on spheres, mostly completed by absorption. No general theorem of the type of Theorem 1.
- arXiv:1505.03668: flat orthogonal matrices, that is, one basis. arXiv:1501.03208: a basis incoherent to a Parseval frame is a *hypothesis* there, not a result.
- arXiv:2605.15006, 2608.18405 (orthonormal bases of unitaries in II$_1$ factors): diffuse algebras, no bound that depends on a finite dimension.

*Verdict.*

- **Theorem 1:** new as far as I can tell. It is a finite form (a whole basis, $N$ atoms) of Olevskii's problem. The original problem was solved four months ago with a better constant. Theorem 1 implies a solution with some absolute constant. I see no way to deduce Theorem 1 from it.
- **Theorem 2:** known (Olevskii 1975; Ovsepian–Pełczyński 1975; several papers since).
- **Theorem 3, Corollary 4:** new as far as I can tell.
- **Proposition 4.1:** new in the dependence on $B'$. For bounded $B'$ it is contained in Ball–Prodromou (2009).

## 8. Match with the sheet, and accepted wording

The question asks for an absolute constant for *all* finite frequency sets. Theorem 3 answers it positively, and without perturbing the inner product, for the families with $(\xi_N-\xi_1)|I|\le KN$, $K$ fixed. This contains the localized case of the source ($\xi_N-\xi_1\le C_\varepsilon N^{1-\varepsilon}|I|^{-1}$) and settles the sheet's test case (two clusters of size $n$ at distance $\asymp n$). The question itself stays open. For two clusters of size $n$ the window $n\ll D<7n^{9/4}$ remains; there Theorem 3 gives only a constant that grows with $D/n$. The constructor's §§1 and 9 state this correctly and do not overclaim.

Item for the sheet (test-compiled in a copy of the sheet):

```latex
\item[(8)] \emph{Frequency sets of spread $O(N)$} (fifth pass). For every $K\ge1$ there is $C(K)<\infty$ such that every multiset
$\Xi$ of $N$ real numbers with $\max\Xi-\min\Xi\le KN$ has a $C(K)$-good pair with $w=\mathbf 1_{3I}$: the space $H(\Xi)$ has a
basis, orthonormal in $L^2(3I)$, that is bounded by $C(K)$ on $I$. This contains the source's localized case, and it settles the test
case of two clusters of equal size $n$ at distance $\asymp n$: $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{m-1}$ has such a basis for
all $n,m\ge1$ and $0<|D|\le K(n+m)$. The proof gives existence only. It rests on a finite-dimensional theorem: there is an absolute
constant $C$ such that, if finitely many vectors $a_y\in\mathbb C^N$ satisfy $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v$,
then $\mathbb C^N$ has an orthonormal basis $(v_j)$ with $|\langle v_j,a_y\rangle|\le C(B/N)^{1/2}$ for all $j$ and $y$.
Equivalently, every $N$-dimensional subspace of $\mathbb C^n$ has an orthonormal basis of vectors whose coordinates have modulus at
most $CN^{-1/2}$. The basis vectors are chosen one after the other from the part of the Gaussian measure where all inner products are
small. A multi-scale argument shows that this can be done without avoiding any $a_y$. So the reproducing kernel of the remaining space
decreases, and Haar matrices (Olevskii's absorption) turn the resulting bound on average into a uniform one.
```

Credit, to be added to the paragraph "Credit":

```latex
(8): the finite-dimensional theorem and its application to exponential sums are new as far as we can tell. The theorem is a finite form
of a problem of Olevskii (1975) on Gram matrices of uniformly bounded functions, which was solved in the preprint \cite{LTY} with a
theorem of Ball and Prodromou \cite{BP}. Known ingredients: \v{S}id\'ak's inequality for Gaussian slabs, Olevskii's absorption, the
Borwein--Erd\'elyi bound, and Bernstein's inequality for exponential sums.
```

First sentences of the paragraph "Still open" (its last sentence can stay):

```latex
\noindent\emph{Still open:} the general case, that is, frequency sets whose spread is much larger than their number. The smallest open
test case is now the two-cluster space $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{n-1}$ with $D/n\to\infty$ and $D<7n^{9/4}$ (bounded
$D/n$ is covered by (8), larger $D$ by (5)).
```

Bibliography:

```latex
\bibitem{LTY} L.~Liehr, M.~A.~Taylor, P.~Yu, \emph{Grothendieck's theorem for Bessel sequences}, arXiv:2608.12280 (Aug 2026).
\bibitem{BP} K.~Ball, M.~Prodromou, \emph{A sharp combinatorial version of Vaaler's theorem}, Bull.\ Lond.\ Math.\ Soc.\ \textbf{41}
(2009), no.~5, 853--858.
```

In the header line "Our progress", replace "the smallest open test case being two polynomial clusters at distance comparable to their size" by "the smallest open test case being two polynomial clusters of equal size $n$ at distance $D$ with $D/n\to\infty$ and $D<7n^{9/4}$".

## 9. Remarks outside the claims (auditor's own, not audited)

**R1 (what the logarithm in Proposition 4.1(a) buys).** Let $B$ be fixed. With Ball–Prodromou in place of Proposition 4.1 the constructor's scheme gives $|\langle e_i,a_y\rangle|^2\le CB/r$. Then $\kappa$ still drops by a fixed factor per halving, but each halving costs $O(B)$. After $O(\log\log N)$ halvings $\kappa\le1/\log N$, and a random basis of the rest costs $O(1)$. So known theorems give Theorem 1 with an extra factor $(\log\log N)^{1/2}$. This makes the statement plausible independently of Lemma 4.2, and it shows exactly what Lemma 4.2 adds.

**R2 (consequences; worth a separate target).** Let $V$ be an $N$-dimensional space of functions, $Y$ a finite set and $A\ge1$ with $\sum_{y\in Y}|f(y)|^2\le AN\|f\|^2$ and $\sup|f|\le A\max_Y|f|$ on $V$. Theorem 1 with $a_y=(AN)^{-1/2}\varphi_y$, $B=1$, gives an orthonormal basis of $V$ bounded by $C_1(1)A^{3/2}$. Both hypotheses are standard for a fine net at the natural scale in the following cases.

- Polynomials of degree at most $n$ on $S^d$: Corollary 1.3 of arXiv:2612.12442 (8 December 2026).
- Homogeneous holomorphic polynomials on the sphere of $\mathbb C^K$, every $K$: Rudin's problem, solved in October 2026 (arXiv:2610.14160, 2610.29946).
- Holomorphic sections $H^0(M,L^k)$ of the powers of a positive Hermitian line bundle over a compact Kähler manifold of dimension $m$. Here $N\asymp k^m$ and the scale is $k^{-1/2}$. The first bound is the sub-mean-value property, the second a gradient estimate in local frames. B. Shiffman *conjectured* uniformly bounded orthonormal bases for these spaces (arXiv:1404.1508, §1). Known are a fraction $\beta$ of the dimension (Shiffman) and $1-\varepsilon$ of it (Marzo–Ortega-Cerdà, arXiv:1405.5417). I found no proof of the full conjecture.

So Theorem 1 deserves its own paper if the blind reconstruction confirms it, and the third item would be more visible than N187. The literature on it needs its own search. Because so much depends on Theorem 1, I gave a second proof of its key lemma.

**R3.** Theorem 1 says nothing about spherical harmonics of one degree $n$ on $S^2$ (dimension $2n+1$, but about $n^2$ net points, so $B\asymp n$). So there is no conflict with the fact that this case is open.

## 10. Files

`code_audit_A/`: `constants_check.py/.txt`, `flat_opt.py`, `flat_opt_R.txt`, `flat_opt_C.txt`, `expsum_check.py/.txt`, `successive.py/.txt`. The numerics are evidence only; no verdict depends on them.
