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
