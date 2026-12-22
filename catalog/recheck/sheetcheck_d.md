Curated by Paata Ivanisvili

# Final check of the sheets counted as disproved (list d, 19 problems)

22 December 2026, 07:14–08:59 PT. Rules: `RULES_SHEETCHECK.md`. Every sheet was read completely, and the quotation was compared with the source text (the Russian text of N128 only with the copy in the catalogue). In the final PDFs no text leaves the text block (automatic test of all 154 pages), and no reference is undefined; the changed pages were looked at. For each problem I compared the refuted statement with the printed sentence.

**Result.** No mathematical error found. In 15 of the 18 disproved problems the refuted statement is the printed question or conjecture itself. In three the verdict depends on how the printed sentence is read: N178, N188, N092. The sheets of N188 and N092 said so already; the sheet of N178 did not.

## N178: the point that needed a decision

**Decided on 22 December 2026 (09:09 PT):** `result` becomes `solved`. The paper is corrected (version 8, revision 2, 09:16 PT; four places). The text below is the state before the decision.

The source (p. 5) believes that "possibly up to a logarithmic in γ correction, the result of Theorem 1.1 is sharp", that is τ_C ≲ L²/γ + log γ. The word "sharp" has two natural readings.

- **(A) The bound is best possible as a function of L and γ alone. True**, by Corollary Q(d) of our own paper: with θ = χ = γ^{1/2}, ε = 1, M₀ = Bγ all hypotheses hold for every large γ and every L with L² ≥ γ, and L²/(128γ) < τ_C ≤ 6L²/γ.
- **(B) The bound gives the order of τ_C for all admissible data, up to a factor that depends on γ. False**, by Corollary S (γ fixed, τ_C γ/L² → 0).

`result: disproved` is right only for (B). The sheet now states both readings. Two decisions remain:

1. `result` in `problems.yaml`: I recommend `solved` (true in reading A, false in reading B). If `disproved` stays, the text must name reading (B).
2. `paper/chemotaxis-bound/main.tex` (final, version 8) says in the abstract and after Corollary S that the bound "is not sharp up to any factor that depends only on γ, contrary to their belief". One sentence is missing in both places, for example: "As a bound in terms of L and γ alone it is best possible (Corollary Q(d)); it does not give the order of τ_C for all admissible data." I did not touch the paper.

## One line per problem

"First line" = the comment `% Curated by Paata Ivanisvili` at the top of the file. "Sentence" = the disclosure sentence, which was missing.

| Problem | Is the refuted statement the printed one? | Result |
|---|---|---|
| N005 | yes: "the 5 conditions … are independent" ("most probably so") | **changed**: head line (what is dependent, what is independent, what is open); two outdated items in "Previous results" ("The remaining non-implications are open"; "unverified heuristic", whose dyadic version is now proved); first line, sentence |
| N018 | yes, in the literal form (one bump on one weight) | **changed**: head line now says that the separated bump conjecture is a different question and true (N020); first line, sentence |
| N059 | yes, for every admissible φ in every dimension d ≥ 2; true for d = 1 | **changed**: wrong locator (§5 → §4 of the arXiv version, three places); open part added to the head line; first line, sentence |
| N065 | yes: "Prove that 𝔼N_z = 8/3" | **changed**: head line (part (B) is computer-assisted; the exact value is open); two outdated items in "Previous results"; first line |
| N092 | reading (ii), individual eigenfunctions; reading (i), random combinations, is not refuted and the head line says so | **changed**: “an open cone of small potentials” replaced in three places by “all smooth potentials in an open cone, which contains arbitrarily small ones” (a cone contains large potentials, too); credit added for generic invariant metrics in dimension three and higher (Jung and Zelditch 2020; Cianci, Judge, Lin and Sutton 2024; both texts opened); first line |
| N095 | (solved, not disproved) the ensembles "considered" in the source are exactly the two that the head line names | **changed** (after the recorder's change of 07:57 PT): the end of the head line named only the three older papers as final; now also the paper on item (30)(a)–(c); first line. No other point in 41 pages |
| N099 | yes: bounded doubling index "for Lipschitz domains", false also for small constants and in C¹ domains | **changed**: the long head line is divided into the answer with its open part, four numbered complements, and the credits; first line |
| N109 | the printed question is "Do there exist two … bodies?"; the answer is **yes**, uniqueness is refuted | **changed**: outdated remark that the text on the complements "was checked only by its writer" (a third reader has checked it, `AUDIT_paper_3_complements.md`); first line |
| N115 | yes: Problem 4 word for word. The bodies of the counterexample are far from the ball | **changed**: head line (near the ball, a case that the source mentions separately, uniqueness holds in the sense of N114; what stays open); first line. Extra check, see below |
| N116 | as N109: the answer to the printed question is **yes** | **changed**: misleading credit (Theorem 6.2 of Fish, Ryabogin, Sun and Yaskin answers Barker and Larman's second question, on infinitely many distances, not their main question); head line: a description of all pairs is open, dimensions n ≥ 3 are not treated; first line |
| N128 | yes: the second half of the question ("could one take φ(x) = log(1+x)?"); the first half was answered by Nazarov | **changed**: the paper was not named on the sheet (`paper/log-integrability-spectra`, version 1.2, 19 pp.); head line: the powers log^s, ½ ≤ s < 1, are open; first line |
| N178 | only in reading (B), see above | **changed**: new head line; a paragraph with the answer in front of the eight passes, which began with "Partial result"; "the paper" meant our own paper in several places; first line, sentence. Yaml |
| N179 | yes: "there should not be a γ factor". The other printed belief, that log γ in the delay t₁ is "likely not optimal", is open and the head line says so | **changed**: head line; outdated item ("a rough numerical run did not confirm the exponent"; both orders are proved now); first line, sentence |
| N181 | yes: backward uniqueness under (1.2) | **changed**: head line: open for solutions of the bilinear model, and so of Boltzmann's equation, that are not small; first line |
| N182 | the printed question is whether uniqueness "can fail"; the answer is **yes** | **changed**: head line (also for smooth maps, N181; the cases in which it cannot fail); first line, sentence |
| N188 | under the two weaker non-resonance conditions (N1), (N2); open without any exact relation (N3). The source fixes no condition; the head line says all this | OK; first line only |
| N217 | yes: Question 6.1 word for word | **changed**: the head line said only "answer: no"; now the strength of the example and the open worst-profile version; the literature line names the later preprint of Z. He, which the sheet quotes and which gives the same answer; first line |
| N229 | yes: problem 11 word for word | **changed**: two outdated sentences ("No such g is known", "the question is open"); missing credit (K. Urbanik 2000, for finite unions of intervals; it is in the paper); open part in the head line; first line, sentence |
| N237 | yes: problem 9 word for word | **changed**: head line: sparse sequences such as λ_k = 2^{−2^k} are open; first line |

## Extra check of N115

I derived the formula for the derivative of the perimeter map again (the kernel is D²Γ[η,η]/(Γ² + (dΓη)²)^{3/2}, no derivative of g occurs). With an own program (associated Legendre functions up to degree 182, Gauss quadrature) I computed the determinant of the mode 4 for the family of bodies of revolution in the example on the sheet. It changes its sign at a₀ = 0.15542057 (record: 0.15542059); the smallest singular values of the modes 0, 2, 6, 8 there are 0.99, 0.20, 0.11, 0.11. This is evidence for the change of sign on which the counterexample rests, not a proof. Program: `/tmp/scd/n115chk/`.

## Files for the coordinator

- `/tmp/coord/sheetcheck/N178.yaml`: new `our_status` (both readings; the old text began with a formula and contained "History: partial").
- `/tmp/coord/sheetcheck/N018.yaml`: new `our_status` (the separated bump conjecture is true, see N020).
- `/tmp/coord/sheetcheck/N178_paper.diff`: draft of the correction in the paper, three places; compiled on a copy (72 pages, no overfull line, no undefined reference). Applied at 09:16 PT, with two additions for precision and a fourth place (Section 1.11, (F3)); see `paper/chemotaxis-bound/REVISIONS.md`.

## Remarks, not changed by me

1. **N109, N116, N182** have `result: disproved`, but the printed question asks whether an example exists, and the answer is yes. What is disproved is the uniqueness. The head lines and the texts in the index say so.
2. **N127** is also counted as disproved, but it was not in my list. I read its head line, statement and theorem: "disproved as printed" is right. One of the two printed implications is false for every p > 4; the other one is open, and the head line says so.
3. **`CATALOG.md`**: these entries have no note that the question is answered: P011-Q2 (N005), P077-Q2 (N018), P110-Q4 (N059), P037-Q3 and P067-Q11 (N065), P067-Q19 (N092), P100-Q3 (N095; "seems open — check"), P137-Q4 (N115), P004-Q4 (N128), P126-Q1 (N178), P126-Q2 (N179), P142-Q1 (N217), W001-Q11 (N229), W001-Q9 (N237). Lines 342 and 438 still say that φ = log(1+x) "remains open" (N128).
4. **`catalog/papers/P110.md`** has the same wrong section number as the sheet N059 had (§5 instead of §4 of the arXiv version).

## Changed sheets

N005, N018, N059, N065, N092, N095, N099, N109, N115, N116, N128, N178, N179, N181, N182, N188, N217, N229, N237 (`problem.tex` and `problem.pdf`; built without overfull lines and undefined references). Old versions: `/tmp/scd/bak/`. No change in `problems.yaml`, `CATALOG.md` or a paper. No git command that writes was run.
