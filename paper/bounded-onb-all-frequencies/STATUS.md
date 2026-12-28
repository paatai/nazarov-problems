Curated by Paata Ivanisvili

# STATUS: "Bounded orthonormal bases for exponential sums with arbitrary frequencies"

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Date:** 03:53 PT, 22 December 2026. **Pages:** 22. **Target:** `targets/flat-orthonormal-bases` (problem N187; F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), p. 530, and arXiv:0912.3010v1, p. 2). Verdict of the target: `AUDIT.md` there.
- **Note of 28 December 2026, 13:01 PT:** a short paragraph at the end of Section 1.5 cites J. Sun, *Uniformly bounded orthonormal bases of holomorphic sections*, arXiv:2612.40884v1 (24 December 2026, unrefereed), a second proof of Proposition 5.8 for positive line bundles, by a different method (only its introduction was read). One new reference; no theorem, proof or number of a statement changed; still 22 pages. The new sentences were not read by the paper auditors.
- **md5:** `main.tex` 4f9895c5fbbec4c399c446ae475b6386, `main.pdf` 312e282e7b05b6fb168be34525fbe4aa (before the note: 8b3fcbe43be03ba27dd7cc27c5977110, e26f48e0661a563aa72045587479b914). The md5 of the PDF changes with every build.
- **Paper audits:** `AUDIT_paper_1.md` b566bbdec47f169f416a7d8cdc2c5d71 (last part: revision 2, ACCEPT WITH FIXES, 0 fatal, 0 major, 7 minor); `AUDIT_paper_2.md` 2fb89ffacbe01939a5738c0fa16e92a9 (Section 10: revision 2, ACCEPT WITH FIXES, 0 fatal, 0 major, 8 minor). Second check of the optional additions: `SECOND_CHECK_D_E.md` 02db1456b616e4a2477639458491cfed.
- **Changes against the audited revision 2:** `REVISIONS.md` (all 15 points of the two lists, with the text that was used).
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; there is no folder `code/`.
- `paper/bounded-onb-exponentials` (explicit weights and bases for special sets) stays. Its version 3.2 cites Corollary 2 and Theorem 5 of this paper; these numbers have not changed. **If they change, the older paper must be changed too.**

## Results

1. **Theorem 1.** For every multiset Z of N complex frequencies and every bounded interval J = (a,b), H(Z) has a basis, orthonormal in L²(J), with |u_j(x)| ≤ C d(x)^(−1/2), d the distance to the end points, C absolute. **Corollary 2.** For real frequencies: orthonormal in L²(3I), bounded by C on I. This answers the source without any perturbation of the inner product.
2. **Theorem 3.** Partition of every set of N real frequencies into consecutive groups of total diameter at most 10N/ε with two-sided L² inequalities. **Corollary 4.** A bounded almost orthonormal basis whose elements belong to single groups.
3. **Theorem 5.** Flat orthonormal bases: (a) subspaces of 𝔽ⁿ, coordinates at most CN^(−1/2); (b) C((1+log B)/N)^(1/2) for a family with |a_y| ≤ 1 and Bessel constant B; the order is best possible (Remark 5.5).
4. **Propositions 2.9, 2.10.** The weight e^(−2κ|x|) (elementary proof); an inner product between those of L²(I) and L²(3I) for which every orthonormal basis has an element of size N^(1/4)/5 on I.
5. **Proposition 2.11.** Single eigenvectors of ½(D+D*) can be large, also for real frequencies with mutual distances of at least π.
6. **Proposition 5.8.** Uniformly bounded orthonormal bases of H⁰(M,L^k) (conjecture of Shiffman for positive L).
7. **Proposition 5.9.** Orthonormal bases of subspaces V of the sums E_Λ of eigenfunctions of the Laplace operator on a compact Riemannian manifold, bounded by C_M(dim E_Λ/dim V)^(1/2).

## Which checks cover what

HA, HA2, HD = `audit_hostile_A.md`, `audit_hostile_A2.md`, `audit_hostile_D.md`; RA, RB, RC, RD = `blind_reconstruction_A.md` … `_D.md` (all in the target folder); P1, P2 = paper audits.

| paper | checks |
|---|---|
| Theorem 1, Corollary 2 | RC (first proof), HD (VALID), RD (independent proof); in the form of the paper: P1 and P2, every step derived again |
| Theorem 3 | HA2, RB (own proof), P1, P2 |
| Corollary 4 | P1, P2 |
| Theorem 5(a), (b) | HA, RA (exponent 1/2), P1, P2 |
| Remark 5.5, second paragraph | P1 (author of the text), P2 (own version, and cross-check) |
| Proposition 2.9 | RC, HD, P1, P2 |
| Proposition 2.10 | RC, HD, P1, P2; the new constants are from P2 and were computed again at the merge |
| Proposition 2.11 | P2 (author); `SECOND_CHECK_D_E.md` by the auditor of P1 (VALID); read line by line at the merge, with an independent numerical test |
| Propositions 5.7, 5.8 | P1 (author of the text), P2 (own version, and cross-check: VALID) |
| Proposition 5.9 | P2 (author); `SECOND_CHECK_D_E.md` by the auditor of P1 (VALID, corrections D1–D3 of the text applied); read line by line at the merge. Quoted theorems: [OCP] (4) and Theorem 3, [MOC] Theorem 2.3, [DTU] Theorem 2.3 were compared with the arXiv versions, [DR] and [Kus] with the abstracts; the original of [FM] was read only in the second check |
| Remarks 4.1, 4.2, 5.6 | P1, P2 |

## Deviations from the audits

- A1, R5 ("up to a factor 2") is not used, because A2, R3 changes Proposition 2.10 itself, so that no factor is needed.
- Section 1.6 combines two texts: the open question in the words of A1, R7, and the sentence on Proposition 2.11 from `optional_E.diff`.
- D3 of the second check: "this follows from" instead of "see" (reason in `REVISIONS.md`).
- Everything else is applied in the words of the audits.

## Choice of the proofs

- **Theorem 1.** The one-parameter family A_s, Rellich's theorem and the count of eigenvalues (Lemma 2.5) are from RC. The bound for one eigenfunction by a constant c and by weighted suprema of the Fourier integrals from x to b and from a to x (Lemmas 2.6, 2.7) is from RD. The identity (Lemma 2.4) and Lemma 2.3 are in both.
- **Theorem 3.** Proof of `constructor_A2.md`. **Theorem 5.** Proof of RA. **Proposition 5.8.** Text of P1.
