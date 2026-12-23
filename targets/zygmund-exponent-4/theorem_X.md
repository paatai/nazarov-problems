Curated by Paata Ivanisvili

# Theorem X: dust with small holes, any number of scales, any ratios $\ge2$

Target `zygmund-exponent-4`, problem N133. Written in the audit of `constructor_A.md` and `constructor_A2.md`, 22 December 2026. **Status: one author, not yet checked by a second reader.**

## 1. Statement

**Setting.** $\mathbb T=\mathbb R/\mathbb Z$, $|\cdot|$ is Lebesgue measure. For $\Lambda\subset\mathbb Z$ let $R(\Lambda)=\sup_{r\ne0}\#\{(\lambda,\lambda')\in\Lambda^2:\lambda-\lambda'=r\}$, and $L^2_\Lambda=\{f\in L^2(\mathbb T):\hat f=0\text{ outside }\Lambda\}$. $C(E,\Lambda)$ is the best constant in $\|f\|_2^2\le C(E,\Lambda)\int_E|f|^2$, $f\in L^2_\Lambda$. $C$ denotes positive absolute constants.

*Dust.* Let $L\ge1$, $d_1>\dots>d_L>0$ with $1/d_1\in\mathbb N$ and integer ratios $Q_j=d_j/d_{j+1}\ge2$, $1\le j<L$. Let $M\in\mathbb N$, $Md_1\le1$, $I=[0,Md_1)\subset\mathbb T$. For each $1\le j\le L$ let at most one *hole* be given in every cell $[kd_j,(k+1)d_j)\subset I$: an interval contained in the cell, at an arbitrary position, of length at most $\rho_jd_j$. Let $E$ be $I$ without all holes, $\mu=|E|>0$, $A=|I|/\mu$.

**Theorem X.** *There are absolute constants $c_0\in(0,1)$ and $C$ such that the following holds. Let $R\ge1$, $R(\Lambda)\le R$, $d_1\le\frac\mu4$ and $\rho_j\le\frac{c_0}A$ for all $j$. Then*
$$\log C(E,\Lambda)\le C\,\frac R\mu\Bigl(1+A\sum_{j=1}^L\rho_j\cdot\log\frac{2R}\mu\Bigr).$$

Neither the number $L$ of scales nor the ratios $Q_j$ occur.

**Corollary X1.** *If moreover $\sum_j\rho_j\le\frac12$ and $\rho_j\le\frac{c_0}2$ for all $j$, then $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$. If in addition $\sum_j\rho_j\le1/\log\frac{2R}\mu$, then $\log C(E,\Lambda)\le C\frac R\mu$.*

**Corollary X2 (Problem 8.4 of the paper `zygmund-exponent`, all ratios).** *Let $n\in\mathbb N$, $n\mu\ge8$, $K\ge1$, $L\le Kn$, $\rho_j\le\frac1{n+1}$, $d_1\le\frac\mu4$, integer ratios $Q_j\ge2$. Then for every placement of the holes and all $\Lambda$ with $8R(\Lambda)\le n\mu$*
$$\log C(E,\Lambda)\le C(1+K)\,A\,n\log(2n).$$
*If $L\le n$, the positions of the holes are independent and uniform in their cells, $n\ge63$, $d_1\le|I|/24$ and $n|I|\ge48$, then with probability at least $1-\frac{13\,d_1}{(n+1)^2|I|}$ we have $A\le6$ and $\log C(E,\Lambda)\le Cn\log n$ for all $\Lambda$ with $8R(\Lambda)\le n\mu$, uniformly in the ratios.*

## 2. Facts used

**(F1)** If $E'\subset\mathbb T$ is measurable, $|E'|>0$, $R(\Lambda)\le R$, there is a subspace $V\subset L^2_\Lambda$ with $\dim V\le4R/|E'|$ and $\int_{E'}|g|^2\ge\frac12|E'|\,\|g\|^2$ for all $g\in L^2_\Lambda$, $g\perp V$. (Sheet N133, Step 4 of the proof of the power 2.)

*Consequence.* Let $B\subset\mathbb T$ be measurable, $n\ge1$, $t>0$, $E'=\bigcap_{k=0}^n(B-kt)$ and $4R/|E'|<n+1$. Then for every $f\in L^2_\Lambda$ there is a unit vector $a\in\mathbb C^{n+1}$ such that $g=\sum_{k=0}^na_kf(\cdot+kt)$ satisfies
$$\|g\|^2\le\frac{2(n+1)}{|E'|}\int_B|f|^2 .\tag{2.1}$$
($\dim V\le n$, so $a$ can be chosen with $g\perp V$; $|g|^2\le\sum_k|f(\cdot+kt)|^2$ and $E'+kt\subset B$.)

**(F3)** For an arc $J$: $\log C(J,\Lambda)\le CR/|J|$. (Sheet N133, one arc.)

**Lemma 1** (`constructor_A.md`; audited there). *Let $n\ge1$, $a\in\mathbb C^{n+1}$ a unit vector, $u:\mathbb Z\to\mathbb C$, $g_l=\sum_{k=0}^na_ku_{l+k}$. Let $G\subset\mathbb Z$ have $N\ge1$ elements, $W=\{l:\{l,\dots,l+n\}\cap G\ne\emptyset\}$, $\partial G=\{l\notin G:|l-m|\le n\text{ for some }m\in G\}$. Then, with $C_0=64e/\pi$,*
$$\sum_{l\in G}|u_l|^2\le\bigl(C_0(n+1)\bigr)^{2N-1}\Bigl(\sum_{l\in W}|g_l|^2+(n+1)\sum_{l\in\partial G}|u_l|^2\Bigr).$$

**Lemma T (counting).** *Let $S\subset\mathbb R$ be measurable and $\tau>0$. Then $\int_{\tau/2}^\tau\#\{l\in\mathbb Z\setminus\{0\}:lt\in S\}\,dt\le1.7\,|S|$.*

*Proof.* For $l\ge1$ substitute $s=lt$. The terms with $l\ge1$ give $\int_{S\cap(0,\infty)}\sum_{l\ge1,\ s/\tau\le l\le2s/\tau}\frac1l\,ds$. Let $m$ be the least integer with $m\ge1$, $m\ge\frac s\tau$. The sum is empty or at most $\frac1m+\log\frac{2s}{\tau m}\le1+\log2<1.7$. The terms with $l\le-1$ are treated in the same way with $S\cap(-\infty,0)$. $\square$

*Counting holes.* All holes are replaced by their closures. This changes $E$ by a null set. A closed interval of length $q$ meets at most $\frac q{d_j}+2$ of the closed cells of length $d_j$, so at most $\frac q{d_j}+2$ holes of scale $d_j$. There are at most $\frac{|I|}{d_j}$ holes of scale $d_j$. As $Q_j\ge2$,
$$\sum_{j\le b}\frac1{d_j}\le\frac2{d_b}\qquad(1\le b\le L).\tag{2.2}$$

## 3. Parameters and batches

Let $n=\lfloor8R/\mu\rfloor$; so $n\ge8$. Let
$$\varepsilon=\frac1{200A},\quad C_1=1000,\quad\Theta=2^{10},\quad\theta=2^{-1/10},\quad c_2=\frac1{25000},\quad c_0=10^{-5}.$$
Note $A\ge1$. Let $w_j=\sum_{i=j}^L\theta^{i-j}\rho_i$. Then $\sum_jw_j\le\frac1{1-\theta}\sum_i\rho_i\le15\sum_i\rho_i$.

*Batches.* We divide $1,\dots,L$ from left to right (from coarse to fine) into batches of consecutive scales. Let $a$ be the first scale that is not yet in a batch. Let $b_0\ge a$ be minimal such that $b_0=L$ or $d_{b_0+1}\le d_a/\Theta$. As $Q_j\ge2$, the set $\{a,\dots,b_0\}$ has at most $10$ elements.
- If $\sum_{j=a}^{b_0}w_j\le\frac{c_2}{An}$, let $b\ge b_0$ be maximal with $\sum_{j=a}^bw_j\le\frac{c_2}{An}$. The batch $B=\{a,\dots,b\}$ is called *thin*.
- Otherwise let $b=b_0$. The batch $B=\{a,\dots,b\}$ is called *fat*.

For every batch $B=\{a,\dots,b\}$ with $b<L$ we have $\sum_{j\in B}w_j+w_{b+1}>\frac{c_2}{An}$. Summing over these batches we see that
$$\#\{\text{batches}\}\le1+\frac{2An}{c_2}\sum_jw_j\le1+\frac{30An}{c_2}\sum_j\rho_j.\tag{3.1}$$
For $B=\{a,\dots,b\}$ let $d_B=d_a$, $d_B^+=d_{b+1}$ ($d_B^+=0$ if $b=L$), $\sigma_B=\sum_{j\in B}\rho_j$. The batches are ordered from coarse to fine; "earlier" means coarser. If $B'$ is the batch after $B$, then $d_{B'}=d_B^+$. Always
$$d_B^+\le\frac{d_B}\Theta,\qquad\sum_{j\in B}\frac{d_B^+}{d_j}\le1,\qquad|B|\,d_B^+\le0.01\,d_B .\tag{3.2}$$
The second one holds since $d_{b+1}/d_j\le2^{-(b+1-j)}$. The third one holds since $d_B^+\le\min(2^{-|B|},2^{-10})d_B$ and $m\min(2^{-m},2^{-10})\le\frac{10}{1024}$ for $m\in\mathbb N$.

For a fat batch
$$|B|\le10,\qquad d_a\le\Theta d_b,\qquad\sigma_B\le\frac{10^{-4}}A .\tag{3.3}$$
For a thin batch $\sigma_B\le\sum_{j\in B}w_j\le\frac{c_2}{An}\le\frac{10^{-4}}A$.

*Batch $0$* consists of $Y_0=\mathbb T\setminus(0,Md_1)$ if $Md_1<1$, and is empty if $Md_1=1$; $d_0^+:=d_1$.

## 4. The forest of holes

We go through the batches $B$ from coarse to fine. A *component of an earlier batch* is $Y_0$ or a hole of an earlier batch that has not been deleted. In step $B$ we first delete all holes of $B$ that are contained in a component of an earlier batch. The union of $Y_0$ and all holes does not change. Let $h$ be a remaining hole of $B$. If $\operatorname{dist}(h,c)\le\varepsilon d_B$ for some component $c$ of an earlier batch, we choose one such $c$ and call it the *parent* of $h$; $h$ is *attached*. Otherwise $h$ is *free*. Holes of the same batch are not compared with each other.

So the components form a forest. Its roots are $Y_0$ and the free holes. The batches strictly decrease (get coarser) along every path to the root. For a component $c$ let $D(c)$ be the union of $c$ and all its descendants. Every hole of $B$ has length at most $\frac{c_0}Ad_B=0.002\,\varepsilon d_B$.

**(D1)** *Let $e=e_0,e_1,\dots,e_m=c$ be a path upwards in the forest ($e_{i+1}$ is the parent of $e_i$, $m\ge0$), and let $e_0,\dots,e_{m-1}$ belong to batches $>B$. Then every $y\in e$ has $\operatorname{dist}(y,c)\le1.2\,\varepsilon d_B^+$.*

*Proof.* Every point of $e_i$ has distance at most $1.002\,\varepsilon d_{B(i)}$ from $e_{i+1}$, where $B(i)$ is the batch of $e_i$. The batches $B(0),\dots,B(m-1)$ are different and $>B$, so by (3.2) the sum of the $d_{B(i)}$ is at most $d_B^+(1+\Theta^{-1}+\Theta^{-2}+\dots)\le1.001\,d_B^+$. $\square$

**(D2)** *Let $c$ be a component from the batch $B$ and let $B_1,B_2,\dots$ be the batches after $B$, in this order. Then*
$$|D(c)\setminus c|\le\beta_Bd_B^+,\qquad\beta_B:=4.1\sum_{i\ge1}4^{-(i-1)}\sigma_{B_i}.$$

*Proof.* Let $h$ be a child, of scale $j\in B_i$, of a component $c'$. Then $h$ is not contained in the closed arc $c'$, and $\operatorname{dist}(h,c')\le\varepsilon d_{B_i}$. So $h$ meets one of the two closed intervals of length $\varepsilon d_{B_i}$ adjacent to $c'$ (if $h$ meets $c'$, it contains an end point of $c'$). Hence $c'$ has at most $2\bigl(\frac{\varepsilon d_{B_i}}{d_j}+2\bigr)$ children of scale $j$. Let $X_i$ be $1$ plus the number of descendants of $c$ from $B_1,\dots,B_i$ ($X_0=1$), and $\nu_i=X_{i-1}d_{B_i}$, so $\nu_1=d_B^+$. The parents of the descendants of $c$ from $B_i$ are $c$ or descendants of $c$ from $B_1,\dots,B_{i-1}$. So the descendants from $B_i$ have total length at most
$$X_{i-1}\sum_{j\in B_i}2\Bigl(\frac{\varepsilon d_{B_i}}{d_j}+2\Bigr)\rho_jd_j\le X_{i-1}d_{B_i}(2\varepsilon+4)\sigma_{B_i}\le4.1\,\nu_i\sigma_{B_i},$$
and by (3.2)
$$\nu_{i+1}=X_id_{B_i}^+\le X_{i-1}\Bigl(d_{B_i}^++\sum_{j\in B_i}2\Bigl(\frac{\varepsilon d_{B_i}}{d_j}+2\Bigr)d_{B_i}^+\Bigr)\le\nu_i\Bigl(\frac1\Theta+2\varepsilon+0.04\Bigr)\le\frac{\nu_i}4 .$$
So $\nu_i\le4^{-(i-1)}d_B^+$, and we sum over $i$. $\square$

For a batch $B$ let $U_B$ be the union of all $D(c)$ over the roots $c$ from batches $\le B$ (including $Y_0$). For $B=0$ this is $U_0=D(Y_0)$, or $\emptyset$.

**(D3)** *Let $y\in U_B$. Then there is a component $c\subset U_B$ from a batch $\le B$ with $y\in D(c)$ and $\operatorname{dist}(y,c)\le1.2\,\varepsilon d_B^+$. If moreover $\operatorname{dist}(y,h)\le\frac12\varepsilon d_B$ for a free hole $h$ of $B$, then $c$ is a hole of $B$.*

*Proof.* Let $e\ni y$ be a component of a tree whose root is in a batch $\le B$, and let $c$ be the first component from a batch $\le B$ on the path from $e$ to the root. It lies in the same tree, so $c\subset U_B$, and $y\in e\subset D(c)$. The first claim is (D1). If $c$ were from a batch $<B$, then $\operatorname{dist}(h,c)\le\varepsilon d_B\bigl(\frac12+\frac{1.2}\Theta\bigr)<\varepsilon d_B$, and $h$ would not be free. $\square$

**(D4)** *$\sum_B\beta_B\le5.5\sum_j\rho_j$. If $B$ is thin, then $\beta_B\le16.4\,\frac{c_2}{An}$.*

*Proof.* The first claim: every $\sigma_{B'}$ occurs in $\sum_B\beta_B$ with total weight at most $4.1\cdot\frac43$. Let $B$ be thin, $B_0:=B$. We claim $\sigma_{B_i}\le2^i\frac{c_2}{An}$ for $i\ge1$. If $B_i$ is thin, this is clear. Let $B_i$ be fat, let $B_{i_0}$, $0\le i_0<i$, be the last thin batch before $B_i$, and $j_0$ its last scale. The batches $B_{i_0+1},\dots,B_i$ are fat, so by (3.3) every $j\in B_i$ satisfies $j-j_0\le10(i-i_0)$. Hence
$$\frac{c_2}{An}\ge w_{j_0}\ge\sum_{j\in B_i}\theta^{j-j_0}\rho_j\ge\theta^{10(i-i_0)}\sigma_{B_i}=2^{-(i-i_0)}\sigma_{B_i}.$$
So $\beta_B\le4.1\sum_{i\ge1}4^{-(i-1)}2^i\frac{c_2}{An}=16.4\frac{c_2}{An}$. $\square$

## 5. Relations

Let $A'_B=\mathbb T\setminus U_B$ for all batches $B$, including $B=0$. If $B$ is the finest batch, $U_B$ is the union of $Y_0$ and all holes, so $A'_B=E$ up to a null set. In general $A'_B\supset E$ up to a null set. If $B\ge1$ and $B^-$ is the batch before $B$, then $U_B=U_{B^-}\cup D_B$, where $D_B$ is the union of all $D(h)$ over the free holes $h$ of $B$. So
$$A'_{B^-}\subset A'_B\cup D_B .\tag{5.1}$$

Let $B=\{a,\dots,b\}$ and
$$t_B=\frac{d_a}{C_1An}\ \text{ if $B$ is thin},\qquad t_B=\frac{d_a}{C_1\Theta An}\ \text{ if $B$ is fat}.$$

**Lemma R.** *For $0<t\le t_B$ the set $E'_t=\bigcap_{k=0}^n(A'_B-kt)$ has measure at least $\frac\mu2$.*

*Proof.* $|A'_B|\ge\mu$. Let $x\in A'_B\setminus E'_t$. Then $x\notin U_B$ and $x+kt\in U_B$ for some $1\le k\le n$. Take $c$ from (D3) for $y=x+kt$. Then $x\notin c$, since $c\subset U_B$, and $\operatorname{dist}(x,c)\le nt_B+1.2\,\varepsilon d_B^+$.

(i) *$c$ is from a batch $<B$.* $nt_B+1.2\,\varepsilon d_B^+\le\frac{d_a}{1000A}+\frac{1.2\,d_a}{200\cdot1024A}\le\frac{1.01\cdot10^{-3}d_a}A$. If $a=1$, then $c=Y_0$, and the measure of these $x$ is at most $2\cdot\frac{1.01\cdot10^{-3}d_1}A\le0.003\,\mu$. If $a\ge2$, there are at most $1+\frac{2|I|}{d_{a-1}}$ such components by (2.2), and as $d_a\le\frac12d_{a-1}$, $d_a\le\frac\mu4$, $|I|=A\mu$, the measure is at most $\frac{2.02\cdot10^{-3}}A\bigl(d_a+2|I|\frac{d_a}{d_{a-1}}\bigr)\le\frac{2.02\cdot10^{-3}}A\bigl(\frac\mu4+A\mu\bigr)\le0.003\,\mu$.

(ii) *$c=h'$ is a hole of $B$, $B$ thin.* For fixed $h'$ the set of all $x$ with $x+kt\in D(h')$ for some $1\le k\le n$ has measure at most $n|D(h')|$. By (D2), (3.2), (D4) the total measure is at most
$$n\sum_{j\in B}\frac{|I|}{d_j}(\rho_jd_j+\beta_Bd_B^+)\le n|I|(\sigma_B+\beta_B)\le17.4\,c_2\,\mu\le0.001\,\mu .$$

(iii) *$c=h'$ is a hole of $B$, $B$ fat.* By (3.3) $nt_B=\frac{d_a}{C_1\Theta A}\le\frac{d_b}{1000A}$, and $1.2\,\varepsilon d_B^+\le0.6\,\varepsilon d_b=\frac{3d_b}{1000A}$. There are at most $\frac{2|I|}{d_b}$ holes of $B$. The measure is at most $2\cdot\frac{4d_b}{1000A}\cdot\frac{2|I|}{d_b}=0.016\,\mu$.

Together less than $\frac\mu2$. $\square$

Let $f\in L^2_\Lambda$. As $4R/|E'_t|\le8R/\mu<n+1$, (2.1) gives for every $t\in(0,t_B]$ a unit vector $a^{(t)}\in\mathbb C^{n+1}$ such that $g_t=\sum_ka^{(t)}_kf(\cdot+kt)$ satisfies
$$\|g_t\|^2\le\frac{4(n+1)}\mu\int_{A'_B}|f|^2 .\tag{5.2}$$

**Lemma M (measure of $U_B$ near a free hole).** *Let $h$ be a free hole of $B$, $x\in D(h)$, $0<\ell\le\frac14\varepsilon d_a$, $S=\{s\in[-\ell,\ell]:x+s\in U_B\}$. Then $|S|\le d_a(2.01\,\sigma_B+0.03\,\beta_B)$. For every $s\in S$ the point $x+s$ has distance at most $1.2\,\varepsilon d_B^+$ from a hole $h'$ of $B$ with $x+s\in D(h')$.*

*Proof.* By (D1) $\operatorname{dist}(x,h)\le1.2\,\varepsilon d_B^+$, so $\operatorname{dist}(x+s,h)\le\varepsilon d_a\bigl(\frac14+\frac{1.2}\Theta\bigr)\le\frac12\varepsilon d_a$. The second claim follows from (D3). The holes $h'$ meet an interval of length $q=2\ell+2.4\,\varepsilon d_B^+\le0.003\,d_a$, so there are at most $\frac q{d_j}+2$ of them for each scale $j\in B$. By (D2) and (3.2)
$$|S|\le\sum_{j\in B}\Bigl(\frac q{d_j}+2\Bigr)(\rho_jd_j+\beta_Bd_B^+)\le(q+2d_a)\sigma_B+(q+2|B|d_B^+)\beta_B\le(q+2d_a)\sigma_B+(q+0.02\,d_a)\beta_B .\qquad\square$$

## 6. Filling the free trees of a batch

**Lemma F.** *Let $N_B=1$ if $B$ is thin, and $N_B=1+C'An(\sigma_B+\beta_B)$ with a suitable absolute constant $C'$ if $B$ is fat. Then*
$$\int_{D_B}|f|^2\le\bigl(C_0(n+1)\bigr)^{2N_B-1}\,\frac{Cn^3}\mu\int_{A'_B}|f|^2 .$$

*Proof.* We fix a Borel function $f$ in its class. For $x\in D_B$ and $t\in[\frac{t_B}2,t_B]$ let $G_{x,t}$ be the set of all $l\in\mathbb Z$ that can be reached from $0$ by a chain $0=l_0,l_1,\dots,l_m=l$ with $|l_i-l_{i-1}|\le n$ and $x+l_it\in U_B$ for all $i$. (As $x\in D_B\subset U_B$, $0\in G_{x,t}$.)

*Claim.* For every $x\in D_B$ the set $T_x$ of all $t\in[\frac{t_B}2,t_B]$ with $|G_{x,t}|\le N_B$ and $G_{x,t}\subset[-2600n,2600n]$ has measure at least $\frac{t_B}4$.

*The claim gives the lemma.* The set of all $(x,t)$ with $t\in T_x$ is Borel: $U_B$ is a finite union of closed arcs, and whether $t\in T_x$ depends only on which of the points $x+lt$, $|l|\le2601n$, lie in $U_B$. Fix $t$ and let $P_t=\{x\in D_B:t\in T_x\}$. Let $x\in P_t$ and $G=G_{x,t}$. If $l\in\partial G$, then $x+lt\notin U_B$, since otherwise $l\in G$; so $x+lt\in A'_B$. All $l\in W\cup\partial G$ satisfy $|l|\le2601n$. Lemma 1 for $u_l=f(x+lt)$ and $a=a^{(t)}$ gives for almost all $x\in P_t$
$$|f(x)|^2\le\bigl(C_0(n+1)\bigr)^{2N_B-1}\sum_{|l|\le2601n}\Bigl(|g_t(x+lt)|^2+(n+1)\mathbf 1_{A'_B}(x+lt)|f(x+lt)|^2\Bigr).$$
We integrate over $x\in P_t$. Translations preserve the measure, so by (5.2)
$$\int_{P_t}|f|^2\le\bigl(C_0(n+1)\bigr)^{2N_B-1}(5202n+1)\Bigl(\frac{4(n+1)}\mu+n+1\Bigr)\int_{A'_B}|f|^2=:K\int_{A'_B}|f|^2 .$$
$K$ does not depend on $t$. (So no measurable choice of $a^{(t)}$ is needed.) By Fubini's theorem $\frac{t_B}4\int_{D_B}|f|^2\le\int_{t_B/2}^{t_B}\int_{P_t}|f|^2\,dx\,dt\le\frac{t_B}2K\int_{A'_B}|f|^2$.

*Proof of the claim, $B$ thin.* Let $x\in D(h)$, $h$ a free hole of $B$, and $\ell=nt_B=\frac{d_a}{1000A}\le\frac{d_a}{800A}=\frac14\varepsilon d_a$. With $S$ from Lemma M, by (D4),
$$|S|\le d_a(2.01+0.03\cdot16.4)\frac{c_2}{An}\le2.51\,c_2C_1t_B\le0.101\,t_B .$$
By Lemma T the set of $t\in[\frac{t_B}2,t_B]$ for which $lt\in S$ for some $l\ne0$ has measure at most $0.172\,t_B\le\frac{t_B}4$. For all other $t$ and $0<|l|\le n$ we have $|lt|\le\ell$ and $lt\notin S$, so $x+lt\notin U_B$. Hence $G_{x,t}=\{0\}$.

*Proof of the claim, $B$ fat.* Let $x\in D(h)$, $h$ a free hole of $B$, and $\ell=\frac14\varepsilon d_a=\frac{d_a}{800A}$.

(1) *$|l|t\le\ell$ for all $l\in G_{x,t}$ and all $t\in[\frac{t_B}2,t_B]$.* Suppose not. Then there is a chain as above with $|l_i|t\le\ell$ for $i<m$ and $|l_m|t>\ell$; let $l_m>0$ (the other case is symmetric). Let $s\in[0,\ell]$ and let $i$ be the first index with $l_it>s$. Then $1\le i\le m$ and $l_{i-1}t\le s<l_it\le l_{i-1}t+nt_B$. As $i-1<m$, $l_{i-1}t\in S$ with $S$ from Lemma M, so $x+l_{i-1}t$ has distance at most $1.2\,\varepsilon d_B^+$ from a hole $h'$ of $B$. So $\operatorname{dist}(x+s,h')\le r:=nt_B+1.2\,\varepsilon d_B^+$. Hence the arc $x+[0,\ell]$ is covered by the closed $r$-neighbourhoods of the holes of $B$ whose distance from this arc is at most $r$. There are at most $\frac{\ell+2r}{d_j}+2$ such holes of scale $j$. By (2.2)
$$\ell\le\sum_{j\in B}\Bigl(\frac{\ell+2r}{d_j}+2\Bigr)(\rho_jd_j+2r)\le(\ell+2r)\sigma_B+2d_a\sigma_B+\frac{4r}{d_b}(\ell+2r)+4r|B| .$$
We estimate the right-hand side.
- $nt_B=\frac{d_a}{C_1\Theta A}=\frac{200}{1000\cdot1024}\varepsilon d_a\le0.0002\,\varepsilon d_a$ and $1.2\,\varepsilon d_B^+\le0.0012\,\varepsilon d_a$. So $r\le0.0014\,\varepsilon d_a$ and $\ell+2r\le1.02\,\ell$.
- $\sigma_B\le\frac{10^{-4}}A$ by (3.3), so $(\ell+2r)\sigma_B\le0.001\,\ell$ and $2d_a\sigma_B\le2\cdot10^{-4}\frac{d_a}A=0.16\,\ell$.
- $\frac r{d_b}\le\frac1{1000A}+0.6\,\varepsilon=0.8\,\varepsilon\le0.004$ as in (iii) above, so the third term is at most $0.02\,\ell$.
- $4r|B|\le4\cdot1.2\,\varepsilon\cdot0.01\,d_a+40\,nt_B\le(0.048+0.008)\varepsilon d_a\le0.23\,\ell$ by (3.2) and $|B|\le10$.

The sum is at most $0.42\,\ell<\ell$, a contradiction.

(2) *Number of positions.* By (1) $|G_{x,t}|\le1+\#\{l\ne0:lt\in S\}$. By Lemma T and Chebyshev's inequality the set of all $t\in[\frac{t_B}2,t_B]$ with $\#\{l\ne0:lt\in S\}>6.8\,\frac{|S|}{t_B}$ has measure at most $\frac{t_B}4$ (if $|S|=0$, Lemma T gives $\#\{\dots\}=0$ for almost all $t$). For all other $t$, by Lemma M and $d_a=C_1\Theta An\,t_B$,
$$|G_{x,t}|\le1+6.8\,C_1\Theta An(2.01\,\sigma_B+0.03\,\beta_B)\le N_B ,$$
and by (1) $|l|\le\frac{2\ell}{t_B}=\frac{C_1\Theta n}{400}=2560\,n$ for all $l\in G_{x,t}$. $\square$

## 7. End of the proof of Theorem X

We may assume $f\ne0$. By (5.1) and Lemma F, for every batch $B\ge1$
$$\int_{A'_{B^-}}|f|^2\le\Bigl[1+\bigl(C_0(n+1)\bigr)^{2N_B-1}\frac{Cn^3}\mu\Bigr]\int_{A'_B}|f|^2 .$$
As $n+1\le\frac{9R}\mu$ and $\frac1\mu\le\frac R\mu$, the logarithm of the bracket is at most $CN_B\log\frac{2R}\mu$. We multiply over all batches, starting with the finest one, for which $A'_B=E$. By (3.1) and (D4)
$$\log\frac{\int_{A'_0}|f|^2}{\int_E|f|^2}\le C\log\frac{2R}\mu\cdot\Bigl(\#\{\text{batches}\}+C'An\sum_B(\sigma_B+\beta_B)\Bigr)\le C\log\frac{2R}\mu\cdot\Bigl(1+An\sum_j\rho_j\Bigr).$$
If $Md_1=1$, then $A'_0=\mathbb T$. If $Md_1<1$, then by (D1) for batch $0$ the set $U_0=D(Y_0)$ lies in the closed $1.2\,\varepsilon d_1$-neighbourhood of $Y_0$. So $A'_0$ contains an arc $J$ with $|J|\ge|I|-2.4\,\varepsilon d_1\ge\frac\mu2$, and $\|f\|^2\le e^{CR/\mu}\int_J|f|^2$ by (F3). As $n\le\frac{8R}\mu$ and $\log\frac{2R}\mu\le\frac{2R}\mu$,
$$\log C(E,\Lambda)\le C\frac R\mu+C\log\frac{2R}\mu\Bigl(1+\frac{8AR}\mu\sum_j\rho_j\Bigr)\le C\frac R\mu\Bigl(1+A\sum_j\rho_j\cdot\log\frac{2R}\mu\Bigr).\qquad\square$$

## 8. Proofs of the corollaries

*Corollary X1.* The holes of scale $d_j$ have total measure at most $\rho_j|I|$. So $|E|\ge\frac12|I|$, $A\le2$ and $\rho_j\le\frac{c_0}2\le\frac{c_0}A$. Theorem X gives both claims.

*Corollary X2, every placement.* Let $R=\frac{n\mu}8\ge1$. Then $R(\Lambda)\le R$, $\frac R\mu=\frac n8$ and $\sum_j\rho_j\le K$. If $n+1\ge\frac A{c_0}$, then $\rho_j\le\frac{c_0}A$, and Theorem X gives $\log C(E,\Lambda)\le Cn(1+AK\log(2n))$. If $n+1<\frac A{c_0}$, the general bound $\log C(E,\Lambda)\le C\frac{R^2}{\mu^2}$ (sheet N133) gives $\log C(E,\Lambda)\le Cn^2\le\frac C{c_0}An$.

*Corollary X2, random positions.* It is enough to show
$$\mathbb P\bigl(|E|<\tfrac16|I|\bigr)\le\frac{13\,d_1}{(n+1)^2|I|}.\tag{P}$$
Indeed, if $|E|\ge\frac16|I|$, then $A\le6$, $n\mu\ge\frac{n|I|}6\ge8$, $d_1\le\frac{|I|}{24}\le\frac\mu4$, and the first part with $K=1$ applies.

Let $X_j$ be the measure of $I$ without the holes of the scales $d_1,\dots,d_j$, $X_0=|I|$, and let $\mathcal F_j$ be the $\sigma$-algebra generated by the positions of these holes. Given $\mathcal F_{j-1}$, a point of $I$ is covered by the hole of its $d_j$-cell with probability at most $\frac{\rho_j}{1-\rho_j}\le\frac1n$. So $\mathbb E[X_j|\mathcal F_{j-1}]\ge(1-\frac1n)X_{j-1}$, and with $D_j=X_j-\mathbb E[X_j|\mathcal F_{j-1}]$ we get by induction
$$X_L\ge\Bigl(1-\frac1n\Bigr)^L|I|+S,\qquad S=\sum_{j=1}^L\Bigl(1-\frac1n\Bigr)^{L-j}D_j .$$
Given $\mathcal F_{j-1}$, the measures removed by the holes in the $\frac{|I|}{d_j}$ cells of length $d_j$ are independent and lie in $[0,\rho_jd_j]$. So $\mathbb ED_j^2\le\frac{|I|}{d_j}\cdot\frac{(\rho_jd_j)^2}4\le\frac{|I|d_j}{4(n+1)^2}$. The $D_j$ are orthogonal and $\sum_jd_j\le2d_1$, so $\mathbb ES^2\le\frac{|I|d_1}{2(n+1)^2}$. As $L\le n$ and $n\ge63$, $(1-\frac1n)^L\ge(1-\frac1{63})^{63}\ge0.3649$. So $X_L<\frac16|I|$ implies $S<-0.198\,|I|$, which by Chebyshev's inequality has probability at most $\frac{|I|d_1}{2(n+1)^2(0.198)^2|I|^2}\le\frac{13\,d_1}{(n+1)^2|I|}$. $\square$

## 9. Why the ratios do not matter, and what stays open

In 4.3 of `constructor_A2.md` the whole neighbourhood of length about $d_B^+$ of a hole counts as unknown. This gives the term $\sum_j1/Q_j$. Here only the holes that are attached to it count, directly or through other holes. By (D2) they fill at most the fraction $\beta_B$ of the length $d_B^+$, and $\sum_B\beta_B\le5.5\sum_j\rho_j$.

Problem 8.4 asks whether $\log C(E,\Lambda)=o(n^2)$ for $L\asymp n$ levels of holes of relative size $\frac1{n+1}$ at random positions, with high probability and uniformly in the ratio $Q$ and in $\Lambda$. Corollary X2 gives $O(n\log n)$. Not covered: holes of relative size larger than $\frac{c_0}A$ at many scales with bounded ratios. $\beta^*$ is not determined; $1\le\beta^*\le2$ is unchanged.

## 10. Steps to attack

1. (D2): the number of children of a component (deleted holes, holes that meet the parent), and the recursion for $\nu_i$ for batches with many scales.
2. (D4) for a thin batch that is followed by fat batches. This is the reason for the weights $w_j$.
3. Lemma R (ii): only $n|D(h')|$ is used; for this the *attached* holes must be counted by (D2), not by their hull.
4. Lemma F (1): the covering argument. It uses $\rho_j\le\frac{c_0}A$ and $|B|\le10$, $d_a\le\Theta d_b$ for fat batches.
5. The claim in Lemma F for thin batches: Lemma T is applied to the set $S$, not to single arcs.

## Note after the check (22 December 2026, 12:33 PT)

Added by the recorder; the text above is unchanged (md5 of the checked version `9c8cdadfd6406e4dab5c358c9add009a`). The status line at the top is outdated: a second reader found another proof of Theorem X before he read this one, then checked this proof line by line, and found it VALID without a fix, with both corollaries (`check_theorem_X.md`).

1. *The hypothesis $d_1\le\frac\mu4$ is not needed in Theorem X* (his remark, verified by the recorder). It is used in two places only. In Lemma R (i) one has $d_a\le d_1\le|I|=A\mu$ in its place; then the measure is at most $\frac{2.02\cdot10^{-3}}Ad_1\le0.0021\,\mu$ for $a=1$ and at most $\frac{2.02\cdot10^{-3}}A(\frac12|I|+|I|)\le0.0031\,\mu$ for $a\ge2$. In Section 7, $|J|\ge|I|-2.4\,\varepsilon d_1\ge(1-\frac{2.4}{200})|I|\ge0.988\,|I|\ge\frac\mu2$. So in Corollary X2 the conditions $d_1\le\frac\mu4$ and $d_1\le|I|/24$ can be dropped as well, and the exceptional probability is at most $\frac{13}{(n+1)^2}$.
2. *More than $n$ scales.* Let $n\ge63$, $K\ge1$ and $L\le Kn$. Then $(1-\frac1n)^L\ge0.3649^K\ge3^{-K}$, and the bound for $\mathbb ES^2$ in the proof of (P) does not depend on $L$. So $\mathbb P\bigl(|E|<\frac12\,3^{-K}|I|\bigr)\le\frac{2\cdot9^K\,d_1}{(n+1)^2|I|}\le\frac{2\cdot9^K}{(n+1)^2}$; outside this event $A\le2\cdot3^K$.
3. *Corollary X2 in the form that is used on the sheet.* Let $K\ge1$, $L\le Kn$, $\rho_j\le\frac1{n+1}$, $1\le R\le Kn\mu$ and $R(\Lambda)\le R$. Then $\log C(E,\Lambda)\le CK^2A\,n\log(2Kn)$ for every placement and all integer ratios $\ge2$. Indeed $\frac R\mu\le Kn$ and $\sum_j\rho_j\le K$. If $n+1\ge\frac A{c_0}$, Theorem X gives $CKn(1+AK\log(2Kn))$. Otherwise the general bound gives $C\frac{R^2}{\mu^2}\le CK^2n^2\le\frac C{c_0}K^2An$. The case $n=\lfloor8R/\mu\rfloor$ of the paper is contained, with $K=1$ for $R$, since there $R<\frac{(n+1)\mu}8\le n\mu$. No condition on $d_1$ or $|I|$ is needed.
