Curated by Paata Ivanisvili

# AUDIT — target `nodal-whole-plane` (N093, part (a), dimension m = 2; 22 December 2026, PT)

**Question.** F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions* (2016), Section 1.1.3, part (a): is the volume of the nodal domain G_0 of the origin finite almost surely? Main case here: the random plane wave in the whole plane.

## Verdict (22 December 2026, 08:05 PT): VERIFIED — conditions for part (a); part (a) itself is not answered
**Part (a) for the random plane wave stays open.** This target proves conditions that would suffice, and describes what must happen if the answer is negative. The hypotheses of these conditions are not known for the random plane wave. *One exception to "verified":* Theorem E for k ≥ 5 was checked by the hostile audit only.

Let F be a planar stationary Gaussian field with a finite sixth moment of the spectral measure, without atoms, not carried by a line. a₄(r,R) is the probability that at least two components of {F>0} (so at least four nodal arcs) cross {r ≤ |x| ≤ R}; p(r,R) is the probability of a circuit of {F>0} in this annulus.
- **Theorem A.** (a) holds if and only if p(r_j,R_j) ≥ c > 0 along some sequence r_j → ∞, R_j > r_j.
- **Theorem B.** p(R,(2K+1)R) ≥ (1 − m a₄(2R,(K−1)R))/(1+m) for K > 3, m = ⌈2π(K+1)⌉, every R > 0. So (a) holds if a₄(2R,(K−1)R) ≤ (1−ε)/m for one K and arbitrarily large R; it is enough that a₄(r,τr) ≤ 1/(30τ) for one τ > 1 and a sequence r → ∞.
- **Theorem C.** With the symmetries of the square and a weak association property of connection events (WA), (a) holds; no mixing and no uniqueness is used.
- **Theorem D.** If (a) fails, every annulus {R ≤ |x| ≤ KR} is crossed by both signs with probability tending to 1, and lim inf a₄(2R,(K−1)R) ≥ 1/m for every K > 3.
- **Theorem E.** Isotropic fields with spectrum in an annulus: in sectors of angle less than 2π, crossings of {t ≤ |x| ≤ Kt} have probability tending to 0 as K → ∞, uniformly in t ≥ 1, unless at some scales at least k nodal arcs cross annuli of large ratio with probability arbitrarily close to 1. *Verified twice for k ≤ 4*, and so is the consequence: the first alternative holds if lim sup a₄(R,κR) < 1 for some κ. *For k ≥ 5 only the hostile audit has checked the proof.*
- **Proposition F.** Random spherical harmonics: exactly one nodal domain (even degree), or nodal line (odd degree), is invariant under the antipodal map; (a) in terms of spherical harmonics.
- **Theorem G.** Colourings of the triangular lattice with a finite range of dependence, bounded conditional probabilities, the symmetries of the lattice and of the two colours: box-crossing property and a polynomial one-arm bound, without positive association. It does not apply to the random plane wave.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | dd1e48067bf8e69eabe7354a9b0089b2 | 07:37 PT, with F1–F14; audited versions: 7c839a9d… (03:28 PT), 67094f3b… (03:31), 31adc474… (03:57, with Theorem G), cbb75057… (04:06, with F1–F8). The last step was compared line by line: only the places named in F9–F14 changed |
| `audit_hostile_A.md` | df5093e60133d0a7d0beba738fc85c5e | hostile audit, final 04:17 PT |
| `blind_statements_A.md` | f9e4ff6bdcd3ab54e07f8206a5f41cda | statements given to the blind reconstruction (03:56 PT) |
| `blind_reconstruction_A.md` | 84159172a86065d233cf1ec2e6718f83 | blind reconstruction, level 1; the report has no status line, its head says "final 07:57" |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests, not used in any proof.

## Checks
- **Hostile audit A** (03:31–04:17 PT). A–F VALID; no gap. G VALID WITH FIXES (F10–F12: one degenerate case in Lemma 9.2 changes a constant; two details of the construction of a circuit). F1–F9, F13, F14 concern credit and wording.
- **Blind reconstruction A** (level 1, from the statements only; 07:07–07:57 PT; no literature search). A–D, F and G VALID with own complete proofs. Theorem E VALID for at most four arcs and in its last statement; for five or more arcs NOT RECONSTRUCTED: his method leads there to a planar statement (PL_k) that he could not prove. No correction of a statement.
- **Third reading** by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final (08:00–08:05 PT). The blind proofs were read line by line. No gap in A–F (E for four arcs). In G, Section 8.3(a), one degenerate case is missing, the same as in F10: if the lowest crossing of the left half ends in the top row next to the axis, neither of the two paths in the duality exists. Then the next vertex of the top row is + with conditional probability at least δ, and the event 𝓔₁ occurs; so the bound ½δ^k and the constants there stay the same.

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem A | VALID | VALID, same route | used in (6), (7), (9) |
| Theorem B | VALID | VALID, same route, slightly other annuli | (6), with proof |
| Theorem C | VALID | VALID, same scheme (Tassion), other geometry | (9), idea |
| Theorem D | VALID | VALID | (7), with proof; not the densities |
| Theorem E for k ≤ 4, and its last statement | VALID | VALID, other proof | (8); ideas of both proofs |
| Theorem E for k ≥ 5 | VALID | not reconstructed | (8), with the words "for k ≥ 5 checked by the audit only" |
| Corollaries 5.2, 7.3, 7.4 | VALID | not in the statements file | no |
| Proposition F | VALID | VALID | no ((i) is known, (ii) is on the sheet in other words) |
| Theorem G | VALID WITH FIXES (applied) | VALID, other proof | no (known in substance) |

**The two proofs of Theorem E.** *Constructor:* by Ramsey's theorem there are well separated scales at which the crossing probabilities are almost the same; this gives a zero–one law, and since the signs of neighbouring crossings alternate one gets one more crossing, again and again; any number k of arcs. *Blind reader:* if fewer than four arcs cross, one nodal arc visits all discs of a finite family, and paths of both signs that avoid prescribed sectors force an order of these visits that is impossible for three discs inside a dense ring of discs. Both use the truncation and decorrelation lemmas of `nodal-large-components`. **The two proofs of Theorem G** use different symmetric colourings and different polygons for the circuit.

## Fixes
- F1–F8 (credit and wording; box lemma of Gandolfi, Keane and Russo; Tassion's remark; Eremenko, Jakobson and Nadirashvili; "ergodic" in place of "mixing"): applied by the constructor at 04:06 PT and checked.
- F9–F14 (Theorem G known in substance; the degenerate case and the constant in Lemma 9.2; two details of the construction of the circuit; one sentence on the simulation; credit to Bollobás and Riordan): applied by the constructor at 07:37 PT and checked. The credit to Bollobás and Riordan is also on the sheet, at item (3).
- Section 8 of the hostile audit contains a text for the sheet with the numbers (4)–(7). It is replaced by the text that is now on the sheet: the numbers are (6)–(9), because (4) and (5) belong to `nodal-domain-tail`, and item (8) names the part that was checked by the audit only.

## Known and new
- New as far as we can tell: Theorem B, the second half of Theorem D, Theorem E and Corollary 7.4 (searches of 22 December 2026).
- Known or known in substance: Theorem A (box lemma of Gandolfi, Keane and Russo 1988; used in the same way by Muirhead, Rivera and Vanneuville 2023); Theorem C, new only in its formulation (Tassion 2016; Bollobás and Riordan 2010 for an inequality of the same type; Köhler-Schindler and Tassion 2023 for positively associated fields on all scales); Proposition F(i) (Eremenko, Jakobson and Nadirashvili 2007).
- Theorem G is known in substance: E. Shyta, *Phase transitions in k-dependent models*, doctoral thesis, Northeastern University, 2026, DOI 10.17760/D20868115 (only the abstract was read); Bollobás and Riordan 2010 for a product structure. It is not claimed on the sheet.

## Open
- Part (a) for the random plane wave. By Theorem B a bound a₄(r,τr) ≤ 1/(30τ) for one τ > 1 and a sequence r → ∞ would be enough. For critical site percolation on the triangular lattice the exponent of the corresponding probability is 5/4 > 1. For the random plane wave not even lim sup a₄(R,κR) < 1 is known.
- Whether the first alternative in Theorem E always holds.
- A second check of Theorem E for five or more arcs (the sheet names this gap in the checks) and of Corollary 7.4 (not on the sheet).

## Relation to N091
`targets/large-components-lower` (recorded 22 December 2026, 08:20 PT; sheet N091, items (4)–(6)): its Theorem 2 is Theorem B on the sphere, at one scale. With its Theorem 1 the condition a₄ ≤ (1−δ)/m at one scale gives a lower bound of the conjectured order for the number of nodal components of this size. So the last statement of Corollary 7.4 has a second proof there, at every single large scale at which the condition holds. Both sheets use the same condition with the same constant, and both say that it is not known; the two texts were compared at the recording and agree. Theorem E uses the truncation and decorrelation lemmas of `targets/nodal-large-components` (sheet N091, "Averages decorrelate").

## Recorded
22 December 2026, 08:42 PT: sheet N093 (head, first line of Section 3, new Section 3.4 with items (6)–(9), open questions, audit records, five references; 17 pages; `problem.tex` md5 84c1742975fcb03c44058fbb11901232), index entry `/tmp/coord/yaml/N093.yaml`, `/tmp/coord/log/N093.md`, `/tmp/coord/progress/N093.md`, one line in `catalog/openness/C2_nodal.md` (block P100-Q1). No statement in `paper/nodal-domains-bounded` is outdated by this record.
