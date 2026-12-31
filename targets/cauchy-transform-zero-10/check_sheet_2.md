Curated by Paata Ivanisvili

# Check of the changed sentences of the sheet N054, version P (label "partial")

Checked: `sheet/problem_P.tex` of 19:14 PT, 30 December 2026 (md5 8a29e3b360ca0a17ed15c66875f1fb16), and the three sentences that differ in the state of 19:18 PT (md5 eb85f8473e745fa3f1b52b43e92a48ea); all quotations below are in the latter, too. Version G is ignored. Read besides: work/changes_after_votes.md, the six votes panel_N054_v5_{A,B,C,G,H,I}.md, the three votes of the fourth round, constructor_C5_positive_line.md, audit_hostile_C5_C6.md, blind_reconstruction_C5_C6.md, the texts and audits of the targets -8, -10, -11, the STATUS files of the two papers on Theorem 2. Proofs were not checked. The quotations were compared with the tex file by a program.

**Verdict: OK AFTER FIXES.** No ERROR. 8 INEXACT (1 to 8), 6 OPTIONAL (9 to 14). Theorem 3(d), (e) agree with their source.

## INEXACT

**1. After Theorem 3, "Excluded is".**
Quote: `\item \emph{Excluded} is, for the existence of a balanced embedding, every Borel condition on the surface and the branch, or on the measure in~$\mathcal U$, that is valid for all connected surfaces, and every Borel condition on the comb that is valid for all combs with~(T$^*$); for the existence of the charges in~(c) and~(e), every Borel condition on a sequence of points that is valid for all sequences; and every Borel condition that decides for all compact sets $K\subset\R$ whether $K$ is the support of a positive solution. A criterion for a smaller class is not excluded by this.`
(a) Only conditions that are necessary and sufficient are excluded. A necessary one that is valid for all combs is on the sheet ("if an isolated A_j is one arc of S and not all of S, no embedding is balanced"). (b) The last sentence contradicts (b) and (c): for J bounded from above, and for bounded sequences of isolated real points, a criterion is excluded, too.
Replace by: `\item \emph{Excluded} is every Borel condition on the surface and the branch, or on the measure in~$\mathcal U$, that decides for all connected surfaces whether there is a balanced embedding; every Borel condition on the comb that decides it for all combs with~(T$^*$); every Borel condition on a sequence of points that decides for all sequences whether the charges in~(c), or those in~(e), exist; and every Borel condition that decides for all compact sets $K\subset\R$ whether $K$ is the support of a positive solution. This is also true for the smaller classes that are named in~(b) and~(c). For other smaller classes a criterion is not excluded by this.`

**2. After Theorem 3, isolated atoms: "ends" instead of "atoms", and who has shown what.**
Quote: `If all atoms are isolated points of the support, there should even be a Borel condition for the existence of a balanced embedding, for connected surfaces and for combs with $J$ bounded from above: up to M\"obius maps the embeddings form a compact family, and the equation at an isolated atom is a closed condition. This is sketched by two auditors, and for combs a reader of this sheet has followed the argument, but it has no audit.`
For surfaces the sketch (audit_hostile_C1_2.md, Section 5; the same in the vote of I) needs that all ends are isolated, also the one at oo if nu(C) is not 0. The label, "What is not decided" and "What is open" say "ends". For combs audit_hostile_1.md of the folder -11, Section 4, has a written proof, not only a sketch.
Replace by: `If all ends of a connected surface are isolated, also the one at~$\infty$ if there is one, or if all atoms of a comb with $J$ bounded from above are isolated, there should even be a Borel condition for the existence of a balanced embedding: up to M\"obius maps the embeddings form a compact family, and the equation at an isolated end is a closed condition. For surfaces this is a sketch of an auditor; for combs another auditor has written a proof, and a reader of this sheet has followed it. None of this has an audit.`

**3. Page 1, status line: a condition on what?**
Quote: `a condition that holds if and only if they can be satisfied; the first case is two ends.`
Without "on the surface and the sign (on the comb)" the words describe also the condition that is known, "there is a balanced embedding". Reader G has these words.
Replace by (one character shorter): `a condition on the surface and sign (the comb) that decides this; first case: two ends.`

**4. Page 1, (v): limits of atoms.**
Quote: `for surfaces and combs also limits of atoms;`
In (c) to (e) the atoms have limits, too; in (a), (b) some atoms are limits of other atoms. So it stands after Theorem 3.
Replace by: `for surfaces and combs also limits of other atoms;` (6 characters more, but tested together with 3 and 5: no new line, and the box ends on page 1 as before.)

**5. One case is missing in all three lists of open cases.**
Quotes: page 1 (v): `and one for finitely many atoms at which a density accumulates.` "What is not decided": `finitely many atoms at which a density accumulates, and the surfaces of real measures and of measures that consist only of atoms.` "What is open": `Open are also finitely many atoms at which a density accumulates, if there are several embeddings, and the surfaces of real measures and of measures that consist only of atoms.`
A surface with an isolated atom, nu(C) not 0 and a density with unbounded support (the end at oo is not isolated) is neither "all ends isolated" nor in these sentences. Also, in "What is open" the words "if there are several embeddings" belong to all cases, as in "What is not decided".
Replace by: page 1 (shorter): `and one for finitely many ends that are not all isolated.` "What is not decided": `finitely many ends that are not all isolated (a density accumulates at an atom or at~$\infty$), and the surfaces of real measures and of measures that consist only of atoms.` "What is open": `Open are also, if there are several embeddings: finitely many ends that are not all isolated (a density accumulates at an atom or at~$\infty$), and the surfaces of real measures and of measures that consist only of atoms.`

**6. "What is open", first item: the claim on the disc.**
Quote: `\emph{The first case} is two ends. A claim of readers of this sheet, to be proved or refuted: let one end be at~$\infty$; the values that the field of the other charges at the other end takes over all embeddings, suitably normalized, fill a closed disc that is given by two extremal embeddings (slit maps), so that a balanced embedding of this kind exists if and only if the disc contains~$0$.`
It is the claim that B, G and H mean. H (= B of the fourth round): for f(w) = w+cw^2+... at the first end and f(oo) = oo the numbers c fill a closed disc D, and there is balance if and only if beta/m is in D. The field of the other charges for f o Z is beta-mc, so its values fill the disc beta-mD, which contains 0 if and only if beta/m is in D. But two details of H are missing: both ends are isolated, and the slit maps live on the double cover that is branched at the two ends.
Replace by: `\emph{The first case} is two ends (for combs: one atom). A claim of a reader of this sheet, repeated by others, to be proved or refuted: let a connected surface with a branch have exactly two ends, both isolated, and an embedding~$Z$ with the first one at~$0$ and the second one at~$\infty$; let $m$ be the mass at~$0$ and $\beta$ the field of the other charges there. The other embeddings of this kind are, up to a factor, $f\circ Z$ with $f(w)=w+cw^2+\dots$ at~$0$ and $f(\infty)=\infty$, and the field becomes $\beta-mc$. The claim is that the numbers~$c$ fill a closed disc, which is given by two slit maps on the double cover of~$X$ that is branched at the two ends. Then a balanced embedding of this kind exists if and only if $\beta/m$ lies in this disc.`

**7. "Why there is no Borel condition": not on the measures?**
Quote: `and not on the measures, for the solutions themselves form a Borel set.`
Theorem 3(a) has a statement on measures: no Borel set in the space (i) decides for the nu in U.
Replace by: `and not on the solutions, for these form a Borel set.`

**8. "The vote": which part answers what.**
Quote: `they answer the question on the positions of positive charges, which all six name as open.`
Only (e) does, and in the negative; (d) is on supports.
Replace by: `(e) answers, in the negative, the question on the positions of positive charges, which all six name as open.`

## OPTIONAL

**9. "When does the equation force nu = 0?"** In Section 3 the measure 0 is a solution (Notation). Quote: `no arc of a circle carries a positive solution without atoms, see~(4),` Replace by: `no arc of a circle carries a non-zero positive solution without atoms, see~(4),`

**10. Label, end of Section 3.** Quote (19:18 PT): `and for the class of all combs, it is proved that no Borel condition decides` Replace by: `and for the class of all combs with~(T$^*$), it is proved that no Borel condition decides`

**11. Theorem 3(e).** The auditor suggests the stronger form, and page 1 had it for (c). After `The same is true for sequences of points of~$\C$` add `, and for bounded sequences of real points, each of them isolated from all the others`.

**12. "Novelty and credit for Theorem 3"** does not mention (d). Quote: `We found no earlier result of this kind on equilibria of infinitely many charges, on the second coefficients of injective functions, or on combs.` If a search for (d) was made, add "on the supports of solutions with atoms,"; if not, add: `For the supports in~(d) no separate search was made.`

**13. Theorem 3, first lines.** They speak of embeddings only. After `for complex and for positive measures.` add: `Parts (c) to~(e) are on given points and given supports.`

**14. "What is excluded", item on infinitely many atoms.** It says nothing on (d). After `in (a) and (b) also atoms that are limits of other atoms.` add: `In~(d) the solutions that are constructed have infinitely many atoms and infinitely many segments.`

## The questions

**New 1. Theorem 3(d), (e) and the source.** (d) = Theorem C5, (e) = Theorem C6: space, "support" and not "carries", complete analytic, R and C, m_j > 0 for all j, finite sum: the same. The idea of the proof is that of Section 0 there (pair, segment or cluster, charge passed on for ever, tree closed upwards, fixed point). "Not treated ... surfaces and combs" is Remark (1). Page 1 (iii): true, also "not even on the real line" for all three kinds of charges and "on their surfaces nothing is proved". All other sentences on positive charges (page 2 (4), "Which atoms occur?", "The positions of the atoms", "Does a given set carry ...") agree with it; I found no old sentence that says "not decided". No conflict with (E)(a) (sets in the plane, without atoms), (H)(c) (F has to be found) or "on a line exactly the Borel sets of positive length" (without atoms). The record is right: one hostile audit (nothing had to be corrected), reconstruction at level 1 with another construction (crystals of point charges in place of the segments).

**New 2. What is missing.** The label and "What is open" have the words of G (Section 4); the status line after 3. The claim on the disc: yes, see 6.

**New 3 and old 3. The vote.** Right: A, B, C 65 to 35 for "solved"; H 65 to 35, I 62 to 38 for "solved"; G 65 to 35 for "partial"; who had voted in which rounds; the reasons of G and what would change his vote; the narrower wish (H = B of the fourth round); the two readers of 22 December; C, H, I on an error in Theorem 3 (C says Theorem 2 or 3); "(d) and (e) were not counted" (A, B, H say so). Fourth round: 75, 70, 60 for "partial", and all three "solved" without atoms (60, 80, 70): right. One correction: 8.

**Old 1. Truth of the changed sentences.** Page 1 (i), (ii), (iv) are right. (iv): complex measures (4), (I)(d), positive ones (E)(a). "For the positive measures both statements are false": right, by (4) (arc of a circle) and (H)(a) (finite sets). (iii) right. (v) after 4, 5. "What is not decided" and "What is open" after 5, 6. The papers: both final, 51 and 33 pages: right.

**Old 2. Contradictions.** 1(b), 2 and 7; no other one found.

**Old 4. Wishes under "Sentences of the sheet".** Carried out: A 1, 2, 3; B 1, 3, 4; C 1 to 4; G 1 to 3; H 1; I 1 to 3; of B 2 the first half (level 2 on page 1). *Not or not completely:* A 4 and H 2, "have it checked" (the remark on isolated atoms has no audit; it is printed and the sheet says so); H 3 (Kaufman and Solovay are cited directly after the box, not in it); B 2, second half (page 1 does not say who read the 17 corrected sentences; no longer needed, they have been read by one more reader, and the record says it).

**Verdict: OK AFTER FIXES.**
