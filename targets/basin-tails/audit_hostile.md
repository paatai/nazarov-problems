# Hostile audit (with literature duty) — target basin-tails (P037-Q4), constructor A

Role: hostile auditor + literature check. Date: 2026-12-06. Only this file was written; scratch code and outputs are in
`/tmp/bt_audit/` (not persisted; each script is described in §7 in enough detail to be rewritten).

**Version audited.** `constructor_A.md` (39772 bytes, mtime 2026-12-06 15:10, sha256 prefix `7e90f69bbc7d7c5c`),
`NOTE.md` (sha256 prefix `459d7f6e7bb24ea8`), `code_A/` (margins.py `c3644ecb…`, sim_flower.py `292ebb83…`,
lemmaG_check.py `184eb3b6…`). Our paper [P] = `paper/gef-basins/main.tex` / `main.pdf` (numbers below are those of the compiled PDF).
NSV = Nazarov–Sodin–Volberg, GAFA 17 (2007), arXiv:math/0510654v3 (numbers checked in `data/pdf/P037.txt`).

## 0. Verdicts

| Claim (constructor A) | Verdict |
|---|---|
| **Theorem L** (lower bound): $\mathbb P(N_0\ge N)\ge\exp(-\frac12N^2\log N-4N^2)$ for $N\ge100$; $\ge\exp(-\frac12N^2\log N-CN^2)$ for all $N\ge2$ | **VALID** (no gap found; only editorial notes E1–E3) |
| **Theorem U** (upper bound), conditional on the NSV long gradient curve theorem: $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$ | **VALID WITH FIXES** F1, F2 (citation numbering; one wording slip). The only input beyond [P] is NSV Theorem 1.4, a published theorem whose exact hypotheses are met. |
| **Sharpness remark / (S3)**, conditional on Krishnapur: the leading term $\frac12N^2\log N$ cannot be beaten by configurations keeping $a_0$ and $N$ neighbour sinks in a disc of fixed radius | **VALID WITH FIXES** F3 (state it as an upper bound for that sub-event; specify the disc; the two-sided form "costs exactly" holds only for radius $\ge0.51$) |
| **Novelty** of Theorems U and L | **NEW AS FAR AS WE CAN TELL** (searches in §6). Modest: U is a short corollary of NSV Thm 1.4; L is Krishnapur-type coefficient forcing plus a robust configuration that is uniform in $N$. NSV Question 12.4 stays open (gap $\sqrt N(\log N)^{3/2}$ vs $N^2\log N$). |

No fatal error was found. Everything below lists what was checked and how.

## 1. Definitions and the counting identity
- NSV §12.3 (verbatim, `data/pdf/P037.txt` l. 2660): "two basins are neighbours if they have a common gradient curve on the boundary"; $N_z$ =
  number of basins neighbouring $B_z$. Constructor A uses $N_0=N(a_0)$ as in [P, §1.3]. Same object.
- The constructor needs only one direction of [P, Lemma 7.3 (NS), eq. (7.1)]: if a saddle $s$ has one descending separatrix
  ending at $a$ and the other at $b\ne a$, then $B(a),B(b)$ are neighbours. The proof is [P, Lemma 7.1(b)]: the ascending
  separatrix $\sigma_1(s)$ is a whole gradient curve contained in $\partial B(a)\cap\partial B(b)$. I re-checked that this
  direction uses only the saddle, its four separatrices and the two (simple) endpoint zeros. On the flower event it therefore holds
  deterministically; $\mathcal P_0$ is needed only so that $N_0$ is the Borel random variable of [P, Lemma 7.6].
- On the flower event, $0\in D_0\subset B(o)$ (zero-disk lemma), so $a_0=o$. The ring zeros $a_k$ lie in the pairwise disjoint closed
  sectors $\{|\arg(\omega^{-k}z)|\le1/N\}$ ($2\pi/N>2/N$) and outside $D_0$, so they are $N$ distinct zeros other than $o$. Hence they give
  $N$ distinct neighbouring basins and $N_0\ge N$. The ring basins are counted as distinct neighbours. ✔

## 2. Theorem L, deterministic part (Proposition 3.7): line-by-line check
Setting: $g=z(z^N-r^N)$, $r=\frac12$, $\varepsilon=r^{N+1}/(100N)$, $\mathcal F_N=\{\sup_{|z|\le1}|f-g|\le\varepsilon\}$, $N\ge100$.

**2.1 Lemma 3.1 (coordinates).** Re-derived (a) $\nabla W_f=\overline{zf'/f}-|z|^2$ (from $\nabla=2\partial_{\bar v}$ and
$\partial_{\bar v}(u\circ\phi)=\overline{\phi'}\,\partial_{\bar z}u$); (b) $\frac{d}{dt}\phi^{-1}(Z)=-\frac N{|Z|^2}\nabla W_f$, so orbits and the
Hessian signature are preserved; (c) $zg'/g=1-P$ with $P=Ne^v/(1-e^v)$, $P'=P_2=Ne^v/(1-e^v)^2$, $W_g=x+N\log|1-e^v|-\frac N2r^2e^{2x/N}+$const,
and $\Delta W_g=-\frac{2r^2}Ne^{2x/N}=N|\phi'|^2\Delta U$, consistent; (d) $E=(zh'-h\,zg'/g)/f=\Psi'$ with $\Psi=N\log(1+h/g)\circ\phi$, and
$\nabla\operatorname{Re}\Psi=\bar E$. All correct.

**2.2 Model configuration.** The zeros of $g$ are $0$ and $r\omega^k$. On each ray, $\partial_xW_g=1-\frac{Ne^x}{1-e^x}-r^2e^{2x/N}$ vanishes at
$x_*\approx x_c=\log(c/N)$, $c=\frac34$ ($x_*-x_c=0.023$ at $N=100$). There $W_{xx}<0<W_{yy}$, so the point is a maximum along the ray and a
minimum across it, and its descending separatrices run along the ray: right to the ring zero, left to the centre. ✔

**2.3 Lemma 3.2 (perturbation bounds).** Every inequality was recomputed by hand (e.g. on $Q'$: $e^x\le ce^{5/4}/N\le0.0262$,
$|z|\ge0.940r$, $|g|-\varepsilon\ge0.914r^{N+1}-\varepsilon\ge0.90r^{N+1}$, numerator $\le(1.05+3.7)\varepsilon$, so $|E|\le5.28\varepsilon/r^{N+1}=0.0528/N$; on $|v|=1$ the Bernoulli
expansion gives $\operatorname{Re}\beta\ge0.4152$, $|\beta|\le1.5847$, $|e^v-1|\ge e^{-1}/1.585$). Each bound is uniform in $N\ge100$ because the
relevant expressions are monotone in $N$ (e.g. $\log N/(2N)$ decreasing, $(N+1)/e-1\ge0.36N$ for $N\ge80$). A grid check with the
*pointwise* worst-case bound $|E|\le(|z|\varepsilon/(1-|z|)+\varepsilon|1-P|)/(|g|-\varepsilon)$ gives smaller values than claimed:

| quantity | claimed | grid max, $N=100$ | grid max, $N=10^6$ |
|---|---|---|---|
| $N\max_{Q'}|E|$ | 0.053 | 0.0317 | 0.0300 |
| $\max_T|E|$ | 0.023 (proof: 0.022) | 0.0197 | 0.0196 |
| $\max_{|v|=1}|E|$ | 0.074 | 0.0110 | 0.0109 |
| $N\max_{A_0}|E|$ | 0.048 | 0.0267 | 0.0267 |

**2.4 Lemma 3.3 (sign conditions).** Recomputed. (C): $\partial_{yy}W_f\ge p(\cos\frac12-\tau_2)-0.212/N\ge0.228$; left side
$\partial_xW_f\ge0.75-0.2768-0.0006=0.4726$; right side $\operatorname{Re}P\ge2.0387\cdot0.8566=1.7464$ and $1-r^2e^{2x/N}\le0.75+\frac{\log N}{2N}\le0.774$;
top side $\operatorname{Im}P\ge0.127$. (D): $\psi(t)=t(a-t)/(1+t)^2$ has $\psi'=(a-(a+2)t)/(1+t)^3$, so its minimum over $T$ is at an endpoint:
$1.678$ resp. $\ge8.44$ ($N\ge100$); top side $\ge0.9387$ because $t/(1+t)^2$ increases on $[0,1]$. (E): Rouché on $\phi(\partial D_a)$;
$|f'|\ge35r^N>0.46r^N\ge|z||f|$, so no critical point in $\phi(D_a)$; $\langle\nabla W_f,v\rangle\ge-1+0.415N-0.074$. (A): $>0.47$. (B): Rouché on
$|z|=\frac14$; $|f'|\ge0.98r^N>0.07r^N\ge|z||f|$. Grid check of every condition, model margin minus pointwise perturbation bound, at
$N\in\{100,101,113,128,150,200,300,500,10^3,3\cdot10^3,10^4,10^5,10^6\}$: all positive. The minima are
$W_{yy}$: 0.242; $-W_{xx}$: 0.242; left $W_x$: 0.474; right $-W_x$: 1.038; top $W_y$: 0.132; $T$: $-W_x$ 1.038, top 0.977;
arc $\langle\nabla W_f,v\rangle/N$: 0.574; $D_a$: $(|f'|-|z||f|)r/N$: 0.360; $A_0$: 0.474; $D_0$: 1.875 (normalised units). The left-side margin
tends to $0.75-c/e=0.4741$ as $N\to\infty$, just above the analytic bound 0.4726. The bound is correct but tight there.

**2.5 Lemma 3.4 (saddle box).** $\det\operatorname{Hess}W\le W_{xx}W_{yy}<0$, so every critical point in $Q$ has index $-1$. The linear homotopy to
$(\bar x-x,y-\bar y)$ has no zero on $\partial Q$ (closed sides, so the corners are covered), so the degree is $-1$ and there is exactly one critical point. $W_{yy}>0$ blocks the
vertical segment through $s$. Exit at a corner is impossible: at the top-right corner $-\nabla W$ points to $(+,-)$, so a trajectory reaching it
comes from outside $Q$. ✔

**2.6 Lemma 3.5 (funnel).** $\partial K$ is a Jordan curve made of segments and one arc. This needs $x_c+1<-1$; indeed $x_c+1\le-3.89$, so the arc
$|\theta|>5\pi/6$ lies inside $T$, and the right side $x=-0.7$ of $T$ lies in the open unit disc ($0.49+0.25<1$). The inward normals and the corner
conditions match (D) and (E). [P, Lemma 8.2 (trap)] needs the field only near $J$ and is invariant under positive reparametrisation.
$\phi(K)$ contains exactly one zero, $a$, and no critical point. The $\sup$-argument and the use of [P, Lemmas 2.1(b), 2.2] are correct. ✔

**2.7 Lemma 3.6 (centre).** The zero-disk hypotheses for $D_0$ are (B) and (A) at $|z|=\frac14\in A_0$ ($\rho_1=re^{(x_c-1)/N}\ge0.47>\frac14$). $|Z|$ decreases
strictly on $A_0$, and there is no critical point in the compact zero-free $A_0$, so every curve meeting $\bar D(0,\rho_1)$ ends at $o$. ✔

**2.8 Global control (the main attack).** I tried to make the separatrices escape the disc. They cannot. After leaving $Q$, the right
separatrix is in $\phi(L)\subset\phi(K)$, which is forward invariant. The left one is on $|z|=\rho_1$, and $\bar D(0,\rho_1)$ is forward invariant.
Both regions lie in $\bar D(0,re^{1/N})\subset\bar D(0,0.506)$. So neither the behaviour of $f$ outside $|z|\le1$ (the GEF tail, which is large
there on this event) nor the global flow matters. The ascending separatrices do leave the disc, but (F1) does not need them. Rotation
($f_k=\omega^{-k}f(\omega^k\cdot)\in\mathcal F_N$ since $g(\omega^kz)=\omega^kg(z)$), scaling by $\lambda$, and distinctness are correct. ✔

## 3. Theorem L, probabilistic part (Lemma 4.1)
- Coefficients of $\lambda_Ng$ in the basis $z^k/\sqrt{k!}$: $c_{N+1}=1$, $c_1=-r^N/\sqrt{(N+1)!}$, others $0$. ✔ The events $G_k$ ($k\le K$) and
  $G_\infty$ are independent. On their intersection $\sup_{|z|\le1}|f-\lambda g|\le\sum_{k\le K}\delta_k/\sqrt{k!}+\varepsilon'/2\le\varepsilon'$. ✔
- $\mathbb P(G_k)\ge\delta_k^2e^{-(|c_k|+\delta_k)^2}\ge\delta_k^2e^{-4}$. ✔ $\mathbb E|\xi|=\sqrt\pi/2$, $\sum_{k>K}1/\sqrt{k!}\le2/\sqrt{(K+1)!}$, and Markov gives
  $\mathbb P(G_\infty^c)\le\frac12$ by the choice of $K$. ✔ Minimality of $K$ gives $\delta_k<1$, so $\log(1/\delta_k)=\Lambda-\frac12\log k!$. (4.1) is exact. ✔
- Constants, re-derived by hand: $\Delta=14.52+1.3863N+2\log N\le1.7N$; $K+1\le N+2+1.7N/\log N\le1.4N$;
  $\Lambda\le\frac12N\log N+(\log2-\frac12)N+2.75\log N+6.84\le\frac12N\log N+0.44N$ (the constructor's cruder $3.5\log N+7.1$ also suffices);
  $2(K+1)\Lambda\le N^2\log N+3.015N^2$ (constructor: $3.03N^2$);
  $\sum_{k\le K}\log k!\ge\frac12N^2\log N-\frac34N^2-\frac N2+\frac14$. Total excess $\le3.85N^2\le4N^2$. ✔
- Independent mpmath evaluation (60 digits; `check_41.py`) for all $100\le N<400$, every 37th $N$ up to 3000, and $N\in\{5000,10^4,3\cdot10^4\}$: all
  five intermediate inequalities hold, each with minimum slack at $N=100$ (slack 2.9 for $K+1$, 5.3 for $\Lambda$). The exact excess
  $[-\log\text{(4.1)}-\frac12N^2\log N]/N^2$ is 1.900 ($N=100$), 1.706 (150), 1.606 (200), 1.263 (5000), 1.248 ($10^4$), 1.232 ($3\cdot10^4$). This
  matches `lemmaG_check.txt`.
- Measurability: $\lambda_N\mathcal F_N$ is closed in $H$. For $2\le N<100$, $\mathbb P(N_0\ge N)\ge\mathbb P(N_0\ge100)>0$. ✔
- Consistency: Krishnapur's lower bound $e^{-\frac12m^2\log m+O(m^2)}$ for $n(r)\ge m$ comes from the same coefficient forcing, so the leading
  term is the expected one.

## 4. Theorem U
**4.1 Exact statement used.** NSV Theorem 1.4 ("long gradient curve"; `data/pdf/P037.txt` l. 219): for $R\ge1$, the probability that some gradient curve
joins $\partial Q(0,R)$ with $\partial Q(0,2R)$ is at most $Ce^{-cR(\log R)^{3/2}}$, where $Q(w,s)$ is the square centred at $w$ with side $2s$. The proof
(NSV §6) starts from an arc $\Gamma\subset Q(0,2R)$ joining the two boundaries and uses only that $U$ is monotone along it. This is exactly
what Lemma U2 supplies: the arc of $\Gamma$ between its last visit to $\partial Q(w,2R_j)$ and its first visit to $\partial Q(w,R_j)$. Translation
invariance of the law of $U$ moves the bound to every centre $w$. The constants are absolute. ✔
**4.2 Lemma U1** (deterministic, uniform in the configuration): $\overline{B(a_0)}\subset\bar D(0,\rho)$; every neighbour has
$\overline{B(b)}\cap\overline{B(a_0)}\ne\emptyset$, hence lies in $\bar D(0,2\rho)$; there are $N_0+1$ disjoint sets of area $\pi$, so $(N_0+1)\pi\le4\pi\rho^2$. ✔
(This needs "0 lies in a basin", see F2.)
**4.3 Lemma U2.** $d\le2\sup_B|z-b|$; $|z-w|_\infty\ge|z-b|/\sqrt2-R_j/2>(8/\sqrt2-\frac12)R_j=5.16R_j>2R_j$; $|b|\le\rho+2^{j+1}\rho\le64R_j$; there are
$129^2$ grid centres; $R_j(\log R_j)^{3/2}\ge2^jR_0(\log R_0)^{3/2}$; $\log R_0\ge\frac12\log\rho$ for $\rho\ge256$. Countable subadditivity of the outer
measure. ✔
**4.4 Assembly.** $\rho=\sqrt N/2$, $\log(\sqrt N/2)\ge\frac14\log N$ for $N\ge16$; finitely many small $N$ are absorbed into $C$. ✔
**4.5 Numbering (F1).** In NSV, theorems share one counter with Definition 1.1 ("the basin"). So partition = Theorem 1.2, diameter =
1.3, long gradient curve = **1.4**, distance to the sink = 1.5. Constructor A and NOTE §3 use 1.1/1.2/1.3/1.4; our paper's (N2), (N3) and §12.3
are right.

## 5. The Krishnapur claim
Krishnapur (J. Stat. Phys. 124 (2006), Theorem 1; arXiv:math/0510588): for fixed $r$ and every $\epsilon>0$,
$e^{-\frac12m^2\log m+O(m^2)}\le\mathbb P[n(r)\ge m]\le C_2(\epsilon,r)e^{-(\frac12-\epsilon)m^2\log m}$, where $n(r)$ counts zeros in the disc of radius $r$ about $0$.
With $m=N+1$ this bounds the probability that $a_0$ and $N$ neighbour sinks lie in $\bar D(0,R_0)$. So the §4 Remark (Lemma 4.1 is sharp to
leading order, since the flower event forces $N+1$ zeros into $\bar D(0,0.51)$) is correct. For discs with an arbitrary centre, add a union
bound (F3). As written, "(S3) … costs $\exp(-\frac12N^2\log N(1+o(1)))$" is two-sided. The matching lower bound is proved only for
$R_0\ge0.51$ (Theorem L); the ring radius $r\ne\frac12$ variant (§5 Remark (iii)) is unproved. If the radius grows with $N$, the fixed-$r$ theorem
does not apply.

## 6. Literature (novelty of U and L)
Searches done (2026-12-06):
- OpenAlex `filter=cites:W2080797741` (NSV GAFA 2007): 71 citing works; titles and abstracts screened. Relevant-looking ones checked further:
  the HKPV book §8.2 (Thms 8.2.7–8.2.8: partition, diameter, long curve; nothing on neighbours); gravitational allocation for Poisson points
  and on the sphere (Chatterjee–Peled–Peres–Romik 2010 ×2; Holden–Peres–Zhai 2018/2021; no neighbour counts); Abreu, JFAA 2022; Flandrin's
  2018 monograph (spectrogram geometry; Delaunay neighbours of zeros, a different object); optimal-transport papers. None bounds
  $\mathbb P(N_z>N)$.
- Full text: NSV §12.3 (question only); Nazarov–Sodin, ICM 2010, §2.2.3 (restates the question; no tail result); Abreu 2022 (introduction
  restates NSV §12.3 and ICM §2.2.3; acknowledgements thank M. Sodin "for clarifying the current (open) status of the questions in [NSV, 12.3]";
  proves only the densities 5/3, 1/3, 4/3, hence $\mathbb EN_z=8/3$); reading-group notes "Gravitational Allocation to zeroes of the Gaussian
  entire function" (Zürich 2017, lecture 6; its question list asks how overcrowding relates to basin size, nothing on neighbours); our paper §12.3
  (Q12.4 open; no lower bound; an upper bound conditional on a missing saddle large-deviation estimate, which Lemma U1 makes unnecessary).
- arXiv API (title/abstract): `gradient flow`+`Gaussian entire`; `basins`+`Gaussian entire`; `random zeroes`+`transportation`;
  `gravitational allocation`; `Gaussian entire function`+`saddle`; `Gaussian entire function`+`neighbo*`; `allocation`+`zeros`+`Gaussian analytic`;
  `Nazarov`+`Sodin`+`Volberg`. Only NSV, Abreu 2022 and unrelated hits.
- Web searches (3 queries on neighbouring-basin tails, gravitational allocation neighbour counts, and spectrogram basins 2024–2026). These found
  nothing beyond the above. One 2025 preprint on local repulsion between zeros and critical points of the GEF (arXiv:2510.06821) treats
  small-disc correlations, not neighbour counts. The OpenAlex query for citers of Abreu 2022 could not be run (the shared daily API budget
  was exhausted); the earlier screening in `catalog/openness/C1_random_zeros.md` covers it.

Verdict: **NEW AS FAR AS WE CAN TELL** for Theorem U, Theorem L and the resulting two-sided estimate
$c\sqrt N(\log N)^{3/2}\le-\log\mathbb P(N_0\ge N)\le\frac12N^2\log N+4N^2$. Calibration for any write-up:
(i) U is a short corollary of NSV Thm 1.4 (area $\pi$ + union bound); experts would find it easy, but it is not in print.
(ii) L's leading term is Krishnapur's overcrowding cost. The new content is that the whole overcrowding event, as realised by the flower,
forces $N_0\ge N$, with an explicit robust configuration that is uniform in $N$. NSV §12.3 suggest perturbations of $z^n-1$ for lower bounds on the
tails of $M$ (not $N_z$); the flower is in that spirit.
(iii) Question 12.4 is **not** answered; do not claim the order of decay.

## 7. Numerics (evidence only)
- Re-run: `code_A/margins.py` reproduces `margins.txt` exactly (only runtime warnings differ).
- `check_margins.py` (auditor): grids of up to $1604\times401$ points per region; the results are the tables in §2.3–2.4.
- `check_41.py` (auditor): mpmath evaluation of (4.1) and of its five intermediate inequalities (§3).
- `trace_flower.py` (auditor, written from scratch, independent of `sim_flower.py`). Coordinates $u=z/r$, $F(u)=u(u^N-1)+H(u)$ with
  $\sup_{|u|\le2}|H|=\eta=\text{scale}/(100N)$; scale 1 is exactly the class $\mathcal F_N$. For each $k$: real Newton for the critical point near the
  model saddle; check that it is a saddle ($|w|>r^2$) inside $\omega^k\phi(Q)$; trace both descending separatrices by RK4 in arc length (step
  $\le0.01/N$ and $\le0.1\cdot$ distance to the nearest zero; a run with step $\le0.004/N$ gave identical outcomes) until capture within $0.05/N$
  of a ring zero or $0.05$ of the centre zero. Inward flow on every capture circle was checked at 256 points. Success means one separatrix
  ends at $o$ and the other at $a_k$, for every $k$. There were 43 perturbation families per $(N,\text{scale})$: constants (4 phases);
  $(u/2)^m$ for $m\in\{1,2,N-1,N,N+1,2N\}$ (2 phases each); Blaschke factors $(u/2-b)/(1-\bar bu/2)$ (4 phases each). The Blaschke factors attain the
  Cauchy bound for $|h'|$ at a chosen point; their zero $b$ was placed at the model saddle, the ring zero, the angular midpoint between ring
  zeros, the saddle rotated by $\pi/N$, $|z|=\frac14$, and the saddle rotated by $0.3/N$. There were also 3 random polynomials.

| $N$ | scale $\times\varepsilon_N$: 1 | 100 | 3000 | 30000 |
|---|---|---|---|---|
| 10 | 43/43 | 43/43 | 12/43 ($\eta=3$) | 8/43 |
| 30 | 43/43 | 43/43 | 19/43 ($\eta=1$) | 11/43 |
| 100 | 43/43 (100/100 connections each) | 43/43 | 43/43 ($\eta=0.3$) | 12/43 ($\eta=3$) |

The configuration fails only when $\eta$ is of order 1, i.e. when the perturbation is as large as $F$ itself near the saddles. The proof's radius
$\eta=1/(100N)$ is conservative, as the constructor says; this only affects the $O(N^2)$ term. $N=10,30$ and scales above 1 lie outside
Proposition 3.7.

## 8. Fixes and editorial notes
**Required (all minor, fully specified):**
- **F1 (citation numbers).** NSV: in `constructor_A.md` §0 (Theorem U bullet, line 10), replace "NSV Thm 1.3" by "NSV Theorem 1.4". In §6
  (M2) (line 365), replace "NSV's proof of Theorem 1.3" by "of Theorem 1.4". In `NOTE.md` §3, change "NSV Thm 1.2 (diameter of the basin)"
  (line 32) to 1.3, "NSV Thm 1.3 (long gradient curve; … cited as (N3) "Theorem 1.4" in our paper)" (line 33) to "NSV Thm 1.4 (as in our
  paper's (N3))", and "NSV Thm 1.4 (distance to the sink)" (line 35) to 1.5. In NOTE §2 (line 20), change "NSV Thm 1.1 "partition"" to 1.2.
  In NOTE §7 (line 72), change "conditional on NSV Thm 1.3" to 1.4. In `catalog/openness/C1_random_zeros.md` line 215, "NSV Thm 1.2"
  (diameter) should be 1.3. NSV's own table of contents confirms this: "9 The lower bounds in theorems 1.3 and 1.5".
  Our paper [P]: the constructor's numbers are stale; the labels are right. Change "[P, §6]" for $\mathcal P_0$ (line 27) to §7,
  "Lemma 6.7 (Nmeas)" (line 30) to Lemma 7.6, "Lemma NS, eq. (6.1)" (line 33) to Lemma 7.3, eq. (7.1), and "[P, §10.3]" (line 84) to §12.3.
  NOTE §3 (line 41): "paper §9" (numerics) should be §11.
- **F2 (wording).** Constructor §1 lists "$0$ in a basin" among the properties of the translation-invariant set $\mathcal P_0$. That property is
  not translation invariant and is not part of [P]'s $\mathcal P_0$. Write "$f\in\mathcal P_0$ and $0$ lies in a basin (an a.s. event, [P] (N2))",
  and add "$0$ lies in a basin" to the hypotheses of Lemma U1. This has no effect on Theorem L, where $0\in D_0\subset B(o)$ deterministically.
- **F3 (Krishnapur claim: constructor §0 lines 17–18, §4 Remark lines 313–315, §6 (S3) line 352; NOTE §7 line 82).** State: *for fixed $R_0>0$ and $\delta>0$ there is $C(R_0,\delta)$ such that the
  probability that $N_0\ge N$ and $a_0$ together with the sinks of $N$ of its neighbours lie in one disc of radius $R_0$ is at most
  $C(R_0,\delta)\exp(-(\frac12-\delta)N^2\log N)$.* Proof: the $N+1$ zeros lie in $\bar D(a_0,2R_0)$. $\mathbb P(|a_0|>N^2)\le Ce^{-cN^{16/5}}$ (NSV Thm 1.5).
  Cover $\bar D(0,N^2)$ by $\le9N^4$ unit squares with centres $w$; then $n(D(w,2R_0+1))\ge N+1$ for some $w$. Apply translation invariance and
  Krishnapur's Theorem 1 with $r=2R_0+1$, $m=N+1$. (For discs centred at $0$, the first two steps are unnecessary.) Replace "costs
  $\exp(-\frac12N^2\log N(1+o(1)))$" by "costs at least …", or restrict the two-sided form to $R_0\ge0.51$, where Theorem L gives the matching
  bound.

**Editorial (optional):**
- **E1.** Lemma 3.2(ii) states $|E|\le0.023$ while its proof gives $0.022$; this is consistent.
- **E2.** Proposition 3.7 actually gives $N(o)\ge N$ for every $f\in\lambda\mathcal F_N$ (§1 above); $\mathcal P_0$ is used only for measurability.
- **E3.** The left-side margin of the box (0.4726 analytic vs 0.4741 asymptotic model value) is the tightest constant in Lemma 3.3. It is
  still proved correctly, but any change of $r$ or of the box must recheck it first.
