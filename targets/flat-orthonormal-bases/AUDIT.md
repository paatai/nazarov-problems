Curated by Paata Ivanisvili

# AUDIT — target `flat-orthonormal-bases` (N187; 21–22 December 2026, PT)

Bounded orthonormal bases for exponential sums with arbitrary frequencies. Earlier target on the same problem: `bounded-onb-exponentials` (explicit weights for progressions, separated frequencies and some clusters; those results stay valid and stay on the sheet).

## Verdict (00:21 PT): VERIFIED — N187 solved in the form in which the source asks the question

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Part A: Theorem 1 (flat orthonormal bases), Theorem 2 (absorption), Theorem 3 (diam Ξ ≤ KN, inner product of L²(3I)), Corollary 4 | `audit_hostile_A.md` (23:04 PT, 21 Dec): all VALID; F1–F6 in credits, wording and remarks; a second proof of the key lemma | `blind_reconstruction_A.md` (level 1; 22:21 PT, 21 Dec): all VALID, own complete proofs, with the sharp order C_1(B) = C(1+log B)^{1/2} and C_3(K) = C(1+log K)^{1/2} |
| Part A2: Theorem 5 (all frequency sets, general inner product), Theorem 6 (decoupling of groups), Theorem 7 (k intervals, inner product of L²(3I)), Corollary 8 (two polynomial clusters) | `audit_hostile_A2.md` (00:15 PT, 22 Dec): all VALID; F1–F5 in credits, wording and notation | `blind_reconstruction_B.md` (level 2; 00:08 PT, 22 Dec): all VALID, own complete proofs, with C_7(K) = C(1+K)^{1/2} and k^{1/2} in place of k |

The two proofs of each part are different: Gaussian measure on slabs with a multi-scale choice against smooth cut-offs with the Cramér–Rao inequality (Theorem 1); a $\bar\partial$-correction supported on part of a gap against the Cauchy integral over one vertical line, and contact set against maximal function of the swept-out mass (Theorem 6). The recorder read both reconstructions line by line as third reader and found no error.

## Files (md5)

- `constructor_A.md`: 7d3526b3a95f3f037f1d00aa210f027b as audited; cdfaa6f1adbbe72fc2de08185c9240d5 with the new Section 13 (errata F1–F6, remarks).
- `constructor_A2.md`: 80e45797a6a337d2419abbbff9b737de as audited; 7751cca5995be3e66c06203eec3cbb62 with the new Section 12 (errata F1–F5, remark).
- `audit_hostile_A.md`: f4cd13f6a36f199f99172d4995605d1c. `audit_hostile_A2.md`: 2b98c75af210b13ea1598948cff3e654.
- `blind_reconstruction_A.md`: 4440dabe06ca038192fdf02b21effd0c. `blind_reconstruction_B.md`: 8f5bb507c396a0228562c24cf025d0f5.
- `blind_statements_A.md`: c948c16cf4f9d378a2dad4cfa9d862b3. `blind_statements_B.md`: c6e8db13a94ab8db7a9777f863947d28.
- Code (evidence only): `code_A/`, `code_A2/`, `code_audit_A/`, `code_audit_A2/`, `code_blind_A/`, `code_blind_B/`.

## Fixes

All fixes of both audits are applied: in the errata sections of the two constructor files and on the sheet. No fix changes a statement or a proof.

## Why the word is "solved" and not "partial"

The source, F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), says after Theorem 1.1:

- arXiv v1, p. 2: "A different approach to proving these bounds is to find **a perturbation of the inner product of H** which permits an orthonormal basis consisting of functions with universally bounded L^∞ norm, independent of N. […] However, we do not know a construction for such a basis in general".
- published version, p. 530 (there H is a subspace of L²(3I)): "find an (almost) orthonormal basis of the Hilbert space - or **an appropriate perturbation of the Hilbert space** - which consists of functions with universally bounded L^∞ norm, independent of N. […] However, we do not know a construction for such a basis in general".

So the source asks for a perturbed inner product. It fixes no class of perturbations, and it does not mention a weight. The weighted form, C^{−1}1_I ≤ w ≤ C1_{3I}, is our own reading; the sheet had it as the first form and the general inner product, C^{−1}‖v‖²_{L²(I)} ≤ ⟨v,v⟩_* ≤ C‖v‖²_{L²(3I)}, as the second form in parentheses. Theorem 5 gives the second form for every finite set of real frequencies, with multiplicities, with one absolute constant, and this is enough for the purpose of the source (the bound (4) of its Theorem 1.1 follows; see `audit_hostile_A2.md`, F1). Therefore: **solved**. The sheet now states the question with a general inner product and the weighted form as a refinement, which is open in general.

One reservation is stated on the sheet: the theorem gives existence. The source writes "we do not know a construction"; an explicit basis is not given.

## Known and new

- *New as far as we can tell:* Theorems 1, 3, 5, 6, 7 and Corollaries 4, 8.
- *Known:* Theorem 2 (Olevskii; Ovsepian–Pełczyński). Theorem 1 is a finite form of a problem of Olevskii (1975), which was solved in the preprint arXiv:2608.12280 with a theorem of Ball and Prodromou (2009); the preprint gives functions on (0,1), not an orthonormal basis of N vectors. Superharmonic majorants for the construction of entire multipliers: Koosis (1983). Two-sided inequalities for groups of close frequencies: Vasyunin, Baiocchi–Komornik–Loreti, Avdonin–Ivanov, for groups of bounded size with constants depending on it; almost orthogonal groups of arbitrary frequencies with diameters bounded by powers of N: arXiv:2608.06385.
- On the sheet two dependences on parameters are sharper than in the constructor's files: C(Kk)^{1/2} in Theorem 7 (proved in the audit and in reconstruction B by different arguments), and C(1+log K)^{1/2} for k = 1 and C((1+log B)/N)^{1/2} in Theorem 1 (proved in reconstruction A; checked by the recorder; the constructor has the exponent 4 in place of 1/2).

## What stays open

- The weighted form for general frequency sets with an absolute constant. Known for a weight: progressions, separated frequencies, subsets of coarse lattices, polynomial clusters with large gaps (explicit weights, target `bounded-onb-exponentials`); frequencies in k intervals of total length at most KN (w = 1_{3I}, constant C(Kk)^{1/2}); every Ξ with the constant C(1+log⁺(diam Ξ/N))^{1/2} (w = 1_{3I}).
- `constructor_A3.md` (00:05 PT, 22 December) claims a weight for every Ξ with a loss of (log log N)⁴. It is not covered by this verdict; its audit and blind reconstruction are under way, and nothing on the sheet refers to it.
- Explicit bases.

## Recorded

- `problems/N187-uniformly-bounded-orthonormal-basis-of-span-e-i/problem.tex`, `problem.pdf`: new title (a perturbation of the inner product instead of a bounded change of density), question restated with a general inner product, Theorems A–D (= Theorems 5, 6, 7 with Corollary 8, and 1), items (1)–(7) of the earlier target as cases with explicit weights, new list of open points.
- Index entry, openness list (`catalog/openness/G_prob_comb.md`, block P054-Q1), progress log.
- The paper `paper/bounded-onb-exponentials` is not changed. It calls the general case, the localized case beyond progressions and the case of two large clusters open; these statements are outdated for a general inner product, and the last two also for the weight 1_{3I}.
