Curated by Paata Ivanisvili

# AUDIT — target `reflectionless-growth-3` (problem N060; twentieth pass; 22 December 2026, PT)

**Subject.** Jaye, Nazarov, Reguera and Tolsa (Mem. Amer. Math. Soc. 1293, 2020, §5) ask for a full description of the reflectionless measures for the s-Riesz transform, s ∈ (d−1,d), without a growth condition. For product measures m_{d−1} ⊗ ν the question is one-dimensional: kernel k(t) = sign(t)|t|^{−β}, k(0) = 0, β = s−d+1. This target continues `targets/reflectionless-products` (first to nineteenth passes, sheet items (1)–(29)). It asks how much freedom the reflectionless measures have. For closed discrete supports on a half-line the answer is: the ordered masses, and nothing else.

## Verdict (12:33 PT): VERIFIED — N060 stays PARTIAL
1. **Ordered weights are complete parameters on a half-line** (sheet item (30); `constructor_A.md`, Theorems 1, 2, Corollary 3). For every sequence of positive weights w_0, w_1, … with infinite sum there are points p_0 < p_1 < … → ∞, unique up to an increasing affine map, such that Σ w_j δ_{p_j} is k-reflectionless; for a finite sum there are none. The points depend continuously on the weights and are limits of finite convex problems. For two-sided sequences with infinite sum on each side existence holds. In R^d: families of parallel hyperplanes with one constant weight on each.
2. **Light two-sided sequences and unweighted hyperplanes** (item (31); `constructor_A2.md`, Theorems 1, 2, Corollaries 3, 4). If w_n/(w_0+…+w_n) → 0 on both sides, the measure is unique up to increasing affine maps and its blow-down is Lebesgue measure; for light half-line sequences the blow-down is t_+^{β/2} dt, so ν([0,R]) is regularly varying with index 1+β/2. Periodic weights force periodic positions. A nonempty locally finite family of parallel hyperplanes with equal weights is reflectionless if and only if it is, up to similarity, one hyperplane, the equally spaced family, or one half-infinite family.
3. **Arbitrary mass structures** (item (32); `constructor_A3.md`, Theorems 1, 3, Corollary 2). The mass structure of a measure on a half-line is the family of the intervals of the mass axis that belong to its atoms. Behind two atoms with given masses and positions, every family of pairwise disjoint bounded intervals is the mass structure of exactly one k-reflectionless measure of infinite mass (atoms may accumulate, a non-atomic part is allowed). Without the two atoms every such family still occurs.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | ff431ed535d889378e0f8965f7a5d575 (audited); 32cbc60d4268cbd9ff3a50fcb8b97c5a (now) | Theorems 1, 2, Corollary 3 |
| `constructor_A2.md` | 822637562de96d8ba66d771c091a24bc (audited); 2f4939e232b926f2b8da83d8c312e449 (now) | Theorems 1, 2, Corollaries 3, 4 |
| `constructor_A3.md` | a616f5410109547501a382a33063e69f (audited); 2274116fb7fc8b21b4cb02c18054cf58 (now) | Theorems 1, 3, Corollary 2 |
| `audit_hostile_A.md` | 3a25a9c1f2284f9b0e5964e5c182fd85 | hostile audit of A, fixes F1–F3, accepted wording |
| `audit_hostile_A2.md` | 02af293882df1cdb48772f6181b3cf41 | hostile audit of A2, fixes G1, G2, accepted wording |
| `audit_hostile_A3.md` | ec9eb34c2e528c951ca2b90429d9adbb | hostile audit of A3, fixes H1–H3, accepted wording |
| `blind_statements_A.md`, `_A2.md`, `_A3.md` | 771ed7856f2b994140d0403f9009df96, 78df3cf2151a930a4344f395cd4ded2e, 3fea3d49681bc2e55d0a2a3ffc222679 | statements given to the blind reader |
| `blind_reconstruction_A.md` | f51c1615f720debea4461f9e05821bd8 | blind reconstruction of A (proofs 11:44, final version 12:37 PT) |
| `blind_reconstruction_A2.md` | 4b5d203d4f08b6341e5a2824eb48ad08 | blind reconstruction of A2 (proofs 12:14, final version 12:37 PT) |
| `blind_reconstruction_A3.md` | 0805b540f19a16e9ae39eaf03e7a2712 | blind reconstruction of A3 (proofs 12:31, revised 12:34, final version 12:37 PT) |

Since the audits only the section "Errata after the audit" was added at the end of the three constructor files. `code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks; no proof depends on them.

## Checks
- **Hostile audits A, A2, A3** (11:30–12:13 PT): all theorems, corollaries, propositions and lemmas VALID. One sentence is needed in a proof (H1); the other fixes concern the wording. Own code: equilibria for several confinements, 298 random blocks with random exteriors for the squeezing inequality, 600 comparisons for the dilation response, 200 random configurations for the derivative formula; no violation.
- **Blind reconstructions A, A2, A3** (level 1, from the statements only; hints not opened; 11:36–12:37 PT): all claims VALID, complete own proofs, no correction of a statement.
- **Third reading** (recorder, who is the author of the audits, after his verdicts were on file): the three blind reconstructions read line by line, the passages of A3 that were revised at 12:34 PT in the final version; no error found.

**The two proofs differ at the main points.**
| Step | constructor | blind reader |
|---|---|---|
| no confining force survives in the limit | virial inequality with Chebyshev's sum inequality | virial inequality with a doubling argument for the mass; for general mass structures an L¹ estimate of the field in the gaps |
| monotone quotients of gaps | squeezing flow with a frozen exterior; e^{−tN} preserves monotone vectors (stochastically monotone jump chain) | homotopy from a convex to a linear external field; contradiction at an extremal pair of indices, with the same monotone rates |
| blow-down | typical points next to particles; a light interval cannot balance the external force | the field is nearly constant in small gaps, so the limit field is constant almost everywhere |
| two-sided comparison | the left exterior is dilated to infinity | the particles on the left are switched off along a path |
| uniqueness with two atoms | window problems compared with confined finite equilibria | the same comparison; the confined equilibria are limits of half-line solutions with heavy far weights |
| every mass structure occurs | first particle at 0, normalized integral; escape excluded by convexity of the outer push | two-moment normalization of a finite block; divergence of ∫t^{−β}dν and an iteration at the left end |

## Fixes of the audits
All are listed in the constructor files, "Errata after the audit", and applied on the sheet.
- F1: the results concern hyperplanes with **one constant weight on each**. The sentence "all reflectionless measures carried by families of parallel hyperplanes" is false in general (see the first item of "Not recorded" below).
- F2: the masses determine the positions up to a translation and a dilation ("up to similarity" is wrong for the measures, because dilations also change the densities).
- F3: "none by growth" deleted; that no finite list of finitely parametrized families suffices is item (4) of the sheet; credits.
- G1, G2: an undefined macro; "light" defined by its formula.
- H1: passage to subsequences before Proposition prop:windowdiscrete(c) of the paper is applied (Section 5, Step 2 of A3).
- H2, H3: "merges no masses" means that the mass structure is kept; "exactly one rearrangement" is for given masses and positions of the two atoms.

## Known and new
- *Known.* Convexity of the finite problems and of one-dimensional energies along monotone maps; uniqueness among periodic families with given weights (paper `reflectionless-products`, Theorem thm:discreteunique); comparison of forces at an extremal gap for equal particles: Georgakopoulos and Kolountzakis, Proc. Amer. Math. Soc. 145 (2017), who also recall Ulam's remark that unequal masses allow equilibria that are not equally spaced. For equal particles on the whole line and summable forces two unrefereed texts of 2026 prove equal spacing: arXiv:2610.06944 (d^{−s}, 1 < s ≤ 2) and Zenodo 24794508 (all strictly decreasing summable forces; only its abstract and introduction could be read). The force d^{−β}, 0 < β < 1, is not summable and not covered.
- *New as far as we can tell*: items (30)–(32). Searches on 22 December: constructor (about 11:30 PT), auditor (11:46–12:11 PT; arXiv, full texts of the closest papers, web), blind reader (12:35–12:36 PT, after his proofs; the same closest papers).

## What stays open
Uniqueness for two-sided sequences that are not light; uniqueness up to affine maps for general mass structures on a half-line; non-periodic measures on the whole line with given ordered masses when atoms accumulate or a non-atomic part is present; measures that are not product measures.

## Not recorded on the sheet (one complete proof, no second check)
- **Half-hyperplanes** (`audit_hostile_A.md`, Sections 4 and 8): (x·e)_+^{(s−d+2)/2} H^{d−1}|_L, e a unit vector parallel to the hyperplane L, is reflectionless. Its growth exponent (s+d)/2 lies in (d−1,d), and it is neither a product measure of the sheet's class nor rotation invariant. This would answer two questions that the paper `reflectionless-products` leaves open after Problem prob:nonproduct.
- **No lower bound of order R^{1+β/2} at all scales** (`audit_hostile_A2.md`, 5.1): for w_j = 2^{2^j} the measure of item (30) has liminf ν([0,R])/R^{1+β/2} = 0. This would answer the "stronger question" after Conjecture conj:growth of the paper in the negative.
- **Regular variation** (`audit_hostile_A2.md`, 5.2): for the measures of item (30), ν([0,R]) is regularly varying if and only if the weights are light; so the index 1+β, left open in Theorem thm:regvar of the paper, does not occur there.
- **Monotonicity in n** (`blind_reconstruction_A.md`, remark after 7(d)): the normalized gaps of the confined equilibria of the first n particles decrease in n.

## Disclosures
The auditor opened only the statements file named in his task and no hints; no search result came from a copy of this repository. The blind reader reports that he opened only the statements files and the rules, and that no search result came from a copy of this repository.

## Record
12:39 PT. Sheet N060 (`problem.tex` md5 64511f637a873f71ee81b73c4ee9bcaa, 11 pages): progress partial (before and after), literature status STILL OPEN (unchanged). New: the summary at the head, items (30)–(32), a paragraph on equilibria of particles in "Previous results", "Still open", the line on the records, three references. Changed in older items: (5) (wording), (28) (irregular growth is settled by (29)), one remark on numerical evidence deleted (settled by (20)), and the labels of the passes removed.

Items of the sheet and passes of the project: (1)–(7) first; (8)–(10) second; (11)–(14) third; (15), (16) fourth; (17) fifth; (18) sixth; (19) seventh; (20) tenth; (21) eleventh; (22) twelfth; (23) thirteenth; (24) fourteenth; (25) fifteenth; (26) sixteenth; (27) seventeenth; (28) eighteenth; (29) nineteenth; (30)–(32) twentieth. The eighth and ninth passes have no item. Version n of `paper/reflectionless-products`: version 2 second pass, 3 third, 4 fourth, 5 fifth, 6 sixth, 7 seventh, 8 tenth, and so on up to 17 nineteenth.

Openness file `catalog/openness/B_riesz.md` (P111-Q2), index entry N060. No paper contains these results yet: `paper/reflectionless-products` (version 17, final) covers items (1)–(29), and `paper/reflectionless-growth` treats another problem (N055). No statement of an earlier paper becomes false or outdated by items (30)–(32); the side results under "Not recorded" would change `paper/reflectionless-products/main.tex`, lines 4672 and 4684.
