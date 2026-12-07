STATUS: FINAL (2026-12-07, 19:50 UTC) — every [proved] claim of `constructor_A.md` v2 checked line by line, all constants recomputed,
numerics re-run independently, literature checked. **No fatal error.** 15 claims VALID, 6 VALID WITH FIXES (statement hygiene and
citations only; no proof changes), 0 INVALID. Literature: the polynomial bounds in cases (i)–(iii) are NEW AS FAR AS WE CAN TELL; the Möbius
distance identity is classical, and its one-signed use for the AN ratio is NEW AS FAR AS WE CAN TELL.

# N162 / P129-Q1 — hostile audit of constructor A (Möbius transfer of the Andrievskii–Nazarov Key Lemma; circles and discs)

Author: Curated by Paata Ivanisvili

Role: hostile auditor with literature check.

- **Audited version.** `constructor_A.md` with status line "v2 final for this pass (2026-12-07 20:55 UTC)", and `code_A/` as of 19:17 UTC. That
  time stamp is wrong: `AUDIT.md` records the pass as finished at 11:19 PT (19:19 UTC).
- **Primary sources read.** The AN TeX source `data/src/P129/and.naz.21.1.tex`; Pouchol, arXiv:2607.01836v2 (TeX, kept in /tmp);
  Carleson–Totik 2004; the disc, pseudo-Leja and arc papers listed in §4.
- **Independent code.** `code_audit/` holds one shared module and four test scripts. They are single-threaded, 44 KB in total, and each runs in under 11 s.
- **Notation.** As in `constructor_A.md`. AN = Andrievskii–Nazarov, J. Approx. Theory 275 (2022) 105699 (arXiv:2111.04607). KL$_\mathbb R$ = AN's real Key Lemma.
  Unless stated otherwise, $\kappa=\kappa_{AN}(\tau)=\frac98+\frac2\lambda\log\frac1\tau$.

## 1. Verdict table

"F" refers to the required fixes in §5. "W" refers to the recommended wording changes in §5, which do not affect any verdict.

| # | claim | verdict | fixes |
|---|---|---|---|
| 1 | (R1) $\lvert L_{k,n}(x)\rvert\le I_\tau(x_k,\dots,x_{n-1},x)$ | VALID | — |
| 2 | (R2) separation $\Delta=\tau\delta e^{-nG(\delta)}$ in $\mathbb C$ | VALID | W4 (optional) |
| 3 | KL$_\mathbb R$ with $\kappa_{AN}$ (refereed import) | VALID | — |
| 4 | KL$_\mathbb R$ with Pouchol's $\gamma_\tau$ (every use tagged conditional) | VALID WITH FIXES | F3 (lemma numbering and version) |
| 5 | Lemma 1 (Möbius bookkeeping, $e_i\ge0$, $\sum e_i=q-1$) | VALID | — |
| 6 | Lemma 2 (antipodal transfer, Cayley map, (2.2)) | VALID | — |
| 7 | Theorem A ($d^*(K)$, exponent $\kappa$) | VALID | W1 |
| 8 | Corollary A1 | VALID | — |
| 9 | Lemma 3 ($G_A(\delta)=O(\delta^{1/2})$ for circular arcs) | VALID | — |
| 10 | Corollary A2 ($O(n^{1+2\kappa})$; $O(n^{13/4})$; conditional $O(n^{2.261})$) | VALID | W2 (non-degenerate arcs) |
| 11 | Proposition 4.1 (constants $2.6$, $50\pi$, $17\pi$) | VALID WITH FIXES | F1 ($q\ge2$) |
| 12 | Theorem B | VALID | F6 (gloss "all compact subsets") |
| 13 | Corollary B1 ($\mathbb T$, any $\tau$) | VALID | — |
| 14 | Corollary B2 (uniformly perfect subsets of circles) | VALID WITH FIXES | F2 (citation) |
| 15 | Corollary B3 (all arcs, unions of arcs; $O(n^{11/2})$) | VALID | W2 |
| 16 | Theorem C, parts (1)–(3) | VALID | W5 (optional) |
| 17 | Proposition 7.1 (CKL$_{\rm sep}$ ⇒ (P)) | VALID WITH FIXES | F2 (citation for the uniformly perfect clause) |
| 18 | Proposition 7.2 (packing) | VALID WITH FIXES | F4 ("equivalent" only up to $A\mapsto3A$) |
| 19 | Proposition 7.3 (status) | VALID | — |
| 20 | Proposition 7.4, Sudler identity | VALID | — |
| 21 | Proposition 7.4, "consequences" bullets and the §0 class column | VALID WITH FIXES | F5 (tags: [numerical] / [heuristic]) |
| — | §6 numerics | reproduced exactly; [numerical] tags correct | W3 |
| — | `NOTE.md` ledger C2 (and constructor §0/§9 wording) | overclaim | F6 |

Every [proved] statement used in Theorems A, B and C is proved with refereed inputs (AN) and elementary arguments. No numerical computation is
used as a proof step anywhere in §1–§5 or in Propositions 7.1–7.3.

## 2. Detailed checks

### 2.1 Imported facts

**(R1).** Checked against AN, TeX lines 228–271. Put $x_n:=x$ and take a switching sequence $k=n_0<\dots<n_m=n$.
- Apply the $\tau$-Leja inequality $\prod_{j<n_l}|z-x_j|\le\tau^{-1}\prod_{j<n_l}|x_{n_l}-x_j|$ with $z=x_{n_{l+1}}\in K$, for $l=m-1,\dots,0$, splitting off
  the block $[n_l,n_{l+1})$ each time. This is $m$ applications, hence the factor $\tau^{-m}$.
- For $k=0$ the last application is $1\le\tau^{-1}$ (empty product).
- The first application needs $x\in K$. This is why (R1) is stated for $x\in K$ only.
- The factor $\prod_{j<k}|x_k-x_j|\ne0$ cancels against the denominator $\prod_{j\le n,j\ne k}|x_k-x_j|$. The remaining ratio is $R_{\mathbf n}$ of
  $(x_k,\dots,x_n)$ with relative indices.
- Nothing uses order or reality. **VALID.**
- Small remark: AN and Pouchol state (R1) for $k\le n-2$. The constructor states $k\le n-1$. For $k=n-1$ we have $q=1$ and $I_\tau=\tau^{-1}$, which agrees
  with the direct bound $|L_{n-1,n}|\le\tau^{-1}$. Consistent.

**(R2).** Checked against AN Lemma 1, proof at lines 325–347. Take $i>j$ and $P(z)=\prod_{l<i}(z-x_l)$.
- $P(x_j)=0$, and $|P(x_i)|\ge\tau\|P\|_K$.
- Bernstein–Walsh gives $|P|\le\|P\|_Ke^{nG(\delta)}$ on $|z-x_j|\le2\delta$. In $\mathbb C$ this holds on all of $\mathbb C$, with $g=0$ on $\widehat K$ by the
  maximum principle in the bounded components.
- Cauchy on discs of radius $\delta$ gives $|P'|\le\|P\|_Ke^{nG(\delta)}/\delta$ on $|w-x_j|\le\delta$.
- If $|x_i-x_j|\le\delta$, the segment $[x_j,x_i]$ lies in that disc. Hence $\tau\|P\|\le|x_i-x_j|\|P\|e^{nG}/\delta$.
- The argument is planar. **VALID.**

**KL$_\mathbb R$.** AN Lemma 2 (lines 309–320) has exactly the hypotheses quoted in the constructor's §1. I checked numerically that
$\lambda=0.24565978$ solves $e^{e^\lambda}(e^\lambda-1)=1$. In every application below:
- the $t_i$ are real and distinct;
- the $D$-bound is verified for all $1\le i\le q$, and the $\Delta$-bound for $1\le i\le q-1$;
- $D\ge\Delta>0$ holds because $q\ge2$, since $D\ge|t_1-t_0|\ge\Delta$.

**Pouchol (conditional).** v2 states the improved Key Lemma as **Lemma 1.1** (TeX line 246, Section 1), for $q\ge2$, with $\gamma_\tau=\gamma^\star+2\lambda^{-1}\ln(1/\tau)$,
$\gamma^\star\approx0.6304432$. The example $(-2)^{j-1}$ is **Remark 1.1**. v2 has no Lemma 2.1, so the constructor's "L2.1" and "Remark 2.1" are dangling
references (F3).
- All five uses of $\gamma_\tau$ / $\gamma^\star$ are tagged [conditional]: lines 18, 54, 56, 148 and 382.
- No [proved] statement depends on them.
- The $q=1$ case is handled separately ($I_\tau=\tau^{-1}\le2\tau^{-2}$).

### 2.2 Lemma 1 (Möbius covariance)

- (2.1) $|z-w|=|\varphi z-\varphi w|\,|\varphi'(z)|^{-1/2}|\varphi'(w)|^{-1/2}$ follows from $\varphi(z)-\varphi(w)=\frac{(ad-bc)(z-w)}{(cz+d)(cw+d)}$ at finite points. ✓
- Counting factors that contain $y_i$:
  - numerator: each $j\in[0,q)$ is subtracted exactly once, since the blocks partition $[0,q)$. The reference point $y_{n_{l+1}}$ occurs $n_{l+1}-n_l$ times, and
    $y_0=y_{n_0}$ is never a reference point;
  - denominator: $y_0$ occurs $q$ times, each $y_i$ ($i\ge1$) once;
  - hence $\mu_N-\mu_D$ equals $1-q$ at $0$; $1+(n_l-n_{l-1})-1$ at $n_l$ ($1\le l\le m-1$); $(q-n_{m-1})-1\ge0$ at $q$ (never subtracted); and $1-1=0$ elsewhere. ✓
- Then $R(y)=R(\varphi y)\prod_i|\varphi'(y_i)|^{-(\mu_N-\mu_D)(i)/2}=R(\varphi y)\,|\varphi'(y_0)|^{(q-1)/2}\prod_{i\ge1}|\varphi'(y_i)|^{-e_i/2}$. With $\sum e_i=q-1$ this is the stated form. ✓
- Independent check (`test_lemmas.py`): the literal count $\mu_N-\mu_D$ equals the claimed $e_i$ for **all 4095 switching sequences with $q\le12$** (0 mismatches).
  The identity holds for random complex configurations and random Möbius maps, with max $|\log\text{lhs}-\log\text{rhs}|=2.5\cdot10^{-14}$.
- **VALID.**

### 2.3 Lemma 2 (antipodal transfer)

- **Form of the map.** A Möbius map with finite pole $p$ is $\varphi(z)=A+B/(z-p)$ with $B\ne0$. Hence $|\varphi'(z)|=|B|/|z-p|^2$ and
  $(|\varphi'(y_0)|/|\varphi'(y_i)|)^{e_i/2}=(|y_i-p|/|y_0-p|)^{e_i}$. ✓
- **Direction.** The factor multiplies $R(\varphi y)$ and is $\le(2r/|y_0-p|)^{q-1}$, because $e_i\ge0$, $|y_i-p|\le2r$ and $\sum e_i=q-1$. At the antipode
  $|y_0-p|=2r$, so $R_{\mathbf n}(y)\le R_{\mathbf n}(\varphi y)$ for every $\mathbf n$. The circle configuration is dominated by the real one, which is the direction the
  proofs need. ✓
- **Passing to the minimum.** $\tau^{-m}$ does not depend on the points, so the inequality passes to $\min_{\mathbf n}$. ✓
- **Cayley map.** For $z\in S$, $w=(z-c)/(p-c)\in\mathbb T$ and $w=1$ exactly at $z=p$. Then $\varphi=i\frac{1+w}{1-w}=-\cot\frac t2\in\mathbb R$ for $w=e^{it}$. ✓
- **(2.2).** Follows from $\varphi(z)-\varphi(y_0)=B\frac{y_0-z}{(z-p)(y_0-p)}$. ✓
- **Independent check.** Per-$\mathbf n$ identity error $3.0\cdot10^{-12}$. Both inequalities (general $p$, and antipodal) hold up to $2.2\cdot10^{-16}$ (rounding).
- **VALID.**

### 2.4 Theorem A and Corollary A1

- **$d^*(K)$.** $d^*\le|x^*-x|=2r$. For $K$ in an arc of angle $\Theta<\pi$, the antipode of $x\in K$ is at angular distance $\ge\pi-\Theta$ from $K$, so
  $d^*\ge2r\sin\frac{\pi-\Theta}2=2r\cos\frac\Theta2$. ✓
- **Pole.** $p=y_0^*$ has $\operatorname{dist}(p,K)\ge d^*>0$, so $p\notin\{y_0,\dots,y_q\}$. This includes $y_q=x\in K$. ✓
- **Separation hypotheses after the map, and the role of $y_q$.** By (2.2), with $|y_0-p|=2r$, we have $|t_i-t_0|=|B||y_i-y_0|/(2r|y_i-p|)$.
  - The upper bound $D'=|B|\operatorname{diam}K/(2rd^*)$ uses $|y_i-y_0|\le\operatorname{diam}K$ and $|y_i-p|\ge d^*$. Both hold for every $i\le q$, including $y_q$, because they only
    need $y_i\in K$.
  - The lower bound $\Delta'=|B|\Delta/(4r^2)$ uses $|y_i-y_0|\ge\Delta$ (from (R2), nodes only, $i\le q-1$) and $|y_i-p|\le2r$.
  - $y_q$ is not a node, so it is never required to be separated. KL$_\mathbb R$ does not require it either. ✓
- **Ratio.** $D'/\Delta'=2r\operatorname{diam}K/(d^*\Delta)=B_n$. ✓
- **$B_n\ge1$.** Follows from $\Delta\le|x_0-x_1|\le\operatorname{diam}K$ and $d^*\le2r$. So $\frac2{\tau^2}B_n^\kappa\ge\tau^{-1}$, which covers the $k=n-1$ term. Summing the $n$ terms
  gives the claim. ✓
- **Corollary A1.** Take $\delta=n^{-1/\beta}$, so $nG(\delta)\le M$. ✓
- **Verdict.** **VALID.** One wording issue: the sentence "Letting $r\to\infty$ … gives back [AN, Thm 2] exactly" is a heuristic about the form of the constant.
  Theorem A does not apply to $K\subset\mathbb R$, and no limiting argument is given (W1).

### 2.5 Lemma 3 and Corollary A2

- **Step 1.** $M$ exists by triple transitivity: send $-1,0,1$ to the two endpoints and the midpoint of $A$. ✓
- **Step 2.** $w^*=M^{-1}(\infty)\notin\widehat{\mathbb R}$, because $\infty\notin S$. ✓
- **Step 4.** $h(\zeta)=\log|(1-\bar\zeta^*\zeta)/(\zeta-\zeta^*)|$ is the Green function of $\{|\zeta|>1\}$ with pole $\zeta^*$. It vanishes on $|\zeta|=1$, has a logarithmic pole at $\zeta^*$,
  and is finite at $\infty$. ✓
- **Step 5.** On $1\le|\zeta|\le\rho_1<|\zeta^*|$, $h$ is smooth and vanishes on the unit circle, so $h\le C_1(|\zeta|-1)$. ✓
- **Steps 7–8.** The Lipschitz step is fine if one uses the segment from $z$ to its nearest point of $A$. That segment stays in the $2\delta$-neighbourhood, where
  $|(M^{-1})'|$ is bounded. Then use $e^s-1\le2s$ for small $s$. ✓
- **Corollary A2.**
  - Exponents: $1+2\cdot\frac98=\frac{13}4$ and $1+2\gamma^\star=2.2609$.
  - The union case uses $g_{E}\le g_{E_i}$ for $E\supset E_i$. ✓
  - Arcs must be non-degenerate ($\alpha>0$, components of positive length). An isolated point makes $K$ non-regular and $G(\delta)\not\to0$ (W2).
- **Verdict.** **VALID.**

### 2.6 Proposition 4.1 (constants $2.6$, $50\pi$, $17\pi$)

**Pole selection, part (a).**
- Chord $\le r\cdot$angle, so mutually $\Delta$-separated points are $(\Delta/r)$-separated in angle.
- $J_2$ has angular length $4\eta\le2<\pi$, so it does not contain $y_0$ (which sits at angular distance $\pi$ from the centre $y_0^*$). Along $J_2$ angular distance is arc length.
  So $J_2$ contains at most $\lfloor4\eta r/\Delta\rfloor+1$ of $y_1,\dots,y_{q-1}$, plus possibly $y_q$: at most $N$ points. ✓
- The excluded measure is $\le2N\beta=\eta<2\eta=|J|$. Points outside $J_2$ are at angular distance $\ge\eta\ge\beta$ from $J$. ✓
- $\rho\ge2r\sin\frac\beta2\ge\frac{2r\beta}\pi$, using $\sin x\ge\frac{2x}\pi$ on $[0,\frac\pi2]$. ✓

**Transfer and images.**
- $|y_0-p|=2r\cos(s/2)\ge2r\cos(\eta/2)$, so the Lemma 2 factor is $\le\cos(\eta/2)^{-(q-1)}$. ✓
- $D''$ uses $|y_i-y_0|\le2r$, $|y_i-p|\ge\rho$ and $|y_0-p|\ge2r\cos(\eta/2)$. $\Delta''$ uses $|y_i-p|\le2r$ and $|y_0-p|\le2r$. This gives (4.1). ✓

**Case $q\le9$ ($\eta=\frac12$).** Recomputed:
- $N=2r/\Delta+2$, and $\rho\ge\Delta/(4\pi(1+\Delta/r))\ge\Delta/(12\pi)$. This uses $\Delta\le2r$, which holds for $q\ge2$.
- $\cos(\frac14)^{-8}=1.2874\le1.29$.
- $48\pi/0.968912=49.54\pi\le50\pi$.
- $2\times1.29=2.58\le2.6$. ✓

**Case $q\ge10$ ($\eta=q^{-1/2}\le0.3163$).**
- Pigeonhole over the $q$ mutually separated points $y_0,\dots,y_{q-1}$ gives $\Delta\le2\pi r/q$. Then $\Delta/(\eta r)\le2\pi/\sqrt{10}=1.9869$ and
  $\rho\ge\Delta/(7.974\pi)\ge\Delta/(8\pi)$.
- $-\log\cos u/u^2$ is increasing (all Taylor coefficients are positive) and equals $0.5223\le\frac47$ at $u=\frac12$. So $\cos(\eta/2)^{-(q-1)}\le e^{(q-1)/(7q)}\le e^{1/7}=1.1536\le1.16$.
- $\cos(\eta/2)\ge0.98753$, and $32/0.987=32.42\le33$.
- $2\times1.16=2.32\le2.6$ and $33\pi\le50\pi$. ✓

**Part (b).**
- Thales gives $|y_i-p|^2=4r^2-|y_i-y_0|^2\ge r^2$ when $D\le\sqrt3r$. Then $D'/\Delta'=2D/\Delta$.
- $p=y_0^*\notin\{y_i\}$, since $D<2r$.
- $\frac2{\tau^2}(2D/\Delta)^\kappa\le\frac{2.6}{\tau^2}(17\pi D^2/\Delta^2)^\kappa$ because $D/\Delta\ge1$ and $2\le17\pi$.
- If $D>\sqrt3r$, use $50/3<17$. ✓

**Role of $y_q$.** It is unseparated. The proof handles it by counting it once in $N$ (the pole avoids it) and through the $D$-bound. Correct.

**Defect (F1).** For $q=1$ the hypothesis "$|y_i-y_j|\ge\Delta$ for $0\le i<j\le q-1$" is vacuous, so $\Delta$ is unconstrained. But $I_\tau=\tau^{-1}$.
- Counterexample: $r=1$, $|y_1-y_0|=D=0.5$, $\Delta=30$, $\tau=1$. Then $I=1$, while bound (a) is $0.365$ and bound (b) is $0.0228$.
- The proof also uses $\Delta\le2r$, which needs $q\ge2$.
- Fix: add $q\ge2$, or add $\Delta\le\min(D,2r)$.
- No downstream effect. Theorem B only uses $q=n-k\ge2$. Proposition 7.3 refers to CKL$_{\rm sep}$, which assumes $D\ge\Delta$; under that assumption (b) holds for $q=1$, since
  its right side is $\ge2.6\tau^{-2}\ge\tau^{-1}$.

**Independent replay** (`test_prop41.py`).
- 956 configurations with $2\le q\le39$, $\tau\in\{1,0.8,0.5\}$ and $0.3\le r\le3$, in four families: uniform on the circle; nodes packed as densely
  as allowed near the antipode, with $y_q$ at the antipode; near-equally spaced; and inverse Cayley images of near-extremal real AN configurations.
- Every intermediate inequality of the proof holds.
- Minimum slack of the final bounds in log scale: $5.18$ for (a) and $5.44$ for (b).
- **Verdict.** **VALID WITH FIXES (F1).**

### 2.7 Theorem B and Corollaries B1–B3

- **Theorem B.** (R2) gives exactly the mutual separation of the nodes $y_0,\dots,y_{q-1}$ that Proposition 4.1 needs. Also $|y_i-y_0|\le\operatorname{diam}K=D\ge\Delta$ and $q\ge2$.
  The $k=n-1$ term is $\le\tau^{-1}\le2.6\tau^{-2}$. Summing over $k$ gives the claim. **VALID.**
  - The gloss "for the class of all compact subsets of circles" should read "all *regular* compact subsets" (F6).
- **B1.** $G_{\mathbb T}(\delta)=\log(1+2\delta)\le2\delta$. With $\delta=1/n$ the second form of Theorem B gives $(2.6/\tau^2)(50\pi e^4/\tau^2)^\kappa n^{1+2\kappa}$. ✓
  - The comparison with Chkifa is correct: Chkifa, J. Approx. Theory 166 (2013), eq. (1.15), proves $\Lambda_k\le2k$ for $k$-point sections with $e_0\in\mathbb T$. I checked this in the paper text.
  - **VALID.**
- **B2.** Correct once "uniformly perfect $\Rightarrow G(\delta)=O(\delta^\beta)$" is available for compact subsets of $\mathbb C$. It is, but the text defers to a
  `NOTE.md` caveat. Precise reference: Carleson–Totik, Acta Sci. Math. (Szeged) 70 (2004) 557–608.
  - Their Theorem 1.7 ends with "Furthermore b) implies a) for any compact set E", where a) is uniform Hölder continuity of $g_\Omega$ on $E$.
  - The paragraph after Theorem 1.7 (pp. 562–563) shows that uniformly perfect sets satisfy b), via Pommerenke's lower bound for the capacity of $E\cap D_r(z)$.
  - This is the same source AN cite for $K\subset\mathbb R$, and it is already planar.
  - An alternative is Siciak, Ann. Polon. Math. 66 (1997) 203–221, Theorem IV.
  - Also note: "uniformly Hölder on $E$" means $g(z)\le C|z-z_0|^\beta$ near each $z_0\in\partial\Omega$. This gives $G(\delta)\le C(2\delta)^\beta$, because the nearest point of $E$
    to $z\in\Omega$ lies in $\partial\Omega$.
  - **VALID WITH FIXES (F2).**
- **B3.** Lemma 3, plus $G_{\mathbb T}$, plus monotonicity for unions, with $\delta=n^{-2}$, gives $n^{1+4\kappa}$; and $1+4\cdot\frac98=\frac{11}2$. ✓ **VALID** (W2: non-degenerate arcs).

### 2.8 Theorem C (disc with an arbitrary starting point)

**(1) $x_k\in\mathbb T$.**
- For $k\ge1$, $\max_K\prod_{j<k}|z-x_j|=\max_{\overline{\mathbb D}}$, because $\mathbb T\subset K\subset\overline{\mathbb D}$.
- An interior maximiser would be an interior maximum of a non-constant polynomial over $\overline{\mathbb D}$, which is impossible. ✓

**(1) $\tau_a$-Leja property.**
- For $k\ge2$ and $z\in\mathbb T\subset K$, the Leja inequality at step $k$ is $|x_k-a|\prod_{1\le j<k}|x_k-x_j|\ge|z-a|\prod_{1\le j<k}|z-x_j|$.
- Also $|z-a|/|x_k-a|\ge(1-|a|)/(1+|a|)$.
- In the indexing $x'_i=x_{i+1}$ this is exactly the $\tau_a$-Leja condition on $\mathbb T$, for every $i\ge1$. ✓

**(2), step by step.**
1. $\sum_k|L_{k,n}|$ is subharmonic and continuous, and $\mathbb T\subset K\subset\overline{\mathbb D}$, so $\Lambda_n=\sup_{\mathbb T}$. ✓
2. For $k\ge1$, $L_{k,n}=\frac{z-a}{x_k-a}L'_k$. On $\mathbb T$, $|z-a|/|x_k-a|\le\tau_a^{-1}$. ✓
3. $L_{0,n}=Q/Q(a)$. ✓
4. Poisson representation of $\log|Q(a)|$, with zeros on $\mathbb T$:
   - $|\zeta-sb|^2-|\zeta-b|^2=(s-1)(s+1-2\operatorname{Re}\zeta\bar b)\ge0$, so $\log|\zeta-b|\le\log|\zeta-sb|\le\log3$;
   - this gives monotone/dominated convergence as $s\downarrow1$ (the lower envelope $\log|\zeta-b|$ is integrable). ✓
5. Jensen gives $\int\log|\zeta-b|\,dm=0$ for $|b|=1$. So $\int u=0$, and $\int u^-=\int u^+\le M$ since $u\le M$ and $m$ is a probability measure. ✓
6. $\int(P-P_{\min})u\ge-\int(P-P_{\min})u^-\ge-(P_{\max}-P_{\min})M$, where $P_{\max}-P_{\min}=\frac{1+|a|}{1-|a|}-\frac{1-|a|}{1+|a|}=\frac{4|a|}{1-|a|^2}$. ✓
7. $\|Q\|_{\mathbb T}\ge1$ (monic), so $M\ge0$ and $|L_{0,n}|\le\|Q\|^{1+4|a|/(1-|a|^2)}$. ✓
8. $z^{n-1}-Q$ has degree $\le n-2$, so it equals its interpolant at $x_1,\dots,x_{n-1}$. Hence $\|Q\|\le1+\Lambda'_{n-1}$. ✓

**(3).** Corollary B1 applied to the $\tau_a$-Leja sequence of $n-1\ge2$ points gives the stated bound. The case $n=2$ is absorbed in $C(a)$. ✓

**Other checks.**
- The remark for $a=0$ is correct. $(x_k)_{k\ge1}$ is an honest Leja sequence for $\overline{\mathbb D}$ started on $\mathbb T$, so Chkifa's $2k$ applies.
- "$a\in K$" is implied by "Leja sequence in $K$". The proof never uses it (W5).

**Independent check** (`test_thmC.py`).
- Setup: discrete Leja sequences for $\overline{\mathbb D}$ on a polar grid (101 radii in $[0,1]$ × 4000 angles, interior points included), with
  $a\in\{0.3,\,0.7i,\,-0.9,\,\tfrac12e^{i}\}$ and $n\in\{8,17,32,65\}$. Norms and Lebesgue constants are evaluated on a 16000-point circle.
- $x_k\in\mathbb T$ for every $k\ge1$.
- The minimum $\tau_a$-ratio is at least $\tau_a$: $0.5677\ge0.5385$, $0.1797\ge0.1765$, $0.1015\ge0.0526$, $0.3711\ge0.3333$.
- $\|Q\|\le1+\Lambda'$, the lower bound for $|Q(a)|$, and the bound in (2) hold in every case.
- Observed $|Q(a)|\in[0.60,7.1]$, far above the proven lower bound (down to $4\cdot10^{-26}$). This confirms the constructor's remark that $A(a)$ is very pessimistic.

**Verdict.** **VALID.**

### 2.9 Section 7: Propositions 7.1–7.4; numerical versus proved

- **Proposition 7.1.** Same summation as Theorem B. $\Lambda_n\le n\max(C_\tau(D/\Delta)^{A},\tau^{-1})\le\max(C_\tau,\tau^{-1})\,n(D/\Delta)^A$, since $D/\Delta\ge1$. ✓
  The clause "in particular for uniformly perfect $K$" needs the citation in F2. **VALID WITH FIXES (F2).**
- **Proposition 7.2.** The packing bound $q\le(1+2D/\Delta)^2$ is correct: $q$ disjoint discs of radius $\Delta/2$ lie inside $D(y_0,D+\Delta/2)$.
  - CKL$_{\rm sep}(A)$ ⇒ weak$(A)$ is trivial.
  - weak$(A)$ ⇒ $I\le C(qD/\Delta)^A\le C(9(D/\Delta)^3)^A$, using $1+2D/\Delta\le3D/\Delta$. That is CKL$_{\rm sep}(3A,9^AC)$, not CKL$_{\rm sep}(A)$.
  - So "equivalent" holds only up to $(A,C)\mapsto(3A,9^AC)$. That is enough for (P), but the word must be qualified. **VALID WITH FIXES (F4).**
- **Proposition 7.3.**
  - "On a circle with $A=2\kappa$" follows from Proposition 4.1(b). Under CKL$_{\rm sep}$'s own hypothesis $D\ge\Delta$ the $q=1$ case is fine.
  - "$A=\kappa$ when $D\le\sqrt3r$" is the first case of the proof of (b): $I\le2^{1+\kappa}\tau^{-2}(D/\Delta)^\kappa$.
  - **VALID.**
- **Proposition 7.4, identity.**
  - The denominator is $1$.
  - Block $[0,n_1)$ gives $|y_{n_1}-y_0|=1$ times $P_{n_1-1}$. A first part $\ell_1=n_1-1=0$ is allowed; it is the same as a composition with one part fewer.
  - Each later block gives $P_{n_{l+1}-n_l}$, and the parts add up to $q-1$.
  - Every composition is realised, so the minimum over switching sequences is the minimum over compositions. ✓
  - Independent check: direct evaluation versus the composition DP agrees to $2.1\cdot10^{-11}$, for the golden and the $\sqrt2-1$ rotations.
  - **VALID.**
- **Proposition 7.4, "consequences".** Three statements go beyond what is proved. F5 asks for the tags below.
  - "So any AN-form complex Key Lemma (uniform in $q$) fails quantitatively" rests on the floating-point DP of §6.3. It is [numerical], not proved. The
    constructor's §8 says so itself ("[failed] Proving that the AN form fails rigorously").
  - §0's class column "AN-form complex Key Lemma fails" should read "fails numerically".
  - "Mutual separation is therefore the right hypothesis" is [heuristic].
  - "The example is $2\pi/(\sqrt5q)$-separated mutually" is not proved in the text. It is true numerically for all $q<3000$: the minimum ratio of the smallest chord to
    $2\pi/(\sqrt5q)$ is $1.0004$. It is a standard three-distance fact; tag it or cite it.
  - **VALID WITH FIXES (F5).**
- **Where numerics are presented in proof-like words.** Each instance is in §6 or in remarks, never inside a proof:
  - §6.2: "growth … that is polynomial, not exponential", from 4 data points with $q\le80$;
  - §6.3, last bullet: "there is a configuration with … $I_1\ge e^{8.8}$". This is floating point, not interval arithmetic. My independent long-double-reduced DP agrees to
    $10^{-3}$, with margin $0.08$ in $\log$, so it is robust evidence but not a proof;
  - Theorem C remark: "certainly not sharp".
  - These need wording only (W3).

### 2.10 `NOTE.md` ledger consistency

- C0, C1, C3 and C4 agree with what is proved.
- **C2 overclaims.** It says "Polynomial $\Lambda_n$ for $\tau$-Leja sequences on every regular compact $K$ contained in a circle". Theorem B gives the
  AN-form bound for every regular $K\subset$ circle. Polynomial growth follows only when $G(\delta)=O(\delta^\beta)$, for example for uniformly perfect $K$ (F2). For a regular
  but non-Hölder $K$ (a thin regular Cantor set on the circle) the bound is only subexponential. The constructor's §9 row A-ThB ("all compact subsets of
  circles") has the same looseness (F6).
- C6: "lemma [proved] on lines and circles" is correct, given $D\ge\Delta$ in CKL$_{\rm sep}$.
- The `NOTE.md` caveat at lines 29–30 ("exact reference/hypotheses to be re-checked") is resolved by F2.

## 3. Independent numerics (evidence only)

All scripts are in `code_audit/` and are single-threaded. They were re-run at 19:43 UTC with identical output.

| script | what it checks | result |
|---|---|---|
| `core.py` | brute-force $I_\tau$ over all $2^{q-1}$ switching sequences; an independent backward DP; literal exponent count $\mu_N-\mu_D$ | used by the tests below |
| `test_lemmas.py` | Lemma 1 bookkeeping; (2.1); brute force vs my DP vs `code_A/ikey.py`; Lemma 2; Prop. 7.4 identity | 4095 sequences, 0 mismatches; $2.5\cdot10^{-14}$; DP discrepancy $7.1\cdot10^{-15}$; Lemma 2 identity $3.0\cdot10^{-12}$, inequalities $\le2.2\cdot10^{-16}$; Prop. 7.4 $2.1\cdot10^{-11}$ |
| `test_prop41.py` | replay of every step of Prop. 4.1(a),(b) (pole choice, $\rho$, Lemma 2 factor, $D''$, $\Delta''$); KL$_\mathbb R$ sanity; $q=1$ counterexample | 956 configurations, no failure; min log-slack 5.18 (a), 5.44 (b); KL$_\mathbb R$: $\max[\log I-\log\text{bound}]=-0.097$; $q=1$: $I=1$ vs bounds $0.365$, $0.0228$ ($\tau=1$) and $I=2$ vs $7.7\cdot10^{-5}$, $4.4\cdot10^{-12}$ ($\tau=\frac12$) |
| `test_thmC.py` | Theorem C(1),(2) on discrete disc Leja sequences, four values of $a$ including complex ones | all inequalities hold; see §2.8 |
| `test_golden.py` | full composition DP over Sudler products, with $d\varphi_g\bmod1$ reduced in long double | $\log I_1=4.021,\ 6.247,\ 8.004,\ 8.882$ at $q-1=88,986,6764,17710$ (constructor: 4.02, 6.25, 8.00, 8.88); $\min_{\ell\le17710}P_\ell=P_1=1.8641$ |

**Spot-check of §6.1.** I re-ran `code_A/leja_num.py` (output in /tmp only). Every slope and every $\Lambda_{256}$ in the table reproduces exactly, for example
34.35 for the arc of half-angle 0.5, 4.59 for $\mathbb T$, and 45.15 for the ellipse. Caveats the table should carry (W3):
- the $\tau$ in the 'rand'/'near' modes is relative to the grid maximum;
- $\Lambda_n$ is non-monotone in places: $\tau=\frac12$ random gives $73.05$ at $n=128$ and $63.47$ at $n=256$, and the arc of half-angle 3.0 started at the midpoint gives
  $54.5$ and $44.1$. So the two-point slopes are noisy;
- on $\mathbb T$ only powers of 2 are sampled, where $\Lambda_n$ grows like $\log n$.

I did not re-run the annealing searches of §6.2 and §6.4. Their outcomes are labelled [numerical] and nothing depends on them.

## 4. Literature

### 4.1 Searches done

- **Citation index (OpenAlex).**
  - All 10 works citing AN: Totik 2023; Tung–Cuong–Manh 2023; Dolbeault 2023; Dolbeault–Chkifa 2024; Hegemann–Nouy–Trunschke 2024; Ma`u 2024 (fast Leja points on an interval); Pouchol 2024 (random Leja points);
    Hofmann–Hecht 2025; Hecht–Hofmann–Wicaksono–Hernandez Acosta 2026; Pouchol 2026.
  - All 44 works citing Taylor–Totik 2010.
  - The Leja and Lebesgue-constant works of V. Andrievskii and of V. Totik.
- **arXiv and web searches.** "Leja" combined with circle, circular arc, unit disk, Möbius, Cayley transform, pseudo-Leja, $\tau$-Leja, weighted Leja, and
  Lebesgue constant. Also: Hölder continuity of Green functions of uniformly perfect sets.
- **Read in full or in the relevant sections.**
  - AN 2022 and Pouchol 2026 v2 (TeX sources).
  - Białas-Cież–Calvi, Ann. Mat. Pura Appl. 191 (2012) 53–75 (pseudo Leja sequences).
  - Calvi–Phung, Proc. AMS (2012) (real projections).
  - Chkifa, J. Approx. Theory 166 (2013), and arXiv:1503.01731.
  - Ounaïes, arXiv:1607.02006.
  - Białas-Cież–Kosek–Stawiska, arXiv:1709.06630 (J. Math. Anal. Appl. 2018).
  - Andrievskii, arXiv:1612.00519 (J. Approx. Theory 2017).
  - Steinerberger, arXiv:2006.10708.
  - Carleson–Totik 2004.
  - Taylor's thesis (abstract and introduction).
- **Not obtained.**
  - Calvi–Phung, J. Approx. Theory 163 (2011) 608–622: only the abstract, plus the summaries in Chkifa 2013 §2 and Białas-Cież–Calvi 2012.
  - Totik 2023: no abstract or full text; scope taken from Pouchol v2 (line 126) and `NOTE.md`.
  - Tung–Cuong–Manh 2023: title only.
  - The second edition (2024) of Saff–Totik.

### 4.2 Verdicts

| item | prior state | verdict |
|---|---|---|
| (i) polynomial $\Lambda_n$ for $\tau$-Leja, $\tau<1$, on $\mathbb T$ (Cor. B1) | Subexponential only: Totik 2023 (Leja and $\tau$-Leja on every nonpolar compact set); Białas-Cież–Kosek–Stawiska 2018 (pseudo Leja sequences of bounded Edrei growth on finite unions of quasiconformal arcs). Białas-Cież–Calvi 2012 only remark, without proof, that the Taylor–Totik argument "seems … [to work] … without change" for pseudo Leja sequences of constant growth $M_n=M$, i.e. $\tau$-Leja with $\tau=1/M$. For $\tau=1$: Calvi–Phung $O(k\log k)$, Chkifa $2k$, Ounaïes sharp bound, all with $e_0\in\mathbb T$. | **NEW AS FAR AS WE CAN TELL** (subexponential growth KNOWN) |
| (ii) polynomial $\Lambda_n$ for Leja / $\tau$-Leja on circular arcs, finite unions of arcs, Cantor subsets of circles (Thm A, Cor. A2, Thm B, Cor. B2–B3) | Subexponential only: Taylor–Totik 2010 and Taylor's thesis ($C^1$ arcs); Andrievskii 2017 (quasiconformal arcs); Białas-Cież–Kosek–Stawiska 2018; Totik 2023 (all nonpolar $K$, including Cantor sets). Polynomial bounds exist for $K\subset\mathbb R$ only (AN; Pouchol). Pouchol v2, line 1133: an extension to $K\subset\mathbb C$ "requires significantly new ideas". The "circular sections" papers of Sommariva–Vianello concern meshes and subperiodic trigonometric interpolation, not Leja sequences. | **NEW AS FAR AS WE CAN TELL** |
| (iii) polynomial $\Lambda_n$ for Leja on $\overline{\mathbb D}$ (annuli, $\mathbb T\cup F$) with $x_0\in\mathbb D\setminus\{0\}$ (Thm C) | Every disc paper fixes $e_0\in\mathbb T$: Calvi–Phung; Białas-Cież–Calvi 2012, who "may limit ourselves to … $a_0=1$" by rotation; Chkifa; Ounaïes; Irigoyen. Subexponential growth follows from Taylor–Totik and Totik 2023. Steinerberger 2021 treats greedy continuation on $\mathbb T$ of an arbitrary polynomial with zeros on $\mathbb T$ (discrepancy $(\log N)^2/N$; no Lebesgue constants; no weight $\lvert z-a\rvert$). The case $a=0$ reduces at once to $e_0\in\mathbb T$ (Theorem C remark). | **NEW AS FAR AS WE CAN TELL** for $a\ne0$; trivial for $a=0$ |
| (iv) Möbius covariance of Leja-type products (Lemmas 1–2) | The identity $\lvert\varphi z-\varphi w\rvert^2=\lvert\varphi'(z)\rvert\lvert\varphi'(w)\rvert\lvert z-w\rvert^2$ is classical (the computation behind the invariance of cross-ratios). It is also known that Leja points are not Möbius or conformally invariant (`NOTE.md`, forbidden routes; Białas-Cież–Calvi §3). No source found that applies the identity to the AN ratio, observes the one-signed exponents $e_i\ge0$, or uses an antipodal pole to transfer the real Key Lemma to circles. | identity **KNOWN**; Lemmas 1–2 as a tool **NEW AS FAR AS WE CAN TELL** |

The constructor's novelty paragraph (§0) matches these verdicts. Its sentence "Leja on $\mathbb T$ / $\overline{\mathbb D}$ only with $x_0\in\mathbb T$, $\tau=1$" is accurate
for polynomial bounds.

## 5. Required fixes

All are minor and fully specified. None changes a proof.

- **F1 (Proposition 4.1).** Add "$q\ge2$" to the hypotheses, or "$\Delta\le\min(D,2r)$" if $q=1$ is to be kept. As stated, (a) and (b) are false for $q=1$:
  take $r=1$, $D=0.5$, $\Delta=30$, $\tau=1$; then $I=1$, while the bounds are $0.365$ and $0.0228$. Theorem B, Proposition 7.3 and §9 are unaffected.
- **F2 (Corollary B2, Proposition 7.1, `NOTE.md` lines 29–30).** Replace the deferred citation by: "uniformly perfect compact $E\subset\mathbb C$ ⇒
  $G(\delta)=O(\delta^\beta)$: Carleson–Totik, Acta Sci. Math. (Szeged) 70 (2004) 557–608, Theorem 1.7 ('b) implies a) for any compact set E') and the paragraph after it,
  pp. 562–563 (uniformly perfect sets satisfy b)); alternatively Siciak, Ann. Polon. Math. 66 (1997) 203–221, Theorem IV."
- **F3 (all Pouchol citations: §0 table, §1, §2 Checks, Cor. A2, §9).** Cite "Pouchol, arXiv:2607.01836**v2**, Lemma 1.1 (stated for $q\ge2$; proof in §3)" and "Remark 1.1" for the
  $(-2)^{j-1}$ example. v2 has no Lemma 2.1. Keep the [conditional] tag.
- **F4 (Proposition 7.2).** Replace "is equivalent to" by "is equivalent, up to $(A,C)\mapsto(3A,9^AC)$, to". The proof is
  $q\le(1+2D/\Delta)^2\le9(D/\Delta)^2$ when $D\ge\Delta$.
- **F5 (Proposition 7.4 consequences; §0 table).**
  - Tag "any AN-form complex Key Lemma … fails quantitatively" as [numerical].
  - Tag "Mutual separation is therefore the right hypothesis" as [heuristic].
  - Change the §0 class column to "AN-form complex Key Lemma fails numerically".
  - Mark the $2\pi/(\sqrt5q)$-separation as [numerical] or cite the three-distance theorem.
- **F6 (ledgers).**
  - `NOTE.md` C2: "AN-form bound (exponent $2\kappa$) for $\tau$-Leja sequences on every regular compact $K$ contained in a circle; polynomial $\Lambda_n$ when
    $G(\delta)=O(\delta^\beta)$, e.g. uniformly perfect $K$ (F2), arcs, unions of arcs, $\mathbb T$".
  - Constructor, Theorem B gloss and §9 A-ThB: "all compact subsets of circles" → "all *regular* compact subsets of circles".

Recommended wording (non-blocking):
- **W1.** Theorem A: replace "Letting $r\to\infty$ … gives back [AN, Thm 2] exactly" by "as $r\to\infty$ with the shape fixed, the constant tends to that of [AN, Thm 2]".
- **W2.** Corollaries A2 and B3: say "non-degenerate arcs" ($\alpha>0$; components of positive length).
- **W3.** §6.
  - §6.2: replace "polynomial, not exponential" by "consistent with polynomial growth for $q\le80$".
  - §6.3, last bullet: add "(floating point; not a certified bound)".
  - §6.1: add the caveats from §3 above (grid-relative $\tau$, non-monotone $\Lambda_n$, powers of 2 on $\mathbb T$).
  - Theorem C remark: replace "certainly not sharp" by "numerically far from sharp".
- **W4.** (R2): add "Bernstein–Walsh holds on $\mathbb C$ with $g=0$ on $\widehat K$".
- **W5.** Theorem C: note that $a\in K$ is implicit and unused, so the result holds for any $a\in\mathbb D$ followed by Leja steps in $K$.
- **W6.** Fix the time stamp in the constructor's status line (20:55 UTC; the pass finished at 19:19 UTC).
