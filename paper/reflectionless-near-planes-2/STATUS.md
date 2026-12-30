Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-near-planes-2

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Reflectionless measures near planes II: a Liouville theorem". **Version 1.0, final**, 30 December 2026, 12:12 PT. Problems N041, N045 (both stay PARTIAL; no new pair (s,d) is settled). Target `targets/riesz-near-planes`, Part 3. Continuation of `paper/reflectionless-near-planes` (cited as [I]).

| | |
|---|---|
| Pages | 16, 20 references, `amsart` |
| `main.tex` | md5 `be2eadb843e47560d1517fa1fea4323b` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Audits | `AUDIT_paper_1.md` (md5 `a36de66c5e35e27cfa9c023a88bb058d`; 6 minor, 3 cosmetic), `AUDIT_paper_2.md` (md5 `4900237f182ce73cb2a06a558938459c`; 6 minor, 2 cosmetic), programs of audit 1 in `code_audit1/`. Both: no fatal and no major point |
| Source of the proof | `targets/riesz-near-planes/blind_reconstruction_K.md`. It had no hostile audit before; both paper auditors derived every step again. The constructor's proof (`constructor_K_v2.md`, with hostile audit) is a different one |

**What is new.** Theorem 1.1: if a reflectionless measure with ν(B(x,r)) ≤ Λr^s, s not an integer, is close to a ⌈s⌉-plane at one place and scale, it is close to ⌈s⌉-planes at all points of its support nearby and at all smaller scales. Corollary 1.2: decay of the density at all these points. Theorem 1.3: a theorem of Liouville type for limits of such measures on ℝ^k, k = ⌈s⌉. Theorem 1.4: these limits have densities in L³_loc. Corollary 1.5: no random reflectionless measure as in [I, Section 9], recurrent or not, looks like a plane from far away. Tool: a frequency function that is averaged over its centres.

**What stays open** (Section 1.3): the question of Jaye and Nazarov for all pairs (s,d) for which it was open; the points near which ν is not close to a plane at any scale; a continuous density near ⌈s⌉-planes (not claimed); integers s.

## The fixes (exact texts in `REVISIONS.md`)
| Audit, issue | Kind | Place |
|---|---|---|
| 1, issue 2; 2, issue 1 | minor | Lemma 5.1: the exponent β = 1 (a step that was not proved in the draft) |
| 1, issue 1; 2, issue 2 | minor | Section 2, proof of Theorem 1.1: the metric is invariant under rotations |
| 1, issue 3 | minor | Section 1.2: no uniform bounds near integers are proved (the draft said "not bounded") |
| 1, issues 4, 5; 2, issue 3 | minor | Sections 1.2, 1.3: credits; for which pairs (s,d) some cases can occur |
| 2, issue 8 | minor | Section 1.2: Lebesgue measure and the half-space density are planar in the wider sense |
| 1, issue 6; 2, issues 4, 5 | minor | sheets N045, N041; this file |
| 1, issues 7, 8, 9; 2, issues 6, 7 | cosmetic | Corollary 1.5 (wording), Lemma 4.1, Section 1.4 |
| 1, O1, O2, O3; 2, O1 to O6 | optional | Corollary 1.5 (stronger), Theorem 1.4 (weight 3s+3 in place of 3s+4), (t3) in Section 8, more credits, sheet N041, a dated note in the first paper |

**New statement, not in the draft.** Corollary 1.5 is stronger: there is no hypothesis on the integral of the squared density, and there is a bound for the probability. The complete proof is in audit 2 (O1); it uses only E θ(0,r)² = 1 from [I, (9.1)]. The merger checked it. Audit 1 has read only the weaker form.

**Changed against the proposals.** The invariance of the metric is quoted from the final version of [I] (Section 3.2 there), so ω₁ need not be made smaller. The range of the pairs is quoted from [I, Section 1.2] in place of the sources used there; so the note on the numbers of [JN18] is not needed.

**Not applied:** audit 2, O2, second part (a scale-invariant form of Theorem 1.4; it follows by scaling).

## What was read by whom
The quantitative form of Theorem 1.4 and the proof of Corollary 1.5 had been read by the integrator only; both auditors found them correct. Audit 1 also tried to refute Theorem 1.3 with lattices of droplets, without success, and tested the averaged frequency numerically. No number of a theorem, lemma or equation has changed.
*Not opened by either auditor:* [Alm79], [CS07], [CSS08], [ROS14], [Wei99], [NV17]; of [CKSTT04] and [CDM16] only the bibliographic data were checked, of [Rod16] also the abstract. The merger compared the sentences on [FS18], [G1] and [G2] with the texts.

## Earlier version
Draft, 30 December 2026, 11:12 PT, 15 pages, 12 references, `main.tex` md5 `61d810e54cd24e778b27b1b9a13aa77c`; this is the text that both auditors read.
