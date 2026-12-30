Curated by Paata Ivanisvili

## Version 1.2 (04:36 PT, 22 December 2026): a note on Hadamard gaps; the paper stays FINAL

The first paragraph of Remark 7.1 compares the rate in (1.4) with Nazarov's bound for Hadamard gaps (power 10). The power 10 can be replaced by 2 (`paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3), so the bound e^{−c√u} itself holds for these spectra; a dated note says so. Reference [13] added, so the numbers of the later references went up by one.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
19 pages. `main.tex` md5 `002f612b37194b2ea863be4f2cb391c4`, `main.pdf` md5 `f373a9c1b5ae2937c035ce6d188cb765`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `3116765edbfb8f6a2d02bd688948141b`, `main.pdf` md5 `0b0ed4ef2fb9572fd884517274c52a18`; its record follows.

## Version 1.1 (02:58 PT, 22 December 2026): a note on two quoted bounds; the paper stays FINAL

Section 1.1 quotes Nazarov's bounds for C(E,Λ) with the exponents 2 + ε and 4/p + ε. In both the ε can be dropped (sheet N133); a dated note says so, with the consequence for the distribution of |f|. The quotations are unchanged, and no result of the paper is affected. Reference [12] = sheet N133 added, so the numbers of the later references went up by one.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
19 pages. `main.tex` md5 `3116765edbfb8f6a2d02bd688948141b`, `main.pdf` md5 `0b0ed4ef2fb9572fd884517274c52a18`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `979a36ff23eefc6f6f2171f444f70e67`, `main.pdf` md5 `b6e4d93a65432346ce3984cded22f021`; its record follows.

# STATUS — paper/log-integrability-spectra

**Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied).** (21 December 2026; merged version built at 17:22 PT.)

**Dated notes added.** 29 December 2026, 23:00 PT, version 1.3: dated notes: in the question of Havin every power s < 1 of the logarithm is allowed (paper `zygmund-exponent-one`). No theorem and no proof changed. Now `main.tex` md5 9934086ba2c0ef65fd6dec6116333057, `main.pdf` md5 c251081c3672c7d6c4a045fdb462a079 (other values in this file belong to the version before).

The results passed the hostile audits and the blind reconstructions of both targets (coordinator's verdicts of 16:12 PT) and are recorded on the problem
sheets: N128, and N127, items (6) and (7).

- Title: "Small values of functions with lacunary spectrum: two counterexamples". 19 pages, `amsart`.
- Targets: `targets/havin-log-integrability/` (problem N128) and `targets/lambda-p-direction-two/` (problem N127, part (ii)); for remarks only:
  `targets/lambda-p-log-integrability/` (N127, items (2) and (3) of the sheet).
- Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no
  overfull or underfull boxes. Auxiliary files removed. No computation is used in the paper, so there is no `code/` folder.

| File | md5 |
|---|---|
| `main.tex` | 979a36ff23eefc6f6f2171f444f70e67 |
| `main.pdf` (19 pages) | b6e4d93a65432346ce3984cded22f021 |

## Paper audits

Both audits read `main.tex` with md5 cc30534e47b2cc6d2845da69d6061de0 (18 pages). The fixes change no numbered statement and no argument; some steps of the proofs are now written out.

| Report | md5 | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | 25c1c28dba155e356771c73eac7e908d | ACCEPT WITH FIXES (fatal 0, major 0, minor 20: M1–M20) |
| `AUDIT_paper_2.md` | 247493ebda7f09d0bdca309c91898f92 | ACCEPT WITH FIXES (fatal 0, major 0, minor 9: 1–9) |

**Applied: all of M1–M20 and 1–9**, as 25 replacements (M1 with 3, M4 with 4, M19 with 6 and M20 with 8 are merged). Abstract (second part of Havin's question;
role of the Λ(4)-constant); C(E,Λ) is the least constant; exact places in Zygmund, Duren and Halberstam–Roth; Levin–Livshits with proximate orders; Section 1.6
(three sentences); choice of p₁ and start of the induction (2.4, 2.5); credit for the cyclicity criterion (3.1); normalization (3.2); comparison with [N95] and the
full argument for Remark 7.1(1); uniform integrability (8.2); publisher of [Man]; archived copy of [N95].

Wording that differs from the audits:
- M2 also names Section 4, where P is used for the random set J.
- 3: the sentence on the least constant stands after "In particular, f ≠ 0 almost everywhere", so that "In particular" still refers to the theorem.
- M4 with 4: "if a set Λ ⊂ ℤ satisfies R(Λ) < ∞", because Λ denotes the spectrum of one function in the lines before.
- M13: "it works for every f"; M15: t/c on one line; M18: shorter, because C(E,Λ) is now the least constant.

**Not in the paper** (no completed second check when this version was built): the B_s-version of Theorem 4 (`AUDIT_paper_1.md`, Section 6) and one set for all q > 4 (`AUDIT_paper_2.md`, Appendix A).
The set in Theorem 4 depends on q.

**Change of 2026-12-21, 18:00 PT.** One Λ(4)-set for all q > 4 has passed a hostile audit (`targets/lambda-p-direction-two/audit_hostile_S.md`) and a blind reconstruction of level 2 (`blind_reconstruction_S.md`; level 1 failed) and is recorded on the sheet N127, item (6)(d). So item (4) of Section 1.7, which called this question open, now says that
one set is enough if R(Λ) < ∞ is not required, with a sketch and the reference to Demeter, Jung and Ryou (text: `code_audit_S/paper_item4_S.tex`, variant B). It is a remark, not one of the numbered theorems. The question with R(Λ) < ∞ stays open. Nothing else was changed.

## Source reports used

| Short name | File | md5 |
|---|---|---|
| C1 | `targets/havin-log-integrability/constructor_A.md` | 93f84b24ab7dd072f8275785729f1b64 |
| H1 | `targets/havin-log-integrability/audit_hostile_A.md` | 2c18b9b3811dee3dc8d69f7bbd9dd735 |
| B1 | `targets/havin-log-integrability/blind_reconstruction_A.md` | a305255c57bf3de79c0a0bb722b56778 |
| C2 | `targets/lambda-p-direction-two/constructor_A.md` | e1aec1e07ada287697f533c7310b0286 |
| H2 | `targets/lambda-p-direction-two/audit_hostile_A.md` | 6e1962f953dd4aff436d91d6ed45a398 |
| B2 | `targets/lambda-p-direction-two/blind_reconstruction_A.md` | 90eb13c744f00646289c92d24c51d6ab |
| E | `targets/lambda-p-log-integrability/constructor_A.md` | 81058ed518f8929fc96700205e668fe8 |

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1 (B_s-set, all s ≥ 2, φ ≥ c(log x)^{s−1}/log log log x) | B1 Theorem A; C1 Theorem 1 (s = 2) and Theorem 3 (Λ(2s) instead of B_s) |
| Lemma 2.1 | B1 Section 6 (estimate of g_k); C1 Lemma 2(iii) in a simpler form |
| Lemma 2.2 (union of blocks is a B_s-set) | B1 Lemma 1 (blocks with the shift h); C1 Lemma 3 treats s = 2 with other blocks |
| Lemma 2.3 (interpolation at a two-sided set) | C1 Lemma 1(a)–(c), Lemma 2(i), (ii) |
| Sections 2.4, 2.5 | C1 Section 5 and B1 Sections 5–7, combined: the blocks of B1 (only odd indices) with the interpolation of C1 |
| Corollary 2 | C1 Section 6; B1 Section 8 |
| Theorem 3 (every real p > 2) | even p: C1 Theorem 3, B1 Section 9; all p: H1 Section 7, checked by B1, E.5 |
| Theorem 4 | C2 Theorem 1; B2 P1 |
| Theorem 5, Corollary 6, Lemmas 4.1, 4.2 | C2 Theorem 2, Corollary 2.1, Lemmas 1, 2 |
| Lemma 5.1 | C2 Lemma 4, with the kernel of B2 (3.2) (Dirichlet kernel, constant q instead of 2) |
| Lemma 5.2, (5.1), (5.2) | C2 Lemma 5, (4.1); B2 3.1 |
| Section 6.1, 6.2 | C2 5.1–5.3; the coupling is written with the digits of x/2π (H2, sheet text) |
| Lemma 6.3 | B2 Lemma 5 (replaces C2 Lemmas 6, 7 and Rogozin's inequality) |
| Section 7 | C2 5.2, 5.4, 5.6; last step ("General f") as in B2 3.7 |
| Remark 7.1 | B2 Section 4, "The rate in (a)"; the details of (1) are from `AUDIT_paper_2.md`, issue 5 |
| Section 8.1 | C2 Remark 11; E Theorem 3(a) |
| Section 8.2 | C2 Remarks 9, 10; E Theorem 2(a) |
| Section 1.5 (credits) | H1 Section 5, F2, F3; H2 F1, F2; B1 Section 12 |

## Deviations from the constructors' reports

1. Theorem 1 is stated for all s ≥ 2 and gives a B_s-set. So the Λ(2s) property is immediate, and the Marcinkiewicz multiplier theorem is not needed for even p.
2. No explicit primes: p₁ is large in terms of s, p_{i+1} is the least prime ≥ p_i^{s+1}. The start is a function f₁ on the first block (linear algebra) instead of 5−8e^{ix}+5e^{4ix}−2e^{6ix}.
3. The smallness of f on the arcs follows from the order of the zero and the size of the frequencies on |x| ≤ 1/(e²L_i) (Lemma 2.1), not from the remainder formula.
4. Theorem 3 is stated for every real p > 2 (the coordinator's brief asked for even p). Reason: B1 returned VALID for this extension and for the proof in H1, Section 7.
   The four additions recommended in B1, E.5 are included; (iv) is replaced by item 3 above.
5. The proof of Theorem 4 uses one lemma with characteristic functions (B2) instead of Rogozin's inequality.
6. Not in the paper: B1 Theorem E (|f(x)| ≤ exp(−c|x|^{−2/(p−2)}) for all small x on a Λ(p)-set), which only one person has checked; the finite form of the conjecture
   (E, Theorem 1), which is not needed.

## Corrections demanded by the checks of the targets

H1 F1 (no longer needed, see item 1), F2, F3, F4: included. H2 F1 (Hajela), F2 (the case 2 < p < 3, q > 4 is known), F3 (F ⊂ ℤ^d), F6: included; F4: Bourgain's Theorem 1 is
cited from the original paper, which states it for all scalar sequences and applies it to characters; F5 concerns only the sheet; F7 is optional and not used.
B1, caveat 1 (slip in arXiv:1310.7542, Part II, Section 2.3): mentioned in Section 1.5. B1, caveat 2 (book of Havin and Jöricke not accessible): said in Section 1.5.

## What a referee should check first

1. Lemma 2.2, case i ≠ i′ (role of the shift h) and the case 1 ≤ i ≤ s−1 with old elements present.
2. Lemma 2.3: |ℓ_n(0)| ≤ 2M (Gamma function bookkeeping), and the use of the zero of order m of v.
3. Section 2.4: (2.10) and the conditions on p₁ (they must depend on s only).
4. Lemma 3.1: Theorem A is applied to N/2 functions with a smaller mean; independence of (n_k) and 𝒦′; the complement argument. Section 3.4: order of choice of M_i, the numbers t_i.
5. Theorem 5: V_J is the exact conditional mean of |f|²; the averaging over J; no dependence on r.
6. Section 6: order of choice of the q_l; Lemma 6.1 (independence of x̂ and all ẑ_l, l ≥ l_j); Lemma 6.2.
7. Section 7.3, Case II: f_< has fewer than √u terms; exponent N−1 in Theorem B.
8. Remark 7.1(1): existence of the u_j and the changes in Case II.

## Literature, what was opened for this paper

By the writer: [N92] (page images, pp. 117, 118, 121, 122), [N93] (Russian original: Theorems 1.4, 3.6, Corollary 3.7, Sections 3.4, 4.3), [N95] (TeX source), Rudin 1960 (3.5, 4.5, 4.7, 4.8),
Hajela 1986 (2.1.3, 3.1, Section 5), Hare 1988 (Theorem 1.2 and introduction), Levin–Livshits 1941 (pp. 694–700), Belov 1976 (introduction), Bourgain 1989 (introduction), Talagrand 1995
(Section 2 up to (2.7)), Sartori (arXiv v3, Theorem 4.3), Nishry's thesis (Part II, Section 2.3). Bibliographic data checked in Crossref and zbMATH.
The auditors opened the same sources again, and also Astashkin 2014 (introduction: the Λ(2)-set problem is open) and passages of Duren, Chapters 2 and 3. For the merge the bound with
log¹⁰ was read in the archived copy of [N95], and the pages 202–208 for Zygmund's theorem (Vol. I, Chapter V, Section 6) were confirmed in arXiv:math/0212129.
Not opened for the paper or its audits: the book of Havin and Jöricke (it should be looked at before submission); Halberstam–Roth, Chapter II (Erdős's argument was rederived for R(Λ) < ∞ by the
writer and by both auditors; the number of Theorem 8 is taken from H1, which found it quoted in SIAM J. Discrete Math. 32 (2018), p. 411); Zygmund's book (Vol. I, Chapter V; Vol. II,
Chapter XV); Mandelbrojt 1937 and Mandelbrojt–Wiener 1936 (used through [N92], [N93], Levin–Livshits and Belov); Mikheev 1975, 1983 (through [N93] and Hare); Erdős–Turán 1941 (through Rudin).
Of Carbery–Wright and the St. Petersburg paper of Nazarov–Sodin–Volberg only the abstract or the introduction was read (only the form of their exponents is used; the exponent 1/deg P is stated
in the introduction of arXiv:math/0108213, which was opened).

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 e955a003f4bcd46a319852f53cd8e143). Verdict: **CONFIRMED WITH CORRECTIONS**. Corrections applied: two corrections of wording (Section 1.5, what Hajela constructed; proof of the corollary on cyclic vectors, "orthogonal to e^{inx}f for all n ≥ 0"). No theorem was changed.
