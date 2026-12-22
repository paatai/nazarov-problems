Curated by Paata Ivanisvili

# AUDIT — target `projection-body-fixed-points-3d` (problem N108, dimension three; follow-up of `projection-body-fixed-points` and of item (ix) of the sheet, target `busemann-petty-8-revolution`; 22 December 2026, PT)

**Question.** Fish, Nazarov, Ryabogin and Zvavitch (Adv. Math. 2011, §1) on the projection body operator Π: "Still the general question of the description of all fixed points remains open." Fixed points are taken modulo linear maps, ΠK = TK with T ∈ GL(d); a closely related task is to find all convex bodies with Π²K = cK.

**Claims.**
1. (Theorem 1) Let K ⊂ ℝ³ be a convex body with Π²K = cK. Then exactly one of the following holds: (a) K is a prism A(C×[−1,1]), A ∈ GL(3), C = −C ⊂ ℝ² a convex body; (b) K and ΠK are strictly convex and smooth, S_K and S_{ΠK} vanish on every great circle and have support S².
2. (Corollary 2) The same for ΠK = TK, T ∈ GL(3), because ΠK = TK implies Π²K = |det T|·K (every dimension).
3. (Theorem 3) Entropy form of the de Bruijn–Erdős theorem: for a random triangle of countably many vectors w_j ∈ ℝ³ with probability proportional to b_xb_yb_z|det(w_x,w_y,w_z)| and H(X) < ∞, the entropy of a side is at least that of a vertex, with equality if and only if all w_j except one lie in one plane.
4. (Proposition 4, every d ≥ 2) If ΠK = TK, a linear image K′ of K satisfies ΠK′ = λVK′, V²K′ = K′, V orthogonal.
5. (Corollary 5) If K ⊂ ℝ³ is neither an ellipsoid nor a prism and ΠK = TK, then K′ is strictly convex and smooth and ΠK′ = λK′, or ΠK′ = λR_{π/n}K′ and R_{2π/n}K′ = K′ for an integer n ≥ 1. (Uses item (ix) of the sheet.)

## Files
| File | md5 | Time (PT, 22 Dec) |
|---|---|---|
| `constructor_A.md` (audited version) | b3102e54ab2de36213786b4329c0e18b | 02:06 |
| `constructor_A.md` (with errata) | 62de1462aa3b837be863fee351dd3071 | 02:51 |
| `LITERATURE.md` | 802cc5fd87fd4621f29c1f35879869d3 | 02:06 |
| `blind_statements_A.md` | a36a117dd79a4c1631c27d0d23976f9b | 02:01 |
| `blind_reconstruction_A.md` | 2da8a04fa1310c116f0ec6da7093cb07 | first version with all proofs 02:31, final 02:39 |
| `audit_hostile_A.md` | ba2d876fccac17c3f6092512b1ca7789 | 02:44 |

`code_A/`, `code_audit_A/`: evidence only. No computation is used in the proofs.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| 1 | VALID | VALID, different proof in most steps |
| 2 | VALID | VALID |
| 3 | VALID | VALID, same idea; the case of equality without the Sylvester–Gallai theorem |
| 4 | VALID | VALID, different proof (geometric mean of positive definite matrices) |
| 5 | VALID | VALID |

- **Hostile audit A** (02:13–02:44 PT): every step derived twice; no fix required. Checked separately: infinitely many atoms (finiteness of the entropies, order of the choices, independence of the truncation level), atoms together with a diffuse part, charged great circles, the case of equality, the step to strict convexity and smoothness of both bodies. Own programs: minimisation of H(side) − H(vertex) over the weights for eight point sets with many collinear triples (never negative; tends to 0 only at near-pencils); the relations of the first step on prisms with a true diffuse part.
- **Blind reconstruction A** (from the statements alone; the proofs were written before any search): all claims VALID with own complete proofs, no correction to a statement.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction after his own report was final and recomputed all of its Sections 1–9; the table of types and the inequality of its Lemma 5b were also checked by an enumeration of 1142 cases. No error found.

## The two proofs of claim 1
| Step | Constructor | Blind reconstruction |
|---|---|---|
| No diffuse part besides atoms | double count of the incidences between facets of K and of ΠK with the weights A_i, B_j; A_i ≤ 1 with equality only for prisms | two random triangles in which vertices and sides have the same laws; points have the value 0, 1 or 2 (atom; on a charged line; other); the sum over the sides is at least the sum over the vertices |
| Configuration of the atoms | Sylvester–Gallai theorem and a count for infinite sets | joining and intersecting four points gives a dense set |
| Finite entropies | a gain c₀ in both directions | a gain δ/2 in one direction and a loss δ/8 in the other |
| Strict convexity | faces of zonoids | second differences of the support function |

The sheet prints the first three steps of the blind reconstruction, the last one of the constructor, and the constructor's proof of claim 4.

## Fixes
None required. Recommendations R1–R3 of the audit and the changes to the proposed sheet text: "Errata after the audit" at the end of `constructor_A.md`, and the sheet.

## Known and new
Known: claim 1 for polytopes (Weil 1971); Π²K ⊂ 8|K|K for zonoids in ℝ³ with equality only for prisms, and Π²K ⊃ 6|K|K for symmetric bodies (Saroglou 2015); near the ball only ellipsoids (Saroglou–Zvavitch 2017, Ivaki 2018); the inequality |ΠK|^d ≥ |K|^{d−1}|Π²K| with its case of equality, from which claim 2 follows (class reduction of Petty and Schneider); the counting theorem of de Bruijn and Erdős (1948); fixed points with finitely many atoms (this project, `paper/projection-body-fixed-points`); bodies of revolution (this project, `paper/busemann-petty-revolution`).
New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader): claims 1, 2 and 5. Claims 3 and 4 are elementary; we have not found them stated.
Not to be confused: for the intersection body operator I²K = cK holds only for ellipsoids (Milman–Shabelman–Yehudayoff 2025); similar results for the bi-dual intersection operators of integer index are in Lin–Tang, arXiv:2611.23812. There are no analogues of the prisms there.

## Status word
**Partial** (literature status unchanged, STILL OPEN).

## Open
- ℝ³: is every strictly convex solution of Π²K = cK an ellipsoid? Known for bodies of revolution and near the ball; nothing is known for bodies without symmetry except (b).
- d ≥ 4: the classification beyond polytopes and bodies of revolution. The proof of claim 1 uses that two planes in ℝ³ meet in a line, so that points and lines are dual to each other.

Recorded on the sheet N108 on 22 December 2026, 02:51 PT.

## Outdated sentences in earlier papers (not changed)
- `paper/projection-body-fixed-points/main.tex` (version 4, final; md5 9046125e33ae3f4c7325e7234eddb5d8): the conjecture for ℝ³ in the introduction (line 110) is now proved for all solutions that are not strictly convex, also for Π²K = cK; Section "Open problems": "Finitely many atoms", last sentence (line 1338); "Infinitely many atoms" (line 1340) is settled; "The converse" (line 1342): for d = 3 only strictly convex bodies are left; "The classification" (line 1344) is still right.
- `paper/busemann-petty-revolution/main.tex` (final; md5 606da20d2cf222de473c9ebcf82819ae), line 128: "The description of all convex bodies that satisfy (PΠ) is open as well. In particular, we do not know whether every strictly convex solution of (PΠ) is an ellipsoid." Still right; for n = 3 the strictly convex case is now all that is left.
