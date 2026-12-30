Curated by Paata Ivanisvili

# Panel, member C: N093 (Nazarov, Sodin 2016, Section 1.1.3)

29 December 2026, 21:38 PST. I did not open the reports of A and B. First opinion at 21:36, before the audit and before any comparison with other cases.

**Vote: STAYS HALF.** About 70 to 30.

**Status sentence.** "Partial. Under the hypotheses of the source, (ρ1)–(ρ4), the nodal domain G₀ can have infinite volume with positive probability, and no tail estimate holds for all such fields. For m ≥ 3 the first fact was known, even for the Bargmann–Fock field (Duminil-Copin, Rivera, Rodriguez, Vanneuville). For m = 2 it is new, for fields whose spectral measure charges lines. For planar fields with k(x) → 0 the volume is almost surely finite in several classes (Alexander; here). In general this is open, in particular for the random plane wave and for the limit of the trigonometric ensemble, two fields that the source itself names."

## What the source asks

A remark at the end of Section 1.1.3, no question and no conjecture: "Our theorem shows that P{vol(G₀) < +∞} > 0, but we still do not even know how to prove that this probability is 1, not mentioning any efficient tail estimate for its distribution."

| Words | What they are | State |
|---|---|---|
| "Our theorem" | the class: every F with (ρ1)–(ρ4), every m | – |
| "do not even know how to prove that this probability is 1" | a missing proof; the authors expect the value 1 | as a statement on all F: false (m ≥ 3 literature, m = 2 here). For a single F: yes, no or open |
| "any efficient tail estimate" | a wish | none for all F (here); for a single planar F known only in some classes |

## Reasons

1. **The literal refutation is mostly not new.** "Probability 1 for every F and every m" has been false since 2021, for a natural field, m ≥ 3. The project knew this on 22 December and kept "partial" (reason quoted below). New is m = 2.
2. **For m = 2 the failure is not one in substance (rule 3).** The new field is F(s,y) = ξ₀(s) + small terms, almost a function of one variable: near a line s = const with ξ₀(s) ≠ 0 it has no zeros. The authors use (ρ2) only for ergodicity, and the example shows that (ρ2) is too weak for probability 1. One natural hypothesis more, k(x) → 0, excludes it, and then the question is where it was. In N127 ("disproved as printed") no such repair was possible.
3. **For fields that the source itself names, its sentence is still true, word for word.** For m = 2 these are three. (i) The limit of Kostlan's ensemble (Section 2.2), k = exp(−|x|²/2): settled, by others. (ii) The limit of the trigonometric ensemble (Section 2.1), k = ∏ sin(2πx_j)/(2πx_j): k → 0 and changes sign; I found no answer, neither in the literature on the sheet nor in item (1) of its Section 3.3. (Its hypothesis fails: a nonnegative k₀ with bounded spectral density is integrable, so this density is continuous and not comparable with the indicator of a square.) (iii) The random plane wave (Sections 1.6.2, 1.6.3): open.
4. **Part (b).** Theorems C(b) and D exclude estimates for whole classes. This is a real addition, but it gives no estimate for any given field.

## Earlier votes and comparable cases

No panel has voted on N093. The earlier reason for "partial" is in `reverse_audit_1.md`: "Read literally, (a) is false: for m ≥ 3 many fields have an unbounded nodal domain (literature). What everybody wants is m = 2"; missing was "(a) for the random plane wave in the plane". The new theorems do **not** remove this reason.

- *N105 (green):* the printed sentence was a yes/no question ("not known whether"), and the answer covers every case that it names. Here a proof is missing, and a counterexample elsewhere in the class does not say whether the proof exists for the fields in (ii), (iii).
- *N131 (partial, 3 of 3):* the printed value is false, by others; the natural question behind it is open. This is the closest case.
- *N138 (green, "disproved"):* a precise question about one value, with the answer no. *N149 (green):* the role of (47) is now known for every weight. Neither has a named case left open.

## Strongest objection against my vote

The authors name no smaller class. In the two paragraphs before, they discuss (ρ1)–(ρ4) one by one and see no need for more. For exactly this class the answer is complete: no, for every m ≥ 2, with a probability as small as we like, and no general tail estimate. "Natural planar fields" is a reading of ours, like "without needles" in N105, where I let the literal reading decide.

*My answer.* The smaller fields are not our invention: the source names them, as examples of its theorem (Section 2) and as its motivation (1.6). A green disk would tell the reader that the question for the random plane wave is settled. It is the best known open case.

## What would change my vote

- *To "disproved":* one planar field with (ρ1)–(ρ4), k(x) → 0 and P{vol(G₀) = ∞} > 0. Then the failure is one in substance for every m ≥ 2.
- *To "solved":* a proof that P{vol(G₀) < ∞} = 1 for all planar fields with (ρ1)–(ρ4) and k(x) → 0; with the known answer for m ≥ 3 this would be enough.

## Noticed

- The sheet does not mention the two examples of Section 2. They belong next to "The hypotheses" in Section 1, with the state of each: Kostlan settled for all m, trigonometric ensemble open for m = 2.
- The restatement "(a) Is P{vol(G₀) < ∞} = 1?", asked for the whole class at once, asks for less than the source (rule 2): one artificial field answers it.
- If the panel votes "disproved as printed", the first line must give the credit for m ≥ 3 before it says "for every m ≥ 2".
- *Second reading of the remark on Alexander's Theorem 2.2.* I checked the example by hand: positive covariance; decay along both axes after the rotation; (F₀, ∇F₀) non-degenerate; lines of both signs, hence an unbounded component of {F₀ = 0}. All correct. I could not open the paper of 1996, so the quotation of its hypotheses is not checked by me.
- I found no error; I did not check the other proofs again, except Theorem C(a), which is short and correct.
