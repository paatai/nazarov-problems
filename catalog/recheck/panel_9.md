Curated by Paata Ivanisvili

# Third status panel, reader 9: N002, N012, N019, N094, N148, N150, N182, N215

22 December 2026, first version 15:47 PT, final version 15:47 PT; second vote on N148 added 15:56 PT. Rules: `RULES_PANEL.md` with the changes of the task.
*Read:* the eight sheets (quotation, results, open points) and the sheet of N181; the audit records where they discuss the label; `forward_audit_{1,7,12,13,17,20}.md` (the paragraphs on these problems). *Sources opened, passage of the question:* arXiv:1202.2406, Section 5.2 (N019); arXiv:1507.02017, Sections 1.5.2, 1.6.3, 2 (N094); arXiv:math/0301217, Introduction and Section 6.1 (N148); the archived draft of the paper of 1996, last section (N002); arXiv:2203.14862, Section 5 (N181, N182); arXiv:2107.12738, Introduction (N215). For N012 and N150 I relied on the quotations of the sheets. I did not check proofs. The reports of the other two readers were not opened.
*Own work:* I worked on none of the eight problems, nor on N181.

## Votes

| Problem | Kind of question | Vote | Certainty | Own work |
|---|---|---|---|---|
| N002 | open-ended aside ("sufficient for anything") | **KEEP** (solved), weak; mark it as open-ended | 55 % | none |
| N012 | two "we do not know" about an equation without fixed meaning | **KEEP** (solved), with the reading named | 70 % | none |
| N019 | open-ended ("how one can bump general measures?") | **PARTIAL** | 80 % | none |
| N094 | request with an alternative ("formula, or even a decent estimate") | **KEEP** (solved), only with its qualifier | 60 % | none |
| N148 | two requests | **PARTIAL** (second vote at the end: still PARTIAL with S1–S3 alone, 65 %; weak KEEP after one more short step) | 75 % | none |
| N150 | request for an approach to two named cases | **KEEP** (solved) | 75 % | none |
| N182 | yes/no question | **KEEP**; change the word to `solved` | 95 % | none |
| N215 | belief of the authors, hypotheses left open | **KEEP** (solved), with "small disorder" in the sentence | 75 % | none |

Result: six stay, two leave the count (N019, N148).

## Status sentences and objections

**N002. KEEP.** The source says of the strong condition, which "was invented [...] just to save the construction": "we do not know whether it is sufficient for anything there". It names no target except that construction. Both halves of the literal question are answered: for something, yes; for the purpose for which it was invented, no (the imbedding theorem for p = 2, Haar multipliers for every p).
*Sentence:* "Answered (open-ended remark): in infinite dimensions the strong condition still gives dimension-free reverse Hölder and scalar Carleson estimates, but not the imbedding theorem and the bounds for Haar multipliers for which it was introduced; for p = 2 the exact exponent of the loss is known. Open: which operator weights admit the imbedding theorem."
*Strongest objection:* a remark without a target can hardly be "solved", and both qualitative halves follow from published arguments (Volberg 1997; the weights of Gillespie, Pott, Treil and Volberg); only the exponents are new.

**N012. KEEP.** The source says how the equation could be read ("the supremum is attained at some non-zero α") and then: "We do not know if it is necessary [...] and we do not know if it is sufficient." In this reading both points are decided, in general and for each of the five problems of the source.
*Sentence:* "Answered in the reading that the source proposes (supremum attained at a non-zero control, viscosity sense): solvability is necessary under mild hypotheses; it is sufficient when the admissible moves are exactly those inside the state space, for example on convex domains, but not in general. For four of the five problems of the source it is equivalent to the estimate, for the inverse Hölder inequality it is not. Open: for which non-convex domains it is sufficient."
*Strongest objection:* the source fixes no interpretation; with another one the answer could be different, and sufficiency on convex domains is an old observation of the authors.

**N019. PARTIAL.** The sentence asks how the bump method can be carried over to general, even purely singular measures. The theorem answers a restatement written by us, and this restatement is not demanding: the forward audit notes that a function of the side length of the cube also satisfies it. For singular measures the bump used is a function of the averages, which was known for sparse operators (Rahm and Spencer; Rahm states such bumps for general measures). My own remark: the norm of T_μ from L²(μ) to L²(ν) and the Orlicz bumps do not change under (μ,ν) → (λμ, ν/λ), the constant of this condition does. So it is a sufficient condition, not evidently the replacement for Orlicz norms that the authors ask for.
*Missing:* a bump for singular pairs that is more than a function of averages or side lengths and reduces to the Orlicz bumps for densities, or a reason why there is none.
*Sentence:* "Partial: for arbitrary measures the A_2 condition with a logarithmic factor of the averages suffices for all Calderón–Zygmund operators, and a variant contains the Orlicz bumps; among functions of the larger average the admissible ones are known exactly (this last point has no blind reconstruction). The source does not say what a bump for singular measures should be, and we do not claim that this is the right notion."
*Strongest objection:* the source asks "how", a correct and simple way is given for all measures, and the sheet says openly that no notion is fixed.

**N094. KEEP, but only with its qualifier.** "Finding an asymptotic formula (or even a decent estimate) for the variance [...] in such regimes remains an open problem." The source accepts an estimate. For both of its own examples there is a formula with a central limit theorem; for its whole class it is proved that nothing better than o(L^{2m}) holds (with more smoothness than the definition asks for); for spherical harmonics and spectral windows there are power bounds from both sides (for arithmetic waves only an upper bound, in dimension at least 5). The open order for spherical harmonics has its own entry, N096, which is partial.
*Sentence:* "Solved in the sense of the source, which asks for a formula 'or even a decent estimate': for both ensembles of the source, and for ensembles with bounded spectral density under explicit conditions, the variance is asymptotic to σ²L^m with a central limit theorem. For random spherical harmonics and monochromatic waves only upper and lower bounds with different powers are proved; the exact order is open (N096)."
*Strongest objection:* for spherical harmonics, the ensemble with which the authors began, the bounds n and n^{5/2} are far apart, and a specialist would not call the variance problem solved. If the final list has no room for the qualifier, my vote is PARTIAL.

**N148. PARTIAL.** The source asks for two things: another proof "by means of the constructive function theory", and "its quantitative version in a sharp form". The first is done for all sequences. The second is two-sided only for regular sequences. The source is about Bernstein's class, where the approximation is good along a subsequence only; its Theorem A treats very lacunary sequences. So the irregular case is its main case, and there no matching bounds for small level sets are claimed. This is one of two halves.
*Missing:* for irregular, in particular lacunary, sequences (e_n), upper and lower bounds of the same order for the measure of {|f| ≤ t} when this measure is small.
*Sentence:* "Partial: Beurling's theorem has a constructive proof for all sequences, and a quantitative version for all sequences that contains Theorem A of the source with a rate and is two-sided for regular sequences. Open: sharp bounds for small level sets when the sequence is irregular or lacunary."
*Strongest objection:* "sharp form" is not defined in the source, and the new inequality already contains or matches the two results that the source names as its standard. *What would change my vote to a weak KEEP:* the better rate S1 and the example S2 for very lacunary sequences (`beurling-sharp/audit_hostile_A.md`, Section 6), which together give a two-sided form in the main case of the source for sequences that grow fast enough. Forward reader 17 has checked them and found them valid; they have no blind reconstruction and are not on the sheet.

**N150. KEEP.** "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants." The two classes are named, and one theorem covers both under the sharp condition, together with their products; its proof uses neither of the two old theorems.
*Sentence:* "Solved: one explicit construction gives the first Beurling–Malliavin theorem and the hard half of the second one, and also majorants of both kinds at once, without using the multiplier theorem. (The source asks for an approach; that this is one is a judgement.)"
*Strongest objection:* whether a proof is a common approach is a matter of taste, and as a statement the theorem follows from the two classical ones.

**N182. KEEP; the word should be `solved`.** The printed question is "whether backward uniqueness of small L^∞(0,+∞) solutions can fail for the same class of Lipschitz G with small Lipschitz norm". The answer is yes, for every small Lipschitz constant and arbitrarily small solutions. Nothing that the source states or expects is refuted, so `disproved` misleads.
*Sentence:* "Solved: yes, backward uniqueness can fail, for every positive Lipschitz constant and for arbitrarily small solutions; one of the two solutions can be zero."
*Strongest objection:* N181 is the same phenomenon with the label `disproved`, so two words for it may confuse. *N181:* its source asks "whether [...] solutions agreeing on t ≥ t' > 0 must agree on t > 0". The answer is no, so `disproved` can stay there, if the word is explained as "the printed question has the answer no". The total does not change.

**N215. KEEP.** "We believe that a similar factorization formula can be proved in the fully continuous case. For this, one would need to assume that the correlations [...] are decaying sufficiently fast." The authors leave the class of fields open. The formula is proved for three natural classes, in the full range σ < 1 of their discrete theorem. "Similar" allows the mean in place of the heat kernel, and this change is shown to be necessary.
*Sentence:* "Solved for small disorder: in dimension d ≥ 3 the factorization formula holds in the fully continuous case for |y−x| ≤ (t−s)^σ, every σ < 1, for three classes of random fields with fast decay of correlations, with the mean of the partition function in place of the heat kernel and, in general, a drift. Open: the whole L² region for fields correlated in time, and fields that satisfy only a mixing condition."
*Strongest objection:* the discrete theorem holds in an explicit region of disorder, not only for small β; for fields correlated in time the analogue of this region is not reached, and the hypothesis is a structure of the field, not only decay of its correlations.

## Remark on the count

N002, N012 and N150 are not precise problems. If the final list shows one number, I suggest a footnote for them: "open-ended question, answered in the reading stated on the sheet".

## N148, second vote (15:56 PT)

*New facts:* S1, S2, S3 of `targets/beurling-sharp/blind_statements_S.md` have a second reading and a blind reconstruction (S3 with "height j + O_β(1)"). I read the statements, the reconstruction and the appendix of `forward_audit_17.md`. The question was whether "solved" is fair if S1–S3 are on the sheet.

**Answer: with S1–S3 alone still PARTIAL (65 %).** In my first vote I wrote that S1 and S2 would bring me to a weak KEEP. That was too generous, because I had not looked at the growth condition. *S3 is not about "the sequences of the source".* Theorem A of the source assumes only n_{j+1}/n_j → ∞, for example n_j = j!. S3 assumes n_{j+1}/n_j ≥ C/ρ_j, and 1/ρ_j is itself an iterated exponential of height about j. With the constants of S2 and β = 1 this means n_2/n_1 > 10^13 and n_3/n_2 > exp(10^13). So j!, 2^(j²) and 2^(2^j) satisfy the hypothesis of the source and not that of S3. For them the sheet would state a rate from one side only, and they are the main case of the source.

**What closes the gap (my remark, checked by nobody else).** *Let n_{j+1}/n_j → ∞ and n_{j+1} ≤ n_j^A for some A. Let M_j be the largest measure of {|f| ≤ e^(−βn_j)} over all f with ‖f‖ = 1 and E_n(f) ≤ e^(−βn_j) for n ≥ n_j and all j. Then log log(1/M_j) = (1+o(1)) log n_j.*
Proof. Put Y_j = log(1/M_j), R_j = n_{j+1}/n_j. *Upper bound:* f(x) = cos^(2n_1)(x/2) is a trigonometric polynomial of degree n_1, so it is admissible, and Y_j ≤ βn_j/(2n_1)+C (example after Theorem 4 on the sheet). *Lower bound:* Y_j → ∞ by Theorem 1(1). For large j Theorem 4 gives Y_{j+1} ≥ cβ·min(R_j, e^(Y_j/2))·Y_j. As R_j → ∞ and Y_j → ∞, the factor is at least 2A for large j, while log n_{j+1} ≤ A log n_j. So Y_j/log n_j at least doubles in each step, and e^(Y_j/2) ≥ R_j from some j_2 on. Then log Y_j ≥ log Y_{j_2} + Σ (log R_i − C_β) = (1−o(1)) log n_j, because the number of steps is o(log n_j). ∎
This is the level of precision of the source, whose Corollary (1.4) says that log|log m_f(E*_{n_j}(f))|/j → ∞. A numerical iteration of the recursion for the three sequences above agrees.

**With S1–S3 and this remark on the sheet, after somebody else has checked it: weak KEEP (60 %).** Then the quantitative form is two-sided for regular sequences, for lacunary sequences of polynomial growth n_{j+1} ≤ n_j^A at the precision of the source, and for extremely lacunary ones. In addition the inequality of Theorem 1(1), which holds for all sequences, cannot be improved in general except for the constants, by (2) and (3) there. A request for "a sharp form" that the authors do not define can hardly ask for more.

*Status sentence if PARTIAL:* "Partial: Beurling's theorem has a constructive proof for all sequences, and a quantitative version for all sequences that contains Theorem A of the source with a rate. It is two-sided for regular sequences and, up to a bounded shift in the height of iterated exponentials, for sequences whose quotients n_(j+1)/n_j themselves grow like iterated exponentials. Open: matching bounds for small level sets for the other sequences, in particular for the lacunary sequences of the source with slower growth."

*Status sentence if SOLVED:* "Solved in a stated sense (the source does not define 'sharp form'): Beurling's theorem has a constructive proof for all sequences, and a quantitative version for all sequences that is two-sided for regular sequences, for lacunary sequences with n_(j+1) ≤ n_j^A at the level of log log, and for extremely lacunary sequences at the level of iterated exponentials. Not covered: matching bounds for small level sets for all other sequences, and exact constants."

*In both cases* the words "very lacunary, as in the source" must not be used for S3; the growth condition has to be printed.
*Strongest objection to PARTIAL:* the authors express a wish, not a problem; both parts of it are fulfilled in substance, and no expert would expect sharpness for every single sequence. *Strongest objection to KEEP:* "log log" and "height of iterated exponentials" are coarse scales, and between these ranges no two-sided bound for small level sets is proved.
