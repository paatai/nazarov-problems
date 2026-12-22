Curated by Paata Ivanisvili

# STATUS: "Bounded orthonormal bases for exponential sums with arbitrary frequencies"

Status: revision 1 (02:16 PT, 22 December 2026), fixes of both paper audits applied, waiting for the confirmations of the two auditors

- **Pages:** 17. **Target:** `targets/flat-orthonormal-bases` (problem N187; F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), p. 530, and arXiv:0912.3010v1, p. 2). Verdict of the target: `AUDIT.md` there.
- **md5 of revision 1:** `main.tex` 549b102c60c9370409dd01cd7f608efa, `main.pdf` 463ffd934040ec58e7c45085b46fa437. The md5 of the PDF changes with every build.
- **Draft 1, the audited text:** `main.tex` bac6b093a9312d2828c2e441cb6aaf4f, `main.pdf` 53b4551c66957d701dbf4f3de5d9811d, 16 pages.
- **Paper audits:** `AUDIT_paper_1.md` (143996844e44aa348addcb55dc776f57): ACCEPT WITH FIXES, fatal 0, major 1, minor 7. `AUDIT_paper_2.md` (bcb51be2b8250cbb0ae4a09e248b0e67): ACCEPT WITH FIXES, fatal 0, major 0, minor 9.
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; there is no folder `code/`.
- The older paper `paper/bounded-onb-exponentials` (explicit weights and bases for special sets) stays; it is cited in Section 1.4. Its version 3.1 refers to this paper (Theorems 1, 3, 4, Corollary 5). **If the numbers of these statements change, the older paper must be changed too.**

## Results

1. **Theorem 1.** For every multiset of N real frequencies: an inner product on H(Ξ) between C⁻¹‖·‖²_{L²(I)} and C‖·‖²_{L²(3I)}, and an orthonormal basis for it that is bounded by C on I; C absolute.
2. **Theorem 2.** For every ε > 0 a partition of Ξ into consecutive groups of total diameter at most 10N/ε, with two-sided L² inequalities between v on J and its components on J^ε (and conversely), for all Borel sets J, with an absolute constant.
3. **Theorem 3.** (a) Every N-dimensional subspace of 𝔽ⁿ has an orthonormal basis with coordinates at most CN^{−1/2}. (b) The same for a family of vectors with |a_y| ≤ 1 and Bessel constant B: C((1+log B)/N)^{1/2}. Form (1.6), without |a_y| ≤ 1: C(B/N)^{1/2}.
4. **Theorem 4.** Orthonormal bases in L²(3I): (a) k intervals of total length at most KN: bound C(Kk)^{1/2} on I; (b) every Ξ: C(1+log⁺(diam Ξ/N))^{1/2}.
5. **Corollary 5.** Two polynomial clusters of any sizes at any distance: absolute constant in L²(3I).

Section 1.5 (what stays open): explicit bases; an inner product given by a weight for general Ξ.

## Revision 1: fixes of the paper audits

All required fixes of both audits are applied (`code_audit1/fixes.diff`, `code_audit2/fixes.diff`). No statement, no proof step that was called wrong and no number of a statement or equation changed; only the numbers in the bibliography are different.

| Point | Audit 1 | Audit 2 | Text used |
|---|---|---|---|
| Literature on uniformly bounded orthonormal bases (new paragraph in Section 1.4; Bo1, Bo2, DR, GFR, MOC, Sh, WZZ) | M1 | F6 | audit 1 |
| Question asked publicly in 2014 (one sentence, MOv) | M1 | – | audit 1 |
| Description of the older paper | 1 | F5 | audit 1, with one comma more |
| Point masses in Section 3 are a standard method (Yu, LM) | 2 | – | audit 1; "(Russian)" added to Yu |
| Only one arXiv version of the source | 3 | F2 | identical |
| Number of the theorem of Ball and Prodromou omitted | 4 | F3 | audit 2 |
| Convention on constants holds for all later sections | 5 | – | audit 1 |
| (S3) called Jensen's formula | 6 | – | audit 1 |
| Remark 4.2: multiplicities now n_j; "sparse at every scale" | 7 | F7 | both |
| Lemma 2.1: orthogonality of the Haar columns written out | – | F1 | audit 2 |
| Remark 2.7: credit for nets on spheres | – | F4 | audit 2 |
| Groups of close frequencies: Vasyunin (Va) | – | F8 | audit 2 |
| Abstract: "considered … could construct …, but not in general" | – | F9 | audit 2 |

The bibliographic data of the new items were compared with the public databases.

**Not applied:** the optional additions (`code_audit1/optional_1.diff`, `optional_2.diff`, `code_audit2/optional_A.diff`, `optional_B.diff`, `optional_C.diff`). They wait for the cross-check of the other auditor and for the decision how the paper treats Theorem U (see the end of this file).

## Which checks cover what

A, A2 = `constructor_A.md`, `constructor_A2.md`; HA, HA2 = `audit_hostile_A.md`, `audit_hostile_A2.md`; RA, RB = `blind_reconstruction_A.md`, `blind_reconstruction_B.md`. "Recorder" = the third reading recorded in `AUDIT.md`.

| paper | target | checks |
|---|---|---|
| Theorem 1 | A2 Theorem 5 | HA2, RB |
| Theorem 2 | A2 Theorem 6 | HA2, RB (own proof) |
| Theorem 3(a), and (b) with some power of 1+log B | A Theorem 1 | HA, RA (own proof) |
| Theorem 3(b) with the exponent 1/2 | RA Theorem 1 | RA (found there), recorder |
| Theorem 4(a), constant C(Kk)^{1/2} | A2 Theorem 7 (constant C(K)k) | HA2 and RB, both with (Kk)^{1/2} |
| Theorem 4(b) with the exponent 1/2 | A Theorem 3 (exponent 4), RA §5.5 | RA, recorder; HA for the exponent 4 |
| Corollary 5 | A2 Corollary 8 | HA2, RB |

**Points that only one check covered before the paper audits, or whose proof in the paper is new.** Both paper audits found all of them complete and correct.

- The exponent 1/2 in Theorem 3(b) and in Theorem 4(b), and Proposition 2.6: from RA, read by the recorder and by the writer.
- Remark 2.7 (the order in B is best possible): net argument of HA and RA, short version by the writer.
- Remark 2.8 (Gram matrices of bounded functions): easy consequence of Theorem 3; credit in Section 1.4.
- Remark 4.1 (J^ε cannot be replaced by J): the fact is in HA2, Section 7; the proof with squares of Fejér kernels is new.
- Remark 4.2 (long gaps are not enough): from A2; RB has a related example.
- Lemmas 5.1 and 5.2: the functionals (Taylor coefficients) are those of RA; the growth lemma through Turán's lemma and the Poisson integral is a combination made for the paper, with all norms on (−1/2, 3/2).

## Choice of the proofs

- Theorem 3 (Section 2): proof of RA (Gaussian measure with smooth cut-offs, Cramér–Rao inequality, halving). It is shorter than the proof of A and gives the sharp order in B. Absorption (Lemmas 2.1, 2.2): RA's form with the constant 8.
- Theorem 2 (Sections 3, 4): proof of A2 (obstacle problem, atomization, ∂̄-correction on part of a gap). RB's proof (a Cauchy integral over one vertical line, a maximal function) is not used.
- Theorem 1 (Section 6): A2, with ε = 1/4 and the functionals of Section 5.
- Theorem 4(a) (Section 7): merging of the groups along bridged gaps, from RB; it gives (Kk)^{1/2} directly.

## Deviations from the reports

- I_1 = [−1/2, 3/2] is used for the inner product of the groups; J^ε for general Borel sets J.
- The number of groups, their diameters and the choice of the compact sets A_j are treated with the set E′ (contact set minus neighbourhoods of the zeros λ_k); the letter E_0 of A2, used there for two objects (F4 of HA2), does not occur.
- Numerics of the target folder are not mentioned.
- The exponent 4 of the constructor is replaced by 1/2 throughout.

## Corrections demanded by the checks (all included)

- HA F1, F5 and HA2 F2: Olevskii's problem, Kashin–Szarek, Kashin, Pisier, Liehr–Taylor–Yu, Ball–Prodromou; Avdonin–Moran, Baiocchi–Komornik–Loreti, Avdonin–Ivanov (groups of bounded size); Cai–Chen–Shao–Wang (groups for arbitrary frequencies); Koosis (superharmonic majorants).
- HA F2, F3, F4, F6 concern text that is not in the paper (questions called unanswered, a remark on random bases, numerics, sheet text).
- HA2 F1: both wordings of the source are quoted (published version and arXiv version 1); "existence, not a construction" is said in the abstract and in Section 1.5.
- HA2 F3: the statement on the angle is proved (Remark 4.1). HA2 F4: notation.

## What a referee should check first

1. Proposition 3.1, Steps 4–6: V(b+iy) ≤ a|y| at every contact point, the density at most a/π, and |ℝ∖E| ≤ πN/a.
2. Section 4.2: the bound for Σ_j|m_j|² does not depend on the number of groups (the sets A_j are disjoint and have equal length), and the multiplicities in (4.3).
3. Lemma 2.4 and Lemma 2.5: the Cramér–Rao step and the choice of half of the remaining dimensions; Proposition 2.6: the sum over all blocks and the last block.
4. Lemma 5.1: the constant e^{C_3T|t|} with T = max(n, ℓ), without a factor that depends on n.
5. Section 6: only the average over all groups is bounded; absorption is applied to the whole space H(Ξ).
6. Section 1.4: the credits, in particular the relation of Theorem 3 to the problem of Olevskii.

## Theorem U (open decision)

`targets/flat-orthonormal-bases/blind_reconstruction_C.md`, Section 1, proves that H(Ξ) has for every finite multiset Ξ an orthonormal basis in L²(3I) itself that is bounded on I by an absolute constant. `blind_reconstruction_D.md` has an independent proof; `audit_hostile_D.md` is a draft with the verdict VALID. This statement contains Theorem 1, Theorem 4 and Corollary 5 of the present text and answers the question that Section 1.5 leaves open. **So revision 1 must not become final without a decision how the paper treats it.** Proposal of the writer: a new Section 2, as the main theorem.
