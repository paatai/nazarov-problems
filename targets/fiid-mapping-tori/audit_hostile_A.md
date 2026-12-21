Curated by Paata Ivanisvili

# Hostile audit A — `targets/fiid-mapping-tori/constructor_A.md` (N196: finite-order mapping tori Zⁿ ⋊_ρ Z, det(I − ρ) odd)

Version audited: `constructor_A.md`, md5 75265e9d2a0b7f27fcc5322e5562fe80, 768 lines ("This version: 2026-12-21,
7:25 AM PST"), and its code `targets/fiid-mapping-tori/code_A/` (common.py, group_facts.py, gadget_check.py, coverage.py,
torus_TQ.py, logs/).

Started 2026-12-21 07:27 AM PST (Pacific time). My code is in `targets/fiid-mapping-tori/code_audit_A/`; it is written
from scratch and imports nothing from `code_A/`.

## Status

FINAL (2026-12-21 08:43 AM PST).

## Overall verdict

**VALID WITH FIXES.**

The mathematics of the file is correct. Lemma TQ (checked line by line, including every place where constructor D's
pairs of columns became groups), Theorems 1 and 2, Corollary 1a (its constants are valid), Proposition P, the failure of
the plan's route (2) as stated, Corollary 3, Lemma 4, Lemma 7.3(b) and the literal statements of Examples 7.3(a)–(c) all
hold. The imported theorems of CJMST and BKS are quoted verbatim and their hypotheses hold. My independent
re-implementation (exact integer arithmetic; a torus harness of my own that also runs skewed gadgets, both cases of
Theorem 2, and groups that switch in both orientations inside one buffer component; three negative controls) found no
failure of the construction.

What fails is the placement of the results against the rest of the sheet, on which the proposed sheet text (§11) relies:

1. Corollary 3, proposed as (N)(b), is literally the case T = S_odd, A = 1 of the sheet's existing item (4)(b). It adds
   nothing to the sheet, and its n = 2 example {(e₁t³)^{±1}, (t³)^{±1}, (t⁴)^{±1}} was already covered by (4)(b), and by
   (4)(a) applied to ⟨e₁t³, t³⟩.
2. The (N)(c) example {(e₁t³)^{±1}, (t⁴)^{±1}, (e₃t⁴)^{±1}} for Φ₃ ⊕ Φ₆ (and the same set for Φ₃ ⊕ Φ₁₂, Φ₃ ⊕ Φ₃),
   called "uncovered" in ledger E and listed as open by the proposed "Still open" text, is covered by (4)(b) with
   T = {(t⁴)^{±1}, (e₃t⁴)^{±1}}.
3. Hence the proposed "Still open" change ("… and those of (N)(c)") is false: the class of (N)(c), like that of (5)(d),
   contains many generating sets that existing sheet items cover through a subset T ⊆ S.
4. One sentence of the proposed "Proof in brief" ("these two gadgets have opposite parities") is false when k is odd.

These are errors in the text, not in a theorem; fixes F1–F4 below repair them. I supply a replacement uncovered example
for Φ₃ ⊕ Φ₆, {(t⁵)^{±1}, (e₃t⁶)^{±1}, (e₁t⁸)^{±1}}, proved by hand and by exact computation; I prove that 8 is the least
possible maximal |t-exponent| of an uncovered six-element generating set of that group; and I give corrected sheet text.

## Reading record

Read in full: `targets/ROLES.md`; `constructor_A.md` (all 768 lines; §4–§7 and §10–§11 twice); `code_A/*.py` and
`code_A/logs/*`; the N196 sheet `problems/N196-*/problem.tex` (whole file, in particular items (4)–(5), "Proof in
brief", "Credit", "Still open"); `targets/fiid-matchings/constructor_D.md` (§3, §4.1–4.5 Lemma T and Lemma T\*, §5
Theorem A, §6.1–6.5, and its ledger line O2); `targets/fiid-matchings/audit_hostile_D.md`; in
`targets/fiid-matchings/AUDIT.md` the sections on constructors C and D (constructor C, blind C, verdict C, constructor
D, hostile audit D, blind reconstruction D, coordinator verdict D); `targets/fiid-mapping-tori/AUDIT.md` (the
coordinator's summary of constructor A; read once at the start and not re-opened afterwards);
`targets/NINTH_PASS_CANDIDATES.md` only §4 and the "Rejected" list.

Not read (forbidden): `targets/fiid-mapping-tori/blind_statements_A.md` (present at the start),
`blind_reconstruction_A.md` and `code_blind_A/` (both appeared during the audit); none of them was opened, nor any other
`blind_*` file of this target. No other part of `NINTH_PASS_CANDIDATES.md` was opened.

Third-party texts (BKS arXiv:2106.01988, CJMST arXiv:2009.06721, Weilacher arXiv:2104.14646, search results and web
pages) are kept in `/tmp/audA/` only.

## Verdict table (every ledger claim)

| id | claim | verdict | exact failing step, or what was checked |
|---|---|---|---|
| G | Lemma 2.1 | VALID | All items re-derived (below) and checked on 28 matrices satisfying (R) and 6 that do not. Cosmetic: §1 step 7 (line 66) says "Lemma 2.1(d) makes the set finite"; the set {(ρ^iΔ,0)} is finite because ρ^k = I. |
| I1 | asi ≤ 1 by CJMST; partition A ⊔ B | VALID | CJMST Theorems 1.3, 4.8(a), 6.4, Lemma 3.1(2′), Definition 3.2 quoted verbatim (section "External theorems"); hypotheses hold for Γ_ρ ⊳ Zⁿ × {0} ⊳ 1; the passage to the partition is correct. |
| FR | Borel-matchable ⇒ FIID | VALID | As in sheet item (5) and constructor D §3.2. |
| TQ | Lemma TQ | VALID | Claims 1–4 and §4.4 items 1–7 checked with c = D, R = 4D + ℓ + 2, N = 2R + 2; each of the 11 places where pairs became groups holds (list below). Independent torus test: 0 failures in 104 valid instances. |
| 1 | Theorem 1 | VALID | Columns, formula (E), corners, (HQ)(a), gadgets G⁰_j, G¹_j, types j mod 2, window ℓ = k + 1 + \|m′\| for both signs of m′. 6,112 gadgets checked exactly, 0 failures. |
| 1a | Corollary 1a | VALID | The constants are valid. The table's "D" is the word bound 2⌊k/2⌋ + 4 (disclosed at line 420). Exact maximal S-length: 8 for comp(Φ₅) (as in the table) and 8 for comp(Φ₁₂) (table: 16). Ledger line 25 says "D = 16" (remark R1). |
| 2 | Theorem 2 | VALID | Case P (pairs, D = 1, ℓ = 2, the b-edge may point either way) and case Q (groups of four, ℓ = k + 1). 14,082 gadgets checked exactly, 0 failures. |
| P | Proposition P | VALID | (a) presumes that χ = h mod 2 is the only homomorphism onto Z/2 ("up to inversion the only element of S with χ = 1"). That holds under (R), which holds in the application (comp(Φ₁₂)); the proposition is stated for every ρ of finite order (remark R2). |
| PR | route (2) fails as stated | VALID | D's (H2\*)(b) asks one transition system to serve (P,Q) and (Q,P); the labels are computed from the pairing; in my torus runs 16,082 groups switched in both orientations inside one buffer component. |
| 3 | Corollary 3 | VALID as mathematics; WRONG as positioned | It is the case T = S_odd, A = 1, f = h mod 2 of sheet item (4)(b) (for a torsion-free K, "not virtually cyclic" means "not cyclic"). §7.1 (lines 524–526) says the n = 2 example "is not covered by (5)(a)–(c) or by the t^{±2} and exponent-±2 statements of (5)(b)". True, but (4)(b) with the same T and (4)(a) on ⟨e₁t³, t³⟩ (dim_{F₂}H₁ = 2) already cover it. Ledger "3", the STATUS lines 5–7 and §9's verdict present it as an extension. Fix F3. |
| 4 | Lemma 4 | VALID (as stated) | The statement is relative to Theorems 1, 2 and Corollary 3 only. Cross-checked on 818 random generating sets, with agreement on all of them. The class in (b) is not what the sheet leaves open (F2). |
| E | Examples §7.3 | 7.3(a) VALID; 7.3(b) VALID; 7.3(c): statement VALID, ledger wording FALSE | 7.3(c) proves "covered by none of Theorem 1, Theorem 2 and Corollary 3", which is true. But ledger line 31 says the set "is uncovered", and §11 makes it the example of (N)(c), which it lists as open. Failing step: T = {(t⁴)^{±1}, (e₃t⁴)^{±1}} ⊆ S generates K = (Z[ρ⁴]e₃ × {0}) ⋊ ⟨t⁴⟩ ≅ Z² ⋊ Z. K is not virtually cyclic, and f = (h/4) mod 2 is a homomorphism K → Z/2 with f ≡ 1 on T. So sheet item (4)(b) applies, for all three block sums. Fix F1. |
| N1 | exact computer checks | CONFIRMED independently | `code_audit_A/check_facts.py`: (R) and Lemma 2.1 for 34 matrices; 6,112 + 14,082 gadgets; J_e table; exact D. `coverage_audit.py`: 13 of 13 indices. 0 failures. |
| N2 | torus test of Lemma TQ | CONFIRMED independently | `code_audit_A/torus_tq.py`, my own harness: 96 instances in 8 configurations plus a 12-instance rerun. 0 failures of the construction; 4 instances were invalid for the harness (wrap-around) and were re-run at a larger height. Three negative controls. |
| L | novelty | PARTLY AGREE | TQ, Theorems 1 and 2, Corollary 1a (n ≥ 4) and Proposition P: agree, NEW AS FAR AS WE CAN TELL. Corollary 3: KNOWN, in a stronger sense than the file says, since it is already on the sheet as (4)(b) with T = S_odd. |
| §11 | proposed sheet text | NOT ACCEPTABLE AS PROPOSED | (N)(b) is presented as new (F3). The (N)(c) example is covered by (4)(b) (F1). The "Still open" change is false (F2). The Proof-in-brief parity sentence is false for odd k (F4). Corrected text at the end of this file. |

## Required fixes

**F1 (ledger E, §7.3(c), §11 (N)(c)).** The set {(e₁t³)^{±1}, (t⁴)^{±1}, (e₃t⁴)^{±1}} (Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂, Φ₃ ⊕ Φ₃) is
covered by sheet item (4)(b) with T = {(t⁴)^{±1}, (e₃t⁴)^{±1}}, A = 1, f = (h/4) mod 2 (proof in "Coverage relative to
the whole sheet"). In ledger E and §7.3(c), replace "uncovered" by "covered by none of Theorems 1, 2 and Corollary 3
(but covered by sheet item (4)(b))". In the sheet text, either use it only as an illustration of covering through a
subset, or replace it as the uncovered example by {(t⁵)^{±1}, (e₃t⁶)^{±1}, (e₁t⁸)^{±1}}, which generates Γ and is covered
by nothing on the sheet (hand proof below; also by exact computation).

**F2 (§11 "Still open").** The proposed replacement ("… that (N)(b) does not cover, and those of (N)(c)") is false. The
class of (N)(c), and that of (5)(d), contains generating sets that are covered through a subset T ⊆ S by (4)(a), by
(4)(b), by (5)(b) applied to a subgroup ⟨T⟩ that is a tricosm or hexacosm group, or by (N)(a) applied to a subgroup ⟨T⟩
of rank ≥ 4. Examples: the 7.3(c) set; the constructor's own n = 2 example; both examples of constructor D's O2 (R8).
Among random generating sets left over by Theorems 1, 2 and Corollary 3, existing items cover 37 of 56 (tricosm), 29 of 38
(hexacosm), 18 of 57 (comp(Φ₅); 9 more only through (N)(a) on a rank-4 subgroup), 24 of 41 (comp(Φ₁₂)) and 19 of 19
(Φ₃ ⊕ Φ₆). Replace the change by the precise wording in the accepted text below. That wording names the criterion
(nothing applies to S or to the subgroup generated by any subset of S) and gives concrete examples. Add to (N)(c) the
sentence that every non-cyclic ⟨T⟩ has dim_{F₂}H₁ ≥ 2 or is again of type (N), and that the items applied to ⟨T⟩ pass
to S.

**F3 ((N)(b), "Credit", ledger 3 and L, STATUS lines 5–7, §7.1, §9).** State (N)(b) as the case T = S_odd of (4)(b), not
as a new item that "extends (5)(c)". In the sheet text, delete the sentence "For n = 2 this extends (5)(c): it covers, for
instance, {(e₁t³)^{±1}, (t³)^{±1}, (t⁴)^{±1}} …, a generating set of the class of (5)(d)", or say that (4)(b) (with the
same T) and (4)(a) (on ⟨e₁t³, t³⟩) already cover this set. Credit: "(b) is the case T = S_odd of (4)(b)". Novelty: KNOWN,
already on the sheet.

**F4 (§11 "Proof in brief").** "At positions in kZ … and at positions in 1 + kZ …; these two gadgets have opposite
parities" is false for odd k. For comp(Φ₅), the positions 5 ∈ 5Z and 1 ∈ 1 + 5Z are both odd, and the holes of a gadget
at position j have the parity of j. The proof (§5.1, lines 388–389) correctly uses the gadgets at j ∈ kZ and at j + 1. Replace
the sentence by: "All four holes of such a gadget have the parity of j, because h(b) is even, so the gadgets at a position
j ∈ kZ and at j + 1 have opposite parities, and every window of k + 1 + |h(b)| positions contains both."

## Optional remarks

* **R1** (ledger 1a, table of §5.2). Write "D ≤ 16" for comp(Φ₁₂). The exact value 8 (breadth-first search in Γ) allows
  c = 8, R = 47, N = 96 instead of 16, 79, 160. For comp(Φ₅) the table value 8 is exact.
* **R2** (Proposition P(a)). Add "(R)", or "χ = h mod 2", to the hypothesis: without (R) a homomorphism χ′ onto Z/2 with
  χ′(e) = 1 may exist, and then e could serve as the element of (H1).
* **R3** (§1 step 7, line 66). The finiteness of {(ρ^iΔ,0)} comes from ρ^k = I, not from Lemma 2.1(d).
* **R4** (§9). Weilacher's Theorem 1 assumes Borel asymptotic separation index 1 for the action (and no generator of odd
  order), not "groups of polynomial growth"; polynomial growth is the main source of examples, through CJMST.
* **R5** (§11 Proof in brief). "Pairs of cosets alone do not suffice" is true only as "pairs of cosets with switch edges,
  as in (5), do not suffice in general". Pairs do work whenever J_e contains an odd number (§1 step 6 of the file).
* **R6** (§8, the constructor's torus test). It reports 2,112 switches with N below and 2,112 with F below, but not
  whether one group met both orientations inside one buffer component. That is the case that defeats route (2), and the
  one Lemma TQ must handle. My harness counts it: 15,378 + 704 such groups, 0 failures.
* **R7** (§11 (N) preamble). "no eigenvalue 1" is implied by "det(I − ρ) odd"; harmless.
* **R8** (outside this file; pre-existing imprecision of the current sheet). "Still open: … the generating sets of the
  tricosm and hexacosm groups in (5)(d)" includes sets that existing items cover through a subset. Examples:
  constructor A's {(e₁t³)^{±1}, (t³)^{±1}, (t⁴)^{±1}}, and both examples of constructor D's missing lemma O2
  (`targets/fiid-matchings/constructor_D.md`, ledger line 34). For the tricosm example
  S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}}, take T = {(t⁴)^{±1}, (e₁t⁴)^{±1}}: then K = ⟨t⁴, e₁⟩ = Z² ⋊_{ρ⁴} ⟨t⁴⟩ is a
  tricosm group (ρ⁴ = ρ), not virtually cyclic, and f = (h/4) mod 2 is ≡ 1 on T, so (4)(b) applies. For the hexacosm
  example S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}, take T = {(t⁴)^{±1}, (e₁t²)^{±1}}: then d = 2, and σ = ρ² is the
  sheet's tricosm matrix. Since I + ρ² is unimodular, t⁴(e₁t²)^{−2} = (−(I + ρ²)e₁, 0) generates M = Z² as a
  Z[σ]-module, so K = Z² ⋊ ⟨e₁t²⟩ is a tricosm group. In K, e₁t² has relative t-exponent 1 and t⁴ has relative
  t-exponent 2, so the first clauses of (5)(b) (a = e₁t², b = t⁴ ∉ ⟨a⟩) and its exponent-2 clause apply, and S is
  Borel-matchable. My `coverage` function confirms both, with the sheet's matrices; it finds nothing for the two (5)(d)
  examples of the sheet. The accepted text below repairs the "Still open" sentence for (5)(d) as well.
* **R9** (Φ₃ ⊕ Φ₁₂). By computer search, the least maximal |t-exponent| of an uncovered six-element generating set is 6,
  for example {(t⁴)^{±1}, (e₄t⁵)^{±1}, ((e₂ + e₄)t⁶)^{±1}}, where one pair generates a rank-4 group of type (N) to which
  nothing applies. Not hand-checked; not proposed for the sheet.

## Detailed checks

### G — Lemma 2.1

det(I − ρ) is the product of the values Φ_m(1) over the cyclotomic factors Φ_m of the characteristic polynomial. These
values are Φ₁(1) = 0, Φ_{p^a}(1) = p for prime powers, and Φ_m(1) = 1 when m has two distinct prime factors. So
det(I − ρ) is odd iff no factor is Φ₁ or Φ_{2^a} (a ≥ 1), i.e. iff ±1 is not an eigenvalue (the real roots of unity are
the roots of Φ₁ and Φ₂). Hence n is even, and U, ρU are independent for every U ≠ 0, because ρU = λU with λ real is
excluded. H₁(Γ_ρ) = Z ⊕ Zⁿ/(ρ − I)Zⁿ, so dim_{F₂}H₁(Γ_ρ;F₂) = 1 + n − rank_{F₂}(ρ − I), which equals 1 iff det(ρ − I) is
odd; then χ = h mod 2 is the only homomorphism onto Z/2. Σ_{j<k} ρ^j = 0 (ρ^k = I, no eigenvalue 1), so (w,1)^k = t^k.
Formula (F1) and torsion-freeness are immediate. `check_facts.log` confirms (R) ⟺ dim H₁(F₂) = 1 on 28 matrices
satisfying (R) (13 companion matrices, 8 block sums, 7 conjugates by random unimodular P). It also shows the failure on 6
controls (Φ₄, Φ₈, Φ₁₆, Φ₂ ⊕ Φ₃, Φ₁ ⊕ Φ₃, Φ₄ ⊕ Φ₃); for the two controls with a real eigenvalue, the sampled
independence of U, ρU also fails. VALID (cosmetic R3).

### I1 and FR

See "External theorems checked against the sources" below. VALID. FR is stated in sheet item (5) ("apply this to the free
part of the Bernoulli shift") and proved in constructor D §3.2. VALID.

### Lemma TQ — every place where pairs became groups

Constants: c = D, R = 4D + ℓ + 2, N = 2R + 2. Each replacement of D's pair by a group was checked:

1. (HQ)(a): the points of a group at one position are within distance D. Since δ (the distance to A) is 1-Lipschitz,
   δ_max(j) − δ_min(j) ≤ D over a group.
2. Labels are computed from δ_min and δ_max over the group. Claim 3(a): if j is N then δ_max(j) ≤ c + D < R + 1 − c,
   because R ≥ 2c + D + 1 = 3D + 1; and j ± 1 is not F, because δ_max(j ± 1) ≤ c + D + 1 < R + 1 − c ⟺ R > 3D.
3. Claim 3(b) (the constructor's §10 item 1): at an M position every point of the group lies in the buffer component C.
   A geodesic of length ≤ D from a point with δ ∈ [c + 1, R − c] stays in δ ∈ [c + 1 − D, R − c + D] = [1, R], i.e. in
   Buf, and Buf-adjacent points lie in one component. Holds with c = D exactly.
4. Claim 3(c): at an M position the neighbours y_κ(j ± 1) have δ ∈ [c, R − c + 1] ⊆ [1, R], hence lie in C.
5. Claim 4: an M-run between an N position α − 1 and an F position β + 1 (or the reverse) has length
   β − α + 1 ≥ R − 2c − 2D = ℓ + 2, so the window I = [α + 1, α + ℓ] lies in [α + 1, β − 1].
6. Gadgets: one hole per column, holes s_κ ∈ I at positions that may differ from column to column (by m′ in Theorem 1),
   all of the type π demanded relative to the base point b_C.
7. §4.4 items 1–2: on each column the ph_lo-rung below the hole is {y(s − 2), y(s − 1)} and the ph_hi-rung above is
   {y(s + 1), y(s + 2)}, both inside [α − 1, β + 1] (s − 2 ≥ α − 1, s + 2 ≤ β + 1), so the hole is the only unmatched
   point between the two phases.
8. Positions α − 1 and β + 1 carry labels N or F computed per group, so every column of the group gets the same phase
   there (λ = p at N, q at F). A point y_κ(α − 1) next to an M point has δ ∈ [c, R − c + 1] ⊆ [1, R], hence is in C;
   it cannot lie in A or B_far.
9. §4.4 item 3: adjacent N/F positions carry the same label (Claim 3(a)), hence the same phase.
10. §4.4 items 4–5: points of A get p_K and points of B_far get q_L. No conflict: an A point at position j makes j an N
    position (δ_min = 0), and a B_far point cannot occur at an N position (δ_max ≤ c + D < R + 1).
11. Transport: the partition of columns into groups is not invariant under left multiplication, so each C uses its own
    base point b_C and φ_{b_C}. Different buffer components interact only through the phases p_K and q_L, which are
    defined intrinsically. The gadget type is π = π_{b_C}(ph_lo), the parity relative to b_C (the constructor's §10 item
    5); my third negative control uses the absolute parity and breaks the matching.

VALID.

### Theorem 1 and Corollary 1a

Normalisation a = (w,1). Each coset of ⟨a⟩ contains exactly one element of t-exponent 0, so the columns are
κ_v = (v,0)⟨a⟩. (E) follows from Lemma 2.1(e). U ≠ 0 because b ∉ ⟨a⟩. Λ = ZU + ZρU is free of rank 2 by Lemma 2.1(c),
and the corners partition the columns (line 371). (HQ)(a) holds with the finite set F (ρ^k = I).

For j ∈ kZ (ρ^j = I), G⁰_j has holes y_c(j), y_{c+U}(j + m′), y_{c+ρU}(j), y_{c+ρU+U}(j + m′), matched by two b-edges.
For j ∈ 1 + kZ (ρ^j = ρ), G¹_j is the same with U and ρU exchanged in the partner relation. All holes have χ = j mod 2
because m′ is even.

Window: with c₀ = α₀ (m′ ≥ 0) or c₀ = α₀ + |m′| (m′ < 0), the positions c₀, …, c₀ + k and c₀ + m′, …, c₀ + k + m′ lie
in [α₀, α₀ + ℓ − 1], ℓ = k + 1 + |m′|; checked for both signs. G⁰_j and G¹_{j+1} then have types j and j + 1 mod 2.

`check_facts.py` verified 6,112 gadgets with 0 failures. The data were random a = (w,±1) (replaced by a^{−1} when
h(a) = −1, as S is symmetric) and b = (u,m′) with m′ ∈ {−6, −4, …, 6}, at several corners and heights, on all 28 (R) matrices; the checks were edges, one hole per column,
perfect matching of the holes, types, and windows. Control: with windows of ℓ − 1 = k + |m′| positions, some window lacks a type
in all 12 instances for every odd k, and in none for even k. So ℓ cannot be lowered by one in general, and the pairing
"j and j + 1" is essential for odd k; this is the point of F4. VALID.

Corollary 1a: generation by t^i(e,0)t^{−i} = (ρ^ie,0). The words of line 412 with |i| ≤ ⌊k/2⌋ give
D ≤ 2⌊k/2⌋ + 4, which is 8 for k = 5 and 16 for k = 12. Exact maximal S-lengths over F by breadth-first search in Γ: 8 for
comp(Φ₅) (the table's value; ball of 6,027 elements) and 8 for comp(Φ₁₂) (table: 16; ball of 5,739 elements). Any
D′ ≥ D works, as line 420 says, so the table is valid (R1). The last column ("pairs suffice" for comp(Φ₅),
J_{e₁} = 5Z; "no" for comp(Φ₁₂), J_{e₁} = 6Z) agrees with my J_e table. VALID.

### Theorem 2

Columns κ_{x,r}, 0 ≤ r < m (h(ga^j) = h(g) + jm, m ≥ 1 odd). (E₂) y_{x,r}(j)·b = y_{x+ρ^{r+jm}u, r}(j) follows from
(x,r)(z,0) = (x + ρ^r z, r) and a^j(u,0) = (ρ^{jm}u,0)a^j. The type is χ(y_{x,r}(j)) = r + jm ≡ r + j.

Dichotomy: if u and ρ^m u are dependent, then ρ^m u = λu with λ rational, and λ = ±1 since ρ^m has finite order.

Case P: ρ^{r+jm}u = ε^j ρ^r u. The pairs {κ_{x,r}, κ_{x+d_r,r}}, x ∈ T_r, partition the columns.
y_{x,r}(j)^{−1}y_{x+d_r,r}(j) = (ρ^{−r−jm}d_r, 0) = (ε^j u, 0) = b^{ε^j}, so D = 1, and at every position a b-edge joins
the pair in one direction or the other: a gadget of type r + j, ℓ = 2.

Case Q: Δ₀ = ρ^r u and Δ₁ = ρ^{r+m}u are independent; ρ^{r+jm}u = Δ₀ for j ∈ kZ and Δ₁ for j ∈ 1 + kZ; all holes are at
position j; ℓ = k + 1.

`check_facts.py`: 14,082 gadgets over the 28 matrices, with m ∈ {1, 3, 5, 7, 9, −3, −5} and random translations, both
cases occurring, 0 failures. VALID.

### Proposition P and route (2)

For S = {t^{±1}, e^{±1}}, the edges between distinct t-columns are the e^{±1}-edges (v,j)–(v ± ρ^j e, j), at equal
heights. If κ_v and κ_{v′} are joined at heights j and j′, then ρ^{j−j′}e = ±e, so j − j′ ∈ J_e. Correct.

(a) is correct under (R) (R2). (b) is correct: for the rung phases R₀ and R₁ every column is active, a gadget is a switch
edge with s ≡ s′ ≡ π_κ(M), and D's (H2\*)(b) (constructor_D.md §4.5, read at the start of this audit) asks one
transition system to contain gadgets for both (R₀,R₁) and (R₁,R₀).

For comp(Φ_m) with 4 | m, the relation ρ^j e = ±e forces ζ^j = ±1, i.e. j ∈ (m/2)Z. My table (the 30 values
3 ≤ m ≤ 60 with φ(m) ≤ 16) shows J_e ⊆ 2Z exactly for the m divisible by 4 (4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 48,
60); the cases m = 2^a violate (R) and are correctly not listed by the file.

Route (2): the file claims only failure "as stated". Agreed. (H2\*)(b) forces one pairing to serve both orientations. The
orientation of an M-run (N below or F below) is determined by labels that are computed from the pairing, so an
orientation-dependent pairing is circular. And both orientations do occur for one group inside one component: in my torus
runs, 15,378 + 704 groups switched in both orientations inside one buffer component. VALID.

### Corollary 3 and sheet item (4)(b)

The proof is correct: BKS Theorem 1.4 is quoted verbatim; Cay(H, S_odd) is bipartite via h mod 2; a torsion-free group
of the form Z ⋉ Δ with Δ finite is cyclic; the coset lift is as in D's Corollary C′.

But sheet item (4)(b) (problem.tex lines 116–118) reads: "Let K = ⟨T⟩ be infinite, amenable and not virtually cyclic, let
A ≤ K be a finite subgroup of odd order generated by T ∩ A (not necessarily normal), and let f: K → Z/2 be a homomorphism
with f ≡ 1 on T ∖ A. Then Cay(K,T), and hence every Cay(Γ,S) with S ⊇ T, has an FIID perfect matching." Take T = S_odd,
A = {1} (T ∩ A = ∅ generates {1}) and f = h mod 2. K = ⟨S_odd⟩ is amenable (Γ_ρ is polycyclic) and torsion-free, and a
torsion-free virtually cyclic group is trivial or infinite cyclic. So "⟨S_odd⟩ not cyclic" is exactly the hypothesis of
(4)(b), and Corollary 3 is the case T = S_odd of (4)(b), as (5)(c) already was (the sheet's Proof in brief says "(c) is
[BKS, Theorem 1.4] for the subgroup generated by the odd elements … with the coset lift").

The n = 2 example of §7.1: T = S_odd = {(e₁t³)^{±1}, (t³)^{±1}} generates K = ⟨e₁, t³⟩. That is Z² in the tricosm group
(ρ³ = I) and the Klein-bottle group Ze₁ ⋊ ⟨t³⟩ in the hexacosm group (ρ³ = −I). Both have dim_{F₂}H₁(K;F₂) = 2. So
(4)(a) on K and (4)(b) with this T both cover S (confirmed by `coverage_audit.log` §2). Fix F3.

### Lemma 4 and §7.3

Lemma 4(a), (b): VALID as stated (the case analysis (1)–(3) is complete). Lemma 4(b) agrees with a direct check on 818
random generating sets: 186 tricosm, 161 hexacosm, 202 comp(Φ₅), 188 comp(Φ₁₂), 81 Φ₃ ⊕ Φ₆.

7.3(a): VALID ((et³)^{−1}(et⁴) = t, (et³)t^{−3} = e). The other 4-element examples are confirmed by exact index
computation. 13 of 13 indices of ⟨e₁t³, t⁴⟩ agree, including the hand-checked index 9 for comp(Φ₁₂), and
{(t³)^{±1}, (e₁t⁴)^{±1}} generates for comp(Φ₅), comp(Φ₇), comp(Φ₁₀), comp(Φ₁₄), comp(Φ₁₈) and comp(Φ₂₀) (index 1, my
extra run at 08:40 AM PST). Every generating set {x^{±1}, y^{±1}} with |h(x)| = 3 and |h(y)| = 4 is covered by nothing on the
sheet: its proper subsets generate cyclic groups, h mod 2 is the only homomorphism onto Z/2 and y is even, and no
element has t-exponent 0, ±1 or ±2. `coverage_audit.log` §2 and the extra run agree.

7.3(b): VALID. Nielsen moves reduce to ⟨g₁, z⟩ with h(g₁) = 1, h(z) = 0, giving Zⁿ = Z[ρ]ℓ. Mod 2,
Φ₆ = x² − x + 1 ≡ Φ₃ and Φ₁₂ = x⁴ − x² + 1 ≡ (x² + x + 1)², so the quotient by (2, ρ² + ρ + 1) is F₄², which is not
cyclic.

7.3(c): the proof is correct. With x = (e₁,−1), x³ = ((1 + ρ^{−1} + ρ^{−2})e₁, −3) = t^{−3} on the Φ₃ block, and
Z[ρ]e₁ + Z[ρ]e₃ = Zⁿ. The literal statement is true; the ledger wording and its use in §11 are not (F1).

### The constructor's §10 list, item by item

1. Claim 3(b): confirmed; δ stays in [1, R] along geodesics of length ≤ D when c = D (item 3 above).
2. Skewed holes and rungs: confirmed. Hole positions lie in [α + 1, β − 1], since β − α + 1 ≥ ℓ + 2. The adjacent rungs
   lie in [α − 1, β + 1], and the labels, computed per group, give all columns the same phase at both ends of the run
   (items 5–8 above). My torus runs used 1,280 + 1,408 skewed gadgets (m′ = ±2) without failure.
3. Gadget types: confirmed, including m′ < 0. Theorem 2 case P: the edge direction ε^j is immaterial and both holes have
   type r + j. The sheet sentence on parities is wrong for odd k (F4); the proof is right.
4. Where det(I − ρ) odd is used: in Lemma 2.1(c) (independence of U and ρU), and through "χ = h mod 2 is the only
   homomorphism onto Z/2" in Proposition P(a) and in Remark (1) of §5.1. Cyclotomic bookkeeping confirmed (section G).
5. Transport and relative parity: confirmed. My negative control "absolute instead of relative parity" fails in every run
   that has a phase-changing switch.
6. Route (2): confirmed failure as stated (section "Proposition P and route (2)").
7. Corollary 3: confirmed, but it is (4)(b) with T = S_odd (F3).
8. I1: confirmed against the sources.
9. Lemma 4 and §7.3: the description of the class is correct relative to Theorems 1, 2 and Corollary 3; the generation
   claims are correct. Relative to the sheet the class is not the open class (F1, F2).

## External theorems checked against the sources (texts in `/tmp/audA/src/` only)

Versions (arXiv API): CJMST arXiv:2009.06721v3 (updated 2022-11-22); BKS arXiv:2106.01988v2 (updated 2022-06-30);
Weilacher arXiv:2104.14646v2 (updated 2026-02-26).

* **CJMST Theorem 1.3** (label `intro:polyasdim`; it is the third numbered environment of §1, so 1.3 is right), verbatim:
  "Let $G$ be a countable group admitting a normal series where each quotient of consecutive terms is a finite group, an
  increasing union of characteristic finite subgroups, or a torsion-free abelian group with finite $\Q$-rank, except the
  top quotient can be any group of uniform local polynomial volume-growth or the lamplighter group $\Z_2 \wr \Z$. If $X$ is
  a standard Borel space and $G \acts X$ is a free Borel action, then $\Basdim(G \acts X) = \asdim(G) < \infty$.
  Additionally, …" The constructor's quote (§3.1) is exact. "Normal series" is defined there as
  $G = G_0 \rhd G_1 \rhd \ldots \rhd G_n = \{1_G\}$ "of normal subgroups of $G$", with $G_0/G_1$ the top quotient. For
  Γ_ρ ⊳ Zⁿ × {0} ⊳ 1 both terms are normal in Γ_ρ (Zⁿ × {0} = ker h), the top quotient is Z (polynomial growth; also
  torsion-free abelian of Q-rank 1) and the other quotient is Zⁿ. Hypotheses hold. **Theorem 6.4** (label
  `thm:normal_asdim`, fourth environment of §6) is the same statement for Borel actions, as the constructor says.
* The constructor's parenthetical that Theorem 1.3 "covers all polycyclic groups" is CJMST's own remark after Theorem 1.3
  ("The class of virtually solvable groups having finite Prüfer rank contains all polycyclic groups …", via their
  Lemma `lem:prufer`) and after Theorem 6.4. Correct. (So the plan's "Rejected" reason "I1 is not available beyond
  polynomial growth" is indeed inaccurate for mapping tori Zⁿ ⋊_ρ Z with ρ of infinite order: the same two-step normal
  series applies. Not used anywhere.)
* **CJMST Theorem 4.8(a)** (label `thm:asi`, eighth environment of §4), verbatim: "Let $(X, \rho)$ be a Borel extended
  metric space with $E_\rho$ countable. (a) If $\Basdim(X, \rho) < \infty$ then $\asi(X, \rho) \leq 1$." Exact.
* **CJMST Lemma 3.1 (2′) and Definition 3.2**: (2) reads "For every $r > 0$ there are Borel sets $U_0, U_1, \ldots, U_d$
  that cover $X$ and have the property that $\mathfrak{F}_r(U_i)$ is uniformly bounded for every $i \in d+1$", and (2′)
  replaces "uniformly bounded" by "bounded"; Definition 3.2: asi is "the least $d$ for which (1′) and (2′) are true".
  §2.2: "$E$ is bounded if every $E$-class has finite $\rho$-diameter"; $\mathfrak{F}_r(U)$ is "the smallest equivalence
  relation on $U$ with … $(x,y)$ whenever $x, y \in U$ satisfy $\rho(x, y) \leq r$". The metric: $\rho_\tau(x,y)$ is the
  minimum of $\tau(1_G, g)$ over $g$ with $g \cdot x = y$, and $\tau_A(g,h)$ is the least $n$ with $gh^{-1} \in A^n$
  ($A$ symmetric, $1 \in A$). With A = S ∪ {1}, τ_A(1, g) = |g|_S, so ρ_τ is the graph distance of 𝒢_S. The passage to
  "X = A ⊔ B with all components of 𝒢^{≤N}[A], 𝒢^{≤N}[B] finite" (U₁ := U₁ ∖ U₀ refines classes; finite diameter plus
  local finiteness gives finite classes) is correct. Weilacher's §2 states asi for graphs in exactly this partition form.
* **BKS Theorem 1.4** (label `fiid`; the four commented-out environments of §1 do not count, so the environment after
  Corollary 1.2 and Theorem 1.3 is 1.4, and the Question at line 319 of the source is 1.5, as on the sheet), verbatim:
  "Let $\Gamma$ be a finitely generated group. • If $\Gamma$ is isomorphic to $\mathbb{Z} \ltimes \Delta$ for a finite
  normal subgroup $\Delta$ of odd order, then no bipartite Cayley graph of $\Gamma$ admits a factor of iid perfect
  matching a.s. • Else, if $\Gamma$ is not isomorphic to $\mathbb{Z} \ltimes \Delta$ for a finite normal subgroup
  $\Delta$ of odd order, then every bipartite Cayley graph of $\Gamma$ admits a factor of iid perfect matching a.s." The
  constructor's quote (§3.3) is exact. BKS §2: "A Cayley graph $G$ of $\Gamma$ admits a factor of iid perfect matching if
  there is a $\Gamma$-invariant measure on the set of perfect matchings of $G$ which is a factor of the Bernoulli shift
  … if and only if there exists a measurable a.e. perfect matching of the corresponding Schreier graphing on the
  Bernoulli shift." Same notion as the sheet's. The only hypotheses are: Γ finitely generated, the Cayley graph bipartite.
* **Weilacher Theorem 1** (`th:d+1`), verbatim: "Let $a:\Gamma \curvearrowright X$ be a free Borel action of a marked group
  $(\Gamma,S)$ on a standard Borel space $X$ with Borel asymptotic separation index 1, and such that none of the elements
  of $S$ have odd order. Then $\chi_{B}'(G(a,S)) \leq |S|+1$." **Theorem 2** (`th:Z^d`): abelian Γ = Δ × Z^d; for d ≥ 2,
  χ′ = χ′_B = |S|. The constructor did not read this paper (§0: "through constructor D's summary of it"); its paraphrase in
  §9 ("Theorem 1 … for groups of polynomial growth without generators of odd order") narrows the hypothesis, which is
  asi_B = 1 for the action (polynomial growth is the main source of examples, via CJMST). Theorem 1 does apply to every
  Cayley graph of Γ_ρ (torsion-free), but an (|S|+1)-edge colouring gives no perfect matching, and Theorem 2 is for abelian
  groups; the paper never mentions semidirect products, crystallographic groups or perfect matchings of non-abelian
  groups (grep of the source). Problem 4 (the fourth `prob`) asks for χ′_B = |S| + 1 outside finite extensions of Z; this
  file does not touch it (it produces one Borel perfect matching, not an |S|-edge colouring), and does not claim to.

## Coverage relative to the whole sheet (the main finding)

### Criteria

For a generating set S of Γ_ρ under (R), the sheet already covers S if one of the following applies to S or to a subgroup
K = ⟨T⟩, T ⊆ S:

* (4)(a) on K (dim_{F₂}H₁(K;F₂) ≥ 2);
* (4)(b) on K with A = 1 (the only finite subgroup of the torsion-free Γ_ρ): K not cyclic, and some homomorphism
  f: K → Z/2 with f ≡ 1 on T;
* (5)(a)–(c) on K when K is a rank-2 group satisfying (R), i.e. a tricosm or hexacosm group (below), read intrinsically;
* (N)(a) (Theorems 1 and 2) on K of type (N).

FIID passes from T to S by the coset lift (the "hence every Cay(Γ,S) with S ⊇ T" of (4)(b)). Borel-matchability passes
from T to S because a free Borel action of Γ restricts to a free Borel action of K, whose T-Schreier graph is a spanning
subgraph of the S-Schreier graph.

Structure of K: if h(K) = 0, K ⊆ Zⁿ is free abelian, of rank ≥ 2 when K is not cyclic, so dim_{F₂}H₁ ≥ 2. If
h(K) = dZ, d > 0, then K = M ⋊ ⟨g⟩ with M = K ∩ Zⁿ, h(g) = d, and σ = ρ^d|_M of finite order. Then
H₁(K) = Z ⊕ M/(σ − I)M and dim_{F₂}H₁(K;F₂) = 1 + rank M − rank_{F₂}(σ − I). So a non-cyclic K either has
dim_{F₂}H₁ ≥ 2 or satisfies (R) (rank M = 1 is impossible under (R), because σ = ±1 makes det(I − σ) even). Here h/d is
the canonical t-exponent of K, up to sign.

If rank M = 2, then σ has characteristic polynomial Φ₃ or Φ₆ (the only finite-order 2 × 2 cases with det(I − σ) odd).
Since Z[ζ₃] has class number 1, σ is GL₂(Z)-conjugate to the sheet's tricosm or hexacosm matrix, so K is isomorphic to
that group by an isomorphism sending M onto Z² and g to t. The exponent-2 clauses of (5)(b) then read intrinsically:
"some τ ∈ T with h(τ)/d = ±2" (tricosm type), and "some τ ∈ T with τ = m·g² and m ∈ (I + σ)M" (hexacosm type). The
latter does not depend on the choice of g: replacing g by m₀g changes m by (I + σ)m₀. My code (`subgroups.py`,
`exp2_clause_applies`) implements exactly this. Controls: the clause fires on the tricosm set {(e₁t³)^{±1}, (e₁t²)^{±1}}
and on the hexacosm set {(t²)^{±1}, (e₁t³)^{±1}, (e₁t⁴)^{±1}}. It does not fire on the sheet's hexacosm example of
(5)(d), {(e₁t³)^{±1}, (e₁t²)^{±1}}, because e₁ ∉ (I + ρ)Z² (index 3).

### Example 7.3(c) is covered by (4)(b)

Take S = {(e₁t³)^{±1}, (t⁴)^{±1}, (e₃t⁴)^{±1}} and T = {(t⁴)^{±1}, (e₃t⁴)^{±1}}. Then K = ⟨T⟩ contains
e₃ = (e₃t⁴)t^{−4} and the conjugates (ρ^{4i}e₃, 0), so K = (Z[ρ⁴]e₃ × {0}) ⋊ ⟨t⁴⟩. On the second block, ρ⁴ has
eigenvalues ζ₆⁴ (Φ₆ block), ζ₃⁴ = ζ₃ (Φ₃ block), or ζ₁₂⁴ (Φ₁₂ block), all primitive cube roots of unity. So Z[ρ⁴]e₃
has rank 2, and K ≅ Z² ⋊ Z (a tricosm group), which is not virtually cyclic. f := (h/4) mod 2 is a homomorphism
K → Z/2 (h(K) = 4Z) with f(t^{±4}) = f((e₃t⁴)^{±1}) = 1. With A = 1, sheet item (4)(b) gives an FIID perfect matching of
Cay(Γ, S). This holds for Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂ and Φ₃ ⊕ Φ₃, and `coverage_audit.log` §2 finds exactly this T for all three.

### A replacement uncovered example for Φ₃ ⊕ Φ₆ (hand proof)

Let ρ = diag(C₃, C₆), with C₃ the companion matrix of Φ₃ on the first block A = Ze₁ + Ze₂ and C₆ that of Φ₆ on the
second block B = Ze₃ + Ze₄. Let a = t⁵, b = e₃t⁶, c = e₁t⁸ and S = {a, b, c}^{±1}.

* Generation. g := ba^{−1} = (e₃,1). Since Σ_{i<6}ζ₆^i = 0, g⁵ = ((I + ρ + … + ρ⁴)e₃, 5) = (−ρ⁵e₃, 5), so
  g⁵a^{−1} = (−ρ⁵e₃, 0) ∈ ⟨S⟩. Conjugating by g (which acts as ρ) gives all of B (e₃ is cyclic for C₆). Then
  (−e₃,0)g = t, and ct^{−8} = e₁ gives A. So ⟨S⟩ = Γ.
* S itself: no translation and no element of t-exponent ±1, so Theorems 1 and 2 do not apply. S_odd = {a^{±1}} is cyclic,
  so Corollary 3 and (4)(b) with T = S_odd do not apply. (4)(a) fails (dim_{F₂}H₁ = 1). (4)(b) with T = S fails, because
  the only homomorphism onto Z/2 is h mod 2 and b is even.
* T = {a, b}^{±1}: K = ⟨a, b⟩ contains g, B and t (as above), so K = B ⋊ ⟨t⟩, a hexacosm group (σ = C₆) with
  H₁(K) = Z. The only homomorphism to Z/2 is h mod 2, and b is even, so (4)(b) fails. Relative t-exponents 5 and 6:
  no translation, no ±1, no ±2, and the odd elements generate ⟨a⟩ of infinite index. So (5)(a)–(c) fail.
* T = {a, c}^{±1}: d = 1, K ⊆ A ⋊ ⟨t⟩, and the Euclidean algorithm on the t-exponents (5, 8) gives K = A ⋊ ⟨(−ρe₁,1)⟩,
  a tricosm group (H₁ = Z ⊕ Z/3). Relative t-exponents 5 and 8: (4)(b) fails (c is even), and there is no ±1, no ±2, no
  translation.
* T = {b, c}^{±1}: g₂ := cb^{−1} = (e₁ − ρ²e₃, 2). Since I + ρ² + ρ⁴ = 0 on both blocks, g₂³ = t⁶, so
  (e₃,0) = bg₂^{−3} ∈ K and K = B ⋊ ⟨g₂⟩ with σ = ρ²|_B of characteristic polynomial Φ₃: a tricosm group, d = 2.
  Relative t-exponents 3 and 4: (4)(b) fails (4 is even), and there is no ±1, no ±2, no translation.
* Singletons generate cyclic groups.

So nothing on the sheet (nor anything in the constructor's file) covers S. `coverage_audit.log` §2 confirms this, and the
same set for Φ₃ ⊕ Φ₃.

### Lower bound: an uncovered six-element generating set of Φ₃ ⊕ Φ₆ has an element with |h| ≥ 8

Let S = {x, y, z}^{±1} generate Γ (Lemma 7.3(b): no generating set has fewer elements) and be covered by nothing above.

* Three odd classes would give (4)(b) with T = S (⟨S⟩ = Γ is not cyclic).
* If two classes x, y were odd, then ⟨x, y⟩ would be cyclic (else (4)(b) with T = {x, y}), so Γ = ⟨g, z⟩ would be
  2-generated, which is impossible.
* Zero odd classes cannot generate.

So x is odd and y, z are even. ⟨y, z⟩ is not cyclic (else Γ would be 2-generated), and it contains no translation and
no element of t-exponent ±1 (else Theorem 2 or Lemma 4). Let h(⟨y,z⟩) = dZ, with d even.

* If 6 | d, then σ = ρ^d = I and dim_{F₂}H₁(⟨y,z⟩;F₂) ≥ 2, so (4)(a) applies.
* Otherwise d ≡ ±2 (mod 6), and σ = ρ^d has minimal polynomial Φ₃ on both blocks. A Nielsen reduction makes M a cyclic
  Z[σ]-module, so rank M = 2 and ⟨y, z⟩ is a tricosm group. Write p = h(y)/d and q = h(z)/d, which are coprime:
  * if p and q are both odd, (4)(b) applies;
  * if one of them is ±1, the other is even and Theorem 1 applies;
  * if one of them is ±2, the exponent-2 clause of (5)(b) applies.

Hence {|p|, |q|} = {an odd number ≥ 3, an even number ≥ 4}, and max(|h(y)|, |h(z)|) ≥ 4d ≥ 8. The example above attains
8. `coverage_audit.log` §4 agrees: over 22,998 generating sets the minimal level is 8, with t-exponent triples (5,6,8)
and (6,7,8). For Φ₃ ⊕ Φ₃ (17,856 sets) the minimal level is also 8; for Φ₃ ⊕ Φ₁₂ (8,427 sets) it is 6 (R9).

### Random generating sets (`coverage_audit.log` §3)

Generating sets with 2–3 generators and |h| ≤ 6, random translation parts. "Left over" means left over by Theorems 1, 2
and Corollary 3 (Lemma 4(b) agrees with the direct check on every set).

| group | tested | left over | covered by existing sheet items on S or on a subset | only by Theorems 1/2 on a rank ≥ 4 subgroup | by nothing |
|---|---|---|---|---|---|
| tricosm | 186 | 56 | 37 | 0 | 19 |
| hexacosm | 161 | 38 | 29 | 0 | 9 |
| comp(Φ₅) | 202 | 57 | 18 | 9 | 30 |
| comp(Φ₁₂) | 188 | 41 | 24 | 0 | 17 |
| Φ₃ ⊕ Φ₆ | 81 | 19 | 19 | 0 | 0 |

## Independent numerics (`code_audit_A/`, run with `nice -n 10`, one core each)

* `gamma.py`: the group law, inverses, powers and the action of Γ_ρ in exact integers; companion matrices; block sums.
* `check_facts.py` → `logs/check_facts.log`: 34 matrices ((R) and Lemma 2.1, as in section G); J_e for comp(Φ_m),
  3 ≤ m ≤ 60 with φ(m) ≤ 16; the gadgets of Theorem 1 (6,112) and Theorem 2 (14,082, cases P and Q); the window control (ℓ − 1 fails for
  every odd k, never for even k); the pair obstruction (pairs {κ_v, κ_{v+U}} have switch edges of one type only, in every
  instance, exactly for comp(Φ₁₂), comp(Φ₂₀), comp(Φ₂₄), Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂, Φ₅ ⊕ Φ₁₀, Φ₇ ⊕ Φ₁₄ and a conjugate of
  Φ₃ ⊕ Φ₆); the exact D of Corollary 1a. "BAD count: 0".
* `torus_tq.py` → `logs/torus_tq.log`, `logs/torus_tq_config3_H1152.log`: the whole construction of Lemma TQ on finite
  quotients Γ_ρ/(4Zⁿ × ⟨t^H⟩), with my own choices of A (three families: "bubbles", "islands", "mixed"; 4 seeds each),
  least points, phases, labels, runs, gadgets and rules. The check is that every vertex has a neighbour as partner,
  matched back. Eight configurations: comp(Φ₁₂) with S = {t, e₁} (D = 8, ℓ = 13, R = 47); comp(Φ₁₂) with a = e₂t,
  b = e₁t^{−2} (m′ = −2); comp(Φ₁₂) with a = (e₂,−1), b = (e₁ + e₃)t² (m′ = 2); Φ₃ ⊕ Φ₆ with a = t, b = e₁ + e₃;
  comp(Φ₁₂) with Theorem 2, case Q (a = e₂t³, b = e₁); Φ₃ ⊕ Φ₆ with Theorem 2, case P, ε = −1 (a = e₂t³, b = e₃) and
  ε = +1 (b = e₁); comp(Φ₅) with S = {t, e₁}. Extra generators were added to S in several configurations.
  * Totals over the 96 instances: 18,628,608 vertices; 44,838 switches (22,227 with N below, 22,611 with F below);
    15,378 groups switching in both orientations inside one buffer component; 1,280 skewed gadgets; 325 phase-changing
    components; 0 failures of the construction.
  * The 4 "islands" instances of the m′ = 2 configuration at H = 576 were invalid for the harness: the single buffer
    component contained whole columns and wrapped around the torus (in Γ components are finite), which the harness
    detects and reports. Re-run at H = 1152: 12 of 12 ok, 1,408 switches (704 / 704), all skewed, 704 groups with both
    orientations in one component.
* `subgroups.py` and `coverage_audit.py` → `logs/coverage_audit.log`: exact subgroup structure of ⟨T⟩ (M, d, σ, rank,
  H₁ mod 2, the hexacosm (I + σ)M test via an integer solve); the coverage criteria above; §1 indices; §2 the examples
  of the file and of the sheet, rejected candidates, replacement examples and the exponent-2 controls; §3 random sets;
  §4 level search for six-element generating sets of the block sums (10 translation parts, 2 ≤ h₁ ≤ h₂ ≤ h₃ = H,
  H = 2, …, 10, stopping at the first level with uncovered sets).
* Negative controls (all in `torus_tq.log`). (i) Pairs instead of groups (comp(Φ₁₂), S = {t, e₁}, switch edges only at
  J_e = 6Z): failure detected in 8 of 12 runs. (ii) The gadget of the wrong type: 8 of 12. (iii) Absolute instead of
  relative parity (m′ = −2): 6 of 12. In every undetected run but one, the run had no phase-changing switch, so there
  was nothing to catch. The exception, in control (i), needed only even-type gadgets. In `coverage_audit.py` the
  negative control is the hexacosm (5)(d) example, on which the exponent-2 clause correctly does not fire.
* An error of my own, corrected: a first version of `coverage_audit.py` omitted the exponent-2 clauses of (5)(b) on
  rank-2 subgroups, and proposed {(t⁴)^{±1}, (e₁t⁵)^{±1}, (e₃t⁶)^{±1}} as an uncovered example for Φ₃ ⊕ Φ₆. That set is
  covered, because ⟨t⁴, e₃t⁶⟩ is a tricosm group with relative exponent 2. The final run lists it, and two similar
  candidates, as "considered and rejected"; the replacement example above was then proved by hand.

## Literature check and novelty verdicts

Searches (this audit, 2026-12-21; raw outputs in `/tmp/audA/lit/` only):

1. arXiv API, 18 queries, 63 distinct papers; titles read, abstracts of the relevant ones. The queries:
   "perfect matching(s)" with Cayley; "factor of iid" with matching; "Borel perfect matching"; "measurable perfect
   matching"; "perfect matching" with "asymptotic separation index", with crystallographic/Bieberbach/virtually
   abelian/polycyclic/nilpotent, with "semidirect product", with "one-ended", with amenable, and with hyperfinite;
   "Schreier graph" with matching; "Borel combinatorics" with matching; Vizing with Borel; "mapping torus" with
   matching; "Borel matching" with group; FIID with matching; "invariant perfect matching".
2. OpenAlex, works citing BKS (W3171062915): 26, newest 2026-11-23; Weilacher arXiv:2104.14646 (W4401497195): 20,
   newest 2026-12-07; CJMST (W3087210302): 79, newest 2026-12-18. These are the same counts and dates as in the
   constructor's §9. Titles read, abstracts of the relevant ones.
3. Five web searches (08:14 PT): FIID perfect matchings and the Lyons–Nazarov question for non-bipartite Cayley graphs of
   amenable or crystallographic groups; Borel perfect matchings of Schreier graphs of Zⁿ ⋊ Z (mapping tori, polycyclic
   groups); matchings and the asymptotic separation index; invariant perfect matchings of amenable groups beyond the
   bipartite case; Borel combinatorics of marked groups, tricosm and hexacosm.

Findings. Nothing found treats perfect matchings of non-bipartite Cayley graphs of Zⁿ ⋊_ρ Z for n ≥ 4, or Question 1.5
of BKS beyond the bipartite case, apart from the sources already on the sheet. Closest, none settling any target:
Weilacher arXiv:2104.14646 (Theorems 1–2, quoted above); Gao–Jackson–Krohne–Seward arXiv:2401.13866 (Zⁿ);
Bernshteyn–Bowen–Weilacher arXiv:2606.11558 (unbalanced bipartite graphs); Bernshteyn–Weilacher arXiv:2308.14941 (Borel
local lemma and finite asymptotic separation index); Murray arXiv:2612.10338 (Borel edge colourings of two-ended Schreier
graphs); Gao–Hu–Zou arXiv:2608.15422 (commuting functions); Kastner–Lyons arXiv:2310.20047v3 and Csóka–Lippner (the
non-amenable case); Spinka–Yakir arXiv:2601.08983 (point processes, non-amenable); Weilacher arXiv:1810.03062 (marked
groups with isomorphic Cayley graphs but different Borel combinatorics); the Kechris–Marks and Pikhurko surveys. A talk
abstract (2023) and lecture slides (2025) by authors of BKS describe only the bipartite case.

Three of the five machine-generated search summaries made claims that their own sources do not support:
(a) that a Borel perfect matching exists on the Schreier graph of Zⁿ ⋊ Z, citing arXiv:2401.13866 (which is about Zⁿ)
and BKS (bipartite Cayley graphs only, and FIID rather than Borel);
(b) that Cayley graphs of Bieberbach groups admit measurable perfect matchings, again from BKS's bipartite theorem;
(c) that arXiv:1810.03062 uses the tricosm and hexacosm groups as examples. The saved text of that paper (by Weilacher,
not by Marks as the summary says) never mentions tricosm, hexacosm, flat manifolds, perfect matchings or semidirect
products.
None of this is used. One summary stated correctly that the non-bipartite amenable one-ended case remains open.

Novelty verdicts (mine):

* Lemma TQ: **NEW AS FAR AS WE CAN TELL** (a variant of D's Lemma T, which follows the scheme of Weilacher's §4.2).
* Theorems 1 and 2 and Corollary 1a for n ≥ 4: **NEW AS FAR AS WE CAN TELL**. For n = 2 they are sheet items (5)(a) and
  the first two clauses of (5)(b).
* Proposition P and the failure of route (2): **NEW AS FAR AS WE CAN TELL**, elementary and internal to the project's
  method.
* Corollary 3, i.e. (N)(b): **KNOWN**. It is the case T = S_odd of sheet item (4)(b), which is already on the sheet (and
  is a consequence of BKS Theorem 1.4). The file's "KNOWN in substance … we did not find them stated" should say this.
* Lemma 4, Lemma 7.3(b), the examples of §7.3, and this audit's replacement example and lower bound: elementary.

## Text I would accept for the N196 sheet (the constructor's §11, corrected)

The changes from §11 are: (b) is credited as a case of (4)(b) (F3); (c) gains the sentence on subsets, keeps the 7.3(c)
set only as an illustration and gets an uncovered example for Φ₃ ⊕ Φ₆ (F1, F2); in "Proof in brief" the parity sentence
is corrected (F4), "b ∈ S ∖ ⟨a⟩" replaces "b ∈ S", the pairs sentence is qualified (R5), and sentences for (b) and (c)
are added; "Still open" is made precise (F2, R8). Small edits: the preamble drops "no eigenvalue 1" (R7) and adds "ρ has
no real eigenvalue, so n is even", and (a) says "a Borel-matchable generating set". Everything else is the constructor's
wording. The final clause of (c) (the bound 8) and its proof sentence may be dropped without affecting anything else.

New item, for the list "Our progress", after item (5) (numbering left to the coordinator):

```latex
\item[(N)] \emph{Finite-order mapping tori with $\det(I-\rho)$ odd.} Let $\rho\in\mathrm{GL}_n(\Z)$, $n\ge2$, have finite
order $k\ge2$ and $\det(I-\rho)$ odd, and let $\Gamma=\Z^n\rtimes_\rho\Z$, with $t$, $h$, odd and even elements,
translations and Borel-matchability as in (5). For $\rho$ of finite order these are exactly the groups
$\Z^n\rtimes_\rho\Z$ with $\dim_{\mathbb{F}_2}H_1(\Gamma;\mathbb{F}_2)=1$, which (4)(a) leaves open; $\rho$ has no real
eigenvalue, so $n$ is even. Examples: the companion matrices of $\Phi_5$, $\Phi_{10}$, $\Phi_{12}$ ($n=4$) and of
$\Phi_7$, $\Phi_9$ ($n=6$), block sums such as $\Phi_3\oplus\Phi_6$, and for $n=2$ the tricosm and hexacosm groups of (5).
(a) $S$ is Borel-matchable if it contains an element $a$ with $h(a)=\pm1$ and an even element outside $\langle a\rangle$
(for instance a translation), or an odd element and a translation. In particular $\{t^{\pm1},e^{\pm1}\}$ is a
Borel-matchable generating set whenever $e$ is a cyclic vector of $\rho$ (for a companion matrix, $e=e_1$).
(b) If the odd elements of $S$ generate a subgroup that is not cyclic (for example, one of finite index), then
$\mathrm{Cay}(\Gamma,S)$ has an FIID perfect matching; this is (4)(b) with $T=S_{\mathrm{odd}}$, since $\Gamma$ is
torsion-free.
(c) A generating set is covered by neither (a) nor (b) if and only if it contains no translation and no element of
$t$-exponent $\pm1$, and its odd elements generate an infinite cyclic subgroup. Such a set may still be covered through a
subset $T\subseteq S$: a non-cyclic subgroup $\langle T\rangle$ has
$\dim_{\mathbb{F}_2}H_1(\langle T\rangle;\mathbb{F}_2)\ge2$ or is again a group as in (N), and then a tricosm or hexacosm
group if its translations have rank $2$; and (4)(a), (4)(b), (a) and (5)(b), applied to $\langle T\rangle$ (for (5)(b)
through an isomorphism that maps translations to translations), pass to $S$. For instance, for $\Phi_3\oplus\Phi_6$ (companion blocks in
this order, $e_3$ the first basis vector of the second block), $\{(e_1t^3)^{\pm1},(t^4)^{\pm1},(e_3t^4)^{\pm1}\}$ is
covered by (4)(b) with $T=\{(t^4)^{\pm1},(e_3t^4)^{\pm1}\}$ and $f=h/4\bmod2$. Examples covered by nothing above:
$\{(et^3)^{\pm1},(et^4)^{\pm1}\}$ for every cyclic vector $e$ of $\rho$; and, for $\Phi_3\oplus\Phi_6$, where $\Gamma$ is
not generated by two elements because $\Z^4$ is not a cyclic $\Z[\rho]$-module,
$\{(t^5)^{\pm1},(e_3t^6)^{\pm1},(e_1t^8)^{\pm1}\}$; every six-element generating set of this $\Gamma$ that is covered by
nothing above contains an element with $|h|\ge8$.
```

Addition to "Proof in brief":

```latex
(N): as in (5), with one change. Let $a\in S$ with $h(a)=1$ and let $b\in S\setminus\langle a\rangle$ be even,
$b=(U,0)a^{h(b)}$; then $(v,0)a^j\cdot b=(v+\rho^jU,0)a^{j+h(b)}$. Since $\rho$ has no real eigenvalue, $U$ and $\rho U$
are linearly independent, and the cosets $(v,0)\langle a\rangle$ are taken in groups of four,
$v\in c+\{0,U,\rho U,U+\rho U\}$. At positions $j\in k\Z$ two $b$-edges match the four cosets of a group in two pairs, and
at positions in $1+k\Z$ in the two other pairs. All four holes of such a gadget have the parity of $j$, because $h(b)$ is
even, so the gadgets at a position $j\in k\Z$ and at $j+1$ have opposite parities, and every window of $k+1+|h(b)|$
positions contains both. Each gadget switches the phase of all four cosets at once, and the gluing of (5) goes through
with groups in place of pairs. Pairs of cosets with switch edges, as in (5), do not suffice in general: for the companion
matrix of $\Phi_{12}$ and $S=\{t^{\pm1},e^{\pm1}\}$, for every $e$, all edges between two cosets of $\langle t\rangle$ lie
at heights of one parity. An odd element and a translation are handled in the same way, with groups of two or four
cosets. (b) is (4)(b) with $T=S_{\mathrm{odd}}$: a torsion-free virtually cyclic group is cyclic. (c): if
$K=\langle T\rangle$ has $h(K)=d\Z$, $d>0$, put $M=K\cap\Z^n$ and let $\sigma$ be the action of $\rho^d$ on $M$; then
$\dim_{\mathbb{F}_2}H_1(K;\mathbb{F}_2)=1+\mathrm{rank}\,M-\mathrm{rank}_{\mathbb{F}_2}(\sigma-I)$ (if $h(K)=0$, $K$ is free
abelian of rank $\ge2$). If this is $1$ and $\mathrm{rank}\,M=2$, $\sigma$ has characteristic polynomial $\Phi_3$ or
$\Phi_6$, and $K$ is a tricosm or hexacosm group because $\Z[\zeta_3]$ has class number $1$. The example for
$\Phi_3\oplus\Phi_6$ generates: $g=(e_3t^6)t^{-5}=(e_3,1)$ and $g^5t^{-5}=(-\rho^5e_3,0)$ give the second block, then $t$
and $e_1$. Its three two-element subsets generate a hexacosm group, with relative $t$-exponents $5,6$, and two tricosm
groups, with relative $t$-exponents $5,8$ and $3,4$, to which nothing above applies. For the bound $8$: such a generating
set has exactly one odd generator, and the two even ones generate a non-cyclic subgroup with $t$-exponents in $d\Z$, $d$
even; $d\in6\Z$ gives (4)(a), and otherwise it is a tricosm group in which nothing above applies only if the relative
$t$-exponents are, up to sign, an odd number $\ge3$ and an even number $\ge4$.
```

Addition to "Credit":

```latex
In (N), (a) is new as far as we can tell for $n\ge4$ (searches of December 2026: arXiv keyword searches, the works citing
\cite{BKS}, \cite{Wei} and \cite{CJMST}); for $n=2$ it is (5)(a) and the first two clauses of (5)(b). (b) is the case
$T=S_{\mathrm{odd}}$ of (4)(b), hence a direct consequence of \cite[Theorem~1.4]{BKS}.
```

"Still open" (replacing the whole paragraph):

```latex
\noindent\emph{Still open:} Question~1.5 of \cite{BKS} in general, that is, for one-ended amenable groups and generating
sets not covered by (1), (2), (4), (5), (N), the abelian case \cite{Wei} or the bipartite case \cite{BKS}; the smallest
uncovered examples include $BS(1,2)$ with generators $\{a^{\pm1},t^{\pm1}\}$ and the examples in (5)(d) and (N)(c). For
the groups of (5) and (N), the uncovered generating sets are those to which none of (4)(a), (4)(b), (5)(b) and (N)(a)
applies, either to $S$ or to the subgroup generated by a subset of $S$; for $n\ge4$ the analogues of the $t^{\pm2}$ and
exponent-$\pm2$ statements of (5)(b) are also open. (Two-ended groups are settled by (6).)
```

Audit record: add "item (N): \texttt{targets/fiid-mapping-tori/AUDIT.md} (constructor A and hostile audit A; further
audits as recorded there)".

## Progress log (PT, from `TZ=America/Los_Angeles date`)

- 07:27 AM PST — started; read ROLES, constructor_A (all), code_A and logs, the N196 sheet, constructor D §3–§6,
  audit_hostile_D, the C/D sections of fiid-matchings/AUDIT.md, NINTH_PASS_CANDIDATES §4 and "Rejected".
- 07:28 AM PST — file created.
- 07:41 AM PST — BKS, CJMST and Weilacher sources downloaded to /tmp/audA/src; external theorems checked; section
  written at 07:44.
- 07:54 AM PST — `check_facts.py` finished (Lemma 2.1, gadgets of Theorems 1–2, windows, J_e, exact D): BAD count 0.
- 08:05 AM PST — arXiv (18 queries) and OpenAlex (citers of BKS, Weilacher, CJMST) searches saved in /tmp.
- 08:06 AM PST — torus suite finished (96 instances; 4 harness-invalid wrap-arounds in one configuration).
- 08:12 AM PST — exponent-2 clauses of (5)(b) on rank-2 subgroups added to the coverage criteria, after my first
  candidate replacement example turned out to be covered.
- 08:14 AM PST — five web searches.
- 08:15 AM PST — configuration 3 re-run at H = 1152: 12 of 12 ok.
- 08:25 AM PST — final coverage run finished (replacement examples covered by nothing; controls as expected).
- 08:37 AM PST — main body of this report saved (verdicts, fixes, detailed checks, coverage, numerics, literature).
- 08:39 AM PST — constructor D's two O2 examples checked with the sheet's matrices: both covered through a subset (R8).
- 08:40 AM PST — {(t³)^{±1}, (e₁t⁴)^{±1}} checked for comp(Φ₅), (Φ₇), (Φ₁₀), (Φ₁₄), (Φ₁₈), (Φ₂₀): generates,
  covered by nothing.
- 08:43 AM PST — accepted sheet text revised, file proofread, status set to FINAL.
