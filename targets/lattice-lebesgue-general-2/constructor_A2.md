Curated by Paata Ivanisvili

# N223, second part. Sets of positive measure, typical translates, and where the junk hurts

Constructor A, 22 December 2026, started 07:25 PT, this version 09:10 PT. Continuation of `constructor_A.md`, which was verified on 22 December 2026 (`AUDIT.md`); notation of its Section 1.1. "The sheet" is `problems/N223-*/problem.tex`; its items are (i)–(xi), and Theorem Y is item (x).

**Status: PARTIAL.** Two questions were asked.

**Question 1. Is $\ln^2N$ a lower bound for every bounded measurable $W\subset\mathbb R^2$ of positive measure, without any assumption on the boundary?**
- *For all translates: no, for trivial reasons* (Section 1): null sets decide. If $W$ has interior points, this is the original conjecture, and by item (i) of the sheet the junk may be taken to be a countable set, so its measure plays no role.
- *For typical translates* ($z$ uniformly distributed in $[0,1)^2$) we prove: the Lebesgue constants are **always superlogarithmic** (Theorem P1), for every bounded measurable $W$ with $\lvert W\rvert>0$; and they are **at least of order $\ln^2N$** as soon as (P2) in one rational direction the thin sections of $W$ (those of positive measure that contain no interval of length $\delta$, up to null sets) have measure $\le C\delta^\gamma$; here $W$ may have empty interior and an arbitrarily wild boundary; or (Y′) near one point $W$ agrees with one side of a curved arc with a rational tangent direction there, or with a corner with rational sides, up to a set, possibly of positive measure, whose density in thin bands along the arc (in rectangles at the corner) tends to $0$ at small scales; elsewhere $W$ is arbitrary (measure version of item (x) of the sheet, with the constant $10^{-3}$ for an arc and every constant $<\pi^{-2}$ for a corner). In general the question is open also for typical translates; it could fail only if in every rational direction the measure of the thin sections is not $O(\delta^\gamma)$ for any $\gamma>0$, and at every such boundary piece the junk has positive upper density at arbitrarily small scales.

**Question 2. Where exactly does the junk hurt?**
- *Not by softness.* Theorem M: for every function $\psi(N)\to\infty$ there is a bounded open set $W\supset(-1,1)^2$ with a boundary of measure zero such that $\int_{[-N,N]^2}\lvert\widehat{1_W}\rvert\le\psi(N)$ for all large $N$. (The integral must tend to $\infty$, since $1_W$ is not a.e. equal to a continuous function.) So the continuous analogue of Nazarov's conjecture fails as badly as possible; in dimension $1$ the same holds for the continuous analogue of Littlewood's problem. The mean over $z$ of $\lVert\mathbb Z^2\cap(NW+z)\rVert$ is at least $\int_{[-N/2,N/2]^2}\lvert\widehat{1_W}\rvert$, so the continuous Fourier transform cannot prove the conjecture. But *the same sets $W$ satisfy (N)* with the constant $C_0^2$, for all $N\ge1$ and all translates. For these sets soft junk, that is, a boundary layer that imitates a smooth density at every scale, kills the continuous transform but not the lattice sums. The construction is a variant of one by Nazarov and Olevskii (2017).
- *Exactly where it must be.* Proposition J: in a counterexample to (N) with interior points the junk must do two things at the same time. (a) For all $c,\gamma\in(0,1)$, in **every** primitive lattice direction $e$ with $\lvert e\rvert\le N^{1-c}$, more than $\lvert e\rvert N^{1-\gamma}$ lattice lines parallel to $e$, that is, a proportion $\gtrsim N^{-\gamma}$ of those that come near the set, meet it in at least one and fewer than $N^{c/2}$ points. (b) At all but $o(\ln^2N)$ pairs of scales, at **every** place and in every fixed lattice frame, the set differs from every quadrant and every matched edge in positive weighted density. The certificates of Theorem X vanish wherever the junk has an almost constant density on boxes $10^4$ times smaller than the window (Lemma S). For example, for the quasi-periodic halos of item (vii) of the sheet they give only $o(\ln^2N)$, although these sets satisfy (N).

$C_0\in(0,1]$ is the constant of McGehee, Pigno and Smith: $\int_{\mathbb T}\lvert\sum_{j=1}^Ma_je(n_jt)\rvert dt\ge C_0\sum_{j=1}^M\lvert a_j\rvert/j$ for integers $n_1<\dots<n_M$ and $a_j\in\mathbb C$. So a set $A\subset\mathbb Z$ with $m\ge1$ points has $\lVert A\rVert\ge C_0\sum_{i\le m}\frac1i\ge C_0\ln(m+1)$.

---

# 1. What the question can mean

**1.1 All translates, positive measure: false.** (a) Let $W_1=[0,1]^2\setminus\bigcup_{k\in\mathbb Z^2}[0,k]$, where $[0,k]$ is the segment from $0$ to $k$. A countable union of segments is a null set, so $\lvert W_1\rvert=1$. For every real $N\ge1$ and $k\in\mathbb Z^2$, $\frac kN\in[0,k]$; so $\mathbb Z^2\cap NW_1=\emptyset$. (b) Being "regular in the sense of density" does not help. Let $F\subset[0,1]^2\setminus\mathbb Q^2$ be closed with $\lvert F\rvert>0$, and let $D$ be the set of density points of $F$. Then $D\subset F$, $\lvert D\rvert=\lvert F\rvert$, every point of $D$ is a density point of $D$, and $\mathbb Z^2\cap ND=\emptyset$ for all integers $N\ge1$.

**1.2 All translates, with interior points.** This is the conjecture. By item (i) of the sheet it is equivalent to the lattice statement $\lVert R\rVert\ge c(C)\ln^2N$ for all $R$ with $Q_N\subset R\subset[-CN,CN]^2$; and if that fails, it fails for some $W=[0,1)^2\cup Z$ with a countable $Z$. So for all translates the junk may be a null set, and "positive measure" is not the right category. This is why Section 2 treats typical translates.

**1.3 Typical translates.** The norm $\lVert\mathbb Z^2\cap(NW+z)\rVert$ depends only on $z$ mod $\mathbb Z^2$. "Typical" refers to Lebesgue measure on $z\in[0,1)^2$. If $U\in GL_2(\mathbb Z)$, then $\lVert\mathbb Z^2\cap(NW+z)\rVert=\lVert\mathbb Z^2\cap(N\,UW+Uz)\rVert$, and $z\mapsto Uz$ preserves the measure mod $\mathbb Z^2$. So every statement about typical translates may be applied to $UW$ in place of $W$.

---

# 2. Typical translates

For $s\in\mathbb R$ let $W_s=\{x_2:(s,x_2)\in W\}$, $f(s)=\lvert W_s\rvert$, and let
$$\varrho(s)=\sup\{\lvert I\rvert:\ I\text{ an interval},\ \lvert I\setminus W_s\rvert=0\}\qquad(\text{the essential inner length of the section}).$$
Both functions are measurable (for $\varrho$ take intervals with rational end points).

**Theorem P1 (every set of positive measure).** Let $W\subset\mathbb R^2$ be bounded and measurable, $\lvert W\rvert>0$. For every $K$
$$\bigl\lvert\{z\in[0,1)^2:\ \lVert\mathbb Z^2\cap(NW+z)\rVert\le K\ln N\}\bigr\rvert\to0\qquad(N\to\infty,\ N\text{ real}).$$

**Theorem P2 (thin sections at a power rate).** Let $W\subset\mathbb R^2$ be bounded and measurable, $\lvert W\rvert>0$, and suppose that there are $C\ge1$ and $\gamma\in(0,1]$ with
$$\bigl\lvert\{s:\ f(s)>0,\ \varrho(s)<\delta\}\bigr\rvert\le C\delta^\gamma\qquad(0<\delta\le1).$$
Then for every $\varepsilon>0$
$$\bigl\lvert\{z\in[0,1)^2:\ \lVert\mathbb Z^2\cap(NW+z)\rVert\le(1-\varepsilon)\tfrac{C_0^2\gamma}8\ln^2N\}\bigr\rvert\to0\qquad(N\to\infty).$$

By 1.3 the hypothesis of P2 may be verified for $UW$ with any $U\in GL_2(\mathbb Z)$, that is, for the sections in any one rational direction.

*Example.* Let $E\subset\mathbb R$ be bounded and measurable with $\lvert E\rvert>0$, $h:E\to(0,1]$ measurable with $\lvert\{h<\delta\}\rvert\le C\delta^\gamma$, and $W=\{(s,x):s\in E,\,0<x<h(s)\}$. Here $\varrho=h$ on $E$, so typical translates of $W$ satisfy the bound $c\gamma\ln^2N$. $E$ may be nowhere dense, and then $W$ has no interior points. If moreover $E\cap\mathbb Q=\emptyset$, then $\mathbb Z^2\cap NW=\emptyset$ for all integers $N$, so for all translates the bound is false.

**Corollary (where the junk must be for typical translates).** Suppose there are $\eta_0>0$, $N_j\to\infty$ and $\varepsilon_j\to0$ with $\lvert\{z\in[0,1)^2:\lVert\mathbb Z^2\cap(N_jW+z)\rVert\le\varepsilon_j\ln^2N_j\}\rvert\ge\eta_0$ for all $j$. Then for every $U\in GL_2(\mathbb Z)$ and every $\gamma>0$
$$\sup_{0<\delta\le1}\delta^{-\gamma}\bigl\lvert\{s:\lvert(UW)_s\rvert>0,\ \varrho_{UW}(s)<\delta\}\bigr\rvert=\infty .$$
*Proof.* Otherwise P2, applied to $UW$ with $\varepsilon=\frac12$, contradicts the assumption for large $j$. ∎

## 2.1 Tools

**Two-sided fibre inequality.** Let $R\subset\mathbb Z^2$ be finite, with $M\ge1$ nonempty columns $R_{(1)},\dots,R_{(M)}\subset\mathbb Z$, ordered by their first coordinate. Then
$$\lVert R\rVert\ge\frac{C_0}2\sum_{j=1}^M\frac{\lVert R_{(j)}\rVert}{\min(j,M+1-j)} .\tag{2.1}$$
*Proof.* For fixed $t_2$ apply the inequality of McGehee, Pigno and Smith in the variable $t_1$, once in the increasing order of the columns and once, after $t_1\mapsto-t_1$, in the decreasing order. Average the two bounds, use $\frac1j+\frac1{M+1-j}\ge\frac1{\min(j,M+1-j)}$, and integrate over $t_2$. (This is Hanson's fibre inequality, used from both sides.) ∎

**Lemma 2 (few bad columns).** Let $R\subset\mathbb Z^2$ be finite with $M\ge1$ nonempty columns, of which at most $b$ have fewer than $m$ points, $m\ge1$. Then $\lVert R\rVert\ge C_0^2\,\ln m\cdot\ln\frac{M}{b+3}$.
*Proof.* If $\ln\frac M{b+3}\le0$ there is nothing to prove. The other columns have $\lVert R_{(j)}\rVert\ge C_0\ln m$. Among the indices $j$, exactly $\min(2q,M)$ have $\min(j,M+1-j)\le q$. If at most $b$ indices are removed, the sum of $\frac1{\min(j,M+1-j)}$ over the remaining ones is smallest when the removed indices are those with the smallest values of $\min(j,M+1-j)$. So the sum over the good columns is at least the sum over the $j$ with $\min(j,M+1-j)>\lceil b/2\rceil$, that is, at least
$$2\sum_{q=\lceil b/2\rceil+1}^{\lfloor M/2\rfloor}\frac1q\ge2\ln\frac{\lfloor M/2\rfloor+1}{\lceil b/2\rceil+1}\ge2\ln\frac{M+1}{b+3} .$$
Insert this into (2.1). ∎

**Unfolding.** For measurable $G\ge0$ on $\mathbb R\times[0,1)$ and $N>0$
$$\int_{[0,1)^2}\sum_{k\in\mathbb Z}G\Bigl(\frac{k-z_1}N,z_2\Bigr)dz=N\int_{\mathbb R}\int_0^1G(s,z_2)\,dz_2\,ds,\tag{2.2}$$
because $k-z_1$, $k\in\mathbb Z$, $z_1\in[0,1)$, covers $\mathbb R$ once.

**Riemann sums.** For $h\in L^1(\mathbb R)$ let $\mathcal R_Nh(y)=\frac1N\sum_{k\in\mathbb Z}h(\frac{k-y}N)$. Then $\int_0^1\lvert\mathcal R_Nh(y)-\int h\rvert\,dy\to0$ as $N\to\infty$ through the reals. *Proof.* As in (2.2), $\int_0^1\lvert\mathcal R_Nh\rvert\le\lVert h\rVert_1$. For continuous $h$ with compact support $\mathcal R_Nh\to\int h$ uniformly. These functions are dense in $L^1$. ∎

For $z\in[0,1)^2$ let $n(k_1)$ be the number of points of $R=\mathbb Z^2\cap(NW+z)$ in the column $k_1$, and $s(k_1)=\frac{k_1-z_1}N$. With $\nu_N(s,z_2)=\#\{k_2:\frac{k_2-z_2}N\in W_s\}$ we have $n(k_1)=\nu_N(s(k_1),z_2)$ and $\frac1N\nu_N(s,\cdot)=\mathcal R_N1_{W_s}$.

*Null sections are empty for a.e. $z$.* If $f(s)=0$, then $\nu_N(s,z_2)=0$ for a.e. $z_2$, because $\bigcup_k(k-NW_s)$ is a null set. By (2.2) with $G=1[f(s)=0,\nu_N(s,z_2)\ge1]$ the expected number of the nonempty columns with $f(s(k_1))=0$ is $0$. So for a.e. $z$ there are none.

## 2.2 Proof of Theorem P1

Let $0<\delta<1$, $G_\delta=\{f>\delta\}$, $J_\delta=\{0<f\le\delta\}$. We use Lemma 2 with $m=\frac{\delta N}2$. For a.e. $z$ the bad columns (nonempty, with fewer than $m$ points) have $s(k_1)\in J_\delta$, or $s(k_1)\in G_\delta$ and $n(k_1)<\frac{\delta N}2$.

*Columns over $J_\delta$.* By (2.2) their expected number is $N\lvert J_\delta\rvert$.

*Bad columns over $G_\delta$.* For $s\in G_\delta$ let $\omega_N(s)=\lvert\{z_2\in[0,1):\nu_N(s,z_2)<\frac{\delta N}2\}\rvert$. On this set $\lvert\frac1N\nu_N(s,z_2)-f(s)\rvert>\frac\delta2$, so $\omega_N(s)\le\frac2\delta\int_0^1\lvert\mathcal R_N1_{W_s}-f(s)\rvert\to0$ for every $s\in G_\delta$. As $\omega_N\le1$ and $\lvert G_\delta\rvert<\infty$, dominated convergence gives $\int_{G_\delta}\omega_N\to0$. By (2.2) the expected number of these columns is $N\int_{G_\delta}\omega_N(s)\,ds=o(N)$.

*Good columns.* The number of all columns over $G_\delta$ is $N\mathcal R_N1_{G_\delta}(z_1)$, which is $N\lvert G_\delta\rvert+o(N)$ in $L^1(dz)$. All of them, except $o(N)$ in expectation, have at least $\frac{\delta N}2\ge1$ points; so the number $M$ of nonempty columns is at least $N\lvert G_\delta\rvert-o(N)$ in probability.

Let $\eta\in(0,1)$. By Markov's inequality, with probability at least $1-\eta-o(1)$ the number $b$ of bad columns is at most $(\frac{\lvert J_\delta\rvert}\eta+\eta)N$ and $M\ge\frac12\lvert G_\delta\rvert N$. Then Lemma 2 gives
$$\lVert R\rVert\ge C_0^2\ln\frac{\delta N}2\cdot\ln\frac{\lvert G_\delta\rvert/2}{\lvert J_\delta\rvert/\eta+\eta+3/N}.\tag{2.3}$$
As $\delta\to0$, $\lvert G_\delta\rvert\to\lvert\{f>0\}\rvert>0$, because $\int f=\lvert W\rvert>0$, and $\lvert J_\delta\rvert\to0$, because the sets $J_\delta$ decrease to the empty set and are contained in a bounded set. Given $K\ge1$ and $\eta_0\in(0,1)$, choose first $\eta\le\eta_0$ with $\ln\frac{\lvert\{f>0\}\rvert}{12\eta}\ge\frac{2K}{C_0^2}$, and then $\delta$ so small that $\lvert J_\delta\rvert\le\eta^2$ and $\lvert G_\delta\rvert\ge\frac12\lvert\{f>0\}\rvert$. For $N\ge3/\eta$ the denominator in (2.3) is at most $3\eta$, so the second factor is at least $\frac{2K}{C_0^2}$. Hence $\lVert R\rVert\ge2K\ln\frac{\delta N}2\ge K\ln N$ for large $N$, with probability at least $1-\eta_0-o(1)$. As $\eta_0$ is arbitrary, the theorem follows. ∎

*Remark.* With $\eta=\lvert J_\delta\rvert^{1/2}$, (2.3) shows: for every fixed $\delta$, with probability at least $1-\lvert J_\delta\rvert^{1/2}-o(1)$, $\lVert R\rVert\ge C_0^2\bigl(\frac12\ln\frac1{\lvert J_\delta\rvert}-\ln\frac4{\lvert G_\delta\rvert}\bigr)\ln N-O_\delta(1)$. So the only loss comes from the measure of the set of thin sections. To get $\ln^2N$ one needs that this measure is at most a power of $N$ for sections of length $N^{-c}$, and control of the number of lattice points in the other sections. This is the content of P2.

## 2.3 Proof of Theorem P2

Let $\delta=N^{-1/2}$. A column with $\varrho(s(k_1))\ge\delta$ is good for a.e. $z$: there is an interval $I$ with rational end points, $\lvert I\rvert\ge\frac\delta2$ and $\lvert I\setminus W_{s}\rvert=0$, $s=s(k_1)$; for a.e. $z_2$ no point $\frac{k_2-z_2}N$ lies in the null set $I\setminus W_s$, so $n(k_1)\ge N\lvert I\rvert-1\ge\frac12N^{1/2}-1\ge\frac14N^{1/2}=:m$ for large $N$. By (2.2), used with the indicator function of the exceptional pairs $(s,z_2)$, this holds for a.e. $z$ simultaneously for all columns with $\varrho(s(k_1))\ge\delta$. Since columns over null sections are empty for a.e. $z$, the bad columns have $f(s(k_1))>0$ and $\varrho(s(k_1))<\delta$. Their expected number is at most $NC\delta^\gamma=CN^{1-\gamma/2}$, so $b\le CN^{1-\gamma/4}$ with probability at least $1-N^{-\gamma/4}$.

By the hypothesis there is $\delta_0>0$ with $\lvert\{\varrho\ge\delta_0\}\rvert\ge\frac12\lvert\{f>0\}\rvert=:2c_1>0$. As in 2.2 at least $c_1N$ columns have $\varrho(s(k_1))\ge\delta_0\ge\delta$, with probability $1-o(1)$; these are nonempty. So $M\ge c_1N$, and Lemma 2 gives
$$\lVert R\rVert\ge C_0^2\,\ln\frac{N^{1/2}}4\cdot\ln\frac{c_1N}{CN^{1-\gamma/4}+3}=(1-o(1))\,C_0^2\,\frac12\cdot\frac\gamma4\,\ln^2N .\qquad∎$$

## 2.4 One boundary piece suffices for typical translates, up to junk of vanishing density

This is the measure version of Theorem Y of `constructor_A.md` (item (x) of the sheet). For typical translates the lattice counts in (H$_a$), (H$_b$) become areas, so junk of positive measure is allowed near the good place, as long as its density tends to $0$ in thin bands, respectively in rectangles.

**Theorem Y′.** Let $W\subset\mathbb R^2$ be bounded and measurable, $p_0\in\mathbb R^2$, $0<r_0\le1$, $Q_0=p_0+[-r_0,r_0]^2$. Suppose one of the following.

(a) $g$, $\lambda$, $\Lambda$, $\Omega$ and $B(x,h)$ are as in Theorem Y(a), and for every $\epsilon>0$ there is $s\in(0,\frac{r_0}{64}]$ with
$$\bigl\lvert Q_0\cap(W\triangle\Omega)\cap B(x,h)\bigr\rvert\le\epsilon\,xh\qquad\text{for all }0<x\le s,\ 0<h\le x^2 .\tag{H$_a'$}$$

(b) $\Omega=\{p_0+(\xi,\eta)\in Q_0:\xi\ge0,\eta\ge0\}$, and for every $\epsilon>0$ there is $s\in(0,\frac{r_0}4]$ with
$$\bigl\lvert(W\triangle\Omega)\cap\{x:\lvert x_i-p_{0,i}\rvert\le\ell_i,\ i=1,2\}\bigr\rvert\le\epsilon\,\ell_1\ell_2\qquad\text{for all }0<\ell_1,\ell_2\le s .\tag{H$_b'$}$$

Then $\lvert\{z\in[0,1)^2:\ \lVert\mathbb Z^2\cap(NW+z)\rVert<c\ln^2N\}\rvert\to0$ as $N\to\infty$, with $c=10^{-3}$ in case (a), and with every $c<\pi^{-2}$ in case (b).

By 1.3 the arc may have any rational tangent direction at $p_0$, and the corner any sides that a matrix of $GL_2(\mathbb Z)$ maps to the axes.

*Example.* $W=D\triangle J$, where $D$ is a disc and $J$ is any bounded measurable set such that, near one point of $\partial D$ with a rational tangent direction and in lattice coordinates in which this tangent is horizontal, $\lvert J\cap B(x,h)\rvert=o(xh)$ as $x\to0$, uniformly for $0<h\le x^2$. $J$ may have positive measure in every neighbourhood of this point, and it is arbitrary elsewhere.

*Proof.* In case (a) we follow Section 5.1 of `constructor_A.md`, with its notation, and indicate the changes. Only the bounds that use (H$_a$) change; all other estimates there do not depend on the junk, or hold for every set $J$. In case (b) we use the inequality (H) in the proof of item (x)(b) on the sheet. By unfolding in both variables, for measurable $A\subset\mathbb R^2$
$$\int_{[0,1)^2}\#\bigl\{k\in\mathbb Z^2:\tfrac{k-z}N\in A\bigr\}\,dz=N^2\lvert A\rvert .\tag{2.4}$$

*Case (a).* Let $\eta\in(0,1)$, $\tau=0.035$ and $\epsilon=\frac{\eta\tau^2\lambda}{10^7\Lambda}$. Take $s$ from (H$_a'$) for this $\epsilon$, with $s\le\frac1{64\Lambda}$, and choose $\theta$, $d_0$, $j_0$ as in 5.1 for this $\epsilon$ and $s$, with $L=1$. In Step 3 the bands with $h_m>x_i^2$ are bounded by the trivial count, as before. For the bands with $h_m\le x_i^2$, (2.4) and (H$_a'$) give the expected count $\le\epsilon N^2x_ih_m$. So the expected value of $\Sigma$ is at most $3.1\,\epsilon NL_2\xi_+$, and Step 4 gives for every pair (5.3)
$$\int_{[0,1)^2}\frac1{\lvert V\rvert}\sum_{v_1\in V}\delta\bigl(J'(v_1),v\bigr)\,dz\le4.5\cdot10^4\,\frac\Lambda\lambda\,\epsilon\le\frac{\eta\tau^2}{200},$$
because $\lvert V\rvert\ge\frac{2^{-j}N}{3\Lambda}$ for all $z$. Call a pair *bad* (for $z$) if the average over $V$ exceeds $\frac{\tau^2}{20}$. By Markov's inequality every pair is bad with probability at most $\frac\eta{10}$. For a pair that is not bad the conclusion of case (a) in 5.1 holds: some $v_1\in V$ has $\delta(R\triangle S_v,v)<\frac{\tau^2}4$, and the pair contributes at least $\frac14\cdot\frac\tau2$ in Theorem X. The number $\mathcal N$ of all pairs (5.3) is at least $\frac{M^2}4$, $M=X-d_0-2j_0$. The expected number of bad pairs is at most $\frac\eta{10}\mathcal N$, so with probability at least $1-\frac\eta5$ at least $\frac{\mathcal N}2$ pairs are not bad, and then
$$\lVert R\rVert\ge\frac\tau8\cdot\frac{\mathcal N}2\ge\frac\tau{64}(\log_2N-O(1))^2\ge10^{-3}\ln^2N\qquad\text{for large }N .$$
As $\eta$ is arbitrary, this proves (a).

*Case (b).* The inequality (H) on the sheet (Hardy's test function $\sigma(t_1)\sigma(t_2)$, $\sigma(t)=\frac12-t$ on $(0,1)$) says that for finite $R\subset\mathbb Z^2$ and $v\in\mathbb Z^2$
$$\lVert R\rVert\ge\frac1{\pi^2}\Bigl\lvert\sum_{k\in R,\,k_1\ne v_1,\,k_2\ne v_2}\frac1{(k_1-v_1)(k_2-v_2)}\Bigr\rvert .$$
Let $c<\pi^{-2}$, $\eta\in(0,1)$ and $\epsilon=\frac{\eta(1-\pi^2c)}{100}$, and take $s$ from (H$_b'$). Let $q=Np_0+z$ and $v_i=\lceil q_i\rceil$. The sum over the lattice points of $N\Omega+z$ is $\ln^2N+O(\ln N)$. The sum over $R$ differs from it by at most the sum of $\frac1{\lvert(k_1-v_1)(k_2-v_2)\rvert}$ over the points of $R\triangle(N\Omega+z)$. Among these, the points with $\lvert k_i-q_i\rvert>\frac14sN$ for some $i$ contribute $O(\ln N)$, and the points with $\lvert k_i-q_i\rvert\le\ln^2N$ for some $i$ contribute $O(\ln N\ln\ln N)$, uniformly in $z$, because all points lie in a square of side $O(N)$. The others lie in rectangles $\{\frac12\ell_iN<\lvert k_i-q_i\rvert\le\ell_iN,\ i=1,2\}$ with $\ell_i\in\{\frac s4,\frac s8,\dots\}$ and $\ell_iN>\ln^2N$, at most $(\log_2N)^2$ in number. In such a rectangle $\lvert k_i-v_i\rvert\ge\frac12\ell_iN-1\ge\frac14\ell_iN$, so every point contributes at most $\frac{16}{N^2\ell_1\ell_2}$, and by (2.4) and (H$_b'$) the expected number of these points is at most $\epsilon N^2\ell_1\ell_2$. So the expected value of their total contribution is at most $16\epsilon(\log_2N)^2\le34\epsilon\ln^2N$, and by Markov's inequality this contribution is at most $\frac{34\epsilon}\eta\ln^2N\le\frac{1-\pi^2c}2\ln^2N$ with probability at least $1-\eta$. Then $\lVert R\rVert\ge\pi^{-2}\bigl(1-\frac{1-\pi^2c}2-o(1)\bigr)\ln^2N\ge c\ln^2N$ for large $N$. ∎

*Remark.* So if the bound $c\ln^2N$ fails for typical translates of $W$, in the sense of the Corollary above, then both of the following hold: in every rational direction the measure of the thin sections is not $O(\delta^\gamma)$ for any $\gamma>0$ (P2), and near every point where $W$ looks like a curved arc with a rational tangent direction, or like a rational corner, the junk has a positive upper density in thin bands, respectively in rectangles, at arbitrarily small scales (Y′).

---

# 3. The continuous analogue fails: soft junk at every scale

For $f\in L^1(\mathbb R^n)$ let $\widehat f(\xi)=\int f(x)e(-x\cdot\xi)\,dx$ and $\lVert f\rVert_A=\int\lvert\widehat f\rvert\in[0,\infty]$.

**Theorem M.** Let $n\ge1$ and let $\psi:[1,\infty)\to(0,\infty)$ be nondecreasing with $\psi(N)\to\infty$. There is a bounded open set $W\subset\mathbb R^n$ with $W\supset(-1,1)^n$ and $\lvert\partial W\rvert=0$ such that
$$\int_{[-N,N]^n}\lvert\widehat{1_W}(\xi)\rvert\,d\xi\le\psi(N)\qquad\text{for all sufficiently large }N .$$
If $n=2$, $W$ can be chosen so that moreover every nonempty section $W_s=\{x_2:(s,x_2)\in W\}$ is an open interval that contains $(-1,1)$. Then
$$\lVert\mathbb Z^2\cap(NW+z)\rVert\ge C_0^2\ln^2N\qquad\text{for all real }N\ge1\text{ and all }z\in\mathbb R^2,\tag{3.1}$$
so $W$ satisfies Nazarov's bound (N).

**Averaging inequality.** For bounded measurable $W\subset\mathbb R^n$ and $N>0$
$$\int_{[0,1)^n}\lVert\mathbb Z^n\cap(NW+z)\rVert\,dz\ \ge\ \int_{[-N/2,N/2]^n}\lvert\widehat{1_W}(\xi)\rvert\,d\xi .\tag{3.2}$$
*Proof.* Let $F_z(t)=\sum_{k\in\mathbb Z^n}1_W(\frac{k-z}N)e(k\cdot t)$ and $H_t(z)=e(-z\cdot t)F_z(t)=\sum_k1_W(\frac{k-z}N)e((k-z)\cdot t)$. $H_t$ is $\mathbb Z^n$-periodic in $z$, and by unfolding $\int_{[0,1)^n}H_t(z)\,dz=\int_{\mathbb R^n}1_W(\frac yN)e(y\cdot t)\,dy=N^n\widehat{1_W}(-Nt)$. So $N^n\lvert\widehat{1_W}(-Nt)\rvert\le\int_{[0,1)^n}\lvert F_z(t)\rvert\,dz$. Integrate over $t\in[-\frac12,\frac12)^n$. ∎

*What this means.* (3.2) is the natural way to transfer a lower bound for the continuous transform to the lattice. By Theorem M its right side can grow arbitrarily slowly, although $W$ contains a cube. In dimension $1$ the left side is $\ge C_0\ln N$ for every $W\supset(-1,1)$ by McGehee, Pigno and Smith; so already Littlewood's problem cannot be solved through (3.2). By (3.1) the same is true for the planar conjecture, even for sets for which it holds. The junk of $W$ is a boundary layer that at every scale looks like a smooth density (halftoning at all scales). For the continuous transform it is invisible; for the lattice it is harmless, because all sections in one lattice direction are long.

## 3.1 Proof of Theorem M: the function $\Phi$

Fix $\rho\in C^\infty(\mathbb T)$ with $\rho\ge0$, $\int\rho=1$, $\rho>0$ on $(-r,r)$ and $\rho=0$ elsewhere, where $r=\frac1{20}$. For $u\in\mathbb T$ and $t\in[0,1]$ let
$$\Phi(u,t)=\int_0^t\rho(u-s)\,ds .$$
(P1) $\Phi$ is smooth, $0\le\Phi\le1$, $\Phi(u,0)=0$, $\Phi(u,1)=1$, and $\Phi$ is nondecreasing in $t$.
(P2) $\Phi(u,t)$ is the $\rho$-mass of the arc $u-[0,t]$. So $\Phi(u,t)=1$ if and only if $u\in[r,t-r]$ mod $1$ (this requires $t\ge2r$), or $t=1$; and $\Phi(u,t)=0$ if and only if $u\in[t+r,1-r]$ mod $1$ (this requires $t\le1-2r$), or $t=0$. In particular, if $0<\Phi(u,t)<1$, then $u\in(-r,r)\cup(t-r,t+r)$ mod $1$.
(P3) For fixed $t$ the Fourier series in $u$ is $\Phi(u,t)=t+\sum_{m\ne0}c_m(t)e(mu)$, $c_m(t)=\widehat\rho(m)\frac{1-e(-mt)}{2\pi im}$, and it converges absolutely, uniformly in $t$; $\widehat\rho(m)=\int_{\mathbb T}\rho(u)e(-mu)du$ decays faster than every power of $\lvert m\rvert$.

## 3.2 Proof of Theorem M: the construction

Let $\eta\in C_c^\infty(\mathbb R)$ be even, $\eta=1$ on $[-1,1]$, strictly decreasing on $[1,2]$ and $0$ outside $(-2,2)$, and let $\theta_0(x)=\prod_{j\le n}\eta(x_j)$. Given $\theta_i\in C_c^\infty(\mathbb R^n)$ with values in $[0,1]$ and an integer $M_{i+1}\ge1$, put
$$\theta_{i+1}(x)=\Phi(M_{i+1}x_1,\theta_i(x)).$$
By (P1), $\theta_{i+1}\in C_c^\infty(\mathbb R^n)$, $0\le\theta_{i+1}\le1$, and $\theta_{i+1}=\theta_i$ wherever $\theta_i\in\{0,1\}$; in particular $\operatorname{supp}\theta_{i+1}\subset\operatorname{supp}\theta_i\subset[-2,2]^n$. Let $E_i^\kappa=\{\theta_i=\kappa\}$ for $\kappa\in\{0,1\}$, and $S_i=\{0<\theta_i<1\}$; so $S_{i+1}\subset S_i$. We choose $M_{i+1}$ large, depending on $\theta_i$ and $\psi$, as follows.

*(1) Norm.* By (P3), $\theta_{i+1}=\theta_i+\sum_{m\ne0}g_{i,m}(x)e(mM_{i+1}x_1)$ with $g_{i,m}=c_m\circ\theta_i\in C_c^\infty(\mathbb R^n)$, supported in $\operatorname{supp}\theta_i$; the series converges uniformly and in $L^1$. For an integer $k>\frac n2$ and $f\in C_c^\infty([-2,2]^n)$, $\lVert f\rVert_A\le C\lVert f\rVert_{H^k}\le C'\lVert f\rVert_{C^k}$. By the chain rule $\lVert1-e(-m\theta_i)\rVert_{C^k}\le C_i(1+\lvert m\rvert)^k$. So $\sum_m\lVert g_{i,m}\rVert_A\le C_i\sum_{m\ne0}\lvert\widehat\rho(m)\rvert(1+\lvert m\rvert)^{k-1}<\infty$. Multiplication by $e(mM_{i+1}x_1)$ is a translation of the transform and does not change $\lVert\cdot\rVert_A$. Hence
$$\lVert\theta_{i+1}\rVert_A\le B_{i+1}:=\lVert\theta_i\rVert_A+\sum_{m\ne0}\lVert g_{i,m}\rVert_A<\infty,\qquad\text{and }B_{i+1}\textbf{ does not depend on }M_{i+1}.$$

*(2) Low frequencies.* The transform of $g_{i,m}(x)e(mM_{i+1}x_1)$ is $\widehat{g_{i,m}}(\xi-mM_{i+1}e_1)$. If $\lvert\xi\rvert_\infty\le\frac12M_{i+1}$ and $m\ne0$, then $\lvert\xi-mM_{i+1}e_1\rvert_\infty\ge\frac12M_{i+1}$. So
$$\int_{\lvert\xi\rvert_\infty\le M_{i+1}/2}\lvert\widehat{\theta_{i+1}-\theta_i}\rvert\le\sum_{m\ne0}\int_{\lvert\eta\rvert_\infty\ge M_{i+1}/2}\lvert\widehat{g_{i,m}}(\eta)\rvert\,d\eta\ \longrightarrow\ 0\qquad(M_{i+1}\to\infty)$$
by dominated convergence. We take $M_{i+1}$ so large that the left side is at most $2^{-i-1}$.

*(3) The soft set shrinks.* By (P2), $S_{i+1}\subset\{x\in S_i:M_{i+1}x_1\in(-r,r)\cup(\theta_i(x)-r,\theta_i(x)+r)\text{ mod }1\}$. For every bounded measurable $\varphi:S_i\to\mathbb R$
$$\limsup_{M\to\infty}\bigl\lvert\{x\in S_i:Mx_1-\varphi(x)\in(-r,r)\text{ mod }1\}\bigr\rvert\le2r\lvert S_i\rvert .$$
Indeed, for $\epsilon>0$ there is a trigonometric polynomial $p\ge1_{(-r,r)}$ on $\mathbb T$ with $\int_{\mathbb T}p\le2r+\epsilon$ (take a continuous majorant and Fejér means, and add a small constant). By the Riemann–Lebesgue lemma $\int_{S_i}p(Mx_1-\varphi(x))\,dx\to\widehat p(0)\lvert S_i\rvert$, because every function $1_{S_i}e(-m\varphi)$ is integrable. With $\varphi=0$ and $\varphi=\theta_i$ we get $\limsup_{M_{i+1}\to\infty}\lvert S_{i+1}\rvert\le4r\lvert S_i\rvert$. We take $M_{i+1}$ so large that $\lvert S_{i+1}\rvert\le\frac12\lvert S_i\rvert$; so $\lvert S_i\rvert\le2^{-i}\lvert S_0\rvert$.

*(4) Null boundaries.* We take $M_{i+1}>\lVert\partial_1\theta_i\rVert_\infty$. *Then $\lvert\partial E_i^\kappa\rvert=0$ for all $i$ and $\kappa$.* This is clear for $i=0$: $E_0^1=[-1,1]^n$, $E_0^0=\mathbb R^n\setminus(-2,2)^n$. By (P2)
$$E_{i+1}^1=E_i^1\cup\{x:0<\theta_i(x)<1,\ M_{i+1}x_1\in[r,\theta_i(x)-r]\text{ mod }1\}.$$
Let $x\in\partial E_{i+1}^1$; then $x\in E_{i+1}^1$, since this set is closed. If $\theta_i(x)=1$, then $x\in\partial E_i^1$ (an interior point of $E_i^1$ is an interior point of $E_{i+1}^1$). If $0<\theta_i(x)<1$ and $M_{i+1}x_1$ were in the open arc $(r,\theta_i(x)-r)$ mod $1$, this would hold in a neighbourhood of $x$, by the continuity of $\theta_i$, and $x$ would be an interior point. So $M_{i+1}x_1\in r+\mathbb Z$ or $M_{i+1}x_1-\theta_i(x)\in-r+\mathbb Z$. The first set is a countable union of hyperplanes. On every line parallel to $e_1$ the function $M_{i+1}x_1-\theta_i(x)$ is strictly increasing in $x_1$, so the second set meets the line in a countable set; by Fubini it is a null set. For $E_{i+1}^0$ the argument is the same, with the arc $[\theta_i(x)+r,1-r]$. ∎(4)

*(5) Growth.* We take $M_{i+1}\ge2M_i$ (with $M_0=1$) and $\psi(\frac12M_{i+1})\ge B_{i+1}+1$. This is possible, because $B_{i+1}$ does not depend on $M_{i+1}$ and $\psi\to\infty$.

All conditions hold for all large integers $M_{i+1}$. So the construction can be carried out.

## 3.3 Proof of Theorem M: the set

Let $W=\bigcup_i\operatorname{int}E_i^1$ and $G=\bigcup_i\operatorname{int}E_i^0$. These sets are open, and they are disjoint, because $\theta_i(x)=\kappa\in\{0,1\}$ implies $\theta_l(x)=\kappa$ for all $l\ge i$. $W\subset[-2,2]^n$, and $W\supset\operatorname{int}E_0^1=(-1,1)^n$. If $x\notin W\cup G$, then $x\in\partial E_i^1\cup\partial E_i^0$ for some $i$, or $x\in\bigcap_iS_i$. By (3) and (4) $\lvert\mathbb R^n\setminus(W\cup G)\rvert=0$. Since $\overline W\cap G=\emptyset$, $\partial W\subset\mathbb R^n\setminus(W\cup G)$, so $\lvert\partial W\rvert=0$. Almost everywhere outside $S_i$, $\theta_i=1_W$; so $\lVert\theta_i-1_W\rVert_1\le\lvert S_i\rvert\to0$, and $\widehat{\theta_i}\to\widehat{1_W}$ uniformly.

Let $N\ge\frac12M_1$ and choose $i\ge1$ with $\frac12M_i\le N<\frac12M_{i+1}$. As $\widehat{1_W}=\widehat{\theta_i}+\sum_{l\ge i}(\widehat{\theta_{l+1}}-\widehat{\theta_l})$ and $[-N,N]^n\subset\{\lvert\xi\rvert_\infty\le\frac12M_{l+1}\}$ for $l\ge i$, (1), (2) and (5) give
$$\int_{[-N,N]^n}\lvert\widehat{1_W}\rvert\le\lVert\theta_i\rVert_A+\sum_{l\ge i}2^{-l-1}\le B_i+1\le\psi(\tfrac12M_i)\le\psi(N).$$
This proves the first part of the theorem.

**The sections, $n=2$.** Let $H_0(s,t)=t$ and $H_{i+1}(s,t)=\Phi(M_{i+1}s,H_i(s,t))$. By induction $\theta_i(x)=H_i(x_1,\theta_0(x))$, and $H_i(s,\cdot)$ is continuous and nondecreasing with $H_i(s,1)=1$. Let $\tau_i(s)=\min\{t\in[0,1]:H_i(s,t)=1\}$. Then $E_i^1=\{x:\theta_0(x)\ge\tau_i(x_1)\}$. As $\theta_0(s,y)=\eta(s)\eta(y)$, the section of $E_i^1$ at $s$ is $\{y:\eta(s)\eta(y)\ge\tau_i(s)\}$. If $\eta(s)<\tau_i(s)$, it is empty. If $\eta(s)\ge\tau_i(s)$, it is a closed interval that is symmetric about $0$ and contains $[-1,1]$, because $\eta$ is even, nonincreasing on $[0,\infty)$ and equal to $1$ on $[-1,1]$.
Now let $(s,y)\in\operatorname{int}E_i^1$. For all $s'$ near $s$ the section of $E_i^1$ at $s'$ contains $y$, hence $[-a,a]$ with $a=\max(\lvert y\rvert,1)$. So $\{s\}\times(-a,a)\subset\operatorname{int}E_i^1$. Hence every nonempty section of $\operatorname{int}E_i^1$ is an open interval, symmetric about $0$, that contains $(-1,1)$. The same holds for the sections of $W$, as unions of such intervals.

**Proof of (3.1).** Let $N\ge1$, $z\in\mathbb R^2$ and $R=\mathbb Z^2\cap(NW+z)$. A nonempty column $k_1$ of $R$ is $\{k_2:\frac{k_2-z_2}N\in W_s\}$ with $s=\frac{k_1-z_1}N$ and $W_s=(-a,a)$, $a\ge1$: at least $2N-1$ consecutive integers. There are at least $2N-1$ nonempty columns, because $W\supset(-1,1)^2$. By the one-sided form of the fibre inequality, $\lVert R\rVert\ge C_0\sum_{j=1}^M\frac1j\lVert R_{(j)}\rVert\ge C_0\ln(M+1)\cdot C_0\ln(2N)\ge C_0^2\ln^2N$. ∎

*Remarks.* 1. For $n\ge3$ the set of the theorem has the same property for the sections by $\{x_1=s\}$, and iterated fibres give $C_0^n\ln^nN$; we do not need this. 2. Infinitely many scales are needed, in the following sense. If $W\subset\mathbb R$ is a finite union of $L$ disjoint closed intervals, then $\widehat{1_W}(\xi)=\frac{p(\xi)}{2\pi i\xi}$ with $p=\sum_l(e(-a_l\xi)-e(-b_l\xi))$, a trigonometric polynomial with $2L$ distinct frequencies. The mean value of $\lvert p\rvert$ is at least the mean value of $\lvert p\rvert^2$, which is $2L$, divided by $\max\lvert p\rvert\le2L$. As $\lvert p\rvert$ is almost periodic with mean value at least $1$, $\int_{-N}^N\lvert\widehat{1_W}\rvert\ge(\frac1\pi-o(1))\ln N$. 3. Numerical illustration for $n=1$, $r=\frac1{20}$, two steps with $M_1=16$ (`code_A/halftone_check.py`, output in `halftone_check.txt`): $\lVert\theta_1\rVert_A=5.38$; $B_2=20.58$, and $\lVert\theta_2\rVert_A=10.6,\,14.4,\,18.7,\,20.4$ for $M_2=128,\,512,\,2048,\,8192$, always below $B_2$; the part of $\widehat{\theta_2-\theta_1}$ in $\lvert\xi\rvert\le\frac12M_2$ has mass $0.24,\,0.29,\,0.0025,\,10^{-5}$; $\lvert S_2\rvert/\lvert S_1\rvert\approx0.155\le4r$. For the set $\{\theta_2\ge\frac12\}$ with $M_2=8192$, $\int_{-N}^N\lvert\widehat{1}\rvert$ is $5.40,\,5.51,\,5.56$ for $N=512,\,2048,\,4000$, a plateau at the height of $\lVert\theta_1\rVert_A$ up to $N\approx\frac12M_2$, while for an interval it grows like $\frac4{\pi^2}\ln N$.

---

# 4. Where the junk must be in a counterexample

## 4.1 Two necessary conditions

**Proposition J.** Let $W\subset\mathbb R^2$ be bounded and contain an open ball of radius $r>0$. Let $N_j\to\infty$ be real, $z_j\in\mathbb R^2$, $\varepsilon_j\to0$, and suppose that $R_j=\mathbb Z^2\cap(N_jW+z_j)$ satisfies $\lVert R_j\rVert\le\varepsilon_j\ln^2N_j$ for all $j$.

(a) *Thin lines in every lattice direction.* For all $c,\gamma\in(0,1)$ there is $j_0$ such that for all $j\ge j_0$ and **all** primitive $e\in\mathbb Z^2$ with $\lvert e\rvert\le N_j^{1-c}$ more than $\lvert e\rvert N_j^{1-\gamma}$ of the lattice lines parallel to $e$ contain at least one and fewer than $N_j^{c/2}$ points of $R_j$.

(b) *No model at almost all pairs of scales, everywhere.* For every $U\in GL_2(\mathbb Z)$ there are at most $600\,\varepsilon_j\ln^2N_j$ pairs $(a,d)$ with $14\le a,d\le\log_2N_j$ for which some quadrant or matched edge $S$ at some $v\in\mathbb Z^2$ satisfies $\delta_{a,d}(UR_j\triangle S,v)\le10^{-4}$. (Quadrants, matched edges and $\delta_{a,d}$ are defined in `constructor_A.md`, 1.1.)

*Proof.* Write $N=N_j$, $R=R_j$, and let $B(p,r)\subset W$.

(a) Choose $U\in GL_2(\mathbb Z)$ with $Ue=e_2$. Then $\lVert UR\rVert=\lVert R\rVert$, and the columns of $UR$ are the intersections of $R$ with the lattice lines parallel to $e$. Neighbouring lines have the distance $\frac1{\lvert e\rvert}$, so at least $rN\lvert e\rvert-1\ge\frac12rN\lvert e\rvert$ of them meet $B(Np+z,\frac{rN}2)$, for large $N$. Each of these meets $B(Np+z,rN)$ in a chord of length $\ge\sqrt3\,rN$. On a lattice line parallel to $e$ the lattice points have the distance $\lvert e\rvert$, so the chord contains at least $\frac{\sqrt3rN}{\lvert e\rvert}-1\ge\sqrt3rN^c-1\ge N^{c/2}$ points of $R$, for large $N$. So $R$ has $M\ge\frac12rN\lvert e\rvert$ nonempty lines. Let $b$ be the number of the lines with at least one and fewer than $N^{c/2}$ points. If $b\le\lvert e\rvert N^{1-\gamma}$, then by Lemma 2 with $m=N^{c/2}$, and as $b+3\le4\lvert e\rvert N^{1-\gamma}$,
$$\lVert R\rVert\ge C_0^2\,\frac c2\ln N\cdot\ln\frac{\frac12rN\lvert e\rvert}{4\lvert e\rvert N^{1-\gamma}}\ge\frac{C_0^2c\gamma}4\ln^2N\qquad\text{for }N\ge N_*(c,\gamma,r).$$
This contradicts $\lVert R\rVert\le\varepsilon_j\ln^2N$ for large $j$. All the bounds "for large $N$" depend only on $c$, $\gamma$ and $r$, not on $e$.

(b) Let $P$ be the set of these pairs, with the given $v$ and $S$. By Theorem X of `constructor_A.md`, applied to $UR$, $\varepsilon_j\ln^2N\ge\lVert UR\rVert\ge\frac14\sum_P(0.017-10^{-2})=0.00175\,\lvert P\rvert$. ∎

*Remarks.* 1. The number of all lattice lines parallel to $e$ that meet a square of side $\asymp N$ is $\asymp N\lvert e\rvert$. So (a) says that in *every* direction of height up to $N^{1-c}$ the thin lines are at least a proportion $N^{-\gamma}$ of all lines. With $\lvert e\rvert\asymp N^{1-c}$ this forces $\gtrsim N^{2-c-\gamma}$ points of $R_j$ on thin lines, since every thin line has at least one. Compare item (iv) of the sheet: changing a set that satisfies (N) in fewer than $N^{2-\varepsilon}$ points is harmless. (a) says in addition how the junk must be spread. (b) is Theorem X.
2. A counterexample must have both properties at the same time. For the sets of Theorem M, (a) fails in the direction $e_2$: every nonempty vertical line has many points. This is why they satisfy (N), although their boundary layers are soft at every scale.

## 4.2 Theorem X does not see soft junk

**Lemma S.** Put $K_0=10^4$ and $\epsilon_0=10^{-2}$. Let $a,d\ge14$, $L_1=2^a\ge K_0^2$, $L_2=2^d\ge K_0^2$, $v\in\mathbb Z^2$ and $R\subset\mathbb Z^2$. Suppose there is $\theta\in[0,1]$ such that $\lvert\#(R\cap Q)-\theta\,\#(\mathbb Z^2\cap Q)\rvert\le\epsilon_0\,\#(\mathbb Z^2\cap Q)$ for every box
$$Q=v+\Bigl[\frac{m_1L_1}{K_0},\frac{(m_1+1)L_1}{K_0}\Bigr)\times\Bigl[\frac{m_2L_2}{K_0},\frac{(m_2+1)L_2}{K_0}\Bigr),\qquad-10K_0\le m_1,m_2<10K_0 .$$
Then $\delta_{a,d}(R\triangle S,v)\ge1$ for every quadrant and every matched edge $S$ at $v$ for $(a,d)$. So these models contribute nothing in Theorem X.

*Proof.* We write $w=w_{a,d}(\cdot-v)$ and $\Sigma_E=\frac1{L_1L_2}\sum_{k\in E}w(k)^2$. By Poisson summation $\sum_j\hat\beta(j/L)^2=L\int\beta^2=\frac{16}3L$ for $L\ge1$; so $\Sigma_{\mathbb Z^2}=(\frac{16}3)^2>28.4$. *Model weights:* for a quadrant $S$, $\Sigma_S\ge\frac14\Sigma_{\mathbb Z^2}>7.1$ and $\Sigma_{\mathbb Z^2\setminus S}\ge\frac34\Sigma_{\mathbb Z^2}-0.01>7.1$. For a matched edge the reflection $k\mapsto2v-k$ maps $\mathbb Z^2\setminus S$ onto $S$, up to at most $4$ points in every column, and changes $\Sigma$ by at most $30/L_2$; so both weights are $>14$. *Tail:* by 2.2 (i), (iii) of `constructor_A.md` the $k$ with $\lvert k_i-v_i\rvert\ge10L_i$ for some $i$ have together $\Sigma\le2\cdot A\cdot10^{-3}\cdot7.2<0.61$. *Boxes:* on a box $w^2$ varies by at most $1.6/K_0$, since $\lvert\hat\beta\rvert\le1$ and $\lvert\hat\beta'\rvert\le0.4$; every box has $(1+O(\frac1{K_0}))\frac{L_1L_2}{K_0^2}$ lattice points. Call a box clean if it is contained in $S$ or disjoint from $S$. For a quadrant at most $40K_0$ boxes are not clean, for a matched edge at most $45K_0$ (a line of slope $\le\frac65$ in the scaled coordinates); they have together $\Sigma\le0.01$.
On a clean box $Q$ let $a_Q=1-\theta$ if $Q\subset S$ and $a_Q=\theta$ if $Q\cap S=\emptyset$. Then $\#((R\triangle S)\cap Q)\ge(a_Q-\epsilon_0)_+\#Q$, and with $W_Q=\max_Qw^2$, $(x-\epsilon)_+(y-\eta)_+\ge xy-\epsilon y-\eta x$ for $x,y\ge0$ gives $\sum_{k\in(R\triangle S)\cap Q}w(k)^2\ge(a_QW_Q-\epsilon_0W_Q-\frac{1.6}{K_0})\#Q$. Summing over the clean boxes, with $\sum_QW_Q\#Q\le(28.5+0.1)L_1L_2$ and $\sum_Q\#Q\le401L_1L_2$,
$$\delta_{a,d}(R\triangle S,v)\ge(1-\theta)(\Sigma_S-0.62)+\theta(\Sigma_{\mathbb Z^2\setminus S}-0.62)-0.29-0.07\ge1.\qquad∎$$

*Example (quasi-periodic halos).* Let $F\in C^1(\mathbb R^2)$ have compact support and values in $[0,1]$, and let $\vartheta\in\mathbb R^2$ satisfy $\operatorname{dist}(h\vartheta,\mathbb Z^2)\ge c_0h^{-s}$ for all integers $h\ge1$, with some $s\ge1$. Let $F\not\equiv0$ and $R=\{k\in\mathbb Z^2:\{k\cdot\vartheta\}<F(\frac kN)\}$. *For every $\varepsilon\in(0,\frac12)$ and $N\ge N_0(\varepsilon,F,\vartheta)$ the hypothesis of Lemma S holds at every $v\in\mathbb Z^2$ and for all pairs with $N^\varepsilon\le2^a,2^d\le N^{1-\varepsilon}$. So Theorem X gives for $R$ at most the lower bound $C\varepsilon\ln^2N$ for every $\varepsilon$, that is, $o(\ln^2N)$, although $\lVert R\rVert\ge c\ln^2N$ by item (vii) of the sheet.*
*Proof.* In the window, $\lvert k-v\rvert\le15N^{1-\varepsilon}$, so $F(\frac kN)=\theta+O(N^{-\varepsilon})$ with $\theta=F(\frac vN)$. A box has sides $\ell_i\ge N^{\varepsilon/2}$ for large $N$. By the Erdős–Turán inequality, for every $t\in[0,1]$ the number of $k$ in the box with $\{k\cdot\vartheta\}<t$ is $t\#Q+O(D\,\#Q)$, where
$$D\lesssim\frac1H+\sum_{h=1}^H\frac1h\min_i\frac1{\ell_i\lVert h\vartheta_i\rVert}\lesssim\frac1H+\frac{H^s}{N^{\varepsilon/2}}\quad(H\ge1),$$
since $\max_i\lVert h\vartheta_i\rVert\ge\frac{c_0}{\sqrt2}h^{-s}$. With $H=N^{\varepsilon/(4s)}$ the density of $R$ in every box is $\theta+o(1)$, uniformly. So by Lemma S the pairs with both scales in $[N^\varepsilon,N^{1-\varepsilon}]$ contribute nothing in Theorem X, for any choice of the places and models. Neither do the pairs with a scale $L_i\ge N^{1+\varepsilon}$: there $R$ occupies only a proportion $O(N^{-\varepsilon})$ of the lines $k_i=\text{const}$ in the window, so $\delta_{a,d}(R\triangle S,v)\ge\Sigma_S-\Sigma_R\ge7-O(N^{-\varepsilon})$. The other pairs have both scales below $N^{1+\varepsilon}$ and one of them in $[2^{14},N^\varepsilon]\cup[N^{1-\varepsilon},N^{1+\varepsilon}]$; there are $\lesssim\varepsilon\ln^2N$ of them for large $N$, and each contributes at most $\frac14\cdot0.035$. The same holds in every fixed lattice frame $U$, with $U^{-T}\vartheta$ in place of $\vartheta$. ∎
So a soft halo of one frequency hides completely from Theorem X; (N) is proved for it by a third method (restriction to a sublattice adapted to $\vartheta$).

## 4.3 What is left

1. *Thin lines* come from boundary parts that a direction meets only in short pieces. For a disc they are rare in every direction: the lines that meet it in a chord of length $\le\delta$ have measure $O(\delta^2)$. In a direction $e$ they need not be rare if the set has a halo whose density decays to $0$ faster than every power of the distance to its outer edge (for example like $e^{-1/t}$ at the distance $t$), and if this halo consists of short pieces in the direction $e$.
2. *The next model case* is therefore a set with a halo that is soft in the sense of Lemma S at almost all pairs of scales, whose density vanishes to infinite order at the outer edge, and which has several frequencies or directions that change with the place and the scale, so that the third method does not apply. [Not analysed: I do not claim that the present methods fail for such a set, nor that it is a counterexample.]
3. *Open:* (O1) Is $\lVert\mathbb Z^2\cap(NW+z)\rVert\ge c\ln^2N$ for most $z\in[0,1)^2$, for every bounded measurable $W$ with $\lvert W\rvert>0$? By P1 it is superlogarithmic. By P2 and Y′ it can fail only if in every rational direction the measure of the thin sections is not $O(\delta^\gamma)$ for any $\gamma>0$, and if near every curved arc with a rational tangent direction and every rational corner the junk has positive upper density at arbitrarily small scales. (O2) The conjecture for sets with junk as in (a) and (b).

---

# 5. Literature

- F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum*, arXiv:1701.09114 (2017). They construct $F_n=F_{n-1}+F_{n-1}(1-F_{n-1})\cos k_nt$, whose limit is the indicator function of a set $S\subset\mathbb R$ of finite measure with a spectrum $Q$ of density zero, and remark that $\lvert Q\cap(-R,R)\rvert$ may increase arbitrarily slowly. S. V. Kislyakov, *A remark on indicator functions with gaps in the spectrum*, J. Math. Sci. 243 (2019), 895–899 (after Zap. Nauchn. Sem. POMI 467 (2018)), and S. V. Kislyakov, P. S. Perstneva, arXiv:2006.02561: every set of finite positive measure, for instance in $\mathbb R^n$, becomes such a set after an arbitrarily small change in measure. As $\lvert\widehat{1_S}\rvert\le\lvert S\rvert$, this already gives $\int_{\lvert\xi\rvert\le R}\lvert\widehat{1_S}\rvert$ of arbitrarily slow growth for sets of finite measure close to a cube. These sets cannot be bounded: the transform of a bounded set is entire, so its spectrum is all of $\mathbb R^n$. New in Theorem M, as far as I can tell: bounded **open** sets with null boundary that contain a cube (one controls the Wiener norm of the approximants instead of the spectrum), and the comparison with the lattice sums, (3.1) and (3.2). The function $\Phi$ replaces $F(1-F)\cos$ because it makes the set open and all its vertical sections long intervals.
- V. V. Lebedev, arXiv:1201.0408: integrability in $L^p$, $p>1$, of $\widehat{1_D}$ for domains with $C^1$ boundary; a different question.
- Fibres: O. C. McGehee, L. Pigno, B. Smith (1981); B. Hanson, arXiv:2003.01561. That a small proportion of thin sections is harmless is in the sheet, item (ii), for all translates under geometric conditions. New here: typical translates of arbitrary measurable sets, P1 and P2, and the uniform statement J(a).
- Searches today, 07:42–07:46 PT ("indicator function", "Wiener norm", "grows arbitrarily slowly", "Fourier coefficients of indicator functions"), found nothing about the $L^1$ growth of transforms of bounded sets, nor about typical translates of measurable sets.

# 6. Where an auditor should attack

1. Theorem M, (1): $B_{i+1}$ does not depend on $M_{i+1}$, although $\theta_i$ depends on $M_1,\dots,M_i$; (5) needs exactly this. 2. Theorem M, (3) and (4): the shrinking of the soft set and the null boundaries. 3. 3.3, sections: the passage from $E_i^1$ to $\operatorname{int}E_i^1$, and that (3.1) uses the open set $W$ and all $z$. 4. (3.2): unfolding with the factor $e(-z\cdot t)$. 5. P1: the order of the choices of $\eta$ and $\delta$ in (2.3); null sections are empty only for a.e. $z$. 6. Lemma 2: the bad columns may be placed anywhere. 7. J(a): uniformity in $e$ with $\lvert e\rvert\le N^{1-c}$; the number of good lines is $\ge\frac12rN\lvert e\rvert$. 8. Lemma S: the weights of the models and the count of the boxes that are not clean; the example: the discrepancy in boxes with sides $\ge N^{\varepsilon/2}$. 9. Theorem Y′(a): that only the bounds from (H$_a$) depend on the junk, so that expectations can be used pair by pair; Markov's inequality over the pairs. Y′(b): the points near the axes through $q$ and far from $q$. 10. J(b) and Lemma S refer to Theorem X, and Y′(a) to Section 5.1, of `constructor_A.md` (verified, `AUDIT.md`).

# 7. Proposed text for the sheet

```latex
\item[(xii)] \emph{Sets of positive measure, and where junk hurts ($n=2$).} (a) For every bounded measurable $W\subset\R^2$ with $|W|>0$, $\|\Z^2\cap(NW+z)\|/\ln N\to\infty$ in measure for $z\in[0,1)^2$; and typical translates have norm $\ge c\gamma\ln^2N$ if in one rational direction the sections that contain no interval of length $\delta$ (up to null sets) have measure $O(\delta^\gamma)$. The statements in (x) hold for typical translates if the wrong points are replaced by the area of $Q_0\cap(W\triangle\Omega)$: then $W\triangle\Omega$ may have positive measure in every neighbourhood of $p_0$. For all translates this fails: $[0,1]^2$ minus the null set $\bigcup_{k\in\Z^2}[0,k]$ has no point of $N^{-1}\Z^2$ for any real $N\ge1$. (b) The continuous analogue of the conjecture is false: for every $\psi(N)\to\infty$ there is a bounded open $W\supset(-1,1)^2$ with $|\partial W|=0$ and $\int_{[-N,N]^2}|\widehat{1_W}|\le\psi(N)$ for large $N$, although this $W$ satisfies (N) for all translates. The mean of $\|\Z^2\cap(NW+z)\|$ over $z$ is at least $\int_{[-N/2,N/2]^2}|\widehat{1_W}|$, so the continuous transform cannot prove the conjecture. The construction is a variant of one by Nazarov and Olevskii (2017). (c) In a counterexample with interior points, for all $c,\gamma\in(0,1)$ and in every primitive lattice direction $e$ with $|e|\le N^{1-c}$ more than $|e|N^{1-\gamma}$ lattice lines parallel to $e$ meet the set in at least one and fewer than $N^{c/2}$ points; and at all but $o(\ln^2N)$ pairs of scales the set differs in positive density from every corner and every matched edge, at every place (the localization in the proof of (x)(a)). That localization does not see junk that has an almost constant density in the windows, for example the quasi-periodic halos in (vii).
```

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was aef9aa36957c31ab3963e3e90fec1189). Items 1–6 come from `audit_hostile_A2.md`, Section 4; items 7 and 8 come from `blind_reconstruction_A2.md`. No theorem and no proof changes. Section 7 is superseded by the sheet N223, items (xiv)–(xvi).

1. (F1; Section 7, hypothesis of P2) Only sections of positive measure are counted; Theorem P2 itself has the condition $f(s)>0$.
2. (F2; Section 7) In the version of (x) for typical translates the ranges are: area at most $\varepsilon xh$ for all $0<x\le s$, $0<h\le x^2$; area at most $\varepsilon\ell_1\ell_2$ for all $0<\ell_1,\ell_2\le s$.
3. (F3; status, "What this means" in Section 3) "the continuous Fourier transform cannot prove the conjecture": read "lower bounds for typical translates cannot be derived from the continuous transform through (3.2)". That the transform cannot prove the conjecture for all translates was known from item (i) of the sheet.
4. (F4, credit; Section 5) Published versions: Nazarov–Olevskii, Oper. Theory Adv. Appl. 261 (2018), 389–393; Kislyakov–Perstneva, J. Fourier Anal. Appl. 27 (2021). (3.1) is the case of long fibres (Hanson, Theorem 1.3). For triangles with an irrational slope it was known that the lattice sums exceed the integral of the transform by a term of the order $\ln^2N$ (Podkorytov; Nazarov–Podkorytov 1995).
5. (F5; Section 7) "in a counterexample" means: $\lVert\mathbb Z^2\cap(NW+z_N)\rVert/\ln^2N\to0$ for a sequence $N\to\infty$ and some $z_N$.
6. (Remark after P1) Assume $\lvert J_\delta\rvert>0$.
7. (P2) The conclusion holds for every $c<\frac12C_0^2\gamma$, not only for $c<\frac18C_0^2\gamma$ (`blind_reconstruction_A2.md`, Section 3: all lengths of sections are counted, not only the length $N^{-1/2}$).
8. (Corollary to P2) $\lvert W\rvert>0$ is assumed, as in P2.
