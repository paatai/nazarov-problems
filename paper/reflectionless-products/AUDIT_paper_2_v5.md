# Paper audit 2, version 5 — `paper/reflectionless-products/`

Audited: `main.tex` md5 `94ddd4f2b53b4027f819c5527d6f0e6b` (commit `1a8ac96e`), working-tree `main.pdf`
md5 `6dfbc779aa7ffa6d0623aa6afa003b85` (65 pages), `STATUS.md` (section "Version 5"), the 12 new files in `code/`,
against `targets/reflectionless-products/{constructor_E, audit_hostile_E, blind_statements_E, blind_reconstruction_E}.md`,
`AUDIT.md` (coordinator's verdict, fifth pass) and `code_E/`, `code_hostile_E/`, `code_blind_E/`.
No git write command was run; only this file and `code_audit2_v5/` were written.

## Verdict: PASS WITH FIXES

The mathematics of Section 12 is correct, the build is clean, the code matches `STATUS.md`, and the stored outputs reproduce.
Four issues need fixing:

1. One credit claim is not supported by the coordinator's verdict.
2. One physical description has the wrong sign.
3. One theorem pinpoint in the bibliography is wrong.
4. One precision claim about a script is wrong.

## Required fixes (exact Old/New; each Old occurs exactly once in `main.tex`)

All six pairs are checked by `code_audit2_v5/check_fixes.py`. Each Old string occurs once and each New string zero times. A copy
with all six applied builds in four pdflatex passes with 0 errors, 0 warnings, 0 undefined references, 0 overfull/underfull
boxes, no "??", and 65 pages. The output is in `code_audit2_v5/check_fixes_output.txt`.

**F1. Corollary T′ was checked by one check only (§1.10, "Results added in version 5").**

- `AUDIT.md` (fifth pass) lists T′ in neither "verified by two passes" nor "one pass only".
- The hostile rated it VALID WITH FIXES (m3, m4).
- The blind statements R1–R5 do not contain it.

The paper nevertheless says "Both checks confirmed … and Corollary T′".

- F1a. Old: `Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, Theorems~\ref{thm:Vp} and~\ref{thm:Xp}, and Corollary~\ref{cor:Tp}; in particular`
  New: `Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, and Theorems~\ref{thm:Vp} and~\ref{thm:Xp}; in particular`
- F1b. Old: `Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness`
  New: `Proposition~\ref{prop:TH}, Corollaries~\ref{cor:AC1} and~\ref{cor:Tp}, Proposition~\ref{prop:FAT}, the uniqueness`

This is consistent with T′'s existing † in §1.7 and Remark T(b).

**F2. Remark MP(d): the exterior mass repels the cloud; it does not attract it.**

- For an exterior atom at y < a, G′ contains +(x−y)^{−β} > 0, so −G decreases away from y, and symmetrically for y > b.
- Per unit mass, the exterior contribution to −G is the same repulsive pair potential −|x−y|^{1−β}/(1−β).
- The constructor's text speaks of a "repulsive gas in the convex well −G".

The fix:

- Old: `which contains the attraction of the exterior mass`
- New: `which contains the repulsion by the exterior mass`

**F3. [BHS, Theorem 4.4.8] is not the result cited.**

- Two independent citing papers give BHS Theorem 4.4.8 as uniqueness of the logarithmic equilibrium measure on compact
  sets: Laugesen et al., arXiv:2106.10255 ("[8, Theorem 4.4.8]"), and arXiv:2609.35438. Theorem 4.4.5 is Riesz uniqueness for 0<s<n.
- BHS §4.4 is what the literature cites for the two facts used here:
  - conditional strict positive definiteness of the Riesz kernel for s<0: Chafaï–Saff–Womersley, footnote 1, "[5, Section 4.4]";
  - external fields: Dragnev–Orive–Saff–Wielonsky, "see also Section 4.4 in the recent monograph [8]", together with Theorems 4.4.7 and 4.4.14.
- The writer copied the number from the hostile audit unchecked.

The fixes:

- F3a. Old: `negative exponents \cite[Theorem~4.4.8]{BHS}` New: `negative exponents \cite[\S4.4]{BHS}`
- F3b. Old: `Hardin and Saff \cite[Theorem~4.4.8]{BHS}` New: `Hardin and Saff \cite[\S4.4]{BHS}`

**F4. Item (p): `check_thmJ_V.py` runs at 30 digits, not 20.**

The script sets `mp.mp.dps = 30`, and `blind_reconstruction_E.md` §6 says "mpmath, 30 digits".

- Old: `(blind reconstruction, $20$ digits)`
- New: `(blind reconstruction, $30$ digits)`

## What was verified

**Consistency after the change.**

- Abstract (new tail), §1.6 last paragraph, §1.7 (MP, AC, R(a)–(d), W′, M′, V′, X′, T′ with †, and the text after it on TH/AC1
  and (AC-atom)), §1.8 Method, §1.9 Scope, §1.10 Verification, §1.11 Organization, and §13 all agree with the theorems of Section 12.
  This covers prob:full: open under (H1) only for atoms that are two-sided limits with Ā of positive measure, via R(a) and M′.
  It also covers (AC-atom) with m1 "dense in Ā∩J" and the m2 fat-Cantor example, prob:gaps with T′, the conjecture paragraph with X′,
  and the open questions without (H1).
- The revised v4 statements are consistent with the new results: the Scope's former "missing statement", Remarks M(b), V(a)
  ("Theorem V′ replaces it…") and T(b) (T′ with †).
- Theorem S was renamed Theorem R, and every `thm:S` reference is the self-similar theorem. No undefined or "??" references.

**Credits vs `AUDIT.md`.**

- Two-check items in the paper:
  - MP in the blind's every-point form, with the closedness argument credited correctly;
  - AC (= AC0); R (= S, with R(c) "positive measure" credited to the blind);
  - W′; M′ (prob:full under (H1) when Ā is Lebesgue-null); V′ (= HL″); X′ (= G′, with daggers inherited, m4).
- One-pass items (†): TH and AC1, both as `AUDIT.md` lists them. FAT, Remark MP(b) uniqueness and Remark AC are also †.
  Only T′ is mis-credited (F1).
- The m6 credits are present in §1.8 and Remark MP(e): McCann; Carrillo–Chipot–Huang citing Carrillo–Ferreira–Precioso;
  classical Riesz theory for s<0 (BHS, CSW, DOSW); JN II §9.1 as the closest analogue of AC0.
- The novelty statement matches the coordinator: "ingredients known; application new as far as we can tell".
- The m1–m5 fixes are applied.

**Bibliography** (Crossref, arXiv API, zbMATH, publisher pages).

- Authors, titles, venues, years, volumes, issues, article numbers, pages and DOIs are correct for:
  - [CCH] Philos. Trans. R. Soc. A 372 (2014), no. 2028, 20130399, arXiv:1403.7420;
  - [CFP] Adv. Math. 231 (2012), no. 1, 306–327, arXiv:1110.6513;
  - [CSW] J. Math. Anal. Appl. 515 (2022), no. 1, 126367, arXiv:2108.00534;
  - [DOSW] Constr. Approx. 57 (2023), no. 1, 1–43, arXiv:2104.03733;
  - [Mc] Adv. Math. 128 (1997), no. 1, 153–179;
  - [BHS] Springer Monographs in Mathematics, 2019, doi:10.1007/978-0-387-84808-2.
- [ST] is Grundlehren 316, Springer, Berlin, 1997 (zbMATH 0881.31001), doi:10.1007/978-3-662-03329-6. Correct.
- [La] is Grundlehren 180, 1972 (zbMATH 0253.31001), doi:10.1007/978-3-642-65183-0. Correct.
- The only error found is the BHS pinpoint (F3).

**Section 12 at referee level.**

- MP, Steps 1–5:
  - (EL), and concavity of G from (W^e)′<0 (Lemma gap);
  - quantile interpolation, and convexity of s↦Φ(μ_s) from the convexity of r↦−r^{1−β};
  - the right derivative via monotone convergence and the change of variables g∘F_0, so ν_I is a minimizer;
  - the Frostman inequality via interpolation to mδ_x, and every support point via closedness of {V_0=V̄}.
- Lemma cusp, including (E1) and both domination bounds. AC, including positivity through the Poisson kernel of Lemma weyl.
- R(a)–(d), including the Baire step. FAT, W′, M′, V′ (Theorem U with a=0 by (H1)), X′.
- T′, including the hypotheses of Lemma dirichlet(c) with O=(b,b+δ′/2) and U=(b,b+δ′).
- TH (the recursion m(s)≤ε(s)m(2s), ε→0) and AC1. Remarks MP(b), MP(c) and AC. The fat-Cantor example.
- Every cited lemma (lem:field(b), lem:pointwise, lem:derivative(b), lem:weyl/eq:Poisson, lem:edge, lem:contfield,
  lem:dirichlet(c), lem:gap, Theorem F, Prop. M, Theorem U) states what is used.
- No gaps found beyond F2.

**Code.**

- All 12 md5s equal `STATUS.md`, and each file is byte-identical to its origin in `code_E/`, `code_hostile_E/` or `code_blind_E/`.
- `code/` has 74 files; the largest is 25,192 bytes, so all are under 1 MB.
- All six scripts were rerun from a fresh `/tmp` copy with one thread (OMP/OPENBLAS/MKL=1). Total time was about 75 s; nothing was skipped.
  - Byte-identical: `extrapolate`, `check_periodic_gap` and `check_thmJ_V`. `test_energy_discrete` is identical except that
    the stored output has an extra trailing `DONE` line, as `STATUS.md` says.
  - `periodic_gap` and `gap_vs_weight` differ only in the residual and `sym` columns, at the 1e-14 to 1e-16 level.
    All gaps and ratios are identical, and the maximum residual is 9.5e-14 < 1e-13.
- Every number in Remark AFnum and item (p) traces to an output:
  - (a): nine gaps at N=8/64/512; limits 0.2274/0.2113/0.1855 and 0.0754/0.0696/0.0603; fitted exponents
    0.8713/0.8025/0.7147 against 0.8696/0.8000/0.7143; ratios 0.279…0.403 ("about 0.40 W₀").
  - Hostile 30-digit gaps: 0.2611928923, 0.1344088419, 0.249340128.
  - (b): G″ max −0.651/−0.620/−0.558 (≤ −0.55); gradient ≤ 8.5e-10; field ≤ 1.6e-17; 60 competitors, minimum gain ≥ 0;
    splitting ratio 1.0000; cusp to four digits.
  - (c): |V′| ≤ 2.35e-5 < 3e-5 at t=0.3, 2, 5; the signs to the left of −1 and on (−1,0) are as stated.
- One mismatch: the "20 digits" claim (F4).

**Build and formalities.**

- Four pdflatex passes in a fresh `/tmp` directory give 0 errors and 0 warnings. The only log match for "warning" is the
  `infwarerr` package banner. There are 0 undefined references, no "??", 0 overfull and 0 underfull boxes, and 65 pages.
- The text of the built PDF is identical to `pdftotext` of the working-tree `main.pdf`. Only the md5 differs, because of timestamps.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 53) and `pdfauthor` (l. 5) are set; pdfinfo shows Author "Curated by Paata Ivanisvili".
- "This work was done with Grok Bot and Cursor agents." appears exactly once, and is the only mention of either name.
- No e-mails or affiliations. The only URLs are 21 doi.org links.

## Optional suggestions (not required)

1. In item (p), `test_energy_discrete.py` mixes double precision with mpmath at 30 digits (`mp.mp.dps = 30`). Consider
   "(adversarial audit, partly $30$ digits)", since the item says "double precision unless stated otherwise".
2. Give pinpoints for the Frostman characterization:
   - [ST, Theorem I.1.3] is the weighted equilibrium theorem with the Frostman inequalities; DOSW cites it this way.
   - For [La] the hostile suggests Ch. VI, which I could not confirm within the time box.
   - [La]'s place is "Berlin–Heidelberg–New York" in zbMATH.
3. `AUDIT.md` lists "supports with infinitely many gaps" as open. The paper only implies this, through "a full description … remains open".
   Consider adding it to the list of questions in §1.9 or §13.
4. Remark AFnum(c): "zero on [0,∞)" and "negative to the left of −1" are read off three points each (t=0.3, 2, 5 and t=−1.5, −1.1, −1.01).
   Consider "at the tested points".
5. End of §1.6: only Theorem Z(i) carries the absolute-continuity hypothesis, since Z(ii) is an existence statement. Consider "Theorem Z(i)".
6. §13 mentions Proposition FAT without \onepass, although TH carries it there.
7. Wording:
   - JN2: "a variational argument of this kind" could read "an extremal problem and a maximum principle", which is closer to JN2 §8–9.
   - [CCH, Remark 3.4] is unnumbered in arXiv v1, where it follows Theorem 3.3. The published numbering was not checked.
8. Proof of Lemma cusp: "Fubini, justified by the bounds below" bounds |h_t|. The integrability of ∫|k(s−τ)−k(p−τ)| ds dν(τ)
   could be stated explicitly; it holds.
9. X′ is credited to both checks, following `AUDIT.md` (G′ is in the two-pass list). Note that the blind's statements covered only its half-line case (R4(iii)).

## Confirmation of revision 1

Checked: `main.tex` md5 `ce1c6aa0f39aae3e04a93f6739b1ef55` (commit `d9ecab96`, identical to the working tree) and working-tree
`main.pdf` md5 `0039190ad59d2dc701277dad1bf85f26` (65 pages), against the audited commit `1a8ac96e` and `STATUS.md`
("Version 5, revision 1").

**Verdict: PASS.**

**(a) My fixes are in place.**

- F2 is applied exactly (l. 2066, "repulsion by the exterior mass").
- F3 is applied exactly in both places (l. 451 and l. 2068, `\cite[\S4.4]{BHS}`). No `Theorem~4.4.8` remains in the source or the PDF.
- F1 is applied in substance, through the other auditor's R5, which goes further.
  - The two-check list now ends "Corollaries W′ and M′, and Theorem V′".
  - "Theorem X′ and Corollary T′ were not among its statements; these four were checked by the audit only".
  - X′ and T′ open the list of statements checked by at most one check, and X′ carries `\onepass`; T′ already did.
  - This matches `blind_statements_E.md`, where neither X′ (G′) nor T′ is among R1–R5, and the corrected ledger in `AUDIT.md` (l. 191).
- F4 is applied in substance.
  - `check\_thmJ\_V.py` is now listed at 30 digits, which matches `mp.mp.dps = 30` in the script.
  - The new `test\_energy\_discrete.py` wording (Hurwitz zeta values, fields and potentials with 30 digits, energies in double precision)
    matches the script. `mp.zeta`, `Phi_P`, `Psi_P`, `lattice_sum`, `G` and `V0` run in mpmath at 30 digits, and `energy()` runs in numpy float64.
    This also settles my optional suggestion 1.

**(b) The other changes are correct.**

- c → b in Corollaries W′ and M′ and their proofs (l. 411, 415, 2122, 2126).
  - c is the field value fixed by the standing assumption of §1.7. No c multiplier remains.
  - b matches the convention b t₊^{β/2} of Theorem V and Remark V(b). b>0 follows from ν≠0 and supp ν=ℝ.
- Theorem V′ needs supp ν=[0,∞) (l. 380, 408, 454).
  - This matches the statement of Theorem V′.
  - In Theorem V the hypothesis m₁|_(0,∞)≪ν forced the support, so the replacement hypothesis must state it.
  - All three sentences read correctly.
- The version-4 record (l. 459) is correct.
  - The v4 missing statement was posed under (H1) (v4 source, l. 1972).
  - The overstatements (hostile D, m5) were that a counterexample would have a singular part inside the interior of its support.
  - By Theorem R(d), which carries the standing (H1) of §1.7, Lemma AC holds on every atom-free open interval of the support.
    So a counterexample has an atom in the interior of its support.
- Remark AFnum now points to "item (p) of §13.3". `subsec:numerics` is §13.3, "Numerical checks", and it contains item (p).

**(c) Nothing else changed.**

`git diff 1a8ac96e d9ecab96 -- main.tex` changes 15 lines (lines 380, 408, 411, 415, 425, 451, 454, 459, 461, 2066, 2068, 2122,
2126, 2178, 2315). A token-level diff shows that every changed token belongs to the 19 replacements listed in `STATUS.md`.

**(d) Build.**

- Four pdflatex passes in a fresh `/tmp` directory: 0 errors, 0 warnings (the only match is the `infwarerr` banner),
  0 undefined references, 0 overfull and 0 underfull boxes, no "??", 65 pages.
- Author is "Curated by Paata Ivanisvili", and the acknowledgment sentence appears once.
- `pdftotext` output is identical to that of the working-tree `main.pdf`.

**Optional, not required.**

- Theorem X′ now has two `\onepass` markers: one on the statement, and one on the sentence about the parts inherited from Theorem X.
  The second is redundant.
- §1.7, l. 434 ("Corollary T′ rests on Lemma dirichlet(c), whence its marker. Two further statements…") is still true.
  It could also say that X′ and T′ were checked by the audit only.
