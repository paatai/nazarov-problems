# Hostile audit C: blind reconstruction B (leja-complex, N162)

**STATUS.** Written 2026-12-20, 22:52 PT (Pacific). Audited file: `targets/leja-complex/blind_reconstruction_B.md`, md5 `2e730dd57fa6c9e58fbfcd45704f25d8`, 387 lines. My code: `targets/leja-complex/code_hostile_C/`. Line numbers below refer to the audited file.

**Bottom line.** The unconditional refutation survives.
- Every lemma used for R1 and R2 is correct as stated, and every proof is complete apart from one-line gaps in presentation.
- My own exact dynamic program confirms the exact value $I_1(Y_{L,3}(\beta^{(2^p)}))=(2/3)^{L-1}2^{pL}$ for $p,L\le7$ and along $Y_p$ for $p\le10$ ($q\le10240$). Brute force and 40-digit arithmetic agree.
- R1 and R2 are VALID without (H). R3 is VALID WITH FIXES, with the fix the target itself proposes in §5.3. That fix coincides with mandatory fix F1 of `audit_hostile_B.md`.
- Three short corrections are required:
  - a false remark after Theorem 3.1;
  - the justification of the canonical pair;
  - the arXiv version behind the equation number cited from [Ch15].

  None of them affects a verdict.

## 0. Verdict table

| Item | Verdict | Note |
|---|---|---|
| Lemma 2.1 (Leja identity) | VALID | The self-contained proof is correct. [Ch15, Theorem 2.2] is exact. "[Ch15, (2.4)]" is right for arXiv v1 only (F3). |
| Lemma 2.2 | VALID | The telescoping is correct, and $M_a=\lvert\omega_a(v_a)\rvert$ is used exactly where it is true (Lemma 2.1, including $a=0$). |
| Remark 2.3(a)–(c) | VALID | |
| Lemma 2.4(a), (b) | VALID | Separation over all pairs, including $y_q$. |
| Lemma 2.4(c), Step 1 (truncations, factor 2) | VALID | Uses $\lvert w_t\rvert=1$ essentially; Setting S assumes it. |
| Lemma 2.4(c), Step 2 (boundary factors) | VALID | |
| Lemma 2.4(c), Step 3 (internal/external split, induced $\mathbf n'$) | VALID | The case of a block with no switching point is covered by line 161, but $\mathbf n'$ is undefined there; say so (F4). |
| Lemma 2.4(c), Step 4, and Lemma 2.4(d) | VALID | |
| Corollary 2.5(i) (admissible pair) | VALID | |
| Corollary 2.5(ii) (exact equality, $\tau<1$) | VALID | |
| Canonical pair (lines 188–192) | VALID formula, incomplete justification | F2. Not load-bearing for R2. |
| Theorem 3.1 against `def:ckl` | VALID | Matches `def:ckl` verbatim. One remark (line 207) is false as stated (F1). |
| Theorem 4.1 | VALID | $c=\log2/(2(\log6)^2)\approx0.10795$ |
| Lemma 4.2, Theorem 4.3 (spot check) | VALID | Conditional on (H), as stated. |
| §5.1–§5.2 (regularity, uniform perfectness, $E_3$, finite unions of circles) | VALID | |
| §5.3 (fix of R3) | VALID | Agrees with `audit_hostile_B.md` (C-B6(3), fix F1). |
| §5.4 (scope remarks) | VALID | |
| §6 (where (H) is used) | VALID | |
| §7 (numerics) | REPRODUCED | Every value I recomputed agrees. Caveat on [D] (F7). |
| §8 (literature) | ACCURATE | Fixes F3, F5. |
| **R1** | **VALID, unconditional** | Theorem 3.1. |
| **R2** | **VALID, unconditional** | Theorem 4.1. |
| **R3** | **VALID WITH FIXES** | The §5.3 fix: "strictly stronger" holds for $\tau=1$ and polynomial growth of each sequence started in $\mathbb D$, not for $\tau<1$ or exponents uniform in the starting point. |

**Novelty:** new as far as we can tell (§9).

## 1. Lemma 2.1 and its citation

**Proof.**
- The factorisation $\omega_k(z)=(z^{2^p}-1)\prod_{j<r}(z-\varepsilon_pv_j)=\varepsilon_p^r(z^{2^p}-1)\,\omega_r(\varepsilon_p^{-1}z)$ follows from (V1) and (V2).
- On $\mathbb T$ it gives $M_k\le2M_r$.
- At $v_k=\varepsilon_pv_r$ we have $v_r^{2^p}=1$, because $r<2^p$ and (V1) holds, so $v_k^{2^p}=-1$.
- Strong induction gives $\lvert\omega_r(v_r)\rvert=M_r$. Hence $2M_r=\lvert\omega_k(v_k)\rvert\le M_k\le2M_r$.

Correct, including $k=2^p$, where $r=0$ and $\omega_0\equiv1$.

**Citation.** I downloaded the source and PDF of arXiv:1503.01731v1 to `/tmp/hostileC/`.
- In v1, (2.4) is $e_k=\exp(i\pi\sum_ja_j2^{-j})$ for $k=\sum_ja_j2^j$. This is $v_k$, since $2\pi\phi_2(k)=\pi\sum_ib_i2^{-i}$.
- Theorem 2.2, second bullet, reads: "For any $k\ge1$, $\lvert w_{E_k}(e_k)\rvert=\sup_{z\in\partial\mathcal U}\lvert w_{E_k}(z)\rvert=2^{\sigma_1(k)}$". It holds for every Leja sequence on $\mathcal U$ initiated on $\partial\mathcal U$. So the identity is cited exactly.
- Chkifa does not prove Theorem 2.2 there: "The proofs of these properties can be found in [CaP1, Ch1, Ch2]", that is, Calvi–Phung and Chkifa 2013. This is immaterial, because the target proves the lemma itself.

**Version problem (F3).** arXiv v2 (2015-05-16, titled "…and on $\Re$-Leja sequences", as in the published chapter and in main.tex) renumbers the equations.
- In v2 the bit-reversal formula is **(2.3)**.
- In v2, (2.4) is the unrelated identity $\lambda_{F_k,2}(z)=\lambda_{E_k,2}(z/\rho)\Rightarrow\mathbb L_{F_k,2}=\mathbb L_{E_k,2}$.
- The target names v1 only in the "Search" paragraph of §8. Its reference entry reads "arXiv:1503.01731", which resolves to v2.

**Publication data.** Curves and Surfaces, Lecture Notes in Comput. Sci. 9213 (2015), 109–128, DOI 10.1007/978-3-319-22804-4_9. Confirmed, and it agrees with main.tex [Ch15].

**Numerics** (`leja_binary_check.py`):
- $\lvert\log\lvert\omega_k(v_k)\rvert-s(k)\log2\rvert\le5.3\cdot10^{-13}$ for all $k\le2048$.
- I computed $\max_{\mathbb T}\lvert\omega_k\rvert$ on a grid of $2^{15}$ points, refined by golden-section search around the 12 best grid points. It equals $2^{s(k)}$ within $3.2\cdot10^{-13}$ (in log) for $k\le129$ and for $k\in\{255,256,257,383,511,512,700,1023\}$. It never exceeds $2^{s(k)}$ beyond rounding.
- (V1) holds for $p\le10$ and (V2) for $p\le9$.

## 2. Lemma 2.2, the telescoping, and Remark 2.3

**Attacks.**
1. Block $l=0$. The factor of $j=0$ is $\lvert y_{n_1}-0\rvert=\lvert v_{n_1-1}\rvert=1$. The factors $1\le j<n_1$ are $\lvert v_{a_1}-v_{j-1}\rvert$ with $j-1$ running over $[0,a_1)$, which gives $\lvert\omega_{a_1}(v_{a_1})\rvert$. Correct.
2. Blocks $l\ge1$. The index $j-1$ runs over $[a_l,a_{l+1})$, which gives $\Pi(a_l,a_{l+1})$. Correct.
3. The ratio. $\Pi(a,b)=\lvert\omega_b(v_b)\rvert/\lvert\omega_a(v_b)\rvert$ holds exactly, since $\omega_b=\omega_a\prod_{a\le i<b}(z-v_i)$ and $\omega_a(v_b)\ne0$. The bound $\lvert\omega_a(v_b)\rvert\le M_a$ holds because $v_b\in\mathbb T$, and $M_a=\lvert\omega_a(v_a)\rvert$ is Lemma 2.1; for $a=0$, $\omega_0\equiv1=M_0$.
4. The product telescopes to $\lvert\omega_{a_m}(v_{a_m})\rvert=\lvert\omega_{q-1}(v_{q-1})\rvert=2^{s(q-1)}$. $\mathbf n=(0,q)$ attains it.
5. The only input is the Leja property of $(v_a)$ on $\mathbb T$ at each switching index, so the lemma is the argument of `lem:R1` run backwards. Remark 2.3(a) shows the resulting value is the `lem:R1` lower bound $\lvert L_{0,q}(v_{q-1})\rvert=M_{q-1}$, with $k=0$, nodes $(0,v_0,\dots,v_{q-2})$ and $x=v_{q-1}$. It is consistent.

**Remark 2.3.**
- (a) $(0,v_0,v_1,\dots)$ is a Leja sequence of $\overline{\mathbb D}$, because $\max_{\overline{\mathbb D}}\lvert z\omega_k\rvert=\max_{\mathbb T}\lvert\omega_k\rvert$.
- (b) `prop:unbounded` concludes $\sup_qI_1=\infty$ with $D=\Delta=1$ under (H). Lemma 2.2 gives the same conclusion unconditionally.
- (c) is right: $D^*/\Delta^*\asymp q$.

**Numerics** (`leja_binary_check.py`):
- The dynamic program agrees with $2^{s(q-1)}$ to $2.3\cdot10^{-13}$ for all $q\le399$ and for $q\in\{511,512,513,767,1023,1024,1025,1500,2047,2048\}$. $\mathbf n=(0,q)$ attains the value.
- Brute force over all switching sequences, $q\le14$: $4.4\cdot10^{-16}$.
- 40-digit dynamic program at $q\in\{4,7,8,12,16\}$: $\le10^{-40}$.
- The telescoping inequality, over all $0\le a<b\le128$: minimal log-slack $-2.6\cdot10^{-14}$, which is rounding at equality.

## 3. Lemma 2.4 (stacking)

**(a), (b).** Correct.
- Across blocks, the proof's chain $r_{k'}-r_k\ge(1-\lambda^{-1})r_{k'}\ge(1-\lambda^{-1})r_1$ is valid but lossy; see §4 for why that matters for the canonical pair.
- Numerically (`stack_check.py` (b)), for 300 random Setting S blocks, $\lambda\in\{3,4,10\}$ and $L\le5$, with the exact $\Delta_Y=\lambda^{1-L}\min\{\sigma(w),1-\lambda^{-1}\}$: the minimum of (smallest distance over all pairs, including $y_q$)$/\Delta_Y$ is $1.000000$, attained.

**Step 1 (truncations).** Correct.
- Appending $M+1$ to a switching sequence for $w^{(M-1)}$ leaves the reference points of $t<M$ unchanged and gives $t=M$ the reference $w_{M+1}$.
- The new denominator factor is $\lvert w_{M+1}\rvert=1$, so $R$ gains exactly the factor $\lvert w_{M+1}-w_M\rvert\le2$.
- The hypothesis $\lvert w_t\rvert=1$ is essential. For control blocks with $\lvert w_t\rvert\in[\frac12,1]$ the inequality fails by $0.29$ in log, because the ratio can reach 4. Setting S assumes $w_t\in\mathbb T$, so there is no gap.
- Setting S numerics: 600 random blocks with $N\le12$; maximal log-excess $-3.8\cdot10^{-9}$, so the inequality holds and is nearly attained.

**Step 2 (classifying the factors).** Correct.
- $\{0,\dots,q-1\}$ is exactly $\{t_0,\dots,t_{L-1}\}\sqcup\bigsqcup_k\{s_k,\dots,t_k-1\}$.
- $j=0$: $\rho_0=\lvert y_{\mathrm{nx}(0)}\rvert/\lvert y_1\rvert=r_{\beta(\mathrm{nx}(0))}/r_1\ge1$.
- $j=t_k$ with $1\le k\le L-1$: $\mathrm{nx}(j)\ge s_{k+1}$ gives $\lvert X_j\rvert\ge r_{k+1}$. So $\lvert X_j-y_j\rvert\ge r_{k+1}-r_k$, while the denominator is $\lvert y_{s_{k+1}}\rvert=r_{k+1}$.
- Inside a block: an internal index gives exactly $\lvert w_a-w_t\rvert$, and an external one gives $\lvert X_j\rvert\ge\lambda r_k$, hence $\rho_j\ge\lambda-1$.
- For $k=L$ every index is internal, since $q=t_L\in B_L$ is a switching point. This agrees with the count $N-1-M_L=0$.

**Step 3 (one block).** I attacked the three points the brief names.
1. *Internal/external split.*
   - For $s_k\le j<\mu_k$: $\mu_k$ is then a switching point larger than $j$, so $s_k\le j+1\le\mathrm{nx}(j)\le\mu_k\le t_k$, and $j$ is internal.
   - For $\mu_k\le j\le t_k-1$: $\mathrm{nx}(j)>j\ge\mu_k$. Either $\mu_k$ is the largest switching point of $B_k$, or $B_k$ has none. In both cases $\mathrm{nx}(j)\notin B_k$, so $j$ is external.
   - There are $t_k-\mu_k=N-1-M_k$ external indices.
2. *Induced switching sequence.*
   - $\nu'_i=\nu_i-s_k+1\in[1,N]$ is strictly increasing, and $\nu'_p=M_k+1$ is the last index of $w^{(M_k)}=(w_0,\dots,w_{M_k+1})$, so $\mathbf n'$ is a switching sequence for $w^{(M_k)}$.
   - For an internal $j=s_k+t-1$ with $1\le t\le M_k$: $\nu_i>j\iff\nu'_i>t$, so $\rho_j=\lvert w_{\nu'_i}-w_t\rvert$ is exactly the factor of $t$ in $R_{\mathbf n'}(w^{(M_k)})$.
   - The factor of $t=0$ is $\lvert w_{\nu'_1}\rvert=1$, and the denominator is $1$.
   - Hence $\prod_{\rm internal}\rho_j=R_{\mathbf n'}(w^{(M_k)})\ge I_1(w^{(M_k)})$. Correct.
3. *A block with no switching point.*
   - Here $\mu_k:=s_k$ is not a switching point. The $\nu_i$ do not exist, so $\mathbf n'$ is undefined.
   - All $N-1$ indices are external, $M_k=0$, the internal product is empty, and $I_1(w^{(0)})=I_1(w_0,w_1)=1$. The displayed inequality reads $1\ge1$.
   - Line 161 ("This holds also when $M_k=0$, where both sides equal $1$") covers the case, but the paragraph before it defines $\mathbf n'$ as if a switching point existed. This is presentation only (F4).
4. *Chain.* $I_1(w^{(M_k)})(\lambda-1)^{N-1-M_k}\ge I_1(w)\big(\frac{\lambda-1}2\big)^{N-1-M_k}\ge I_1(w)$ for $\lambda\ge3$, by Step 1. Correct.

**Structural test of Steps 2–3** (`stack_check.py` (e)).
- Sample: 4000 random switching sequences on random Setting S stacks, with $\lambda\in\{3,4.5\}$, $L\le5$ and $N\le8$. Each block was skipped entirely with probability 1/3, which gave 3751 blocks without switching points.
- Each of the following matches its claim to rounding, and each inequality is attained:
  - the factorisation (1.1), to $9\cdot10^{-14}$;
  - $\min\rho_0=1$;
  - $\min\rho_{t_k}/(1-\lambda^{-1})=1$;
  - internal product $=R_{\mathbf n'}(w^{(M_k)})$, to $10^{-12}$;
  - $\min(\text{external factor})/(\lambda-1)=1$;
  - the external count is always $N-1-M_k$;
  - block $\ge I_1(w^{(M_k)})(\lambda-1)^{N-1-M_k}$;
  - block $\ge I_1(w)$.
- Control run with $\lvert w_t\rvert\in[\frac12,1]$ (outside Setting S): $\rho_0\ge1$, the boundary bound, the external bound and the internal identity all fail. The hypothesis $w_t\in\mathbb T$ is genuinely used, and it is stated.

**Step 4 and (c) end to end.** Correct. For 300 random Setting S blocks, $\lambda\in\{3,4,10\}$ and $L\le5$, the exact dynamic program gives a lower log-slack $\ge-4.6\cdot10^{-14}$, with equality at $L=1$.

**(d).** Correct.
- $\rho_0=1$.
- The boundary factors are $\le1+\lambda^{-1}$.
- Each block reproduces $R_{\mathbf n^\circ}(w)$, whose $t=0$ factor is 1.
- Numerically the upper log-slack is $\ge0$, with equality at $L=1$.

**Probe of $\lambda<3$** (not claimed by the target).
- The lower bound (c) can fail at $\lambda=1.2$: 14 of 450 random Setting S stacks, worst log-slack $-0.39$.
- I found no violation at $\lambda\in\{1.5,2,2.5,2.9\}$ (450 stacks each).
- Binary blocks satisfy (c) with equality for every $\lambda$ tested.

So some restriction on $\lambda$ is necessary. $\lambda\ge3$ is what the proof needs and what the construction uses. No fix needed.

## 4. Corollary 2.5 and the canonical pair

**(i).** Correct.
- $\sigma(w)=2\sin(\pi2^{-p})\ge4\cdot2^{-p}$, and $2^{-p}\le\frac12<\frac23$, so $\Delta_Y\ge3^{1-L}2^{-p}$.
- $D=1\ge\Delta$, and $D/\Delta=2^p3^{L-1}$.

**(ii).** Correct, with exact equality.
- The lower bound is Lemma 2.4(c) with $I_1(w)=2^{s(2^p-1)}=2^p$.
- For the upper bound, $\mathbf n=(0,t_1,\dots,t_L)$ gives:
  - each block $\lvert\omega_{N-1}(v_{N-1})\rvert=2^p$;
  - each boundary exactly $(r_{k+1}-r_k)/r_{k+1}=2/3$, since the two points have the same direction $w_N$;
  - $\rho_0=1$.
- For $\tau<1$, Fact 1.1 applies. In fact $I_\tau\ge I_1/\tau$, since $m\ge1$.

**Numerics** (`binary_stack_check.py`):
- Exact dynamic program for $p,L\le7$: maximal error $3.9\cdot10^{-13}$ against $(L-1)\log\frac23+pL\log2$. $\mathbf n=(0,t_1,\dots,t_L)$ attains the value; 25 cases have tied optimal sequences.
- $Y_p$ for $p=8,9,10$ ($q=2048,4608,10240$): errors $\le1.8\cdot10^{-11}$. The values are $41.5231637991$, $52.9012007605$ and $65.6655320830$.
- Brute force over all switching sequences, 15 cases with $q\le16$: $4.9\cdot10^{-15}$.
- 40-digit dynamic program, 5 cases with $q\le16$: $\le2.3\cdot10^{-40}$.
- $I_\tau\ge I_1/\tau$ for $\tau\in\{0.9,0.5,0.1\}$, $p,L\le5$: holds, with equality where the optimum has $m=1$.

**Canonical pair (F2).** The formula $D^*=1$, $\Delta^*=3^{1-L}\min\{1,2\sin(\pi2^{-p})\}$ is correct; my direct computation agrees to $7.4\cdot10^{-15}$ for $p,L\le7$. The justification at lines 188–192 does not establish it.
- It lists "$r_1w_1$ with $r_2w_1$" as a minimising pair "found in the proof of Lemma 2.4(b)".
- That proof bounds cross-block distances only by $(1-\lambda^{-1})r_1=\frac23r_1$. This is smaller than $r_1\min\{1,\sigma(w)\}$ whenever $p\le3$ (for $p=3$, $\sigma=0.765>\frac23$).
- So the bounds of (b) alone do not determine $\Delta^*$. The missing sentence: across blocks $k<k'$, $\lvert y_i-y_j\rvert\ge r_{k'}-r_k\ge r_2-r_1=2r_1>r_1$, with equality for $r_1w_1,r_2w_1$; hence cross-block pairs never attain the minimum.

This is not load-bearing. Theorem 4.1 uses only $1\le D^*/\Delta^*\le D/\Delta$ (Fact 1.3). The formula enters only "$3^{p-1}\le D^*/\Delta^*$" and table [F].

## 5. Theorems 3.1 and 4.1 against `def:ckl`

main.tex, `def:ckl` (lines 482–487), verbatim: "$\mathrm{CKL}_{\rm sep}(\tau;A,C)$ holds on $E$ if $I_\tau(y_0,\dots,y_q)\le C(D/\Delta)^A$ for all $q\ge1$, all $D\ge\Delta>0$ and all pairwise distinct $y_0,\dots,y_q\in E$ with $\lvert y_i-y_j\rvert\ge\Delta$ for $0\le i<j\le q-1$ and $\lvert y_i-y_0\rvert\le D$ for $1\le i\le q$."

**Theorem 3.1.** Each hypothesis is checked for $Y=Y_{L,3}(\beta^{(2^p)})$ with $(D,\Delta)=(1,3^{1-L}2^{-p})$:
- $Y\subset\overline{\mathbb D}$, and its points are pairwise distinct (Lemma 2.4(a));
- $q=L2^p\ge1$;
- $D\ge\Delta$;
- separation holds for all pairs, including $y_q$ (Lemma 2.4(b) and Corollary 2.5(i)). Numerically the minimal distance is $\ge2\cdot3^{1-L}2^{-p}$;
- $\lvert y_i\rvert\le1$.

The displayed ratio is exactly $\frac{(2/3)^{L-1}}{C3^{A(L-1)}}2^{p(L-A)}$, which tends to $\infty$ for $L>A$.

Concrete check with the exact formula (`binary_stack_check.py` (5)): for $(A,C)=(3,10^6)$ and $L=4$, $\log[I_1/(C(D/\Delta)^A)]$ is $-21.5,-18.0,-11.1,2.8,30.5,86.0$ at $p=5,10,20,40,80,160$.

`prob:ckl` (main.tex line 623) asks "Does $\mathrm{CKL}_{\rm sep}(\tau;A_\tau,C_\tau)$ hold for every $\tau\in(0,1]$, with some $A_\tau,C_\tau$?". The answer is negative, and negative for each $\tau$ separately. Correct.

**Remarks after Theorem 3.1.**
- Line 206 (mutual separation of all points): correct.
- Line 207 is **false as stated** (F1): "By Fact 1.3, the violation holds for every admissible pair". For $A>0$ the pair $(1,\varepsilon\Delta^*)$ is admissible, and $C(1/(\varepsilon\Delta^*))^A\to\infty$ as $\varepsilon\to0$, so the inequality of `def:ckl` holds for that pair. Fact 1.3 itself (line 57) is stated correctly: a violation for some admissible pair is equivalent to a violation for $(D^*,\Delta^*)$. The remark is used nowhere.
- Line 208 (`prop:packing`): correct. The converse in main.tex gives $\mathrm{CKL}_{\rm sep}(\tau;3A,9^AC)$.
- The remarks on $Y_p$ and on Theorem 4.3: correct.

**Theorem 4.1.** Correct.
- $c=\log2/(2(\log6)^2)=0.107953$.
- The discriminant $\log\frac32(\log\frac32-2\log2)=0.405\cdot(-0.981)<0$, so $\log I_1\ge\frac{\log2}2p^2$ for all $p$.
- $0<\log\frac D\Delta=p\log2+(p-1)\log3<p\log6$.
- The last step uses only $1\le D^*/\Delta^*\le D/\Delta$.
- The chain holds for $p\le40$ by the exact formula.
- Table [F] is reproduced to four decimals: $5.4274/2.4646$, $15.7068/6.0239$, $31.5314/9.6059$, $52.9012/13.1894$.
- The remark in terms of $q$: since $\log q\le2p$, $c'=\log2/8$ works.
- The comparison $I_\tau\le\tau^{-1}(2/\tau)^{q-1}$ for real points [AN, §5] is correct: AN state it right after their example, and main.tex §1.4 repeats it.

## 6. The scope remarks of §5

**§5.1.**
- $G(\delta)=\log(1+2\delta)$ follows from `eq:G`, which uses $\operatorname{dist}\le2\delta$.
- Uniform perfectness in the sense of main.tex §1.2 holds with $\gamma=\frac12$, by connectedness.

**§5.2.**
- (i) holds via Fact 1.2.
- (ii) $E_3$ is compact, with diameter 2 and empty interior, and every stack $Y_{L,3}(w)$ lies in $E_3$. I checked all three cases of the uniform perfectness argument with $\gamma=\frac16$; a better constant exists, which is irrelevant. Regularity follows from `lem:UP`.
- (iii) holds: the radii $3^{k-L}$, $1\le k\le L$, are $3^{-i}$ with $0\le i\le L-1$, and the ratio $\propto2^{p(L-A)}$. The comparison with `prop:ckl-known`(ii) quotes main.tex correctly.

**§5.3.**
- (b) matches `thm:C`(iii) verbatim.
- (c) follows from `prop:ckl-P` with $\tau=1$, $\operatorname{diam}=2$ and $\delta=1/n$, using $nG(\delta)\le2$. This gives $\max(C,1)(2e^2)^An^{1+A}$. Correct.
- The two overstatements identified in §5.3 are the same as in `audit_hostile_B.md` (claim C-B6(3), fix F1): $\tau<1$, where `prob:disc` is open, and exponents uniform in the starting point. The "Corrected statement of R3" is sound.
- [Ou] ($\Lambda_n\le n$ for sequences started on $\mathbb T$) is cited as in main.tex line 135.

**§5.4(1)** (stacks are not $\tau$-Leja tails once $3^{1-L}<\tau$). The proof is correct.
- $\omega_{k+1}(z)=zP(z)$.
- `eq:tauleja` at index $k+1$ gives $r_1\lvert P(x_{k+1})\rvert\ge\tau\max_{\mathbb T}\lvert P\rvert$.
- The maximum principle at the interior point $x_{k+1}$ gives $\max_{\mathbb T}\lvert P\rvert\ge\lvert P(x_{k+1})\rvert$.
- $P(x_{k+1})\ne0$, because $\tau>0$ forces distinct points.
- A stack has $q\ge2$, so $y_1=x_{k+1}$ belongs to the sequence and is not the free point.

The remark rules out exactly the stacks with this ordering, as it says. Numerical illustration on the example of `rem:C`(2), the 4th roots of unity followed by 0 (`golden_misc_check.py` (4)): the smallest admissible radius of the next point is $0.755$, $0.550$ and $0.200$ for $\tau=0.5$, $0.3$ and $0.1$, always $\ge\tau$.

**§5.4(2).** Correct. For Leja sequences of $\overline{\mathbb D}$, the points $x_k$ with $k\ge1$ lie on $\mathbb T$ by `thm:C`(i) or by the maximum principle, and $\Lambda_n$ is attained on $\mathbb T$. The conclusion about `prob:disc` is phrased correctly.

## 7. (H) and the golden route (spot check)

**§6.**
- (H) is used only in Theorem 4.3, through `prop:unbounded`. I checked its statement: $I_1\ge\rho^{z(q-1)}$, and $\ge\rho^{\lfloor m/2\rfloor}$ for $q=F_m$.
- The threshold $\log(\frac23f_\alpha(2))/\log3=0.4716$, with $f_\alpha(2)=I_1(g^{(3)})=2.518315$. Correct.

**Lemma 4.2.**
- The algebra holds: $n^2+nd-d^2=(n-d\alpha)(n+d\phi)\ne0$ and $n+d\phi=\sqrt5d-\varepsilon$.
- Numerically, for $N<400$, $\min\sigma(g^{(N)})/[4/(\sqrt5(N-1)+\frac12)]=1.275$.

**Theorem 4.3.**
- $\lfloor m/2\rfloor\ge(m-1)/2$.
- The range $m\ge2+4\log\frac32/\log\rho$ and the constant $c_\rho$ are correct.
- $F_m\ge2$ gives $\min\{\sigma,\frac23\}\ge1/F_m$.

**Table [G]** is reproduced (`golden_misc_check.py` (1)). At $m=9$, $F_9=55$ and $q=495$:
- $\log I_1=30.0847$;
- Lemma 2.4(c) gives $29.2310$;
- Lemma 2.4(d) gives $34.7761$. The target prints 34.77, a truncation of 34.776 (F6, cosmetic).

## 8. Independent numerics (summary)

All computations use my own code (`code_hostile_C/itau_core.py`): a block dynamic program for $I_\tau$, written independently of `code_blind_B/`, plus brute force and a multiprecision version. The bit-reversal points are built from exact dyadic phases.

| Script (output file) | What is checked | Result |
|---|---|---|
| `leja_binary_check.py` (`.txt`) | Lemma 2.1, (V1), (V2), Lemma 2.2, telescoping | all hold; errors $\le5.3\cdot10^{-13}$ (double), $\le10^{-40}$ (40 digits) |
| `stack_check.py` (`.txt`) | Lemma 2.4: Step 1; (b) with exact $\Delta_Y$; (c) and (d) end to end; Steps 2–3 structurally (4000 sequences); $\lambda<3$ probe; control blocks outside Setting S | all claims hold on Setting S; the controls show where $\lvert w_t\rvert=1$ is needed; (c) can fail at $\lambda=1.2$ |
| `binary_stack_check.py` (`.txt`) | Corollary 2.5 exactly ($p,L\le7$; $Y_p$ for $p\le10$; brute force; 40 digits); canonical pair; $I_\tau\ge I_1/\tau$; Theorem 4.1 chain; Theorem 3.1 ratios; the example of [AN] for $\tau\in\{1,0.7,0.3\}$, $q\le24$ | all hold; the [AN] closed form $\tau^{-1}(\tau^{-1}+(\tau+1)^{-1})^{q-1}$ is reproduced to $1.4\cdot10^{-13}$ |
| `golden_misc_check.py` (`.txt`) | golden stacks for $m\le9$, Lemma 4.2, §6 threshold, §5.4(1) illustration | all hold |

Run times: 21 s, 3 s, 5 s and 4 s, single-threaded.

## 9. Novelty

**Searches.**
- Web searches on 2026-12-20 (Pacific):
  - the Andrievskii–Nazarov Key Lemma for complex points, and complex substitutes for it;
  - Leja sequences, Lebesgue constants and concentric circles, and super-polynomial lower bounds for separated points in the disc;
  - the bit-reversal Leja sequence with a point at the origin, and the identity $2^{s(k)}$;
  - the bibliographic data of [Ch15] and [To].
- Texts read:
  - [AN]: the example and the bound $\tau^{-1}(2/\tau)^{q-1}$, in the arXiv:2111.04607v1 source in `/tmp/lit/an/`;
  - [Po] (arXiv:2607.01836): Lemma 1.1, Remark 1.1 and the abstract;
  - [Ch15]: §2 of arXiv:1503.01731v1, plus the numbering of v2.

**Findings.**
1. I found no separated planar configuration with $I_\tau$ super-polynomial in $D/\Delta$, and no stacking of Leja blocks on concentric circles in this context.
2. The closest items all have $I_\tau$ polynomial in $D/\Delta$ or use separation from $y_0$ only:
   - the real example of [AN]: exponential in $q$, but $I_\tau=\tau^{-1}(D/\Delta)^{\log(\tau^{-1}+(\tau+1)^{-1})/\log(1+\tau^{-1})}$;
   - [Po, Remark 1.1], the case $\tau=1$ of that example: $I_1=(D/\Delta)^{\log_2(3/2)}$;
   - the Sudler configuration of main.tex: separation from $y_0$ only, and conditional on (H).
3. The 2026 literature I found, namely [Po], contains nothing planar of this kind. [Po] says the extension to complex sets "requires significantly new ideas".
4. The ingredients are classical:
   - the bit-reversal Leja sequence and $\lvert w_{E_k}(e_k)\rvert=2^{\sigma_1(k)}$ ([BCC], [CP], [Ch13], [Ch15]);
   - the switching quotient $I_\tau$ ([AN]).

   The identity $I_1(0,v_0,\dots,v_{q-1})=2^{s(q-1)}$ is a short consequence: it is the `lem:R1` lower bound, attained.
5. The stacking Lemma 2.4 and Theorems 3.1 and 4.1 are **new as far as we can tell**.
6. [To] does prove subexponential growth for Leja and $\tau$-Leja points on sets of positive capacity. Its abstract says so explicitly, so the target's description is accurate.

**Suggested wording for the N162 sheet:** "$\mathrm{CKL}_{\rm sep}(\tau;A,C)$ fails on the closed unit disc for every $\tau\in(0,1]$, $A$ and $C$, unconditionally: binary (bit-reversal) Leja blocks of $\mathbb T$ with centre $0$, stacked on circles of radii $3^{k-L}$, give $I_1=(2/3)^{p-1}2^{p^2}$ against $D/\Delta=2^p3^{p-1}$. These configurations are not $\tau$-Leja tails, so Question `q:main` and Problem `prob:disc` remain open."

## 10. Required fixes

**Mandatory** (all local; none changes a verdict):
- **F1 (line 207).** Replace "By Fact 1.3, the violation holds for every admissible pair, in particular for $(D^*,\Delta^*)$" with "By Fact 1.3, the violation is also witnessed by the canonical pair $(D^*,\Delta^*)$, the admissible pair with the smallest ratio $D/\Delta$". As written, the sentence is false for $A>0$.
- **F2 (lines 188–192).** Justify the canonical pair by the actual cross-block minimum: $\lvert y_i-y_j\rvert\ge r_{k'}-r_k\ge r_2-r_1=2r_1>r_1$ across blocks, with equality for $r_1w_1,r_2w_1$. Then $\Delta^*=r_1\min\{1,\sigma(w)\}$, attained by $y_0$ with a point of block 1 or by two points of block 1, all among $y_0,\dots,y_{q-1}$ when $L\ge2$. Do not rely on the bound $(1-\lambda^{-1})r_1$ of Lemma 2.4(b), which is smaller than $r_1\min\{1,\sigma\}$ for $p\le3$.
- **F3 (line 76 and §8, item 4).** Make the citation independent of the arXiv version. Either cite "[Ch15, Theorem 2.2] and the bit-reversal formula of [Ch15, §2] ((2.4) in arXiv v1, (2.3) in arXiv v2)", or pin "arXiv:1503.01731v1" in the reference entry. In v2, which matches the published title, (2.4) is a different equation.

**Recommended:**
- **F4 (Step 3, lines 153–161).** State the case "no switching point in $B_k$" explicitly: $\mathbf n'$ is then undefined, every index is external, and the claim is $1\ge I_1(w^{(0)})=1$.

**Cosmetic or optional:**
- **F5 (line 373).** "Białas-Cieź" should be "Białas-Cież" (main.tex: `Bia{\l}as-Cie{\.z}`).
- **F6 (line 350).** The upper bound at $m=9$ is $34.776$; print $34.78$, or say the values are truncated.
- **F7 (line 335, table [D]).** The separation check in `checks_blind_B.py` (line 280) uses $\lambda^{1-L}\min(\sigma,2/3)$ for every $\lambda$. For $\lambda\in\{4,10\}$ this is weaker than Lemma 2.4(b)'s $\Delta_Y=\lambda^{1-L}\min(\sigma,1-\lambda^{-1})$. The table states the threshold honestly, and my check (b) covers the exact $\Delta_Y$. Optionally also note that [Ch15] quotes its Theorem 2.2 from [CP] and [Ch13].

## 11. Files

**Opened:**
- the audited file, in full;
- `paper/leja-complex/main.tex`: the definitions in §§1.1–1.2, `eq:Itau`, `lem:R1`, `lem:R2`, `thm:KL`, `lem:arc`, `lem:UP`, `thm:C`, `rem:C`, `def:ckl`, `prop:ckl-P`, `prop:packing`, `prop:ckl-known`, `prop:unbounded`, `rem:H`, `rem:golden-num`, the open problems, and the bibliography;
- `targets/leja-complex/code_blind_B/checks_blind_B.py`, searched only for the separation threshold of [D].

**Literature:**
- `/tmp/hostileC/`: the arXiv:1503.01731v1 source and PDF, and the arXiv metadata;
- `/tmp/lit/an/and.naz.21.1.tex`: [AN];
- web search results.

**Not opened:**
- `blind_statements_B2.md` and the output of the parallel blind reconstruction;
- `/tmp/blindB_lit/`.

**Written:**
- this file;
- `targets/leja-complex/code_hostile_C/`: `itau_core.py`, `leja_binary_check.py`, `stack_check.py`, `binary_stack_check.py` and `golden_misc_check.py`, with their `.txt` outputs.
