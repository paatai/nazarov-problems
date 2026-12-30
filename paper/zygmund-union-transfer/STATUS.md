Curated by Paata Ivanisvili

**Later result (30 December 2026, 06:41 PT; the paper stays FINAL and is not changed).** For two spectra Theorem 1.7 and Corollary 1.3(a) are joined in `paper/zygmund-union-lambda-q` (draft), Theorem 1.4.

**Later result (30 December 2026, 09:45 PT; the paper stays FINAL and is not changed).** Not in a paper: `targets/union-two-spectra-6/constructor_B4_v2.md` (hostile audit valid, blind reconstruction passed; sheet N132, Theorem F). New uniform families from old ones: if all members of a uniform family are unions of at most J sets from 𝒵_R, one can add to every member a bounded number of Λ(q)-sets from 𝒵_R (one q > 6, bounded constant) or of B₃-sets. They can be used as 𝓜 in Theorems 1.2, 1.5 and 1.7. Section 1.5 (What remains open): the question for general pairs is unchanged.

# STATUS: paper/zygmund-union-transfer

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Zygmund's inequality for unions of spectra: uniform families and a transfer principle". **Version 1.1**, 30 December 2026, 02:39 PT (audited draft: version 1.0, 30 December 2026, 01:44 PT). Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-5`.

| | |
|---|---|
| Pages | 16 (audited draft: 15), 13 references, `amsart` |
| `main.tex` | md5 `e9db6c18d7eef87444fc0d1ce847d464` (audited draft: `7677f061cb5e843ad86e1790b678326b`) |
| `main.pdf` | md5 `a9cf6de5ee35b031211bd09099fa99a5` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `380beedb5810ce2b39f321ced3120b4d`: 0 fatal, 0 major, 7 minor, 3 cosmetic; programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `fca557cdb246f47a8bd27da08f526a91`: 0 fatal, 1 major (one sentence of the comparison, no theorem), 4 minor, 3 cosmetic; programs in `code_audit2/` |
| Changes | `REVISIONS.md` (old and new text of all 19 changes), `code_audit1/merged_fixes.diff` |

**General pairs: the question stays open for mu(E) <= 1/2,** already for two sets with R <= 1. Every theorem of the paper has a hypothesis on the pairs of points whose difference has many representations. The bound for arbitrary pairs and mu(E) > 1/2 is not proved here; it is quoted from the second paper.

No theorem, corollary, lemma or proposition and no number of a statement or formula has changed. Merged by paper auditor 1.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull or underfull boxes; all fonts Type 1.

## Fixes of the two paper audits
A1 = audit 1, A2 = audit 2, with the number of the issue.

| Fix | Place (page of version 1.1) | What was done |
|---|---|---|
| A1.1, A1.2 = A2.1 (minor; major) | Section 1.3 (p. 4); Section 8.1 (pp. 12, 13) | the sentence on (v) and (vi) is now about one application of each theorem, and Section 8.1 contains the proof; Theorem 1.7 applies to the pairs of Proposition 8.1 |
| A1.3 = A2.3 (minor, credit) | Section 1.3 (p. 4); Section 3.2 (p. 7) | method of Theorem 1.7: [Na, Section 3.5], [Iv1, Lemma 5.1]; second proof with an explicit bound; scheme of Theorem 1.5: [Iv4, Proposition 5.1] (also A1.9) |
| A1.4, A1.5 = A2.4 (minor, credit) | abstract (p. 1); Section 1.3 (p. 4) | the proof for one set is a version of Nazarov's proof |
| A1.6 = A2.2 (minor) | Section 1.3 (p. 4) | list of the bounds for special sets E |
| A1.7 = A2.7 (minor) | Section 1.3 (p. 3) | Bonami's theorem with its hypothesis |
| A2.5 (minor) | Section 1.3 (vi) (p. 4) | [Iv5, Theorem 1.2(b), (c), Corollary 1.7] |
| A2.6 (cosmetic) | Section 1.3 (i) (p. 3) | form of Nazarov's bound |
| A2.8 (cosmetic) | proof of Lemma 2.1, Step 1 (p. 5) | t_i-t_j is uniformly distributed |
| A1.8 (cosmetic) | after Definition 1.1 (p. 2) | which form of the question; equivalence [Iv1, Theorem 1.1] |
| A1.10 (cosmetic) | Section 1.5 (p. 5) | [Iv4, Theorems 1.1, 1.3] |
| A1, optional 1, 5 | abstract (p. 1); Section 8.2 (p. 14) | wording; numbers of the arXiv version of [RRT] |
| A1, optional 2 = A2, optional 2 | Sections 1.1, 1.3 (pp. 1, 3) | [Na, Section 3.4] for the form with R < infinity; Zygmund's Theorem 6 for finite unions of lacunary sequences (read by the merger) |
| A2, optional 1 | Section 8.1 (p. 13) | case of Theorem 1.5, contained in A1.2 |
| A2, optional 3, 4 | before the proof of Lemma 2.1 (p. 5); Section 8.2, Step 5 (p. 15) | older form of the lemma; the sum in (8.1) is computed before the translation |

**Not applied (optional items only).** A1, optional 3 (explicit bounds for all three theorems through [Iv1, Proposition 3.4]): proposed by one report only, and the paper computes no bounds. A1, optional 4 ("distinct nonzero" in Corollary 1.8(d) is not needed): harmless as printed.

**Read again in the PDF after the changes:** pages 1 to 5, 7 and 12 to 15.

## How often the statements were checked
T = text, H = hostile audit, B = blind reader (level 1, own proofs), I = integrator, writer of version 1.0 (**H and I are the same reader**); P1, P2 = the paper auditors, who read every statement and derived it again. T, B, H, P1, P2 are different readers.

| Statement | Proof in the paper | Checked by |
|---|---|---|
| Lemma 2.1 | T (Step 1), fourth paper and T (Step 2) | H, P1, P2; B has another proof |
| Lemmas 2.2, 3.1, Remark 2.3 | T | H, P1, P2 |
| Theorem 1.5, Corollaries 1.4(b), 1.6 | T | H, B, P1, P2 |
| Theorem 1.7 | T | H, B, P1, P2 |
| Proposition 5.1 | T | H, B (with another eta_0), P1, P2 |
| Lemma 6.1 | T, stated separately by I | H, B (other proof), P1, P2 (both also by computer) |
| Theorem 1.2, also for J = 2 | T | H, B, P1, P2 |
| Corollaries 1.3, 1.4(a) | T | H, B, P1, P2 |
| Corollary 1.8 | T; (c): constant 2n by I; (d): common hypothesis (1.4) by I | H, B in part (see `AUDIT.md` of the target), P1, P2 |
| Corollary 1.9 | T | H, B for R(K_T) -> infinity, P1, P2 |
| Propositions 8.1, 8.2, Lemma 8.3, Section 8.3 | I; Lemma 8.3 after Roth, Raviv, Tamo | P1, P2 (own derivations and own programs) |
| remarks after the proof of Proposition 8.1 | P1; clusters also P2 | P1, P2: clusters by proof and program; Theorem 1.5: both reports contain the same proof |
| comparison in Section 1.3 | I, corrected by P1, P2 | P1, P2: all quoted statements compared with the five papers |

## Older records (version 1.0)
Sources in `targets/union-two-spectra-5/`: `constructor_A.md` (text above the line of the notes) md5 `b7371d49a6213db07afc14e167d4fbfe`; `audit_hostile_A.md` (report without the correction at its end; VALID, 5 small points) md5 `3e16f72aaf346f8225dfc549e5619904`; `blind_statements_A.md` md5 `12635f403ec440cb19b85d0d4ad78c7c`; `blind_reconstruction_A.md` (level 1, S1-S12 proved) md5 `67fa3f56022ffb1eb85aa1c016b48a3c`. Fifth paper (final, version 1.1), quoted: `paper/zygmund-union-popular-differences/main.tex` md5 `a980ac1cc70b4841787798204651f980`.
Names (paper = text = blind statement = sheet): Theorem 1.2 = Theorem 13 = S12 = Theorem A; Theorem 1.5 = Theorem 1 = S1 = Theorem B; Theorem 1.7 = Theorem 7 = S7 = Theorem C; Corollary 1.3 = Theorem 9, Corollary 10 = S9, S10; Corollary 1.4 = Corollaries 3, 5 = S3, S5; Corollary 1.6 = Corollary 2 = S2; Corollary 1.8 = Corollaries 8, 4; Corollary 1.9 = Corollaries 6, 11, 14; Proposition 5.1 = Proposition 12 = S11.
New against the five earlier papers: the notion of a uniform family as hypothesis; Theorem 1.2 for J >= 3 and for popular differences in a uniform family; Theorem 1.5 without a condition on R; the general form of Theorem 1.7; Proposition 5.1; Lemma 2.1 without a hypothesis for sets of measure close to 1; Section 8.
Not opened by the auditors: Nazarov (1993), Zygmund's book, Mikheev (statement). Opened: Zygmund (1948), Bonami, [BSZ], [RRT] (arXiv versions), Singer.
