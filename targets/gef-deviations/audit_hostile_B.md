# Hostile audit B (second pass) — N078, `constructor_B.md` (huge deviations, $t\gg r^3$ and $t=cr^3$)

Status: complete (2026-12-08). Overall verdict: **VALID WITH FIXES** — no fatal error; one minor quantifier fix (F1, Corollary B3)
and one attribution fix (F3, novelty wording); see §1 and §7.

## 0. Version audited, scope, method

- **Audited file:** `targets/gef-deviations/constructor_B.md`, commit `ab95bb4f`, md5 `090cfd3fb198e3623bf08670458200d0` (verified at
  the start of the audit, 2026-12-08 20:27 UTC; the file was not modified during the audit).
- **Compared against:** `paper/gef-deviations/main.tex` (normalisation lines 57, 69–77, 240–242, 261–263; Lemma `lem:gef`(b);
  Lemma `lem:Apos`; Corollary `cor:sharp`, lines 395–409; Remark `rem:krishnapur`, lines 709–711; Problem "Macroscopic and larger
  deviations", lines 742–744); Krishnapur, arXiv:math/0510588v1 TeX source `overcrowd.tex` (only version on arXiv), Krishnapur's thesis
  arXiv:math/0607504 (`thesis_arxiv.tex`), the notes of HKPV §7.3 (book PDF), Ghosh–Nishry arXiv:1609.00084v2 TeX
  (`val_dist_GEF_v2_07.tex`), Nazarov–Sodin–Volberg arXiv:0707.3863 and the ICM survey arXiv:1003.4237 (text). All third-party sources were
  read in `/tmp` only.
- **Method:** every displayed inequality of §§2–5 re-derived by hand; every numerical constant recomputed; the two scripts of `code_B/`
  rerun from a copy in `/tmp` (they write their outputs next to themselves, so running them in place would overwrite the constructor's
  files); independent checks in `code_hostile_B/` (≤ 2 cores, `nice -n 10`).

## 1. Verdict summary

| Item of constructor_B | Verdict | Novelty (details in §5) |
|---|---|---|
| §0 openness re-check; reading of Krishnapur's Theorem 3 | VALID (optional wording fix O2) | — |
| §1 normalisation, statements | VALID | — |
| §2 tools (T1)–(T8), (S) | VALID | standard |
| Lemma R (two-circle domination) | VALID | method known (Krishnapur's one-circle event); the two-circle version with explicit constants not found in print; routine |
| Proposition L (lower bound for the probability, centring term) | VALID | NEW AS FAR AS WE CAN TELL for signed $h$; for $h\ge0$ its asymptotic consequences follow in a few lines from Krishnapur's lower bound |
| Reduction (4.1), Theorem B1(b), $M_\pm$ from Krishnapur's statement | VALID | elementary |
| Lemma U (overcrowding upper bound, explicit, uniform) | VALID | NEW AS FAR AS WE CAN TELL as a uniform statement with a complete proof; standard method; special cases stated in the literature (§5.3) |
| Corollary U′ | VALID | as Lemma U |
| Theorem B1(a), (c) (uniform in $r\ge1$ as $\lambda/r^2\to\infty$) | VALID (cosmetic: (c) yields $1-4\eta$) | NEW AS FAR AS WE CAN TELL |
| Corollary B2 (the target, $\beta>2$) | VALID | NEW AS FAR AS WE CAN TELL as stated, but **close to known**: its upper half is immediate from the *statement* of Krishnapur's Theorem 3, and for $h\ge0$ so is its lower half (§5.2) |
| Corollary B3 ($t=cr^3$) | **VALID WITH FIXES** (F1: positivity for small $c$ is proved only for $h\in C^2_0$; fully specified repair in §6) | NEW AS FAR AS WE CAN TELL for signed $h$; for $h\ge0$ the large-$c$ asymptotics follow in a few lines from Ghosh–Nishry (2019) (§5.2) |
| Theorem B4 (relative error $O(\log\log Q/\log Q)$, $h\in C^2_0$) | VALID | NEW AS FAR AS WE CAN TELL |
| §6 numerics | reproduced exactly; independently confirmed (§4) | — |
| §7 remarks, §8 ledger | accurate, except the novelty wording of §7.2/§7.5 (F3) and one overstatement in §7.3 (O4) | — |

**Overall:** no fatal error; **VALID WITH FIXES** (F1, F3). Recommendation in §7.

## 2. Line-by-line audit

### 2.1 §0 (openness re-check; reading of Krishnapur)
- The quotation of Krishnapur's Theorem 3 is verbatim (source line 227: "Fix $\alpha>2$. Then
  $\mathbb P[n(r)\ge r^2+\gamma r^\alpha]=e^{-(\frac\alpha2-1)\gamma^2r^{2\alpha}\log r(1+o(1))}$"; $\gamma>0$ is implicitly fixed).
- "We omit the proof of the upper bound, as it follows the same lines as that of Theorem 1 …" is at source line 778. **Confirmed.** The
  same omission is in Krishnapur's thesis (arXiv:math/0607504, line 3460), and HKPV only mention the result in the notes of §7.3 (no proof).
  The journal version is behind a paywall here (not checked, as the constructor says).
- The upper-bound proof of Krishnapur's Theorem 1 (which the omitted proof is said to follow) is for **fixed** $r$: Lemma
  `lem:maxmodulus` ("Fix $r>0$. There are constants …") and Lemma `lem:ubdonintegral` have constants depending on $r$; extending it to
  $r\to\infty$, $m=r^2+\gamma r^\alpha$ needs uniformity that is not written anywhere we found. So the constructor's decision to prove the
  upper bound from scratch (Lemma U) is justified.
- **Side finding (not affecting constructor_B):** the *lower* bound of Krishnapur's Theorem 3 is not literally proved as written either.
  Source lines 734–746 require $|a_m|\ge m$, $|a_n|\le n$ ($n>m$) and $|a_n|r^n/\sqrt{n!}<\frac{\gamma r^\alpha}m\cdot\frac{r^m}{\sqrt{m!}}$
  ($n<m$), and claim the sum of the other terms is $\le\frac{mr^m}{\sqrt{m!}}(\frac{\gamma r^\alpha}m+o(1))\le|a_m|\frac{r^m}{\sqrt{m!}}$. But
  $\frac{\gamma r^\alpha}m=1-\frac{r^2}m$, while the tail $\sum_{n>m}nr^n/\sqrt{n!}$ is $\approx r\sqrt m\cdot r^m/\sqrt{m!}$, and
  $r\sqrt m\gg r^2$ because $m\gg r^2$: the bracket exceeds $1$ and the domination inequality fails for $|a_m|$ slightly above $m$ (numerical
  confirmation in `code_hostile_B/indep_out.txt`, item (E)). The slip is trivially repaired (require $|a_m|\ge2m$; the extra cost
  $e^{-3m^2}=e^{O(r^{2\alpha})}$ is of lower order), and constructor_B does not use Krishnapur's proof: Lemma R does its own, correct,
  bookkeeping ($|\xi_m|\ge1$, lower coefficients $\le\frac1{3m}t_1^{m-n}\sqrt{n!/m!}$, tail ratio $q\le\frac1{12}$). The sentence of §0
  "the lower bound for the probability is proved" is therefore slightly generous (optional fix O2 in §6).
- Openness: my own searches (§5) found nothing newer that settles the question. **§0 VALID.**

### 2.2 §1 Normalisation and statements
- $F$, $\zeta_n$ (density $\pi^{-1}e^{-|w|^2}$), $n(r,h)$, $\mathbb E n(r,h)=\frac{r^2}\pi\int h\,dm$, $\bar n$, $P_\pm(r,\lambda)$ and
  $\mathbb P\{\pm r\bar n>t\}=P_\pm(r,t/r)$ agree with main.tex lines 57, 69–77, 242, 261–263. The target event $P_\pm(r,\tau r^\beta)$ is
  $t=\tau r^{1+\beta}$; $\beta>2\iff\lambda\gg r^2\iff t\gg r^3$. Correct.
- For merely continuous $h$ the centring $\frac{r^2}\pi\int h$ is still the mean (first intensity $1/\pi$, HKPV §2.4); in any case $\bar n$ is
  *defined* with this centring, so nothing depends on it.
- The $t$-unit form of B1: $\lambda=t/r$, $(\lambda/M)^2=t^2/(M^2r^2)$, $\log(\sqrt\lambda/r)=\frac12\log(t/r^3)$. Correct.
- **§1 VALID.**

### 2.3 §2 Tools (hypotheses checked)
- (T1) Lemma `lem:gef`(b) of the paper proves equality of finite-dimensional distributions, hence of laws on the space of entire functions
  (cylinder sets generate the Borel $\sigma$-field of locally uniform convergence); the Taylor-coefficient map is continuous, so the
  $\xi_n=\sqrt{n!}F_{z_0}^{(n)}(0)/n!$ are i.i.d. standard complex Gaussian; zeros of $F_{z_0}$ are $\mathcal Z-z_0$ with multiplicity. Correct.
- (T2) symmetric Rouché with strict inequality on the circle: correct. (T3) Jensen and $\int_\rho^Rn(u)du/u$ form: correct.
- (T4) Poisson–Jensen with the Blaschke terms ($\le0$) dropped; $P_\rho(w,\theta)\in[\frac{1-\varepsilon}{1+\varepsilon},\frac{1+\varepsilon}{1-\varepsilon}]$ for
  $|w|=\varepsilon\rho$ since $(1-\varepsilon^2)/(1\pm\varepsilon)^2=(1\mp\varepsilon)/(1\pm\varepsilon)$. Correct.
- (T5), (T6) standard. (T7): $1-e^{-x}\ge x-x^2/2\ge x/2$ on $[0,1]$; $\mathbb P(|\zeta|\ge a)=e^{-a^2}$. Correct.
- (T8) first intensity $1/\pi$ ⇒ a fixed circle a.s. carries no zero; $F(0)=\zeta_0\ne0$ a.s. Correct.
- (S) $k\log k\le\int_k^{k+1}x\log x\,dx$ (monotone on $[1,\infty)$), $\int_1^{m+1}x\log x=\frac{(m+1)^2}2\log(m+1)-\frac{(m+1)^2}4+\frac14$; and
  $\sum_{n<m}\log n!\le\sum_{n=1}^{m-1}n\log n\le\int_1^mx\log x$. Correct (equality at $m=1$, which is why `checks_out.txt` shows $0.0$).
- **§2 VALID.**

### 2.4 Lemma R (two-circle domination)
Re-derived line by line.
- (a) For $t\in[t_1,t_2]$, $|z|=t$: $\sum_{n<m}|\xi_n||e_n(z)|\le\frac1{3m}\sum_{n<m}t_1^{m-n}t^n/\sqrt{m!}\le\frac13t^m/\sqrt{m!}$ ($m$ terms,
  $t_1\le t$); tail: $(m+j)!/m!\ge m^j$ gives $\le\frac{t^m}{\sqrt{m!}}\sum_{j\ge1}(j+1)q^j$, $q=t/\sqrt m\le t_2/\sqrt m\le\frac1{12}$ (from
  $m\ge144t_2^2$), and $(1-q)^{-2}-1=\frac{23}{121}$ at $q=\frac1{12}$. $\frac13+\frac{23}{121}=0.5234<1\le|\xi_m|$. So $\Phi\ne0$ on the closed
  annulus and Rouché on $|z|=t_1$ gives exactly $m$ zeros in $D(0,t_1)$ (with multiplicity). **Correct.**
- (b) $y_n^2=\frac1{9m^2}\prod_{k=n+1}^m\frac Tk$, $T=t_1^2$. The three cases are right: for $T\ge1$, $n<2T$, the factors with $k<T$ have
  product $\le T^K/K!\le e^T$ ($K=\lceil T\rceil-1$), those with $T\le k<2T$ are $\le1$, and at least $m-\lceil2T\rceil+1\ge m-2T$ factors
  with $2T\le k\le m$ are $\le\frac12$; $e^T2^{-(m-2T)}\le1\iff m\ge(2+1/\log2)T=3.44T$, implied by $m\ge144T$. **Correct.**
  $\mathbb P(\mathrm i)=e^{-1}$; $\mathbb P(\mathrm{iii})\ge1-\sum_{j\ge2}e^{-j^2}=0.98156$; $\sum_{n<m}\log\frac{y_n^2}2=-m\log(18m^2)+m(m+1)\log t_1
  -\sum_{k=1}^mk\log k$ (each $\log k$ occurs $k$ times). With (S), $(m^2/2)\log(m+1)\le(m^2/2)\log m+m/2$ and $\frac{(m+1)^2-1}4=\frac{m^2}4+\frac m2$
  the $m/2$ terms cancel and $g(m)$ is exactly as written. The bound $g\ge\varphi$ uses $(m+\frac12)\log(1+\frac1m)\le1+\frac1{2m}\le1.01$,
  $\log18=2.8904\le2.891$, $1-\log0.98=1.0202\le1.021$; $\varphi''>0$ for $m\ge6$, $\varphi'(80)=20.96>20$, $\varphi(80)=312.8>312$.
  **Correct.** (Also re-checked numerically: `indep_out.txt`, items (B)–(C).)
- Remark: the event $E_m$ is asymptotically optimal *including the $m^2$ term* when $t_1=\rho$: $\log\mathbb P(E_m)=-\frac{m^2}2\log\frac m{\rho^2}
  +\frac{m^2}4+O(m\log m)$, i.e. $-Z_pr^4+o(r^4)$ with Ghosh–Nishry's $Z_p=\frac{p^2}4(2\log p-1)$ ($p\ge e$) for $m=pr^2$, $t_1=r$ — a
  good consistency check of the construction (not claimed by the constructor).
- **Lemma R VALID.**

### 2.5 Proposition L (lower bound for the probability; centring term)
- $h(x_0)=M_+>0$ ⇒ $x_0\in\operatorname{supp}h\subset D(0,R_0)$, so for $|y-x_0|\ge K=2R_0$: $|y|>R_0$, $h(y)=0$. $t_1=\delta r\le t_2=Kr$
  since $\delta\le1\le R_0$. Hypothesis of Lemma R: $m\ge\max(80,144K^2r^2)=\max(80,576R_0^2r^2)$. Correct.
- On $E_m$ (for $\Phi=F_{rx_0}$): exactly $m$ zeros (with multiplicity) in $D(rx_0,\delta r)$, each with $h(a/r)\ge M_+-\omega(\delta)$
  ($\omega$ uses the closed disc), none in $\delta r\le|a-rx_0|\le Kr$, and every other zero has $h(a/r)=0$. Hence
  $n(r,h)\ge m(M_+-\omega(\delta))>\lambda+\frac{r^2}\pi\|h\|_1\ge\lambda+\frac{r^2}\pi\int h$ since $m=\lfloor y\rfloor+1>y$. **Correct.**
  The negative part of $h$ cannot contribute because the second circle empties the whole support except $D(rx_0,\delta r)$; this is exactly
  what a one-circle (Krishnapur) event would not give for signed $h$.
- Centring term: used as $\int h\le\|h\|_1$ (lower bound side) and $\int h\ge-\|h\|_1$ (upper bound side); $\frac{r^2}\pi\|h\|_1=\lambda\|h\|_1/(\pi Q)
  =o(\lambda)$ uniformly in $r$ as $Q=\lambda/r^2\to\infty$. Correct.
- **Proposition L VALID.**

### 2.6 Reduction (4.1), Theorem B1(b), and "Krishnapur's statement gives $M_\pm$"
- $h(a/r)\ne0\Rightarrow|a|<R_0r$, and each term is $\le M_+$ (negative terms are $\le0\le M_+$): $n(r,h)\le M_+n(R_0r)$. With
  $\int h\ge-\|h\|_1$: (4.1). For $M_+=0$: $n(r,h)\le0$, $\bar n\le\frac{r^2}\pi\int(-h)=\frac{r^2}\pi\|h\|_1$. **B1(b) VALID.**
- $m=\lceil(\lambda-\frac{r^2}\pi\|h\|_1)/M_+\rceil$: an integer $>y>0$ is $\ge\lceil y\rceil$. Correct.
- **Replacing $\|h\|_\infty$ by $M_\pm$ is justified**, and it is one-sided and lossless at first order: with $\rho=R_0r$, $\alpha=\beta$,
  $\gamma<\tau/(M_+R_0^\beta)$, eventually $m\ge\rho^2+\gamma\rho^\beta$ ($\rho^2=O(r^2)=o(r^\beta)$), and $\gamma^2\rho^{2\beta}\log\rho=
  \gamma^2R_0^{2\beta}r^{2\beta}\log r(1+o(1))$; letting $\gamma\uparrow\tau/(M_+R_0^\beta)$ gives exactly the upper half of B2. The radius
  $R_0$ drops out because the overcrowding cost $\frac{m^2}2\log(m/\rho^2)$ depends on $\rho$ only through a lower-order term. The paper's
  Remark `rem:krishnapur` lost the constant only because it took $\alpha<\beta$ and $\tau=1$ and used $\|h\|_\infty$. **Correct**, as a
  statement conditional on the upper half of Krishnapur's Theorem 3 (ledger row 5, correctly tagged and superseded by Lemma U).

### 2.7 Lemma U (overcrowding upper bound, explicit constants)
Re-derived every step.
- Step 1: $\mathbb P(G^c)\le\sum_ne^{-\Lambda-n}=e^{-\Lambda}/(1-e^{-1})$, $1/(1-e^{-1})=1.58198\le1.582$. On $G$,
  $\sum_n(\Lambda+n)s^{2n}/n!=(\Lambda+s^2)e^{s^2}$. Concavity: $I(s)\le\frac12\log\frac1{2\pi}\int|F|^2$; $\log_+x\le\frac12\log(1+x^2)$;
  $1+xe^{s^2}\le(1+x)e^{s^2}$. (4.2) **correct**.
- Step 2: $R=\sqrt m>\rho$ as $L>1$; a.s. no zeros on the two fixed circles and $F(0)\ne0$; on $\{n(\rho)\ge m\}$, $\int_\rho^Rn(u)du/u\ge
  m\log(R/\rho)=\frac m2\log L$; with (4.2) at $s=R$: $I(\rho)\le\frac m2+\frac12\log(\Lambda+m)-\frac m2\log L$. **Correct.**
- Step 3: $\int P\log|F|\le A_\varepsilon\int\log_+|F|-B_\varepsilon\int\log_-|F|=B_\varepsilon I+(A_\varepsilon-B_\varepsilon)I_+$; both
  coefficients positive, so the upper bounds for $I(\rho)$ and $I_+(\rho)$ may be inserted. $x$ as written. **Correct.**
- Step 4: Cauchy at $s=\varepsilon\rho$: $|\zeta_n|/\sqrt{n!}\le(\varepsilon\rho)^{-n}e^{-x}$, so $|\zeta_n|^2\le c_n$ for $n<m$; independence and
  $\mathbb P(|\zeta|^2\le c)\le c$ (valid for every $c\ge0$, also if $x<0$); $\sum_{n<m}2n=m(m-1)$. **Correct.**
- Step 5: expanding $-2mx$ gives $-B_\varepsilon m^2\log L+B_\varepsilon m^2+B_\varepsilon m\log(\Lambda+m)+(A_\varepsilon-B_\varepsilon)[m\rho^2+m\log(1+\Lambda+\rho^2)]$;
  with (S), $\log m=\log L+2\log\rho$ and the expansion of $-m(m-1)\log(\varepsilon\rho)$ the $m^2\log\rho$ terms cancel and the displayed bound
  for $\Psi_0$ is exact. Then: $B_\varepsilon\ge1-2\varepsilon$ ($\iff-2\varepsilon^2\le0$); $B_\varepsilon\le1$; $\log\frac1\varepsilon>0$;
  $m\log\rho=\frac m2\log\frac mL\le\frac m2\log m$; $A_\varepsilon-B_\varepsilon=\frac{4\varepsilon}{1-\varepsilon^2}\le\frac{16\varepsilon}3$ and
  $m\rho^2=m^2/L\le m^2/e$, $\frac{16}{3e}=1.962\le2$; $\rho^2\le m$; $A_\varepsilon\le3$; $1+\Lambda+m\le5m^3$ (since $L\le m$ for $\rho\ge1$,
  $\Lambda\le4m^2\log m<4m^3$, $1+m\le m^3$ for $m\ge2$); $3\log5=4.8283\le4.83$. Sum: $\Psi_0\le\Psi$. **Correct.**
  (Cosmetic: only $\log L\ge0$ is needed for the first term, not $\log L\ge1$.)
- Independent numerical check of the bookkeeping (exact $\Psi_0$ with the exact $x$, $\Lambda$, $\sum\log n!$ versus $\Psi$ on a grid):
  `indep_out.txt`, item (A).
- **Lemma U VALID.**

### 2.8 Corollary U′
- $\varepsilon=\eta/8\in(0,\frac1{24})$. First term: $\log(2\cdot1.582)=1.152<14\le(\frac72+\eta)m^2\log L$ ($m\ge2$, $\log L\ge1$). Second term:
  the needed inequality is exactly $m^2(\frac34+\log\frac8\eta+\frac\eta4)+9.5m\log m+4.83m+\frac14+\log2\le\frac{3\eta}4m^2\log L$; dividing by
  $m^2\log L$ and using $m=L\rho^2\ge L\ge e$, $(\log x)/x\downarrow$ on $[e,\infty)$, $\frac{1/4+\log2}{m^2\log L}\le\frac{0.9432}{L^2}$,
  $\frac34+\frac\eta4\le1$, the defining inequality of $L_\eta$ suffices. $L_\eta$ exists and the admissible set is $[L_\eta,\infty)$ (LHS
  continuous, decreasing to $0$). **Correct.** Values $\log L_\eta$ recomputed independently (`indep_out.txt`, item (F)).
- **Corollary U′ VALID.**

### 2.9 Theorem B1(a) (uniform in $r\ge1$)
*Upper bound for the probability.* $Q\ge2\|h\|_1/\pi$ ⇒ $\frac{r^2}\pi\|h\|_1\le\lambda/2$ (and $<\lambda$ since $\|h\|_1>0$), $\rho=R_0r\ge1$,
$m\ge\frac\lambda{M_+}(1-\frac{\|h\|_1}{\pi Q})\ge\frac\lambda{2M_+}$, $L\ge Q/(2M_+R_0^2)\ge L_\eta\ge e$, $m\ge L\ge e$ so $m\ge3$; U′ applies.
$\log L\ge\log Q-\log_+(2M_+R_0^2)>0$ (because $Q\ge2M_+R_0^2e$), so replacing $m^2$ by its lower bound is legitimate. $Q_2$ depends only on
$(h,\eta)$; $(1-2\eta)(1-\eta)\ge1-3\eta$. **Correct.**

*Lower bound for the probability.* $(1+\eta)(1-\frac\eta4)^2-1=\frac\eta2-\frac{7\eta^2}{16}+\frac{\eta^3}{16}>0$ for $0<\eta<\frac87$ (checked).
$m>\lambda/(M_+-\omega)\ge Qr^2/M_+\ge(80+576R_0^2)r^2\ge\max(80,576R_0^2r^2)$ for $r\ge1$. $\log_+\frac1{\delta r}\le\log\frac1\delta$ and
$m\le m^2$ give the bracket $[\frac12\log\frac m{r^2}+2\log\frac1\delta]\ge0$; the bracket is increasing in $m$, so inserting the upper bound
$m\le\frac\lambda{M_+-\omega}(1+\theta_Q)$ is legitimate (I checked $\frac{M_+-\omega}\lambda\le\frac{M_+}Q$ because $\lambda=Qr^2\ge Q$).
$(1+\eta)^2\le1+3\eta$ for $\eta\le1$. $Q_4$ depends on $(h,\eta,\delta(h,\eta))$ only. **Correct; uniform in $r\ge1$ as claimed.**
- **Theorem B1(a) VALID.**

### 2.10 Theorem B1(b), (c)
- (b): §2.6. (c): $\bar n(r,-h)=-\bar n(r,h)$, $M_+(-h)=M_-(h)$, same $\|h\|_1,R_0$. For $\lambda\ge0$ the two events are disjoint;
  $\max\le P_++P_-\le2\max$; $\log2\le\eta D_+$ for large $Q$ (uniformly, since $D_+\ge\frac12(Q/M_+)^2\log Q$ for $r\ge1$). The proof
  actually yields the lower ratio $1-4\eta$ (one $\eta D_+$ is spent on $\log2$) rather than $1-3\eta$; immaterial for the $o(1)$
  statement. **VALID.**

### 2.11 Corollary B2 (the target statement)
$Q=\tau r^{\beta-2}\to\infty$; $\log(\sqrt\lambda/r)=(\frac\beta2-1)\log r+\frac12\log\tau$; B1(a) applied to $\pm h$. For $M_\pm=0$: B1(b) as soon
as $\tau r^{\beta-2}\ge\|h\|_1/\pi$. **VALID.**

### 2.12 Corollary B3 ($t=cr^3$)
- (i) Positivity via `cor:sharp` (paper lines 395–409: for $r\ge1$, $\lambda\ge\lambda_1(h,\delta)$, $-\log P_\pm\ge(\frac4{A_\pm}-\delta)r^2\lambda$),
  with $\lambda=cr^2$: $c^{(3)}_\pm(c)\ge4c/A_\pm$. Correct for $h\in C^2_0$ (the sharp constant rests on the cited Seip–Wallstén
  theorem, "hypotheses verified" per AUDIT.md; positivity alone holds with $4\pi/(3.17A_\pm)$ without it).
  **Quantifier issue (minor):** the statement of B3 is made under the standing assumption "$h$ continuous", but positivity for *small* $c$ is
  proved only for $h\in C^2_0$ — monotonicity of $c\mapsto c^{(3)}(c)$ does not transfer positivity downwards, and part (iii) gives
  positivity only for $c$ with $L_c\ge L_\eta$. The caveat is in a parenthesis after the statement, not in it. Fix F1 (§6) closes this
  completely for continuous $h$ by a majorant argument.
- (ii) Prop L applies for $c\ge c_*$, $r\ge1/\delta$; $\nu r^2<m\le\nu r^2+1$; $r^{-4}m^2\log\frac{\sqrt m}{\delta r}\to\nu^2(\frac12\log\nu+\log\frac1\delta)$;
  monotonicity in $c$ for $c<c_*$; $\nu\sim c/(M_+-\omega(\delta))$; then $\delta\downarrow0$. **Correct.**
- (iii) $c\ge2\|h\|_1/\pi$ ⇒ $\lambda>\frac{r^2}\pi\|h\|_1$; $L\ge L_c\ge L_\eta$, $\rho=R_0r\ge1$, $m\ge L\ge e$; U′ gives
  $c^{(3)}_+(c)\ge(\frac12-\eta)(\frac{c-\|h\|_1/\pi}{M_+})^2\log L_c$, ratio $\to1-2\eta$. Combined with (ii): both $\sim\frac{c^2}{2M_+^2}\log c$.
  **Correct.**
- **Corollary B3: VALID WITH FIXES** (F1, minor and fully specified; all asymptotic claims are correct as stated).

### 2.13 Theorem B4 (rate $O(\log\log Q/\log Q)$)
*Upper bound for the probability.* $L_Q\ge e^{e^2}$ ⇒ $\varepsilon=1/\log L\le e^{-2}<\frac12$; $2\varepsilon m^2\log L=2m^2$;
$\frac34+2\varepsilon\le2$; so $\Psi\le-\frac12m^2\log L+m^2(\log\log L+4)+9.5m\log m+4.83m+\frac14$. As in U′,
$9.5m\log m+4.83m+\frac14+\log2\le m^2\log L(\frac{14.33}L+\frac{0.95}{L^2})\le m^2$ (at $L=e^{e^2}$: $\log L\cdot14.33/L=0.065$). The
"$2\max$" step and $\log(3.164)-4m^2\log L\le-\frac12m^2\log L$ are right; $(\log u+5)/u$ decreases for $u\ge1$; the two lower-order
factors are positive for $Q$ large. **Correct.**
*Lower bound for the probability.* $\nabla h(x_0)=0$, $h(y)\ge M_+-C_4|y-x_0|^2$ with $C_4=\frac12\sup\|D^2h\|$ ($C_4>0$ since $h\not\equiv0$
has compact support); $\delta=(\log Q)^{-1/2}$, $\omega(\delta)\le C_4/\log Q\le M_+/2$; $2\log\frac1\delta=\log\log Q$;
$(1-x)^{-2}\le1+6x$ on $[0,\frac12]$ (convexity, equality at both ends); bracket monotone in $m$ as before. **Correct.**
- **Theorem B4 VALID.** (Only the lower bound for the probability uses $C^2$; the upper bound for the probability with this rate holds for
  continuous $h$.)

### 2.14 §6 numerics, §7 remarks, §8 ledger
- §6: every number reproduced (§4). Clarification, not an error: the "largest sampled value $0.1899$" of table (B) is for random phases;
  over all phases the worst case is $0.523404$ (item (B) of `indep_out.txt`), i.e. the proved constant $\frac13+\frac{23}{121}=0.523416$ is
  essentially attained. No claim depends on the sampled value.
- §7.1 ("the optimal strategy"): heuristic wording, justified at leading order by the matching bounds. It is not a statement about the
  conditional law of the zeros (for disc overcrowding with $p\ge e$, Ghosh–Nishry's conditional limit puts the excess zeros on the boundary
  circle with an empty annulus outside); the arrangement inside the small disc only affects lower-order terms. Fine as written.
- §7.2: the descriptions of Remark `rem:krishnapur` and of Ghosh–Nishry §8.5 are accurate (GN say the bound "can be derived from our proof
  of Theorem `thm:devs_in_emp_meas`"; no proof is written). But see F3 for what Krishnapur's statement already gives.
- §7.3: accurate. GN's theorem `thm:very_large_fluct` is about point probabilities $\mathbb P\{n(r)=\lfloor pr^2\rfloor\}$ for fixed $p$; the
  "[proved, as for B3]" statement about disc counts is right (Lemma R with $t_1=t_2=r$ needs $p\ge144$; Lemma U/U′ with $\rho=r$), and it is
  confirmed to *second* order numerically (item (D3): the cost of the event $E_m$ matches $Z_pr^4$ to within $0.07\%$). GN's LDP discussion
  indeed concerns truncated polynomials (source §8.3). Overstatement O4: "this describes the whole $t=cr^3$ regime" — for intermediate $c$
  only $0<c^{(3)}_\pm(c)\le C^{(3)}_\pm(c)<\infty$ is known.
- §7.5: literally correct (no work states B1–B4), but incomplete: see §5 and F3.
- §8: tags accurate. Row 5 is correctly conditional and superseded. Row 12 needs "$h\in C^2_0$" (F1).

## 3. Krishnapur's Theorem 3 (J. Stat. Phys. 124 (2006); arXiv:math/0510588): what is stated, what is proved

- **Statement** (source line 227): for fixed $\alpha>2$ (and fixed $\gamma>0$), $\mathbb P[n(r)\ge r^2+\gamma r^\alpha]=
  e^{-(\frac\alpha2-1)\gamma^2r^{2\alpha}\log r(1+o(1))}$ as $r\to\infty$, with $n(r)=\#(\mathcal Z\cap D(0,r))$. Quoted correctly by the
  constructor (and, with $\tau$ for $\gamma$, by the paper's Remark `rem:krishnapur`).
- **Lower half** ($\mathbb P\ge$): proved at source lines 734–746 with a one-circle coefficient event. As written, the domination
  inequality fails: with $|a_m|\ge m$, the other terms on $|z|=r$ are bounded by about $(\gamma r^\alpha+r\sqrt m)\,r^m/\sqrt{m!}$, which
  exceeds $m\,r^m/\sqrt{m!}=(r^2+\gamma r^\alpha)\,r^m/\sqrt{m!}$ because $r\sqrt m\gg r^2$ (item (E): ratios $1.10$–$1.86$). Requiring
  $|a_m|\ge2m$ repairs it (all ratios in (E) are $<2$; asymptotically $(\gamma r^\alpha+r\sqrt m)/m\to1$), at the extra cost $e^{-3m^2}=
  e^{O(r^{2\alpha})}$, negligible against $r^{2\alpha}\log r$. So the lower half is proved up to a trivially fixable slip.
- **Upper half** ($\mathbb P\le$): "We omit the proof of the upper bound, as it follows the same lines as that of Theorem 1" (source
  line 778); the same omission is in Krishnapur's thesis (arXiv:math/0607504, line 3460); the book of Hough–Krishnapur–Peres–Virág only
  mentions the result in the notes to §7.3. The proof of Theorem 1 is for fixed $r$ (constants depend on $r$), so "the same lines" needs
  uniformity in $r$ that is not written anywhere we found. The Jancovici–Lebowitz–Manificat law of Nazarov–Sodin–Volberg (2008) is a
  log-log statement (exponent $2\alpha$ for $\alpha>2$) and does not give the constant. The journal version could not be checked
  (paywall); it might contain the proof. None of this affects constructor_B, which uses neither of Krishnapur's proofs: the lower bound
  comes from Lemma R, the upper bound from Lemma U, and row 5 (conditional) is only an illustration.
- **$M_\pm$ instead of $\|h\|_\infty$:** justified (§2.6): the domination $n(r,h)\le M_+n(R_0r)$ is one-sided; take $\alpha=\beta$ and
  $\gamma\uparrow\tau/(M_+R_0^\beta)$; the radius $R_0$ drops out at first order.

## 4. Numerics

### 4.1 Reruns of the constructor's scripts
`code_B/checks.py` and `code_B/bounds_table.py`, run from copies in `/tmp` (single thread, `nice -n 10`): the outputs are byte-identical to
`code_B/checks_out.txt` and `code_B/bounds_out.txt` (`cmp`).

### 4.2 Independent checks (`code_hostile_B/indep_checks.py` → `code_hostile_B/indep_out.txt`, single thread, about 3 s)
- (A) Lemma U bookkeeping: the exact $\Psi_0$ (exact $x$, $\Lambda$, $\sum_{n<m}\log n!$) minus the closed form $\Psi$, over 360 grid points
  ($2\le m\le10^4$, $1\le\rho\le\sqrt{m/e}$, $0.001\le\varepsilon\le0.5$): maximum $-26.4<0$.
- (B) Lemma R(a), worst case over phases (all terms aligned) on $t_1\le|z|\le t_2=\sqrt m/12$: maximum ratio $0.523404$, below the proved
  $\frac13+\frac{23}{121}=0.523416$, which is therefore essentially sharp.
- (C) Lemma R(b): $\max_n\log(9m^2y_n^2)\le-4.97$ (so $y_n\le\frac1{3m}$ with margin) for $80\le m\le2\cdot10^4$, $0.01\le t_1\le\sqrt m/12$;
  exact $\log\mathbb P(E_m)$ minus the bound $\ge546$ (minimum at $m=80$).
- (D), (D2) Lemma R and Lemma U bound the same probability from opposite sides; consistent everywhere. At $L=m/\rho^2=10^5$–$3\cdot10^6$:
  $-\log\mathbb P(E_m)/D\in[0.957,0.966]$ and $-\log(\text{U-bound})/D\in[0.136,0.301]$ ($D=\frac12m^2\log L$): the slow, logarithmic
  convergence of the explicit lower bound that Theorem B4 predicts.
- (D3) Disc counts, $t_1=t_2=r$, $m=\lceil pr^2\rceil$: $-r^{-4}\log\mathbb P(E_m)$ versus Ghosh–Nishry's $Z_p=\frac{p^2}4(2\log p-1)$:
  ratios $1.0002$–$1.0007$ for $(r,p)\in\{(10,150),(10,300),(20,150),(5,1000)\}$. The two-circle event is optimal to second order.
- (E) Krishnapur's lower-bound slip: see §3.
- (F) $\log L_\eta$ by an independent root finder: $19.0374,\ 31.2592,\ 71.7604,\ 162.0046,\ 1024.6149$ for $\eta=0.3,0.2,0.1,0.05,0.01$
  (as in `checks_out.txt`).
- (G) Corollary U′ at $L=L_\eta$: slack $/(m^2\log L)=0.0092$ ($\eta=0.3$) and $0.0031$ ($\eta=0.1$), positive and increasing in $L$.
- (H) Example $h=(1-|z|^2)_+^3$ with continuous optimisation over $\varepsilon$ and $\delta$: agrees with the constructor's table (C) to
  $\le3\cdot10^{-5}$ (e.g. $Q=10^{10000}$: lower $0.998914$ versus $0.998888$, upper $1.000557$ versus $1.00056$; $Q=10^4$: lower bound
  $-0.0368$, empty, as stated).

## 5. Novelty

### 5.1 Searches (2026-12-08)
- **Citation sweeps** (OpenAlex `cites:` filter; all titles screened, abstracts of plausible items read): Krishnapur 2006 (43 citing
  works, plus 2 citing the arXiv record); Sodin–Tsirelson III (84); Nazarov–Sodin–Volberg, JLM law (36); Nishry, hole probability (39);
  Ghosh–Nishry 2019 (24); Ghosh–Nishry survey 2018 (30); Shiffman–Zelditch–Zrebiec 2008 (35); Nazarov–Sodin ICM 2010 survey (37);
  Nazarov–Sodin, asymptotic normality (63). Recent items checked in detail: arXiv:2508.20746 (sampling properties of GEF zeros),
  arXiv:2605.18198 (crowding in $\beta$-ensembles), arXiv:2501.03704, arXiv:2512.17524, the 2025 overcrowding papers for hyperbolic GAFs
  and for stationary Gaussian processes, the 2026 hole-phenomenon paper for power-exponential weights. None treats linear statistics with a
  smooth or continuous test function at deviations $\lambda\gtrsim r^2$.
- **arXiv API** (12 queries; number of hits): `abs:"Gaussian entire function" AND abs:deviation` (2); `abs:"linear statistics" AND
  abs:zeroes` (41); `abs:"linear statistics" AND abs:"Gaussian entire"` (3); `abs:overcrowding` (166); `all:"huge deviations"` (13);
  `abs:"smooth linear statistics"` (30); `abs:overcrowding AND (abs:zeros OR abs:zeroes)` (7); `abs:"Gaussian analytic" AND abs:"large
  deviation"` (6); `abs:"Gaussian entire" AND abs:"large deviation"` (0); `abs:"random complex zeroes"` (4); `abs:"Gaussian entire
  function"` (22); `abs:"Gaussian Taylor series" AND (abs:deviation OR abs:overcrowding)` (0). Nothing relevant beyond the works above.
- **Web search** (6 queries: huge/very large deviations of smooth linear statistics of GEF zeros; extensions of Krishnapur's overcrowding
  theorem to test functions or annuli; overcrowding of linear statistics for Gaussian analytic functions; $r^4\log$ asymptotics). Nothing
  new. (One search summary asserted that the sharp rate of Krishnapur's Theorem 3 follows from its lower bound; that is false and was
  ignored.)
- **Sources read (relevant parts):** Krishnapur (arXiv TeX source), Krishnapur's thesis (overcrowding chapter), HKPV notes to §7.3,
  Ghosh–Nishry v2 TeX (Theorem `thm:very_large_fluct`, §4, §6, §8.3, §8.5), Nazarov–Sodin–Volberg 2008 and the Nazarov–Sodin ICM survey
  (statements). The paper's own quotation of Nazarov–Sodin (main.tex, §1: "until now, there have been no results about large or huge
  deviations for smooth linear statistics of random complex zeroes when $t$ is comparable or much larger than $r$") is consistent with
  everything found.

### 5.2 Is it a direct consequence of Krishnapur's overcrowding theorem?
Partly. Let $x_0$ be a maximum point of $h$ and $R_0$ as above.
- **(a) Upper bounds for the probability, every continuous $h$.** $n(r,h)\le M_+n(R_0r)$ and the *statement* of Krishnapur's Theorem 3
  with $\alpha=\beta$ give the upper half of B2, with the sharp constant $M_+$, in four lines (the constructor's own row 5); Krishnapur's
  Theorem 1 gives the fixed-$r$ part of the upper bound in B1 in the same way. The paper's Remark `rem:krishnapur` missed the constant only
  because it took $\alpha<\beta$, $\tau=1$ and $\|h\|_\infty$. Since the proof of that half of Theorem 3 is omitted (§3), an unconditional
  statement needs Lemma U.
- **(b) Lower bounds for the probability, $h\ge0$.** $n(r,h)\ge(M_+-\omega(\delta))\,\#(\mathcal Z\cap D(rx_0,\delta r))$, translation
  invariance (T1), and Krishnapur's lower half at radius $\rho=\delta r$ with $\gamma'>\tau\delta^{-\beta}/(M_+-\omega(\delta))$ give
  $\limsup(-\log P_+)/[(\frac\beta2-1)(\tau/M_+)^2r^{2\beta}\log r]\le(M_+/(M_+-\omega(\delta)))^2\to1$ as $\delta\to0$. So **for $h\ge0$ all
  of B2 is a short corollary of the statement of Krishnapur's Theorem 3** (and $P_-=0$ eventually, as the paper already notes).
- **(c) Lower bounds for the probability, signed $h$.** Not a consequence: a one-disc event does not keep zeros away from where $h<0$.
  This is exactly where Lemma R (the second circle empties the rest of the support) is needed.
- **(d) $t=cr^3$.** Krishnapur's theorem (fixed $\alpha>2$) does not reach $\alpha=2$; Ghosh–Nishry (2019) does, for disc counts. Their
  Theorem `thm:very_large_fluct` (fixed $p$; lower bound proved in their §6) and the tail form of their upper bound (written for
  $\{n(r)\ge pr^2\}$ in their §4.4, with the overcrowding case "left to the reader") give, by the reductions in (a) and (b),
  $c^{(3)}_+(c)\ge R_0^4Z_p$ with $p=(c-\|h\|_1/\pi)/(M_+R_0^2)\ge e$ for every continuous $h$, and, for $h\ge0$,
  $C^{(3)}_+(c)\le\frac{\nu^2}4(2\log\nu+4\log\frac1\delta-1)$ with $\nu=(c+\|h\|_1/\pi)/(M_+-\omega(\delta))$. So **for $h\ge0$ the large-$c$
  asymptotics of B3 follow from Ghosh–Nishry in a few lines**; for signed $h$ the upper bound for $C^{(3)}_+$ again needs Lemma R.
- **(e) Uniformity and rate.** None of these theorems has error terms uniform in its parameters (Krishnapur: fixed $r$ in Theorem 1, fixed
  $\alpha,\gamma$ in Theorem 3; Ghosh–Nishry: fixed $p$). The uniformity in $r\ge1$ of B1 across all scales (bounded $r$; $\lambda=Qr^2$ with
  $Q\to\infty$; $\lambda=\tau r^\beta$) and the rate of B4 really need the explicit, uniform Lemmas R and U.

### 5.3 Per-result novelty verdicts
- **Lemma R:** method KNOWN (Krishnapur's one-circle event); the explicit two-circle statement was not found in print; routine.
- **Proposition L:** NEW AS FAR AS WE CAN TELL for signed $h$; for $h\ge0$ its asymptotic consequences follow from Krishnapur's lower
  half (5.2(b)) (the explicit non-asymptotic form does not).
- **Lemma U, Corollary U′:** NEW AS FAR AS WE CAN TELL as a uniform statement ($\rho\ge1$, $L=m/\rho^2\ge L_\eta$) with a complete proof.
  Special cases were stated before: Krishnapur's Theorem 1 (fixed $\rho$; proved), Theorem 3 ($m=\rho^2+\gamma\rho^\alpha$; upper half
  stated, proof omitted), Ghosh–Nishry ($m=pr^2$, fixed $p$; sharper constant $Z_p$; overcrowding tail details left to the reader). The
  method (Jensen, Poisson–Jensen, small-ball estimate) is standard. Its value is a complete, uniform proof of the omitted half of
  Krishnapur's Theorem 3.
- **Theorem B1(a), (c):** NEW AS FAR AS WE CAN TELL (uniform in $r\ge1$; signed $h$). Fixed-scale special cases for $h\ge0$ follow from
  Krishnapur (5.2).
- **Theorem B1(b):** elementary (the paper notes the $h\ge0$, $P_-$ version).
- **Corollary B2:** NEW AS FAR AS WE CAN TELL as a statement (no source states it), but close to known: the upper half follows from
  Krishnapur's statement in one line, and for $h\ge0$ so does the lower half. New: the lower half for signed $h$, and the unconditional
  upper half.
- **Corollary B3:** NEW AS FAR AS WE CAN TELL for signed continuous $h$; for $h\ge0$ its large-$c$ asymptotics follow from Ghosh–Nishry
  (5.2(d)); the disc-count analogue is KNOWN in sharper form (Ghosh–Nishry's $Z_p$).
- **Theorem B4:** NEW AS FAR AS WE CAN TELL (no rate for $\lambda\gg r^2$ in the literature, even for disc counts: Krishnapur's Theorem 1
  has an $O(m^2)$ error on one side and an $\varepsilon$-loss on the other, and Ghosh–Nishry's $O(r^2\log^2r)$ error is for fixed $p$, i.e.
  $\lambda\asymp r^2$).
- **$M_\pm$ instead of $\|h\|_\infty$:** correct and trivial once noticed; it corrects the paper's Remark.

### 5.4 What is genuinely added
(i) A complete, uniform, explicit proof of the overcrowding upper bound (Lemma U), filling the omitted half of Krishnapur's Theorem 3;
(ii) the two-circle event for signed test functions (Lemma R, Proposition L); (iii) first-order asymptotics uniform in $r\ge1$ for all
$\lambda\gg r^2$, with the one-sided constants $M_\pm$ (B1, B2); (iv) a logarithmic rate (B4); (v) the large-$c$ behaviour at $t=cr^3$ for
signed $h$ (B3). Together they answer the paper's Problem "Macroscopic and larger deviations" at first order (fixed-$c$ limits stay open).
Significance: modest. Experts would read B2 for $h\ge0$ as a corollary of Krishnapur (2006) and B3 for $h\ge0$ as a corollary of
Ghosh–Nishry (2019); the new technical content is Lemmas R and U and the uniformity.

## 6. Issues and fixes

**F1 (required, minor; Corollary B3 and ledger row 12).** As stated, B3 asserts $c^{(3)}_\pm(c)>0$ for every $c>0$ under the standing
assumption "$h$ continuous", but positivity for small $c$ is proved only for $h\in C^2_0$ (through `cor:sharp`). Either (a) add
"$h\in C^2_0$" to that clause and to row 12, or (b) keep continuous $h$ and add the following majorant argument, which I checked.
Let $h$ be continuous, $\operatorname{supp}h\subset D(0,R_0)$, $M_+>0$, $c>0$. For $s\in(0,1]$ let $h_s=h*\varphi_s$ (standard mollifier),
$\kappa_s=\|h_s-h\|_\infty\le\omega_h(s)$, and let $\chi\in C^\infty_c$ satisfy $0\le\chi\le1$, $\chi=1$ on $D(0,R_0+1)$,
$\operatorname{supp}\chi\subset D(0,R_0+2)$. Put $g=h_s+\kappa_s\chi\in C^\infty_c$. Then $g\ge h$ (on $D(0,R_0+1)$ because $\chi=1$;
outside it $h=h_s=0\le g$), $g\not\equiv0$, and $\int(g-h)\,dm\le\kappa_s\,(\pi(R_0+1)^2+\pi(R_0+2)^2)\le2\pi(R_0+2)^2\omega_h(s)$; choose $s$
with $2\pi(R_0+2)^2\omega_h(s)\le\pi c/2$. Since $n(r,h)\le n(r,g)$ pointwise, $\bar n(r,h)\le\bar n(r,g)+\frac{r^2}\pi\int(g-h)\le
\bar n(r,g)+\frac c2r^2$, so $\{\bar n(r,h)>cr^2\}\subset\{\bar n(r,g)>\frac c2r^2\}$. Corollary `cor:sharp` for $g$ (real, $C^2_0$,
$\not\equiv0$, so $A_+(g)=\max(-\Delta g)>0$ by Lemma `lem:Apos`), with $\lambda=\frac c2r^2\ge\lambda_1(g,\delta)$ for large $r$, gives
$c^{(3)}_+(c;h)\ge2c/A_+(g)>0$. For the lower tail apply this to $-h$.

**F3 (required for any write-up; wording).** Replace the novelty sentences of §7.2 ("gives the exact first-order asymptotics …
unconditionally") and §7.5 ("the conclusions B1–B4 are not in the literature") by an attribution along the lines of §5.2: the upper half
of B2 is immediate from the statement of Krishnapur's Theorem 3, whose proof of that half is omitted; for $h\ge0$ the lower half of B2
also follows from that theorem, and the large-$c$ asymptotics of B3 from Ghosh–Nishry's Theorem `thm:very_large_fluct` with the tail form
of its upper bound; the new contributions are Lemma U (complete and uniform), Lemma R for signed $h$, uniformity in $r\ge1$, and B4. When
integrating into the paper, also amend Remark `rem:krishnapur` ("Krishnapur proved"): the proof of the upper bound is omitted in the source.

**O2 (optional).** §0: "the lower bound for the probability is proved" → "is proved, up to a slip in the domination inequality
($|a_m|\ge m$ must be replaced by $|a_m|\ge2m$), which does not affect the result".

**O3 (cosmetic).** Lemma U, Step 5: only $\log L\ge0$ is needed for $B_\varepsilon m^2\log L\ge(1-2\varepsilon)m^2\log L$. Theorem B1(c): the
proof gives the lower ratio $1-4\eta$ rather than $1-3\eta$ (immaterial for the $o(1)$ statement).

**O4 (optional).** §7.3: replace "this describes the whole $t=cr^3$ regime up to …" by "this describes the regime $t=cr^3$ for small and
for large $c$; for intermediate $c$ only $0<c^{(3)}_\pm(c)\le C^{(3)}_\pm(c)<\infty$ is known, and the existence of the limit is open".

**Side note (outside the audited file).** The acknowledgments sentence of `paper/gef-deviations/main.tex` (line 751) names products,
which the writing rule of `targets/ROLES.md` forbids; the coordinator may want to neutralise it.

## 7. Overall verdict and recommendation

- **Correctness.** No fatal error. Every inequality of §§2–5 was re-derived and every constant recomputed; the constructor's scripts
  reproduce byte for byte; the independent checks (exact bookkeeping for Lemma U, worst-case Rouché ratio, exact probabilities of the
  Lemma R event, consistency of the two bounds, agreement with Ghosh–Nishry's $Z_p$ to second order) all agree. Lemma R, Proposition L,
  Lemma U, Corollary U′, Theorems B1 and B4, Corollary B2: **VALID**. Corollary B3: **VALID WITH FIXES** (F1). The uniformity in $r\ge1$
  in B1 and B4 is genuinely proved: all thresholds depend only on $h$ and $\eta$.
- **Krishnapur's Theorem 3.** Correctly quoted. The proof of its upper half is omitted (arXiv text and thesis), and the proof of its lower
  half contains a fixable slip. Replacing $\|h\|_\infty$ by $M_\pm$ is justified. Constructor_B depends on neither proof.
- **Novelty.** New as far as we can tell as stated, but close to known for nonnegative $h$: B2 ($h\ge0$) is a short corollary of
  Krishnapur's statement and B3 ($h\ge0$) of Ghosh–Nishry's. The genuinely new content is Lemma U (a complete, uniform proof of the
  overcrowding upper bound), the two-circle event for signed $h$, the uniformity in $r$, and the rate B4. Significance: modest.
- **Recommendation.** Do not mark the results "proved" before the blind reconstruction required by `targets/ROLES.md` (I did not read
  `blind_reconstruction_B.md`). Then integrate them into `paper/gef-deviations/` as a new section replacing Remark `rem:krishnapur`, with
  F1 and F3 applied; update the Problem "Macroscopic and larger deviations" (answered at first order for $t\gg r^3$ and for $t=cr^3$ as
  $c\to\infty$; fixed-$c$ limits open); and credit Krishnapur and Ghosh–Nishry as in §5.2. Not a standalone paper.
