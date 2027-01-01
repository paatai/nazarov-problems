# Status — paper/lpp-weights

`main.tex` and `main.pdf` are now **version 2** (29 pp.); see the part "Version 2" at the end of this file. Everything before that
part is the unchanged record of version 1 (FINAL, 21 pp.).

- Target: targets/lpp-weights (P121-Q2). Problem quoted verbatim from H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres,
  V. Sidoravicius, "On the number of maximal paths in directed last-passage percolation", Ann. Probab. 48 (2020), no. 5,
  2176–2188; arXiv:1801.05777 (TeX data/src/P121/exponentially-many-paths-finite5.tex, line 290), Section 1, p. 2:
  "Similarly, the argument may extend to countable sets Θ, and even to unbounded random variables under some mild moment
  assumptions."
- Paper: main.tex / main.pdf (21 pp., pdflatex, three passes, no warnings), "Exponentially many maximal paths in directed
  last-passage percolation with countable or unbounded weights", author line "Curated by Paata Ivanisvili".

## Contents

| Item | Where | Status |
|---|---|---|
| Theorem A: d ≥ 2, purely atomic non-degenerate law, E e^{t\|ω_0\|} < ∞ ⇒ (T1) and (T2) | §§3–7 | verified (targets/lpp-weights/AUDIT.md), fixes F-1 to F-4 applied |
| Case I (sup Θ not an atom): surgery Lemma 4.2 + Lemma 5.1, no DKNPS Lemmas 9/10/12 | §§4–5 | verified |
| Case II (max Θ an atom): DKNPS Lemmas 9, 10, 12 adapted; gap replaced by chain bound | §6 | verified |
| Proposition B: E\|ω_0\| < ∞ and E e^{tω^+} = ∞ ∀t ⇒ (T1), (T2) fail (unique maximal path w.p. e^{−o(n)}) | §8 | verified |
| Corollary 1.1 (iff, under a light lower tail) | §1 | one-line proof from A and B |
| Where DKNPS uses finiteness of Θ, items (U1)–(U7), and the radius R+2 (Remark 4.4) | §1.4, §4 | written in full |
| Proposition B without E\|ω_0\| < ∞ | Remark 8.1(2) | NOT claimed; mentioned only as "seems to hold" |
| Open: is the lower exponential moment needed? Missing lemma (M): ≥ κ‖x‖ turns w.p. ≥ 1 − e^{−κ‖x‖} | §10 | open |
| Open: polynomial moments without a rate; laws with a continuous part | §10 | open |
| Numerics, d = 2 (evidence only) | §9 | code/ |

Fixes from targets/lpp-weights/audit_hostile.md: F-1 (Prop 3.1, |S°| = ℓ ≥ β′n), F-2 (Lemma 5.1, s* > −K), F-3 (Lemma 4.2,
hypothesis of the map principle stated explicitly), F-4 (§6, V defined with R := 1).

## Code (code/, all files < 1 MB)

- count_paths.py → counts_output.txt (Table 1; d = 2, x = (n/2, n/2), B = 4000, seed 2026) and validate_output.txt
  (brute-force check on 2100 small boxes, 0 mismatches).
- surgery_check.py → surgery_output.txt (Table 2; exact check of Claim 4.3: 0 violations in 30000 instances; the three
  broken variants are caught).
- propB_mechanism.py → propB_output.txt (Table 3; staircase unique in 980/980 trials; −ln(LB_n)/n → 0 for the laws without
  exponential moment).
- RUNS.txt: exact invocations of the stored outputs (surgery_check.py: seed 2026, N_PER_LAW 5000 for none and boxR, 2000
  for nog3 and sep2, 6-process pool; count_paths.py: B = 4000, seed 2026, validate seed 7; propB_mechanism.py: seed 20261206).

## Status

- (History) Status: **revisions applied, awaiting confirmation by both auditors**.
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 09:54 PT; R1 restrict '(M) ⇒ (T2) for every purely atomic law' to laws with
  E e^{t₀ω₀⁺} < ∞ and say where the lower moment enters; R2 'the only change' is wrong — the gap is replaced in both parts of Lemma 6.2).
  Paper audit 2: PASS WITH MINOR REVISIONS (AUDIT_paper_2.md; item 1 'weights of order n' needs ∫_0^∞ P(ω₀⁺ > s)^{1/d} ds < ∞,
  otherwise order n^d; item 2 'a single large weight' omits the d − 1 staircase corners; item 3 = R1).
- Revisions: all required items (R1, R2; items 1–3) and the optional suggestions O2, O3, O4 and those of audit 2 applied;
  O1 not applied (publisher's text not checkable). Request, exact change and new line numbers for each item: REVISIONS.md.
  Audited main.tex md5 8e9b6cd179862f61f95ba8fb16872d4b (20 pp.); revised main.tex md5 c480fb802a4800d0100c69cc351f6b09,
  main.pdf md5 5e9dd9872235a6c22e9b7775f91e1f6d (21 pp.). No theorem, proof, constant or rate changed.
- Paper audit 1 re-review: PASS WITH MINOR REVISIONS (R3: one sentence at l. 102), applied verbatim 10:21 PT; per the auditor this makes the
  verdict PASS with no further review. Paper audit 2 re-review: **PASS**, and round 2 on the R3 sentence: **PASS** (10:26 PT).
- Status: **FINAL** (passed two independent paper audits).

# Version 2

**Version 2: FINAL** (2026-12-08 15:27 PT; both version-2 paper audits passed — audit 1 PASS, audit 2 PASS WITH FIXES — and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 39ba4b9f73f7f3e5a964c354cc27fd31, `main.pdf` md5 8fff42deae9971d8d78b3a49327c06d4, 29 pp., commit 16c542bf). (History: version 2, revision 1 was awaiting confirmation by both paper auditors.)

- Files (version 2, revision 1): `main.tex` md5 39ba4b9f73f7f3e5a964c354cc27fd31 (1068 lines); `main.pdf` md5
  8fff42deae9971d8d78b3a49327c06d4; **29 pp.** Version 2 as audited (commit 195c487c): `main.tex` md5
  3161a08918954b1e80164f5a5629a9fb (1067 lines), `main.pdf` md5 d6f6046ef005c941335ff42a36d96f8c, 29 pp. (version 1: 21 pp.).
  Revision 1 is described in the part "Version 2, revision 1" below and, item by item, in `REVISIONS.md`.
- Version 1 (FINAL) is commit 724d6d11: `main.tex` md5 a5e1db004bfacedaca184ed9fbf4efac, `main.pdf` md5
  c5cb17c011be7647bf805846a5a333cc, 21 pp. `AUDIT_paper_1.md`, `AUDIT_paper_2.md` and `REVISIONS.md` are unchanged and refer to
  version 1.
- Build: four pdflatex passes at `nice -n 10` in a fresh /tmp directory, with only `main.pdf` copied back; there are no auxiliary
  files in the paper directory. The log has no warnings, no undefined references or citations, no over- or underfull boxes and no
  rerun request. `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty (`pdfcreator={}` and
  `pdfproducer={}` are new; in version 1 both fields were filled in). The author line is now
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The title and the acknowledgment line are unchanged. A grep over `main.tex`,
  the text of `main.pdf`, `STATUS.md` and the new files in `code/` for names of companies or software agents and for e-mail
  addresses finds only the mandated acknowledgment line.
- Sources, all in `targets/lpp-weights/`: `AUDIT.md`, parts "Second pass" and "Coordinator's verdict, second pass" (2026-12-08
  13:40 PT), followed exactly; `constructor_B.md` (md5 56aec431211536e5203c424ac7978060), §§2–7 for the proofs and §9 for the scope;
  `audit_hostile_B.md` (md5 969fbf1b66f9bf275af507b52a11dc65), whose five wording fixes F1–F5 are applied;
  `blind_reconstruction_B.md` (md5 ff77526dfa86cc8a9a6834b790fb82af), used only for Remark 9.14.
- Answer, with the scope of the coordinator's verdict: **SOLVED as recorded.** For purely atomic, non-degenerate laws with
  E\|ω₀\| < ∞, each of (T1) and (T2) holds if and only if E e^{tω₀⁺} < ∞ for some t > 0 (Theorem 1.1); the lower tail needs only
  integrability. Question 10.1 of version 1 is answered positively by Theorem C. Not covered, and stated as open in §11: a
  non-integrable lower tail (Question 11.1), polynomial moments without a rate (Question 11.2, unchanged), and laws with a continuous
  part (Question 11.3).

## Version 2: what changed and where
Line numbers refer to version 2 of `main.tex` as audited (md5 3161a08918954b1e80164f5a5629a9fb); in revision 1 every line after
l. 9 moves down by one. The statements of Theorem A and Proposition B, Sections 2, 4 and 8, Tables 1–3 and the bibliography
(except [Nak]) are unchanged.
- Preamble (l. 7–9, 30–38, 51): `placeins`; `pdfcreator={},pdfproducer={}`; macros `\cC`, `\cR`, `\cW`, `\cZ`; the author line.
- Abstract (l. 57–59): the main result is now the equivalence for integrable laws. Two new sentences describe Theorems 9.11 and 9.13
  and their mechanism. The sentence "Whether the lower exponential moment is needed remains open; we isolate the missing lemma." is
  removed, and so is the sentence "Hence polynomial moment assumptions do not suffice if the exponential rate is kept." The
  hypothesis E\|ω₀\| < ∞ was dropped from the "Conversely" sentence (version 1: "Conversely, if E\|ω₀\| < ∞ but E e^{tω₀⁺} = ∞
  …"); revision 1 restores it (audit 2, R1).
- §1.3 (l. 86–129): Theorem 1.1 (the equivalence) replaces Corollary 1.1, without its hypothesis E e^{tω₀⁻} < ∞, and is proved
  from Theorem C and Proposition B (l. 123–125). Theorem C (l. 119–121) is new. The paragraph "The lower tail" (l. 129) replaces the
  version-1 paragraph on the lower exponential moment and outlines Section 9.
- (U1) (l. 135): one sentence added (Section 9 replaces the lower exponential moment by E ω₀⁻ < ∞).
- §1.5, renamed "Credits, related work and novelty" (l. 145–151): a credits paragraph (the remark of DKNPS; what the first version
  contained, and that it identified (M) as the missing step; the new ingredients of Theorem C). The Nakajima sentence is expanded
  into the closest related work: the hypotheses and conclusion of [Nak, Theorem 1], almost sure only, with no bound on the exceptional
  event. The novelty sentence now lists Theorems 1.1, A, C, Proposition B and Theorems 9.11, 9.13.
- §1.6 (l. 153–155): the organization now includes Sections 9–11.
- §3 (l. 339–352): the last sentence of Remark 3.4 points to Theorem 9.11. (M) and (M′) are now defined after Remark 3.4 (in
  version 1 they were in Remark 10.2).
- §§5–6: the standing hypotheses (l. 439, 481) are "purely atomic, non-degenerate, (M)" plus the hypothesis of the case, instead of
  E e^{t₀\|ω₀\|} < ∞; κ is taken from (M) in Lemma 5.1 (l. 442, 451) and Lemmas 6.1, 6.3 (l. 493, 503, 550); Theorems 5.2 and 6.4
  (l. 464–466, 567–569) state these hypotheses. The arguments are unchanged; the references to Corollary 3.3 now point to (M).
- §7 (l. 596–607): the proof of Theorem A goes through (M). Remark 7.2 is new here; it replaces Remark 10.2 of version 1, now with
  (a) (M) ⇒ (T2) for every purely atomic, non-degenerate law, and (b) (T2) + (M′) ⇒ (T1), with the full argument.
- §9 (l. 652–858): new; see the table below.
- §10 (l. 860–981): the numerics (version 1: §9). The introduction names the fourth script; the paragraph "Heavy lower tails" (l. 948)
  and Table 4 (l. 950–977) are new; `\FloatBarrier` keeps Table 4 in §10.
- §11 (l. 983–1001): the open questions (version 1: §10). Question 10.1 (answered) and Remark 10.2 (moved to §7) are removed.
  Question 11.1 (a non-integrable lower tail) and the paragraph after it are new. Question 11.2 is Question 10.3, unchanged.
  Question 11.3 is Question 10.4, with "Our arguments use" replaced by "Our proofs of (T1) and (T2) use", and with a new paragraph
  after it.
- Bibliography (l. 1055–1058): [Nak] now also gives arXiv:1709.03647. No reference was added; eleven items.

## Version 2: numbering map
| Version 1 | Version 2 |
|---|---|
| Corollary 1.1 (iff under E e^{tω₀⁻} < ∞) | Theorem 1.1 (iff for every integrable, purely atomic, non-degenerate law) |
| — | Theorem C (new) |
| Theorem A, Proposition B; §§2–8: Lemmas 2.1–2.8, Proposition 3.1 to Remark 3.4, Definition 4.1 to Remark 4.4, Lemma 5.1 to Remark 5.3, Lemmas 6.1–6.3, Theorem 6.4, Proposition 7.1, Remark 8.1; equations (1)–(4) | same numbers |
| Remark 10.2 (rem:reduction) | Remark 7.2 |
| — | §9: Definition 9.1, Lemmas 9.2–9.3, Definition 9.4, Lemma 9.5, Definition 9.6, Lemmas 9.7–9.9, Remark 9.10, Theorem 9.11, Remark 9.12, Theorem 9.13, Remark 9.14; equations (5), (6) |
| §9 (numerics), Tables 1–3 | §10, Tables 1–3; Table 4 new |
| §10: Question 10.1 | answered by Theorem C; removed |
| Question 10.3, Question 10.4 | Question 11.2, Question 11.3 |
| — | Question 11.1 (new) |

## Version 2: new results and their status
"Verified" refers to the coordinator's verdict on the second pass: Lemma (M), (M′) and constructor B's Corollaries 7.1 and 7.2 are
verified by hostile audit B and blind reconstruction B. The proofs in §9 are the paper's write-up of constructor B §§2–6, with
the same constants, chosen in the same order.

| Item | Statement | Source | Status |
|---|---|---|---|
| Definition 9.1, Lemma 9.2 | Chords of the profile g(h) = 2(π_h)_i − h; distinct right ends; same type and height ⇒ disjoint inner indices; N − (max g − min g) ≥ min(a, b) chords | constructor B Definition 2.0, Lemma 2.1 | hostile B VALID (exhaustive machine check) |
| Lemma 9.3 | At most ⌊(m−1)/2⌋·\|turn_π\| chords of length < m | constructor B Lemma 2.2 | hostile B VALID |
| Definition 9.4, Lemma 9.5 | Zigzag families 𝒵(s,t) and site sets Z(s,t) (3L/2 − 2 sites, off π); disjoint for heights ≡ mod 3 | constructor B Definition 2.3, Lemma 2.4 (transverse steps renamed γ_k) | hostile B VALID (the mod-3 restriction is needed) |
| Definition 9.6, Lemma 9.7 | Final families 𝒵_w for paths of length n | constructor B Definition 2.5, Lemma 2.6 (half-chords) | hostile B VALID |
| Lemma 9.8 | Sparse atypical intervals: P(\|U\| ≥ εM) ≤ e^{−c₊εM/4} | constructor B Lemma 3.2; its Lemma 3.1(i) is the last statement of Lemma 2.3 | hostile B VALID |
| Lemma 9.9, Remark 9.10 | One family loses with probability ≤ η given the weights on π; uses only E ω₀⁻ < ∞ (truncation at −K, Markov) | constructor B Lemma 4.1 (parts (a), (b)) and the remark after it, with F1 | hostile B VALID |
| Theorem 9.11, (5), Remark 9.12 | (M) under (H): non-degenerate, E e^{t₀ω₀⁺} < ∞, E ω₀⁻ < ∞, not necessarily atomic; per-path bound (5) independent of κ | constructor B Theorem 5.1 and its remarks, with F2, F4, F5 | **verified**; NEW as far as we can tell |
| Theorem 9.13, (6) | (M′) under (H) | constructor B Theorem 6.1 | **verified**; NEW as far as we can tell |
| Remark 7.2 | (a) (M) ⇒ (T2) for every purely atomic, non-degenerate law; (b) (T2) + (M′) ⇒ (T1) | version 1 Remark 10.2 (there (a) assumed E e^{t₀ω₀⁺} < ∞); hostile B §7 and F3; blind B H3 | (b), and (a) under (H): verified; (a) without a moment assumption: flagged (item 1 below) |
| Theorem C | Purely atomic, non-degenerate, E e^{t₀ω₀⁺} < ∞, E ω₀⁻ < ∞ ⇒ (T1), (T2) | constructor B Corollary 7.1 | **verified**; NEW as far as we can tell |
| Theorem 1.1 | Integrable, purely atomic, non-degenerate laws: each of (T1), (T2) ⇔ E e^{tω₀⁺} < ∞ for some t > 0 | constructor B Corollary 7.2; necessity is Proposition B (first pass) | **verified**; NEW as far as we can tell |
| Remark 9.14 | Alternative route: chords of one type at heights in 4ℤ, the weak law, antichains of a laminar family; labelled a sketch in its title and last sentence (revision 1) | blind B (Lemmas 2 and 3, excursions of one type at heights in 4ℤ) | sketch only; blind B VALID by this route |
| §10, Table 4 | heavy15, heavy11, bern: minimal number of turns of a maximal path, and log₂ C | new code | numerical evidence only |

## Version 2: credits
- The question is the remark of DKNPS quoted in §1.2.
- First pass (version 1): Theorem A, Proposition B, the equivalence under E e^{tω₀⁻} < ∞ (Corollary 1.1), the reduction (Remark 10.2,
  with E e^{t₀ω₀⁺} < ∞ in part (a)), and the identification of (M) as the missing step. §1.5 says this, with "in a slightly weaker
  form" for the reduction.
- Second pass: constructor B (Theorems 9.11, 9.13, C, 1.1), checked by hostile audit B and by blind reconstruction B, whose route is
  recorded in Remark 9.14.
- Closest related work (hostile B §10, coordinator's second-pass record): Nakajima [Nak, Theorem 1]. In first-passage percolation on
  ℤ^d, d ≥ 2, for useful laws with an atom, the number of optimal paths from 0 to Ne₁ grows exponentially, almost surely. There is no
  rate, and the model and the method (resampling) are different. §1.5 says this.
- Novelty: (M), (M′) and the answer to Question 10.1 are NEW AS FAR AS WE CAN TELL (hostile B §10). The paper says "As far as we can
  tell" (§1.5).

## Version 2: hostile-audit fixes (`audit_hostile_B.md` §11), all applied
- F1, Remark 9.10 (l. 780–782): "the only place where the lower tail enters beyond the integrability E\|ω₀\| < ∞, which is also used in
  Lemma 9.8, through the last statement of Lemma 2.3, and for the finiteness of Eω₀ and Δ", and "The bound 3ε_K/(2τ) does not improve
  with L". The auditor's pointer to its numerics (N4) is replaced by a reason: one very negative weight at a site common to all members
  of a family makes the family lose.
- F2, Theorem 9.11, Step 2 (l. 815): Σ_{j<κn} C(n−1, j) ≤ Σ_{j≤κn} C(n, j) ≤ e^{nH(κ)} for κ ≤ ½.
- F3: Sections 5 and 6 are restated under (M) (standing hypotheses, Lemmas 5.1, 6.1, 6.3, Theorems 5.2, 6.4), so κ enters
  Theorems 5.2 and 6.4 visibly. Remark 7.2(a) names Theorems 5.2 and 6.4 and contains the optional note that no moment assumption is
  needed.
- F4, Remark 9.12(2) (l. 825): the one-turn example holds "for a large".
- F5, Remark 9.12(2), last sentence: "This is a statement about whole paths with few turns, not about single straight runs inside
  arbitrary paths." The constructor's ledger item 15 is not reproduced.

## Version 2: items flagged for the paper audits
1. Remark 7.2(a) without a moment assumption, and "no moment assumption is used" in §5 (l. 439) and §6 (l. 481). Version-1 paper
   audit 1 (R1) restricted the statement to E e^{t₀ω₀⁺} < ∞ because it was not in the verified record then, although its §3.8 found
   the general statement true. Hostile audit B (F3) now states it. Theorem C needs it only under (H). Restricting (a) to
   E e^{t₀ω₀⁺} < ∞ would change no theorem.
2. Remark 7.2(b): the argument (T2) + (M′) ⇒ (T1), with δ = ½ min(β, δ′), is now written in full.
3. §9 as a write-up of constructor B: the notation (φ(z) = 2z_i − ‖z‖, chords, transverse steps γ_k, final families), Lemma 9.9, which
   merges constructor B's Lemma 4.1(a) and (b), and the proofs. Points worth rechecking: Lemma 9.5(c) in the mixed case, Lemma 9.7,
   the union bound in Lemma 9.8, the conditioning in Step 1(iv) of Theorem 9.11, and Step 1 of Theorem 9.13.
4. Remark 9.14: a sketch of blind B's route, not proved in the paper.
5. Remark 9.12(2): the one-turn example (d = 2, β = ½, the path through (a, 0)) and "for a large" (F4). The proof constants are
   astronomically small (hostile B: κ ≈ 2·10⁻⁹ for heavy15); §10 says only "The proof of Theorem 9.11 gives a much smaller κ".
6. The description of the first version: §1.3 (l. 129), §1.5 (l. 147, including "in a slightly weaker form") and §11 (l. 985). Also
   the novelty sentence (l. 151), in particular "no proof that maximal paths have a positive density of turns which avoids an absolute
   lower bound for W_max^{(x)} such as Proposition 3.1 or [DKNPS, Proposition 3]".
7. The Nakajima paragraph (l. 149). "Useful" includes the finite mean (his Definition 1, after van den Berg and Kesten, l. 103–111
   of the arXiv source). "Theorem 1" is the numbering of arXiv:1709.03647v3, whose theorems are numbered consecutively. His
   conclusion is liminf N⁻¹ log #𝕆_N > c almost surely, with no rate. The source was read in /tmp only.
8. The abstract says that the proof "uses the lower tail only through its integrability", and §1.3 (l. 129) says "only through
   Markov's inequality for the deficits". These should be read with Remark 9.10 (F1), since integrability also enters Lemma 9.8 and
   the finiteness of Eω₀ and Δ.
9. §11: Question 11.1 and the sentence that an answer, with an extension of Proposition B (Remark 8.1(2)), would remove E\|ω₀\| < ∞
   from Theorem 1.1. Also the paragraph after Question 11.3: Theorems 9.11 and 9.13 do not use atoms, and a substitute for the surgery
   of Sections 4–6 is missing.
10. §10: the paragraph "Heavy lower tails", Table 4 and `code/lower_tail.py` (new; evidence only).

## Version 2: references
Eleven items, as in version 1; none is new.
- [Nak]: arXiv:1709.03647 added. Title, author, journal, volume, issue, pages and year were checked on Crossref
  (doi:10.1007/s10955-018-2179-6), and they match the journal reference of arXiv:1709.03647v3 ("J. Stat. Phys. 174 (2019), no. 2,
  259--275"). The statement of [Nak, Theorem 1] and the definition of a useful law were read in the arXiv source (in /tmp only).
- [DKNPS]: no new pointer. §1.5 cites [DKNPS, Proposition 3], which is already in the footnote's list (arXiv:1801.05777v1 numbering).

## Version 2: reproducibility (`code/`)
- `code/lower_tail.py` is new (numpy; one process). For d = 2 and x = (n/2, n/2), a dynamic program along anti-diagonals computes
  C = \|Π^{(x)}_max\| and the minimal number MT of turns of a maximal path, vectorized over B environments.
  - `code/lower_tail_validate.txt`: comparison with brute-force enumeration on 900 random boxes with sides 1..6 (seed 11), with
    0 mismatches in C and in MT.
  - `code/lower_tail_output.txt`: Table 4 (laws heavy15, heavy11, bern; n = 50, 100, 200, 400; B = 4000; seed 2027; about 45 s).
    All 60 entries of Table 4 were checked against this file.
  - Laws: heavy15 and heavy11 take the values 1 and 0 with probability 0.45 each, and −k with probability 0.1, where P(k ≥ j) = j^{−α}
    with α = 1.5 and α = 1.1. Then E ω₀⁻ < ∞ and E(ω₀⁻)² = ∞, so Theorem A does not apply and Theorem C does. bern (fair on {0, 1}) is
    for comparison.
  - At n = 400 the mean of MT/n is 0.305, 0.306 and 0.287, and the 1% quantile of MT/n is 0.255, 0.255 and 0.2375. The 1% quantile
    of log₂ C/n increases with n for all three laws (0.147, 0.145 and 0.175 at n = 400).
- `code/RUNS.txt`: the two new commands are appended. The other scripts and outputs are unchanged.

## Version 2: paper audits
- Paper audit 1 (`AUDIT_paper_1_v2.md`, md5 2a01ba28486d4133db0a36f7f04a9557): **PASS**, no required fix, optional suggestions 1–4.
  It finds flagged items 1–3, 5–7, 9 and 10 correct as written; for item 4 it suggests the word "sketch" and the restriction to
  chords of one type in Remark 9.14 (suggestion 1), and for item 8 an aligned sentence in §1.3 (suggestion 2).
- Paper audit 2 (`AUDIT_paper_2_v2.md`, md5 7b205c52ad3d756b4b17c1068159c545): **PASS WITH FIXES**, two required wording fixes,
  R1 (the abstract's "Conversely" sentence must restore E\|ω₀\| < ∞) and R2 (Remark 9.14 must be labelled a sketch), and optional
  suggestions O1–O7. It finds flagged items 1–3 and 5–10 correct as written (item 1: keep Remark 7.2(a) without a moment
  assumption; item 8: acceptable, with the optional O4); item 4 is R2.
- Both audits rebuilt the paper (identical to the committed PDF up to dates and /ID) and reproduced all of `code/` byte for byte;
  neither found a mathematical error.

## Version 2, revision 1
- Applied; old and new texts and line numbers are in `REVISIONS.md`, part "Version 2, revision 1":
  - R1 (abstract, new l. 59) and R2 (Remark 9.14, new l. 857–858), with the auditor's exact texts;
  - audit 1: the second half of suggestion 1 (Remark 9.14, "chords of one type"; its first half is covered by R2), suggestion 2
    (§1.3, new l. 130) and suggestion 4 (new l. 10, which removes the engine banner from the PDF), with the auditor's exact texts;
  - audit 2: O3 (new l. 93) in equivalent wording, because the sentences that follow refer to "the three results below"; O4 (§11,
    new l. 992) with the auditor's text; O7 (this file: the preamble line range and the abstract item in "Version 2: what changed
    and where").
- Not adopted, with reasons in `REVISIONS.md`: audit 1, suggestion 3, and audit 2, O5 (new citations); O1 (Remark 7.2 as a
  proposition); O2 (a new sharpness remark); O6 (an additional sentence in the abstract).
- No theorem statement, proof, constant or rate changed; the numbering and the page count (29) are unchanged.
- Build: four pdflatex passes at `nice -n 10` in a fresh /tmp directory, with only `main.pdf` copied back. Clean log (no warning,
  no undefined reference or citation, no over- or underfull box). `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and
  Producer empty, no custom metadata. The 74 labels keep their numbers and pages.
- Code: all commands of `code/RUNS.txt` were rerun (two cores, `nice -n 10`, `timeout 600`), including both `lower_tail.py`
  commands; the six stored outputs were reproduced byte for byte, and `code/` is unchanged.
- Name scan: the acknowledgment line (new l. 1006) is the only mention of software tools; there is no company name and no e-mail
  address in `main.tex`, the text of `main.pdf`, this file, `REVISIONS.md` or `code/`.

## Version 2: status
- **Version 2: FINAL** (2026-12-08 15:27 PT; both version-2 paper audits passed — audit 1 PASS, audit 2 PASS WITH FIXES — and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 39ba4b9f73f7f3e5a964c354cc27fd31, `main.pdf` md5 8fff42deae9971d8d78b3a49327c06d4, 29 pp., commit 16c542bf). (History: version 2, revision 1 was awaiting confirmation by both paper auditors.)
- Version 2, revision 1: `main.tex` md5 39ba4b9f73f7f3e5a964c354cc27fd31, `main.pdf` md5 8fff42deae9971d8d78b3a49327c06d4, 29 pp.;
  clean build.
- Version 2 as audited (commit 195c487c): `main.tex` md5 3161a08918954b1e80164f5a5629a9fb, `main.pdf` md5
  d6f6046ef005c941335ff42a36d96f8c, 29 pp.
- Version 1 (FINAL) = commit 724d6d11: `main.tex` md5 a5e1db004bfacedaca184ed9fbf4efac, `main.pdf` md5
  c5cb17c011be7647bf805846a5a333cc, 21 pp.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 47a9f6ad0230b05821a6a03a5197a163 (before: 39ba4b9f73f7f3e5a964c354cc27fd31), `main.pdf` 29 pages, md5 3e798777964a8d97c333324ddcfcb609 (before: 8fff42deae9971d8d78b3a49327c06d4); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.

**Later results (2026-12-31, 06:35 PT).** Questions 11.1 and 11.3 and the question in Remark 8.1(2) are answered in `targets/lpp-weights-2`: for every non-degenerate law, (T1) and (T2) hold if and only if the law has at least one atom and E e^{tω₀⁺} < ∞ for some t > 0. Proofs in the appendix of the sheet N211. Question 11.2 stays open. The paper is unchanged (version 2, FINAL).

**Later result (2026-12-31, 06:54 PT).** Question 11.2 is answered, too: yes, for every non-degenerate law with an atom and ∫₀^∞ P(ω₀ > s)^{1/d} ds < ∞, in particular if all moments are finite (`targets/lpp-weights-2`, part C). Proof in the appendix of the sheet N211. The paper is unchanged (version 2, FINAL).

**31 December 2026, 21:33 PT: notes on these later results are now in the paper, too; it stays FINAL.** Until now the paper itself still printed the three questions of Section 11 and the question in Remark 8.1(2) as open. Three dated notes were added: one sentence after Theorem 1.1, one in Remark 8.1(2), and one paragraph at the beginning of Section 11 with the two theorems that answer the questions. No theorem, no proof and no number changed, and the version number and the date on the first page stay. **The new sentences were not read by the paper auditors**, and the later results themselves have had a hostile audit and a blind reconstruction, but no paper audit. Exact old and new text: `REVISIONS.md`, last section. 29 pages. `main.tex` md5 aa50c127b1e17821b38e631a5c3a3714 (before: 47a9f6ad0230b05821a6a03a5197a163), `main.pdf` md5 511445753e2ebde09c2097a3d6396583 (before: 3e798777964a8d97c333324ddcfcb609). Build: four runs of pdflatex; no warning, no undefined reference, no overfull box.
