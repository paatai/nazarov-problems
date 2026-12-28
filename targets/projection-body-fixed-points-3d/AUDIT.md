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
Known: claim 1 for polytopes (Weil 1971); Π²K ⊂ 8|K|K for zonoids in ℝ³ with equality only for prisms, and Π²K ⊃ 6|K|K for symmetric bodies (Saroglou 2015); near the ball only ellipsoids (Saroglou–Zvavitch 2017, Ivaki 2018); the inequality |ΠK|^d ≥ |K|^{d−1}|Π²K| with its case of equality, from which claim 2 follows (Schneider 1987, "class reduction"); the counting theorem of de Bruijn and Erdős (1948); fixed points with finitely many atoms (this project, `paper/projection-body-fixed-points`); bodies of revolution (this project, `paper/busemann-petty-revolution`).
New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader): claims 1, 2 and 5. Claims 3 and 4 are elementary; we have not found them stated.
Not to be confused: for the intersection body operator I²K = cK holds only for ellipsoids (Milman–Shabelman–Yehudayoff 2025); similar results for the bi-dual intersection operators of integer index are in Lin–Tang, arXiv:2611.23812. There are no analogues of the prisms there.

## Status word
**Partial** (literature status unchanged, STILL OPEN).

## Open
- ℝ³: is every strictly convex solution of Π²K = cK an ellipsoid? Known for bodies of revolution and for bodies close to an ellipsoid in the Banach–Mazur distance (claim 7 below); for other bodies without symmetry only (b) is known.
- d ≥ 4: the classification beyond polytopes and bodies of revolution. The proof of claim 1 uses that two planes in ℝ³ meet in a line, so that points and lines are dual to each other.

Recorded on the sheet N108 on 22 December 2026, 02:51 PT.

## Paper
`paper/projection-body-fixed-points-3d` (17 pages, final 22 December 2026, 04:08 PT; both paper audits: ACCEPT WITH FIXES, all fixes applied). It contains claims 1–5 and, in Section 9, claims 6–8. Section 9 was added after the paper audits; its proofs are those of `blind_reconstruction_A2.md`. The coordinator read the printed section line by line on 22 December 2026, 20:30 PT: no gap.

## Outdated sentences in earlier papers (not changed)
- `paper/projection-body-fixed-points/main.tex` (version 4, final; md5 9046125e33ae3f4c7325e7234eddb5d8): the conjecture for ℝ³ in the introduction (line 110) is now proved for all solutions that are not strictly convex, also for Π²K = cK; Section "Open problems": "Finitely many atoms", last sentence (line 1338); "Infinitely many atoms" (line 1340) is settled; "The converse" (line 1342): for d = 3 only strictly convex bodies are left; "The classification" (line 1344) is still right.
- `paper/busemann-petty-revolution/main.tex` (final; md5 606da20d2cf222de473c9ebcf82819ae), line 128: "The description of all convex bodies that satisfy (PΠ) is open as well. In particular, we do not know whether every strictly convex solution of (PΠ) is an ellipsoid." Still right; for n = 3 the strictly convex case is now all that is left.

# Additions (ninth pass): comparison of two solutions; bodies close to an ellipsoid

**Claims.**
6. (Theorem 6) If Π²K = c_KK and Π²N = c_NN in ℝ³, then ∫log(h_N/h_K)dV̄_K ≥ ⅓log(c_N/c_K), V̄_K the normalised cone-volume measure. If K is not a prism, equality holds only if N is a dilate of K.
7. (Theorem 7) There is ε₀ > 0 such that for every convex body K ⊂ ℝ³ whose Banach–Mazur distance to the ball is at most 1+ε₀: (a) Π^mK converges to the ball in this distance, at an exponential rate; (b) if Π²K = cK, then K is an ellipsoid; (c) |ΠK| ≥ (3π²/4)|K|², with equality only for ellipsoids. No regularity is assumed.
8. (Proposition 8) For N = −N with (1−η)B ⊂ N ⊂ (1+η)B and mean of h_N equal to 1: ‖∇(π^{−1}h_{ΠN}−2Rh_N)‖ ≤ ε(η)‖∇h_N‖ in L²(S²), ε(η) → 0; R is the average over great circles.

## Files
| File | md5 | Time (PT, 22 Dec) |
|---|---|---|
| `constructor_A2.md` (audited version) | b80a6ba7149e64e5901569279de4a7ab | 03:15 |
| `constructor_A2.md` (with errata) | bc0bfbdb48d0136e9603986eee9572ab | 04:01 |
| `blind_statements_A2.md` | 876f0ae15515ac9bd0b06b39f8104959 | 03:15 |
| `blind_reconstruction_A2.md` | ead88063c31445fbd0cfc32f04d41be0 | first version with all proofs 03:22, final 03:51 |
| `audit_hostile_A2.md` | 7505ee861d9045d001a671b54127b89a | first version 03:54, final 03:57 |

`code_A2/`, `code_audit_A2/`, `code_blind_A2/`: evidence only.

## Verdicts: VERIFIED
| Claim | Hostile audit A2 | Blind reconstruction A2 (level 1) |
|---|---|---|
| 6 | VALID; credits F2 | VALID, the same method, with the averaging of cone-volume measures as a lemma |
| 7 | VALID WITH FIX F1 (one sentence); credits F3 | VALID, the same scheme, another normalisation |
| 8 | VALID | VALID, different and shorter proof, with ε(η) = Cη^{1/10} |
| Reductions (4.1)–(4.3) of `constructor_A2.md` | VALID | not asked; not on the sheet |

- **Hostile audit A2** (03:16–03:57 PT): every step recomputed. In Proposition 8 the convexity of N enters through (ν−ν')·(y−y') ≥ 0; the exponents work for n = 3 only. Own programs: the quantity of Proposition 8 for bodies of revolution with edges, faces and vertices, for bodies with maximal oscillation of the curvature and for random polytopes; it tends to 0, for a ball with two caps cut off like η^{1/4}.
- **Blind reconstruction A2** (from the statements and two quoted facts; proofs complete before the literature search and before the numerical tests).
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction after his own report was final and recomputed all of it: Lemma 3.1, Lemma 4.1 (two formulas for the area of ∂N), Lemma 5.1, Steps 1–5 of Proposition 8, Lemmas 6.1–6.3 and (a)–(c). No error found. The normal form of its Lemma 6.1 does not need the fix F1.

*Disclosure of the blind reader.* In other work of the same night he had seen the abstract and Theorems 1–3 of `paper/busemann-petty-revolution`, a truncated index line with the content of one of the two quoted facts, commit titles that mention N108, and file names of this folder. None of this concerns claims 6–8.

## Fixes
F1 (minimiser among symmetric matrices), F2 and F3 (credits): applied in "Errata after the audit" at the end of `constructor_A2.md` and on the sheet.

## Known and new
- Claim 6: new as far as we can tell. Known: the planar inequality (Böröczky–Lutwak–Yang–Zhang 2012), the bound ⅓log(|N|/|K|) for zonoids K (van Handel 2023, Corollary 1.6; Xi, arXiv:2307.04266, with the cases of equality), and the method of averaging over projections.
- Claim 7 (a), (b): new as far as we can tell. Known under stronger closeness: Saroglou–Zvavitch 2017 (curvature function close to a constant in L^∞, all d ≥ 3), Ivaki 2018 (C²). (c) is contained in the unrefereed preprint of Chen, Feng, Li, Xi and Xu (August 2026) for all convex bodies in ℝ³; our proof is independent.
- Claim 8: not found.

Recorded on the sheet N108 on 22 December 2026, 04:01 PT. Status word unchanged: **partial**.

**Note (22 December 2026, 16:54 PT), credit.** A text of A. Vázquez (public repository https://github.com/aadrianvv/kiwi-math-slopdrop, `weil-second-projection-body-smooth-factor-reduction.md`, commit 116bc1458, 18 December 2026, 09:37 PT; unrefereed; not checked by this project) contains the part of the theorem of the eighth pass that says: a solution in ℝ³ that is not a prism is smooth and has a generating measure of full support. The strict convexity of these solutions is not in it. For every d it reduces the problem to smooth solutions whose generating measure has full support. Known here only since 22 December.

**Note (28 December 2026, 12:25 PT).** The proof in the text of A. Vázquez of 18 December (note of 22 December, 16:54 PT) was read line by line by two automated readers of this project; no gap found. "Not checked by this project" in that note is out of date.
