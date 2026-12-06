# Paper audit 1: `paper/lpp-weights/main.tex`

"Exponentially many maximal paths in directed last-passage percolation with countable or unbounded weights", Paata Ivanisvili.

## Verdict: PASS WITH MINOR REVISIONS

I found no mathematical error.
- Theorem A, Proposition B and Corollary 1.1 are correct as stated, including constants, quantifiers and uniformity in n.
- Theorem A assumes E e^{t_0|ω_0|} < ∞. Proposition B assumes E|ω_0| < ∞ and E e^{tω_0^+} = ∞ for all t > 0.
- Fixes F-1 to F-4 from the hostile audit are applied.
- The integrability-free form of Proposition B appears only as a hedged remark.
- Both required revisions are wording or scope corrections. Neither changes a theorem, a proof, a constant or a rate.

### Required revisions

**R1. Lines 108 and 706: a claim beyond the verified record, and an inaccurate "only".**
- Line 108 says the lower exponential moment is used "only to show that every maximal path has a positive density of turns (Proposition 3.1 and Corollary 3.3)".
  - Proposition 3.1 is also used in Section 7, in case (a) of Proposition 7.1.
  - Remark 3.4 (line 315) states this correctly.
- Lines 108 and 706 also assert that (M) implies (T2) "for every purely atomic, non-degenerate law". This drops the upper exponential moment.
  - The verified record says that apart from Proposition 3′ the proof needs E e^{tω_0^+} < ∞ and P(ω_0 < −K) → 0 (constructor_A.md §10; audit_hostile.md §2.3; AUDIT.md "Open: …").
  - I checked the stronger statement and found it true (§3.8 below), but it is not in the record.
  - Question 10.1 assumes E e^{t_0ω_0^+} < ∞ anyway, so restricting the statement loses nothing.
- Replace the second sentence of line 108, from "The lower exponential moment" to the end of the paragraph, by:
  > The lower exponential moment is used in our proof only through Proposition~\ref{prop:mu}, that is, in Corollary~\ref{cor:turns} (every maximal path has a positive density of turns) and in Section~\ref{sec:T1}; by Remark~\ref{rem:reduction}, for purely atomic, non-degenerate laws with $\E e^{t_0\omega_0^+}<\infty$ the conclusion of Corollary~\ref{cor:turns} alone implies (T2).
- At line 706, read: "*For every purely atomic, non-degenerate law with $\E e^{t_0\omega_0^+}<\infty$ for some $t_0>0$, (M) implies (T2).*" The "Indeed …" justification is unchanged.
- Alternative: keep the general statement only after it has been added to the verified record.

**R2. Lines 503 and 117: the gap is replaced in both parts of Lemma 6.2, not only in the bound on |S_π|.**
- DKNPS use the gap c in both parts of their Lemma 10 (TeX lines 574–580 and 591–602).
  - Outside the cone: a path of weight ≥ (1−δ)n has ≥ (1−δ/c)n sites equal to 1, each with probability ≤ 1−p.
  - Inside the cone: |S| ≤ δn/c + 1.
- The paper's Lemma 6.2(i) (line 481) also changes the first use, to the level 1−η_0 and ρ_0 = P(ω_0 > 1−η_0) < 1.
- Line 503 calls the bound on |S_π| "The only change", while its own next sentence names a further change, from W_max to W̃. (U4) at line 117 describes only the chain-bound replacement.
- Line 503: replace "The only change with respect to \cite[Lemma~10]{DKNPS} is the bound on $|S_\pi|$: there it was $\delta n/c+1$, with $c$ the gap between $\max\Theta$ and the second largest value; here the near-maximal sites are controlled by $H_\eta$, at no cost in the rate." by:
  > The gap $c$ between $\max\Theta$ and the second largest value enters \cite[Lemma~10]{DKNPS} twice: in part (i), where we use instead the level $1-\eta_0$ and $\rho_0<1$, and in the bound $|S_\pi|\le\delta n/c+1$ of part (ii), where the near-maximal sites are controlled by $H_\eta$, at no cost in the rate.
- Line 117, (U4): begin the replacement with "for $x\notin C_{\beta_*}$, a level $1-\eta_0$ with $\Prob(\omega_0>1-\eta_0)<1$ replaces the gap;". Then continue "for $x\in C_{\beta_*}$, with probability at least …" as now.

### Optional suggestions (not required for PASS)

- **O1 (footnote, line 71).** The quoted paragraph is in arXiv:1801.05777v1, which is the only arXiv version, and in the first author's preprint dated January 17, 2018.
  - A third-party rendering of the published Annals text, reached through the DOI, lacks the paragraph. It is the same rendering that audit_hostile.md §5.3 used. The publisher's page blocks automated access.
  - The footnote already says the quote is from arXiv v1, so the citation is accurate as written.
  - After checking the publisher's PDF, consider adding: "The paragraph containing this remark does not appear in the published version."
- **O2 (line 67).** [CPV] and [KS] count paths with a prescribed proportion of open sites, not open paths.
  - [KS] counts N_n(α), the number of paths with at least αn sites of weight e^b.
  - The published DKNPS text, in the rendering reached through the DOI, describes [CPV, KS] as dealing with "paths having a weight which is close to the maximal one".
  - Suggested wording: "where the number of open paths, and of paths with a prescribed density of open sites, in Bernoulli environments has been studied in [GGM, Lac] and [CPV, KS]".
- **O3 (line 126).** Consider citing Y. Zhang, "A phase transformation for the number of optimal paths in first passage percolation", arXiv:1905.12819, next to [Nak]. It concerns first-passage percolation and does not affect novelty.
- **O4 (code/, STATUS.md).** Record the `surgery_check.py` invocation that produced `surgery_output.txt`:
  - seed 2026;
  - N_PER_LAW 5000 for `none` and `boxR`, 2000 for `nog3` and `sep2`.

  The seed is a command-line argument and is recorded nowhere. I recovered it by reproducing the first recorded `nog3` example; seeds 0 and 1 do not reproduce it. Note also that the script starts a 6-process pool.

---

## 1. Scope and independence

- **Audited version.**
  - `main.tex`: 782 lines, 87693 bytes, modified 2026-12-06 17:24 UTC. It was unchanged during the audit, and identical to the copy I compiled.
  - `main.pdf`: 20 pages, 458032 bytes.
  - `code/`: 3 scripts and 4 output files.
- **Read in full.**
  - The DKNPS TeX, `data/src/P121/exponentially-many-paths-finite5.tex`.
  - `targets/ROLES.md`.
  - `targets/lpp-weights/AUDIT.md`, `NOTE.md` and `audit_hostile.md`.
  - `constructor_A.md` §§7–10.
  - `paper/lpp-weights/STATUS.md`.
- **Fetched to /tmp only:** the arXiv v1 PDF.
- **Independence.** `AUDIT_paper_2.md` was not read; it did not exist when this report was written.
- **Process constraints.**
  - I ran no git write command.
  - Scratch files are in `/tmp/audit1`.
  - Re-runs used at most 2 processes, with numerical-library threads set to 1.
  - This file is the only file written in the repository.

## 2. Every use of the finiteness of Θ in DKNPS, and its replacement

I located each use independently in the DKNPS TeX, then compared my list with the paper's (U1)–(U7) at lines 110–122.

| DKNPS use (TeX line) | Paper | Replacement | Checked |
|---|---|---|---|
| Large deviations for bounded variables in Proposition 3 (l. 335) and Proposition 4 (l. 348), hence Corollary 5 and §2.2 | (U1) | Lemma 2.3 (Chernoff under E e^{t_0\|ω_0\|} < ∞), Propositions 3.1 and 3.2; the lower tail is used only in Proposition 3.1 | yes |
| p = min(P(ω=0), P(ω=1)) (l. 297); setting weights to 0 or 1 in Lemma 9, Lemma 10 and the proof of Theorem 2; cost p^{#sites} (l. 591, 695) | (U2) | Set_v, Raise_v = max(·,v), Lower_v = min(·,v) for atoms v, with cost ∏ p_{v_z}^{-1} (Lemma 2.5) | yes |
| The all-1 percolation regime of Lemma 9 (l. 476) needs max Θ to be attained | (U3) | Lemma 6.1 (Case II); not needed in Case I (Lemma 5.1) | yes |
| The gap c in Lemma 10 (l. 574–575), used in both parts (l. 578–580, 591–602) | (U4) | Lemma 6.2: (i) η_0, ρ_0; (ii) H_η via the chain bound | yes (wording: R2) |
| \|ω_y − ω_{y*}\| ≤ 1: threshold R−1 in Definition 11 (l. 492) and the inequalities of Claim 2 (l. 736 ff.) | (U5) | Definition 4.1: D_0 and deficit windows (b−ω)^+; sparse ω_{y*} < −K via the chain bound (G_3) | yes |
| ω_{x_j} ≥ 0 at slab endpoints in Lemma 12 (l. 639) | (U6) | Lemma 6.2 stated for W̃ = W_max − ω_x; slab events on disjoint levels (Lemma 6.3) | yes |
| Finite configuration space in Lemmas 6 and 8 (l. 394–418, 440–470) | (U7) | Lemmas 2.4 and 2.7 on the countable set Θ^V, each point with positive probability | yes |
| (Boundedness, not finiteness) Claim 2: a detour starting within distance R can reach distance R+1 (first bullet, l. 729) | line 122, Remark 4.4 | balls of radius R+2, separation L = 2R+5 | yes; the counterexample in Remark 4.4 is correct, and the DKNPS argument survives for weights in [0,1] |

I found no further use. One more spot depends on boundedness above rather than finiteness: the last step of DKNPS Lemma 12, where R-good windows use ω ≤ 1. In Case II, ω ≤ 1 still holds, and the paper uses (b−ω)^+ windows. The list (U1)–(U7) is complete.

## 3. Mathematics, line by line

### 3.1 Preliminaries (Lemmas 2.1–2.8, lines 154–279)
- **Lemma 2.1 (chain bound).**
  - (a) Checked the chain-counting bound x^{−N}(1−x)^{−dk}, the choice of x, and the arithmetic giving e^{−sN} for q ≤ (s/c_d)^d and s ≤ 1/(2d), with c_d = e^{2+1/d}/d.
  - (b) Checked integration of (a), including the step min(A, B+2) ≤ B + 2A^{1/d}.
- **Corollary 2.2.** The layer-cake argument under I = ∫ P(ω^+ > s)^{1/d} ds < ∞ is correct.
- **Lemma 2.3.** C = ½ max E[Y² e^{t_0|Y|/4}], λ = min(τ/(2C), t_0/4) and c(τ) = λτ/2 are correct, as is the one-sided version by dominated convergence.
- **Lemma 2.4** (DKNPS Lemma 6 for countable Θ^V). The rearrangement of nonnegative series is correct.
- **Lemma 2.5.** The case analysis of the sets A_z is correct.
- **Lemma 2.7.** 4^{δn}·2^{3δn} = 2^{5δn}.
- **Lemma 2.8 (a), (b).** Correct.

### 3.2 Turns (Section 3, lines 282–316)
- **Proposition 3.1** (F-1 applied, line 288).
  - ℓ = min(x_{i_0}, r) ≥ β′n and 2ℓ ≤ n.
  - The n+1 summands of Y are independent, since y* ∉ π° and the partners lie on distinct levels.
  - E Y − μn ≥ ¼β′Δ(n+1).
- **Proposition 3.2.** The count d(d−1)^j C(n−1, j) is correct, and C(n−1, j) ≤ C(n, j) gives e^{nH(κ)}. Only the upper tail is used.
- **Corollary 3.3 and Remark 3.4:** correct.

### 3.3 The surgery (Section 4, lines 320–400)
- **Setup.** The balls B(y) of radius R+2 are disjoint (L = 2R+5). (F1)–(F3) hold, and the cases of (eq:T) are disjoint and exhaustive.
- **Counting.** |𝒮(ω)| ≥ (δ_3/(Lδ))^{k_n}.
- **Cost.** The hypothesis of Lemma 2.4 is stated explicitly at line 364 (F-3), with ε = p_*^{(2R+5)^d k_n}. The bracket in the final estimate equals e^{−2}.
- **Claim 4.3**, re-derived in full:
  - (L1): partners z* inside a ball have ω′ ≤ a < b ≤ ω′_z.
  - (L2): the j ≤ R+1 case, where radius R+2 is needed exactly at j = R+1; the j ≥ R+2 window case, using (g3) and (F2); and excursions containing several y*.
  - (L3): the bifurcation bookkeeping.
- **Conclusion.** Maximality of π in ω′, the description of all maximal paths of ω′, and distinctness of the switched paths (Lemma 2.7) all hold.

### 3.4 Case I (Section 5, lines 402–442)
- **Lemma 5.1.**
  - The F-2 argument for s* > −K is correct (line 407).
  - The choices of a_0, an atom a, and an atom b ∈ (a, s*) are valid.
  - G_2 and G_3 follow from Lemma 2.1(a).
  - Discards (1)–(5) leave κn − 6εn − 2R − 4 ≥ κn/2 good turns.
  - Each window has ≥ m indices outside A, so its sum is ≥ m(b−a) > D_0.
- **Theorem 5.2.** δ = ½min(δ_4, ε/4) and 4e^{−2δn} ≤ e^{−δn}.

### 3.5 Case II (Section 6, lines 444–542)
- **F-4** (V with R := 1) is applied at line 446.
- **Lemma 6.1.**
  - Consistency and locality, including the argument that E = {y*}, are correct.
  - ε = p_*^{(2d−1)k_n} and |𝒮| ≥ (κ/(2δ))^{k_n}.
  - 32[64δ/(κp_*^{2d−1})]^{k_n} = 32e^{−2k_n}.
- **Lemma 6.2.**
  - The constants are chosen in a consistent order.
  - (i): e^{nH(δ/η_0)}ρ_0^{n(1−δ/η_0)} and the union bound give e^{−λn/4}.
  - (ii): |S_π| ≤ s_0n on H_η; ω′ ∈ ℰ′; |𝒯(ω′)| ≤ 2^{δn}e^{(n+1)H(s_0)}; hence P(ℰ) ≤ 2e^{−δ_1n/2}.
  - n_0 is independent of x and of its direction.
- **Lemma 6.3.**
  - A(y,y′) depends only on levels ‖y‖, …, ‖y′‖−1, through W̃.
  - |𝒳| ≤ (r+1)^{(d−1)m} and P(ℰ_slab) ≤ e^{−m}.
  - At most 5κm/16 slabs are saturated.
  - The windows of length R = 2r contain the adjacent slabs.
  - At least κn/4 − 7r − 4 ≥ δ_3n good turns remain.
- **Theorem 6.4:** correct.

### 3.6 From (T2) to (T1), and uniformity (Section 7, lines 544–562)
- **Proposition 7.1.** The trichotomy (a)/(b)/(c) is complete, and paths to points outside C_β have fewer than 2β‖x‖ < κ‖x‖ turns. Level n−1 has at most n^{d−1} sites, and δ = min(c, κ, δ′)/4 works.
- **Uniformity.** Every "n large" threshold in Sections 3–7 depends only on (d, law, β), never on x.

### 3.7 Proposition B (Section 8, lines 564–605) and Corollary 1.1
- **Part (ii).**
  - L is the only path through C.
  - A is a function of (ω_z)_{z∉C}, which gives (eq:defeat) by independence.
  - Case I < ∞: E A ≤ C_1(n+1), then Markov's inequality, then the choice of s_k, c_k and n_k with 2C_1(n_k+1) ≤ s_k < 2C_1(n_k+2).
  - Case I = ∞: C_2 = E|ω_0| > 0 and n_k+1 = ⌊(s_k/(2C_2))^{1/d}⌋.
  - Both cases give e^{−o(n_k)}, with x_k ∈ C_β for every β < 1−1/d.
- **Part (i).** The straight path is the only path of length n that contains c, and the same two cases apply.
- **Remark 8.1.**
  - (1): the arithmetic is correct.
  - (2): hedged ("It seems … We do not claim this here"), consistent with the record.
  - (3): correct.
- **Question 10.3.** It quotes Remark 8.1(1), which needs I < ∞; moments of order q > d imply this.
- **Corollary 1.1** follows immediately from Theorem A and Proposition B.

### 3.8 Remark 10.2 (lines 701–713)
- The claim "(M) ⇒ (T2) for every purely atomic, non-degenerate law" is true. Sections 4–6 use the law only through:
  - Corollary 3.3;
  - Lemma 2.1(a), which needs only small probabilities;
  - the limits listed at line 706.
- Prop B is consistent with this: for its laws (M) fails, since the staircase is the unique maximal path with probability e^{−o(n)}.
- The (M′) argument for (T1) is correct.
- The remark's statement is nevertheless broader than the record, hence R1.

## 4. Consistency with the record

| Item in the paper | Record | Status |
|---|---|---|
| Theorem A (lines 81–83) | verified (AUDIT.md) | consistent |
| Proposition B with E\|ω_0\| < ∞ (lines 93–100) | verified | consistent |
| Corollary 1.1 (lines 104–106) | immediate from A and B | consistent |
| Integrability-free B | not verified | appears only in Remark 8.1(2), hedged; consistent |
| Lower exponential moment needed? (Question 10.1) | open | stated as open; consistent |
| "(M) ⇒ (T2) for every law" (lines 108, 706) | record states it only with E e^{tω_0^+} < ∞ | **R1** |
| F-1 / F-2 / F-3 / F-4 | required fixes | applied at lines 288 / 407 / 364 / 446 |
| Numerics | evidence only | labelled "numerical evidence only" (line 609, all captions) |

## 5. Quotation, credits, bibliography

- **Quotation (lines 72–75).**
  - The quote is verbatim against DKNPS TeX line 290 and against the arXiv v1 PDF (p. 2, Section 1).
  - The following sentence (line 75) is also verbatim.
  - arXiv has only v1 (2018-01-17, 15 pp.).
  - The footnote's numbering matches the TeX source: one shared counter, Claim 1 in the proof of Lemma 9, Claim 2 in the proof of Theorem 2. The published rendering mentioned in O1 uses the same numbering.
- **Credits.**
  - The DKNPS strategy, Lemma 6, Definition 7, Lemma 8, Lemmas 9, 10 and 12, and Claim 2 are credited ("cf.") wherever they are adapted.
  - Martin's greedy-path condition [Mar02] and Nakajima's FPP result [Nak] are credited accurately. [Nak] matches the abstract: "the number of optimal paths has an exponential growth if the distribution has an atom".
- **Bibliography.** I checked all ten entries against DOI metadata and an open scholarly index. All are correct:
  - CPV: J. Stat. Phys. 131(2), 357–379.
  - CGGK: Ann. Appl. Probab. 3(4), 1151–1169.
  - DKNPS: Ann. Probab. 48(5), 2176–2188.
  - GK: Ann. Appl. Probab. 4(1), 76–107.
  - GGM: Ann. Probab. 45(6A), 4071–4100.
  - KS: Braz. J. Probab. Stat. 24(2), 300–320.
  - Lac: Electron. J. Probab. 17, no. 41.
  - Mar02: Stochastic Process. Appl. 98(1), 43–66.
  - Mar06: Markov Process. Related Fields 12(2), 273–299. This entry has no DOI, but it matches DKNPS's own citation.
  - Nak: J. Stat. Phys. 174(2), 259–275.
- **Citation hygiene.** Every entry is cited, and every citation resolves.

## 6. Novelty (search up to December 2026)

- **Citing works of DKNPS.** Two open citation indexes return 6 and 9 citing works. Their union is exactly the nine works listed in audit_hostile.md §5.2. None extends DKNPS to countable or unbounded weights, and none states a result of the type of Proposition B.
- **arXiv searches.** I searched the arXiv API for:
  - "maximal paths" with percolation;
  - "number of maximal paths", "number of optimal paths", "maximizing paths";
  - last-passage percolation with countable or atomic weights;
  - bifurcation with last passage.

  Nothing relevant appeared. The only additional item is arXiv:1905.12819, on first-passage percolation (O3).
- **General web search.** Nothing found.
- **Verdict.** Theorem A and Proposition B are both NEW AS FAR AS WE CAN TELL. This agrees with the record and with the paper's line 126.

## 7. Writing rules and compilation

- **Author.** The sole author is Paata Ivanisvili (line 46 and the PDF metadata).
- **Acknowledgment.** The prescribed acknowledgment sentence appears exactly once, at line 725. It is the only line of an unnumbered Acknowledgments section and the last line of text before the bibliography, the same placement as the sibling papers.
- **Company names.** A search of `main.tex`, `code/` and `STATUS.md` finds no company or product names elsewhere.
- **Compilation.** I compiled a copy in `/tmp/audit1/paper` with pdflatex, three passes.
  - Exit code 0, with no warnings, overfull or underfull boxes, or undefined references.
  - The output is 20 pages, letter size, 458032 bytes.
  - The text extracted from the fresh PDF is identical to that of the repository PDF.

## 8. Code re-runs (≤ 2 processes)

| Script and arguments | Result |
|---|---|
| `count_paths.py validate` | 2100 boxes, 0 mismatches with brute force; identical to `validate_output.txt` |
| `count_paths.py bern,acc0.2,twosided 50,100,200 4000 2026` | all 9 lines identical to `counts_output.txt` |
| `propB_mechanism.py` | output identical to `propB_output.txt` (Part 1: 980/980) |
| `surgery_check.py`, all four variants, seed 2026, N = 5000 / 2000 per law | single-process driver calling the script's own `task` function: all 24 per-law lines identical (instances, Σ\|S\|, violations, violation kinds, examples) |

The surgery totals reproduce Table 2: 30000 / 47053 / 0, 12000 / 24394 / 9, 12000 / 33918 / 4636, and 30000 / 47043 / 57.

The tables against the stored outputs:
- Table 1: all 96 cells are identical to `counts_output.txt`.
- Table 2: the totals and the violated conditions (c1)–(c4) are identical.
- Table 3: it equals `propB_output.txt` rounded to 3 decimals, and to 2 decimals for the medians.

The laws and parameters in the code match the descriptions in Section 9. The truncation statement at line 611 is a correct upper bound: about 9·10^{−4} expected occurrences over the three affected laws.

## Re-review of the revision

### Final verdict: PASS WITH MINOR REVISIONS

R1 and R2 are resolved, and every other change is correct. The revision introduces one new inaccurate sentence, at line 102, fixed by a one-phrase change (R3 below). Once line 102 is changed as specified, this auditor's verdict is **PASS**, with no further review needed. No theorem, proof, constant or rate changed.

### Version reviewed
- **Files.**
  - `main.tex`: md5 c480fb80…, 791 lines, 89481 bytes.
  - `main.pdf`: md5 5e9dd987…, 21 pages, 459658 bytes.
  - The scripts and outputs in `code/` are unchanged: their md5s match REVISIONS.md, and they are byte-identical to the copies I re-ran in §8.
  - `code/RUNS.txt` is new.
- **Diff.** I diffed the revision against the audited `main.tex` (md5 8e9b6cd1…). There are ten hunks, at new lines 53, 67, 102, 108–112, 121, 130, 507, 660, 710 and 783–787. These are exactly the changes listed in REVISIONS.md; nothing else changed.
- **Process.** I read REVISIONS.md as instructed. I did not read AUDIT_paper_2.md, which now exists. I ran no git write command.

### R1: resolved
- **Line 112.**
  - The sentence is the requested text, with "for (T1)," inserted.
  - The insertion is accurate: Proposition 3.1 enters Section 7 only through case (a) of Proposition 7.1, that is, for (T1).
  - It is consistent with (U1) at line 118, Remark 3.4 at line 319, and Question 10.1.
- **Line 710.** The italic statement is restricted to laws with E e^{t₀ω₀⁺} < ∞. The unchanged "Indeed …" justification still proves it; it proves the general form. It is now consistent with the verified record.

### R2: resolved
- **Line 121, (U4).**
  - It now states that the gap is used in both parts of DKNPS Lemma 10, with the correct role in each: the probability bound outside a cone, and the number of modified sites inside it. This matches DKNPS TeX lines 574–602.
  - It gives both replacements, matching Lemma 6.2(i) and (ii): the level 1−η₀ with P(ω₀ > 1−η₀) < 1, and the chain bound.
- **Line 507.** The new text is accurate, and the change from W_max to W̃ is now introduced with "In addition".

### Other changed passages
- **Abstract, line 53.** Correct: one large weight in (i), for paths of length n, and d−1 large weights in (ii), for paths to a point.
- **Line 102.** The paragraph is correct apart from R3.
  - "A bounded number of large weights" is right.
  - The competing weight is of order n when the integral I is finite: E A ≤ C₁(n+1), by Corollary 2.2.
  - Its mean is at most C₂(n+1)^d in general, as at line 592.
  - The law e^{−√k} has I < ∞, so weights of order n suffice for it.
- **Proof of Corollary 1.1, lines 108–110.** Correct.
  - e^{s|ω|} ≤ e^{sω⁺} + e^{sω⁻}, and both terms increase with s. So s = min of the two exponents gives E e^{s|ω₀|} < ∞, and Theorem A applies.
  - The "only if" part follows from Proposition B, whose hypothesis E|ω₀| < ∞ is a hypothesis of the corollary.
- **Line 67.** Correct. The pairing is: open paths in [GGM, Lac], and paths with a prescribed density of open sites in [CPV, KS].
- **Line 130.**
  - [Lac] was checked against its abstract (arXiv:1201.4552). For d ≥ 5 and spread-out f there is p_c^{(2)} > p_c such that Z_N/p^N decays exponentially for p ∈ (p_c, p_c^{(2)}). Since Σf = 1, E Z_N = p^N, so "an intermediate phase … in which this number is exponentially smaller than its mean" is accurate.
  - [Zha] was checked against the paper (arXiv:1905.12819v1, Theorem in §1, p. 3). If F(0) = p_c = 1/2 on ℤ², then exp(n^{c₁}) ≤ N_n ≤ exp(n^{c₂}) with probability ≥ 1 − n^{−δ}, where 1 < c₁ ≤ c₂ < 2. So "the critical case, where a passage time vanishes with probability p_c = 1/2" is accurate.
  - The repel/attract sentence keeps its content.
- **Line 660.** Correct. The six laws bern, geom, twosided, nonatomsup, acc0.2 and acc0.5 satisfy the hypotheses of Theorem A; sqrtexp and poly3 have no exponential upper moment.
- **Bibliography [Zha], lines 784–787.** The title, arXiv number and year match arXiv, which has a single version (v1, 2019). The entry is in alphabetical order and is cited at line 130.
- **`code/RUNS.txt` and STATUS.md.** The recorded invocations match the scripts' seeding:
  - validate: seed 7, the default;
  - `count_paths.py`: one generator per (law, n), from seed 2026;
  - `propB_mechanism.py`: seed 20261206, hard-coded;
  - `surgery_check.py`: one generator per (mutant, law), from seed 2026.

  They also match the order of the blocks in `surgery_output.txt`. My single-process re-runs (§8) confirm the statement that results do not depend on how the jobs are split into processes. O4 is resolved.
- **Optional items.** O2 and O3 are applied correctly. O1 was not applied, which is acceptable: the footnote is accurate as written.

### Required revision

**R3 (line 102).** The new sentence reads:

> That total weight is of order $n$ when $\int_0^\infty\Prob(\omega_0^+>s)^{1/d}\,ds<\infty$, and its mean is at most of order $n^d$ in general; in each case, without an exponential upper moment, such weights are not exponentially unlikely along a sequence of scales.

- For the "in general" case, this asserts that without an exponential upper moment, weights of order n^d are not exponentially unlikely.
- That is false when the integral is finite. For P(ω₀ ≥ k) = e^{−√k} and d = 2, P(ω₀ > Cn²) = e^{−√C·n}.
- The bound of order n^d is needed only when the integral is infinite, and only then is the claim true. The reason is then the divergence of the integral, not merely the missing exponential moment: P(ω₀ > s) ≥ e^{−cs^{1/d}} for arbitrarily large s (line 570).

Replace the sentence by:

> That total weight is of order $n$ when $\int_0^\infty\Prob(\omega_0^+>s)^{1/d}\,ds<\infty$, and otherwise its mean is at most of order $n^d$; such weights are not exponentially unlikely along a sequence of scales, in the first case because there is no exponential upper moment, and in the second because the integral is infinite.

The statements and proofs of Proposition B (Section 8) are unaffected.

### Compilation and writing rules (revised version)
- **Compilation.** I compiled a copy in `/tmp/audit1/rev` with pdflatex, three passes.
  - Each pass exited with code 0. There are no warnings, overfull or underfull boxes, or undefined references.
  - The output is 21 pages, letter size, 459658 bytes.
  - The text extracted from it is identical to that of the repository PDF, and contains no "??" or "[?]".
- **Writing rules.**
  - The sole author is Paata Ivanisvili (line 46 and the PDF metadata).
  - The prescribed acknowledgment sentence occurs exactly once, at line 729, the last line before the references.
  - There are no company or product names elsewhere in `main.tex`, `code/RUNS.txt`, STATUS.md or REVISIONS.md.
