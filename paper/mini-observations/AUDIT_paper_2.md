# Audit of `paper/mini-observations/main.tex`, "Four remarks on questions of F. Nazarov and coauthors" (Auditor #2)

## Verdict: PASS WITH MINOR REVISIONS

Every proof is correct. I checked each one line by line by hand and backed every section with high-precision numerics (Section 1 below). All quotations match their sources. All 19 references check out. The writing rules are met, and a temporary copy compiles cleanly. None of the requested revisions affects a stated result.

**Required minor revisions**

1. **Status of the separated bump conjecture.** This concerns §1, "Scope and novelty" (lines 216–221: "The question that remains open … is the separated bump conjecture"), and the Introduction (lines 72–74).
   - The preprint Y. Zhou, *The Separated Orlicz Bump Theorem in $L^2$*, arXiv:2610.35949 (v1 24 Oct 2026, v2 8 Nov 2026) announces a proof of exactly this statement in $L^2$.
   - Its Theorem 2.5 covers operators given by Carleson sequences, which include sparse operators. The hypotheses are $\sup\|u\|_{L^{\Phi_1}}\langle v\rangle<\infty$ and $\sup\langle u\rangle\|v\|_{L^{\Phi_2}}<\infty$ with $\int^\infty dt/\Phi_i<\infty$. It additionally assumes the $\Phi_i$ are doubling and that $\Phi_i(t)/(t\log t)$ is increasing.
   - Its §8 sketches how to remove both extra assumptions. Its Remark 7.2 transfers the result to all Calderón–Zygmund operators via Lerner's sparse domination.
   - The preprint is unrefereed and I did not check its proof. Still, the note postdates it, so it should cite it and qualify "remains open", e.g. "open in the published literature; a recent preprint [Zho26] announces a proof in $L^2$".
   - The abstract's "the separated bump conjecture is not affected" stays correct.
   - Supporting the note's reading of what NRTV "presumably had in mind": right after the quoted question, the NRTV source contains a commented-out draft of the two-condition separated question (P077 `main.tex` lines 1356–1365).
2. **Abstract, item (4) (lines 58–60).** "the uniformly bounded version remains open" is too broad. For $k\ge0$, Proposition 4.2 ($f_k=z^k$) is a uniformly bounded counterexample in Bohr's sense. Write "the uniformly bounded version with $k\in\mathbb Z$ remains open", as §4 "Scope and novelty" correctly does (line 652).
3. **One-sided Weyl/Besicovitch claim (§4, lines 509–512).** The text says "negative for both index sets … for the weaker notions of Weyl and Besicovitch (Proposition 4.5)". However:
   - Weyl and Besicovitch almost periodicity are defined only for sequences on $\mathbb Z$ (lines 519–527).
   - Proposition 4.5 is stated only for $k\in\mathbb Z$.

   Either define the one-sided notions or restrict the claim to $k\in\mathbb Z$. A natural definition is restriction of a two-sided W/B almost periodic sequence, which is how the note defines one-sided Bohr almost periodicity. One added sentence then suffices: the proof already gives $\sum_{k=1}^K|f_k'(0)|\ge(\log_2K-3)K$, so every extension to $\mathbb Z$ has infinite $B$-seminorm, and Lemma 4.1(c) applies.
4. **The Pérez remark (§1, "Scope and novelty", lines 213–216).** The sentence "for the maximal operator alone a single bump does suffice [Pér95]" is true only with the bump on $w$, i.e. $\sup_I\langle v\rangle_I\|w\|_{L^\Phi(I)}<\infty$.
   - NRTV say this themselves right after the quoted question ("with the bump on the 'wrong' side", P077 lines 1345–1353).
   - With the bump on $v$, as in the question, the maximal operator also fails, already in the example of Proposition 1.1: $v^{1/2}\mathcal M(w^{1/2}\mathbf 1_{[0,1]})=v^{-1/2}\notin L^2(\mathbb R)$.
   - Please name the side. It would also strengthen the "folklore" assessment to say that the example is the maximal-function obstruction carried over to $H$ through the common $1/x$ tail.

**Optional / cosmetic**

5. §2 Conventions (line 256): "let $u$ be a real polynomial" → "let $u=\operatorname{Re}P$ with $P$ a polynomial with real coefficients". This makes $u$ harmonic on $\mathbb C$ with $\mu=0$. Also, $\min\{c/4,1/4\}=c/4$ because $c<1$. The argument itself is correct.
6. §3 (line 403): "The abstract of the poster reads:" → "begins:". Only the abstract's first sentence is quoted.
7. §4 "Scope and novelty" (line 656): "for bounded $f_k$ one has $f_k(0)=\int_{\mathbb T}f_k\,dm$". The identity holds for every $f_k\in A(\mathbb D)$. The uniform bound matters only for reading $(f_k(0))_k$ as an average of the sequences $(f_k(\zeta))_k$.
8. Remark 4.6 (line 643): "unavoidable with small arcs" is vague. Suggested wording: "unavoidable for any $\varphi_l\in A(\mathbb D)$ with $|\varphi_l|\le e^{-l}$ off $J_l$ and $|\varphi_l(0)|\ge1$". The displayed Jensen bound gives $\|\varphi_l\|_\infty\ge e^{l}$ once $m(J_l)\le 1/2$.
9. The Introduction (line 67: "Each section … answers, in part, a question") conflicts with §3 (line 485: "complements the question rather than answers it"). Harmonize, e.g. "concerns a question".
10. The BNS quote (lines 237–238) has `\big\vert` where the source has `\Big\vert`, while the Introduction promises only macro expansion. Trivial.
11. Line 503, "formulas are plain text in the original": on the archived page they are HTML (bold, `<sub>`). "not typeset in TeX" would be more accurate. Trivial.

---

## 0. Sources used; constraints observed

- **Read:**
  - `main.tex` (in full) and a freshly compiled copy of the PDF.
  - Cited sources in `/workspace/data/src/`: P077 (NRTV), P026 (BNS) and P107 (IJN), plus metadata in `/workspace/data/master_list.json`.
  - The archived IJN poster (web.archive.org, 11 Aug 2015) and Nazarov's archived "Unsolved problems" page (16 Jun 2010; both the frameset and `unsolvedbody.html`).
  - arXiv texts of IZ, Zb, PL and NRV; the CUP paper (for the quoted sentence).
  - A literature search on each "open" claim. That search is how I found arXiv:2610.35949.
- **Not read:** `AUDIT_paper_1.md` and `/workspace/targets/`.
- **Writes:** no git write commands were run. In the repository I wrote only this file. Scratch work is under `/tmp/audit2_checks/` (scripts and their `*.out` outputs) and `/tmp/audit2_compile/` (the compiled copy).
- **Mapping to the task's labels:** O1 = §1, O2′ = Theorem 2.2, O4 = §3 (Proposition 3.1), O5 = §4. Numbering below follows the compiled PDF.

## 1. Proofs: line-by-line check plus numerics

### §1 Bumping only one weight (Proposition 1.1, Remarks 1.2–1.4): correct

**Hand check.**

- $0<t_\Phi<\infty$ follows from convexity, $\Phi(0)=0$ and $\Phi\not\equiv0$.
- $\mathcal M w$: the case analysis $a\ge1$, $0\le a<1$ (the step $(1-a)/(x-a)\le 1/x\iff a(x-1)\ge0$), and $a<0$ is correct. Equality is attained at $I=[0,x]$, so $v=\max\{1,x,1-x\}$.
- (i): $\langle w\rangle_I\le\inf_I\mathcal Mw$ gives $\langle w\rangle_I\|v\|_{L^\infty(I)}\le1$. The Orlicz step $\|v\|_{L^\Phi(I)}\le\|v\|_{L^\infty(I)}/t_\Phi$ is correct.
- (ii):
  - $H\mathbf 1_{[0,1]}(x)=\pi^{-1}\log\frac{x}{x-1}\ge(\pi x)^{-1}$, so $\int_2^\infty x\cdot(\pi x)^{-2}\,dx=\infty$.
  - $\int Af\,g_N=\int_2^N H\mathbf 1_{[0,1]}\ge\pi^{-1}\log(N/2)$ and $\|g_N\|_2=\log^{1/2}(N/2)$. Both are correct, and the supports $[0,1]$ and $[2,N]$ are separated.
- Remark 1.2: for $|x|\ge2\sqrt d$, a cube containing $x$ and meeting $Q_0$ has side $\ge(|x|-\sqrt d)/\sqrt d\ge|x|/(2\sqrt d)$. On the cone, $x_1-y_1\ge|x|/2-1\ge|x|/4$ (using $|x|\ge4$) and $|x-y|\le2|x|$. Hence $R_1\mathbf 1_{Q_0}\ge c_d2^{-d-3}|x|^{-d}$ and $\int_\Gamma|x|^{-d}=\infty$. Correct.
- Remark 1.3: $v_\delta=x/\delta$ on $[2\delta,1]$ and $H\mathbf 1_{[0,\delta]}\ge\delta/(\pi x)$, giving the stated lower bound $\pi^{-2}\log\frac1{2\delta}$. Correct.
- Remark 1.4:
  - The one-tailed Poisson necessary condition follows from $|H(w\mathbf 1_I)(x)|\ge w(I)/(\pi(|I|+\operatorname{dist}(x,I)))$, since the kernel has constant sign off $I$.
  - The duality formula follows from $H^*=-H$ and the substitution $h=v^{1/2}g$.
  - For $h=\mathbf 1_{[2,N]}$: $\min_{[0,1]}|Hh|=\pi^{-1}\log(N/2)$ (attained at $x=0$) and $\int|h|^2\mathcal Mw=\log(N/2)$.
  - The comparison with Pérez's $M^{[p]+1}$ theorem is stated as "consistent", which is accurate.

**Numerics** (`sec1.py`).

- Brute-force $\mathcal Mw$ equals $1/v$ exactly on the test points.
- Over random intervals, $\sup_I\langle w\rangle_I\|v\|_{L^\infty(I)}=1$.
- The Orlicz supremum equals $1/t_\Phi$ exactly for $\Phi=t^2$ (1.0000), $t\log(e+t)$ (1.2568) and $e^t-1$ (1.4427), so the bound in (i) is sharp.

Bilinear-form growth in O1:

| $N$ | $\langle Af,g_N\rangle$ | $\pi^{-1}\log(N/2)$ | $\langle Af,g_N\rangle/(\|f\|\|g_N\|)$ | $\pi^{-1}\sqrt{\log(N/2)}$ |
|---|---|---|---|---|
| $10$ | 0.5935 | 0.5123 | 0.4678 | 0.4038 |
| $10^2$ | 1.3413 | 1.2452 | 0.6782 | 0.6296 |
| $10^4$ | 2.8088 | 2.7111 | 0.9624 | 0.9290 |
| $10^8$ | 5.7405 | 5.6428 | 1.3634 | 1.3402 |

(The quadrature value 5.740523475 at $N=10^8$ agrees with the closed form to all printed digits.)

- $\int_2^X v|H\mathbf 1_{[0,1]}|^2$ grows like $\log X$: 0.463, 0.931 and 1.864, against lower bounds 0.396, 0.863 and 1.796.
- Remark 1.3: for $\delta=0.2$, $10^{-2}$ and $10^{-6}$ the tested quotient is 0.109, 0.463 and 1.397, against $\pi^{-2}\log\frac1{2\delta}=$ 0.070, 0.396 and 1.330.
- Remark 1.2 inequalities, sampled for $d=2,3$:
  - kernel ratio: minimum 10.4 and 20.5 (must be $\ge1$);
  - cube-side ratio: minimum 1.21 and 1.55 (must be $\ge1$).

### §2 Sublevel sets (Proposition 2.1, Theorem 2.2, (2.2), Corollary 2.3, Remarks 2.4–2.5): correct

**Hand check.**

- Proposition 2.1:
  - The level-set length is $1-\sqrt{1-e^{-2t}}$.
  - The ratio formula is $(1+a)^c/(1+\sqrt{1-(1-a^2)^c})$.
  - Concavity and Bernoulli give $(1+a)^c\le1+ca<1+\sqrt c\,a$ and $\sqrt{1-(1-a^2)^c}\ge\sqrt c\,a$, so the ratio is $<1$.
  - As $a\to1$ the limit is $2^{c-1}$.
- Theorem 2.2:
  - $u_m'=(2m-x)/(x(2-x))$ and $u_m(2m)=0$ (the $H(m)$ terms cancel exactly).
  - $u_m\ge u_m(1)=H(m)-\log2>-t$ on $[2m,1]$ for $t>\log2$, so $\{u_m\le-t\}=[0,x_t]$ with $x_t<2m$.
  - The two-sided bound on $(0,2m]$ uses $\log(2-2m)\le\log(2-x)\le\log2$ and $(1-m)\log\frac1{1-m}\le m$. This gives (2.2).
  - The ratio is $\le e\cdot e^{-(1-c)A/m}$, and $A/m\ge\log\frac1m+(1-m)-\log2\ge\log\frac1{2m}$.
  - $\delta>(\log 2)/c$ ensures that both $c\delta$ and $\delta$ exceed $\log2$.
- Corollary 2.3:
  - $0\le A\le H(m)\le\log 2$.
  - $|E|\le e^{1-\delta_c/m}\to0$.
  - $\log(1/|E|)\le(\delta_c+\log2)/m$, by the lower bound in (2.2).
- Remark 2.4 is heuristic and consistent with the computations.
- Remark 2.5:
  - The comparison lemma is recalled faithfully (BNS `main.tex` lines 357–371).
  - $u_{1/n}=\frac1n\log(|P|/\|P\|_{[0,1]})$ with $P=z(2-z)^{n-1}$ holds because $\max_{[0,1]}u_m=0$.
  - $|\mathcal E_Q(\delta)|=2|\{u_{1/n}\le-\delta\}|$.
  - The constant $e(4/n)^{1-t}=2\cdot e(2/n)^{1-t}\cdot2^{-t}$ is correct.
- Conventions: the harmonic-summand example is correct. On $[2\varepsilon,1]$, $u>-3c/4>-c$; on $[0,\varepsilon]$, $u<-5/4$. Hence $|E|\ge\varepsilon\ge|\{u\le-c\}|/2$. (See item 5 for wording.)

**Numerics** (`sec2.py` and `sec2c.py`; mpmath at 60 digits, bisection in $\log x$ bracketed by (2.2)).

- Proposition 2.1:
  - The closed form matches grid measurements.
  - The maximum of the ratio over a $(c,\delta)$ grid is $0.99930<1$.
  - At $\delta=200$ the ratio equals $2^{c-1}$ to 10 digits for $c\in\{0.05,0.3,0.5,0.9,0.99\}$.
- Theorem 2.2 (the level-set ratio in O2′):
  - Tested $c\in\{0.1,0.5,0.9\}$, $m\in\{0.5,0.1,10^{-2},10^{-3},10^{-5}\}$ and $\delta\in\{2(\log2)/c,\,50\}$; $|E|$ went down to $10^{-2171478}$.
  - There were 0 violations of (2.1).
  - The ratio $x_{c\delta}/x_\delta^c$ is essentially independent of $\delta$ and tends to $(2m/e)^{1-c}$. For example:

| $c$ | $m$ | ratio | bound $e(2m)^{1-c}$ |
|---|---|---|---|
| 0.1 | $10^{-5}$ | $2.399\cdot10^{-5}$ | $1.604\cdot10^{-4}$ |
| 0.5 | $10^{-5}$ | $2.712\cdot10^{-3}$ | $1.216\cdot10^{-2}$ |
| 0.9 | $10^{-5}$ | 0.3067 | 0.9213 |

  So (2.1) is sharp up to the factor $e^{2-c}$, and the claimed failure of every $\kappa(c)|E|^c$ is confirmed.
- Shape claims: $\max u_m=0$ at $x=2m$; $\min_{[2m,1]}u_m\ge-\log2$; sublevel sets are initial intervals; 0 violations of (2.2).
- Corollary 2.3 holds in all tested cases ($c=0.3, 0.7$; $m=10^{-1},10^{-3},10^{-6}$).
- Remark 2.5:
  - The polynomial identity holds to $10^{-60}$ for $n=2,3,7,50$.
  - The inequality $|\mathcal E_Q(t\delta)|\le e(4/n)^{1-t}|\mathcal E_Q(\delta)|^t$ was checked with exact level sets for $n\le10^5$, $t\in\{0.2,0.5,0.8\}$ and $\delta$ from $1.01(\log2)/t$ to 40. The worst ratio was 0.330.
  - $|\mathcal E_Q(\delta)|\le2e^{1-n\delta}$ held throughout.

### §3 Lerner's inequality at $p=n/(n-2)$ (Proposition 3.1, Remark 3.2): correct (the O4 computation)

**Hand check.**

- Step 0 is Newton's theorem (sphere means of $|y|^{2-n}$ equal $\min\{|x|^{2-n},s^{2-n}\}$), integrated over $s$; taking the minimum with 1 preserves the inequality.
- Step 1: $f_R\le M_0f_R\le M_0u\le u$ and $\|f_R\|_1\le\sigma_{n-1}R^2/2$.
- Step 2:
  - On $B(0,1)$: $1-(1-y)^p\le py$.
  - On $1\le|x|<R$: $u^p-(u-R^{2-n})^p=R^{-n}s^{-n}(1-(1-s^{n-2})^p)\le pR^{-n}s^{-2}$.
  - Polar integration gives $\sigma_{n-1}\int_{1/R}^1ps^{n-3}\,ds\le p\sigma_{n-1}/(n-2)$.
- Step 3: $\int_{R\le|x|<2R}|x|^{-n}=\sigma_{n-1}\log2$.
- Step 4:
  - $r\ge|x|-R\ge|x|/2$ gives $M_0f_R\le n2^{n-1}R^2|x|^{-n}$.
  - The exponent is $-np+n-1=-2p-1$, and the result is $(n2^{n-3})^p\sigma_{n-1}/(2p)$.
- Step 5: $f_R\ge(1-2^{2-n})|x|^{2-n}$ on $1\le|x|\le R/2$, so $\|f_R\|_p^p\ge(1-2^{2-n})^p\sigma_{n-1}\log(R/2)$.
- Remark 3.2: all the quantities scale like $R^{n-(n-2)p}$. Correct.

**Numerics** (`sec3.py` and `sec3b.py`). These use exact ball averages of radial functions in $\mathbb R^3$, computed by a 1-D radial reduction with piecewise Gauss–Legendre quadrature.

- Step 0: $\max\,\mathrm{avg}_{B(x,r)}u/u(x)=1+1.4\cdot10^{-13}$ for $r\ge10^{-3}|x|$. Without this restriction the value is $1+6\cdot10^{-8}$, which is cancellation noise at tiny radii.
- For $n=3$, $p=3$: $K_3'=115.52$ and $K_3=73.55$.

| $R$ | $\|f_R\|_3^3$ | $\|M_0f_R\|_3^3$ | difference | ratio | bound $1+K_3/\log(R/2)$ |
|---|---|---|---|---|---|
| 10 | 12.536 | 12.605 | 0.069 | 1.00548 | 46.7 |
| $10^2$ | 39.271 | 39.351 | 0.080 | 1.00203 | 19.8 |
| $10^3$ | 67.981 | 68.061 | 0.080 | 1.00117 | 12.8 |
| $10^4$ | 96.894 | 96.974 | 0.080 | 1.00083 | 9.6 |

  The difference stays bounded (as Steps 2–4 predict), and the ratio tends to 1 like $1/\log R$.
- Remark 3.2 ($n=3$, $p=2$): the ratio stabilizes near 1.088 and $\|f_R\|_2^2\propto R$, confirming that the truncation gives no information in the range asked about.

### §4 Almost periodicity at the centre (Lemma 4.1 – Remark 4.6): correct (the O5 claims)

**Hand check.**

- Lemma 4.1:
  - (a) is immediate.
  - (b): Dirichlet's theorem gives $q\le N^J$ with $|e^{i\lambda_jq}-1|\le2\pi/N$, and a $3\cdot\varepsilon/3$ argument follows. For the three sequences, $|a_q-a_0|=1$ for every $q\ge1$.
  - (c): $\|a-P\|_B\ge\|a\|_B-\sup|P|$.
  - The remark that $(1-\delta_{k0})_{k\in\mathbb Z}$ is Weyl/Besicovitch almost periodic is correct.
- Proposition 4.2 is correct (but see item 2 regarding the abstract).
- Lemma 4.3:
  - $h=-\beta+(\beta+s)\psi/\int\psi$ has mean $s$ and equals $-\beta$ off $J$.
  - Smoothness gives $\sum|\hat h(n)|<\infty$, so $F\in A(\mathbb D)$, $\operatorname{Re}F=h$ on $\mathbb T$, and $\varphi(0)=e^{\hat h(0)}=e^s$.
- Theorem 4.4:
  - The arcs $J_l$ are pairwise disjoint.
  - $S_M$ is $2^M$-periodic because $\nu(k+2^Mj)=\nu(k)$ when $2^M\nmid k$.
  - For $2^M\mid k\ne0$ and $M\ge l_0$: $\zeta\notin J_{\nu(k)+1}$, so the error is $\le e^{-M-1}$.
  - $f_k(0)=1-\delta_{k0}$, which is not almost periodic by Lemma 4.1(b).
- Proposition 4.5:
  - The count $\#\{k\le K:\nu(k)=j\}\ge K/2^{j+1}-1$ gives $\sum_{k\le K}2^{\nu(k)+1}\ge(J+1)K-2^{J+2}\ge(J-1)K\ge(\log_2K-3)K$.
  - By symmetry $\nu(-k)=\nu(k)$, so the two-sided averages tend to infinity.
  - Limit-periodicity transfers from Theorem 4.4 unchanged.
- Remark 4.6: the Jensen computation is correct.
- The harmonic example in "Scope and novelty" is correct: $(\zeta^k)_{k\in\mathbb Z}$ is almost periodic while $f_k(0)=\delta_{k0}$.

**Numerics** (`sec4.py`).

- Lemma 4.3, implemented via FFT on a log scale with $\beta=l$, $s=0$ and the arcs $J_l$ of Theorem 4.4, for $l=1,\dots,4$:
  - $\max|\operatorname{Re}F-h|<7.3\cdot10^{-12}$;
  - $|\log|\varphi_l|+l|<3.7\cdot10^{-12}$ off $J_l$;
  - $|F(0)|\le1.2\cdot10^{-16}$.
- The Jensen bound of Remark 4.6 holds: $\log\|\varphi_l\|_\infty=$ 64.5, 521.8, 3140 and 16759, against lower bounds 24.1, 199.1, 1203 and 6430.
- With $s=l\log2$: $\varphi_3'(0)=8.000000$.
- Theorem 4.4 combinatorics: 0 violations. The limit-periodic error $\sup_k|f_k(\zeta)-S_M(k)|$ equals $e^{-M-1}$ (attained) for several $\zeta$, including one with $\zeta\in J_2$ and $l_0=2$.
- Proposition 4.5:
  - $\min_{2\le K\le2^{20}}\big[\sum_{k\le K}2^{\nu(k)+1}-(\log_2K-3)K\big]=10>0$.
  - The two-sided averages are 4.38, 10.12 and 22.00 at $K=10$, $10^3$ and $2^{20}$, tending to infinity (for $K=2^n$ the average is close to $n+2$).

## 2. Questions quoted verbatim: all correct

- **NRTV §5.1:** matches P077 `main.tex` lines 1339–1343, identical up to expansion of the private macros `\ci`, `\cz` (whitespace-normalized programmatic diff). The original's slips are preserved ("natural in our opinion)", "in$L^2$"). The surrounding paraphrase of Koosis's theorem is accurate.
- **BNS §6.2:** matches P026 `main.tex` lines 732–753, identical up to whitespace, font commands and `\Big`→`\big` (programmatic diff; see item 10).
- **IJN poster:** checked against the archived PDF of 11 Aug 2015: the abstract's first sentence (including the $A(p,n)$/$A(n,p)$ slip), "Note that $M_0f$ is the usual centered maximal function operator.", Remark 1, and the "Conclusions and Questions" panel.
- **Nazarov's page:** the opening sentence and problem 3 match the archived page of 16 Jun 2010 word for word.
- **CUP:** "any condition must also be sufficient for the dual inequality" matches CUP §1.2.

## 3. Scope and novelty statements

- §1: "answers the question in the form in which it is stated, and nothing more" and "folklore" are honest. The interpretation via the separated bump conjecture is well supported (NRV §1.2; the commented-out draft in the NRTV source). The "remains open" claim needs qualification (item 1), and the Pérez sentence needs the side named (item 4).
- §2: the restriction to potentials plus constants is justified by the harmonic-summand example. The note correctly says that $|E|^{c+\epsilon}$ is untouched and consistent with Corollary 2.3. "As far as we know … not proved" is appropriately hedged; my search found no later result.
- §3: "complements the question rather than answers it" is accurate. The status of the first two parts (IZ, PL, Zb) is correct. "Full range open as far as we know" agrees with the literature; my search found no later result.
- §4: "These answers exploit two gaps in the formulation" is honest. The abstract's wording on what remains open needs fixing (item 2), and so does the one-sided Weyl/Besicovitch claim (item 3).

## 4. Citations: all 19 entries check out

| Key | Check |
|---|---|
| Bes | Cambridge 1932; the Dover reprint is dated 1954 or 1955 in different catalogues. Fine. |
| BNS | Math. Scand. 95 (2004), no. 1, 44–58; arXiv:math/0301217. The "comparison lemma" is in §3 and the quote is in §6.2. OK. |
| CRV | Adv. Math. 255 (2014), 706–729; arXiv:1112.0676. OK. |
| CUP | Ann. SNS Pisa (5) 1 (2002), no. 4, 821–849; the quoted sentence is in §1.2. OK. |
| IJN | IMRN 2017, no. 8, 2464–2479; arXiv:1602.05895. The §1.1 remark on strict inequality via Korry et al. is correctly cited. OK. |
| IJNp | The archived URL (timestamp 20150811005626) resolves to the poster. OK. |
| IZ | C. R. Math. 357 (2019), no. 4, 339–344; arXiv:1807.04399. OK. |
| Koo | C. R. Acad. Sci. Paris 291 (1980), A255–A257. OK. |
| Kor | Collect. Math. 52 (2001), no. 3, 289–294. OK. |
| Ler10 | J. Anal. Math. 112 (2010), 329–349. OK. |
| Ler22 | Proc. AMS 150 (2022), no. 3, 1197–1208. It says the conjecture "is still open" (as of 2022). OK. |
| MS | Ann. Acad. Sci. Fenn. Math. 31 (2006), no. 1, 39–46. OK. |
| Naz | The archived URL (timestamp 20100616231409) shows the list of problems. OK. |
| NRTV | J. Anal. Math. 121 (2013), 255–277; arXiv:1202.2406. OK. |
| NRV | arXiv:1306.2653; the one-sided bumping problem is in §1.2. OK. |
| Pér94 | J. London Math. Soc. (2) 49 (1994), no. 2, 296–308. OK. |
| Pér95 | Proc. LMS (3) 71 (1995), no. 1, 135–157. OK. |
| PL | J. Math. Anal. Appl. 486 (2020), no. 2, 123928; arXiv:1908.08425. OK. |
| Zb | J. Geom. Anal. 31 (2021), no. 1, 817–824; arXiv:1908.08487. OK. |

Missing: Zhou, arXiv:2610.35949 (item 1).

## 5. Writing rules: satisfied

- `\author{Paata Ivanisvili}` is the only author.
- `pdfauthor={Paata Ivanisvili}`, with empty creator and producer fields.
- There is no address, e-mail or `\thanks`.
- A case-insensitive scan of the source and of the PDF text for company and product names finds only the final acknowledgment line, "This work was done with Grok Bot and Cursor agents." (line 662).

## 6. Compilation: clean

I ran `cp -r` to `/tmp/audit2_compile` and then `latexmk -pdf`. The build succeeded: 9 pages, 0 LaTeX warnings, no undefined references or citations, and no overfull or underfull boxes. The PDF metadata has title "Four remarks on questions of F. Nazarov and coauthors" and author "Paata Ivanisvili". The extracted text of the rebuilt PDF is identical to that of the shipped `main.pdf`. All labels resolve to the numbering used above (Proposition 1.1, Remarks 1.2–1.4; Proposition 2.1, Theorem 2.2, (2.1)–(2.2), Corollary 2.3, Remarks 2.4–2.5; Proposition 3.1, Remark 3.2; Lemma 4.1, Proposition 4.2, Lemma 4.3, Theorem 4.4, Proposition 4.5, Remark 4.6).

---

## Re-review of revised version

### Final verdict: PASS

All four of my required changes are correctly made. I found no new error, and a temporary copy compiles cleanly. All seven of my optional points were adopted as well. Line numbers below refer to the revised `main.tex`.

**What I compared.** I read `REVISIONS.md` and diffed the revised `main.tex` against the version I audited (my unmodified copy in `/tmp/audit2_compile/main.tex`). The diff has 11 hunks, and I checked every changed line. As before, I did not read `/workspace/targets/` or `AUDIT_paper_1.md`, ran no git write commands, and wrote nothing in the repository except this section.

### My four required changes

1. **Status of the separated bump conjecture: addressed correctly.**
   - §1 (lines 229–237) now says the conjecture "is open in the refereed literature". It quotes Lerner [Ler22], "This conjecture is still open.", which I confirmed verbatim in the text of Lerner's paper (§6.3).
   - It cites [Zho] = arXiv:2610.35949 as an unrefereed preprint that claims a proof in $L^2$ for a class of doubling Young functions, first for sparse operators and then, through sparse domination, for Calderón–Zygmund operators. It adds that the preprint outlines how to remove the doubling assumption, and says "we have not checked it". This matches the preprint's Theorem 2.5, Remark 7.2 and §8.
   - The Introduction now says the intended problems are "untouched by our examples" instead of "remains open".
   - The new bibliography entry is correct, and `\cite{Zho}` resolves.
2. **Abstract item (4): addressed correctly.** It now reads "the version with $k\in\mathbb Z$ and uniformly bounded $f_k$ remains open". Introduction item (4) adds "when the $f_k$ are not required to be uniformly bounded".
3. **One-sided Weyl/Besicovitch notions: addressed correctly.**
   - **Definitions (lines 548–550).** One-sided Weyl/Besicovitch almost periodicity is now defined as the restriction of a two-sided sequence, mirroring the Bohr definition.
   - **Proposition 4.5 statement.** It now covers both index sets: every $b$ on $\mathbb Z$ with $b_k=f_k'(0)$ for $k\ge1$ has $\|b\|_B=\infty$.
   - **Proposition 4.5 proof (lines 663–667).** It derives $\|b\|_B\ge\limsup_K(\log_2K-3)K/(2K+1)=\infty$ and applies Lemma 4.1(c) to every extension. It also notes, correctly, that the one-sided means diverge too.
   - **§4 "The question" and "Scope and novelty".** These now state exactly what is covered: with a uniform bound, only $k\ge0$ with Bohr's notion is answered (Proposition 4.2). They state as open, hedged with "as far as we know", the bounded case $k\in\mathbb Z$ and the bounded case $k\ge0$ for Weyl/Besicovitch.
   - **Check of the statement.** Proposition 4.5's claim for $k\ge0$ in Bohr's sense is right: it follows because Besicovitch fails and Bohr implies Besicovitch.
4. **The Pérez remark: addressed correctly.**
   - §1 (lines 214–227) now places the bump on $w$, i.e. $\sup_I\langle v\rangle_I\|w\|_{L^\Phi(I)}<\infty$ with $\int^\infty dt/\Phi<\infty$, "as recalled in [NRTV, §5.1]". This matches P077 lines 1345–1353.
   - A new display shows that the maximal operator also fails for the pair of Proposition 1.1: $v^{1/2}\mathcal M(w^{1/2}\mathbf 1_{[0,1]})=v^{1/2}\mathcal Mw=v^{-1/2}$, and $\int v^{-1}=\int\mathcal Mw=\infty$. This is correct.
   - The sentence about the common $1/x$ tail of $\mathcal Mw$ and $\pi H\mathbf 1_{[0,1]}$ is also correct: $\mathcal Mw=1/x$ and $\pi H\mathbf 1_{[0,1]}=\log\frac{x}{x-1}\sim1/x$ for $x\ge1$.

### Search for new errors: none found

**Hand checks.**
- §2 Conventions: the example is now $u=\operatorname{Re}P$ with $|P-g|<c/4$. With this tolerance, $P<-c/4<0$ on $[0,1]$, $P<-5/4$ on $[0,\varepsilon]$, and $P>-3c/4>-c$ on $[2\varepsilon,1]$, so the claims hold.
- The new sentence that all examples have $\mu(\mathbb C)=1$ is true of Proposition 2.1, Theorem 2.2 and Remark 2.5.
- Remark 4.6 now displays the Jensen chain with $|\varphi_l|\le e^{-l}$ off $J_l$ and $|\varphi_l(0)|\ge1$. The step "$\log\|\varphi_l\|_\infty\ge l$ once $m(J_l)\le\frac12$" is correct, and so is "$m(J_l)\to0$".
- §4 "Scope and novelty" now says the mean-value identity holds for every $f_k\in A(\mathbb D)$. Correct.
- The verbatim-policy sentence, `\Big\vert`, "begins:" and the HTML remark are all accurate.

**Numerical checks** (`/tmp/audit2_checks/rereview.py`, output in `rereview.out`).
- The harmonic-summand example, using Chebyshev polynomials with real coefficients, for $(c,\varepsilon)=(0.5,0.02)$, $(0.9,0.01)$ and $(0.1,0.02)$:
  - $\max|P-g|<c/4$ and $\max_{[0,1]}P<0$;
  - $|E|\ge\varepsilon$ and $|\{u\le-c\}|\le2\varepsilon$ in all three cases.
- Proposition 4.5:
  - $\min_{2\le K\le2^{20}}[\sum_{k=1}^K2^{\nu(k)+1}-(\log_2K-3)K]=10$;
  - the lower bound for $\|b\|_B$ from the terms $k\ge1$ alone reaches 11.0 at $K=2^{20}$ (it tends to infinity);
  - the one-sided averages are 4.18, 10.11 and 22.00 at $K=10$, $10^3$ and $2^{20}$.
- Remark 4.6: $l(1-m(J_l))/m(J_l)\ge l$ for $l=1,\dots,5$.

**Optional wording nits (non-blocking).**
- Zhou's §8 removes both the doubling assumption and the monotonicity assumption on $\Phi(t)/(t\log t)$; the note mentions only doubling.
- In §2 Conventions, "such $u$ satisfy the hypotheses of the second paragraph" refers to the class of $u$; the condition $u\le0$ on $[0,1]$ is imposed separately in the definition of admissibility, which follows.

The author's decision not to cite the commented-out NRTV draft is reasonable. I had offered it only as supporting evidence, not as a required change.

### Compilation of a temporary copy

I copied the file to `/tmp/audit2_rereview` and ran `latexmk -pdf`.
- **Build:** exit code 0, 9 pages, 0 LaTeX warnings, no errors, no undefined references or citations, no overfull or underfull boxes, and no "??" in the PDF text.
- **Metadata:** title "Four remarks on questions of F. Nazarov and coauthors", author "Paata Ivanisvili", empty creator and producer fields.
- **Shipped PDF:** the extracted text matches the shipped revised `main.pdf` exactly.
- **Numbering:** unchanged (Proposition 1.1 through Proposition 4.5 and Remark 4.6).
- **Writing rules:** still satisfied. The only author is Paata Ivanisvili, and company names appear only in the acknowledgment line "This work was done with Grok Bot and Cursor agents." (line 697).
