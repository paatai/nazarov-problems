Curated by Paata Ivanisvili

**30 December 2026, 15:17 PT: one reference; the paper stays FINAL.** Section 8, note of 21 December 2026: in place of "will be given elsewhere" the note now names the companion paper `smooth-backward-nonuniqueness` (final), Theorem 1.1. Checked there: Theorem 1.1 with M_l = (l!)^s, s > 1, is the statement of the note (same operator, bound, solutions and extinction time). The negative answer to Problem 6.3 follows from it by Proposition 6.4(i), as the new sentence says. New reference [11]; the old references [11] to [27] are now [12] to [28]. No theorem, proof or number of a statement changed. `main.tex` md5 `480abfcabcdc55536c95e81af113d760` (before: `4f55b7e20bec36239d92087c3ebafb71`), `main.pdf` md5 `445b14c61896eb36e5b11317da1b0801` (changes with every build), 27 pages (before: 26; the old last page was full).

# Status — paper/smooth-backward-uniqueness

`main.tex` and `main.pdf` are now **version 2** (26 pp.); see the part "Version 2" at the end of this file. Everything before that
part is the unchanged record of version 1 (FINAL, 16 pp.; commit 724d6d11). In that record, "version 2" means the revision made
after the first two paper audits, and the md5 values listed there predate the author-line change of commit 724d6d11.

- Target: targets/smooth-backward-uniqueness (P134-Q2). Problem quoted verbatim from Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022)
  729–752, arXiv:2203.14862, §5 (source lines 1785–1786). The results were verified (hostile audit and blind reconstruction;
  targets/smooth-backward-uniqueness/AUDIT.md).
- Paper: "Analyticity in time and backward uniqueness for a degenerate evolution equation", author line "Curated by Paata Ivanisvili", **16 pages**
  (version 2, revised after the two paper audits, 2026-12-06; version 1 had 15 pages). The companion paper paper/backward-uniqueness
  is cited as a companion preprint.
- Contents of this directory:
  - main.tex (md5 0889e701ab1c2731b65bf4085c5af603, 677 lines), main.pdf (md5 65124772bad531376d4419b53af88080, 16 pages);
    pdflatex, three runs; no warnings, overfull or underfull boxes, or undefined references; latexmk -c run;
  - code/check_constants.py (mpmath): checks every numerical constant in the proof of Theorem A (Lemmas 3.1–3.3, Sections 3.3–3.5),
    in Corollary C, and in the sharpness Remark 3.4;
  - code/check_constants_output.txt: its output, ending with "All checks passed." (re-run after the revisions; identical);
  - AUDIT_paper_1.md, AUDIT_paper_2.md: the two paper audits; REVISIONS.md: each audit item, the exact change, new line numbers, md5s.
- Results:
  - Theorem A: bounded weak solutions are real-analytic in time when the nonlinearity satisfies the hypotheses (1.2) of NZ and Cauchy
    estimates on a closed ball containing the values; ‖x^(k)(t)‖ ≤ C k! Q^k t^(−k), with Q explicit and independent of A, for every
    bounded self-adjoint A (indefinite or non-injective); radius of analyticity t/(4Q); optimal up to C^k k^O(1) (Remark 3.4).
    For linear G and injective A, the qualitative analyticity also follows from Agmon–Nirenberg (CPAM 1963, Ch. IV, Thm 4.4), as
    the paper now says.
  - Corollaries B and B′: backward uniqueness, also with Cauchy estimates only on a ball containing the common tail.
  - Corollary C: NZ's abstract bilinear model G(x) = B(x, x), B not necessarily symmetric, for solutions with ess sup ‖x_i‖ < 1/(48‖B‖);
    Remark 4.2 gives uniqueness on (T, ∞) for solutions that are this small only for t > T. The reduction from the Boltzmann equation
    is NZ's (§4 there), used as stated.
  - Theorem L: linear G = L with ‖L‖ < 1, every bounded self-adjoint A, all weak L²_loc solutions (no boundedness assumed). Presented
    as an application of the Fourier–Laplace transform method of Lyubič (Dokl. 1960) and Agmon–Nirenberg (CPAM 1963, Ch. I §1,
    Thm 1.1); for injective A it is deduced from their theorem via v = Ae. Known special cases credited: L = 0 (NZ §3), A with
    closed range or A ≤ 0 (companion Thm 1.3(a),(b)), A ≥ 0 injective (companion Thm 1.3(c)).
  - Section 6: structure of smooth counterexamples (Proposition 6.1: flat extinction, no Cauchy estimates on balls containing the tail,
    C^∞ coupling), Remark 6.2 (all solutions of the companion's Theorem 1.2 vanish only to finite order, so no G satisfying (1.2)
    admits them), the open linear Problem 6.3, Proposition 6.4 (Problem 6.3 implies the Question; in any counterexample to
    Problem 6.3 the coupling is non-constant on every interval ending at the extinction time), Remark 6.5.
  - Section 7: open problems.
- Not claimed: the Question (P134-Q2) for general smooth G is stated to be open. No improvement of the constant 48 is claimed (it is
  "not optimized"). Statements for 1/4 < γ < 1 are confined to Remark 3.6 and rest on NZ Remark 1.2, which is only a sketch.
  Novelty: Theorem A and Corollaries B, B′, C "as far as we can tell"; the novelty of the paper rests on these. Theorem L is new,
  if at all, only in the generality stated.
- Names: the mandated acknowledgment is the last line before the bibliography; no other names of companies, labs or software agents
  appear in the paper, the PDF metadata, or the code (publisher names appear only in bibliography entries).
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 07:25 PT; 4 required items: NZ's bounded-derivative hypothesis in the abstract;
  l. 80 claim about the companion paper's nonlinearities; credits for Theorem L: companion Thm 1.3(a),(b), Lyubič 1960,
  Agmon–Nirenberg 1963, novelty toned down).
- Paper audit 2: PASS WITH MINOR REVISIONS (1 required item: the case M = 0 in the proof of Lemma 5.1; optional: footnote on NZ's
  "for all k", citation [Z1], Pazy's publisher).
- Revisions: all required items of both audits and all optional items except audit 1 O1 (the source-line locator of the quotation,
  kept because the brief specifies it) are applied; see REVISIONS.md. No statement was changed; the only change to a proof is
  Lemma 5.1 (M + η, η → 0).
- (History) Status: **revisions applied, awaiting confirmation by both auditors**.
- Paper audit 2 re-review: **PASS** (2026-12-06 08:23 PT). Paper audit 1 re-review: **PASS** (2026-12-06 08:30 PT; Agmon–Nirenberg locators confirmed: [AN1, Thm 1.1] and Ch. IV, Thm 4.4).
- Status: **FINAL** (passed two independent paper audits).

# Version 2

- Files (**version 2, revision 1**): `main.tex` md5 357506b7dde78f040d73054646a4f2bc (1070 lines); `main.pdf` md5
  13b6e42ebec0232179fd6956002371d5; **26 pp.** Version 2 as audited (commit c4d1b191): `main.tex` md5
  c6982b9c697db2234a233a57862efd14 (1070 lines), `main.pdf` md5 c382699ebc7bb7ba7da59c8a4b88d631, 26 pp. Version 1: 677 lines,
  16 pp. Revision 1 is described in "Version 2, revision 1" below and in `REVISIONS.md`.
- Build (done this way for version 2 and again for revision 1): four pdflatex passes (`nice -n 10`) in a fresh /tmp directory, with only `main.pdf` copied back. There are no warnings, no
  undefined references or citations, no over- or underfull boxes and no rerun request, and there are no auxiliary files in the paper
  directory. `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty. The title, the author line
  (`\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) and the mandated acknowledgment line are unchanged. A grep over `main.tex`,
  the PDF text, `STATUS.md`, `code/check_v2.py` and `code/check_v2_output.txt` for names of companies, labs, products or software
  agents and for e-mail addresses finds only the mandated acknowledgment line. Publisher names occur only in bibliography entries
  (new: one, in [Ru]).
- Sources: `targets/smooth-backward-uniqueness/AUDIT.md`, parts "Second pass" and "Coordinator's verdict, second pass" (2026-12-08
  13:12 PT), followed as stated there; `constructor_B.md` (md5 a45e60b8f0580a344c5169ecf099725f), `audit_hostile_B.md` (md5
  f594a2a64582c3dcb286863c017cdabb), `blind_reconstruction_B.md` (md5 bdf610c329b209a99bdc621361ddfad3). Third-party texts (the
  arXiv sources of [Ra], [RS1], [RS2]) were read in /tmp only.
- Answer: still **PARTIAL; the Question is open** for general C^∞ nonlinearities (N181 stays PARTIAL, as in the coordinator's
  verdict). Version 2 adds time regularity and backward uniqueness for nonlinearities with ‖D^l𝒢‖ ≤ C M_l ρ^(−l), where M_0 = 1 and
  M_l/l! is log-convex, the uniqueness when the Denjoy–Carleman class C{M} is quasi-analytic. Open, as stated in the abstract, §1.3
  and §8: backward uniqueness for every log-convex M with C{M} quasi-analytic, and the C^∞ case. Our backward uniqueness results
  do not apply to the sequence M♯ of Example 7.17, even after domination, although Theorem A_M does apply to it after domination
  by (l!)². Since revision 1, §1.3 and §8 ask the question for Theorem A_M only for log-convex M with M_1 = 1 and M_l ≥ c^l l!
  (audit 1 R1 and R2).

## Version 2: what changed and where
Line numbers refer to version 2 of `main.tex`; they are unchanged in revision 1, which added or removed no lines. This list
compares the first draft of version 2 with version 1. The wording changes of revision 1 are listed in "Version 2, revision 1" below.
- Preamble (l. 17): an `example` environment. MSC (l. 41): 26E10 added. Keywords (l. 42): "quasi-analytic classes, Denjoy–Carleman
  classes" added.
- Abstract (l. 45): a sentence on Theorem A_M and Corollary B_M, with the example l!(log(l+e))^l. The sentence on what is open now
  also names general log-convex sequences with quasi-analytic class ("we give such a sequence to which our results do not extend").
  The sentence on counterexamples now also excludes "bounds of the above type for a quasi-analytic class" (Proposition 7.10).
- §1.1, last paragraph (l. 81): both obstructions are now removed also "for nonlinearities in quasi-analytic Denjoy–Carleman classes
  C{M} with (M_l/l!) log-convex".
- New §1.3 "Quasi-analytic nonlinearities" (l. 147–173): definitions (log-convex, strongly log-convex, C{M}, quasi-analyticity, the
  Denjoy–Carleman theorem); Theorem A_M with (1.7)–(1.9); remarks (the case l!, the normalization M_1 = 1, no quasi-analyticity used,
  the Gevrey consequence); Corollary B_M; the examples; a paragraph on credits and on the limitation M♯.
- §1.4 "Smooth counterexamples" (l. 176): the clause on (1.7) and Proposition 7.10.
- §1.5 "Ideas of the proofs" (l. 181): a paragraph on Theorem A_M and Corollary B_M.
- §1.6 "Related work" (l. 188–192): "from analyticity, or quasi-analyticity, in time"; a new paragraph "Quasi-analytic classes"
  (credits, the case A = I); "Novelty" now includes Theorem A_M, Corollary B_M, Lemma 7.2, Corollaries 7.8–7.9 and Lemma 7.19.
- Organization (l. 197): Section 7.
- Remark 6.5(d) (l. 628): "Corollaries B and B_M", "or (1.7) with C{M} quasi-analytic".
- New Section 7 "Quasi-analytic nonlinearities" (l. 631–974): §7.1 weight sequences (Lemmas 7.1, 7.2); §7.2 proof of Theorem A_M
  (Lemmas 7.3, 7.4, the steps k = 2 and k ≥ 3, (7.1)–(7.3), Remark 7.5); §7.3 backward uniqueness (Lemma 7.6, Remark 7.7, proof of
  Corollary B_M, Corollaries 7.8, 7.9, Proposition 7.10); §7.4 examples (Examples 7.11, 7.12, Remark 7.13, Proposition 7.14,
  Remark 7.15); §7.5 a limitation of the method (Proposition 7.16, Example 7.17, Remark 7.18, Lemma 7.19, Remark 7.20).
- Section 8 "Open problems" (l. 976–983): "General smooth nonlinearities" now lists Corollaries B_M and 7.8; the paragraph
  "Quasi-analytic classes" is rewritten (log-convex M with quasi-analytic class, M♯, the doubling gap between Propositions 7.14 and
  7.16). The paragraphs "Intermediate regularity" and "Large solutions of the bilinear model" are unchanged.
- Bibliography: five new entries [De], [Ra], [RS1], [RS2], [Ru] (26 items).
- No theorem, lemma, proposition, corollary or proof of version 1 was changed; inside Sections 2–6 only Remark 6.5(d) changed.

## Version 2: numbering map
Checked against `main.aux`.
- Theorems A, L and Corollaries B, B′, C keep their letters; Theorem A_M and Corollary B_M are new lettered results in §1.3.
- Equations (1.1)–(1.6) are unchanged; (1.7) = (G_M), (1.8) = Q_M, (1.9) = the bounds of Theorem A_M are new.
- Subsections of §1: 1.1 and 1.2 unchanged; 1.3 is new; old 1.3 "Smooth counterexamples" → 1.4; old 1.4 "Ideas of the proofs" →
  1.5; old 1.5 "Related work, novelty, and the range of γ" → 1.6.
- Sections 2–6 and all numbered items in them (Theorem 2.1 through Remark 6.5, equations (2.1)–(5.4)) are unchanged.
- Section 7 is new; old Section 7 "Open problems" → Section 8.
- Bibliography numbers: [1]–[4] unchanged; [5] = [De] (new); old [5]–[19] → [6]–[20]; [21]–[24] = [Ra], [RS1], [RS2], [Ru] (new);
  old [20] [SS] → [25]; old [21] [Z1] → [26].

## Version 2: new results (§1.3 and Section 7)
Numbering as in the compiled paper. "Verified" means the coordinator's verified list (hostile audit B and blind reconstruction B):
Theorem A_M with Lemma W, Corollary B_M, and the class l!(log(l+e))^l. "Hostile only" items are those that the coordinator lists as
hostile only and the other items that only hostile audit B checked. "BEYOND" means text not in the double-verified sources as
written; every BEYOND item is flagged below.

| Item | Statement | Source | Status |
|---|---|---|---|
| Lemma 7.1 | Strongly log-convex M: log-convex; rescaling M^c_l = c^lM_l; for M_1 = 1, λ_k ≥ 1 nondecreasing, M_k ≥ k!, M_2 ≥ 2, N_k = (M_kM_{k+1})^{1/2} log-convex with N_k/k! nondecreasing and N_{k−1}/N_k ≥ M_k/M_{k+1} | constructor Lemma 2.1 | hostile (VALID); elementary, "compare [Ra, Lemma 2.3]" |
| Lemma 7.2 | (a) m_l∏m_{a_i} ≤ m_j; (b) m_l∏m_{a_i}∏_{i≠i*}λ_{a_i}^{1/2} ≤ m_2^{(l−1)/2}m_j; equality at a = (1,…,1) | constructor Lemma W (right side m_2^{l−1}); (b) as in blind Lemma C(3) | verified (Lemma W); the exponent (l−1)/2 is the blind's (BEYOND); proof complete in the paper (block decomposition, average of two bounds) |
| Theorem A_M | (1.9) with Q_M = 40 + 6400ζ²K²M_2(ε/ρ)²(1 + C/ρ)², M strongly log-convex, M_1 = 1, every bounded self-adjoint A; no quasi-analyticity used | constructor Theorem A_M (with 12800ζ²K²Λ², Λ = M_2/2); blind H1 (with this Q_M) | **verified**; the constant is the blind's. Since M_2 ≥ 2, 6400M_2 ≤ 3200M_2² = 12800Λ², so the paper's statement implies the constructor's |
| Lemmas 7.3, 7.4, steps k = 2, k ≥ 3 | remainder bound with η_M = 10θ_MC/ρ, θ_M = √M_2 ζεK/(ρ√Q_M); (Q1)–(Q4) | constructor Lemmas R_M, Q_M, §§3.3–3.4; blind §§2.4–2.7 | verified; written with the blind's constants ((Q4) via 6400ζ² > 43000 > 128·16/9) |
| (7.3), Remark 7.5(a) | t^k‖x^(k)(t)‖ ≤ εKQ_M^kN_k; bounds of C{M} on half-lines for derivation-closed M | constructor Proposition 4.1 | hostile (VALID); used in the verified Corollary B_M |
| Remark 7.5(b) | Gevrey M_l = (l!)^s, s > 1: ‖x^(k)(t)‖ ≤ εK(2^{s/2}Q_M/t)^k(k!)^s | constructor (E5), Remark 3(c) | hostile only |
| Remark 7.5(c) | γ ≤ 1/4 is used at the same three places as in Theorem A; Remark 3.6 applies | written for the paper | BEYOND (editorial) |
| Lemma 7.6 | identity theorem on (0, ∞) for t^k‖y^(k)(t)‖ ≤ CB^kN_k, N log-convex, N_0 = 1, N_k/k! nondecreasing, Σ N_{k−1}/N_k = ∞; via t = e^s and Stirling numbers | constructor Lemma 4.3 (t = t_1 + e^s); blind H2 (t = e^s) | verified; the t = e^s form is the blind's |
| Remark 7.7 | (a) for N_k = k! only the half-line special case of Lemma 4.1; (b) known in substance: [Ra, Theorem 3.6 and Remark 3.1] | hostile fix F3 and its observation | hostile; locators checked in the arXiv source |
| Corollary B_M | backward uniqueness for M strongly log-convex with Σ M_{l−1}/M_l = ∞; the normalization M_1 = 1 exempted in the statement | constructor Corollary B_M with fix F4; blind H2 | **verified** |
| Corollary 7.8 (B′_M) | local version, T_* finite and x_1 = x_2 on (T_*, ∞) | constructor | hostile only |
| Corollary 7.9 (C_M) | r_1 = min{r_0/2, (1/4 − ℓ_0)ρ²/(6C M_2)} | constructor | hostile only |
| Proposition 7.10 (P_M) | in a counterexample, no (1.7) on {‖z‖ ≤ r}, r > r_*; equivalently limsup_l (𝒟_l(r)/M_l)^{1/l} = ∞ (both directions proved) | constructor; fix F5 | hostile only |
| Example 7.11 | M_l = l!(log(l+e))^l: strongly log-convex; quasi-analytic (M_{l−1}/M_l ≥ 1/(e(l+e)log(l+e))); derivation-closed; M_1 = 1.3132…, M̂_2 = 2.7912…; strictly larger than the analytic class | constructor (E2) for p = 1; blind H3 | (a), (b), (d) **verified**; (c) hostile only. (e): the strict inclusion is verified (blind H3, by a Fourier series), but the paper proves it with Bang's construction (BEYOND) |
| Example 7.12 | Denjoy's sequences l!∏_{i≤p}(log_i(l+c_i))^l: strongly log-convex, derivation-closed, quasi-analytic; for β > 1, l!(log(l+e))^{βl} is strongly log-convex but not quasi-analytic | constructor (E2)–(E3) | p = 1 verified; p ≥ 2 and β > 1 hostile only |
| Remark 7.13 | domination M_l ≤ C_0B^lM′_l; l!(log l)^l and l!(log(l+c))^l are dominated | constructor (E4); fix F5 | hostile only |
| Proposition 7.14 | (i) G_{2k} ≤ DG_k and (ii) Σ 1/(kG_k) = ∞ ⇒ M̃_k = k!∏G_i is strongly log-convex, quasi-analytic, M_k ≤ D^{3k}M̃_k | constructor Proposition 5.1 | hostile only |
| Remark 7.15 | (a) almost increasing m_k^{1/k} and C{M} quasi-analytic ⇒ (ii); (b) the paraphrase of [RS2, Theorem 1], with its normalization 1 = m_0 ≤ m_1 and liminf m_k^{1/k} > 0 | constructor Remark 5.2; fix F2 | hostile only. The constructor's further citation [RS1, Thm 3.2] is not used |
| Proposition 7.16 | domination for l ≥ 1 ⇒ Σ 1/(kG_k) = ∞ | constructor Proposition 6.1 | hostile only |
| Example 7.17 | M♯ (k_n = 2^{2^n}): log-convex, quasi-analytic, derivation-closed, Σ 1/(kG_k) < ∞, m_k^{1/k} not almost increasing; not dominated | constructor Example 6.2 | **hostile only** |
| Remark 7.18 | [RS2, Theorem 1] applies to M♯: its Roumieu class is not stable under composition, inversion or solving ODEs, and not inverse-closed | constructor Remark 6.3 | hostile only (cited theorem; hypotheses checked) |
| Lemma 7.19 | for M♯, every weight μ with (A) and (B) admits a nonzero f vanishing on a half-line with sup|f^(k)| ≤ k!μ_k | constructor Lemma 6.4 | **hostile only** |
| Remark 7.20 | interpretation of Lemma 7.19 | constructor §6, "Interpretation [heuristic]" | heuristic; labelled as such in the paper |
| §8, "Quasi-analytic classes" | the open questions | constructor (O1)–(O3) | open |

## Version 2: credits
As in the coordinator's verdict and `audit_hostile_B.md`:
- New as far as we can tell (§1.6): Theorem A_M and Corollary B_M (on which, with Theorem A and Corollaries B, B′, C, the novelty of
  the paper rests), and Lemma 7.2, Corollaries 7.8–7.9 and Lemma 7.19. No work citing Nazarov–Zumbrun was found (constructor §0,
  hostile audit B §8).
- Known: Lemma 7.1 (elementary; "compare [Ra, Lemma 2.3]"); Lemma 7.6 (Remark 7.7(b): the local Denjoy–Carleman theorem [Ra,
  Theorem 3.6 and Remark 3.1]); the case A = I is classical ODE theory (§1.6, with [RS2, Theorem 1] and the comments after it).
- Terminology: "strongly log-convex" follows [Ra, §2.2], where it is introduced right after Definition 2.2 (fix F1).
- Lemma 7.2(a) follows from the proof of [RS1, Lemma 2.2(1)], which gives the constant max{m_1, 1}^j. The statement there only
  asserts the (FdB)-property with some constant, so the paper credits the proof, not the statement (§1.5, §1.6 and after Lemma 7.2).
- The stability of Denjoy–Carleman classes under composition for log-convex M_l/l! is classical ([RS1, Introduction]).
- Denjoy's sequences: [Ra, Example 3.10(2)] (with l^l in place of l! and δ = 1); their quasi-analyticity goes back to [De].
- The construction in Example 7.11(e) is Bang's, as presented in [Ra, Lemma 2.4].

## Version 2: items flagged for the version-2 paper audits
1. Theorem A_M is stated with the blind file's constant Q_M = 40 + 6400ζ²K²M_2(ε/ρ)²(1 + C/ρ)², which is at most the constructor's
   (hostile-audited) constant. Lemma 7.2(b) is stated with m_2^{(l−1)/2} (blind Lemma C(3)) instead of the constructor's m_2^{l−1};
   Lemma 7.3 uses this form. The proofs in the paper are complete; `code/check_v2.py` checks Lemma 7.2 exhaustively for j ≤ 15 and
   the chain of Lemma 7.3 at θ_M = 1/16 for j ≤ 14.
2. Lemma 7.6 uses t = e^s on (0, ∞) (blind H2), not the constructor's t = t_1 + e^s with a case split.
3. Example 7.11(e) uses Bang's construction [Ra, Lemma 2.4] and the nonlinearity 𝒢(z) = δ(g(⟨z, e_1⟩) − g(0))e_1, instead of the
   blind file's Fourier series. Its conclusion is stronger: (1.4) fails on every ball that contains 0, and every closed ball that contains
   the values of a bounded solution contains 0 (Lemma 2.2(a),(c)). Example 7.11(b) is the case p = 1 of the constructor's (E2).
4. Remark 7.7(b) cites [Ra, Theorem 3.6 and Remark 3.1]; the hostile audit's observation cites Theorem 3.6 and Definition 3.7.
   Remark 3.1 is the one that allows any point and any open connected neighbourhood (checked in the arXiv source, v2).
5. §1.6: the sentence on A = I, which cites [RS2, Theorem 1] and the comments after it (where Komatsu's theorem on ODEs and Roumieu's
   composition theorem are credited).
6. Remark 7.5(c) (the range of γ) is editorial; check the "same three places" claim against Remark 3.6.
7. Hostile-only items, as in the coordinator's verdict: Corollaries 7.8 (B′_M) and 7.9 (C_M), Proposition 7.10 (P_M), Example 7.17
   (M♯) with Lemma 7.19, and the Gevrey remark 7.5(b). The other items that only hostile audit B checked: Example 7.12 for p ≥ 2,
   the β > 1 remark, Remark 7.13, Proposition 7.14, Remark 7.15, Proposition 7.16 and Remark 7.18.
8. The limitation. The coordinator's phrase "the method provably fails for M♯" is rendered as two proved statements and one heuristic
   one: M♯ is not dominated by any strongly log-convex sequence with quasi-analytic class (Example 7.17 with Proposition 7.16), so
   Theorem A_M and Corollary B_M do not apply to it even after domination; for M♯, every weight with properties (A) and (B) defines a
   class without an identity theorem (Lemma 7.19); and the reading of (A) and (B) as what a term-by-term estimate of the Faà di Bruno
   sum needs is heuristic (Remark 7.20; constructor ledger B2-16). Check the abstract ("a sequence to which our results do not
   extend"), §1.3 and §8 for overclaiming. [Revision 1, audit 1 R2: "Theorem A_M ... do not apply to it even after domination"
   was wrong. Theorem A_M does not use quasi-analyticity, and it applies after domination by (l!)², since M♯_l ≤ 4^l(l!)². What
   fails for M♯ are Corollaries B_M, 7.8 and 7.9. The paper now says so in §1.3 and Example 7.17, and the abstract reads "our
   uniqueness results do not apply".]
9. §8: the formulations of the open questions (log-convex M with quasi-analytic class; whether bounded solutions are quasi-analytic
   in time for M = M♯, even for A = I; whether condition (ii) of Proposition 7.14 alone suffices for domination).
10. [De]: the pages 1329–1331 follow zbMATH (JFM 48.0295.01) and the table of contents of vol. 173 of the Comptes Rendus; the
    bibliography of [Ra] gives 1320–1322. Denjoy's note was not read; the attribution of the quasi-analyticity of these sequences
    to it follows [Ra] and the Encyclopedia of Mathematics (article "Quasi-analytic class"). [Version-2 audits: paper audit 1
    confirmed 1329–1331 in a scan of the volume, and paper audit 2 with zbMATH and the table of contents; the 1320–1322 of [Ra] is
    a slip there.]
11. [Ru]: the locators §19.6 (the classes C{M_n}), §19.8 (quasi-analyticity) and Theorem 19.11 (Denjoy–Carleman) could not be
    re-read; hostile audit B §4.2 confirms them from the auditor's reading and from secondary sources. The paper uses the theorem only
    for log-convex M with M_0 = 1. [Version-2 audits: paper audit 1 confirmed §19.6, Definition 19.8 and Theorem 19.11 in the 3rd
    edition. Paper audit 2 confirmed Theorem 19.11, and the convention of flatness at 0 through the proof of Theorem 19.10, from a
    scan of pp. 379–380, but did not see §19.6 itself.]
12. §7.1: the dictionary to the conventions of [RS1, RS2] (their weight is m; "log-convex" there = strongly log-convex here when
    m_0 = 1; "weakly log-convex" there = M log-convex here), checked in [RS1, §2.1] and [RS2, §1.1].

## Version 2: hostile-audit fixes (`audit_hostile_B.md` §7)
- F1 (terminology): §1.3 ("Following [Ra, §2.2], we call M strongly log-convex …") and §7.1 (the term is introduced right after
  Definition 2.2 of [Ra], for weight sequences, which in addition satisfy M_1 ≥ 1 and M_l^{1/l} → ∞). Applied; the locator was
  checked in the arXiv source of [Ra] (the term is in the paragraph after Definition 2.2, not in it).
- F2 (Rainer–Schindl paraphrase): Remark 7.15(b) states the standing normalization 1 = m_0 ≤ m_1 of [RS2], achieved by m_k → c^km_k,
  and the hypotheses M log-convex, M_0 = 1, liminf m_k^{1/k} > 0 and derivation-closedness; Remark 7.18 checks the same hypotheses
  for M♯. Applied.
- F3 (remark on lem:identity): Remark 7.7(a) is restricted to the half-line special case of Lemma 4.1 used in the proofs of
  Corollaries B and B′. Applied. The optional observation (local Denjoy–Carleman theorem) is Remark 7.7(b).
- F4 (Corollary B_M): the statement exempts the normalization M_1 = 1 ("each of which satisfies the hypotheses of Theorem A_M except
  the normalization M_1 = 1; that is, (1.7) holds on a closed ball that contains x_i(t) …"). Applied.
- F5 (cosmetic): Remark 7.13 says that domination for l ≥ 2 and for l ≥ 1 are equivalent after enlarging C_0, and proves
  log(l + c) ≤ max{1, log c} log(l + e); Proposition 7.10 proves both directions of "equivalently". Applied.

## Version 2: references
Twenty-six items; [De], [Ra], [RS1], [RS2] and [Ru] are new. DOIs are not printed in the bibliography (as in version 1).
- [De] A. Denjoy, *Sur les fonctions quasi-analytiques de variable réelle*, C. R. Acad. Sci. Paris 173 (1921), 1329–1331. No DOI;
  checked on zbMATH (JFM 48.0295.01) and against the table of contents of vol. 173 (p. 1329). See item 10 above.
- [Ra] A. Rainer, *Ultradifferentiable extension theorems: a survey*, Expo. Math. 40 (2022), no. 3, 679–757,
  doi:10.1016/j.exmath.2021.12.001 (Crossref: title, journal, volume, issue, pages); arXiv:2107.01061 (arXiv API: v2, with this DOI).
  Used: §2.2 with Definition 2.2, Lemma 2.3, Lemma 2.4, Theorem 3.6, Remark 3.1, Example 3.10(2); numbering checked in the arXiv
  source (v2).
- [RS1] A. Rainer and G. Schindl, *Composition in ultradifferentiable classes*, Studia Math. 224 (2014), no. 2, 97–131,
  doi:10.4064/sm224-2-1 (Crossref); arXiv:1210.5102 (arXiv API: v3, with this journal reference). Used: Introduction, §2.1, Lemma 2.2(1)
  and its proof; numbering checked in the arXiv source (v3).
- [RS2] A. Rainer and G. Schindl, *Equivalence of stability properties for ultradifferentiable function classes*, Rev. R. Acad. Cienc.
  Exactas Fís. Nat. Ser. A Mat. RACSAM 110 (2016), no. 1, 17–32, doi:10.1007/s13398-014-0216-0 (Crossref; published online
  2015-01-08); arXiv:1407.6673 (arXiv API: v2, with this journal reference). Used: §1.1 (standing assumptions) and Theorem 1 with the
  comments after it; checked in the arXiv source (v2).
- [Ru] W. Rudin, *Real and Complex Analysis*, 3rd ed., 1987 (ISBN 0-07-054234-1, checked on Open Library). Used: §19.6, §19.8,
  Theorem 19.11; see item 11 above.

## Version 2: reproducibility (`code/`)
- `code/check_v2.py` is new in version 2: md5 22776a66e866f3d33253235adffd0fdc in revision 1 (4647cdf8936deddf8cfe53c85fec56d4 as
  audited; revision 1 added one check). It runs single-threaded (`nice -n 10`) in about 2 s, using the standard library and mpmath.
  Its output is `code/check_v2_output.txt`: md5 1ef9d31d4f21842e8bf2af4247bab82d in revision 1, with 63 checks (0de0ab2c9a3833367ccfc51d7d8dea4e
  and 62 checks as audited). All checks pass, and the output ends with "All checks passed." It checks:
  - Lemma 7.2 (a), (b) and the second inequality of its proof, exhaustively over all compositions with j ≤ 15, for eight log-convex
    sequences with m_0 = m_1 = 1 (l!, Gevrey, Examples 7.11 and 7.12 normalized, a kinked and three random sequences), including
    equality at a = (1, …, 1);
  - the constants of §7.2 (6400ζ² > 43000 > 128·16/9, 8√2·5/3 < 19 < 40, the bracket 0.46413 < 0.5625 of §3.4, √2/(2√40) < 1,
    the identity behind the constant 6C_𝒢M_2 of Corollary 7.9), (Q1)–(Q4) for Q_M on a grid, and the full chain of Lemma 7.3 at θ_M = 1/16 for j ≤ 14 (ratio ≤ 0.181);
  - Lemma 7.6: l!S(n, l) = number of surjections ≤ l^n, Σ_l l!S(n, l) ≤ n^{n+1}, n^{n+1}/n! ≤ (2e)^n, and the formula for g^(n);
  - Example 7.11: F'' and its sign, the bounds in (b), (c), M_1 and M̂_2, and the inequality ϱ_{k+1}^{n−k} ≤ M_n/M_k used for Bang's
    construction;
  - Example 7.12 for p = 1, 2, 3 (convexity, the bounds for M_{l−1}/M_l and M_{l+1}/M_l, the antiderivative of Φ_p, the constant
    1.951) and the β > 1 bound;
  - Remark 7.13, Proposition 7.14 (on l!(log l)^l), Example 7.17 (a)–(g) for k ≤ 2^17, Remark 7.18 and Remark 7.5(b);
  - since revision 1, the inequality M♯_l ≤ 4^l(l!)² that audit 1 R2 adds after the list in Example 7.17, for l ≤ 2^17. The check
    is ϱ_i ≤ 4i² in exact integers, together with the product inequality in logarithms. The other 62 output lines are unchanged.
- `code/check_constants.py` is unchanged; rerun from a /tmp copy, its output is identical to `code/check_constants_output.txt`.

## Version 2: status
- Version 1 (FINAL) = commit 724d6d11: `main.tex` md5 a6f359eb24860987ac830007664327d7, `main.pdf` md5
  0c1ed1fd177e3448d33cf0b269a0707c, 16 pp. The version-1 audit files (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `REVISIONS.md`)
  are unchanged.
- Version 2 (first draft): `main.tex` md5 c6982b9c697db2234a233a57862efd14, `main.pdf` md5 c382699ebc7bb7ba7da59c8a4b88d631, 26 pp.
- Paper audit 1, version 2 (`AUDIT_paper_1_v2.md`, md5 fa2e69815552c356ca6e16a87a1258bb): **PASS WITH FIXES**. It has three
  required wording fixes: R1, the open question in §1.3 and §8 included sequences such as (l!)^{1/2}, for which Theorem A_M is
  false; R2, "our results do not apply" to M♯; R3, how strong log-convexity is used. It also makes five optional suggestions.
- Paper audit 2, version 2 (`AUDIT_paper_2_v2.md`, md5 2ecaa106dc1fef4b8829d70f0d54d573): **PASS**, with 0 required fixes and six
  optional suggestions.
- Version 2, revision 1: `main.tex` md5 357506b7dde78f040d73054646a4f2bc, `main.pdf` md5 13b6e42ebec0232179fd6956002371d5, 26 pp.
  See "Version 2, revision 1" below and `REVISIONS.md`, section "Version 2, revision 1".
- **Status: Version 2: FINAL** (2026-12-08 15:15 PT; both version-2 paper audits passed — audit 1 PASS WITH FIXES, audit 2 PASS — and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 357506b7dde78f040d73054646a4f2bc, `main.pdf` md5 13b6e42ebec0232179fd6956002371d5, 26 pp., commit aa57b48e). (History: version 2, revision 1 was awaiting confirmation by both paper auditors.)

## Version 2, revision 1
- Required fixes: R1–R3 of paper audit 1 are applied with the auditor's exact texts, at l. 173 (R1(a), R2(a), R3), l. 981 (R1(b))
  and l. 945 (R2(b)). For R1 the main proposal was used, not the minimal alternative.
- Adopted optional suggestions:
  - audit 1 O1 (§1.5, l. 181) and O3 (Remark 7.7(a), l. 802; this deletion also settles audit 2 O5);
  - audit 2 O2 (§8, l. 981), O4 (§1.6, l. 190) and O6 (§1.6, l. 192);
  - audit 1 O2 and audit 2 O3, merged (abstract, l. 45): "we give such a sequence to which our uniqueness results do not apply".
    This takes "uniqueness" from audit 1 and "apply" from audit 2, whose exact text "our results do not apply" would contradict R2.
- Not adopted:
  - audit 1 O4 (a simpler proof of Lemma 7.19; the current proof is correct);
  - audit 1 O5 (a new claim inside the heuristic Remark 7.20, which would need its own proof);
  - audit 2 O1 (two new references, known to the auditor only from abstracts; it would renumber the bibliography);
  - audit 2 O5 (superseded by audit 1 O3).
- Unchanged: the statements of all theorems, lemmas, propositions and corollaries, and all proofs. The numbering of every labelled
  item and every citation is unchanged (compared in the `.aux` files of both builds), and so is the page of every labelled item.
  Also unchanged: the title, the author line, `pdfauthor`, the acknowledgment line and the bibliography (26 items).
- Build: as above (four passes, exit code 0, clean log, 26 pp., bibliography from p. 25, `pdftotext` without `??`, `pdfinfo` as
  above). The name grep was repeated over `main.tex`, the PDF text, `code/`, `STATUS.md` and `REVISIONS.md`.
- Edited files: `main.tex` (8 lines: 45, 173, 181, 190, 192, 802, 945, 981), `main.pdf`, `code/check_v2.py` (one check),
  `code/check_v2_output.txt`, `STATUS.md` (this part only) and `REVISIONS.md` (a section appended; the version-1 record is
  unchanged). The audit files and the scratch directories `code_audit1_v2/` and `code_audit2_v2/` were not modified.

## Version 2, revision 2
- 2026-12-21 22:03 PT: **Version 2, revision 2 (status of the question only).** The question of [NZ, Section 5] under (1.2) (the "Question") and the linear Problem 6.3 have been answered since, both in the negative (`targets/smooth-backward-nonuniqueness/AUDIT.md`; sheet N181).
  The sentences of the paper that called them open (l. 45, 81, 176, 567, 601, 622, 977, 979) now say so, with a dated note in Section 8; "Not claimed" and "Answer" above describe the paper itself and stay correct, except that the question is no longer open.
  Still open as stated in the paper: the quasi-analytic classes and the large solutions of the bilinear model. No statement, proof, number or reference changed. main.tex md5 3c066f1e366bc5576f590c1e267fcac8, main.pdf 26 pages, md5 e0938c7a43c33aebd9bbc01a5b77fbb8;
  four runs, clean log, no auxiliary files. The paper stays FINAL.

**Acknowledgments (22 December 2026, 00:26 PT).** The earlier acknowledgment sentence is replaced by the standard one, "The proofs in this paper were generated using Grok Bot using Grok Build." Nothing else changed. `main.tex` md5 436c3532386b464cd6ab14a7b56e3e6c, `main.pdf` 26 pages, md5 386a76860566bb50737bbcf55e02ab10; four runs, clean log. The paper stays FINAL.

**Credit to Tanabe (22 December 2026, 01:51 PT).** One sentence in Section 1.6 (paragraph "Quasi-analytic classes") and the reference [Ta] (H. Tanabe, J. Math. Soc. Japan 19 (1967), 521–542, Theorem 3.3, compared with the source) are added, as a paper audit of `paper/smooth-backward-nonuniqueness` suggested; the bibliography now has 27 items, and [Z1] is number 27. Nothing else changed. `main.tex` md5 4f55b7e20bec36239d92087c3ebafb71, `main.pdf` 26 pages, md5 357a4ecf5000d270d4fdfa46366eaca8; four runs, clean log. The paper stays FINAL.
