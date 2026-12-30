Curated by Paata Ivanisvili

# Panel, member B: N058 (square function and singular integrals "without going through (iv)")

**Vote: GREEN (solved, in the sense of the source).** Confidence about 70:30. Finished 11:25 PM PT, 29 December 2026.
Read: the source (arXiv:1612.04754, TeX and PDF, Section 1); both versions of the sheet (md5 S dfe25835…, P 0d3c9de0…). First opinion: 60:40 for green. Only then: the constructor's text (read, not checked again), the verdicts in both hostile audits and in blind reconstruction 1, with the auditors' remarks on this question, and the earlier votes. I had no part in N058. Reports of A and C not opened.

**What the authors ask (one line).** A remark about a method, for every 0 < s < d and every measure without atoms: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)"

**Status sentence that I would print.** "Solved in the sense of the source: for all 0 < s < d there are proofs of (iii)⇒(i), hence of (iii)⇒(ii), and of (ii)⇒(iii)⇒(i), that neither use nor estimate the energies (iv). For [range] they use no compactness, and in (ii) the Riesz transform alone suffices. For the other pairs the proof is by compactness, and the quantity between (iii) and (i), a square function of averages with cancellation, has the strength of the energies (for non-integer s it is comparable to the Wolff energy). A proof without compactness, and the Riesz transform alone, are open there."

## Reasons
1. **The printed condition is met for all pairs.** The only condition in the source is "without going through (iv)". In Theorem 5 the energies are not estimated, and no theorem that starts from (iv) is used. Both implications are obtained; the authors write "or".
2. **"Without compactness" is our condition, not theirs** (rule 2). The word "direct" in our title is also ours. The authors prove (iii)⇒(iv) by blow-ups and weak limits, and for regular measures they call this argument "a new direct proof" (p. 3). So version P uses "direct" in a narrower sense than the source.
3. **The quantity in the middle is not a new weakness.** Theorem 3, which all earlier readers accepted for its range, bounds the same averages with cancellation in its Step 1 (one spherical harmonic at a time). If a quantity comparable to the energies were forbidden, Theorem 3 would fall, too, and so would Theorem 1 for s < 1, where the density of the Wolff energy itself appears. What is left as a difference is compactness; see 2.
4. **For integers s both halves are new.** The known way is the Jones energy and a corona decomposition (Girela-Sarrión). Here the second half, inequality (G), is algebra of triangles, without planes. In the first half planes occur only as limits, and distances to a plane only within one zoom.
5. For d ≤ 58, and for min(s, d−s) ≤ 14 in every dimension, there is more than the authors ask.

## The earlier votes (22 December, three times "partial")

| Reason for "partial" | Removed? |
|---|---|
| "Missing: a direct proof for d ≥ 52, s > 13, d−s > 13" (reader 1); "a proof … that does not use the energies of (iv)" for these pairs (2); "a proof of (iii) ⇒ (ii) or of (ii) ⇒ (i) without (iv)" (3) | **Yes**, word for word for readers 2 and 3. For reader 1 if "direct" has the meaning of the source |
| Part A5 (now Theorem 4) "goes through the Wolff energy, which the source wants to avoid" (1; similar 2, 3) | Still true for Theorem 4. It does not concern Theorem 5 |
| "a strict reader wants every d" (reverse audit 1) | **Yes** |
| A comparison with planes "leads back to β-numbers and may not count as direct" (reverse audit 1) | In part: heights over one limit plane are used, but no sum over scales |

Reader 3 accepted s < 1 "because the condition (iv) itself is not used". The same measure gives green now.

## The strongest objection against my vote
For non-integer s outside the range of Theorems 1–3, inequality (E) is, up to constants, the bound of the Wolff energy: A_ν ≤ density, and the converse holds by an argument at one scale. The statement is contained in Theorem 3.1 of the source, and it is proved by the same method. Our own sheet says of Theorem 4, which proves this bound without compactness, that it does not count. So for these s the condition "not through (iv)" is met in the wording more than in the substance; only the second half (G) is another route. I take this seriously; it is why I am not above 70:30. It does not decide, because of reason 3, and because it does not touch the integers.

**What would change my vote:** an error in (E) for integers s, or in the claim that positivity of (s, d) enters the proof of Theorem 3 only through Step 1 (three readers confirm it); or a word of the authors that every quantity comparable to the energies counts as (iv).
**If the panel says "half", what is missing:** for d ≥ 59, s > 14, d−s > 14 a proof of the control of the averages with cancellation (Step 1 of Theorem 3) without compactness.

## Conditions for the text (version S)
1. The comparison with the energies must stand in the status line, not only on page 11. After "(Theorem~5)." insert:
`The quantity between (iii) and (i) there is a square function of averages with cancellation; for $s\notin\Z$ it is comparable to the Wolff energy, and for $s\in\Z$ it bounds the Jones energy.`
2. In "In which sense the question is answered" the reply to the objection is too easy ("this holds for every condition between (iii) and (i), because all of them are equivalent to (iv)"): here the comparison is elementary. Replace this half sentence by:
`for $s\notin\Z$ the two are comparable by an argument at one scale. But the same averages are bounded in Step~1 of the proof of Theorem~3; so the objection concerns all our proofs for $s>1$, and not only the one by compactness.`
3. Add there: `For regular measures the authors call their own argument by compactness ``a new direct proof'' (p.~3).`

**A check on the way.** The reduction of s ≤ 1 to s+1 in the proof of (G) had one reader so far. I derived it again: ∫k(u,v)dv has radial cancellation of order s (factor cos^{s−1}α, integrable for s > 0); K(u)|u|^{−1}g(v/|u|) is an odd smooth kernel of order s+1 with the marginal K; the cut-off at |v| ≤ R costs O(Λ²Rν(ℝ^d)), of the same order as the error term. Correct.
