# Blind reconstruction B — `density-zero-spectrum` (problem N161), claims R1–R5

Role: blind reconstructor B (second pass), working from `blind_statements_B.md`.
Read: `targets/ROLES.md`, `blind_statements_B.md`, the paper `paper/density-zero-spectrum/main.tex` (definitions and the
elementary lemmas quoted below), `NOTE.md` §§1–3, and the published literature listed in §7.
Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, any audit file, any earlier blind reconstruction,
and no git history. All proofs below are my own. Every cited theorem is stated together with its hypotheses, and I check
that those hypotheses hold where it is used. The numerics in `code_blind_B/` are evidence only. I could not compare with
the constructors' written proofs because reading them is forbidden; that comparison is left to the coordinator.

**Level reached: Level 2 (all of R1–R5 reconstructed).**

| claim | status | remarks |
|---|---|---|
| R1 | **[proved]** | Uses $A_j\ge1$ (positive integers, as in the paper). Needs neither (S1) nor (S2). The covering is exact, not just up to measure zero. |
| R2 | **[proved]** | Self-contained and elementary: no theorem is cited. Gives a positive answer to Problem `prob:dioph`. |
| R3 (a) | **[proved]** | The covering misses the set $\{\xi:\ \|\xi/(W\theta)\|>0.43110\}$, which fills $13.78\%$ of every period. |
| R3 (b) | **[proved]** | For every integer $\theta\ge3$, $\Lambda\subset W\theta\mathbb Z$. |
| R3 (c) | **[proved]** | Needs no size condition on $k_1$; this slightly extends Cor. `fast`(b) of the paper. |
| R4, non-Pisot $\theta$ | **[proved]** | Cites Pisot's theorem (1938), whose hypotheses are $\theta>1$ real and $\lambda\ne0$ real with $\sum\|\lambda\theta^n\|^2<\infty$. Algebraicity of $\theta$ is **not** assumed, so the transcendental case is covered. A proof is given in Appendix A. |
| R4, random ratios | **[proved]** under a non-concentration hypothesis (ND) on the laws of the ratios | (ND) holds for every law with a bounded density on $[a,a+\kappa]$, for **any** $\kappa>0$ (e.g. uniform laws). Without some such hypothesis the claim is **false**: atoms at integers give a counterexample (Remark 4.6). |
| R5 | **[proved]** | Stronger than stated: $F_J\to F$ in $L^2$ *norm*, as well as almost everywhere. |

None of R1–R5 is false as I read them. Two readings matter. In R1, $\mathbb N=\{1,2,\dots\}$; with $A_j=0$ allowed the claim fails. In R4, "suitable $\kappa$" must include an assumption on the law of the ratios, not only on its range.

---

## 0. Conventions and elementary facts

* $\|x\|=\operatorname{dist}(x,\mathbb Z)$. For $x,y\in\mathbb R$ and $m\in\mathbb Z$: $\|x+y\|\le\|x\|+\|y\|$, $\|mx\|\le|m|\,\|x\|$, $\|x\|\le|x|$.
* $\mathbb T=\mathbb R/\mathbb Z$ and $\pi:\mathbb R\to\mathbb T$ is the quotient map. For $E\subset\mathbb R$, the set $E+\mathbb Z$ is dense in $\mathbb R$ iff $\pi(E)$ is dense in $\mathbb T$.
* A Riesz skeleton has $k_j>0$ and $A_j\in\{1,2,\dots\}$. We write $\Lambda_{\ge N}=\{\sum_{j\ge N}m_jk_j:\ m_j\in\mathbb Z,\ |m_j|\le A_j,\ m_j=0$ for all but finitely many $j\}$, so that $\Lambda=\Lambda_{\ge1}$; $r_J=\sum_{j<J}A_jk_j$; and $C_J=\prod_{j<J}(2A_j+1)$.
  (S1): $k_J>4(r_J+W)$ for all $J\ge1$. (S2): $C_J/k_J\to0$.
* **Closed subgroups of $\mathbb T$.** A closed subgroup $G\subsetneq\mathbb T$ equals $G_q=\{0,\frac1q,\dots,\frac{q-1}q\}+\mathbb Z$ for some $q\ge1$. (Its preimage in $\mathbb R$ is a closed subgroup that contains $\mathbb Z$ and is not $\mathbb R$, so it is $\delta\mathbb Z$ with $1\in\delta\mathbb Z$, i.e. $\delta=1/q$.) Moreover $G_q=\ker(t\mapsto qt)$.

---

## 1. R1 — the criterion **[proved]**

**Theorem 1.1.** Let $k_j>0$ and $A_j\in\{1,2,\dots\}$ for $j\ge1$, and assume

(H) there is no real $\beta\ne0$ with $\sum_j\|\beta k_j\|<\infty$.

Then for every real $\alpha\ne0$ and every $N\ge1$ the set $\alpha\Lambda_{\ge N}+\mathbb Z$ is dense in $\mathbb R$. Consequently $\Lambda_{\ge N}+[-W,W]+c\mathbb Z=\mathbb R$ for all $c>0$, $W>0$ and $N\ge1$; in particular $\Lambda+[-W,W]+c\mathbb Z=\mathbb R$.

*Proof.* Fix $\alpha\ne0$ and $N$. Put $x_j=\pi(\alpha k_j)\in\mathbb T$ for $j\ge N$, and let
$$E=\Bigl\{\sum_{j\in F}\sigma_jx_j:\ F\subset\{N,N+1,\dots\}\text{ finite},\ \sigma_j\in\{-1,1\}\Bigr\}\qquad(F=\emptyset\text{ gives }0).$$
Since $A_j\ge1$, every such signed sum over distinct indices is the image of an element of $\alpha\Lambda_{\ge N}$, so $E\subset\pi(\alpha\Lambda_{\ge N})$. It suffices to show $\overline E=\mathbb T$.

Let $G=\{y\in\mathbb T:\ \overline E+y=\overline E\}$. This is a subgroup of $\mathbb T$, and it is closed: if $y_n\in G$ and $y_n\to y$, then for $e\in\overline E$ we have $e\pm y_n\in\overline E$ and $e\pm y_n\to e\pm y$, so $\overline E\pm y\subset\overline E$, which gives $\overline E+y=\overline E$.

*Step 1: every limit point of $(x_j)_{j\ge N}$ lies in $G$.* Let $x_{j_i}\to y$ with $j_1<j_2<\cdots$. Take $e=\sum_{j\in F}\sigma_jx_j\in E$ with $F\subset[N,M]$, and $n\ge1$. For every $i$ with $j_i>M$, the element $e+x_{j_i}+x_{j_{i+1}}+\dots+x_{j_{i+n-1}}$ is a signed sum over distinct indices, so it lies in $E$. As $i\to\infty$ it tends to $e+ny$, so $e+ny\in\overline E$. With signs $-1$ we get $e-ny\in\overline E$ in the same way. Hence $E+\mathbb Zy\subset\overline E$, and by continuity of translation $\overline E+\mathbb Zy\subset\overline E$. In particular $\overline E+y\subset\overline E$ and $\overline E-y\subset\overline E$. The second inclusion gives $\overline E\subset\overline E+y$, so $\overline E+y=\overline E$ and $y\in G$.

*Step 2: reduction to a single modulus.* If $G=\mathbb T$, then $\overline E\supset0+G=\mathbb T$ and we are done. Otherwise $G=G_q$ for some $q\ge1$. Every limit point of $(x_j)$ lies in $G_q$ and $\mathbb T$ is compact, so $\operatorname{dist}(x_j,G_q)\to0$. (Otherwise some subsequence stays at distance at least $\delta>0$ from $G_q$, and a convergent sub-subsequence would have a limit outside $G_q$.) Writing $x_j=g_j+d_j$ with $g_j\in G_q$ and $|d_j|=\operatorname{dist}(x_j,G_q)$, we get $qx_j=qd_j$, so $z_j:=qx_j$ satisfies $\|z_j\|\le q|d_j|\to0$.

*Step 3: use of (H).* We have $\|z_j\|=\|q\alpha k_j\|$ and $\beta:=q\alpha\ne0$. By (H), $\sum_j\|z_j\|=\infty$. Removing the finitely many indices $j<N$ keeps the series divergent, so $\sum_{j\ge M}\|z_j\|=\infty$ for every $M\ge N$.

*Step 4: $qE$ is dense in $\mathbb T$.* For $j\ge N$ choose $\sigma_j\in\{\pm1\}$ such that $\sigma_jz_j$ has a representative in $[0,\frac12]$, namely $\|z_j\|$. Let $t\in\mathbb R$ and $\delta>0$. Choose $M\ge N$ with $\|z_j\|<\delta$ for all $j\ge M$, and put $s_n=\sum_{j=M}^n\|z_j\|$. Then $s_n\uparrow\infty$ by Step 3. Pick $K\in\mathbb Z$ with $t+K>s_M$, and let $n$ be the least index with $s_n\ge t+K$. Then $0\le s_n-(t+K)<s_n-s_{n-1}=\|z_n\|<\delta$. Since $\pi(s_n)=\sum_{j=M}^n\sigma_jz_j=q\sum_{j=M}^n\sigma_jx_j\in qE$, the point $\pi(t)$ is within $\delta$ of $qE$.

*Step 5: $\overline E=\mathbb T$.* The set $q\overline E$ is compact and contains the dense set $qE$, so $q\overline E=\mathbb T$. Given $t\in\mathbb T$, pick $e\in\overline E$ with $qe=qt$. Then $t-e\in\ker(q\,\cdot)=G_q=G$, so $t\in e+G\subset\overline E$.

*Consequence.* Let $c,W>0$ and apply the density result with $\alpha=1/c$. For $\xi\in\mathbb R$ there are $\lambda\in\Lambda_{\ge N}$ and $n\in\mathbb Z$ with $|\xi/c-\lambda/c-n|<W/c$, that is, $|\xi-\lambda-cn|<W$, so $\xi\in\lambda+[-W,W]+c\mathbb Z$. $\square$

**Remarks 1.2.** (i) The hypothesis $A_j\ge1$ is used, and it is needed. If $A_j=0$ were allowed for all $j$, then $\Lambda=\{0\}$, while (H) can still hold for $(k_j)$ (e.g. $k_j=(11/2)^j$ by Lemma 2.2), and $[-W,W]+c\mathbb Z\ne\mathbb R$ for $c>2W$.
(ii) No growth, separation or arithmetic hypothesis is used besides (H). Only signed sums $\sum\pm k_j$ over distinct indices are used, so the conclusion holds already for the sub-skeleton with all $A_j=1$.
(iii) (H) is a tail property, and the conclusion holds for every tail $\Lambda_{\ge N}$. This matches Remark `rem:fast`(1) of the paper: only the tail matters.

---

## 2. R2 — Problem `prob:dioph` has a positive answer **[proved]**

**Lemma 2.1 (ratio lemma for (S1), (S2)).** Let $W>0$ and $A\in\mathbb N$, put $A_j=A$, and suppose $k_1>4W$ and $k_{j+1}/k_j\ge a$ for all $j\ge1$, where $a>4A+1$. Then (S1) holds. If moreover $a>2A+1$ (which is automatic here), then (S2) holds. In particular, for every real $\theta>4A+1$ the geometric choice $k_j=W\theta^j$ satisfies (S1) and (S2).

*Proof.* From $k_{j+1}-k_j\ge(a-1)k_j$ we get, by summing over $j<J$, $\sum_{j<J}k_j\le(k_J-k_1)/(a-1)$. With $b=4A/(a-1)\in(0,1)$,
$$k_J-4r_J=k_J-4A\sum_{j<J}k_j\ \ge\ k_J-b(k_J-k_1)=(1-b)k_J+bk_1\ \ge\ (1-b)k_1+bk_1=k_1>4W,$$
using $k_J\ge k_1$. This is (S1) (for $J=1$ it reads $k_1>4W$). Next, $C_J/k_J=(2A+1)^{J-1}/k_J\le(2A+1)^{J-1}/(k_1a^{J-1})\to0$, because $a>2A+1$. For $k_j=W\theta^j$ take $a=\theta$ and note $k_1=W\theta>4W$. $\square$

(As a direct check for $k_j=W\theta^j$: $r_J=AW(\theta^J-\theta)/(\theta-1)$, and $k_J-4(r_J+W)=W[\theta^J(1-b)+b\theta-4]\ge W(\theta-4)>0$.)

**Lemma 2.2 (rational non-integer ratios).** Let $\theta=p/q>1$ with $\gcd(p,q)=1$ and $q\ge2$. Then for every real $\gamma\ne0$, $\|\gamma\theta^n\|\not\to0$ as $n\to\infty$. In particular $\sum_n\|\gamma\theta^n\|=\infty$.

*Proof.* Suppose $\|\gamma\theta^n\|\to0$. Let $a_n\in\mathbb Z$ be a nearest integer to $\gamma\theta^n$ and $\delta_n=\gamma\theta^n-a_n\to0$. Since $q\theta^{n+1}=p\theta^n$,
$$qa_{n+1}-pa_n=q(\gamma\theta^{n+1}-\delta_{n+1})-p(\gamma\theta^n-\delta_n)=p\delta_n-q\delta_{n+1}\to0 .$$
The left side is an integer, so $qa_{n+1}=pa_n$ for all $n\ge n_0$. Iterating gives $q^ma_{n_0+m}=p^ma_{n_0}$. Since $\gcd(p^m,q^m)=1$, $q^m$ divides $a_{n_0}$ for every $m\ge0$, and $q\ge2$ forces $a_{n_0}=0$. Then $a_n=0$ for all $n\ge n_0$, so $|\gamma|\theta^n=|\delta_n|\to0$, which contradicts $\gamma\ne0$ and $\theta>1$. $\square$

**Theorem 2.3 (R2).** Let $W>0$, $A\in\mathbb N$, and $\theta=p/q>4A+1$ rational in lowest terms with $q\ge2$ (e.g. $A=1$, $\theta=11/2$). Put $k_j=W\theta^j$ and $A_j=A$. Then $\Lambda$ satisfies (S1) and (S2), and $\Lambda+[-W,W]+c\mathbb Z=\mathbb R$ for every $c>0$.

*Proof.* (S1) and (S2) follow from Lemma 2.1. For (H): if $\beta\ne0$ and $\sum_j\|\beta W\theta^j\|<\infty$, then $\|\gamma\theta^j\|\to0$ with $\gamma=\beta W\ne0$, contradicting Lemma 2.2. Theorem 1.1 then gives the covering, for every $c>0$ and indeed for every $W'>0$ in place of $W$. $\square$

**Remark 2.4 (bearing on the paper).** Theorem 2.3 answers Problem `prob:dioph` positively: a Riesz skeleton with (S1) and (S2) such that $\Lambda+[-W,W]+c\mathbb Z$ is all of $\mathbb R$ for every $c>0$, not merely of full measure. The current text of `main.tex` says that no such Riesz skeleton is known (abstract, §1.4 "Scope", the paragraph after Cor. `cor:B1`, and §8 "Open problems"). If R2 is accepted, those sentences need updating. With the paper's Remark `rem:fast`(2), which I did not re-verify and which says that (3.4) fails for every Riesz skeleton with (S1), such skeletons are exactly the ones for which Theorem `thm:B` adds information to the known exclusions. They are also admissible skeletons for Problem `prob:M1`.

---

## 3. R3 — sharpness **[proved]**

**Proposition 3.1 (R3(a)).** Let $\theta=(5+\sqrt{29})/2\approx5.19258$, $A_j=1$, $k_j=W\theta^j$. Then $\theta$ is a Pisot number and (S1), (S2) hold. However, for $c=W\theta$ the set $\Lambda+[-W,W]+c\mathbb Z$ is contained in $\{\xi:\ \|\xi/(W\theta)\|\le0.43110\}$, so it misses a set of positive measure: at least $13.78\%$ of every period.

*Proof.* $\theta$ and $\theta'=(5-\sqrt{29})/2$ are the roots of $x^2-5x-1$, which is irreducible because $29$ is not a square. Also $\theta\theta'=-1$, so $\mu:=|\theta'|=1/\theta\approx0.192582<1$, and $\theta$ is a Pisot number. Since $\theta>5=4A+1$, Lemma 2.1 gives (S1) and (S2).

Put $L_m=\theta^m+\theta'^m$. Then $L_0=2$, $L_1=5$ and $L_{m+1}=5L_m+L_{m-1}$, so $L_m\in\mathbb Z$ and $\theta^m\equiv-\theta'^m\pmod1$ for $m\ge0$. Let $\xi=\lambda+w+nW\theta$ with $\lambda=\sum_{j\ge1}\varepsilon_jW\theta^j$ ($\varepsilon_j\in\{-1,0,1\}$, finitely many non-zero), $|w|\le W$ and $n\in\mathbb Z$. Then
$$\frac{\xi}{W\theta}=\varepsilon_1+\sum_{j\ge2}\varepsilon_j\theta^{j-1}+\frac{w}{W\theta}+n\ \equiv\ -\sum_{m\ge1}\varepsilon_{m+1}\theta'^m+\frac{w}{W\theta}\pmod 1,$$
hence
$$\Bigl\|\frac{\xi}{W\theta}\Bigr\|\le\sum_{m\ge1}\mu^m+\mu=\frac{\mu}{1-\mu}+\mu=\frac{\mu(2-\mu)}{1-\mu}=0.431098\ldots<\tfrac12 .$$
So the $W\theta$-periodic set $\{\xi:\|\xi/(W\theta)\|>0.4311\}$ has positive measure and does not meet $\Lambda+[-W,W]+W\theta\mathbb Z$. Its share of each period is $1-2\cdot0.431098=0.13780$. (Exact check in `code_blind_B/r3a_exact.py`. Numerically, the truncations $\Lambda_{\le12}$ leave uncovered exactly this fraction, $1.38\cdot10^{-1}$; see §6.) $\square$

**Proposition 3.2 (R3(b)).** Let $\theta\ge3$ be an integer (in particular any integer $\theta>4A+1$), $k_j=W\theta^j$, and let $(A_j)$ be arbitrary. Then $\Lambda\subset W\theta\mathbb Z$. Hence $\Lambda+[-W,W]+W\theta\mathbb Z=W\theta\mathbb Z+[-W,W]$, whose complement $(W,(\theta-1)W)+W\theta\mathbb Z$ has positive measure. Also (H) fails, with $\beta=1/(W\theta)$: then $\beta k_j=\theta^{j-1}\in\mathbb Z$.

*Proof.* Each $k_j=W\theta\cdot\theta^{j-1}$ lies in $W\theta\mathbb Z$, and therefore so does every integer combination. The rest is immediate. (By Cor. `cor:A3`(a) of the paper, the periodization argument, no nonzero function vanishing off a set of finite measure has its spectrum in such a $\Lambda+[-W,W]$.) $\square$

**Proposition 3.3 (R3(c)).** Let $\Lambda$ be a Riesz skeleton ($k_j>0$, $A_j\ge1$) with $\sum_jA_jk_j/k_{j+1}<\infty$, and let $W>0$. Then there is $P>0$ with
$$\Lambda+[-W,W]+P^{-1}\mathbb Z\ \subset\ \{\xi:\ \|P\xi\|\le\tfrac14\},$$
so for $c=1/P$ the set $\Lambda+[-W,W]+c\mathbb Z$ misses a $c$-periodic set of positive measure, half of every period. Hence no such skeleton answers Problem `prob:dioph`.

*Proof.* Put $t_j=A_jk_j/k_{j+1}$, so that $\sum_jt_j<\infty$ and $k_{j+1}\ge k_j/t_j$.

(i) *$(r_J+W)/k_J\to0$.* Choose $M_1$ with $t_j\le\frac12$ for $j\ge M_1$. Then $k_{j+1}\ge2k_j$ for $j\ge M_1$, so $(k_j)_{j\ge M_1}$ increases to $\infty$. For $J>M_1$,
$$\frac{r_J}{k_J}=\frac{r_{M_1}}{k_J}+\sum_{j=M_1}^{J-1}t_j\frac{k_{j+1}}{k_J}.$$
The first term tends to $0$. In the sum, each term is at most $t_j$ (since $k_{j+1}\le k_J$) and tends to $0$ as $J\to\infty$ for fixed $j$. By dominated convergence for series, the sum tends to $0$. Also $W/k_J\to0$.

(ii) *Choice of $j_0$.* Choose $j_0\ge M_1$ with $\sum_{j\ge j_0}t_j<\frac18$ and $k_{j_0}\ge16(r_{j_0}+W)$. For $j\ge j_0$ put $\eta_j=k_j/k_{j+1}$. Then $0<\eta_j\le t_j/A_j\le t_j<\frac18$, and $\sum_{j\ge j_0}A_j\eta_j=\sum_{j\ge j_0}t_j<\frac18$.

(iii) *Nested intervals.* For $k>0$ and $\eta\in(0,\frac12)$, $V(k,\eta)=\{P:\|Pk\|\le\eta\}=\bigcup_n[(n-\eta)/k,(n+\eta)/k]$. A closed interval $[x,x+\ell]$ with $\ell\ge(1+2\eta)/k$ contains one of these components: take $n$ to be the least integer $\ge xk+\eta$; then $(n-\eta)/k\ge x$ and $(n+\eta)/k<x+(1+2\eta)/k$. Start with $I_{j_0}=[(1-\eta_{j_0})/k_{j_0},(1+\eta_{j_0})/k_{j_0}]\subset(0,2/k_{j_0}]$. A component $I_j$ of $V(k_j,\eta_j)$ has length $2\eta_j/k_j=2/k_{j+1}\ge(1+2\eta_{j+1})/k_{j+1}$, so it contains a component $I_{j+1}$ of $V(k_{j+1},\eta_{j+1})$. Pick $P\in\bigcap_{j\ge j_0}I_j$, a decreasing intersection of nonempty compact intervals. Then $0<P\le2/k_{j_0}$ and $\|Pk_j\|\le\eta_j$ for all $j\ge j_0$.

(iv) *Gap.* Let $\lambda=\sum_jm_jk_j\in\Lambda$ and $|w|\le W$. Then
$$\|P(\lambda+w)\|\le P\Bigl(\sum_{j<j_0}A_jk_j+W\Bigr)+\sum_{j\ge j_0}A_j\|Pk_j\|\le\frac{2(r_{j_0}+W)}{k_{j_0}}+\sum_{j\ge j_0}t_j\le\frac18+\frac18=\frac14,$$
and $\|P(\xi+n/P)\|=\|P\xi\|$ for $n\in\mathbb Z$. $\square$

*Comments.* Cor. `fast`(b) of the paper is the special case $k_1\ge9W$, $k_{j+1}\ge9j^2A_jk_j$. Proposition 3.3 needs no condition on the first terms. By R3(c), any positive answer to `prob:dioph` must have $\sum A_jk_j/k_{j+1}=\infty$; this holds in R2, where the sum is $\sum A/\theta=\infty$. An exact rational-arithmetic run of steps (ii)–(iv) for $k_j=\frac7{10}3^{j(j-1)/2}$ (so $k_1<9W$) is in `code_blind_B/r3c_nested.py`: $j_0=4$, $P\approx1/510.3$, $\max\|P\lambda\|+PW\approx0.045\le\frac14$.

---

## 4. R4 — non-Pisot ratios and random ratios **[proved]** (random part under (ND))

### 4.1 The cited theorem

A **Pisot number** is a real algebraic integer $\theta>1$ whose other Galois conjugates all have modulus $<1$. Integers $\ge2$ are Pisot numbers; rational non-integers are not, since they are not algebraic integers.

**Theorem P (Pisot 1938; see Salem 1963, Ch. I).** Let $\theta>1$ and $\lambda\ne0$ be real numbers with $\sum_{n\ge0}\|\lambda\theta^n\|^2<\infty$. Then $\theta$ is a Pisot number and $\lambda\in\mathbb Q(\theta)$.

*Hypotheses:* only $\theta>1$ real, $\lambda\ne0$ real, and square-summability. Algebraicity of $\theta$ is **not** assumed. (Salem states the hypothesis as $\sum\sin^2(\pi\lambda\theta^n)<\infty$, which is equivalent because $2\|x\|\le|\sin\pi x|\le\pi\|x\|$.) Hardy's theorem (1919) assumes $\theta$ algebraic and needs only $\|\lambda\theta^n\|\to0$. We do not use it. Whether $\|\lambda\theta^n\|\to0$ alone forces $\theta$ to be Pisot when $\theta$ is transcendental is a long-standing open problem. The summability in (H) is exactly what lets us use Theorem P instead. For completeness, Appendix A gives a proof of Theorem P, with Kronecker's and Fatou's classical lemmas cited.

### 4.2 Non-Pisot ratios

**Theorem 4.1.** Let $W>0$, $A\in\mathbb N$, and let $\theta>4A+1$ be any real number that is not a Pisot number (algebraic or transcendental). With $k_j=W\theta^j$ and $A_j=A$, the skeleton satisfies (S1) and (S2), and $\Lambda+[-W,W]+c\mathbb Z=\mathbb R$ for every $c>0$.

*Proof.* (S1) and (S2) follow from Lemma 2.1. Suppose (H) fails: $\sum_j\|\beta W\theta^j\|<\infty$ for some $\beta\ne0$. Put $\lambda=\beta W\ne0$. Since $\|x\|\le\frac12$, we have $\|x\|^2\le\frac12\|x\|$, so $\sum_{n\ge0}\|\lambda\theta^n\|^2\le\frac14+\frac12\sum_{n\ge1}\|\lambda\theta^n\|<\infty$. The hypotheses of Theorem P hold ($\theta>1$ real, $\lambda\ne0$ real, square-summable), so $\theta$ is a Pisot number, which contradicts the assumption. Hence (H) holds, and Theorem 1.1 gives the covering. $\square$

R2 is the special case of rational non-integer $\theta$, with an elementary proof. R3(a) and R3(b) show that the non-Pisot hypothesis cannot simply be dropped. Every Pisot $\theta$ violates (H) (take $\beta=1/W$: $\|\theta^n\|\le\sum_i|\theta_i|^n$ over the other conjugates $\theta_i$, which is summable). Whether every Pisot $\theta>4A+1$ actually leaves a gap is not claimed, and I did not examine it.

### 4.3 Random ratios

**Theorem 4.2.** Let $W>0$, $A\in\mathbb N$, $a>4A+1$, $\kappa>0$, and fix $k_1>4W$. Let $\rho_1,\rho_2,\dots$ be independent random variables with values in $[a,a+\kappa]$, and assume:

(ND) there are $c_*\in(0,\frac12)$ and $p_*\in(0,1]$ such that $\mathbb P(\|\rho_jm\|<c_*)\le1-p_*$ for all $j\ge1$ and all $m\in\mathbb Z\setminus\{0\}$.

Put $k_{j+1}=\rho_jk_j$ and $A_j=A$. Then (S1) and (S2) hold for every realization, and almost surely (H) holds. Hence, almost surely, $\Lambda+[-W,W]+c\mathbb Z=\mathbb R$ for every $c>0$; so the conclusion of R2 holds almost surely.

**Lemma 4.3 ((ND) for bounded densities).** If each $\rho_j$ has a density bounded by $D$ on $[a,a+\kappa]$, then (ND) holds with $c_*=1/(4D(\kappa+2))$ and $p_*=\frac12$. In particular this applies to the uniform law on $[a,a+\kappa]$, with $D=1/\kappa$, for **every** $\kappa>0$.

*Proof.* Let $m\ne0$ and $0<c\le\frac12$. The set $\{\rho\in[a,a+\kappa]:\|\rho m\|<c\}$ is the union over $n\in\mathbb Z$ of the sets $\{\rho:|\rho m-n|<c\}$, each an interval of length at most $2c/|m|$. Only integers $n$ within distance $c$ of the interval $\{\rho m:\rho\in[a,a+\kappa]\}$, which has length $\kappa|m|$, contribute, and there are at most $\kappa|m|+2$ of them. Hence the probability is at most $D(\kappa|m|+2)\cdot2c/|m|\le2cD(\kappa+2)$. With $c=c_*$ this is $\frac12$. Also $c_*<\frac14$, since $D\ge1/\kappa$. $\square$

*Proof of Theorem 4.2.* (S1) and (S2): every ratio is $\ge a>4A+1>2A+1$ and $k_1>4W$, so Lemma 2.1 applies to every realization.

*(H) almost surely.* Let $R(x)=\lfloor x+\frac12\rfloor$. For $j_1\ge1$ and $n\in\mathbb Z\setminus\{0\}$ define recursively $m_{j_1}=n$ and $m_{j+1}=R(\rho_jm_j)$ for $j\ge j_1$. Since $|\rho_jm_j|\ge a|m_j|$ and $a>5$, all $m_j$ are non-zero integers. Each $m_j$ is a Borel function of $(\rho_{j_1},\dots,\rho_{j-1})$, and so is $\mathcal F_{j-1}$-measurable, where $\mathcal F_{j-1}=\sigma(\rho_{j_1},\dots,\rho_{j-1})$. Let
$$\mathcal E(j_1,n)=\Bigl\{\sum_{j\ge j_1}\|\rho_jm_j\|<\infty\Bigr\}.$$
*Claim: $\mathbb P(\mathcal E(j_1,n))=0$.* Let $B_j=\{\|\rho_jm_j\|\ge c_*\}$. Since $\rho_j$ is independent of $\mathcal F_{j-1}$ and $m_j$ is a non-zero $\mathcal F_{j-1}$-measurable integer, (ND) gives $\mathbb P(B_j^c\mid\mathcal F_{j-1})=g_j(m_j)\le1-p_*$, where $g_j(m)=\mathbb P(\|\rho_jm\|<c_*)$. By induction on $L$, $\mathbb P(B_M^c\cap\dots\cap B_{M+L}^c)\le(1-p_*)^{L+1}$. Hence $\mathbb P(\bigcap_{j\ge M}B_j^c)=0$ for every $M$, so a.s. $B_j$ occurs for infinitely many $j$, and then $\sum_j\|\rho_jm_j\|=\infty$. This proves the claim. (If $p_*=1$ the bound is $0$ for $L\ge0$; the argument is the same.)

*The failure of (H) lies in $\bigcup_{j_1,n}\mathcal E(j_1,n)$.* Suppose that for some realization there is $\beta\ne0$ with $\sum_j\|\beta k_j\|<\infty$. Let $n_j=R(\beta k_j)$ and $\delta_j=\beta k_j-n_j$; then $\sum|\delta_j|<\infty$ (ties $|\delta_j|=\frac12$ occur only finitely often). From $k_{j+1}=\rho_jk_j$,
$$n_{j+1}-\rho_jn_j=\rho_j\delta_j-\delta_{j+1},\qquad|n_{j+1}-\rho_jn_j|\le(a+\kappa)|\delta_j|+|\delta_{j+1}|\to0 .$$
Since $|\beta k_j|\to\infty$, we can choose $j_1$ with $n_{j_1}\ne0$ and $(a+\kappa)|\delta_j|+|\delta_{j+1}|<\frac12$ for all $j\ge j_1$. Then for $j\ge j_1$, $n_{j+1}$ is the unique integer within distance $<\frac12$ of $\rho_jn_j$, so $n_{j+1}=R(\rho_jn_j)$, and $\|\rho_jn_j\|=|n_{j+1}-\rho_jn_j|$. By induction $n_j=m_j$ for $j\ge j_1$ in the recursion started at $(j_1,n_{j_1})$, and
$$\sum_{j\ge j_1}\|\rho_jm_j\|\le(a+\kappa+1)\sum_j|\delta_j|<\infty,$$
that is, the realization lies in $\mathcal E(j_1,n_{j_1})$. The union over the countable index set $\mathbb N\times(\mathbb Z\setminus\{0\})$ is a null event. So outside a null event (H) holds, and Theorem 1.1 gives the covering for all $c>0$ and $W>0$ simultaneously. $\square$

**Remark 4.4 (independence of the first term).** The argument is unchanged if $k_1$ is itself random and independent of the ratios, provided $k_1>4W$ always.

**Remark 4.5 (on "suitable $\kappa$").** In this proof any $\kappa>0$ works once the laws have bounded densities. What is needed is the non-concentration property (ND), which concerns the law of the ratios rather than the size of $\kappa$. Also, the proof does not need Kolmogorov's three-series theorem or martingale convergence; the elementary conditional product bound suffices.

**Remark 4.6 (the hypothesis on the law cannot be dropped).** Take $A=1$, $a=6>5$, $\kappa=1$, let $\rho_j$ be independent and uniform on the two-point set $\{6,7\}$, and put $k_1=6W$. Every $k_j$ lies in $6W\mathbb Z$, so $\Lambda\subset6W\mathbb Z$, and $\Lambda+[-W,W]+6W\mathbb Z$ misses $(W,5W)+6W\mathbb Z$ (as in Prop. 3.2). This happens for every realization. Numerically, the uncovered fraction is $2/3$; see §6. So R4's random part is true for absolutely continuous laws with bounded densities, or more generally under (ND), and false for some laws supported in $[a,a+\kappa]$.

---

## 5. R5 — product-type candidates **[proved]**

Setting: $W_j>0$ for $j\ge0$, with $W'=\sum_{j\ge0}W_j<\infty$. The frequencies $k_j>0$ satisfy (S1) with $A_j=1$ and smear $W'$, i.e. $k_J>4(r_J+W')$ for all $J\ge1$, with $r_J=\sum_{j<J}k_j$. Also $f_0\in\mathrm{PW}_{W_0}\setminus\{0\}$, real-valued $a_j\in\mathrm{PW}_{W_j}$, $\varphi_j\in\mathbb R$, $\vartheta_j(t)=2\pi k_jt+\varphi_j$, $u_j=a_j\cos\vartheta_j$, and
$$F_J=f_0\prod_{j=1}^J(1+u_j),\qquad D_J=F_J-F_{J-1}=F_{J-1}u_J\quad(F_0=f_0).$$
Basic facts (Lemma `lem:PW` of the paper; standard): functions in $\mathrm{PW}_V$ are restrictions of entire functions, bounded on $\mathbb R$ by $(2V)^{1/2}\|\cdot\|_2$, and a nonzero one has only isolated real zeros.

**Lemma 5.1 (spectra of products).** (a) If $g\in L^2$ has $\operatorname{spec}g\subset[-B,B]$ and $h\in\mathrm{PW}_C$, then $gh\in L^2$ and $\operatorname{spec}(gh)\subset[-B-C,B+C]$. (b) The same holds with $g\in L^1$ in place of $L^2$, with $gh\in L^1$ and $\widehat{gh}$ continuous.

*Proof.* We have $h(t)=\int\hat h(\eta)e^{2\pi i\eta t}d\eta$ with $\hat h\in L^1\cap L^2$ supported in $[-C,C]$, and $h$ is bounded. (b) By Fubini, $\widehat{gh}(\xi)=\int\hat h(\eta)\hat g(\xi-\eta)d\eta$, which vanishes for $|\xi|>B+C$. (a) For $g\in L^1\cap L^2$ the same formula holds. Both sides are continuous in $g$ for the $L^2$ norm: $\|gh\|_2\le\|h\|_\infty\|g\|_2$ and $\|\hat h*\hat g\|_2\le\|\hat h\|_1\|\hat g\|_2$. Extend by density. $\square$

**Lemma 5.2 (blocks, orthogonality, norm identity).** Put $U_0=W'$ and $U_j=r_{j+1}+W'=k_j+r_j+W'$ for $j\ge1$.
(a) $\operatorname{spec}f_0\subset[-U_0,U_0]$, and for $j\ge1$
$$\operatorname{spec}F_{j-1}\subset[-(r_j+W'),\,r_j+W'],\qquad \operatorname{spec}D_j\subset\{\xi:\ 2U_{j-1}\le|\xi|\le U_j\}.$$
Consequently $f_0,D_1,D_2,\dots$ are pairwise orthogonal and $\|F_J\|_2^2=\|f_0\|_2^2+\sum_{j\le J}\|D_j\|_2^2$.
(b) $\|F_J\|_2^2=\int|f_0|^2\prod_{j\le J}(1+a_j^2/2)\,dt$.
(c) If $\sup_J\|F_J\|_2<\infty$, then $\sum_j\int|f_0|^2a_j^2\le2\sup_J\|F_J\|_2^2<\infty$, and $\sum_ja_j(t)^2<\infty$ for a.e. $t$.

*Proof.* (a) Expand $F_{j-1}=\sum_{S\subset\{1,\dots,j-1\}}\bigl(f_0\prod_{i\in S}a_i\bigr)\prod_{i\in S}\cos\vartheta_i$. By Lemma 5.1(a), $f_0\prod_{i\in S}a_i\in L^2$ with spectrum in $[-W',W']$. Writing $\prod_{i\in S}\cos\vartheta_i$ as $2^{-|S|}\sum_{\sigma\in\{\pm1\}^S}e^{i\sum\sigma_i\varphi_i}e^{2\pi i(\sum\sigma_ik_i)t}$ shifts that spectrum by $\sum_{i\in S}\sigma_ik_i\in[-r_j,r_j]$. The same expansion for $D_j=F_{j-1}a_j\cos\vartheta_j$, with the factor $a_j$ absorbed (total width $W_0+\sum_{i\le j}W_i\le W'$), gives $\operatorname{spec}D_j\subset\pm k_j+[-(r_j+W'),r_j+W']$. The lower edge satisfies $k_j-r_j-W'>3(r_j+W')\ge2(r_j+W')=2U_{j-1}$ (for $j=1$: $2U_0=2W'$), and the upper edge is $k_j+r_j+W'=U_j$. Since $U_j<2U_j$, the sets $[-U_0,U_0]$ and $\{2U_{j-1}\le|\xi|\le U_j\}$, $j\ge1$, are pairwise disjoint. Plancherel gives the orthogonality and the Pythagorean identity.
(b) Since $u_j$ is real, $|F_J|^2=|f_0|^2\prod_{j\le J}(1+u_j)^2$, and $(1+u_j)^2=(1+\frac{a_j^2}2)+2a_j\cos\vartheta_j+\frac{a_j^2}2\cos2\vartheta_j$. Expanding the product, every term other than $|f_0|^2\prod_j(1+a_j^2/2)$ is a finite sum of terms $g\,e^{i\phi}e^{2\pi i\nu t}$. Here $g\in L^1$ with $\operatorname{spec}g\subset[-2W',2W']$. To see this, expand also the factors $1+a_i^2/2$ ($i\notin S$). Then $g$ becomes a finite sum of products of $|f_0|^2$ with bounded PW factors, using at most one of $a_i$ or $a_i^2$ for each $i$. By Lemma 5.1(a), $|f_0|^2=f_0\overline{f_0}\in L^1\cap L^2$ has spectrum in $[-2W_0,2W_0]$, and $a_i^2\in\mathrm{PW}_{2W_i}$. Lemma 5.1(b) then gives total width at most $2W_0+2\sum_iW_i\le2W'$. Finally, $\nu=\sum_{j\in S}\sigma_jc_jk_j$ with $\emptyset\ne S$, $c_j\in\{1,2\}$, $\sigma_j=\pm1$. If $j_0=\max S$, then $|\nu|\ge k_{j_0}-2r_{j_0}>4(r_{j_0}+W')-2r_{j_0}\ge4W'>2W'$, so $\int ge^{2\pi i\nu t}dt=\hat g(-\nu)=0$.
(c) $\prod_j(1+x_j)\ge1+\sum_jx_j$ for $x_j\ge0$, so (b) gives $\int|f_0|^2(1+\frac12\sum_{j\le J}a_j^2)\le\|F_J\|_2^2$. Let $J\to\infty$ (monotone convergence). Then $\sum_j|f_0(t)|^2a_j(t)^2<\infty$ a.e., and $f_0(t)\ne0$ off a countable set. $\square$

**Lemma 5.3 (a.e. convergence of block-lacunary $L^2$ series).** Let $0<U_0<U_1<\dots\to\infty$, and let $g_0,g_1,\dots\in L^2(\mathbb R)$ with $\sum_j\|g_j\|_2^2<\infty$, $\operatorname{spec}g_0\subset[-U_0,U_0]$, and $\operatorname{spec}g_j\subset\{2U_{j-1}\le|\xi|\le U_j\}$ for $j\ge1$. Then $G=\sum_jg_j$ converges in $L^2$, and the continuous functions $G_J=\sum_{j\le J}g_j$ converge to $G$ almost everywhere.

*Proof.* The $g_j$ are pairwise orthogonal (disjoint spectral sets), so the series converges in $L^2$. Fix a Schwartz function $\psi$ with $\hat\psi\in C_c^\infty$, $\hat\psi=1$ on $[-1,1]$ and $\operatorname{supp}\hat\psi\subset[-2,2]$; then $\int\psi=1$. Put $\psi_N(x)=N\psi(Nx)$, so that $\widehat{\psi_N}=\hat\psi(\cdot/N)$. Now $\widehat{\psi_{U_J}}=1$ on $[-U_J,U_J]\supset\operatorname{spec}g_j$ for $j\le J$, and $\widehat{\psi_{U_J}}=0$ on $\{|\xi|\ge2U_J\}\supset\operatorname{spec}g_j$ for $j>J$. Hence $\widehat G\,\widehat{\psi_{U_J}}=\widehat{G_J}$, and $G_J=G*\psi_{U_J}$ a.e. Both sides are continuous, so they agree everywhere. $\psi$ has the radially decreasing integrable majorant $C(1+|x|)^{-2}$, and $\int\psi=1$. By the approximate-identity theorem (Stein 1970, Ch. III, §2, Theorem 2: for $f\in L^p$, $1\le p\le\infty$, and $\phi$ with such a majorant and $\int\phi=1$, $f*\phi_\varepsilon\to f$ at every Lebesgue point of $f$ as $\varepsilon\to0$), applied with $p=2$ and $\varepsilon=1/U_J\to0$, $G_J(t)\to G(t)$ at every Lebesgue point of $G$, hence a.e. $\square$

**Theorem 5.4 (R5).** In the setting above, assume $\sup_J\|F_J\|_2<\infty$. Then:
(i) $F_J\to F$ in $L^2$ norm, hence weakly in $L^2$;
(ii) $F_J(t)\to F(t)$ for a.e. $t$;
(iii) $F(t)=f_0(t)\prod_{j\ge1}(1+u_j(t))\ne0$ for a.e. $t$, the product converging to a finite non-zero limit.
Hence the limit $F$, which is also the weak limit of every subsequence, vanishes on no set of positive measure. In particular no such limit is an example for Question `q:NO`, since an example vanishes off a set of finite measure.

*Proof.* (i) By Lemma 5.2(a), $\sum_j\|D_j\|_2^2=\sup_J\|F_J\|_2^2-\|f_0\|_2^2<\infty$, so $(F_J)$ is Cauchy in $L^2$.
(ii) Apply Lemma 5.3 with $g_0=f_0$, $g_j=D_j$, and $U_j$ as in Lemma 5.2. The blocks are as required by Lemma 5.2(a), and $U_j\uparrow\infty$.
(iii) Let $v_j=f_0u_j=(f_0a_j)\cos\vartheta_j$. By Lemma 5.1(a), $f_0a_j\in L^2$ with spectrum in $[-W',W']$, so $\operatorname{spec}v_j\subset\pm k_j+[-W',W']$, and $\|v_j\|_2\le\|f_0a_j\|_2$. Put $U'_0=W'$ and $U'_j=k_j+W'$. Then $k_j-W'\ge2U'_{j-1}$: for $j=1$ this is $k_1>4W'$; for $j\ge2$, $k_j>4(r_j+W')\ge4k_{j-1}+4W'\ge2k_{j-1}+3W'$. By Lemma 5.2(c), $\sum_j\|v_j\|_2^2<\infty$. Lemma 5.3 (with $g_0=0$) shows that $V_J=\sum_{j\le J}v_j=f_0\sum_{j\le J}u_j$ converges a.e. Now take $t$ outside the following null sets: the countable zero set of $f_0$; the null set where $\sum_ja_j(t)^2=\infty$ (Lemma 5.2(c)); the null set where $(V_J(t))$ diverges; and the countable set $\bigcup_j\{1+u_j=0\}$, where each $1+u_j=1+a_j\cos\vartheta_j$ is entire and not identically zero (it equals $1$ where $\cos\vartheta_j=0$). For such $t$: $\sum_ju_j(t)$ converges, $\sum_ju_j(t)^2\le\sum_ja_j(t)^2<\infty$, and no factor vanishes. Choose $j_*$ with $|u_j(t)|\le\frac12$ for $j\ge j_*$. Using $|\log(1+x)-x|\le x^2$ for $|x|\le\frac12$, the series $\sum_{j\ge j_*}\log(1+u_j(t))$ converges, so $\prod_{j\ge1}(1+u_j(t))$ converges to a finite non-zero number. Thus $F_J(t)\to\tilde F(t):=f_0(t)\prod_{j\ge1}(1+u_j(t))\ne0$ for a.e. $t$. A subsequence of $(F_J)$ converges a.e. to the $L^2$ limit $F$, so $F=\tilde F$ a.e. This also re-proves (ii). $\square$

*Comments.* (1) The statement claims weak convergence; we get norm convergence, because (S1) makes the increments $D_j$ spectrally disjoint. (2) Without $\sup_J\|F_J\|_2<\infty$ nothing is claimed. (3) Lemma 5.2(b) is the paper's Proposition `prop:norm`, re-proved here with phases $\varphi_j$; the phases do not affect the frequencies $\pm k_j$. (4) Real-valuedness of $a_j$ is used in $|1+u_j|^2=(1+u_j)^2$ and in the logarithm argument.

---

## 6. Numerical evidence (`code_blind_B/`, evidence only)

All runs used `nice -n 10`, at most 2 threads, and took under 1 s each. Output files are `*_out.txt`.

* `coverage.py`: builds $\Lambda_{\le J}=\{\sum_{j\le J}m_jk_j:|m_j|\le A\}$ (up to $3^{12}$ points), reduces it mod $c$, and reports the largest circular gap and the uncovered fraction of a period for the cover by $[-W,W]$; here $W=1$. The truncated set covers iff the largest gap is $\le2W=2$.
  - R2, $\theta=11/2$, $A=1$: for $c\in\{5.5,\,1,\,7,\,10\pi,\,30.25,\,100e,\,166.375,\,1000,\,1000\sqrt2\}$ the uncovered fraction is $0$ at $J=12$. The largest gaps shrink with $J$; for example, at $c=5.5$ they are $0.043\to0.011\to0.0027$ for $J=8,10,12$. The same holds for $\theta=19/2$ with $A=2$.
  - R3(a), Pisot $\theta=(5+\sqrt{29})/2$: at $c=W\theta$ the uncovered fraction is $0.138$ at $J=8,10,12$, which matches the proved bound $0.13780$. Gaps also persist at $c=W\theta^2$ and $W\theta^3$ (uncovered fractions $0.170$ and $0.201$). At $c=7$ and $c=1000$ there is no gap.
  - R3(b), $\theta=6$: uncovered fraction $2/3$ at $c=6$ and $5/6$ at $c=36$.
  - R4: $\theta=\sqrt{30}$ (non-Pisot algebraic; note $\theta^2=30$), $\theta=e+3$ (transcendental), and random ratios uniform on $[5.5,6.5]$ all reach uncovered fraction $0$ by $J=12$ for the tested $c$. For $\sqrt{30}$ at $c=1000$ the fraction drops slowly, $0.40\to0.029\to0$, because $k_{2j}=30^j\in1000\mathbb Z$ for $j\ge3$. Atomic ratios in $\{6,7\}$ with $k_1=6$ give uncovered fraction $2/3$ at $c=6$ (Remark 4.6).
* `r3a_exact.py` (sympy): $L_m=\theta^m+\theta'^m\in\mathbb Z$ for $m\le24$, and $\mu(2-\mu)/(1-\mu)=0.4310988843<\frac12$.
* `r3c_nested.py` (exact rational arithmetic): Proposition 3.3 for $k_j=\frac7{10}3^{j(j-1)/2}$ gives $j_0=4$, $P\approx0.0019596$, $\|Pk_j\|\le k_j/k_{j+1}$ for $4\le j\le8$, and $\max_{\Lambda_{\le8}}\|P\lambda\|+PW=0.0446\le\frac14$.
* `r5_check.py`: with $f_0=\mathrm{sinc}^2(t/2)$, $a_j=b_j\,\mathrm{sinc}(W_j(t-s_j))$, $W_j=2^{-j-1}$, $W'=1$, $k=(4.5,22.5,112.5)$ satisfying (S1) and arbitrary phases: $\|F_J\|_2^2$ equals $\int|f_0|^2\prod(1+a_j^2/2)$ for $J=1,2,3$ to within $10^{-15}$, and the Gram matrix of $f_0,D_1,D_2,D_3$ is diagonal to within $10^{-16}$. Partial products at random points are printed for 12 levels. They settle slowly, as expected for $b_j\to0$ slowly; this is illustration only.

These numerics are consistent with every proved statement and show nothing beyond that. Exact covering of $\mathbb R$ cannot be seen in finite truncations.

---

## 7. Literature used, with hypotheses

* **C. Pisot**, *La répartition modulo 1 et les nombres algébriques*, Ann. Sc. Norm. Sup. Pisa (2) 7 (1938), 205–248; and **R. Salem**, *Algebraic Numbers and Fourier Analysis*, Heath, Boston, 1963, Ch. I (Theorem P above). Hypotheses: $\theta>1$ real, $\lambda\ne0$ real, $\sum\|\lambda\theta^n\|^2<\infty$; no algebraicity assumption. Used in Theorem 4.1, where the hypotheses follow from the failure of (H).
* **G. H. Hardy**, *A problem of Diophantine approximation*, J. Indian Math. Soc. 11 (1919), 162–166 (algebraic $\theta$, $\|\lambda\theta^n\|\to0$ implies Pisot). Mentioned only; not used.
* **Kronecker's criterion** (a power series over a field is rational iff its Hankel determinants vanish from some order on) and **Fatou's lemma** (P. Fatou, Acta Math. 30 (1906), 335–400: an integer power series that is rational equals $P/Q$ with $P,Q\in\mathbb Z[z]$ coprime and $Q(0)=1$), both as in Salem (1963), Ch. I. Used only in Appendix A.
* **Hadamard's determinant inequality**: $|\det M|\le\prod_i\|\text{row}_i\|_2$. Used in Appendix A.
* **E. M. Stein**, *Singular Integrals and Differentiability Properties of Functions*, Princeton Univ. Press, 1970, Ch. III, §2, Theorem 2 (approximate identities with radially decreasing integrable majorant converge at Lebesgue points of $L^p$ functions). Used in Lemma 5.3 with $p=2$ and $\psi$ Schwartz with $\int\psi=1$.
* From the paper (elementary, re-proved or re-checked here): Lemma `lem:PW` (Paley–Wiener functions are entire, bounded, with isolated real zeros), Proposition `prop:norm` (re-proved with phases as Lemma 5.2(b)), and the nested-interval idea of Lemma `lem:nested` (re-proved in Prop. 3.3(iii)). Weyl's theorem and the three-series and martingale theorems were not needed.

---

## 8. Verdict

* **R1 [proved]**, **R2 [proved]** (elementary). **R3(a), (b), (c) [proved]**. **R4 [proved]**: the non-Pisot part via Pisot's theorem, whose hypotheses hold for every real $\theta>1$, algebraic or not; the random part under the non-concentration hypothesis (ND), which holds for bounded densities and any $\kappa>0$. **R5 [proved]**, with norm convergence.
* **Level reached: Level 2.**
* **No claim is false** as I read them. The places where the statements need care:
  1. In R1, $A_j\ge1$; with $A_j=0$ allowed the claim fails (Remark 1.2(i)).
  2. In R4, "suitable $\kappa$" must be read as including a hypothesis on the law of the ratios, such as (ND) or a bounded density. Any $\kappa>0$ then works. For laws with atoms at integers the conclusion fails for every realization (Remark 4.6).
  3. R5 holds in the stronger norm form.
* Consequence for the paper: R2 answers Problem `prob:dioph` positively, so the sentences in `main.tex` that say no such Riesz skeleton is known need revision if this is accepted (Remark 2.4).

---

## Appendix A. Proof of Theorem P (Pisot), in the form used

Let $\theta>1$ and $\lambda\ne0$ with $\sum_{n\ge0}\|\lambda\theta^n\|^2<\infty$. Let $a_n$ be a nearest integer to $\lambda\theta^n$ and $\varepsilon_n=\lambda\theta^n-a_n$, so that $\sum\varepsilon_n^2<\infty$ and $|a_n|\le|\lambda|\theta^n+\frac12$.

1. *Rationality.* Let $\Delta_n=\det(a_{i+j})_{0\le i,j\le n}\in\mathbb Z$. For $i=n,n-1,\dots,1$, in this order, replace row $i$ by row $i$ minus $\theta$ times row $i-1$; this does not change the determinant. Row $i\ge1$ becomes $(\eta_{i+j})_{j=0}^n$ with $\eta_m=a_m-\theta a_{m-1}=\theta\varepsilon_{m-1}-\varepsilon_m$, using $\lambda\theta^m-\theta\lambda\theta^{m-1}=0$. Then $\sum_m\eta_m^2<\infty$, so $\varrho_i:=(\sum_{m\ge i}\eta_m^2)^{1/2}\to0$. By Hadamard's inequality,
$$|\Delta_n|\le\Bigl(\sum_{j\le n}a_j^2\Bigr)^{1/2}\prod_{i=1}^n\varrho_i\le C\theta^n\prod_{i=1}^n\varrho_i .$$
Choose $i_0$ with $\varrho_i\le1/(2\theta)$ for $i\ge i_0$. Then $|\Delta_n|\le C'\theta^n(2\theta)^{-n}\to0$, so $\Delta_n=0$ for all large $n$. By Kronecker's criterion, $f(z)=\sum a_nz^n$, which has radius of convergence $1/\theta$, represents a rational function. By Fatou's lemma, $f=P/Q$ with $P,Q\in\mathbb Z[z]$ coprime and $Q(0)=1$.
2. *Location of the poles.* On $|z|<1/\theta$ we have $f(z)=\lambda/(1-\theta z)-g(z)$, where $g(z)=\sum\varepsilon_nz^n$ belongs to the Hardy space $H^2$ of the unit disc. So the rational function $R=P/Q-\lambda/(1-\theta z)$ equals $-g$ near $0$. By the identity theorem, $R$ has no poles in $|z|<1$, and $R\in H^2$. A rational function with a pole $z_0$ on $|z|=1$ is not in $H^2$, because $|R(e^{it})|^2\gtrsim|e^{it}-z_0|^{-2}$ near $z_0$ is not integrable and the $H^2$ norm dominates the $L^2$ norm of the boundary values. So all poles of $R$ lie in $|z|>1$. Hence $P/Q$ has exactly one pole in $|z|\le1$, the simple pole at $1/\theta$ (its residue involves $\lambda\ne0$). Since $\gcd(P,Q)=1$, $1/\theta$ is a simple zero of $Q$ and all other zeros of $Q$ satisfy $|z|>1$.
3. *Conclusion.* Let $s=\deg Q\ge1$. The reciprocal polynomial $Q^*(w)=w^sQ(1/w)$ is monic with integer coefficients, has the simple root $\theta$, and all its other roots have modulus $<1$. So $\theta$ is an algebraic integer, and its minimal polynomial divides $Q^*$. Therefore every conjugate of $\theta$ other than $\theta$ has modulus $<1$, and $\theta$ is a Pisot number. (The assertion $\lambda\in\mathbb Q(\theta)$ is not needed here.) $\square$
