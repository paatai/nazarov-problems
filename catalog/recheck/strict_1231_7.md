Curated by Paata Ivanisvili

# Strict re-reading of green disks, reader 7: N149, N058, N162, N134

Started 31 December 2026, 05:13 PT, finished 05:17 PT. Status: FINAL. Repository at 15d3af6b5. Automated reader. I did not open the other `strict_*.md`.
Disclosure: on 30 December I audited and merged the two papers of N162. For N149, N058 and N134 I had no earlier task.

| Problem | Vote | Confidence | Class or part that is not covered | Wording to change |
|---|---|---|---|---|
| N149 | BACK TO HALF | 65:35 | "a condition as explicit as Simon's", for many weights, for example (x-sqrt2)^6 and (2-x)^4(2+x)^2 | header "solved" -> "partial", text below |
| N058 | BACK TO HALF | 60:40 | "direct, non-geometric proof ... that avoids the energy characterization (iv)" (catalogue), for d >= 63 (d >= 65 for integers s), s > 15, d-s > 15 | title and catalogue statement, or the label; text below |
| N162 | STAYS GREEN (answer no) | 85:15 | none in the question; open are new questions of our own (quasicircles, cusps, largest growth) | catalogue statement "prove polynomial growth" -> a question, text below |
| N134 | STAYS GREEN (answer yes) | 95:5 | none | none |

*What decides.* For N162 and N134 the statements on the sheet and in the catalogue are covered and the earlier objections are removed by theorems. For N149 and N058 the printed sentence alone would allow green (about 55:45 and 70:30 in my reading); rules 9 and 10 (N149) and 8 and 9 (N058) turn the vote. In both cases the sheet names the gap openly in its first lines. I noticed no mathematical error.

## N149: BACK TO HALF (65:35)

**Asked.** No question: "We believe that related to this quadratic form condition (47) ... should play an important role in a counterpart of Simon's conjecture" (arXiv v3, p. 17). Target that the source gives: "a counterpart of Simon's conjecture". That conjecture, and the one example of the source, (37), are explicit conditions on the coefficients. The sheet asks: "characterize Lambda_A(J) < infinity by (r2) and l^p conditions on dj ..., or, where this is impossible, find the condition that has to replace them", for all polynomials A >= 0.

**Coverage.** All A >= 0 and all J of the class: Theorem 19, an exact condition, but with a function Psi_A that is known only through an extremal problem and algebraic equations. (r2) with one exponent r: Theorem 20, complete. (r2) with several l^p conditions (the sheet writes "conditions", plural): not decided for many weights; the sheet says "not excluded". Explicit condition for all J: only for the weights of Theorems 2, 13, 17, 20.

**Earlier objections.** All three members of the panel (55:45, 65:35, 70:30) name the same strongest one: the authors already had an exact criterion for every A (Corollary 3.4, "a kind of 'existence theorem'") and still spoke of a counterpart to come; Yuditskii (2015) counts only "explicit relations on the coefficients". No theorem removes it; it was outvoted. The sheet repeats it itself: "This is the strongest objection to the word 'solved'". Rule 9 decides.

**For green.** The source asks for no formula; Theorem 19 describes the function that the authors left undescribed, and (r2) is its linear part for every A. A specialist would call this a strong result, but, reading "Not known is ... a condition as explicit as Simon's" in the first lines, not the end of the question.

**Would make it green:** an explicit condition for all J for (x-sqrt2)^6 and for (2-x)^4(2+x)^2, or a proof that no such condition exists.
**New text (sheet and catalogue):** "partial: for every polynomial A >= 0 an exact condition on the coefficients, with a function that is given by algebraic equations; the complete list of the weights for which '(r2) and dj in l^r' is this condition; explicit conditions for a part of the weights. Open: a condition as explicit as Simon's for the other weights."

## N058: BACK TO HALF (60:40, a close call)

**Asked.** Printed (arXiv:1612.04754, p. 6): "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)" Sheet: the same, for all d >= 2, 0 < s < d and all non-atomic locally finite measures. Title: "Direct proof of the implications ...". Catalogue: "give a direct, non-geometric proof ... that avoids the energy characterization (iv)".

**Coverage.** (1) All measures, all s if d <= 62 (integers: d <= 64), and min(s, d-s) <= 15 in every dimension: Theorems 1 to 3, direct, without compactness and without (iv); the Riesz transform stands between (iii) and (i). (For s < 1 the printed proof passes through the density of the Wolff energy; a remark on the sheet, with two readers, avoids this.) (2) The other pairs: Theorem 5 only. It does not use (iv), so the printed sentence is met in its wording. But it is a proof by compactness, planes occur as limits, and for non-integer s its middle quantity is comparable to the Wolff energy, that is, to (iv), "by an argument at one scale". The sheet itself calls only Theorems 1 to 3 "direct proofs". So title and catalogue statement (rule 8) are not covered for these pairs.

**Earlier objections.** "A strict reader wants every d", "a proof that does not use the energies of (iv)" for the missing pairs: removed by Theorem 5 as worded. "A direct proof for d >= 52, s > 13, d-s > 13" (reader 1): the range is smaller now, but not empty. Main objection of all three members of the panel (70:30 each): (iv) under a new name for non-integer s. No theorem removes it (rule 9). For the pairs of Theorem 3 the route is new, but the sheet says itself that the same averages are bounded in its Step 1. For the other non-integer pairs the bound is contained in Theorem 3.1 of the source and is proved by the method of the source.

**For green.** "Non-geometric" is our word, not theirs. The authors prove (iii) => (iv) by compactness themselves, and for regular measures they call such an argument "a new direct proof" (p. 3); in this sense Theorem 5 is direct, too. If a quantity comparable to (iv) were forbidden inside a proof, Theorem 3 would fall as well, and nobody demands that; so the main objection is weaker than it sounds. The authors would probably say that their question is answered; the missing pairs come from a positivity test, not from the problem. If the disk stays green for this reason, the catalogue statement and the title have to be changed to the words of the source.

**Would make it green:** for the missing pairs a direct proof of Step 1 of Theorem 3, the control of the averages with cancellation; the sheet names exactly this piece.
**New text, if half:** "partial: direct proofs for every s in (0,d) if d <= 62 and in every dimension for min(s, d-s) <= 15; for the other pairs a proof that does not use (iv), but uses compactness and, for non-integer s, a quantity comparable to the Wolff energy."
**New text, if green:** title "Square functions and singular integrals: the implications without the energies (iv)"; catalogue: "give a proof of (iii) => (ii) or of (ii) => (i) in Theorem 1.3 that does not go through (iv)".

## N162: STAYS GREEN, solved, the answer is no (85:15)

**Asked.** Printed (arXiv:2111.04607, p. 5): "it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." No question mark, no conjecture. Target that the source gives: Theorem 1 and its two consequences, for regular sets and for uniformly perfect sets.

**Coverage, class by class (sheet and catalogue).** Regular compact sets, subexponential growth, all tau in (0,1]: yes, Totik 2023, with his name in the first lines. Uniformly perfect sets, polynomial growth: no, Main Theorem (one set, every Leja sequence, every power, infinitely many n). tau-quasi Leja sequences: no as well, because Leja sequences belong to them. The bound with diam K, delta and G(delta), with any exponent, also depending on K: false for this set. Substitute for the Key Lemma: none that gives polynomial bounds for all uniformly perfect sets, not even for pieces of Leja sequences. A quantitative bound for all infinite compact sets replaces Theorem 1. No class in the question, the title or the catalogue is left.

**Earlier objections.** "The polynomial part is open" (openness record) and "For every uniformly perfect K there is C with ..." (reverse audit 3): removed, the statement is false. Strongest objection of all three members (80:20 each): the counterexample is totally disconnected, for connected sets nothing is known. Removed since then by a theorem: a continuum K for which every Leja sequence with |x_0| = max |z| has Lambda_n >= n^A for infinitely many n. What is left (quasicircles, Lipschitz graphs, cusps, the largest growth) is named by nobody but us, and the first lines say that it is open.

**Against green.** The source asks "how", not "whether"; the failure is proved for infinitely many n, not for all n; one inequality for the continuum is computer-assisted (the label does not need it). My own part in N162 may make me milder: I audited and merged the paper with the Main Theorem, but I did not construct the example.

**Wording.** The catalogue still says "prove subexponential growth ... For uniformly perfect K, prove polynomial growth". New text: "Do the bounds of Andrievskii and Nazarov hold for compact K in C, for Leja and tau-Leja sequences: subexponential growth for every regular K, polynomial growth for every uniformly perfect K? Is there a complex substitute for the Key Lemma? (Our formulation; the source only says that this is unclear.)"

## N134: STAYS GREEN, solved: yes (95:5)

**Asked.** Printed (Nazarov 1993, after Theorem 2.4): "The constant 97 in the exponent can be replaced by 1+eps, but this is of no value because even the logarithmic factor might have been superfluous." Sheet and catalogue: is there an absolute C such that liminf e^{Cab}(int_a^infinity Phi^2 + int_b^infinity Psi^2) = 0 implies f = 0, for f in L^2(R), Phi majorizing |f| in distribution on R and Psi majorizing |f^| on the negative half-line? A precise yes/no question; title, sheet and catalogue ask the same.

**Coverage.** Theorem C: yes, for all f, Phi and Psi of Theorem 2.4, with the same double lower limit. The "more modest" version on the sheet is contained in it. The size of C (about 10^25) does not matter: the author himself calls the improvement of the constant "of no value".

**Earlier objections.** No panel has voted on N134 (there is no file panel_N134_*). The recorded reason for "partial" (reverse audit 2) is one missing lemma of Turan type: absolute C, theta > 0, nu < 1 with |h^(N)| <= C^n rho^theta for sets F with |F| >= nu and at most n low coefficients in any positions. Removed by Theorem A, consequence (i): exactly this statement.

**Against green.** The quotation on the sheet begins with a wider question ("What happens if the condition ... is one-sided", both conditions on half-lines). That is problem N130, not this one, and the sheet says so. Best constant, all sets with |F| >= 1/2 and the sharp conjecture are questions of our own and are named as open.

