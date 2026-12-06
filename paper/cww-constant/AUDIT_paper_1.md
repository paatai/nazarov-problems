# Paper audit 1 (independent hostile referee): `paper/cww-constant/main.tex`

"On the Gaussian constant of a Bellman function associated with the Chang–Wilson–Wolff theorem", Paata Ivanisvili
(`main.pdf`, 17 pp.). Line numbers refer to `paper/cww-constant/main.tex`, which did not change during this audit.
NVV means Nazarov–Vasyunin–Volberg, arXiv:2204.01336. "TeX line" means a line of `data/src/P135/ChWW.tex`.

## Verdict: PASS WITH MINOR REVISIONS

I found no mathematical error in any claim. Theorem A, Proposition B and Theorem C (conditional on (N7)) are proved
as stated. I replayed `code/` from a clean copy in `/tmp` with at most 4 worker processes. Every stored output was
reproduced; only run times differ. The negative controls behave as the paper says.

Two revisions are required. Both are textual: a false parenthetical remark (inherited from NVV) and an inaccurate
description of how NVV reduce (N7) to computer-assisted inequalities. Neither affects any result.

### Required revisions

**R1. Line 298, end of the proof of Proposition B.** The remark "showing that $\Phi$
violates~\eqref{eq:bellman} for small $\tau$ when $0\le x<\sqrt3$" is false at $x=0$.

- There $X(0,\pm\tau)=\pm\tau/\sqrt{1-\tau^2}$ and $\Phi(-u)+\Phi(u)=\sqrt{2\pi}=2\Phi(0)$. So $\Phi$ satisfies the
  Bellman inequality at $x=0$ with equality for every $\tau$.
- The $\tau^3$-coefficient $x(x^2/3-1)$ of NVV §2.6 is zero at $x=0$, not negative.

Fix: replace "$0\le x<\sqrt3$" by "$0<x<\sqrt3$". The slip is in NVV itself (TeX lines 551–553: "the coefficient at
$\tau^3$ is negative if $0\leqslant x<\sqrt 3$"). The author may flag it the way (N3), lines 228–229, flags NVV's
"$\delta\to\infty$" typo. The proof is unaffected because it uses only $x_0\in J\subset(0,\sqrt3)$.

**R2. Lines 144–146, §1.4.** The sentence "The reverse inequality is reduced, through [NVV §§3.2, 3.3] and the hand
computation of [NVV §5], to four elementary inequalities for the nonlinear mean $M$" misdescribes NVV.

In NVV §2.7 the reverse inequality is proved by checking that the function equal to $1-\mathcal A^{-1}$ on $[0,1]$
and to $\tilde{\mathbb B}(x)=1/(1+x^2)$ on $[1,\infty)$ is a supersolution (TeX lines 606–705):

- Case 1 uses $\mathcal A(\frac{s+t}2)\ge M[\mathcal A(s),\mathcal A(t)]$ (§3.2). That inequality is reduced to the
  inequalities of §4.3 (TeX line 881) and §4.4 (TeX line 905).
- Case 3 uses the monotonicity of $\mathcal A(t)/t$ (§3.3). That is reduced to the inequality of §4.6 (TeX
  line 1011) and to the hand-checked inequality of Level 5 (TeX line 997).
- Case 3 also uses directly (TeX line 704) the §4.5 inequality
  $\frac{x_-}{\tilde x_-}\ge\frac{\tilde{\mathbb B}(x_+)-\tilde{\mathbb B}(\tilde x_+)}{\tilde{\mathbb B}(1)-\tilde{\mathbb B}(\tilde x_+)}$.

So the §4.5 inequality is not reached "through §§3.2, 3.3", and it is not an inequality for $M$ alone, because it
involves $1/(1+x^2)$. This is the one inequality that still lacks a hand proof (line 148). The title of [Iv] also
speaks of "three nonlinear-mean inequalities".

Suggested replacement for lines 144–146, up to "whose proofs":

> The reverse inequality is proved in [NVV, §2.7] by checking that the function equal to $1-\mathcal A^{-1}$ on
> $[0,1]$ and to $1/(1+x^2)$ on $[1,\infty)$ is a supersolution. Through [NVV, §§3.2, 3.3] and the hand computation
> of [NVV, §5], this check is reduced to four elementary inequalities: three for the nonlinear mean $M$ of
> Section 2 [NVV, §§4.3, 4.4, 4.6], and one, used directly in Case 3 of [NVV, §2.7], that also involves $1/(1+x^2)$
> [NVV, §4.5]. Their proofs are computer-assisted: …

The rest of the passage (lines 146–149: exact rational and integer arithmetic, NVV §§0.2 and 4.2; [Iv] covers
§§4.3, 4.4 and 4.6; no hand proof of §4.5) is accurate.

### Optional suggestions (not required for acceptance)

- **O1, line 354.** "$\mathbb B(X)\ge w_0=1$": the invariant (I) gives only $w_0\le\mathbb B(0)=1$. The value
  $w_0=1$ does hold for the certificate (it starts at 1 and is never decreased), but the lemma does not need it.
  Write "$\mathbb B(X)=1\ge w_0$".
- **O2, lines 368–370.** For $k=K$ the script returns $\lambda'=\mathrm{lo}(\Lambda)$ without clipping
  (`code/lower_rigorous.py`, `landing`, lines 136–138). That value already lies in $(0,\lambda]$ because
  $0<\Phi(\bar X)\le T_K$, so the lemma's hypotheses hold (checked for all 189 such records, §2.3). But "clipped to
  $[0,1]$" is not literally what the code does in this case. Say "(for $k=K$ no clipping is needed)".
- **O3, lines 748–749 (Remark).** "It is limited by the size of the dilation, not by $W$" is misleading: the
  admissible dilation is itself limited by the accuracy of $W$, as the next sentence about $p=22$ shows. Suggested
  wording: "the width is essentially the cost of the dilation, and the size of the dilation is in turn limited by
  the accuracy of $W$: with the same $W$ the verification does not succeed for $p=22$."
- **O4, lines 770–771.** "Whether $W(\lambda\,\cdot)$ is a supersolution for $p=22$ is not decided." This claims
  nothing beyond what the paper's computation shows, so it is acceptable. "Is not decided by this computation" would
  be more precise.
  - If the author adds anything here, the first failure (near $(1.0011,0.0011)$, at the depth limit, just above
    the small-$\tau$ region) must not be presented as evidence that $D<0$ there (see §3).
- **O5, line 58 (abstract) and line 931 (Question 1).** "Numerically $c\approx1.2861124774$." The evidence
  (Theorem A, the saturated chain values of Lemma 6.1, and $W_*$) consists of lower bounds only. The rigorous
  enclosure has width $2.3\cdot10^{-6}$. Lines 172–173 ("we believe") and 867–869 ("we take this as evidence … not
  certified") are worded correctly. Align the abstract and Question 1 with them, e.g. "Numerical lower bounds
  saturate at $1.2861124774$, and we believe this is $c$ to ten digits."
- **O6, lines 864–869.** Lemma 6.1 is proved by hand and its hypotheses involve finitely many explicit numbers.
  - Evaluating $D_7$ in ball arithmetic would take a few lines of code.
  - It would give a rigorous $c\ge1.28611247743893$, improving Theorem A(i) by $1.96\cdot10^{-10}$ with a much
    smaller certificate.
  - The verified record contains such a certified chain bound, $c\ge1.286112477438929$.
- **O7, `code/upper_verify.py` line 10.** The docstring says "Reduction (see constructor_A.md)", but that file is
  not in `code/`. Point to Section 5 of the paper instead.
- **O8, code robustness.**
  - In `upper_verify.py`, `lemma_tau0`, line 324, `max(0.0, up(float(br.upper())))` would silently turn a NaN into
    0. Here all inputs are finite ($\tau_h\le\frac12$, $1\le y\le x^*$), so there is no effect. An explicit
    finiteness assertion would make this visibly safe. Elsewhere, a NaN test value makes the `>= 0` acceptance test
    false, which errs on the safe side.
  - `negtest_full.py` hard-codes `Pool(8, …)`, while `upper_verify.py` takes the process count as an argument. A
    parameter would make replays on smaller machines easier.
- **O9, bibliography.** For [Iv], give the URL of the note. For [NVV], optionally add the Russian original, Algebra i
  Analiz 33 (2021), no. 4, 66–106.

## 1. Mathematics (line by line)

### 1.1 Results of NVV used, (N1)–(N7) at lines 216–240, checked against the TeX

| Item | NVV location (TeX lines) | Check |
|---|---|---|
| (N1) continuity, monotonicity, $\mathbb B=1$ on $(-\infty,0]$, reduction to finite Haar sums with $\Vert Sf\Vert_\infty<1$ | §2.2 (259–341) | exact |
| (N2)(a) Bellman inequality, equivalent triple form | §2.3 (383–419) | exact |
| (N2)(b) $\mathbb B$ is the least supersolution | §2.3 (385–409) | exact; a supersolution is non-increasing, non-negative, continuous, $=1$ on $(-\infty,0]$, and satisfies the Bellman inequality |
| (N2)(c) enough to check non-negative triples, for non-increasing $B$ with $B=1$ on $(-\infty,0]$ | §2.3 (421–431) | exact; the case $x_-<0$ reduces to $\tau=x$ |
| (N3) $V_{\mathbb B}$ concave, $\mathbb B/\Phi$ non-decreasing on $\mathbb R$ | §2.4 (433–485; 463–468) | exact; the "$\delta\to\infty$" typo at TeX line 483 is correctly flagged |
| (N4) $\mathbb B\le1/(1+x^2)$, strictly decreasing on $[0,\infty)$, $\mathbb B(x)\to0$ | §2.5 (485–531), §3.1 (772–835) | exact; no Level-4 input |
| (N5) $\mathbb B(1)=\frac12$, with $f=h_I$ | §2.7 (588–591) | exact |
| (N6) $\Phi$ satisfies the Bellman inequality for $x\ge\sqrt3$; $\mathbb B=c\Phi$ on $[\sqrt3,\infty)$; $\mathbb B\le c\Phi$ on $\mathbb R$ | §2.6 (531–586; 567–570) | exact |
| (N7) $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$, computer-assisted | §2.7 (586–705) | exact; see R2 for the description |

The claim that (N1)–(N6) are computer-free holds. The only references to Level 4 (TeX lines 704, 881, 905 and 1011)
lie inside the proof of (N7). The usage statement at lines 239–240 also holds: Theorem A uses (N1)–(N5) and
Proposition B uses (N2)–(N4) and (N6). In the proof of Theorem A, (N6) appears only in a parenthetical remark
(lines 419–420) explaining why the script's maximum over all nodes is harmless; the maximum is attained at
$x_v<\sqrt3$. Theorem A also uses Lemma 2.1, the "$\ge$" half of NVV §2.7 (TeX lines 592–605), which is proved by
hand.

### 1.2 Lemmas and proofs

- **Preliminaries (lines 197–283).** Lemma 2.1 (bridge) and Lemma 2.2 (chord) are correct. For Lemma 2.3 ($h'$) I
  re-derived the following: $m',a',b'$; $\gamma(a)=Ee^{q}$ and $\gamma(b)=Ee^{-q}$; the identity
  $y\tau\cosh q-\sinh q=-q\tau^2[\cosh q-q^2\vartheta/(3\tau^2)]$; the final formula for $P$; and the series for
  $\vartheta$, which gives $\vartheta\ge1$.
- **Proposition B (lines 285–303).** The main argument is correct: $\alpha>0$ by (N4), the bracket tends to
  $1-x_0^2/3>0$, so $h<0$ for small $\tau$, which contradicts (N2)(a). Parts (a)–(c) are correct. The only problem is
  the remark in R1.
- **Rounding (lines 306–325).** Correct; the code is consistent with it (§2.3 below).
- **Certificate (lines 327–348).** I confirmed from `rf2f.npz` the counts and the value of $\xi_{2048}$: 7649 nodes
  ($K=7648$), 5600 grid nodes, 4073 of them in $(1,\sqrt3)$, $\xi_{2048}=1-2^{-53}$. The initial values satisfy (I)
  by (N1) and Lemma 2.1.
- **Landing lemma 4.1 (lines 351–365).** Correct. The case $k=K$ uses $V_{\mathbb B}(0)=0$ from (N4); see O1 and O2.
- **Sweep lemma 4.2 (lines 372–405).** Correct.
  - Bellman step: the landing bounds are multiplied and added in round-down arithmetic, then halved.
  - Monotone step: valid by (N1).
  - Hull step: $\lambda=\min\{\mathrm{dn}(\mathrm{num}/\mathrm{den}),1\}\le\lambda^*$, because
    $\mathrm{num}\le T_k-T_l$ and $\mathrm{den}\ge T_j-T_l$. The bound is monotone in $\lambda$ since $w_j\ge w_l$,
    and it remains valid even if $\lambda<0$.
  - The invariant is preserved, and the replay reaches a fixed point at sweep 191 (line 410).
- **Bound for $c$ (lines 406–420).** Correct. The maximum is attained at $x_v=1.7310625$ and equals
  $1.286112477243329\ldots$.
- **$W_*$ (lines 422–447).** Reproduced: 4072 starting nodes, 1037 deletions, $N+1=3035$ nodes, $x_1=1.0004375$,
  $\omega_1=0.49967446890649503$, $c_W=1.28611247724332935\ldots$.
  - Independently of the arb check, I recomputed all slopes of $V_{W_*}$ and $c_W-s_{N-1}$ with 60-digit mpmath from
    the binary64 data. The smallest slope increment is $1.8\cdot10^{-13}>0$, and all $\omega_k$ are strictly
    decreasing. So concavity, Theorem A(ii), is confirmed.
- **Theorem A(ii), $W_*\le\mathbb B$ on $[1,\infty)$.** Correct. On the cells it follows from the chord lemma and
  (N3). On $[x_v,\infty)$ it follows from (N3): $\mathbb B/\Phi\ge\mathbb B(x_v)/\Phi(x_v)\ge c_W$.
- **Section 5.**
  - Lemma 5.1 (lines 490–510) is correct, including the junction at $t_0=\Phi(1)$: $s_0\ge$ the chord slope of
    $V_{\mathbb B}$ $\ge(V_{\mathbb B})'_-(t_0)\ge(V_{\mathbb B})'_+(t_0)$.
  - Lemma 5.2, the reduction (lines 513–532), is correct. I re-derived
    $\lambda M[a/\lambda,b/\lambda]=y/\sqrt{1+\varepsilon\tau^2}$ and the correspondence $a\ge0\iff\tau\le y$, which
    covers the boundary triples $(0,x,X(x,x))$ needed for (N2)(c).
  - Lemma 5.3, the automatic regions (lines 534–541), is correct. Since $W:=\mathbb B$ on $(-\infty,1]$ by
    definition (line 486), this lemma does not use (N7), as the paper says (lines 487 and 698–701).
  - Lemma 5.4, Jensen (lines 547–553), is correct; it uses that $V_W$ is concave and non-decreasing.
  - Lemma 5.5, small $\tau$ (lines 555–573), is correct. Each factor's monotonicity in $\tau$ and $y$ is as claimed.
    `lemma_tau0` (code lines 316–339) implements the displayed inequality in ball arithmetic, with the bracket
    replaced by its upper endpoint rounded up and clipped at 0.
  - Lemma 5.6, the pointwise enclosures (lines 575–607), and the ranges and box tests (lines 609–677) are correct.
    The tests are (A) monotone, (B) second-order Taylor with Hessian enclosures over the whole box, and (C) minimum
    of lines.
  - The computation (lines 679–701) agrees with the replay (§2): 329,369 boxes, 1,090 by (A), 164,900 by (B)/(C),
    no failure; $\tau_0$ from 0.00120 to 0.01424; depth 59 in the first strip.
  - The proof of Theorem C (lines 703–721) is correct, including $0\le\mathbb B-W\le c_W(1-\lambda)xe^{-\lambda^2x^2/2}\le3.72\cdot10^{-7}$.
  - $x^*=1.7320508075688774$ is indeed the binary64 successor of the nearest binary64 to $\sqrt3$, which is
    $1.7320508075688772<\sqrt3$, so $x^*>\sqrt3$.
- **Section 6 (evidence only).** Lemma 6.1 is correct; it uses (N2)(a), (N5), and (N6) including
  $\mathbb B\le c\Phi$ on $\mathbb R$. All numbers I checked against `out_survey.txt`, `out_structure_p21.txt` and
  `out_chain.txt` agree:
  - the jump intervals, including $[1.4053,1.4077]$ with $x_+\in[2.595,2.648]$;
  - the cascade values 1.4554/1.4311/1.4805 and 1.5612/1.5338/1.5897;
  - the slopes 0.5933 and 1.2270;
  - the counts of runs and jumps;
  - the cascade table (1.0416 ≈ $M[1,1.0851]$, etc.) and the chain table.

## 2. Computer-assisted parts

### 2.1 Replay

I copied `paper/cww-constant/code/` to `/tmp/audit1/code` and checked `MD5SUMS.txt`; all 18 listed files matched. I
ran every step of `replay.sh` with at most 4 worker processes:

- `upper_verify.py` takes the process count as its 7th argument, so I passed `0 2 4`.
- For `negtest_full.py`, which hard-codes `Pool(8, …)`, I ran a copy in `/tmp` with `Pool(4, …)`. Nothing else was
  changed.

The repository files were not modified. The machine was shared and heavily loaded, so the run times are longer than
those in Table 6.

| Step | Result of my replay | Same as stored output (times ignored) |
|---|---|---|
| `check_lower.py rf2f.npz` | fixed point after 191 sweeps; stored $\le$ replayed; $c\ge1.286112477243329\ldots$ | yes |
| `upper_verify.py rf2f.npz 21 14 192` | `VERIFIED`, 329,369 boxes, 0 fails, $c\le1.286114748407$ | yes |
| `structure.py rf2f.npz 21` | kinks of $V_W$; slopes 0.593319 and 1.227034 at $\Phi(1)$ | yes |
| `enclosure_table.py`, `constants.py` | Tables 1–2; constants, including the dilation cost $2.2712\cdot10^{-6}$ | yes |
| `negclaim.py` ($p=21,30,34$) | $-3.07\cdot10^{-7}$, $-3.59\cdot10^{-10}$, $+2.264\cdot10^{-10}$ | yes |
| `upper_selftest.py`, `range_recheck.py`, `upper_selftest2/3/4.py` | as described at lines 772–784 | yes |
| `structure_survey.py`, `chain_value.py` | Section 6 data | yes |
| `negtest_full.py rf2f.npz 34 192 30000` | 191 of 192 strips fail | yes |
| `upper_verify.py rf2f.npz 22 14 192` | candidate $c\le1.286113612825$ not verified: 5 of 192 strips fail (8,530,460 boxes, 3,986,764 failed) | yes |

### 2.2 Negative controls

They behave as stated (lines 752–771).

- $p=34$: `negclaim.py` proves rigorously that $\mathbb B(x)>W(\lambda x)$ at a cell midpoint: the gap is evaluated in
  ball arithmetic, after asserting $Y_1>\sqrt3$. So $W(\lambda\,\cdot)$ is not a supersolution, and the verifier
  rejects it in 191 of 192 strips. The verifier is not vacuous.
- $p=22$: there are five failing strips, at the reported places.
  - One is near $(1.00106,0.00106)$, with 51 failed boxes at depth 61, i.e. the depth limit.
  - Four exhaust the box budget of $2\cdot10^6$, near $(1.04159,0.04250)$, $(1.10760,0.02281)$, $(1.13069,0.04681)$
    and $(1.15442,0.02403)$.
  - To four digits these are the level-3 and level-4 cascade kinks of Table 4 together with their extremal
    splittings. For example, at $(1.0416,0.0425)$ one has $a\approx1.0000006$ and $b\approx1.0851$.

### 2.3 Code against paper (spot checks)

- **Directed rounding.**
  - `dn`/`up` are one-ulp `nextafter` steps after each binary64 operation.
  - `Lvals` computes $\mathrm{dn}(\mathrm{dn}(w_{k_L}\lambda_L)+\mathrm{dn}(w_{k_R}\lambda_R))$.
  - The Bellman step computes $\mathrm{dn}(\frac12\,\mathrm{dn}(L_0+L_1))$.
  - In the hull step, num, den, $\lambda$ and the value are rounded as described in §1.2.
- **Landing.**
  - $k$ is found with `searchsorted`, so $\xi_k\le\bar X<\xi_{k+1}$.
  - $\bar X=\mathrm{hi}(\cdot)$, and $\Lambda$ is a 128-bit ball.
  - $\lambda'=\mathrm{lo}(\Lambda)$, clipped except at $k=K$ (O2).
  - $\mu'=\mathrm{lo}(1-\lambda')$, clipped at 0.
  - The virtual node has value 0.
  - I rebuilt the certificate and recomputed every one of its 134,400 landing records independently in 50-digit
    mpmath. All satisfy the hypotheses of Lemma 4.1: $\bar X\ge X$, the correct cell $k$, $0\le\lambda'\le\lambda$
    (smallest margin $3\cdot10^{-20}$) and $0\le\mu'\le1-\lambda'$. This includes the 189 records with $k=K$.
- **Bridge nodes.** These are $\mathrm{lo}$ of the $\mathcal A$-balls, with an assertion that they are strictly
  increasing.
- **Uncertain node balls in the upper verifier.**
  - Cells are located with both endpoints $\mathcal A^{\rm lo}_j,\mathcal A^{\rm hi}_j$.
  - $W^{\rm low}$ and $W^{\rm up}$ fall back to the safe neighbouring value whenever the position of $z$ relative to
    a node ball is not certified.
  - The candidate lines $\ell^B_j$ are taken only at certified positions (lines 601–607 and 652–658).
- **Ranges.** When $t_0y_0\le1\le t_1y_0$ (up to $10^{-9}$ slack, on the safe side), the extremum of $a$ is
  $\sqrt{y_0^2-1}$. Boxes with $t_1=1$ are handled by test (A) only.
- **Taylor test.** It uses exact arb centres and radii, and Hessian enclosures over $[y_0,y_1]$ (`arb(y0).union(arb(y1))`).
- **Acceptance.** `VERIFIED` is printed only if every one of the 192 strips returned and none had a failure. A strip
  fails if depth exceeds 60 or the number of boxes exceeds $2\cdot10^6$. The final bound uses $z=\mathrm{lo}(\lambda\sqrt3)$
  with the assertion $x_v\le z$.
- **`check_lower.py`.** It rebuilds the nodes from `grid`, `nbridge` and the stored move lists, asserts that the node
  set equals the stored `xi`, sweeps until no value changes, and asserts that the stored values are $\le$ the
  replayed ones. This matches lines 408–412.

## 3. Consistency with the verified record, credit, novelty, bibliography

- **Constants.** Theorem A ($1.286112477243$) and Theorem C ($1.286114748407$, rounded up from
  $1.2861147484065\ldots$) agree with `targets/cww-constant/AUDIT.md`. So do the enclosure
  $0.1342143200\le\mathbb B(\sqrt3)\le0.1342145571$ and the bound $3.72\cdot10^{-7}$. The record's independent
  certified lower bound $1.286112477438929$ (chains) is consistent with Theorem A and slightly stronger (O6).
- **$p=22$.** The record certifies $D<0$ at $p=22$ near $y\approx1.1544$ and $y\approx1.1076$. It also certifies
  $D\ge0$ near $(1.0011,0.001)$, where the constructor's failure was an artefact of a weaker small-$\tau$ test.
  - The paper does not call any of the five failures genuine.
  - It describes the first one only as a depth-limit failure.
  - It concludes "not decided" (lines 767–771).
  - This claims less than is known, never more, as required. The sentence at lines 748–749 ("the verification does
    not succeed for $p=22$") is factual.
- **Proposition B** matches the record ("valid, new but elementary"). The paper presents it as a short argument
  without a computer and credits NVV §2.6 for the underlying computation.
- **Chang–Wilson–Wolff credit.** $\mathbb B\le e^{-x^2/2}$ is attributed to [CWW, Theorem 3.1], with [IT, (1.3)]
  (lines 75–77). The bound $c\le e^{-3/2}/\Phi(\sqrt3)$ is presented as immediate from CWW (lines 98–102) and not
  claimed as new. This agrees with the record ("not new; credit CWW 1985, Theorem 3.1").
- **NVV credit.** Every input is cited with its section. The quotation at lines 86–92 matches NVV's TeX verbatim,
  and both quoted items are on page 4 of the arXiv PDF (`data/pdf/P135_arxiv.pdf`), as stated at line 85.
- **Novelty.**
  - The citation index OpenAlex lists 0 citing works for the journal version (DOI 10.1090/spmj/1719).
  - The record's literature search found only [Iv], which does not compute $c$ or treat $(1,\sqrt3)$.
  - A web search found no later computation of $c$.
  - The paper claims no priority beyond "We are not aware of other bounds in the literature" (line 102), which is
    supported.
- **Bibliography (checked against Crossref).**
  - [CWW]: Comment. Math. Helv. 60 (1985), no. 1, 217–246. Correct.
  - [IT]: Trans. Amer. Math. Soc. 372 (2019), no. 2, 1139–1157. Correct.
  - [Joh]: vol. 66 (2017), no. 8, 1281–1292. Correct.
  - [NVV]: St. Petersburg Math. J. 33 (2022), no. 4, 633–659. Correct.
  - [SVZZ]: Math. Z. 302 (2022), no. 1, 181–217. Correct.
  - [Iv]: the note exists on the author's web page, is dated 15 October 2026, and gives hand proofs of the
    inequalities of NVV §§4.3, 4.4 and 4.6, as stated at lines 147–148.

## 4. Writing rules and compilation

- **Author.** The sole author is Paata Ivanisvili, in `\author` and in the PDF metadata.
- **Names.** In `main.tex` and in `code/`, a search for company and product names finds them only in the
  acknowledgment line (line 950). That line is the last line of the text before the bibliography.
- **Compilation.** A copy compiled in `/tmp` (three `pdflatex` runs) gives 17 pages with no warnings and no undefined
  references. Its extracted text is identical to that of the committed `main.pdf`.

## Re-review of the revision

This section reviews the revised `main.tex` (md5 `99941d6d…`, 1006 lines), `main.pdf` (md5 `2febe8b3…`) and `code/`
against `REVISIONS.md`. Line numbers in this section refer to the revised `main.tex`. I did not open `AUDIT_paper_2.md`.

### Final verdict: PASS WITH MINOR REVISIONS

Both required revisions of the first report are made correctly. The new treatment of $p=22$ is correct, and both of
its claims are proved. First, $W(\lambda\,\cdot)$ is a supersolution for no $\lambda\in[1-2^{-22},1]$, and this needs
no (N7). Second, the failure in the first strip is an artefact of the small-$\tau$ test. `p22_failure.py` reproduces
its stored output byte for byte from a clean copy, and my independent evaluation confirms the counterexample. A full
replay with at most 4 worker processes reproduces every stored output apart from run times, and the paper compiles
cleanly. One new sentence states a conditional conclusion without its hypothesis (R3); it needs a one-phrase fix. I
found no other new error.

### Required revision

**R3. Lines 789–790.** "Together with Theorem~\ref{thmC}, $p=21$ is the largest exponent for which
$W((1-2^{-p})\,\cdot)$ is a supersolution."

- The half "not for $p\ge22$" is proved in this paragraph without (N7).
- The half "for $p=21$" is Theorem C, which assumes (N7).
- This is the only place in the paper where a consequence of Theorem C is stated without its hypothesis.

Suggested wording: "Together with Theorem~\ref{thmC}, and conditionally on~\ref{N7}, $p=21$ is the largest integer
$p$ for which …". The word "integer" matters because non-integer $p\in(21,22)$ is not decided.

### 1. The two required revisions of the first report

- **R1, now lines 302–305.** The remark now says "$0<x<\sqrt3$". It adds three points: NVV state the remark for
  $0\le x<\sqrt3$; at $x=0$ the coefficient of $\tau^3$ vanishes; and there $\Phi$ satisfies the Bellman inequality
  with equality, because $\Phi(-u)+\Phi(u)=\sqrt{2\pi}=2\Phi(0)$. Correct.
- **R2, now lines 144–152.** The text now describes NVV §2.7 accurately.
  - The reverse inequality is proved by checking that a certain function is a supersolution: $1$ on
    $(-\infty,0]$, $1-\mathcal A^{-1}$ on $[0,1]$ and $1/(1+x^2)$ on $[1,\infty)$.
  - Through §§3.2, 3.3 and the hand computation of §5, this check reduces to three inequalities for $M$ (§§4.3,
    4.4, 4.6) and one inequality involving $1/(1+x^2)$ (§4.5), used directly in Case 3 of §2.7.

  This matches the NVV source (TeX lines 611, 704, 881, 905, 997, 1011). NVV §5 ("Level 5") is a single numerical
  inequality that NVV verify by hand (TeX line 1910), so "hand computation" is right. Correct.

### 2. The new treatment of $p=22$ (lines 777–800; Remark, lines 754–759)

**Claim 1: $W(\lambda\,\cdot)$ is a supersolution for no $\lambda\in[1-2^{-22},1]$.**

- *Argument.* At $(y,\tau)=(1.1306860061,0.0468089860)$ the points $a$, $m$ and $b$ lie in $(1,x_v)$, so only $W_*$
  is involved. Put $x_-=a/\lambda$ and $x_+=b/\lambda$. The identity $\lambda M[a/\lambda,b/\lambda]=m$ from the proof
  of Lemma 5.2 gives $x=M[x_-,x_+]=m/\lambda$. Hence $D(y,\tau)=U(x)-\frac12[U(x_-)+U(x_+)]$, so $D<0$ means that $U$
  violates the Bellman inequality. (N7) is not used, since $W=W_*$ on $[1,\infty)$ by definition. Correct.
- *Code.* I read `p22_failure.py` in full.
  - The points are entered as decimal strings, so the 200-bit balls contain the exact decimals.
  - $\lambda=1-2^{-22}$ and $\varepsilon=\lambda^{-2}-1$ are computed in ball arithmetic.
  - Each of $a$, $m$ and $b$ is certified to lie strictly inside one cell $[x_k,x_{k+1}]\subset[1,x_v]$. $W_*$ is
    evaluated there by its definition: affine in $\Phi$ between the two nodes.
  - "$D<0$" is an arb comparison, which holds only if the whole ball is negative.

  Correct.
- *Independent check.* I evaluated the Bellman defect $U(x)-\frac12[U(x_-)+U(x_+)]$ at the triple
  $(a/\lambda,\,M[a/\lambda,b/\lambda],\,b/\lambda)$ with mpmath at 60 digits. This used my own implementation of
  $W_*$ from the nodes.
  - For $p=22$ the defect agrees with the script to the printed digits at all four points: $-2.820672\cdot10^{-10}$,
    $-7.565666\cdot10^{-11}$, $-4.318460\cdot10^{-11}$ and $-3.278936\cdot10^{-11}$.
  - For $p=21$ it is positive at all four points.
  - The identity $\lambda M[a/\lambda,b/\lambda]=m$ holds to $10^{-50}$.
  - The defect decreases further for $p=23$, $p=30$ and $\lambda=1$.
- *Monotonicity in $\lambda$.* Fix $(y,\tau)$.
  - $a=X(y,-\tau)$ and $b=X(y,\tau)$ do not involve $\lambda$.
  - $\varepsilon=\lambda^{-2}-1$ decreases with $\lambda$, so $m=y/\sqrt{1+\varepsilon\tau^2}$ increases with
    $\lambda$.
  - $W$ is non-increasing, so $W(m)$, and hence $D(y,\tau)$, does not increase with $\lambda$.

  So the same $(y,\tau)$ gives a violating triple for every $\lambda\in[1-2^{-22},1]$. Correct. For $\lambda=1$ this
  says that $W$ itself is not a supersolution, which is consistent with the need for a dilation.
- *The other three points.* They lie in strips 11, 29 and 41, and the first point lies in strip 35. These are
  exactly the four strips whose box budget is exhausted in `out_upper_verify_p22.txt`.
  - The quoted locations $(1.0416,0.0425)$, $(1.1076,0.0228)$, $(1.1307,0.0468)$ and $(1.1544,0.0240)$ match the
    failed boxes printed there.
  - The four $y$-values are kinks of levels 3 and 4 in the cascade table (lines 874–875).
  - The bound $D\le-3.27\cdot10^{-11}$ holds at all three points; the largest of the three values is
    $-3.2789\cdot10^{-11}$.

**Claim 2: the failure in the first strip is an artefact of the small-$\tau$ test.**

- *Derivation.* In the proof of Lemma 5.5 the explicit factor $\tau^2$ appears only in the negative term of $P$.
  All other factors are bounded uniformly for $0<\tau\le\tau_h$.
  - Keeping $\sigma^2$ gives $P(\sigma)\ge\kappa_0-\kappa_1\sigma^2$.
  - Integrating $h'(\sigma)=y\sigma e^{-y^2/2}P(\sigma)$ from $0$ gives
    $h(\tau)\ge\frac12y\tau^2e^{-y^2/2}(\kappa_0-\frac12\kappa_1\tau_h^2)$ for $0<\tau\le\tau_h$.
  - This lower bound is positive under the halved condition.

  Correct. The halved condition is monotone in $\tau_h$: its left side decreases and its right side increases. So its
  certification at $\tau_0'=0.00119604$ also covers the quoted $\tau_h=0.001196$.
- *Coverage.* `verify_strip` processes its stack until it is empty and records every box that reaches the depth
  limit or the box budget. So `fails` is the complete set of uncertified boxes.
  - At $p=22$ the first strip used $39{,}309$ boxes, far below the budget.
  - All $51$ failed boxes lie in $[1.00084867,1.00105743]\times[0.00084903,0.00105799]$, inside the strip and below
    $\tau_0'$.

  Hence $D\ge0$ on the whole first strip at $p=22$, and "artefact" is justified.

### 3. Other changed passages

I compared the revised `main.tex` line by line with the audited version and found no new error. Besides the items
above, the changes are:

- the abstract, lines 58–60 ("saturate at $1.2861124774$"). This agrees with lines 175–176 and 895–897, where the
  uncertified chain values saturate at $1.28611247743893$;
- "lower solution" replaced by "lower bound" (lines 59, 171, 188 and 816, and in code comments);
- the grammar at lines 129–130;
- the role of (N6) at lines 243–244. This is correct: Theorem A uses (N6) only to identify $c$;
- my optional items O1 (line 362), O2 (lines 377–379), O3 (the Remark), O5 (the abstract and Question 1), O7 and O8;
- lines 704–705, which match `out_selftest1.txt` (sampled minimum $D=5.09\cdot10^{-13}$ at $(1.00122,0.00120)$);
- line 925, "three full runs" of the box verifier: $p=21$, the $p=34$ control and $p=22$;
- Table 6, whose times all match the stored `timings.txt`;
- the NVV translation note (lines 999–1000).

O6 (certifying the chain bound) was not taken up. That is acceptable, because the chain values are clearly marked as
uncertified. [Iv] still has no URL, which is also acceptable.

In the code:

- `upper_verify.py`, `negtest_full.py` and `structure_survey.py` changed only in docstrings and comments, apart from
  two additions: `assert math.isfinite(bu)` in `lemma_tau0`, and the optional `nproc` argument of `negtest_full.py`.
- `replay.sh` gained one step, for `p22_failure.py`.

None of these changes alters a computed result.

### 4. Replay

- On a clean copy in `/tmp`, `md5sum -c MD5SUMS.txt` reports all 19 files OK. The md5s of `main.tex`, `main.pdf`,
  `MD5SUMS.txt`, `out_p22_failure.txt` and `timings.txt` agree with `REVISIONS.md`.
- `p22_failure.py rf2f.npz`, run on its own from the clean copy, reproduces `out_p22_failure.txt` byte for byte
  (md5 `0b49735d…`) in about 5 s.
- I replayed all 16 steps of the revised `replay.sh` on a clean copy with at most 4 worker processes
  (`upper_verify.py … 0 2 4` and `negtest_full.py … 30000 4`).
  - Twelve outputs are byte-identical to the stored ones.
  - The other four differ only in run times: `check_lower`, `upper_verify` for $p=21$ and for $p=22$, and
    `negtest_p34`.
  - For $p=21$ the verifier reports $329{,}369$ boxes, 0 failures and "VERIFIED … $c\le1.286114748407$".
  - For $p=22$ it reports the same five failing strips and $8{,}530{,}460$ boxes in total.
  - After the replay, the md5s of the scripts, the data and `replay.sh` equal the stored `MD5SUMS.txt`.

### 5. Compilation and writing rules

- I compiled a copy of `main.tex` in `/tmp` with three `pdflatex` runs. The result has 17 pages, no warnings, no
  undefined references and all fonts embedded. Its extracted text is identical to that of the committed `main.pdf`.
- The sole author is Paata Ivanisvili. Company and product names occur only on the project's standard acknowledgment
  line (now line 982), and nowhere in `code/`.

### 6. Correction to the first report

In Section 3 of the first report I listed [CWW] as "no. 1 … Correct", following Crossref. That was wrong.

- The publisher's online listing puts all of volume 60 (pp. 1–655) under a single "Issue 1", so the issue number
  there carries no information.
- In the same listing, book notices on p. 172 close the first printed issue.
- Pages 336 and 496 are missing from the page sequence; they mark the ends of the second and third issues.
- So pp. 217–246 lie in no. 2. This agrees with the printed code 0010-2571/85/020217-30 and with MR0800004, both as
  cited in `REVISIONS.md`. (The scan itself was not accessible to me.)

The revised "no. 2" is correct.

### Optional suggestions

- Line 781: "The first four failures are genuine" can be read as the failures in the first four strips. In strip
  order, though, the first failing strip is the artefact. "These four failures are genuine" avoids the ambiguity.
- Lines 763–764 say that the runs of the controls subsection "are not part of the proof". The $p=22$ paragraph now
  contains a certified statement. It is still not used in the proofs of the theorems, and saying so in one clause
  would prevent confusion.

## Re-review, round 2

This round checks the change listed under "Second round" in `REVISIONS.md`. The files checked are `main.tex`
(md5 `bb9cf18b…`) and `main.pdf` (md5 `86b9732c…`).

### Final verdict: PASS

- **R3 is fixed (lines 789–791).** The sentence now makes two separate statements:
  - the failure for $\lambda\in[1-2^{-22},1]$ does not use (N7);
  - combined with Theorem C, which is conditional on (N7), $p=21$ is the largest exponent for which
    $W((1-2^{-p})\,\cdot)$ is a supersolution, conditionally on (N7).

  This is exactly what is proved. R1, R2 and R3 are now all made, and the paper claims nothing beyond what it proves.
- **Nothing else changed.** I compared the files with the version re-reviewed above (`main.tex` md5 `99941d6d…`).
  - In `main.tex`, the only changed lines are 789–791.
  - Every file in `code/` is identical to my snapshot from that re-review, so the replay results above still hold.
- **Compilation.** I compiled a copy in `/tmp` with three `pdflatex` runs.
  - It has 17 pages, no warnings, no undefined references and all fonts embedded.
  - Its extracted text is identical to that of the committed `main.pdf`.
  - Compared word by word with the previous PDF, it differs only in the new words of this sentence and in the
    extraction order of one paragraph that the reflow moved across a page break.

Optional, not required:

- The new sentence says "conditional on (N7)" and then "conditionally on (N7)"; one of the two would suffice.
- "Largest integer $p$" would be more precise than "largest exponent", since non-integer $p\in(21,22)$ is not
  decided. In the paper, however, $p$ takes only integer values (line 495 and the scripts), so the integer reading is
  the natural one.
