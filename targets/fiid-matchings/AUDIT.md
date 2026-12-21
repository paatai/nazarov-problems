# AUDIT — fiid-matchings (N196, P061-Q4: which Cayley graphs have an FIID perfect matching?)

## Continuation run, 2026-12-20/21 — constructor A (`constructor_A.md`)
Claims: Proposition 1 (if Cay(Γ,S) contains a sub-Cayley graph Cay(⟨T⟩,T), T ⊆ S symmetric, with an ⟨T⟩-FIID perfect matching,
then Cay(Γ,S) has a Γ-FIID perfect matching: glue over the left cosets of ⟨T⟩); Corollary 2 (every Cayley graph of Z^d, d ≥ 2,
including the triangular lattice); Corollary 3 (a bipartite sub-Cayley graph outside the Bowen–Kun–Sabok exceptional class
suffices; finite ⟨T⟩ by Kőnig–Hall); the kagome lattice Cay(⟨a,b | a³ = b³ = (ab)³ = 1⟩, {a^±1, b^±1}) is not covered.

- Blind reconstruction A (bc-04d42338, level 1, `blind_reconstruction_A.md`): J1 VALID, J2 VALID, J3 VALID once T ≠ ∅ (false
  for T = ∅: it would give an FIID perfect matching of Cay(Z, ±1)), J4 VALID (the group is p3, virtually Z², one-ended, and its
  Cayley graph is the kagome lattice).
- Hostile audit A (bc-aca1ab91, `audit_hostile_A.md`): **VALID WITH FIXES, NOT NEW.** F1: Timár's arXiv preprint 0909.1090 has no
  nearest-neighbour perfect matching theorem; F2: T ≠ ∅; F3: symmetric T and finite-case details. Novelty: Corollary 2 is a special
  case of F. Weilacher, Borel edge colorings for finite-dimensional groups, Israel J. Math. 263 (2024), 737–780, arXiv:2104.14646,
  Theorem 2(3) (free rank ≥ 2, every generating set, Borel edge-chromatic number |S|, so each colour class is a Borel perfect
  matching), which BKS cite in their introduction; Proposition 1 and Corollary 3 are folklore-level reductions.

## Coordinator's verdict (2026-12-20, 19:50 PT)
The claims are correct with the fixes, but nothing is new: **no status change; N196 stays red ("No progress yet").**
The audit exposed an error in our own sheet: its "What remains open" bullet named the triangular lattice (as a Cayley graph of
Z²) as open, although Weilacher's theorem covers all abelian groups. Recorded as a **literature correction**, citing Weilacher
and Bencs–Hrušková–Tóth (Discrete Math. 347 (2024), 114056): sheet `problems/N196-*/problem.tex` (Previous results; What remains
open, now with the kagome lattice as the example), `problems.yaml` (status_refs), `catalog/openness/G_prob_comb.md`,
`catalog/openness/ATT_attributed.md`, `catalog/attributed/lyons-nazarov-factor-iid-perfect-matchings.md`.
Also recorded: for Z × Δ with |Δ| odd no Cayley graph has an FIID perfect matching (Weilacher Prop. 1 plus mixing), so the
literal question (a) fails for non-bipartite graphs too (e.g. Cay(Z, {±1, ±2})).

Constructor B (bc-f0a8bb23, `constructor_B.md`) was redirected to the genuinely open case: an FIID perfect matching of the kagome
lattice (and of other Cayley graphs of virtually abelian or polynomial-growth one-ended groups), after checking whether
Weilacher-type methods already give it.

## Continuation run — constructor B, version 4 (`constructor_B.md`, commit 28ed27d4, md5 1b017d35)
Claims B1–B12: Lemmas 1.1/1.2 and 2.1 (FIID T-joins); Theorem 3.1 and Corollaries 3.2–3.5 (kagome lattice, triangular lattice over
G_T, all generating sets of p3 but one family, two elements of order 3); Propositions 4.1–4.3 (Γ/Δ ≅ Z or D_∞; slab criterion;
Remark 4.4 examples); §6 Lemmas 6.1–6.3, Theorem 6.4 and Corollary 6.5 (the triangles-and-lines Cayley graphs; every Cayley graph
of p3 has an FIID perfect matching).

### Hostile audit B (bc-17a415fc, `audit_hostile_B.md`, md5 5172c74c), finished 2026-12-20 21:56 PT — recorded by the coordinator
**Overall VALID.** No mathematical error in any [proved] claim.
- Checks: exact Eisenstein arithmetic for six translation vectors; an exhaustive check of the 1560 local triangle
  configurations; an independent torus implementation run with adversarial inputs and labels; exact recomputation of the
  Remark 4.4 examples with certificates.
- Required fixes:
  - F1 (attribution): the one-ended spanning-tree route gives B2–B7 in a few lines (Timár, ECP 24 (2019) no. 72, Thm 1;
    Bowen–Girão–Jardón-Sánchez–Terlov, arXiv:2509.15000, Cor. 1.3; CGMT, arXiv:2104.07431, Cor. 2.13). Replace "appears to be
    new" by "not found in print; a short consequence of known results".
  - F2 (references): van den Dries–Wilkie, Gromov, Bass, Guivarc'h for Fact G; Fabrykowski–Gupta, Bartholdi–Pochon,
    Gupta–Sidki, Bartholdi–Kaimanovich–Nekrashevych for Corollary 3.5.
  - F3: add Weilacher Cor. 2 and Murray arXiv:2612.10338 to the Remark 4.4 coverage list (the count of 27 uncovered examples
    stays).
  - F4–F6: cosmetic.
- Novelty:
  - Theorem 6.4 and Corollary 6.5 are NEW; Corollary 6.5 answers Bowen–Kun–Sabok Question 1.5 for the group p3.
  - Theorem 3.1 and Corollaries 3.2–3.5 (kagome included) are not in print as stated, but are short corollaries of known
    one-ended FIID spanning-tree results.
  - Propositions 4.1 and 4.2 are known in substance (BKS Lemma 9.1(i) and the proof of Prop. 9.7; Weilacher Prop. 1).
  - Proposition 4.3 is a standard flexibility argument; the Remark 4.4 examples are new.
- Auditor's side remark, not part of the claims and checked by no one else: if b₁(Γ) ≥ 2, every Cayley graph of Γ has an FIID
  perfect matching. The coordinator notes that this needs "not two-ended" plus Lyons–Nazarov in the infinitely-ended case,
  not one-endedness.
- Status: hostile audit passed; awaiting blind reconstruction B (bc-8dad3de0, level 1, `blind_statements_B.md`).
- 2026-12-20 22:06 PT: constructor B version 5 (md5 2ac6edfe, 454 lines) applies fixes F1–F6. The coordinator checked the diff against version 4: attribution, references and wording only; no statement, proof or tag changed.

### Blind reconstruction B (bc-8dad3de0, `blind_reconstruction_B.md`, 827 lines; code in `code_blind_B/`) — recorded 2026-12-20 22:53 PT
**All five claims VALID; none NOT RECONSTRUCTED.**
- M1 (two finite subgroups; kagome): VALID. Parity on the coset graph plus one-ended spanning forests (CGMT Thm 2.1).
- M2 (every Cayley graph of p3): VALID, with an independent proof.
  - Reduction to "triangles plus lines".
  - Odd-degree edge sets on the triangular lattice with one edge per direction class.
  - A new local lemma: every finite connected even set carries one.
  - BKS toast (Prop. 5.2) with a peeling lemma.
  - Run as an algorithm on all 380,221 connected even sets of size ≤ 10 and 1,015 random sets of size ≤ 200.
- M3 (two elements of order 3; Fabrykowski–Gupta and Gupta–Sidki facts): VALID, references checked.
- M4 (two-ended, (a) and (b)): VALID. Known in substance (BKS Lemma 9.1(i) and Prop. 9.7; Weilacher Prop. 1).
- M5 (slab criterion; Z × A₄ example): VALID, P ∩ {1,2,3,4} = {2,3,4}.

Literature: Csóka–Lippner covers M1 only for non-amenable groups. Nothing found covering M1 in the amenable case, M2, or the M5(b)
example.

## Coordinator's verdict on constructor B (2026-12-20 22:53 PT)
**VERIFIED (hostile audit B + blind reconstruction B):**
- Theorem 3.1 and Corollaries 3.2–3.5: two finite subgroups; the kagome lattice; the triangular lattice over G_T; two elements of
  order 3, including the Fabrykowski–Gupta and Gupta–Sidki groups.
- Theorem 6.4 and Corollary 6.5: every Cayley graph of p3 has an FIID perfect matching.
- Propositions 4.1–4.3 and the Z × A₄ example.

**Credit:**
- Corollary 6.5 is NEW; it answers Bowen–Kun–Sabok Question 1.5 for the group p3.
- Theorem 3.1 and its corollaries are not in print as stated, but are short consequences of one-ended FIID spanning forests (Timár
  2019; BGJT 2025; CGMT). They settle the two examples the sheet listed as open: the kagome lattice, and the triangular lattice over
  G_T.
- Propositions 4.1 and 4.2 are known in substance.

**N196: red → half.** Records: sheet, `problems.yaml`, README, OPEN_STATUS.

## Constructor C (b₁ ≥ 2 and beyond; 2026-12-20 23:04 PT)
`constructor_C.md` (md5 1287da49…, 580 lines) and `code_C/`. It was written without reading `blind_reconstruction_B.md`.

Claims:
- C1/C2: if Γ surjects onto (Z/2)² (in particular if b₁ ≥ 2), every Cayley graph has an FIID perfect matching. The threshold
  is sharp (Z × Z/3).
- The nilpotent dichotomy.
- Further classes: BS(1,n) with n odd; D_∞ or Z² quotients; lamplighters; 8 of the 10 flat 3-manifold groups.
- The parity criterion C3.
- C4, a new odd-coset contraction theorem: a graphing on a Borel transversal of the A-orbits, BKS Corollary 1.2, then a lift
  through factor-critical cosets. Examples: p31m rotation + glide; lamplighters with odd lamps.
- C5/C6: every Cayley graph of all 17 wallpaper groups. The inputs from constructor B (Theorem 3.1, Proposition 4.1,
  Theorem 6.4, Corollary 6.5) are VERIFIED, so this needs no further condition.
- Remark R, a fractional criterion.
- Exact enumerations of generating sets: 0 uncovered.

Novelty, by the constructor: C1/C2 are new as stated but short corollaries of BKS Theorem 1.4 + J1; C4 and C6 are new.

Next: hostile audit C (`audit_hostile_C.md`, by the auditor of B) and a fresh blind reconstruction C from the statements-only
brief `blind_statements_C.md` (claims V1–V10).

## Blind reconstruction C (2026-12-20 23:37 PT)
`blind_reconstruction_C.md` (md5 e00abd27…) and `code_blind_C/` (cryst.py, finite_checks.py and their outputs). It was
written from the statements-only brief `blind_statements_C.md`, without reading constructor C or the hostile audits.

**Verdicts:**
- **VALID:** V1, V2(a) (via V6 and BKS Theorem 1.4), V2(b), V3, V4, V5, V6, V7, V8(a), V8(c), V9(a), V9(b) and V10.
- **V3:** the two group facts it uses hold for nilpotent groups. They fail in general, e.g. for p3 and for
  Z ⋉_α (Z/2)² with α of order 3.
- **V5:** checked against Conway–Rossetti, Table 6, recomputed exactly.
- **V7:** uses BKS Theorem 1.1 on the coset-quotient graphing, with τ = multiplicity/d. Corollary 1.2 alone is not enough,
  because the quotient is regular only as a multigraph. The finite input is proved: a connected vertex-transitive graph of
  odd order is factor-critical.
- **V8(b) INVALID as literally stated.** The case B = 1 gives Cay(Z, {±1}), which has no FIID perfect matching. It is VALID
  once B ≠ 1 is added. Constructor C's C4.1(b) has the same omission: its proof uses "K is not virtually cyclic", which
  fails when B = 1.
- **V9(a):** exact computation for all 17 groups, and by hand for p3 and p3m1.
- **V9(b):** a case split.
  - Thirteen groups follow from V2(a), p3 from sheet item (2), and p6 from V1.
  - p3m1 and p31m:
    - a reflection in S gives V1;
    - glides with two linear parts give V6;
    - otherwise S contains an order-3 rotation and parallel glides, and V8(a) with J1 applies.
- **V10:** via BKS Theorem 3.3 applied to the support. Both conditions are needed:
  - Cay(Z, {±1}) with τ ≡ 1/2 violates only "no two-ended component";
  - Z × Z/3 with τ = 1/2 on the fibre triangles violates only "no odd cycle".

**Literature, by the blind:**
- in print: V1, V2(b), the homology tables, and the abelian cases of V3;
- an immediate corollary of BKS Theorem 3.3: V10;
- new as far as it can tell: the rest.

**Next:** the verdict after hostile audit C (`audit_hostile_C.md`; its draft verdict summary also finds only the B ≠ 1
omission in C4.1(b), plus two false side remarks that are not used).

## Verdict on constructor C (2026-12-20 23:45 PT)
Hostile audit C: `audit_hostile_C.md` (md5 1bcc8441…, 658 lines) and `code_hostile_C/` (h1_wallpaper.py, h1_platycosms.py,
enum_independent.py, check_E4.py). Blind reconstruction C: recorded above. The two were independent; neither read the other.

**Results.**
- **VERIFIED (hostile + blind):**
  - **C1/C2:** if an infinite finitely generated Γ surjects onto (Z/2)² (dim H₁(Γ;F₂) ≥ 2), every Cayley graph of Γ has an
    FIID perfect matching.
  - **The nilpotent dichotomy:** for an infinite finitely generated nilpotent Γ, every Cayley graph has one unless
    Γ ≅ Z ⋉ Δ with |Δ| odd, in which case none has.
  - **Further classes:** BS(1,n) for odd n ≠ 1, 13 of the 17 wallpaper groups, and 8 of the 10 flat 3-manifold groups.
  - **C4, odd-coset contraction:** A finite of odd order, generated by T ∩ A and not necessarily normal, and f ≡ 1 on
    T ∖ A. Its examples C4.1(a), (b) with B ≠ 1, and (c).
  - **C5/C6:** every Cayley graph of every one of the 17 wallpaper groups.
  - **Remark R:** the fractional criterion. Credit to BKS Theorem 3.3.
- **Two routes for the C4 step.** The hostile audit applies BKS Corollary 1.2 to the simple coset graph, which is regular
  because it is vertex-transitive. The blind applies BKS Theorem 1.1 with τ = multiplicity/d on the coset multigraph.
  Both are valid.
- **Computations:** every enumeration and H₁ value was reproduced independently by both. Hostile: 64 625 generating sets
  for all 17 groups at R = 1, and 1235 C4-only sets in p31m at R = 2, with 0 uncovered. Blind: exact H₁ for all 17
  groups and the Conway–Rossetti platycosm values.

**Fixes**, applied in the sheet wording and not in `constructor_C.md`, which stays as written:
- **F1, F2:** the parentheticals "the graphing is even Borel bipartite" in C1 and C4(v) are false (a measurable
  2-colouring would be invariant under ker f). They are unused and are deleted.
- **F3:** the factor-criticality citation is Lovász–Plummer, *Matching Theory*, Theorem 5.5.24(a), checked in the book;
  equivalently Gallai's lemma.
- **F4:** C4.1(b) needs **B ≠ 1**. With B = 1 the graph is Cay(Z,{±1}), which has no FIID perfect matching. Both checks
  found this independently (blind V8(b)).
- **F5:** the §3 novelty sentence is rephrased. The new content is the uniform "every S" statement.
- **F6:** the "blind reconstruction pending" labels in the report are superseded: blind B passed earlier, so C5/C6 are
  unconditional.
- **F7:** the E4 parenthetical is corrected: the lattice index is a multiple of 3, not always 3. E4 itself holds.

**Credit:**
- C1/C2 are short consequences of BKS Theorem 1.4 + J1. Their abelian case is in Weilacher, Theorem 2.
- The nilpotent dichotomy is new as stated, from standard ingredients.
- C4, C4.1, C5 and C6 are new as far as we can tell. Weilacher's Corollaries 1–2 use finite normal subgroups, for edge
  colourings.
- Remark R is credited to BKS Theorem 3.3.

**N196 stays half (partial).** Question 1.5 remains open in general. The smallest uncovered examples are BS(1,2) with
{a^{±1}, t^{±1}}, and the tricosm and hexacosm groups with {t^{±1}, e_1^{±1}}.

**Records:**
- the sheet: new item (4), and updates to the answer sentence, the proof in brief, the credit, "Still open", the audit
  line and the bibliography (LP, CR);
- `problems.yaml` (our_status, short_title, keywords);
- README;
- OPEN_STATUS.

## Constructor D (tricosm and hexacosm; 2026-12-21 03:27 PT)
`constructor_D.md` (md5 0cbd27ec…, 886 lines, version 03:27 PT) and `code_D/`, by bc-4d58070e (sixth pass, rank 4).
STATUS: PROVED for the main target, PARTIAL for all generating sets. "Borel(S)" below means that every free Borel action of Γ
has a Borel perfect matching of its Schreier graph, which implies an FIID perfect matching of Cay(Γ,S).

**Claims** (Γ = Z² ⋊_ρ Z, ρ of order 3 (tricosm) or 6 (hexacosm)):
- Theorem A: Borel({t^{±1}, e₁^{±1}}) for both groups, the smallest open examples on the sheet. Ingredients: import I1 (CJMST
  Theorem 1.3 = 6.4 with Theorem 4.8(a): Borel asymptotic separation index ≤ 1) and a new switching Lemma T (columns are
  paired before regions are chosen, and paired columns switch phase together, so holes come in matched pairs).
- Theorem B (an odd element and a translation in S) and Theorem B″ (a ∈ S with t-exponent ±1 and an even b ∉ ⟨a⟩): Borel(S).
- Corollaries C, C′ (FIID only): the odd elements of S generate a finite-index subgroup (BKS Theorem 1.4 and coset induction).
- Lemma 6.1: the sets left by B, B″, C′ are exactly those with no translation, every odd element of |t-exponent| ≥ 3, and
  ⟨S_odd⟩ of infinite index. Lemma 6.2, Proposition 6.3 (within a stated model), Lemma 6.4: obstructions for two phases.
- Lemma T* (several rung phases, transition systems, bridge columns); Theorems D, D′, D″ and Corollary D‴: Borel(S) for every S
  containing t^{±2}, both groups (D: tricosm S = {(e₁t³)^{±1}, (t²)^{±1}}, the smallest example of Lemma 6.1).
- Lemma F0 and Corollary F: automorphisms ψ_u (Z² fixed, t ↦ (u,1)) transfer Borel(S). Tricosm: every S with an element of
  t-exponent ±2 (det(I+ρ) = 1). Hexacosm: every S with an element (w,2), w ∈ (I+ρ)Z² (index 3); the coset condition cannot be
  removed by automorphisms.
- Open (missing lemma O2): transition systems for the remaining sets, e.g. tricosm {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}},
  hexacosm {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}.

**Novelty:** not known as far as the search reaches (Weilacher arXiv:2104.14646: Vizing-type bound, abelian groups, Problem 4
open and stronger; BKS: bipartite only; all 26 citers of BKS checked).

**Numerics (evidence only):** torus implementations of Lemma T (42 instances) and of Lemma T* with the transition systems of D′
and D″ (36 and 54 instances, all four cases), local gadget checks, all perfect; every negative control fails.

**Checks launched (2026-12-21 03:38 PT):**
- hostile audit D (bc-58f728db), writing `audit_hostile_D.md` and `code_hostile_D/`;
- blind reconstruction D (bc-10b05b70), level 1, from `blind_statements_D.md` (claims W1–W8), writing
  `blind_reconstruction_D.md` and `code_blind_D/`.

## Constructor E (two-ended groups, B's slab conjecture; 2026-12-21 03:49 PT)
`constructor_E.md` (md5 88ffea85…, 526 lines, v3 saved 03:49 PT) and `code_E/`, by bc-7815b580 (seventh pass, rank 4).
STATUS: PROVED.

**Claims** (Γ/Δ ≅ ℤ via π, Δ finite, S finite symmetric generating, P = {ℓ : the slab π^{-1}([1,ℓ]) of Cay(Γ,S) has a perfect
matching}):
- Theorem 9: (i) |⟨S∩Δ⟩| even ⇒ P = {1, 2, …}; (ii) |Δ| even and some π(s) even ⇒ P contains every ℓ ≥ ℓ* (explicit);
  (iii) |Δ| odd or every π(s) odd ⇒ P ⊆ 2ℤ. Hence gcd(P) = 1 iff |Δ| is even and some π(s) is even; this proves B's
  conjecture (Remark 4.4: non-bipartite with |Δ| even ⇒ gcd(P) = 1) in a sharper form.
- Corollary 10 (range one, π(S) ⊆ {−1,0,1}, S∩Δ ≠ ∅): for odd ℓ the slab has a perfect matching iff its components have even
  order.
- Corollary 11 (question (a) for two-ended groups): a Cayley graph of a two-ended group has an FIID perfect matching iff the
  group has no finite normal subgroup of odd order with quotient ℤ; the answer does not depend on S. (From Theorem 9, B's
  Propositions 4.1–4.3, Bowen–Kun–Sabok Theorem 1.4 and Scott–Wall.)
- Corollary 12: in the same cases, every free Borel action has a Borel perfect matching (marker sets; BKS Lemma 9.1(ii) in the
  level-parity case).

**Route:** the Gallai–Edmonds decomposition of a slab. Δ acts transitively on each level, so D, A, C are unions of levels, and
the D-components lie over sets of levels connected in the level graph Λ, with an odd "loop group" order h_J. An exact double
count on Λ bounds the exceptional levels of a slab without a perfect matching; a splitting lemma excludes long runs of
C-levels; and a long good interval would 2-colour Λ by D- and A-levels, which is impossible unless every π(s) is odd.

**Novelty:** no earlier proof found (BKS treat the bipartite case only; Weilacher covers abelian groups and some other cases;
Kastner–Lyons and Csóka–Lippner are non-amenable; Grebík–Rozhoň give the general LCL framework on oriented lines).

**Numerics (evidence only):** the counting identity checked exactly on 192 slabs without a perfect matching; the range-one
formula certified in both directions on 1950 slabs; all 918 random examples without level parity have a certified odd ℓ ∈ P
(least ≤ 17), none of the 258 level-parity examples has one; B's 360-example sample regenerated exactly, with gcd(P) = 1
exactly for the 276 examples without level parity (this explains B's 75 bipartite examples with gcd(P) = 1).

**Checks launched (2026-12-21 about 03:51 PT):**
- hostile audit E (bc-0825d6dc), writing `audit_hostile_E.md` and `code_hostile_E/`;
- blind reconstruction E (bc-d4712279), level 1, from `blind_statements_E.md` (claims X1–X5), writing
  `blind_reconstruction_E.md` and `code_blind_E/`.

## Hostile audit D (bc-58f728db; final 2026-12-21 04:33 PT)
`audit_hostile_D.md` (md5 80e8b7ea…, 425 lines) and `code_hostile_D/`, on `constructor_D.md` (md5 0cbd27ec…, version 03:27 PT).
The auditor did not read the blind files or constructor E; sources (CJMST arXiv:2009.06721, BKS arXiv:2106.01988, Weilacher
arXiv:2104.14646) were kept in /tmp.

**Verdicts:** no item is INVALID.
- Theorem A (S = {t^{±1}, e₁^{±1}} in both groups: a Borel perfect matching for every free Borel action, hence an FIID perfect matching):
  **VALID**, with Lemma T, the import of CJMST's asymptotic separation index and the FIID reduction all VALID.
- Theorems B, B″, Lemma 6.1, Theorems D, D′, D″, Corollaries D‴ and F (with Lemma F0 and the hexacosm remark), Lemmas T*, 6.2, 6.4:
  **VALID**.
- Corollaries C, C′: **VALID WITH FIXES** (wording); both are known (BKS Theorem 1.4; the standard coset lift) and credited as such.
- Proposition 6.3: valid within its stated model (fixed-pairing bridge gadgets, zone-fixed bridge phases); the conclusions drawn from it
  are overstated (Fixes 3, 4, 7).
- §8 sheet text: **VALID WITH FIXES** (Fixes 5–8); the auditor's accepted text is Item 11 of its file.

**Required fixes** (all minor, none touches a proof):
1. §2: Weilacher's Problem 4 asks whether the bound |S| + 1 is attained for a group that is not a finite extension of ℤ, not for χ′_B = |S|.
2. §6.3: "covered only by C′" → "covered by C′ but not by B or B″ (Corollary D‴ also covers it)".
3. §6.4: the model of Proposition 6.3 also allows unmatched a-edges inside a column.
4. §6.4: "two phases on a-columns do not suffice" holds "within the model of Proposition 6.3".
5. "the smallest example" → "a smallest example (|S| = 4)"; the 4-element sets tricosm {(e₁t³)^{±1}, (t⁴)^{±1}} and hexacosm
   {(e₁t³)^{±1}, (e₁t²)^{±1}} are covered by none of the results (generation checked exactly and by hand) and are listed as open.
6. §8: delete the clause about "the other eight groups" (sheet item (4)(a) already covers them); "remains open exactly" → "the results
   above leave exactly".
7. §8: Proposition 6.3 excludes two phases only within its model; O2 is a sufficient missing lemma, not a necessary one.
8. §8: the method note needs its hypothesis, that free Borel actions have Borel asymptotic separation index ≤ 1 (e.g. polycyclic
   groups, CJMST).
9. Cosmetic: in Theorem D″ case 4, the letter u denotes both a column index and a position.

**Novelty:** NEW AS FAR AS WE CAN TELL for Lemmas T, T*, Theorems A, B, B″, D, D′, D″ and Corollaries D‴, F; Corollaries C, C′ KNOWN.
Closest work found: Gao–Jackson–Krohne–Seward (arXiv:2401.13866, free ℤⁿ-actions), Weilacher's Theorem 2 (abelian groups), the
bipartite results of Bowen–Poulin–Zomback and Bowen–Weilacher; none covers a Cayley graph of the tricosm or hexacosm group. The
Cayley graphs are not bipartite (an odd relator of length 7 in the tricosm), so BKS does not apply directly.

**Numerics:** independent re-implementations of Lemma T (48 torus instances, 16,058 switches, 0 bad), Lemma T* with the D/D′/D″
gadgets (104 instances, 28,628 gadgets, 0 bad) and a gadget checker (27,372 gadgets, 0 bad), each with a failing negative control.
Evidence only; they say nothing about infinite orbits, Borelness or the separation index.

Fixes 1–9 sent to the constructor (bc-4d58070e) for version 2 (04:34 PT). Coordinator verdict after blind reconstruction D
(bc-10b05b70, running).

Constructor D version 2 (2026-12-21 04:38 PT): `constructor_D.md` md5 ce9c4ec8…, 895 lines (bc-4d58070e, 04:37 PT); it applies fixes 1–9 of
hostile audit D one by one (not the auditor's Item 11 text), and also lists the two open 4-element sets under O2. Version 1 is commit
dbfffe6d (md5 0cbd27ec…); diff: 34 insertions, 25 deletions. Confirmation requested from the hostile auditor (bc-58f728db).

Constructor D version 2 CONFIRMED by the hostile auditor (bc-58f728db) at 04:40 PT ("Confirmation of version 2" in `audit_hostile_D.md`,
now md5 c602d44c…, 447 lines): all nine fixes applied as specified (1, 2, 4, 6, 7, 8 verbatim), nothing else changed, no new mathematics,
and the resulting §8 sheet text is accepted. Optional and not applied: line 9 still reads "This version: 2026-12-21, 3:27 AM PST"; the
version-2 note at the top supersedes it. The coordinator verdict waits for blind reconstruction D (bc-10b05b70).

## Hostile audit E (bc-0825d6dc; final 2026-12-21 04:43 PT)
`audit_hostile_E.md` (md5 2eae3664…, 520 lines) and `code_hostile_E/` (written from scratch, with a different multiplication
convention), on `constructor_E.md` version 3 (md5 88ffea85…, 526 lines). The auditor did not read `blind_statements_E.md`, the blind
files, the seventh-pass candidate list or constructor D's files; the sources (BKS arXiv:2106.01988v2, Grebík–Rozhoň arXiv:2103.14112,
Weilacher arXiv:2104.14646v2) were kept in /tmp.

**Verdicts:** no item is INVALID.
- Theorem 9 (i), (ii), (iii), and "gcd(P) = 1 iff |Δ| is even and some π(s) is even": **VALID**; ℓ* is finite and well defined in every
  case. Lemmas 1–5, 7, 8, Gallai–Edmonds as used (Lovász–Plummer 3.2.1 (a), (e)) and (C1)–(C3) (re-derived by hand; (C3) is tight in
  1698 of 8214 certified slabs, so the budget 2σ_Q cannot be lowered): VALID.
- Corollary 10 (range one), both directions: **VALID** (the hypothesis S∩Δ ≠ ∅ is needed).
- Corollary 11: **VALID**, given B's Propositions 4.1–4.3 (verified with constructor B) and BKS Theorem 1.4, checked against the source.
  BKS Lemma 9.1(ii), the two-ended part of the BKS proof, was checked line by line: the statement is correct and the proof is correct
  after five minor repairs R1–R5 (audit §7.3).
- Corollary 12: **VALID WITH FIXES** (F2 wording, F3 citation). Given Corollary 11, it also follows from Grebík–Rozhoň Theorem 1.2
  (whose proofs the auditor did not check).

**Required fixes** (all minor; none changes a statement): F1 Lemma 2, "connected in Λ" means Λ[J] connected; F2 one sentence of the
proof of Corollary 12; F3 cite Kechris–Solecki–Todorcevic 1999, Prop. 4.2 for Borel maximal independent sets; F4 §9 item 6 points to
audit §7.3 instead of saying a cited proof was not checked; F5 the status line credits the abelian case to Weilacher (Israel J. Math.
2024, Theorem 2), as E's §8 already does.

**Novelty:** NEW AS FAR AS WE CAN TELL (seven web searches; BKS, GR and Weilacher read in the TeX source) for Theorem 9, Corollary 10,
and Corollary 11 for non-abelian groups with non-bipartite S. Known before: the bipartite case (BKS Theorem 1.4), abelian Δ × ℤ for
every S (Weilacher Theorem 2), the case where Cay(Δ, S∩Δ) is class 1 (Weilacher Corollary 2), |Δ| odd and D_∞ (BKS, B). Murray
arXiv:2612.10338 is bipartite only; Grebík–Rozhoň give a decision procedure per instance, not a criterion.

**Numerics (evidence only):** own blossom code with full certificates (perfect matchings, Tutte–Berge barriers, Gallai–Edmonds
witnesses per vertex), 2412 examples (|Δ| ∈ {2,4,6,8,12,24}, 19 groups, plus C₃, C₅, PSL(2,7)). Every one of the 2225 examples with
|Δ| even and without level parity has an odd ℓ ∈ P (least ≤ 17); none of the 107 level-parity and 80 |Δ|-odd examples has one;
Corollary 10 is exact on 16585 slabs.

The auditor's proposed sheet text is §11 of its file. Fixes F1–F5 sent to the constructor (bc-7815b580) for version 2 (04:46 PT).
Coordinator verdict after blind reconstruction E (bc-d4712279, running).

Constructor E version 2 of the audited text (04:49 PT): `constructor_E.md` "version 4", md5 49220995…, 530 lines (bc-7815b580, stamped
04:49 PT), applying F1–F5 of hostile audit E and nothing else, per the constructor (16 insertions, 12 deletions against version 3,
commit 0f659050). The optional Grebík–Rozhoň note of F4 was not added. Confirmation requested from the hostile auditor (bc-0825d6dc).

Constructor E version 4 CONFIRMED by the hostile auditor (bc-0825d6dc) at 04:51 PT (§12 "Confirmation of version 4" in
`audit_hostile_E.md`, now md5 e1b40ab2…): F1–F5 applied (F1, F5 and the F4 sentence verbatim; F2 keeps "⊆ Γ" for the same vertex set,
accepted; F3 relabels the citation in all three places), nothing else changed. Theorem 9 and Corollaries 10–12 are all VALID; novelty
NEW AS FAR AS WE CAN TELL. The coordinator verdict waits for blind reconstruction E (bc-d4712279).

## Blind reconstruction D (bc-10b05b70; final 2026-12-21 05:16 PT)
`blind_reconstruction_D.md` (md5 fbb94997…, 410 lines) and `code_blind_D/`. Level 1, from `blind_statements_D.md` (claims W1–W8).
Reading record: the brief, `targets/ROLES.md` and the N196 sheet; the directory `targets/fiid-matchings/` was listed (names only)
and no other file in it was opened; no planning file, STATE, PROGRESS or git history; one filename search in a tool-output folder
shared with other sessions, none of whose files was opened. Sources (BKS, Weilacher, CJMST, Conway–Rossetti) in /tmp only.

**Verdicts:** W1 (Theorem A) VALID; W2 (Theorem B) VALID, and in a stronger form (any S containing a translation); W3 (Theorem B″)
VALID; W4 (Corollaries C, C′, FIID only) VALID; W5 (Lemma 6.1) VALID; W6 (Corollary D‴, every S ∋ t^{±2}, so Theorems D, D′, D″)
VALID; W7 (Corollary F, automorphisms, including the non-existence statement in the hexacosm) VALID; W8 (novelty) VALID as far as
checked: none of W1–W7 found in print (Weilacher's Theorems 1–2, Proposition 1, Problem 4; BKS Theorem 1.4 and Question 1.5; the works
citing BKS); the all-odd case of W4 is immediate from BKS Theorem 1.4; Weilacher's Problem 4 (edge colourings) is not settled.

**Route:** the blind's own perfect-matching version of Weilacher's gluing lemma (asymptotic separation index ≤ 1 from CJMST Theorems
1.3 and 4.8(a), hypotheses checked), "vertical protocols" (a-columns matched in pairs at alternating levels, two phases) switched by
one b-rung per pair of columns below and above the finite set (Theorem V: a, b ∈ S with h(a) ≠ 0, b = (w,0)a^e, w ≠ 0, e even), and,
for t^{±2}, its Theorem W: ⟨t²⟩-columns with four classes and two- or three-rung gadgets through odd columns. The constructor's route
(switching lemma T on column systems, Lemma T* with four phases and bridge gadgets) has the same overall shape — the single import
CJMST and column pairing — while the gluing lemma, the switches and the gadgets are written independently. Its weakest points, by its
own account: the CJMST input, the adaptation of Weilacher's lemma (leftover vertices are matched inside their finite component, written
out in full), and the parity bookkeeping (checked by hand and by machine in 16 cases, both groups).

**Numerics (evidence only):** `verify_switch.py` builds the switched matchings for random finite sets (Theorem V, three exponents;
Theorem W, both directions and two gadget types) and checks them locally: ALL OK. An earlier harness bound error was found and fixed.

The stronger form of W2 has passed only this check and is not recorded.

## Coordinator verdict on constructor D (2026-12-21 05:18 PT)
**VERIFIED: Theorems A, B, B″, D, D′, D″ and Corollaries D‴, F** (Borel perfect matchings for every free Borel action, hence FIID
perfect matchings, for the tricosm and hexacosm groups with S = {t^{±1}, e₁^{±1}} and the generating sets listed); **Corollaries C, C′
VERIFIED and KNOWN** (BKS Theorem 1.4 plus the coset lift; credited as such); Lemma 6.1 VERIFIED. Hostile audit D: no item INVALID,
nine minor fixes, applied in version 2 and confirmed (04:40 PT). Blind reconstruction D: W1–W7 VALID with complete independent proofs,
W8 as far as checked. Both checks pass.
- Recorded on the N196 sheet as item (5), from constructor version 2's §8 as accepted by the auditor; Lemma 6.2 and Proposition 6.3
  (obstructions within a model) passed only the hostile audit and are not recorded. Novelty: new as far as we can tell (the Cayley
  graphs are not bipartite, so BKS Theorem 1.4 does not apply directly; Weilacher's Theorem 2 is for abelian groups); method credit:
  Weilacher's gluing lemma and the asymptotic separation index of Conley–Jackson–Marks–Seward–Tucker-Drob.
- Still open for these two groups: the generating sets of Lemma 6.1 not covered by Corollary F, e.g. tricosm
  {(e₁t³)^{±1}, (t⁴)^{±1}} and hexacosm {(e₁t³)^{±1}, (e₁t²)^{±1}} (|S| = 4).

## Blind reconstruction E, level 1 (bc-d4712279; final 2026-12-21 06:05 PT)
`blind_reconstruction_E.md` (md5 dc3885d4…, 518 lines) and `code_blind_E/`. Level 1, from `blind_statements_E.md` (claims X1–X5).
The blind did not read constructor E, the hostile audit or this file (reading record in its file).

**Verdicts:**
- X1(i), X1(iii) and the "only if" half of the gcd statement: VALID.
- X2 (Corollary 10): VALID. The blind's own proof (Theorem 4.10 with Lemma 4.11) also gives it for every ℓ, not only odd ℓ;
  this stronger form passed only this check and is not recorded.
- X1(ii): NOT RECONSTRUCTED in full. It is VALID when S ∩ Δ ≠ ∅ (this includes π(s) = 0), and when π(S) contains a positive
  even a and an odd b with gcd(a,b) = 1.
  - Reduction: X1(ii) is equivalent to Lemma O ("some odd slab has a perfect matching"), because 2π(s) ∈ P and P + P ⊆ P.
  - Mechanism when S ∩ Δ ≠ ∅: the Gallai–Edmonds sets are unions of levels, and a window/counting lemma on the level graph gives
    A = ∅.
  - Mechanism in the coprime case: a level cycle lifts to a Δ-invariant 2-factor of odd cycles, and contracting it gives a
    vertex-transitive graph.
  - Open case B′: S ∩ Δ = ∅, and no even element of π(S) is coprime to an odd one (e.g. π-values {3, 5, 30}). Clusters with one
    vertex per level could not be excluded there. Evidence: in 117 of 117 targeted case-B′ instances, 41 ∈ P.
- X3 (Corollary 11): NOT RECONSTRUCTED in full.
  - "Only if": VALID.
  - "If": VALID for Γ/Δ ≅ D_∞, for bipartite G (BKS Lemma 9.1(ii)) and for non-bipartite G whenever Lemma O holds. Open only for
    non-bipartite G with Γ non-abelian, in case B′. Abelian Γ is Weilacher's theorem (arXiv:2104.14646), as constructor E version 4
    already credits.
- X4 (Corollary 12): same status as X3, via Borel versions (Kechris–Solecki–Todorcevic).
- X5: X1(ii) is new as far as we can tell. X3 for non-bipartite G is new for non-abelian Γ and known for abelian Γ (Weilacher), so
  the brief's wording was too broad. This matches the hostile audit and version 4.

**Agreement:** no item INVALID in either check. The two checks agree on everything the blind reconstructed. The only gap is the
blind's case B′ of X1(ii), where the constructor's counting argument (Lemmas 5–8 and Steps 1–4 of Theorem 9(ii)) passed the hostile
audit only.

**Level 2 launched 06:08 PT:** the brief `blind_statements_E2.md` gives the statements, without proofs, of constructor E's Lemmas
1–8 and Steps 1–4 of Theorem 9(ii). It was sent to the same blind (bc-d4712279), which writes `blind_reconstruction_E2.md`. The
coordinator verdict on constructor E waits for level 2. If level 2 does not close case B′, only the parts both checks pass will be
recorded.

## Blind reconstruction E, level 2 (bc-d4712279; final 2026-12-21 06:21 PT)
`blind_reconstruction_E2.md` (md5 63679444…, 248 lines), with `code_blind_E/check_ge_l2.py` and `code_blind_E/check_lemmas_l2.py`. The
brief `blind_statements_E2.md` gave the statements, without proofs, of constructor E's Lemmas 1–8 (as L1–L8) and of Steps 1–4 of
Theorem 9(ii). At level 2 the blind opened only the brief, its own level-1 file and code, and the claims section of the level-1 brief.
It did not open constructor E, the hostile audit, this file, STATE, PROGRESS or the git history (reading record in its file).

**Verdicts:**
- L1–L8, Steps 1–4 and [ℓ*, ∞) ⊆ P: VALID, with the blind's own proofs.
  - L5 (splitting) is the step its level-1 file lacked; the proof uses Tutte–Berge and a level translation.
  - L6 and L7 are proved by double counting and by subadditivity.
- X1(ii) (Theorem 9(ii)): **VALID in full, including case B′**. In case B′, S∩Δ = ∅ and the step S₀ = ∅ of Step 4 uses only that
  π(S) contains an even number (L8(b)), never coprimality. Clusters with one vertex per level are handled by L5 and the counting
  bound (C3).
- The gcd statement, both directions: VALID.
- X3 (Corollary 11) and X4 (Corollary 12): **VALID in full**. The bipartite sub-case (every π(s) odd) cites BKS Lemma 9.1(ii), as
  constructor E does; the hostile audit checked that proof line by line (audit §7.3).
- X5 is unchanged from level 1: new as far as we can tell, except abelian Γ (Weilacher) and the bipartite case (BKS).

**Numerics (evidence only):**
- `check_ge_l2.py`: 302 instances, 15 of them in case B′, and 1033 slabs without a perfect matching. It checks the
  Gallai–Edmonds structure L3(a)–(d), the double count behind (C1), the budget 2σ_Q and L5, with 0 violations.
- `check_lemmas_l2.py`: 268 sets Q and 15083 sets J, checking L7, L8 and the progression claim of Step 1, with 0 violations.

**Weakest points, by its own account:**
- L5, on which case B′ hinges; it was checked twice by hand and the numerics agree;
- the BKS citation in the bipartite sub-case;
- standard results cited rather than reproved: Gallai–Edmonds, Tutte–Berge, Scott–Wall and Kechris–Solecki–Todorcevic;
- ℓ* is astronomically large, so the numerics test the lemmas and not the conclusion near ℓ*.

## Coordinator verdict on constructor E (2026-12-21 06:32 PT)
**VERIFIED: Theorem 9 (i)–(iii) and the gcd criterion, Corollary 10 (range one), Corollary 11 (question (a) for two-ended groups:
an FIID perfect matching iff Γ is not Z ⋉ Δ with |Δ| odd, for every S) and Corollary 12 (Borel version).**

**Hostile audit E:** no item INVALID; fixes F1–F5 applied in version 4 (md5 49220995…) and confirmed at 04:51 PT.

**Blind reconstruction E:**
- Level 1 gave X1(i), X1(iii), X2 and the "only if" halves VALID, and X1(ii) VALID outside case B′.
- Level 2 gave everything VALID in full, including case B′. Its own proofs cover every step except the bipartite sub-case of
  Corollaries 11–12, where both the constructor and the blind cite BKS Lemma 9.1(ii), checked line by line by the hostile auditor.

Both checks pass.

**Recorded on the N196 sheet as item (6):**
- Statements (a)–(e), following the hostile auditor's accepted text (§11 of its file) and version 4.
- The header and the Answer box now say that two-ended groups are settled.
- The "complete characterisation for two-ended groups" was removed from "Still open".
- Credit: new as far as we can tell for non-abelian Γ with non-bipartite Cayley graphs. Credited as known before: BKS (bipartite
  case), Weilacher Thm 2 (abelian case) and Cor. 2 (class-1 part in Δ), and Grebík–Rozhoň (the Borel statement also follows from
  the FIID one through their theorem).

**Not recorded** (passed only one check): the blind's stronger form of X2 (all ℓ, not only odd ℓ) and the constructor's numerics.
