Curated by Paata Ivanisvili

# Hostile audit A — N187: `constructor_A.md` (flat orthonormal bases, frequency sets of spread O(N))

Audited file: `constructor_A.md`, md5 `7d3526b3a95f3f037f1d00aa210f027b` (same as in `MAIN_READY.txt`). The statements in `blind_statements_A.md` agree with it. No blind reconstruction, no `code_blind_*` and no second constructor file was read. Work: 21 December 2026, from 21:45 PT; the end time is at the bottom.

## 0. Verdicts

| Item | Verdict |
|---|---|
| Theorem 1 (flat orthonormal basis for a Bessel family with $\lvert a_y\rvert\le1$) | **VALID** |
| Theorem 2 (absorption) | **VALID** |
| Theorem 3 (multisets of $N$ frequencies with diameter at most $KN$) | **VALID** |
| Corollary 4 (two clusters) | **VALID** |
| §8 remarks and numerics | VALID WITH FIXES (F3, F4) |
| §10 literature and novelty | VALID WITH FIXES (F1, F2, F5); a whole circle of papers is missing |
| §12 proposed sheet text | VALID WITH FIXES (F6) |
| Novelty | Theorems 1 and 3 and Corollary 4 are new as far as I can tell. Theorem 2 is known. Theorem 1 needs the credits in F1. |

No fatal and no serious error was found. Every line of §§2–7 was checked by hand. The crucial Lemma 4.2 was also proved a second time, by a shorter argument with a better constant (§5 below).

## 1. Required fixes

None of them touches a statement or a proof of §§1–7.

**F1 (literature, important).** §10 does not mention the known theory that is closest to Theorem 1. Add:

- *Olevskii's problem.* For $B=1$, Theorem 1 says: every symmetric or Hermitian matrix $0\le G\le I$ of rank $N$ is the Gram matrix of functions $f_y$ on $(0,1)$ that are constant on the $N$ intervals $((j-1)/N,j/N)$ and bounded by an absolute constant (put $f_y=N^{1/2}\langle a_y,v_j\rangle$ on the $j$-th interval). Whether *some* functions $f_y\in L^\infty(0,1)$, bounded by an absolute constant, have the Gram matrix $G$ was asked by A. M. Olevskii (*Fourier Series with Respect to General Orthogonal Systems*, Springer 1975, p. 58). It was repeated as open by B. S. Kashin and S. J. Szarek (C. R. Acad. Sci. Paris 336 (2003), 931–936; Proc. Steklov Inst. Math. 243 (2003), 227–233), by G. Pisier (Bull. Amer. Math. Soc. 49 (2012), 237–323, Remark 3.7) and by B. S. Kashin (Russian Math. Surveys 77:1 (2022), 171–173, who solved the off-diagonal version). It was solved with the best constant 1 in the preprint L. Liehr, M. A. Taylor, P. Yu, *Grothendieck's theorem for Bessel sequences*, arXiv:2608.12280 (12 August 2026).
- *Flat vectors that see every direction.* K. Ball and M. Prodromou, *A sharp combinatorial version of Vaaler's theorem*, Bull. London Math. Soc. 41 (2009), 853–858. Their Theorem 1: every subspace $E\subset\mathbb R^n$ carries a probability measure on $E\cap[-1,1]^n$ with $\int v\otimes v\ge\mathrm{Id}_E$. Their Theorem 3: if $\sum|x_i|^2=d$ in $\mathbb R^d$, some unit vector $v$ has $|\langle v,x_i\rangle|\le d^{-1/2}$ for all $i$. So one flat vector is known with constant 1, and Proposition 4.1 is known with $C B'/r$ in (a) and with $c|\tilde a_y|^2/r$, without logarithms, in (b). What is new in Proposition 4.1 is the *logarithmic* dependence on $B'$ in (a). It is what makes the series over the halvings converge.
- Replace the sentence "The passage from one flat vector to a basis with control of the remaining kernel (Lemma 4.2, Lemma 5.1) was not found in the literature" by: "A whole orthonormal basis (equivalently: $N$ atoms in Olevskii's problem) was not found in the literature, in particular not in the papers that cite Ball–Prodromou or Kashin."

**F2 (two questions called "unanswered").** Both questions quoted in the first bullet of §10 have the answer *no* as they are stated. Mathematics Stack Exchange 5082593: let $E\subset\mathbb C^d$ have dimension $k=\lfloor\log d/\log25\rfloor$ and let the $v_i$ contain a $\frac12$-net of the unit sphere of $E$ (at most $25^k\le d$ vectors). For every unitary $U$ some coordinate functional has norm at least $(k/d)^{1/2}$ on $UE$, so some entry of some $Uv_i$ is at least $\frac12(k/d)^{1/2}\ge c(\log d)^{1/2}d^{-1/2}$. This is the lower bound of Kashin and Szarek (2003). MathOverflow 156854: fine nets of spheres again; a formally checked counterexample was posted in a public web archive on 28 November 2026. Correct text: "As stated both questions have a negative answer. Theorem 1 gives the positive result under a Bessel hypothesis." The same example with $k=N$ belongs in §8.3 and makes it quantitative: $\#Y\le25^N$, $B\le25^N$, hence $C_1(B)\ge\frac12\sqrt N\ge c(\log B)^{1/2}$. So (ii) is needed even when $\#Y=N$, and $C_1(B)$ must grow at least like $(\log B)^{1/2}$.

**F3 (§8.4).** "A Haar-random orthonormal basis gives $C(\log\#Y)^{1/2}N^{-1/2}$" is wrong for small $Y$ (one unit vector already gives $(\log N)^{1/2}$). Write $C(\log(2N\#Y))^{1/2}N^{-1/2}$.

**F4 (§8.7).** For $n=24$ and $n=48$ the script works only with the numerically visible part of the space: dimension 46 and 83 instead of 48 and 96 (this is printed in `two_cluster.txt`). Say so. The full spaces, computed with up to 180 digits, behave in the same way (§6 below).

**F5 (references).** Gluskin: *Extremal properties of orthogonal parallelepipeds and their applications to the geometry of Banach spaces*, Math. USSR-Sb. 64 (1989), 85–96. Giannopoulos (Studia Math. 122 (1997), 225–234) treats signed sums $\sum\varepsilon_ju_j$, not "one flat vector in a subspace"; for the latter cite Ball–Prodromou, Theorem 3.

**F6 (sheet text).** Use the wording of §8 below. It adds the credits, says "existence only", and moves the smallest open test case.

**O1 (optional).** Replace Lemma 4.2 by the shorter version in §5 below.

**O2 (optional).** Hypothesis (i) follows from (ii) up to a factor: $|a_y|^4\le\sum_z|\langle a_y,a_z\rangle|^2\le B|a_y|^2$, so $|a_y|^2\le B$. Hence Theorem 1 for $B=1$ already gives, with an absolute constant $C$: *if $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v\in\mathbb F^N$, there is an orthonormal basis with $|\langle v_j,a_y\rangle|\le C(B/N)^{1/2}$.* Equivalently: *every $N$-dimensional subspace of $\mathbb F^n$ has an orthonormal basis of vectors with $\|v_j\|_\infty\le CN^{-1/2}$.* This is the cleanest form of the result.

## 2. Line-by-line check: Theorem 2 and the Gaussian facts

**Lemma 2.1.** Column norms $(q2^{-l})\cdot(2^l/q)=1$; the support $q2^{-l}\ge2$ can be halved since $l\le k-1$; row sums $\sum_{j=1}^k2^{-j/2}<\sqrt2+1$. Correct.

**Lemma 2.2.** $\#\mathcal L<D/2$ and $x_j>\frac12$ hold by strict inequalities, so $q_j\ge1$. The count $\sum(q_j-1)<\sum2x_j\le D/2<\#\mathcal S$ is what allows disjoint sets $T_j$. Row sums: $2A+(\sqrt2+1)\sqrt2A=(4+\sqrt2)A$. Correct, also for $D=1$, for $A=0$ and for $\mathcal L=\emptyset$. The matrix depends only on $(s_j)$ once a rule for the choice of the $T_j$ is fixed. It is real orthogonal, so it may be used over $\mathbb C$. **Theorem 2 follows.**

**(3.1), (3.2).** Both Laplace transforms are correct, for real and for complex variables with $\mathbb E|\gamma|^2=1$. Exponent in (3.2): $5-\frac12\log2=4.653\ge4.6$.

**(E1).** Šidák (1967) is quoted correctly, for arbitrary covariance. The short proof is complete, also for degenerate $X''$: the law of $X''$ is log-concave and $\mathcal C-(\lambda t+(1-\lambda)t')b\supset\lambda(\mathcal C-tb)+(1-\lambda)(\mathcal C-t'b)$.

**Lemma 3.1.** In the complex case the disc contains the square with half-side $(T/8)^{1/2}$, and the parts have variance $v_y/2$, so the exponent $T/(8v_y)$ is right. $T\ge8\log16=22.18$. The step $e^{-T/(8v_y)}\le v_ye^{-T/8}$ is the place where vectors of any size and any number of tiny vectors are handled: only $\sum v_y\le B'd'$ enters, never $\#Y$. Correct.

## 3. Line-by-line check: Theorem 1

**Lemma 4.2, Step 1.** The number of windows is $\lfloor\log_2(16B')\rfloor+1\le\mathcal L$, and the last window ends below $\frac1{16}$. (4.2) is correct on both sides ($\beta d_l\ge3n_l/(16\mathcal L)$ by pigeonhole, $\beta d_l/2<\operatorname{tr}A_l\le n_l$). $6\mathcal L-(1+15.06+\log_2\mathcal L+\mathcal L-5)\ge11.6$ for $\mathcal L\ge5$. The chain for a bad level uses $\beta(l)=\beta(i)=\beta$, which holds inside a class. The final factor is $\frac{128}3\cdot400/34134=0.49999$; the constant 34134 must not be rounded down.

**Step 2.** $\#Z\le0.0091\,d_i$. $\operatorname{tr}(E_iP_{V'})\ge0.9875\,d_i$. $k_0\ge0.96\,d_i$ and in particular $k_0\ge1$. $\mathbb P(\Omega_3^c)\le(5.67\,c_0)^{k_0/2}\le e^{-4.8d_i}$. At $d_i=1$: $0.6065>0.0183$, and the ratio improves with $d_i$. So the conditioning on $\Omega_1$, which has only probability $\ge e^{-d_i/2}$, is compatible with $\Omega_2$ and $\Omega_3$. The three events are even. For $y\in Z$ the new vector is orthogonal to $P\tilde a_y$, so (i) is inherited. For $i=1$, $Z=\emptyset$. Correct.

**Step 3.** $E_iw=E_iS_i$ because $w_{i'}\perp U_i$ for $i'>i$. $|w|^2\le C_*(1+\frac1{400})d_J\le2C_*r$. $\frac{3}{64}\cdot\frac1{12}=\frac1{256}$. Correct.

**Proposition 4.1.** Separation of a compact convex set from a closed convex set; $p\ge0$ is forced; the convex combination is finite. The vector $u$ exists since $e^{-r/2}>e^{-5.5r}$. $|w^s|\le\frac12|u|$ gives $2C_*r\le|w^s\pm u|^2\le18C_*r$. (a) holds for *every* point of the support, as §5 needs. The case $r=1$ is fine.

**Lemma 5.1.** $r_i>r/2$ for $i\le n-1$. $B'=B/\kappa_i$ gives $\log_2(32B')=\mathcal L(\kappa_i)$. (5.1) is used only on $(0,1]$. When $X_i>(1-\theta)\kappa_0$ we have $|\tilde a_y|^2=X_i/\kappa_i>\frac12$, so (b) applies. The switch from $\xi$ to $\eta$ is decided at time $i$, so the conditional expectations are correct; all measures have finite support. Markov: $0.63-\frac14\ge\frac13$. $\theta\kappa_0=c_6\kappa_0/(128\mathcal L^3)\le n\lambda/4$ since $n\ge r/2$. Union bound: at most $2Br/\kappa_0$ vectors matter, by (5.2), and $\log(2Br/\kappa_0)<\mathcal L+\log_2r$. The vectors with small $|P_Ra_y|^2$ need no argument. Correct.

**End of the proof (also the last steps, when few dimensions are left).** The process stops because the condition fails at $r_s=1$. The count of $s$ with $\mathcal L_s\in[x_0+k,x_0+k+1)$ is correct, since $\mathcal L_s$ increases by at least $c_7(x_0+k+1)^{-3}$ per step inside the window. For the last space the inequality $r_\sigma<C_7\mathcal L_\sigma^4(\mathcal L_\sigma+\log_2r_\sigma)$ gives $r_\sigma\le18C_7^2\mathcal L_\sigma^8$, and the contribution is at most $r_\sigma\kappa_\sigma$, bounded by $F_2(B)$. The last vectors may be as bad as $\max_y|\langle v,a_y\rangle|\asymp1$. Only the absorption repairs them. This is legitimate, because Lemma 2.2 needs nothing but the average. If $N$ itself is too small for Lemma 5.1, then $\sigma=0$ and $F_2(B)$ alone gives the bound. **Theorem 1 is proved**, with a constant that does not depend on $N$, $\#Y$ or $\mathbb F$. The remark $C_1(B)=O(\log^4(8B))$ is also correct.

## 4. Line-by-line check: Theorem 3 and Corollary 4

**Lemma 6.1.** Correct for multisets; only translation invariance and $\dim H(\Xi)=N$ are used. No upper bound on the frequencies is needed.

**(E2).** Turán's lemma for real frequencies and intervals; only an absolute constant is needed. The form with $4e$ and exponent $n-1$ agrees with the statement quoted on sheet N129. **(E3)** is standard.

**Lemma 6.2.** For $|t|>\delta$: $4e|J'|/|J|=2e(|t|+\delta)/\delta$. The Poisson kernel is at most $4y/t^2$ for $|x_0|\le\delta/2$. The integral is $C/\delta$ by scaling. $\Lambda y$ is added because $|g|=e^{-\Lambda y}|f|$. The lower half-plane is treated by $\overline{f(\bar z)}$. Cauchy's estimate: $\varrho^{-1}\le2/\delta+\Lambda+N/\delta\le3(\Lambda+N/\delta)$. The passage to multisets by divided differences is uniform on compact sets, with derivatives. Correct. Comparison: Erdélyi's Theorem 8.1 (checked in arXiv:1602.02315) reads $|f'(0)|\le(\lambda+2e(n+1))\|f\|_{[-1,1]}$, as quoted.

**Lemmas 6.3, 6.4.** Correct. The function $F$ is in $H(\Xi)$ also for multisets.

**§7, net.** $d_{j_*}\ge\frac1N>\frac12d_{j_*}$; the intervals of $S_j$ are longer than $h_j$, so $|Q|\in(\frac12h_j,h_j]$ is possible. $N=1$: $j_*=0$ and $\{d\ge1\}\subset S_0$.

**(1)** $\|a_y\|^2\le\frac12d_j\le\frac34$. **(2)** The enlarged intervals stay inside $3I$ and are disjoint for $j\ge1$ (the left one lies in $x\le-\frac1{16}$). $d_j^2N^{-1}(\Lambda+N/d_j)=\frac12Kd_j^2+d_j\le\frac98K+\frac32$. At most three values of $j$ see a given $x$. So $B=9(c_1^{-1}+8C_B^2c_1)(K+1)$ is correct and depends only on $K$. **(3)** The weight $d(x)$ makes the maximum attained in the interior. If $d(x_0)\le1/N$, (7.1) suffices. Otherwise the derivative bound at scale $\frac18d_j$ gives $|f(y)|\ge\frac{4M}{5d_j}$. (7.2) holds even with $\frac52$ in place of $3$. **(4)** Correct. **Theorem 3 and Corollary 4 are proved.** The passage from finitely many $y$ to all $x\in I$ is therefore complete.

## 5. A second proof of the key lemma (auditor's own)

This confirms Lemma 4.2 independently. It replaces $\kappa_*=c_0/(256\mathcal L^3)$ by $c/\log(2B')$, and it needs neither the windows $\beta$, nor the trace estimate (4.4), nor the choice of sign. Notation of §4 of the constructor, $S=400$, $T=8\log(16B')$.

**Lemma.** Let $Q\ge0$ be an operator on $R$ with $\operatorname{tr}Q=\tau>0$ and $\|Q\|\le1$. Put $g=\lceil\log_2(8SB')\rceil$. There is $w\in R$ with $|w|^2\le2C_*r$, $|\langle w,\tilde a_y\rangle|^2\le T$ for all $y$, and $\langle Qw,w\rangle\ge\frac{c_0}{4g}\tau$.

*Proof.* For $l\ge0$ let $E_l$ be the spectral projection of $Q$ for $(2^{-l-1},2^{-l}]$, $d_l=\operatorname{rank}E_l$, $q_l=\operatorname{tr}(QE_l)$. So $2^{-l-1}d_l<q_l\le2^{-l}d_l$ if $d_l\ge1$, and $\sum q_l=\tau$. Some residue class $\mathfrak L$ mod $g$ has $\sum_{\mathfrak L}q_l\ge\tau/g$. Call $l\in\mathfrak L$ with $d_l\ge1$ bad if $d_l<SB'\sum_{i\in\mathfrak L,i<l}d_i$. For a bad $l$, $q_l\le2^{-l}d_l\le2SB'\sum_{i\in\mathfrak L,i<l}2^{-(l-i)}q_i$. Summing over $l$ and using that the differences $l-i$ are multiples of $g$, the bad levels carry at most $4SB'2^{-g}\le\frac12$ of $\sum_{\mathfrak L}q_l$. So the good levels $l_1<\dots<l_J$ have $\sum q_{l_i}\ge\tau/(2g)$ and $d_i\ge SB'\sum_{i'<i}d_{i'}$, where $d_i:=d_{l_i}$.

Choose $w_i\in\operatorname{ran}E_{l_i}$ successively such that $S_i=w_1+\dots+w_i$ satisfies $|\langle S_i,\tilde a_y\rangle|^2\le T$ for all $y$ and $c_0d_i\le|w_i|^2\le C_*d_i$. Given $S_{i-1}$, we have $|S_{i-1}|^2\le C_*d_i/(SB')$, because the ranges are orthogonal. So $Z=\{y:|\langle S_{i-1},\tilde a_y\rangle|^2>T/4\}$ has at most $4C_*d_i/(TS)\le d_i/100$ elements. Let $V'$ be the orthogonal complement of $\{E_{l_i}\tilde a_y:y\in Z\}$ in $\operatorname{ran}E_{l_i}$; so $0.99d_i\le\dim V'\le d_i$. Let $G$ be a standard Gaussian vector in $V'$. By Lemma 3.1, $|\langle G,\tilde a_y\rangle|\le\frac12\sqrt T$ for all $y$ with probability at least $e^{-d_i/2}$. By (3.2), $|G|^2>C_*d_i$ has probability at most $e^{-4.6d_i}$. By (3.1), $|G|^2<c_0d_i$ has probability at most $(ec_0/0.99)^{0.495d_i}\le e^{-5.4d_i}$. So some value $w_i$ of $G$ has all three properties. For $y\in Z$, $\langle w_i,\tilde a_y\rangle=\langle w_i,E_{l_i}\tilde a_y\rangle=0$; for $y\notin Z$ add the two halves.

Let $w=S_J$. Then $|w|^2\le C_*(1+\frac1S)d_J\le2C_*r$, and since the ranges are orthogonal and invariant under $Q$, $\langle Qw,w\rangle=\sum_i\langle Qw_i,w_i\rangle\ge\sum_i2^{-l_i-1}c_0d_i\ge\frac{c_0}2\sum_iq_{l_i}\ge\frac{c_0}{4g}\tau$. $\square$

With $Q=\sum_{y\in Y_1}p_y\langle\cdot,\tilde a_y\rangle\tilde a_y$, $\tau\ge\frac14$, this is Lemma 4.2. The separation argument, applied to all $Q$ with trace $1$, even gives a finitely supported measure $\mu$ on unit vectors with (a) and $\int e\otimes\bar e\,d\mu\ge\frac c{r\log(2B')}\mathrm{Id}_R$: a Ball–Prodromou theorem with a logarithm in place of $B'$. Then Lemma 5.1 holds with $\mathcal L^{-1}$ in place of $\mathcal L^{-3}$ and with $r\ge C\mathcal L^2(\mathcal L+\log_2r)$, and $C_1(B)=O(\log^2(8B))$.

*A further cross-check.* For $B'\le23$ and $\mathbb F=\mathbb R$, Lemma 4.2 also follows from Ball–Prodromou, Theorem 4, with $\frac14$ in place of $\kappa_*$. Apply it to the vectors $\tilde a_y/\sqrt{2B'}$ and $(\mathrm{Id}-\frac1{2B'}\sum\tilde a_y\otimes\tilde a_y)^{1/2}f_k$, $(f_k)$ an orthonormal basis: this gives $|\langle w,\tilde a_y\rangle|^2\le2B'\le T$, $|w|^2\le2r$ and $\langle Qw,w\rangle\ge\operatorname{tr}Q$.

## 6. The attack points of the task, and numerics

**Which theorem supplies the basis?** Not Banaszczyk, Marcus–Spielman–Srivastava or Kashin. The only outside tool in Theorem 1 is Šidák's inequality for centred Gaussian slabs, used with its exact hypotheses. The rest is separation of convex sets, an exponential Markov inequality and Haar matrices.

**Extreme cases of Theorem 1.** *Repeated vectors* add no constraint; the proof does not notice this, but its constant is still allowed to depend on $B$. *Condition (ii) only on average:* near a given direction there can be about $B$ large vectors and in total about $BN$; both facts enter only through $\sum v_y\le B'd'$ and (5.2). *$N=1,2$:* the bound is trivial, $C_1(B)\ge(4+\sqrt2)F_2(B)^{1/2}$ is large. *Very many tiny vectors:* see Lemma 3.1. *Dependence on $B$:* necessary (F2). *Real scalars:* no Hadamard matrix is needed, only a constant factor.

`flat_opt.py` minimises $\sqrt N\max_{j,y}|\langle v_j,a_y\rangle|$ over $O(N)$ or $U(N)$ by descent. In every family the value found does not grow with $N$, while a random basis grows like $(\log N)^{1/2}$:

| family ($\lvert a_y\rvert\le1$) | $B$ | real, $N=8,\dots,128$: found | random at $N=128$ | complex, $N=8,\dots,64$: found |
|---|---|---|---|---|
| orthonormal basis | 1 | 1.00–1.13 | 4.19 | 1.00 |
| basis + Hadamard basis | 2 | 1.26–1.31 | 4.21 | 1.00–1.09 |
| basis + Hadamard + random unitary | 3 | 1.41–1.42 | 4.14 | 1.16–1.17 |
| $N$, $2N$, $4N$ random unit vectors | 2–9 | 1.15–1.18, 1.31–1.36, 1.50–1.51 | 4.10–4.38 | 1.01, 1.10, 1.23 |
| four perturbed copies of a basis | 5.4–5.6 | 1.34–1.38 | 3.98 | 1.14–1.15 |
| basis + $16N$ vectors of norm $\frac14$ | 2.3–2.5 | 1.00–1.13 | 3.82 | 1.00 |
| blocks of 4 with all signs | 2 | 1.00–1.21 | 4.19 | 1.00–1.05 |

`successive.py` runs the scheme of §5 (choose $e_1,e_2,\dots$ one after the other, then absorb) with a heuristic sampler. $\sum_j\max_y|\langle e_j,a_y\rangle|^2$ stays between 0.8 and 4.2 for $N=32,\dots,256$ (random basis: 1.8 to 12.0, growing). One family shows why part (b) of Proposition 4.1 is needed: for one unit vector together with many small ones, the naive flat choice *avoids* the large vector, and $\kappa(R)$ stays at 0.70 down to $\dim R=1$.

@@EXPSUM@@

`constants_check.py` re-checks 35 numerical inequalities of the proof; all hold. The constructor's own scripts were run again; @@RERUN@@

## 7. Literature and novelty

*Searches (21 December 2026):* arXiv listing search (about 35 queries: titles, abstracts, seven authors), about 20 web searches (flat, incoherent, delocalized or spread bases; Gram matrices of bounded functions; vector balancing; Vaaler; line bundles), citation lists of Nazarov–Oberlin–Thiele (41 entries, none on bases), of Kashin 2022, of Ball–Prodromou, of arXiv:2608.12280 and of Marzo–Ortega-Cerdà. One citation index was over its free limit and was not used.

*Opened:* arXiv:2608.12280 (in full), Ball–Prodromou (authors' preprint), Kashin–Szarek (both papers), Kashin 2022 (Math-Net text), Pisier's Remark 3.7; arXiv:2611.10402 (Proposition 3.4: linear functions on the sphere, where every orthonormal basis loses $(\log N)^{1/2}$; no contradiction, a net there has exponentially many points); arXiv:2611.41316, 2612.12442, 2610.29946, 2610.14160, 1506.05694 (spheres: explicit localized systems, a random rotation of a small remainder, and absorption; no general theorem of the type of Theorem 1); arXiv:1505.03668 (flat orthogonal matrices, the case of one basis); arXiv:1501.03208 (a basis incoherent to a Parseval frame is a *hypothesis* there, not a result).

*Verdict.*

- **Theorem 1:** new as far as I can tell. It is a finite form ("$N$ atoms", a whole basis) of Olevskii's problem. The original problem was solved four months ago with a better constant. Theorem 1 implies a solution of it with some absolute constant, but does not follow from it in any way that I can see.
- **Theorem 2:** known (Olevskii 1975; Ovsepian–Pełczyński 1975; several papers since). The text says so.
- **Theorem 3, Corollary 4:** new as far as I can tell. No paper that cites the source constructs such a basis.
- **Proposition 4.1:** new in the dependence on $B'$; for bounded $B'$ it is contained in Ball–Prodromou (2009).

## 8. Match with the sheet, and accepted wording

The question asks for an absolute constant for *all* finite frequency sets. Theorem 3 answers it, positively and without perturbing the inner product, exactly for families with $(\xi_N-\xi_1)|I|\le KN$ with fixed $K$. This contains the localized case of the source ($\xi_N-\xi_1\le C_\varepsilon N^{1-\varepsilon}|I|^{-1}$) and settles the sheet's test case (two clusters of size $n$ at distance $\asymp n$). The question itself stays open. For two clusters of size $n$ the window $n\ll D<7n^{9/4}$ remains; there Theorem 3 only gives a constant that grows with $D/n$. The claims in §§1 and 9 of the constructor are formulated correctly and do not overclaim.

```latex
\item[(8)] \emph{Frequency sets of spread $O(N)$} (fifth pass). For every $K\ge1$ there is $C(K)<\infty$ such that every multiset
$\Xi$ of $N$ real numbers with $\max\Xi-\min\Xi\le KN$ has a $C(K)$-good pair with $w=\mathbf 1_{3I}$: $H(\Xi)$ has a basis,
orthonormal in $L^2(3I)$, that is bounded by $C(K)$ on $I$. This contains the source's localized case and settles the test case of two
clusters of equal size $n$ at distance $\asymp n$: $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{m-1}$ has such a basis for all
$n,m\ge1$ and $|D|\le K(n+m)$. The proof gives existence only. It rests on a finite-dimensional theorem: there is an absolute
constant $C$ such that, if finitely many $a_y\in\mathbb C^N$ satisfy $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$ for all $v$, then
$\mathbb C^N$ has an orthonormal basis $(v_j)$ with $|\langle v_j,a_y\rangle|\le C(B/N)^{1/2}$ for all $j$ and $y$; equivalently, every
$N$-dimensional subspace of $\mathbb C^n$ has an orthonormal basis of vectors with coordinates at most $CN^{-1/2}$. The basis vectors
are chosen one after the other from the part of the Gaussian measure where all inner products are small. A multi-scale argument shows
that this can be done without avoiding any $a_y$, so that the reproducing kernel of the remaining space decreases, and Haar matrices
(Olevskii's absorption) turn the resulting bound on average into a uniform one.
```

*Credit line:* "(8): the application to exponential sums and the finite-dimensional theorem are new as far as we can tell. The latter is a finite form of a problem of Olevskii (1975) on Gram matrices of uniformly bounded functions, which was solved in \cite{LTY} with a theorem of Ball and Prodromou \cite{BP}. Known ingredients: Šidák's inequality, Olevskii's absorption, the Borwein–Erdélyi bound and Bernstein's inequality for exponential sums."

*Still open:* "frequency sets whose spread is much larger than their number. The smallest open test case is now the two-cluster space $\mathcal P_{n-1}\oplus e^{iDx}\mathcal P_{n-1}$ with $D/n\to\infty$ and $D<7n^{9/4}$ (for larger $D$ see (5))." The old sentence on $D\asymp n$ and the header line "the smallest open test case being two polynomial clusters at distance comparable to their size" must be changed accordingly.

*New bibliography entries:* `LTY`: L. Liehr, M. A. Taylor, P. Yu, *Grothendieck's theorem for Bessel sequences*, arXiv:2608.12280 (Aug 2026). `BP`: K. Ball, M. Prodromou, *A sharp combinatorial version of Vaaler's theorem*, Bull. Lond. Math. Soc. 41 (2009), 853–858.

## 9. Remarks outside the claims (auditor's own, not audited)

**R1 (what the logarithm in Proposition 4.1(a) buys).** With Ball–Prodromou in place of Proposition 4.1 the same scheme gives $|\langle e_i,a_y\rangle|^2\le CB/r$, and $\kappa$ still drops by a fixed factor per halving, at a cost $O(B)$ each. After $O(\log\log N)$ halvings $\kappa\le1/\log N$, and a random basis of the rest costs $O(1)$. So known theorems give Theorem 1 with an extra factor $(\log\log N)^{1/2}$. This makes the statement plausible independently of §4, and it shows exactly what §4 adds.

**R2 (consequences; worth a separate target).** Let $V$ be an $N$-dimensional space of functions, $Y$ a finite set and $A\ge1$ with $\sum_{y\in Y}|f(y)|^2\le AN\|f\|^2$ and $\sup|f|\le A\max_Y|f|$ on $V$. Then Theorem 1 with $a_y=(AN)^{-1/2}\varphi_y$ gives an orthonormal basis of $V$ bounded by $C_1(1)A^{3/2}$. Both hypotheses are standard for a fine net at the natural scale in the following cases.

- Polynomials of degree at most $n$ on $S^d$: Corollary 1.3 of arXiv:2612.12442 (8 December 2026).
- Homogeneous polynomials of degree $N$ on the sphere of $\mathbb C^K$, every $K$: Rudin's problem, solved in October 2026 (arXiv:2610.14160, 2610.29946).
- Holomorphic sections $H^0(M,L^k)$ of the powers of a positive Hermitian line bundle on a compact Kähler manifold. Here $\dim\asymp k^m$ and the scale is $k^{-1/2}$; the first bound is the sub-mean-value property, the second a gradient estimate in local frames. B. Shiffman *conjectured* uniformly bounded orthonormal bases in this case (arXiv:1404.1508, §1). Known are fractions $\beta$ of the dimension (Shiffman) and $1-\varepsilon$ (Marzo–Ortega-Cerdà, arXiv:1405.5417). I found no proof of the full conjecture.

If this is confirmed, Theorem 1 deserves its own paper, and the third item is more visible than N187. It also raises the stakes for the second audit and for the blind reconstruction of Theorem 1. This is why I gave a second proof of Lemma 4.2.

**R3.** Theorem 1 does not apply to spherical harmonics of one degree on $S^2$ (dimension $2n+1$, but $\asymp n^2$ net points, so $B\asymp n$). So it does not contradict the fact that this case is still open.

## 10. Files

`code_audit_A/`: `constants_check.py/.txt`, `flat_opt.py`, `flat_opt_R.txt`, `flat_opt_C.txt`, `expsum_check.py/.txt`, `successive.py/.txt`. All numerics are evidence only; no verdict depends on them.
