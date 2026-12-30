Curated by Paata Ivanisvili

# STATUS: paper/zygmund-union-popular-differences

**Status: DRAFT, paper audit pending**

"Zygmund's inequality for unions of two spectra: popular differences". Version 1.0, 30 December 2026, 00:33 PT. Problem N132 (stays PARTIAL). Target `targets/union-two-spectra-popular`.

| | |
|---|---|
| Pages | 13, 8 references, `amsart` |
| `main.tex` | md5 `b8b83d67324f1badb3f29509ef805744` |
| `main.pdf` | md5 `90877f73a281c131290e21c2c824cb09` (contains a time stamp, changes with every build) |

**General pairs: the question stays open for mu(E) <= 1/2.** Every theorem of the paper has a hypothesis on the pairs (a,b) with popular differences. The remaining case is described in Section 1.5; it is open already for two sets with R <= 1.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull or underfull boxes.

## Sources
| File | md5 |
|---|---|
| text with Theorems X, W, Z: `targets/union-two-spectra-popular/text_theorems_XWZ.md` | `d6a5e069fdca520859d32d2fce4aed82` |
| hostile audit (VALID, 7 points): `audit_hostile_A.md` | `d0697c5ab86d71192216b68679e5003c` |
| statements for the blind reader: `blind_statements_A.md` | `7833c4213743fdc0e31917303df93b2b` |
| blind reconstruction (level 1, all statements proved): `blind_reconstruction_A.md` | `80854fbb65e83a60b9ff74b79485445a` |
| fourth paper (final), quoted: `paper/zygmund-union-few-scales/main.tex` | `82c8c36025a4fd2fc02fb2629b69c99c` |

The names in the text, in the audit and in the paper: Theorem Z = Theorem 1.2; Theorem X = Corollary 1.3; its special case = Corollary 1.4; Theorem W = Theorem 1.6; its special case = Corollary 1.7. Theorem U (the case J = 2 of X with both sides) is contained in Corollary 1.3 and has no number of its own.

## What is new against the four earlier papers
1. Theorem 1.2: bounds for all E of positive measure if the popular, but not extremely popular, differences carry little l2-energy: (a) both sides, a fixed eps_0(R,m); (b) one side of 0, outside boundedly many dyadic intervals; (c) boundedly many pieces.
2. Lemma 3.2 (main lemma): all differences of small weight are negligible, and the smallness of eps does not depend on K.
3. Localization (Section 4.2): one difference of large weight is isolated, so that only one negative frequency remains.
4. Theorem 1.6: change of gauge; the number of blocks is not bounded.
5. Section 7: the earlier theorems (iii), (ii) for two translates, (xvi) for two spectra are special cases of Theorem 1.2(c); pairs of B_2-sets for which only the new results give a bound.

## How often the statements were checked
"T" = text, "H" = hostile audit, "R" = blind reader (level 1, own proofs), "I" = integrator, writer of version 1.0. H, R and I are different readers.

| Statement | Proof in the paper | Checked by |
|---|---|---|
| Lemma 2.1 | from the final fourth paper, Lemmas 2.1, 2.2 | I (derivation) |
| Lemmas 2.2, 2.4 | T; form of R | H, R, I |
| Lemma 2.3 | quoted: fourth paper, Lemma 4.2; proof for D = 0 included | H, I; two paper audits there |
| Lemmas 3.1, 3.2 | blind reader's version (Prop. 5.1), written with explicit order of the constants | R, I; T has another proof: H |
| Theorem 1.2(a), (b), (c) | T, with Lemma 3.2 | H, R (own proof), I |
| Corollary 1.3 (= Theorem X), 1.4 | from Theorem 1.2(c), new derivation | statements: H, R (own proofs); derivation: I, and T (consequence 1) with H |
| Theorem 1.6, Corollary 1.7 | T | H, R (own proof), I |
| Corollary 1.5 (few common differences) | T, consequence 4 | H, I |
| Corollary 1.8 (counterexamples) | T, consequence 3 | H, I |
| Proposition 7.1 (earlier theorems contained) | T, corrected after issues 1, 2 of H | H, I |
| Proposition 7.2 (example) | H, Section 7 (comparison); generic choice of the numbers: I | H (without the generic choice), I |

## Points to attack (for the paper auditors)
1. Lemma 3.2: order of the constants; eps_1 depends on R and sigma only; near levels, case (2) with N < 2K^2R; case (3), sum over i' >= i+h.
2. Section 4.2: the exceptional set and the side may depend on n; H contains only r_0 and exceptional frequencies on the negative side; tau_* is chosen before K and eta.
3. Theorem 1.2(c): D_j contains only later pieces of the other set; reflection for each n and j separately.
4. Section 6: gauge with unbounded p, q; the finite set of angles; |V|+Re V >= 0 on the whole circle.
5. Corollary 1.8(b): order of the quantifiers (c depends on D_0 only).
6. Proposition 7.2(a): generic choice, (7.2); (c)(i): the condition L >= (J+1)(J^2D+1); (c)(iv) with the growth condition N_{j+1} >= (2D+2)N_j.
7. Section 1.3 and the end of Section 7: descriptions of the earlier results; no claim that all their cases are covered (more than two sets: not covered).

## Literature
The outside sources are those of the final fourth paper, where they were checked by two paper audits; no new outside source is quoted. The data of Mikheev and of Hare were compared again with the Crossref records on 30 December 2026; for Nazarov (1993) and Zygmund's book I rely on the earlier papers, because Math-Net could not be reached. A short search of the hostile auditor found no earlier result of this kind; no claim of novelty is made in the paper itself beyond the comparison in Section 7.

## Programs
`targets/union-two-spectra-popular/checks/integrator_checks.py`: finite checks of Proposition 7.2(a), of (W2) for random chains, of Lemma 3.1 and of the inequality in Step 2 of Section 6. They prove nothing.
