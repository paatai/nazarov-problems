Curated by Paata Ivanisvili

# STATUS: "Bounded orthonormal bases for exponential sums with arbitrary frequencies"

Status: revision 2 (02:28 PT, 22 December 2026): new main theorem (Theorem U of the target), fixes of both paper audits applied; waiting for the second reading of the changed parts by both paper auditors

- **Pages:** 20. **Target:** `targets/flat-orthonormal-bases` (problem N187; F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), p. 530, and arXiv:0912.3010v1, p. 2). Verdict of the target: `AUDIT.md` there.
- **md5 of revision 2:** `main.tex` e8ea304fa45f861cb6cee5b5e5b67633, `main.pdf` 1686fe1163447f09380e3e5eaa78cef8. The md5 of the PDF changes with every build.
- **Revision 1** (fixes only; confirmed word by word by both auditors: `AUDIT_paper_1.md`, last part; `AUDIT_paper_2.md`, Section 9): `main.tex` 549b102c60c9370409dd01cd7f608efa. **Draft 1** (the audited text): `main.tex` bac6b093a9312d2828c2e441cb6aaf4f.
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; there is no folder `code/`.
- `paper/bounded-onb-exponentials` (explicit weights and bases for special sets) stays. Its version 3.2 cites Corollary 2 and Theorem 5 of this paper. **If these numbers change, the older paper must be changed too.**

## Results

1. **Theorem 1.** For every multiset Z of N complex frequencies and every bounded interval J = (a,b), H(Z) has a basis, orthonormal in L²(J), with |u_j(x)| ≤ C d(x)^(−1/2), d the distance to the end points, C absolute. **Corollary 2.** For real frequencies: orthonormal in L²(3I), bounded by C on I. This answers the source without any perturbation of the inner product.
2. **Theorem 3.** Partition of every set of N real frequencies into consecutive groups of total diameter at most 10N/ε with two-sided L² inequalities. **Corollary 4.** A bounded almost orthonormal basis whose elements belong to single groups.
3. **Theorem 5.** Flat orthonormal bases: (a) subspaces of 𝔽ⁿ, coordinates at most CN^(−1/2); (b) C((1+log B)/N)^(1/2) for a family with |a_y| ≤ 1 and Bessel constant B; the order is best possible (Remark 5.5).
4. **Propositions 2.9, 2.10.** The weight e^(−2κ|x|) (elementary proof); an inner product between the two norms for which every orthonormal basis has an element of size N^(1/4)/4 on I.
5. **Proposition 5.8.** Uniformly bounded orthonormal bases of H⁰(M,L^k) (conjecture of Shiffman for positive L).

## What the auditors have to read in revision 2

New or changed against revision 1:

| Part | Source |
|---|---|
| Abstract, Sections 1.1–1.6 | rewritten; Theorem 3 and Theorem 5 are Theorems 2 and 3 of revision 1, unchanged; the paragraphs of Section 1.5 on groups of frequencies, on Olevskii's problem and on Rudin's problem are those of revision 1 with two sentences more (Section 5.5; Cayley graphs) |
| Sections 2.2–2.6, Remark 2.8 (proof of Theorem 1) | see "Choice of the proofs" |
| Section 2.7 (Propositions 2.9, 2.10) | `blind_reconstruction_C.md`, Proposition 1.4 and Example 3.1 |
| Proof of Corollary 4 (end of Section 4.3) | new; six lines from Theorems 1 and 3 |
| Remark 5.5, second paragraph | `code_audit1/optional_2.diff`; the last sentence (complex scalars) is new, after the cross-check in `AUDIT_paper_1.md` |
| Section 5.5 (Propositions 5.7, 5.8) | `code_audit1/optional_2.diff`; the proof of Proposition 5.7 contains the step that was form (1.6) of revision 1 |
| Bibliography | new: AGKLS, AK, BS, Ca, CK, Cl, Er, Gr, Hu, Kat, SSZ, Si, Sz; no longer cited: Na, Tu |

Unchanged against revision 1 (compared by a program): Section 3; Section 4 except for the proof of Corollary 4 and the definition of the space of polynomials in Remark 4.1; Sections 5.1–5.4 (Sections 2.2–2.5 of revision 1) except for the name C_3 instead of C_0 and the addition to Remark 5.5; Section 2.1, where the order of the matrix is now called n instead of D.

Removed, because Theorem 1 contains them: Theorem 1 (general perturbed inner product; now the remark after Corollary 4), Theorem 4 and Corollary 5 (inner product of L²(3I) with constants depending on k, K or diam Ξ/N) of revision 1, with Lemmas 5.1, 5.2 and Sections 6, 7. For the same reason `optional_1.diff` and `optional_A.diff` are not used.

**Please check first**

1. Lemma 2.4 and (2.3): the exact identity ∫((x−a)|k_a|² + (b−x)|k_b|²) = N.
2. Lemma 2.5: at most two eigenvalues pass a point λ.
3. Lemma 2.6: Lemma 2.3 is applied to the intervals [a+ℓ_(i+1), b], with integrals that end at b.
4. Lemma 2.7: the function c is constant, and F does not depend on s and j. The combination of these two lemmas with Lemma 2.5 is not in this form in the reports.
5. Section 1.5: credits for the ingredients of Theorem 1 (Carleson, Hunt; Rellich; Birman–Solomyak, Simon; Krein–Sobolev identity; Clark; Borwein–Erdélyi, Erdélyi; Christ–Kiselev).
6. Proposition 5.8: the claim that Shiffman's conjecture was open. Searches by both paper auditors and by the writer found no earlier proof outside projective space.

## Which checks cover what

HA, HA2, HD = `audit_hostile_A.md`, `audit_hostile_A2.md`, `audit_hostile_D.md`; RA, RB, RC, RD = `blind_reconstruction_A.md` … `_D.md`; P1, P2 = paper audits.

| paper | checks |
|---|---|
| Theorem 1, Corollary 2 | RC (first proof), HD (VALID), RD (independent proof), P1 (read Section 1 of RC line by line), writer line by line |
| Theorem 3 | HA2, RB (own proof), P1, P2 |
| Corollary 4 | writer only; to be read |
| Theorem 5(a), (b) | HA, RA (exponent 1/2), P1, P2 |
| Remark 5.5, second paragraph | P1 (`optional_2`), P2 (`optional_C`, own version, and cross-check of P1): VALID |
| Propositions 2.9, 2.10 | RC, HD (VALID) |
| Propositions 5.7, 5.8 | P1 (`optional_2`), P2 (`optional_B`, own version, and cross-check of P1: VALID); the writer had found the same proof independently |
| Remarks 4.1, 4.2, 5.6 | P1, P2 |

## Choice of the proofs

- **Theorem 1.** The one-parameter family A_s, Rellich's theorem and the count of eigenvalues (Lemma 2.5) are from RC. The bound for one eigenfunction by a constant c and by weighted suprema of the Fourier integrals from x to b and from a to x (Lemmas 2.6, 2.7) is from RD; it avoids the comparison points y_S of RC. The identity (Lemma 2.4) and Lemma 2.3 are in both. The constants (4C_0, 9+27mF, 9+216C_0) were computed again. A numerical test of Lemma 2.7 and of the constancy of c on four sets (not stored) agrees.
- **Theorem 3.** Proof of `constructor_A2.md` (obstacle problem, atomization, correction with the ∂̄-equation).
- **Theorem 5.** Proof of RA (Gaussian measure with smooth cut-offs, Cramér–Rao inequality, halving).
- **Proposition 5.8.** Text of P1, as recommended by P2.

## Fixes of the paper audits (all applied in revision 1 and kept)

| Point | Audit 1 | Audit 2 | Text used |
|---|---|---|---|
| Literature on uniformly bounded orthonormal bases | M1 | F6 | audit 1 |
| Question asked publicly in 2014 (MOv) | M1 | – | audit 1 |
| Description of the older paper | 1 | F5 | audit 1, with one comma more |
| Point masses in Section 3 are a standard method (Yu, LM) | 2 | – | audit 1 |
| Only one arXiv version of the source | 3 | F2 | identical |
| Number of the theorem of Ball and Prodromou omitted | 4 | F3 | audit 2 |
| Convention on constants holds for all later sections | 5 | – | audit 1 |
| (S3) called Jensen's formula | 6 | – | audit 1 |
| Remark 4.2: multiplicities now n_j; "sparse at every scale" | 7 | F7 | both |
| Lemma 2.1: orthogonality of the Haar columns written out | – | F1 | audit 2 |
| Remark 5.5: credit for nets on spheres | – | F4 | audit 2 |
| Groups of close frequencies: Vasyunin (Va) | – | F8 | audit 2 |
| Abstract: "considered … could construct …, but not in general" | – | F9 | audit 2, adapted to the new abstract |

Fixes of HD: F1 (Birman–Solomyak and Simon cited), F2 (the basis is computable up to one parameter: Section 1.2 and end of Section 2.6).

**Optional additions.** Used: `optional_2.diff` without the remark on subspaces with small projections (P2: correct, but the counterexample is already public). Not used: `optional_1`, `optional_A` (superseded by Theorem 1), `optional_B`, `optional_C` (the versions of audit 1 are used).

The bibliographic data of all new items were compared with public databases.

## Source files (md5)

`blind_reconstruction_C.md` 5ed653da3763e427bae674c02eedbfe9, `blind_reconstruction_D.md` 2b35c29e0d76692b7150669ffe4170d8, `audit_hostile_D.md` 89efdc8649694cd96bba08a047903494, `blind_reconstruction_A.md` 4440dabe06ca038192fdf02b21effd0c, `constructor_A2.md` as audited 80e45797a6a337d2419abbbff9b737de, `AUDIT_paper_1.md` 65b2d01945e99bb9c4ec6353eae084af, `AUDIT_paper_2.md` 2c944308c6616fe8ca9fa61df596a1f8.
