**22 December 2026, 15:15 PT: outdated status sentences corrected.** Section 12, item 4 (for p = n/(n−2) the order in λ is exactly λ); in this file the sentence on the state of [ACL26]. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 cbd031f2b34ca85499efaf87876a71a5, `main.pdf` md5 ce3e08b66163b84d681034d19efcf23b, 43 pages (other md5 sums in this file are older).

## Version 5.3 (05:34 PT, 22 December 2026): dimension-free bounds for every λ in (0,1] and the order in λ are known; the paper stays FINAL

The paper said that for cubes and for general bodies, fixed λ < 1 and large p, it is open whether ε*_K(n,p,λ) is bounded below independently of n, that no quantitative lower bound as λ → 0 is known, and it asked whether the rate (n−2)λ for balls is sharp. These questions have been answered since (sheet N029, items (xiv) and (xii), `targets/almost-centered-lambda/AUDIT.md`; paper `paper/almost-centered-lower-bounds`): yes, for every symmetric convex body, every λ in (0,1] and every p > 1; ε* ≥ c(n,p)λ² for every body; for balls, n ≥ 3 and p > n/(n−2) the exact order is λ². Dated notes say this in the abstract, after Theorems F and I, in Section 8 (limit for cubes; Problem 8.23), at the end of Section 11 and in items 4 and 5 of Section 12; reference [ACL26] added. The note after Problem 8.23 says that its answer is positive; this follows in two lines from the lower bound.
No theorem, proof or number of a statement changed. The version line is on the first page. **The new sentences were not read by the paper auditors.** The new paper [ACL26] (`paper/almost-centered-lower-bounds`) is final since 22 December 2026 (version 2, 12:30 PT); every note also cites the sheet, whose items (xii), (xiv) and (xvii) have been verified. Exact old and new text: `REVISIONS.md`, section "Version 5.3".
43 pages (version 5.2: 42). `main.tex` md5 `0704d1d1630e9108cf8167740993e4ae`, `main.pdf` md5 `8a2afc3bbafcb1d002f3809bbd46a0c4`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `7d8774a51779db3d584abd5d0fc7225d`, `main.pdf` md5 `e4d1be67587aa9560f97063be7d0533f`; its record follows.

## Version 5.2 (02:25 PT, 22 December 2026): the conjecture on balls is false; the sharp constant for balls is known; the paper stays FINAL

Versions 2–5 conjectured that the best constant for Euclidean balls tends to infinity with the dimension. This is false: c_ball(n,p) = p/(p−1) for all n and p (sheet N029, item (ix), `targets/uncentered-balls-sharp/AUDIT.md`). The conjecture is replaced by a remark with the same number (1.5) that states this. Changed as well: the sentence on balls in the abstract (it was not in the list), a sentence after Theorem H, the title and the last paragraph of the subsection with numerical values for balls (two sentences there on the obstacle to a proof are deleted), item 2 of the open problems; reference [N029] added. The question at the end of item 5 (explicit bounds for balls and λ < 1) is unchanged, because the result on it has not been checked by a second reader. All other numbers are unchanged.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 5.2".
Acknowledgments: standard acknowledgment sentence.
42 pages. `main.tex` md5 `7d8774a51779db3d584abd5d0fc7225d`, `main.pdf` md5 `e4d1be67587aa9560f97063be7d0533f`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `ac9d610cf84a235e88771040b0fb43d6`, `main.pdf` md5 `01d1b08bbde71f32658c3e4bebcc4289`; its record follows.

## Version 5.1 (2026-12-21 23:08 PT; the centered inequality below the fixed-point range)

**Version 5.1 (three status sentences, one reference).** The paper said that the centered inequality for n ≥ 3 is known only for p close to 1. It has been proved since for 1 < p < n/(n−2) and every symmetric convex body (sheet N023), which answers the first part of open problem 4 for these p. The sentences in §1.2, at the end of Section 11 and in Section 12 (problem 4) now say so. No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 5.1".
`main.tex` md5 `ac9d610cf84a235e88771040b0fb43d6`, `main.pdf` md5 `01d1b08bbde71f32658c3e4bebcc4289`, 42 pages; clean log. The paper stays FINAL.

## Version 5: FINAL (2026-12-11 02:24 UTC) — both v5 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v5.md`): PASS — exactly the 14 replacements; R1, R2, R4, R5 verbatim, R3 with the standard error 0.016 (correct), S1–S4 as applied;
the other auditor's changes checked; the rebuilt PDF byte-identical. Audit 2 confirmation (`AUDIT_paper_2_v5.md`): PASS — R3, R4 verbatim, R1 and R2 in the merged
wording acceptable; the λ = 0.25 sentence checked against all 225 stored rows; the rebuilt PDF byte-identical. Cosmetic: three sentence-ending periods restored in this
file after the replacement of the quoted acknowledgment sentence. Optional, not adopted after confirmation: 'a level-by-level proof' at line 1194. Final files: `main.tex`
md5 `9d112e00dc76fd77fce3e27e0910f575`, `main.pdf` md5 `1d5dfbd162c913a5a97c157ec35a8109`, 42 pages. Title unchanged.

## Version 5, revision 1 (coordinator, 2026-12-11 02:17 UTC) (confirmed)

Both v5 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v5.md`, md5 b94eba0f5b0fdb8e5cddba4625972355: R1–R5, optional S1–S5; audit 2 `AUDIT_paper_2_v5.md`,
md5 f718c55cbbc0f8f578480bdee910800a: R1–R4, optional O1–O9); no mathematical error. Revision 1 = 14 exact replacements: (1) \auditonly on the restated range
p < p_F(λ) after Corollary 8.14 (a1 R1); (2) §1.4: Lemma 8.4 rated valid with a fix of its equality example (a1 R2 = a2 O1); (3) §8.4: the Monte Carlo standard error 0.016
of the cube-in-cube ratio at λ = 0.99 (a1 R3 = a2 R1); (4) after Problem 8.23: 'a proof cannot rest on one lower level at a fixed ratio' (a1 R4 = a2 R2); (5) §8.4: the
chain without its last link at λ = 0.25 (a1 R5); (6) 'the analogue of question (a) for cubes and fixed λ < 1' (a2 R3, line-1138 version); (7) proof of Theorem 8.11:
'≤' for ω = 0 (a2 R4); (8) Theorem F(d): p_F(λ) defined for 0 < λ < 1 (a1 S1); (9) Theorem F(c): pointer to Theorem 8.15 for n₀ (a1 S3 = a2 O3); (10) '1 to 9 per cent'
(a1 S4); (11) the null set ∂Q for f = 1_Q (a1 S2 = a2 O5); (12) the blind's files include its role instructions (a2 O2); (13) non-empty U in the definition of ω_K(λ)
(a2 O4); (14) Remark 8.16: the blind found the misprint independently (a2 O6). STATUS.md: the prescribed acknowledgment sentence is no longer quoted (a2 O7); the
AUDIT.md md5 note updated (a2 O8). Not adopted: a1 S5 (measurability of Ψ; the integral can be read as an upper integral and the proofs do not use it). `main.tex`
md5 9d112e00dc76fd77fce3e27e0910f575; `main.pdf` md5 1d5dfbd162c913a5a97c157ec35a8109, 42 pages; four pdflatex passes with SOURCE_DATE_EPOCH=1796791200 in
`/tmp/uncent_v5_rev1_021550`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 5 — WRITTEN, NOT YET AUDITED (2026-12-10, paper writer)

Status: **VERSION 5: WRITTEN, NOT YET AUDITED.** It adds the verified sixth pass (fixed $\lambda<1$: the outside mass) as Theorem F and Section 8. Version 4 (FINAL, 32 pages) and all older sections are recorded below, unchanged.

- `main.tex` md5 `16b788f4cf3856ce2dfe29ea3a601f54` (1403 lines; version 4 final: 1070 lines, md5 `421f239b68ff08be1600b5727804b26c`); `main.pdf` md5 `ddfa566fb26355ec3307e23dda62707b`, **42 pages** (version 4: 32), 784640 bytes.
- Title unchanged: "Lower bounds for uncentered maximal functions: dimension-free bounds for every $p$ and fractional covers touching the boundary" (pdftitle and running head unchanged). "Every $p$" still refers to $\lambda=1$ (Theorem E); for $\lambda<1$ the abstract and Theorem F say what is now known (balls and cross-polytopes for every $p$; every body for $\lambda$ close to $1$; cubes open for large $p$).
- Backup of version 4, taken from git (read-only `git show HEAD:…`) before any edit, in `/tmp/uncent_v5_backup/`: `main_v4_git.tex` (`421f239b68ff08be1600b5727804b26c`), `main_v4_git.pdf` (`d4542fce2e09b3e8b628a1c97562e606`), `STATUS_v4_git.md` (`1dec912a5c3a13daa161afa920a0dfa6`).
- Build: four passes of `pdflatex -interaction=nonstopmode -halt-on-error` with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1` in the fresh directory `/tmp/uncent_v5_20261211_013204` (final), all exit 0. The log has no errors, no warnings, no undefined references or citations, and no overfull or underfull boxes; the PDF text has no "??". pdfinfo: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty, CreationDate and ModDate Wed Dec 9 04:40:00 2026 UTC (all as in version 4). A second fresh build (`/tmp/uncent_v5_repro_final_20261211_013211`) gives the same PDF md5. Only `main.pdf` was copied back; the other `/tmp/uncent_v5_*` builds were of drafts.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are unchanged. The unnumbered Acknowledgments subsection contains exactly the prescribed acknowledgment sentence, once in `main.tex` and once in the PDF text. A scan of `main.tex`, the PDF text and the 26 new code files finds no other company, product or AI-tool names, no e-mail addresses and no URLs (the only `@` are NumPy matrix products in the new code and `@{}` in the tables of version 4). The two new bibitems have no DOI or URL; the new search sentence names no service ("two citation indexes", "arXiv", "a bibliographic database").
- No git write command was run (read-only `git show`, `git status`, `git ls-tree` only). Nothing outside `paper/uncentered-maximal-dimension/` was written, except scratch copies in `/tmp`.
- The fifth pass (constructor E, `constructor_E.md` md5 `34cd4cb3d09c82270374aecc7ec50583`) is unaudited and is not used. The only statements of it in the paper are the statements on cubes in §8.3 (Lemma 8.18) that the sixth write-up proved again (its Lemma F5); the credits say so. The cube-in-cube limit $(1-\lambda)/(1+\lambda)$ of E9(b), quoted in the sixth write-up's numerics and evaluated in §6 of `caps_highdim.py`, is not used: the paper quotes only Monte Carlo values and the proved bounds of Proposition 8.8 and Corollary 8.7(a).

### Sources (sixth pass, `targets/uncentered-maximal-dimension/`, read only)

| file | md5 | content |
|---|---|---|
| `constructor_F.md` | `1e9cbb1608bedfae15aef397704314db` | sixth write-up: Lemmas F1a–F1f, Theorem F1, Corollary F1, Proposition F3, Lemma F2a, Theorem F2, Corollary F2′, Theorem F4, Lemmas F5, F6, Proposition F7, (ML$_p$), the iteration, numerics (`code_F/`) |
| `audit_hostile_F.md` | `1552366ec68cbe81e33c87c0de266d45` | no fatal or serious error; all results VALID (F1b VALID WITH FIXES); fixes X1–X8; check of [IJN, Theorem 1]; novelty: Theorem F1/Corollary F1, Theorem F4, Corollary F2′ NEW AS FAR AS WE CAN TELL, Lemma F1b possibly folklore, F5–F7 elementary; numerics (`code_hostile_F/`) |
| `blind_statements_F.md` | `61a97d4fc17946990725b5b9a603f581` | statements R1–R5 given to the blind reconstruction (level 1) |
| `blind_reconstruction_F.md` | `4b5407f651ac1207ff277fb7cc069f3a` | blind F′ (backup run after the first blind run timed out; isolated packet, clean access): R1–R5 PROVED, no extra hypothesis; own route (Lemma F, flow along rays; Proposition O; Brunn–Minkowski caps); own constants; check and repair of [IJN, Theorem 1]; numerics (`code_blind_F/`) |
| `AUDIT.md` | `82ee75527cf86069b5b97efa6a215591` (before the precision note; now `7f4b0786d32cf36bc7d7252533a1830c`) | coordinator's verdict: sixth pass VERIFIED; list verified by two passes (R1–R5, Proposition F3) and single-pass list |
| `NOTE.md` | `ccda7e8e822df70c5c412a9ac8f5a1c9` | problem note (context only) |
| `constructor_E.md` | `34cd4cb3d09c82270374aecc7ec50583` | fifth write-up, unaudited: not used |

### Verified list → version 5

| verified by two passes (AUDIT.md) | version 5 | marks |
|---|---|---|
| Theorem F1 / Corollary F1(a) = R1: $\Out_\lambda(U)\le C(1-\lambda)\lvert U\rvert$, absolute $C$ | Corollary 8.7(a) first sentence; Theorem F(a) first clause | unmarked; $C=3$ (†), $C=29$ (∗); Theorem 8.2 itself (†), since R1 is only its qualitative consequence and the blind used its own Proposition O |
| Corollary F1(b),(c) = R2 | Corollary 8.7(b),(c); Theorem F(a) last sentence | exponential decay unmarked; the write-up's $\omega_n$ (†), the blind's (∗) |
| Theorem F2 = R3 | Theorem 8.11 with (8.12); Theorem F(b) | statement and (8.12) unmarked (the blind derived the same inequality); first $\eta$ (†), second $\eta$ (∗) |
| Theorem F4 = R4 | Theorem 8.15(a),(b) first sentences and last paragraph; Theorem F(c) | unmarked; explicit $n_0$ and gains (†), the blind's thresholds and gains (∗) |
| Corollary F2′ = R5 | Corollary 8.14(a); Theorem F(d) first sentence | unmarked; (b) ($p_F$, $\lambda_F(p)$, numbers) (†); (c) the blind's $\lambda_p$ (∗) |
| Proposition F3 (also remarked by the blind) | Proposition 8.8; Theorem F(a) second sentence | unmarked |
| single pass (hostile only) | Lemmas 8.3–8.6, Theorem 8.2, $C=3$, Corollary 8.14(b), explicit constants of Theorem 8.15, Theorem 8.15(c), Remark 8.17 last sentence, all of §8.3 (blanket mark) | (†) |

### Numbering map (sixth pass → version 5)

| source | version 5 |
|---|---|
| definition of $\Out_\lambda(U)$ | (8.1) (`eq:out`) |
| Theorem F1 | Theorem 8.2 (`thm:out`, †) |
| Lemma F1a | Lemma 8.3 (`lem:rays`, †), with X5 |
| Lemma F1b | Lemma 8.4 (`lem:oned`, †), equality example of X1 (general form) |
| Lemma F1c | Lemma 8.5 (`lem:lines`, †) |
| Lemmas F1d, F1e, F1f and Remark (3) after Corollary F1 | Lemma 8.6(a)–(d) (`lem:caps`, †) |
| Corollary F1 | Corollary 8.7 (`cor:out`) |
| Proposition F3 | Proposition 8.8 (`prop:cubeout`) |
| blind's Lemma F and Proposition O | Remark 8.9 (`rem:flow`, ∗) |
| Lemma F2a | Lemma 8.10 (`lem:L2lam`) |
| Theorem F2, (F2.1), the one-level inequality | Theorem 8.11 (`thm:gainout`), (8.12) (`eq:gainineq`), (8.13) (`eq:onelevel`) |
| Corollary F2′ | Corollary 8.14 (`cor:everyK`) |
| Theorem F4 | Theorem 8.15 (`thm:ballslambda`) |
| (L1) = [IJN, Theorem 1]; X3, X8 | Remark 8.16 (`rem:IJN`) |
| F4 Remark (3); blind Remark 8.2 | Remark 8.17 (`rem:consistency`) |
| Lemma F5 (with E3 re-proved) | Lemma 8.18 (`lem:cubeslambda`, †), with X2 |
| §5.1 (the limit) | paragraph after Lemma 8.18 (†) |
| Lemma F6 | Lemma 8.19 (`lem:layer`, †) |
| remark after F6 | Remark 8.20 (`rem:twolevel`, †) |
| Proposition F7 | Proposition 8.21 (`prop:tla`, †), (8.22) |
| (ML$_p$) | Problem 8.23 (`prob:MLp`; the implication †) |
| §5.2 iteration; X6, X7 | Remark 8.24 (`rem:iterate`, †); $m(t)$ defined in the preamble of §8.3 |
| numerics of all three | §8.4 (evidence only) |
| summary | new Theorem F (`thmOut`) in §1.3, (a)–(d) |
| version 4 Theorems F, G, H | Theorems G, H, I (labels `thmNat`, `thmBall`, `thmLam` unchanged) |
| version 4 Sections 8–12 | Sections 9–13 (classes 9, balls 10, question (b) 11, open problems 12, computations 13) |

### Hostile fixes (sixth pass)

| fix | where | status |
|---|---|---|
| X1 (Lemma F1b: the equality example on $[\beta-3\ell,\beta]$ has $g<0$ for $\lambda<\frac14$; use $[\beta-2\ell,\beta]$; optional general example) | Lemma 8.4: the general example on $[\beta-\ell/q,\beta]$, $q=\frac{\lambda-\mu}{1-\mu}$ (for $\mu=2\lambda-1$ it is $[\beta-2\ell,\beta]$); "equality can occur, for every $\lambda$ and $\mu$" | applied |
| X2 (Lemma F5(b): $E_t=Q$, not $\operatorname{int}Q$) | proof of Lemma 8.18(b) ("while $E_t=Q$") and the limit paragraph | applied |
| X3 (Theorem F4 quantitative only for $n\ge n_0$; IJN's constant not explicit for $\lambda<1$, described by its authors as decaying exponentially in $n$) | last paragraph of Theorem 8.15; Remark 8.16; Theorem F(c) and the discussion after it; abstract ("explicitly except in finitely many dimensions") | applied |
| X4 ($(\lambda_p,1]$, not $[\lambda_p,1]$, for the explicit range) | Corollary 8.14(b): "for every $\lambda\in(\lambda_F(p),1)$" | applied |
| X5 (Lemma F1a(i): $r\in(0,R]$) | proof of Lemma 8.3: "$r\in(0,R]$, and since $c\notin Z$ we may let $r$ range over $[0,R]$" | applied |
| X6 (the iteration "does not close; this does not exclude other uses of the level-set inequality") | Remark 8.24, last sentence | applied |
| X7 (define $m(t)=\lvert E_t\rvert$; $\lvert U_s\rvert=m(s)+D(s)$) | preamble of §8.3 | applied |
| X8 (optional: misprint, the factor $\lambda^{-n(p-1)}$, and the joint measurability of $\psi(x,t)$ in IJN's proof) | Remark 8.16 ("appears in a denominator instead of a numerator"; the blind's repair of the measurability step) | applied |

### Changes from version 4

| place | change |
|---|---|
| preamble | macros `\cE`, `\Out`; subjclass adds 52A20; keywords add "outside mass, cone measure, Brunn's principle" |
| abstract | the clause "for $p\ge1+\lambda$ the question remains open" replaced by: the outside mass, at most $C(1-\lambda)\lvert U\rvert$ for every body and exponentially small in $n$ for balls and cross-polytopes (estimate on each line, caps of the cone measure); with Bourgain's theorem $\eps^*$ bounded below independently of $n$ for balls and cross-polytopes, every fixed $\lambda\in(0,1]$ and every $p>1$, explicitly except in finitely many dimensions (IJN); every body for $\lambda$ close to $1$; cubes open for large $p$, missing estimate isolated |
| §1.2, last sentence | adds "and Theorem F gives them for every $p$ and every $\lambda\in(0,1)$ for Euclidean balls and cross-polytopes, and for every body when $\lambda$ is close to $1$" |
| §1.3, after Theorem E | "Theorem E says nothing about $M_\lambda$ for $\lambda<1$" replaced by a paragraph defining $\Out_\lambda(U)$, $\omega_K(\lambda)$, $\omega(\lambda)$; new Theorem F (`thmOut`), (a)–(d); discussion (proof outline; (c) uses IJN in finitely many dimensions and is quantitative only in the dimensions $m\ge n_0$; nothing for question (b) at fixed $n$; for cubes the method gives nothing for $p\ge1+2\gamma_n(\lambda)/(1-\lambda)$; §8.3 and Problem 8.23) |
| §1.3 | Theorems F, G, H of version 4 renamed G, H, I |
| after Theorem I | version 4's "The proof of Theorem E does not extend to $\lambda<1$ …; whether … $p\ge1+\lambda$ is open" replaced by Theorem F(c) for balls and cross-polytopes (explicit for $n\ge n_0$; nothing at fixed $n$ as $\lambda\to0$, Remark 8.17) and "open for $p\ge\max\{1+\lambda,p_F(\lambda)\}$, for cubes and for general bodies" |
| §1.4 credits | novelty of Theorem F (Theorem 8.2 with Corollary 8.7, Theorem 8.11, Corollary 8.14, Theorem 8.15 new as far as we can tell; Proposition 8.8 elementary; classical ingredients listed; Lemma 8.4 may be folklore; §8.3 elementary, Lemma 8.18(a) the analogue of Theorem A); the searches for Theorem F; "six verification passes" (the fifth not audited, not used); new paragraph "Fifth and sixth passes" (what was proved, the eight hostile fixes, the IJN check, the timed-out first blind run and the isolated packet of blind F′, its route and constants, the single-pass list) |
| §1.5 organization | new sentence: "Section 8 bounds the outside mass, proves Theorem F, and treats cubes for fixed $\lambda<1$"; later sections renumbered |
| Remark 7.8(1) | adds "Section 8 bounds the missing term by the outside mass of the average" |
| new Section 8 | §8.1 the outside mass (8.1–8.9), §8.2 from the outside mass to a gain (8.10–8.17), §8.3 cubes (8.18–8.24), §8.4 numerical evidence |
| Remark 11.1 | last sentence added: "Corollary 8.14 gives a range of $\lambda$ that does not depend on $n$" |
| end of §11 | the list of partial routes as $\lambda\to0$ adds Corollary 8.14 (only for $\lambda\ge\lambda_p$) and Theorem 8.15 (only for $n\ge n_0(p,\lambda)$, which tends to $\infty$ as $\lambda\to0$); otherwise IJN remains the only route |
| §12 open problem 5 | rewritten: "Dimension-free bounds for $\lambda<1$: cubes and flat caps" ($p\ge\max\{1+\lambda,p_F(\lambda)\}$; cubes = limit as $n\to\infty$; Theorem F and Theorem 8.15(c); Problem 8.23; best $C\in[\frac12,3]$ (†); a bound for balls explicit in every dimension) |
| §13 computations | renaming of `timing.txt`; rerun sentence for version 5; three new items for the sixth-pass files and `README_code_F.md` |
| bibliography | [Ba97] K. Ball, An elementary introduction to modern convex geometry (1997); [Ga02] R. J. Gardner, The Brunn–Minkowski inequality (2002) |

Marks: (†) 33 → 56, (∗) 21 → 31, (‡) 10 → 13. The marking convention of §1.4 is unchanged; in Section 8 an unmarked statement was proved in the sixth write-up, checked by the hostile audit, and proved again by blind F′.

### Proof details new in version 5 (‡)

1. Proof of Theorem 8.11, first sentence: (8.12) for every $0\le f\in L^p$, $f\ne0$, follows from the case $f\in C_c^+$ by continuity (Lemma 2.1). The write-up proved its (F2.3) only for $C_c^+$ and passed to $c_K$ by density; the blind proved (8.12) directly for every $f$.
2. Sentence after Theorem 8.11: at $\lambda=1$ ($\omega=0$, $\gamma=\kappa_n$), (8.12) is the inequality $X(X-1)\ge\tau$ of the second proof of Theorem 7.6, with $s=2$. It replaces the write-up's remark that Theorem F2 at $\lambda=1$ "is Theorem E(a) with a weaker constant", which is not accurate (see the discrepancies).
3. Proof of Lemma 8.18(b): $U_t=\operatorname{int}Q$ exactly for $\frac{1+\lambda}2\le t<1$, because $U_t$ is open, lies in $Q$ and contains $\operatorname{int}Q$ (the write-up used $\lvert\partial Q\rvert=0$, i.e. equality up to a null set).

### Discrepancies between the sixth write-up, the hostile audit and blind F′ (with resolutions)

1. Constant $C$ in Corollary 8.7(a): write-up $C=3$ (via $\omega(\lambda)$; hostile: valid), blind $C=29$ (Proposition O and the cap bound $\tau_K(\beta)\le0.791(1-\beta+\frac1n)$). Resolution: an absolute $C$ unmarked, $C=3$ (†), $C=29$ (∗); open problem 5 asks for the best $C$, which lies in $[\frac12,3]$ (†).
2. Decay for balls: write-up $\frac{2-\lambda}\lambda(1-\frac{\lambda^2}4)^{n/2}$ (†), blind $\frac8\lambda e^{-n\lambda^2/32}$ (∗); for cross-polytopes $\frac{2-\lambda}\lambda(e^{-n\lambda^2/128}+(\sqrt e/2)^n)$ (†) against $\frac8\lambda(e^{-n\lambda^2/512}+e^{-0.19n})$ (∗). Both kept in Corollary 8.7(b),(c).
3. Gain: write-up $\eta=\min\{1,\frac{\eps^2}{4A^2+2\omega\eps}\}$ (†), blind $\min\{1,\frac{\eps^2}{8A^2},\frac\eps{2\omega}\}$ (∗); both from the same inequality (8.12), which is unmarked. Both kept in Theorem 8.11.
4. Thresholds for balls and cross-polytopes: write-up $n_0(p,\lambda)=\frac8{\lambda^2}\log_+\frac{4(1+\lambda)(p-1)}{\lambda^2}$ (balls; implicit for cross-polytopes) with gain $\min\{1,\frac{\eps_B^2}{4A_0^2+2\eps_B^2}\}$ (†); blind $\frac{32}{\lambda^2}\log\frac8{\lambda\eps_B}$ and $\frac{512}{\lambda^2}\log\frac{16}{\lambda\eps_B}$ with gain $\min\{\frac12,\frac{\eps_B^2}{8A_0^2}\}$ (∗). Both kept in Theorem 8.15.
5. Range of $\lambda$ for every body: write-up $p<p_F(\lambda)$, i.e. $\lambda\in(\lambda_F(p),1)$ (open interval, X4; the write-up's §0 had a closed interval); blind $\lambda_p=\max\{\frac12,1-\frac1{174(p-1)}\}$ with the closed range $[\lambda_p,1)$ and gain $\min\{\frac12,\frac1{288A_0^2(p-1)^2}\}$. Resolution: Corollary 8.14(a) qualitative, unmarked, closed $[\lambda_p,1]$ (R5); (b) open interval (†); (c) the blind's $\lambda_p$ (∗).
6. Caps: the write-up's caps use $\langle v,\theta\rangle>\mu$, the blind's $\ge$. The paper uses $>$ throughout; the blind's statements are quoted with its own conventions only in Remark 8.9 and Corollary 8.7(a) ($C=29$), where the difference does not matter.
7. Route: the write-up goes rays → lines → the one-dimensional Lemma 8.4 → Rademacher → caps; the blind uses a flow along rays preserving $dc/\delta(c)$ and its Proposition O. The paper follows the write-up; the blind's route is summarized in Remark 8.9 (∗). For this reason Theorem 8.2 and Lemmas 8.3–8.6 are (†): AUDIT.md lists "Theorem F1 / Corollary F1(a)" as verified, but the blind proved only the consequence R1.
8. Equality in Lemma F1b: the write-up's example fails for $\lambda<\frac14$ (hostile X1; `caps_highdim.py` confirms $g(\beta-3\ell)=\ell(4\lambda-1)$). The paper uses the hostile's general example, valid for all $\lambda$, $\mu$.
9. [IJN, Theorem 1]: the write-up used it as (L1) with an unspecified constant; the hostile found the constant not explicit for $\lambda<1$ (X3) and a misprint and a measurability gap (X8); the blind found the same, called the misprint harmless and supplied a repair of the measurability step. Resolution: Remark 8.16; "quantitative only for $n\ge n_0$" in Theorem 8.15, Theorem F(c) and the abstract.
10. The write-up's remark that Theorem F2 at $\lambda=1$ "is Theorem E(a) with a weaker constant" is not accurate: at $\omega=0$ its $\eta=\min\{1,\frac{\eps^2}{4A^2}\}$ is at least the factor-16 bound $\frac{\eps^2}{\eps^2+16A^2}$ of Theorem E(a), and is below the factor-1 bound of the blind's second proof only when $\eps^2<3A^2$. Replaced by the exact statement (‡ item 2).
11. Numerics: the write-up's §6(C) summary ("$\le0.035$ at $n=5$, $0$ at $n\ge20$" for the cube norm with $U$ a Euclidean ball) misreports its stored output, which gives $0.218$, $0.0782$, $0.0008$, $0.0000$ at $n=2,5,20,100$ ($\lambda=\frac12$); the paper quotes the stored output. Cube-in-cube Monte Carlo values at $\lambda=0.99$ fall slightly below the bound $\frac12$ of Proposition 8.8 ($0.497$), within the Monte Carlo error; the paper says "within the Monte Carlo error". The unsymmetrised excess $+0.0067$ in `caps_highdim.py` is superseded by `poly_caps_sym.py` (Monte Carlo noise), as the paper says.
12. The first blind run timed out with no report; blind F′ worked from the same isolated packet (one `ls` showed the name of the other reconstructor's output folder, never opened, per AUDIT.md). The paper says the first blind reconstruction timed out and describes the isolated set of files.
13. Theorem 8.15(c) (bodies whose caps tend to $0$): proved by the write-up and checked by the hostile; the blind only remarked it in parentheses. Marked (†).
14. Stored hostile outputs end with a line `EXIT 0` appended by its runner (four files); the reruns agree after removing it.

### Code (`code/`: 211 files, was 185; largest still `cert_cross_L128_g16_h1.txt`, 147737 bytes; all < 1 MB)

26 new files, copied byte for byte except for renames; no file of version 4 was changed or removed.

| file | md5 | origin |
|---|---|---|
| `check_F1_outside_mass.py` | `23a85329ebc7c04ccaa82ae495ba9209` | sixth write-up (`code_F/`) |
| `check_F1_outside_mass_output.txt` | `99f2ca1ce888fb5b86ddedf2d121e8cb` | sixth write-up |
| `check_F1_outside_mass_timing.txt` | `569bbf65dd092ab15db706bf289937fd` | sixth write-up (renamed from `timing.txt`) |
| `irregular_2d.py` | `a1a3d1c7aa2d75e3097ee450c7f3e103` | hostile audit (`code_hostile_F/`) |
| `irregular_2d.txt` | `85f09b750019aa164897b4f58562f386` | hostile audit (renamed from `.out`) |
| `caps_highdim.py` | `7ef73b74a12f970072e9c14f8df170a7` | hostile audit (imports `irregular_2d.py`) |
| `caps_highdim.txt` | `1e1771cd2a8b326b56a7ca66d4d35c8d` | hostile audit (renamed from `.out`) |
| `poly_caps_sym.py` | `d3adcba9e62a9f326f014b1023de7707` | hostile audit |
| `poly_caps_sym.txt` | `905a9c4326d4842055363f58d4b4390c` | hostile audit (renamed from `.out`) |
| `cube_lemmas.py` | `e536150611f9d138fea571aeb5f47dc8` | hostile audit |
| `cube_lemmas.txt` | `adcd815923ad0b994e819a3444f44f1b` | hostile audit (renamed from `.out`) |
| `consistency_F4_Hb.py` | `297c50bba811d67c5d7ef2fa67f95514` | hostile audit |
| `consistency_F4_Hb.txt` | `c5d9a4dea40f9ab2cfbca0484ae0f1bb` | hostile audit (renamed from `.out`) |
| `check_ray_flow.py` | `daa9cfac327ee3589f7b3dcdeab746e1` | blind F′ (`code_blind_F/`) |
| `check_ray_flow_out.txt` | `4ec649ec0459a8a30d408bd65fa35689` | blind F′ |
| `mc_outside_mass.py` | `1b7db293b0c29a543dbfd97c69e383b6` | blind F′ |
| `mc_outside_mass_out.txt` | `47823785f95881894e94c0801a270710` | blind F′ |
| `README_code_F.md` | `f7fc6cc8341adb0b9078bf9b101a4039` | this paper |
| `v5_rerun_*.txt` (8 files) | see below | this paper |

Reruns for version 5 (short reproduction of stored outputs only): the eight scripts copied to `/tmp/uncent_v5_rerun_20261211_004011` and run one after another with `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=NUMEXPR_NUM_THREADS=1`, `nice -n 10`, `timeout 900` (Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1); all exit 0 with empty stderr; about 256 s in total.

| rerun output | md5 | wall time | agreement with the stored output |
|---|---|---|---|
| `v5_rerun_check_F1_outside_mass.txt` | `99f2ca1ce888fb5b86ddedf2d121e8cb` | 20.7 s | identical |
| `v5_rerun_consistency_F4_Hb.txt` | `c5d9a4dea40f9ab2cfbca0484ae0f1bb` | 0.1 s | identical |
| `v5_rerun_poly_caps_sym.txt` | `c622ce0cf56740da921858a51d8c0f29` | 14.9 s | identical after removing `EXIT 0` |
| `v5_rerun_cube_lemmas.txt` | `dee4c883cfbafb93c2cc64a67de77330` | 51.5 s | identical after removing `EXIT 0` |
| `v5_rerun_irregular_2d.txt` | `736a7c7ba15741d4e532551346aac7da` | 29.2 s | identical after removing `EXIT 0` |
| `v5_rerun_caps_highdim.txt` | `b56d3e9b7829bb84ca8220a0ea31c897` | 58.4 s | identical after removing `EXIT 0` |
| `v5_rerun_check_ray_flow.txt` | `4ec649ec0459a8a30d408bd65fa35689` | 72.1 s | identical |
| `v5_rerun_mc_outside_mass.txt` | `47823785f95881894e94c0801a270710` | 9.1 s | identical |

Every number quoted in §8.4 was checked against these outputs. No new computation was made.

### Items for the auditors

1. Marking of Theorem 8.2 and Lemmas 8.3–8.6 as (†), with the first sentence of Corollary 8.7(a) unmarked (discrepancy 7). Corollary 8.7(a) is stated for all $\lambda\in(0,1)$ while R1 is for $\lambda\in[\frac12,1)$; for $\lambda<\frac12$ it is trivial ($\Out_\lambda(U)\le\lvert U\rvert\le2(1-\lambda)\lvert U\rvert$).
2. (8.12) unmarked: the blind derived the same inequality for every $0\le f\in L^p$ (§6 of its report); only the two choices of $\eta$ carry marks.
3. Corollary 8.14: (a) closed interval (R5, both), (b) open interval (X4, †), (c) the blind's explicit $\lambda_p$ (∗).
4. Theorem 8.15(c) and the last sentence of Remark 8.17 are (†); the blanket (†) for §8.3 covers Lemmas 8.18, 8.19, Remark 8.20, Proposition 8.21, the implication in Problem 8.23 and Remark 8.24.
5. The three (‡) items above.
6. The novelty sentences for Theorem F follow the hostile audit and AUDIT.md ("new as far as we can tell"; Lemma 8.4 may be folklore; Proposition 8.8 and §8.3 elementary).
7. §8.4: every number against the stored outputs; discrepancy 11.
8. The abstract and Theorem F(c) say "explicitly except in finitely many dimensions"/"quantitative only in the dimensions $m\ge n_0$" (X3); λ = 1 in the abstract's "every fixed $\lambda\in(0,1]$" is Theorem E.

## Version 4: FINAL (2026-12-10 16:28 UTC) — both v4 auditors confirmed revision 2 (PASS, PASS)

Audit 1 and audit 2 confirmations of revision 2: PASS — the only change from revision 1 is C1 ('λ ∈ (0,1)'); revision 1 plus C1 reproduces `main.tex` byte for byte;
fresh builds clean (32 pages). Final files: `main.tex` md5 `421f239b68ff08be1600b5727804b26c`, `main.pdf` md5 `d4542fce2e09b3e8b628a1c97562e606`, 32 pages. Title:
'Lower bounds for uncentered maximal functions: dimension-free bounds for every p and fractional covers touching the boundary'.

## Version 4, revision 2 (coordinator, 2026-12-10 16:26 UTC) (confirmed)

Revision 1 confirmations: audit 1 PASS; audit 2 FAIL on one wording point (C1): 'for fixed $\lambda<1$ and $p\ge1+\lambda$ is open' → 'for fixed $\lambda\in(0,1)$ and
$p\ge1+\lambda$ is open' (λ = 0 is not open for balls, §1.2; open problem 5 says λ ∈ (0,1)). `main.tex` md5 `421f239b68ff08be1600b5727804b26c`; `main.pdf` md5 `d4542fce2e09b3e8b628a1c97562e606`, 32 pages; clean build.

## Version 4, revision 1 (coordinator, 2026-12-10 16:20 UTC) (audit 1 PASS; audit 2 FAIL on C1, fixed in revision 2)

Both v4 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v4.md`: R1–R8; audit 2 `AUDIT_paper_2_v4.md`: R1–R14); no mathematical error. Revision 1 = 18 exact
replacements: \auditonly on the ε* bound in Theorem E(b) and Corollary 7.7 and on the class statement (a1 R1–R3) with the credits sentence explaining them (a1 R4);
Proposition 7.10(iii) 'a.e.' (a1 R5 = a2 R7); after Theorem H: 'The proof of Theorem E does not extend to λ < 1 …; whether … is open' (a1 R6; a2 R1 in substance);
4.34 (a1 R8 = a2 R14); Remark 6.8 cites Corollary 7.7 (a2 R2); credits 'follow at once from results it proved …' (a2 R3); n ∈ {1,2,3,5,10,20,40} (a2 R4); the 6·10⁻⁵
agreement only on the adaptive n = 3 grid (a2 R5); quantifier in the proof of Prop. 7.9 (a2 R6); parentheses (a2 R8); [Al18] published with DOI and corrigendum
(a2 R9; a1 R7 in substance); [Bj88] pages and DOI (a2 R10); [DGM18] pages (a2 R11); [SS83] (a2 R12); [Bo86a] title (a2 R13). `main.tex` md5
`64708b39340e64ae2c0a954125f362c0`; `main.pdf` md5 `dbb4bbfd27203ff420d66f277665b438`, 32 pages; four pdflatex passes in `/tmp/uncent_v4_rev1_161910`: 0 errors,
0 warnings, 0 overfull or underfull boxes, no '??'.

# Version 4 (written, not yet audited) — 2026-12-10 15:55 UTC

Status: **VERSION 4: WRITTEN, NOT YET AUDITED.** Version 3 (FINAL, 26 pages) is recorded below, unchanged.

- `main.tex` md5 `0282c9e2fd1a67803bc5fb89f45503fd` (1070 lines; version 3 final: 853); `main.pdf` md5 `ac87ba2f910dd145b1fbc2a43b6c9687`, **32 pages** (version 3: 26), 686616 bytes.
- Title: "Lower bounds for uncentered maximal functions: dimension-free bounds for every $p$ and fractional covers touching the boundary" (pdftitle the same, with "every p"; running head "Uncentered maximal functions: dimension-free lower bounds"). "Every $p$" refers to $\lambda=1$ (the uncentered operator $M_1$); for $\lambda<1$ the abstract, Theorem D(c) and Remark 7.8 say that bounds independent of $n$ are known only for $1<p<1+\lambda$. The title no longer names cubes and balls, since Theorem E holds for every symmetric convex body.
- Build: four passes of `pdflatex -interaction=nonstopmode -halt-on-error` in the fresh directory `/tmp/umd-build-v4b` (final; an earlier draft was built in `/tmp/umd-build-v4`), all exit 0. The log has no errors, no warnings, no undefined references or citations, and no overfull or underfull boxes; the text has no "??". pdfinfo Author is "Curated by Paata Ivanisvili". Only `main.pdf` was copied back.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are unchanged. The acknowledgment sentence appears exactly once in `main.tex` and once in the PDF text. A scan of `main.tex`, the PDF text and the 22 new code files finds no other company, product or AI-tool names, no e-mail addresses and no URLs. The new bibitems contain arXiv numbers and DOIs only.
- No git command was run. Nothing outside `paper/uncentered-maximal-dimension/` was written, except scratch copies in `/tmp`.

## Sources (fourth pass, `targets/uncentered-maximal-dimension/`, read only)

| file | md5 | content |
|---|---|---|
| `constructor_D.md` | `edcef88418de47e9986134fa973f82d8` | fourth write-up: D1–D7, D8 (limits), numerics (`code_D/`) |
| `audit_hostile_D.md` | `dfa0a7519b6a8714ec2cf324c77b3a3a` | all results VALID; required fixes F1, F4, F5; optional F2, F3; Bourgain citation check; novelty scan (`code_hostile_D/`) |
| `blind_statements_D.md` | `0670989678afb56232128be6b8de74b8` | statements given to the blind reconstruction (D1, D4 + D5 for $c_K$, D4(s), D6) |
| `blind_reconstruction_D.md` | `d493e6a8c6c1a2295b5b36756079a8f3` | all four proved, no extra hypothesis; second proof of D4 (Hölder in $t$), factors $16\to1$, $4\to2$; $\rho=0$ a.e. off $U$ (`code_blind_D/`) |
| `AUDIT.md` | `b44358a207d0c33b9a109a832106f8ec` | coordinator's verdict, fourth pass (D4/D5 NEW AS FAR AS WE CAN TELL, Boman credited; still open items) |
| `NOTE.md` | `04acafc36618dbe419220fee0c24402a` | problem note (context only) |

## Numbering map (fourth pass → version 4)

| source | version 4 |
|---|---|
| D1 ($\int\rho^q\le A^q\lvert U\rvert$, tail bound) | Lemma 7.1 (`lem:L2cov`), with the Boman credit (F1) in the paragraph after it |
| Bourgain's theorem (cited) | Theorem 7.2 (`thm:bourgain`), with GL($n$) invariance, [DGM, Thm 5.1] "below 140" (†), $s>3/2$ and balls/cubes results |
| facts (F1), (F3) for every $K$; layer cake | §7.2 preamble and (7.3) (`eq:layer`) |
| D2 (gain at each level) | Proposition 7.4 (`prop:gain`); sentence after it: hypothesis $\lvert\partial U_t\rvert=0$ removable (∗) |
| D3 (levels), Markov proof (F2) | Lemma 7.5 (`lem:levels`, †) |
| D4 and D4(s) | Theorem 7.6 (`thm:everyp`) (a), (b); first proof = write-up (factors 16, 4); second proof = blind reconstruction (factors 1, 2; ∗) |
| D5 and D5(s), F4 | Corollary 7.7 (`cor:everyp`) and the paragraph after it (orders in $p$; cube limit) |
| D8 (limits of the method) | Remark 7.8 (`rem:limits`) |
| D6 (slab) | Proposition 7.9 (`prop:unbounded`), blind reconstruction's proof |
| D7 (two-sided coverage), F5 | Proposition 7.10 (`prop:tsc`, †) and the paragraph after it ((TSC$_\beta$) as the missing lemma) |
| numerics | §7.6 (evidence only) |
| summary of D4, D5 | new Theorem E (`thmAll`) in §1.3, (a)–(c) |
| version 3 Theorems E, F, G | Theorems F, G, H (labels `thmNat`, `thmBall`, `thmLam` unchanged; only the letters changed) |
| version 3 Sections 7–11 | Sections 8–12 (classes 8, balls 9, question (b) 10, open problems 11, computations 12) |

## Hostile fixes (fourth pass)

| fix | where | status |
|---|---|---|
| F1 (credit the Boman covering-lemma mechanism for the duality in D1: Bojarski, LNM 1351 (1988); Aldaz, arXiv:1812.01876) | paragraph after Lemma 7.1; discussion after Theorem E; credits (novelty); bibitems [Bj88], [Al18]; keyword | applied |
| F2 (optional: Markov proof of D3) | proof of Lemma 7.5 | applied |
| F3 (optional: Deleaval–Guédon–Maurey 2018, Theorem 5.1) | after Theorem 7.2; §1.2; bibitem [DGM18] | applied; the constant "below 140" is marked † |
| F4 ($\eps^*_K(n,p,1)\ge1/(66A_0^2p^3)$ for every $p>1$, not only $p\ge2$) | Corollary 7.7 (proof written out); Theorem E(b); abstract; credits | applied |
| F5 (the hypothesis $\lvert\{Mf=t\}\rvert=0$ in D7 is redundant) | Proposition 7.10 states no such hypothesis; the paragraph after it says it is needed only to construct the IJN family | applied |

## Changes from version 3

| place | change |
|---|---|
| title, pdftitle, running head, keywords | new title (above); keywords add "centred maximal function, Boman covering lemma" |
| abstract | rewritten: Theorem E(a) with $\kappa_n$ and $A_K$, Bourgain's theorem, $\eps^*\ge1/(66A_0^2p^3)$ for every $p$, $n$, $K$; the mechanism (touching bodies, $\rho\ge\kappa_n$, duality as in the Boman lemma, unbounded density, levels combined); Theorem D(c) for $1<p<2$ kept as the simpler bound; $\lambda<1$: only $1<p<1+\lambda$, open for $p\ge1+\lambda$; "$\eps^*_\cube$ … has a positive limit"; rest unchanged |
| §1.2 | new sentence on dimension-free upper bounds for centred operators (Stein, Stein–Strömberg, Bourgain 1986 ×2, Carbery, Bourgain 2014, DGM); last sentence now points to Theorem E (every $p$, $\lambda=1$) and Theorem D ($1<p<1+\lambda$) |
| after Theorem A | "it is a constant for every $p$, by Theorem E" |
| paragraph after Theorem D | "answers question (a) for $1<p<2$" and "for $p>2$ the IJN bound is the only one we know" replaced: part (c) is the simple explicit bound for $1<p<2$, trivial for fixed $p>2$ and large $n$, "Theorem E below removes this restriction"; the balls sentence moved after Theorem E |
| §1.3 | new Theorem E (dimension-free bounds for every $p$) with a discussion paragraph (consequences, mechanism, $L^s$ version and orders in $p$, comparison with Theorem D(c) near $p=1$, $\lambda<1$ not covered) |
| after Problem 1.4 | "would extend the range of the simple bound of Theorem D(c)"; "For some natural classes of functions the one-dimensional bound $p/(p-1)$ holds in every dimension" |
| after Theorem H | "Theorem E does not extend to $\lambda<1$" |
| credits | novelty of Theorem E, Boman credit, status of Lemma 7.5, Propositions 7.9, 7.10; fourth-pass searches; "four verification passes"; new paragraph "Fourth pass: results added in version 4" (write-up, hostile audit with the Bourgain check and required fixes, blind reconstruction and its second proof, marking) |
| organization | Section 7 added |
| new Section 7 | Lemma 7.1 – Proposition 7.10, numerics (above) |
| Remark 4.1 (`rem:besicovitch`) | adds: for every $p$, Theorem E(b) gives a constant depending only on $p$ and $A_0$ |
| Remark 6.8 (`rem:compare`) | "there the bound of IJN remains the only one we know" → "there Theorem 7.6 gives a bound independent of $n$" |
| Remark 10.1 (`rem:thresholds`) | new sentence: with Corollary 7.7 the range of Theorem H(a) becomes $\lambda>2(1+x_p)^{-1/(np)}-1$, $x_p=1/(1+64A_0^2(p-1)^2)$ (‡) |
| end of §10 (question (b)) | adds Theorem H(a) with Theorem E for $\lambda$ within $O(1/n)$ of 1, and "Theorem E itself applies only to $\lambda=1$" |
| open problems | item 2 rewritten (question (a) answered; limit for cubes; $c_\cube=p/(p-1)$?; level-set route; order in $p$: $p^{-2}$, $(p-1)^{-1-\delta}$ vs $1/(p-1)$; the gain inequality (M2) and its reduction to a two-sided coverage (TSC$_\beta$) via Proposition 7.10; balls); new item 5 (dimension-free bounds for $\lambda<1$, $p\ge1+\lambda$) |
| §12 computations | renaming note extended; version-4 rerun sentence; three new bullets for the seven fourth-pass scripts |
| bibliography | 9 new entries: [Al18], [Bj88], [Bo86a], [Bo86b], [Bo14], [Ca86], [DGM18], [SS83], [St82] |

## Code (`code/`: 185 files, was 163; largest `cert_cross_L128_g16_h1.txt`, 147737 bytes; all < 1 MB)

Copied byte for byte from the fourth-pass folders (read only), credited in §12:

| file | md5 | origin |
|---|---|---|
| `cube_coverage.py` | `e340706b5e0517dbfb8ee09dafb73b6c` | write-up (`code_D/`) |
| `cube_coverage_out.txt` | `421d247bf6d02d296d24e2dbf1831140` | write-up |
| `check_D2_1d.py` | `bfd8336a35d8af25ba02f7eeb2ea3494` | write-up |
| `check_D2_1d_out.txt` | `ed12a226d12b5269c2d389c013ebe751` | write-up |
| `README_code_D.md` | `182380bae62503173ba7f9ea08271fb4` | write-up, `code_D/README.md` (renamed only) |
| `lemma_D3_markov.py` | `120bb7cd0335e95e679e307ff0abee12` | hostile audit (`code_hostile_D/`) |
| `lemma_D3_markov_out.txt` | `424252c80de485e0e62449a2fddc04ab` | hostile audit |
| `chain_2d.py` | `eca38ab243c43b4b040043d4319f4d98` | hostile audit |
| `chain_2d_out.txt` | `e2d11d6c1a85fedf9ffbdf457711ab24` | hostile audit |
| `check_r4_slab.py` | `56d8c2e69374741b4c868594f06320b0` | blind reconstruction (`code_blind_D/`) |
| `check_r4_slab.txt` | `4b9113e351ac11b899ba3deb998cf031` | blind reconstruction, `check_r4_slab.out` (renamed) |
| `check_scalar_steps.py` | `25ccef3022097864ed174e884557b6fe` | blind reconstruction |
| `check_scalar_steps.txt` | `321705065b3b5e8b97ac8773900b108b` | blind reconstruction, `.out` renamed |
| `check_chain_1d.py` | `662f50098d12d812526d7d9e506da7b4` | blind reconstruction |
| `check_chain_1d.txt` | `6a2f5b33caa66a31eb9adef5eab9abf7` | blind reconstruction, `.out` renamed |

Reruns for version 4: the seven scripts were copied from `code/` to the fresh directory `/tmp/umd-v4-rerun2` and run one after another with `OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`, `nice -n 10`, `timeout 900`. All exit 0 with empty stderr; total about 95 s. (A first identical run in `/tmp/umd-v4-rerun` also exited 0 everywhere but did not record wall times.) Outputs copied to `code/`:

| rerun output | md5 | wall time | agreement with stored output |
|---|---|---|---|
| `v4_rerun_check_scalar_steps.txt` | `321705065b3b5e8b97ac8773900b108b` | 1.6 s | identical |
| `v4_rerun_check_D2_1d.txt` | `ed12a226d12b5269c2d389c013ebe751` | 1.8 s | identical |
| `v4_rerun_check_r4_slab.txt` | `4b9113e351ac11b899ba3deb998cf031` | 13.9 s | identical |
| `v4_rerun_check_chain_1d.txt` | `6a2f5b33caa66a31eb9adef5eab9abf7` | 1.1 s | identical |
| `v4_rerun_lemma_D3_markov.txt` | `d1e1385564c387b33aa59ed43617d99e` | 9.5 s | identical except the shell `time` lines appended to the stored output |
| `v4_rerun_chain_2d.txt` | `479ab56222d525780a2b4bea02842bc8` | 26.7 s | identical except elapsed-seconds stamps (3 lines, ±1 s, and the total) and the appended `time` lines |
| `v4_rerun_cube_coverage.txt` | `421d247bf6d02d296d24e2dbf1831140` | 38.4 s | identical |

No new computations were run.

## Items for the auditors

1. **Marking.** Unmarked: established by both fourth-pass reports (Lemma 7.1, Theorem 7.2 as cited, Proposition 7.4 — both inequalities are steps of the blind reconstruction's proof —, Theorem 7.6 with factors 16 and 4, Corollary 7.7 except the factor-1 bound, Remark 7.8, Proposition 7.9). Corollary 7.7's $\eps^*$ bound and the class statement ($\frac12(8A_s(p-1))^{-s}$) are unmarked: the blind reconstruction proved the $c_K$ bounds and D4(s), and the passage is the elementary algebra written out in the proof; the "for every $p>1$" is F4 from the hostile audit. Please confirm or mark †.
2. **†:** Lemma 7.5 and Proposition 7.10 (not among the blind statements and not used by its proof); [DGM] "below 140"; the open-problem threshold $6.9\cdot10^4$ (unchanged).
3. **∗:** factor 1 in Theorem 7.6(a)/Theorem E(a), factor 2 in 7.6(b), $c_K\ge1+1/(1+4A_0^2(p-1)^2)$, the whole second proof, and "$\rho=0$ a.e. off $U_t$" (so $\lvert\partial U_t\rvert=0$ is removable in Proposition 7.4).
4. **‡ (new in this write-up):** one sentence in Remark `rem:thresholds` (range $\lambda>2(1+x_p)^{-1/(np)}-1$). Its expansion $1-\frac2{np}\log(1+x_p)+O(n^{-2})$ is a one-line Taylor step; please check.
5. **Bourgain's theorem** is stated for every centrally symmetric convex body with $A_K\le A_0$ absolute and no normalisation (GL($n$) invariance written out); both fourth-pass reports checked this against the abstract of the preprint and [DGM, Thm 5.1]. The paper does not quote a numerical value of $A_0$ except DGM's "below 140" (†).
6. **Bibliography not verified online in this session:** [Bj88] (pages omitted), [Al18] (listed as arXiv preprint only), [DGM18] (volume, issue and DOI from the fourth-pass reports; pages omitted), [Bo86b], [Bo14], [Ca86], [St82], [SS83] (volume, issue, pages from the reports and standard records). Please check against the publishers' records.
7. **Renaming:** old Theorems E, F, G are now F, G, H (letters only); old Sections 7–11 are 8–12. The first-pass credits sentence "Theorems A, B and F–H" refers to the same results as before.
8. **chain_2d** shows transport excesses of about $10^{-3}$ (up to 4.07 s.e.) on two small top levels; §7.6 states this and the audit's attribution to the grid model. Smaller top levels were skipped by the script.
9. **Wording to check:** "the first lower bounds for general $f$ that do not decay with $n$" for balls (now attributed to Theorems D(c) and E); "we found no use of a dimension-free bound for a centred maximal operator in a lower bound for an uncentered one" (novelty of Theorem E, per the hostile audit's scan and the coordinator's verdict).

## Version 3: FINAL (2026-12-10 15:13 UTC) — both v3 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v3.md`): PASS — fixes 1, 2, 3, 5, 6 verbatim; 4 and 7 in substance (Proposition 6.9 assumes m ≥ r); §6.6 sentence correct; the
three new references match the publishers' records. Audit 2 confirmation (`AUDIT_paper_2_v3.md`): PASS — R1–R3, R5–R7, R8a–d exact; R4 in substance; the 12
replacements reproduce `main.tex` byte for byte. Final files: `main.tex` md5 `5e61daf2dacc1af292ab447aa34b8d91`, `main.pdf` md5 `8a4b7e91407de63f52fb294a2f2fed89`,
26 pages. Title: 'Lower bounds for uncentered maximal functions over cubes and balls: dimension-free bounds for 1<p<2 and fractional covers touching the boundary'.

## Version 3, revision 1 (coordinator, 2026-12-10 15:10 UTC) (confirmed)

Both v3 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v3.md`: 7 fixes; audit 2 `AUDIT_paper_2_v3.md`: R1–R8, 11 pairs); no mathematical error. Revision 1 =
12 exact replacements: Theorem 6.6 '≤' (a1 #1 = a2 R5); abstract and §1.2 '1 < p < 1 + λ' (a1 #2, #3 = a2 R1, R2); after Theorem G: a2 R3's wording ('explicit bounds
for every λ ∈ (0,1], but only for p < 1/(1 − γ_n(λ)), and bounds independent of n only for p < 1 + λ; both ranges shrink …'; a1 #4 in substance); 'its coverage
exceeds ½ in every dimension' (a1 #5); Remark 6.8: a1 #6's wording (the bound λp/((1+λ)(p−1)) in every dimension exceeds 1 only for p < 1 + λ; γ_n(λ)p/(p−1)
exceeds 1 only for p < 1/(1 − γ_n(λ)); a2 R4 in substance); Trotter remark: a2 R6's wording (annulus if m > r, disc if m = r; Theorem 2, or Theorem 1 if m = r;
a1 #7 in substance); §6.6 which script checked what (a2 R7); Melas, Aldaz, Grafakos–Kinnunen cited with three bibitems (a2 R8a–d). `main.tex` md5
`5e61daf2dacc1af292ab447aa34b8d91`; `main.pdf` md5 `8a4b7e91407de63f52fb294a2f2fed89`, 26 pages; four pdflatex passes in `/tmp/uncent_v3_rev1_150909`: 0 errors,
0 warnings, 0 overfull or underfull boxes, no '??'.

# STATUS — paper/uncentered-maximal-dimension

Status: **VERSION 3: WRITTEN, NOT YET AUDITED (2026-12-10).** Version 2 (FINAL, 20 pages) is recorded below, unchanged.

# Version 3 (written, not yet audited)

- `main.tex` md5 `80966d435276be390624359e7b24b48b` (847 lines); `main.pdf` md5 `26c995c263f7e15592ac9642d08de468`, **25 pages** (version 2: 20).
- Title: "Lower bounds for uncentered maximal functions over cubes and balls: dimension-free bounds for $1<p<2$ and fractional covers touching the boundary" (pdftitle the same, with "1<p<2"). The title claims dimension-free bounds only for $1<p<2$, the range where they are proved for general $f$.
- Build: four passes of `pdflatex -interaction=nonstopmode -halt-on-error` in the fresh directory `/tmp/umd-build-v3`, all exit 0. The log has no errors, no warnings, no undefined references, and no overfull or underfull boxes; the text has no "??". pdfinfo Author is "Curated by Paata Ivanisvili". Only `main.pdf` was copied back.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are unchanged. The acknowledgment sentence appears exactly once in `main.tex` and once in the PDF text. A scan of `main.tex`, the PDF text and the 19 new code files finds no other company, product or AI-tool names, no e-mail addresses and no URLs.
- No git command was run.

## Sources (third pass, `targets/uncentered-maximal-dimension/`, read only)

| file | md5 | content |
|---|---|---|
| `constructor_C.md` | `0d5a9221ccb4bf96434c02b44c407f9e` | third write-up: C0–C5, the lattice route, numerics, open items M1, M2 |
| `audit_hostile_C.md` | `83e991638c5474126c16189b8c14aba1` | C0–C3 VALID; C4, C5 VALID WITH FIXES (F1a, F1b, F2); novelty scan; W1 optional |
| `blind_statements_C.md` | `25df07dc95b44ad20a3478295a2ca926` | statements R1–R5 given to the blind reconstruction |
| `blind_reconstruction_C.md` | `4538f37023ae27f2ab48510f7815a1ca` | level 1: R1–R5 proved, no extra hypothesis; R2 for every open set of finite measure; $\kappa_n\le\frac12+\frac1{2(n+1)}$ |
| `AUDIT.md` | `b1fecedb589cf8d67f7d1355d96797bd` | coordinator's verdict, third pass |
| `NOTE.md` | `1fb87497bbac0d0763c4238e66fb7dbc` | problem note (context only) |

## Numbering map (third pass → version 3)

| source | version 3 |
|---|---|
| C0 (transport bookkeeping) | Lemma 6.1 (`lem:transport`) |
| polar coordinates | (6.2) (`eq:polar`) |
| ray lemma (blind T2) | Lemma 6.3 (`lem:ray`); proof of the bounds (1.3) (`eq:kappa`) follows it |
| C1 (coverage $\rho\ge\gamma_n(\lambda)$, $\rho_U\ge\kappa_n$) | Theorem 6.4 (`thm:coverage`), stated for every symmetric $K$ and $\lambda\in(0,1]$ |
| C2 ($C^{\mathrm{cov}}_n\le1/\kappa_n<2$) | Corollary 6.5 (`cor:cover`) |
| C3 (level sets, constant $1/\gamma_n(\lambda)$) | Theorem 6.6 (`thm:lsK`) |
| C4 ($L^p$ and indicator bounds) | Corollary 6.7 (`cor:Lp`) and Remark 6.8 (`rem:compare`, F2) |
| C5 (sharpness of $\kappa_n$ for this kernel) | Proposition 6.9 (`prop:sharp`, with F1a, F1b) |
| summary of C2–C4 | new Theorem D (`thmDF`) in §1.3, with (1.3) |
| version 2 Theorem D (`thmCov`, constant $2^{n/2}$) | Proposition 6.10 (`prop:half`): (a) = old first statement and (a); (b) = old (d) (†). Old (b), (c) dropped as superseded |
| constructor §7.3 (local problem) | Remark 6.12 (`rem:local`, †) |

## Hostile fixes

| fix | where | status |
|---|---|---|
| F1a (on every ray the admissible centres stop exactly at $d/2$) | proof of Proposition 6.9, case $s>d/2$ | applied |
| F1b ($V$ a union of closed cells; $\interior V=(0,L)^n\setminus\bigcup H_{i,\pm}$) | statement and proof of Proposition 6.9 | applied |
| F2 (the remark "trivial for $p\ge2$ and large $n$" is wrong at $p=2$) | Remark 6.8, Corollary 6.7(a), Theorem D(c), paragraph after Theorem D, credits | applied with the replacement text (thresholds 2.08 at $n=3$, 2.10 at $n=10$) |
| W1 (wording, optional) | | not applied |

## Changes from version 2

| place | change |
|---|---|
| title, pdftitle, keywords | new title (above); keywords add "dimension-free constants, covering constants, Whitney decomposition" |
| abstract | rewritten: the answer for $1<p<2$ (all $K$), $p=2$ bound, level-set inequality with $\gamma_n(\lambda)$, the averaging method, covers of mass $(\kappa_n^{-1}+\eta)\lvert U\rvert$; the $2^{n/2}$ sentence removed; rest condensed |
| §1.2, after Theorem A | pointers to Theorem D (for $1<p<2$ the order for cubes is a constant) |
| §1.3 | old Theorem D and its paragraph replaced by the definitions of $\kappa_n,\gamma_n(\lambda)$, (1.3), new Theorem D (a)–(d), two paragraphs of discussion (Question (a) for $1<p<2$; $p=2$; $p>2$ open; comparison with IJN; $2^{n/2}$ improved; Lerner's local constant); Problem 1.4 now asks whether $\sup_nC^{\mathrm{cov}}_n<2$ |
| after Theorem G | Theorem D(c) for small $\lambda$, only for $p<1/(1-\gamma_n(\lambda))$ |
| credits | novelty of Theorem D (new as far as we can tell; dimension-dependent constants everywhere else; elementary, might be folklore); extended searches; "three verification passes"; new paragraph "Third pass: results added in version 3" (write-up, hostile audit, blind reconstruction, required changes); credits paragraph split into three paragraphs |
| organization | §6 description |
| Remark 2.3 (indicators) | dimension-free $C=1/\gamma_n(\lambda)$, $R_p(\one_E)\ge1+\kappa_n^p/(p-1)$ |
| Remark 4.1 | comparisons rewritten (Proposition 6.10, Theorem D(a), (c); IJN comparison moved to Remark 6.8); "The whole question is the constant." removed |
| §6 | new section "Dimension-free covering and level-set constants" (6.1–6.9, 6.12, numerics subsection); the $2^{n/2}$ material is the subsection "Unit weights and the local constant" (Proposition 6.10, Lemma 6.11 unchanged, proof of 6.10, `check_prop_b12` paragraph with a pointer to $1/\kappa_2$) |
| Remark 9.1 | the ‡ sentence on the $2^{n/2}$ thresholds replaced by Theorem D(c) |
| end of §9 | small-$\lambda$ status; consistency of Theorem D(c) with Theorem G(b) (∗) |
| open problems 1–4 | 1: answered, now $\sup_n C^{\mathrm{cov}}_n<2$ (M1), $\eta=0$; 2: $p\ge2$ open, $p=2$ range, level-set route limit (†), missing gain inequality (M2), balls; 3: Theorem D(d), local constant; 4: range of Theorem D(c) |
| §11 | version-3 reruns; two new bullets for the third-pass code |
| notation | Theorem G's $\kappa_n(\lambda)$ renamed $\vartheta_n(\lambda)$ (and bare $\kappa_n$ there); $\gamma=10^{-6}$ in the proof of Theorem C(e) renamed $\zeta$; $\kappa(V)$ renamed $\Theta(V)$; so $\kappa_n$, $\gamma_n(\lambda)$ are now the constants of Theorem D |
| preamble | `\raggedbottom` added (removes an underfull page in the credits) |

## Code (`code/`, 163 files; 19 new, all < 1 MB, copied byte for byte, no `__pycache__`)

| file | md5 | origin |
|---|---|---|
| `constants_and_ray_lemma.py` | `5b14e057c6dc93f1d062dc715b0a33e1` | `code_blind_C` (third blind reconstruction) |
| `constants_and_ray_lemma.txt` | `b1ff8436c1f04bac82357a8865e62c39` | `code_blind_C` |
| `rho_rays.py` | `129a00b807b08cdba9fa83ef457bbe44` | `code_blind_C` |
| `rho_rays.txt` | `99f3d0456a1ced5156f42e08479616e0` | `code_blind_C` |
| `cover_2d.py` | `be2c997c13af43697af1e428c107974a` | `code_blind_C` |
| `cover_2d.txt` | `ae7dfa029df4e8482468b9da7a7b6ffc` | `code_blind_C` |
| `consistency.py` | `c04645cbafdd9f07fc9fc20bb0c1758d` | `code_hostile_C` (third hostile audit) |
| `consistency.txt` | `b7ce2f6bf085384d9d69332b2f843c78` | `code_hostile_C` |
| `rho_indep.py` | `53f4ca449c926b83a9c948253a18d7e8` | `code_hostile_C` (module used by `run_rho.py`) |
| `run_rho.py` | `b1e1a5f077fa72c5faffd0a1dbd4383b` | `code_hostile_C` |
| `run_rho.txt` | `d6de2c3a97248eec7703b52057182149` | `code_hostile_C` |
| `whitney_check.py` | `553f8db9492d7581ce101b5654ee0551` | `code_hostile_C` |
| `whitney_check.txt` | `6831bddd89f5008f74e76ac548058078` | `code_hostile_C` |
| `v3_rerun_constants_and_ray_lemma.txt` | `b1ff8436c1f04bac82357a8865e62c39` | rerun (this version) |
| `v3_rerun_rho_rays.txt` | `99f3d0456a1ced5156f42e08479616e0` | rerun |
| `v3_rerun_cover_2d.txt` | `ae7dfa029df4e8482468b9da7a7b6ffc` | rerun |
| `v3_rerun_consistency.txt` | `b7ce2f6bf085384d9d69332b2f843c78` | rerun |
| `v3_rerun_whitney_check.txt` | `6831bddd89f5008f74e76ac548058078` | rerun |
| `v3_rerun_run_rho.txt` | `4007c749cf5112f1e3bad4ca733766e4` | rerun |

Reruns: from a fresh copy in `/tmp/umd-v3-rerun`, one thread (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`), `nice -n 10`, `timeout 900` each, no bytecode files; all exit 0 with empty stderr. Wall times: `constants_and_ray_lemma` 2.0 s, `rho_rays` 51.7 s, `cover_2d` 30.0 s, `consistency` 3.5 s, `whitney_check` 25.7 s, `run_rho` 284.8 s (about 398 s in total). Five outputs are byte-identical to the stored ones (the md5s above coincide); `v3_rerun_run_rho.txt` differs from `run_rho.txt` only in the printed timings (`"sec"` fields and the total), identical after removing them.

Not copied (not cited in the paper): `code_C/` (the constructor's `centered_transport.py`, `explore_rho.py`, `mc_rho.py`, `run_mc.py`, `mc_results.txt`, `README.md`; the Monte Carlo of `run_mc.py` takes more than 15 minutes) and `code_hostile_C/ratio2d.py`, `ratio2d.txt`.

## Items for the auditors

1. Theorem D restructure: the version 2 Theorem D (`thmCov`) is now Proposition 6.10; its parts (b) (level set with $2^{n/2}$) and (c) ($c_\cube\ge p/((p-1)2^{n/2})$) were dropped as superseded by Theorem D(b), (c) for $n\ge2$. The label `thmCov` no longer exists. Check every place that cited it (credits, Remark 4.1, proof of Theorem C(e), Remark 9.1, open problems 2 and 3).
2. Corollary 6.5 uses the blind reconstruction's discretisation (maximal good dyadic cubes, $Q_P$ enlarged by $h_P$, factor $(1+\frac32\eps)^n$), which also gives unbounded $U$ (marked ∗), not the constructor's. Theorem 6.4 is stated for every symmetric $K$ and $\lambda\in(0,1]$ (the constructor's C1 is for cubes; the general ray bound is inside C3/R3).
3. Marks: ∗ for unbounded $U$ in Corollary 6.5 and Theorem D(a), the upper bound of $\kappa_n$ in (1.3), the half-space remark, upper semicontinuity, the measure-valued cover and the consistency with Theorem G(b); † for the lower bound of $\kappa_n$ in (1.3), $\eps^*_K(n,2,1)\ge\frac1{5(n+1)}$, Remark 6.8, the equality case $y+r\interior K$ for general $\lambda$ (Theorem 6.4, Lemma 6.3), Trotter's $|V|+3$, Remark 6.12, the bound $6.9\cdot10^4$, Proposition 6.10(b). No new ‡ items in version 3 (the old ‡ sentence of Remark 9.1 was replaced). Please check that no unmarked statement is one-pass only.
4. Novelty: "new as far as we can tell … elementary, might be folklore". Melas, Aldaz, and Grafakos–Kinnunen are named in the credits without bibliography entries; the hostile's other scanned works are not listed.
5. Not used: the hostile's optional observations O2 (Stein- and Herz-type consequences) and W1 (wording); the constructor's Monte Carlo numbers (`run_mc.py`, `mc_results.txt`) and lattice-sum evidence (`explore_rho.py`) are not cited; the lattice $(2/3)^n$ observation appears only in the credits.
6. Symbols: $\rho$ is also used locally for $\rho(g)$ (Theorem E(c)) and as dummy variables in §§3, 5, 7; $\delta$ is both the voxel spacing (Definition 1.2 text) and the distance function of §6.
7. Layout: `\raggedbottom` added; the page count rose from 20 to 25.

# Version 2 record

Status: **VERSION 2: FINAL (2026-12-09 19:16 PT). Both version-2 paper audits passed with fixes; revision 1 applied all their required fixes; in the confirmation round each auditor failed revision 1 on one clause of line 418 only; revision 2 (four changes on two lines) was confirmed by both with PASS (sections "Confirmation round (version 2, revision 2)" of `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`).** Paper 93, version 2.
`main.tex` md5 `512dbe8c52cf0969084da84646d5708d`, `main.pdf` md5 `c9ec21589c64c185f46244be63cfee68`, **20 pages**. History: both paper audits of version 2 were PASS WITH FIXES;
revision 1 (below) applied all their required fixes; in the confirmation round each auditor returned FAIL on one clause of line 418 only (sections
"Confirmation round (version 2, revision 1)" of `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`). Version 1 (Paper 93, 12 pp.) is FINAL; its record
follows the Version 2 sections.

# Revision 2 of version 2 (2026-12-09 19:12 PT, coordinator)

Made in place from revision 1 (`main.tex` md5 `e354fdc7669151708dfc4f93cdf39143`, commit `aee23b5f`). Exactly four changes, on two lines (418 and 425):

| source | place | change |
|---|---|---|
| audit 2, confirmation R1 (required) | line 418 | marker of "…approached by squares that shrink to a point of $\partial V_*$" changed from `\newinpaper` (‡) to `\blindonly` (∗): the blind reconstruction of the second pass states and checks it |
| audit 1, confirmation R1 (required) | line 418 | "(hostile audit, and the blind reconstruction for inside squares)" → "(hostile audit and blind reconstruction)": the blind reconstruction's random rational-corner test ran in both modes |
| audit 2, confirmation O1 (optional) | line 425 | "Let $C<1+1.454\cdot10^{-5}$" → "Let $1\le C<1+1.454\cdot10^{-5}$" |
| audit 1, confirmation O1 (optional) | line 425 | "Apply Lemma~\ref{lem:lsa}(b) to $w=f$, respectively $w=F$, … the function $g=w*\varphi_\eps$ …" → "… with $f$, respectively $F$, in place of $w$, … the function $g=f*\varphi_\eps$, respectively $g=F*\varphi_\eps$ …" |

Build: four passes of `pdflatex -interaction=nonstopmode -halt-on-error` in `/tmp/umd-v2r2`, all exit 0; 20 pages; no warnings, undefined references,
overfull or underfull boxes, no "??"; pdfinfo Author "Curated by Paata Ivanisvili". Only `main.pdf` was copied back. `code/` unchanged.

# Revision 1 of version 2 (2026-12-10)

Revision 1 was made in place from version 2 (`main.tex` md5 `d14b82cdc8ad0a9afdf3181d1fb3ec11`). Inputs:

- `AUDIT_paper_1_v2.md` (md5 `bbb02d6545595e6bcc770d5437d75a00`): PASS WITH FIXES, required fixes F1–F8, suggestions S1–S9.
- `AUDIT_paper_2_v2.md` (md5 `783d200a17031f6d14a99704dccd950a`): PASS WITH FIXES, required fixes F1–F8, suggestions S1–S11.
- The coordinator's rulings:
  - Line 150: weaken the claim, and do not add audit 2's limit argument (S1).
  - Line 202: label the finite reduction "new in this form; routine methods".
  - Software names in §5.5 and §11 are kept (audit 2's S11 is not applied).

No theorem statement, proof step or numerical result changes. The only new statement is the sentence on the supremum of Φ (marked ‡ in revision 1, ∗ since revision 2) in
§5.5, which both audits asked for.

Results:

- `main.tex` md5 `e354fdc7669151708dfc4f93cdf39143` (686 lines, 104461 bytes).
- `main.pdf` md5 `967bce901bc7c595017bb08ac63d57a9` (20 pages, 566650 bytes).
- No other file changed except this `STATUS.md`. No script was added, and no `__pycache__` was created.

## Build (revision 1 of version 2)

- pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian). Four passes of `pdflatex -interaction=nonstopmode -halt-on-error`
  in the fresh scratch directory `/tmp/umd-build-v2r1`, all with exit code 0. Only `main.pdf` was copied back.
- Final pass:
  - no LaTeX warnings, no undefined references or citations, and no multiply defined labels;
  - no "??" in the PDF text;
  - no overfull and no underfull boxes. The underfull \vbox on page 5 of version 2 is gone.
- 20 pages, unchanged. PDF metadata: Title unchanged, Author "Curated by Paata Ivanisvili" (`pdfinfo`).

## Formalities (revision 1 of version 2)

- The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and pdfauthor "Curated by Paata Ivanisvili" are
  unchanged.
- The acknowledgment is exactly the prescribed acknowledgment sentence. It occurs once in `main.tex` and once in
  the PDF text.
- There are no other company or product names, e-mails or affiliations. A grep of the PDF text and `main.tex` matches only the
  acknowledgment; the only "@" in `main.tex` is in a table column specification.
- Per the ruling, the names of the programming language, numerical libraries and solver in §5.5 and §11 are unchanged.
- No git writes. Not modified: `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`, the audit code folders, anything under
  `targets/`, `AUDIT_paper_1.md` and `AUDIT_paper_2.md`.

## Required fixes (all 16 applied; overlapping fixes merged into one edit)

Lines are those of version 2. "A1" is `AUDIT_paper_1_v2.md` and "A2" is `AUDIT_paper_2_v2.md`.

| Fix | Place | What was changed |
|---|---|---|
| A1-F7 | Abstract, l. 53 | "The conjectured sharp value is not refuted, but …" became "Whether the one-dimensional value is sharp for n ≥ 2 remains open, but this route to it is closed." |
| A1-F1 = A2-F4 | After Theorem D, l. 150 | Weakened, per the ruling, using A2's text. By Theorem C(c),(d), the best constants in (a) and in the first inequality of (b) are at least 1 + 1.454·10⁻⁵. By the proof of Theorem C(e), the best constant in the second (indicator) inequality of (b) is at least 1/(1 − 9·10⁻⁶). A2-S1 is not added. |
| A1-F6 = A2-F5 | Novelty labels, l. 202 | Both audits give the same text, which matches the ruling. The finite reduction (Lemma 5.6) moves from "known in substance" to "use routine methods and are new in this form", together with the slicing (Lemma 5.4). Only Lemmas 5.2 and 5.3 stay "known in substance". |
| A1-F2 | Remark 5.5, l. 381 | "only if" became "if and only if", and "this means L > …" became "this sufficient condition reads L > …". Merged with A2-S2 ("For an integer L > 2D, …"). |
| A1-F8 + A2-F1 | Lemma 5.6(b), l. 394; its proof, l. 399 | The statement now lists the closed cells met by Q_θ (the (m+2)² cells with indices −1..m for 0 ≤ θ < 1, and −1..m+1 for θ = 1) and the open cells met (indices 0..m−1 for θ = 0, and 0..m for 0 < θ ≤ 1). Membership is constant on (0,1); for 𝒜 = 𝒬(V) only the closed cells matter, and membership is constant on [0,1). A1's "(m+2)²" and A2's 𝒬(V) clause are both kept. The proof now reads: "The closed and the open cells met by Q_θ are those listed." |
| A1-F3 + A2-F2 | §5.5 items (2), (3), ll. 415–416 | The inside counts use A1-F3's text: families "visited"; 65528 admissible for θ ∈ (0,1) and 130012 at θ = 1 (the 32503 squares of integer side, once for each vertex); the 64484 families with m ≥ 1 among the former are also tested at θ = 0, and every other admissible Q_0 is the square Q_1 of the family m − 1. Every stated maximum of Φ (both maxima of (2) and the category maxima of (3)) now says "over the squares of side at least 1". The supremum statement is the next row. Editorial addition: the crossing triple is labelled (17941848 admissible for θ ∈ (0,1), 18006332 at θ = 1, 17938732 at θ = 0 with m ≥ 1), with the meanings stated in A1 (lines 256–257). A2 reproduces the same counts. |
| (A1-F3 + A2-F2, continued) and A2-F3 | §5.5, after item (3), l. 418 | New sentence (‡ in revision 1; ∗ since revision 2): over all admissible squares the supremum of Φ is 0, approached by squares that shrink to a point of ∂V_*. "The cells with a vertex on ∂V_* have w ≤ 1 − 2⁻²⁰" became "both certificates are at most 1 − 2⁻²⁰ on the cells with a vertex on ∂V_*" (∗ kept). Both audits verified this on the 524 such cells, and it was rechecked here for both certificate files. The rest of the paragraph is A2-F3's text verbatim. It now names the programs: unit tests of the hostile checker; mutation tests of that checker and of the construction's verifier; and random squares in floating point (construction, hostile audit) and in exact arithmetic (hostile audit, blind reconstruction for inside squares). Each mutation adds a multiple of 2⁻²⁰ to one cell, and 1.3·10⁻⁷ is the size of the resulting violation. The "one rounding unit" remark now refers to the maxima over sides ≥ 1, with 2⁻²⁰ ≈ 9.54·10⁻⁷. |
| A2-F7 | Proof of Theorem C(c), l. 423 | "For n = 2 the first statement of (c) is (b). For n ≥ 3, k = n − 2 and an integer L > 256, take …" |
| A2-F8 | §5.8, l. 493 | "by Theorem C(d),(e)" became "by Theorem C(e)". |
| A1-F4 | Open problem 2, l. 621 | Uses A1's text. As far as we know there is no lower bound independent of n. The gain in [IJN] is at most 1/((p−1)2ⁿ) (Remark 4.1), and [PD] also goes through the Besicovitch constant. Theorem D(c) is non-trivial only for p < 2^{n/2}/(2^{n/2} − 1); it becomes trivial rather than decaying. The centered inequality is known only for n ≤ 2 [Zb] and for p close to 1 [IZ, §1]. |
| A1-F5 + A2-F6 | Open problem 3, l. 622 | The range is now t ∈ (2¹⁹/698525, 1), followed by "For t ≤ 2¹⁹/698525 = 0.75056… it fails, by the proof of Theorem C(e)". This is A2's form, with A1's value. C_n(λ) "is at least max{1/(2^{n/2}λ), 1 + (1−λ)/(B_nλ)} (Theorem D(d) and [Le26]) and at most (1 − 9·10⁻⁶)/λ for λ ≤ 3/4" (A1's text, with the two sources named). |

## Optional suggestions

Applied (each improves accuracy or clarity and adds no mathematical claim):

- **A1-S1 + A2-S4** (l. 410): the old "about 0.99 next to the holes" now reads "between 0.985 and 0.995 on the cells that share an edge
  with a hole, and between 0.93 and 0.96 on the cells that share only a vertex with a hole". The exact ranges are 0.9855–0.9940
  and 0.932–0.953.
- **A1-S2 + A2-S8** (l. 412): the mirror symmetry is quantified. Mirror cells differ on average by 2.4·10⁻³ (w) and 1.2·10⁻³ (f),
  with medians below 5·10⁻⁴, and by at most 0.24 and 0.071. The exact maximum for w is 0.2341, hence "0.24".
- **A1-S3** (l. 441): "1/W = 0.75056" became "0.75056…". Theorem C(e) is still stated for t ≤ 3/4, which A1 says is fine. The
  range up to 2¹⁹/698525 is now in open problem 3.
- **A1-S4** (l. 404): added "squares that miss int V_* have Φ = −s²".
- **A1-S5 + A2-S3** (notation clashes):
  - The constant κ = 10⁻⁶ in the proof of Theorem C(e) is now γ (all 11 occurrences, ll. 427–439). κ now means only κ(V) and
    κ_n(λ).
  - The mollified function of Lemma 5.3(b) is now g, in the statement and the proof.
  - The proof of Theorem C(d) now reads: "Apply Lemma 5.3(b) to w = f, respectively w = F, …; the function g = w∗φ_ε has the
    required property."
- **A1-S6** (Remark 4.2, l. 305): "and if C = 1 it violates the level-set inequality (i)" became "and it violates the level-set
  inequality (i) with constant C". This is what Lemma 5.3(a) gives.
- **A1-S7** (l. 204): added that the parts of Theorems C and D marked † or ‡ were not among the blind reconstruction's statements.
- **A1-S8** (Table 2, l. 480): "56–80" became "56, 64, 72, 80".
- **A2-S2** (Remark 5.5, l. 381): L is now an integer. Merged with A1-F2.
- **A2-S6** (l. 204): "Numerical statements are evidence only, except the exact integer checks of the two certificates
  (Section 5.5), on which the proof of Theorem C rests."
- **A2-S9** (l. 452): "this was a matter of scale" became "Theorem C and Table 2 show that some larger sets behave differently". "Some"
  was added because Table 2 also has larger sets with excess about 0.
- **A2-S10** (Table 2 caption, l. 489): added "the entries 0 are below 4·10⁻⁵".

Skipped:

- **A1-S9** (underfull \vbox on page 5): nothing to do, since the new build has no underfull box.
- **A2-S1** (limit argument to keep the stronger claim on line 150): the coordinator's ruling is to weaken, with no new
  mathematics.
- **A2-S5** (an optional citation on boundary-touching tilings of polyominoes): it is a new literature claim that no statement
  needs, and its source was not checked in this revision.
- **A2-S7** (the count 64484): superseded by the required fix A1-F3, which explains the same count more fully.
- **A2-S11** (replace the software names): the coordinator's ruling is to keep them.

## For the confirmation round

- **§5.5, l. 418.** The new sentence (‡ in revision 1; ∗ since revision 2): the supremum of Φ over all admissible squares is 0, approached by squares shrinking to a
  point of ∂V_*. Also the change from "w" to "both certificates are at most 1 − 2⁻²⁰ on the cells with a vertex on ∂V_*",
  still marked ∗.
- **Lemma 5.6(b).** The merged text combines A1-F8 and A2-F1.
- **§5.5(2).** The editorial labels of the crossing triple are not in either audit's replacement text.
- **Renames.** κ → γ in the proof of Theorem C(e), and f → g in Lemma 5.3(b), including the added sentence in the proof of
  Theorem C(d).
- **Remark 4.2.** It now claims a violation of the level-set inequality with constant C for every C, via Lemma 5.3(a).
- **Open problems 2 and 3.** Open problem 3 now has 2¹⁹/698525 and Lerner's bound, and open problem 2 is A1-F4's text.
- **Line 150.** The claim is weakened, per the ruling.

# Version 2 (2026-12-10)

Version 2 was written in place from version 1, revision 1 (`main.tex` md5 `37e0613f4a3393bed4ad152c3c01a2e1`), using the verified
second pass. The main change is to the paper's central open statement: the fractional tiling statement (FPL_{n,1}) is now
known to be false for every n ≥ 2.

- Title: *Lower bounds for uncentered maximal functions over cubes and balls: dimension dependence and fractional covers
  touching the boundary*. Version 1 ended "… and a fractional tiling problem".
- Outcome stated in the paper: still PARTIAL, but stronger.
  - Cubes: ε*_cube(n,p,1) is non-increasing in n and at most (p/(p−1))^{1/p} − 1 (Theorem A, unchanged).
  - Theorem B, the conditional route, is unchanged. With C = 1, for every n ≥ 2 (Theorem C):
    - its hypothesis (FPL_{n,1}) is false;
    - its conclusion (i), the level-set inequality LSA_1, is false;
    - its conclusion (iii), the restricted inequality |{M1_E > t}| ≥ |E|/t, is false for t ≤ 3/4.
  - Positive result: a covering constant 2^{n/2}, with its consequences for p-norms and for Lerner's C_n(λ) (Theorem D).
  - The conjectured sharp value is not refuted.
  - Version 1's results on natural classes, balls and small λ are unchanged; they are now Theorems E, F and G.
- Formalities:
  - The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and pdfauthor "Curated by Paata Ivanisvili" are
    unchanged (checked with `pdfinfo`).
  - The acknowledgment is exactly the prescribed acknowledgment sentence
  - There are no other company or product names, e-mails or affiliations. A grep of the PDF text, `main.tex` and `code/`
    matches only the acknowledgment.
- No git writes. `AUDIT_paper_1.md`, `AUDIT_paper_2.md` and `targets/uncentered-maximal-dimension/` were not modified.

## Build (version 2)

- pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian). Four passes of `pdflatex -interaction=nonstopmode -halt-on-error`
  in the fresh scratch directory `/tmp/umd-build-v2`; only `main.pdf` was copied back.
- No undefined references or citations, no multiply defined labels, no "??" in the PDF text, no LaTeX warnings, and no
  overfull boxes.
- There is one underfull \vbox (badness 10000) on page 5. It is stretched glue on a full text page, with no visible defect.
- PDF metadata: Title as above, Author "Curated by Paata Ivanisvili". The PDF md5 changes with every build (creation date);
  the value above is that of the copied file.

## Sources read (version 2)

| file (in `targets/uncentered-maximal-dimension/`) | md5 | used for |
|---|---|---|
| `AUDIT.md`, sections "Second pass" and "Coordinator's verdict, second pass" | `a44a66f5230ee9890354832e6e027bad` | the verified results and their labels |
| `constructor_B.md` | `06e3d2b32e4b7b6712550c55e944115d` | Lemmas B1–B9, Theorem B5, Corollaries B10–B11, Proposition B12, numerics |
| `audit_hostile_B.md` | `4fa28fa866b43dd6fd2fdc9d89f4e1c1` | fixes m1–m10, comparisons, novelty, independent checker |
| `blind_reconstruction_B.md` | `3513481344b39f961e24be8537999321` | the arguments for R1–R6 and the checker statistics |
| `blind_statements_B.md` | `4794dcd242ebba5ba30969c3dd2702c1` | the statements R1–R6 |
| `NOTE.md` | `265c31fec6cf0ecc50eed5f80191d703` | context |
| `code_B/` (33 files), `code_hostile_B/` (16), `code_blind_B/` (15) | per file in the code table below | certificates, checkers, outputs |

The version 1 sources are listed in the version 1 record below.

## Changes from version 1, revision 1

| place | change |
|---|---|
| title | retitled (above) |
| abstract | Rewritten. The fractional version is false: an exact certificate checked by three programs, extending to every n ≥ 2 and to a polycube ball. LSA_1 and the restricted inequality (t ≤ 3/4) fail. Adds the 2^{n/2} cover and the explicit p-bound. The sharp value is not refuted. |
| §1.3 | Theorem C(a)–(e), followed by its relation to Trotter and Bennett–Sharpley: part (a) is the fractional analogue of Trotter's Theorem 3. New display (1.2), Lerner's local constant. Theorem D(a)–(d) with the comparison to [IJN17]. Problem 1.3 is now the dimension-free covering constant C^cov_n. Version 1's Theorems C–E are now E–G. |
| §1.4 | Credits for Theorems C and D and for Lemmas 5.2–5.6. The verification paragraph now describes two passes, each with a hostile audit and a blind reconstruction, plus three independent exact checkers. |
| §1.5 | organization updated |
| Remarks 4.1, 4.2 | Besicovitch: adds B(n) ≥ 2^n and the comparison with Theorem D (m9). Duality: now refers to Lemma 5.2. |
| §5 | Rewritten: 5.1 Trotter, ending "Theorem C(a) is their fractional analogue"; 5.2 upper bounds, giving 1 + 1.454·10⁻⁵ ≤ κ(V_*)/\|V_*\| ≤ 1 + 1/16382; 5.3 certificates (Definition 5.1, Lemmas 5.2–5.4, Remark 5.5); 5.4 the finite check (Lemma 5.6); 5.5 the certificates and the three checkers; 5.6 proof of Theorem C; 5.7 numerics (Table 1 and the new Table 2); 5.8 local versus global |
| §6 | new: Lemma 6.1 (covering, global and local) and the proof of Theorem D |
| §7–§9 | Theorems renumbered. Remark 9.1 gains the threshold from Theorem D. |
| §10 | Open problems: (1) a dimension-free covering constant; (2) the true order of ε* for cubes and balls; (3) restricted inequalities for t ∈ (0.7506, 1); (4) question (b) below the fixed-point range. Problem 10.1 (Trotter's set) is kept. |
| §11 | computations: second-pass files, the three exact checkers and the reruns |

## Numbering map (version 2 ↔ second pass ↔ version 1)

Constructor = `constructor_B.md`; blind = `blind_reconstruction_B.md` (R1–R6 of `blind_statements_B.md`); hostile =
`audit_hostile_B.md`.

| version 2 | content | constructor | blind | hostile | version 1 |
|---|---|---|---|---|---|
| Theorem A, Definition 1.1, Theorem B | unchanged | — | — | — | same |
| (1.2) | Lerner's local constant C_n(λ) | Cor. B11 | R5 | §5, m9 | — |
| Theorem C(a) | inside certificate; excess 1509153/2^19 = 2.8785 | Thm B5 | R2 (own checker) | VALID | — |
| Theorem C(b) | crossing certificate, excess 249785/2^20 = 0.2382; (FPL_C) fails for C < 1 + 1.454·10⁻⁵ | §3.5, B2 | R4 (own checker) | VALID | — |
| Theorem C(c) | every n ≥ 2; polycube ball S_* with C < 1 + 4.85·10⁻⁶ | B6, B7, Cor. B10 | R3 | m1, m6 | — |
| Theorem C(d) | LSA_C fails for C < 1 + 1.454·10⁻⁵, with f ∈ C_c^+ | B8, Cor. B10 | R4 | m8 | — |
| Theorem C(e) | restricted inequality fails for t ≤ 3/4; C_n(λ) ≤ (1 − 9·10⁻⁶)/λ | Cor. B11 | R5 (construction followed) | VALID | — |
| Theorem D(a)–(d) | covering constant 2^{n/2}; (FPL_{n,2^{n/2}}); LSA_{2^{n/2}} and the p-bound; C_n(λ) ≥ 1/(2^{n/2}λ) | Prop. B12 | R6 (stopping time followed) | VALID; m9, m10 | — |
| Problem 1.3 | dimension-free covering constant | "Missing" (AUDIT.md) | — | — | Problem 1.2 (the FPL problem, now answered) |
| Conjecture 1.4 | c_ball → ∞ | — | — | — | Conjecture 1.3 |
| Theorems E, F, G | natural classes; balls; small λ | — | — | — | Theorems C, D, E |
| Remark 4.1 | Besicovitch and the comparisons | Prop. B12 (comparisons) | — | m9 | Remark 4.1 |
| Remark 4.2 | duality | B2 | — | — | Remark 4.2 |
| Definition 5.1 | crossing and inside certificates | §1 | R1, R4 | VALID | — |
| Lemma 5.2 | weak duality, with Borel measures on the cubes | B2, with B1's measure class | R1(a) (part) | m2 | Remark 4.2 (heuristic) |
| Lemma 5.3 | certificate ⇒ LSA fails, with a mollified version | B8 | R4 | m8 | — |
| Lemma 5.4 | slicing of certificates | replaces B6 and B7 | R3, adapted from covers to certificates | m1, m6 (superseded) | — |
| Remark 5.5 | thresholds for products | B6 | — | m1 | — |
| Lemma 5.6 | finite reduction | B3 | R1(b) (per-side form followed) | m5 | — |
| §5.5 | the certificates, their structure, the three checkers | §3.2–§3.5 | R2, R4 (statistics) | §3 | — |
| §5.7, Table 2 | two-hole lattice LP; the relaxation of B4 | §3.1, B4 | — | i4 | — |
| Lemma 6.1 | covering lemma | Prop. B12 | R6 | — | — |
| Problem 10.1 | Trotter's set | — | — | — | Problem 9.1 |
| Tables 1, 2, 3 | FPL LP tests; two-hole LP; ball indicator | §3.1 (Table 2) | — | — | Tables 1, —, 2 |
| §6, §7, §8, §9, §10, §11 | covering; classes; balls; small λ; open problems; computations | | | | —, §6, §7, §8, §9, §10 |

Not used in version 2:
- Lemma B1 (crossing cubes are useless in the limit η → 0) and its blind form R1(a);
- Lemma B9 (existence of crossing certificates, by compactness);
- the measure-partition slicing of B7;
- the monotonicity in n of C_LSA (part of Cor. B10);
- the strong-duality sentence of B4 (hostile i4).

## Hostile-fix table (`audit_hostile_B.md`, m1–m10)

| fix | item | location (version 2) | done |
|---|---|---|---|
| m1 | B6: the prism threshold is slightly too small | Remark 5.5 | Yes, in general form: (1 − D/L)^k ≥ 1 − kD/L, so L > 2Dk(1+δ)/δ suffices. That is L > 1.4573·10⁶·k (for instance L ≥ 1.5·10⁶·k, the audit's value for k = n − 2) for the inside certificate, and L > 1.7606·10⁷·k for the crossing one. The proofs in the paper need no threshold, because Lemma 5.4 puts the value 1 on S ∖ (V×Y). |
| m2 | B1: the limit measure need not be finite | Lemma 5.2 | Yes: Borel measures μ on the cubes with ∫\|Q\| dμ < ∞ (σ-finite), and weak duality by Tonelli. |
| m3 | B1 step 4 uses the untruncated coverage | — | Not applicable: Lemma B1 is not used (flag 1). |
| m4 | B1 step 5: the role of \|∂U\| = 0 is misplaced | — | Not applicable as written, since B1 is not used (flag 1). Null boundaries enter where they are needed: in Theorem D(a), covering int V covers V up to ∂V; in Lemma 5.3(b), \|V_ε\| ↓ \|V\|. |
| m5 | B3(b): "the (m+2)×(m+2) block" is ambiguous | Lemma 5.6(b) | Yes: the cells met have indices −1, …, m in each oriented coordinate for θ ∈ [0,1), and −1, …, m+1 at θ = 1. |
| m6 | B7: three omitted details | Lemma 5.4 | Superseded (flag 1). B7, the slicing of measure partitions, is replaced by the slicing of certificates, which needs no measure class, Tonelli step or push-forward. The set identity S ∩ (ℝ^d × A) = V × A is a hypothesis of Lemma 5.4 and is checked for S_* in the proof of Theorem C(c). |
| m7 | B9 step 3: the limit argument needs a truncation | — | Not applicable: B9 is not used, because the crossing certificate is explicit (flag 1). |
| m8 | B8: the counterexample is a step function | Lemma 5.3(b), Theorem C(d) | Yes: mollify, f = w ∗ φ_ε with {Mf > 1} ⊂ V_ε and \|V_ε\| ↓ \|V\|. The statement is quantitative, and Theorem C(d) gives f ∈ C_c^+. |
| m9 | B12: the comparisons need context | Remark 4.1; §1.3 after Theorem D; Theorem D(d) | Yes. Against [IJN17], with B(n) ≥ 2^n (the 2^n cubes of side 2 centred at (±1, …, ±1)): our bound is better iff (p−1)(1 − 2^{−n/2}) < 2^{−n/2} − 1/B(n), in particular for p < 1 + 2^{−n/2}, and it is trivial for p ≥ 2^{n/2}/(2^{n/2}−1). Lerner's [Le26] lower bound is conditional on B_n > 2^{n/2}, and is then weaker iff λ < (2^{−n/2} − B_n^{−1})/(1 − B_n^{−1}). Planar positivity is already known qualitatively from [Zb21]. |
| m10 | inconsistent novelty labels | §1.4 | Yes, except for the finite reduction (flag 2). Weak duality and certificate ⇒ LSA failure are "known in substance"; slicing is "routine methods, new in this form"; Theorems C and D are "new as far as we can tell", with D "may be folklore". |

## Blind arguments and statistics adopted (`blind_reconstruction_B.md`)

- R1(b), the per-side finite reduction, becomes Lemma 5.6: faces of the arrangement {a, a+s, b, b+s ∈ ℤ}, bilinearity on
  faces, a maximum at a lattice-vertex square, and the vertex test 4(1−c)(Σ−m²) + (ρ−2m)² ≤ 0 in integers scaled by 2^40.
- R3 becomes Lemma 5.4, adapted from covers to certificates. This gives the explicit excess \|Y\|(∫w − \|V\|) and the
  quantitative polycube-ball bound.
- R4 gives Lemma 5.3 and the crossing statistics.
- R5 gives Theorem C(e): corner squares in an ε-grid. The values κ = 10⁻⁶ and D_0 = 2^{−14} were chosen here, within the
  blind's ranges.
- R6 gives Lemma 6.1: a stopping time with density threshold 2^{−n/2} and cubes N(P) of side √2·ℓ(P). The local version
  (Ω = Q_0), used for Theorem D(d), was added here.
- Checker statistics in §5.5 are from `blind_check_out.txt` and `blind_check_details_out.txt`:
  - inside: 65,528 families (7,313 with an interior vertex) and 32,503 integer squares;
  - crossing: 52,288,872 families (835,936 crossing a hole, 51,387,408 leaving [0,128]²);
  - maximal excess exactly 0 in both modes;
  - cells touching ∂V or a hole have w ≤ 1 − 2⁻²⁰, which handles sides < 1.
- The restricted threshold t ≤ 0.7506 (= 1/W, W = 698525/2^19) is used in §5.6 and §10.

## Reruns for version 2 (single-threaded, `nice -n 10`)

| run | output in `code/` | result |
|---|---|---|
| `verify_certificate.py` (constructor) on the three certificates | `v2_rerun_verify.txt` | all valid; ∫w = 8590395169/524288 (margin 2.878481), 17178021817/1048576 (0.238214), 603894075/65536 (0.692307); the JSON lines are identical to `verify_*.json` |
| `exact_check.py` (hostile), inside and crossing | `v2_rerun_exact_check.txt` | 0 violations; same exact sums; maximal candidate values −865589/1051117748224 and −24797/50385125376; identical to `exact_inside_L128.txt` and `exact_cross_L128.txt` apart from the file path and the timing |
| `blind_check.py` (blind) | `v2_rerun_blind_check.txt` | 0 violating families; margins 1509153/524288 and 249785/1048576; output byte-identical to `blind_check_out.txt` |
| `test_pricing.py` (constructor), with the shipped inside certificate as the dual | `test_pricing.txt` | maximum over lattice-corner squares 0.0; brute-force best −2.4·10⁻⁹ over 70,313 admissible random squares |

Not rerun:
- the LP and column-generation runs (`run_cg.py`, `fpl_crossing_cg.py`, `run_twohole.py`), `certify_dual.py`,
  `crosscheck_certificate.py` and `check_prop_b12.py`;
- the hostile mutation, random-square, rectangle and block-rule scripts;
- the blind details, categories, off-lattice and pure-holes scripts.

Their stored outputs are cited.

## Flagged items (version 2)

1. **Hostile fixes m3, m4, m6 and m7 were not applied as written.** They repair Lemmas B1, B7 and B9, which version 2 does
   not use. As in the blind reconstruction, version 2 relies on explicit certificates and on the slicing of certificates.
   - Lemma B1 (or blind R1(a)) would show that the inside certificate alone excludes (FPL_1). The paper does not claim
     this. It derives the failure of (FPL_{2,1}) from the crossing certificate, which is Theorem C(b).
   - Theorem C(a) is stated only for covers by squares inside V_* that meet ∂V_*.
2. **Novelty label of the finite reduction.**
   - The task says "Lemmas B1–B4 (duality and the finite check) are known in substance; Lemma B3 is the finite
     reduction". The hostile fix m10 instead labels B3 "new in this form; routine methods".
   - The paper follows the task, which is also the more conservative label. §1.4 calls weak duality (Lemma 5.2),
     certificate ⇒ LSA failure (Lemma 5.3) and the finite reduction (Lemma 5.6) known in substance, and the slicing of
     certificates (Lemma 5.4) "routine methods, new in this form".
3. **Quantitative statements new in this write-up** (marked ‡ in the paper). They were derived here from the verified
   certificates by the methods of the second pass, and neither pass checked them in this form:
   - Theorem C(c): the polycube ball S_* = V_*×[0,385] ∪ [0,128]²×[385,386] has \|S_*\| = 6,323,454 and violates
     (FPL_C) for C < 1 + 4.85·10⁻⁶, via Lemma 5.4 with Y = [128,257]. That some polycube ball violates (FPL_1) is B7,
     which the hostile audit found valid with fixes.
   - Theorem C(d): the quantitative form, LSA_C fails for every C < 1 + 1.454·10⁻⁵. The case C = 1 is verified (B8, R4).
   - Theorem C(e): C_n(λ) ≤ (1 − 9·10⁻⁶)/λ, from \|E\| ≥ 16382.152t and a ratio of at most (1 − 9.2·10⁻⁶)/t. The
     statement C_n(λ) < 1/λ is verified.
   - §5.2: κ(V_*) ≤ \|V_*\| + 1, from Trotter's Theorem 2 after filling one hole.
   - Theorem D(d), C_n(λ) ≥ 1/(2^{n/2}λ), is marked † (the hostile audit checked the local version of B12; the blind
     reconstruction proved only the global R6). Its proof in the paper, via the local version (Ω = Q_0) of Lemma 6.1,
     was written here.
4. **Certificate description** in §5.5 (counts of cells near 1, below 1/2 and above 3/2; the range of the crossing
   certificate).
   - These counts were computed here from the files, and they depend on the tolerance used.
   - The certificate is *nearly* symmetric, not exactly mirror-symmetric as `constructor_B.md` says.
   - Only 69 of the 332 inside values above 3/2 lie on the lines through the holes. The paper therefore says only that the
     largest values lie on those lines.
5. **Table 2** (two-hole lattice LP) reproduces the constructor's floating-point solver output (`twohole_*_jsonl.txt`). It is
   not rerun and is labelled as evidence.
6. **`check_prop_b12.py`** tests the constructor's version of the cover, not the blind stopping time used in the proof of
   Theorem D. The paper says so.
7. **Lerner's C_n(λ).** The definition (1.2), and the remark that Lerner's lower bound needs B_n > 2^{n/2}, follow
   `constructor_B.md` and the hostile audit (§5, m9), which read [Le26]. [Le26] was not re-read for version 2.
8. **Changes to the copied code.**
   - Seven scripts were edited only in their paths, so that they run from `code/`: `exact_check.py` (docstring only),
     `mutation_and_random.py`, and the five `blind_check*.py`.
   - `README_code_B.md` (from `code_B/README.md`) was edited only in the file names.
   - Files were renamed when copied: `.out` → `.txt`, `.log` → `_log.txt`, `.jsonl` → `_jsonl.txt`.
   - The constructor's `.json` outputs keep their extension, as in version 1.
   - Running the scripts created `code/__pycache__`, which was deleted.
9. **Page count:** 20 pages, up from 12 in version 1.

## Files and checksums (version 2)

| file | md5 | notes |
|---|---|---|
| `main.tex` | `d14b82cdc8ad0a9afdf3181d1fb3ec11` | amsart, 686 lines |
| `main.pdf` | `c5363898da4a3176d3250f59ec051263` | **20 pages** |
| `STATUS.md` | | this file |
| `code/` | | 144 files (53 `.py`, 60 `.txt`, 29 `.json`, 2 `.md`), 768,719 bytes in total; the largest is 147,737 bytes (`cert_cross_L128_g16_h1.txt`); 68 files are new, listed below; the 76 version 1 files are unchanged |

### New code files (`code/`, md5) and origin

| file in `code/` | md5 | origin | source | source md5 | status |
|---|---|---|---|---|---|
| `README_code_B.md` | `1a3c30f6e592e48deb357d32874feba6` | constructor B | `code_B/README.md` | `4e05e9de7e01fe3fe2159a4676ba3880` | modified: file names |
| `cert_cross_L128_g16_h1.txt` | `9c9bbc0744f1727c15418dadfee95192` | constructor B | `code_B/cert_cross_L128_g16_h1.txt` | `9c9bbc0744f1727c15418dadfee95192` | identical |
| `cert_inside_L128_g16_h1.txt` | `c07bf27255b91bdb29600939e0f7aef1` | constructor B | `code_B/cert_inside_L128_g16_h1.txt` | `c07bf27255b91bdb29600939e0f7aef1` | identical |
| `cert_inside_L96_g12_h1.txt` | `03d4edf5f8675b8452848d0727626ee0` | constructor B | `code_B/cert_inside_L96_g12_h1.txt` | `03d4edf5f8675b8452848d0727626ee0` | identical |
| `certify_cross_L128_g16_h1.json` | `8d89396760911cc6793b9be3fadcfffc` | constructor B | `code_B/certify_cross_L128_g16_h1.json` | `8d89396760911cc6793b9be3fadcfffc` | identical |
| `certify_dual.py` | `85028cf3b922487ba4e6d0e39538cb18` | constructor B | `code_B/certify_dual.py` | `85028cf3b922487ba4e6d0e39538cb18` | identical |
| `certify_inside_L128_g16_h1.json` | `c9e76a830ddd4dc377bf7637cd87509e` | constructor B | `code_B/certify_inside_L128_g16_h1.json` | `c9e76a830ddd4dc377bf7637cd87509e` | identical |
| `certify_inside_L80_g12_h1.json` | `1598a67cf74087449026875150965795` | constructor B | `code_B/certify_inside_L80_g12_h1.json` | `1598a67cf74087449026875150965795` | identical |
| `certify_inside_L96_g12_h1.json` | `7a07b5390d8a3e8af5eb1a1b61d3b5f8` | constructor B | `code_B/certify_inside_L96_g12_h1.json` | `7a07b5390d8a3e8af5eb1a1b61d3b5f8` | identical |
| `cg_L128_g16_h1_log.txt` | `f168edd10ceb7cc6b353467102930924` | constructor B | `code_B/cg_L128_g16_h1.log` | `f168edd10ceb7cc6b353467102930924` | identical (renamed) |
| `cg_L80_g12_h1_log.txt` | `2488aea33a2929fd8f2dda678941939d` | constructor B | `code_B/cg_L80_g12_h1.log` | `2488aea33a2929fd8f2dda678941939d` | identical (renamed) |
| `cg_L96_g12_h1_log.txt` | `29dd274aea42444ef1d359effc774303` | constructor B | `code_B/cg_L96_g12_h1.log` | `29dd274aea42444ef1d359effc774303` | identical (renamed) |
| `cgcross_L128_g16_h1_log.txt` | `9e6e46f6ed7c9bdd1da26f8186c35159` | constructor B | `code_B/cgcross_L128_g16_h1.log` | `9e6e46f6ed7c9bdd1da26f8186c35159` | identical (renamed) |
| `check_prop_b12.json` | `7d799a528c135e6f52558ce0a7e67252` | constructor B | `code_B/check_prop_b12.json` | `7d799a528c135e6f52558ce0a7e67252` | identical |
| `check_prop_b12.py` | `b791c294b3e0b326663c63e18da46c02` | constructor B | `code_B/check_prop_b12.py` | `b791c294b3e0b326663c63e18da46c02` | identical |
| `crosscheck_certificate.py` | `181b4cda8ee1ab47893e35f261daacf8` | constructor B | `code_B/crosscheck_certificate.py` | `181b4cda8ee1ab47893e35f261daacf8` | identical |
| `crosscheck_cross_L128_g16_h1.json` | `9e3de78fc6d946c6bd442f0e4901d30f` | constructor B | `code_B/crosscheck_cross_L128_g16_h1.json` | `9e3de78fc6d946c6bd442f0e4901d30f` | identical |
| `crosscheck_cross_L128_g16_h1_2M.json` | `165500c95fbbf6a7a9a2b794ca289732` | constructor B | `code_B/crosscheck_cross_L128_g16_h1_2M.json` | `165500c95fbbf6a7a9a2b794ca289732` | identical |
| `crosscheck_inside_L128_g16_h1.json` | `00bb6b3efdda6e7808125abff0ef8b0b` | constructor B | `code_B/crosscheck_inside_L128_g16_h1.json` | `00bb6b3efdda6e7808125abff0ef8b0b` | identical |
| `crosscheck_inside_L128_g16_h1_2M.json` | `42c3fbc0e00b543e0aed29add4081eee` | constructor B | `code_B/crosscheck_inside_L128_g16_h1_2M.json` | `42c3fbc0e00b543e0aed29add4081eee` | identical |
| `crosscheck_inside_L96_g12_h1.json` | `023f14c3ade46b8e946ee2cb9e618252` | constructor B | `code_B/crosscheck_inside_L96_g12_h1.json` | `023f14c3ade46b8e946ee2cb9e618252` | identical |
| `fpl_continuum_cg.py` | `ee55163dbe2aec28dd1c91d96c942319` | constructor B | `code_B/fpl_continuum_cg.py` | `ee55163dbe2aec28dd1c91d96c942319` | identical |
| `fpl_crossing_cg.py` | `677e75bfd25af5b4e7af4de1c64186e4` | constructor B | `code_B/fpl_crossing_cg.py` | `677e75bfd25af5b4e7af4de1c64186e4` | identical |
| `fpl_diff_lp.py` | `ab9ac6529d12f9ed6181ba189061250c` | constructor B | `code_B/fpl_diff_lp.py` | `ab9ac6529d12f9ed6181ba189061250c` | identical |
| `run_cg.py` | `30fef6a1a3dc72119e3c6dcfdb6bdce3` | constructor B | `code_B/run_cg.py` | `30fef6a1a3dc72119e3c6dcfdb6bdce3` | identical |
| `run_twohole.py` | `b6b465b1ebfafb76c2d57a239ddc135d` | constructor B | `code_B/run_twohole.py` | `b6b465b1ebfafb76c2d57a239ddc135d` | identical |
| `test_pricing.py` | `692505051a0f5b38c00d0c049a7be0bf` | constructor B | `code_B/test_pricing.py` | `692505051a0f5b38c00d0c049a7be0bf` | identical |
| `twohole_runs_jsonl.txt` | `b9cfcdda062e5b132afdb31a80733670` | constructor B | `code_B/twohole_runs.jsonl` | `b9cfcdda062e5b132afdb31a80733670` | identical (renamed) |
| `twohole_scan_jsonl.txt` | `bb3f8d641dbc2afde691830fe24fcd80` | constructor B | `code_B/twohole_scan.jsonl` | `bb3f8d641dbc2afde691830fe24fcd80` | identical (renamed) |
| `verify_certificate.py` | `667ad0539f27544279854832baa228a9` | constructor B | `code_B/verify_certificate.py` | `667ad0539f27544279854832baa228a9` | identical |
| `verify_cross_L128_g16_h1.json` | `57d17f4009015d67256ca3ca4d4ddb89` | constructor B | `code_B/verify_cross_L128_g16_h1.json` | `57d17f4009015d67256ca3ca4d4ddb89` | identical |
| `verify_inside_L128_g16_h1.json` | `7d99b11e70f04c1d0ced7ae910aff8e1` | constructor B | `code_B/verify_inside_L128_g16_h1.json` | `7d99b11e70f04c1d0ced7ae910aff8e1` | identical |
| `verify_inside_L96_g12_h1.json` | `d4020f4fb3339022f1cd1d46d7025da0` | constructor B | `code_B/verify_inside_L96_g12_h1.json` | `d4020f4fb3339022f1cd1d46d7025da0` | identical |
| `count_block_rule.py` | `c7ca9103ded000f1aa326d9d0360cc15` | hostile B | `code_hostile_B/count_block_rule.py` | `c7ca9103ded000f1aa326d9d0360cc15` | identical |
| `count_block_rule_inside.txt` | `493e8bc8057b096f9eb50b14bcd6a294` | hostile B | `code_hostile_B/count_block_rule_inside.out` | `493e8bc8057b096f9eb50b14bcd6a294` | identical (renamed) |
| `exact_check.py` | `1eb75271e5b982a66d164e57b0948901` | hostile B | `code_hostile_B/exact_check.py` | `808aa4af0df4f698aeead5b22bf7e111` | modified: paths |
| `exact_cross_L128.txt` | `8b35c80cb60904bfa2d5d8e253f76e0c` | hostile B | `code_hostile_B/exact_cross_L128.out` | `8b35c80cb60904bfa2d5d8e253f76e0c` | identical (renamed) |
| `exact_inside_L128.txt` | `4c0a35feb7f9c811e2da976fe906b48e` | hostile B | `code_hostile_B/exact_inside_L128.out` | `4c0a35feb7f9c811e2da976fe906b48e` | identical (renamed) |
| `mutation_and_random.py` | `1dd1fc9669be10825024523008425b83` | hostile B | `code_hostile_B/mutation_and_random.py` | `1cacaadd96794f7f926dbd179c69cae4` | modified: paths |
| `mutrand_cross_L128.txt` | `c371ef1988f71a5f52cce94fba4b5fde` | hostile B | `code_hostile_B/mutrand_cross_L128.out` | `c371ef1988f71a5f52cce94fba4b5fde` | identical (renamed) |
| `mutrand_inside_L128.txt` | `555c8b50c6ead29258cff0114951c5bd` | hostile B | `code_hostile_B/mutrand_inside_L128.out` | `555c8b50c6ead29258cff0114951c5bd` | identical (renamed) |
| `numbers_check.txt` | `49f648ee19416d25162524a9b8251fbe` | hostile B | `code_hostile_B/numbers_check.out` | `49f648ee19416d25162524a9b8251fbe` | identical (renamed) |
| `numbers_check.py` | `24ddc483b89078ac3a91a59637ff5526` | hostile B | `code_hostile_B/numbers_check.py` | `24ddc483b89078ac3a91a59637ff5526` | identical |
| `rectangle_consistency.py` | `12cdfd04d57dd14c622479da09c1e132` | hostile B | `code_hostile_B/rectangle_consistency.py` | `12cdfd04d57dd14c622479da09c1e132` | identical |
| `rectangle_consistency_cross.txt` | `bb33682046f462359b4d89925f5bb521` | hostile B | `code_hostile_B/rectangle_consistency_cross.out` | `bb33682046f462359b4d89925f5bb521` | identical (renamed) |
| `rerun_verify_cross_L128.txt` | `133ba36f55bc2d85aa15b2bd23700f9c` | hostile B | `code_hostile_B/rerun_verify_cross_L128.out` | `133ba36f55bc2d85aa15b2bd23700f9c` | identical (renamed) |
| `rerun_verify_inside_L128.txt` | `d6070730cdf0dce10ed714502a0959c1` | hostile B | `code_hostile_B/rerun_verify_inside_L128.out` | `d6070730cdf0dce10ed714502a0959c1` | identical (renamed) |
| `test_exact_check.txt` | `e3060e01deffcae5b9c5d546ba7c1f87` | hostile B | `code_hostile_B/test_exact_check.out` | `e3060e01deffcae5b9c5d546ba7c1f87` | identical (renamed) |
| `test_exact_check.py` | `820c71e7a7e64be79036cc95f9973c0f` | hostile B | `code_hostile_B/test_exact_check.py` | `820c71e7a7e64be79036cc95f9973c0f` | identical |
| `blind_check.py` | `fece7c0b46bb77f3c19aa291428d279b` | blind B | `code_blind_B/blind_check.py` | `e2383481d5ea5b162bb0a5958bb435a3` | modified: paths |
| `blind_check_categories.py` | `c82bbe60bf5cd588af89ee3395579f99` | blind B | `code_blind_B/blind_check_categories.py` | `23186377e4282979e64cd9565e973d0a` | modified: paths |
| `blind_check_categories_log.txt` | `a8ada90d4ec25372903bd2568e0251da` | blind B | `code_blind_B/blind_check_categories_log.txt` | `a8ada90d4ec25372903bd2568e0251da` | identical |
| `blind_check_categories_out.txt` | `a12e6eccddfa27e075a924626979982b` | blind B | `code_blind_B/blind_check_categories_out.txt` | `a12e6eccddfa27e075a924626979982b` | identical |
| `blind_check_details.py` | `7c68523d92fc93ba03f287a553a10e9b` | blind B | `code_blind_B/blind_check_details.py` | `c19d24b21233ed289eebd0bca482832e` | modified: paths |
| `blind_check_details_log.txt` | `88d689e828e6eb2b508c94f6808c980a` | blind B | `code_blind_B/blind_check_details_log.txt` | `88d689e828e6eb2b508c94f6808c980a` | identical |
| `blind_check_details_out.txt` | `a4d604f1e513a7be6127c5cdedf1855b` | blind B | `code_blind_B/blind_check_details_out.txt` | `a4d604f1e513a7be6127c5cdedf1855b` | identical |
| `blind_check_holes_pure.py` | `2387973e2db377c93b9ed190fc46e7bc` | blind B | `code_blind_B/blind_check_holes_pure.py` | `db99817f9bdb11266514e4e1480c729f` | modified: paths |
| `blind_check_holes_pure_log.txt` | `6b2049f03c5cc09b9a7f1c92cf88220b` | blind B | `code_blind_B/blind_check_holes_pure_log.txt` | `6b2049f03c5cc09b9a7f1c92cf88220b` | identical |
| `blind_check_holes_pure_out.txt` | `c87b753732465632845e0b16b7afb622` | blind B | `code_blind_B/blind_check_holes_pure_out.txt` | `c87b753732465632845e0b16b7afb622` | identical |
| `blind_check_log.txt` | `ca80dbb792852512575f31994d54de39` | blind B | `code_blind_B/blind_check_log.txt` | `ca80dbb792852512575f31994d54de39` | identical |
| `blind_check_offlattice.py` | `a046d526ce16617dcb3bc62762c53e5f` | blind B | `code_blind_B/blind_check_offlattice.py` | `89f8edf0e30bea597c9342a630e9b8ae` | modified: paths |
| `blind_check_offlattice_log.txt` | `4a540f244f408213bd495cc2ed62e613` | blind B | `code_blind_B/blind_check_offlattice_log.txt` | `4a540f244f408213bd495cc2ed62e613` | identical |
| `blind_check_offlattice_out.txt` | `fe8bb029e9fec165b2356f7eea47be2f` | blind B | `code_blind_B/blind_check_offlattice_out.txt` | `fe8bb029e9fec165b2356f7eea47be2f` | identical |
| `blind_check_out.txt` | `2a6d58da548f85b4fd64057de0269e4f` | blind B | `code_blind_B/blind_check_out.txt` | `2a6d58da548f85b4fd64057de0269e4f` | identical |
| `v2_rerun_verify.txt` | `56ad5dda61a6fec675b87cf994b8d7e3` | this paper | `rerun (§11)` | — | new |
| `v2_rerun_exact_check.txt` | `096d45ef9cc10938356665c93bfb7349` | this paper | `rerun (§11)` | — | new |
| `v2_rerun_blind_check.txt` | `cc5c518f122e5e8ca38d1062b3b63b4a` | this paper | `rerun (§11)` | — | new |
| `test_pricing.txt` | `cd6595ae8a52b83b5bbc2f5bfcf33f72` | this paper | `test_pricing.py` on the inside certificate | — | new |

# Version 1 (FINAL, Paper 93), Revision 1 — record

Status: **FINAL (version 1, revision 1; 2026-12-09 15:49 PT). Passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS (sections "Confirmation round (revision 1)"); `main.tex` md5 `37e0613f4a3393bed4ad152c3c01a2e1`, `main.pdf` md5 `023a17b6922abe35f8f6ea74c6e34775`, 12 pp.** Paper 93.

**Version 1, Revision 1 (FINAL, Paper 93), 2026-12-09.** All required fixes of the two paper audits (`AUDIT_paper_1.md` F1–F11,
`AUDIT_paper_2.md` R1–R14, both PASS WITH FIXES, committed in 7eeef164) are applied; see "Version 1, Revision 1" below. The
unrevised version 1 was written earlier the same day. No git writes were made; the audit files were not touched.

- Title: *Lower bounds for uncentered maximal functions over cubes and balls: dimension dependence and a fractional tiling
  problem*.
- Problem: N029 (= P107-Q1), the dimension dependence of ‖M_λ f‖_p ≥ (1+ε)‖f‖_p for uncentered and almost-centered maximal
  functions (Ivanisvili–Jaye–Nazarov, IMRN 2017, §1.1). Target directory: `targets/uncentered-maximal-dimension/`.
- Outcome stated in the paper: PARTIAL. Cubes: ε*_cube(n,p,1) is non-increasing in n and at most (p/(p−1))^{1/p} − 1; the sharp
  value in every dimension follows from the fractional tiling statement (FPL_{n,1}), which is open (exact tilings fail by
  Trotter 1985). Dimension-free classes (K-radial, fewer variables, products). Balls: the ratio tends to infinity in every tested
  family (not always monotonically: slabs from n = 1 to 2 at p = 1.5, 2), conjecture c_ball → ∞. Question (b): comparison M_λ ≥ ((1+λ)/2)^n M_1 and, for balls, ε* ≤ κ_n(λ) − 1 = (n−2)λ + O(n²λ²) for p > n/(n−2).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfauthor "Curated by Paata Ivanisvili" (checked with
  `pdfinfo`). Acknowledgment exactly the prescribed acknowledgment sentence. No other company or product names,
  no e-mails, addresses, affiliations or `\thanks` (grep of `main.tex` and `code/`; only the acknowledgment matches).

## Version 1, Revision 1

Inputs, read in full and not modified: `AUDIT_paper_1.md` (md5 `d70c2f1dbd50cc9e4eb06d318705e698`, F1–F11 and optional
suggestions 1–10) and `AUDIT_paper_2.md` (md5 `537135149ec21aa4c92ca7f186d8ecbe`, R1–R14 and O1–O8). Overlapping fixes
were merged: F1 with R2a, F2 with R1, F3 with O4, F5 with R9, F6 = O8, and F7a with R14. Locations refer to version 1, revision 1.

### Fix table

| audit | item | location (version 1, revision 1) | done |
|---|---|---|---|
| 1 | F1 (merged with 2 R2a) | §1.3, paragraph after Theorem B | yes, merged: "elementary and known in substance" (R2a); "the higher-dimensional form of the rising sun argument"; Trotter [§4] records that the problems were proposed by Bennett and Sharpley, who tried to extend the one-dimensional tiling result; "he states no maximal inequality" (F1) |
| 1 | F2 (merged with 2 R1) | §5.1, quotation from Trotter §4 | yes: the quotation is verbatim as given by both audits ("elementary result", "subset $S$", "boundary of $S$"); the next sentence is R1's ("the mechanism of the rising sun proof of Lerner's inequality and of (FPL_{1,1})") with F2's "in substance"; also "we do not know whether Bennett and Sharpley had a maximal inequality in mind" |
| 1 | F3 (merged with 2 O4) | §5.1, Theorem 3 bullet | yes: "Trotter credits an example with two holes to B. Ganter and B. Sands and describes his proof as a simplification of their argument" |
| 1 | F4 | §5.1, Theorems 4–5 bullet | yes, verbatim (proof of Theorem 5 omitted by Trotter) |
| 1 | F5 (merged with 2 R9) | §5.2, last sentence | yes, in R9's wording ("use … ; we do not know whether milder ratios can also obstruct exact tilings"), which has the content of F5 |
| 1 | F6 (= 2 O8) | §5.3, after Table 1 | yes, verbatim ("has about $1.6\cdot10^9$ voxels") |
| 1 | F7a (merged with 2 R14) | Table 1, hostile row | yes: "partitions of 7 sets (2 original, 4 hostile, one further square with two holes), recomputed with an independent enumeration of the admissible cubes and an independent integer program, checked in exact integer arithmetic" (count: see deviation 1) |
| 1 | F7b | §10, hostile bullet | yes, verbatim ("7 recomputed partitions"), followed by the facts of R13: the four hostile LP scripts call `tau` of `fpl_lp_nd.py` (and `rerun_fpl.py` that of `fpl_lp_2d.py`), while `verify_partitions.py` uses `fpl_lp_nd.py` only to build two sets and compare cube lists (checked in the sources) |
| 1 | F8 | §1.3, after Theorem E | yes, with the attribution asked for in the revision request: "The elementary bound (1+λ)^n − 1 for (b), which was noted in the openness check of this project and which we did not find in the literature, follows from … and M_0 f = f for this f." |
| 1 | F9a, F9b, F9c | abstract; §1.3 after Theorem D; §7.1 | yes, verbatim; the n = 2 slab values were recomputed: 4.6747, 2.9835 (and 1.7977 > 5/3 at p = 4) in `code/ball_slab_gl.txt` |
| 1 | F10 | §7.1 | yes, verbatim (rates 1.6109, 1.5325, 1.4469 at n = 320 recomputed in `code/ball_rates.txt`); one sentence added after it, marked ‡: the heuristic limiting radius √(1+(1+√(1−q))²/q) and the limiting rates 1.612, 1.540, 1.466 (recomputed, `code/ball_rates.py`) |
| 1 | F11 | §7.1 | yes, verbatim; my Gauss–Legendre recomputation (`code/ball_slab_gl.py`) gives 2.2119, 1.4066, 0.8350 (n = 10), 2.2249, 1.4059, 0.8203 (n = 100), 2.2274, 1.4064, 0.8188 (n = 800), which round to the audit's values; the unrevised version 1 trapezoid values were 0.28–0.32% high at p = 4; §10 lists the new script |
| 2 | R1 | §5.1 | yes, see F2 |
| 2 | R2a | §1.3 | yes, see F1 |
| 2 | R2b | §1.4, credits | yes, verbatim |
| 2 | R3 | §1.2, last sentence | yes, verbatim |
| 2 | R4 | Remark 8.1, last sentence | yes, verbatim (credit to Ivanisvili–Zbarsky [IZ, §1], see also [Zb]) |
| 2 | R5 | §8, last sentence | yes, verbatim |
| 2 | R6 | §1.2, Füredi–Loeb | yes, verbatim ("[FL], as stated in [IJN, §4.2]") |
| 2 | R7a–R7d | §1.2; §1.4; §2 before Lemma 2.2; proof of Theorem A | yes, verbatim: the locator "§4" of [Le10] is dropped in all four places |
| 2 | R8 | §4, after the proof of Theorem B | yes, verbatim |
| 2 | R9 | §5.2 | yes, verbatim (see F5) |
| 2 | R10 | §6, after the proof of Theorem C(c) | yes, verbatim; also audit 1 optional 3 ("a typical point x of {‖x‖₁ = ρ}") |
| 2 | R11 | §5.4 | yes, verbatim |
| 2 | R12 | §1.4 | yes, verbatim |
| 2 | R13 | §5.3, before Table 1 | yes, with "recomputed 7 partitions with its own code, which it checked in exact arithmetic" in place of "checked 7 partitions with its own code", so that the F7 fact (recomputed, not read from storage) is stated (deviation 2) |
| 2 | R14 | Table 1, hostile row | yes, merged with F7a, with the count 2 original + 4 hostile + 1 further set instead of "2 original, 5 hostile" (deviation 1) |
| 2 | O1 | Table 2 caption | yes, with my own Gauss–Legendre values (`code/ball_indicator_gl.txt`): 24.56, 10.99, 4.293 at n = 5 and 2.284·10⁴, 4469, 557.9 at n = 20 |
| 2 | O2 | abstract | yes |
| 2 | O3 | Theorem E(b), display | yes ("0 ≤ λ ≤ 1/(2n)") |
| 2 | O4 | §5.1 | yes, see F3 |
| 2 | O5 | §8 | yes |
| 2 | O6 | Remark 7.1, §7.1 | yes (V renamed ξ) |
| 2 | O7 | proof of Theorem A, Caps | yes |
| 2 | O8 | §5.3 | yes, see F6 |
| 1 | optional 1 | Remark 4.1 | yes: with C = B(n), Theorem B(ii) gives p/((p−1)B(n)), which exceeds 1 only for p < B(n)/(B(n)−1) and is never better than 1 + 1/((p−1)B(n)) of [IJN] |
| 1 | optional 2 | after the proof of Theorem D(b) | yes ("at least √(2/3) ≈ 0.8165") |
| 1 | optional 3 | §6 | yes (with R10) |
| 1 | optional 4 | Problem 9.1 | yes ("voxel approximations of the octahedron") |
| 1 | optional 5 | §5.1, Theorem 6 bullet | yes ("the box [−100,100]²×[0,1001] with the two holes of S drilled from its bottom face up to height 1000") |
| 1 | optional 6 | bibliography [BS79] | yes ("in: Harmonic Analysis in Euclidean Spaces") |
| 1 | optional 7 | §1.4 | yes (R2b keeps the credits consistent with F1) |
| 1 | optional 8 | closed form of κ_n | not applied (optional, not needed for any statement; not checked by me) |
| 1 | optional 9 | reproduction notes | recorded below, not in the paper |
| 1 | optional 10 | remark after Theorem E(b) | yes ("to 6·10⁻⁶") |
| — | consistency | §1.3 after Theorem E | "explicit positive lower bounds only for λ close to 1 when n is large" (the thresholds of Remark 8.1 tend to 1 as n → ∞, but not for small n) |
| — | consistency | §1.4, verification paragraph | made consistent with F7 and R13: floating-point solver output, exact certificates only for the 7 recomputed partitions, the 134 hostile sets run with the code of the original write-up |
| — | consistency | §10, first paragraph and ball bullet | the scripts run for this paper are now `ball_indicator_exact_t.py`, `ball_slab_gl.py`, `ball_indicator_gl.py`, `ball_rates.py` |

### Deviations from the audit texts

1. **R14 count.** R14 reads "2 original, 5 hostile". The 7 sets of `code/verify_partitions.json` are `disc_R23.4_N48` and
   `3d_ball_R4.6` (original runs: `fpl_lp_nd_stdout.txt`, `2d_large:disc_R23` with |V| = 1708, and `3d:ball_R4.6`), four
   sets of the hostile LP runs (`sq20_hole_9_9`, `sq20_hole_5_9`, `3d_cube8_hole`, `4d_cube6_hole`, all in
   `fpl_adversarial`), and `sq16_two_holes`, which is in no LP run. So the paper says "2 original, 4 hostile, one further
   square with two holes", as F7 does.
2. **R13 wording.** "checked 7 partitions with its own code" became "recomputed 7 partitions with its own code, which it
   checked in exact arithmetic", to state both facts asked for (recomputed, not read from storage; hostile LP runs on the
   original code).
3. **Merged texts** (F1/R2a, F2/R1, F3/O4, F5/R9, F7a/R14) and **F8** (attribution to the openness check, as requested)
   are not verbatim copies of either audit; their content is the union of the two versions.

### Recomputations for Revision 1 (all single-threaded, `nice -n 10`, BLAS threads 1)

- `code/ball_slab_gl.py` → `code/ball_slab_gl.txt` (4 min 28 s): 2∫p e^{−pL} R_{e^{−L}} dL with Gauss–Legendre panels
  [0, 1e−6, 1e−4, 1e−2, 0.1, 0.5, 1, 2, 3.5, 5, 7.5, 10], m = 20 and m = 40 nodes, and the tail L > 10 with R_t = A/t.
  The constructor's `R_of_t` loses accuracy for L above about 14 (n = 800) to 16 (n = 1), because the slab mass is a
  difference of two CDF values near 1/2; a first run with panels up to L = 60 gave 4.99964 instead of 5 at n = 1,
  p = 1.5, and was discarded. With the tail from L = 10 (where t R_t has converged to about 1e−8): n = 1 exact to 2·10⁻⁷;
  m = 20 and m = 40 agree to 2.5·10⁻⁹ for all n.

  | n | R_p, p = 1.5, 2, 4 | R_p/√(n+2) |
  |---|---|---|
  | 1 | 5.0000, 3.0000, 1.6667 | 2.8868, 1.7321, 0.9623 |
  | 2 | 4.6747, 2.9835, 1.7977 | 2.3373, 1.4918, 0.8988 |
  | 3 | 5.0461, 3.2290, 1.9522 | 2.2567, 1.4441, 0.8730 |
  | 10 | 7.6624, 4.8726, 2.8926 | 2.2119, 1.4066, 0.8350 |
  | 100 | 22.4699, 14.1984, 8.2842 | 2.2249, 1.4059, 0.8203 |
  | 800 | 63.0789, 39.8282, 23.1892 | 2.2274, 1.4064, 0.8188 |

  These agree with the refined values of `code_audit1/slab_quadrature_check.txt` (audit 1, F11; 12 panels × 40 nodes at
  n = 1, 10, 800) to all five printed decimals, and with its first pass (n = 10, 100, 800) to 10⁻⁴.
- `code/ball_indicator_gl.py` → `code/ball_indicator_gl.txt` (O1): R_p(1_B) at n = 1, 5, 20 with Gauss–Legendre panels
  up to L = 40 + 2n log 2 (m = 20 and 40 agree to 5·10⁻¹⁰): n = 1 exact; n = 5: 24.558, 10.987, 4.2926 (Table 2: 24.5,
  10.95, 4.23); n = 20: 22839, 4469.2, 557.88 (Table 2: 2.29·10⁴, 4.47·10³, 554). The constructor's `R_of_t` for the
  ball indicator is stable at small t (t R_t⁵ → 32 = 2⁵ at n = 5). Agrees with audit 2's O1 values (24.6, 10.99, 4.29).
- `code/ball_rates.py` → `code/ball_rates.txt` (F10): R_p(1_B)^{1/n} at n = 320 = 1.6109, 1.5325, 1.4469; successive rates
  (160 → 320) 1.6101, 1.5366, 1.4596; heuristic limits sup_α e^{−pα}R(α) = 1.61185, 1.53960, 1.46581, attained at
  q* = 3/4, 8/9, 48/49 (that is, √(1−q*) = 1/(2p−1)); R(0.05) = 1.70065. Agrees with audit 1 (F10).

### Reproduction notes (audit 1, optional suggestion 9)

- The stored `code/run_fpl.txt` has refinement levels k = 1, 2 only, i.e. it corresponds to `python3 run_fpl.py 1 2`; the
  default arguments also run k = 4 (14 more lines, all with τ = 1).
- Do not pin `code/verify_partitions.py` to one core with `taskset`: HiGHS then stalls on the disc case far past the
  script's 60 s limit; unpinned, the case finishes in about 15 s.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `37e0613f4a3393bed4ad152c3c01a2e1` | amsart, 468 lines (version 1, revision 1) |
| `main.pdf` | `023a17b6922abe35f8f6ea74c6e34775` | **12 pages** (version 1, revision 1) |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 76 text files (32 `.py`, 27 `.txt`, 16 `.json`, 1 `.md`), 235 KB, largest 33 KB |

Unrevised version 1: `main.tex` `e0cb2ad0c73ab104a38942ab3caf643a`, `main.pdf` `48462aefbb859ede9cd0914e49c2e904` (12 pages),
`STATUS.md` `853bbc567a0dffc32a7a5d4b3dbe2bfb`.

- Build (version 1, revision 1): pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), four passes in the fresh scratch directory
  `/tmp/umd-build-r1`; only `main.pdf` was copied back. No undefined references or citations, no "??" in the PDF, no
  multiply defined labels, **no overfull or underfull boxes at all**, no LaTeX warnings. Author line and acknowledgment
  unchanged; grep of `main.tex` and the new code files for company or product names matches only the acknowledgment.
- PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty. The PDF md5 changes with every
  build (creation date); the value above is that of the copied file.
- No PDF or third-party source is stored in the paper directory. Scratch work: `/tmp/umd-work` (the exact-t rerun and the
  Revision 1 logs).

## Contents (paper numbering)

- §1.1 the question, IJN §1.1 quoted verbatim (from `data/src/P107/main.tex`, line 208; "Lemma 1" = `\ref{either}`, the first
  `lemma` environment). §1.2 known results (IJN Thm 1 with B(n), Füredi–Loeb, Lerner, IJN Cor 1 and N024, fixed points,
  Zbarsky, Ivanisvili–Zbarsky, Pérez Lázaro, Pan–Dong, Lerner 2026, KLS). §1.3 Theorems A–E, Definition 1.1 (FPL),
  Problem 1.2, Conjecture 1.3. §1.4 credits, novelty, verification (marks legend). §1.5 organization.
- §2 Lemma 2.1 (density/continuity), Lemma 2.2 (level-set lemma, KNOWN), Remark 2.3 † (indicator bound 1 + C^{−p}/(p−1)).
- §3 proofs of Theorem A and Theorem C(b) †.
- §4 (F1)–(F3), proof of Theorem B (i)–(iii) and (FPL_{1,1}); Remark 4.1 † (Besicovitch), Remark 4.2 † (duality, heuristic).
- §5 Bennett–Sharpley problem: §5.1 Trotter's Theorems 1–6; §5.2 why the fractional version can survive (Trotter's set
  satisfies (FPL_C) with C = 1 + ε²/|V| †); §5.3 Table 1 (LP evidence, three passes); §5.4 KLS local vs global.
- §6 proofs of Theorem C(a), (c); remarks (λ^n p/(p−1) for λ < 1; ρ numerics; cross-polytope heuristic).
- §7 proofs of Theorem D(a), (b), (c) †; Remark 7.1 † (exact slab formula with limit argument); Table 2 (ball indicator,
  R_t at exact t ‡); §7.1 numerical evidence for Conjecture 1.3 (growth rate of R_p(1_B) with its heuristic limit ‡,
  Gauss–Legendre slab values), mechanism and obstacle (heuristic).
- §8 proof of Theorem E(a); Remark 8.1 † (thresholds, corrected per m7); proof of Theorem E(b) with the size of κ_n ∗; c_2
  expansion †; κ_n numerics; n = 1, 2 and the range p ≤ n/(n−2).
- §9 open problems (fractional tiling problem, Problem 9.1 Trotter's set, balls, question (b)). §10 computations.

## Numbering map (paper ↔ verification passes)

Constructor = `constructor_A.md`; blind = `blind_reconstruction_A.md` (statements R1–R7 in `blind_statements_A.md`);
hostile = `audit_hostile_A.md`.

| paper | constructor A | blind | hostile verdict | proof followed |
|---|---|---|---|---|
| Theorem A | Prop. 2.1 | R1 reconstructed | VALID | blind (slab + caps, o(T)) |
| Definition 1.1 (FPL_C), (FPL_{n,C}) | §3.2 | R2 (same definition) | m2 (one name) | — |
| Theorem B(i), (ii), FPL_{1,1} | Thm 3.3 | R2 reconstructed; ∂{Mf>t} null for all but countably many t | VALID as an implication; S1, m2 | blind (outer dyadic approximations V_j, non-exceptional t, then t_k ↓ t) |
| Theorem B(iii) † | Thm 3.3 (restricted bound), Step 4 | — | VALID | constructor Step 4 |
| Problem 1.2, §9 item 1 | §10 "smallest missing lemma" | "FPL_{n,1} plausible" | S1 fix 4, m2 | — |
| Lemma 2.1 | §1 conventions | used | — | standard |
| Lemma 2.2 | Lemma 3.1 | used in R2 | VALID (i1) | standard (Lerner, IJN) |
| Remark 2.3 † | Lemma 3.1 (indicator bound) | — | VALID (i1) | constructor |
| Remark 4.1 † | Remark 3.3(i) / §3.4 | — | i2 | hostile i2 |
| Remark 4.2 † (heuristic) | Remark 3.3(ii) | — | correctly labelled; easy direction VALID (i3) | constructor + i3 |
| §5.1 Trotter's theorems | — (missed) | — | S1 | hostile's reading of Trotter |
| §5.2, (FPL_C) for Trotter's set † | — | — | S1 ("consequences") | hostile |
| §5.3 Table 1 | §6.4 | R2 evidence (846 + 8 sets, `code_blind_A`) | §3 (134 sets), m4 | data of all three passes |
| §5.4 KLS | §3.5, §6.5 | — | VALID (i4), m9 label | constructor's numbers, hostile's reruns |
| Theorem C(a) | Prop. 4.1 | R3 reconstructed | VALID | blind (integration by parts, then truncation) |
| Theorem C(b) † | Remark 2.1(ii), §4.2 | — | VALID WITH FIXES (m1) | hostile m1 |
| Theorem C(c) | Prop. 4.3 | R4 reconstructed | VALID | blind |
| §6 cross-polytope (heuristic) | §4.4 | — | m10 | constructor, labelled heuristic |
| Theorem D(a), (b) | Props. 5.1, 5.2 | R5 (a), (b) proved; slab fraction ≥ 0.8165 ∗ | VALID | blind |
| Theorem D(c) † | §5.3 | — | VALID WITH FIXES (m6) | hostile m6 |
| Remark 7.1 † | §5.2 (level-set formula) | — | VALID WITH FIXES (m5) | hostile m5 |
| Conjecture 1.3, §7.1 | Conj. 5.4, §5.4, §6.1, §6.2 | — | m9 ("every tested family") | constructor's data; R_t at exact t ‡ |
| Theorem E(a) | Lemma 7.2 | R6 reconstructed | VALID | blind |
| Remark 8.1 † | asides after Lemma 7.2 | — | m7 (thresholds corrected) | hostile m7 |
| Theorem E(b) | Prop. 7.3 | R7 reconstructed; redundant term; bounds 1+(n−2)λ ≤ κ_n ≤ e^{(n−2)(λ+λ²)} ∗ | VALID (m8) | Newton/superposition as constructor; size of κ_n blind |
| c_2 expansion, maximizer † | — | — | m8 (optional), `check_constants` | hostile |
| §8 n = 1, 2; p ≤ n/(n−2) | §7.1, §7.4 | — | VALID (citations checked) | constructor (only the trivial direction of §7.4 kept) |
| Problem 9.1 (Trotter's set) | — | — | S1 fix 4 | — |

## Hostile-audit fixes (`audit_hostile_A.md`)

| fix | where in the paper | done |
|---|---|---|
| S1 fix 1: reduction "boundary-touching tilings ⟹ sharp level-set inequality" KNOWN IN SUBSTANCE (Bennett–Sharpley, as recorded by Trotter §4); fractional relaxation, voxel reduction with C, proof, LP NEW AS FAR AS WE CAN TELL | §1.3 after Theorem B; §1.4 credits; §5.1 | yes |
| S1 fix 2: (PL) false (Trotter Thm 3, Thm 6); true for simply connected and annular planar sets (Thms 1, 2) and for boxes (Thms 4, 5) | §5.1 bullets and closing sentence; abstract | yes |
| S1 fix 3: evidence far smaller than Trotter's counterexamples, evidence only at tested scales | §5.3 after Table 1; abstract ("no counterexample among more than 1400 tested sets"); §1.3 ("survived every test we made, at the scales tested") | yes |
| S1 fix 4: missing lemma stated as (FPL_{n,1}); why the fractional version can survive; test FPL on Trotter's set | Problem 1.2; §5.2; Problem 9.1 | yes |
| S1 fix 5: "[known failure] exact tilings" | §5.1 last paragraph ("the tiling version of (FPL_{n,1}) … is false for every n ≥ 2") | yes |
| m1: truncation argument for functions of fewer variables | proof of Theorem C(b) (§3), lower bound, upper bound, density | yes |
| m2: one name for the approximate statement | Definition 1.1 only; exact fractional partitions and tilings described as special cases after it | yes |
| m3: "polyominoes" overclaim | not used; Trotter Thms 1–2 stated instead | yes (via S1 fix 2) |
| m4: MILP exactness verified only on a sample | §1.4 ("exact certificates only where checked in exact arithmetic"); Table 1 ("floating-point solver output"; "7 partitions … checked in exact integer arithmetic") | yes (refined in Revision 1: F7, R13, R14) |
| m5: slab level-set formula labelled, limit argument | Remark 7.1 † with D_t, sandwich, dominated convergence, weak (1,1) | yes |
| m6: ball-indicator justification (annuli) | proof of Theorem D(c) | yes |
| m7: thresholds | Remark 8.1: λ > 1 − (2+o(1))/(np(p−1)B(n)); 2(1−1/p)^{1/(np)} − 1 = 1 − (2/(np))log(p/(p−1)) + O(n^{−2}) | yes |
| m8: redundant second term; c_2 | Theorem E(b) defines κ_n by the single max; c_2 and maximizer after the proof † | yes |
| m9: numerics labels | Table 2 R_t at exact t = 1/2, 1/10 (recomputed ‡); "every family we tested"; §5.4 "numerical lower bounds up to the quadrature of the level-set area" | yes |
| m10: cross-polytope heuristic | §6 after Theorem C(c) ("a law-of-large-numbers heuristic … Monte Carlo check") | yes |
| m11: unlabelled IJN-type sentence in §10 | not used in the paper | n/a |
| i1: Lemma 3.1 needs less | not used (Lemma 2.2 kept in the standard form) | n/a |
| i2: (FPL_{n,B(n)}) unconditional, useless for the constant | Remark 4.1 † | yes |
| i3: duality, easy direction | Remark 4.2 †, proof of the easy direction written out | yes |
| i4: KLS example confirmed | §1.2 (f, Q_0, A = 7/8 stated), §5.4 | yes |

Blind-reconstruction items adopted: |∂{Mf>t}| = 0 for all but countably many t (F3) and the outer-approximation proof of
Theorem B(i); κ_n without the redundant term (n/2)λ^{n−2}; the explicit bounds 1 + (n−2)λ ≤ κ_n(λ) ≤ e^{(n−2)(λ+λ²)} for
λ ≤ 1/6 and the 2n²λ² error for λ ≤ min{1/6, 1/(2n)} = 1/(2n) ∗ (written λ ≤ 1/(2n) since Revision 1, O3); the slab-fraction remark (≥ 0.8165 for n ≤ 200) ∗; the FPL evidence
of `code_blind_A` (846 planar and 8 spatial sets, 3 integral partitions) in Table 1.

## Item table

Marks in the paper: † = checked by the hostile audit only; ∗ = checked by the blind reconstruction only; ‡ = new in the paper
(neither pass saw it); unmarked = established by both passes. Numerical statements are evidence only.

| item | status |
|---|---|
| Theorems A, B(i)–(ii) with (FPL_{1,1}), C(a), C(c), D(a), D(b), E(a), E(b) (pointwise bound κ_n and ε* ≤ κ_n − 1); Lemmas 2.1, 2.2 | **both** |
| Theorem B(iii), Theorem C(b), Theorem D(c), Remarks 2.3, 4.1, 4.2 (heuristic), 7.1, 8.1; (FPL_C) for Trotter's set with C = 1 + ε²/|V|; c_2 expansion and maximizer | **hostile-only** † |
| Size of κ_n (1 + (n−2)λ ≤ κ_n ≤ e^{(n−2)(λ+λ²)}, 2n²λ² error); slab fraction ≥ 0.8165 | **blind-only** ∗ |
| R_{1/2}, R_{1/10} at exact t (Table 2, `ball_indicator_exact_t.py`) | **new in the paper** ‡ |
| Heuristic limiting radius √(1+(1+√(1−q))²/q) and limiting rates 1.612, 1.540, 1.466 of R_p(1_B)^{1/n} (§7.1, from audit 1 F10, recomputed in `ball_rates.py`) | **new in the paper** ‡ (Revision 1) |
| Conjecture 1.3, Problems 1.2, 9.1, §9 | open |

## Flagged items for the auditors

These are the version 1 flags; the paper audits resolved them (Trotter checked against his text: F1–F4, R1–R2; LP
exactness: F7, R13–R14), and Revision 1 applies their fixes (see the fix table above).

1. **Trotter and Bennett–Sharpley not seen by the writer.** §5.1 (statements of Trotter's Theorems 1–6, the Theorem 3 set, the
   Theorem 6 construction, the octahedron remark, and the quoted sentence from Trotter's §4) is taken from the hostile audit's
   reading of Trotter's paper (S1). Please check against Trotter's text. The Bennett–Sharpley reference is cited as in Trotter
   and marked "not seen by us" in the bibliography; the paper says we do not know which maximal inequality they had in mind.
2. **Bibliography.** Verified online (DOI registry or arXiv metadata) during writing: Trotter (Ann. NY Acad. Sci. 440 (1985),
   304–322, so the page range is 304–322), Renaud (Bull. Austral. Math. Soc. 34 (1986), no. 2, 225–232), Füredi–Loeb (Proc. AMS
   121 (1994), no. 4, 1063–1073), KLS (Proc. AMS 133 (2005), no. 5, 1437–1440), Ivanisvili–Zbarsky (C. R. Math. 357 (2019),
   no. 4, 339–344), Zbarsky (J. Geom. Anal. 31 (2021), no. 1, 817–824), Pérez Lázaro (JMAA 486 (2020), no. 2, 123928), titles of
   the arXiv preprints 1807.04399, 1908.08487, 1908.08425, 2210.00526, math/0308211, 2601.19272. Lerner 2010, Lerner 2026,
   Riesz, Pan–Dong as in `paper/maximal-lower-bound/main.tex`. **Not verified:** the title of Bergh–Burenkov–Persson (journal,
   volume and pages from the target notes; title from memory; the DOI registry has no record of the volume).
3. **‡ computation.** Table 2's R_{1/2}, R_{1/10} were recomputed at exactly t = 1/2, 1/10 (`ball_indicator_exact_t.py`, using the
   constructor's `R_of_t`), replacing the constructor's grid values at t = 0.5048, 0.1024 (m9). They are lower bounds up to the
   search tolerance; at n = 1 they reproduce the exact values 3 and 19. Rerun in `/tmp/umd-work` reproduced the stored output
   byte for byte.
4. **Exactness of the LP/MILP data.** The constructor's MILP partitions are floating-point solver outputs (m4); 7 partitions were
   checked in exact integer arithmetic by the hostile. The blind's certificates were re-checked with admissibility exact and
   coverage and cost in floating point. Table 1 says this.
5. **Writer's sentences not in either pass** (elementary, unmarked; please check): the remark after Theorem C(a) that equality
   in reverse Hardy for g = 1_{[0,1]} limits the comparison with centred bodies to p/(p−1); the equality case of the kernel
   bound in §8 (|c| = s < 1, x = c + λc/|c|); "Trotter's theorems say nothing about exact fractional partitions" (§5.1); the
   description of the three LP formulations (cubes in V for the original and hostile runs, all lattice squares of a padded grid
   for the blind) and τ(V) in §5.3; "largest sets tested: side 64 in the plane, 13 in ℝ³, 8 in ℝ⁴" (from the hostile's table).
6. **§8, range p ≤ n/(n−2).** The constructor's §7.4 states an equivalence between uniformity in λ and the centered inequality;
   the paper keeps only the trivial direction ("would follow from") and the known range 1 + 1/((p−1)B(n)) > 2^{np}.
7. **Proof of Theorem A** follows the blind's slab-plus-caps estimate; the cap bound O(1 + log T + T^{n+1−np}) = o(T) was
   written out here from that sketch.
8. **Numerics are evidence only**; no numerical statement is used in a proof.

## Sources read

| file | md5 | use |
|---|---|---|
| `targets/uncentered-maximal-dimension/AUDIT.md` | `4040958a085b402b6ddc4ca5fcbd0b69` | coordinator's verdict |
| `targets/uncentered-maximal-dimension/NOTE.md` | `00d7bf4334379410f171b8c0689e8f2f` | question, interpretation, known results |
| `targets/uncentered-maximal-dimension/constructor_A.md` | `dd8e6c155cebfc920ccb5ad54bb80080` | results, proofs, numerics |
| `targets/uncentered-maximal-dimension/audit_hostile_A.md` | `109565ebd75f6bda7a4e93e1ea01b25d` | S1, m1–m11, i1–i4, Trotter, FPL attack |
| `targets/uncentered-maximal-dimension/blind_reconstruction_A.md` | `cfe05df57f7c1af1e6ca702c4e24decb` | R1–R7 proofs, FPL evidence |
| `targets/uncentered-maximal-dimension/blind_statements_A.md` | `05813ce6bdf310863734327014095426` | R1–R7 statements |
| `paper/maximal-lower-bound/main.tex` (N024) | `a0eaa2dd77b6a217892f3ca617d80e40` | Theorem 1.1, Theorem 1.2, Problem 6.2, bibliography |
| `data/src/P107/main.tex` (IJN source) | `74a8593051b2bff86a07d090f2fbb388` | verbatim quote (line 208), Füredi–Loeb remark, numbering |
| `problems/N029-the-true-dependence-of-a-n-p-1-on-the-dimension/problem.tex` | `5556c7143653d43ee91117e87c8a9b9f` | problem statement |
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` | writer rules |
| `paper/heat-smoothing-real/main.tex` | `4309da2201f54557b8a723c7a3421dbd` | format template (preamble, marks, structure) |
| `paper/heat-smoothing-real/STATUS.md`, `paper/bergman-angular-mass/STATUS.md` | — | STATUS format |
| `targets/uncentered-maximal-dimension/code_A/`, `code_blind_A/`, `code_hostile_A/` | per file below | copied into `code/` |

## Code checksums (`code/`, md5) and origin

Origin: [C] constructor (`code_A/`), [B] blind (`code_blind_A/`), [H] hostile (`code_hostile_A/`, `.out` renamed to `.txt`),
[W] written for this paper. All files are byte-identical to their originals except those marked "changed":
- 5 hostile scripts (`fpl_adversarial.py`, `fpl_deep.py`, `rerun_fpl.py`, `trotter_test.py`, `verify_partitions.py`): the line
  `sys.path.insert(0, os.path.join(HERE, "..", "code_A"))` became `sys.path.insert(0, HERE)`, since the constructor's
  `fpl_lp_nd.py`, `fpl_lp_2d.py` now sit in the same directory (import checked);
- 7 hostile scripts (`check_constants.py`, `fpl_adversarial.py`, `fpl_deep.py`, `kls_check.py`, `kls_check_refined.py`,
  `trotter_test.py`, `verify_partitions.py`): docstring mentions `*.out` → `*.txt` (one each);
- `README_code_A.md` (= `code_A/README.md`): "Section numbers refer to `../constructor_A.md`" now names
  `targets/uncentered-maximal-dimension/constructor_A.md`.

| file | md5 | origin |
|---|---|---|
| `README_code_A.md` | `6f55ffd4fb6c9ba687aca75436c5f502` | [C] changed |
| `ball_common.py` | `ad55ed3cf43e1ea9d30b1659736f0541` | [C] |
| `ball_indicator.py` | `0b84435087885385200469f58d0bd492` | [C] |
| `ball_indicator.json` | `5265e94cf8457ae65a08bfce01e368aa` | [C] |
| `ball_indicator_stdout.txt` | `438f6f3f06b01e7358242d0f6b27a6ec` | [C] |
| `ball_indicator_exact_t.py` | `e4717b5d62c546106a134db98152c4cf` | [W] ‡ |
| `ball_indicator_exact_t.txt` | `d98ea5803eeb721a7659782b31e28ca0` | [W] ‡ |
| `ball_indicator_gl.py` | `37306ef75fe429bdc7ca6c13bde856c1` | [W] Revision 1 (O1) |
| `ball_indicator_gl.txt` | `483287e857bc52e1a8763ab8358d4c81` | [W] Revision 1 (O1) |
| `ball_rates.py` | `4bbccfd8d3eac2fe4798d2520c0c61ac` | [W] Revision 1 (F10) ‡ |
| `ball_rates.txt` | `eb4829be8759b58a4b448d2777243efc` | [W] Revision 1 (F10) ‡ |
| `ball_slab_gl.py` | `c0227520ef5478f0dacd17fda07d70db` | [W] Revision 1 (F9, F11) |
| `ball_slab_gl.txt` | `42cbba5f6610b94d70e6e18b57e38012` | [W] Revision 1 (F9, F11) |
| `ball_slab.py` | `759f327a5457288091e81286957a9131` | [C] |
| `ball_slab.json` | `d55e8e6072cf6f75790996e5d893f8f6` | [C] |
| `ball_slab_stdout.txt` | `31006d5e4042d8fff44bdaadfee9f71e` | [C] |
| `check_lens.py` | `d2776f3682ed4a1dabe0ba0b5987be19` | [C] |
| `check_lens.json` | `640a9a43b601385e968b2f2bfcc90a6d` | [C] |
| `crosspolytope_cube.py` | `a13d10192699810e05e9414c7bdbd7b4` | [C] |
| `crosspolytope_cube.json` | `3f34f403223277dee084da761e6ce139` | [C] |
| `cube_products.py` | `451512b505e8387dcb5a0831cae17cca` | [C] |
| `cube_products.json` | `c38a54f268fc19515e16503acf9d569d` | [C] |
| `fpl_lp_2d.py` | `7720dea287c1080e36ab224b885dac99` | [C] |
| `fpl_lp_2d.json` | `f93b8273835d769ce00e0c2df5a4cd87` | [C] |
| `fpl_lp_2d_stdout.txt` | `9c6eca26112bdbe66084ff695c08ecd5` | [C] |
| `fpl_lp_nd.py` | `4df32459fd3e7d9a22de9bc38e759ff5` | [C] |
| `fpl_lp_nd.json` | `f6754930c8e35e562c11a0ab07f16dd4` | [C] |
| `fpl_lp_nd_stdout.txt` | `c65178faadb86b0dcea982423247d35f` | [C] |
| `kls_local_vs_global.py` | `7e9481261fa68ca2ec0b2b55c4581bb9` | [C] |
| `kls_local_vs_global.json` | `806d30a1be2165df787b744dac19ffe6` | [C] |
| `kls_local_vs_global_stdout.txt` | `bb195bf0dfe42c6b84285558ddab596f` | [C] |
| `lambda_newton.py` | `f34bb7639a05fd1fcfe3a72db137fe80` | [C] |
| `lambda_newton.json` | `b95b6c53fecf8027ebf9194758aac773` | [C] |
| `const_checks.py` | `2bdc7f18a063f6d0a52f30911efba7b7` | [B] |
| `const_checks.txt` | `af3c7c446df7e17191dab7f1865a2274` | [B] |
| `fpl3d.py` | `013a8f0f45d8bff49eaa59836fcb32d5` | [B] |
| `fpl3d.txt` | `8732af96e5055156457723352d6c2d26` | [B] |
| `fpl_lp.py` | `cfd6dc24606ca703c7f1e435df3a00a8` | [B] |
| `milp_integral.py` | `33f90406af5f3da4202cc0fe8a556154` | [B] |
| `milp_integral.txt` | `56ec520b474a89ec4e99aa4689377f65` | [B] |
| `run_fpl.py` | `6dc9d3dcde351986bfebc4f03eee41d9` | [B] |
| `run_fpl.txt` | `8af1e013401d4a37f9b0bc883a978f89` | [B] |
| `run_fpl2.py` | `9a041b5a275826e99ee49595ba69165b` | [B] |
| `run_fpl2.txt` | `782df81bb17f241d050631ff74e85d20` | [B] |
| `run_fpl3.py` | `4c59d9cec2445855f5c3a74666f83848` | [B] |
| `run_fpl3.txt` | `e3952df194457265365d26a408b5ddf2` | [B] |
| `run_fpl4.py` | `832bb142e12518f28078587e64e4aff2` | [B] |
| `run_fpl4.txt` | `5b30b6f4901d42069c7ced85ec831126` | [B] |
| `run_fpl5.py` | `3b798d273dd76ed9b3c504af14360fc6` | [B] |
| `run_fpl5.txt` | `0ea1fea313856a8a867ce922b09bb508` | [B] |
| `search_fpl.py` | `0e1a88bda1b76fbcbc186b03de823761` | [B] |
| `search_fpl_seed0.txt` | `2748ce11322ac1eb2ff6b6dc2e57bcd9` | [B] |
| `check_constants.py` | `d7ea4616bbd4a27e3e025c681d02430a` | [H] changed (docstring) |
| `check_constants.json` | `fe36b29fdff7914480aa2c209df15ac7` | [H] |
| `check_constants.txt` | `b4b798c18c55ebe9c5e7c98da0e30a3b` | [H] (was `.out`) |
| `fpl_adversarial.py` | `6acf425a14e6b7f5c338061180ece47a` | [H] changed (import path, docstring) |
| `fpl_adversarial.json` | `1e373f88bb2a15635c6a4867f340fb5a` | [H] |
| `fpl_adversarial.txt` | `16eca1244a7477e6d00e5e0ffe502d32` | [H] (was `.out`) |
| `fpl_deep.py` | `9bb075949328c3ebcfcbbba1f6b2fb3f` | [H] changed (import path, docstring) |
| `fpl_deep.json` | `439f1b08b05d0ecf8a25a5978749ef17` | [H] |
| `fpl_deep.txt` | `1a02bc3f13b565ea64fc4b77b8ecdccc` | [H] (was `.out`) |
| `kls_check.py` | `c340b9d764804b561952223018d89800` | [H] changed (docstring) |
| `kls_check.json` | `6370d95c8ad2fbcd71d28fb5759939f0` | [H] |
| `kls_check.txt` | `d4c647d00a4b2901d7e7c1941941086d` | [H] (was `.out`) |
| `kls_check_refined.py` | `a1c24b8a5e67142aff745195f289e783` | [H] changed (docstring) |
| `kls_check_refined.txt` | `27d0927e23cd456db609af5b2b8c39e0` | [H] (was `.out`) |
| `rerun_fpl.py` | `353f4e75ed593130199f373ffeea1854` | [H] changed (import path) |
| `rerun_fpl.json` | `9c4724e4ea58109a7c0eaab38e311f9c` | [H] |
| `rerun_fpl.txt` | `45a9b5b12a683e755f8ad47a58f9b233` | [H] (was `.out`) |
| `trotter_test.py` | `59c70807fd60ef57af87861fdc646618` | [H] changed (import path, docstring) |
| `trotter_test.json` | `95ceffb4da79ce387a3fc3548c154bf7` | [H] |
| `trotter_test.txt` | `3bf807fb85b1e119d882ed978f88c408` | [H] (was `.out`) |
| `trotter_test_lp64.txt` | `3918d909034ef30867297981594308c9` | [H] (was `.out`) |
| `verify_partitions.py` | `51dfa9f0d8d769e0b81cb0626135ff8f` | [H] changed (import path, docstring) |
| `verify_partitions.json` | `58ff05332d72ac6b7f78130b1cf8c605` | [H] |
| `verify_partitions.txt` | `fb10ade054baa08d3909ba91218d92ff` | [H] (was `.out`) |
