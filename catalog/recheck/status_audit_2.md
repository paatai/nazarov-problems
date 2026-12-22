Curated by Paata Ivanisvili

# Status audit, group 2: N064, N157, N150, N026, N139, N214, N076, N087, N215, N078, N159, N160, N219

FINAL, 22 December 2026, 06:11 PT (work from 05:48 PT).

Read for every problem: the complete sheet, the entry in `problems.yaml`, the `AUDIT.md` of the target, and the passage of the source. The proofs were not checked again.

## Table

| Problem | Verdict | Why | Proposed change |
|---|---|---|---|
| N064 | **A** | "Find the order of decay of the tails": two-sided bound exp(−Θ(R^{3/2}(log R)^{1/4})), in the form in which the source states its own results on tails | none |
| N157 | **A** | Both questions (all bounded radial m; kernels with spectrum in an annulus) answered with yes for all d ≥ 2 and all 1 < p < 2d/(d+1). A part of the range and the case d = 2 rest on unrefereed preprints; this is said | `our_status`: "not refereed" also for the preprints of Lai; `short_title`: a hint |
| N150 | **B** | "It would be interesting to find an approach …": the source asks for a method. One formula for both classes is given; a criterion for arbitrary majorants, the stronger reading, is open | none: sheet and `our_status` say so |
| N026 | **A** | "It is not clear whether this is the same, probably yes": it is the same, for one- and two-sided level sets, and for every single weight | none |
| N139 | **A** | Yes for every system with the two assumptions of the source, with the definition of U(𝕋) in the source, also for complex systems | none |
| N214 | **B** | Proved for the model that the source names for weak disorder (parabolic Anderson model) and for Gaussian forcing that is white in time and of finite range in space. For forcing that is correlated in time the conjecture is open. "White in time" alone was too wide | `our_status`, `short_title`; sheet corrected (done) |
| N076 | **B** | The limit exists for all α in [1/2, 2] and its value is found; at α = 1 the value is a rate function without a closed formula. Who reads "find its value" as "find a formula" will call α = 1 partly answered | none: sheet, `our_status` and `short_title` say so |
| N087 | **A** | "Reduce the power 15 to something more reasonable": every power p > 1 is possible and no power p < 1 | none |
| N215 | **B** | "We believe that a similar formula can be proved … correlations … decaying sufficiently fast": proved for three classes of fields and small β. The source fixes neither the class nor the size of β; for general mixing fields, and for all β in the L² region, it is open for fields correlated in time | `our_status`, `short_title`; sheet reworded (done) |
| N078 | **B** | The source asks no precise question ("no results … when t is comparable or much larger than r"). First-order asymptotics for all t; one boundary case is excluded; no closed formula at t ≍ r | `short_title`: name the excluded case |
| N159 | **A** | Both conjectures hold for all d ≥ 2 and 1 < p < 2d/(d+1). The value p = 1 cannot be meant in (b), see below | `our_status`: what was checked how; `short_title`: a hint |
| N160 | **A** | The set of all (p,d) is determined: 1 ≤ p < 2d/(d+1), for every d ≥ 2 | the same as N159 |
| N219 | **A** | The conjecture as printed in both attributing texts, for all d ≥ 2 and 2d/(d−1) < p < ∞ | the same as N159; one wrong exponent in `status_refs` |

**No C.** No earlier complete solution was found for any of the 13 problems. No status has to change.

All proposals are written out below. They are also in `/tmp/coord/status_audit_2/Nxxx.yaml` (seven files with complete new fields, tested against the entries of 06:11 PT). Use `KEEP_RECORDED=1` with `apply_yaml.py`, because no result changes.

## Details for B, with replacement texts

### N214
*Source* (arXiv:2107.12738, pp. 2–3): "The main conjecture about the asymptotic behavior of the solutions to the random Hamilton-Jacobi equation …"; "in order to prove the uniqueness conjecture for the stochastic heat equation in the weak-disorder regime, one needs to consider the parabolic Anderson model". Weak disorder means there "d ≥ 3 and |β| is small" (p. 1). No class of potentials is named. The quotation on the sheet is exact.

*Reading used:* the conjecture in weak disorder, for forcing that is white in time. This is the usual setting of the authors. Three of them write in the sequel (arXiv:2605.23222, Section 1): "It is also important to assume that its correlations decay fast in both the space and time variables. It is usually assumed to be white in time". In this reading everything is proved: all velocities at once, existence, uniqueness, attraction; on ℤ^d in the whole L² region, on ℝ^d for all β < β_c (kernels φ ≥ 0). I agree with "solved" for this reading only because the class stands in the same sentence.

*Other readings.* (1) Potentials with fast decaying correlations in space and time, as in Conjecture 1 of Bakhtin and Khanin: open. (2) White in time with correlations of infinite range in space: not treated; the kernel φ has compact support, and the proofs use this. The sheet did not say (2), and the head line "Gaussian forcing that is white in time" was too wide. (3) "Approach each other" as almost sure convergence for all sublinear data: this is false for the equation on ℝ^d (Proposition on the sheet); the sheet and `our_status` say it.

*Replacements in `our_status`:*
> old: solved for Gaussian forcing that is white in time. (a)
> new: solved for Gaussian forcing that is white in time and of finite range in space. (a)

> old: For forcing that is correlated in time the question is open.
> new: For forcing that is correlated in time the question is open; forcing that is white in time with correlations of infinite range in space is not treated.

*Replacement for `short_title`* (208 characters):
> One force, one solution in weak disorder (d ≥ 3): for every velocity exactly one global solution of the random Hamilton–Jacobi equation, for Gaussian forcing white in time; open for forcing correlated in time

### N215
*Source* (arXiv:2107.12738, p. 3): "We believe that a similar factorization formula can be proved in the fully continuous case. For this, one would need to assume that the correlations of the disorder field {ξ(x,t) : x ∈ ℝ^d, t ∈ ℝ} are decaying sufficiently fast." The quotation on the sheet is exact.

*Reading used:* under some explicit assumption of fast decay, and for small β, the formula holds with a rate for every σ < 1. This is answered, with the two changes that are necessary (the mean in place of the heat kernel, a drift). In the strongest sense of "sufficiently fast", a finite range of dependence in space and time, the law of the field is arbitrary up to an exponential moment.

*Other readings:* every field with fast mixing, without a structure as in the three classes; or the whole L² region for fields that are correlated in time. Both are open, and the sheet names them. But the words "beyond what the source asks" decide a point that the source leaves open.

*Replacement in `our_status`* (the same change is made in the head of the sheet):
> old: Open, beyond what the source asks: for fields correlated in time
> new: The source fixes neither the class of fields nor the size of β. Open under a wider reading: for fields correlated in time

*Replacement for `short_title`* (214 characters):
> Factorization formula for Brownian polymers in three classes of random fields correlated in time (small β; open for general mixing fields); for white-in-time Gaussian noise and Poisson points in the whole L² region

### N078
*Source* (arXiv:1003.4237, p. 9): "To the best of our knowledge, until now, there have been no results about large or huge deviations for smooth linear statistics of random complex zeroes when t is comparable or much larger than r." The quotation is exact.

*Reading used:* the first-order asymptotics of log P. Answered with one uniform formula. *Not covered:* h of one sign and t/r³ → ‖h‖₁/π, the largest possible value; *other reading:* an explicit rate function at t ≍ r, not known. The sheet and `our_status` name both points; the `short_title` says "for all t".

*Replacement in `short_title`* (203 characters in all):
> old: first-order asymptotics for all t (at t ≍ r in terms of a free energy without closed formula)
> new: first-order asymptotics for all t except one boundary case (at t ≍ r: a free energy without closed formula)

### N076
*Source* (arXiv:1003.4237, p. 8): "to show that for α ≤ 2 and for δ > 0 there exists the limit … and to find its value." The quotation is exact. The exponent φ(α) is defined for α ≥ 1/2, so the range on the sheet is the whole range.

*Reading used:* existence and a description of the value. At α = 1 the source itself speaks of "the classical large deviations principle", and this is what is proved, with a variational formula, computable with an error bound, and with both asymptotics. *Other reading:* a closed formula at α = 1; not known. All three texts say it. No change.

### N150
*Source* (St. Petersburg Math. J. 17 (2006), pp. 728–729): "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2." Compared with an extraction of the journal text; exact.

*Reading used:* one method that proves both theorems. Given, with the sharp density condition and without the multiplier theorem. *Other reading:* a solution of the admissibility problem for arbitrary majorants in terms of the majorant itself; open, named on the sheet and in `our_status`. `our_status` also says that "answered" is a judgement here. The `short_title` says what is proved and claims no more. No change.

## Remarks on A

**N157, N159, N160, N219: what they rest on.** Said correctly on all four sheets and in all four `our_status`: for d ≥ 3 and p < 2(d+1)/(d+3) refereed theorems only (for N219 the dual exponents); beyond that the manuscript of N158 and, except for N159(a), arXiv:2611.07085; for d = 2 (except N159(a)) a preprint of X. Lai. Three points can be more exact.
1. *The label.* `our_status` begins with "verified (passed hostile audit and blind reconstruction)", and the README defines "solved" by these two checks. By `targets/radial-multipliers-decoupling/AUDIT.md` there was **no blind reconstruction** for N159(a), nor for N159(b), N160 and N219 if d ≥ 4 in the part of the range that rests on the two preprints. These proofs have a hostile audit and a third reading, and the proofs in the paper have two paper audits ("every proof was read line by line"; "all proofs are complete and correct"). The sheets say by how many readers these proofs were checked; `our_status` does not. N157 is not concerned.
2. `our_status` calls the texts of Lai "preprint", but only the other two "not refereed".
3. The lists in the README show the `short_title` only. There nothing tells the reader that a part rests on unrefereed texts.

*Replacements in `our_status`:*
> N157, old: (preprints of 19 Dec 2026, proofs checked twice by this project)
> new: (preprints of 19 Dec 2026, not refereed, proofs checked twice by this project)

> N159, N160, N219, old: (preprint of 19 Dec 2026, proof checked twice by this project)
> new: (preprint of 19 Dec 2026, not refereed, proof checked twice by this project)

> N159, before "Nothing of the two conjectures remains open" insert: For (a), and for (b) if d ≥ 4 and p ≥ 2(d + 1)/(d + 3), there was no blind reconstruction: the proofs were read by two readers (hostile audit, third reading), and the proofs in the paper (for (a) a second proof) by two paper auditors.

> N160, before "Nothing of the problem remains open" insert: For d ≥ 4 and p ≥ 2(d + 1)/(d + 3) there was no blind reconstruction: the proof was read by two readers (hostile audit, third reading) and, in the form of the paper, by two paper auditors.

> N219, before "Nothing of the conjecture remains open;" insert: For d ≥ 4 and p ≤ 2(d + 1)/(d − 1) there was no blind reconstruction: the proof was read by two readers (hostile audit, third reading) and, in the form of the paper, by two paper auditors.

*`short_title` of all four* (recommended): add at the end " (in part based on unrefereed preprints)". The lengths are then 212, 192, 205 and 158 characters.

*`status_refs` of N219* (an error): in the label of Bourgain–Demeter
> old: the only deep input for d ≥ 3 and p < 2(d + 1)/(d + 3)
> new: the only deep input for d ≥ 3 and p > 2(d + 1)/(d − 1)

**N159, p = 1.** The source prints (b) "for p < 2d/(d+1)" without "p > 1". The sheet reads it as 1 < p, as in Corollary 1.3 of the source. This is the only possible reading: for odd d the operator with λ = (d−1)/2 is not of weak type (1,1). Indeed, let f be a Schwartz function whose Fourier transform equals an even cutoff χ(τ), χ = 1 near 0, on the support of the multiplier. The asymptotics of the Bessel function give |T_λf(x,t)| ≥ cR^{−d}/|R−t| for |x| = R large, t > 0 and C ≤ |R−t| ≤ cR/log R. Hence s·|{|T_λf| > s}| ≥ c log(1/s) for small s. (My computation, one reader, with a numerical check for d = 3 and 5. It is used only to exclude this reading and need not go on the sheet.) For p = 1 the source itself claims only a bound from H¹ to L^{1,∞}, and the sheet mentions it.

**N064.** The asymptotic constant is not determined; the sheet says so, and the source does not ask for it. The upper bound has two independent proofs with cross-checks in place of a blind reconstruction; `our_status` says "two independent proofs".

**N087.** p = 1 itself is open (a logarithm), and nothing is said for n < n₀(ε). In the theorem of the source C(ε) is arbitrary, so this is no restriction. The sheet and `our_status` say both.

**N139.** For the general theorem with θ ≥ 1, which goes beyond the question, there is one proof with several readers; the sheet says it.

## Quotations and restatements
All quotations were compared with the sources, the words by a script and the formulas by eye. They are exact (omissions and one insertion are marked): arXiv:math/0510654v3 (N064, PDF p. 51), 0902.0943v2 (N157, pp. 2–3), 1506.04710 (N026, p. 16), 2107.12738 (N214, N215, pp. 2–3), 1003.4237 (N076 p. 8, N078 p. 9, N087 p. 25), 0706.2409 (N087, p. 2), 1001.2789 (N159 p. 3, N160 pp. 1–2), 1909.10693 and 2511.11283v2 (N219), the archived draft of the author (N139), the journal text (N150). The restatements are right. Also right: Conjectures III and IV in Seeger's lecture notes and his Problem 10 in arXiv:1701.06637, as quoted on N157 and N160.

## Literature
Searches of 22 December 2026, 05:50–06:11 PT: arXiv, Crossref, DataCite (with Zenodo), zbMATH, Hexagon, four web searches; the complete index of worldresearchstate.com (12,195 papers, 17,678 questions, searched by source and by keyword); in Semantic Scholar the papers that cite the sources (not for N139 and N150). OpenAlex was not available (daily limit).
- I found no text that answers one of the 13 questions, and no earlier partial answer that is missing on the sheets.
- Overlaps that the sheets credit: Lai and Goel (N157, N159, N160, N219), Navarro Lameda; Hurth, Khanin and Navarro Lameda; Li (N214), Cosco, Nakajima and Nakashima; Vargas (N215), Ghosh and Nishry (N076, N078).
- S. V. Kislyakov's chapter in the Handbook of the Geometry of Banach Spaces (2001), listed as "not seen" in the record of N139, was not accessible to me either. Its review (Zbl 1024.46002) lists the topics; the coefficient problem is not among them.

## House style
All 13 sheets: author line right; the disclosure sentence exactly once; no other company, product, model or assistant name; no e-mail address. The PDFs correspond to the sources. Page numbers, versions and "final" of the 13 papers cited there agree with the folders.

## Changes made on sheets (wording only, PDFs rebuilt, 0 overfull, 0 undefined)
- **N214** (5 places): "and of finite range in space" added in the head and at the beginning of "Our progress"; white-in-time forcing of infinite range in space named as not treated, in the head and in "What remains open"; the sentence of the authors quoted above added under "Class of potentials".
- **N215** (1 place): in the head "Open, beyond what the source asks:" is now "The source fixes neither the class of fields nor the size of β. Open under a wider reading:".
