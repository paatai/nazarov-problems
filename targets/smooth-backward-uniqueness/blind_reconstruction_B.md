# Blind reconstruction B — `smooth-backward-uniqueness` (N181), second pass

**Role.** Blind reconstructor, **level 1**: I was given only the original hypotheses and the claimed conclusions of H1–H3
(no statements of key lemmas).

**What I read.** `targets/ROLES.md`; the published first-pass paper `paper/smooth-backward-uniqueness/main.tex` (setting,
(NZhyp), weak solutions, Theorem A and its full proof, Lemmas 2.2–2.6, 3.1–3.3, Corollary B, Lemma 4.1); the statement of the
Denjoy–Carleman theorem in Rudin, *Real and Complex Analysis*, 3rd ed., §19.6 (the classes $C\{M_n\}$), Definition 19.8
(quasi-analyticity) and Theorem 19.11 (wording checked against the text).

**What I did not read.** `constructor_B.md`, `audit_hostile_B.md`, `code_B/`. I did not open `NOTE.md` or `AUDIT.md` at all,
so as not to see their second-pass parts, and I did not read the first-pass constructor or audit files. So the comparison with
the second-pass written proof is left to the coordinator; Section 5 lists the points where the two should be compared.

**Scratch code.** `code_blind_B/` (small scripts, run single-core at `nice -n 10`). Numerics are evidence only and are not used
in any proof.

## Verdicts (summary)

| Statement | Verdict | Key idea |
|---|---|---|
| H1 | **VALID** | The paper's proof of Theorem A goes through after normalising by $M_k$ instead of $k!$. The only new input is a counting inequality for log-convex sequences (Lemma C): the extra factor $\sqrt{M_{a+1}/M_a}$ that each pointwise factor costs is absorbed, at the price $\mu_2^{(l-1)/2}$ per term with $l$ factors. |
| H2 | **VALID** | Apply H1 to both solutions. Substitute $t=e^s$, so that the Euler operator $t\,d/dt$ turns the scale-invariant bounds $t^{-k}$ into bounds that are uniform on all of $\mathbb R$. Then apply Rudin's Theorem 19.11 on $\mathbb R$ to $g(s)=\langle x_1(e^s)-x_2(e^s),h\rangle$ with $N_k=\sqrt{M_kM_{k+1}}$. The class $C\{N_k\}$ is quasi-analytic whenever $C\{M_k\}$ is. |
| H3 | **VALID** (with a normalisation) | $M_1=\log(1+e)\neq1$, so H1 is applied to $\widetilde M_l=M_l/M_1^l$ and $\widetilde\rho=\rho/M_1$, which describe the same nonlinearities. $m_l=(\log(l+e))^l$ is log-convex because $x\log\log(x+e)$ is convex. $\sum M_{l-1}/M_l\asymp\sum 1/(l\log l)=\infty$. An explicit $f\in C\{M\}$ that is not real-analytic shows that the class is strictly larger. |

---

## 0. Setting and notation

As in the paper: $\mathbb H$ is a real separable Hilbert space and $A$ is bounded and self-adjoint. $\mathcal G\in C^\infty(\mathbb H;\mathbb H)$
satisfies (NZhyp): $\mathcal G(0)=0$, $\gamma:=\sup_z\|D\mathcal G(z)\|\le\frac14$, and $\sup_z\|D^l\mathcal G(z)\|<\infty$ for $l\ge2$. Put
$K:=\frac{1+\gamma}{1-\gamma}\in[1,\frac53]$ and $\zeta:=\sum_{n\ge1}n^{-3/2}=2.6123\ldots$ A bounded weak $L^2_{\rm loc}$ solution $x$ of
$\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ is identified with its $C^\infty$ representative (paper, Theorem 2.1 = [NZ, Thm 1.3]). Put
$\varepsilon:=\|x\|_{L^\infty}$, $z_k:=x^{(k)}$, $I_k(t):=\int_t^\infty\|z_k\|^2$, and let
$R_k:=\frac{d^k}{dt^k}\mathcal G(x)-D\mathcal G(x)z_k$ be the remainders. Then $R_1=0$, and by Faà di Bruno (paper, Lemma 2.3 and (2.2)),
$$\frac{R_k}{k!}=\sum_{l=2}^k\frac1{l!}\sum_{a\in{\rm Comp}(k,l)}D^l\mathcal G(x)[c_{a_1},\dots,c_{a_l}],\qquad c_j:=\frac{z_j}{j!}.$$
Moreover $Az_1=-x+\mathcal G(x)$ and $Az_{k+1}=-z_k+D\mathcal G(x)z_k+R_k$ for $k\ge1$ (paper, (2.3)).

**Sequences.** $M_0=M_1=1$ and $m_l:=M_l/l!$ is log-convex (strongly log-convex $M$). Put $\mu_n:=m_n/m_{n-1}$ for $n\ge1$. Then:

* $\mu_1=m_1/m_0=1$ and $(\mu_n)$ is nondecreasing (log-convexity of $m$). Hence $\mu_n\ge1$, $m_n=\mu_1\cdots\mu_n$ is nondecreasing,
  $m_n\ge1$, and $M_n\ge n!$.
* $M_2=2\mu_2\ge2$, and $M_{a+1}/M_a=(a+1)\mu_{a+1}$.
* $M$ itself is log-convex: $M_n/M_{n-1}=n\mu_n$ is nondecreasing.
* $m_im_j\le m_{i+j}$ (because $m_i=\mu_1\cdots\mu_i\le\mu_{j+1}\cdots\mu_{j+i}$). This is not needed below.

## 1. A counting lemma for strongly log-convex sequences

**Lemma C.** Let $1=\mu_1\le\mu_2\le\mu_3\le\cdots$ and $m_n:=\mu_1\cdots\mu_n$, with $m_0=1$. Let $j\ge2$, $2\le l\le j$, $a\in{\rm Comp}(j,l)$,
and let $i_*$ be an index with $a_{i_*}=\max_ia_i$. Then

1. $\displaystyle m_l\prod_{i=1}^lm_{a_i}\le m_j$;
2. $\displaystyle m_l\prod_{i=1}^lm_{a_i}\prod_{i\ne i_*}\mu_{a_i+1}\le\mu_2^{\,l-1}m_j$;
3. $\displaystyle m_l\prod_{i=1}^lm_{a_i}\prod_{i\ne i_*}\mu_{a_i+1}^{1/2}\le\mu_2^{(l-1)/2}m_j$.

*Proof.* Part (3) is the geometric mean of (1) and (2), so it suffices to prove (1) and (2). Since $\mu_1=1$, we have
$m_n=\prod_{r\in[2,n]}\mu_r$, where $[2,n]:=\{2,\dots,n\}$ (empty if $n<2$). So each side of (1) and (2) is
$\prod_{u\in U}\mu_u$ for a finite multiset $U$ of integers $\ge2$.

*Matching principle.* Let $U,V$ be finite multisets of integers $\ge2$ with $|U|=|V|$, and suppose that
$U_n:=\#\{u\in U:u\ge n\}\le V_n:=\#\{v\in V:v\ge n\}$ for every $n\ge3$. Then $\prod_U\mu_u\le\prod_V\mu_v$.
To see this, list $U$ as $u_1\ge u_2\ge\cdots$ and $V$ as $v_1\ge v_2\ge\cdots$. If $u_r>v_r$ for some $r$, put $n:=u_r\ge3$. Then
$U_n\ge r$, while $V_n\le r-1$ because $v_r<n$; this is a contradiction. So $u_r\le v_r$ for every $r$, and $\mu$ is nondecreasing.

*Proof of (2).* Here $U=[2,l]\uplus\biguplus_i[2,a_i]\uplus\{a_i+1:i\ne i_*\}$ and $V=[2,j]\uplus\{2\}^{(l-1)}$, so
$|U|=(l-1)+(j-l)+(l-1)=j+l-2=|V|$. Every $u\in U$ is at most $j$: indeed $l\le j$ and $a_i\le j-1$, and for $i\ne i_*$ we have
$a_i\le j/2$, hence $a_i+1\le j$. So for $n>j$ we have $U_n=0$. Fix $3\le n\le j$; then $V_n=j-n+1$. Put $p:=\#\{i:a_i\ge n\}$ and
$q:=\#\{i\ne i_*:a_i=n-1\}$. Then
$$U_n=(l-n+1)_++\sum_i(a_i-n+1)_++\#\{i\ne i_*:a_i\ge n-1\}.$$

* Case $p\ge1$. Then $a_{i_*}\ge n$, so $\#\{i\ne i_*:a_i\ge n-1\}=p-1+q$. The entries not counted in $p$ are $q$ entries equal to
  $n-1$ and $l-p-q$ entries $\ge1$, so $\sum_{a_i\ge n}a_i\le j-q(n-1)-(l-p-q)$. Hence
  $$U_n\le(l-n+1)_++j-l-1-(p+q)(n-3).$$
  If $l\ge n-1$, this gives $U_n\le j-n<V_n$. If $l\le n-2$, it gives $U_n\le j-l-1-(n-3)\le j-n$, using $l\ge2$ and $p\ge1$.
* Case $p=0$. Then $\sum_i(a_i-n+1)_+=0$ and $U_n=(l-n+1)_++q$. If $q=0$, then $U_n\le j-n+1$ because $l\le j$. If $q\ge1$, then
  $a_{i_*}=n-1$, so at least $q+1$ entries equal $n-1$ and $j\ge(q+1)(n-1)+(l-q-1)$. If $l\ge n-1$, then
  $V_n-U_n=j-l-q\ge q(n-3)+n-2>0$. If $l\le n-2$, then $V_n-U_n=j-n+1-q\ge q(n-3)+l-1>0$.

So $U_n\le V_n$ for all $n\ge3$, and the matching principle gives (2).

*Proof of (1).* Here $U'=[2,l]\uplus\biguplus_i[2,a_i]$ and $V'=[2,j]$, so $|U'|=j-1=|V'|$. For $3\le n\le j$ and
$p:=\#\{i:a_i\ge n\}\ge1$, we get $U'_n\le(l-n+1)_++j-l-p(n-2)$, which is at most $j-n+1$ in both cases $l\ge n-1$ and $l\le n-2$.
If $p=0$, then $U'_n=(l-n+1)_+\le j-n+1$. For $n>j$, $U'_n=0$. $\square$

*Remarks.* (i) Equality holds in (1) and (2) for $a=(1,\dots,1)$ ($l=j$). So the factor $\mu_2^{l-1}$ in (2) cannot be
improved, and it is the reason why $Q$ in H1 depends on $M_2=2\mu_2$. (ii) Part (2) puts the extra factor only on the
non-maximal entries. This matches the proof of the paper's Lemma 3.2, where the factor with the largest index is taken in $L^2$
and the other factors pointwise. (iii) `code_blind_B/check_lemmaC.py` checks (1)–(3) exhaustively over all compositions with
$j\le13$, for 100 random nondecreasing $\mu$ with $\mu_1=1$ (with uniform increments, sparse jumps, a large first jump, and a late
step), for the Gevrey sequences $\mu_n=n^p$, and for the normalised H3 sequence. The largest value of
$\log(\text{LHS}/\text{RHS})$ is $\le 7\cdot10^{-15}$, which is rounding, and it is attained at $a=(1,\dots,1)$.

## 2. Proof of H1

**Precise form proved.** Under the hypotheses of H1, put
$$Q:=40+6400\,\zeta^2K^2M_2\Big(\frac{\varepsilon}{\rho}\Big)^2\Big(1+\frac{C_{\mathcal G}}{\rho}\Big)^2 .$$
Then, for all $t>0$ and $k\ge1$,
$$\|x^{(k)}(t)\|\le\frac{\sqrt2\,\varepsilon K\,Q^{k-\frac12}}{k(k+1)}\sqrt{M_kM_{k+1}}\;t^{-k}\;\le\;\sqrt2K\,\varepsilon\,Q^{k}\sqrt{M_kM_{k+1}}\;t^{-k},
\qquad\Big(\int_t^\infty\|x^{(k)}\|^2\Big)^{1/2}\le\varepsilon K\,Q^{k-1}k^{-2}M_k\,t^{-k+\frac12}.$$
We may assume $\varepsilon>0$, since otherwise $x=0$. So $Q$ depends only on $\varepsilon/\rho$, $C_{\mathcal G}/\rho$, $\gamma$ (through
$K$) and $M_2$, and $C=\sqrt2K$. For $M_l=l!$ we have $M_2=2$; then
$Q$ is exactly the paper's (1.5), and since $\sqrt{k!(k+1)!}/(k(k+1))=k!\,k^{-1}(k+1)^{-1/2}$, the bound is exactly the paper's bound
before its final simplification $a^{-1}(a+1)^{-1/2}\le a^{-3/2}$.

### 2.1 Ingredients used verbatim from the paper

None of the following uses the analytic hypothesis (1.4), and I re-checked each proof line by line.

* Lemma 2.2. $x(t)\in\overline B$ and $\|x(t)\|\le\varepsilon$ for every $t>0$, and (2.3) holds at every $t$. On $[t_0,\infty)$ each $z_k$ is
  bounded and square integrable, with $z_k(T)\to0$ as $T\to\infty$. Each $R_k$ is continuous, bounded and square integrable on
  $[t_0,\infty)$ (this uses only the global bounds in (NZhyp)).
* Lemma 2.5 (energy inequality at level $k$). For $k\ge1$ and $0<t_0\le t''<t$,
  $(1-\gamma)^2I_k(t)\le\int_{t''}^\infty\|R_k\|^2+(t-t'')^{-2}\int_{t''}^t\|Az_k\|^2$. The proof uses
  $F=\langle Az_k,z_k\rangle$, $F'=2\langle Az_{k+1},z_k\rangle\le-(1-\gamma)\|z_k\|^2+\|R_k\|^2/(1-\gamma)$ and Lemma 2.4; the sign of $A$
  is never used.
* Lemma 2.6. $\|z_a(t)\|^2\le2I_a(t)^{1/2}I_{a+1}(t)^{1/2}$.
* Lemma 3.1. $\sum_{a\in{\rm Comp}(j,l)}a_{i_*(a)}^{-2}\prod_{i\ne i_*(a)}a_i^{-3/2}\le l^3\zeta^{l-1}j^{-2}$.
* Three elementary facts. First, $(k/(k-1))^{2k-1}$ is decreasing in $k\ge2$ with value $8\le2e^2$ at $k=2$. Second,
  $(k/(k-1))^{2k-3}$ is increasing with limit $e^2$. (I re-derived both series expansions in $y=1/k$:
  $2+\sum_{n\ge2}\frac{n-1}{n(n+1)}y^n$ and $2-2y-\sum_{n\ge2}\frac{n+3}{n(n+1)}y^n$.) Third,
  $\sum_{l\ge2}l^3x^{l-2}=((1+4x+x^2)(1-x)^{-4}-1)/x=9.9716\ldots$ at $x=\frac1{16}$, so $\sum_{l\ge2}l^3\theta^{l-1}\le10\theta$ for
  $0\le\theta\le\frac1{16}$.

### 2.2 Normalised quantities and the pointwise bound

Fix $t_0>0$, and for $t,\tau>t_0$ write $s:=t-t_0$ and $u:=\tau-t_0$. Put
$$\iota_k(t):=\frac{I_k(t)^{1/2}}{M_k},\qquad r_j(\tau):=\frac1{M_j}\Big(\int_\tau^\infty\|R_j\|^2\Big)^{1/2},\qquad b_k:=\varepsilon KQ^{k-1}k^{-2},\qquad
p_a:=\big(2(a+1)b_ab_{a+1}\big)^{1/2}=\frac{\sqrt2\,\varepsilon K\,Q^{a-\frac12}}{a\sqrt{a+1}}\le\sqrt2\,\varepsilon K\,Q^{a-\frac12}a^{-3/2}.$$
All of these are finite by Lemma 2.2. Compared with the paper, $M_k$ replaces $k!$ in $\iota_k$ and in $r_j$, while $b_k$ and
$p_a$ are the same (the paper calls $p_a$ "$m_a$"). For $k\ge1$ consider the statement

$(H_k)$: $\iota_k(t)\le b_k\,s^{-k+\frac12}$ for all $t>t_0$.

**Pointwise bound $(P_a)$.** If $(H_a)$ and $(H_{a+1})$ hold, then for $\sigma\ge\tau>t_0$,
$$\|z_a(\sigma)\|\le M_a\,\mu_{a+1}^{1/2}\,p_a\,(\sigma-t_0)^{-a}\le M_a\,\mu_{a+1}^{1/2}\,p_a\,u^{-a}.$$
*Proof.* By Lemma 2.6, $\|z_a(\sigma)\|^2\le2I_a^{1/2}I_{a+1}^{1/2}=2M_aM_{a+1}\iota_a(\sigma)\iota_{a+1}(\sigma)\le2M_aM_{a+1}b_ab_{a+1}(\sigma-t_0)^{-2a}$.
Since $M_{a+1}=(a+1)\mu_{a+1}M_a$, we have $2M_aM_{a+1}b_ab_{a+1}=M_a^2\mu_{a+1}p_a^2$. $\square$

The factor $\mu_{a+1}^{1/2}$ is the only respect in which these pointwise bounds are worse than in the analytic case, where
$\mu\equiv1$.

### 2.3 The case $k=1$

Since $R_1=0$, Lemma 2.5 with $t''=t_0$ gives $(1-\gamma)^2I_1(t)\le s^{-2}\int_{t_0}^t\|Az_1\|^2\le s^{-2}(1+\gamma)^2\varepsilon^2s$. Here we used
$\|Az_1\|=\|-x+\mathcal G(x)\|\le(1+\gamma)\|x\|\le(1+\gamma)\varepsilon$, by the mean value inequality and $\mathcal G(0)=0$. Since
$M_1=1$, we have $\iota_1=I_1^{1/2}$, so $\iota_1(t)\le K\varepsilon s^{-1/2}=b_1s^{-1/2}$. This is $(H_1)$.

### 2.4 The nonlinear remainder (the $M$-version of the paper's Lemma 3.2)

Put
$$\theta_M:=\frac{\sqrt{M_2}\,\zeta\,\varepsilon K}{\rho\sqrt Q}=\sqrt{\mu_2}\,\theta_{\rm paper},\qquad\eta_M:=\frac{10\,\theta_MC_{\mathcal G}}{\rho}.$$

**Lemma $R_M$.** Let $j\ge2$ and $\tau>t_0$, and suppose that $\theta_M\le\frac1{16}$. Assume $(H_a)$ for every $a\le j-1$ and $(P_a)$
for every $a\le j/2$. Then $r_j(\tau)\le\eta_M\,b_j\,u^{-j+\frac12}$.

*Proof.* For $\sigma>t_0$ we have $x(\sigma)\in\overline B$, so $\|D^l\mathcal G(x(\sigma))\|/l!\le C_{\mathcal G}m_l\rho^{-l}$ for $l\ge2$. Since
$\|c_a\|=\|z_a\|/a!=m_a\|z_a\|/M_a$, the formula for $R_j$ in Section 0 gives
$$\frac{\|R_j(\sigma)\|}{M_j}=\frac1{m_j}\frac{\|R_j(\sigma)\|}{j!}\le\frac{C_{\mathcal G}}{m_j}\sum_{l=2}^j\rho^{-l}\sum_{a\in{\rm Comp}(j,l)}
\Big(m_l\prod_{i=1}^lm_{a_i}\Big)\prod_{i=1}^l\frac{\|z_{a_i}(\sigma)\|}{M_{a_i}} .$$
Fix $a\in{\rm Comp}(j,l)$ with $l\ge2$, and let $i_*=i_*(a)$ be the smallest index of a maximal entry. Then $a_{i_*}\le j-1$, and
$a_i\le\min\{a_{i_*},j-a_{i_*}\}\le j/2$ for $i\ne i_*$. Take the $L^2(\tau,\infty)$ norm of the factor with index $i_*$, which after
normalisation is $\iota_{a_{i_*}}(\tau)$, and the sup norm on $[\tau,\infty)$ of the other factors. By $(H_{a_{i_*}})$ and $(P_{a_i})$,
$$\Big\|\prod_i\frac{\|z_{a_i}\|}{M_{a_i}}\Big\|_{L^2(\tau,\infty)}\le\iota_{a_{i_*}}(\tau)\prod_{i\ne i_*}\sup_{\sigma\ge\tau}\frac{\|z_{a_i}(\sigma)\|}{M_{a_i}}
\le b_{a_{i_*}}\prod_{i\ne i_*}\big(\mu_{a_i+1}^{1/2}p_{a_i}\big)\cdot u^{-j+\frac12}.$$
Now multiply by $m_l\prod_im_{a_i}$ and use **Lemma C(3)**,
$m_l\prod_im_{a_i}\prod_{i\ne i_*}\mu_{a_i+1}^{1/2}\le\mu_2^{(l-1)/2}m_j$. The factor $m_j$ cancels, and the contribution of $a$
is at most $C_{\mathcal G}\rho^{-l}\mu_2^{(l-1)/2}\,b_{a_{i_*}}\prod_{i\ne i_*}p_{a_i}\,u^{-j+\frac12}$. As in the paper, using
$\sum_ia_i=j$,
$$b_{a_{i_*}}\prod_{i\ne i_*}p_{a_i}\le\varepsilon K(\sqrt2\,\varepsilon K)^{l-1}Q^{\,j-1-\frac{l-1}2}a_{i_*}^{-2}\prod_{i\ne i_*}a_i^{-3/2}
=b_j\,j^2\Big(\frac{\sqrt2\,\varepsilon K}{\sqrt Q}\Big)^{l-1}a_{i_*}^{-2}\prod_{i\ne i_*}a_i^{-3/2}.$$
Summing over $a$ with Lemma 3.1 and then over $l$, and using Minkowski's inequality in $L^2(\tau,\infty)$, we get
$$r_j(\tau)\le C_{\mathcal G}b_ju^{-j+\frac12}\sum_{l=2}^j\rho^{-l}\mu_2^{\frac{l-1}2}\Big(\frac{\sqrt2\,\varepsilon K}{\sqrt Q}\Big)^{l-1}l^3\zeta^{l-1}
=\frac{C_{\mathcal G}}{\rho}\,b_ju^{-j+\frac12}\sum_{l=2}^jl^3\theta_M^{\,l-1}\le\frac{10\,\theta_MC_{\mathcal G}}{\rho}\,b_ju^{-j+\frac12}. \qquad\square$$

### 2.5 Choice of $Q$

**Lemma $Q_M$.** The number $Q$ satisfies (Q1) $Q\ge40$; (Q2) $\theta_M\le\frac1{16}$; (Q3) $\eta_M\le\frac18$; and
(Q4) $Q\ge128\,M_2C_{\mathcal G}^2\varepsilon^2K^2/((1-\gamma)^2\rho^4)$.

*Proof.* (Q1) is clear. Since $\theta_M^2=M_2\zeta^2\varepsilon^2K^2/(\rho^2Q)$, (Q2) is equivalent to $Q\ge256\,M_2\zeta^2K^2\varepsilon^2/\rho^2$,
and (Q3) is equivalent to $Q\ge6400\,M_2\zeta^2K^2\varepsilon^2C_{\mathcal G}^2/\rho^4$. Both follow from the definition of $Q$, because
$(1+C_{\mathcal G}/\rho)^2\ge\max\{1,(C_{\mathcal G}/\rho)^2\}$. (Q4) follows from the inequality in (Q3), because
$6400\,\zeta^2>43000>128\cdot\frac{16}9\ge128(1-\gamma)^{-2}$. $\square$

(With $M_2=2$, all four conditions coincide with the paper's Lemma 3.3.)

### 2.6 The second derivative

Let $N:=\sup_{\sigma>t_0}(\sigma-t_0)^{3/2}\iota_2(\sigma)$. Then $N<\infty$, because $\iota_2$ is nonincreasing, $\iota_2(t_0)<\infty$, and
$I_2$ decays exponentially (Lemma 2.2(c)). Let $t>t_0$ and $t'':=t-s/2$. Since $R_1=0$, $Az_2=-(I-D\mathcal G(x))z_1$, so
$\|Az_2\|\le(1+\gamma)\|z_1\|$. Divide Lemma 2.5 at level $2$ by $M_2^2$, and use $I_1=\iota_1^2$ (since $M_1=1$) and $4/M_2^2\le1$
(since $M_2\ge2$):
$$(1-\gamma)^2\iota_2(t)^2\le r_2(t'')^2+\frac4{M_2^2}s^{-2}(1+\gamma)^2\iota_1(t'')^2\le r_2(t'')^2+s^{-2}(1+\gamma)^2\iota_1(t'')^2,\qquad\iota_1(t'')^2\le b_1^2(s/2)^{-1}.$$
Next, $R_2=D^2\mathcal G(x)[z_1,z_1]$ and $\|D^2\mathcal G(x)\|\le C_{\mathcal G}M_2\rho^{-2}$, so
$r_2(\tau)\le C_{\mathcal G}\rho^{-2}\big(\int_\tau^\infty\|z_1\|^4\big)^{1/2}\le C_{\mathcal G}\rho^{-2}\sup_{\sigma\ge\tau}\|z_1(\sigma)\|\,\iota_1(\tau)$. By
Lemma 2.6, $(H_1)$ and the definition of $N$,
$$\|z_1(\sigma)\|^2\le2I_1^{1/2}I_2^{1/2}=2M_2\,\iota_1(\sigma)\iota_2(\sigma)\le2M_2b_1N(\sigma-t_0)^{-2}=4\mu_2b_1N(\sigma-t_0)^{-2}.$$
Compared with the paper ($4b_1N$), this has an extra factor $\mu_2$. Hence $r_2(\tau)\le2\mu_2^{1/2}C_{\mathcal G}\rho^{-2}b_1^{3/2}N^{1/2}u^{-3/2}$,
and at $\tau=t''$, where $u=s/2$,
$$(1-\gamma)^2\iota_2(t)^2\le\big(32\,\mu_2C_{\mathcal G}^2\rho^{-4}b_1^3N+2(1+\gamma)^2b_1^2\big)s^{-3}.$$
Multiplying by $s^3$ and taking the supremum over $t>t_0$ gives $(1-\gamma)^2N^2\le\alpha N+\beta$, with
$\alpha:=32\mu_2C_{\mathcal G}^2\rho^{-4}b_1^3$ and $\beta:=2(1+\gamma)^2b_1^2$. Since $N<\infty$, it follows that
$$N\le\frac{\alpha}{(1-\gamma)^2}+\frac{\beta^{1/2}}{1-\gamma}=32\,\varepsilon K\cdot\frac{\mu_2C_{\mathcal G}^2\varepsilon^2K^2}{(1-\gamma)^2\rho^4}+\sqrt2\,\varepsilon K^2 .$$
By (Q4), the first term is at most $32\varepsilon KQ/256=\varepsilon KQ/8$. By (Q1) and $K\le\frac53$, we have $8\sqrt2K<19<Q$, so the
second term is at most $\varepsilon KQ/8$. Hence $N\le\varepsilon KQ/4=b_2$, which is $(H_2)$.

### 2.7 Higher derivatives

Let $k\ge3$ and assume $(H_a)$ for all $a\le k-1$. Let $t>t_0$, $t'':=t-s/k$, and $s'':=t''-t_0=s(k-1)/k$. By (2.3) at level $k-1$,
$\|Az_k\|^2\le2(1+\gamma)^2\|z_{k-1}\|^2+2\|R_{k-1}\|^2$. Dividing Lemma 2.5 at level $k$ by $M_k^2$ gives
$$(1-\gamma)^2\iota_k(t)^2\le r_k(t'')^2+2\,k^2s^{-2}\Big(\frac{M_{k-1}}{M_k}\Big)^2\big[(1+\gamma)^2\iota_{k-1}(t'')^2+r_{k-1}(t'')^2\big].$$
Now $kM_{k-1}/M_k=m_{k-1}/m_k=1/\mu_k\le1$; in the paper the corresponding factor $k(k-1)!/k!$ equals $1$. So we obtain exactly the
paper's (3.5):
$(1-\gamma)^2\iota_k(t)^2\le r_k(t'')^2+2s^{-2}[(1+\gamma)^2\iota_{k-1}(t'')^2+r_{k-1}(t'')^2]$.

Lemma $R_M$ applies to $r_k$ and to $r_{k-1}$. Indeed, $\theta_M\le\frac1{16}$ by (Q2), and $(H_a)$ for $a\le k-1$ is assumed. Moreover,
$(P_a)$ for $a\le k/2$ needs $(H_a)$ and $(H_{a+1})$ for $a\le\lfloor k/2\rfloor$, and $\lfloor k/2\rfloor+1\le k-1$ because $k\ge3$. Hence
$r_k(t'')\le\eta_Mb_ks''^{-k+\frac12}$, $r_{k-1}(t'')\le\eta_Mb_{k-1}s''^{-k+\frac32}$ and $\iota_{k-1}(t'')\le b_{k-1}s''^{-k+\frac32}$. We also use
$s''^{-2k+1}\le2e^2s^{-2k+1}$, $s^{-2}s''^{-2k+3}\le e^2s^{-2k+1}$ and $b_{k-1}/b_k=k^2/((k-1)^2Q)\le4/Q$. Together these give
$$(1-\gamma)^2\iota_k(t)^2\le e^2b_k^2s^{-2k+1}\Big[2\eta_M^2+\frac{32((1+\gamma)^2+\eta_M^2)}{Q^2}\Big]\le0.4642\,b_k^2s^{-2k+1}.$$
For the last step, take the extreme values $\gamma=\frac14$, $\eta_M=\frac18$ and $Q=40$: then
$e^2[\frac2{64}+\frac{32(25/16+1/64)}{1600}]=e^2\cdot0.0628125=0.46412\ldots$ Since $(1-\gamma)^2\ge\frac9{16}=0.5625$, $(H_k)$ follows. By
induction, $(H_k)$ holds for every $k\ge1$.

### 2.8 Conclusion

Let $k\ge1$. Since $(H_k)$ and $(H_{k+1})$ hold, $(P_k)$ gives
$$\|x^{(k)}(t)\|\le M_k\mu_{k+1}^{1/2}p_k(t-t_0)^{-k}=(2M_kM_{k+1}b_kb_{k+1})^{1/2}(t-t_0)^{-k}=\frac{\sqrt2\,\varepsilon KQ^{k-\frac12}}{k(k+1)}\sqrt{M_kM_{k+1}}\,(t-t_0)^{-k},$$
and $(H_k)$ is the $L^2$ bound with $t-t_0$ in place of $t$. The constants do not depend on $t_0$, so letting $t_0\downarrow0$ proves
H1. $\square$

### 2.9 Remarks on H1

* *Where the hypotheses are used.*
  * $M_1=1$ gives $\mu_1=1$, which is used in Lemma C, and $\iota_1=I_1^{1/2}$ (Section 2.3).
  * Log-convexity of $m$ makes $\mu$ nondecreasing. This is used in Lemma C, for $kM_{k-1}/M_k=1/\mu_k\le1$ (Section 2.7) and for
    $M_2\ge2$ (Section 2.6).
  * Only $\mu_2=M_2/2$ enters the constants: through Lemma C(3) and the step $k=2$.
  * The $M$-bounds on $D^l\mathcal G$ are used only at the points $x(\sigma)\in\overline B$.
  * $A$ enters only through Lemma 2.5, which uses no sign or injectivity, and qualitatively through [NZ]. So $Q$ is independent of
    $A$ and of $M_l$ for $l\ge3$, as claimed.
* *Why log-convexity of $m$, and not only of $M$, is the natural hypothesis.* The loss in the pointwise bound is
  $\sqrt{M_{a+1}/M_a}=\sqrt{(a+1)\mu_{a+1}}$. The factor $\sqrt{a+1}$ is absorbed by the polynomial weights, exactly as in the paper.
  The factor $\sqrt{\mu_{a+1}}$ is absorbed by Lemma C, which needs $\mu$ to be nondecreasing with $\mu_1=1$.
* *Consistency check.* For $\mathcal G$ linear ($C_{\mathcal G}=0$) the hypothesis holds for every $M$, and $Q=40$. The bound is then
  weaker than the analytic one, since $M_k\ge k!$. By the paper's sharpness Remark 3.4 ($\mathcal G=0$, $A=$ multiplication by $s$),
  $\sup\|x^{(k)}(t)\|\ge k!\,t^{-k}/(e\sqrt k)$, which is compatible with the bound since $\sqrt{M_kM_{k+1}}\ge k!\sqrt{k+1}$.

## 3. Proof of H2

**Precise statement proved.** Let $\mathcal G$ satisfy (NZhyp), and let $M$ be strongly log-convex with $M_0=M_1=1$ and
$\sum_{l\ge1}M_{l-1}/M_l=\infty$. Let $x_1,x_2\in L^\infty((0,\infty);\mathbb H)$ be weak $L^2_{\rm loc}$ solutions, each satisfying the
hypotheses of H1 with this $M$; the balls $\overline B_i$ and the constants $C_{\mathcal G,i}$, $\rho_i$ may depend on $i$. If $x_1=x_2$
almost everywhere on $(t',\infty)$ for some $t'>0$, then $x_1=x_2$ almost everywhere on $(0,\infty)$.

**The identity theorem used.** I use Rudin, *Real and Complex Analysis*, 3rd ed.:

* §19.6. For positive numbers $M_0,M_1,\dots$, $C\{M_n\}$ is the class of all $f\in C^\infty(\mathbb R)$ that satisfy
  $\|D^nf\|_\infty\le\beta_fB_f^nM_n$ for $n=0,1,2,\dots$ Here $\|\cdot\|_\infty$ is the supremum norm over **all of $\mathbb R$**, and
  $\beta_f,B_f$ are positive constants that do not depend on $n$.
* Definition 19.8. $C\{M_n\}$ is quasi-analytic if $f\in C\{M_n\}$ and $(D^nf)(0)=0$ for all $n$ imply $f\equiv0$ on $\mathbb R$.
  Rudin notes that the definition is unchanged if $0$ is replaced by any point $x_0$; this holds because the class is invariant
  under translations, with the same constants.
* Theorem 19.11 (Denjoy–Carleman). Suppose $M_0=1$ and $M_n^2\le M_{n-1}M_{n+1}$ for $n\ge1$. Then, among other equivalences,
  (a) "$C\{M_n\}$ is not quasi-analytic" is equivalent to (e) "$\sum_{n\ge1}M_{n-1}/M_n<\infty$". Hence
  $\sum M_{n-1}/M_n=\infty$ implies that $C\{M_n\}$ is quasi-analytic.

**Interval and sequence.** The theorem is applied on the whole line $s\in\mathbb R$, after the substitution $t=e^s$, which maps
$\mathbb R$ onto $(0,\infty)$. The sequence is $N_k:=\sqrt{M_kM_{k+1}}$ for $k\ge0$.

**Lemma N.** The sequence $N$ has the following properties:

1. $N_0=1$;
2. $N_k^2\le N_{k-1}N_{k+1}$ for $k\ge1$;
3. $\sum_{k\ge1}N_{k-1}/N_k=\infty$;
4. $N_j\le\frac{j!}{k!}N_k$ for $0\le j\le k$.

*Proof.*

1. $N_0=\sqrt{M_0M_1}=1$.
2. The inequality is equivalent to $M_kM_{k+1}\le M_{k-1}M_{k+2}$, that is, to $M_k/M_{k-1}\le M_{k+2}/M_{k+1}$. This holds because
   $M_n/M_{n-1}=n\mu_n$ is nondecreasing.
3. Put $\lambda_k:=M_{k-1}/M_k$; it is nonincreasing by (2). Then $N_{k-1}/N_k=\sqrt{M_{k-1}/M_{k+1}}=\sqrt{\lambda_k\lambda_{k+1}}\ge\lambda_{k+1}$,
   and $\sum_{k\ge1}\lambda_{k+1}=\sum_{n\ge2}M_{n-1}/M_n=\infty$.
4. Since $m$ is nondecreasing, $M_j/M_k=(j!/k!)(m_j/m_k)\le j!/k!$. Likewise $M_{j+1}/M_{k+1}\le(j+1)!/(k+1)!\le j!/k!$. Multiply the
   two inequalities and take square roots. $\square$

**Lemma E (Euler operator).** Let $\varphi\in C^\infty((0,\infty))$ be real-valued and put $g(s):=\varphi(e^s)$ for $s\in\mathbb R$. Then for
$k\ge1$,
$$g^{(k)}(s)=\sum_{j=1}^kS(k,j)\,e^{js}\varphi^{(j)}(e^s),\qquad j!\,S(k,j)\le j^k,$$
where $S(k,j)$ are the Stirling numbers of the second kind: $S(1,1)=1$, $S(k+1,j)=jS(k,j)+S(k,j-1)$, $S(k,0)=0$ for $k\ge1$, and
$S(k,j)=0$ for $j>k$.

*Proof.* The formula follows by induction on $k$, because
$\frac{d}{ds}[e^{js}\varphi^{(j)}(e^s)]=je^{js}\varphi^{(j)}(e^s)+e^{(j+1)s}\varphi^{(j+1)}(e^s)$, which is the recursion. Next,
$T(k,j):=j!\,S(k,j)$ satisfies $T(1,1)=1$ and $T(k+1,j)=j\,T(k,j)+j\,T(k,j-1)$. This is the recursion for the number of surjections
from a $k$-set onto a $j$-set: consider whether the restriction to the first $k$ elements is still onto. So $T(k,j)$ is that
number, which is at most $j^k$, the number of all maps. $\square$

**Proof of H2.**

1. *Representatives.* By [NZ, Thm 1.3] (the paper's Theorem 2.1), each $x_i$ coincides almost everywhere with a $C^\infty$
   function, still denoted $x_i$. Continuous functions that agree almost everywhere on $(t',\infty)$ agree everywhere there. Put
   $e:=x_1-x_2\in C^\infty((0,\infty);\mathbb H)$. Then $e=0$ on $(t',\infty)$, and $\|e(t)\|\le\varepsilon_1+\varepsilon_2$ for all $t$
   (paper, Lemma 2.2(a)).
2. *Derivative bounds.* By H1 for each $x_i$, with constants $Q_i$ and $\varepsilon_i$ as there, for all $t>0$ and $k\ge1$,
   $$t^k\|e^{(k)}(t)\|\le C_0Q^kN_k,\qquad C_0:=\sqrt2K(\varepsilon_1+\varepsilon_2),\quad Q:=\max(Q_1,Q_2)\ge40 .$$
   The left-hand side is scale invariant, and these bounds hold uniformly in $t\in(0,\infty)$.
3. *Substitution.* Fix $h\in\mathbb H$ and put $\varphi(t):=\langle e(t),h\rangle$, so that $\varphi\in C^\infty((0,\infty))$ and
   $\varphi^{(j)}=\langle e^{(j)},h\rangle$. Put $g(s):=\varphi(e^s)$. By Lemma E, step 2 and Lemma N(4), for all $s\in\mathbb R$ and $k\ge1$,
   with $t=e^s$,
   $$|g^{(k)}(s)|\le\|h\|\sum_{j=1}^kS(k,j)\,t^j\|e^{(j)}(t)\|\le C_0\|h\|\sum_{j=1}^kS(k,j)Q^jN_j\le C_0\|h\|\,Q^k\frac{N_k}{k!}\sum_{j=1}^kj!\,S(k,j)
   \le C_0\|h\|\,Q^kN_k\frac{k^{k+1}}{k!}\le C_0\|h\|\,(2eQ)^kN_k .$$
   Here we used $Q\ge1$, $k^k/k!\le e^k$ and $k\le2^k$. Also $|g(s)|\le(\varepsilon_1+\varepsilon_2)\|h\|\,N_0$. So $g\in C\{N_k\}$ in
   Rudin's sense (§19.6), with $\beta_g:=1+\|h\|\max(C_0,\varepsilon_1+\varepsilon_2)$ and $B_g:=2eQ$. The bounds are uniform on all of
   $\mathbb R$ precisely because those in step 2 are uniform in $t>0$.
4. *Denjoy–Carleman.* By Lemma N(1)–(2), $N$ satisfies the hypotheses of Theorem 19.11, and by Lemma N(3) condition (e) fails.
   Hence (a) fails, that is, $C\{N_k\}$ is quasi-analytic. Let $s_1:=\log t'+1$. Since $g\equiv0$ on $(\log t',\infty)$, which is an
   open set containing $s_1$, we have $g^{(n)}(s_1)=0$ for all $n$. The translate $\tilde g(s):=g(s+s_1)$ belongs to $C\{N_k\}$ with the
   same constants and satisfies $\tilde g^{(n)}(0)=0$ for all $n$. So $\tilde g\equiv0$ on $\mathbb R$, that is, $\langle e(t),h\rangle=0$ for
   all $t>0$.
5. Since $h$ is arbitrary, $e\equiv0$ on $(0,\infty)$. So the $C^\infty$ representatives agree on $(0,\infty)$, and the original
   solutions agree almost everywhere. $\square$

**Remarks on H2.**

* *Choice of formulation.* One could instead apply the classical interval form of the Denjoy–Carleman theorem (Carleman) on
  $[\alpha,t']$, since on $[\alpha,\infty)$ step 2 gives $\|e^{(k)}\|\le C_0(Q/\alpha)^kN_k$. I used Rudin's formulation because its
  hypotheses can be checked verbatim. It requires a function on all of $\mathbb R$ with global bounds, and the substitution
  $t=e^s$ produces exactly such a function from the scale-invariant bounds of H1. No extension or cut-off is needed; cut-offs do
  not exist in quasi-analytic classes.
* *The class $C\{N_k\}$.* H1 bounds derivatives by $N_k=\sqrt{M_kM_{k+1}}$, not by $M_k$. That $C\{N_k\}$ is quasi-analytic uses
  the log-convexity of $M$, through the monotonicity of $\lambda_k$ in Lemma N(3). It is not a formal consequence of the
  quasi-analyticity of $C\{M_k\}$ for arbitrary sequences.
* *Same $M$ for both solutions.* I read "two such solutions" as satisfying the hypotheses of H1 with the same sequence $M$; the
  balls and constants may differ. If the two solutions came with different quasi-analytic sequences $M^{(1)},M^{(2)}$, the argument
  needs one quasi-analytic class that contains both. This is clear if, for instance, $M^{(2)}_l\le C^lM^{(1)}_l$. I do not claim the
  general case: I have not checked whether the sum of two quasi-analytic Denjoy–Carleman classes always lies in a quasi-analytic
  class.
* Only the qualitative content of H1 is used here, namely membership in $C\{N_k\}$; any finite $Q$ would do. The essential point is
  that the bound in H1 has the scale-invariant form $t^{-k}$, with constants uniform in $t>0$.

## 4. Proof of H3

Put $M_l:=l!\,(\log(l+e))^l$ for $l\ge0$. Then $m_l=(\log(l+e))^l$, $M_0=1$ and $M_1=\log(1+e)=1.31326\ldots$

**(a) Normalisation; H1 does not apply literally.** Since $M_1\ne1$, H1 as stated (which assumes $M_1=1$) does not apply to this
$M$. Put $c:=M_1=\log(1+e)$, $\widetilde M_l:=M_l/c^l$ and $\widetilde\rho:=\rho/c$. Then $\widetilde M_0=\widetilde M_1=1$, and
$C_{\mathcal G}M_l\rho^{-l}=C_{\mathcal G}\widetilde M_l\widetilde\rho^{-l}$. So the hypothesis "$\|D^l\mathcal G\|\le C_{\mathcal G}M_l\rho^{-l}$ on
$\overline B$" is literally the same as "$\|D^l\mathcal G\|\le C_{\mathcal G}\widetilde M_l\widetilde\rho^{-l}$ on $\overline B$". Moreover
$\log\widetilde m_l=\log m_l-l\log c$ differs from $\log m_l$ by a linear function of $l$, so $\widetilde m$ is log-convex if and only if $m$
is, and $\sum\widetilde M_{l-1}/\widetilde M_l=c\sum M_{l-1}/M_l$. So it suffices to prove (b) and (c) for $M$. In H1 the constants then
depend on $\varepsilon/\widetilde\rho=c\varepsilon/\rho$, on $C_{\mathcal G}/\widetilde\rho=cC_{\mathcal G}/\rho$, and on
$\widetilde M_2=2(\log(2+e))^2/(\log(1+e))^2=2.7913\ldots$ Also $\sqrt{\widetilde M_k\widetilde M_{k+1}}=c^{-k-\frac12}\sqrt{M_kM_{k+1}}$.

**(b) Strong log-convexity.** We have $\log m_l=\phi(l)$ with $\phi(x):=x\log\log(x+e)$ on $[0,\infty)$. A direct computation gives
$$\phi''(x)=\frac{(x+2e)\log(x+e)-x}{\big((x+e)\log(x+e)\big)^2}\ \ge\ \frac{2e}{\big((x+e)\log(x+e)\big)^2}>0 ,$$
using $\log(x+e)\ge1$. (With $L=\log\log(x+e)$: $L'=1/((x+e)\log(x+e))$, $L''=-(\log(x+e)+1)/((x+e)\log(x+e))^2$, and
$\phi''=2L'+xL''$.) So $\phi$ is convex on $[0,\infty)$, hence $\phi(l+1)-\phi(l)\ge\phi(l)-\phi(l-1)$ for $l\ge1$, that is,
$m_l^2\le m_{l-1}m_{l+1}$. Also $M$ is log-convex, being the product of the log-convex sequences $l!$ and $m_l$.

**(c) Quasi-analyticity.** For $l\ge1$,
$$\frac{M_{l-1}}{M_l}=\frac1{l\log(l+e)}\,(1-\delta_l)^{l-1},\qquad 1-\delta_l:=\frac{\log(l-1+e)}{\log(l+e)},\qquad
\delta_l=\frac{\log\frac{l+e}{l-1+e}}{\log(l+e)}\le\frac1{(l-1+e)\log(l+e)}<1 .$$
By Bernoulli's inequality,
$(1-\delta_l)^{l-1}\ge1-(l-1)\delta_l\ge1-\frac1{\log(l+e)}\ge1-\frac1{\log(1+e)}=0.2385\ldots$ Hence
$M_{l-1}/M_l\ge0.23/(l\log(l+e))\ge0.23/((l+e)\log(l+e))$. Since $x\mapsto1/((x+e)\log(x+e))$ is decreasing,
$\sum_{l\ge1}\frac1{(l+e)\log(l+e)}\ge\int_1^\infty\frac{dx}{(x+e)\log(x+e)}=\big[\log\log(x+e)\big]_1^\infty=\infty$. So
$\sum M_{l-1}/M_l=\infty$. Since $M_0=1$ and $M$ is log-convex, Rudin's Theorem 19.11 shows that $C\{M\}$ is quasi-analytic. Also
$\sum\widetilde M_{l-1}/\widetilde M_l=\infty$.

**(d) H1–H2 apply.** By (a)–(c), $\widetilde M$ satisfies every hypothesis of H1 and H2. Hence, if $\mathcal G$ satisfies (NZhyp) and
$\|D^l\mathcal G(z)\|\le C_{\mathcal G}\,l!\,(\log(l+e))^l\rho^{-l}$ ($l\ge2$) on a closed ball containing the values of a bounded solution
$x$, then
$\|x^{(k)}(t)\|\le\sqrt2K\varepsilon\,\widetilde Q^{\,k}\sqrt{\widetilde M_k\widetilde M_{k+1}}\,t^{-k}$, with
$\widetilde Q=40+6400\zeta^2K^2\widetilde M_2(c\varepsilon/\rho)^2(1+cC_{\mathcal G}/\rho)^2$. Two such solutions that agree almost
everywhere on $(t',\infty)$ agree almost everywhere on $(0,\infty)$.

**(e) The class is strictly larger than the analytic one.**

*Inclusion.* Since $\widetilde m_l\ge1$ (and also $M_l\ge l!$), Cauchy estimates $C\,l!\,\rho^{-l}$ imply $C\,\widetilde M_l\,\rho^{-l}$. So every
nonlinearity covered by Theorem A is covered by H1 with this $\widetilde M$.

*Strictness.* Put $q(r):=\sup_{l\ge0}r^l/M_l$ for $r>0$, which is finite since $M_l\ge l!$, and
$$f(y):=\sum_{n\ge1}\frac{\cos(ny)}{q(n)} .$$

1. *$f\in C\{M\}$.* We have $q(n)\ge n^{l+2}/M_{l+2}$, so $n^l/q(n)\le M_{l+2}/n^2$. Hence all termwise differentiated series converge
   uniformly, and $|f^{(l)}|\le\frac{\pi^2}6M_{l+2}$. Moreover, $M_{l+2}/M_l=(l+1)(l+2)(\log(l+2+e))^2\big(\tfrac{\log(l+2+e)}{\log(l+e)}\big)^l\le e^2(l+2)^4\le21e^2\,4^l$.
   This uses $\log(l+2+e)/\log(l+e)\le1+\frac2{l+e}$, $(1+\frac2{l+e})^l\le e^2$, $\log(l+2+e)\le l+2$, and $(l+2)^4/4^l\le\frac{81}4$.
   So $|f^{(l)}|\le\frac{\pi^2}6\cdot21e^2\cdot4^lM_l$ on $\mathbb R$.
2. *$q(n)=e^{o(n)}$.* For $r>1$ and $l\ge1$, $l!\ge(l/e)^l$ gives $r^l/M_l\le\big(er/(l\log(l+e))\big)^l$. If $l\le\sqrt r$, this is at most
   $(er)^{\sqrt r}$. If $l>\sqrt r$, then $\log(l+e)>\frac12\log r$, so the term is at most $(A/l)^l\le e^{A/e}$ with $A=2er/\log r$.
   Hence $q(r)\le\max\{1,(er)^{\sqrt r},e^{2r/\log r}\}$ and $\log q(r)=o(r)$.
3. *No Cauchy estimates on an interval of length $2\pi$.* Suppose $|f^{(l)}|\le C\,l!\,\sigma^{-l}$ for all $l$ on some interval of
   length $2\pi$. Since $f$ is $2\pi$-periodic, the bound holds on all of $\mathbb R$. For $n\ge1$,
   $1/q(n)=\frac1\pi\int_{-\pi}^{\pi}f(y)\cos(ny)\,dy$, and $l$ integrations by parts give $1/q(n)\le2\sup|f^{(l)}|/n^l\le2C\,l!/(\sigma n)^l$.
   For $n\ge1/\sigma$ take $l=\lfloor\sigma n\rfloor\ge1$. Using $l!\le e\sqrt l\,(l/e)^l$ (valid for all $l\ge1$), we get
   $1/q(n)\le2Ce^2\sqrt{\sigma n}\,e^{-\sigma n}$, which contradicts step 2. In particular $f\in C\{M\}\setminus C\{n!\}$.
4. *A nonlinearity.* Let $\|e_1\|=1$, $\delta:=1/(4\sup|f'|)$, and $\mathcal G(z):=\delta\,(f(\langle z,e_1\rangle)-f(0))\,e_1$. Then $\mathcal G$
   satisfies (NZhyp), and $\|D^l\mathcal G(z)\|=\delta|f^{(l)}(\langle z,e_1\rangle)|\le\delta\frac{\pi^2}6\,21e^2\,4^lM_l$ for all $z$. So the
   hypothesis of H1/H3 holds on every ball, with $\rho=\frac14$. But on the ball $\{\|z\|\le\pi\}$, no estimate
   $\|D^l\mathcal G\|\le C\,l!\,\sigma^{-l}$ holds, since it would give $|f^{(l)}|\le(C/\delta)\,l!\,\sigma^{-l}$ on $[-\pi,\pi]$. Replacing
   $f(y)$ by $f(\lambda y)$ does the same for balls of any radius $\ge\pi/\lambda$.

So H3 holds as stated, with the proviso of (a): the theorems are applied to $\widetilde M$, which has the same class of
nonlinearities.

## 5. Comparison, sanity checks and audit notes

**Comparison with the paper's proof of Theorem A.** The reconstruction of H1 is the paper's induction with three local changes
and no others:

1. Normalisation by $M_k$ instead of $k!$ in $\iota_k$ and $r_j$.
2. The pointwise loss $\mu_{a+1}^{1/2}$ in $(P_a)$, absorbed in Lemma $R_M$ by Lemma C(3); this replaces $\theta$ by
   $\theta_M=\sqrt{\mu_2}\,\theta$.
3. An extra factor $\mu_2$ in the step $k=2$, which strengthens (Q4) by the factor $\mu_2$.

The linear part of the induction step becomes better, by the factor $\mu_k^{-2}\le1$. For $M_l=l!$, every quantity reduces to
the paper's. I re-checked the paper's preliminary lemmas (2.2–2.6, 3.1) and the arithmetic of Sections 3.4–3.5 that is reused.

**Necessity checks on the hypotheses of H1.**

* A lower bound on $M$ is necessary, and strong log-convexity with $M_1=1$ supplies it ($M_l\ge l!$). For $\mathcal G=0$ the
  hypothesis of H1 holds for every $M$ with $C_{\mathcal G}=0$, so $Q=40$. The paper's Remark 3.4 ($A=$ multiplication by $s$ on
  $L^2(0,1)$) gives $\sup_{\|x_0\|\le1}\|x^{(k)}(t)\|\ge k!\,t^{-k}/(e\sqrt k)$ for $k>t$. Taking $t<1$, the conclusion of H1 can hold
  only if $\sqrt{M_kM_{k+1}}\ge c\,40^{-k}k!/\sqrt k$ for all $k$. For instance, $M_l=(l!)^{1/2}$ is log-convex with $M_0=M_1=1$
  but not strongly log-convex, and for it the conclusion of H1 is false.
* The dependence of $Q$ on $M_2$ cannot be removed by this method: Lemma C(2) is an equality at $a=(1,\dots,1)$. I have not tried
  to decide whether $Q$ can be made independent of $M_2$ by another method; this is not claimed.
* *General $M_1$.* If $M_1\ne1$, apply H1 to $\widetilde M_l=M_l/M_1^l$ and $\widetilde\rho=\rho/M_1$. This gives
  $\|x^{(k)}(t)\|\le\sqrt2K\varepsilon\,\widetilde Q^kM_1^{-k-\frac12}\sqrt{M_kM_{k+1}}\,t^{-k}$, where $\widetilde Q$ depends on
  $M_1\varepsilon/\rho$, $M_1C_{\mathcal G}/\rho$, $M_2/M_1^2$ and $\gamma$.

**Points to compare with the written second-pass proof**, which I did not read:

1. Does it contain an equivalent of Lemma C(2)/(3), with the extra factor $\mu_{a_i+1}$ only on the non-maximal entries and a
   constant $\mu_2^{l-1}$ (or $\mu_2^{(l-1)/2}$)? An argument that absorbs $\sqrt{\mu_{a+1}}$ into $Q^k$ would make $Q$ depend on
   all $M_l$, contrary to the claim.
2. Does it use $\mu_1=1$, that is, $M_1=1$? It is needed (see the necessity check above for the role of $M_l\ge l!$).
3. For H2:
   * Which identity theorem is used, and on which set?
   * Does the proof account for the fact that H1 bounds derivatives by $\sqrt{M_kM_{k+1}}$, not $M_k$? Quasi-analyticity of
     $C\{\sqrt{M_kM_{k+1}}\}$ needs log-convexity of $M$.
   * Does it account for the blow-up of the bounds as $t\to0$? Either a local interval version or a substitution such as $t=e^s$
     is needed.
   * Rudin's theorem concerns functions on all of $\mathbb R$ with global bounds.
   * Is the same $M$ used for both solutions?
4. For H3: $M_1=\log(1+e)\neq1$, so a normalisation is needed before H1 applies.

## 6. Numerical sanity checks (evidence only, not used in any proof)

* `code_blind_B/check_lemmaC.py` checks Lemma C(1)–(3) exhaustively over all compositions with $j\le13$:
  * 100 random nondecreasing $\mu$ with $\mu_1=1$, in four families;
  * the Gevrey sequences $\mu_n=n$ and $\mu_n=n^3$;
  * the normalised H3 sequence.

  The largest value of $\log(\text{LHS}/\text{RHS})$ is $\le7\cdot10^{-15}$ (rounding), attained at $a=(1,\dots,1)$, where (1) and
  (2) are equalities.
* `code_blind_B/check_H3.py` (mpmath, 40 digits) checks the following:
  * $\min_{1\le l\le20000}\Delta^2\log m_l=4.5\cdot10^{-6}>0$;
  * $M_1=1.3132616875$ and $\widetilde M_2=2.7912584743$;
  * $\sum_{n\le l}M_{n-1}/M_n=1.57,\ 2.07,\ 2.41,\ 2.66,\ 2.86$ for $l=10,10^2,\dots,10^5$, growing like $\log\log l$;
  * $(1-\delta_l)^{l-1}\ge0.744$ for $l\le10^5$ (the proof uses only $\ge0.2385$);
  * $(M_{l+2}/M_l)/(e^2(l+2)^4)\le0.041$ for $l<3000$, and $\max_l(l+2)^4/4^l=20.25$;
  * $\log q(r)$ is below the bound $\max\{0,\sqrt r\log(er),2r/\log r\}$ for $r\in\{3,\dots,3000\}$, with $\log q(r)/r$ decreasing
    (0.35 at $r=10$, 0.16 at $r=3000$);
  * $j!S(k,j)\le j^k$ and $\sum_jj!S(k,j)\le k^{k+1}\le(2e)^kk!$ for $k\le40$;
  * $6400\zeta^2=43676.8$; $\sum_{l\ge2}l^3x^{l-2}|_{x=1/16}=9.97167$; $e^2(\frac2{64}+\frac{32(25/16+1/64)}{1600})=0.464125$;
    $8\sqrt2\cdot\frac53=18.856$.

## 7. Verdicts

**Level 1.**

* **H1 — VALID.** I reconstructed a complete proof independently (Sections 1–2), with explicit constants
  $Q=40+6400\zeta^2K^2M_2(\varepsilon/\rho)^2(1+C_{\mathcal G}/\rho)^2$ and $C=\sqrt2K$. The bound obtained is
  $\|x^{(k)}(t)\|\le\sqrt2\varepsilon KQ^{k-\frac12}(k(k+1))^{-1}\sqrt{M_kM_{k+1}}\,t^{-k}$, together with
  $\|x^{(k)}\|_{L^2(t,\infty)}\le\varepsilon KQ^{k-1}k^{-2}M_kt^{-k+\frac12}$. $Q$ does not depend on $A$ or on $M_l$ for $l\ge3$. The key
  new step is the counting inequality Lemma C, which needs $\mu_1=1$ ($M_1=1$) and $\mu$ nondecreasing (strong log-convexity).
* **H2 — VALID.** The identity theorem used is Rudin's Theorem 19.11 (Denjoy–Carleman, (a)⟺(e)), with Definition 19.8 and the classes
  of §19.6, on the whole line $\mathbb R$. It is applied to $g(s)=\langle x_1(e^s)-x_2(e^s),h\rangle$ and the sequence
  $N_k=\sqrt{M_kM_{k+1}}$. Hypotheses checked: $N_0=1$, $N$ log-convex, $\sum N_{k-1}/N_k\ge\sum_{n\ge2}M_{n-1}/M_n=\infty$, and
  $g\in C\{N_k\}$ with global bounds on $\mathbb R$, which come from the scale-invariant bounds of H1 through the Euler-operator
  identity. The statement is read with one common $M$ for both solutions; balls and constants may differ.
* **H3 — VALID**, with a wording fix. $M_l=l!(\log(l+e))^l$ is strongly log-convex ($\phi(x)=x\log\log(x+e)$ is convex) and $C\{M\}$ is
  quasi-analytic ($M_{l-1}/M_l\ge0.23/(l\log(l+e))$). The class is strictly larger than the analytic one: there is an explicit
  $f\in C\{M\}\setminus C\{n!\}$ and a corresponding $\mathcal G$ satisfying (NZhyp). The fix: $M_1=\log(1+e)\ne1$, so H1–H2 apply
  after the normalisation $\widetilde M_l=M_l/M_1^l$, $\widetilde\rho=\rho/M_1$, which describes the same nonlinearities;
  $\widetilde M_2=2.7913$.

I did not compare with the written second-pass proof, because the blindness rules forbade reading it; Section 5 lists the points
for that comparison.
