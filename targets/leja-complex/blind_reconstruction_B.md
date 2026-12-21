# Blind reconstruction B: the separated complex Key Lemma fails on the closed disc (leja-complex, N162)

**Mode.** Blind reconstruction, level 1 (statements only), under the brief `targets/leja-complex/blind_statements_B.md`. Written on 2026-12-20 (Pacific date).

**Sources used.**

1. The brief `targets/leja-complex/blind_statements_B.md`, read first.
2. `problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.tex`.
3. `paper/leja-complex/main.tex`, and no other file of `paper/leja-complex/`. Its results are used as proved. I use:
   - the definitions of $\tau$-Leja sequences (`eq:tauleja`), of regularity and of uniform perfectness (main.tex §§1.1–1.2), and of $R_{\mathbf n}$ and $I_\tau$ (`eq:Itau`, `eq:Xj`), with the similarity invariance stated right after `eq:Xj`;
   - Lemma `lem:R1`, Lemma `lem:UP`, Theorem `thm:C` and Remark `rem:C`(2);
   - Definition `def:ckl`, Propositions `prop:ckl-P`, `prop:packing`, `prop:ckl-known`, `prop:sudler` and `prop:unbounded`, Corollary `cor:q3`, Lemma `lem:zeck` and hypothesis (H);
   - Question `q:main` and Problems `prob:ckl` and `prob:disc`.
4. Published literature, cited precisely in Section 8. The arXiv versions were downloaded to the private folder `/tmp/blindB_lit/`. I also ran web searches.
5. My own code `targets/leja-complex/code_blind_B/checks_blind_B.py` and its output `checks_blind_B.txt`. They are evidence only; no proof below depends on them.

**Files not opened.**

- In `targets/leja-complex/`: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, `code_audit/`, `code_blind/`, `code_hostile_B/`, `audit_hostile.md`, `audit_hostile_B.md`, `blind_reconstruction.md`, `blind_statements.md`, `AUDIT.md`, `NOTE.md`, and every other audit or blind file. I saw these names only in a directory listing.
- In `paper/leja-complex/`: every file other than `main.tex`, including `code/`.
- Note on `/tmp`: a text-conversion command I ran by mistake over the shared folder `/tmp/lit` also converted the files that other agents had downloaded there, and left `.txt` files beside them. I read none of those files. All literature cited here comes from my own downloads in `/tmp/blindB_lit/`.

## Verdict table

| Claim | Verdict | Use of (H) |
|---|---|---|
| R1. Under (H), $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on $\overline{\mathbb D}$ for every $\tau\in(0,1]$, $A\ge0$, $C>0$; hence on $\mathbb C$, so `prob:ckl` has a negative answer. | **VALID** | Not used. Theorem 3.1 proves R1 without (H). |
| R2. Under (H), there are $c>0$ and configurations in $\overline{\mathbb D}$ satisfying `def:ckl` with $D/\Delta\to\infty$ and $I_1\ge\exp(c(\log(D/\Delta))^2)$. | **VALID** | Not used. Theorem 4.1 proves R2 without (H), with $c=\log2/(2(\log6)^2)$. A second proof with golden-ratio blocks (Theorem 4.3) uses (H) at exactly one step. |
| R3. Under (H), $\mathrm{CKL}_{\rm sep}$ fails on the regular, uniformly perfect set $\overline{\mathbb D}$; the route "$\mathrm{CKL}_{\rm sep}$ on all uniformly perfect $K$ $\Rightarrow$ polynomial Lebesgue constants" cannot work; $\mathrm{CKL}_{\rm sep}$ is strictly stronger than what the question needs. | **VALID WITH FIXES** | Not used. The fix concerns the last clause (Section 5.3): it holds for Leja sequences ($\tau=1$) started in the open disc, with growth polynomial for each sequence separately. It is not established for $\tau<1$, where `prob:disc` is open, and not for an exponent uniform in the starting point, which `q:main` asks for. |

No claim is NOT RECONSTRUCTED.

## 0. The construction

Put $y_0=0$, and let $y_1,y_2,\dots$ be the Leja sequence of the unit circle in binary (bit-reversal) order. All distances $|y_j-y_0|$ equal $1$, yet $I_1(y_0,\dots,y_q)=2^{s(q-1)}$, where $s$ is the binary digit sum; so $I_1=q$ for $q=2^p$ (Lemma 2.2).

On its own this block has mutual separation of order $1/q$, so it does not contradict $\mathrm{CKL}_{\rm sep}$. Now place $L$ copies of it after $y_0$, on concentric circles of radii $3^{k-L}$, innermost first. Then $I_1$ is multiplied level by level: it lies between $(2/3)^{L-1}I_1(w)^L$ and $(4/3)^{L-1}I_1(w)^L$ (Lemma 2.4). Meanwhile the separation only drops to about $3^{1-L}2^{-p}$, and $D=1$.

With $L=p$ this gives $I_1=(2/3)^{p-1}2^{p^2}$ while $D/\Delta=2^p3^{p-1}$ (Corollary 2.5 and Theorem 4.1). Nothing in this uses (H).

## 1. Notation and three elementary facts

Let $y=(y_0,\dots,y_q)$, $q\ge1$, be pairwise distinct, and let $\mathbf n=(n_0,\dots,n_m)$ be a switching sequence, $0=n_0<\dots<n_m=q$. For $0\le j\le q-1$ let $\mathrm{nx}(j)=\min\{n_l:\ n_l>j\}$ be the first switching point after $j$; in the notation of `eq:Xj`, $X_j=y_{\mathrm{nx}(j)}$. Pairing the numerator factor of $j$ with the denominator factor of $j+1$ in `eq:Xj` gives

$$R_{\mathbf n}(y)=\prod_{j=0}^{q-1}\rho_j,\qquad \rho_j=\frac{|X_j-y_j|}{|y_0-y_{j+1}|}.\tag{1.1}$$

$\mathbb T$ is the unit circle, $\mathbb D$ the open and $\overline{\mathbb D}$ the closed unit disc. A pair $(D,\Delta)$ is **admissible** for $y$ if $D\ge\Delta>0$, $|y_i-y_j|\ge\Delta$ for $0\le i<j\le q-1$, and $|y_i-y_0|\le D$ for $1\le i\le q$. These are exactly the hypotheses of `def:ckl`.

**Fact 1.1.** $I_\tau(y)\ge I_1(y)$ for $\tau\in(0,1]$, because $\tau^{-m(\mathbf n)}\ge1$ for every $\mathbf n$.

**Fact 1.2.** For $\alpha\in\mathbb C\setminus\{0\}$ and $\beta\in\mathbb C$, $I_\tau(\alpha y+\beta)=I_\tau(y)$ (main.tex, after `eq:Xj`). The pair $(D,\Delta)$ is admissible for $y$ if and only if $(|\alpha|D,|\alpha|\Delta)$ is admissible for $\alpha y+\beta$.

**Fact 1.3 (canonical pair).** Let $q\ge2$, $D^*=\max_{1\le i\le q}|y_i-y_0|$ and $\Delta^*=\min_{0\le i<j\le q-1}|y_i-y_j|$.
- $(D^*,\Delta^*)$ is admissible, since $\Delta^*\le|y_1-y_0|\le D^*$.
- Every admissible pair has $D\ge D^*$ and $\Delta\le\Delta^*$, hence $D/\Delta\ge D^*/\Delta^*$.

So for $A\ge0$, a configuration violates $I_\tau\le C(D/\Delta)^A$ for some admissible pair if and only if it violates it for $(D^*,\Delta^*)$.

## 2. Building blocks for R1 and R2 (no hypothesis)

### 2.1 The binary Leja sequence of the circle

For an integer $k=\sum_{i\ge0}b_i2^i\ge0$ with $b_i\in\{0,1\}$, put:
- $s(k)=\sum_i b_i$;
- $\phi_2(k)=\sum_i b_i2^{-i-1}\in[0,1)$;
- $v_k=e^{2\pi i\phi_2(k)}$;
- $\omega_k(z)=\prod_{j<k}(z-v_j)$, with $\omega_0\equiv1$;
- $M_k=\max_{\mathbb T}|\omega_k|$.

Two facts about this sequence:
- **(V1)** For $p\ge0$, $\phi_2$ maps $\{0,\dots,2^p-1\}$ bijectively onto $\{0,2^{-p},\dots,1-2^{-p}\}$, because it reverses the $p$ lowest binary digits. Hence $v_0,\dots,v_{2^p-1}$ are the $2^p$-th roots of unity, each taken once, and $\omega_{2^p}(z)=z^{2^p}-1$. In particular all $v_k$ are distinct.
- **(V2)** For $0\le r<2^p$, $\phi_2(2^p+r)=\phi_2(r)+2^{-p-1}$. So $v_{2^p+r}=\varepsilon_pv_r$, where $\varepsilon_p=e^{i\pi/2^p}$ satisfies $\varepsilon_p^{2^p}=-1$.

**Lemma 2.1 (Leja values on the circle).** $|\omega_k(v_k)|=M_k=2^{s(k)}$ for every $k\ge0$.

This is known. $(v_k)$ is the Leja sequence of $\mathbb T$ started at $1$ in bit-reversal order [Ch15, (2.4)], and the identity is [Ch15, Theorem 2.2]: $|w_{E_k}(e_k)|=\sup_{\partial U}|w_{E_k}|=2^{\sigma_1(k)}$. For the structure of these sequences see [BCC]. Here is a self-contained proof.

*Proof.* By induction on $k$. For $k=0$ both sides equal $1$.

Let $k\ge1$, and write $k=2^p+r$ with $0\le r<2^p$, so $s(k)=1+s(r)$. By (V1) and (V2),

$$|\omega_k(z)|=|z^{2^p}-1|\cdot|\omega_r(\varepsilon_p^{-1}z)|.$$

On $\mathbb T$ the first factor is at most $2$ and the second at most $M_r$, so $M_k\le 2M_r$.

At $z=v_k=\varepsilon_pv_r$ we have $v_k^{2^p}=\varepsilon_p^{2^p}v_r^{2^p}=-1$, since $v_r^{2^p}=1$ by (V1). By the induction hypothesis, $|\omega_r(v_r)|=M_r$. Hence $|\omega_k(v_k)|=2M_r\ge M_k\ge|\omega_k(v_k)|$, and so $|\omega_k(v_k)|=M_k=2M_r=2^{s(k)}$. $\square$

### 2.2 The binary block

**Lemma 2.2.** For $q\ge1$ let $\beta^{(q)}=(y_0,\dots,y_q)$, with $y_0=0$ and $y_j=v_{j-1}$ for $1\le j\le q$. Then $|y_j-y_0|=1$ for all $j\ge1$, and

$$I_1(\beta^{(q)})=2^{s(q-1)}.$$

In particular $I_1(\beta^{(2^p)})=2^p$.

*Proof.* The denominator of $R_{\mathbf n}$ equals $1$. For $0\le a<b$ put $\Pi(a,b)=\prod_{a\le i<b}|v_b-v_i|$. Fix $\mathbf n$ and write $a_l=n_l-1$ for $1\le l\le m$, so that $0\le a_1<\dots<a_m=q-1$.

- In block $l=0$, the factor with $j=0$ is $|y_{n_1}-0|=1$, and the factors with $1\le j<n_1$ give $\prod_{i<a_1}|v_{a_1}-v_i|=|\omega_{a_1}(v_{a_1})|$.
- For $l\ge1$, block $l$ gives $\prod_{n_l\le j<n_{l+1}}|v_{n_{l+1}-1}-v_{j-1}|=\Pi(a_l,a_{l+1})$.

Hence

$$R_{\mathbf n}(\beta^{(q)})=|\omega_{a_1}(v_{a_1})|\prod_{l=1}^{m-1}\Pi(a_l,a_{l+1}).$$

For $a<b$, Lemma 2.1 gives

$$\Pi(a,b)=\frac{|\omega_b(v_b)|}{|\omega_a(v_b)|}\ge\frac{|\omega_b(v_b)|}{M_a}=\frac{|\omega_b(v_b)|}{|\omega_a(v_a)|}.$$

The product telescopes, so $R_{\mathbf n}\ge|\omega_{q-1}(v_{q-1})|=2^{s(q-1)}$. Equality holds for $\mathbf n=(0,q)$. $\square$

**Remark 2.3.**
- (a) $(0,v_0,v_1,\dots)$ is a Leja sequence of $\overline{\mathbb D}$ started at $0$, because $\max_{\overline{\mathbb D}}|z\,\omega_k(z)|=M_k=|v_k\,\omega_k(v_k)|$. Lemma `lem:R1` with $k=0$ and $x=v_{q-1}$ gives the lower bound $M_{q-1}=|L_{0,q}(v_{q-1})|\le I_1(\beta^{(q)})$, and Lemma 2.2 shows that this is an equality.
- (b) $\beta^{(q)}$ satisfies the hypotheses of Theorem `thm:KL`, transplanted to $\mathbb C$, with $D=\Delta=1$, and $I_1(\beta^{(2^p)})=2^p$. So Lemma 2.2 proves the qualitative conclusion of Proposition `prop:unbounded` without (H): in the plane, separation from $y_0$ alone allows no bound in terms of $D/\Delta$. The growth $I_1=q$ along $q=2^p$ is comparable to the $q^{0.9}$ observed for the golden configuration (Remark `rem:golden-num`).
- (c) On its own, $\beta^{(2^p)}$ is compatible with $\mathrm{CKL}_{\rm sep}$. Its mutual separation is $2\sin(\pi2^{-p})$, so $D^*/\Delta^*\asymp q=I_1$. Stacking (Section 2.3) is what makes the growth super-polynomial.

### 2.3 Stacking

**Setting S.**
- $N\ge2$, and $w=(w_0,\dots,w_N)$ with $w_0=0$ and $w_1,\dots,w_N\in\mathbb T$ distinct.
- $\sigma(w)=\min_{1\le a<b\le N}|w_a-w_b|$.
- For $0\le M\le N-1$, the truncation $w^{(M)}=(w_0,\dots,w_{M+1})$; in particular $w^{(N-1)}=w$.
- $\lambda>1$, $L\ge1$, and radii $r_k=\lambda^{k-L}$ for $1\le k\le L$.

The **stack** $Y=Y_{L,\lambda}(w)=(y_0,\dots,y_q)$ has $q=LN$, $y_0=0$, and $y_{(k-1)N+t}=r_kw_t$ for $1\le k\le L$ and $1\le t\le N$.

Block $k$ is the index set $B_k=\{s_k,\dots,t_k\}$ with $s_k=(k-1)N+1$ and $t_k=kN$; put $t_0=0$. For $i\ge1$ let $\beta(i)$ be the $k$ with $i\in B_k$, and put $\beta(0)=0$ and $r_0=0$. Then $|y_i|=r_{\beta(i)}$.

**Lemma 2.4 (stacking).** In Setting S:

- (a) $Y\subset\overline{\mathbb D}$, and the points of $Y$ are pairwise distinct.
- (b) $|y_i-y_j|\ge\Delta_Y:=\lambda^{1-L}\min\{\sigma(w),\,1-\lambda^{-1}\}$ for all $0\le i<j\le q$, and $|y_i-y_0|\le1$ for $1\le i\le q$. Hence $(1,\Delta)$ is admissible for $Y$ for every $\Delta\in(0,\Delta_Y]$.
- (c) If $\lambda\ge3$, then $I_1(Y)\ge(1-\lambda^{-1})^{L-1}\,I_1(w)^L$.
- (d) For every $\lambda>1$, $I_1(Y)\le(1+\lambda^{-1})^{L-1}\,I_1(w)^L$. Part (d) is not needed for the verdicts; it shows that (c) is sharp up to the factor $\big(\tfrac{\lambda+1}{\lambda-1}\big)^{L-1}$.

*Proof.* (a) $|y_i|=r_{\beta(i)}\le r_L=1$. Points in different blocks have different moduli, $y_0$ is the only point of modulus $0$, and within one block the $w_t$ are distinct.

(b) There are three kinds of pairs:
- With $y_0$: $|y_j-y_0|=r_{\beta(j)}\ge r_1$.
- Inside block $k$: $|r_kw_a-r_kw_b|\ge r_k\sigma(w)\ge r_1\sigma(w)$.
- Across blocks $k<k'$: $|y_i-y_j|\ge r_{k'}-r_k\ge(1-\lambda^{-1})r_{k'}\ge(1-\lambda^{-1})r_1$.

The minimum of these lower bounds is $\Delta_Y$, since $1-\lambda^{-1}<1$. Also $\Delta_Y\le(1-\lambda^{-1})r_1<1=D$.

(c) The proof has four steps.

*Step 1 (truncations).* For $1\le M\le N-1$, $I_1(w^{(M)})\le 2I_1(w^{(M-1)})$. Indeed, take a switching sequence $\mathbf n''$ for $w^{(M-1)}$ (which ends at $M$) and append $M+1$. For $t<M$ the first switching point after $t$ does not change, and $t=M$ gets the reference point $w_{M+1}$. Since all denominators equal $1$, $R$ is multiplied by $|w_{M+1}-w_M|\le2$; now minimise over $\mathbf n''$. Iterating gives $I_1(w^{(M)})\ge2^{-(N-1-M)}I_1(w)$ for $0\le M\le N-1$.

*Step 2 (classifying the factors).* Fix $\mathbf n$ for $Y$ and use (1.1). The indices $0\le j\le q-1$ split into $\{t_0,\dots,t_{L-1}\}$ and the ranges $\{s_k,\dots,t_k-1\}$, $1\le k\le L$. Since $\mathrm{nx}(j)\ge j+1$:
- For $j=t_0=0$: $\rho_0=r_{\beta(\mathrm{nx}(0))}/r_1\ge1$.
- For $j=t_k$ with $1\le k\le L-1$: $j+1=s_{k+1}$, so $|y_{j+1}|=r_{k+1}$ and $|X_j|\ge r_{k+1}$. Hence $\rho_j\ge(r_{k+1}-r_k)/r_{k+1}=1-\lambda^{-1}$.
- For $s_k\le j\le t_k-1$: $|y_j|=|y_{j+1}|=r_k$. If $\mathrm{nx}(j)\in B_k$, call $j$ *internal*; then $\rho_j=|w_a-w_t|$, where $y_j=r_kw_t$ and $X_j=r_kw_a$. Otherwise $\mathrm{nx}(j)>t_k$; call $j$ *external*. Then $|X_j|\ge r_{k+1}=\lambda r_k$, so $\rho_j\ge\lambda-1$.

*Step 3 (one block).* Fix $k$. Let $\mu_k$ be the largest switching point in $B_k$ if there is one, and $\mu_k=s_k$ otherwise; put $M_k=\mu_k-s_k\in\{0,\dots,N-1\}$.
- For $s_k\le j<\mu_k$ we have $\mathrm{nx}(j)\le\mu_k$, so $j$ is internal.
- For $\mu_k\le j\le t_k-1$, $\mathrm{nx}(j)$ is a switching point larger than $\mu_k$, so it is not in $B_k$ and $j$ is external. There are $N-1-M_k$ such indices.

Let $\nu_1<\dots<\nu_p=\mu_k$ be the switching points in $B_k$, and put $\nu'_i=\nu_i-s_k+1$. Then $\mathbf n'=(0,\nu'_1,\dots,\nu'_p)$ is a switching sequence for $w^{(M_k)}$, because $\nu'_1\ge1$ and $\nu'_p=M_k+1$. For an internal index $j=(k-1)N+t$ with $1\le t\le M_k$, we have $\mathrm{nx}(j)=\nu_i$ with $i$ minimal such that $\nu'_i>t$. So $\rho_j=|w_{\nu'_i}-w_t|$ is exactly the factor of $t$ in $R_{\mathbf n'}(w^{(M_k)})$. In that product the factor of $t=0$ is $|w_{\nu'_1}-0|=1$ and the denominator is $1$. Hence

$$\prod_{\text{internal }j\in B_k}\rho_j=R_{\mathbf n'}(w^{(M_k)})\ge I_1(w^{(M_k)}).$$

This holds also when $M_k=0$, where both sides equal $1$. With Step 1 and $\lambda\ge3$:

$$\prod_{j=s_k}^{t_k-1}\rho_j\ \ge\ I_1(w^{(M_k)})\,(\lambda-1)^{N-1-M_k}\ \ge\ I_1(w)\Big(\frac{\lambda-1}{2}\Big)^{N-1-M_k}\ \ge\ I_1(w).$$

*Step 4.* Multiplying over all indices gives $R_{\mathbf n}(Y)\ge1\cdot(1-\lambda^{-1})^{L-1}\,I_1(w)^L$. Now minimise over $\mathbf n$.

(d) Let $\mathbf n^\circ=(0,n^\circ_1,\dots,n^\circ_{m^\circ})$ attain $I_1(w)$. Let $\mathbf n$ be the switching sequence for $Y$ whose switching points are $0$ and $(k-1)N+n^\circ_l$ for $1\le k\le L$, $1\le l\le m^\circ$. Then:
- $\rho_0=r_1/r_1=1$.
- For $j=t_{k-1}$ with $2\le k\le L$: $X_j=r_kw_{n^\circ_1}$, $y_j=r_{k-1}w_N$ and $|y_{j+1}|=r_k$, so $\rho_j\le(r_k+r_{k-1})/r_k=1+\lambda^{-1}$.
- For $j=(k-1)N+t$ with $1\le t\le N-1$: $X_j=r_kw_{n^\circ_i}$, where $n^\circ_i$ is the first switching point of $\mathbf n^\circ$ after $t$. So $\rho_j=|w_{n^\circ_i}-w_t|$ is the factor of $t$ in $R_{\mathbf n^\circ}(w)$, whose factor of $t=0$ equals $1$.

Each block therefore contributes $R_{\mathbf n^\circ}(w)=I_1(w)$. $\square$

**Corollary 2.5 (binary stacks).** Let $p\ge1$, $L\ge1$ and $Y=Y_{L,3}(\beta^{(2^p)})$. Then:
- (i) $Y\subset\overline{\mathbb D}$, $q=L2^p$, and $(D,\Delta)=(1,\ 3^{1-L}2^{-p})$ is admissible, with $D/\Delta=2^p3^{L-1}$.
- (ii) $I_1(Y)=(2/3)^{L-1}\,2^{pL}$, and $I_\tau(Y)\ge(2/3)^{L-1}2^{pL}$ for every $\tau\in(0,1]$.

*Proof.* (i) By (V1), $w_1,\dots,w_N$ (with $N=2^p$) are the $2^p$-th roots of unity, so $\sigma(w)=2\sin(\pi2^{-p})\ge4\cdot2^{-p}$, using $\sin x\ge2x/\pi$ on $[0,\pi/2]$. Hence $\min\{\sigma(w),2/3\}\ge2^{-p}$ and $\Delta_Y\ge3^{1-L}2^{-p}$. Now apply Lemma 2.4(a), (b).

(ii) $I_1(w)=2^{s(2^p-1)}=2^p$ by Lemma 2.2, and Lemma 2.4(c) gives "$\ge$". For "$\le$", take $\mathbf n=(0,t_1,\dots,t_L)$:
- $\rho_0=1$.
- For $s_k\le j\le t_k-1$, $X_j=r_kw_N$, and
$$\prod_{j=s_k}^{t_k-1}\rho_j=\prod_{t=1}^{N-1}|w_N-w_t|=\prod_{i=0}^{N-2}|v_{N-1}-v_i|=|\omega_{N-1}(v_{N-1})|=2^p.$$
- For $j=t_k$ with $k\le L-1$: $X_j=r_{k+1}w_N$, $y_j=r_kw_N$ and $|y_{j+1}|=r_{k+1}$, so $\rho_j=2/3$.

So $R_{\mathbf n}(Y)=(2/3)^{L-1}2^{pL}$. For $\tau<1$ use Fact 1.1. $\square$

**Canonical pair of a binary stack.** Let $L\ge2$. All the minimising pairs found in the proof of Lemma 2.4(b) occur among $y_0,\dots,y_{q-1}$:
- $y_0$ with a point of block $1$;
- two points of block $1$;
- $r_1w_1$ with $r_2w_1$.

So $D^*=1$ and $\Delta^*=3^{1-L}\min\{1,\ 2\sin(\pi2^{-p})\}$.

## 3. Claim R1: proof

**Theorem 3.1.** For every $\tau\in(0,1]$, $A\ge0$ and $C>0$, $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on $\overline{\mathbb D}$. Hence it fails on every set containing $\overline{\mathbb D}$, in particular on $\mathbb C$. So Problem `prob:ckl` has a negative answer for every $\tau$, not only for some. The proof uses no hypothesis.

*Proof.* Fix $\tau$, $A$, $C$ and an integer $L>A$. For $p\ge1$, $Y=Y_{L,3}(\beta^{(2^p)})$ lies in $\overline{\mathbb D}$, its points are pairwise distinct, and $(D,\Delta)=(1,3^{1-L}2^{-p})$ is admissible (Corollary 2.5(i)). So $Y$ satisfies every hypothesis of `def:ckl`, with $q=L2^p$. By Corollary 2.5(ii),

$$\frac{I_\tau(Y)}{C\,(D/\Delta)^A}\ \ge\ \frac{(2/3)^{L-1}\,2^{pL}}{C\,2^{pA}\,3^{A(L-1)}}\ =\ \frac{(2/3)^{L-1}}{C\,3^{A(L-1)}}\;2^{p(L-A)}\ \longrightarrow\ \infty\qquad(p\to\infty).$$

For large $p$ the inequality of `def:ckl` is therefore violated. A configuration in $\overline{\mathbb D}$ is also a configuration in every $E\supseteq\overline{\mathbb D}$. $\square$

**Remarks.**
- The violating configurations are mutually separated among *all* of $y_0,\dots,y_q$, so the exemption of the last point in `def:ckl` is not used.
- By Fact 1.3, the violation holds for every admissible pair, in particular for $(D^*,\Delta^*)$.
- By Proposition `prop:packing`, no bound $I_\tau\le C(qD/\Delta)^A$ holds on $\overline{\mathbb D}$ either: such a bound would imply $\mathrm{CKL}_{\rm sep}(\tau;3A,9^AC)$ on $\overline{\mathbb D}$.
- The configurations $Y_p$ of Theorem 4.1 violate every pair $(A,C)$ along one sequence.
- Under (H), the golden stacks of Theorem 4.3 give a second proof.

## 4. Claim R2: proof

**Theorem 4.1 (R2, without (H)).** For $p\ge1$ let $Y_p=Y_{p,3}(\beta^{(2^p)})$, that is, $L=p$ levels. Then:
- (i) $Y_p\subset\overline{\mathbb D}$ and $q=p\,2^p$. The pair $(D,\Delta)=(1,\ 3^{1-p}2^{-p})$ is admissible, with $D/\Delta=2^p3^{p-1}\to\infty$. For $p\ge2$, the canonical pair is $D^*=1$ and $\Delta^*=3^{1-p}\min\{1,2\sin(\pi 2^{-p})\}$, so $3^{p-1}\le D^*/\Delta^*\le D/\Delta$.
- (ii) For every $\tau\in(0,1]$,
$$I_\tau(Y_p)\ \ge\ I_1(Y_p)\ =\ (2/3)^{p-1}\,2^{p^2}\ \ge\ \exp\!\Big(c\,\big(\log\tfrac D\Delta\big)^2\Big)\ \ge\ \exp\!\Big(c\,\big(\log\tfrac{D^*}{\Delta^*}\big)^2\Big),\qquad c=\frac{\log2}{2(\log6)^2}\approx0.108 .$$

*Proof.* (i) is Corollary 2.5(i) with $L=p$, together with the canonical pair computed after Corollary 2.5 and Fact 1.3.

(ii) The equality is Corollary 2.5(ii). For the first lower bound:
- $\log I_1(Y_p)=p^2\log2-(p-1)\log\frac32\ge\frac{\log2}{2}p^2$. The quadratic $\frac{\log2}{2}p^2-p\log\frac32+\log\frac32$ is positive for all real $p$, because its discriminant $\log\frac32\,(\log\frac32-2\log2)$ is negative.
- $0<\log\frac D\Delta=p\log2+(p-1)\log3<p\log6$, so $c(\log\frac D\Delta)^2<\frac{\log2}{2}p^2$.

The last inequality holds because $1\le D^*/\Delta^*\le D/\Delta$. $\square$

In terms of $q$: $\log q=p\log2+\log p$, so $I_1(Y_p)\ge\exp(c'(\log q)^2)$ for some $c'>0$ and all $p$. Thus $I_1$ is super-polynomial in $q$ as well. For comparison, real configurations satisfy $I_\tau\le\tau^{-1}(2/\tau)^{q-1}$ [AN, §5]. I do not optimise $c$.

### 4.2 Second proof under (H): golden-ratio blocks

Let $\alpha=(\sqrt5-1)/2$, $\phi=(1+\sqrt5)/2$ and $u_t=e^{2\pi i t\alpha}$. For $N\ge2$ let $g^{(N)}=(0,u_0,\dots,u_{N-1})$. This is the configuration of Proposition `prop:sudler` with $q=N$, so $I_1(g^{(N)})=f_\alpha(N-1)$.

**Lemma 4.2.** $\sigma(g^{(N)})\ge\dfrac{4}{\sqrt5\,(N-1)+1/2}\ge\dfrac1N$.

*Proof.* We have $|u_a-u_b|=2|\sin(\pi(a-b)\alpha)|\ge4\|(a-b)\alpha\|$, where $\|\cdot\|$ is the distance to the nearest integer.

Let $1\le d\le N-1$, let $n$ be the integer nearest to $d\alpha$, and put $\varepsilon=d\alpha-n$, so $|\varepsilon|\le\frac12$. Since $x^2+x-1=(x-\alpha)(x+\phi)$ has no rational root, the integer $n^2+nd-d^2=(n-d\alpha)(n+d\phi)$ is non-zero. Also $n+d\phi=\sqrt5\,d-\varepsilon$. Hence $1\le|\varepsilon|\,(\sqrt5\,d+\frac12)$, that is, $\|d\alpha\|\ge(\sqrt5\,d+\frac12)^{-1}$.

The second inequality is $4N\ge\sqrt5(N-1)+\frac12$, which holds for all $N\ge1$. $\square$

**Theorem 4.3 (R2 via golden blocks; uses (H)).** Assume (H) with $\rho>1$. For $m\ge2$ let $Y'_m=Y_{m,3}(g^{(F_m)})$. Then:
- $Y'_m\subset\overline{\mathbb D}$, and $(D,\Delta)=(1,\ 3^{1-m}/F_m)$ is admissible, with $D/\Delta=F_m3^{m-1}\le(3\phi)^m$;
- $I_\tau(Y'_m)\ge I_1(Y'_m)\ge(2/3)^{m-1}\rho^{\,m\lfloor m/2\rfloor}$;
- for $m\ge2+4\log\frac32/\log\rho$, this is at least $\exp\big(c_\rho(\log\frac D\Delta)^2\big)$, with $c_\rho=\log\rho/(4(\log3\phi)^2)$.

*Proof.* The points $u_t$ are distinct because $\alpha$ is irrational. By Lemma 4.2 and $F_m\ge2$, $\min\{\sigma,2/3\}\ge1/F_m$, and Lemma 2.4(a), (b) gives admissibility. $F_m\le\phi^m$ is shown in the proof of `prop:unbounded`.

**(H) enters only here.** Proposition `prop:unbounded` gives $I_1(g^{(F_m)})\ge\rho^{\lfloor m/2\rfloor}$. Then Lemma 2.4(c) gives the lower bound for $I_1(Y'_m)$.

For the last claim: $\log I_1\ge\frac{m(m-1)}2\log\rho-m\log\frac32\ge\frac{m^2}{4}\log\rho$ for $m$ in the stated range, and $(\log\frac D\Delta)^2\le m^2(\log3\phi)^2$. $\square$

## 5. Claim R3: proof and fix

### 5.1 $\overline{\mathbb D}$ is regular and uniformly perfect

**Regular.** The Green function of $\overline{\mathbb C}\setminus\overline{\mathbb D}$ with pole at $\infty$, extended by $0$, is $g(z)=\log^+|z|$. This is continuous; it is the same function as for $\mathbb T$, see the end of the proof of Lemma `lem:arc`. Moreover $G(\delta)=\log(1+2\delta)\le2\delta$.

**Uniformly perfect,** in the sense of main.tex §1.2, with $\gamma=\frac12$. Let $x\in\overline{\mathbb D}$ and $r\in(0,2)$. On the connected set $\overline{\mathbb D}$, the function $\zeta\mapsto|x-\zeta|$ takes the values $0$ and $1+|x|\ge1>r/2$. So it takes the value $r/2\in[\frac r2,r]$.

By Theorem 3.1, $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on $\overline{\mathbb D}$ for every $\tau$, $A$ and $C$. This is the first part of R3, proved without (H).

### 5.2 The route cannot work

The route is: prove $\mathrm{CKL}_{\rm sep}(\tau;A_\tau,C_\tau)$ on every uniformly perfect compact $K$, then apply Proposition `prop:ckl-P` with $E=K$. Its premise is false for $K=\overline{\mathbb D}$ for every $\tau$, even with constants allowed to depend on $K$ (Theorem 3.1). This part of R3 is VALID.

Three further consequences, proved here but not part of R3:
- (i) **Sets with interior.** If $E$ contains a closed disc $\overline B(c,r)$ with $r>0$, then the images of the stacks under $z\mapsto c+rz$ lie in $E$. They have the same $I_\tau$ and the same ratio $D/\Delta$ (Fact 1.2). So $\mathrm{CKL}_{\rm sep}$ fails on every compact set with interior points.
- (ii) **A uniformly perfect set with empty interior.** Let $E_3=\{0\}\cup\bigcup_{k\ge0}3^{-k}\mathbb T$. Every stack $Y_{L,3}(w)$ lies in $E_3$, since its radii are $3^{k-L}$ for $1\le k\le L$, plus $0$. So $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on $E_3$ for all $\tau$, $A$ and $C$.
  - $E_3$ is compact, with $\operatorname{diam}E_3=2$ and empty interior.
  - It is uniformly perfect with $\gamma=\frac16$. Let $x\in E_3$, $R=|x|$ and $r\in(0,2)$:
    - if $R\ge r/2$, the circle $R\,\mathbb T\ni x$ contains a point at distance $r/2$ from $x$;
    - if $r/6\le R<r/2$, take $\zeta=0$;
    - if $R<r/6$, let $\varrho$ be the largest power $3^{-i}$, $i\ge0$, with $\varrho\le r/2$. Then $\varrho>r/6$, and the point $\zeta=-\varrho\,x/|x|$ (or $\zeta=\varrho$ if $x=0$) has $|x-\zeta|=\varrho+R\in(r/6,\,2r/3]$.
  - $E_3$ is regular by Lemma `lem:UP`.
- (iii) **Finite unions of circles.** On $\{0\}\cup\bigcup_{i=0}^{L-1}3^{-i}\mathbb T$, the proof of Theorem 3.1 shows that $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails whenever $A<L$. So with the centre added, any admissible exponent must grow with the number of concentric circles, whereas on one circle the exponent $2\kappa(\tau)$ works (`prop:ckl-known`(ii)).

### 5.3 "Strictly stronger than what the question needs": the fix

What is proved:
- (a) $\mathrm{CKL}_{\rm sep}(1;A,C)$ fails on $\overline{\mathbb D}$ for all $A$ and $C$ (Theorem 3.1).
- (b) Theorem `thm:C`(iii) with $K=\overline{\mathbb D}$: for each $a\in\mathbb D$, every Leja sequence of $\overline{\mathbb D}$ with $x_0=a$ satisfies
$$\Lambda_n\le(1+\tau_a^{-1})(2c_a)^{1/\tau_a}\,n^{(1+2\kappa_a)/\tau_a}.$$
- (c) If $\mathrm{CKL}_{\rm sep}(1;A,C)$ held on $\overline{\mathbb D}$, Proposition `prop:ckl-P` (with $G(\delta)\le2\delta$) would give $\Lambda_n\le\max(C,1)(2e^2)^A\,n^{1+A}$, uniformly over all Leja sequences of $\overline{\mathbb D}$.

By (a) and (b), the hypothesis of `prop:ckl-P` fails on $\overline{\mathbb D}$ for $\tau=1$, while polynomial growth holds for each Leja sequence started in $\mathbb D$. So $\mathrm{CKL}_{\rm sep}$ on $K$ is not necessary for sequence-by-sequence polynomial growth on $K$. In this sense the last clause of R3 is correct.

The clause overstates in two respects:
1. Question `q:main` concerns every $\tau\in(0,1]$. For $\tau<1$, polynomial growth on $\overline{\mathbb D}$ is open (Problem `prob:disc`), so no comparison is established for $\tau<1$.
2. Question `q:main` asks for $A_\tau$ and $C_\tau$ that depend only on $\tau$, uniformly over all $\tau$-Leja sequences. The exponent in (b) depends on $a$ and tends to $\infty$ as $|a|\to1$. main.tex does not give a uniform polynomial bound for Leja sequences of $\overline{\mathbb D}$. Sequences started on $\mathbb T$ satisfy $\Lambda_n\le n$ by [Ou], which main.tex cites but does not prove.

**Corrected statement of R3.** The following holds without (H), and so also under (H).
- $\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails, for every $\tau$, $A$ and $C$, on the regular, uniformly perfect set $\overline{\mathbb D}$, and even on the uniformly perfect set $E_3$, which has empty interior.
- Hence the route "$\mathrm{CKL}_{\rm sep}$ on all uniformly perfect $K$ $\Rightarrow$ polynomial Lebesgue constants" cannot work.
- For $\tau=1$, $\mathrm{CKL}_{\rm sep}$ on $K$ is strictly stronger than polynomial growth of the Lebesgue constants of each Leja sequence of $K$ started in the interior. On $K=\overline{\mathbb D}$ the former fails while the latter holds (Theorem `thm:C`).
- Whether Question `q:main` has a positive answer for $\overline{\mathbb D}$ (uniform constants, all $\tau$) is not decided.

### 5.4 Scope: what R1 to R3 do not say

1. **The counterexamples are not $\tau$-Leja configurations.** Suppose $x_0,\dots,x_{n-1}$ is $\tau$-Leja in $\overline{\mathbb D}$ with $(x_k,x_{k+1})=(0,\,r_1w_1)$, where $r_1=3^{1-L}$. Put $P(z)=\prod_{j<k}(z-x_j)$. Condition `eq:tauleja` at index $k+1$ and the maximum principle give
$$r_1|P(x_{k+1})|\ \ge\ \tau\max_{\overline{\mathbb D}}|zP(z)|\ =\ \tau\max_{\mathbb T}|P|\ \ge\ \tau|P(x_{k+1})|>0,$$
so $3^{1-L}\ge\tau$. Hence the stacks $Y_{L,3}(w)$ themselves are not of the form $(x_k,\dots,x_{n-1},x)$ for a $\tau$-Leja sequence of $\overline{\mathbb D}$ once $L>1+\log_3(1/\tau)$.
   - R1 refutes the separated Key Lemma as a statement about all separated configurations.
   - It does not touch a Key Lemma restricted to configurations generated by $\tau$-Leja sequences, which is all that Lemma `lem:R1` needs. Nor does it touch a Key Lemma that uses more of the Leja property than separation.
   - Question `q:main` and Problem `prob:disc` stay open.
2. **Leja sequences ($\tau=1$) of $\overline{\mathbb D}$.** The points $x_k$ with $k\ge1$ lie on $\mathbb T$ (Theorem `thm:C`(i)), and $\Lambda_n$ is a maximum over $\mathbb T$. So the configurations $(x_k,\dots,x_{n-1},x)$ with $k\ge1$ that matter lie on $\mathbb T$, where $\mathrm{CKL}_{\rm sep}$ holds (`prop:ckl-known`(ii)).
   - R1 concerns configurations with points inside the disc, as can occur for $\tau<1$ (Remark `rem:C`(2)).
   - So the "two-dimensional version of $\mathrm{CKL}_{\rm sep}$" that `prob:disc` calls for cannot be $\mathrm{CKL}_{\rm sep}$ on $\overline{\mathbb D}$ itself.

## 6. Where (H) is used, and what holds without it

- **Not used** in Facts 1.1–1.3, Lemmas 2.1, 2.2 and 2.4, Corollary 2.5, Theorems 3.1 and 4.1, or Section 5. **R1, R2 and R3, the last with the fix of Section 5.3, all hold without (H).** The phrase "under (H)" in the three claims is therefore superfluous.
- **Used** only in Theorem 4.3, the second proof of R2. The single use is the bound $I_1(g^{(F_m)})=f_\alpha(F_m-1)\ge\rho^{\lfloor m/2\rfloor}$, that is, Proposition `prop:unbounded`.
- **Without (H), the golden route still gives part of R1.** By Lemma 2.4(c) and Lemma 4.2, $w=g^{(N)}$ gives $I_1(Y)\ge(2/3)^{L-1}f_\alpha(N-1)^L$ with $D/\Delta\le N3^{L-1}$. So $\mathrm{CKL}_{\rm sep}(1;A,C)$ fails on $\overline{\mathbb D}$ for every
$$A<\sup_{N\ge2}\frac{\log\big(\tfrac23 f_\alpha(N-1)\big)}{\log 3}.$$
With $N=3$ and Corollary `cor:q3` ($f_\alpha(2)=P_2(\alpha)=2.518\ldots$), the right-hand side is at least $0.47$. For all of R1 along the golden route, the unboundedness of $f_\alpha$ suffices, which is weaker than (H). For R2 along the golden route, a polynomial lower bound for $f_\alpha$ is needed, which (H) supplies.
- **Lemma 2.2 removes (H) from the qualitative conclusion of `prop:unbounded`** (Remark 2.3(b)).

## 7. Numerical checks (evidence only)

The code is `targets/leja-complex/code_blind_B/checks_blind_B.py`, and its output is `checks_blind_B.txt`. It runs in about half a minute, single-threaded, and ends with "ALL CHECKS PASSED".

**Exact dynamic program.** Set $B(a,b)=\prod_{a\le j<b}|y_b-y_j|\big/\prod_{a<j\le b}|y_0-y_j|$. Then $\tau^{-m}R_{\mathbf n}=\prod_l\tau^{-1}B(n_l,n_{l+1})$. So $\log I_\tau$ is a shortest-path length in the complete acyclic graph on $\{0,\dots,q\}$:

$$V(0)=0,\qquad V(b)=\min_{0\le a<b}\big[V(a)+\log\tfrac1\tau+\log B(a,b)\big],\qquad \log I_\tau=V(q).$$

The cost is $O(q^2)$, and the computation is exact up to rounding. The brute force enumerates all $2^{q-1}$ switching sequences.

| Check | What is compared | Result |
|---|---|---|
| [A] | Dynamic program vs brute force (double precision): 576 cases, $q\le12$, $\tau\in\{1,0.7,0.3\}$ (Sudler, binary, random, stacked) | max difference $8.4\cdot10^{-15}$ |
| [A'] | The same in 50-digit arithmetic, 8 cases | $2.1\cdot10^{-50}$ |
| [B] | $\log I_1$ of the Sudler configuration vs $\log f_\alpha(q-1)$ (`prop:sudler`), $q\le400$ | $1.0\cdot10^{-11}$ |
| [C] | Lemma 2.2: $\log I_1(\beta^{(q)})$ vs $s(q-1)\log2$, all $q\le1024$ | $1.2\cdot10^{-13}$ |
| [C'] | Lemma 2.1: Leja values vs $2^{s(k)}$, $k\le256$; grid maximum of $\lvert\omega_k\rvert$ never exceeds $2^{s(k)}$ | $6.7\cdot10^{-14}$; excess $0$ |
| [D] | Lemma 2.4 on 774 stacks (Sudler, binary and random circle blocks; $\lambda\in\{3,4,10\}$; $L\le6$): both bounds, and separation with $\Delta=\lambda^{1-L}\min(\sigma,2/3)$ | both bounds hold, lower slack $\ge-1.8\cdot10^{-12}$ (rounding at equality, see Corollary 2.5); separation holds in all cases |
| [D'] | Corollary 2.5: $\log I_1(Y)$ vs $(L-1)\log\frac23+pL\log2$, $p,L\le6$ | $5.4\cdot10^{-12}$ |
| [E] | $I_\tau\ge I_1$ on stacks, $\tau\in\{0.9,0.5,0.1\}$ | holds |

[F] lists Theorem 4.1 along $Y_p$, $p\le9$ ($q\le4608$). In every row the computed $\log I_1(Y_p)$ equals $p^2\log2-(p-1)\log\frac32$. The computed canonical ratio agrees with $\log\big(3^{p-1}/\min\{1,2\sin(\pi2^{-p})\}\big)$ within $4.8\cdot10^{-14}$.

| $p$ | $q$ | $\log I_1(Y_p)$ | $\log(D^*/\Delta^*)$ | $\log I_1/(\log(D^*/\Delta^*))^2$ |
|---|---|---|---|---|
| 3 | 24 | 5.4274 | 2.4646 | 0.89 |
| 5 | 160 | 15.7068 | 6.0239 | 0.43 |
| 7 | 896 | 31.5314 | 9.6059 | 0.34 |
| 9 | 4608 | 52.9012 | 13.1894 | 0.30 |

The last column decreases towards $\log2/(\log6)^2\approx0.216$, because $\log(D^*/\Delta^*)=p\log6+O(1)$ and $\log I_1=p^2\log2+O(p)$. The proven constant $c=\log2/(2(\log6)^2)\approx0.108$ is half of this limit, which leaves room for the lower-order terms at every $p$.

[G] gives the golden stacks for $m\le9$. For example, at $m=9$, $\log I_1=30.08$, against the lower bound $29.23$ of Lemma 2.4(c) and the upper bound $34.77$ of Lemma 2.4(d).

## 8. Literature findings

**Search.** On 2026-12-20 I read the full texts of [AN] (arXiv:2111.04607v1), [Po] (arXiv:2607.01836v2) and [Ch15] (arXiv:1503.01731v1). I downloaded [Ha] (arXiv:2111.12974v1) but use it only through main.tex. I also ran web searches on:
- the Andrievskii–Nazarov Key Lemma for complex points;
- Lebesgue constants of Leja and quasi-Leja sequences on uniformly perfect planar sets;
- pseudo-Leja sequences of the disc;
- Leja sequences of the disc with an interior starting point.

**Findings.**

1. **Nothing settles Problem `prob:ckl`.** I found no work that settles it, and no work that contains a separated planar configuration with $I_\tau$ super-polynomial in $D/\Delta$. As far as I can tell, Lemma 2.4 (stacking on concentric circles) and Theorems 3.1 and 4.1 are new.
2. **[AN]** V. Andrievskii and F. Nazarov, J. Approx. Theory 275 (2022), 105699; arXiv:2111.04607v1.
   - §2, p. 5, says only that "the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it", with no configuration.
   - Their real example (§3, pp. 6–7) is $x_0=0$, $x_j=(-\Lambda)^{j-1}$ with $\Lambda=1+\tau^{-1}$. It has $I_\tau=\tau^{-1}(\tau^{-1}+(\tau+1)^{-1})^{q-1}$, exponential in $q$, but only polynomial in $D/\Delta=\Lambda^{q-1}$.
   - §5 proves $I_\tau\le\tau^{-1}(2/\tau)^{q-1}$ for real points.
3. **[Po]** C. Pouchol, arXiv:2607.01836v2 (2026, unrefereed).
   - Lemma 1.1 is the real Key Lemma with exponent $\gamma_\tau$.
   - Remark 1.1: $x_0=0$, $x_j=(-2)^{j-1}$ gives $I_1=(3/2)^{q-1}=(D/\Delta)^{\log_2(3/2)}$, with $D=2^{q-1}$ and $\Delta=1$.
   - The paragraph "Limitations and perspectives" says that an extension to regular compact $K\subset\mathbb C$ "requires significantly new ideas".
   - There is no planar configuration. His example is a one-dimensional stack with one point per level. Lemma 2.4 is a planar stack whose levels are whole circle blocks, which is what makes the gain per level, $I_1(w)$, unbounded.
4. **[BCC] and [Ch15].**
   - [BCC] L. Białas-Cieź and J.-P. Calvi, Ann. Mat. Pura Appl. (4) 191 (2012), 53–75, describes the Leja sequences of $\overline{\mathbb D}$ started on $\mathbb T$.
   - [Ch15] M. A. Chkifa, Curves and Surfaces, Lecture Notes in Comput. Sci. 9213 (2015), 109–128; arXiv:1503.01731. Its formula (2.4) is the bit-reversal sequence $v_k$, and its Theorem 2.2 gives $|w_{E_k}(e_k)|=\sup_{\partial U}|w_{E_k}|=2^{\sigma_1(k)}$, which is Lemma 2.1.
   - Neither considers $I_\tau$ or a point at the centre.
5. **[To]** V. Totik, J. Approx. Theory 287 (2023), 105863. It proves subexponential growth for Leja and $\tau$-Leja sequences on every compact set of positive capacity. From the abstract and the citing literature, it does not go through a Key Lemma and says nothing about $I_\tau$ for separated configurations. I did not read its full text.
6. **[Ha]** M. Hauke, Acta Arith. 204 (2022), 41–82. It is relevant only to (H), which none of the verdicts needs.

## 9. Final verdicts

| Claim | Verdict | Smallest missing step |
|---|---|---|
| R1 | VALID (proved without (H): Theorem 3.1) | none |
| R2 | VALID (proved without (H), $c=\log2/(2(\log6)^2)$: Theorem 4.1; under (H) also Theorem 4.3) | none |
| R3 | VALID WITH FIXES (proved without (H); "strictly stronger" holds for $\tau=1$ and growth polynomial for each sequence started in $\mathbb D$, not for $\tau<1$ or uniform exponents: Section 5.3) | none |

No claim is NOT RECONSTRUCTED, so there is no missing step.

## Errata after hostile audit C

**Status.** Written 2026-12-20, 23:03 PT (Pacific).
- Source: `targets/leja-complex/audit_hostile_C.md`, §10 "Required fixes". The audit covered this file at md5 `2e730dd57fa6c9e58fbfcd45704f25d8` (387 lines).
- Sections 0–9 above are left exactly as audited, and the line numbers below refer to them. Where a quoted passage conflicts with this section, the text given here replaces it.
- No fix changes a verdict. R1 is VALID, R2 is VALID and R3 is VALID WITH FIXES, all without (H).
- For F3 and F7 I re-read both arXiv versions of [Ch15], v1 (5 Mar 2015) and v2 (16 May 2015), downloaded to `/tmp/blindB_lit/`.
- For F7 I re-ran the separation check of [D] in memory, writing no file.

### F1 (line 207, remark after Theorem 3.1): applied

**Original:** "By Fact 1.3, the violation holds for every admissible pair, in particular for $(D^*,\Delta^*)$."

This is false for $A>0$. If $(D,\Delta)$ is admissible, so is $(D,\varepsilon\Delta)$ for every $\varepsilon\in(0,1]$, and $C\big(D/(\varepsilon\Delta)\big)^A\to\infty$ as $\varepsilon\to0$. So for admissible pairs with a large enough ratio, the inequality of `def:ckl` holds. Fact 1.3 itself (line 57) is correct: the canonical pair has the smallest ratio, so a violation for some admissible pair is equivalent to a violation for $(D^*,\Delta^*)$.

**Corrected text:** "By Fact 1.3, the violation is also witnessed by the canonical pair $(D^*,\Delta^*)$, the admissible pair with the smallest ratio $D/\Delta$."

The remark is used nowhere. Theorem 3.1 uses the explicit pair $(1,3^{1-L}2^{-p})$, and Theorem 4.1 uses only $1\le D^*/\Delta^*\le D/\Delta$.

### F2 (lines 188–192, canonical pair of a binary stack): applied

**Original:** "All the minimising pairs found in the proof of Lemma 2.4(b) occur among $y_0,\dots,y_{q-1}$: … $r_1w_1$ with $r_2w_1$."

The proof of Lemma 2.4(b) bounds cross-block distances only by $(1-\lambda^{-1})r_1=\frac23r_1$. For $p\le3$ this is smaller than $r_1\min\{1,\sigma(w)\}$, so those bounds do not determine $\Delta^*$. Also, the pair $r_1w_1$, $r_2w_1$ is not a minimising pair.

**Corrected argument.** Let $L\ge2$, $\lambda=3$ and $w=\beta^{(2^p)}$, so $\sigma(w)=2\sin(\pi2^{-p})$.
- With $y_0$: $|y_j-y_0|=r_{\beta(j)}\ge r_1$, with equality for every point of block 1.
- Inside block $k$: $|y_i-y_j|\ge r_k\sigma(w)\ge r_1\sigma(w)$, with equality for a closest pair of block 1.
- Across blocks $k<k'$: $|y_i-y_j|\ge r_{k'}-r_k\ge r_{k+1}-r_k\ge r_2-r_1=2r_1>r_1$. Equality holds for $r_1w_1$ and $r_2w_1$, so cross-block pairs never attain the minimum.

Hence $\Delta^*=r_1\min\{1,\sigma(w)\}=3^{1-L}\min\{1,2\sin(\pi2^{-p})\}$. It is attained by $y_0$ with a point of block 1, or by two points of block 1. All of these have indices at most $N\le q-1$, because $L\ge2$, so they are among the points constrained by `def:ckl`. Also $D^*=r_L=1$.

This confirms the formula at line 192 and in Theorem 4.1(i); table [F] agrees with it to $4.8\cdot10^{-14}$. The formula is not load-bearing.

### F3 (line 76 and §8, item 4: equation number in [Ch15]): applied

**Original, line 76:** "… in bit-reversal order [Ch15, (2.4)] …"

**Original, §8 item 4:** "[Ch15] … arXiv:1503.01731. Its formula (2.4) is the bit-reversal sequence $v_k$ …"

The equation number depends on the arXiv version:
- In arXiv:1503.01731v1 the bit-reversal formula, $e_k=\exp(i\pi\sum_ja_j2^{-j})$ for $k=\sum_ja_j2^j$, is (2.4).
- In v2, whose title matches the published chapter and main.tex, the same formula is (2.3). There (2.4) is the unrelated identity $\lambda_{F_k,2}(z)=\lambda_{E_k,2}(z/\rho)\Rightarrow\mathbb L_{F_k,2}=\mathbb L_{E_k,2}$.
- Theorem 2.2 keeps its number and its second bullet in both versions.

**Corrected text for line 76:** "$(v_k)$ is the Leja sequence of $\mathbb T$ started at $1$ in bit-reversal order (the bit-reversal formula of [Ch15, §2]: (2.4) in arXiv:1503.01731v1, (2.3) in arXiv:1503.01731v2), and the identity is [Ch15, Theorem 2.2] …"

**Corrected text for §8, item 4:** "[Ch15] M. A. Chkifa, Curves and Surfaces, Lecture Notes in Comput. Sci. 9213 (2015), 109–128; arXiv:1503.01731 (v1 of 5 Mar 2015, v2 of 16 May 2015). The bit-reversal formula of its §2 ((2.4) in v1, (2.3) in v2) is the sequence $v_k$, and its Theorem 2.2 (the same in both versions) gives $|w_{E_k}(e_k)|=\sup_{\partial U}|w_{E_k}|=2^{\sigma_1(k)}$, which is Lemma 2.1."

### F4 (Step 3 of Lemma 2.4(c), lines 153–161): applied

**Original:** "Let $\nu_1<\dots<\nu_p=\mu_k$ be the switching points in $B_k$ … Then $\mathbf n'=(0,\nu'_1,\dots,\nu'_p)$ is a switching sequence for $w^{(M_k)}$ …" Line 161 then adds: "This holds also when $M_k=0$, where both sides equal $1$."

The definition of $\mathbf n'$ assumes that $B_k$ contains a switching point. Insert the following case split before it.
- **Case 1: $B_k$ contains no switching point.** Then $\mu_k=s_k$ is not a switching point and $M_k=0$. No index is internal, and $\mathbf n'$ is not defined; it is not needed. All $N-1$ indices $s_k\le j\le t_k-1$ are external. The internal product is empty, and the claim reads $1\ge I_1(w^{(0)})=I_1(w_0,w_1)=1$.
- **Case 2: $B_k$ contains a switching point.** Then $p\ge1$, and the paragraph applies as written. This includes $M_k=0$, where $\mu_k=s_k$ is the only switching point in $B_k$, $\mathbf n'=(0,1)$ and $R_{\mathbf n'}(w^{(0)})=1$.

In both cases the chain displayed after line 161 holds unchanged. In Case 1, by Step 1 with $M=0$, it reads
$$\prod_{j=s_k}^{t_k-1}\rho_j\ \ge\ (\lambda-1)^{N-1}\ \ge\ I_1(w)\Big(\frac{\lambda-1}{2}\Big)^{N-1}\ \ge\ I_1(w).$$

### F5 (line 373, author name): applied

**Original:** "[BCC] L. Białas-Cieź and J.-P. Calvi, …"

**Corrected text:** "[BCC] L. Białas-Cież and J.-P. Calvi, …", as in main.tex (`Bia{\l}as-Cie{\.z}`).

### F6 (line 350, golden stack at $m=9$): applied

**Original:** "… against the lower bound $29.23$ of Lemma 2.4(c) and the upper bound $34.77$ of Lemma 2.4(d)."

The upper bound is $8\log\frac43+32.4747=34.7762$, so "34.77" was a truncation.

**Corrected text:** "… against the lower bound $29.23$ of Lemma 2.4(c) and the upper bound $34.78$ of Lemma 2.4(d)."

The other two values in the sentence are correctly rounded: $30.08$ for $30.0847$ and $29.23$ for $29.2310$.

### F7 (line 335, table row [D], and the attribution of [Ch15, Theorem 2.2]): applied

**Original row [D]:** "… both bounds, and separation with $\Delta=\lambda^{1-L}\min(\sigma,2/3)$ | … separation holds in all cases"

The script (`checks_blind_B.py`, line 280) uses this threshold for every $\lambda$.
- For $\lambda=3$ it equals $\Delta_Y=\lambda^{1-L}\min\{\sigma,1-\lambda^{-1}\}$ of Lemma 2.4(b). For $\lambda\in\{4,10\}$ it is weaker.
- One gap beyond audit C: the helper `sep_data` takes the minimum over pairs among $y_0,\dots,y_{q-1}$ only. Lemma 2.4(b) claims separation over all pairs, including $y_q$.

**Corrected text for the row:** "… both bounds, and separation $\ge\lambda^{1-L}\min(\sigma,2/3)$ among $y_0,\dots,y_{q-1}$; this equals $\Delta_Y$ for $\lambda=3$ and is weaker for $\lambda\in\{4,10\}$ | … holds in all cases."

**Supplementary check.** I ran the same 774 stacks in memory: the same blocks, the same seed and the helpers of `checks_blind_B.py`, with no file written. I used the exact threshold $\lambda^{1-L}\min\{\sigma(w),1-\lambda^{-1}\}$ and took the minimum over all pairs $0\le i<j\le q$.
- The smallest ratio of minimal distance to $\Delta_Y$ is $1.000000000000$, attained in 630 cases.
- $|y_i|\le1$ throughout.

This agrees with audit C's own check (b).

**Attribution note** (the optional part of F7). [Ch15] does not prove its Theorem 2.2; it refers to earlier work.
- v1 says "The proofs of these properties can be found in [3, 5, 6]". These are [CP], [Ch13], and a further paper of Chkifa on hierarchical sampling.
- v2 says the properties "can be easily checked for the simple sequence defined in (2.3) and are given in [3, 6] for more general Leja sequences". These are [CP] and [Ch13].

The proof of Lemma 2.1 in §2.1 is self-contained, so nothing depends on this.

### Another correction found while applying the fixes (not in audit C)

The docstring of `check_binary_stack_exact` in `code_blind_B/checks_blind_B.py` (line 291) calls the exact value of binary stacks "Corollary 3.2". In this report it is Corollary 2.5. The printed output line [D'] carries no such label. I did not change the script, because this errata is the only edit permitted.
