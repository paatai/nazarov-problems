Curated by Paata Ivanisvili

# Blind statements — clusters of low coefficients (semi-one-sided-6)

All definitions are given here. No proofs and no hints; the hints are in `blind_hints_A.md`.

**Notation.** $\mathbb T$ is the unit circle with normalized Lebesgue measure $m$; $|F|=m(F)$. $\hat f(k)$ are Fourier or Taylor coefficients, $\|\cdot\|$ is the norm of $L^2(\mathbb T)$, $\langle f,g\rangle=\int f\bar g\,dm$, $H^2$ is the Hardy space of the unit disc $\mathbb D$, $\|\cdot\|_\infty$ is the supremum norm on $\mathbb D$. $[a,b]$ is the set of integers $a,\dots,b$ (empty if $a>b$), and $y+S=\{y+s:s\in S\}$.

Let $\delta\in H^2$ with $\hat\delta(0)=1$. For a finite set $K$ of positive integers let
$$\mathrm{cost}_\delta(K)=\min\{\|v\|:\ v\in H^2,\ v(0)=1,\ \widehat{\delta v}(k)=0\text{ for all }k\in K\},\qquad\mathrm{cost}_\delta(\emptyset)=1 .$$
For $k\ge0$ let $C_k=\sum_{m=0}^k\overline{\hat\delta(k-m)}\,z^m$. For a finite set $S$ of nonnegative integers let $D(S)$ be the determinant of the matrix $(\langle C_s,C_t\rangle)_{s,t\in S}$, $D(\emptyset)=1$. For $0<\eta<1$ let $R(\eta)$ be the least integer $r\ge1$ with $\eta^r<1-\eta$.

**Statement 1 (Lemma 2.2).** For every finite set $T$ of nonnegative integers the function $y\mapsto D(y+T)$ is non-decreasing on $\{0,1,2,\dots\}$.

**Statement 2 (Lemma 2.3).** If $T\subset W$ are finite sets of nonnegative integers and $0\le y'\le y$ are integers, then $D(y+T)/D(y'+T)\le D(y+W)/D(y'+W)$.

**Statement 3 (Theorem 1).** Let $L\ge0$, $w\ge0$, $r\ge1$, $q\ge1$ be integers, and let $K_1,\dots,K_q$ be nonempty finite sets of positive integers with $x_j=\min K_j$, $K_j\subset[x_j,x_j+w]$, $x_1>L$, and $\max K_{j-1}<x_j$ for $2\le j\le q$. Suppose that $x_j-\max K_{j-1}-1\ge x_{j-r}$ for all $j$ with $r<j\le q$. Let $s=\min(q,r)$. Then
$$\mathrm{cost}_\delta([1,L]\cup K_1\cup\dots\cup K_q)^2\ \le\ \mathrm{cost}_\delta([1,L])^2\prod_{j=q-s+1}^qD([x_j,x_j+w])\ \le\ \mathrm{cost}_\delta([1,L])^2\,\|\delta\|^{2s(w+1)} .$$

**Statement 4 (Corollary 2).** If $K_1,\dots,K_q$ are nonempty finite sets of positive integers, $x_j=\min K_j$, $K_j\subset[x_j,x_j+w]$, and $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$, then $\mathrm{cost}_\delta(K_1\cup\dots\cup K_q)\le\|\delta\|^{R(\eta)(w+1)}$.

**Statement 5 (Corollary 3).** Let $0<\nu<1$, let $F\subset\mathbb T$ be measurable with $|F|\ge\nu$, $0<\rho\le1$, $h\in H^2$, $\|h\|\le1$, $\int_F|h|^2dm\le\rho^2$. Let $N\ge1$, let $L,w,r,q,K_1,\dots,K_q$ be as in Statement 3 with $\max K_q\le N$, and $s=\min(q,r)$. Suppose that $\hat h(N-k)=0$ for every integer $k$ with $L<k\le N$ and $k\notin K_1\cup\dots\cup K_q$. Then
$$|\hat h(N)|\le\sqrt2\,\rho^{\,\nu-s(w+1)(1-\nu)}\ \text{ if }L=0,\qquad|\hat h(N)|\le\sqrt2\;2^L\rho^{\,\nu-(s(w+1)+2)(1-\nu)}\ \text{ if }L\ge1 .$$
If $\max K_{j-1}\le\eta x_j$ for $2\le j\le q$, the condition on the distances holds with $r=R(\eta)$.

**Statement 6 (Theorem 4).** Suppose in addition that $\delta\in H^\infty$ and that $\delta$ has no zeros in $\{|z|\le\frac12\}$; let $a=\|\delta\|_\infty$, $b=\max_{|z|=1/2}|1/\delta(z)|$. Let $L\ge0$, $w\ge0$, $r\ge1$ be integers, let $K_1,\dots,K_q$ be nonempty finite sets of positive integers, $x_j=\min K_j$, $x_1>L$, $\max K_{j-1}<x_j$ for $2\le j\le q$, and let $\{1,\dots,q\}$ be the disjoint union of $P$ and $\{j_1<\dots<j_m\}$. Suppose that $K_{j_i}\subset[x_{j_i},x_{j_i}+w]$ for $1\le i\le m$, and that $x_{j_i}-\max K_{j_i-1}-1\ge x_{j_{i-r}}$ for $r<i\le m$. Then, with $s_j=\max K_j-x_j+1$,
$$\mathrm{cost}_\delta([1,L]\cup K_1\cup\dots\cup K_q)\ \le\ \mathrm{cost}_\delta([1,L])\,\Bigl(\prod_{j\in P}2^{s_j-1}ab\Bigr)\,\|\delta\|^{\min(m,r)(w+1)} .$$
If $\max K_{j-1}\le\eta x_j$ for all $2\le j\le q$, the condition on the clusters $K_{j_i}$ holds with $r=R(\eta)$. If $\delta=\exp(-2\sum_{q\ge1}\hat\mu(q)z^q)$ with a finite positive measure $\mu$ on $\mathbb T$ of mass $M$, where $\hat\mu(q)=\int\bar\zeta^qd\mu(\zeta)$, then $a\le e^M$ and $b\le e^{2M}$.

**Statement 7 (Corollary 5).** In the situation of Statement 5, but with the assumptions on $L$ and the $K_j$ replaced by those of Statement 6 and $\max K_q\le N$, let $p$ be the number of elements of $P$, and let $\epsilon_L=1$ if $L\ge1$, $\epsilon_0=0$. Then
$$|\hat h(N)|\le\sqrt2\;2^{\,L+\sum_{j\in P}(s_j-1)}\ \rho^{\,\nu-(2\epsilon_L+3p+\min(m,r)(w+1))(1-\nu)} .$$
