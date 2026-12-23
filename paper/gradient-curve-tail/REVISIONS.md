# gradient-curve-tail: revisions after the paper audits

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned **PASS WITH MINOR REVISIONS**. This file records what
each auditor asked and what was done. The audited version was `main.tex` with md5 `6c4c2523…` (601 lines, 12 pages).
The revised version has 654 lines and 13 pages.

Numbering: Theorem 1, Theorem 2 and Proposition 3 are now Theorem A, Theorem B and Proposition C (audit 1, S7). The
auditors' item labels below use the old names. The new statements are Lemma 4.7 and Remark 3.4. All other theorem,
lemma, remark and equation numbers are unchanged.

## Required changes

### Lower bound for the depth tail (audit 1 R1–R4, audit 2 R1; also audit 1 S1 and audit 2 O4)
**Asked.** The paper presented P{Dep(a_0) > K} ≳ e^{−2K} as a fact in four places: the abstract, §1.3 (the `≈`
display and "this is the limit of the method"), the title and body of Remark 5.2, and §7 ("provided the depth tail …
has the right order"). Only the upper bound (Lemma 4.6) is proved. The fix could go either way: state only the proved
upper bound, or add a proof of the lower bound (audit 1 sketched one in S1). Audit 2 required the abstract wording
"has a tail at most 14620 e^{−2K}".

**Done: both.**
- **Abstract.** Now reads: "… has a tail at most 14620 e^{−2K} under the Palm law of the zeros".
- **New Lemma 4.7.** P{Dep(a_0) > K} ≥ e^{−2K}/600 for every K ≥ 9, with a complete proof along the lines of S1:
  - Rouché's theorem for p(z) = ξ_1 z + ξ_2 z²/√2 on the circle of radius r = 2√2|ξ_1|/|ξ_2|;
  - the cone radius is smaller than the distance to the second zero;
  - |g| < 10|ξ_1|² on D(0, r);
  - the constant comes from independence and Markov's inequality for T = Σ_{k≥3}|ξ_k|/√k!. The exact constant is
    1/583.06.

  `code/check_constants.py`, Part F, checks every numerical step. A separate test on 20 000 conditioned Palm samples,
  run in /tmp and not saved, found exactly two zeros in D(0, r) in all of them and max |g|/(10s²) = 0.85. A sentence
  after the lemma records |log P{Dep(a_0) > K} + 2K| ≤ log 14620 for K ≥ 9.
- **§1.3.** One sentence added: a second zero within distance of order e^{−K/2} makes the sink deep, so the order
  e^{−2K} is attained (Lemma 4.7). The `≈` display is kept, now justified "by Lemmas 4.6 and 4.7, up to polynomial
  factors and for large R". "This is the limit of the method" is replaced by "By Lemmas 4.6 and 4.7, the event that the
  proof cannot exclude has probability e^{−4R+O(log R)}, so this route gives no better exponent (Remark 5.2)".
- **Remark 5.2.** The title is kept, which is audit 1's alternative in R3. The body is now unconditional: for R ≥ 13,
  Lemma 4.7 gives E h(D) ≥ (e⁴/600) R² e^{−4R}. So the second event in (5.3) has at least this probability, and no
  estimate of the right-hand side of (5.3) gives a better exponent than 4. The sentences "We have not proved such a
  lower bound" and "Heuristically, …" are removed. The simulated constant e^{2K}P{D > K} ≈ 5 moved to Remark 5.3.
- **§7.** The proviso is deleted, which is audit 1's alternative in R4. The text now reads: "By Remark 5.2, which
  rests on Lemma 4.7, the events that (5.3) cannot exclude have probability e^{−4R+O(log R)}."
- **§6, Tails.** "Consistent with a depth tail of exact order e^{−2K}, as in the heuristic of Remark 5.2" is replaced
  by "This agrees with Lemmas 4.6 and 4.7, by which the tail is of exact order e^{−2K}; the constant is much smaller
  than C_1 and much larger than 1/600".
- **Audit 2 O4** (`≈` → `≲`). Resolved by Lemma 4.7 instead, since the two-sided statement is now proved.

### Audit 1 R5: scope of [AW09, Theorem 6.4]
**Asked.** The weighted Rice formula allows weights that depend on the whole function, so the stated reason for
proving Lemma 4.4 is wrong.

**Done.** The comment after Lemma 4.4 now reads: "This is a Kac–Rice formula. For bounded continuous φ it is an
instance of the weighted Rice formula [AW09, Theorem 6.4], which allows weights that depend on an auxiliary Gaussian
field, here Y^t = T_t f; Step 4 below then extends it to Borel φ. We include a short self-contained proof for
completeness and to fix the normalisation."

### Audit 1 R6: attribution of the time-plus-Cauchy–Schwarz mechanism
**Asked.** Credit the mechanism to [NSV07, Proposition 8.2] and [CPPR10b, §4].

**References checked.**
- [NSV07, §8.1] (arXiv v3): Proposition 8.2 is S(l) ≤ S(l_0) exp(−2(l − l_0)²/(U(z_l) − U(z_{l_0}))). It combines the
  infinitesimal area identity with the Cauchy–Schwarz inequality.
- [NSV07, §8.2] cuts the tentacles at U = −R^δ and excludes Ω_3 = {max_{2R²𝔻} U > R^δ}. It uses Theorem 4.3 for the
  part of the curve below that level.
- [CPPR10b, §4] (arXiv v1): the proof of the upper bound combines Lemma 4.2 (exponential travel time) with Lemma 4.1
  (L² ≤ t_*·(drop of the potential)).

**Done.**
- New paragraph "Comparison with [NSV07] and [CPPR10b]" after the proof of Lemma 4.2, following audit 1's suggested
  text. It adds how [NSV07, §8.2] controls the drop of U and what replaces that here: the cone disc, U(0) and Dep(a_0).
- One sentence in "Novelty and related work" credits the mechanism to [NSV07, Proposition 8.2] and [CPPR10b, §4] and
  points to that paragraph.
- The existing credit after Lemma 4.1 ("the Cauchy–Schwarz step in the proof of … [NSV07, Proposition 8.2]; see also
  [CPPR10b, Lemma 4.1]") is unchanged.

## Optional suggestions of audit 1

- **S1** (proof of the lower bound): adopted. See the first section above.
- **S2** (Theorem 2(b) in context): adopted in part.
  - "Theorem 2(b) is new as far as we can tell" now reads "Theorem B(b) does not seem to have been stated before; it is
    a short consequence of the Liouville identity in each basin (Lemma 3.1) and the mass transport principle …".
  - The §1.3 heuristic is now proved, in the new Remark 3.4. Given T_{a_0}f up to phase, −a_0 is uniformly distributed
    on B(a_0) − a_0. The proof is the mass transport with weights F(T_a f, z − a), and Theorem B(b) follows again from
    Lemma 3.1. §1.3 states this as a fact and points to Remark 3.4.
  - [HP05] added to the bibliography: Holroyd–Peres, *Extra heads and invariant allocations*, Ann. Probab. 33 (2005),
    no. 1, 31–52, arXiv:math/0306402. Theorem 13 and Lemma 14 were checked in arXiv v4. Remarks 3.3 and 3.4 cite it.
  - Not added: Last–Thorisson (2009) and the spherical analogue via [HPZ21, Lemma 12]. These were not checked, and
    [HP05] suffices for the comparison.
- **S3** (gloss on "Section 8" in the quotation): adopted. After the quotation: "In the quotation, Section 8 refers to
  [NSV07, §8]." The novelty paragraph already cites [NSV07, §8.1] for the area identity.
- **S4** (quantify "of comparable strength" in §7): adopted. §7 now does three things:
  - states [NSV07, Theorem 4.3] with its range (log²ρ ≤ M ≤ ρ², curves in D(0, ρ⁴) of diameter ≥ βρ, bound
    e^{−cρM^{3/2}});
  - explains the balancing in [NSV07, §8.2]: e^{−cR^{2−δ}} against e^{−cR^{1+3δ/2}}, giving δ = 2/5;
  - says that a length version for gradient curves with bound e^{−cρM^α} would give Λ(R) ≥ cR^κ with
    κ = (1+2α)/(1+α), and κ = 8/5 for α = 3/2. The sentence "We have not checked the details of such a reduction" is
    kept.
- **S5** (last sentence of §7 overstated): adopted. It now reads: "Estimates for lengths rather than diameters are also
  needed in [Iva2, §7]: a length version of the long gradient curve theorem of [NSV07] is one of the two estimates
  identified there as missing … (estimate (M2) there)". This was checked against `paper/basin-tails/main.tex`. The
  comparison paragraph no longer calls [NSV07, Theorem 4.3] a "long gradient curve" estimate, since that name belongs
  to [NSV07, Theorem 1.4].
- **S6** ("up to a unimodular factor" in Corollary 4.5): adopted. The phrase is dropped. The proof now shows two
  things: both laws are phase invariant, and two phase-invariant laws that agree on phase-invariant Borel functions
  are equal (average over the phase; Borel by Tonelli). The phrase in §1.2 ("describes, up to a unimodular constant
  factor, the landscape") is kept, since it is correct either way, as the auditor notes.
- **S7** (numbering): adopted. Theorem 1, Theorem 2 and Proposition 3 are now Theorem A, Theorem B and Proposition C,
  in the paper and in the labels printed by the scripts.
- **S8** ("−15" in the abstract against "−log(1.5·10⁶)" in Corollary 1.1): adopted. The abstract now has
  −log(1.5·10⁶).
- **S9** (Remark 5.3, "trivial for R ≤ 5"): no change needed. The auditor confirms that the statement is correct.
- **S10** (truncation, terms k > 400): adopted.
  - §6 now reads "if |ξ_k| ≤ 6 for k ≤ 400 and |ξ_k| ≤ k for k > 400, which fails with probability below 10^{−13}".
  - `check_constants.py`, Part E, now also prints Σ_{k>400} k·7.5^k/√k! = 1.0·10^{−82} and the failure probability
    401e^{−36} + Σ_{k>400} e^{−k²} = 9.30·10^{−14}.
- **S11** (minor): MSC 60G60 added. The GAFA page range of §12.2 is not added: the journal version was not accessible
  to check it, and the arXiv pages are given.

## Optional suggestions of audit 2

- **O1** (Remark 3.3): adopted.
  - Remark 3.3 now says that Theorem B does not depend on the areas of the basins. Without the areas, the proof gives
    E[φ(T_{a_0}f) 1{τ_0 > t}] = e^{−2t} E Σ_{a∈Q} φ(T_a f) m_2(B(a)), and the case t = 0 identifies the right-hand side.
  - It compares this with [HP05, Lemma 14].
  - It says that the equal areas enter through Proposition 2.3, which is used in Corollary 4.5 and Lemmas 4.6 and 4.7.
- **O2** (proof of Theorem 1): adopted with the suggested wording. "D = D̂(T_{a_0}f) almost surely, with D̂ Borel,
  phase invariant and real valued. Hence D is measurable with respect to the σ-algebra in Theorem B(b) …".
- **O3** (proof of Lemma 4.3): adopted.
  - The maximum is now written max{2^{−j} : j ≥ 1, C(0, 2^{−j})}.
  - The convention 0·(−∞) = 0 is stated.
  - The map g ↦ min U_g is described as [−∞, ∞)-valued, equal to −∞ off the open set where it is continuous.
  - A sentence explains why D̂ is real valued.
- **O4** (`≈` in §1.3): resolved by Lemma 4.7. See the first section.
- **O5** (numbering of related work): adopted. The end of §1.4 now states that numbers in [NSV07], [CPPR10a],
  [CPPR10b], [HPZ21] and [HP05] refer to the arXiv versions math/0510654v3, math/0611886v2, 0903.4647v1, 1704.08238v2
  and math/0306402v4. These are the versions that were read, checked against the arXiv metadata.
- **O6** (truncation sentence): adopted, together with audit 1 S10.
- **O7** (grid approximation of the cone radius): adopted by rewording §6 and adding a check.
  - **§6 wording.** §6 now says three things. The computed ρ and Dep are grid approximations. The test can accept
    C(a_0, ρ) when (4.1) fails between grid points. The computed quantities are still Borel phase-invariant functions
    of T_{a_0}f, computed by the same routine for both samples, so the comparisons are not affected. The 68.9% figure
    is now attributed to the grid test, and 68.8% is given for the finer test.
  - **New check.** The script `code/check_grid.py` (output `code/check_grid.txt`) re-tests the first 10⁶ Palm samples
    of `sim_flow.py`, with the same seeds, on a 32 × 256 grid with 1024 winding points. Results:
    - the 8 × 48 radius is twice the fine radius in 0.188% of the samples and smaller in 0.001%;
    - in those samples the depth is on average 0.35 smaller;
    - ρ = 1/2 holds in 68.98% (coarse) against 68.81% (fine) of the samples;
    - P{Dep > K}, 0 ≤ K ≤ 7, changes by less than 0.3%.

    §6 reports these figures.
  - **Grid not changed.** The grid in `sim_flow.py` itself is not refined, so that `sim_flow.txt` is reproduced
    exactly.

## Code and compilation
- **`sim_flow.py`.**
  - Only the printed labels changed: Theorem B(a), Proposition C, Theorem B(b), both depth bounds, and "8 x 48 grid
    test".
  - The docstring gained a sentence on the grid approximation.
  - It was re-run with the same seeds (`python3 sim_flow.py 8000000 8000000`, 16 min 26 s on 8 threads, sharing the
    machine with other jobs). Every number in `sim_flow.txt` is identical to the audited output; only labels and
    timings differ.
- **`check_constants.py`.** Labels changed. Part E is extended (S10) and Part F is new (Lemma 4.7). It was re-run;
  Parts A–D are unchanged.
- **`check_grid.py`.** New (audit 2 O7). The run with 10⁶ samples took 346 s on 8 threads.
- **Compilation.** pdflatex was run three times in /tmp, with a clean log: no warnings, no undefined references, no
  overfull or underfull boxes. The result has 13 pages. PDF metadata: title and author "Curated by Paata Ivanisvili";
  Creator and Producer empty. The acknowledgment sentence is still the last line before the bibliography.

# Version 2, revision 1

Both version-2 paper audits returned **PASS WITH FIXES**: `AUDIT_paper_1_v2.md` (md5 35afdc14a13dec6617ff36ca70c7991e; one
required fix, six optional suggestions) and `AUDIT_paper_2_v2.md` (md5 7cad7226f9c98297287ee047436013e6; required fixes R1–R3,
optional suggestions O1–O5). This section records what was done; the records above are unchanged.

- **Audited version** (version 2, commit 59151efa): `main.tex` md5 1d483bff8094f3feb099d357083e4177 (1078 lines), `main.pdf`
  md5 d0a00d64b1ba448952f8fa2ae79f399d (23 pp.).
- **Revised version:** `main.tex` md5 e20ec8df9d1dafe4cf089f5d8d2c8849 (1078 lines), `main.pdf` md5
  dca6fb2e08963f6475e011c4b2317c2c (23 pp.).
- Every change to `main.tex` lies inside one source line, so each old line number equals the new one. No statement of a theorem,
  lemma, proposition or corollary changed, no step of a proof changed, and no equation, label or bibliography entry was added or
  removed. The quoted texts are exact substrings of the old and the new files.

## Required fixes

### 1. Direction of the field across the long sides of the strip (audit 1, required fix 1; audit 2, R1)
- **Location:** `main.tex` line 596 → line 596 (§6.1, the sentence after (T1)–(T3); PDF p. 12).
- **Old:** `So $S$ is a curved strip of width $2\omega$ along $p$, the field $X$ points into $S$ across its long sides, and it drifts along $S$ at a speed between $\frac v2$ and $2v$.`
- **New:** `So $S$ is a curved strip of width $2\omega$ along $p$, the field $X$ points out of $S$ across its long sides (so that backward gradient curves cannot leave $S$ there), and it drifts along $S$ at a speed between $\frac v2$ and $2v$.`
- **Wording:** audit 2's new text. It is audit 1's new text plus the parenthetical, which says how (T2) is used in the proof of
  Lemma 6.1.
- **STATUS.md:** as audit 2 asks, the same error is corrected in the results table of the part "Version 2" (Lemma 6.1 row).
  Old: `(T2) X points into S across the long sides`. New: `(T2) X points out of S across the long sides`.

### 2. Section references in two docstrings (audit 2, R2)
- `code/sim_flow.py` line 2 → line 2.
  Old: `"""Monte Carlo evidence for Section 6 of the paper (not used in any proof).`
  New: `"""Monte Carlo evidence for Section 7 of the paper (not used in any proof).`
- `code/check_grid.py` line 1 → line 1.
  Old: `"""Grid check of the cone radius in sim_flow.py (Section 6 of the paper; not used in any proof).`
  New: `"""Grid check of the cone radius in sim_flow.py (Section 7 of the paper; not used in any proof).`
- Audit 2's exact texts. The outputs `code/sim_flow.txt` and `code/check_grid.txt` do not contain these lines and are unchanged
  (see the reduced reruns below).

### 3. Printed bound in `code/check_spiral.py`, Part E (audit 2, R3)
- **Location:** `code/check_spiral.py` lines 222–223 → lines 222–224 (line 221, which computes `q`, is unchanged); output
  `code/check_spiral.txt` line 88 → line 88.
- **Old code:**

```python
    print(f"  at R = 5e11: log L/log R <= {mp.nstr(q, 10)} (<= 1.025731), its 4th root = {mp.nstr(q ** M('0.25'), 10)} (<= 1.0064);"
          f"  1.026^(1/4) = {mp.nstr(M('1.026') ** M('0.25'), 10)}")
```

- **New code:**

```python
    q_up = mp.ceil(q * 10 ** 9) / 10 ** 9  # rounded up, so that the printed value is an upper bound
    print(f"  at R = 5e11: log L/log R <= {mp.nstr(q_up, 10)} (<= 1.025732: {q <= M('1.025732')}), its 4th root = "
          f"{mp.nstr(q ** M('0.25'), 10)} (<= 1.0064);  1.026^(1/4) = {mp.nstr(M('1.026') ** M('0.25'), 10)}")
```

- **Old output:** `  at R = 5e11: log L/log R <= 1.025731377 (<= 1.025731), its 4th root = 1.006371688 (<= 1.0064);  1.026^(1/4) = 1.006437569`
- **New output:** `  at R = 5e11: log L/log R <= 1.025731378 (<= 1.025732: True), its 4th root = 1.006371688 (<= 1.0064);  1.026^(1/4) = 1.006437569`
- **Rounding.** At R = 5·10¹¹ and L = 2R + 2√R, log L/log R = 1.0257313771842…. The old line printed this value rounded to the
  nearest ten-digit number, 1.025731377, which lies below it, and then claimed the bound 1.025731, which is false. The new line
  rounds the value up, so the printed 1.025731378 is an upper bound, and it tests the paper's constant 1.025732 in the code
  instead of printing a fixed literal.
- **Beyond audit 2's text,** which changes only the literal `(<= 1.025731)` to `(<= 1.025732)`: the upward rounding of the
  ten-digit value and the computed test (`: True`). No other line of the output changes.
- **The paper's digits.** §6.8 (line 959) uses log L ≤ log R + log 2 + 1.5·10⁻⁶ ≤ 1.025732 log R and 1.025732^{1/4} ≤ 1.0064.
  Both hold: at R = 5·10¹¹ the middle quantity is 1.0257313804… log R, and 1.025732^{1/4} = 1.0063718…. Every other number that
  the paper takes from `check_spiral.py` was compared with fresh values in 40-digit arithmetic, taking into account the direction
  of each bound (a scratch script in /tmp, not saved): the 18 values at L = 10¹² in the text and the table after Lemma 6.3, and
  47 bounds of Section 6, Theorem D and the proof of Corollary 1.1 (8.2·10¹⁸). None is wrong.

## Optional suggestions adopted

### 4. "balances" in §1.3 (audit 1, optional suggestion 1; audit 2, O1)
- **Location:** `main.tex` line 174 → line 174 (end of the paragraph on Theorem D).
- **Old:** `The value of $v$ balances the cost $6L/v$ of the flux argument against the cost $vgL^2/\pi$ of the pinning.`
- **New:** `The value of $v$ makes the cost $6L/v$ of the flux argument and the cost $vgL^2/\pi$ of the pinning of the same order $\sqrt g\,L^{3/2}$.`
- Audit 1's text; audit 2's text for the same point is not used (see the last section). The value of v is unchanged.

### 5. The constants c, C in the proof of Corollary 1.1 (audit 1, optional suggestion 2)
- **Location:** `main.tex` line 137 → line 137.
- **Old:** `Finally, by the upper bound in \eqref{eq:nsv-distance} and Theorem~D, the ratio is at least $C^{-1}\exp\big(cR^{8/5}-26R^{3/2}(\log R)^{1/4}\big)$ for $R\ge R_1$.`
- **New:** `Finally, by the upper bound in \eqref{eq:nsv-distance} and Theorem~D, with the constants $c,C$ of \eqref{eq:nsv-distance}, the ratio is at least $C^{-1}\exp\big(cR^{8/5}-26R^{3/2}(\log R)^{1/4}\big)$ for $R\ge R_1$.`
- Audit 1's text.

### 6. The sign of κ in Lemma 6.7 (audit 1, optional suggestion 3)
- **Location:** `main.tex` line 814 → line 814.
- **Old:** `Let $R_*=-1/\kappa(s_0)$, which is positive and at least $500$ by Lemma~\ref{lem:geometry}(b) and \textup{(C2)}, and let $c_*=p(s_0)-R_*n_0$ be the centre of the osculating circle, so that $z-c_*=(R_*+y)n_0$.`
- **New:** `Let $R_*=-1/\kappa(s_0)$, which is positive and at least $500$ by Lemma~\ref{lem:geometry}(b) and its proof, and \textup{(C2)}, and let $c_*=p(s_0)-R_*n_0$ be the centre of the osculating circle, so that $z-c_*=(R_*+y)n_0$.`
- Audit 1's text.

### 7. The bound 14 in Lemma 6.9 (audit 1, optional suggestion 4; audit 2, O4)
- **Location:** `main.tex` line 889 → line 889 (audit 2 cites it as line 888).
- **Old:** `Grouping as before, now with $w_m\ge\frac32g-\frac32\ge14$ and $2m+1\le L+2w_m$, group $m$ contributes at most $e^{-\cD(r)}\mathsf T(w_m)$, where $\mathsf T(w)=(L+2w)(3L+2w+2)(w+2)^2e^{0.36w-w^2}$.`
- **New:** `Grouping as before, now with $w_m\ge\frac32g-\frac32\ge13$ and $2m+1\le L+2w_m$, group $m$ contributes at most $e^{-\cD(r)}\mathsf T(w_m)$, where $\mathsf T(w)=(L+2w)(3L+2w+2)(w+2)^2e^{0.36w-w^2}$.`
- Audit 1's remedy: 13 follows from (C1) directly (g ≥ 10 gives 13.5), and the proof uses only w_m ≥ 2. Audit 2's text, which
  keeps 14 and adds "(as $g\ge10.5$)", is not used.

### 8. The unreported experiments in Remark 6.12 (audit 1, optional suggestion 5)
- **Location:** `main.tex` line 970 → line 970.
- **Old:** `Numerical experiments and the limit of a straight crest indicate that the drift at a fixed distance from the end is then still negative, by an amount that does not depend on $L$, but we have not proved this.`
- **New:** `The limit of a straight crest, and numerical experiments not reported here, suggest that the drift at a fixed distance from the end is then still negative, by an amount that does not depend on $L$, but we have not proved this.`
- Audit 1's text.

### 9. The standing assumption L ≥ 10¹² in Remark 6.12 (audit 2, O2)
- **Location:** `main.tex` line 970 → line 970.
- **Old:** `Indeed, choose $L_1(C)$ so that $C<\sigma_c$, $vC\le0.01$, $\kb C^3\le0.06$ and $v<0.3e^{-C^2/2}$ for $L\ge L_1(C)$, and take $s_0=C$ and $y=0$ in Lemma~\ref{lem:identity}, so that $R_*/(R_*+y)=1$.`
- **New:** `Indeed, choose $L_1(C)\ge10^{12}$ so that $C<\sigma_c$, $vC\le0.01$, $\kb C^3\le0.06$ and $v<0.3e^{-C^2/2}$ for $L\ge L_1(C)$, and take $s_0=C$ and $y=0$ in Lemma~\ref{lem:identity}, so that $R_*/(R_*+y)=1$.`
- Audit 2's text.

### 10. The values 2.23 and 0.99 in Remark 6.13 (audit 1, optional suggestion 6; audit 2, O3)
- **Location:** `main.tex` line 974 → line 974.
- **Old:** `The factor $6$ in the exponent and the factor $\frac12$ in the length bound of Lemma~\ref{lem:tentacle} come from the crude bounds in (T3) and $\kappa_0\omega\le\frac12$; with the bounds of Theorem~\ref{thm:rs} the same argument would give about $2.23$ and $0.99$ instead.`
- **New:** `The factor $6$ in the exponent and the factor $\frac12$ in the length bound of Lemma~\ref{lem:tentacle} come from the crude bounds in (T3) and $\kappa_0\omega\le\frac12$; with the bounds of Theorem~\ref{thm:rs} the same argument would give at most $2.23$ and at least $0.999$ instead.`
- **Merged wording.** Audit 1 proposes "at most 2.23 and at least 0.99", audit 2 "about 2.23 and 0.999". The argument gives
  2(1 + κ̄/2)/0.9 ≤ 2.2245 for the factor 6 and 1 − κ̄/2 ≥ 0.999 for the factor ½, so the new text takes "at most" and "at
  least" from audit 1 and 0.999 from audit 2.

## Suggestions not adopted
- **Audit 2, O5** (a sentence after "See also the survey [NS10]." on the tail e^{−R(log R)^{3/2}} of the basin diameter, [NSV07,
  Theorem 1.3]): it adds literature content rather than correcting or clarifying the text, and audit 2 finds nothing missing.
- **Audit 2, O1, the remark on optimising v** (v = c(gL)^{−1/2} with c = √(6π)): it would change the construction and require
  rechecking (C1)–(C13); audit 2 gives it for information only, and Remark 6.13 already says that the constants are not optimised.
- **Audit 2's texts for O1 and O4:** the same two points are fixed with audit 1's wording (items 4 and 7).

## STATUS.md (part "Version 2")
- The status is now "Version 2, revision 1 — awaiting confirmation by both paper auditors", with the new md5s and the page count.
- The Lemma 6.1 row of the results table is corrected (item 1). Where the part quotes or paraphrases the sentences changed in
  items 4 and 8, or the value printed in item 3, the quotation is updated.
- A new subsection "Version 2: audits and revision 1" summarises the verdicts and this revision.

## Build
- Four pdflatex passes at `nice -n 10`, each under `timeout 600`, in the fresh directory `/tmp/rev1/build`. Only `main.pdf` was
  copied back; there are no auxiliary files in the paper directory.
- The final log has no warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request;
  rerunfilecheck reports that `main.out` has not changed.
- 23 pages, letter size, 609717 bytes. Section 6 still runs from p. 12 to p. 21. The paragraphs with the edits of items 1 and
  8–10 reflow onto pp. 13 and 21, but every page ends where it did before, except pp. 12 and 20.
- `pdfinfo`: the Title is the paper title and the Author is "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords
  are empty, and there is no XMP stream. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the
  acknowledgment line (line 1039, the only mention of software tools) are unchanged.
- A scan of `main.tex`, `STATUS.md`, this file and `code/` for company and product names and for e-mail addresses finds only
  the acknowledgment line of `main.tex`.

## Code reruns
Copies of the scripts in `/tmp/rev1/code`, run at `nice -n 10`, each under `timeout 600`, with at most 2 threads.
- `check_spiral.py`: full run, 23.0 s. The output is identical to the committed one except line 88 (item 3), and it replaces
  `code/check_spiral.txt`.
- `check_constants.py`: full run, 1.1 s. The output is byte-identical to `code/check_constants.txt`.
- `sim_flow.py 400000 400000`: 87 s. The committed run used 8·10⁶ curves and 8·10⁶ Palm samples, which do not fit into 600 s on
  2 threads. All curves reached a sink, and the self-test error is 3.70e-10. The output is identical to audit 2's run with the
  same arguments (`code_audit2_v2/sim_flow_400k.txt`) except the timing line, and it agrees with `code/sim_flow.txt` within
  sampling error: E ℓ_0 = 0.78541 ± 0.00059 (π/4 = 0.78540), mean τ_0 = 0.50011 ± 0.00079 with KS p = 0.729 against Exp(2),
  and no violation of Lemma 4.2(iv). The committed `code/sim_flow.txt` is kept.
- `check_grid.py 100000` (committed run: 10⁶ samples): 92 s. The output is identical to audit 2's
  `code_audit2_v2/check_grid_100k.txt`: the coarse radius is larger than the fine one in 0.178% of the samples (committed
  0.188%), and the mean depth difference there is −0.353 (committed −0.352). The committed `code/check_grid.txt` is kept.

## Files changed in revision 1
`main.tex`, `main.pdf`, `code/check_spiral.py` (md5 3322f1d82d11d89efa7bf364ab9ec40c), `code/check_spiral.txt` (md5
0e6c3cdcc603470080140c6b762ecfec), `code/sim_flow.py` (md5 44c654e42ac159b0b2f98ff3809358ac), `code/check_grid.py` (md5
10bbd58318923b6673b1ffb05e73cd8b), `STATUS.md` (part "Version 2" only) and this file (this section appended). The other files of
`code/` are unchanged. No git command that writes was used.

## Version 2.1 (00:21 PT, 22 December 2026): status sentences

Reason: the bound with the exponent 3/2 is proved on the problem sheet N064; see `catalog/recheck/paper_credit_updates_C.md`.

1. Abstract, last sentence.
   - Old: `The order of decay remains open: we expect that $-\log\P\{\ell_z>R\}=R^{3/2+o(1)}$, but we do not know whether it grows faster than linearly.`
   - New: `The methods of this paper do not show that $-\log\P\{\ell_z>R\}$ grows faster than linearly. The lower bound $cR^{3/2}/\log R$ for large $R$ has been proved since, so that $-\log\P\{\ell_z>R\}=R^{3/2+o(1)}$ (see the note in Section~\ref{sec:gap}).`
2. Section 1.2, after Corollary 1.1.
   - Old: `Thus $\Lambda(R)$ grows at least linearly and at most like $R^{3/2}(\log R)^{1/4}$. We do not know its order, and Question~12.2 remains open; Section~\ref{sec:gap} discusses what is missing.`
   - New: `Thus, by the results of this paper, $\Lambda(R)$ grows at least linearly and at most like $R^{3/2}(\log R)^{1/4}$. It has been proved since that $\Lambda(R)\ge cR^{3/2}/\log R$ for large $R$ \cite{N064}, so that $\Lambda(R)=R^{3/2+o(1)}$; see the note in Section~\ref{sec:gap}.`
3. Section 8, first paragraph, and note.
   - Old: `and the order of decay of $\P\{\ell_z>R\}$ remains open. What is missing is a superlinear lower bound.`
   - New: `and the methods of this paper give no superlinear lower bound for $\Lambda$. \emph{Note added in version 2.1 (December 2026).} Such a bound has been proved since. There are absolute constants $c>0$ and $R_0$ with \[ \P\{\ell_z>R\}\le\exp\Bigl(-\frac{c\,R^{3/2}}{\log R}\Bigr)\qquad(z\in\C,\ R\ge R_0) \] \cite{N064}. Together with Theorem~D this gives $\Lambda(R)=R^{3/2+o(1)}$, the order predicted at the end of this section. These two bounds do not determine the power of $\log R$; for the present state of this question see \cite{N064}. The rest of this section is the text of version~2, apart from the sentences that refer to \cite{N064} or to this note.`
4. Section 8, expected order, first sentence.
   - Old: `\emph{The expected order.} We expect that $\Lambda(R)=R^{3/2+o(1)}$, but the following argument is heuristic. Let $\ell_z>2R$`
   - New: `\emph{The expected order.} The following heuristic argument predicts $\Lambda(R)=R^{3/2+o(1)}$, which is now a theorem \cite{N064}. Let $\ell_z>2R$`
5. Section 8, expected order, last sentence.
   - Old: `We can prove neither the packing statement nor the large deviation bound for regions of large area.`
   - New: `We prove neither the packing statement nor the large deviation bound for regions of large area; the proof in \cite{N064} is based on the same balance and replaces both by estimates that lose powers of $\log R$.`
6. Section 8, open problems.
   - Old: `\emph{Open problems.} Is $\Lambda(R)/R\to\infty$, that is, is the tail of $\ell_z$ lighter than every exponential? Is $\Lambda(R)=R^{3/2+o(1)}$, and is the factor $(\log R)^{1/4}$ in Theorem~D needed?`
   - New: `\emph{Open problems.} Version~2 asked whether $\Lambda(R)/R\to\infty$, that is, whether the tail of $\ell_z$ is lighter than every exponential, and whether $\Lambda(R)=R^{3/2+o(1)}$. By the bound in the note above both answers are positive. It also asked whether the factor $(\log R)^{1/4}$ in Theorem~D is needed; the bound in the note does not answer this.`
7. Acknowledgment.
   - Old: the earlier acknowledgment line
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
8. Reference [N064]. Inserted: `\bibitem[N064]{N064} Curated by Paata Ivanisvili, \emph{Tail of the length of the gradient curve to the sink}, problem sheet N064 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
9. Version line "Version 2.1, 22 December 2026" on the first page.

md5: `main.tex` 5d03a52ef1cda1dde27bce5a13a30aba, `main.pdf` a35427bc5a03c7b254ffaf128b18e514. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 3 (22 December 2026, 01:02 PT): new version with the exact order; draft, before the paper audits

Reason: the order of decay of P{ℓ_z > R} is determined, −log P{ℓ_z > R} ≍ R^{3/2}(log R)^{1/4} (`targets/gradient-curve-tail-3/AUDIT.md`).

- New: title, abstract, Section 1 (Theorem 1.1, Corollary 1.3, Proposition 1.6, related work, ideas), Lemma 3.3 with the proof of Proposition 1.6, Section 4 (the upper bound for the probability), seven references.
- Kept: Section 2, the proofs of Theorem B and Proposition C (now Theorem 1.4 and Proposition 1.5), and the proof of Theorem D (now Theorem 1.2, Section 5).
- Removed: Theorem A and the depth of the sink, the simulations, the section "The remaining gap", five remarks.
- `code/check_spiral.py`: new numbers of the lemmas, without the part for the removed remark; same values.

Details, sources and the list of points to check first: `STATUS.md`. The former `STATUS.md` is now `STATUS_versions_1_2.md`.
