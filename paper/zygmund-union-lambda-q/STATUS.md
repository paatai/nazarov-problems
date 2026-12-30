Curated by Paata Ivanisvili

**Later result (30 December 2026, 09:45 PT; the paper stays FINAL and is not changed).** Not in a paper: `targets/union-two-spectra-6/constructor_B4_v2.md` (hostile audit valid, blind reconstruction passed; sheet N132, Theorem F). A bounded number of sets with the property (i) or (ii) of Theorem 1.1 can be added to every member of any uniform family of unions of at most J sets from 𝒵_R, and the family stays uniform; Theorem 1.1 is the case of the family 𝒵_R. Section 7 (What remains open): the first property of a counterexample becomes stronger. After the removal of a bounded number of such sets no subsequence of the remaining sets is a uniform family, and in the families of orthonormal functions of the third property the mass on every such set tends to 0. **Still open and unchanged:** the question itself, μ(E) ≤ 1/2, the range 4 ≤ q ≤ 6, two B₂-sets. Corollary 6.1 is used for a random dense model (sheet N132, item (xxix)).

# STATUS: paper/zygmund-union-lambda-q

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Zygmund's inequality for unions of spectra: Λ(q)-sets and clusters". **Version 1.1, final**, 30 December 2026, 06:55 PT. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-7`.

| | |
|---|---|
| Pages | 10, 13 references, `amsart` |
| `main.tex` | md5 `e8da941945fe2f2833279105d6d2addb` |
| `main.pdf` | md5 `424d9f2a328f27b286f36d7e10e04bb9` (contains a time stamp) |
| version 1.0, read by both auditors | md5 `32913abdc4b984f9ae57b7ac7c8b85f4` |
| `AUDIT_paper_1.md` | md5 `682f96d6fbe4f1965fa7514302352423`: 0 fatal, 0 major, 5 minor (one of them on the state of the sheet), 5 cosmetic; programs `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `2b4d187028b497e6e64be9a5fe4e5657`: 0 fatal, 0 major, 4 minor, 4 cosmetic |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull boxes. All labels of version 1.0 keep their numbers. Every changed place was read again in the PDF. No theorem, proposition, lemma, corollary or displayed formula was changed. The literal texts of all changes are in `CHANGES.md` of the merger (EX/merge/zygmund-union-lambda-q).

**Checks.** Both auditors derived every statement and every step of the printed proofs again, with own programs (Proposition 3.1 step by step, Lemma 3.2(b), Section 5 exactly for p = 11, 13, 17, 19; auditor 2 also Lemma 3.2(a), Theorem 1.4 and Lemma 2.3(b)). So every printed proof now has at least three readers. The merger is the author of audit 1.

| Place in version 1.1 | What was done | Source |
|---|---|---|
| Abstract | the bound depends also on q | A1-7 |
| 1.1; references | Nazarov's question is quoted verbatim; Zygmund's paper of 1948 is cited | A1-1, A2-4, A2-O6 |
| 1.2, before Corollary 1.2; end of 1.3 | for β < 1/6 the corollary is contained in [Iv7] (A_n is a B_3-set with probability tending to 1); new is the range of β near 1/3 | A2-1 (text of A2), A1-2 |
| 1.2, uniform families | parameters fixed | A2-8 (text of A2), A1-9 |
| 1.4 | the numbers r(a,a')² are the coefficients of the exponentials e_{a−a'} (for R > 1 a Fourier coefficient is a sum of several of them) | A1-5 |
| proof of Lemma 2.1 | the case m = 1 | A1-3 |
| Section 3, Step 1 | range of the sum in (X*v)_k | A2-7 |
| **Remark 4.1** | **the condition "A has the property (i) or (ii)" was missing: as printed, the remark would have answered the question for all pairs**; (4.1) of [Iv7] uses only A, B in Z_R; an explicit function F needs the explicit form of the reduction in [Iv2, Section 2.3] | A2-2, A1-4 |
| Section 5, Step 5 | "strictly between −p and p" | A2-5 |
| Section 5, last paragraph | why a difference r = a−b determines the two indices; last sentence made precise | A2-3, A1-6 (text of A1) |
| Section 7, third property | to which family Lemma 2.1 is applied; the reason is adapted to the new text of Remark 4.1 | A1-8, consequence of A2-2 |
| Section 7, end | for dense B_2-sets the property (ii) fails, too | A2-6 |
| Sheet N132, three places | state of the checks of the eighth paper | A1-10, A2 |

Every necessary correction of both reports is applied. **Not applied, all optional:** a condition weaker than (i), uniform integrability of |f|⁶ (audit 1, O1, with proof; one reader only); the general form with sup Θ → 0 (audit 1, O2); the sharp range β < 1/5 with a reference to Dellamonica, Kohayakawa, Lee, Rödl and Samotij, the remark on B_h-sets, the number (m'/2)^{12} in the third property of Section 7, K = 4, and another letter for E_j (audit 2, C.1–C.5). None of them corrects an error.
**Not opened by either auditor:** Mikheev, Zygmund, Nazarov 1993 (Nazarov's sentence is quoted from the sheet). Rudin, Bourgain and Hare were opened by auditor 2.

# Record of version 1.0 (30 December 2026, 06:24 PT)

**What is new:** for all E of positive measure, a bound for the union of one set from Z_R that is a Λ(q)-set, q > 6 (or a B_2-set with few proper relations), and one arbitrary set from Z_R. Theorem 1.4 joins clusters and special pairs for two spectra.
**What stays open:** two sets from Z_R, neither of which is a union of boundedly many such sets, and mu(E) <= 1/2; already two B_2-sets. In terms of Λ(q): the range 4 <= q <= 6.

**Why a separate paper:** the paper on B_3-sets (`zygmund-union-three-sums`) is final. The new theorem contains its main theorem, with a weaker rate in the main step, but not its other results.

## Sources
T3 = `constructor_B3.md` (md5 33014d78d5149ae507f9e0ba56c66251), H3 = its hostile audit (3ddcdb45eba6eeea85d3acd20d484463), B3 = blind reconstruction (e3c25bb9592a6d1e1dc8490d0f29fa28); TA = `constructor_A.md`, Section 8 (audited: 1d4207b103442ced3d9f48f25cb1a1a6), HA = its hostile audit (622141d1b6c7c22cc78aae1080e89da8), BA = blind reconstruction (b62c640d19e54695da458c79d5b77ab6); I = integrator (writer of this draft).
Quoted without proof, all from final papers: [Iv4, Lemmas 2.1(b), 2.2], [Iv6, Proposition 5.1], [Iv7, first part of Proposition 3.1, Lemma 4.1, formula (4.1)], [IvR, Section 9.1] (form of Bourgain's theorem). Bourgain's theorem is quoted.

## Who checked what
| Statement of the paper | Statement checked by | The proof that is printed | Printed proof read by |
|---|---|---|---|
| Theorem 1.1 with (i) | H3, B3 | kernel r^2 found by H3 (3.1) and B3 (2.4) independently; **written by I with one quantity Θ for (i) and (ii)** (H3, 3.3(b) suggests this) | I |
| Theorem 1.1 with (ii), J = 2 | H3, B3 (Corollary 11) | by I, through Θ (T3, H3, B3 use the older matrix with better powers of R) | I |
| Theorem 1.1 with (ii), J > 2, and sets of both kinds together | – | by I (immediate from Propositions 2.4, 3.1) | I |
| Prop. 2.4 | B3 (Prop. D) | B3 | B3, I |
| Prop. 3.1, Lemma 3.2(a) | H3 (3.1), B3 in another form | H3 | H3, I; computer tests by H3 and I |
| Lemma 3.2(b) | – (H3 names the case H = 0) | by I | I; computer test |
| Corollary 1.2 | H3 (remark, with one line missing) | by I (A_n in Z_4 with high probability) | I |
| Prop. 1.3 (q = 6) | H3 (3.2, own example) | H3; Step 4 (lift to Z) written out by I | H3, I; exact computer check by H3 (p <= 19) and I (p = 11, 13, 17) |
| Theorem 1.4 | HA (Theorem 15+, "needs its own check") | HA | HA, I |
| Corollary 1.5 with P empty, Corollary 6.1 | HA, BA | short, by I | I |
| Corollary 6.2, Section 7 | – | by I (immediate) | I |
| Remarks 4.1, 4.2 | H3; T3, H3, B3 (Theorem 7) | short, by I | I |

At that time most printed proofs had one or two readers only.
