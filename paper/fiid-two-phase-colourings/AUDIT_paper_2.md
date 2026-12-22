Curated by Paata Ivanisvili

# Paper audit 2: `paper/fiid-two-phase-colourings` (N193)

Audited file: `main.tex`, md5 `d5da459501dd2bca76713a83376aa5f6` (15 pages), the same at the start (08:56 PT) and at the end. 22 December 2026. The report of the other paper auditor was not opened.

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 2, MINOR 6. All theorems and proofs are correct as printed. The two major points concern the introduction (status in the literature, list of the exact values) and a missing warning for readers who test the rule by simulation.

`code_audit2/fixes.diff` contains all fixes. It was tested: it applies to the audited file with `patch -p1`, and three runs of `pdflatex` give 16 pages without warnings, undefined references or overfull lines.

---

## 1. Statements and proofs

Every step was checked line by line. "Rewritten" means: the proof in the paper differs from the verified report of the target, so it had been checked by nobody but the writer.

| Statement | Proof | Remarks |
|---|---|---|
| Section 2.1, independence of I | correct | also for thresholds below 2 and for vertices without available neighbours |
| Types and Table 1 | correct | every directed edge of F has exactly one type; the partner types are r–r, r–b, r–s, b–s, c–c, e–e |
| Lemma 2.1 (rewritten) | complete and correct | the influence of u on V(u,v) in round n is only on the question whether v joins I; types r_n and s_n checked with an activated u |
| Recursion (2.4)–(2.6), Lemma 2.2 (rewritten) | complete and correct | Step 4: all contributions checked, in particular "w remains available, v leaves" (σ_n h_n) and "v is activated and blocked"; Step 5: no circularity, because H_κ(1) does not contain ν |
| Remark 2.3 | correct | |
| (R1)–(R3), messages, (3.3), (3.4) | correct | D(v) and the times on one side agree with those in F by Lemma 2.1 |
| Lemma 3.1 | correct | identity (3.8), derivative (3.7), positivity for q ≥ 3 |
| Theorem 3.2 | correct | |
| Lemma 4.1 | correct | right-continuity uses the strict inequality; the constants come from a finite cover |
| Lemma 4.2 | correct | all estimates are made given the types; density of U_v at most 3d−2; the factor 2/q; no event is lost outside Q_i |
| Lemma 4.3, proof of Theorem 3.2 | correct | also for isolated vertices of F |
| Lemma 5.2 (rewritten, one family of upper bounds) | complete and correct | for k = 0 the inequality G(1,t) ≤ 1 replaces (b); the text says so |
| Proposition 5.1 | verified | Section 2 below |
| Theorem 1.1, Corollary 1.2 | correct | the lower bound is quoted correctly from the companion paper, Theorem 1.5, which covers all Γ and approximate colourings; Bowen's theorem is used correctly |

## 2. Computer-assisted part

1. *Rerun.* Both programs of the paper were compiled and run again on a copy. The enclosures and the outputs of `certificate.cpp` are identical byte by byte; `second_check.py` gives the same output apart from the running time.
2. *Own rigorous check* (`code_audit2/arb_check.py`, written from the text of the paper, ball arithmetic, first phase with 2000 bits, the rest with 120 bits). It takes the grid and the candidate vectors as data and proves (a) and (b) of Lemma 5.2 for all intervals; (a) is checked with (5.1), both terms evaluated at one point. Result: verified for (7,3), 116 intervals, largest quotient 0.994502, and for (10,4), 306 intervals, largest quotient 0.994958.
3. *An identity that tests all H_κ(1) at the same time.* The two sides of an edge are independent given the types, so
   Σ_n [(H_r+H_b+H_s)² − H_b² − H_s² + H_c²](1) + H_e(1)² must be the probability that both ends of an edge are in F, which is 1 − 2·density(I) = 2R_0(d)|_{y=1} − 1. In ball arithmetic the difference of the two sides is 0 within 3·10⁻³³ in both cases.
4. *Simulation with few rounds* (`compare.py`): for d = 5 with 5 rounds and d = 4 with 4 rounds the laws of the types and the generating functions (2.11) at three random points agree with random regular graphs of 2·10⁶ vertices (all deviations within two standard errors).
5. *Simulation of the complete rule*: see M2.

## 3. MAJOR

**M1. Status in the literature and the list of exact values.** The draft was written before the literature decision. The abstract says only that Lyons and Nazarov asked for the number, the paragraph "Large degree" quotes three papers without theorem numbers, and two of them (Bernshteyn 2019 and Rahman–Virág) do not suffice together, because they bound different numbers. The value for F₂ and Thornton's question are not mentioned. Changes (M1a–M1o in the patch):
- abstract: the number is (1+o(1)) d/log d by theorems of Bernshteyn and of Rahman and Virág; exact values were known only for d = 3, 4, 6; the values for F₂ and F₃ with their source;
- Section 1.2, "Large degree": theorem numbers, and which theorem belongs to which group (text agreed in `NOTE_STATUS.md`);
- Section 1.3: table (1.3) of all exact values (d = 3, 4, 6, 7, 10), with sources; "open for d = 5, 8, 9 and for all d ≥ 11"; Corollary 1.2 for F₂, F₃, F₅ with the credit for F₂ and F₃ (companion paper), Thornton's Problem 4.1, Problem 1.1 of the AIM list, and Thornton's result for the approximate number of F₂;
- Section 3: new Remark 3.3. With J = 1 and θ_1 = 1 nobody is activated, I is empty, and Theorem 3.2 becomes the criterion of the companion paper: x = (1−t)^{3d−2} g(x), spectral radius x g'(x)/g(x). With two identities between polynomials this proves χ(T_4) ≤ 3 and χ(T_6) ≤ 4 in ten lines. So the paper contains a proof of all upper bounds in the table for d ≥ 4. (Checked by hand, by computer algebra, and numerically with the general formulas; the hostile audit of the target made the same observation for J = 0. The values themselves are verified and final in the companion paper.)
- Section 6: the proof of the corollary for n = 2, 3, 5, and the lower bounds for d = 4, 6;
- open question (1): "exact value", all d ≥ 11;
- bibliography: Bernshteyn 2022, Thornton 2024, AIM list.

**M2. A direct simulation of the rule with the printed thresholds seems to contradict the paper.** I ran the complete rule with the thresholds of Table 2 on random regular graphs with 10⁶ vertices. The densities of I were 0.280 and 0.286 for d = 7 and 0.064 and 0.211 for d = 10 (instead of 0.2986 and 0.2496), and the second phase produced forced chains with 20 to 60 percent of all vertices and hundreds to tens of thousands of conflicts. The reason is not an error of the paper: the recursion (2.4)–(2.6) amplifies a perturbation of the first round by a factor of about 10^5.5 (d = 7) and 10^6.6 (d = 10) up to round 100 (`amplification.py`), so the fluctuations of a finite graph grow. On the infinite tree there are no fluctuations. If the threshold is adapted in every round such that α_n has the value of the tree, the simulation agrees: densities 0.2985–0.2988 and 0.2496, average degrees of F 4.02 and 6.67, at most 7 conflicts in 10⁶ vertices, and no growth for 4·10⁶ vertices. The paper must say this, otherwise a careful reader will believe that the theorem is false. New paragraph after Table 2.

## 4. MINOR

- **m1** (line 610). The largest spectral radius for (10,4) is about 0.976, not 0.973, and for (7,3) about 0.944 (my values: 0.9764 at t = 0.0139 and 0.9444 at t = 0.0140). Not used in a proof.
- **m2** (line 546). "0.2496…" is not a correct beginning of the decimal expansion: the density is 0.249595…. Replaced by "about 0.2496" (part of the replacement M2).
- **m3** (Table 3). Largest component of the v_k for (10,4): 47.2 (47.246), not 47.3.
- **m4** (line 83). Random 7-regular graphs: "we know from the literature only that it is 4 or 5" is out of date. By an unrefereed preprint of Chen, Wang and Zhang (arXiv:2610.40510, Theorem 4.3, read) the number is at most 4 if 7 is below a threshold given by a variational problem; the threshold is not computed there. The preprint arXiv:2612.35408 (21 December 2026) does not cover four colours and d = 7 with its explicit condition and is not needed.
- **m5** (line 103). Table 8.1 of Hoppen and Wormald gives 0.31068; "0.3106" is a truncation.
- **m6** (line 573). Interval arithmetic overestimates the growth of errors (factor 5 per round against a total factor of about 10⁶); one clause added, so that this passage and M2 do not seem to contradict each other.

## 5. Literature

The 20 bibliographic entries (after the fixes) were compared with Crossref, arXiv or the web page of the list: correct. The survey of Kechris and Marks is quoted as in the companion paper. Read today for the statements that are quoted: Hoppen–Wormald (Section 8.2.1, Table 8.1), Kemkes–Pérez-Giménez–Wormald (Theorem 1: gives 5 for d = 10 and "4 or 5" for d = 7), Conley–Marks–Tucker-Drob (Corollary 5.4), Thornton (Theorem 1.1, Problem 4.1), Chen–Wang–Zhang (Theorem 4.3), Galanis–Štefankovič–Zhang (Theorem 1.6, Corollary 1.7), AIM list (Problem 1.1). Read this morning for the record of N193: Bernshteyn 2019 (Theorem 1.1), 2022 (Section 3), 2023 (Theorem 3.9), Rahman–Virág (Theorem 2.1). Not opened: Wormald 1995, Duckworth–Zito 2009 (quoted by Hoppen and Wormald as in the paper), Achlioptas–Molloy 1997, Kechris–Marks (as in the companion paper).

New searches (arXiv, web, 22 December 2026): no other source for four colours on T_7, five colours on T_10, or the measurable chromatic number of F_5.

## 6. Optional

`code_audit2/optional.diff` (to be applied after `fixes.diff`; 17 pages) adds the remark on two colour classes from the second report of the target (for k ≤ 1 + d/2 some two colour classes together have an infinite component). It is verified twice in the target. The paper does not need it. I do not recommend it unless a remark on the open cases is wanted.

## 7. Form

Author line, `pdfauthor` and the single acknowledgment sentence are as required. No internal names, no companies or products apart from the disclosure sentence. The numbering in the comments of the programs ((2.4)–(2.6), Lemma 5.2) stays correct after the fixes.

## 8. Files

`code_audit2/`: `fixes.diff`, `optional.diff`; `arb_check.py` with `arb_check_7.out`, `arb_check_10.out`; `formulas.py`, `rad.py`, `rad.out`; `first_phase_sim.cpp`, `compare.py`, `compare.out`; `amplification.py`, `amplification.out`; `two_phase_fixed_thresholds.cpp`, `two_phase_adapted_thresholds.cpp`, `two_phase_sim.out`.
