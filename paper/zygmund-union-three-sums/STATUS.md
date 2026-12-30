Curated by Paata Ivanisvili

**Later result (30 December 2026, 06:41 PT; the paper stays FINAL and is not changed).** `paper/zygmund-union-lambda-q` (draft), Theorem 1.1, contains Theorem 1.1 of this paper. Lemma 4.1 and the first part of Proposition 3.1 are used there; the open questions of Section 8 are smaller now.

**Later result (30 December 2026, 09:45 PT; the paper stays FINAL and is not changed).** Not in a paper: `targets/union-two-spectra-6/constructor_B4_v2.md` (hostile audit valid, blind reconstruction passed; sheet N132, item (xxiv) and Theorem F). Remark 6.2: whether c(R) > 0 for some R is still not known, but it has a simpler form now: c(R) > 0 if and only if κ(R) = inf‖α² − β²‖ > 0, with the same α, β and without the function w. For R = 1 the question is whether two disjoint B₂-sets with weights can have almost all of their weighted sums of pairs in common. Section 8: a pair can be reduced by a bounded number of B₃-sets, not only if one of the two sets is a union of them.

# STATUS: paper/zygmund-union-three-sums

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Zygmund's inequality for unions of spectra: sets with unique sums of three elements". **Version 1.1, final**, 30 December 2026, 05:16 PT. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-6`.

| | |
|---|---|
| Pages | 11, 15 references, `amsart` |
| `main.tex` | md5 `f97f7966a596335872ac3b06387b36a6` |
| `main.pdf` | md5 `6dbbe08b552a351c9dbb01fd2dd74422` (contains a time stamp) |
| version 1.0, read by both auditors | md5 `3c9b2269838e621ed5b0c1abb1c8dc8c` |
| `AUDIT_paper_1.md` | md5 `412c1e8543bf9897ce5218ac849bfa2b`: 3 minor (N1–N3), 3 cosmetic (C1–C3), 3 optional; programs `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `ebeb8f9f2507e85aae570107cb554100`: 3 minor, 1 on the state of the sheet, 6 optional; programs `code_audit2/` |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull boxes. The 40 labels of version 1.0 keep their numbers. Every changed place was read again in the PDF. All changes with literal texts: `REVISIONS.md`.

**Checks.** Both auditors derived again every statement of version 1.0, also the printed proofs that had two readers only (table below), and compared all quotations from the companion papers. The merger is the author of audit 1.

**The strengthening O1 (Lemma 4.2, Corollary 4.3) is included.** One of the two spectra may be any union of boundedly many sets with bounded Sidon constant (harmonic analysis), not only a lacunary sequence. The proof is complete and short (25 lines): the decomposition is Bourgain's (1983, Prop. 3.1, 3.2), extended from the coefficients −1, 0, 1 to coefficients up to h; the rest is Theorem 1.1. *Who read it:* it was found by paper auditor 1, who is also the merger; auditor 2 did not see it. One further independent reader (a fresh reader who saw only the page with the statement and proof) derived it again: correct, five points of wording, all applied. Rudin's inequality with the constant S·q^{1/2} is quoted from [Ru, Theorem 3.1] as in [Iv3, Lemma 6.1].

| Place | Content | Source |
|---|---|---|
| Theorem 1.2 (i), (ii) | "common bound" | N1, A2-1 (text of A2) |
| 1.1 | the question is quoted verbatim; [Iv2, Theorem 1] | A2-2, C3 |
| Remark 6.2 | c(1) < 0.18 with coefficients; `code_audit1/c1_bound.py`: ‖α−wβ‖ ≤ 0.1754 with a bound for the error | N3; the value was found by both auditors |
| Section 8, first sentences | open for general pairs; neither set a union of B_3-sets | N2, A2-3 (text of A2, "bounds are known only") |
| 1.3, 6.2 | Mikheev; Hare: uniformizable Λ(2)-sets | C1, C2 |
| 1.2, 1.3, 3 | a_(k+1) ≥ 3a_k; [Iv4, Corollary 1.2(a)]; [Iv6, Lemma 2.1] not needed; "hexagon" defined | A2-O5, O3 and A2-O3, A2-O2, A2-O4 |
| end of 4.2 | explicit N and ε for J = 2 | A2-O1, first half |
| 4.3; abstract; 1.2; three references | Sidon constants | O1, O2 |

Every necessary correction is applied. **Not applied:** the explicit function F_(2,R) of A2-O1 (last step checked in outline only). **Not opened:** Mikheev, Zygmund, Nazarov 1993, Rudin 1960, Bose–Chowla, Stevenhagen–Lenstra, Frenkel; Nazarov's sentence is quoted from the sheet.

# Record of version 1.0 (30 December 2026, 03:31 PT)

**What is new:** one B_3-set and one arbitrary set from Z_R (more generally, finitely many B_3-sets and one set from Z_R): a bound that depends only on mu(E), for ALL E of positive measure. **What stays open:** two sets that are both only in Z_R (already two B_2-sets), mu(E) <= 1/2.

## Sources
T1 = `n132_6B_audit_version.md` (md5 69b058e1b00b6295241e9277671cb207), T2 = `n132_B2new_audit_version.md` (f35d3f4a3950c35ae73df538a106e7ac), H1, H2 = hostile audits (ce8dfb65a15bfab328b55d4546a9d474, ae748cc5d0d521b602ceb4302c8ff736), B1, B2 = blind reconstructions, level 1 (a914a768a3b021542b162609df8728ce, 8ae78cd808cd15e83012764e468253d5), I = integrator (writer of this draft).
Quoted without proof: [Iv4, Lemma 2.2 with Lemma 2.1(b)], [Iv4, Theorem 8.1(a)], [Iv5, Theorem 1.2(b)] (only in Section 5), [Iv6, Proposition 5.1] (only for J >= 3), [Iv6, Corollary 1.4(a)] (one remark). [Iv2, Section 1.8] is quoted for an open question that Theorem 1.1 answers. All these papers are final.

## Who checked what
| Statement of the paper | Statement checked by | The proof that is printed | Printed proof read by |
|---|---|---|---|
| Theorem 1.1 | H2, B2 | B2, Section 3 (same plan as T2) | B2 (author), I |
| Prop. 3.1 | H2, B2 (T2 has 2N^{-1/2} in place of 2/N; H2 has 3/N) | B2 | B2 (author), I, small computer test |
| Lemma 4.1 and direct proof for J = 2 | H2 (own proof, H2 Section 3.2) | H2, written in full by I | H2 (author), I, small computer test |
| Prop. 5.1 (second route for J = 2) | H1 (own proof, Supplement S) | H1 | H1 (author, with computer tests), I |
| Theorem 1.2 | H1, B1 | B1, with the explicit threshold 1/2-c(R)^2/4 | B1 (author), I |
| Prop. 6.3 (known: Hare 1988, Theorem B) | H1, B1 | B1 | B1 (author), I |
| Prop. 1.3 | H1, B1 | B1 (avoids issue 2 of H1) | B1 (author), I |
| Theorem 1.4, Lemmas 7.1-7.3 | H1, B1 | B1 | B1 (author), I |
| Remark 7.4 | H1 | H1, written in full by I | H1 (author), I |
| Remark 8.1 | H2 (Section 5) | I | I |

So most printed proofs were read by two readers only (their author and I). **The two paper audits must check them line by line.**

## Points to attack first
1. Prop. 3.1: the list of hexagons (only two cyclic permutations), Case 2 (which five numbers determine a term), the lower bound of the eigenvalues of Z.
2. Section 4.1: order of the constants (eta_0 must not depend on L and R) and the use of S and -S.
3. Lemma 4.1: number of representations of r != 0, k; lower bound for the integral over E.
4. Section 5: the hypothesis of [Iv5, Theorem 1.2(b)] with D_0 = 0; the count of the quadruples in (c).
5. Prop. 6.3, Step 1 (the sum of |c(k)|) and Step 2; Section 6.3 (limit group).
6. Lemma 7.3 (one step of the descent) and the hereditary classes.
7. Credit: B_h-sets, cubes of Gram matrices, Hare, Mikheev. Only a short search was made.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes; all fonts Type 1.
