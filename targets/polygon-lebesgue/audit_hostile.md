# Hostile audit (with literature duty) — polygon-lebesgue (P006-Q1 = N135; companion N136 = P006-Q2)

Curated by Paata Ivanisvili

Role: hostile auditor with literature duty, 2026-12-07. Audited version: `constructor_A.md` **version 4** (63 024 bytes, 03:59;
unchanged during the audit) and the claim ledger of `NOTE.md` (C1–C10). Primary source: the Nazarov–Podkorytov TeX draft `kkr.tex`
(web-archive copy of the file on the first author's home page, 1573 lines; kept in `/tmp`, not in the repository), cited as [NP]
with **draft line numbers**. Independent code and outputs: `code_audit/` (at most 2 cores; every file < 10 kB). I did not read
`AUDIT.md`, `blind_*.md` or `code_blind*`.

## 0. Summary

* **No fatal error found.** I read §§1–9 of `constructor_A.md` v4 line by line and re-derived every estimate that carries weight:
  the exact peak formula, the reductions $\alpha\to p_n/q_n$ (homogeneous and inhomogeneous case analysis), the separation constant
  $c=1/(A_n+2)$, the core-overlap sum $\Xi$, the $L^2$ bound for the majorant, the weak-type step, the evaluation of the core term
  (Step 6), the polygon decompositions (Lemmas 8, 10), the cone computation for $\iint|\widetilde{\mathcal D}|$ (Lemmas 7, 7′), the transversality
  bound (Proposition 12(b)) and the two-line phase cancellation (Lemma 5′). Everything holds as written. The only defect of substance
  is that the general-polygon results are proved for **integer** $\lambda$ only, while [NP] (lines 436–438) let $\lambda\to+\infty$ through the
  reals; the repair is a one-line change in Lemma 10 (fix F1, §5). The triangle $W_\alpha$ is unaffected, since its lattice set depends only on
  $\lfloor\lambda\rfloor$.
* **Verdicts.** Theorem 1, Theorem 2, Corollary 3(a)(b)(d), Corollary 4: **VALID**. Corollary 3(c) and the "no limit" half of
  Corollary 4: **VALID** as stated, i.e. resting on [NP, (4)], whose proof in [NP §5] (lines 1044–1202) I checked; it is complete for
  every fixed $M>2$ and its hypothesis is exactly $\mu(\alpha)>2$. Theorems 1′, 2′, Lemma 2′, Lemmas 7, 7′, 8, 11, Proposition 9: **VALID**.
  Lemma 10, Proposition 12, Corollary 5, Proposition 6 (with Lemma 5′): **VALID WITH FIXES** (F1 only; F2 is an optional sharpening, F3 a
  tagging requirement).
* **Numerics** (independent code) confirm all exact identities (Lemma 1 to $10^{-48}$; Lemmas 2, 2′, 4 with zero mismatches) and are
  consistent with the asymptotic claims (golden ratio and $\sqrt2-1$ up to $\lambda\approx6\cdot10^7$; Theorem 1 with random phases; Theorem 2 with
  a partial quotient $10^5$). As expected for errors of order $\log\lambda\log\log\lambda$, they cannot pin the constant $\frac2{\pi^3}$ to better than
  about 10% without fitting that term. They are evidence only, not proof.
* **Literature.** As late as 2020–21 both questions are stated as open in print (Kolomoitsev–Liflyand, PAMS 2021: "the intriguing
  problem is whether the numbers $\omega$ and $\Omega$ are equal or not"; Kolomoitsev–Lomako 2021: "Generally, asymptotic properties ... are
  unknown, see [NP]"). I found no later work on irrational slopes. zbMATH lists 9 documents citing [NP], and none resolves N135/N136.
  Theorems 1, 2, 1′, 2′, Corollaries 3(a,b,d), 4, 5 and Proposition 6 are **NEW AS FAR AS WE CAN TELL**. The tools (Lemmas 1–5,
  formula (*), the decompositions, the "no limit" statements) are **KNOWN**.
* **Consequence (subject to the blind reconstruction required by `ROLES.md`).** N135 is answered **yes**: for $W_\alpha$ with $\alpha$ the golden ratio,
  $L_\lambda/\log^2\lambda\to\frac8{\pi^3}$, and more generally whenever $\mu(\alpha)=2$. With F1, the same holds for polygons all of whose slopes are irrational
  (e.g. $\frac{12}{\pi^3}$ for a triangle with three quadratic-irrational slopes). N136 is answered: $\omega=\Omega=\frac2{\pi^3}$.

## 1. Final verdict per claim

| Claim (constructor_A v4) | Ledger | Verdict | Novelty |
|---|---|---|---|
| Lemma 1 (exact peak formula) | C1 | VALID | KNOWN (finite Fourier series of the sawtooth; used in [NP §5], lines 1074–1077) |
| Lemma 2 ($\alpha\to p_n/q_n$, error $O(\log\lambda)$) | – | VALID | KNOWN ([NP §3], lines 787–800; used in [NP §5], line 1060) |
| Lemma 3 (weak type (1,1)) | – | VALID | KNOWN (Kolmogorov; Boole/Loomis) |
| Lemma 4 ($(\mathrm S_c)$ with $c=1/(A_n+2)$) | – | VALID (constant sharp, §3) | KNOWN (best approximation) |
| Lemma 5 | – | VALID | KNOWN |
| Lemma 6 (i)–(iv) | – | VALID | standard |
| **Theorem 1** (rational model under $(\mathrm S_c)$) | C2 | **VALID** | NEW AS FAR AS WE CAN TELL |
| **Theorem 2** | C2 | **VALID** | NEW AS FAR AS WE CAN TELL |
| Corollary 3(a) (bounded type, $\frac2{\pi^3}$) | C2 | VALID | NEW AS FAR AS WE CAN TELL |
| Corollary 3(b) ($\mu=2\Rightarrow$ limit $\frac2{\pi^3}$) | C3 | VALID | NEW AS FAR AS WE CAN TELL |
| Corollary 3(c) (limit exists iff $\mu=2$) | C3 | VALID ("only if" = [NP (4)], cited; proof in [NP §5] checked, §2.9) | "if": NEW; "only if": KNOWN |
| **Corollary 3(d)** ($\omega=\Omega=\frac2{\pi^3}$; N136) | C3 | **VALID** | NEW AS FAR AS WE CAN TELL |
| Lemma 7 (integral term, no parallel sides) | – | VALID | KNOWN (value $\frac{2s}{\pi^3}$ stated in [NP §0, 2)], lines 455–459) |
| Lemma 8, Proposition 9 (formula (*)) | – | VALID | KNOWN ([NP §0, 3)], lines 463–470; [NP §1]; Podkorytov 1988) |
| **Corollary 4** ($W_\alpha$: $\frac8{\pi^3}$ iff $\mu=2$; N135) | C4 | **VALID** | "if": NEW AS FAR AS WE CAN TELL; "no limit": KNOWN ([NP]) |
| Theorem 1′, Theorem 2′ (inhomogeneous, any window) | C6 | VALID | NEW AS FAR AS WE CAN TELL |
| Lemma 2′ | C6 | VALID | routine extension of [NP §3] |
| Lemma 7′ (= [NP §6 Prop. 2 I]) | C10 | VALID | statement KNOWN ([NP], lines 1512–1517, outline only); full proof new |
| Lemma 10 (decomposition for general $W$) | C10 | VALID WITH FIXES (F1) | KNOWN ([NP §6], outline) |
| Lemma 11 (concentration) | C10 | VALID | new tool |
| Proposition 12(a) (general form of (*)) | C10 | VALID WITH FIXES (F1) | KNOWN in substance ([NP §6]) |
| Proposition 12(b) (= [NP Prop. 2 II] for exponent-2 slopes) | C10 | VALID WITH FIXES (F1) | statement KNOWN ([NP], lines 1520–1532, all polygons, outline); full proof for exponent 2 new |
| **Corollary 5** (no parallel sides: $\frac2{\pi^3}(s+s')$) | C7 | **VALID WITH FIXES (F1)** | NEW AS FAR AS WE CAN TELL |
| **Proposition 6** with Lemma 5′ (parallel sides on $\le2$ lines) | C8 | **VALID WITH FIXES (F1)** (F2 optional) | NEW AS FAR AS WE CAN TELL |
| Remark "(converse, partial)" after Corollary 5 | – | VALID as a reduction; its final "no limit" rests on [NP §6 II] (lines 1527–1532: the inhomogeneous terms "satisfy (1)–(4)"), which NP give only in outline. Keep it tagged [conditional] (F3) | – |
| §10 numerics | C5 | consistent with my independent runs; evidence only | – |
| §11 item 1 (general formula) | C9 | not a claim: conjecture. Its extra term $\sum_{m<n}\log^2\frac{q_{m+1}}{q_m}$ is within the error bound of Theorem 2, so it does not contradict it | – |

## 2. Detailed checks

### 2.1 Lemma 1 (exact formula)
The DFT computation is correct: with $s\equiv pu$, $\hat f(-pk)=q^{-2}\sum_{s<q}s\,\omega^s$ with $\omega=e(k/q)$, and $\omega F=F+q$ gives $F=q/(\omega-1)$, so
$\hat f(-pk)=w_k=\frac1{q(e(k/q)-1)}$. Summing over $0\le v\le\lambda$ gives $S_\lambda=w_0D_\lambda+\sum_{K_q}w_kD_\lambda(\cdot-x_k)$ with $x_k=\{pk/q\}$; the sign of $x_k$
is consistent with $e(-pkv/q)e(vt)=e(v(t-x_k))$. The bounds $\frac1{2\pi|k|}\le|w_k|=\frac1{2q\sin(\pi|k|/q)}\le\frac1{4|k|}$ follow from $2x\le\sin\pi x\le\pi x$ on $[0,\frac12]$.
Checked exactly (50 digits) for eight fractions (§3). This is the classical finite Fourier expansion of the sawtooth; [NP] use it in the
form $\sum_v\{\frac pqv\}e^{2\pi ivt}=\sum_k\hat\varphi(k)D(t+k\frac pq)$ (line 1077).

### 2.2 Lemma 2 (reduction), and its use for $q_n\le\lambda<q_{n+1}$
The hypothesis needed is $|\gamma|\lambda<1/q$ with $\gamma=\alpha-p/q$. For convergents $|\gamma|<\frac1{q_nq_{n+1}}$, so $\lambda<q_{n+1}$ suffices: this is the
form "$|\alpha-p/q|\le1/(q\lambda)$" of the task. The lower restriction $q_n\le\lambda$ is not needed for Lemma 2; it is needed only in Theorem 2 to make
$q=q_n\le\lambda$, so that $L\le\log\lambda+2$. Case analysis: if $q\nmid v$ then $\{pv/q\}\in[\frac1q,1-\frac1q]$ and $\{\alpha v\}=\{pv/q\}+\gamma v$. If $q\mid v$ then
$\{\alpha v\}=\gamma v+\mathbb 1[\gamma v<0]$. Hence the difference is $\gamma\sum ve(vt)+\mathbb 1[\gamma<0]\sum_{1\le j\le\lambda/q}e(jqt)$, with norms $\le C\log\lambda/q$ and
$\le\Lambda_{J-1}$. Correct. I checked the identity exactly for all $0\le v<q_{n+1}$, both signs of $\gamma$, and partial quotients up to 3000 (§3). The
same reduction, under the same hypothesis $|\alpha-p/q|\le1/(q\lambda)$, is in [NP §3], lines 787–800.

### 2.3 Lemma 3 (weak type)
$D_N(x)=(e((N+1)x)-1)/(e(x)-1)$ and $\frac1{e(x)-1}=-\frac12-\frac i2\cot\pi x$ give the displayed decomposition. Kolmogorov's inequality for
conjugate functions of finite measures, or Boole's equality via the three-term expansion of $\cot$, gives $C_W=\max(4C_K,2)$. Correct.
Only $\sum|c_j|$ enters, so the bound is uniform in the phases and in $N$. The variant used for Theorem 1′ (two measures $\nu_2,\nu_3$ with
$\|\nu_2\|=\|\nu_3\|=\sum|c_j|$) has the same two-term structure as in Lemma 3, so "with the same constant" in §9.2 is correct.

### 2.4 Lemma 4 (separation)
Case $m\ge1$: best approximation gives $\|d\theta\|\ge|q_m\theta-p_m|=\frac1{q_m\theta_{m+1}+q_{m-1}}\ge\frac1{(a_{m+1}+2)q_m}\ge\frac1{(A_n+2)d}$, for $q_m\le d<q_{m+1}$, $\theta=p_n/q_n$, using
$\theta_{m+1}\le a_{m+1}+1$ (for $m=n-1$, $\theta_n=a_n$ exactly). Case $m=0$: $\{d\theta\}=d/\theta_1\in[\frac1{a_1+1},\frac{a_1-1}{a_1}]$. Correct. Numerically
$\min_{n}(A_n+2)\min_{0<d<q_n}d\|dp_n/q_n\|=1$ exactly for the golden ratio and for $[0;1^9,3000,\dots]$, so the constant $\frac1{A_n+2}$ is attained.
Only $\log(1/c)$ enters later, so this sharpness is harmless.

### 2.5 Lemma 5
$|D_\lambda|\le N$ near $0$; $0\le\frac1{\sin\pi\delta}-\frac1{\pi\delta}\le1$; $|\sin\pi u|=\frac2\pi+g(u)$ with $g$ of mean $0$, so $\int_a^bg/u=O(1)$ for $a\ge1$. Constant
$\frac4{\pi^2}$, uniformly in $r\le\frac12$. Correct.

### 2.6 Lemma 6
(i) The points $y_d$, $1\le d\le D$, are $c/D$-separated and avoid $(-c/D,c/D)$. Correct. (ii) Layer cake: the integrand vanishes for
$s\ge D/c$ because $\|y_d\|\ge c/d\ge c/D$. Correct. (iii) $\sum_{k\ne0,d}\frac1{|k||k-d|}\le\frac{4(1+\log|d|)}{|d|}$; the dyadic blocks give $\frac4cL(L+\log\frac1c)$
each, with at most $2L$ blocks. Correct; this is the place where the $L^3/c$ size of $\Sigma_2$ is decided, and the bound is sound. The
constructor's numerics put $\Sigma_2c/L^3$ in $[0.2,1]$, far below 64. (iv) Correct.

### 2.7 Theorem 1 (the heart of the matter)
* (7.1): $|w_0|\Lambda_\lambda\le\frac12\Lambda_\lambda$. Correct.
* The constructor's "Basic facts" (F1)–(F4) of §7 (not the fixes F1–F3 of §5 below). Correct; in particular $|D_\lambda(\delta)|\le\frac1{2\|\delta\|}$ and $|w_k|\le\frac1{4|k|}$ give $|T_k|\le\frac18\phi_k$.
* **Step 1 (overlaps). This is where I looked hardest for a gap.** Cores are *not* disjoint in general: the core of radius $\frac1{Y'}$ around $x_1$
  can contain $x_{k'}$ for $|k'|\approx q/2$, because $\|x_1-x_{k'}\|$ can be as small as $\frac{2c}q\ll\frac1{Y'}$. The proof does not need disjointness. For
  $|k|\le|k'|$ with intersecting cores it shows $D_{kk'}\ge2r_{k'}$: otherwise $\frac c{2|k'|}\le D_{kk'}<\frac2{|k'|Y'}$, i.e. $Y'<4/c$, which is false. Hence on
  $\mathrm{core}_{k'}$, $\|t-x_k\|\ge D_{kk'}/2$, and $\int_{\mathrm{core}_{k'}}\phi_k\le\frac4{|k||k'|Y'D_{kk'}}$. So nested cores are charged to $\Sigma_2$, and
  $\Xi\le\frac4{Y'}\Sigma_2\le\frac{64\Theta}L$. Correct.
* **Step 2 ($L^2$ bound).** I re-derived $J\le\frac4D(3+\log^+\frac Dr+\log^+\frac D{r'})$: near $a$ the second factor is $\le\frac2D$, near $b$ symmetric, and the rest
  uses $\frac1{xy}\le\frac12(x^{-2}+y^{-2})$. Also the diagonal $\frac4r$, $\log(qY')\le4L+\log\frac1c$ (valid for $L\ge2$), the off-diagonal $\frac{10\Theta}{16}\Sigma_2$, and the
  total $\le\frac{41}cL^2\Theta^2$ (since $\Theta\ge L$). Then $\int_GM\le|G|^{1/2}\|M\|_2\le\sqrt{c/L^2}\cdot7c^{-1/2}L\Theta=7\Theta$. Correct.
* **Step 3 (cores).** $k^*(t)$ maximises $\phi_k(t)$, so $t\in\mathrm{core}_{k^*}$. Other terms whose core contains $t$ satisfy $|T_k|\le\frac18\min(\phi_k,\phi_{k^*})$ and are
  charged to $\Xi$. Terms whose core misses $t$ are $\le M$. (7.3): $\{k^*=k\}\subseteq\mathrm{core}_k$, and on $\mathrm{core}_k\setminus\{k^*=k\}$ there is $k'=k^*(t)$ with
  $\phi_{k'}\ge\phi_k>Y'$, so $t\in\mathrm{core}_k\cap\mathrm{core}_{k'}$. Correct.
* **Step 4 (off cores).** $|S'|\le M$ on $G^c$; $\int_{\{|S'|\le Y\}}|S'|\le C_1(1+\log^+(Y/C_1))$ by the layer cake with Lemma 3. Large values: Cauchy–Schwarz
  against $M$ with $|\{|S'|>Y\}|\le C_1/Y$, giving $7\sqrt{C_W/2}\,\Theta/L$. Correct. The choice $Y=L^5/c$ balances the two terms, and
  $Y/C_1=2L^4/(C_Wc)$.
* **Step 6 (main term).** $\mathcal M=\sum_k|w_k|\int_{-r_k}^{r_k}|D_\lambda|=\frac4{\pi^2}\sum_k|w_k|\log^+(\lambda r_k)+O(L)$ by Lemma 5 and Lemma 6(iv). Replacing $|w_k|$ by $\frac1{2\pi|k|}$
  costs $\frac1{2q}h\le\frac1{2q}$ per term, i.e. $\le2+\log^+\frac\lambda q$ in total. The harmonic-log sums are right. The passage from $X=\lambda/Y'$ to $\lambda$ costs
  $2\log\lambda\log Y'=O(\log\lambda(\log L+\log\frac1c))$. The correction $(\log^+\frac\lambda q)^2$ arises from $K=\lfloor\min(X,q/2)\rfloor$. Correct.
  Sanity checks: (i) $q$ fixed, $\lambda\to\infty$: the main term is $\frac2{\pi^3}(2\log q\log\lambda-\log^2q)$, whereas the exact slope is
  $s_q=\frac4{\pi^2}(w_0+\sum_{K_q}|w_k|)=\frac4{\pi^3}\log q+O(1)$. The $O(1)\cdot\log\lambda$ discrepancy (0.215 $\log\lambda$ for $q=55$, §3) shows that the factor $\log\lambda$ in the
  error is genuinely needed, and it is present. (ii) $\lambda=q-1$: the main term is $\frac2{\pi^3}\log^2q$. NP's §5 never evaluates its
  $\mathrm{const}(q)$; it only needs that $\mathrm{const}(q)$ does not depend on $\ell$ (lines 1067, 1144–1147).
* Remark (1) of the constructor ("phases play no role") is correct. My random-phase test agrees to $\le0.17$ (§3).

**Verdict: Theorem 1 VALID.** The constant $\frac2{\pi^3}$ comes from Step 6, $\frac4{\pi^2}\cdot\frac1{2\pi}\cdot2\cdot\frac12=\frac2{\pi^3}$, and is right.

### 2.8 Theorem 2
Combine Lemma 2 ($\lambda<q_{n+1}$), Lemma 4 ($c=1/(A_n+2)$) and Theorem 1 with $q=q_n\le\lambda$: $L\le\log\lambda+2$, $\log L\le2\log\log\lambda$ for $\lambda\ge e^2$, and
$\log^+\frac\lambda{q_n}=\log\frac\lambda{q_n}$. Correct. The dependence on $A_n=\max_{m\le n}a_m$, and not just $a_{n+1}$, is genuine. Near-coincident peaks at
distance $\frac1{a_{m+1}q_m}$, $m<n$, enter through $(\mathrm S_c)$. For $\mu(\alpha)>2$ this term can be of order $\log^2\lambda$, which is why the constructor
correctly does not derive the "no limit" statement from Theorem 2.

### 2.9 Corollary 3 and [NP, (4)]
* (a): $\log\frac\lambda{q_n}<\log(A+1)$, so the bracket is $\log^2\lambda+O_A(1)$. Correct.
* (b): $\mu(\alpha)=2\iff\log a_{n+1}=o(\log q_n)$. The direction used: if $\log a_{n+1}\ge\epsilon\log q_n$ infinitely often, then
  $|\alpha-p_n/q_n|<\frac1{a_{n+1}q_n^2}\le q_n^{-2-\epsilon}$ infinitely often. Then $\log A_n=o(\log q_n)$ by the $m_0$ argument, and $\log\frac\lambda{q_n}\le\log(a_{n+1}+1)=o(\log\lambda)$.
  Correct.
* (c) "only if": $\mu(\alpha)>2$ gives some $M>2$ with $|\alpha-p/q|<q^{-M}$ infinitely often. That is exactly the hypothesis of [NP, (4)] (the
  Proposition of [NP §2], item 4), lines 661–663; Kolomoitsev–Liflyand restate it as item 3) of their Theorem C). **I checked the proof of (4)
  in [NP §5], lines 1044–1202.** Suppose the limit $L(\alpha)$ exists. For $\lambda=\ell q-1$, $1\le\ell\le q^{M-2}$, line 1060 gives $I_\lambda(\alpha)=I_\lambda(p/q)+O(\log\lambda)$. This is the
  reduction of [NP §3], lines 787–800, which line 1060 calls "§2"; it is valid since $\lambda\le q^{M-1}$ gives $|\alpha-p/q|\le1/(q\lambda)$.
  NP show $I_{\ell q-1}(p/q)=\frac4{\pi^3}\log q\log\ell+\mathrm{const}(q)+O(\log q\log\log q)$ (lines 1067, 1175–1201; the remainder
  $\sum_j\frac1{|k_j|}\log^+(|k_j||b_j|)$ is bounded via $\log^+x\le\epsilon x+2\log\frac1\epsilon$ with $\epsilon=1/\log q$). The O(1)$\cdot\log\ell$ term is $O(\log q)$ because $\log\ell\le(M-2)\log q$.
  Writing $\ell=q^x$, $0\le x\le M-2$, the existence of $L(\alpha)$ would force $L(\alpha)(1+x)^2=\frac4{\pi^3}x+L(\alpha)$ for all $x$ in an interval, which is
  impossible. The argument is complete for every fixed $M>2$, so (c) is VALID as cited. Consistency check: at $\lambda=q^{1+x}$ Theorem 2
  (when $q=q_n$ and $q_{n+1}>\lambda$) gives $\frac2{\pi^3}(1+2x)\log^2q$, which is NP's linear form with $\mathrm{const}(q)=\frac2{\pi^3}\log^2q$.
* (d): Borel–Cantelli gives $\mu(\alpha)=2$ a.e. NP's $\omega,\Omega$ are the a.e. values of $\liminf,\limsup$ ([NP §2], lines 684–702, via ergodicity of
  $\alpha\mapsto\{2\alpha\}$; restated as item 4) of Kolomoitsev–Liflyand's Theorem C). By (b), $\omega=\Omega=\frac2{\pi^3}$. Correct.

### 2.10 The triangle $W_\alpha$: Lemma 7, Lemma 8, Proposition 9, Corollary 4
* Lemma 7. The Gauss–Green formula has the right sign and normalisation (div of $e(x\cdot\zeta)\zeta/(2\pi i|\zeta|^2)$ is $e(x\cdot\zeta)$). Then the cone
  decomposition, the cost $\frac{|\tau|}{2\pi^2|\rho|^3}$ of replacing $\frac{|\rho|}{\rho^2+\tau^2}$ by $\frac1{|\rho|}$, the inner integral $\frac4\pi\log^+(\epsilon|\rho|)+O(1)$, and the value
  $\frac2{\pi^3}\log^2\lambda$ per edge. Correct; it agrees with [NP §0, 2)].
* Lemma 8. The Stieltjes identity with the atom at $0$ ($\{0^-\}=1$) is correct: for $A\in[0,1)$ both sides equal $1$. The Fourier series used,
  $\{x\}=\frac12-\sum_{r\ne0}\frac{e(rx)}{2\pi ir}$, has the right sign. The [NP] draft (line 577) writes "$+$", a slip, which the constructor does not inherit. Also
  $2\pi is\int_0^A\{x\}e(xs)dx$, the three $s$-ranges and $|\Delta(\xi)|\le C$ for $|\xi|\le\frac34$. Correct.
* Proposition 9. The split at $|s|=1/\log\lambda$, $\int_0^1|\Sigma_\lambda(t+\alpha s)|dt=I_\lambda(\alpha)$ for every $s$, $I_\lambda\le C\log^2\lambda$ and $\int|\widetilde{\mathcal D}(\cdot,s)|dt\le C_\alpha\log\lambda/|s|$. Correct.
* Corollary 4. $W_\alpha$ has slopes $0,\infty,\alpha$, so Lemma 7 gives $\frac6{\pi^3}$, and Corollary 3 adds $\frac2{\pi^3}$, giving $\frac8{\pi^3}$. The lattice set of $\lambda W_\alpha$ is
  $\{0\le m\le\lambda,\ 0\le n\le\alpha m\}$, which depends only on $\lfloor\lambda\rfloor$, so real $\lambda$ is covered. **VALID.** (In the normalisation of Kolomoitsev–Liflyand,
  $\mathcal L_{nW_\alpha}=\frac{24}\pi\log^2n+2\pi I_n(\alpha)+\dots$, this reads $\frac{32}\pi\log^2n$.)

### 2.11 Inhomogeneous sums: Theorem 1′, Lemma 2′, Theorem 2′
* Theorem 1′: $\{pm/q+\theta\}=\{\frac{pm+j_0}q\}+\frac{\beta_0}q$ (the numerator $<q$), and the shift of the peak phases by $e(-kj_0/q)$. Correct; checked exactly
  for four shifts (§3). §7 uses only $|T_k|$, Lemma 3 and $|E|=|D_N|$, so it transfers.
* Lemma 2′: the three cases $r_m\in[1,q-2]$, $r_m=0$, $r_m=q-1$, the sets $P_\pm$ (a residue class cut by a half-line), and $\|\sum me(mt)\|_1\le3CB\log(N+2)$ with
  $|\gamma|B<\frac1q$. Correct; checked exactly for four shifts and three continued fractions (§3).
* Theorem 2′: $N\le2B<2(a_{n+1}+1)q_n$ gives $\log^+\frac N{q_n}\le\log(2a_{n+1}+2)$. Correct.

### 2.12 General polygons: Lemma 7′, Lemma 10, Lemma 11, Proposition 12
* Lemma 7′. The tail bound follows from $|\hat\chi_W(\zeta)|\le\frac1{2\pi|\zeta|}\sum_e\min(\ell_e,\frac1{\pi|\zeta\cdot u_e|})$ and the angular integral $\le\frac2r(1+\log^+(\pi\ell_er))$, both re-derived;
  correct. Main term: the class-$j$ terms in cone $\Gamma_j$ give $\sum_{e\in j}\frac{(\zeta\cdot\nu_e)\hat\sigma_e}{2\pi i|\zeta|^2}=-\frac{\rho\mathcal H_j}{4\pi^2|\zeta|^2\tau}$. I checked the
  change of variables: for $y=\alpha x+\nu$, $c_e=\nu/\sqrt{1+\alpha^2}$, the $u_j$-coordinate is $\sqrt{1+\alpha^2}x+\alpha\nu/\sqrt{1+\alpha^2}$ and $\sigma_e=\varepsilon(\Gamma)$. So
  $\mathcal H_j(\tau,\rho)=\pm\mathcal G_\alpha(\sqrt{1+\alpha^2}\tau,(\rho+\alpha\tau)/\sqrt{1+\alpha^2})$, a linear bijection. Bohr means of uniformly almost periodic functions are
  limits along every Følner sequence, hence invariant under it. The iterated averaging (first in $\tau$, uniformly in $\rho$, then in $\rho$) and
  $J(R)=2\mathcal M\log^2R+o(\log^2R)$ are correct, and $\frac1{4\pi^2}J$ gives $\frac{\mathcal M}{2\pi^2}$. One edge gives $\mathcal M=\frac4\pi$ and $\frac2{\pi^3}$, consistent with Lemma 7.
* Lemma 10. The vertical-line decomposition $\chi_W=\sum\varepsilon\chi_{T(\Gamma)}+\sum_{\varepsilon=-1}\chi_\Gamma$, the exceptional lines, and the at most one lattice point on an
  irrational line. The trapezoid computation is Lemma 8 with $A_m=\alpha m+\lambda(\nu-n_0)$. **Gap (minor):** the step
  "$\{A_m\}=\{\alpha m+\lambda\nu\}$, lattice points $n_0\lambda\le n$" uses $n_0\lambda\in\mathbb Z$. That holds for integer $\lambda$ only, and Lemma 10 is indeed stated
  for integer $\lambda$. [NP] define $L_\lambda$ for real $\lambda\to+\infty$ (lines 436–438), and for a general polygon $L_\lambda$ is not a function of $\lfloor\lambda\rfloor$.
  Repair: F1. Every other step of §9.3–9.4 is uniform in real $\lambda$, since $M_1=\lceil a\lambda\rceil$, $M_2=\lfloor b\lambda\rfloor$, $\theta=\lambda\nu$.
* Lemma 11. The cores $G$ depend only on $q_n$, $c$, $L$, so they are common to all sides of the slope. Lemma 2′ and (7.4) give the off-$G$ bound.
  Correct.
* Proposition 12(a): as Proposition 9, using the tail bound of Lemma 7′. Correct. (b): the disjoint sets $H_j$, the chain of inequalities (each
  cross term is counted twice, which gives the factor 2), and the transversality bound $\int_{-1/2}^{1/2}|f(u+\delta s)|ds\le\frac{1+|\delta|}{|\delta|}\|f\|_1$
  (an interval of length $|\delta|$ covers at most $\lceil|\delta|\rceil$ periods). Correct.

### 2.13 Corollary 5, Proposition 6, Lemma 5′, and the partial converse
* Corollary 5: with one side per slope, $\iint|Q_{\alpha_j}|=\|f_{\Gamma,\lambda}\|_1$. Rational slopes give $O_q(\log\lambda)$ uniformly in the shift; irrational slopes of
  exponent 2 give $\frac2{\pi^3}\log^2\lambda+o$ by Theorem 2′ with bounded $\rho$. Correct (with F1).
* Proposition 6: for fixed $s$, the kernel $\mathcal K_k(\cdot,s)$ is a sum of $g$ kernels $E_i$. So (F1) becomes $\frac g8\phi_k$, and Lemma 3 per $i$ gives the
  constant $g^2C_W$. The cores and Steps 1–5 are uniform in $s$. Correct.
* Lemma 5′: $\mathcal K_k=\frac{G_k(\lambda\tau,\lambda s)}{2\pi i\tau}+O(g)$; the $s$-average of $|G_k|$ over a window of length $\lambda$ equals $m(u)+O(\frac g{\lambda|\Delta\nu|})$. Here
  $|h^{(1)}+\bar c^{(1)}c^{(2)}e(\Delta\nu\,\sigma)h^{(2)}|$ is periodic in $\sigma$, and the phase is absorbed by the shift, so $m$ is independent of $k$. This is exactly where
  "at most two lines" is used, and the constructor's remark about three lines is right. Then $\Phi_k(r)=\frac{\mathcal M_\alpha}\pi\log^+(\lambda r)+o(\log\lambda)$
  uniformly, since $\sup_{X\le\lambda}\eta(X)\log^+X\le C(X_0)+\epsilon\log\lambda$. Correct. The numerator bound "$8\pi|\tau|$" can be "$4\pi|\tau|$" ($0<M_2^i+1-b_i\lambda\le1$,
  $0\le M_1^i-a_i\lambda<1$); cosmetic (F2).
* Remark (converse, partial): I checked the sketched lower bound with the extra set $U$. It is correct given Lemma 11 for the exponent-2
  slopes and transversality for $g_1$. The concluding "no limit" needs (4) for $\|f_{\Gamma_1,\lambda}\|_1$, an inhomogeneous sum whose window and
  shift both move with $\lambda$. [NP] assert this (lines 1527–1532) but only in outline, and Theorem 2′ cannot replace it (its $\log(A_n+2)$ error
  may be of order $\log\lambda$ when $\mu>2$). The constructor's tag [cited, not re-proved] is accurate; it must not be upgraded (F3).

### 2.14 Other remarks
* The "Quantitative by-product" (§8) correctly carries the hypothesis $\log A_n=o(\log q_n)$.
* Constants: all "absolute $C$" claims are tracked; I found no hidden dependence on $p/q$ beyond $c$ and $L$.
* Quantifiers: Theorem 1 holds for every integer $\lambda\ge2$ (both $\lambda<q$ and $\lambda\ge q$); Theorem 2 for every $\lambda\in[q_n,q_{n+1})$, $\lambda\ge e^2$. The $o(\cdot)$ in
  Corollary 3(b) is not uniform in $\alpha$, as it should not be.

## 3. Numerical checks (independent code in `code_audit/`)

All code is mine (`l1tools.py`). Fractional parts are computed **exactly** from a convergent $P/Q$ of $\alpha$ with $2^{40}\le Q<2^{49}$. By Lemma 2-type
reasoning $\{\alpha v\}=\{vP/Q\}+O(2^{-60})$ for the $v$ used, with no wrap-around, and the residues are taken in int64 with 13-bit splitting. $L^1$ norms
are Riemann sums of $|P|$ on $RM$ points ($M\ge\deg+1$, FFT), with $R=4,8$ and Richardson extrapolation. At $\lambda\approx2\cdot10^5$ the comparison with
$R=16,32$ shows an absolute error $\lesssim0.005$.

1. **Exact identities** (`exact_checks.py/.txt`, 50-digit and exact rational arithmetic):
   * Lemma 1, for $p/q\in\{\frac12,\frac23,\frac37,\frac5{13},\frac8{21},\frac{13}{34},\frac7{60},\frac{34}{55}\}$ and all $v\le2q$: max error $4\cdot10^{-48}$.
   * Lemma 2, golden ratio, $[0;1^9,3000,\dots]$ and a mixed expansion, $\gamma$ of both signs, all $v<q_{n+1}$: 0 mismatches.
   * Lemma 4: $(A_n+2)\min_dd\|dp_n/q_n\|\ge1$, with equality attained.
   * Theorem 1′ formula, four shifts $\theta$: max error $2\cdot10^{-49}$.
   * Lemma 2′, $\theta\in\{0,\frac13,-\frac79,\frac{99}{100}\}$: 0 mismatches.
2. **Golden ratio and $\sqrt2-1$ at large $\lambda$** (`golden_large.py/.txt`), $\lambda=q_n-1$ up to $6.3\cdot10^7$, respectively $3.9\cdot10^7$:
   * $I_\lambda/\log^2\lambda$ falls from 0.094 ($\lambda=1.6\cdot10^3$) to 0.0689 ($6.3\cdot10^7$), against $\frac2{\pi^3}=0.0645$.
   * $I_\lambda-\frac2{\pi^3}\log^2\lambda$ rises to 1.71 at $\lambda\approx5\cdot10^4$, then drifts down slowly to 1.43.
   * A fit $a\log^2+b\log+c$ gives $a=0.059$–$0.061$ for both numbers. A fit including $d\log\lambda\log\log\lambda$ over $\lambda\ge10^4$ gives $a=0.0668$ (golden) and
     $0.0646$ ($\sqrt2-1$), with $d\approx-0.15$ to $-0.2$; over shorter ranges it is unstable.
   * Mean second differences in $n$: 0.027, against $\frac4{\pi^3}\log^2\varphi=0.0299$. That deficit is what $d\approx-0.2$ predicts: $0.2\cdot0.2316/15\approx0.003$.

   Conclusion: consistent with $\frac2{\pi^3}$ and an $O(\log\lambda\log\log\lambda)$ correction, as Theorem 2 allows; the numerics alone cannot distinguish
   $\frac2{\pi^3}$ from about $0.059$. At $\lambda=10^7$ the core term of the proof is only $\approx9\%$ of $I_\lambda$: with $Y'\approx7\cdot10^4$, only peaks with
   $|k|<X=\lambda/Y'\approx140$ contribute $\log^+(\lambda r_k)>0$. So the asymptotic regime of the proof is far away, and this is not evidence against the proof.
3. **Theorem 1 directly** (`theorem1_tests.py/.txt`): $p/q=F_{n-1}/F_n$, $q=987,\dots,317811$ ($c=\frac13$), $\lambda\in\{q/64,\ q/8,\ q-1,\ 8q\}$.
   * $I_{\text{true}}-\text{main}\in[1.08,1.94]$ throughout ($\text{main}$ from 0.47 to 13.75).
   * Replacing the phases of $w_k$ by i.i.d. random phases changes $\|S'\|_1$ by $-0.12$ to $+0.17$.
   * Making all phases equal increases it by up to 1.4 (at $\lambda=q/64$), within $O(L\log L)$.

   This supports Remark (1) ("only $|w_k|$ and $(\mathrm S_c)$ matter").
4. **Theorem 2 with one huge partial quotient** (`theorem2_bigquotient.py/.txt`): $\alpha=[0;1^9,10^5,1,1,\dots]$, $q_9=55$, $q_{10}=5\,500\,034$, $60\le\lambda\le5.4\cdot10^6$.
   * $I_\lambda$ goes from 2.43 to 10.87. The bounded-type value $\frac2{\pi^3}\log^2\lambda$ would be 15.50, while the main term $T_2$ of Theorem 2 gives 6.98.
   * $I_\lambda-T_2$ grows linearly in $\log\lambda$, with $(I-T_2)/\log\lambda$ falling from 0.33 to 0.25. This approaches the exact rational-model slope difference
     $s_{55}-\frac4{\pi^3}\log55=0.732-0.517=0.215$.

   So the depression of $I_\lambda$ predicted by Theorem 2 is real, and the error is $O(\log\lambda)$ with a modest constant.
5. **Side check (literature, §4.3):** golden-ratio Beatty sum (`beatty_l1.py/.txt`). $\|\sum_{n\le N,\,n\in\mathcal B(\varphi,0)}e(nt)\|_1/\log N$ rises from 0.96 ($N=10^3$) to 1.63
   ($3.2\cdot10^7$), and divided by $\log^2N$ it is 0.094 (heuristic value $\frac8{\pi^4}=0.082$). For $\alpha=\sqrt2$ the values are similar.

## 4. Literature

### 4.1 Searches done
* **OpenAlex.** [NP] (Algebra i Analiz 7:4 (1995) 214–238; St. Petersburg Math. J. 7 (1996) 663–680) has **no OpenAlex record**. It is
  unresolved in the reference lists of Kolomoitsev–Lomako 2018 (W2594477839) and Kolomoitsev–Liflyand 2021 (W3020522702); I resolved all
  their referenced works and none is [NP]. So `filter=cites:` on [NP] itself is impossible. Instead I ran `filter=cites:` on:
  * Kolomoitsev–Lomako, TAMS 2018 (9 citing works);
  * Kolomoitsev–Liflyand, PAMS 2021 (5);
  * Liflyand's survey "Lebesgue constants of multiple Fourier series" 2006 (W2184247572; 45);
  * Ganzburg–Liflyand, "The Lebesgue constants of Fourier partial sums" 2019 (W2981974128; 8);
  * Podkorytov 1988, "Asymptotic behavior of the Dirichlet kernel of Fourier sums with respect to a polygon" (W2087772000; 9; the
    source of formula (*));
  * Yudin–Yudin 1985, polygonal Dirichlet kernels (W2030917047; 17);
  * Kuznetsova 1977 (W1967122413; 9).

  The recent citing works are Liflyand–Podkorytov "Hyperbolic Lebesgue constants" (Israel J. Math. 2026), Liflyand "Hyperbolic
  Lebesgue constants in dimension three" (Mathematics 2026), Liflyand–Podkorytov–Skopina "Matrix summation of Fourier series"
  (J. Math. Sci. 2026), Nursultanov–Tikhonov–Weisz "Pitt's inequalities and bounds for Dirichlet kernels" (JFAA 2026), Kolomoitsev–Lomako
  (AMC 2021) and Liflyand "A general theorem on Lebesgue constants" (2022). By title and abstract, none concerns irrational slopes or
  $\sum\{\alpha v\}e(vt)$.
* **zbMATH Open.** [NP] = Zbl 0859.42011 (English; Russian original Zbl 0846.42009). It is "cited in 9 documents":
  * Kolomoitsev–Lomako 2021 (Zbl 1510.42013) and 2018 (Zbl 1395.42014);
  * Kolomoitsev–Liflyand 2021 (Zbl 1465.42011);
  * De Carli–Hudson (Zbl 1314.42017);
  * Ash (Zbl 1211.42012) and Ash–De Carli (Zbl 1178.42015), both on $L^p$ Lebesgue constants;
  * Anderson–Ash–Jones–Rider–Saffari (Zbl 1133.42004);
  * Brandolini–Iosevich–Travaglini (Zbl 1032.42018);
  * Kuznetsova (Zbl 0920.42003).

  None claims an asymptotic for irrational slopes.
* **arXiv API.** Title "Lebesgue constants" (all 35 results scanned); "Lebesgue constants" AND irrational (2: Kolomoitsev–Liflyand and an
  unrelated dyadic paper); "Lebesgue constant" AND polyhedra (1); "fractional parts" AND "exponential sum" AND norm (0); "Dirichlet
  kernel" AND polygon (0); "sawtooth" AND "exponential sum" (0).
* **General web search** on the problem status, and on $L^1$ norms of $\sum\{\alpha n\}e(nt)$ with continued fractions.
* **Sources read.** Kolomoitsev–Liflyand (arXiv 2004.12236) and Kolomoitsev–Lomako 2021 (arXiv 2009.07114), TeX sources, kept in `/tmp`.

### 4.2 Status of N135 and N136
* [NP] (lines 481–484): "the question whether the limit ... may exist for some polygon $W$ with irrational slopes of sides, remains open.
  As the authors have different opinions of it, we give no conjecture here." And lines 701–702: "Very interesting unsolved question is
  whether $\omega=\Omega$ or not."
* Kolomoitsev–Liflyand (PAMS 2021), Remark after their Theorem 2.1: "Generally, we do not know asymptotic properties of this quantity.
  For instance, even in the simpler case of Theorem C the final answer is still unknown; say, in 4) the intriguing problem is whether
  the numbers $\omega$ and $\Omega$ are equal or not." Their introduction calls the irrational-slope study "far from being final".
* Kolomoitsev–Lomako (AMC 2021), Remark 1: "Generally, asymptotic properties of $\|F_{mn}\|$ are unknown, see, e.g., [NP] for a
  discussion." Here $F_{mn}$ is a sawtooth sum of the same type.
* I found nothing later that addresses either question. **Both N135 and N136 are open in the literature as far as we can tell**, and
  `constructor_A.md` answers both (subject to the blind reconstruction).
* Novelty per claim: see the table in §1. In short, NEW AS FAR AS WE CAN TELL: Theorems 1, 2, 1′, 2′, Corollaries 3(a,b,d), 4 ("if"), 5,
  Proposition 6. KNOWN: Lemmas 1–5, 7, 8, Proposition 9 = (*), Lemma 10 and the statements of Lemma 7′ / Proposition 12(b) (NP Prop. 2,
  outline), and the "no limit" results ([NP (4)]). The new mechanism is the asymptotic evaluation of the $L^1$ norm of the peak sum
  $\sum_kw_kD_\lambda(\cdot-x_k)$ under three-distance separation. Each peak is credited with $|w_k|\frac4{\pi^2}\log(\lambda r_k)$ on its own core instead of the full
  $\Lambda_\lambda$ (the triangle inequality of [NP §3] loses a factor 2). I found this neither in [NP] nor in the citing literature.

### 4.3 Related work found, for the curator (does not affect the verdicts)
* **Normalization.** Kolomoitsev–Liflyand's Theorem C (arXiv:2004.12236 source, lines 281–302) reads $\mathcal L_{nW_\alpha}=\frac{24}\pi\log^2n+2\pi I_n(\alpha)+O(\log n\log\log n)$
  with $I_n=\int_{-\pi}^{\pi}$, i.e. $I_n=2\pi I_\lambda$. That is $(2\pi)^2$ times [NP]'s (*), although their line 195 puts the factor $(2\pi)^{-d}$ into $\mathcal L_W$. All constants in
  this audit ($\frac6{\pi^3},\frac2{\pi^3},\frac8{\pi^3}$) are in [NP]'s normalization. The equality $\omega=\Omega$ does not depend on it; in their normalization the common value is $\frac4{\pi^2}$.
* **Anisotropic simplices (Kolomoitsev–Liflyand).** In their 2D formula the "irrational part" is $2\pi\int_{-\pi}^\pi|\sum_{0\le k\le n_1}\{n_2(1-\frac k{n_1})\}e^{ikx}|dx$. This is an
  inhomogeneous sawtooth sum with slope $-n_2/n_1$, shift $n_2$ and window $[0,n_1]$, exactly of the type covered by Theorems 1′/2′, which would
  make that term explicit in terms of the continued fraction of $n_2/n_1$. This is a possible application, not checked.
* **Beatty sequences.** An unrefereed November 2026 preprint (arXiv:2611.01494) answers negatively a question of Wooley: is the $L^1$ norm
  of $\sum_{n\le N,\,n\in\mathcal B(\alpha,\beta)}e(nt)$ always $O_{\alpha,\beta}(\log N)$? It constructs one $\alpha$ of finite type with $\gg\log^2N$ for infinitely many $N$, via a
  rational rotation over $q^2$ terms (the mechanism of [NP §5]). It does not cite [NP]. For $\beta=0$, $\gamma=1/\alpha$:
  $\mathbf 1_{\mathcal B}(n)=\gamma+\{n\gamma\}-\{(n+1)\gamma\}$, so the Beatty sum equals $\gamma D_N+(1-e(-t))\sum_{n\le N}\{n\gamma\}e(nt)+O(1)$. The proof of Theorem 1 runs with
  the bounded Lipschitz weight $|1-e(-t)|$, with only the core term changing. Heuristically that gives $\frac8{\pi^4}\log^2N$ for bounded type, i.e. order $\log^2N$
  for every $N$ already for the golden ratio. My numerics (§3 item 5) agree. Not written out or audited; recorded only as a pointer.

## 5. Required fixes (all minor and fully specified)

**F1 (required; real $\lambda$ for general polygons).** Affects Lemma 10, Proposition 12, Corollary 5, Proposition 6 and the remark after
Corollary 5. In §9.3:
1. Replace "For every integer $\lambda\ge2$" in Lemma 10 by "For every real $\lambda\ge2$".
2. In its proof put $N_0:=\lfloor n_0\lambda\rfloor\in\mathbb Z$ (so $N_0\le\lambda n_0\le\lambda\min_Wy$).
3. Replace the trapezoid $\lambda T(\Gamma)$ by $T_\lambda(\Gamma)=\{a_\Gamma\lambda\le x\le b_\Gamma\lambda,\ N_0\le y\le\alpha_\Gamma x+\lambda\nu_\Gamma\}$. The identity
   $\chi_{\lambda W}=\sum_\Gamma\varepsilon(\Gamma)\chi_{T_\lambda(\Gamma)}+\sum_{\varepsilon(\Gamma)=-1}\chi_{\lambda\Gamma}$ holds on every non-exceptional vertical line for any common floor $\le\lambda\min_Wy$, and
   $\widetilde{\mathcal D}_{\lambda W}=\sum\varepsilon(\Gamma)\widetilde{\mathcal D}_{T_\lambda(\Gamma)}$.
4. Write $A_m=\alpha m+\lambda\nu-N_0$ ($\ge0$, $\{A_m\}=\{\alpha m+\lambda\nu\}$, $e(N_0s)e(A_ms)=e(\lambda\nu s)e(\alpha ms)$).
5. Replace $n_0\lambda$ by $N_0$ and $\lambda(\nu-n_0)$ by $\lambda\nu-N_0$ in $S_{1,T}$, $R'$ and $\widetilde{\mathcal D}_{T,\lambda}$.

Nothing else changes. Exceptional lines $m=\lambda x_v$ with $\lambda x_v\notin\mathbb Z$ simply carry no lattice points, and $|E-\tilde E|\le C$ holds for real endpoints.
Lemmas 7, 7′, 11 and Theorem 2′ are already uniform in real $\lambda$ ($M_1=\lceil a\lambda\rceil$, $M_2=\lfloor b\lambda\rfloor$, $\theta=\lambda\nu$). With the corrected Lemma 10,
Proposition 12, Corollary 5, Proposition 6 and the remark after Corollary 5 then hold for real $\lambda$ with no further change. Add one sentence
to the proof of Corollary 4: "$L_\lambda(W_\alpha)$ and $I_\lambda(\alpha)$ depend only on $\lfloor\lambda\rfloor$." That sentence is already in the v2 paragraph; move it into the proof.

**F2 (optional).** Lemma 5′: "$\le8\pi|\tau|$" may be sharpened to "$\le4\pi|\tau|$"; the stated bound is also true.

**F3 (required tag discipline).** Corollary 3(c) and the "no limit" half of Corollary 4 must stay tagged as resting on [NP, (4)] ([NP §5],
lines 1044–1202; proof checked here). The remark "(converse, partial)" after Corollary 5 must stay [conditional on NP §6 II (lines 1527–1532),
outlined only], since it needs (4) for inhomogeneous sums with moving window and shift.

No other change is needed for the verdicts in §1.
