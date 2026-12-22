Curated by Paata Ivanisvili

# STATUS: paper/bounded-not-h1

**Status: draft 1, before the paper audits** (21 December 2026, 22:04 PT).

- Title: "Bounded solutions of a degenerate evolution equation outside the H^1 stable manifold". 15 pages, `amsart`, 22 references.
- Target: `targets/bounded-not-h1` (problem N180; question of Nazarov and Zumbrun, Kinet. Relat. Models 15 (2022), Section 5). The target passed its hostile audit and its blind reconstruction (`AUDIT.md`, verdict of 21 December 2026, 21:16 PT).

| file | md5 |
|---|---|
| `main.tex` (738 lines) | f548eafaf37e4c92fe45e9a8d1295595 |
| `main.pdf` (15 pages) | e30e8ad6cb5e3e5fe1a6ec6e1af3b8a0 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build. The paper does not rely on any computation. No git write command was run.

## Sources

| name below | file | md5 |
|---|---|---|
| C | `targets/bounded-not-h1/constructor_A.md` | 0701c17e42739d67c46c524f852d80b6 (audited version 21235cf4efe2132f431a23182a8852a2; since then only errata were added) |
| C2 | `targets/bounded-not-h1/constructor_A2.md` | c58908897e488317fefcdf3f217928ff (audited version 5effa470f14d8eee198656310fed2c15; since then only errata were added) |
| H | `targets/bounded-not-h1/audit_hostile_A.md` | b03cfb2384d4547793b1f9f6598c2a98 |
| B | `targets/bounded-not-h1/blind_reconstruction_A.md` | be1db32532848c2f501961faab00d14d |
| | `targets/bounded-not-h1/AUDIT.md` | bb0bf140df8018be51f154eb8e830b3c |

## What two checks cover, and what one check covers

"Two" means: proved or verified in H and proved independently in B. **The paper audits are the second check of every line marked ONE.** All these statements have complete proofs in the paper.

| paper | source | checks of the statement |
|---|---|---|
| Theorem 1 | C 8, B 3 | two. ONE for the rate: every c < (1-‖DG(0)‖)/‖A‖ is in B (9.1); C and H have a smaller c. ONE for "‖x‖_(H^s) ≤ δ for a given s" (C, H; in B it is implicit in (5.5)) |
| Theorem 2, first form (small solutions) | C 6, B 4 | two |
| Theorem 2 without smallness; Corollary 1.1 (a) and (b) with the bound 1/(2‖B‖) | formulated in H 3.5 | two, as recorded in `AUDIT.md`: the proofs in C and B give this form word for word, because they use only the Lipschitz constant on the range of x. That the bound 1/(2‖B‖) is optimal: ONE (Proposition 1.2) |
| **Proposition 1.2** (large solutions; (E2) of H) and the example at the end of Remark 7.1 ((E1) of H) | H 3.1 | **ONE** |
| Theorem 3, first statement, all s in (1/2,1) | C 10.1, B 9 (item 4) | two |
| Theorem 3 (a), (b) for s > s_0 | C 9, B 5 | two |
| Theorem 3 (c), density | C 10.1, B 9 (item 3) | two |
| Theorem 3 with s_0 = 1/2 for A ≥ 0 | C 10.2 | **ONE**, new short proof (Lemma 3.2, Section 6.1) |
| (6.2), and solutions with small sup norm and large H^1 norm | C 10.3; B 7 for the consequence | ONE for the two-sided bound |
| **Theorem 4 (a)** | C2, Theorem A and Corollary | **ONE; and the proof of the second case in Section 8.3 is new** (see below) |
| Uniqueness for a given trace (Section 8.2) | C2, Lemma 1 | **ONE**, new short proof |
| **Theorem 4 (b)** for general A, on (0,T), with an explicit h_1 | C2, Theorem B | **ONE.** B 6 (item 7) proves independently that for A = diag(2^-i; -2^-j), the same type of B and the interval (0,∞) there are arbitrarily small data without bounded solution |
| Example after Theorem 4, Remark 8.3 (a) | H 3.4 (G1) | ONE for the explicit h; existence of such h: two |
| Remark 8.2 (large finite H^1 norm is easy under (1.2)) | H 2.3, Observation T (i) | **ONE** |
| Remark 8.3 (b) (triangular truncation) | C2 4.5 (b), made precise here | not checked in this form; not used |
| Corollary 1.3 (Boltzmann) | C 11, B 6 (item 8) | two, given that (H1)-(H5) of Pogan-Zumbrun hold, which their paper asserts |

## Proofs that are not in the reports in this form (to be checked with particular care)

1. **Lemma 2.1** (fractional Hardy inequality with the constant (1-s)/(s-1/2)^2). C has a constant that does not tend to 0; B has O(1-s) with a longer dyadic proof. The proof here is dilation plus Minkowski's inequality; before the last estimate it gives the sharp constant of Frank and Seiringer.
2. **Lemma 3.2 and Section 6.1.** The norm |f|_s is the Gagliardo seminorm of f - f(0), extended by 0. In this norm the solution operator is a contraction where A ≥ 0 and has norm at most c_s in general, and c_s tends to 1 as s tends to 1. This replaces the interpolation argument of C (Lemmas 10, 11); it is close to Lemma 6 of B.
3. **Theorem 1 is deduced from Theorem 3**, with one operator S for everything. The open mapping argument of C (Proposition 7) and the weighted spaces of B are not needed.
4. **Section 8.3, second case.** C2 uses weighted Hölder spaces (one page). Here: contraction in L^2 for a truncated nonlinearity, the bound of the L^2 norm of x' on (t,∞) from Lemma 4.1 (ii), and a kernel estimate give sup|x| ≤ |h| + (3 + ‖A‖/ε)γ sup|x| for operators whose positive spectrum is cut off near 0; then a limit in L^2. Norm continuity at t = 0 (part of Theorem A of C2) is not claimed.

## Deviations from the reports

- Theorem 3⁺ of C is stated as the first part of Theorem 3. The change of variables Ξ of C is not used, so density of the solutions outside H^1 is stated for s > s_0 only (all s if DG(0) = 0).
- Theorem C of C2 (data that are summable over the dyadic scales) is left out: it needs a further function space, and its parameter is not the trace x_+(0).
- Theorem A of C2 is used only for G(x) = B(x,x), in the form of Theorem 4 (a).
- Lemma 9.1 (congruence): proof of B 6 (item 8). Lemma 5.1 (C^1 superposition operator): proof of B, Lemma 7. Energy estimates: C, Lemma 4, with the exponential rate as in B.
- Not mentioned: numerics, and the talk abstract quoted in H 2.2.

## Fixes of the hostile audit

| fix | where |
|---|---|
| F1, F2 ("small in L^∞" is indispensable for the bilinear model) | Corollary 1.1 (b), Proposition 1.2 and the text after it; abstract |
| F3 (nonzero characteristic speeds, (H5)) | text after Corollary 1.3 |
| F4 (large solutions are open) | Section 10; end of Section 1.2 |
| F5 (credit to Pogan-Zumbrun, Section 1.4.2) | quoted in Section 1.6 |
| F6 (statements of openness elsewhere) | already done by the coordinator (sheet N180; `paper/nonsmooth-decay`, revision 2.3) |
| F7 ("small in the graph norm") | Section 1.7 |
| F8 (form of 3.5; what is easy; singularity only at t = 0; Ran A_+ and Ran A) | Theorem 2 and Corollary 1.1; Section 1.6 and Remark 8.2; text after Theorem 1; text before Theorem 2 |
| G1 (the example needs its own estimate) | Remark 8.3 (a) |
| G2 (wording; B is not the collision operator) | Theorem 4 (b) and the end of Section 1.4 |
| Credit: Mielke 1987, Arendt-Duelli 2006 | Section 1.6 |

## Bibliography

22 entries. For 21 of them all printed data (authors, title, volume, issue, pages, year, arXiv number) were compared on 21 December 2026 with Crossref and the arXiv abstract pages; Golse 2008 is not in Crossref and was compared with the HAL record, and the last page of Nazarov-Zumbrun was taken from the page of the journal. The remaining entry is the companion preprint, `paper/nonsmooth-decay` in this repository.

What was read, for the statements that the paper makes about these works:

- Read by the writer at the place cited: Nazarov-Zumbrun; Pogan-Zumbrun 2019 (both); Bernhoff-Golse (Theorem 2.1 of the arXiv version); H. Chen (version 2, Theorems 1 and 2); I-K. Chen-Hsia-Kawagoe-Su (Lemma 1.10); Kawagoe (version 3, Theorem 1.1); Frank-Seiringer (Theorem 1.1); Shatah-Zeng (introduction).
- Read in part during the literature search, not by the writer: Golse (main theorem); Ukai-Yang-Yu (main theorem, in the authors' announcement with the same title, not in the journal version); ElBialy (introduction, Theorem 3.13); Cheng-de la Llave (hypotheses, preprint version); Arendt-Duelli and Di Blasio (introductions).
- **Known only from an abstract, a review or a table of contents:** Mielke; Da Prato-Lunardi; Lunardi's book; Petzeltová-Staffans; Liu-Yu (abstract, and the descriptions in the two papers of Pogan and Zumbrun, to which the text refers).
- **Not opened:** Métivier-Zumbrun. It is cited for the bilinear form of the Boltzmann equation, as in Nazarov-Zumbrun, Section 4.

An auditor with access should look at Lunardi, Section 9.1, and at Petzeltová-Staffans. Both concern only Theorem 4 (a) with σ(A)∩(-ε,0) empty, for which no novelty is claimed.

## What a referee should check first

1. Section 8.3, second case (new proof, one check of the statement).
2. Section 8.4, Steps 2 to 5 (bounded solutions on a finite interval, remainder r_n, bounds for q_nk).
3. Section 7.2 (Proposition 1.2).
4. Lemma 2.1, Lemma 3.2, and the choice of the norm in Section 6.1.
5. Section 6.2 (b): kappa(x) in Ran(A_+^(1/2)), not small there, implies x in H^1.
6. Section 1.6: credits, in particular for definite A and for hard spheres.

## Possible follow-up outside this folder

The note in the last section of `paper/nonsmooth-decay/main.tex` says "The proof will be given elsewhere"; it could cite this paper once it is accepted.
