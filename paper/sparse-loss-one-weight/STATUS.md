Curated by Paata Ivanisvili

# STATUS: paper/sparse-loss-one-weight

Status: DRAFT 1, waits for the checks and for two paper audits

- **Title:** Sparse operators and one family of singular integrals on a weighted space. **Pages:** 26, 26 references. **Date:** 22 December 2026, 05:58 PT.
- **Problem:** N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), partial. The paper answers two open points of `paper/sparse-information-loss` (its Section 10, items 1 and 2): one operator other than H on one weight, and Theorem 6 for p ≠ 2.
- **Target:** `targets/sparse-information-loss-2/`. Main source: `constructor_A.md`, md5 12e5317187600cdd4a09f6a8d7edd6a6 (frozen).
- **Checks of the target:** hostile audit `audit_hostile_A.md` (05:46 PT, md5 612841fad476daf855a300fda8f3a126): all statements VALID, no gap; its corrections F1–F3 are in the paper. **Blind reconstruction: not yet there**; if it finds an error or a better proof, the paper has to be changed.

## Files

| file | md5 |
|---|---|
| `main.tex` | 6fde1591d44f68f7a12b6b63d0d28cae |
| `main.pdf` | 4bba117dbd1ffca1e7e297707b3d24bf (changes with every build) |

Build: pdfTeX, three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The paper does not rely on any computation.

## Statements, sources and checks

C = `constructor_A.md`, H = `audit_hostile_A.md`, W = the writer (line by line, while writing).

| paper | source | checks so far |
|---|---|---|
| Theorem 1 (a), (b), (c) | C Theorem 1 | H, W |
| Theorem 2 (a), (b); Proposition 7.1 | C Theorem 2, Proposition 12 | H, W; the proof of Proposition 7.1 (iii) is new (see below): W only |
| Corollary 3 | C Corollary 3 | H, W |
| Theorem 4 (a), (b), (c) | C Theorem 4 | H, W |
| Theorem 5, Remark 9.3 | C Theorem 5, Remark 5.1 | H, W |
| Lemma 3.3 ([w]_{A_p} ≤ C‖𝒯‖^{2p}, all p) | C 5.1 | H, W |
| **Remark 4.3** ((E) implies [w]_{A_p} ≤ C‖𝒯‖^p) | W; the same statement is H, F2 | two proofs |
| **Remark 8.1** (Theorem 4 (b), (c) without logarithms) | H, A2 | one proof, one line-by-line check (W); not checked blindly |
| **Remark 9.2** (exponent max(1/p, 1/p′) of the logarithm) | H, A3, with a shorter proof | one proof, one line-by-line check (W) |
| **Remark 9.4** (Banach function spaces) | H, A1, restricted to families with one member that satisfies (ND) | one proof, one line-by-line check (W); rests on Theorem 3.26 and Proposition 3.4 of Nieraeth, read at the source |

The four remarks in bold type are not in the report C. No theorem uses them. If a paper audit objects, they can be removed (then also the sentence after Theorem 5, point (3) of Section 1.5 and items 2 and 3 of Section 10 have to be adapted).

**Second check of A1–A3 of the hostile audit (by the writer): all three VALID.** A1: the hypotheses of Theorem 3.26 of Nieraeth (order-continuous, Fatou, bounded linear operators) are satisfied; the audit's version for two different operators in (ND) needs the argument of Proposition 3.4 again, therefore the paper assumes that one member satisfies (ND). A2: all block norms recomputed;
for n ≥ 2 both kinds of off-diagonal blocks have row and column sums ≤ Cδ^{−1/2}. A3: it is Hölder's inequality for the sums over the generations g < m. Together A1 and A3 give the exponent ½ of the logarithm for all p.

## Deviations from the report C

1. Lower bound ‖𝒯‖_{L^p(w)} ≥ c: by Lebesgue points, for every family (Lemma 2.1), instead of Lemma 5.
2. Averages (Lemma 6.1): elementary proof with Hölder's inequality and Buckley's bound; sharp extrapolation is not used.
3. Proposition 7.1 (iii): ten lines instead of one page. It follows from (i), (ii), Lemma 6.1 (a) and Theorem 1 (c) for H. Stein's inequality for conditional expectations is not used. A numerical check for q = 2, 1.5, 1.25, N ≤ 4 agrees (B_q(u)/N between 3.5 and 6.4, not increasing in N for q < 2).
4. Lemma 6.2: the part with the signum is written exactly as an average of modulated Hilbert transforms; no kernel estimate is needed for it.
5. Lemma 2.3: shorter proof. A_∞ constants in Section 8: by the weak type (1,1) bound, without the L log L inequality of Stein.
6. A slip in C, proof of Proposition 12 (i), Claim 2: there "J ⊂ [5/16, 3/4]"; correct is J ⊂ [1/4, 13/16]. The conclusion (L ⊂ [0,1)) does not change.
7. In C, 5.3, the sum in Y′ has to run over the cubes that are not bad; the paper says this.
8. C, Section 6, item 3, and the hostile audit list the theorem on martingale transforms for p ≠ 2 as open. It is Theorem 7 of the final version of `paper/sparse-information-loss`, so it is not listed here.

## What a referee should check first

1. Lemma 4.2, Steps 1–4, with Lemmas 2.3 and 2.4.
2. Lemma 5.1 (the only place where (J) is used) and Lemma 5.2 (good cubes).
3. Lemma 6.1 (a) and the proof of Proposition 7.1 (iii); no other person has read these proofs.
4. Proposition 7.1 (i), (ii).
5. Section 9: the absorption of the bad cubes, the order of the constants, Lemma 9.1.
6. Section 1.5 (Nieraeth): the quotations are from arXiv:2405.20907v3, p. 4 and p. 27; the journal version was not accessible.

## Sources read for the paper (22 December 2026)

Lerner–Nazarov (Theorem 3.1, Remark 3.2, Section 14); Nieraeth, version 3 (Theorem A, Theorem 1.2, Proposition 3.4, Theorem 3.26, proof of Theorem A); Uchiyama (p. 215–218); Janson (p. 150–152); Hytönen–Pérez (introduction); Hytönen–Lacey (Theorem 1.1); Treil (Theorem 2.1); Lerner 2013 (Section 3). Bibliographic data checked with Crossref and arXiv.
Not opened: the two books of Stein, Buckley, Petermichl 2007, Fujii, Burkholder, Marcinkiewicz–Zygmund, Coifman–Fefferman, Fefferman–Stein, Nazarov–Treil–Volberg (standard statements).

## Related change

`paper/sparse-information-loss` gets a dated note (version 1.1) that refers to this paper; see `REVISIONS.md` there.
