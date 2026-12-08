# Constructor B (second pass) — N181: quasi-analytic nonlinearities

Target: `targets/smooth-backward-uniqueness/` (P134-Q2). Second pass, attacking the open problem "Quasi-analytic classes" of
`paper/smooth-backward-uniqueness/main.tex` (§`s:open`, lines 598–607) as formulated in paragraph 4 of `targets/SECOND_PASS_CANDIDATES.md`.
Inputs read: `targets/ROLES.md`; the paper (hypotheses (NZhyp) = `eq:NZhyp`, Theorem `thm:A`, Lemmas `lem:S`, `lem:R`, `lem:Q`,
Corollaries `cor:B`, `cor:Bprime`, `cor:C`, Proposition `prop:structure`); `NOTE.md`; `AUDIT.md`; `constructor_A.md`.
Scratch code and outputs: `code_B/` (`check_lemmaW.py`, `check_constants_B.py`, `check_examples.py` and their `*_out.txt`).

Tags (protocol): **[proved]** = complete written proof here (audit pending); **[conditional on X]**; **[numerical]** = evidence only;
**[failed]**. Auxiliary markers: **[cited]** = a theorem from the literature that we use, with exact statement and hypotheses checked (not a
claim of ours); **[heuristic]** = an explanatory remark, not claimed; **[open]** = not resolved here. The ledger (§9) uses only the protocol tags.
Equation and paper labels below refer to `paper/smooth-backward-uniqueness/main.tex`.

---

## 0. Step 0: openness re-check (2026-12-08)

- arXiv API, newest first: `"backward uniqueness" AND degenerate`, `"backward uniqueness" AND quasianalytic`, `Zumbrun AND degenerate`,
  `"forward-backward" AND "backward uniqueness"`, `kinetic AND "backward uniqueness"`, `"analyticity in time" AND degenerate AND Hilbert`.
  Nothing on the Nazarov–Zumbrun equation $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ after 2022 (newest hits: unrelated works on ultraparabolic
  operators, 2026-05-26, and on BSDEs, 2026-10-01).
- OpenAlex: the NZ paper is W4293193617; `filter=cites:W4293193617` returns **0** citing works.
- Two web searches (Nazarov–Zumbrun backward uniqueness 2026; quasi-analytic nonlinearity, degenerate forward–backward equation,
  Boltzmann shock, December 2026): only NZ itself and older Pogan–Zumbrun papers.

**Verdict: still open; nothing newer than 2026-12-06.** In particular the quasi-analytic extension attacked here is not in the literature as
far as these searches show (the novelty check proper is the Literature role's job).

---

## 1. Summary

**Mechanism.** The proof of Theorem `thm:A` uses the factorial form of the Cauchy estimates (`eq:analytic`) in exactly one place, Lemma `lem:R`,
where the Faà di Bruno sum (`eq:Rk`) is estimated factor by factor. We replace the Taylor coefficients $x^{(k)}/k!$ by $x^{(k)}/M_k$. The
weights then enter through one inequality between weight sequences, Lemma W below. It is a refinement of the classical inequality behind
Roumieu's composition theorem, and it holds when $m_l:=M_l/l!$ is log-convex. Lemma W gives a loss that is geometric in the number
$l$ of factors, $\Lambda^{l-1}$ with $\Lambda=M_2/(2M_1^2)$. That loss is absorbed by enlarging $Q$, and every other step of the paper's induction
goes through, with improved constants at two places. The identity theorem in the resulting class is the Denjoy–Carleman theorem
(Rudin, *Real and Complex Analysis*, Thm 19.11). We apply it after a reparametrization $t=t_1+e^s$, which turns bounds on a half-line into the
global bounds Rudin's definition requires.

| # | Statement (precise versions in §§3–6) | Tag |
|---|---|---|
| W | Weighted Faà di Bruno inequality: $m_0=m_1=1$, $m$ log-convex, $\lambda_k=m_{k+1}/m_k$ ⇒ $m_l\prod_i m_{a_i}\prod_{i\ne i_*}\lambda_{a_i}^{1/2}\le m_2^{\,l-1}m_j$ for every composition $a$ of $j$ into $l\ge2$ parts, $i_*$ a maximal part | [proved]; [numerical] exhaustive check $j\le36$ |
| A$_M$ | (NZhyp), $\|D^l\mathcal G\|\le C_{\mathcal G}M_l\rho^{-l}$ ($l\ge2$) on a ball containing the values of a bounded solution $x$, $M_0=1$, $M_l/l!$ log-convex (normalized $M_1=1$): $\|x^{(k)}\|_{L^2(t,\infty)}\le\varepsilon K M_kQ_M^{k-1}k^{-2}t^{-k+\frac12}$ and $\|x^{(k)}(t)\|\le\frac{\sqrt2\varepsilon K}{k(k+1)}Q_M^{k-\frac12}\sqrt{M_kM_{k+1}}\,t^{-k}$, $Q_M=40+12800\zeta^2K^2\Lambda^2(\frac\varepsilon\rho)^2(1+\frac{C_{\mathcal G}}\rho)^2$, independent of $A$. No quasi-analyticity needed | [proved] |
| QA | Consequently $x$ lies, on every $[t_1,\infty)$, in the class $C\{N\}$, $N_k=\sqrt{M_kM_{k+1}}$, which is log-convex and quasi-analytic iff $C\{M\}$ is; if $M$ is derivation-closed, $x\in C\{M\}$ on $[t_1,\infty)$ | [proved] |
| B$_M$, B$'_M$ | Backward uniqueness for such $\mathcal G$ when $M$ is moreover quasi-analytic ($\sum M_{l-1}/M_l=\infty$), any bounded self-adjoint $A$; local version (uniqueness back to the time both tails enter the ball) | [proved], using Denjoy–Carleman [cited] |
| C$_M$ | Analogue of Cor. `cor:C` ($\mathcal G_0$ of class $C\{M\}$ near $0$), with $r_1=\min\{\frac{r_0}2,\frac{(1/4-\ell_0)\rho^2}{6C_{\mathcal G}M_2}\}$ | [proved] (routine) |
| P$_M$ | In any counterexample to the Question, $\mathcal G$ satisfies the $M$-bounds near the common tail for **no** strongly log-convex quasi-analytic $M$ | [proved] |
| Scope | Covered: $M_l=l!$ (recovers Thm A and Cor. B with the same $Q$); Denjoy's sequences $l!\prod_{i=1}^p(\log_i(l+c_i))^l$, e.g. $l!(\log(l+e))^l$; every $M$ dominated by these up to $C_0B^l$; every $M$ for which $G_k:=\max(1,\max_{i\le k}(M_i/i!)^{1/i})$ is doubling and $\sum1/(kG_k)=\infty$. Byproduct: Gevrey-$s$ time regularity for Gevrey-$s$ $\mathcal G$ ($s>1$) | [proved] |
| Limit | Domination by a strongly log-convex quasi-analytic sequence forces $\sum_k1/(kG_k)=\infty$; there are log-convex quasi-analytic (and derivation-closed) $M$ with $\sum1/(kG_k)<\infty$. For them A$_M$/B$_M$ are **not** proved | [proved] |
| Open | A$_M$/B$_M$ for every log-convex quasi-analytic $M$ (the statement exactly as posed in the candidates file) | [open] |

**Answer to the question posed.** Yes, under one extra hypothesis that is standard in the Denjoy–Carleman literature: **$M_l/l!$ is log-convex**.
This is the classical sufficient condition for stability under composition [Ro], [Ko], [Dy]. In the convention of Rainer–Schindl [RS1, §2.1],
whose weight sequences omit the factorial, it is called simply "log-convex". More generally, it is enough that $M$ be dominated, up to a factor $C_0B^l$, by such a sequence that is
quasi-analytic. Log-convexity of $M$ alone is not enough for the method. §6 gives a log-convex quasi-analytic $M$ that is not dominated by any
quasi-analytic sequence with $M'_l/l!$ log-convex. Whether the conclusion holds for such $M$ is open. **No derivation-closedness is needed**
for backward uniqueness; it is used only to say "$x\in C\{M\}$" rather than "$x\in C\{\sqrt{M_kM_{k+1}}\}$".

---

## 2. Setting, conventions, and the weight-sequence facts used

Throughout, $\mathbb H$, $A$, $\mathcal G$, weak $L^2_{\rm loc}$ solutions, $\varepsilon=\|x\|_{L^\infty}$, $\gamma=\sup\|D\mathcal G\|\le\frac14$,
$K=\frac{1+\gamma}{1-\gamma}\le\frac53$, $\zeta=\sum_{n\ge1}n^{-3/2}=2.6123\ldots$ are as in §1.2 of the paper. We use the $C^\infty$ representative of a bounded
solution (paper Theorem `thm:NZ`, Lemma `lem:NZcons`) and the notation $z_k=x^{(k)}$, $I_k(t)=\int_t^\infty\|z_k\|^2$, $R_k$ (paper (`eq:Rk`)),
$\mathrm{Comp}(j,l)$, $i_*(a)$ (the smallest index of a maximal part) of §2–3 of the paper.

**Paper results used unchanged.** Theorem `thm:NZ` [cited in the paper, NZ Thm 1.3; used only qualitatively], Lemma `lem:NZcons`, Lemma
`lem:FdB` (Faà di Bruno in Taylor-coefficient form) with (`eq:Rk`), (`eq:diffeq`) and the properties of $R_k$ stated after (`eq:diffeq`),
Lemma `lem:energy`, Lemma `lem:energyk` (inequality (`eq:energyk`)), Lemma `lem:interp`, Lemma `lem:S`. None of these uses (`eq:analytic`);
they need only (NZhyp) and the boundedness of $x$. I re-read their proofs; they were audited VALID twice (`AUDIT.md`).

### 2.1 Weight sequences

A sequence $(M_l)_{l\ge0}$ of positive numbers is *log-convex* if $M_l^2\le M_{l-1}M_{l+1}$ for $l\ge1$. We call $M$ **strongly log-convex** if
$M_0=1$ and $m_l:=M_l/l!$ is log-convex. ("Strongly" is our name. Rainer–Schindl [RS1] write weights without the factorial and call
$m$ "log-convex" and $M=l!\,m$ "weakly log-convex". The hypothesis "$M$ log-convex" of the candidates file is their "weakly log-convex".)
$C\{M\}$ is *quasi-analytic* in the sense of Rudin (§4) iff $\sum_{l\ge1}M_{l-1}/M_l=\infty$ for log-convex $M$ with $M_0=1$ [cited, Rudin Thm 19.11].

**Lemma 2.1 (elementary facts) [proved].** Let $M$ be strongly log-convex.
1. $M$ is log-convex.
2. (*Normalization.*) $\hat M_l:=M_l/M_1^l$ and $\hat\rho:=\rho/M_1$ satisfy $\hat M_l\hat\rho^{-l}=M_l\rho^{-l}$, $\hat M$ is strongly log-convex
   with $\hat M_0=\hat M_1=1$, and $\sum\hat M_{l-1}/\hat M_l=M_1\sum M_{l-1}/M_l$. Hence the hypothesis $\|D^l\mathcal G\|\le C_{\mathcal G}M_l\rho^{-l}$ and
   quasi-analyticity are unchanged when $(M,\rho)$ is replaced by $(\hat M,\hat\rho)$.
3. If $M_1=1$, then $\lambda_k:=m_{k+1}/m_k$ satisfies $1=\lambda_0\le\lambda_1\le\lambda_2\le\cdots$. In particular $m$ is nondecreasing, $m_k\ge1$, and
   $\Lambda:=m_2=M_2/2=\lambda_1\ge1$.
4. If $M_1=1$, then $N_k:=\sqrt{M_kM_{k+1}}$ ($k\ge0$) satisfies: $N_0=1$; $N$ is log-convex; $\nu_k:=N_k/k!$ is nondecreasing;
   $M_k/M_{k+1}\le N_{k-1}/N_k\le M_{k-1}/M_k$, so $C\{N\}$ is quasi-analytic if and only if $C\{M\}$ is (Thm 4.2). Moreover
   $\sqrt{M_kM_{k+1}}=M_k\sqrt{(k+1)\lambda_k}$, so $N_k\le\sqrt A\,H^{k/2}M_k$ if $M$ is derivation-closed in the form $M_{k+1}\le AH^kM_k$.
5. If $\mu$ is log-convex with $\mu_0=1$, then $\mu_k^{1/k}$ is nondecreasing in $k\ge1$ and $\mu_{k-1}/\mu_k\le\mu_k^{-1/k}$.

*Proof.* 1. $l!$ is log-convex ($(l!)^2\le(l-1)!(l+1)!$), and products of log-convex sequences are log-convex.
2. $\hat M_l\hat\rho^{-l}=M_lM_1^{-l}\rho^{-l}M_1^l$. $\hat m_l=m_l\,m_1^{-l}$ (as $M_1=m_1$) is $m$ times a geometric sequence, hence log-convex, and
   $\hat m_0=1$. The ratio $\hat M_{l-1}/\hat M_l=M_1M_{l-1}/M_l$.
3. Log-convexity of $m$ means $\lambda_k$ is nondecreasing, and $\lambda_0=m_1/m_0=M_1=1$. Then $m_k=\prod_{q<k}\lambda_q\ge1$.
4. $N_0=\sqrt{M_0M_1}=1$. $N_k^2\le N_{k-1}N_{k+1}$ is equivalent to $M_kM_{k+1}\le M_{k-1}M_{k+2}$, which is the product of $M_k^2\le M_{k-1}M_{k+1}$ and
   $M_{k+1}^2\le M_kM_{k+2}$ divided by $M_kM_{k+1}$. Next, $\nu_k=\sqrt{m_k\,(k+1)\,m_{k+1}}$ is nondecreasing because $m$ is (item 3). Further,
   $N_{k-1}/N_k=\sqrt{(M_{k-1}/M_k)(M_k/M_{k+1})}$ lies between $M_k/M_{k+1}$ and $M_{k-1}/M_k$ because $M_{k-1}/M_k\ge M_k/M_{k+1}$ (item 1). Summing
   over $k\ge1$, $\sum_{k\ge2}M_{k-1}/M_k\le\sum_{k\ge1}N_{k-1}/N_k\le\sum_{k\ge1}M_{k-1}/M_k$. The identity is $M_{k+1}=(k+1)\lambda_kM_k$.
5. $\phi(k):=\log\mu_k$ is convex with $\phi(0)=0$, so $\phi(k)/k$ is nondecreasing. Also $\mu_k=\prod_{q=1}^k(\mu_q/\mu_{q-1})\le(\mu_k/\mu_{k-1})^k$,
   since the ratios are nondecreasing. $\square$

### 2.2 Lemma W (the weighted Faà di Bruno inequality)

**Lemma W [proved].** Let $(m_k)_{k\ge0}$ be positive and log-convex with $m_0=m_1=1$, and put $\lambda_k:=m_{k+1}/m_k$. Let $j\ge2$, $2\le l\le j$,
$a\in\mathrm{Comp}(j,l)$, and let $i_*$ be any index with $a_{i_*}=\max_ia_i$. Then
$$m_l\prod_{i=1}^lm_{a_i}\prod_{i\ne i_*}\lambda_{a_i}^{1/2}\ \le\ m_2^{\,l-1}\,m_j .\tag{W}$$

*Proof.* Put $d_k:=\log\lambda_k$, so that $0=d_0\le d_1\le d_2\le\cdots$ (Lemma 2.1.3) and $\log m_k=\sum_{q=0}^{k-1}d_q$. The left side of (W) depends
only on the multiset of parts and on which maximal part is excluded. So we may relabel: $\alpha_1:=a_{i_*}$, and $\alpha_2\ge\alpha_3\ge\cdots\ge\alpha_l$ are
the other parts in nonincreasing order. Then $\alpha_1\ge\alpha_2\ge\cdots\ge\alpha_l\ge1$ and $\sum_i\alpha_i=j$. Put $S_0:=0$ and $S_i:=\alpha_1+\cdots+\alpha_i$, so that
$S_l=j$. Splitting $\{0,\dots,j-1\}$ into the consecutive blocks $\{S_{i-1},\dots,S_i-1\}$ of lengths $\alpha_i$,
$$\log m_j-\sum_{i=1}^l\log m_{\alpha_i}=\sum_{i=1}^l\sum_{r=0}^{\alpha_i-1}\bigl(d_{S_{i-1}+r}-d_r\bigr)=\sum_{i=2}^lE_i,\qquad E_i:=\sum_{r=0}^{\alpha_i-1}\bigl(d_{S_{i-1}+r}-d_r\bigr);$$
the block $i=1$ contributes $0$ because $S_0=0$. Every summand of $E_i$ is $\ge0$ ($d$ is nondecreasing). Fix $i\ge2$. Since $\alpha_q\ge\alpha_i$ for $q<i$,
we have $S_{i-1}\ge(i-1)\alpha_i$, hence $S_{i-1}\ge i-1$ and $S_{i-1}\ge\alpha_i$.
- If $\alpha_i=1$: $E_i=d_{S_{i-1}}-d_0\ge d_{i-1}\ge d_{i-1}+\tfrac12d_{\alpha_i}-d_1$ (as $\frac12d_{\alpha_i}=\frac12d_1\le d_1$).
- If $\alpha_i\ge2$: keep the terms $r=0,1$ and drop the others: $E_i\ge(d_{S_{i-1}}-d_0)+(d_{S_{i-1}+1}-d_1)\ge d_{i-1}+d_{\alpha_i+1}-d_1\ge d_{i-1}+\tfrac12d_{\alpha_i}-d_1$,
  using $S_{i-1}\ge i-1$, $S_{i-1}+1\ge\alpha_i+1$, monotonicity and $d_{\alpha_i}\ge0$.

Summing over $i=2,\dots,l$, and using $\sum_{i=2}^ld_{i-1}=\sum_{q=0}^{l-1}d_q=\log m_l$ (as $d_0=0$) and $d_1=\log(m_2/m_1)=\log m_2$:
$$\log m_j-\sum_{i=1}^l\log m_{\alpha_i}\ \ge\ \log m_l+\tfrac12\sum_{i=2}^l\log\lambda_{\alpha_i}-(l-1)\log m_2 .$$
Exponentiating gives (W). $\square$

*Remarks.* (i) Without the factor $\prod\lambda^{1/2}$, (W) becomes the inequality $m_l\prod_im_{a_i}\le m_j$ (normalized $m$). That inequality is behind
the classical theorem that $C\{M\}$ is stable under composition when $M_l/l!$ is log-convex [Ro], [Ko], [Dy], as cited in [RS1, Introduction].
For log-convex $m$ it is [RS1, Lemma 2.2(1)], with constant $C^k$, $C=\max\{m_1,1\}$, which is $1$ after normalization. We use neither that
theorem nor composition stability, only (W), proved above. (ii) The factor $\prod_{i\ne i_*}\lambda_{a_i}^{1/2}$ is the price of the pointwise
interpolation (Lemma `lem:interp`) in the weighted setting (§3.2). (iii) It matters that the loss in (W) is $m_2^{\,l-1}$, geometric in the **number
of factors** $l$. The (FdB)-property of [RS1, §2.1], $m_l\prod m_{a_i}\le C^jm_j$, has a loss geometric in the **order** $j$. That is enough for
composition but not for the induction below. In Lemma R the only gain from $Q$ is the factor $Q^{-(l-1)/2}$, i.e. $Q^{-1/2}$ per factor beyond the
first (§3.2). It depends on $l$ but not on $j$. So a loss $C^j$, e.g. in the terms $l=2$, $a=(j-1,1)$, survives any choice of $Q$. Rescaling $m_k\to B^km_k$ multiplies
$m_l\prod m_{a_i}/m_j$ by $B^l$, because $\sum a_i=j$, so it cannot turn a loss $C^j$ into one geometric in $l$ either. (iv) [numerical] `code_B/check_lemmaW.py` checks (W)
over all partitions of $j\le36$ (one maximal part excluded from the $\lambda$-product) for 39 normalized log-convex sequences:
$(\log(k+e))^k$; Gevrey $(k!)^{s-1}$ with $s=1.5,2,3$; 20 sequences with one kink in the increments $d_k$; 3 with two kinks; 12 random ones.
The maximum of $\log\mathrm{LHS}-\log\mathrm{RHS}$ is $0$ for the 17 sequences with $m_2=1$, where (W) at $j=2$, $a=(1,1)$ reads
$m_2^{-1/2}\le1$, an equality. For the other 22 sequences it is negative. Output: `code_B/lemmaW_out.txt`.

### 2.3 Which properties of weight sequences are used, and where

- (P1) **Lemma W** (§2.2) [proved here], under strong log-convexity. It is the only input on $M$ in the proof of Theorem A$_M$. It is a refinement of
  the inequality behind the classical composition theorem; the composition theorem itself is not used.
- (P2) **The geometric-mean shift** $M\mapsto N$, $N_k=\sqrt{M_kM_{k+1}}$, preserves $N_0=1$, log-convexity and quasi-analyticity (in both
  directions), and $N_k/k!$ is nondecreasing (Lemma 2.1.4) [proved]. This is what passes from the pointwise bounds (3.3) to the class used in §4.
- (P3) **The Denjoy–Carleman theorem**, Rudin 19.11, (a)$\Leftrightarrow$(e), and (a)$\Leftrightarrow$(d) in Remark 5.2 only [cited]. Its hypotheses, $N_0=1$ and
  log-convexity, are checked for $N$ in Lemma 2.1.4 and for $V$ in Lemma 6.4. It is applied after the reparametrization of Lemma 4.3, which uses
  that $N_k/k!$ is nondecreasing.
- (P4) **Stability under differentiation** (derivation-closedness, $M_{k+1}\le AH^kM_k$) is **not needed** for backward uniqueness. It is used only to
  conclude $x\in C\{M\}$ instead of $x\in C\{N\}$ (Proposition 4.1).
- (P5) **Stability under composition**, inverse-closedness and ODE-stability [Ro], [RS1], [RS2] are **not used** in any proof. They appear only in
  Remark 5.2, to describe the classes covered, and in Remark 6.3, to describe the example $M^\sharp$.

---

## 3. Theorem A$_M$: time regularity for $M$-nonlinearities

**Theorem A$_M$ [proved].** Let $\mathcal G\in C^\infty(\mathbb H;\mathbb H)$ satisfy (NZhyp), and let $x\in L^\infty((0,\infty);\mathbb H)$ be a weak
$L^2_{\rm loc}$ solution of (`eq:main`). Let $M$ be strongly log-convex with $M_1=1$, and put $\Lambda:=M_2/2$ (so $\Lambda\ge1$ by Lemma 2.1.3).
Suppose that there are a closed ball $\overline B\subseteq\mathbb H$ with $x(t)\in\overline B$ for a.e. $t>0$, and constants $C_{\mathcal G}\ge0$, $\rho>0$,
such that
$$\|D^l\mathcal G(z)\|\le C_{\mathcal G}\,M_l\,\rho^{-l}\qquad(l\ge2,\ z\in\overline B).\tag{G$_M$}$$
Put
$$Q_M:=40+12800\,\zeta^2K^2\Lambda^2\Bigl(\frac\varepsilon\rho\Bigr)^2\Bigl(1+\frac{C_{\mathcal G}}\rho\Bigr)^2.\tag{3.1}$$
Then for all $t>0$ and $k\ge1$,
$$\Bigl(\int_t^\infty\|x^{(k)}(\tau)\|^2d\tau\Bigr)^{1/2}\le\varepsilon K\,M_k\,Q_M^{k-1}k^{-2}\,t^{-k+\frac12},\tag{3.2}$$
$$\|x^{(k)}(t)\|\le\frac{\sqrt2\,\varepsilon K}{k(k+1)}\,Q_M^{k-\frac12}\sqrt{M_kM_{k+1}}\;t^{-k}=\frac{\sqrt2\,\varepsilon K\,\lambda_k^{1/2}}{k\sqrt{k+1}}\,Q_M^{k-\frac12}M_k\,t^{-k}.\tag{3.3}$$

*Remarks.*
- (a) For $M_l=l!$ we have $m\equiv1$, $\Lambda=1$ and $Q_M=Q$ of (`eq:Q`). Then (3.2) is the second bound of (`eq:bounds`), and (3.3) is the
  first, slightly sharper because $\sqrt{k!\,(k+1)!}/(k(k+1))=k!/(k\sqrt{k+1})\le k!\,k^{-3/2}$.
- (b) For a general strongly log-convex $M$, apply the theorem to $(\hat M,\hat\rho)=(M_l/M_1^l,\rho/M_1)$ (Lemma 2.1.2). In original terms:
  $\Lambda=M_2/(2M_1^2)$, $\rho$ is replaced by $\rho/M_1$ in (3.1), and $M_k$ by $M_k/M_1^k$ in (3.2)–(3.3).
- (c) $Q_M$ depends only on $\varepsilon/\rho$, $C_{\mathcal G}/\rho$, $\gamma$ and $\Lambda$; it depends neither on $A$ nor on $M_l$ for $l\ge3$.
  **No quasi-analyticity is used.** For example, $M_l=(l!)^s$ with $s>1$ is strongly log-convex (§5, E5). So Gevrey-$s$ bounds on $\mathcal G$
  give Gevrey-$s$ bounds on $t\mapsto x(t)$ on every $[t_1,\infty)$ [proved]; whether this is recorded elsewhere for this equation has not been checked.
- (d) Remark `rem:gamma` applies verbatim: $\gamma\le\frac14$ enters only through $(1-\gamma)^{-2}\le\frac{16}9$, $K\le\frac53$ and the final inequality of §3.4.

### 3.1 Proof: notation and the first derivative

As in §3 of the paper, $x$ is its $C^\infty$ representative, and we may assume $\varepsilon>0$. By Lemma `lem:NZcons`(a), $x(t)\in\overline B$ for every $t>0$,
so (G$_M$) applies at every point $x(t)$. Fix $t_0>0$; for $t,\tau>t_0$ write $s:=t-t_0$ and $u:=\tau-t_0$. Put
$$c_k:=\frac{z_k}{M_k},\quad \iota_k(t):=\frac{I_k(t)^{1/2}}{M_k},\quad r_j(\tau):=\frac1{M_j}\Bigl(\int_\tau^\infty\|R_j\|^2\Bigr)^{1/2},\quad b_k:=\varepsilon K\,Q_M^{k-1}k^{-2},\quad p_a:=\bigl(2(a+1)b_ab_{a+1}\bigr)^{1/2}.$$
The only differences from the paper: $k!$ is replaced by $M_k$ in $c_k,\iota_k,r_j$ (for $k=1$ nothing changes, since $M_1=1$); $Q$ is
replaced by $Q_M$; and the paper's $m_a$ is renamed $p_a$, because $m$ denotes the weight. These quantities are finite by Lemma `lem:NZcons`(c)
and the remarks after (`eq:diffeq`). As in (`eq:ma`),
$$p_a=\sqrt2\,\varepsilon K\,Q_M^{a-\frac12}a^{-1}(a+1)^{-1/2}\le\sqrt2\,\varepsilon K\,Q_M^{a-\frac12}a^{-3/2}.\tag{3.4}$$
For $k\ge1$ let $(H_k)$ be the statement $\iota_k(t)\le b_k(t-t_0)^{-k+\frac12}$ for all $t>t_0$.

*Pointwise bounds.* Since $M_{a+1}/M_a=(a+1)\,m_{a+1}/m_a=(a+1)\lambda_a$, Lemma `lem:interp` gives
$$\|c_a(\tau)\|^2=\frac{\|z_a(\tau)\|^2}{M_a^2}\le\frac{2I_a(\tau)^{1/2}I_{a+1}(\tau)^{1/2}}{M_a^2}=2\,\frac{M_{a+1}}{M_a}\,\iota_a(\tau)\iota_{a+1}(\tau)=2(a+1)\lambda_a\,\iota_a(\tau)\,\iota_{a+1}(\tau).$$
Hence, if $(H_a)$ and $(H_{a+1})$ hold,
$$\|c_a(\sigma)\|\le\lambda_a^{1/2}\,p_a\,(\sigma-t_0)^{-a}\le\lambda_a^{1/2}\,p_a\,u^{-a}\qquad(\sigma\ge\tau>t_0).\tag{3.5}$$
Compared with (`eq:pointwise`), the bound has the extra factor $\lambda_a^{1/2}\ge1$. Lemma W is designed to absorb exactly this factor.

*The case $k=1$.* $\iota_1=I_1^{1/2}$ because $M_1=1$. The paper's argument (§3.1, "The case $k=1$") uses only $R_1=0$, (`eq:energyk`) with $t''=t_0$
and $\|Az_1\|\le(1+\gamma)\varepsilon$. It gives $\iota_1(t)\le K\varepsilon s^{-1/2}=b_1s^{-1/2}$, which is $(H_1)$.

### 3.2 The nonlinear remainder

Put
$$\theta_M:=\frac{\sqrt2\,\zeta\,\varepsilon K\,\Lambda}{\rho\sqrt{Q_M}},\qquad\eta_M:=\frac{10\,\theta_M\,C_{\mathcal G}}{\rho}.\tag{3.6}$$

**Lemma R$_M$ [proved].** Let $j\ge2$ and $\tau>t_0$, and suppose $\theta_M\le\frac1{16}$. Assume that $(H_a)$ holds for every $a\le j-1$ and that
(3.5) holds for every $a\le j/2$. Then $r_j(\tau)\le\eta_M\,b_j\,u^{-j+\frac12}$.

*Proof.* By (`eq:Rk`) (with the paper's $c_a=z_a/a!$),
$R_j=j!\sum_{l=2}^j\frac1{l!}\sum_{a\in\mathrm{Comp}(j,l)}D^l\mathcal G(x)\bigl[\tfrac{z_{a_1}}{a_1!},\dots,\tfrac{z_{a_l}}{a_l!}\bigr]$, and $z_a/a!=m_a\,c_a$ in the present
notation. By (G$_M$), $\|D^l\mathcal G(x(\sigma))\|\le C_{\mathcal G}\,l!\,m_l\,\rho^{-l}$. Using $M_j=j!\,m_j$, for $\sigma>t_0$,
$$\frac{\|R_j(\sigma)\|}{M_j}\le C_{\mathcal G}\sum_{l=2}^j\rho^{-l}\sum_{a\in\mathrm{Comp}(j,l)}\frac{m_l\prod_{i=1}^lm_{a_i}}{m_j}\prod_{i=1}^l\|c_{a_i}(\sigma)\|.$$
Fix $a\in\mathrm{Comp}(j,l)$ with $l\ge2$, and let $i_*=i_*(a)$. As in the paper, $a_{i_*}\le j-1$ and $a_i\le\min\{a_{i_*},j-a_{i_*}\}\le j/2$ for $i\ne i_*$.
Bound the factors $i\ne i_*$ by (3.5) on $(\tau,\infty)$, and take the $L^2(\tau,\infty)$ norm of the remaining factor, which is $\iota_{a_{i_*}}(\tau)$,
using $(H_{a_{i_*}})$:
$$\Bigl\|\prod_{i=1}^l\|c_{a_i}\|\Bigr\|_{L^2(\tau,\infty)}\le\iota_{a_{i_*}}(\tau)\prod_{i\ne i_*}\lambda_{a_i}^{1/2}p_{a_i}u^{-a_i}\le\Bigl(\prod_{i\ne i_*}\lambda_{a_i}^{1/2}\Bigr)\,b_{a_{i_*}}\prod_{i\ne i_*}p_{a_i}\cdot u^{-j+\frac12}.$$
By Lemma W, which applies because $m$ is log-convex with $m_0=m_1=1$,
$$\frac{m_l\prod_im_{a_i}}{m_j}\prod_{i\ne i_*}\lambda_{a_i}^{1/2}\le\Lambda^{l-1}.$$
By the definition of $b_a$, by (3.4) and since $\sum_ia_i=j$ (the computation is the paper's, with $Q_M$ for $Q$):
$$b_{a_{i_*}}\prod_{i\ne i_*}p_{a_i}\le\varepsilon K(\sqrt2\varepsilon K)^{l-1}Q_M^{\,j-1-\frac{l-1}2}a_{i_*}^{-2}\prod_{i\ne i_*}a_i^{-3/2}=b_j\,j^2\Bigl(\frac{\sqrt2\varepsilon K}{\sqrt{Q_M}}\Bigr)^{l-1}a_{i_*}^{-2}\prod_{i\ne i_*}a_i^{-3/2}.$$
Minkowski's inequality (a finite sum of $L^2$ functions), then Lemma `lem:S` for the sum over $a\in\mathrm{Comp}(j,l)$, then the sum over $l$, give
$$r_j(\tau)\le C_{\mathcal G}\,b_j\,u^{-j+\frac12}\sum_{l=2}^j\rho^{-l}\Lambda^{l-1}\Bigl(\frac{\sqrt2\varepsilon K}{\sqrt{Q_M}}\Bigr)^{l-1}l^3\zeta^{l-1}=\frac{C_{\mathcal G}}\rho\,b_j\,u^{-j+\frac12}\sum_{l=2}^jl^3\theta_M^{\,l-1}.$$
For $0\le\theta_M\le\frac1{16}$ the paper's evaluation gives $\sum_{l\ge2}l^3\theta_M^{l-1}\le9.9717\,\theta_M\le10\,\theta_M$ (recomputed in `code_B/constants_B_out.txt`).
Hence $r_j(\tau)\le\eta_Mb_ju^{-j+\frac12}$. $\square$

**Lemma Q$_M$ [proved].** $Q_M$ satisfies (Q1) $Q_M\ge40$; (Q2) $\theta_M\le\frac1{16}$; (Q3) $\eta_M\le\frac18$; and
(Q4) $Q_M\ge\dfrac{256\,C_{\mathcal G}^2\Lambda\varepsilon^2K^2}{(1-\gamma)^2\rho^4}$.

*Proof.* (Q1) is clear. By (3.6), (Q2) is equivalent to $Q_M\ge512\,\zeta^2K^2\Lambda^2\varepsilon^2/\rho^2$, and (Q3) to
$Q_M\ge12800\,\zeta^2K^2\Lambda^2\varepsilon^2C_{\mathcal G}^2/\rho^4$. Both follow from (3.1), since $(1+C_{\mathcal G}/\rho)^2$ is at least $1$ and at least $(C_{\mathcal G}/\rho)^2$.
(Q4) follows from the inequality in (Q3), because $12800\,\zeta^2\Lambda^2\ge12800\,\zeta^2\Lambda>87000\,\Lambda>256\cdot\frac{16}9\Lambda\ge256(1-\gamma)^{-2}\Lambda$,
using $\Lambda\ge1$ and $\gamma\le\frac14$. $\square$

### 3.3 The second derivative

Let $\Sigma:=\sup_{\sigma>t_0}(\sigma-t_0)^{3/2}\iota_2(\sigma)$. It is finite for the paper's reason ($\iota_2$ is nonincreasing, $\iota_2(t_0)<\infty$, and exponential decay
by Lemma `lem:NZcons`(c)). Let $t>t_0$ and $t''=t-s/2$. As in the paper, (`eq:diffeq`) with $R_1=0$ gives $\|Az_2\|\le(1+\gamma)\|z_1\|$, so
$(t-t'')^{-2}\int_{t''}^t\|Az_2\|^2\le4s^{-2}(1+\gamma)^2I_1(t'')$. Divide (`eq:energyk`) by $M_2^2=4\Lambda^2$. Since $I_1=\iota_1^2$ and $\Lambda\ge1$,
$$(1-\gamma)^2\iota_2(t)^2\le r_2(t'')^2+\frac{(1+\gamma)^2}{\Lambda^2s^2}\iota_1(t'')^2\le r_2(t'')^2+s^{-2}(1+\gamma)^2\iota_1(t'')^2,\qquad\iota_1(t'')^2\le b_1^2(s/2)^{-1}.\tag{3.7}$$
Next, $R_2=D^2\mathcal G(x)[z_1,z_1]$ and $\|D^2\mathcal G(x)\|\le C_{\mathcal G}M_2\rho^{-2}$, so
$r_2(\tau)\le M_2^{-1}C_{\mathcal G}M_2\rho^{-2}\bigl(\int_\tau^\infty\|z_1\|^4\bigr)^{1/2}\le C_{\mathcal G}\rho^{-2}\sup_{\sigma\ge\tau}\|z_1(\sigma)\|\;\iota_1(\tau)$.
By Lemma `lem:interp`, $\|z_1(\sigma)\|^2\le2I_1(\sigma)^{1/2}I_2(\sigma)^{1/2}=2\iota_1(\sigma)\cdot M_2\iota_2(\sigma)=4\Lambda\,\iota_1(\sigma)\iota_2(\sigma)\le4\Lambda b_1\Sigma(\sigma-t_0)^{-2}$,
using $(H_1)$ and the definition of $\Sigma$. With $(H_1)$ again, $r_2(\tau)\le2C_{\mathcal G}\rho^{-2}\Lambda^{1/2}b_1^{3/2}\Sigma^{1/2}u^{-3/2}$. At $\tau=t''$, where $u=s/2$,
(3.7) becomes
$$(1-\gamma)^2\iota_2(t)^2\le\bigl(32\,C_{\mathcal G}^2\rho^{-4}\Lambda\,b_1^3\,\Sigma+2(1+\gamma)^2b_1^2\bigr)s^{-3}.$$
Multiply by $s^3$ and take the supremum over $t>t_0$: $(1-\gamma)^2\Sigma^2\le\alpha\Sigma+\beta$, with $\alpha:=32C_{\mathcal G}^2\rho^{-4}\Lambda b_1^3$ and $\beta:=2(1+\gamma)^2b_1^2$.
Hence $\Sigma\le\frac{\alpha+\sqrt{\alpha^2+4(1-\gamma)^2\beta}}{2(1-\gamma)^2}\le\frac{\alpha}{(1-\gamma)^2}+\frac{\sqrt\beta}{1-\gamma}$, that is,
$$\Sigma\le32\,\varepsilon K\cdot\frac{C_{\mathcal G}^2\Lambda\varepsilon^2K^2}{(1-\gamma)^2\rho^4}+\sqrt2\,\varepsilon K^2\le\frac{\varepsilon KQ_M}8+\frac{\varepsilon KQ_M}8=b_2 .$$
The first bound is (Q4). The second holds because $8\sqrt2K\le\frac{40\sqrt2}3<19<Q_M$, by (Q1) and $K\le\frac53$. This is $(H_2)$.

### 3.4 Higher derivatives

Let $k\ge3$ and assume $(H_a)$ for all $a\le k-1$. Let $t>t_0$, $t''=t-s/k$, so that $s'':=t''-t_0=s(k-1)/k$. By (`eq:diffeq`) at level $k-1$,
$\|Az_k\|^2\le2(1+\gamma)^2\|z_{k-1}\|^2+2\|R_{k-1}\|^2$, hence
$\int_{t''}^t\|Az_k\|^2\le2(1+\gamma)^2M_{k-1}^2\iota_{k-1}(t'')^2+2M_{k-1}^2r_{k-1}(t'')^2$. Divide (`eq:energyk`) by $M_k^2$ and use
$k^2M_{k-1}^2/M_k^2=\lambda_{k-1}^{-2}\le1$ (as $M_k=k\lambda_{k-1}M_{k-1}$):
$$(1-\gamma)^2\iota_k(t)^2\le r_k(t'')^2+\frac{2}{\lambda_{k-1}^2s^2}\bigl[(1+\gamma)^2\iota_{k-1}(t'')^2+r_{k-1}(t'')^2\bigr]\le r_k(t'')^2+2s^{-2}\bigl[(1+\gamma)^2\iota_{k-1}(t'')^2+r_{k-1}(t'')^2\bigr].$$
This is (`eq:k3a`). Lemma R$_M$ applies to $r_k$ and to $r_{k-1}$: $\theta_M\le\frac1{16}$ by (Q2), and (3.5) for $a\le k/2$ needs only $(H_a)$ with
$a\le\lfloor k/2\rfloor+1\le k-1$ (as $k\ge3$); for $r_{k-1}$ ($j=k-1\ge2$) it needs $(H_a)$, $a\le k-2$, and (3.5) for $a\le(k-1)/2$. From here on
the paper's §3.4 applies verbatim with $(\eta,Q)$ replaced by $(\eta_M,Q_M)$. It uses only $(k/(k-1))^{2k-1}\le2e^2$, $(k/(k-1))^{2k-3}\le e^2$,
$b_{k-1}/b_k\le4/Q_M$, (Q1) and (Q3). It gives
$$(1-\gamma)^2\iota_k(t)^2\le e^2b_k^2s^{-2k+1}\Bigl[2\eta_M^2+\frac{32((1+\gamma)^2+\eta_M^2)}{Q_M^2}\Bigr]\le0.4642\,b_k^2s^{-2k+1}<\tfrac9{16}\,b_k^2s^{-2k+1}\le(1-\gamma)^2b_k^2s^{-2k+1},$$
which is $(H_k)$. The constant $0.46413$, and the bounds $\max_{k\ge2}(k/(k-1))^{2k-1}=8$ and $\sup_k(k/(k-1))^{2k-3}<e^2$, are recomputed in
`code_B/constants_B_out.txt` [numerical confirmation of hand-checked arithmetic]. By induction, $(H_k)$ holds for all $k\ge1$.

### 3.5 Conclusion of the proof

The constants do not depend on $t_0$. For fixed $t>0$ and $k\ge1$, $(H_k)$ says $I_k(t)^{1/2}\le M_kb_k(t-t_0)^{-k+\frac12}$ for every $t_0\in(0,t)$.
Letting $t_0\downarrow0$ gives (3.2). By Lemma `lem:interp` and (3.2) at orders $k$ and $k+1$,
$\|x^{(k)}(t)\|^2\le2I_k(t)^{1/2}I_{k+1}(t)^{1/2}\le2b_kb_{k+1}M_kM_{k+1}t^{-2k}$, and $\sqrt{2b_kb_{k+1}}=\sqrt2\varepsilon KQ_M^{k-\frac12}/(k(k+1))$. This is (3.3);
the second form uses $M_{k+1}=(k+1)\lambda_kM_k$. $\square$

*Sanity check [numerical].* `code_B/check_constants_B.py` evaluates the left side of Lemma R$_M$ in its saturated form. It takes the bounds (3.5)
and $(H_a)$ as equalities and sums over all compositions for $j\le17$, with $Q=Q_M$, for
$(\varepsilon,\rho,C_{\mathcal G})\in\{(1,1,1),(0.1,1,5),(3,0.5,0.2)\}$. The maximum of (computed bound)/$(\eta_Mb_j)$ is $0.171$ for $M=l!$,
$0.092$ for $l!(\log(l+e))^l$, $0.077$ for Gevrey $s=2$, and $0.038$ for a kinked sequence ($d_0=0$, $d_k=3$ for $k\ge1$, $\Lambda=e^3$). All are
$\le1$, as the lemma asserts. Output: `code_B/constants_B_out.txt`.

---

## 4. Quasi-analyticity in time and backward uniqueness

### 4.1 The time class

**Proposition 4.1 [proved].** In the setting of Theorem A$_M$ ($M$ strongly log-convex, $M_1=1$), let $N_k:=\sqrt{M_kM_{k+1}}$ ($k\ge0$). For every
$t_1>0$,
$$\|x^{(k)}(t)\|\le\varepsilon K\,(Q_M/t_1)^k\,N_k\qquad(k\ge0,\ t\ge t_1).\tag{4.1}$$
The sequence $N$ satisfies $N_0=1$, is log-convex, and $N_k/k!$ is nondecreasing. $C\{N\}$ is quasi-analytic whenever $C\{M\}$ is
(Lemma 2.1.4). If $M$ is derivation-closed in the form $M_{k+1}\le AH^kM_k$ for all $k\ge0$ (equivalent, up to constants, to (M$_{dc}$) of [RS1, §2.1]
for $m$), then $\|x^{(k)}(t)\|\le\varepsilon K\sqrt A\,(\sqrt H\,Q_M/t_1)^kM_k$ for $t\ge t_1$, so $x\in C\{M\}$ on $[t_1,\infty)$.

*Proof.* For $k\ge1$, (3.3) gives $\|x^{(k)}(t)\|\le\frac{\sqrt2}{k(k+1)\sqrt{Q_M}}\,\varepsilon K\,(Q_M/t)^kN_k\le\varepsilon K(Q_M/t_1)^kN_k$, because
$\sqrt2/(2\sqrt{40})<1$ and $t\ge t_1$. For $k=0$, $\|x(t)\|\le\varepsilon\le\varepsilon KN_0$. The properties of $N$ are Lemma 2.1.4. Finally,
$N_k=M_k\sqrt{M_{k+1}/M_k}\le\sqrt A\,H^{k/2}M_k$. $\square$

*Remark.* Derivation-closedness is **not** used for backward uniqueness (§4.3), which needs only the quasi-analyticity of $C\{N\}$. That follows from
the quasi-analyticity of $C\{M\}$ by the elementary inequality $N_{k-1}/N_k\ge M_k/M_{k+1}$.

### 4.2 The identity theorem

**Theorem 4.2 [cited: Rudin, *Real and Complex Analysis*, 3rd ed., Def. 19.6, Def. 19.8, Thm 19.11].** For a sequence $(N_n)_{n\ge0}$ of positive
numbers, $C\{N_n\}$ is the class of $f\in C^\infty(\mathbb R)$, complex-valued, for which there are $\beta_f,B_f$ with $\|D^nf\|_{L^\infty(\mathbb R)}\le\beta_fB_f^nN_n$ for
all $n\ge0$ (19.6). It is *quasi-analytic* if $f\in C\{N_n\}$ and $(D^nf)(0)=0$ for all $n$ imply $f\equiv0$ (19.8). **Theorem 19.11
(Denjoy–Carleman):** if $N_0=1$ and $N_n^2\le N_{n-1}N_{n+1}$ for $n\ge1$, then the following are equivalent:
(a) $C\{N_n\}$ is not quasi-analytic; (d) $\sum_{n\ge1}N_n^{-1/n}<\infty$; (e) $\sum_{n\ge1}N_{n-1}/N_n<\infty$. Rudin's theorem has two further
equivalent integral conditions, (b) and (c), which we do not use. *Hypotheses checked:* our $N$ satisfies $N_0=1$
and is log-convex (Lemma 2.1.4). $C\{N_n\}$ is translation invariant, since the bounds are global on $\mathbb R$. So in a quasi-analytic class a
function all of whose derivatives vanish at one point $s_0$ vanishes identically: apply 19.8 to $f(\cdot+s_0)$.

Rudin's classes are defined by bounds on all of $\mathbb R$, while (4.1) holds only on half-lines $[t_1,\infty)$. The reparametrization below bridges
the gap. It is the one place where the monotonicity of $N_k/k!$ is used.

**Lemma 4.3 (identity theorem on half-lines) [proved, using Thm 4.2].** Let $N$ be positive with $N_0=1$ and log-convex, with $\nu_k:=N_k/k!$
nondecreasing and $\sum_{k\ge1}N_{k-1}/N_k=\infty$. Let $y\in C^\infty((0,\infty);\mathbb H)$ be such that for every $t_1>0$ there are $C_1,B_1$ with
$\|y^{(k)}(t)\|\le C_1B_1^kN_k$ for all $t\ge t_1$ and $k\ge0$. If $y=0$ on $(t',\infty)$ for some $t'>0$, then $y\equiv0$ on $(0,\infty)$.

*Proof.* Fix $t_1\in(0,t')$ and $h\in\mathbb H$; let $C_1,B_1$ be the constants for this $t_1$. Put $f(t):=\langle y(t),h\rangle$, a real $C^\infty$ function on $(0,\infty)$
with $f^{(k)}=\langle y^{(k)},h\rangle$, and put $\tau_1:=t'-t_1>0$ and $g(s):=f(t_1+e^s)$ for $s\in\mathbb R$. Then $g\in C^\infty(\mathbb R)$.

*Derivatives of $g$.* Define $S(n,l)$ for $n\ge1$, $1\le l\le n$ by $S(1,1)=1$ and $S(n+1,l)=l\,S(n,l)+S(n,l-1)$, with $S(n,0)=S(n,n+1)=0$. Then
$$g^{(n)}(s)=\sum_{l=1}^nS(n,l)\,e^{ls}f^{(l)}(t_1+e^s)\qquad(n\ge1).$$
This holds for $n=1$, and differentiating $e^{ls}f^{(l)}(t_1+e^s)$ gives $l\,e^{ls}f^{(l)}+e^{(l+1)s}f^{(l+1)}$, which is the recursion. The $S(n,l)$ are
the Stirling numbers of the second kind, i.e. the numbers of partitions of $\{1,\dots,n\}$ into $l$ nonempty blocks. (Removing the element $n+1$
from a partition into $l$ blocks leaves either a partition of $\{1,\dots,n\}$ into $l$ blocks, in $l$ ways, or one into $l-1$ blocks.) Hence
$l!\,S(n,l)$ is the number of surjections $\{1,\dots,n\}\to\{1,\dots,l\}$, and so $l!\,S(n,l)\le l^n\le n^n\le e^n\,n!$.

*Bounds.* If $e^s>\tau_1$, then $t_1+e^s>t'$, so $g$ vanishes near $s$ and $g^{(n)}(s)=0$. If $e^s\le\tau_1$, then $t_1+e^s>t_1$. With $c:=B_1\tau_1$
and $N_l=l!\,\nu_l\le l!\,\nu_n$ for $l\le n$,
$$|g^{(n)}(s)|\le\|h\|C_1\sum_{l=1}^nS(n,l)\,\tau_1^lB_1^lN_l\le\|h\|C_1\,\nu_n\sum_{l=1}^nl!\,S(n,l)\,c^l\le\|h\|C_1\,\nu_n\,n\,e^n\,n!\max\{1,c\}^n\le\|h\|C_1\bigl(2e\max\{1,c\}\bigr)^nN_n .$$
Also $|g|\le\|h\|C_1N_0$. So $g\in C\{N_n\}$. By Thm 4.2, $C\{N_n\}$ is quasi-analytic, and all derivatives of $g$ vanish at $s_0:=\log\tau_1+1$. Hence
$g\equiv0$, i.e. $f=0$ on $(t_1,\infty)$. As $h$ is arbitrary, $y=0$ on $(t_1,\infty)$; as $t_1\in(0,t')$ is arbitrary, $y\equiv0$. $\square$

*Remark.* The substitution $t=t_1+e^s$ maps the half-line $(t_1,\infty)$ onto $\mathbb R$. The factor $\tau^l=e^{ls}$ that it introduces compensates the
blow-up $t^{-k}$ at the left end, and the Stirling sum costs only a geometric factor. That is why the half-line bounds (4.1), with $N_k/k!$
nondecreasing, are enough. For $N_k=k!$ this gives a proof of Lemma `lem:identity` that does not use Taylor series.

### 4.3 Backward uniqueness

**Corollary B$_M$ [proved].** Let $\mathcal G\in C^\infty(\mathbb H;\mathbb H)$ satisfy (NZhyp). Let $M$ be strongly log-convex and **quasi-analytic**,
$\sum_{l\ge1}M_{l-1}/M_l=\infty$. Let $x_1,x_2\in L^\infty((0,\infty);\mathbb H)$ be weak $L^2_{\rm loc}$ solutions of (`eq:main`), each satisfying the
hypotheses of Theorem A$_M$ with this $M$; the ball and the constants $C_{\mathcal G},\rho$ may depend on the solution. If $x_1=x_2$ a.e. on $(t',\infty)$
for some $t'>0$, then $x_1=x_2$ a.e. on $(0,\infty)$.

*Proof.* By Lemma 2.1.2 we may assume $M_1=1$: the normalization depends only on $M$, not on the solution, and it preserves (G$_M$) and
quasi-analyticity. By Theorem `thm:NZ` the $C^\infty$ representatives agree on $(t',\infty)$. Let $t_1>0$. By (4.1) for each $x_i$, with constants
$\varepsilon_i$ and $Q_i:=Q_M(x_i)$ ($K$ depends only on $\mathcal G$), $y:=x_1-x_2$ satisfies $\|y^{(k)}(t)\|\le2K\max_i\varepsilon_i\,(\max_iQ_i/t_1)^kN_k$ for
$t\ge t_1$. $N$ satisfies the hypotheses of Lemma 4.3 by Lemma 2.1.4. Lemma 4.3 gives $y\equiv0$. $\square$

As for Corollary B, it suffices that (G$_M$) holds on the ball $\{\|z\|\le\max_i\|x_i\|_{L^\infty}\}$.

**Corollary B$'_M$ (local version) [proved].** Let $\mathcal G$ satisfy (NZhyp) and (G$_M$) on $\overline B=\{\|z\|\le r\}$, with $M$ strongly log-convex
and quasi-analytic. Let $x_1,x_2$ be bounded weak $L^2_{\rm loc}$ solutions ($C^\infty$ representatives) with $x_1=x_2$ on $(t',\infty)$. Then the
number $T_*$ of Corollary `cor:Bprime` is finite and $x_1=x_2$ on $(T_*,\infty)$.

*Proof.* This is the paper's proof of `cor:Bprime`, with Theorem A replaced by Theorem A$_M$ and Proposition 4.1, and Lemma `lem:identity` replaced by
Lemma 4.3. In detail: normalize $M_1=1$ as in the proof of Corollary B$_M$; $T_*<\infty$ by Lemma `lem:NZcons`(c). For $t_0>T_*$, the functions $y_i:=x_i(\cdot+t_0)$ are bounded weak solutions with values in
$\overline B$. By Proposition 4.1 they satisfy the bounds of Lemma 4.3, and $y_1-y_2$ vanishes on $(\max\{t'-t_0,1\},\infty)$. By Lemma 4.3, $y_1=y_2$,
that is, $x_1=x_2$ on $(t_0,\infty)$. Let $t_0\downarrow T_*$. $\square$

**Corollary C$_M$ (nonlinearities near $0$) [proved].** Let $0<r_0\le\infty$, $U_0=\{\|z\|<r_0\}$, and let $\mathcal G_0\in C^\infty(U_0;\mathbb H)$ satisfy
$\mathcal G_0(0)=0$, $\ell_0:=\|D\mathcal G_0(0)\|<\frac14$ and $\|D^l\mathcal G_0(z)\|\le C_{\mathcal G}M_l\rho^{-l}$ ($l\ge2$, $z\in U_0$), with $C_{\mathcal G}>0$ and $M$
strongly log-convex and quasi-analytic (not necessarily normalized). Put $r_1:=\min\bigl\{\frac{r_0}2,\frac{(\frac14-\ell_0)\rho^2}{6\,C_{\mathcal G}M_2}\bigr\}$. Then
backward uniqueness holds for weak $L^2_{\rm loc}$ solutions of $\frac{d}{dt}(Ax)=-x+\mathcal G_0(x)$ with $\operatorname{ess\,sup}_t\|x_i(t)\|<r_1$.

*Proof.* Repeat the paper's proof of `cor:C`, replacing the bound $2C_{\mathcal G}\rho^{-2}$ on $D^2\mathcal N=D^2\mathcal G_0$ by $C_{\mathcal G}M_2\rho^{-2}$. Taylor's
formula then gives $\|D\mathcal N(z)\|\le C_{\mathcal G}M_2\rho^{-2}\|z\|$ and $\|\mathcal N(z)\|\le\frac12C_{\mathcal G}M_2\rho^{-2}\|z\|^2$. On $\{\|z\|\le2r_1\}$, with the same cut-off,
$\|D\widetilde{\mathcal G}(z)\|\le\ell_0+\frac2{r_1}\cdot\frac12C_{\mathcal G}M_2\rho^{-2}(2r_1)^2+C_{\mathcal G}M_2\rho^{-2}(2r_1)=\ell_0+6C_{\mathcal G}M_2\rho^{-2}r_1\le\frac14$. The
remaining steps are unchanged: $\widetilde{\mathcal G}\in C^\infty$ has all derivatives bounded by Leibniz' rule, and $\widetilde{\mathcal G}=\mathcal G_0$ on $\{\|z\|<r_1\}$, so (G$_M$)
holds on $\{\|z\|\le\varepsilon_0\}$. Conclude with Corollary B$_M$ in place of Corollary B. For $M_l=l!$ we have $6M_2=12$, which is the paper's $r_1$. $\square$

**Proposition P$_M$ (counterexamples are not quasi-analytic near the tail) [proved].** Let $x_1\ne x_2$, $t_*$, $r_*$ be as in Proposition `prop:structure`.
For every $r>r_*$, every strongly log-convex quasi-analytic $M$ and all constants $C_{\mathcal G},\rho$, the bound (G$_M$) fails on $\{\|z\|\le r\}$.
Equivalently, with $\mathcal D_l(r):=\sup_{\|z\|\le r}\|D^l\mathcal G(z)\|$ (finite by (NZhyp)), $\limsup_{l\to\infty}(\mathcal D_l(r)/M_l)^{1/l}=\infty$ for every such $M$. For
example, by §5 (E2)–(E3), $\limsup_l\bigl(\mathcal D_l(r)/(l!\prod_{i=1}^p\log_i(l+c_i)^l)\bigr)^{1/l}=\infty$ for every $p\ge1$.

*Proof.* The first claim is the paper's proof of (b), with Corollary B$'_M$ in place of `cor:Bprime`. For the equivalence: if
$\limsup_l(\mathcal D_l/M_l)^{1/l}<1/\rho$, then $\mathcal D_l\le M_l\rho^{-l}$ for $l\ge l_0$, and finitely many $l$ are absorbed into $C_{\mathcal G}$. $\square$

---

## 5. Which classes are covered

Throughout, $\log_0x=x$, $\log_{i+1}x=\log(\log_ix)$, $\exp_0(1)=1$, $\exp_{i+1}(1)=e^{\exp_i(1)}$, and $c_i:=\exp_i(1)$ (so $c_1=e$, $c_2=e^e$). Then
$\log_q(c_i)=\exp_{i-q}(1)$ for $0\le q\le i$, and $\psi_i(k):=\log_i(k+c_i)$ is defined, increasing and $\ge1$ on $[0,\infty)$, with $\psi_i(0)=1$.

**(E1) Analytic, $M_l=l!$ [proved].** $m\equiv1$ and $\Lambda=1$. Theorem A$_M$ and Corollaries B$_M$, B$'_M$, C$_M$ reduce to Theorem A and Corollaries
B, B$'$, C of the paper, with the same $Q$ and $r_1$ (Remark 3(a)).

**(E2)–(E3) Denjoy's sequences [proved].** For $p\ge1$ let $M^{(p)}_l:=l!\prod_{i=1}^p\psi_i(l)^l$. For $p=1$ this is $M_l=l!\,(\log(l+e))^l$; for $p=2$
it is $l!\,(\log(l+e))^l(\log\log(l+e^e))^l$. Then:
1. $M^{(p)}$ is strongly log-convex;
2. $C\{M^{(p)}\}$ is quasi-analytic;
3. $M^{(p)}$ is derivation-closed: $M_{l+1}/M_l\le e^p(l+1)(l+1+c_p)^p$;
4. normalization data: $M_1=\prod_i\psi_i(1)$ and $\Lambda=M_2/(2M_1^2)=\prod_i\psi_i(2)^2/\psi_i(1)^2$. For $p=1$,
   $\Lambda=(\log(2+e)/\log(1+e))^2=1.3956\ldots$

So Theorem A$_M$, Proposition 4.1 with $x\in C\{M^{(p)}\}$ on every $[t_1,\infty)$, and Corollaries B$_M$, B$'_M$, C$_M$, P$_M$ all hold for $M^{(p)}$.

*Proof.* 1. $\log m_l=\sum_{i=1}^pF_i(l)$ with $F_i(k):=k\log\psi_i(k)$, $k\ge0$, so it suffices that each $F_i$ is convex on $[0,\infty)$. Put
$u_i:=(\log\psi_i)'$, $y:=k+c_i$ and $L_r:=\log_ry$. Since $L_r'=\prod_{q=0}^{r-1}L_q^{-1}$, we get $u_i=L_i'/L_i=\prod_{q=0}^iL_q^{-1}$. Moreover
$F_i'=\log\psi_i+ku_i$ and $F_i''=2u_i+ku_i'=(k^2u_i)'/k$ for $k>0$. For $k>0$,
$$\frac{(k^2u_i)'}{k^2u_i}=\frac2k-\sum_{r=0}^i\frac{L_r'}{L_r}=\frac2k-\frac1y\sum_{r=0}^i\prod_{q=1}^rL_q^{-1}.$$
Now $L_q\ge\log_q(c_i)=\exp_{i-q}(1)$, which is $\ge e$ for $q\le i-1$ and $=1$ for $q=i$. For $i=1$ the last sum is $1+L_1^{-1}\le2$. For $i\ge2$ it is at
most $\sum_{r=0}^{i-1}e^{-r}+e^{-(i-1)}\le\frac{e}{e-1}+e^{-1}<1.951$. In both cases $(k^2u_i)'/(k^2u_i)\ge\frac2k-\frac2y>0$, because $y>k$. Hence
$F_i''>0$ on $(0,\infty)$. Since $F_i\in C^2([0,\infty))$, $F_i$ is convex on $[0,\infty)$. Also $m_0=1$.
2. By convexity, $F_i(k)-F_i(k-1)\le F_i'(k)=\log\psi_i(k)+ku_i(k)$, and $ku_i(k)=k/(y\prod_{q=1}^iL_q)\le1$. So $m_k/m_{k-1}\le e^p\prod_i\psi_i(k)$ and,
as $c_i\le c_p$,
$$\frac{M_{k-1}}{M_k}=\frac{m_{k-1}}{k\,m_k}\ge\frac{e^{-p}}{k\prod_{i=1}^p\log_i(k+c_i)}\ge e^{-p}\phi(k),\qquad\phi(x):=\frac1{(x+c_p)\prod_{i=1}^p\log_i(x+c_p)} .$$
$\phi$ is positive and decreasing, with $\int_0^X\phi=\log_{p+1}(X+c_p)-\log_{p+1}(c_p)=\log_{p+1}(X+c_p)\to\infty$. So $\sum_k\phi(k)=\infty$ (integral
test), and Thm 4.2 applies; $M^{(p)}$ is log-convex by Lemma 2.1.1.
3. $M_{l+1}/M_l=(l+1)m_{l+1}/m_l\le(l+1)e^p\prod_i\psi_i(l+1)\le e^p(l+1)(l+1+c_p)^p$, since $\psi_i(x)\le x+c_p$.
4. Direct computation (Lemma 2.1.2). $\square$

[numerical] `code_B/check_examples.py` (a): the minimum second difference of $\log m_k$ over sampled $k\le2\cdot10^5$ is
$3.8\cdot10^{-7}$, $5.2\cdot10^{-7}$, $5.3\cdot10^{-7}$ for $p=1,2,3$. All are positive, consistent with item 1.

*Sharpness within the family [proved].* For $\beta>1$, the sequence $l!(\log(l+e))^{\beta l}$ is strongly log-convex (the same proof, with $F=\beta k\log\psi_1$)
but **not** quasi-analytic. Indeed $M_{k-1}/M_k=m_{k-1}/(km_k)\le1/(k\,\psi_1(k-1)^{\beta})$ (as $\log m_k-\log m_{k-1}\ge F'(k-1)\ge\beta\log\psi_1(k-1)$), which is
summable. For such $\mathcal G$, Theorem A$_M$ still gives the time regularity, but no backward uniqueness.

**(E4) Domination [proved].** Let $M$ be any positive sequence such that $M_l\le C_0B^lM'_l$ ($l\ge2$) for a strongly log-convex quasi-analytic $M'$.
Then (G$_M$) implies (G$_{M'}$) with $(C_{\mathcal G},\rho)$ replaced by $(C_0C_{\mathcal G},\rho/B)$, and all of §§3–4 applies with $M'$. Examples:
- $M_l=l!\,(\log l)^l$ for $l\ge2$, the example suggested in the task. The shift in (E2) only avoids $\log1=0$, and $\log l\le\log(l+e)$, so
  $M\le M^{(1)}$ for $l\ge2$.
- $l!\,(\log(l+c))^l$ for any $c>0$, since $\log(l+c)\le\max\{1,\log c\}\log(l+e)$.
- $M_l=l^l(\log(l+e))^l\le e^l\,l!\,(\log(l+e))^l$.
- Every $M_l\le C^{l+1}l!\prod_{i\le p}\psi_i(l)^l$.

**(E5) Gevrey, $M_l=(l!)^s$ with $s>1$ [proved].** $m_l=(l!)^{s-1}$ is log-convex, $m_0=1$, and $M_{l+1}/M_l=(l+1)^s$. Theorem A$_M$ and
Proposition 4.1 give $\|x^{(k)}(t)\|\le C(B/t_1)^k(k!)^s$ on $[t_1,\infty)$: Gevrey-$s$ regularity in time. The class is not quasi-analytic
($\sum l^{-s}<\infty$), so this yields no backward uniqueness.

**Proposition 5.1 (a sufficient criterion) [proved].** Let $M$ be positive with $M_0=1$, $m_k:=M_k/k!$, and
$G_k:=\max\{1,\max_{1\le i\le k}m_i^{1/i}\}$ ($k\ge1$). Suppose
(i) $G_{2k}\le D\,G_k$ for all $k\ge1$ and some $D\ge1$ (doubling), and (ii) $\sum_{k\ge1}\frac1{kG_k}=\infty$.
Then $\widetilde M_k:=k!\prod_{i=1}^kG_i$ is strongly log-convex and quasi-analytic, and $M_k\le D^{3k}\widetilde M_k$ for $k\ge1$. Hence (E4) applies:
Theorem A$_{\widetilde M}$ and Corollaries B$_{\widetilde M}$, B$'_{\widetilde M}$ hold for every $\mathcal G$ satisfying (G$_M$).

*Proof.* $\widetilde m_k=\prod_{i\le k}G_i$ has $\widetilde m_0=1$ and nondecreasing ratios $G_{k+1}$, so it is log-convex. $\widetilde M_{k-1}/\widetilde M_k=1/(kG_k)$, so
(ii) is quasi-analyticity. Next, $m_k\le G_k^k$ and $\log(G_k^k/\widetilde m_k)=\sum_{i=1}^k\log(G_k/G_i)$. For $1\le i\le k$ choose $p\ge0$ with
$2^pi\le k<2^{p+1}i$. Then $G_k\le G_{2^{p+1}i}\le D^{p+1}G_i$ by monotonicity and (i), so $\log(G_k/G_i)\le(1+\log_2(k/i))\log D$. Summing,
and using $\sum_{i=1}^k\log(k/i)=k\log k-\log k!\le k$ (as $k!\ge(k/e)^k$), we get
$\log(G_k^k/\widetilde m_k)\le(1+1/\log2)\,k\log D\le3k\log D$. $\square$

**Remark 5.2 (composition-stable classes) [proved, using Thm 4.2].** Let $M$ be log-convex with $M_0=1$ and quasi-analytic, and suppose
$m_k^{1/k}$ is *almost increasing*: $m_i^{1/i}\le C\,m_k^{1/k}$ for $i\le k$, with $C\ge1$. Then (ii) of Proposition 5.1 holds. So, if also $G$ is doubling,
$M$ is covered.

*Proof.* By Thm 4.2 and 19.11 (d)$\Leftrightarrow$(e), $\sum M_k^{-1/k}=\infty$. As $(k!)^{1/k}\ge k/e$, this gives $\sum_k1/(km_k^{1/k})=\infty$. If
$m_k^{1/k}<1$ for infinitely many $k$, then almost-increase gives $m_i^{1/i}<C$ for all $i$. So $G\le C$ and (ii) holds because $\sum1/k=\infty$.
Otherwise $m_k^{1/k}\ge1$ for $k\ge k_0$, so $G_k\le C\,m_k^{1/k}$ there, and $\sum_{k\ge k_0}1/(kG_k)\ge C^{-1}\sum_{k\ge k_0}1/(km_k^{1/k})=\infty$. $\square$

By [RS1, Thm 3.2] and [RS2, Thm 1], for $M$ log-convex with $\liminf m_k^{1/k}>0$ and derivation-closed, "$m_k^{1/k}$ almost increasing"
is equivalent to stability of the Roumieu class $C\{M\}$ under composition (and to inverse-closedness and to stability under solving ODEs) [cited].
So: **for every derivation-closed, quasi-analytic Denjoy–Carleman class that is stable under composition and has doubling $G$, Theorem A$_M$ and
Corollary B$_M$ hold, with $M$ replaced by the dominating sequence $\widetilde M$ of Proposition 5.1** [proved, modulo the cited equivalence, which is only
used to restate the hypothesis].

---

## 6. Limits of the method, and what remains open

The question in `SECOND_PASS_CANDIDATES.md` asks for log-convex $M$, i.e. $M$ itself log-convex. That is weaker than strong log-convexity. This section
shows that the gap is real for the method.

**Proposition 6.1 (a necessary condition for domination) [proved].** Let $M$ be positive with $M_0=1$, and suppose $M_l\le C_0B^lM'_l$ for all $l\ge1$,
where $M'$ is strongly log-convex and quasi-analytic. Then $\sum_{k\ge1}\frac1{kG_k}=\infty$, with $G_k$ as in Proposition 5.1.

*Proof.* $m'_k:=M'_k/k!$ is log-convex with $m'_0=1$. By Lemma 2.1.5, $(m'_k)^{1/k}$ is nondecreasing and $m'_{k-1}/m'_k\le(m'_k)^{-1/k}$. For $i\le k$,
$m_i^{1/i}\le C_0^{1/i}B\,(m'_i)^{1/i}\le\max\{1,C_0\}B\,(m'_k)^{1/k}$, and $1\le(m'_k)^{1/k}/m'_1$. Hence $G_k\le C_3(m'_k)^{1/k}$ with
$C_3:=\max\{\max\{1,C_0\}B,\,1/m'_1\}$. Therefore
$\infty=\sum_k\frac{M'_{k-1}}{M'_k}=\sum_k\frac{m'_{k-1}}{k\,m'_k}\le\sum_k\frac1{k(m'_k)^{1/k}}\le C_3\sum_k\frac1{kG_k}$. $\square$

**Example 6.2 (a log-convex quasi-analytic sequence not covered) [proved].** Let $k_n:=2^{2^n}$, so $k_1=4$, $k_2=16$, $k_3=256$ and $k_{n+1}=k_n^2$. Define
$M^\sharp_0:=1$ and $M^\sharp_i:=\varrho_iM^\sharp_{i-1}$, with $\varrho_i:=4$ for $1\le i\le4$ and $\varrho_i:=k_{n+1}$ for $k_n<i\le k_{n+1}$, $n\ge1$. Write $m_k:=M^\sharp_k/k!$
and let $G_k$ be as in Proposition 5.1. Then:
- (a) $M^\sharp$ is log-convex: $\varrho$ is nondecreasing.
- (b) $C\{M^\sharp\}$ is quasi-analytic: $\sum_i1/\varrho_i=1+\sum_{n\ge1}(k_{n+1}-k_n)/k_{n+1}=1+\sum_{n\ge1}(1-1/k_n)=\infty$.
- (c) $M^\sharp$ is derivation-closed: $\varrho_{i}\le\max\{4,i^2\}$, since $\varrho_i=k_n^2<i^2$ for $k_n<i\le k_{n+1}$.
- (d) $\varrho_i\ge i$ for all $i$, hence $M^\sharp_k\ge k!$ and $m_k\ge1$.
- (e) For $n\ge1$, $m_{2k_n}\ge(k_n/(4e))^{k_n}$. Hence $G_k\ge\sqrt{k_n/(4e)}$ for $k\ge2k_n$.
- (f) $\sum_k\frac1{kG_k}\le\sum_{k<8}\frac1k+\sum_{n\ge1}(1+\log k_n)\sqrt{4e/k_n}<\infty$.
- (g) $m_{k_{n+1}}\le e^{k_{n+1}}$; hence $m_k^{1/k}$ is not almost increasing.

Consequently (Proposition 6.1), $M^\sharp$ is not dominated, in the sense of (E4), by any strongly log-convex quasi-analytic sequence, and §§3–5 say
nothing about $\mathcal G$ satisfying (G$_{M^\sharp}$).

*Proof of (e)–(g).* (e) For $n\ge1$, $2k_n\le k_n^2=k_{n+1}$, so $\varrho_i=k_n^2$ for $k_n<i\le2k_n$. With (d),
$M^\sharp_{2k_n}=M^\sharp_{k_n}\prod_{i=k_n+1}^{2k_n}\varrho_i\ge k_n!\,k_n^{2k_n}\ge(k_n/e)^{k_n}k_n^{2k_n}$. Since $(2k_n)!\le(2k_n)^{2k_n}$, we get $m_{2k_n}\ge(k_n/(4e))^{k_n}$.
The bound on $G_k$ follows because $G$ is nondecreasing.
(f) For $n\ge1$ and $2k_n\le k<2k_{n+1}$, (e) gives $G_k\ge\sqrt{k_n/(4e)}$, and
$\sum_{k=2k_n}^{2k_{n+1}-1}\frac1k\le\frac1{2k_n}+\log\frac{k_{n+1}}{k_n}\le1+\log k_n$. For $k<2k_1=8$ use $G_k\ge1$. The last series is
$\sum_n(1+2^n\log2)\sqrt{4e}\,2^{-2^{n-1}}$, which converges.
(g) For $i\le k_{n+1}$ we have $\varrho_i\le k_{n+1}$, so $M^\sharp_{k_{n+1}}\le k_{n+1}^{k_{n+1}}$, and $k!\ge(k/e)^k$ gives $m_{k_{n+1}}\le e^{k_{n+1}}$. With (e),
$m_{2k_n}^{1/(2k_n)}/m_{k_{n+1}}^{1/k_{n+1}}\ge\sqrt{k_n/(4e)}/e\to\infty$, while $2k_n\le k_{n+1}$. $\square$

[numerical] `code_B/examples_out.txt` (b):
- $\sum_{i\le k}M^\sharp_{i-1}/M^\sharp_i=1.75,\ 2.69,\ 3.68$ at $k=16,256,65536$, growing by about 1 per block;
- $\sum_{i\le k}1/(iG_i)=0.845,\ 1.444,\ 1.651,\ 1.6631$ at $k=16,256,65536,3\cdot10^6$;
- $m_{2k_n}^{1/(2k_n)}=4.21,\ 19.57,\ 344.0$ for $n=2,3,4$, against the lower bounds $1.21,\ 4.85,\ 77.6$ of (e).

**Remark 6.3 (the class $C\{M^\sharp\}$ is not stable under composition) [cited: RS2, Thm 1; hypotheses checked].** In the notation of [RS2], where weights
omit the factorial, the weight is $m$. The hypotheses of [RS2, Thm 1] hold:
- $1=m_0\le m_1=4$;
- $k!\,m_k=M^\sharp_k$ is log-convex;
- $\liminf m_k^{1/k}\ge1>0$;
- $\sup_k(m_{k+1}/m_k)^{1/k}<\infty$, because $m_{k+1}/m_k=\varrho_{k+1}/(k+1)\le\max\{4,k+1\}$.

Its condition (1), "$m_k^{1/k}$ almost increasing", fails by (g). Hence the Roumieu class $C\{M^\sharp\}$ is not stable under composition, under
inversion or under solving ODEs, and it is not inverse-closed. In particular, for $M^\sharp$ one should not expect the conclusion "$x\in C\{M^\sharp\}$" of Proposition 4.1 in general [heuristic].
The failure of ODE-stability in [RS2] concerns non-autonomous finite-dimensional ODEs, not (`eq:main`) specifically.

**Lemma 6.4 (no admissible weight for $M^\sharp$) [proved, using Thm 4.2].** Let $m=M^\sharp/k!$ be as in Example 6.2, let $\kappa\ge1$, and let
$(\mu_k)_{k\ge0}$ be positive with $\mu_0=1$ and
(A) $m_j\,\mu_1^j\le\kappa^j\mu_j$ for all $j\ge1$; (B) $\mu_a\,\mu_b\le\kappa\,\mu_{a+b}$ for all $a,b\ge1$.
Then there is a nonzero $f\in C^\infty(\mathbb R)$ that vanishes on a half-line and satisfies $\|f^{(k)}\|_{L^\infty(\mathbb R)}\le k!\,\mu_k$ for all $k\ge0$. So bounds of the
form $\|y^{(k)}\|\le CB^kk!\,\mu_k$ never imply an identity theorem.

*Proof.* Let $\beta:=\min\{1,\mu_1/\kappa\}$. By (A) and $m_j\ge1$, $\mu_j\ge(\mu_1/\kappa)^j\ge\beta^j$ for all $j\ge0$, and $\mu_a\ge\beta^am_a$. Let $1\le a\le k$ and write
$k=qa+r$ with $q\ge1$, $0\le r<a$. Iterating (B), $\mu_{qa}\ge\kappa^{-(q-1)}\mu_a^q$, and $\mu_k\ge\kappa^{-1}\mu_{qa}\mu_r$ if $r\ge1$. So
$\mu_k\ge\kappa^{-q}\mu_a^q\beta^r\ge\kappa^{-q}\beta^{qa+r}m_a^q\ge(\beta/\kappa)^k\,m_a^q$. Since $m_a\ge1$ and $q/k\ge q/((q+1)a)\ge1/(2a)$, this gives
$\mu_k^{1/k}\ge(\beta/\kappa)\,m_a^{1/(2a)}$. With $a=2k_n$ and (e): $\mu_k^{1/k}\ge(\beta/\kappa)(k_n/(4e))^{1/4}$ for all $k\ge2k_n$, $n\ge1$.

Define $h_k:=(\beta/\kappa)\max\{1,(k_n/(4e))^{1/4}\}$ for $2k_n\le k<2k_{n+1}$, $n\ge1$, and $h_k:=\beta/\kappa$ for $0\le k<8$. Then $h$ is nondecreasing and
$\mu_k^{1/k}\ge h_k$ for $k\ge1$ (using also $\mu_k^{1/k}\ge\beta$). As in (f), $\sum_k\frac1{kh_k}<\infty$, by the factor $(4e/k_n)^{1/4}$ and the double-exponential
growth of $k_n$. Put $v_i:=i\,h_{\lfloor i/2\rfloor}$ and $V_k:=\prod_{i=1}^kv_i$, $V_0=1$. Then $v$ is nondecreasing, so $V$ is log-convex. Each $j\ge1$
equals $\lfloor k/2\rfloor$ for exactly two $k$, both $\ge2j$, so $\sum_{k\ge1}V_{k-1}/V_k=\sum_k\frac1{k\,h_{\lfloor k/2\rfloor}}\le\frac1{h_0}+\sum_{j\ge1}\frac1{jh_j}<\infty$.
Moreover $V_k\le k!\,h_{\lfloor k/2\rfloor}^k\le k!\,h_k^k\le k!\,\mu_k$. By Thm 4.2, (e)$\Rightarrow$(a), $C\{V_k\}$ is not quasi-analytic. So there is $f_0\in C\{V_k\}$,
$f_0\not\equiv0$, with $f_0^{(n)}(0)=0$ for all $n$ and $\|f_0^{(n)}\|_\infty\le\beta_0B_0^nV_n$. One of $f_1:=f_0\mathbf 1_{[0,\infty)}$ and $f_1:=f_0\mathbf 1_{(-\infty,0]}$ is nonzero. It is
$C^\infty$, with derivatives $f_0^{(n)}$ times the indicator, so it obeys the same bounds and vanishes on a half-line. Then $f(s):=\beta_0^{-1}f_1(s/B_0)$
satisfies $\|f^{(n)}\|_\infty\le V_n\le n!\,\mu_n$. $\square$

*Interpretation [heuristic].* (A) and (B) are what the scheme of §3 needs from a weight $W_k=k!\,\mu_k$ for $\|x^{(k)}\|$ when $\|D^l\mathcal G\|$ is as large
as (G$_{M}$) allows. The term $l=j$, $a=(1,\dots,1)$ of (`eq:Rk`), namely $D^j\mathcal G(x)[z_1,\dots,z_1]/j!$, can be absorbed only if
$m_j\mu_1^j\lesssim\kappa^{j}\mu_j$. The terms with $l=2$ need $m_2\mu_a\mu_b\lesssim\kappa\,\mu_{a+b}$. Both conditions are invariant under $\mu_k\to B^k\mu_k$, so the
freedom in $Q$ does not help. For $M=M^\sharp$, Lemma 6.4 shows that every weight with (A) and (B) defines a class without an identity theorem.
**So, in this sense, no argument that estimates the Faà di Bruno sum term by term and then uses an identity theorem in $t$ can prove backward
uniqueness under (G$_{M^\sharp}$).** A proof for such $M$ would need cancellations in (`eq:Rk`), or a mechanism other than quasi-analyticity in time. For strongly
log-convex normalized $M$, $\mu=m$ satisfies (A) and (B) with $\kappa=1$ ($m_am_b\le m_0m_{a+b}$ for log-convex $m$), and the $l=2$ requirement with
$\kappa=\Lambda$. Lemma W is the refined form of these inequalities that the actual proof needs, because of the factor $\lambda^{1/2}$ in (3.5).

**Open items.**
- (O1) [open] Theorem A$_M$ or Corollary B$_M$ for log-convex quasi-analytic $M$ not dominated by a strongly log-convex quasi-analytic sequence, for
  example $M^\sharp$. By Lemma 6.4 and its interpretation, the smallest missing ingredient is not a sharper weight inequality of the type of Lemma W;
  no such inequality exists for $M^\sharp$. We do not know whether bounded solutions are quasi-analytic in time in this case, even for $A=I$, where
  backward uniqueness is trivial.
- (O2) [open] The gap between Proposition 5.1 and Proposition 6.1 is the doubling condition (i). We did not decide whether (ii) alone implies
  domination.
- (O3) [open, untouched] General $C^\infty$ nonlinearities (the Question) and Problem `prob:ML`. Proposition P$_M$ only sharpens the description of a
  hypothetical counterexample.

---

## 7. Numerics (evidence only)

All scripts are in `code_B/`, run with `nice -n 10` on one core, in float64 or mpmath; outputs are `.txt` files under 5 kB.

| Script / output | What it checks | Result |
|---|---|---|
| `check_lemmaW.py` / `lemmaW_out.txt` | (W) over all partitions of $j\le36$, 39 normalized log-convex sequences | max of $\log$LHS$-\log$RHS is $0$ for the 17 sequences with $m_2=1$ (equality e.g. at $j=2$, $a=(1,1)$), negative for the other 22 |
| `check_constants_B.py` / `constants_B_out.txt` | constants of §3: $\zeta(3/2)=2.612375$; $\sum_{l\ge2}l^316^{-(l-2)}=9.971674$; step-$k$ constant $0.46413<0.5625$; $8\sqrt2K=18.86<40$; $12800\zeta^2=87353.7\ge455.1$; $\max_k(k/(k-1))^{2k-1}=8\le2e^2$; $\sup_k(k/(k-1))^{2k-3}<e^2$; saturated Lemma R$_M$ for $j\le17$ | all as required; saturated ratio $\le0.172$ |
| `check_examples.py` / `examples_out.txt` | (a) log-convexity of Denjoy's $m^{(p)}$, $p=1,2,3$, sampled $k\le2\cdot10^5$; (b) Example 6.2: partial sums, bound (e), the analytic bound of (f) | (a) min second difference $\ge3.8\cdot10^{-7}>0$; (b) $\sum M_{i-1}/M_i$ grows by about 1 per block; $\sum1/(iG_i)\approx1.6631$ at $k=3\cdot10^6$; (e) holds with margin; (f) bound $0.65+8.56$ |

The numerics test only finite ranges and cannot replace the proofs in §§2–6. They are there to catch algebra slips in Lemma W, in the constants,
and in the examples.

---

## 8. References

- [Ru] W. Rudin, *Real and Complex Analysis*, 3rd ed., McGraw–Hill, 1987, §§19.6–19.11 (Denjoy–Carleman theorem, Thm 19.11).
- [Ro] C. Roumieu, Ultra-distributions définies sur $\mathbb R^n$ et sur certaines classes de variétés différentiables, *J. Analyse Math.* 10 (1962/63), 153–192.
- [Ko] H. Komatsu, Ultradistributions I. Structure theorems and a characterization, *J. Fac. Sci. Univ. Tokyo Sect. IA Math.* 20 (1973), 25–105.
- [Dy] E. M. Dyn'kin, Pseudoanalytic extension of smooth functions. The uniform scale, *Amer. Math. Soc. Transl. (2)* 115 (1980), 33–58.
- [RS1] A. Rainer, G. Schindl, Composition in ultradifferentiable classes, *Studia Math.* 224 (2014), no. 2, 97–131; arXiv:1210.5102. Used: §2.1
  (definitions (M$_{lc}$), (M$_{wlc}$), (M$_{dc}$), (M$_{ai}$), (M$_{FdB}$)), Lemma 2.2(1), Prop. 3.1, Thm 3.2.
- [RS2] A. Rainer, G. Schindl, Equivalence of stability properties for ultradifferentiable function classes, *RACSAM* 110 (2016), 17–32;
  arXiv:1407.6673. Used: Thm 1 (standing assumptions $1=M_0\le M_1$, $k!M_k$ log-convex; hypotheses $\liminf M_k^{1/k}>0$, $\sup(M_{k+1}/M_k)^{1/k}<\infty$).
- [NZ] and all other paper references: as in `paper/smooth-backward-uniqueness/main.tex`.

The two Rainer–Schindl PDFs were read from `/tmp` (not stored in the repository), to check their conventions: their $M$ is our $m$, and their
"weakly log-convex" means our "$M$ log-convex".

---

## 9. Claims ledger (constructor B, second pass, 2026-12-08; all audit pending)

| ID | Claim | Tag | Where |
|---|---|---|---|
| B2-0 | Openness re-check: nothing newer than 2026-12-06; NZ has 0 citing works (OpenAlex) | search record (not a mathematical claim) | §0 |
| B2-1 | Lemma 2.1 (normalization; $\lambda_k\ge1$ nondecreasing; $N=\sqrt{M_kM_{k+1}}$ log-convex, $N_0=1$, $N_k/k!$ nondecreasing, quasi-analytic iff $M$ is; $\mu_k^{1/k}$ nondecreasing) | [proved] | §2.1 |
| B2-2 | Lemma W: $m_l\prod m_{a_i}\prod_{i\ne i_*}\lambda_{a_i}^{1/2}\le m_2^{\,l-1}m_j$ for log-convex $m$ with $m_0=m_1=1$ | [proved]; [numerical] check $j\le36$ | §2.2 |
| B2-3 | Theorem A$_M$: bounds (3.2), (3.3) with $Q_M=40+12800\zeta^2K^2\Lambda^2(\varepsilon/\rho)^2(1+C_{\mathcal G}/\rho)^2$, any bounded self-adjoint $A$, $M$ strongly log-convex (no quasi-analyticity) | [proved] | §3 |
| B2-3a | Lemma R$_M$, Lemma Q$_M$, steps $k=2$ and $k\ge3$ | [proved]; constants [numerical] confirmation | §3.2–3.4 |
| B2-3b | Gevrey-$s$ time regularity for Gevrey-$s$ $\mathcal G$ ($s>1$) | [proved] (novelty unchecked) | Rem. 3(c), (E5) |
| B2-4 | Prop. 4.1: $\|x^{(k)}(t)\|\le\varepsilon K(Q_M/t_1)^kN_k$ on $[t_1,\infty)$; $x\in C\{M\}$ there if $M$ is derivation-closed | [proved] | §4.1 |
| B2-5 | Lemma 4.3: identity theorem on half-lines for the class of B2-4 (substitution $t=t_1+e^s$, Stirling numbers) | [proved], using Rudin Thm 19.11 [cited, hypotheses checked] | §4.2 |
| B2-6 | Corollary B$_M$ (backward uniqueness, $M$ strongly log-convex and quasi-analytic, any bounded self-adjoint $A$) | [proved] | §4.3 |
| B2-7 | Corollary B$'_M$ (local version); Corollary C$_M$ with $r_1=\min\{\frac{r_0}2,\frac{(1/4-\ell_0)\rho^2}{6C_{\mathcal G}M_2}\}$ | [proved] | §4.3 |
| B2-8 | Prop. P$_M$: in a counterexample, $\limsup_l(\mathcal D_l(r)/M_l)^{1/l}=\infty$ for every strongly log-convex quasi-analytic $M$ and $r>r_*$ | [proved] | §4.3 |
| B2-9 | Denjoy's sequences $l!\prod_{i\le p}\log_i(l+c_i)^l$ are strongly log-convex, quasi-analytic and derivation-closed; for $\beta>1$, $l!(\log(l+e))^{\beta l}$ is strongly log-convex but not quasi-analytic | [proved]; [numerical] for $p\le3$ | §5 |
| B2-10 | Domination (E4), covering e.g. $l!(\log l)^l$ and $l^l(\log(l+e))^l$; Prop. 5.1 (doubling $G$ and $\sum1/(kG_k)=\infty$ ⇒ dominated by a strongly log-convex quasi-analytic $\widetilde M$, $M_k\le D^{3k}\widetilde M_k$) | [proved] | §5 |
| B2-11 | Remark 5.2: almost-increasing $m_k^{1/k}$ + quasi-analytic ⇒ $\sum1/(kG_k)=\infty$; with [RS1, Thm 3.2], [RS2, Thm 1] [cited], every derivation-closed, composition-stable quasi-analytic class with doubling $G$ is covered | [proved] (restatement via the cited equivalence) | §5 |
| B2-12 | Prop. 6.1: domination ⇒ $\sum1/(kG_k)=\infty$ | [proved] | §6 |
| B2-13 | Example 6.2: $M^\sharp$ log-convex, quasi-analytic, derivation-closed, $\sum1/(kG_k)<\infty$; hence not dominated | [proved]; [numerical] partial sums | §6 |
| B2-14 | Remark 6.3: $C\{M^\sharp\}$ not stable under composition, inversion or ODEs | [conditional on RS2, Thm 1] (hypotheses checked) | §6 |
| B2-15 | Lemma 6.4: for $M^\sharp$, every weight with (A), (B) admits a nonzero function vanishing on a half-line | [proved], using Rudin Thm 19.11 [cited, hypotheses checked] | §6 |
| B2-16 | Extending §3 to all log-convex quasi-analytic $M$ (the statement as posed in the candidates file) by term-by-term Faà di Bruno bounds + identity theorem in $t$ | [failed]: provably impossible for $M^\sharp$ by B2-15, if "term-by-term" means (A)+(B); that reading is heuristic | §6 |
| B2-17 | Theorem A$_M$/Cor. B$_M$ for general log-convex quasi-analytic $M$ (e.g. $M^\sharp$); doubling gap (O2); Question / Problem ML | open (not claimed) | §6 |

**Bottom line.** The quasi-analytic extension asked for in the open problem holds under the classical Roumieu hypothesis "$M_l/l!$ log-convex".
More generally it holds whenever $M$ is dominated by such a quasi-analytic sequence, which covers Denjoy's sequences and all composition-stable
quasi-analytic classes with doubling $G$. It is **not** reached for the literal hypothesis "$M$ log-convex". There the method provably cannot work
(Example 6.2, Lemma 6.4), and the statement remains open.
