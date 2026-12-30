Curated by Paata Ivanisvili

# Panel, member A: N054, fourth round (Theorem 2, all finite complex measures)

30 December 2026, 14:36 to 14:43 PT. Repository at 9d5132c28. **First opinion, 14:38 PT: half, 65 to 35**, from Jaye-Nazarov (JN), pp. 2-5, Melnikov-Poltoratski-Volberg (MPV), Introduction and Section 5, and the neutral sheet; then R5, AUDIT.md, the definitions, the auditors on the scope; then all earlier votes. Reports of B and C of this round not opened; no earlier vote of mine on N054; proofs not checked.

## Vote: STAYS HALF. About 75 to 25

**Status sentence.** "Partial. Without atoms all finite solutions, positive or complex, are described: they are given exactly by a planar flat surface with a half-turn that has at most one end, a sign of finite variation on it, and a conformal embedding that sends the end to ∞ (a parametrization, not a test; positive ones, more explicitly, by folded combs). With atoms the equation itself remains at every atom; for measures that consist only of atoms the description adds nothing to it. Open: which surfaces, or combs, with atoms have a balanced embedding."

## The five questions

1. *Characterization or reformulation?* **Without atoms: a characterization.** No condition mentions ν; every solution, after a rotation, is an item; every connected surface with at most one end and a sign of finite variation gives solutions, Theorem 2(b), (c), (e). It is of the kind of MPV, p. 306: there one chooses a domain, here a surface and a sign. It is weaker in one point: the domain determines the measure, while the embedding, which "contains the measure", can have a freedom that is not described. **With atoms: a reduction.** (d) keeps C(ν)(x_j) = 0, and "for purely atomic measures (d) is only the equation itself".
2. *When is ν = 0 forced?* Answered on the sheet, not by Theorem 2, and completely as a condition on the set E that carries ν: without atoms exactly if E is purely unrectifiable, (4); in general, up to one point mass, exactly if E has at most two points, (I)(d). For positive ν alone no Borel condition decides, (E)(a). No gap.
3. *Atoms: gap or limit?* **A gap in the sense of rule 8.** JN do not exclude atoms, the sheet says so in the statement ("atoms are not excluded ... Both classes are considered here"), and the catalogue lists as open "a characterization of the measures with atoms" (22 December) and "purely atomic measures beyond the equation" (today, 06:16 PT). The other items of R5, Step 5, are limits that can be stated: all embeddings of a surface (for positive ν, (M)(d) explains why no list with uniqueness exists), the excluded directions, tests for given sets. One is a small gap also without atoms: which surfaces with several components have embeddings with disjoint images.
4., 5. See the table and the vote.

## Earlier reasons, one by one (rules 4 and 9)

| Reason | Removed by a theorem? |
|---|---|
| 22 Dec., readers 1-3; v2, all: only limits, "an approximation result"; infinitely many arcs | **Yes**: Theorem 1(a), (b) for ν ≥ 0; Theorem 2(b), (c) for complex ν without atoms |
| B2, C2: a test for a given ν, not a list of what one can choose | **Yes** without atoms, by the same theorems; only the embedding cannot be chosen |
| 22 Dec.: which sets carry positive solutions, "or a proof that there is none" (reader 3) | In general yes, (E)(a): no Borel criterion. Some cases of given arcs are open; no source asks for them |
| v3, all three: green only for ν ≥ 0; otherwise missing "a list for the complex solutions without atoms" (B; similar A, C) | **Yes**: Theorem 2(c), (e) |
| Review: "the proof covers only finite positive measures ... unless the complex case is proved and audited" | **Yes** without atoms. With atoms only up to the equation at every atom |
| Atoms: reader 2 ("for purely atomic measures it characterizes nothing"), readers 5, 6 (a condition "that is not the equation itself"); repeated as not removed in B2, C2, all of v2 and v3 | **No.** Later readers wrote that atoms alone do not decide. So the objection was outvoted, not removed |

Theorem 2(d) shows why the last line resists: the surface and the sign do not decide the balance. This explains the gap and does not close it. The auditor S4 of the theorem: "With atoms it is a reduction and not a solution".

## Strongest objection against my vote

Atoms are a side issue. MPV put them aside on their first page ("can also be constructed with little effort. After that one arrives at the following corrected version of the question"), JN report on their work, and for finitely many atoms the equation is an algebraic system; nobody expects more. The review named only the complex case, and this is now proved. So I hold back a strong theorem because of a remainder that earlier readers called not decisive.

My answer: for the class of MPV alone I would vote green, about 60 to 40. But the problem on the sheet and in the catalogue is larger, and rules 8 and 9 were written for this situation. The remainder is not small either: with infinitely many atoms it is an infinite system, and even for the existence of the limits no condition on the surface is known. A specialist who asks "which measures with atoms?" gets the answer "those that satisfy the equation there". I could not defend green against that.

## What exactly is missing

*Which folded combs with atoms (for complex ν: which connected planar flat surfaces with ends, with a sign of finite variation) have an embedding that is balanced at every atom?* Either a condition on the comb or surface in which no embedding occurs; or a proof that there is none, for example: in a natural topology the set of these combs is not a Borel set, as in (E)(a). Either one would remove the last objection.

## For the sheet

1. **A false sentence** on page 1: without atoms "exactly the surfaces with at most one end occur". Two compact components have no common embedding, since each needs the whole sphere (first page of `constructor_1.md`). Text: "an item has at most one end, and every connected surface with at most one end and a sign of finite variation occurs; for several components it is not known which occur".
2. If the majority votes green, the atoms belong in the first words of the label: "solved for measures without atoms, positive or complex; with atoms up to one equation at every atom".
3. If the label stays half, its printed reason has to change: `problems.yaml` and P097-Q2 still give the complex measures as open. By Theorem 2 the reason is now the atoms.
4. AUDIT.md: some texts of the second round have had no other auditor, and the papers with Theorem 2 are not finished. This should be printed under any label.
