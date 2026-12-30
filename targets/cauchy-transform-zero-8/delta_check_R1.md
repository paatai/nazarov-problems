Curated by Paata Ivanisvili

# N054, version 2: delta check, part R1

[1] = constructor_1_v2.md (md5 5ae0c8649b7487d615d47b7d670e9b02): first lines, Definition 1 with the Remarks, Lemma 1, 1.3 (also "Mixed pairs"), 1.5. [2] = constructor_2_v2.md (md5 d909d652002483d80f1b98ce6a993c88): Sections 0 and 1.
Started 30 December 2026, 14:01 PT, finished 14:07 PT. My reports of the first round: n054_C1_R1_audit_hostile.md, n054_C2_S1_audit_hostile.md.

## Verdict

**Part R1: OK.** All ten issues of my two reports are repaired, completely and at the places named. "Mixed pairs" is correct. No gap, no alarm. Four short changes of wording (F1 to F4, exact texts in part 4); F4 is one false sentence in [2], 3.4 (F), that is not used.

| Part | Verdict | Time (PT) |
|---|---|---|
| [1], first lines, Definition 1 with the Remarks | OK; FIX of wording F2, F3 (F5 cosmetic) | 14:07 |
| [1], Lemma 1 | OK | 14:07 |
| [1], 1.3, pairs of the same kind | OK | 14:07 |
| [1], 1.3, "Mixed pairs" (new text) | OK, proof correct and complete (one reason to add, F3) | 14:07 |
| [1], 1.5 | OK | 14:07 |
| [2], Section 0 | OK; FIX of wording F1; F4 concerns 3.4 (F), quoted here | 14:07 |
| [2], Section 1 | OK | 14:07 |

## 1. My issues: repaired?

| Issue of the first round | Place in version 2 | Repaired? |
|---|---|---|
| R1-1, values of Z at crossing points | (S2), last sentence ("no exceptional crossings"); (0.0); Lemma 1, Step 2, bracket with the null set O | yes. This is a third way (not my Fix A or B): the crossings in null sets are excluded by the definition; then (0.0) gives what Step 2 needs |
| R1-2, vertical lines in 1.5 | Lemma 1, (1.4') with proof; 1.5 | yes, complete |
| R1-3, jumps of one direction | 1.5, "On each of these lines we take ONE jump" and the last two sentences | yes |
| R1-4 (a) to (e) | after Definition 4; Theorem 1; (1.6); Step 2; 1.6, Conclusion | yes, all five |
| R1-5 (a) to (c) | first page | yes, all three |
| S1-1, null sets in Definition 5 | (S2), last sentence; Definition 5, last bracket | yes, by the new (S2) |
| S1-2, mixed pairs | [1], 1.3, "Mixed pairs"; [2], 1.2 (pair (x,x)), 1.3 (four places), 1.4 | yes, all places; own check of the proof in part 2 |
| S1-3, backward ends | Definition 5 | yes, my text |
| S1-4, first page, "if and only if" | first page of [2]; Theorem 5 (c), last sentence but three | yes; the limits in (0.2) are now part of the condition |
| S1-5 (a) to (e) | end of Theorem 5; (a) (sum\|m_j\| < oo); 1.4, end; (N_e); first page | yes |

## 2. New text: line by line

Word diff of Sections 0 and 1, version 1 against version 2, both texts: all differences are listed repairs, nothing else was changed.

| New text | What I checked | Result |
|---|---|---|
| [1], (S2), "no exceptional crossings"; Remark (1), first sentence | general argument in 3.9 ("The version of the flows"): almost all times of an orbit lie in countably many sets A_i on which (s,t) -> psi_t phi_s x is injective and preserves the measure; the rest goes to two copies of a null set where the other flow rests | correct for every surface with the rest of (S2) at a.e. point |
| Remark (1), (0.0), pairs (x,y) | A = {s : phi_s x in O} is a null set for a.e. x; (S2) | correct |
| (0.0), pairs (x,x) | V is phi-invariant, null by (S2); a set {b : psi_b x in V} of positive measure has a density point b_0 with psi_{b_0}x typical, so V would have positive measure | correct |
| (0.0), pairs (psi_tx,phi_sx) | reason not given in the text | true, one clause is missing (4, F3) |
| Remark (2) | sum over the sets A_i | correct |
| Remark (1), example 4.1 of the B1 audit | (S1), (S2) without the last sentence, (P) hold, no embedding; after the change (P) fails (4 horizontal and 3 vertical lines, genus 1) | correct; but the small flux in (S3) fails there, too (4, F2) |
| Lemma 1, Step 2, bracket with O | (0.0) for the pairs (psi_tx_0,phi_sx_0), a.e. (s,t); O is null by (E1) | correct, closes R1-1 |
| (1.4') | V' has measure o(1), energy outside of W and iota W is o(\|b_r\|^2), equi-integrability | correct, closes R1-2 |
| 1.5 | one jump per line, one sign on J' and iota J', (1.4') for the vertical pieces | correct, closes R1-3 |
| **1.3, Mixed pairs** | (i) window of x contained in window of y and its image up to o(r^2): energies 2 pi N^2\|b_r\|^2 on both sides, (E2), and r^2\|Z_phi\|^2/\|b_r\|^2 -> 1 in L^1; so r/r' stays bounded. (ii) b_r/b'_{r'} -> 1 or -1, one alternative for all small r (Lemma 0 for y). (iii) r'/r -> 1, coordinates agree up to o(1). (iv) (S3), (S1) for y with phi, psi exchanged: crossings for all (t,s') in (-r,r)^2 but o(r^2). (v) C_l(x,y) finite by (S2), measurable in (x,y) (Lusin-Novikov); Lebesgue's theorem for the action of R^2. (vi) y = x: image of da dt under (a,t) -> psi_t phi_a x' has a density | **correct and complete.** Independent of my Lemma M in (ii) to (iv): there only a positive proportion of the pairs (a,b) was used, here almost all |
| [2], Definition 5, last bracket | (0.0) for (x,y) and (x,x). Two versions of the flows with (S2) that agree a.e. have the same common points for a.e. pair, so "simple" and "exactly once" do not depend on the version | correct, closes S1-1 |
| [2], 1.2, 1.3, 1.4 | every quotation of 1.3: same kind or mixed, for a.e. pair or (x,x); finite measure of psi_{[-b,b]}c u phi_{[-b,b]}c by Remark (2) | correct |
| Theorem 5, last sentences; (c); Corollary | theta; (0.2) with the other atoms; (c) "if and only if the limits exist"; Corollary from (a), (b), (d) and 5.1 | correct |
| later quotations of 1.3 ([1], 1.5, 3.11 (d), 5.2; [2], 5.1) | mixed pairs used silently? | no |

## 3. Statements: still the audited ones?

- *Theorem 1:* the audited statement; (N) is now named as a hypothesis, Z(M) is defined. (P) is not used.
- *Definition 1:* (S2) has one more property, (S3) asks for less than before. Nothing is lost for Theorem 1: for injective orbits the old (S) already excludes exceptional crossings (Lemma 0 of the B1 audit), and in general a change on a null set gives the new (S2), while (S1) stays true by Lemma R of my report R1.
- *Definition 4:* changed (injective orbits, almost every l); not used in Theorem 1, Lemma 10, Lemma 11, Theorem 5 (a).
- *Definition 5, (N_e), Lemma 10, Lemma 11, Theorem 5 (a), (0.1), (0.2):* the audited statements; sum|m_j| < oo is added and proved in 1.4.
- *Theorem 5 (c), last sentences, Corollary:* new wording, correct if (b) and (d) hold (these were not my part). Example (i) in 4.1: recomputed, the change (2|m|/pi)2^l and the means -> 0 are right.

## 4. New problems with the text of the fix

No gap. Five small points; none touches a theorem in my part.

**F1 (wording, [2], first lines).** "All objects are defined up to null sets as in [1]" contradicts the new first lines of Definition 1. *Text:* "Functions and sets are defined up to null sets, the flows at every point, in a version with (S2), as in [1]."

**F2 (wording, [1], bracket after (S)).** "The last sentence of (S2) cannot be omitted" is not shown by the example, because the small flux in (S3) fails there, too: for an A-line x with u_0 < 0 and large l the points (u,v), u in U_1, v in V_0, are in H\P, the psi-orbit of each of them meets h_t\P for almost all t in T, and these orbits have the flux |U_1 n (0,u)| > 0. So H* does not have a flux
<= om r. *Text:* "(Without the last sentence of (S2) and the small flux in (S3) Theorem 3 is false: the example 4.1 in n054_B1_audit_hostile.md has all the other properties, satisfies (P), is connected and has no embedding.)"

**F3 (one missing reason, [1], Remark (1) and end of "Mixed pairs").** *Text* after "for the pairs (psi_t x,phi_s x) for a.e. (x,s,t)": "[for a.e. x' = psi_t x the image of ds dt under (s,t) -> phi_s psi_{-t}x' has a density, by (S2)]"; and after "is a typical pair for a.e. (x',a,t)": "for the same reason". In [2], 1.2 write "by [1], 1.3, and its mixed version for the pair (x,x)" (two points of the same piece of c(x) are needed, too).

**F4 (false sentence, [2], 3.4 (F), last sentence; part of R4, quoted in (N_e); not used anywhere).** "An end that is not disjoint from A_j has the end point x_j ..." *Counterexample:* F = m/(z-x), Re m < 0, A_1 = {|z-x| < 1}, A_2 = {|z-x| > 1} (backward end at oo). The forward end A' = {|z-x| < 2} is not disjoint from A_2, but its end point is x. The first statement in (F), which (N_e) quotes, is correct. *Text:* "Every end A' has
half-orbits of positive flux in common with an A_j of the same kind (forward or backward): otherwise every half-orbit in A' meets at most one A_l, of the other kind, in a bounded beginning; without these beginnings A' would be an end disjoint from all A_l. So x' = x_j, m' = m_j, and by the argument in 1.3, *Different ends*, A' and A_j consist of the same half-orbits up to their beginnings."

**F5 (cosmetic, [1], first page).** In the example with dense singularities the four sides of the square have to be folded, too. In 1.3 "constructor_2.md" should be constructor_2_v2.md.

**Correction to my own report S1, Issue 1.** The example there (cylinder with two Cantor sets) violates the flux part of (S3) in version 1 and the last sentence of (S2) in version 2, so it is not a flat surface. It shows only that Definition 5 needs one of these two conditions. With version 2 the point is settled.
