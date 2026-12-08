# Hostile audit B (second pass) — N181, quasi-analytic nonlinearities

Auditor: hostile auditor, second pass. Written incrementally (2026-12-08).
Scratch code: `code_hostile_B/` (outputs as `.txt`). Third-party sources were read only outside the repository: the arXiv sources
of two Rainer–Schindl papers in `/tmp`, and the text of Rainer's survey, fetched by web search. Nothing third-party was added to the repository.

## 0. Version audited

- File: `targets/smooth-backward-uniqueness/constructor_B.md`, commit `4415d4b1`
  ("constructor B (quasi-analytic Denjoy-Carleman nonlinearities; audit pending)").
- md5 of the working copy: `a45e60b8f0580a344c5169ecf099725f`; `git show 4415d4b1:…/constructor_B.md | md5sum` gives the same value.
  This is the version named in the task.
- Compared against `paper/smooth-backward-uniqueness/main.tex` (read in full): (NZhyp) = `eq:NZhyp`, Theorem `thm:A`, Lemmas `lem:NZcons`,
  `lem:FdB`, `lem:energy`, `lem:energyk`, `lem:interp`, `lem:S`, `lem:R`, `lem:Q`, §§`ss:k2`, `ss:k3`, `ss:conclusion`, Lemma `lem:identity`,
  Corollaries `cor:B`, `cor:Bprime`, `cor:C`, Proposition `prop:structure`, Remark `rem:gamma`, §`s:open`.
- Also read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, paragraph 4 of `targets/SECOND_PASS_CANDIDATES.md` (the question as posed).

## 1. Rerun of `code_B/`

All three scripts were rerun with `nice -n 10` on one core. Their outputs are **byte-identical** to the committed files
(`diff` empty): `check_lemmaW.py` → `lemmaW_out.txt` (9.9 s), `check_constants_B.py` → `constants_B_out.txt` (5.8 s),
`check_examples.py` → `examples_out.txt` (2.2 s). The counts quoted in the constructor's §2.2 Remark (iv) are correct: 39 sequences
(1 + 3 + 20 + 3 + 12), of which 17 have $m_2=1$ (the 16 kinks with $K\ge2$ and the two-kink case with $K_1=2$), and the maximum of
$\log\mathrm{LHS}-\log\mathrm{RHS}$ is $0$ exactly for those 17 and negative for the other 22.

## 2. Section 2 of constructor_B (weight sequences, Lemma 2.1, Lemma W)

### 2.1 Terminology and the Rainer–Schindl correspondence — VALID WITH ONE WORDING FIX (F1)

Checked against the arXiv sources of [RS1] (arXiv:1210.5102, the Studia Math. version) and [RS2] (arXiv:1407.6673), read in `/tmp`.
- **(F1) The name "strongly log-convex" is not new.** Line 77 says "'Strongly' is our name". In fact it is the standard name, with exactly
  this meaning, in the convention where $M$ contains the factorial: A. Rainer, *Ultradifferentiable extension theorems: a survey*,
  Expo. Math. 40 (2022), no. 3, 679–757 (arXiv:2107.01061), Definition 2.2: "Log-convexity of the sequence $m$ defined by
  $m_k:=M_k/k!$ is a stronger useful property … A weight sequence $M$ with this property is said to be strongly log-convex". The same survey,
  Remark 2.7(1), states that strong log-convexity implies the (FdB)-property. *Fix:* replace "('Strongly' is our name." by "(This is the standard
  name in the convention where $M$ contains the factorial, e.g. [Rainer's survey, Def. 2.2].", and add the survey to §8. No mathematical change.
  (The survey's "weight sequence" also requires $M_1\ge1$ and $M_k^{1/k}\to\infty$. The constructor's definition does not, and nothing below needs them.)
- [RS1, §2.1] defines classes by $\sup|f^{(k)}|/(\rho^k\,k!\,M_k)$, so their $M_k$ is our $m_k=M_k/k!$. Their (M$_{\rm lc}$) "log-convex" is
  $M_k^2\le M_{k-1}M_{k+1}$, and their (M$_{\rm wlc}$) "weakly log-convex" means that $k!M_k$ is log-convex. So "strongly log-convex"
  (constructor) = RS "log-convex" for $m$, and "$M$ log-convex" (the candidates file) = RS "weakly log-convex". Correct as stated.
- (M$_{\rm FdB}$): $M_jM_{\alpha_1}\cdots M_{\alpha_j}\le C^kM_k$ for $\alpha_1+\dots+\alpha_j=k$. The loss is geometric in the order $k$, as the
  constructor says in Remark (iii).
- [RS1, Lemma 2.2(1)]: a log-convex sequence has (FdB) with $C:=\max\{M_1,1\}$ (proof by induction on $k$). Correctly cited in Remark (i).
- [RS1, Introduction]: "It is well-known that $\mathcal E^{[M]}$ is stable under composition, if $M$ is log-convex, see [Roumieu 1962/63],
  [Komatsu 1973], [Dyn'kin 1980]". The three references [Ro], [Ko], [Dy] of the constructor are exactly these (the Komatsu paper is
  *Ultradistributions I*, J. Fac. Sci. Univ. Tokyo 20 (1973)). Correct.
- (M$_{\rm dc}$) in [RS1] is $M_{k+1}\le C^kM_k$ ($k\ge1$) for the weight without factorial. Since $M_{k+1}/M_k=(k+1)m_{k+1}/m_k$ in our
  notation and $(k+1)\le 2^k$, it is equivalent, up to constants, to $M_{k+1}\le AH^kM_k$. Correct (Prop. 4.1).

### 2.2 Lemma 2.1 — VALID

Every item checked by hand.
1. $(l!)^2\le(l-1)!(l+1)!$ and products of log-convex sequences are log-convex. ✓
2. $\hat M_l\hat\rho^{-l}=M_l\rho^{-l}$; $\hat m_l=m_lm_1^{-l}$ with $m_1=M_1$; $\hat M_{l-1}/\hat M_l=M_1M_{l-1}/M_l$. ✓
3. $\lambda_k$ nondecreasing is log-convexity of $m$; $\lambda_0=m_1/m_0=1$; $m_k=\prod_{q<k}\lambda_q\ge1$; $\Lambda=m_2=\lambda_1$. ✓
4. $N_0=\sqrt{M_0M_1}=1$; $N_k^2\le N_{k-1}N_{k+1}\iff M_kM_{k+1}\le M_{k-1}M_{k+2}$, which is the product of two log-convexity inequalities
   divided by $M_kM_{k+1}$; $\nu_k=\sqrt{(k+1)m_km_{k+1}}$ is nondecreasing; $N_{k-1}/N_k=\sqrt{M_{k-1}/M_{k+1}}$ is the geometric mean of
   $M_{k-1}/M_k\ge M_k/M_{k+1}$. Hence $\sum_{k\ge2}M_{k-1}/M_k\le\sum_{k\ge1}N_{k-1}/N_k\le\sum_{k\ge1}M_{k-1}/M_k$, and quasi-analyticity of
   $C\{N\}$ and of $C\{M\}$ are equivalent (Rudin 19.11 applies to both: both start with $1$ and are log-convex). ✓
5. Convex $\phi$ with $\phi(0)=0$ has nondecreasing $\phi(k)/k$; $\mu_k=\prod_{q\le k}(\mu_q/\mu_{q-1})\le(\mu_k/\mu_{k-1})^k$. ✓

**Answer to the task's question "is $C\{N\}$ quasi-analytic whenever $C\{M\}$ is, under the stated hypotheses?"** Yes. The hypotheses are:
$M$ strongly log-convex and normalized ($M_0=M_1=1$). Then $N_0=1$ and $N$ is log-convex, so Rudin 19.11 applies to $N$, and
$N_{k-1}/N_k\ge M_k/M_{k+1}$ gives divergence of $\sum N_{k-1}/N_k$. (Only log-convexity of $M$ and $M_0=M_1=1$ are needed for this part;
strong log-convexity is needed for the monotonicity of $N_k/k!$ used in Lemma 4.3.) Note also $N_k\ge M_k$, so $C\{N\}\supseteq C\{M\}$.

### 2.3 Lemma W — VALID

Re-derived line by line.
- $d_k=\log\lambda_k$ is nondecreasing with $d_0=0$, and $\log m_k=\sum_{q<k}d_q$ (uses $m_0=1$). ✓
- The left side of (W) depends only on the multiset of parts and on which maximal part is excluded; all maximal parts have the same
  value, so the choice of $i_*$ among them does not matter. The relabelling $\alpha_1=a_{i_*}\ge\alpha_2\ge\dots\ge\alpha_l$ is legitimate. ✓
- Block decomposition: $\log m_j-\sum_i\log m_{\alpha_i}=\sum_{i\ge2}E_i$ with $E_i=\sum_{r<\alpha_i}(d_{S_{i-1}+r}-d_r)\ge0$. ✓
- $S_{i-1}\ge(i-1)\alpha_i$ (each earlier part is $\ge\alpha_i$), so $S_{i-1}\ge i-1$ and $S_{i-1}\ge\alpha_i$. ✓
- Case $\alpha_i=1$: $E_i=d_{S_{i-1}}\ge d_{i-1}\ge d_{i-1}-\tfrac12d_1$. ✓ Case $\alpha_i\ge2$: keeping $r=0,1$ gives
  $E_i\ge d_{i-1}+d_{\alpha_i+1}-d_1\ge d_{i-1}+\tfrac12d_{\alpha_i}-d_1$. ✓
- $\sum_{i=2}^ld_{i-1}=\log m_l$ (uses $d_0=0$, i.e. $m_1=1$) and $d_1=\log m_2$. Exponentiating gives (W). ✓
- At $j=2$, $a=(1,1)$ the ratio LHS/RHS is $m_2^{-1/2}$, so (W) is sharp when $m_2=1$, as the constructor says.

The proof is short and complete. It also shows that dropping the $\lambda$-factor gives $m_l\prod m_{a_i}\le m_j$ (only the $r=0$ terms are
needed), which is the normalized form of [RS1, Lemma 2.2(1)]. Independent numerical check: §2.4 below.

### 2.4 Independent numerical check of Lemma W — consistent

`code_hostile_B/lemmaW_hostile.py` (output `lemmaW_hostile_out.txt`) was written from scratch, without reusing `code_B/`.
- *Part 1, exact arithmetic.* For 12 normalized log-convex sequences with integer ratios $\lambda_k$ (analytic; $m=k!$; a late kink
  $1,1,1000,\dots$; an early kink; a staircase; squares; six random nondecreasing integer sequences), (W) is checked in the squared form
  $m_l^2\prod m_{a_i}^2\prod_{i\ne i_*}\lambda_{a_i}\le m_2^{2(l-1)}m_j^2$. The check is in integers, over **all compositions** (not only
  partitions) of every $j\le15$, and over every admissible choice of $i_*$ among the maximal parts. Result: 0 violations. The maximum of
  $\log(\mathrm{LHS}/\mathrm{RHS})$ is $0$ exactly for the sequences with $m_2=1$, for which $j=2$, $a=(1,1)$ is an equality case. For $m\equiv1$ every case
  is an equality. For the other sequences the maximum is negative, as predicted.
- *Part 2, adversarial search.* Hill-climbing over the increments $d_k$ (kept nondecreasing, $d_0=0$), maximizing $\log\mathrm{LHS}-\log\mathrm{RHS}$
  over partitions of $j\le14$. Best value: $0.000000$, which is the equality case.
- *Part 3, control.* With non-monotone increments the same search finds $+16.56$. So the test can detect violations, and monotonicity of
  $d$ is really used.

## 3. Theorem A$_M$ (constructor §3) — VALID

### 3.1 The reused paper lemmas do not use analyticity — confirmed

In `main.tex`, `eq:analytic` (line 90) is referenced inside the proof of Theorem `thm:A` only at line 280 (setup), line 330 (proof of
Lemma `lem:R`) and line 365 (the bound $\|D^2\mathcal G\|\le2C_{\mathcal G}\rho^{-2}$ in the step $k=2$). The statements and proofs of Lemmas `lem:NZcons`
(l. 184), `lem:FdB` (l. 207), `lem:energy` (l. 239), `lem:energyk` (l. 256), `lem:interp` (l. 271) and `lem:S` (l. 306) do not use it. They
use (NZhyp), boundedness of $x$, self-adjointness of $A$, and combinatorics. The paper's §3.4 (`ss:k3`) uses only Lemma `lem:R`, (Q1)–(Q3) and
elementary inequalities. The constructor replaces each of the three uses. Line 280 becomes "(G$_M$) applies at every $x(t)$" (§3.1). Line 330
becomes Lemma R$_M$, and line 365 becomes $\|D^2\mathcal G\|\le C_{\mathcal G}M_2\rho^{-2}$ (§3.3). So the claim "paper results used unchanged" (lines 70–73) is
correct.

### 3.2 Setup, pointwise bound (3.5), case $k=1$ — VALID

- $c_k=z_k/M_k$, $\iota_k=I_k^{1/2}/M_k$, $b_k=\varepsilon KQ_M^{k-1}k^{-2}$, $p_a=(2(a+1)b_ab_{a+1})^{1/2}$. Formula (3.4) is the paper's (`eq:ma`) with
  $Q_M$ for $Q$. ✓
- (3.5): $\|c_a\|^2\le2I_a^{1/2}I_{a+1}^{1/2}/M_a^2=2(M_{a+1}/M_a)\iota_a\iota_{a+1}=2(a+1)\lambda_a\iota_a\iota_{a+1}\le\lambda_ap_a^2(\sigma-t_0)^{-2a}$ under
  $(H_a)$, $(H_{a+1})$. ✓ The extra factor $\lambda_a^{1/2}$ is real: it is the reason Lemma W carries $\prod\lambda^{1/2}$.
- $k=1$: $M_1=1$, so $\iota_1=I_1^{1/2}$. The paper's argument uses no property of $\mathcal G$ beyond (NZhyp). ✓

### 3.3 Lemma R$_M$ — VALID

Re-derived line by line.
- Faà di Bruno in Taylor-coefficient form, with $z_a/a!=m_ac_a$. By (G$_M$), $\|D^l\mathcal G\|\le C_{\mathcal G}\,l!\,m_l\rho^{-l}$, and $j!/M_j=1/m_j$. This gives
  the displayed bound for $\|R_j\|/M_j$. ✓
- $a_{i_*}\le j-1$ and $a_i\le j/2$ for $i\ne i_*$. (3.5) is needed only for $a\le j/2$, so $(H_a)$ is needed up to $\lfloor j/2\rfloor+1\le j-1$ for $j\ge3$.
  For $j=2$ the lemma's hypotheses list (3.5) for $a=1$ explicitly. In the induction, $r_2$ is treated directly in §3.3 and $r_{k-1}$ with $k=3$
  uses $(H_1)$ and $(H_2)$, both available. ✓
- $L^2$–$L^\infty$ split: the sup of the $l-1$ factors times the $L^2(\tau,\infty)$ norm of the maximal one. The powers of $u$ add to $-j+\frac12$. ✓
- Lemma W gives the factor $\Lambda^{l-1}$ exactly, with $\Lambda=m_2=M_2/2$. ✓
- $b_{a_{i_*}}\prod_{i\ne i_*}p_{a_i}\le b_jj^2(\sqrt2\varepsilon K/\sqrt{Q_M})^{l-1}a_{i_*}^{-2}\prod a_i^{-3/2}$: the exponent of $Q_M$ is
  $(a_{i_*}-1)+\sum_{i\ne i_*}(a_i-\frac12)=j-1-\frac{l-1}2$. ✓
- Lemma `lem:S` bounds the sum over compositions by $l^3\zeta^{l-1}$. Collecting terms gives $\rho^{-1}C_{\mathcal G}b_ju^{-j+\frac12}\sum_{l\ge2}l^3\theta_M^{l-1}$ with
  $\theta_M=\sqrt2\zeta\varepsilon K\Lambda/(\rho\sqrt{Q_M})$. ✓
- $\sum_{l\ge2}l^3\theta^{l-1}=\theta(8+\tfrac{27}{16}+\tfrac{64}{256}+\dots)=9.9717\,\theta$ at $\theta=\frac1{16}$, and the bracket is increasing in $\theta$. ✓

### 3.4 Lemma Q$_M$ — VALID

- (Q2) $\theta_M\le\frac1{16}\iff Q_M\ge512\zeta^2K^2\Lambda^2\varepsilon^2/\rho^2$. ✓ (Q3) $\eta_M\le\frac18\iff Q_M\ge12800\zeta^2K^2\Lambda^2\varepsilon^2C_{\mathcal G}^2/\rho^4$. ✓ Both
  follow from (3.1), since $(1+C_{\mathcal G}/\rho)^2\ge\max\{1,(C_{\mathcal G}/\rho)^2\}$.
- (Q4): $12800\zeta^2\Lambda^2\ge12800\zeta^2\Lambda=87353.7\,\Lambda>455.1\,\Lambda\ge256(1-\gamma)^{-2}\Lambda$, using $\Lambda\ge1$, $\zeta=2.612375$ and
  $\gamma\le\frac14$. ✓

### 3.5 Step $k=2$ — VALID

- Dividing (`eq:energyk`) by $M_2^2=4\Lambda^2$ with $t-t''=s/2$ gives $(1-\gamma)^2\iota_2^2\le r_2(t'')^2+(1+\gamma)^2\Lambda^{-2}s^{-2}\iota_1(t'')^2$.
  Dropping $\Lambda^{-2}\le1$ is legitimate. ✓
- $r_2(\tau)\le C_{\mathcal G}\rho^{-2}\sup_{\sigma\ge\tau}\|z_1\|\,\iota_1(\tau)$ and $\|z_1\|^2\le4\Lambda\iota_1\iota_2\le4\Lambda b_1\Sigma(\sigma-t_0)^{-2}$. Hence
  $r_2(\tau)\le2C_{\mathcal G}\rho^{-2}\Lambda^{1/2}b_1^{3/2}\Sigma^{1/2}u^{-3/2}$, and at $u=s/2$ its square is $32C_{\mathcal G}^2\rho^{-4}\Lambda b_1^3\Sigma s^{-3}$. ✓
- The quadratic inequality $(1-\gamma)^2\Sigma^2\le\alpha\Sigma+\beta$ gives $\Sigma\le\alpha/(1-\gamma)^2+\sqrt\beta/(1-\gamma)$. ✓ The first term is
  $\le\varepsilon KQ_M/8$ by (Q4), which carries exactly the extra $\Lambda$. The second is $\sqrt2\varepsilon K^2\le\varepsilon KQ_M/8$ since $8\sqrt2K\le18.86<40$.
  So $\Sigma\le\varepsilon KQ_M/4=b_2$. ✓ $\Sigma<\infty$ holds for the paper's reason. ✓

### 3.6 Step $k\ge3$ — VALID

- $k^2M_{k-1}^2/M_k^2=\lambda_{k-1}^{-2}\le1$, from $M_k=k\lambda_{k-1}M_{k-1}$. So (`eq:k3a`) holds with the same constants as in the paper. ✓
- Lemma R$_M$ applies to $r_k$ ($j=k$) and $r_{k-1}$ ($j=k-1\ge2$) under $(H_a)$, $a\le k-1$. ✓
- Compared with the paper's §3.4 (main.tex l. 380–392), the computation is literally the same with $(\eta,Q)\to(\eta_M,Q_M)$. It uses
  $(k/(k-1))^{2k-1}\le8\le2e^2$, $(k/(k-1))^{2k-3}<e^2$ and $b_{k-1}/b_k\le4/Q_M$. The bracket $e^2[2\eta^2+32((1+\gamma)^2+\eta^2)/Q^2]$ is increasing in
  $\eta$ and $\gamma$ and decreasing in $Q$. At $\eta=\frac18$, $\gamma=\frac14$, $Q=40$ it equals $7.389056\times0.0628125=0.46412<0.5625\le(1-\gamma)^2$. ✓
  (The constructor writes $0.4642$ in the display and $0.46413$ in the text; both are upper bounds for $0.464123$.)

### 3.7 Conclusion, (3.2), (3.3), remarks (a)–(d) — VALID

- $(H_k)$ for every $t_0\in(0,t)$, with constants independent of $t_0$, gives (3.2) as $t_0\downarrow0$. Lemma `lem:interp` with (3.2) at orders $k$ and
  $k+1$ gives $\|x^{(k)}\|^2\le2b_kb_{k+1}M_kM_{k+1}t^{-2k}$, and $\sqrt{2b_kb_{k+1}}=\sqrt2\varepsilon KQ_M^{k-1/2}/(k(k+1))$. This is (3.3). ✓ The second form of
  (3.3) uses $M_{k+1}=(k+1)\lambda_kM_k$. ✓
- (a) With $M_l=l!$: $\Lambda=1$, so $Q_M$ is the paper's (`eq:Q`) (main.tex l. 95) verbatim, and (3.2) is the second bound of (`eq:bounds`).
  (3.3) gives $\sqrt2\varepsilon K\,k!\,Q^{k-1/2}/(k\sqrt{k+1})\le\sqrt2\varepsilon Kk!Q^{k-1/2}k^{-3/2}$, the first bound. ✓
- (b) Normalization: ✓ (Lemma 2.1.2). (c) $Q_M$ depends on $M$ only through $\Lambda$. ✓
- **No quasi-analyticity is used anywhere in §3.** The only properties of $M$ used are $M_0=M_1=1$ and log-convexity of $m$, through Lemma W,
  through $\lambda_k\ge1$ (dropping $\Lambda^{-2}$ and $\lambda_{k-1}^{-2}$), and through $\Lambda\ge1$ in (Q4). ✓
- **Gevrey remark (c)/(E5) is correct.** $M_l=(l!)^s$, $s>1$, has $M_0=M_1=1$, $m_l=(l!)^{s-1}$ log-convex and $\Lambda=2^{s-1}$. By (3.3),
  $\|x^{(k)}(t)\|\le\frac{\sqrt2\varepsilon K}{k(k+1)}Q_M^{k-1/2}(k!)^s(k+1)^{s/2}t^{-k}\le C(B/t_1)^k(k!)^s$ on $[t_1,\infty)$, for suitable $C$ and $B$. So Gevrey-$s$
  bounds on $\mathcal G$ give Gevrey-$s$ regularity in time, with no loss in the index $s$. This holds uniformly on $[t_1,\infty)$ and for every bounded
  self-adjoint $A$. Since $\sum(k!)^{-s/k}<\infty$ for $s>1$, there is correctly no backward-uniqueness claim.
- (d) Remark `rem:gamma` carries over: $\gamma$ enters only through $(1-\gamma)^{-2}\le\frac{16}9$, $K\le\frac53$ and the last inequality of §3.6. ✓

### 3.8 Independent saturated check of Lemma R$_M$ and the induction — consistent

`code_hostile_B/saturated_RM.py` (output `saturated_RM_out.txt`) evaluates the right side of the bound for $r_j/(\eta_Mb_j)$ in saturated
form. It sums over partitions with multinomial multiplicities, which is equivalent to all compositions, takes (3.5) and $(H_a)$ as equalities, and
uses the exact $Q_M$ of (3.1). The range is $j\le34$, for 8 sequences (analytic, Denjoy $p=1$, Gevrey $s=2$ and $s=5$, a late kink with
$\Lambda=1$, an early kink with $\Lambda=e^6$, a two-step sequence, and $d_k=k^2/4$), each with 4 parameter sets including $C_{\mathcal G}=1000$. Overall
maximum of the ratio: $0.1754\le1$. The step bracket $B_k$ (the left side of the $k\ge3$ inequality divided by $b_k^2s^{-2k+1}$) has maximum
$0.00344\le0.5625$. The paper's Lemma `lem:S` ratio has maximum $0.2623\le1$ for $j\le34$. These numbers agree in size with the constructor's
$0.171/0.092/0.077/0.038$ for $j\le17$.

## 4. Constructor §4: time class, identity theorem, backward uniqueness

### 4.1 Proposition 4.1 — VALID

For $k\ge1$, (3.3) gives $\|x^{(k)}(t)\|\le\frac{\sqrt2}{k(k+1)\sqrt{Q_M}}\varepsilon K(Q_M/t)^kN_k$, and $\frac{\sqrt2}{2\sqrt{40}}=0.112<1$. For $k=0$ the bound is
$\|x(t)\|\le\varepsilon\le\varepsilon KN_0$, pointwise for the continuous representative. ✓ The properties of $N$ are Lemma 2.1.4 (§2.2 above). ✓ In the
derivation-closed case, $N_k=M_k\sqrt{M_{k+1}/M_k}\le\sqrt AH^{k/2}M_k$. ✓ "$x\in C\{M\}$ on $[t_1,\infty)$" means uniform bounds on the half-line, not
membership in Rudin's global class. This is clear from §4.2 and is harmless.

### 4.2 Theorem 4.2 (Rudin, *Real and Complex Analysis*, 3rd ed., 19.6, 19.8, 19.11) — citation correct

- The definitions as quoted (19.6: complex $f\in C^\infty(\mathbb R)$ with $\|D^nf\|_\infty\le\beta_fB_f^nM_n$; 19.8: quasi-analytic means that $f\in C\{M_n\}$ and
  $D^nf(0)=0$ for all $n$ imply $f\equiv0$) and the theorem (hypotheses $M_0=1$, $M_n^2\le M_{n-1}M_{n+1}$; five equivalent conditions, (a) not
  quasi-analytic, (b), (c) integral conditions, (d) $\sum M_n^{-1/n}<\infty$, (e) $\sum M_{n-1}/M_n<\infty$) agree with the auditor's reading of the 3rd edition.
  Rudin's text is not freely available online, so the exact wording could not be re-read. As corroboration, several papers on
  Denjoy–Carleman classes give "[Rudin, RCA, 19.11]" as a reference for the Denjoy–Carleman theorem in this form. Examples are the arXiv versions
  of *Invariant functions in Denjoy–Carleman classes* (arXiv:0711.3163) and *The convenient setting for non-quasianalytic Denjoy–Carleman
  differentiable mappings*.
- Hypotheses at each use: $N$ (Lemma 2.1.4: $N_0=1$, log-convex) ✓; $\widetilde M$ in Prop. 5.1 ($\widetilde M_0=1$, log-convex by Lemma 2.1.1) ✓;
  $M^{(p)}$ ✓; $M$ in Remark 5.2 (assumed) ✓; $V$ in Lemma 6.4 ($V_0=1$, ratios $v_k$ nondecreasing) ✓; $M^\sharp$ ($M^\sharp_0=1$, ratios
  $\varrho_i$ nondecreasing) ✓. **Robustness:** some versions of the theorem also require $M_1\ge1$. Rescaling $M_n\to B^nM_n$ changes neither
  the class $C\{M_n\}$, nor log-convexity, nor the convergence of $\sum M_{n-1}/M_n$ or of $\sum M_n^{-1/n}$. So nothing depends on such a variant.
- Translation invariance of Rudin's global class, and hence "flat at one point $\Rightarrow$ zero", is correct. ✓

### 4.3 Lemma 4.3 (identity theorem on half-lines) — VALID; remark after it needs a wording fix (F3)

- $g(s)=f(t_1+e^s)$ is $C^\infty$ on $\mathbb R$. The formula $g^{(n)}=\sum_lS(n,l)e^{ls}f^{(l)}(t_1+e^s)$ holds, by the recursion
  $S(n+1,l)=lS(n,l)+S(n,l-1)$ checked by differentiation. ✓ This is the classical expansion of $(x\,d/dx)^n$ with $x=e^s$. The auditor checked it
  symbolically for $n\le7$ (`examples_hostile_out.txt`, item 1a).
- $l!S(n,l)$ counts surjections, so $l!S(n,l)\le l^n\le n^n\le e^nn!$. ✓ Numerically $\max l!S(n,l)/l^n=1$ and
  $\max\sum_ll!S(n,l)c^l/(ne^nn!\max\{1,c\}^n)=0.368$ for $n\le80$ (item 1b).
- Case split. If $e^s>\tau_1$, then $g$ vanishes on the open set $\{e^s>\tau_1\}$, so all its derivatives vanish there. If $e^s\le\tau_1$, then
  $e^{ls}\le\tau_1^l$, $t_1+e^s>t_1$, and the half-line bounds apply. ✓ $N_l=l!\nu_l\le l!\nu_n$ for $l\le n$ uses monotonicity of $\nu$. ✓
  $\nu_n\cdot n\,e^nn!\max\{1,c\}^n\le(2e\max\{1,c\})^nN_n$. ✓ So $g\in C\{N_n\}$ in Rudin's global sense, and $g$ is flat at $s_0=\log\tau_1+1$. ✓
- The conclusion holds for $f=\langle y,h\rangle$ for every $h$, hence for $y$, and for every $t_1\in(0,t')$. ✓
- **(F3)** The remark at line 333, "For $N_k=k!$ this gives a proof of Lemma `lem:identity` that does not use Taylor series", overstates. Lemma
  `lem:identity` (main.tex l. 426) is the identity theorem for real-analytic $y$ on an arbitrary open interval $J$ with vanishing on an arbitrary
  open subinterval. Lemma 4.3 with $N_k=k!$ covers only $J=(0,\infty)$, vanishing on a terminal half-line, and uniform bounds on every $[t_1,\infty)$,
  which real-analyticity alone does not give. *Fix:* "For $N_k=k!$ this gives, through the Denjoy–Carleman theorem, the special case of
  Lemma `lem:identity` that is used in the proof of Corollary `cor:B`."
- *Observation, not a required fix.* Lemma 4.3 also follows at once from the **local** form of the Denjoy–Carleman theorem. For a weight
  sequence $N$ ($N_0=1\le N_1$, log-convex, $N_k^{1/k}\to\infty$) with $\sum N_{k-1}/N_k=\infty$, the local Roumieu class
  $\mathcal E^{\{N\}}((0,\infty))$, defined by bounds on compact subsets, is quasi-analytic in the sense that a function flat at one point vanishes on the
  connected open set. See e.g. Rainer's survey above, Theorem 3.6 and Definition 3.7. Here $N_1=\sqrt{M_2}\ge\sqrt2$ and $N_k\ge k!$, so these hypotheses hold.
  Citing this would make the reparametrization and the hypothesis "$N_k/k!$ nondecreasing" unnecessary. The constructor's self-contained
  route through Rudin's global theorem is nevertheless correct.

### 4.4 Corollary B$_M$ — VALID WITH A WORDING FIX (F4)

- Normalization: $\hat M=M_l/M_1^l$ depends only on $M$. It preserves (G$_M$) with $\hat\rho=\rho/M_1$ for each solution, and it preserves
  quasi-analyticity. ✓ The continuous representatives agree on $(t',\infty)$. ✓ $y=x_1-x_2$ obeys
  $\|y^{(k)}\|\le2K\max_i\varepsilon_i(\max_iQ_i/t_1)^kN_k$ on $[t_1,\infty)$. ✓ Lemma 4.3 applies with the common $N$. ✓
- **(F4)** The statement says "each satisfying the hypotheses of Theorem A$_M$ with this $M$". But Theorem A$_M$ assumes $M_1=1$, and Corollary B$_M$
  does not. *Fix:* "each satisfying the hypotheses of Theorem A$_M$ with this $M$, except the normalization $M_1=1$; that is, (G$_M$) holds on a
  closed ball containing its values". The proof already normalizes by Lemma 2.1.2.

### 4.5 Corollary B$'_M$ — VALID

This is the paper's proof of `cor:Bprime` with Theorem A$_M$, Prop. 4.1 and Lemma 4.3 in place of Theorem A and `lem:identity`.
$T_*<\infty$ by exponential decay (`lem:NZcons`(c)). The shifted functions $y_i=x_i(\cdot+t_0)$ are smooth, hence weak, solutions with values in
$\overline B$. $y_1-y_2$ vanishes on $(\max\{t'-t_0,1\},\infty)$; using $\max\{\cdot,1\}$ keeps the vanishing time positive. Then let $t_0\downarrow T_*$. ✓

### 4.6 Corollary C$_M$ — VALID

Compared with the paper's proof of `cor:C` (main.tex l. 442–459). The paper uses the cut-off $\varphi=\chi(\|z\|^2/r_1^2)$ with $\|D\varphi\|\le2/r_1$, and
shrinks $r_1$ if $2r_1=r_0$. With $\|D^2\mathcal N\|\le C_{\mathcal G}M_2\rho^{-2}$, Taylor's formula gives $\|D\mathcal N(z)\|\le C_{\mathcal G}M_2\rho^{-2}\|z\|$ and
$\|\mathcal N(z)\|\le\frac12C_{\mathcal G}M_2\rho^{-2}\|z\|^2$. Hence on $\{\|z\|\le2r_1\}$:
$\|D\widetilde{\mathcal G}\|\le\ell_0+\frac2{r_1}\cdot\frac12C_{\mathcal G}M_2\rho^{-2}(2r_1)^2+C_{\mathcal G}M_2\rho^{-2}\cdot2r_1=\ell_0+(4+2)C_{\mathcal G}M_2\rho^{-2}r_1$. ✓ With $M_2=2$ this is the paper's 12. ✓
(G$_M$) for $\widetilde{\mathcal G}$ on $\{\|z\|\le\varepsilon_0\}$, $\varepsilon_0<r_1$, holds because $\widetilde{\mathcal G}=\mathcal G_0$ on the open ball of radius $r_1$. ✓
Corollary B$_M$ allows non-normalized $M$. ✓

### 4.7 Proposition P$_M$ — VALID (cosmetic note)

The first claim is the paper's proof of `prop:structure`(b) (main.tex l. 557) with Corollary B$'_M$: by continuity at $t_*$ both tails stay in
$\{\|z\|\le r\}$ from some $T<t_*$ on. ✓ The "equivalently" has two directions. One is proved: if $\limsup(\mathcal D_l/M_l)^{1/l}<\infty$, choose
$\rho$ with $1/\rho$ larger, and absorb finitely many $l$ into $C_{\mathcal G}$, using that $\mathcal D_l(r)<\infty$ by (NZhyp). The other is trivial but
unstated: (G$_M$) gives $(\mathcal D_l/M_l)^{1/l}\le C_{\mathcal G}^{1/l}/\rho$. *Cosmetic:* add that line.

## 5. Constructor §5: which classes are covered

### 5.1 (E1) — VALID. With $M_l=l!$, $\Lambda=1$, so $Q_M=Q$ and $6M_2=12$. The results reduce to the paper's.

### 5.2 (E2)–(E3) Denjoy's sequences — VALID

- Item 1 (strong log-convexity). $u_i=(\log\psi_i)'=\prod_{q=0}^iL_q^{-1}$ ✓, $F_i''=(k^2u_i)'/k$ ✓, and
  $(k^2u_i)'/(k^2u_i)=2/k-y^{-1}\sum_{r=0}^i\prod_{q=1}^rL_q^{-1}$ ✓. For $y\ge c_i$ one has $L_q\ge\exp_{i-q}(1)$, which is $\ge e$ for $q\le i-1$ and $=1$ for
  $q=i$. So the sum is at most $2$ for $i=1$, and at most $\frac e{e-1}+e^{-1}=1.950<2$ for $i\ge2$. Since $y>k$, this gives $F_i''>0$. ✓
  Numerically (auditor): the second differences of $\log m_k$ are positive for $k\le60$, $p=1,2,3$. ✓
- Item 2 (quasi-analyticity). $F_i(k)-F_i(k-1)\le F_i'(k)$ and $ku_i(k)\le1$ give $m_k/m_{k-1}\le e^p\prod\psi_i(k)$. ✓ Since $c_i\le c_p$, this gives
  $M_{k-1}/M_k\ge e^{-p}\phi(k)$. ✓ Also $\int_0^X\phi=\log_{p+1}(X+c_p)$, because $\log_{p+1}(c_p)=\log 1=0$. ✓ The integral test applies to the
  positive decreasing $\phi$. ✓ Numerically, the ratio bound holds for sampled $k\le3000$. ✓
- Items 3–4 ✓. Numerically $\Lambda=(\log(2+e)/\log(1+e))^2=1.3956292$. ✓
- Sharpness, $\beta>1$: $\log m_k-\log m_{k-1}\ge F'(k-1)\ge\beta\log\psi_1(k-1)$. ✓ So $M_{k-1}/M_k\le1/(k(\log(k-1+e))^\beta)$, which is summable. ✓
  Numerically, for $\beta=1.5$ and $2\le k<5000$, $\max_k[\log(M_{k-1}/M_k)-\log(1/(k\psi_1(k-1)^\beta))]=-0.176<0$. ✓
- Novelty note: that Denjoy's sequences give quasi-analytic classes is classical (Denjoy 1921). Their strong log-convexity is an elementary check.

### 5.3 (E4) domination — VALID

(G$_M$) implies (G$_{M'}$) with $(C_0C_{\mathcal G},\rho/B)$. ✓ The examples: $l!(\log l)^l\le M^{(1)}_l$ for $l\ge2$ ✓; $l^l\le e^ll!$ ✓; and
$\log(l+c)\le\max\{1,\log c\}\log(l+e)$. The last one is not explained in the text. A proof for $c>e$, with $a=\log c>1$: $h(a)=(l+e)^a-e^a-l$
has $h(1)=0$ and $h'(a)\ge0$, because $(l+e)^a\log(l+e)\ge e^a$. ✓

### 5.4 (E5) Gevrey — VALID (see §3.7)

### 5.5 Proposition 5.1 — VALID

$\widetilde m_k=\prod_{i\le k}G_i$ has nondecreasing ratios $G_{k+1}$, so it is log-convex. ✓ $\widetilde M_{k-1}/\widetilde M_k=1/(kG_k)$, so (ii) is
quasi-analyticity by Rudin (e). ✓ $m_k\le G_k^k$ ✓. With $2^pi\le k<2^{p+1}i$, $\log(G_k/G_i)\le(p+1)\log D\le(1+\log_2(k/i))\log D$. ✓ Then
$\sum_{i\le k}\log(k/i)=k\log k-\log k!\le k$, and $(1+1/\log2)=2.443\le3$. ✓ So $M_k\le D^{3k}\widetilde M_k$ for $k\ge1$. ✓ Numerically (auditor, three
test sequences, finite range): both inequalities hold, with margins of $0.85$ to $0.99$ in the logarithm.

### 5.6 Remark 5.2 and the Rainer–Schindl citations — VALID WITH A WORDING FIX (F2)

- Proof of Remark 5.2. Rudin (d)$\Leftrightarrow$(e) needs $M$ log-convex with $M_0=1$, which is assumed. ✓ The step
  $M_k^{-1/k}\le e/(k\,m_k^{1/k})$ uses $(k!)^{1/k}\ge k/e$. ✓ In the case "$m_k^{1/k}<1$ infinitely often", almost-increase gives $G\le C$. ✓ In the other case
  $G_k\le Cm_k^{1/k}$ for $k\ge k_0$, because $Cm_k^{1/k}\ge1$. ✓
- [RS2, Thm 1] (`thm:rM` in the arXiv source, l. 364–380), checked verbatim. Standing assumption (l. 355): a weight sequence is positive,
  $1=M_0\le M_1$, and $k\mapsto k!M_k$ is log-convex. Hypotheses: $\liminf M_k^{1/k}>0$ and $\sup(M_{k+1}/M_k)^{1/k}<\infty$. Conclusion: equivalence of
  (1) $M_k^{1/k}$ almost increasing, (2) (FdB), (3) stability of $\mathcal E^{\{M\}}$ under composition, (4) under solving ODEs, (5) under inversion,
  (6) inverse-closedness. In RS notation $M$ is the constructor's $m$. So the constructor's paraphrase (l. 450–452) is correct.
- [RS1, Thm 3.2] (`thm:comp_dc`, arXiv source l. 841–855) was also checked verbatim. RS1 numbers theorems by subsection, so Prop. 3.1 is
  `prop:com` and Thm 3.2 is `thm:comp_dc`. The theorem assumes $\mathcal E^{[M]}$ stable under derivation, with no normalization. If
  $\liminf M_k^{1/k}>0$, it gives the equivalence, in the Roumieu case, of stability under composition, holomorphic closedness, inverse-closedness and
  almost-increase of $(M^{\flat(c)}_k)^{1/k}$. Here $k!M^{\flat(c)}_k$ is the largest log-convex minorant of $k!M_k$ (RS1 §2.2, l. 550–558). For the
  constructor's $M=k!\,m_k$ log-convex this gives $m^{\flat(c)}=m$, so condition (4) is exactly "$m_k^{1/k}$ almost increasing". ✓ [RS1, Prop. 3.1]
  ((FdB) $\Rightarrow$ composition-stable), listed among the results used in constructor §8, is also stated correctly.
- **(F2)** Two hypotheses are implicit in the bold sentence at lines 452–455. (a) RS's normalization $m_1\ge1$ is not automatic. It is obtained by
  replacing $m_k$ by $B^km_k$, $B\ge\max\{1,1/m_1\}$. This rescaling changes neither the Roumieu class nor any hypothesis or conclusion of
  [RS2, Thm 1]. It multiplies $m_k^{1/k}$ by $B$, so "almost increasing", $\liminf>0$ and derivation-closedness are preserved. (b) The bold sentence
  should repeat "$M$ log-convex, $M_0=1$, $\liminf m_k^{1/k}>0$", which the RS equivalence needs. *Fix:* insert after "[cited]" on line 452:
  "(RS's standing normalization $1=m_0\le m_1$ is achieved by $m_k\to B^km_k$, which changes neither the class nor the hypotheses)". Begin the
  bold sentence with "For $M$ log-convex with $M_0=1$ and $\liminf m_k^{1/k}>0$: …". The conclusion is unaffected.
- The bold conclusion is then correct. Composition-stable means almost increasing [RS2, Thm 1, (3)$\Rightarrow$(1)]. With quasi-analyticity this
  gives (ii) (Remark 5.2), and with doubling $G$ it gives domination (Prop. 5.1). ✓ The constructor correctly says the cited equivalence is used only
  to restate a hypothesis. Rainer's survey (Remark 2.7 and the sentence after it) notes that $\mathcal E^{\{M\}}$ can be composition-stable without $M$
  being equivalent to any strongly log-convex sequence [RS1, 3.6]. This is consistent with the constructor's choice of *domination*, not
  equivalence, as the covering notion.

## 6. Constructor §6: limits of the method

### 6.1 Proposition 6.1 — VALID (cosmetic note F5)

$(m'_k)^{1/k}$ is nondecreasing and $m'_{k-1}/m'_k\le(m'_k)^{-1/k}$ (Lemma 2.1.5). ✓ Also $m_i^{1/i}\le\max\{1,C_0\}B(m'_k)^{1/k}$ for $i\le k$, and
$1\le(m'_k)^{1/k}/m'_1$. So $G_k\le C_3(m'_k)^{1/k}$. ✓ Rudin (e) for $M'$ then gives $\sum1/(kG_k)=\infty$. ✓ **(F5, cosmetic)** (E4) assumes domination for $l\ge2$,
and Prop. 6.1 assumes it for $l\ge1$. The two are equivalent after replacing $C_0$ by $\max\{C_0,M_1/(BM'_1)\}$, so Proposition 6.1 indeed shows that
$M^\sharp$ is not covered by (E4). Add this half-line.

### 6.2 Example 6.2 ($M^\sharp$) — VALID

- (a) $\varrho$ is nondecreasing ($4$, then $16$ on $(4,16]$, $256$ on $(16,256]$, …). ✓ (b) $\sum1/\varrho_i=1+\sum_n(1-1/k_n)=\infty$. ✓ Numerically
  $1.75,\ 2.6875,\ 3.6836,\ 4.6836,\ 5.6836$ at $k_2,\dots,k_6$. (c) $\varrho_i=k_n^2<i^2$ on $(k_n,k_{n+1}]$, so the class is derivation-closed. ✓ (d) $\varrho_i\ge i$,
  with equality exactly at $i=4,16,256,65536,\dots$. Checked in integers for $i<70000$. A floating-point version of this check fails at $65536$
  through cancellation, so integers are needed.
- (e) $2k_n\le k_{n+1}$, $\varrho_i=k_n^2$ on $(k_n,2k_n]$, $M^\sharp_{k_n}\ge k_n!\ge(k_n/e)^{k_n}$ and $(2k_n)!\le(2k_n)^{2k_n}$. Together these give
  $m_{2k_n}\ge(k_n/(4e))^{k_n}$. ✓ Numerically this holds for $n=1,\dots,5$, by large margins. (f) On each block,
  $\sum1/k\le1/(2k_n)+\log k_n$. The series $\sum_n(1+2^n\log2)\sqrt{4e}\,2^{-2^{n-1}}$ converges. ✓ (g) $M^\sharp_{k_{n+1}}\le k_{n+1}^{k_{n+1}}$, so
  $m_{k_{n+1}}\le e^{k_{n+1}}$. ✓ Numerically $m_{k_{n+1}}^{1/k_{n+1}}=1.66,\ 2.20,\ 2.66,\ 2.72,\ 2.718$, all $\le e$, while $m_{2k_n}^{1/(2k_n)}$ grows like
  $2.1,\ 4.2,\ 19.6,\ 344,\ 8.9\cdot10^4$. So $m_k^{1/k}$ is not almost increasing. ✓
- The consequence (not dominated, via Prop. 6.1) is correct. "§§3–5 say nothing" is accurate: the results do not apply as stated.

### 6.3 Remark 6.3 — VALID (citation and hypotheses checked)

The hypotheses of [RS2, Thm 1] for the RS weight $m=M^\sharp/k!$: $1=m_0\le m_1=4$ ✓; $k!m_k=M^\sharp_k$ log-convex ✓; $\liminf m_k^{1/k}\ge1$ ✓; and
$m_{k+1}/m_k=\varrho_{k+1}/(k+1)\le\max\{4,k+1\}$, so $\sup(m_{k+1}/m_k)^{1/k}<\infty$ ✓. Condition (1) fails by (g). Hence (3)–(6) fail. ✓ The tags are
appropriate: "[heuristic]" for the consequence for Prop. 4.1, and the caveat that RS2's ODE statement concerns finite-dimensional
non-autonomous ODEs.

### 6.4 Lemma 6.4 — VALID

- $\mu_j\ge m_j(\mu_1/\kappa)^j\ge\beta^j$ and $\mu_a\ge\beta^am_a$, from (A) and $m\ge1$. ✓ Iterating (B) gives $\mu_k\ge\kappa^{-q}\mu_a^q\beta^r\ge(\beta/\kappa)^km_a^q$, using
  $\kappa\ge1$ and $q\le k$. In the case $r=0$, $\kappa^{-(q-1)}\ge\kappa^{-q}$. ✓ Then $q/k\ge1/(2a)$ and $m_a\ge1$ give
  $\mu_k^{1/k}\ge(\beta/\kappa)m_a^{1/(2a)}$. With $a=2k_n$ and (e) this gives the bound $(\beta/\kappa)(k_n/(4e))^{1/4}$. ✓
- $h$ is nondecreasing, $\mu_k^{1/k}\ge h_k$ for $k\ge1$, and $\sum1/(kh_k)<\infty$. ✓ $v_i=ih_{\lfloor i/2\rfloor}$ is nondecreasing, so $V$ is log-convex with
  $V_0=1$. ✓ Each $j\ge1$ equals $\lfloor k/2\rfloor$ for $k=2j,2j+1$, so $\sum V_{k-1}/V_k\le1/h_0+\sum_j1/(jh_j)<\infty$. ✓
  $V_k\le k!h_{\lfloor k/2\rfloor}^k\le k!h_k^k\le k!\mu_k$. ✓
- Rudin (e)$\Rightarrow$(a) gives a nonzero $f_0\in C\{V\}$ that is flat at $0$. Cutting $f_0$ at $0$ gives a $C^\infty$ function with the same derivative
  bounds that vanishes on a half-line. Rescaling the variable gives $\|f^{(n)}\|\le V_n\le n!\mu_n$. ✓
- Illustration (auditor, $\kappa=1$, the minimal super-multiplicative $\mu\ge m$): $\min_{k\ge2k_n}\mu_k^{1/k}=2.60,\ 4.21,\ 19.57$ against the lemma's lower
  bounds $0.78,\ 1.10,\ 2.20$ for $n=1,2,3$. This is consistent.
- *Interpretation and B2-16.* The constructor tags as heuristic the claim that (A) and (B) are exactly what a term-by-term Faà di Bruno scheme
  needs. That tag is right: the lemma is a rigorous statement about weights, and its relevance to "all possible proofs" is an interpretation.
  The ledger tag "[failed] … that reading is heuristic" is honest. The sentence "For strongly log-convex normalized $M$, $\mu=m$ satisfies (A) and
  (B) with $\kappa=1$" is correct ($m_jm_1^j=m_j$; $m_am_b\le m_{a+b}$).

### 6.5 Open items O1–O3 — correctly stated, not claimed

(O1) is accurate. The literal question of the first-pass paper (main.tex l. 603: log-convex quasi-analytic $M$) is **not** answered in general. It
is answered for strongly log-convex $M$ and for every $M$ dominated by such a quasi-analytic sequence. For $A=I$ the equation is the ODE
$x'=-x+\mathcal G(x)$ and backward uniqueness is trivial, as the constructor says. (O2) and (O3) are as stated.

## 7. List of fixes (all minor and fully specified; none changes a mathematical statement)

- **F1** (§2.1, line 77). Replace "('Strongly' is our name." by "(This is the standard name in the convention where $M$ contains the factorial,
  e.g. A. Rainer, *Ultradifferentiable extension theorems: a survey*, Expo. Math. 40 (2022), 679–757, Def. 2.2." Add this reference to §8.
- **F2** (§5, lines 450–455). After "[cited]" insert: "(RS's standing normalization $1=m_0\le m_1$ is achieved by $m_k\to B^km_k$, which changes
  neither the Roumieu class nor the hypotheses)". Begin the bold sentence with "For $M$ log-convex with $M_0=1$ and $\liminf m_k^{1/k}>0$: …".
- **F3** (§4.2, line 333). Replace "For $N_k=k!$ this gives a proof of Lemma `lem:identity` that does not use Taylor series." by "For $N_k=k!$
  this gives, through the Denjoy–Carleman theorem, the special case of Lemma `lem:identity` used in the proof of Corollary `cor:B`."
  Optional: note that Lemma 4.3 also follows directly from the local Denjoy–Carleman theorem (Rainer's survey, Thm 3.6).
- **F4** (§4.3, statement of Corollary B$_M$, line 338). "each satisfying the hypotheses of Theorem A$_M$ with this $M$" →
  "each satisfying the hypotheses of Theorem A$_M$ with this $M$, except the normalization $M_1=1$; that is, (G$_M$) holds on a closed ball containing its values".
- **F5** (cosmetic). In Prop. 6.1 or (E4), note that domination for $l\ge2$ and for $l\ge1$ are equivalent after enlarging $C_0$. In
  Prop. P$_M$, add the trivial direction of "equivalently". In (E4), add the one-line proof of $\log(l+c)\le\max\{1,\log c\}\log(l+e)$ (§5.3 above).

## 8. Novelty

### 8.1 Searches (2026-12-08)

- **arXiv API** (newest first; total hits in brackets):
  `au:Zumbrun AND all:degenerate` [10; newest is NZ itself, 2022-03; nothing citing or extending it];
  `all:"backward uniqueness" AND (all:quasianalytic OR all:quasi-analytic)` [0];
  `all:"Denjoy-Carleman" AND all:"evolution equation"` [0];
  `abs:quasianalytic AND abs:"in time"` [6; none relevant];
  `abs:"Denjoy-Carleman" AND (abs:parabolic OR abs:evolution)` [1; holomorphic dynamics];
  `abs:Gevrey AND abs:"regularity in time"` [5; weakly hyperbolic Cauchy problems with coefficients low-regular in time, null controllability, and other unrelated topics];
  `abs:ultradifferentiable AND (abs:evolution OR abs:parabolic)` [6]. These include four papers of M. V. Markin, 2017–2019, on Gevrey ultradifferentiability of weak
  solutions of **linear** abstract equations $y'=Ay$ with scalar-type spectral $A$.
  `au:Markin AND (abs:Carleman OR …)` [2; Carleman ultradifferentiable vectors and $C_0$-semigroups of scalar-type spectral operators, linear];
  `abs:"quasi-analytic" AND abs:"backward"` [3; unrelated]; `ti:"backward uniqueness" AND ti:degenerate` [0];
  `abs:Nazarov AND abs:Zumbrun` [0]; `abs:quasianalytic AND abs:equation` [16; none on evolution equations in time or backward uniqueness];
  `abs:Denjoy-Carleman AND abs:time` [4; the newest, 2026-11, concerns Sobolev-norm growth for linear Schrödinger equations with Denjoy–Carleman
  potentials; unrelated]; `abs:quasianalytic AND abs:semigroup` [0]; `abs:Faa AND abs:Bruno AND (abs:ultradifferentiable OR abs:Denjoy)` [0];
  `abs:"strongly log-convex" AND abs:quasianalytic` [0].
- **OpenAlex.** NZ is W4293193617 (Kinet. Relat. Models 15 (2022)). `cited_by_count` is 0, and `filter=cites:W4293193617` returns 0 works.
  This is unchanged since constructor §0. A title search for the first-pass paper ("Analyticity in time and backward uniqueness …") returns 0:
  that paper exists only in this repository, so nothing can cite it yet.
- **A second citation index** was queried for citations of arXiv:2203.14862. All three attempts were rate-limited, so it gave no usable data.
- **Web searches** (4): the exact form of Rudin's Theorem 19.11; Denjoy–Carleman regularity for nonlinear parabolic systems; Gevrey regularity in
  time for nonlinear evolution equations; backward uniqueness via quasi-analyticity in time.
  Hits: A. Friedman, J. Math. Mech. 7 (1958), 43–59, on regularity for nonlinear elliptic and parabolic systems (content not re-read).
  H. Tahara, J. Math. Sci. Univ. Tokyo 18 (2011), 67–137, on Gevrey regularity in time for nonlinear PDE of the form
  $t^\gamma\partial_t^mu=G(\dots)$, given Gevrey regularity in $x$.
  Bae–Biswas (Methods Appl. Anal. 2015) and Ferrari–Titi, on spatial Gevrey regularity for dissipative equations with **analytic** nonlinearity.
  I. Kukavica, Proc. AMS 2007, on backward uniqueness for $u'+Au=f$ with $A\ge0$ symmetric, via log-convexity.
  Rodrigues–da Silva (arXiv:1809.06803), on microlocal Denjoy–Carleman regularity for $u_t=f(x,t,u,u_x)$ with $f$ holomorphic in $(u,u_x)$.
  Rainer's survey (Def. 2.2, Remark 2.7, Thm 3.6).
  None of these treats the Nazarov–Zumbrun equation $\frac d{dt}(Ax)=-x+\mathcal G(x)$ with indefinite, possibly non-injective $A$. None obtains time
  regularity of a degenerate equation of this type from a Denjoy–Carleman bound on the nonlinearity, or backward uniqueness from it.
- **Known background that bounds the novelty.** For $A=I$ the equation is the autonomous ODE $x'=-x+\mathcal G(x)$. In finite dimensions,
  $C\{M\}$-regularity of solutions for $C\{M\}$ right-hand sides is classical. It is part of [RS2, Thm 1(4)], under derivation-closedness and
  almost-increase, which is checked verbatim above. For infinite-dimensional $\mathbb H$ the auditor did not look for a reference; the same majorant
  argument is expected to work. The principle "the time class of the solution is the class of the nonlinearity" is therefore known in the
  non-degenerate finite-dimensional case. What is new is that it survives the degeneracy of $A$, with constants independent of $A$.

### 8.2 Novelty verdicts

| Result | Novelty verdict |
|---|---|
| Lemma 2.1 | KNOWN (elementary facts on weight sequences; cf. Rainer's survey, Lemma 2.3) |
| Lemma W | NEW AS FAR AS WE CAN TELL in this weighted form. It is an elementary refinement of the known inequality $m_l\prod m_{a_i}\le m_j$ [RS1, Lemma 2.2(1)] |
| Theorem A$_M$ (incl. Lemmas R$_M$, Q$_M$, $Q_M$, (3.2), (3.3)) | NEW AS FAR AS WE CAN TELL for this equation. The qualitative case $A=I$ in finite dimensions is a classical ODE fact ([RS2, Thm 1(4)], derivation-closed case). The proof is a direct adaptation of the first-pass Theorem A, with Lemma W as the one new input |
| Gevrey remark (Rem. 3(c), E5) | NEW AS FAR AS WE CAN TELL for this equation. It is a routine special case; Gevrey-in-time results exist for other classes of nonlinear PDE (e.g. Tahara 2011) |
| Prop. 4.1 | NEW AS FAR AS WE CAN TELL (immediate from Theorem A$_M$) |
| Lemma 4.3 | KNOWN in substance: the local Denjoy–Carleman identity theorem. The $e^s$-reparametrization proof from Rudin's global theorem is a correct alternative |
| Cor. B$_M$, B$'_M$ | NEW AS FAR AS WE CAN TELL. They answer the first-pass paper's own open problem (main.tex l. 603) for strongly log-convex and dominated $M$; NZ has no citing works |
| Cor. C$_M$, Prop. P$_M$ | NEW AS FAR AS WE CAN TELL (routine consequences) |
| (E2)–(E3) | Quasi-analyticity of Denjoy's sequences is KNOWN (Denjoy 1921); strong log-convexity is a routine check; sharpness for $\beta>1$ is KNOWN (Bertrand series) |
| Prop. 5.1, Prop. 6.1 | NEW AS FAR AS WE CAN TELL; elementary regularization arguments of standard type |
| Remark 5.2 | Restatement through KNOWN theorems [RS1, Thm 3.2], [RS2, Thm 1] |
| Example 6.2 | NEW AS FAR AS WE CAN TELL as a specific sequence (elementary; of a known type) |
| Remark 6.3 | Application of a KNOWN theorem [RS2, Thm 1] |
| Lemma 6.4 | NEW AS FAR AS WE CAN TELL (a limitation of the method; its interpretation is heuristic and correctly tagged) |

## 9. Verdict per result

| Constructor item (ledger ID) | Verdict |
|---|---|
| §2.1 terminology and RS correspondence | VALID WITH FIX F1 (attribution only) |
| Lemma 2.1 (B2-1) | VALID |
| Lemma W (B2-2) | VALID (proof re-derived; exact-integer, adversarial and control numerics) |
| Theorem A$_M$ (B2-3), Lemmas R$_M$, Q$_M$, steps $k=2$, $k\ge3$ (B2-3a) | VALID (every inequality and constant re-checked; reused lemmas use no analyticity; no quasi-analyticity used) |
| Gevrey remark (B2-3b) | VALID |
| Prop. 4.1 (B2-4) | VALID |
| Theorem 4.2 citation (Rudin 19.6, 19.8, 19.11) | Correct; hypotheses checked at every use; robust under rescaling |
| Lemma 4.3 (B2-5) | VALID; the remark after it needs F3 |
| Cor. B$_M$ (B2-6) | VALID WITH FIX F4 (statement wording) |
| Cor. B$'_M$, Cor. C$_M$ (B2-7) | VALID |
| Prop. P$_M$ (B2-8) | VALID (cosmetic F5) |
| (E1)–(E5), sharpness (B2-9), (E4) and Prop. 5.1 (B2-10) | VALID |
| Remark 5.2 and the RS statement (B2-11) | VALID WITH FIX F2 (implicit normalization and hypotheses) |
| Prop. 6.1 (B2-12) | VALID (cosmetic F5) |
| Example 6.2 (B2-13) | VALID |
| Remark 6.3 (B2-14) | VALID; [RS2, Thm 1] hypotheses checked verbatim |
| Lemma 6.4 (B2-15) | VALID |
| B2-16 ([failed], heuristic reading) and B2-17 (open) | Correctly tagged; nothing claimed |
| The answer to "is $C\{N\}$ quasi-analytic whenever $C\{M\}$ is?" | Yes, for $M$ log-convex with $M_0=M_1=1$ (§2.2 above); strong log-convexity is needed only for $N_k/k!$ nondecreasing |

## 10. Overall verdict and recommendation

**Overall verdict: VALID WITH FIXES.** No mathematical gap was found. The fixes F1–F4 are wording and attribution, and F5 is cosmetic. Every
inequality, quantifier and constant in §§2–6 was re-derived by hand. The `code_B/` outputs were reproduced byte for byte. Independent scripts
(`code_hostile_B/`: exact-integer and adversarial tests of Lemma W, a saturated check of Lemma R$_M$ and the induction up to $j=34$, and the
Stirling bound, Denjoy sequences, Proposition 5.1 and Example 6.2) found nothing. The cited theorems (Rudin 19.11, [RS1, Lemma 2.2(1), Thm 3.2],
[RS2, Thm 1]) are used within their hypotheses.

**Recommendation.**
1. Apply F1–F5 in a new version of `constructor_B.md` (constructor's task, not done here).
2. Per `ROLES.md`, a blind reconstruction is still required. It should concentrate on Lemma W and Lemma R$_M$, which are the only genuinely new
   estimates, and on the passage from (3.3) to an identity theorem (Lemma 4.3, or the local Denjoy–Carleman theorem).
3. If both pass, the material is suitable as an extension of the first-pass paper: a new theorem answering its open problem "Quasi-analytic
   classes" under the classical hypothesis $M_l/l!$ log-convex, and under domination by such a sequence. For the write-up: cite Rainer's survey for
   the term; prove Lemma 4.3 by the local Denjoy–Carleman theorem, or keep the $e^s$ argument as a self-contained alternative; mention the
   ODE case $A=I$ as known background; keep $M^\sharp$ and Lemma 6.4 as a remark, with the heuristic interpretation labelled.
4. Significance: a natural, moderate extension. The open problem as literally posed (every log-convex quasi-analytic $M$) remains open (O1), as
   does the general $C^\infty$ question N181. The constructor says both clearly and does not overclaim.

Time used: within the two-hour box. CPU: one core at `nice -n 10`, as required.
