Curated by Paata Ivanisvili

# AUDIT — target `flat-orthonormal-bases` (N187; 21–22 December 2026, PT)

Bounded orthonormal bases for exponential sums with arbitrary frequencies. Earlier target on the same problem: `bounded-onb-exponentials` (explicit weights and constants for progressions, separated frequencies and some clusters; those results stay valid and stay on the sheet, shortened).

## Verdict (02:21 PT, 22 December): VERIFIED — N187 solved in the strongest form

**Theorem U.** There is an absolute constant C such that for every finite multiset Z of N complex numbers and every bounded interval J = (a,b) the space H(Z) = span{x^r e^{iζx} : ζ ∈ Z, 0 ≤ r < m(ζ)} has a basis u_1,…,u_N that is orthonormal in L²(J) and satisfies |u_j(x)| ≤ C d(x)^{−1/2}, d(x) = min(x−a, b−x). **Corollary:** for every finite set of real frequencies there is a basis, orthonormal in L²(3I), that is bounded by C on I.

The theorem was found while the weighted form (Theorem 9 of part A3) was being reconstructed; its first proof is Section 1 of `blind_reconstruction_C.md`.

| Statement | Proof | Hostile audit | Second, independent proof |
|---|---|---|---|
| **Theorem U, Corollary** | `blind_reconstruction_C.md`, Section 1 | `audit_hostile_D.md` (02:18 PT, 22 Dec): VALID; fixes in credits and wording only | `blind_reconstruction_D.md` (level 1, hints not opened; proofs on file at 02:00 PT, 22 Dec): PROVED as stated, complete |
| Part A: Theorem 1 (flat orthonormal bases), Theorem 2 (absorption), Theorem 3 (diam Ξ ≤ KN), Corollary 4 | `constructor_A.md` | `audit_hostile_A.md` (23:04 PT, 21 Dec): VALID; F1–F6 | `blind_reconstruction_A.md` (level 1; 22:21 PT, 21 Dec): VALID, with C_1(B) = C(1+log B)^{1/2} (exact order) and C_3(K) = C(1+log K)^{1/2} |
| Part A2: Theorem 5 (general inner product), Theorem 6 (decoupling of groups), Theorem 7 (k intervals), Corollary 8 (two clusters) | `constructor_A2.md` | `audit_hostile_A2.md` (00:15 PT, 22 Dec): VALID; F1–F5 | `blind_reconstruction_B.md` (level 2; 00:08 PT, 22 Dec): VALID, with C((1+K)k)^{1/2} in Theorem 7 |
| Part A3: Theorem 9 (a special weight, loss of a power of log log N) | `constructor_A3.md` | `audit_hostile_A3.md` (01:12 PT, 22 Dec): VALID; F1–F3 | `blind_reconstruction_C.md`, Section 2: VALID, with the exponent 1/2 in place of 4 |

**Superseded for the question of the sheet** by Theorem U: Theorem 3, Corollary 4, the first part of Theorem 5, Theorem 7, Corollary 8 and Theorem 9. Theorem 1 (flat orthonormal bases in finite-dimensional spaces) and Theorem 6 (decoupling of frequency groups) keep their own interest and are on the sheet as further results. Theorem 2 (absorption, known) is used in the proof of Theorem U.

**The two proofs of Theorem U.** Both use the self-adjoint operators D + (boundary terms) on H(Z) ⊂ L²(J), the identity ∫(x−a)|K(x,a)|²dx + ∫(b−x)|K(x,b)|²dx = N for the reproducing kernel, averaging over a parameter, the Carleson–Hunt theorem and absorption. They differ in the details: one parameter and a rank-two spectral shift against two parameters and the exact averaging formula for rank one; dyadic shells with a comparison point in each shell against truncations from the far end point. The recorder is the author of the hostile audits and read reconstruction D line by line after closing his report; he found no error in it.

## Files (md5)

- `blind_reconstruction_C.md`: 5ed653da3763e427bae674c02eedbfe9. `blind_reconstruction_D.md`: a28ad1435b8b90e866c54872be72e1d6. `audit_hostile_D.md`: 89efdc8649694cd96bba08a047903494.
- `constructor_A.md`: 7d3526b3a95f3f037f1d00aa210f027b as audited; cdfaa6f1adbbe72fc2de08185c9240d5 with Section 13 (errata).
- `constructor_A2.md`: 80e45797a6a337d2419abbbff9b737de as audited; 7751cca5995be3e66c06203eec3cbb62 with Section 12 (errata).
- `constructor_A3.md`: 7a198a087fa26c591d9c6aeedb9b3358 as audited; 77b391287f3a7b3e863c0dbddfa4a766 with Section 11 (errata).
- `audit_hostile_A.md`: f4cd13f6a36f199f99172d4995605d1c. `audit_hostile_A2.md`: 2b98c75af210b13ea1598948cff3e654. `audit_hostile_A3.md`: 4f8d782c724570190a3eb78f6f35f382.
- `blind_reconstruction_A.md`: 4440dabe06ca038192fdf02b21effd0c. `blind_reconstruction_B.md`: 8f5bb507c396a0228562c24cf025d0f5.
- `blind_statements_A.md`: c948c16cf4f9d378a2dad4cfa9d862b3. `_B.md`: c6e8db13a94ab8db7a9777f863947d28. `_C.md`: d169aebcad2fad29b363069b3eea84c5. `_D.md`: ff419c8710c78ee77edfa02e95cfef0c. `blind_hints_D.md`: e29df94db5196f82bc1803cf84ced566.
- Code (evidence only): `code_A*/`, `code_audit_A*/`, `code_audit_D/`, `code_blind_*/`.

## Fixes

- Parts A, A2, A3: applied in the errata sections of the constructor files and, as far as the statements are used, on the sheet.
- Theorem U (`audit_hostile_D.md`): F1, the averaging lemma is a formula of Birman and Solomyak (1975), see also Simon (1998): cited on the sheet. F2, the basis is constructed up to the choice of one parameter: said on the sheet. The file `blind_reconstruction_C.md` was left as it is; there F1 concerns the third bullet of Section 5.

## Why the word is "solved"

The source, F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), says after Theorem 1.1:

- published version, p. 530 (H is a subspace of L²(3I)): "find an (almost) orthonormal basis of the Hilbert space - or an appropriate perturbation of the Hilbert space - which consists of functions with universally bounded L^∞ norm, independent of N. […] However, we do not know a construction for such a basis in general".
- arXiv v1, p. 2: "find a perturbation of the inner product of H which permits an orthonormal basis consisting of functions with universally bounded L^∞ norm, independent of N. […] However, we do not know a construction for such a basis in general".

The Corollary gives an orthonormal basis of the Hilbert space H ⊂ L²(3I) itself, for all finite sets of real frequencies, with one absolute constant. No perturbation is needed, so every reading of the question is answered, including the weighted form C^{−1}1_I ≤ w ≤ C1_{3I} (with w = 1_{3I}), which the earlier versions of the sheet used. Two points are explained on the sheet:

- *The interval of the bound.* The bound holds on I, where the source needs it (H represents functionals v ↦ ∫_I f_I v). On all of 3I no uniform bound is possible: K(−1,−1) = N²/3 for polynomials of degree less than N.
- *Construction.* The basis is explicit up to one real parameter s ∈ [0,1]: at least half of all s are admissible; for such an s one diagonalizes the Hermitian matrix A_s and applies Haar matrices.

## Known and new

- *New as far as we can tell:* Theorem U and the identity above; Theorem 1 and Theorem 6; also the superseded Theorems 3, 5, 7, 9 and Corollaries 4, 8.
- *Known:* the Carleson–Hunt theorem; Rellich's theorem; averaging over a coupling constant (Birman–Solomyak 1975, Simon–Wolff 1986, Simon 1998); the formula for (d/dx)K(x,x) (Krein–Sobolev, Christoffel–Darboux); the eigenvectors are the analogue of Clark's orthonormal bases of model spaces (1972); absorption (Olevskii; Ovsepian–Pełczyński); the bound K(x,x) ≤ N/d(x) (Borwein–Erdélyi 2006). Theorem 1 is a finite form of a problem of Olevskii (1975), solved in the preprint arXiv:2608.12280 with a theorem of Ball and Prodromou (2009). For Theorem 6 see the credits in `constructor_A2.md`, Section 12.

## What stays open

Nothing of the question. Not known: good values of the constant; a proof without the Carleson–Hunt theorem; whether for real frequencies d^{−1/2} can be improved near the end points.

## Recorded

- `problems/N187-uniformly-bounded-orthonormal-basis-of-span-e-i/problem.tex`, `problem.pdf`: Theorem A (= Theorem U) with its complete proof, remarks, Theorems B (= Theorem 6) and C (= Theorem 1), the older explicit cases in short form. The first record (00:21 PT) had Theorem 5 as the main result.
- Openness list (`catalog/openness/G_prob_comb.md`, block P054-Q1), index entry, log and progress entries.
- The paper `paper/bounded-onb-exponentials` is not changed. Its main problem (a weight for all frequency sets), the localized case and the two-cluster problem are solved by Theorem U with the weight 1_{3I}; the paper calls them open.
