Curated by Paata Ivanisvili

# N194: second deep reading of the negative answer (preprint of 12 October 2026)

Second reader, 22 December 2026: started 02:04 PT, Sections 1–6 saved 02:08 PT, Sections 7–9 added 02:12 PT. Sections 1–6 were written before the first report (`targets/invariant-colouring-gap/audit_hostile_A.md`) or any other file of that target was opened; I knew the sheet N194, which describes the example in a few lines.

**Verdict: VALID, no gap, no repair. The example answers the printed question of N194 completely (the answer is no). By the rules of this project N194 is SOLVED (preprint).**

## 1. Source

A. Ferudun, *A Cayley graph with chromatic number three and no invariant random three-coloring*, preprint, version 1.0, 12 October 2026, 4 pages, DOI 10.5281/zenodo.23309994 (all versions: 10.5281/zenodo.23309993).
Copy read: a file fetched on 21 December from the repository (md5 f53bf46781fddac603769ea3129ab3da, 74 318 bytes, PDF made on 12 October 2026, 05:09 UTC). The repository server was not contacted today. The PDF on the author's own page was fetched today and is the same file byte by byte. I read all four pages, also as page images.

## 2. The statement, verbatim

> **Theorem 1.** The graph X is connected, simple, infinite and seven-regular, with χ(X) = 3, χ_inv(X, Γ) = 4. In particular Col(X, 3) is nonempty but carries no Γ-invariant Borel probability measure.

Here V = ⟨b, c | b² = c² = 1, bc = cb⟩, H = ⟨a | a⁵ = 1⟩ ∗ V, Γ = H × ⟨t | t² = 1⟩, S = {a, a⁻¹, at, a⁻¹t, bt, ct, bct}, X = Cay(Γ,S) with g ~ gs; Col(X,k) is the compact space of proper k-colourings with the action (h·f)(g) = f(h⁻¹g), and χ_inv(X,Γ) is the least k for which Col(X,k) carries a Γ-invariant Borel probability measure.

## 3. The proof, line by line

| Statement | Verdict | What I checked |
|---|---|---|
| X is a connected, simple, infinite, 7-regular Cayley graph | VALID | The seven elements are different and ≠ 1 (normal form in C₅∗V, t central). (at)⁻¹ = a⁻¹t; (bt)² = (ct)² = (bct)² = 1. t = a⁻¹(at), b = (bt)t, c = (ct)t, so S generates Γ. (ab)ⁿ are different reduced words |
| Section 2: the graph on a left coset of A = ⟨a,t⟩ is C₅ blown up by independent pairs {g, gt} | VALID | S∩A = {a^{±1}, a^{±1}t} and t ∉ S. So gaⁱt^ε ~ gaʲt^δ exactly if j = i ± 1, for all ε, δ |
| Section 2: the graph on a left coset of B = ⟨b,c,t⟩ is K_{4,4} minus the matching {gv, gvt} | VALID | S∩B = {bt, ct, bct}. So gvt^ε ~ gwt^δ exactly if v ≠ w and ε ≠ δ. For the proof only the presence of these edges is needed |
| Lemma 2: a proper 3-colouring of the blown-up C₅ has at least 4 equal pairs | VALID | If a pair has colours x ≠ y, both neighbouring pairs are (z,z). The two pairs that are left avoid z and are completely joined, so their colour sets are disjoint non-empty subsets of {x,y}: both are monochromatic. So at most one pair is unequal |
| Lemma 3: a proper 3-colouring of the crown graph has at most 1 equal pair | VALID | Two monochromatic pairs have different colours c₁ ≠ c₂, because v₁ ~ v₂t. Each of the four vertices of the other two pairs is adjacent to a vertex of colour c₁ and to one of colour c₂, so all four have the third colour; but v₃ ~ v₄t |
| Proposition 4: no Γ-invariant law on Col(X,3) | VALID | I_g(f) = 1{f(g) = f(gt)} is continuous on Col(X,3) and I_g(f) = I_1(g⁻¹·f), so E I_g = q for all g. The pairs in both kinds of cosets are the same pairs {g, gt}. Lemma 2 on A, Lemma 3 on B, pointwise: ΣI_{aⁱ} ≥ 4 (five terms), Σ_{v∈V}I_v ≤ 1 (four terms). So 5q ≥ 4 and 4q ≤ 1, impossible |
| Rules (2)–(4) define a pair F(h) of colours for every h ∈ H | VALID | Unique reduced words. Words that are empty or end in C₅ have equal pairs, words that end in V have unequal pairs: induction on the number of syllables; each rule needs exactly this input |
| Proposition 5: f(ht^ε) = F_ε(h) is a proper 3-colouring | VALID | Every edge lies in one left coset of A or of B, i.e. over one coset hC₅ or hV in H; each has a unique representative w that is empty or ends in the other factor. *hC₅:* the pairs in cyclic order are (r_i,r_i) with r = 0,1,0,1,2, or (x,y),(z,z),(x,x),(y,y),(z,z); consecutive colour sets are disjoint, also last–first; so all four edges between neighbouring pairs are bichromatic. *hV:* (x,x) at w and (y,z) at the three other elements; an edge joins F_0(wv) and F_1(wv′), v ≠ v′: the colours are x–z, y–x or y–z. Edges that cancel a syllable are included, since whole cosets are checked |
| χ(X) = 3 | VALID | 1, a, …, a⁴ is a 5-cycle |
| Section 4: an invariant random proper 4-colouring | VALID | π: Γ → Q = C₅×V, t ↦ 1, is a homomorphism (universal property) and no generator goes to 1. D(i,v) = r_i + j(v) mod 4: r_i − r_{i±1} ∈ {±1, ±2} is not 0 mod 4, and j is injective. f_q(g) = D(q⁻¹π(g)) is proper, h·f_q = f_{π(h)q}, and q uniform gives invariance |
| Theorem 1 | VALID | χ_inv ≥ 4 because k ≤ 2 is excluded by χ = 3 and k = 3 by Proposition 4 |
| Remark 6: also no Aut(X)-invariant law | VALID | Left translations are automorphisms |

No theorem is cited in the proof, and no computation is used. The computer check mentioned in the preprint is not needed; I did not run it. My own program (exact arithmetic in Γ, 02:06 PT) gives: 90 proper 3-colourings of the coset of A, 30 with five and 60 with four equal pairs; 114 of the coset of B, 90 with none and 24 with one; the colouring of Proposition 5 has no monochromatic edge among the 237 496 directed edges at the reduced words with at most 7 syllables; D is proper on Q.

**Attempts to refute.** (i) *Amenability.* For amenable groups the answer to the question is yes, so Γ must be non-amenable: C₅ ∗ (C₂×C₂) is virtually free and contains a free group of rank two. Consistent. (ii) *The finite pieces alone.* Each of A, B has invariant 3-colourings, with q ∈ [4/5, 1] and q ∈ [0, 1/4]; only the common pair {1,t} in the amalgam Γ = A ∗_{⟨t⟩} B gives the contradiction. (iii) *Known upper bounds.* An infinite Cayley graph of degree d has an invariant random proper d-colouring (Conley, Kechris, Tucker-Drob); here d = 7 and χ_inv = 4. Consistent. (iv) *An invariant 3-colouring by averaging f over Γ* is impossible for lack of an invariant mean; averaging over permutations of the colours does not change q.

## 4. The weakest points, and why they hold

1. The same event {f(g) = f(gt)} must appear in both kinds of cosets. It does: in both, the pairs are the cosets of ⟨t⟩.
2. A nonexistence statement would be empty without a proper 3-colouring. Proposition 5 gives one, and the check by whole cosets covers the edges at which a syllable is cancelled or changed.
3. In rule (4) the third colour z exists only if F(w) is unequal. This is the induction on syllables.
4. Invariance is used for left translations, edges are right multiplications: (h·f)(g) = f(h⁻¹g) maps proper colourings to proper colourings, and I_g = I_1∘g⁻¹.

## 5. Match with the printed question

*Printed* (Lyons–Nazarov, European J. Combin. 32 (2011), Section 5; arXiv v3, p. 14): "Related to this is a simpler question due to Lyons and Schramm in 1997 (unpublished): If G is a Cayley graph of chromatic number χ, then is there a random invariant χ-coloring? It is easy to show a positive answer when G is amenable."

| Point | Source | Example |
|---|---|---|
| which Cayley graphs | all: "a finitely generated group Γ and a Cayley graph G of Γ" (p. 1), "a finite set S ⊂ Γ that is closed under inverses and that generates Γ" (p. 4), "the right Cayley graph" (p. 11) | finitely generated group, finite symmetric generating set without 1, right Cayley graph, simple |
| torsion | not excluded; the paper itself uses the Cayley graph of ℤ₃ ∗ ℤ₃ as an example (p. 2) | Γ has torsion; allowed |
| chromatic number | of the graph G | χ(X) = 3, of the graph |
| invariance | under the action of Γ ("Γ-invariant" throughout) | under Γ; hence there is no law invariant under Aut(X) either |
| "random χ-coloring" | a random proper colouring with χ colours; no factor or mixing condition ("simpler question") | arbitrary Borel probability measures are excluded |

The question asks for all Cayley graphs; one counterexample answers it. The same question is printed as Problem 6.66 of the survey of Kechris and Marks ("Let (Γ,S) be an infinite marked group. If χ = χ(Cay(Γ,S)), is there a Γ-invariant, random χ-coloring of Cay(Γ,S)?") and is answered in the same way. **Nothing of the printed question stays open.** Not asked, and not answered by the preprint: torsion-free groups, the size of the gap χ_inv − χ, which groups have such generating sets.

## 6. Provenance and reception

- One version (1.0). Deposited and DOI registered on 12 October 2026, 05:30 UTC (11 October, 22:30 PT). DataCite lists no other version on 22 December 2026. The author's page has the same PDF, the LaTeX source and the program.
- Single human author. The preprint says that it "was developed with AI assistance and self-audited", that it is unrefereed, and that no independent review or absolute priority is claimed: *automated assistance disclosed by the author*.
- An answer on MathOverflow (question 483588 of 4 December 2024; I. Agol, 19 November 2026, accepted) gives the preprint as the negative answer to the question. I found no objection, erratum or withdrawal, and no refereed version.
- No earlier or other negative answer was found (arXiv, a second preprint server, web, 22 December 2026). The preprint is ten weeks older than this project's own result on N194 (21 December 2026), which is stronger.

## 7. Comparison with the first report

Opened after Sections 1–6 were saved (02:08 PT): `targets/invariant-colouring-gap/audit_hostile_A.md` (another reader, 21 December 2026, 13:38–14:08 PT), Section 5, paragraph "The preprint [Fer]" and the credit table; and `AUDIT.md` of that target.

- **No difference in the verdict or in the mathematics.** Both reports find the proof correct line by line, with the same two counts (at least 4 of 5, at most 1 of 4), the same check of rules (3) and (4) by whole cosets, and the same 4-colouring.
- *Only in this report:* the checks of the generators, of connectedness and of regularity; the remark on edges that cancel a syllable; the comparison with the printed question; the comparison of the file with the author's copy; a program written for this reading; the search for objections.
- *Only in the first report:* the preprint also answers Question 10.5 of Aldous and Lyons (Electron. J. Probab. 12 (2007)) in the negative for c = χ = 3. I agree: by Remark 6, or since a law that is invariant under Aut(X) is invariant under Γ. The planar case with c = 4, which they single out, is not touched.
- A third reader (`blind_reconstruction_B.md` of the same target, 21 December) also checked χ = 3 < χ_inv for this example, with a count of colour classes instead of Lemma 2.

## 8. Proposed text for the sheet

> *Literature status:* SOLVED (preprint): the answer is no; Ferudun [Fer, Theorem 1], 12 October 2026, unrefereed, automated assistance disclosed by the author.
>
> *Theorem (Ferudun).* Let Γ = (⟨a | a⁵⟩ ∗ V) × ⟨t | t²⟩ with V = ⟨b,c | b², c², bc = cb⟩ and S = {a^{±1}, a^{±1}t, bt, ct, bct}. The 7-regular graph Cay(Γ,S) has chromatic number 3 but no Γ-invariant random proper 3-colouring; it has one with 4 colours.
>
> *Idea.* In a proper 3-colouring at least 4 of the 5 pairs {g, gt} in a left coset of ⟨a,t⟩ are monochromatic, and at most 1 of the 4 pairs in a left coset of ⟨b,c,t⟩. Invariance makes q = P(f(g) = f(gt)) independent of g, so 5q ≥ 4 and 4q ≤ 1, a contradiction.
>
> *Why this counts as solved.* Short elementary proof, read line by line by two readers of this project without finding a gap; no objection found (22 December 2026).

[Fer] A. Ferudun, *A Cayley graph with chromatic number three and no invariant random three-coloring*, preprint, version 1.0 (12 October 2026), 4 pp., DOI 10.5281/zenodo.23309994 (all versions: 10.5281/zenodo.23309993).

The sheet contains the complete proof (about 25 lines), because it is short.

## 9. Record (prepared 22 December 2026)

Changed: the sheet N194 (head, Section 2, credits in Section 3, bibliography; PDF rebuilt); one dated line in `catalog/openness/G_prob_comb.md`. For the index, the log and the progress file the entries were given to the coordinator. The project's own result (21 December; on the free group F₂ the pairs (χ, χ_inv) are exactly (2,2) and all (k,K), 3 ≤ k ≤ K) stays on the sheet as a stronger result; it no longer counts as the solution of N194.

Papers of the project: `paper/invariant-colouring-gap/main.tex` (abstract, Sections 1.1 and 1.4) already gives the first negative answer to Ferudun and says that the proof was checked and is correct. Nothing there is outdated.
