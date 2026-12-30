Curated by Paata Ivanisvili

# N058, status panel, member A (29 December 2026, 23:27 PT)

## Vote: GREEN, solved in the sense of the source. About 70 to 30

**Status sentence that I would print** (version S, shorter, with the main objection inside):

> verified (passed hostile audit and blind reconstruction) — solved in the sense of the source: for all pairs (s,d), 0 < s < d, there are proofs of (iii)⇒(i), hence of (iii)⇒(ii), and of (ii)⇒(iii)⇒(i), that do not use the energies (iv). For every s if d ≤ 58 (integers: d ≤ 59), and in every dimension for s ≤ 14 or d−s ≤ 14, there are such proofs without compactness, and the s-Riesz transform alone suffices for (ii)⇒(i) (for s < 1 the density of the Wolff energy appears in them as an intermediate quantity). For most other pairs the known proofs use compactness: the constants are not explicit, the intermediate bound is about as strong as (iv), and (ii)⇒(i) needs all kernels in (ii).

## What the source asks

Jaye, Nazarov, Tolsa, arXiv:1612.04754, end of Section 1.4, p. 6: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)" This is a remark about a method; the implications are known. It covers every non-atomic locally finite measure and every s in (0,d). It excludes one route, the energy conditions (iv), and nothing else. The words "direct proof" are the title of our sheet, not of the source. The restatement on the sheet asks for no less than the source.

## Reasons

1. **The sentence is answered in all its cases.** Theorem 5 gives both implications for all measures and all pairs (s,d). I looked for (iv) in the complete proof (`constructor_A.md`): it is neither used nor estimated, and no theorem that starts from (iv) is quoted. For s < 1 this is true only with fix F2 of audit 2, which is on the sheet (condition 2 below). Both hostile auditors come to the same result.
2. **For d ≤ 58, and near both ends in every dimension, more is true.** The proofs (Theorems 1 to 3) use no compactness and no planes, and one kernel is enough in (ii). For s ≥ 1 I see no reading of the sentence that they do not answer.
3. **Compactness is not excluded by the source.** The authors prove (iii)⇒(iv) by compactness themselves. To demand a proof without it would be our condition (rule 2). The panel on N105 decided a similar point in the same way.
4. **The second half of Theorem 5 is a new route for all pairs:** from averages with cancellation to all odd kernels by algebra of triangles. For integers s it replaces the deep step (iv)⇒(i) of Girela-Sarrión.

## Earlier votes (22 December: three times "partial")

All three name the same gap. Panel 1: "a direct proof for d ≥ 52, s > 13, d−s > 13". Panel 2: "a proof of (iii)⇒(ii), or of (ii)⇒(i), that does not use the energies of (iv)" for these pairs. Panel 3: "a proof of (iii)⇒(ii) or of (ii)⇒(i) without (iv)" for them. As panels 2 and 3 word it, Theorem 5 removes the gap completely. For panel 1 this depends on the word "direct", which is ours. Theorem 4 does not count, as they said: it goes through the Wolff energy.

## The strongest objection against my vote

For non-integer s the intermediate quantity of Theorem 5, the square function of the averages A_ν, is comparable to the Wolff energy, by an argument at one scale. So for these s the first half is (iii)⇒(iv) in other words, proved by compactness as in the source. For d ≥ 59, 14 < s < d−14, s not an integer, the answer is therefore formal rather than a new route. I give this weight (hence 70 and not 90), but not a veto: the authors name a condition, and it is not used. For integers s the objection is weaker, because sums of β-numbers over the scales and corona decompositions are really avoided.

**If the panel votes "half",** the missing theorem is: for the open pairs with d ≥ 59, s > 14, d−s > 14, a proof of (iii)⇒(ii) or (ii)⇒(i) whose intermediate quantity is not comparable to the energies at each scale. The only known method of this kind is that of Theorem 3, with ∫|T_{K,δ}ν|²dν, K the Riesz kernel. It would prove more than the source asks, namely that the Riesz transform alone implies (i); for non-integer s this is the open problem N041.

## Conditions for the sheet if it turns green

1. The first page must say that the intermediate bound is about as strong as (iv). Version S says this only on pages 11 and 12.
2. Page 11, part (G) for s ≤ 1, "has so far been read by its author only". For s < 1 a strict reader needs it, because the proof of Theorem 1 passes through the density of the Wolff energy. I read the complete version (fix F2 in `n058_audit_hostile_2.md`) line by line: growth, cancellation of the integrated kernel, the cut-off (12R), the truncation error. It is correct. The sentence can become: "(For s ≤ 1 this argument was read by one further reader.)"
3. Keep item (b) of "What remains open": for the other pairs it is not known whether the Riesz transform alone suffices.

## How I worked

Order: source (Sections 1.1 to 1.6); first opinion written down; both versions of the sheet; second opinion, green 65 to 35; proof of Theorem 5 (statements, Sections 2, 3, 7), the verdicts and opinions of both audits, head of the blind reconstruction; then the earlier votes. I took no part in the proofs or checks of N058. Not opened: the reports of B and C on N058. While searching for earlier votes I saw one paragraph each of the published N105 reports of B and C, which mention N058 as a comparison. Not checked: the T1 theorem, the positivity of the pairs (N041), the literature (I rely on the search of 29 December).
