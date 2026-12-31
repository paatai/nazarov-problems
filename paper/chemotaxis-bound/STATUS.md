Curated by Paata Ivanisvili

**31 December 2026, 08:07 PT: note on a later result; the paper stays FINAL.** Problem 12.5 (does Theorem 6.2 of the source hold with the delay t₁ = C(1 + log σ⁻¹)?) is answered: yes, for all γ ≥ γ₀ with an absolute constant γ₀ and for all bounded real data (for smaller γ nothing has to be shown). The proof is in the appendix of the sheet N179 (`targets/chemotaxis-delay/AUDIT.md`). One sentence was added to the problem; the text after it describes the state of version 8. No theorem, no proof and no number changed, and the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, last section. 72 pages. `main.tex` md5 `de8f8b6093bd0138ccda8c1bf5455a0c` (before: `73ba0e805b33969fbee3d9d04b6390c6`), `main.pdf` md5 `38c356cbf7ff6ff7016e95adbff0d827` (before: `fd7582116b8742d8e49fc7f82a394204`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

## Version 8, revision 2 (22 December 2026, 09:16 PT): wording on the word "sharp"; no theorem changed. FINAL

The source believes that its bound (1.7), τ_C ≲ L²/γ + log γ, is sharp, possibly up to a logarithmic correction in γ. The paper called this false without saying in which sense. It is false as a statement about all
admissible data (Corollary S). As a bound in terms of L and γ alone, (1.7) is best possible up to a constant factor for L² ≥ γ log γ (Corollary Q(d) with θ = χ = γ^(1/2), ε = 1, M₀ = Bγ). Four places of `main.tex` now
say so: the abstract, the paragraph after Corollary S, Section 1.11 (F3) and Remark 10.24(c). Exact old and new text: `REVISIONS.md`, last section. No theorem, proof or number changed.
**The new sentences were not read by the paper auditors.** Origin: check of the sheet N178 (`catalog/recheck/sheetcheck_d.md`). (Revision 1 of version 8 is the one of 11 December 2026, below.)
`main.tex` md5 `9aa8913fc4f62cbfeb6932487b727fc4`, `main.pdf` md5 `d92abb39b05250f186afd60fecb1e3e2`, 72 pages. Build: four runs of `TZ=America/Los_Angeles pdflatex` in a scratch directory; no warnings, no overfull or underfull boxes, no undefined references; metadata unchanged.

## Version 8: FINAL (2026-12-11 00:46 UTC) — both v8 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v8.md`): PASS — R1 (the three output files tracked with the stated md5s), R2–R5 verbatim, O1 in STATUS, O3 noted; the other
auditor's changes correct; the [AKY] data match the arXiv and DOI records (10.1007/s00285-026-02383-5); all 215 labels unchanged. Audit 2 confirmation
(`AUDIT_paper_2_v8.md`): PASS — fixes 1–3 applied (1, 3 in equivalent wording), the restored † and the item (i) datum checked, [AKY] correct, the force-added files
byte-identical. Both rebuilt PDFs have text identical to `main.pdf`. Final files: `main.tex` md5 `239b323f232df24a9c1f9731da34ee0a`, `main.pdf` md5
`bbc564f5be6d03b4d01cdab1f5c12837`, 72 pages. Title unchanged.

## Version 8, revision 1 (coordinator, 2026-12-11 00:40 UTC) (confirmed)

Both v8 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v8.md`, md5 15777718ca50514964f1bdabae4498aa: R1–R5, optional O1–O3; audit 2 `AUDIT_paper_2_v8.md`,
md5 38c8c86b8028331d8c0ae65b74d12f83: fixes 1–3, optional O1–O5); no mathematical error. Repository (a1 R1): the three cited output files ignored by `*.out` are
force-added (`code/gap_regime_blind/coupled_pde.out`, `code/gap_regime_blind/static_R5.out`, `code/log_factor_blind/check_R5_R6.out`; md5s as in audit 1).
Revision 1 = 12 exact replacements in `main.tex`: (1) §1.11: Lemma 10.4 — the eighth audit re-checked only the first bound (a1 R5 = a2 fix 1; a1's wording); (2) Remark
10.12(b): \onepass restored on the seventh-pass derivation (a1 R2); (3) Remark 10.12(b): the conditions γ ≥ γ₀, a_T ≥ 1, L² ≥ 32a_T² (a2 O2); (4) §12.3: 'times the time
integral of the trapped mass over this phase' (a1 R3 = a2 fix 3); (5) §11 item (i): the computational disk {|x| ≤ 12} with no-flux boundary (a1 R4); (6) proof of Corollary S:
N₀(B) ≥ B (a2 fix 2); (7) §1.10: the static bound is proved, not used (a2 O1); (8) §12.3: the order for L² < γ is part of the question for L² < 1152Q* (a2 O3); (9)–(12)
the 2026 flux-limited study cited as [AKY] (three \cite and a new bibitem; a2 O4). STATUS aligned with (1) (a1 O1 = a2 O5). Not adopted: a1 O2 (the prescribed acknowledgment
sentence quoted in an internal record: allowed by the sanitizer policy, which permits exactly that sentence; a repository-wide rewrite of past records would break their
recorded checksums); a1 O3 noted in AUDIT.md. `main.tex` md5 239b323f232df24a9c1f9731da34ee0a; `main.pdf` md5 bbc564f5be6d03b4d01cdab1f5c12837, 72 pages; four pdflatex
passes in `/tmp/chemo_v8_rev1_003838`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 8 — WRITTEN, NOT YET AUDITED (2026-12-10, paper writer)

**Files.** `main.tex` md5 `23e9d03f452332772c7dbf341477b45b` (395054 B); `main.pdf` md5 `50c62dc3bd8d0cc4f55079122f4fe912` (1083069 B), **72 pages** (v7: 60);
`code/README.txt` md5 `df660e5d1f6e583a56fb9671eea7d818`. Title unchanged: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in
chemotaxis-enhanced reactions" (pdftitle "On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions"). Author line
and pdfauthor `Curated by Paata Ivanisvili`, in the form of v7. The required acknowledgment sentence appears exactly once, in the unnumbered Acknowledgments
subsection (checked in the tex and in the pdftotext output); no other company, model or product names, no URLs, e-mails or affiliations (grep of `main.tex`,
the pdf text, this file and `code/README.txt`; "arXiv" occurs only as in v7, in the citation practice and in the descriptions of the seventh- and eighth-pass
searches; the citation index of the eighth-pass search is not named). The pdf contains CreationDate and ModDate, so a rebuild gives the same text with
another md5, as for v7. The v7 files were backed up from git before editing (`git show HEAD:paper/chemotaxis-bound/...` into
`/tmp/chemo_v7_backup_20261210_225845/`: main.tex 13ce2e312f5f0d09ec60ff0bbe5cda6a, main.pdf 3e80436a5d4729a1555809be3a982a77, code/README.txt
9404c55d6e617abd9c406ab6adaf72cb, STATUS.md 0e02ea36f56110a40c9690a1e04d2a0b). No git write command was run.

**Sources (md5).** `targets/chemotaxis-bound/constructor_H.md` 86fc5155748f8f6eca68c77b840b3939 (671 lines); `audit_hostile_H.md`
5619114dc1a97a38e8b2f1f48923855c (414 lines); `blind_statements_H.md` f20385896d4321c51c1470f7f6ea53d6 (31 lines); `blind_reconstruction_H.md`
75aef4dda579d50e9508d19dc5658d02 (542 lines); `AUDIT.md` 53673ec0b8f09f39b45b9355453dd23d (323 lines, through "Coordinator's verdict, eighth pass"; the eighth
pass is l. 279–323); `NOTE.md` c5274fdf50550b77dc67166f9eb053d7; `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; the source [KNRY] (`data/src/P126/main.tex`,
7b14e2c4b9a742e1d88a6a545486e276) for the quotations of its Section 9 (l. 3195–3214: "through a narrow sector", "not much reaction has happened", "not
straightforward to control"; the excessive concentration in the regime εM₀ ≪ 1) and for the heuristic τ_C ∼ L²/γ + 1/(M₀ε) of the risky regime (Section 2.2,
l. 854–860). New bibliography item [Fr] (Friedman, Partial Differential Equations of Parabolic Type, 1964), cited by the write-up for Lemma 10.14. Code: copied
byte-identically (checked with `cmp`) from `code_H/` to `code/gap_regime/` (check_T.py 31483b83cadcc80fe38060bfbfbc31ef, out_C.txt
3828e52499584e8d656e88ee20c12856, out_D.txt 32046b68bbfdb98ced0c484a34089a15), from `code_hostile_H/` to `code/gap_regime_indep/` (coupled_check.py
2cdb59436b3c2a80459dd622650f199a, mc_dt_check.py b614b7fad5f7c77873d9c80f299e5f27, mc_identities.py a61117a0f8fb3f42ba62e35f833fcecb, out_coupled_a.txt
6243653b3d06666fc45a2c78a45ae6bb, out_coupled_b.txt f7e8be27be0a62cc6f08dc06e5d1e85b, out_mc_01.txt 95b11baec42d1e60dc5babab00d325b3, out_mc_23.txt
0b265ca028f5aa29bd31d15cca8f0c76, out_mc_dt.txt e5a4793db5c1157a8fb3ea7752d0f1b8) and from `code_blind_H/` to `code/gap_regime_blind/` (coupled_pde.py
5fba1f2f593454dae4b121cfbed347df, coupled_pde.out 5967e1e657ef105ff87749a461959b50, static_R5.py ec4d8d720014e4e92311888444be0d7d, static_R5.out
10cdeb90ca09a44cbaf04359f385aabb). Not copied, as in v7 only what the paper quotes: `code_H/out_A.txt` and `out_B.txt` (parts A and B of check_T.py, a static
search and dynamic tests in prescribed potentials; not quoted), `code_hostile_H/arith_checks.py` and `out_arith.txt` (the audit's arithmetic of the displayed
constants; not quoted), `code_blind_H/constants.py`, `constants.out`, `mc_dt_check.py`, `mc_dt_check.out`, `mc_identity.py`, `mc_identity.out` (the blind's
constants and Monte Carlo checks; not quoted); `code/README.txt` says which files are not included. Reruns (2026-12-10, one thread, from a fresh copy in
`/tmp/chemo_v8_repro_20261210_231636/`): every stored output reproduced byte for byte, with the marker line DONE_C of out_C.txt appended by the command as in
the original run, and except the wall-clock stamps in the header lines of coupled_pde.out (one of them "run 1.5s" against "run 1.4s"); times: out_C.txt 2.2 s,
out_D.txt 2.6 s, out_coupled_a.txt 8.8 s, out_coupled_b.txt 16 s, out_mc_01.txt 236 s, out_mc_23.txt 239 s, out_mc_dt.txt 82 s, coupled_pde.out 5.6 s,
static_R5.out 1.9 s. No new computation was made; the roundings quoted in item (i) of Section 11 and the bounds 0.0042, 0.0036 of Theorem T(b) at γ = 200,
1000 were computed from the stored outputs and the displayed formulas.

**Main results (numbering of v8).** **Theorem R (new, §1.8)** (constructor's Theorem H2; blind R4): under (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c
and (1.6) with B ≥ B₂(c) ≥ B₁(c), Q_* := max{γ, log min{εM₀L², M₀/θ}}: L²/(1152Q_*) < τ_C ≤ 4L²/Q_* + 2 (the two-sided formula in all regimes, radial data).
**Corollary S (new)** (constructor's Corollary 4.3(a); blind R6): B ≥ B₂(1), N ≥ 5, γ = χ = B, θ = 1, ε = e^{−N}, M₀ = B²e^N, L = e^{N/2}: the hypotheses of
Theorem R hold with c = 1, e^N/(1152(N + 2 log B)) < τ_C ≤ e^N/(N + log(B/C₅)) + ½ for N ≥ N₀(B), C₅ = 14/c₃, and τ_C max{γ, log(εM₀)}/L² → 0.
**Theorem T (new)** (constructor's Propositions 3.3(c) and 3.6; blind R1, R2): under (S), γ ≥ 100: (a) D(t+w) − D(t) ≥ (3/(2γ))(1 − e^{−εθw})M(½,t) for
w ≥ γ/4, t + w ≤ τ_C; (b) D(t+1) − D(t) ≥ 0.0396(1 − e^{−εθ})M(½,t)/(γ(1 + log(25γ))) for t + 1 ≤ τ_C. Section 10: §10.7 Lemma 10.13 (the potential: formulas,
Lipschitz constant γ, bathtub bound A ≥ A_H up to τ_C, regularity, the well depth U with ΔU = χρ₂, 0 ≤ U ≤ γ|x|²/4, ∂_uU ≤ 0; constructor's Lemma 2.1),
Lemma 10.14 (Feynman–Kac in dual form, equations (38), (39); constructor's Lemma 2.2; blind Lemma A); §10.8 Lemma 10.15 (E|X_u|² ≤ 2.01 up to τ_C for
|x| ≤ ½; constructor's Lemma 3.1), Lemma 10.16 (well-depth identity (40) in pathwise form; (a) virial identity, (b) its consequence χEJ ≥ E∫|∇Φ|² − U(x,t), (c)
dynamic Cramér–Rao inequality; constructor's Lemma 3.2; blind Lemmas B–D; the exposure bound (41) E J ≥ 1.66θw/γ, constructor's Proposition 3.3(a), is
displayed in the proof of Theorem T(a), and Proposition 3.3(b) is a step of that proof), **Lemma 10.17 †** (the top of the well {U ≤ 0.04} is reached
within ⅓ with probability ≥ 0.984/(1 + log(25γ)); constructor's Lemma 3.5), Remark 10.18 ((a) † unit windows near the top of the well, 0.24θ/γ; (b) what the
proof uses; (c) † the factor 1 − e^{−εθ}, conditional (F1); (d) the blind's route and constants); §10.9 Proposition 10.19 (static bound
∫ρ₂dπ_Φ ≥ (4/1.0042)θ/γ ≥ 3.98θ/γ; constructor's Proposition S; blind R5), **Example 10.20 †** (the order θ/γ is sharp up to log γ: ∫ρ₂dπ_Φ ≤ 3qθ =
24θγ⁻¹log γ, and the mean exposure of the linear flow in this potential is at most 48θwγ⁻¹log γ, so the constant 1.66 of (41) cannot
be improved by more than 48 log γ on the basis of the properties used; constructor's Example 3.7, with a continuous profile ‡); §10.10 Theorem 10.21 (τ_C ≤
L²/Λ_* + γ/4 + ½ if Λ_* := m − log(C₅γ) ≥ 1, and τ_C ≤ L²/Λ_* + ½ if moreover L² ≥ γΛ_*, without (1.6); constructor's Theorem H; blind R3),
**Proposition 10.22 †** (the same with Theorem T(b): τ_C ≤ L²/Λ′ + 3/2, Λ′ := m − log(C₇γ(1 + log(25γ))), C₇ = 510/c₃; constructor's Theorem H′),
**Lemma 10.23 †** (χ = 0: τ_D > L²/(64 log(εM₀)); [KNRY, Theorem 1.1 and Section 2.1] with an explicit constant; constructor's Lemma 4.2), **Remark 10.24 †**
(the chemotactic gain τ_D/τ_C in the gap regime, unbounded although γ ≤ log(εM₀); constructor's Corollary 4.3(b), (c)), **Corollary 10.25 †** (risky regime:
the penalty is at most a factor of order γ; constructor's Corollary R), Remark 10.26 (the blind's constants for Theorems 10.21, R and Corollary S). The general
statement after the proof of Corollary S (constructor's Corollary 4.1) is marked †. The statements of Theorems A, D, F, G, I, J, K, L, N, O, P, Proposition C
and Corollaries B, E, H, M, Q are unchanged.

**Numbering (v7 → v8)** (from the aux files of both builds: all 185 labels of v7 keep their numbers; 25 new labels). **New:** Theorem R and Corollary S (p. 9),
Theorem T (p. 10), in §1.8 after Corollary Q; §10.7 "The linear flow in the actual potential" (Lemmas 10.13, 10.14, equations (38), (39)); §10.8 "Trapped
reaction" (Lemmas 10.15, 10.16, equations (40), (41), Lemma 10.17, Remark 10.18); §10.9 "The static bound" (Proposition 10.19, Example 10.20); §10.10 "Two-sided
bounds in all regimes" (Theorem 10.21, Proposition 10.22, Lemma 10.23, Remark 10.24, Corollary 10.25, Remark 10.26). Example 10.20 uses the new environment
`example`, which shares the counter of the theorems. **Unchanged numbers:** everything else, in particular Sections 1–9 and 11, §§10.1–10.6 (Lemmas 10.1–10.7,
Propositions 10.8, 10.11, Remarks 10.2, 10.6, 10.9, 10.10, 10.12), equations (1)–(37), Tables 1 and 2, Section 12 (Conjecture 12.1, Problems 12.2, 12.4–12.7,
Remarks 12.3, 12.8; Problem 12.4 keeps its number and label with new content; §12.3 keeps its title "The half-time in the gap regime").

**Changes.**
1. Preamble: `\newtheorem{example}[theorem]{Example}`.
2. Abstract: new sentences after the polynomial regime: in the remaining regime the formula fails; under the same hypotheses τ_C ≍ L²/max{γ, log min{εM₀L²,
   M₀/θ}} in all regimes, up to an additive constant in the upper bound, so the lower bound is sharp; along explicit families with L² and 1/(εθ)
   super-polynomially large τ_C max{γ, log(εM₀)}/L² → 0, and their bound τ_C ≲ L²/γ + log γ is not sharp up to any factor depending only on γ, contrary to
   their belief; the new ingredient (up to τ_C, on every window of length γ/4, a particle of ρ₁ started in B_{1/2} meets ρ₂ at an average density of order
   at least θ/γ in expectation, whatever the history of the depletion); its proof (Feynman–Kac in the actual time-dependent potential, an Itô identity for
   the depth of the well, which only becomes shallower as ρ₂ is consumed, a dynamic Cramér–Rao inequality).
3. §1.8: the first sentence adds "and Theorem R below determines it in all regimes"; the paragraph after Corollary Q ends with the gap regime (the formula
   fails; Theorem O gives the order; the arrived mass is trapped, Proposition 10.11; Theorem T answers how fast it keeps reacting). New: Theorem R and the
   paragraph after it (the formula with log min{εM₀L², M₀/θ} in all regimes; Theorem O sharp; the term log γ of (1.7) never needed; agreement with the formula
   of the problem in the polynomial regime only); Corollary S and the paragraph after it (τ_C ≍ L²/log L² in the family; (1.7) not sharp up to any factor
   depending only on γ, contrary to the belief; the general statement for families with min{log L², log(1/(εθ))}/max{γ, log(εM₀)} → ∞ (†); Remark 10.24;
   consistency with the quoted statements of [KNRY]: the improvement does not require γ ≫ log(εM₀)); D(t), τ_C, M(r,t) recalled; Theorem T and the paragraph
   after it (density 0.94θ/γ when εθw ≤ 1; (b) contains (T) with (κ, C) = (0.0249, 3/2) if εθ ≤ 1 and (0.0249 min{1,c}, 7/2) under χγ/ε ≥ c; the order θ/γ is
   the best for the method up to log γ, Example 10.20; the factor 1/log γ open, Problem 12.4); the mechanism paragraph (Feynman–Kac; virial identity; E|X|² ≤
   2.01; dynamic Cramér–Rao, ≥ 1.91w; well-depth identity, depth ≤ γ/16; unit windows and the factor 1/log γ; Proposition 10.19; Corollary 10.25 and the
   excessive concentration of [KNRY, Section 9] in the regime εM₀ ≪ 1).
4. §1.10: the Section 10 sentence names §§10.7–10.10 and their tools, and the proofs of Theorems R, T and Corollary S.
5. §1.11: credits for Lemmas 10.14 (classical Feynman–Kac, dual form), 10.15 (bathtub bound, one-dimensional comparison, invariance of e^H dx), 10.16 (Itô and
   Cauchy–Schwarz), 10.17 (planar Brownian motion and occupation time, "a standard technique"), Proposition 10.19 ("a new statement as far as we can tell",
   "a standard technique") and Lemma 10.23 ([KNRY, Theorem 1.1, Section 2.1]); novelty: Theorems R and T, Corollary S, Theorem 10.21, Proposition 10.22 and
   Corollary 10.25 added to the list of new results (the audit's verdict); the eighth-pass literature search (a citation index, still seventeen citing works,
   arXiv, the web: no two-sided bound for τ_C, no bound for the reaction of trapped mass, no Feynman–Kac or virial argument of this kind; the risky regime of
   the 2026 flux-limited study uses a density floor that needs bounded drift; described neutrally, not cited); "eight passes"; the last sentence of the v7
   paragraph (version 7 did not prove (T); version 8 proves it and replaces its consequences by Theorems R, 10.21 and Corollary S); new paragraph **"Results
   added in version 8"** (what the audit re-derived, checked and computed; F1–F4 and the three optional suggestions O1–O3, all incorporated; what the blind was
   given, the isolated files it worked from, no access to the repository, no eighth-pass material, no † statement used, the one-line status in its initial
   context; what it proved and by which route; what is taken from it; which statements are marked †; the claim of F1 only in conditional form); the marker
   paragraph (Proposition 10.11 unmarked; the first bound of Lemma 10.4 checked again by the eighth audit, which referred to the paper for the second; the proof of Theorem T(b) uses only Lemma 10.17 among the †
   statements; the blind proved Lemmas 10.14, 10.16 and, with another constant, 10.15; which proofs use which statements; the statements proved by the blind;
   the explicit constants of §§10.7–10.10 checked by the audit only; Remark 10.18(c) conditional).
6. Section 10 introduction: one sentence on §§10.7–10.10. Proposition 10.11: † removed. §10.6: last sentence (Sections 10.7–10.10 show that the trapped mass
   keeps reacting and determine τ_C). Remark 10.12: (b) states (T) as the step posed by version 7, says that Theorem T(b) proves it with its constants, keeps
   the conditional bound of the seventh write-up as history and compares it with Theorem 10.21; (c) Corollary S proves what version 7 derived conditionally;
   (d) Proposition 10.19 proves the static bound, Example 10.20 shows sharpness up to log γ, and the proof of Theorem T needs no relaxation estimate. The †
   marks of (b) and (c) are removed (they are no longer conditional statements).
7. New §§10.7–10.10 (contents above), following the write-up with the changes of the audit; from the blind: the notation U, the pathwise form of (40), the name
   "dynamic Cramér–Rao inequality"; the blind's routes and constants in the note after Lemma 10.14, Remark 10.18(d), the remark after Proposition 10.19 and
   Remark 10.26.
8. Section 11: the code paragraph names `gap_regime/`, `gap_regime_indep/` and `gap_regime_blind/`; new item (i) (the audit's coupled solver: minimum ratios
   for Theorem T(a) 23.2 at γ = 100 and 43.8 at γ = 400, against 3/2; the identities of Lemma 10.16 by Monte Carlo, within 0.45% and 2.06%, the residual of the
   well-depth identity decreasing as the time step is halved; max E|X|² = 0.374; E J/(θw/γ) between 20.0 and 45.7; the write-up's unit-window computations,
   γEJ/θ ≥ 23.2, 43.0, 78.8 for γ = 100, 400, 1600 against 0.0045, 0.0039, 0.0034; thinned cores 20.08, 36.87, 50.62, 62.45, 73.41 for γ = 10², …, 10⁶; the
   blind's coupled solver, minima 52.7, 53.7, 96.4 for w = γ/4 and 56.4, 56.5, 114.9 for w = 1, against 0.0042, 0.0042, 0.0036 from Theorem T(b); the blind's
   static search 20.0, 36.6, 43.7 for γ = 10², 10³, 10⁴; the initial data of both solvers described). [Numerical.] at its end.
9. Section 12: §12.3 rewritten (Theorem R answers the first question of v7 Problem 12.4, Theorem T(b) the second; the formula and the belief fail in the gap
   regime, Corollary S); **Problem 12.4 replaced** (does Theorem T(b) hold without the factor 1/(1 + log(25γ))?); the paragraph after it (the factor comes only
   from the starting points low on the slope, Remark 10.18(a); a sufficient statement; Brownian comparison gives only 1/log γ; [Numerical.] 23.2, 43.0, 78.8
   with no visible factor 1/log γ; a positive answer removes the factor from Proposition 10.22; open: the order of τ_C for L² < 1152Q_*, and the exact power
   of γ in the risky regime, with the suggested penalty γ/log γ and the missing dynamic statement); the v6 history paragraph (Theorem R answers its second
   question: for L² ≥ Q_*, τ_C ≍ L²/γ exactly when log min{εM₀L², M₀/θ} = O(γ)). §12.5: Theorem R gives the order of τ_C in all regimes for radial data with
   B ≥ B₂(c); the non-radial paragraph (the three steps that use radial symmetry: the identity of Lemma 10.13(i) behind the virial identity, ∂_uU ≤ 0 of Lemma
   10.13(iv), whose kernel log(|x−y|/|y|) changes sign without symmetry, and the comparison of Lemma 10.15 with the radial flat-top flow; the missing lower
   bound for E∫ρ₂ along the paths, of the form θγ^{−C}w; [KNRY, Section 9] quoted: passage "through a narrow sector", "not much reaction has happened", "not
   straightforward to control").
10. Bibliography: [Fr] Friedman (1964).
11. `code/`: three new directories (above); `code/README.txt` for version 8 (header; numbering paragraph with the map from the scripts' numbering — "Lemma 3.1"
    = Lemma 10.15, "Lemma 3.2" = Lemma 10.16, "Prop 3.3(a)" = (41), "Prop 3.3(c)" = Theorem T(a), "Prop 3.6" = Theorem T(b), "Proposition S" = Proposition 10.19,
    "Example 3.7" = Example 10.20, the blind's "R1", "R2", "R5" = Theorem T(a), T(b), Proposition 10.19; layout entries with the files not included;
    commands with single-thread times; rerun note; sources of the numbers of Section 11 item (i) and of §12.3).
12. Layout only: four overfull boxes of intermediate builds removed by displays (the A/U/A_H display as `gather*`; the SDEs of R and R̄ in the proof of
    Lemma 10.17; the bound τ_D/τ_C > Q_*/(384 log(εM₀)) in Remark 10.24) and by rewording (the first sentence of the paragraph "The bound (T)" in §10.8).

**Markers.** † (`\onepass`, 44 uses, v7: 33): new on Lemma 10.17, Remark 10.18(a), (c), Example 10.20, Proposition 10.22, Lemma 10.23, Remark 10.24,
Corollary 10.25 and the general statement after the proof of Corollary S (audit only); removed from Proposition 10.11 (two audits, and the blind proved its
statement with πθ/2 in place of 2πθ) and from Remark 10.12(b), (c) (no longer conditional statements); the other new uses are in the §1.11 text; all other
v7 marks unchanged (Lemma 10.4 and Proposition 10.8 keep theirs). Lemma 10.17 and Remark 10.18(a), (c) are marked by the definition of † and the v7
practice for Lemma 10.4 and Proposition 10.8 (statements that only the audit checked; the blind used its own small-ball estimate in place of Lemma 10.17 and
did not treat Remark 10.18), although the coordinator's verdict lists among the single-pass items only Theorem H′, Corollary 4.3(b), (c), Corollary R,
Example 3.7 and Lemma 4.2. Unmarked new statements: Theorems R, T, Corollary S, Lemmas 10.13–10.16, Proposition 10.19, Theorem 10.21 (statements proved by
the blind, Lemma 10.13 consisting of facts that both checks used). ‡ (`\newinpaper`, 13 uses, v7: 11): new on the continuous profile of Example 10.20 and in
the §1.11 text on F2. [Numerical.] (23 uses, v7: 21): new at the end of Section 11 item (i) and in §12.3 after Problem 12.4.

**Proof details new in the paper.**
1. ‡ Example 10.20, the continuous profile (F2): ρ₂ := qθ on B_{r₁}, the linear ramp θ(q + (1 − q)(|x| − r₁)/(r₂ − r₁)) on r₁ ≤ |x| ≤ r₂ := r₁ + q/4, and θη
   beyond, in place of the write-up's jump at r₁. Written out with it: ρ₂ is Lipschitz, so Lemma 10.13 applies and the proof of Theorem T(a) applies to the
   time-independent potential; the eaten mass is at most πθ/2 − πθq/4 ≤ πθ/2; U is radially nondecreasing, so e^{−U} ≤ γ⁻¹ off B_{r₁}; the bounds
   ∫ρ₂dπ_Φ ≤ 3qθ (ratio to 3.98θ/γ: 6.03 log γ ≤ 6.1 log γ), ∫_{B_{1/2}}e^{−U} ≥ 0.9·4π/(qγ), ∫e^{−U} ≤ 1.2·4π/(qγ) and π_Φ(B_{1/2}) ≥ 0.75 re-derived for the
   ramp (q ≤ 0.37, with q = 0.3684 at γ = 100). The audit proposed two other repairs (an inward smoothing on [r_c − δ′, r_c], or Krylov's Itô formula for
   C^{1,1} potentials); neither is used, so the ramp is new and no check saw it.
2. Assembly and wording (no ‡): Lemma 10.13 combines the write-up's Lemma 2.1, the audit's O2 (the eigenvalues of the Hessian give the Lipschitz constant
   γ, not 3γ/2) and the bathtub step of Lemma 10.3; Lemma 10.15 writes the comparison as the audit's O1 (Tanaka's formula and Gronwall's inequality, with
   the stochastic integral a true martingale and b₁ − b₂ ≤ γ(Y − Z)), in place of the write-up's citation of a comparison theorem with time-dependent drift;
   the passage from the write-up's Φ̃ to U = Φ(0,·) − Φ and the pathwise form of (40) follow the blind; Remark 10.18(a), (b) are the write-up's Remark 3.4,
   (c) is the audit's F1 in conditional form, with the audit's remark that by (a) trapped particles are killed at the rate 1.66εθ/γ; the paragraph "The bound
   (T)" in §10.8 derives the write-up's (κ, C) from 1 − e^{−z} ≥ (1 − e^{−1})min{z, 1}, 0.0396(1 − e^{−1}) ≥ 0.0249 and 1 + log(25γ) ≤ γ^{1/2} for γ ≥ 100
   (conservative: the bound gives 0.02837 at γ = 100); the note after Lemma
   10.14, Remark 10.18(d), the remark after Proposition 10.19 and Remark 10.26 summarize the blind's text, and Remark 10.18(d) adds that the blind's
   comparison argument (its Lemma E(b)) gives the bound of Lemma 10.15 for 0 < |x| ≤ ½ with ½ + 4(8π/(3γ))^{1/2} + 32(2/e)^{γ/8}/(γ − 16) ≤ 1.67 (γ ≥ 100)
   in place of 2.01 (checked: 1.666 at γ = 100, 0.8661 at γ = 1000, 0.6158 at γ = 10⁴, as in the blind's file); the roundings of item (i) are computed from
   the stored outputs (52.657 → 52.7, 56.445 → 56.4, 53.684 → 53.7, 56.467 → 56.5, 96.421 → 96.4, 114.911 → 114.9; "43" of out_C.txt printed to three
   digits as 43.0); the §12 texts follow the write-up's §7.2 (Problem 12.4, the sufficient statement, the risky regime) and its Remark 5.1 with the audit
   (non-radial data), with the quotations taken from [KNRY] itself; section-level citations of [RY] and [DLMF, 6.2.1 and §6.6] as in the write-up.

**Discrepancies between constructor H, hostile audit H and blind H, and their resolution.**
1. Theorem T(a). Write-up: constant 3/2 for γ ≥ 100. Blind: constant 1 for γ ≥ 200 (R1). Resolution: the audited constant of the write-up; the blind's in
   Remark 10.18(d).
2. Theorem T(b) and (T). Write-up: 0.0396/(γ(1 + log(25γ))) for γ ≥ 100; (κ, C) = (0.0249, 3/2) if εθ ≤ 1, (0.0249 min{1,c}, 7/2) under χγ/ε ≥ c. Blind:
   2.07/(γ(1 + log(2γ))) for γ ≥ 10⁴ and 0.74 in place of 2.07 for γ ≥ 1000; (κ, C) = (1, 2) and (min{1,c}, 4). Resolution: the write-up's (audited); the
   blind's in Remark 10.18(d).
3. Second moment. Write-up: E|X_u|² ≤ 2.01 pointwise, by comparison with the flat-top flow (citing a comparison theorem for time-dependent drift). Audit
   (O1): prove the comparison directly. Blind: for long windows, the time integral E∫|X|² ≤ (T − t)γ/(γ − 16) + 1/(16(γ − 16)) by Itô's formula for |X|⁴,
   with an intermediate end time; for unit windows, the pointwise bound with m₂*(γ) after the entrance into B_{γ^{−1/2}}. Resolution: the write-up's lemma
   with the audit's Tanaka–Gronwall proof; the blind's bounds in Remark 10.18(d).
4. Unit windows. Write-up: the top level set {U ≤ 0.04} within time ⅓ (Lemma 10.17, 0.984/(1 + log(25γ))). Blind: the ball B_{γ^{−1/2}} by the time t + ½,
   with probability ≥ 1.588/(1 + log(2γ)), and the conditional second moment ≤ 0.6158. Resolution: the write-up's (audited), marked †; the blind's in Remark
   10.18(d).
5. Static bound. Write-up: (4/1.0042)θ/γ by Chebyshev's integral inequality. Blind: 4(1 − 16/γ)θ/γ by a third identity E[χA R²] = 4E R². Resolution: the
   write-up's; the blind's in the remark after Proposition 10.19.
6. Well-depth identity. Write-up: in expectation, with Φ̃. Blind: pathwise and at stopping times, with U. Resolution: the blind's form and notation (no
   change of content; the audit checked the sign of ∂_uU in either notation).
7. Feynman–Kac. Write-up: backward problem [Fr, Ch. 1] and duality using the regularity of ∂_tρ₁ in L² ((S6)). Blind: duality with the weak form, by
   mollification and cutoffs, without (S6). Resolution: the write-up's (audited), with the verification status of (S6) as in F4; the blind's route in the
   note after Lemma 10.14.
8. Upper bound in the gap regime. Write-up: Λ_* = m − log(C₅γ) ≥ 1, C₅ = 14/c₃, windows from L²/(4λ) + ½. Blind: Λ = m − log(8γ/c₃) > 0, γ ≥ 1000,
   τ_C ≤ L²/Λ + γ/4 + ½, one window of length L²/(2Λ) + γ/4 from L²/(2Λ) + ½, from its own forms of Proposition 10.11 (πθ/2) and Theorem T(a). Resolution: the
   write-up's (audited); the blind's in Remark 10.26.
9. Theorem R. Write-up: 1/1152 and 4L²/Q_* + 2, B₂(c) = max{B₁(c), γ₀, γ₆(c)}. Blind: 1/1735 and (8/c₃)(L²/Q_* + 1), B ≥
   max{B₁(c), 1000, m₀}, using Corollary Q(a) when m ≤ γ or log(εM₀) ≥ m/2 and its form of Theorem 10.21 otherwise. Resolution: the write-up's; the blind's in
   Remark 10.26.
10. Corollary S. Both use the family γ = χ = B, θ = 1, ε = e^{−N}, M₀ = B²e^N, L = e^{N/2}. The blind adds that the same holds with γ = χ =
    max{B₂(1), N^{1/2}} "with the other parameters as above"; with εM₀ = B² fixed, (1.6) (εM₀/γ ≥ B) then fails once γ > B, so this variant is omitted.
11. F1 (audit only): the write-up's remark that (T) in the posed form must lose a factor of order 1/(εθ) needs times t ≤ τ_C − 1 with ‖ρ₁(·,t)‖₁ ≤
    2M(½,t), not shown and doubtful. Resolution: conditional form only (Remark 10.18(c)), and in §1.11; the claim is not repeated.
12. F2 (audit only): the jump profile of Example 3.7 gives a C^{1,1} potential. Resolution: the continuous ramp (‡), not one of the audit's two repairs.
13. F3 (audit only): the write-up's §0 attributed the failure of the belief to Corollary 4.3(b). Resolution: Corollary S refutes the belief; Remark 10.24
    refutes only the reading that the improvement requires γ ≫ log(εM₀) and is consistent with the literal statements of [KNRY] (§1.8, §1.11).
14. F4 (audit only): the write-up counted two earlier checks of (S6); there was one (the audit of the seventh pass, in the proof of Proposition 10.8), and
    this audit is the second. Resolution: §1.11 says so.
15. O1–O3 (audit only): the direct comparison proof, the Lipschitz constant γ, "the upper half of the heuristic" of [KNRY, Section 2.2] for Corollary 10.25.
    All adopted.
16. Proposition 10.11 (v7 †): the write-up re-derived it; both audits (seventh and eighth) found it valid; the blind proved its statement with πθ/2 in place
    of 2πθ, from its own proof of the first bound of Lemma 10.4. Resolution: † removed; the second bound of Lemma 10.4 keeps its † (the eighth audit re-derived only the first bound and referred to the paper for the second; the blind did not prove it).
17. Non-radial data (write-up Remark 5.1, [failed]): the write-up says that [KNRY] expects a "slow transport stage" for non-radial data; [KNRY, Section 9]
    describes a passage through a narrow sector within time about L²/γ, followed by a reaction penalized by the concentration near the origin. Neither check
    flagged this. Resolution: §12.5 quotes [KNRY, Section 9] and does not repeat the write-up's phrase; the three obstructions are those of the write-up,
    which the audit confirmed.

**Open points (for the auditors).** Problem 12.4 (the factor 1/log γ in unit windows); the order of τ_C for L² < 1152Q_* (Theorem R gives only τ_C = O(1));
the exact power of γ in the risky regime (Corollary 10.25 leaves a factor of order γ); non-radial data (Problem 12.6, with the three obstructions of
§12.5); the dependence on T for T > 2 in the L¹ → L∞ problem (Problem 12.7); the delay in Theorem 6.2 (Problem 12.5); Conjecture 12.1 and Problem 12.2 as
in v7. For the checks of this version: the ‡ ramp of Example 10.20 (the only new mathematics); the † now on Lemma 10.17 and Remark 10.18(a), (c), which
the coordinator's list of single-pass items does not mention (see Markers); the omission of the blind's variant of Corollary S (discrepancy 10); the
attribution in §12.5 (discrepancy 17); whether the times required by Remark 10.18(c) exist (not known); the files not copied into `code/` (above).

**Build.** Four pdflatex passes in the fresh directory `/tmp/chemo_v8_20261210_234532`; only `main.pdf` copied back (`cmp` identical). 0 errors, 0 warnings,
0 undefined references or citations, 0 overfull or underfull boxes; no "??" in the pdftotext output; pdfinfo: Title as above, Author "Curated by Paata
Ivanisvili", Creator and Producer empty, 72 pages, letter, 1083069 B (< 4 MiB). A second build of the same `main.tex` gives a pdf with the same text and
another md5 (dates).

## Version 7: FINAL (2026-12-10 21:18 UTC) — both v7 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v7.md`): PASS — F1–F3 verbatim, optional 1, 3–7 as applied; the diff touches 10 lines with exactly the 12 replacements; the
abstract's added hypotheses are exactly the parts of (S) missing from KNRY's setup; the item (h) and Theorem P sentences checked. Audit 2 confirmation
(`AUDIT_paper_2_v7.md`): PASS — F1 + S2, F3, S1, S3 verbatim, F2 equivalent; the other auditor's seven changes correct; 33 † markers unchanged. Both rebuilt PDFs
have text identical to `main.pdf`. Final files: `main.tex` md5 `13ce2e312f5f0d09ec60ff0bbe5cda6a`, `main.pdf` md5 `3e80436a5d4729a1555809be3a982a77`, 60 pages.
Title unchanged.

## Version 7, revision 1 (coordinator, 2026-12-10 21:13 UTC) (confirmed)

Both v7 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v7.md`, md5 bcfd076956b896404d19f035b9de1f19: F1–F3, optional 1–7; audit 2 `AUDIT_paper_2_v7.md`,
md5 5e28e464f8e9e8fd1c867602abce7c7d: F1–F3, optional S1–S3); no mathematical error. Revision 1 = 12 exact replacements: (1) proof of Lemma 10.3: the false
'last expression is nonnegative' replaced by the correct step with ∫_{B_r}g = max{πθ(min{r²,1} − ½), 0} (a1 F1 = a2 F2; a1's wording); (2) §1.8: KNRY Lemma 8.2 'false
as a statement about nonnegative solutions of equations of the form (8.6) with bounded coefficients' (a1 F2); (3) Remark 10.10(a): the range 0.27–0.34 L²/γ is that of
the blind's runs with M₀ = 20γ (a1 F3 = a2 F3); (4) abstract: the hypotheses of the lower bound (ρ₂(·,0) supported in B₂, ρ₁(·,0) of mass M₀ vanishing on {|x| < L/2},
L ≥ 8) (a2 F1 + S2); (5) Remark 10.10(a): 'besides the facts (S1)–(S5)' (a1 opt. 1); (6) §12.5: the support assumption and (1.6) with B ≥ B₁(c) (a1 opt. 3);
(7) Remark 10.6(c): equilibrium at time ½ only for γ ≥ 32 and the audit's runs (a1 opt. 4); (8) item (h): 'to within 10⁻⁴ in relative terms' (a1 opt. 5); (9) §1.11:
the files given to the blind include the project notes and the role description (a1 opt. 6); (10) Remark 10.10(b): C_H(max{2, 1 + 1/c}) (a1 opt. 7); (11) item (h):
'Neither satisfies the hypotheses of Theorem P: …' (a2 S1); (12) proof of Theorem P: '(otherwise τ_C ≤ T + 1 trivially)' (a2 S3). Not adopted: a1 opt. 2 (renaming
C₁; harmless). `main.tex` md5 13ce2e312f5f0d09ec60ff0bbe5cda6a; `main.pdf` md5 3e80436a5d4729a1555809be3a982a77, 60 pages; four pdflatex passes in
`/tmp/chemo_v7_rev1_211240`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 7 — WRITTEN, NOT YET AUDITED (2026-12-10, paper writer)

**Files.** `main.tex` md5 `e96199fa38f6b4045e7ffe9580a6bae6` (325345 B); `main.pdf` md5 `2ca870cbec2572466080b4653ea3879f` (977863 B), **60 pages** (v6: 51);
`code/README.txt` md5 `9404c55d6e617abd9c406ab6adaf72cb`. Title unchanged: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in
chemotaxis-enhanced reactions" (pdftitle "On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions"). Author line
and pdfauthor `Curated by Paata Ivanisvili`, in the form of v6. The required acknowledgment sentence appears exactly once, in the unnumbered Acknowledgments
subsection (checked in the tex and in the pdftotext output); no other company, model or product names, no URLs, e-mails or affiliations (grep of `main.tex`,
the pdf text, this file and `code/README.txt`; "arXiv" occurs only as in v6, in the citation practice, and in the description of the seventh-pass search). The
v6 files were backed up from git before editing (`git show HEAD:paper/chemotaxis-bound/...` into `/tmp/chemo_v6_backup_20261210_194433/`: main.tex
1eef525f783712039711d283f998687e, main.pdf 96c2327b9a360424ea7a6dd49107d96d, code/README.txt ec628014668e4e3f33b1e743ed24b83a, STATUS.md
a1dbf90c400ca00741db57dbb12c63d8). No git write command was run.

**Sources (md5).** `targets/chemotaxis-bound/constructor_G.md` a75da2795f9c4964ee1962a0efc9f1ff (438 lines); `audit_hostile_G.md`
8537b7724c7253486bc89e9b56b2c842; `blind_statements_G.md` 0d76b829c212002182ceef3ae25d0320; `blind_reconstruction_G.md` 0dd2ea709afb980624935ac3e1e1b177;
`AUDIT.md` 53ed055ea5c10b5c2a760a301048af18 (277 lines, through "Coordinator's verdict, seventh pass"); `NOTE.md` 66cc505d8b4b3f09355be520b2f2deea;
`targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; the source [KNRY] (`data/src/P126/main.tex` and the pages of its arXiv version) for the quotations
(item 4 of the remarks after Theorem 1.1, p. 5; Theorem 7.3 and the remark after it, p. 41; Lemma 8.2, p. 44) and for the numbers (3.5), (4.2), (4.4), (4.5),
(4.12), (4.13), (8.3), (8.6), (8.8), (8.9), Propositions 4.2, 4.3, Theorems 3.3, 6.2, 6.7. Code: `code_hostile_G/` and `code_blind_G/`, copied
byte-identically (checked with `cmp`) to `code/halftime_indep/` (coupled_radial.py a88e4b3000b2be418ed1029e3cd43580, out_coupled_radial.txt
92040f7f914a5018db97abe16b1d14e6, b2_trapping_ie.py 2627863f54a68ac7e872ecaf9d18abb8, out_b2_trapping_ie.txt af19c9da762687ae30ea3e5e28af60cc) and
`code/halftime_blind/` (n1_trapping.py 34625067c6971f79a1920efb42c657a6, n1_output.txt 7c6119a68170bf15c50921ff13016c68, n2_halftime.py
1b4086c582335852a4a39d7a13f59895, n2_runs.py ea80915854fd37e9d34c985490f53080, n2_diffusive.py a3eeedb184530dfd14cc38a1f7ff41f7, n2_output.txt
e0654c6799a7d3f7b4732f87302c3867, n2b_output.txt c02ff2f987bc83397b25bc10cf50be9a). Not copied: `code_G/` (check_G.py, out_check_G.txt: arithmetic of the
write-up, not quoted), `code_hostile_G/b1_gamma_mc.py` and `out_b1_gamma_mc.txt` (the simulation testing Lemma 10.4, described in §1.11 as not reproduced),
`code_blind_G/n2_test.txt` (a test run). Reruns (2026-12-10, one thread, nice 10, from a fresh copy in `/tmp/chemo_v7_rerun_20261210_203156/`): every stored
output reproduced byte for byte — n1_output.txt (3.8 s), n2_output.txt (9.0 s), n2b_output.txt (1.2 s), out_b2_trapping_ie.txt (305 s), and
out_coupled_radial.txt from its line 3 on (8.7 s + 32.9 s; its first two lines are comments that the script does not print). No new computation was made.

**Main results (numbering of v7).** **Theorem O (new, §1.8)** (constructor's Theorem A; blind R1): under (S) (the hypotheses of Theorem D with γ > 0),
τ_C > L²/(16(ω+4)Λ_A), Λ_A = max{1, γ, 8 min{log⁺(εM₀L²), log⁺(2M₀/θ)}}; for γ ≥ 1, τ_C > L²/(16(ω+4)γ) if εM₀L² < 4π(ω+4)γe^{γ/8} or
M₀/θ < (π/4)e^{γ/8}. **Theorem P (new)** (constructor's Theorem B; blind R3): under (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c, γ ≥ γ₀ (absolute) and
a := log(M₀/(C₀(c)(γ/ε+θ))) ≥ 0, τ_C ≤ min{4L²/γ, L²/(4a)} + 2. **Corollary Q (new)** (constructor's Corollaries C and D; blind R4 = (a)–(c)): with (1.6),
B ≥ B₁(c), Q := max{γ, log(εM₀)}: (a) τ_C ≤ 4L²/Q + 2 (no additive log γ); (b) τ_C > L²/(1024 max{γ, log(εM₀) + min{2 log L, log⁺(2/(εθ))}}); (c) if
min{L², 2/(εθ)} ≤ (εM₀)^K, then L²/(1024(1+K)Q) < τ_C ≤ 4L²/Q + 2; (d) if L² ≥ γ and [εM₀L² < 20πγe^{γ/8} or M₀/θ < (π/4)e^{γ/8}], then
L²/(128γ) < τ_C ≤ 6L²/γ. Section 10: Lemma 10.1 (new part (iii), D(t) ≤ 2M₀e^{−Λ/8}); Lemma 10.3 (mass comparison, KNRY Prop. 4.3 for general η with the
potential frozen at the time t; loss D(t)); **Lemma 10.4 †** (arrival, = B1); Lemma 10.5 (trapping, = B2; blind R2); Remark 10.6; Lemma 10.7 (Krylov–Safonov
Harnack inequality with a time gap); **Proposition 10.8 †** (pass-through, = P); Remark 10.9 (KNRY Lemma 8.2); Remark 10.10 (constants, the blind's
constants); **Proposition 10.11 †** (trapped mass, = T0); Remark 10.12 ((a) heuristic, (b) † conditional bound (T), (c) † example, (d) evidence). The statements
of Theorems A, D, F, G, I, J, K, L, N, Proposition C and Corollaries B, E, H, M are unchanged (Lemma 10.1 is restated under (S), with γ > 0).

**Numbering (v6 → v7)** (from the aux files of both builds). **New:** §1.8 "Two-sided bounds for the half-time" (Theorems O, P, Corollary Q); §10.1 "Lower
bounds" (heading only: Lemma 10.1, equations (31), (32), the proofs of Theorems D, O and Corollary E, Remark 10.2 keep their numbers), §10.2 "Mass comparison"
(Lemma 10.3), §10.3 "Arrival and trapping" (Lemmas 10.4, 10.5, Remark 10.6), §10.4 "Pass-through" (equations (33)–(36), Lemma 10.7, Proposition 10.8, Remark
10.9), §10.5 "Upper bounds" (equation (37), the proofs of Theorem P and Corollary Q, Remark 10.10, Proposition 10.11), §10.6 "The gap regime" (Remark 10.12).
**Moved:** §1.8 "Mechanism" → §1.9, §1.9 "Organization" → §1.10, §1.10 "Credits, novelty and verification" → §1.11. **Unchanged numbers:** everything else, in
particular Sections 2–9, 11 and 12, equations (1)–(32), Tables 1 and 2, Conjecture 12.1, Problems 12.2–12.7 (Problem 12.4 keeps its number with new content;
§12.3 is retitled "The half-time in the gap regime") and Remark 12.8.

**Changes.**
1. Abstract: the half-time sentence replaced (the lower bound for all parameters with the term log(M₀/θ); the trapping lemma in place of the convergence to
   equilibrium; under their hypotheses with a possibly larger constant, τ_C ≲ L²/max{γ, log(εM₀)} + 1 for data in {L/2 ≤ |x| ≤ L}, without log γ "as they
   indicated" and with the diffusive rate; τ_C ≍ L²/max{γ, log(εM₀)} up to an additive constant when L² or 1/(εθ) is at most polynomial in max{εM₀, e^γ}).
2. §1.4, after Corollary E: pointer to §1.8 (second branch of the lower bound; upper bounds without log γ; Corollary Q(d) contains the regime of Corollary E for
   large B).
3. New §1.8: (S) defined; Theorem O and the paragraph after it (contains Theorem D for γ ≥ 1; the arrival constraint, Lemma 10.1(iii); the second entry is the
   smaller one when εθL² > 2); the trapping paragraph (in the proof of Theorem 1.1 the term log γ comes from the convergence to equilibrium [KNRY, Theorem 6.7]
   after the delay of Theorem 6.2; Lemma 10.5; 0.44–0.49 [Numerical.]); Theorem P; the credit (R1): verbatim quotations of item 4 of the remarks after Theorem
   1.1 and of Theorem 7.3 with the remark after it; Theorem P and Corollary Q(a) prove the statement for the half-time; Lemma 10.5 is a rigorous form of the
   sketched step; Proposition 10.8 replaces Lemma 8.2; version 6 overlooked Theorem 7.3 in its Problem 12.4; the diffusive branch matches the lower bound for
   τ_D; Corollary Q; the paragraph after it (the e^{Kγ} form of (c), R5; the formula outside the gap regime; comparison with the belief and with (1.7); Corollary
   Q(d) contains Corollary E if B ≥ max{B(c), B₁(c)}, R4; the gap regime is open, conditional failure).
4. §1.10: the Section 10 sentence. §1.11: credits for the tools of Section 10 (Lemma 10.1(iii), Lemma 10.3, Lemma 10.4, Lemma 10.5 "a standard technique",
   Lemma 10.7 [KS, Li], Proposition 10.8); novelty (removal of log γ known in substance [KNRY, Theorem 7.3 and the remark after it], proved here; new as far as
   we can tell: the arrival branch of Theorem O, the diffusive branch of Theorem P, Corollary Q(c), (d), Proposition 10.11); the seventh-pass literature search
   (no lower bound for τ_C with chemotaxis elsewhere; the closest citing works, on a one-dimensional analogue and on flux-limited chemotaxis, have upper bounds
   only; described neutrally, not cited); "seven passes"; new paragraph **"Results added in version 7"** (what the audit checked and recomputed; R1–R6 and both
   wording points of the optional O1 — named extensions in Step 1, Step 2 uses only ∇e^H = e^H∇H — all incorporated; what the blind was given and from
   which isolated files it worked; what it proved and how; which statements are marked †; what is taken from the blind (freezing in Lemma 10.3, normalization of the cylinders in Lemma 10.7); KNRY Lemma 8.2 false as a local statement, Proposition
   4.3 for general η, (4.5) only up to τ_C; none affects KNRY; (T) not proved); marker paragraph: Lemma 10.4 and Propositions 10.8, 10.11 checked by the audit
   only; "The proof of Theorem P uses no other statement marked †"; Theorem P and Corollary Q(a)–(c) proved independently by the blind; explicit constants of
   O, P, Q checked by the audit only; Remark 10.12(b), (c) are not results.
5. Remark 5.2 (the route of KNRY Remark 6.3), Remark 7.16 (delay) and the paragraph after Corollary 9.20: one sentence each, that the half-time bound of
   Theorem P needs no delay.
6. Section 10 introduction: new fact (S5) (exponential formula for ρ₂; D(t) is the consumed mass of both species; continuity; τ_C characterized); (S) and
   M(r, t); a roadmap. Lemma 10.1 restated under (S), with part (iii) and its proof (the reaction term kept); one sentence after it; the proof of Theorem D
   starts from (S5); the proof of Theorem O ((A) or (B)) inserted before the proof of Corollary E.
7. New §§10.2–10.6, following the write-up with the changes of the audit and the two blind items (contents above).
8. Section 11: the code paragraph names `halftime_indep/` and `halftime_blind/`; new item (h) (the two coupled solvers; the audit's runs: τ_C = 0.9189, 0.4545,
   0.2229 and τ_C log(εM₀)/L² = 0.0538, 0.0533, 0.0522; τ_C = 2.3733, 2.3735 for ε = 100, 10⁴, independent of ε like the bound 0.078 of Theorem O, against
   0.031, 0.023 from Theorem D(ii); at most 1.3% change under halving of h and dt; the blind's runs: τ_Cγ/L² between 0.27 and 0.34 for γ = 64, ..., 4096,
   τ_C = 0.0052 at L = 8, γ = 4096; τ_C a/L² = 0.030, 0.036, 0.039, 0.034, only indicative).
9. Section 12: §12.3 retitled; new introduction; **Problem 12.4 replaced** (the order of τ_C in the gap regime; does (T) hold?); the paragraph after it (what a
   positive answer would give; Corollary Q(a) answers the log γ question of v6 Problem 12.4, Corollary Q its τ_C ≍ L²/γ question outside the gap regime; the
   order for L² < γ not pursued). §12.4 (after Problem 12.5): the half-time needs no shorter delay. §12.5: Corollary Q(a) gives τ_C ≤ 4L²/γ + 2 for radial data.
10. Bibliography: [KS] Krylov–Safonov (1980), [Li] Lieberman (1996).
11. `code/`: two new directories (above); `code/README.txt` for version 7 (header, numbering paragraph, layout, commands with single-thread times, rerun note,
    sources of the numbers of §1.8, Remarks 10.6(c), 10.10(a) and Section 11 item (h)).

**Markers.** † (`\onepass`, 33 uses, v6: 26): new on Lemma 10.4, Proposition 10.8, Proposition 10.11 (audit only; the blind proved Theorem P with its own
versions of the first two and did not treat the third) and on Remark 10.12(b), (c) (conditional on (T); checked by the audit as conditional statements); the two
other new uses are in the §1.11 text; all v6 marks unchanged. Unmarked new statements: Theorems O, P, Corollary Q, Lemma 10.1(iii), Lemmas 10.3, 10.5, 10.7.
‡ (`\newinpaper`, 11 uses as in v6): none added. [Numerical.] (21 uses, v6: 18): new in §1.8 (trapped fraction), on Remark 10.6(c) and in Remark 10.10(a);
Section 11 item (h) is unmarked like items (a), (b), (d)–(g), under the statement at the head of Section 11 that its computations are evidence only.

**Proof details new in the paper.** None needs ‡: every argument of Section 10 is in the write-up (with the audit's changes) or in the blind reconstruction.
Assembly and wording (no new mathematics):
1. Lemma 10.3 combines the write-up's hypothesis check of KNRY Prop. 4.3 for general η (also in the audit and the blind) with the blind's freezing
   Φ(·, min{s, t}) and its loss −D(t) (the blind's (C)); the identification of the solution of (5.1) by Lemma 2.1(b) is in all three.
2. Lemma 10.7 is the blind's Lemma K (Q = (y₀ − 2, y₀ + 2) × (τ₀ − 4, τ₀]), with "w is continuous in Q" added (W^{2,1}_2 ⊂ C in one space dimension, part of the
   cited theory). Proposition 10.8 keeps the write-up's chain (t_j = t′ + jγ⁻², K_j → K_{j+2}) with τ₀ := γ²t_j + 3; the cylinder (r₀ ± 2/γ) ×
   (t_j − γ⁻², t_j + 3γ⁻²] lies inside the write-up's (r₀ ± 4/γ) × (same times), whose inclusion in (¼, 5/4) × (0, ∞) the audit checked; for t′ = γ⁻², as in the
   proof of Theorem P, the chain is the blind's (its A_k is K_{k−1}). The regularity paragraph is the audit's R2, written on (¼ + δ, 5/4 − δ) × (0, T′).
3. Lemma 10.5, Step 3: e^H = e^{H(0)} on B_{r₁} in place of the write-up's H ≤ H(0) (equivalent on B_{ϱ′}; it also gives e^{−H(0)}∫_{B_{1/2}} e^H = π/4).
4. Remark 10.9: the counterexample is the blind's (D3), with d ≥ 4 stated (so that the windows (y₁, y₁ + 4/d) and (1 − 16/d², 1) lie in I′ and [0, 1]); the
   observation on the chain (8.8)–(8.9) from t₀ = 0 is the audit's.
5. Proof of Theorem P, second choice: "if a₀ < a′, then a₀ ≥ L²γ²/2048, so L²/(4a₀) ≤ 512γ⁻²" written out (the write-up: L²/(4a₀) ≤ max{L²/(4a′), 512γ⁻²}).
6. Remark 10.6(b) describes the blind's proof of Lemma 10.5 from its text (monotone coupling; comparison with x + √2W, whose radial drift 1/r is at least b;
   v(1, t) ≥ 1 − 2^{2−γ/4} from the invariance with A = B₂).
7. Section 11 item (h): the 1.3% (largest change between the two meshes, case 2: 0.2200 against 0.2229) and τ_C log(εM₀)/L² are computed from the stored
   values; "independent of ε to four digits" compares 2.3733 with 2.3735.
8. Wording only: the §1.8 discussion; Remark 10.10(a); Problem 12.4 and the paragraphs of §§12.3–12.5; the sentences on the delay in Remarks 5.2, 7.16 and
   after Corollary 9.20.

**Discrepancies between constructor G, hostile audit G and blind G, and their resolution.**
1. Constants. Write-up: γ₀ ≥ 1000 not explicit, c₃ = 0.08πc₄ not explicit, additive 2, C₀ = max{8π log 3·C_H, 4π}/κ₀, 1/(16(ω+4)) in Theorem O, 1024 and
   128 in Corollary Q. Blind: γ₀ = 64; c₃ = 0.0054(1 − 2^{2−γ/4}) (≥ 0.004 for γ ≥ 16, any γ > 8); C₀(c) = 2000 max{2π, 14C_H(c)};
   τ_C ≤ 4L²/max{γ, min{a, L²}} + 1 ≤ 4 min{L²/γ, L²/a} + 5; Corollary (a) with 10(L²/Q + 1); lower bounds with 1/2048. Resolution: the audited constants of the
   write-up are stated; the blind's are reported in Remarks 10.6(b) and 10.10(b).
2. Form of Λ_A: the write-up has the factors 8 and 2M₀/θ; the blind's statement had neither (with 1/2048, and 1/(εθ) in place of 2/(εθ) in Corollary Q(b),
   (c)). Resolution: the write-up's form (audited); the blind's in Remark 10.10(b).
3. Harnack geometry: write-up (y₀ ± 4) × (τ₀ − 1, τ₀ + 3]; blind (y₀ ± 2) × (τ₀ − 4, τ₀]. Resolution: the blind's normalization (Lemma 10.7), as R3 asks for one
   precise statement; the chain unchanged.
4. KNRY Lemma 8.2: the write-up calls the gap form a presentational repair; the audit and the blind find the adjacent form false as a local statement.
   Resolution: Remark 10.9 says it is false as a statement about nonnegative solutions of equations of the form (8.6) with bounded coefficients (the blind's
   counterexample) and that the results of KNRY are not affected.
5. Hypothesis (4.5) of KNRY Prop. 4.2 holds only up to τ_C: found by the blind only. Resolution: the freezing in Lemma 10.3.
6. KNRY Prop. 4.3 for a general η: all three checked it; incorporated in Lemma 10.3.
7. The term log γ: the write-up says it is "never needed", without credit; the audit (R1) credits KNRY Theorem 7.3 and the remark after it. Resolution: R1 in
   §1.8, §1.11, Remark 10.6(a); "known in substance"; v6 Problem 12.4 said to have overlooked it.
8. KNRY's L¹ convergence theorem is cited by the write-up as Theorem 6.4; in the source it is Theorem 6.7, which the paper cites.
9. R5 (gap regime measured against max{εM₀, e^γ}) and R6 (factor L²/a, not L²/a²): audit only; incorporated (§1.8, §10.6, Remark 10.12(a)).
10. R4 (Corollary E is contained in Corollary Q(d) only if B ≥ max{B(c), B₁(c)}): audit only; incorporated in §1.8.
11. Proposition 10.11 and Remark 10.12: write-up and audit only (the blind was not given them); stated as in the write-up, which the audit found valid
    (Proposition 10.11) and valid as conditional statements (Remark 10.12(b), (c)); no discrepancy.

**Open points (for the auditors).** The gap regime (Problem 12.4; (T) unproved; conditionally the formula and the belief fail there); the additive constant 2 of
Theorem P (not optimized; item (h) suggests an artifact); the order of τ_C for L² < γ (not pursued); Problems 12.2, 12.5–12.7 and Conjecture 12.1 as in v6.

**Build.** Four pdflatex passes in the fresh directory `/tmp/chemo_v7_20261210_204125`; only `main.pdf` copied back. 0 errors, 0 warnings, 0 undefined
references or citations, 0 overfull or underfull boxes; no "??" in the pdftotext output; pdfinfo: Title as above, Author "Curated by Paata Ivanisvili", Creator
and Producer empty, 60 pages, letter.

## Version 6: FINAL (2026-12-10 19:31 UTC) — both v6 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v6.md`): PASS — R1 verbatim, the merged R2 equivalent and slightly more precise, README pointer verbatim, O1–O3 verbatim; the diff
contains exactly the 14 replacements and 2 README edits; PDF text identical to the committed `main.pdf`. Audit 2 confirmation (`AUDIT_paper_2_v6.md`): PASS — fixes 1, 3
verbatim, fix 2 in auditor 1's wording (every clause matches the record), fix 4 merged correctly (0.4533/0.4574 = 0.991); nothing unlisted. Final files: `main.tex`
md5 `1eef525f783712039711d283f998687e`, `main.pdf` md5 `96c2327b9a360424ea7a6dd49107d96d`, 51 pages. Title unchanged.

## Version 6, revision 1 (coordinator, 2026-12-10 19:26 UTC) (confirmed)

Both v6 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v6.md`, md5 bdbdc6b4d6e33a5f4b57ce17eb5c25f2: R1–R2, optional O1–O4; audit 2 `AUDIT_paper_2_v6.md`,
md5 64ad6de286eb7482a73060c5d2f4b4a3: fixes 1–4, optional O1–O7); no mathematical error. Revision 1 = 14 exact replacements in `main.tex` plus 2 edits of
`code/README.txt`: (1) §1.10, the line seen by the blind reconstruction also named Lemmas 9.15 and 9.16 (a1 R1 = a2 fix 2; a1's wording; the coordinator's
sixth-pass verdict was annotated in AUDIT.md accordingly); (2) Remark 7.10(c): 'the mean of the computed density' (a2 fix 4) plus the discretization sentence
0.453 → 0.456 (halved mesh) and E₁τ = 0.4574 from Remark 9.19(c) (a1 R2); README: the same wording (a2 O7) and the pointer to the fine=0.005 line (a1 R2);
(3) §1.10 version-3 paragraph in the past tense, only ε(γ) and A(γ) keep † (a2 fix 1); (4) after Corollary 9.20: inside c⁻¹(·) the coefficients are 1 and 2
(a2 fix 3); (5) 'increasing function s ↦ (t−s)^{−1/2}', twice (a2 O1); (6) marker legend: the blind's constants for Theorem N (≈10^{11}, ≈10^{−6}), the explicit
10^{28} and 4·10^{−6} checked by the audit only (a1 O1); (7) the blind's constant 0.075 in Lemma 9.18(b) (a1 O2); (8) 'the bound of Proposition 8.22 with
745γ^{1/4} in place of K_♭(γ)', twice (a1 O3); (9) the form of Theorem N given to the blind (a2 O2); (10) the intermediate bound (0.8285 log γ + 1.67)/γ checked by
the audit only (a2 O3); (11) after Problem 12.7: the decomposition τ_a = τ₁ + σ of the proof of Lemma 8.21 (a2 O5); (12) Remark 9.7: a paragraph break so that ‡
covers only the 1 < T ≤ 2 argument (a2 O6). Not adopted: a2 O4 (optional; no unchecked dependence). `main.tex` md5 1eef525f783712039711d283f998687e; `main.pdf`
md5 96c2327b9a360424ea7a6dd49107d96d, 51 pages; `code/README.txt` md5 ec628014668e4e3f33b1e743ed24b83a; four pdflatex passes in `/tmp/chemo_v6_rev1_192526`:
0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 6 — WRITTEN, NOT YET AUDITED (2026-12-10, paper writer)

**Files.** `main.tex` md5 `798a096a600546fb9152ce3901c0f539` (271516 B); `main.pdf` md5 `fa098d52d66095678f0ffb52e78e9546` (888465 B), **51 pages**;
`code/README.txt` md5 `012c6a0e2fc5e409d2bd3489c2c9ae2d`. Title unchanged: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in
chemotaxis-enhanced reactions" (pdftitle "On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions"). Author line
and pdfauthor `Curated by Paata Ivanisvili`, in the form of v5. The required acknowledgment sentence appears exactly once, in the unnumbered Acknowledgments
subsection (checked in the tex and in the pdftotext output); no other company, model or product names, no URLs, e-mails or affiliations (grep of `main.tex`,
the pdf text, this file and `code/README.txt`). The v5 source was backed up from git before editing (`git show HEAD:paper/chemotaxis-bound/main.tex`, md5
1d55f291fdb99cb70bc380b6dd5a0094; `main.pdf` d7cd60c55d85926e103819275b279c96). No git write command was run.

**Sources (md5).** `targets/chemotaxis-bound/constructor_F.md` f70c6ea270dc2a0ad26cf681f4a49620 (480 lines); `audit_hostile_F.md`
34d35266ad59f6fdd5315b94748fdb0d; `blind_statements_F.md` 371775d509f43403744da472d7268c18; `blind_reconstruction_F.md` 823e155fd6e4707266290d1eab9bdd4a;
`AUDIT.md` lines 1–219 (through 'Coordinator's verdict, sixth pass') 4928f0b4675fa6860dd6aa11e767cd55 (the file has since been extended by the seventh-pass
entry, whole-file md5 f38732fd25fbb0ea241ab2c900919611; the first 219 lines are byte-identical; nothing of the seventh pass is used); `NOTE.md`
c1f81b7bacff9b01ec2b828788508b56; `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5. Code: `code_F/`, `code_hostile_F/`, `code_blind_F/`, copied
byte-identically (checked with `cmp`) to `code/log_factor/` (check_F.py cf2e451d0b1e517ddd80ad8f2fe18f97, out_check_15.txt 0c362b2d727996a4afb6c60794c764ec,
out_check_234.txt b42e3f30f57a474a94cf5dd6c143100d), `code/log_factor_indep/` (f2_arrival_density.py 8b2a781d9316e2193c03ec28a971473b, f3_f4_check.py
e293b64e5da92aa40f27324dc84b3444, f3_logspace.py 3fc2689d13264567d023d26d74cbe62a, fit_peaks.py 29aab43b56bafa6260d9ddd54de83bbb, out_f2.txt
7499890b4b9f7d7960cf226152a8889c, out_f3_f4.txt 8d6bc39551dd5214de92428af212cb82, out_f3_logspace.txt 95b0becb58febcf13b680412e51bbb2f, out_fit_peaks.txt
6d64c97518eb17c4707b6ef2d5d00f56) and `code/log_factor_blind/` (check_R5_R6.py afed682854477ebe1d87261ab8080e0a, check_R5_R6.out
4335fa2156cee72f649d54c376480881).

**Main results (numbering of v6).** Theorem L: ‖P_t‖_{1→∞} ≤ Cγ^{1/2} log γ for γ ≥ 100 and **t ≥ 1** (was t ≥ 2; constructor's Theorem F8, blind R2).
**Theorem N (new):** for γ ≥ 10^28 and 1 ≤ T ≤ γ^{1/2} there are bounded, compactly supported probability densities ρ₀ with
ess sup_{|x|<r₁} P_Tρ₀ ≥ 4·10⁻⁶ γ^{1/2} T⁻¹ log γ, so the factor log γ is needed (F1, blind R1). **Corollary M (replaced):** for γ ≥ 10^28 and every
t ∈ [1,2], 2·10⁻⁶ γ^{1/2} log γ ≤ ‖P_t‖_{1→∞} ≤ Cγ^{1/2} log γ; hence N(γ,1) ≍ N(γ,2) ≍ γ^{1/2} log γ and log N(γ,T)/log γ = ½ + O(log log γ/log γ)
uniformly on [1,2] (F9, blind R3). The statements of Theorems A, D, F, G, I, J, K, Proposition C and Corollaries B, E, H are unchanged (compared with v5).

**Numbering (v5 → v6)** (from the aux files of both builds). Sections 1–12 keep their numbers. **New:** §8.6 'Earlier times' with Lemma 8.19 (bathtub on a
half-interval = the constructor's F0, constructor D's Lemma 4.2), Lemma 8.20 (hitting densities on [1/16, ∞), = F5), Lemma 8.21 (hitting densities on
[1/8, ∞), = F6; blind Lemma 5.3), Proposition 8.22 (radial bound K_♭(γ) ≤ C₇γ^{1/4} for t ≥ ¼, = F7; blind R4), Remark 8.23; §9.7 'The factor log γ: proof of
Theorem N' with Lemma 9.15 (the clock before the arrival, = F-A), Lemma 9.16 (arrival in a window, = F2), Lemma 9.17 (capture time, = F3; blind R6), Lemma
9.18 (the kernel at the rim from below, = F4; part (b) is blind R5), equations (29) and (30) (= (F.1), (F.2)), the proofs of Theorem N and Corollary M, and
Remark 9.19. **Moved:** §9.7 (the delay for general data) → §9.8; Corollary 9.15 → **Corollary 9.20**; equations (29), (30) → (31), (32). **Unchanged
numbers:** everything else, in particular Remark 5.2, Remark 7.16, Lemmas 8.11 and 8.16, Theorem 9.4, Remarks 9.6, 9.7, Proposition 9.13, Remark 9.14,
Tables 1 and 2, Conjecture 12.1, Problems 12.2–12.7 (Problem 12.7 keeps its number with a new content) and Remark 12.8.

**Changes.**
1. Abstract: "whether log γ is needed is open" replaced by the answer (the logarithm is needed; densities with ‖ρ(T)‖_∞ ≥ cγ^{1/2}T⁻¹ log γ for
   1 ≤ T ≤ γ^{1/2}; exact order γ^{1/2} log γ for every t ∈ [1,2]) and one sentence on the mechanism (dyadic time scales after the arrival at the rim, from the
   angular spread before the arrival to the width of the arrival window); the general-data upper bound now for t ≥ 1.
2. §1.4 after Corollary B: sup_{t≥1}‖P_t‖_{1→∞} ≍ γ^{1/2} log γ for large γ by Theorems L and N (the sentence on numerical evidence for the general order removed).
3. §1.7: Theorem L for t ≥ 1; new Corollary M; new Theorem N, with a paragraph (threshold 10^28 far from optimal, blind's ≈10^11 and ≈10⁻⁶; exact order on
   [1,2]; for 2 < T ≤ γ^{1/2} the bracket 4·10⁻⁶γ^{1/2}T⁻¹ log γ ≤ N(γ,T) ≤ Cγ^{1/2} log γ, Problem 12.7); mechanism paragraph: the time-1 argument needs
   Section 8.6; numerics at t = 2 versus the asymptotic Theorem N; delay sentence (both coefficients exact on the route).
4. §1.8: new paragraph on the factor log γ (window arrival density γ^{1/2}/T, clock ≲ γ⁻¹ log γ at the rim, radial and angular factors u^{-1/2}, the integral
   ∫_{γ⁻¹logγ}^{γ^{-1/2}} u⁻¹ du; the upper bound from the same three factors). §1.9 updated (Section 8.6; Section 9 proves Theorems K, L, N and Corollary M;
   Section 9.7; Corollary 9.20).
5. §1.10: "six passes"; novelty (the audit of the sixth pass repeated the literature search and found one further citing work, a 2026 study of reaction
   enhancement by flux-limited chemotaxis with bounded drift, not on these questions; described neutrally, not cited); the version-5 paragraph now says that
   version 5 extended Proposition 9.13 to |x| ≤ 4γ^{1/2} in an argument written for the paper and that version 6 states it at the time 1 for |x| ≤ 4γ^{1/2}
   as in the sixth write-up; new paragraph **"Results added in version 6"** (what the hostile audit checked and recomputed; no fatal, serious or moderate
   error; fixes (1)–(4) and the optional m5, m6, all incorporated; the three corrections of the write-up that neither check saw; what the blind
   reconstruction was given and did not see; the disclosure of the one search line and the coordinator's judgement; what the blind proved and how; which
   statements are marked †; the closed (∗) dependence); marker paragraph: definition of (∗) removed; "The proof of Theorem L uses no statement marked (†)";
   "The proof of Theorem N uses no statement marked (†) except Lemmas 9.15 and 9.16".
6. Remark 5.2 (route): Theorem L gives K_* for t ≥ 1 (the start time 2 not needed for general data); by Theorem N at T = 1 every admissible K_* is
   ≥ 4·10⁻⁶γ^{1/2} log γ for γ ≥ 10^28, even on B̄_{r₁} alone, so both coefficients (1 and 2/c) are exact on the route. Remark 7.16: the same, briefly.
7. Lemma 8.11 (`lem:tail`): † removed (re-derived by the sixth write-up, VALID in the hostile audit, re-proved as Lemma 5.1 of the blind reconstruction).
8. Lemma 8.16: split into an unmarked first sentence (density ≤ Cγ^{1/2} on [½, ∞) with an absolute constant) and the explicit A(γ) ≤ 7.76γ^{1/2}, which keeps
   †; one sentence at the end of the proof derives the first sentence from the first (unmarked) sentence of Proposition 8.12; the paragraph after the proof
   records the checks (audits of the third, fifth and sixth passes; blind reconstruction of the sixth pass on [1/8, ∞)).
9. New §8.6 (Lemmas 8.19–8.21, Proposition 8.22, Remark 8.23 with C₅ ≈ 1351 [Numerical.] and the blind's C₁₆ ≈ 982, K_♭ ≤ 745γ^{1/4}).
10. Section 9: introduction (Theorems K, L, N and Corollary M; Sections 9.7, 9.8); after Theorem 9.4 (its Steps 0, 2–6 are rerun at the time 1); Remark 9.7
    ends with the answer of Proposition 8.22 to its question (t ≥ ½); §9.4 introduction ("Sections 9.4–9.6 prove Theorem L").
11. Proposition 9.13 at the time 1 for 2a ≤ |x| ≤ 4γ^{1/2}, (∗) removed; its proof split at ¼ (part (i): G = {R*_{1/4} ≤ 2r₀}, Proposition 8.22 at ¾; part
    (ii): v − ¼ ∈ (½, ¾]; part (iii): Lemma 8.21 on [1/8, ∞), V = ¾, z² ∈ [1, 48γ], J_a(¾) ≤ 37.9, ϑ(α₀) ≤ 1 + 28.4γ^{1/2}); the v5 ‡ paragraph on the
    extension to |x| ≤ 4γ^{1/2} deleted (the sixth write-up states and proves this range).
12. Proof of Theorem L rewritten at the time 1 following the sixth write-up (reductions; targets near the origin with δ² = 1/8; far starts with s = ¾ and the
    four cases; large targets with 22.7, 3.4, 6.8 and the ‡ case ρ ≤ r/2; shells). The v5 proof of Corollary M deleted.
13. Remark 9.14 (a) hitting densities used (history of the v5 mark; closed; far starts use M̄); (b) constants (t ≥ 2 values of the fifth pass labelled as such);
    (c) where the logarithm comes from, now pointing to Theorem N; (d) other times (the split at ¼; Step 0 covers t ≥ 1; the blind used s = ½); (e) numerics,
    ending "this does not contradict Theorem N, which is asymptotic".
14. New §9.7 (Lemmas 9.15–9.18; proof of Theorem N in six steps with (G1)–(G4); proof of Corollary M; Remark 9.19 (a) mechanism and heuristic constant, (b) the
    blind's route, (c) [Numerical.] capture time, rim kernel, window, (d) finite γ).
15. §9.8: Corollary 9.20 (†) for general data granting Remark 5.2 (start time 1), for data in B_ϱ granting it with the start time 2, and the lower bound
    t′₁₃ ≥ c⁻¹(log γ + 2 log log γ + log σ⁻¹ − C) for γ ≥ 10^28; the paragraph after it (coefficients exact on the route; the lower half uses Lemmas 9.15–9.16).
16. Section 11: the code paragraph names `log_factor/`, `log_factor_indep/`, `log_factor_blind/`; item (c) rewritten (consistent with a + b log γ; the fits
    0.0328 + 0.00766 log γ, residual 0.0018, and 0.0544γ^{0.0687}, residual 0.0003, [Numerical.]; the numerics cannot separate the two laws, Corollary M does).
17. Section 12: after Conjecture 12.1 (Theorems L and N prove the first statement up to the constant; open: the constant and the decay in T for T > 2); after
    Problem 12.5 (on the route: exactly c⁻¹(log γ + 2 log log γ + log σ⁻¹ + O(1)) for general data; ½ for disk data with the start time 2); §12.5: Corollary M
    answers Problem 12.7 of version 5; the bracket for 2 < T ≤ γ^{1/2}; **new Problem 12.7** (the order of N(γ,T) for 2 < T ≤ γ^{1/2}; is it
    ≤ Cγ^{1/2}T⁻¹ log(γT²)?); the paragraph after it (the sixth write-up's observation: part (iii) would decay, the terms with K_♭ do not; the radial analogue
    C(γ^{1/4}T^{-1/2} + 1) is open and would not suffice alone; t = 2 numerics). Kept open in §12: the two-sided τ_C (Problem 12.4), whether the additive
    log γ of Theorem 1.1 is needed, Q2(b) (Problem 12.5, the delay), the constant 1/(16π^{3/2}), the T-dependence for T > 2.
18. `code/`: three new directories (above); `code/README.txt` for version 6 (numbering paragraph, requirements, layout, commands with single-thread times,
    rerun note, sources of the numbers of Remarks 8.23, 9.19, the (G2)–(G4) thresholds and Section 11 item (c)).

**Markers.** (∗) (`\twoaudits`) is gone: macro, legend and all uses (Proposition 9.13, Theorem L, Corollary M) removed; no "(∗)" in the pdf text. Reason: the
dependence it recorded (the weak form of Lemma 8.16 at the levels a ∈ [a₁, 1), including a < 1 < r₀) is now checked by the audits of the third, fifth and
sixth passes and proved by the blind reconstruction of the sixth pass (Lemma 5.3 there, on [1/8, ∞), bound 16C_Fγ^{1/2} + C₁₆), as the sixth-pass verdict
states; the time-1 proof uses Lemma 8.21, of which that is the blind form. † (`\onepass`, 26 uses, v5: 22): new on Lemma 9.15, Lemma 9.16 (hostile only; the
blind proved Theorem N with its own analogues) and kept on Corollary 9.20 (the route statement, hostile fix (3)) and on the explicit part of Lemma 8.16 and
of Proposition 8.12, on Lemma 7.7 (capture constant 1.5) and the other v5 single-pass statements; removed from Lemma 8.11, from the first sentence of
Lemma 8.16, and from Remark 9.7, whose conditional sentence (Cγ^{3/4} for t ≥ 1 if Theorem I held for t ≥ ½) is replaced, as the write-up proposes, by the
answer of Proposition 8.22 and the pointer to Theorem L. The remaining new uses of the macro are in the §1.10 text and in the note after Lemma 9.17. Unmarked:
Lemmas 8.19–8.21, Proposition 8.22, Lemmas 9.17, 9.18, Theorems L and N, Corollary M. ‡ (`\newinpaper`): two new marks (below); the v5 ‡ paragraph on the
extension of Proposition 9.13 deleted; the other v5 ‡ marks unchanged. [Numerical.] (18 uses, v5: 14): new on Remark 8.23(b), on the grid thresholds of
(G2)–(G4), on Remark 9.19(c) and on Section 11 item (c); the mark on the t = 2 numerics after Problem 12.7 is kept from v5.

**Proof details new in the paper** (no check saw them in this form):
1. ‡ Proof of Theorem N, after (G1)–(G4): each condition holds at γ = 10^28 and persists for larger γ — in (G2) the difference of the two sides,
   ¼log₂γ − log₂ log γ − log₂ C₁ − 1, increases for γ ≥ e⁴; in (G3) and (G4) the ratio of the left side to the right side decreases for γ ≥ 10⁴. (The
   write-up says '(G1)–(G4) hold for all large γ; e.g. γ₀ = 10^28 works'; the audit checked (G2) at 10^26.25 and (G3), (G4) at their thresholds and found
   'γ₀ = 10^28 works' correct; neither gives the monotonicity.)
2. ‡ Proof of Theorem L, large targets, ρ ≤ r/2: D_{1/4}(ρ,r) ≤ 2^{−γ/4}K_♭(γ) ≤ C since K_♭(γ) ≤ C₇γ^{1/4}. The write-up has '≤ 1', which needs the numerical
   value C₅ ≈ 1351 (Remark 8.23(b)); the absolute constant suffices.
3. Roundings (disclosed in §1.10, not ‡): Step 5 of the proof of Theorem N, 1.2·10⁻⁵·log₂γ/4 ≥ 4.32·10⁻⁶ log γ (the write-up's 4.3 gives 0.93·4.3 < 4; with
   4.32, 0.93·4.32 ≥ 4.0); large targets, (4/r)·2(8C_F)^{1/2}γ^{1/4} ≤ 8·5.24^{1/2} = 18.313 ≤ 18.32 (the write-up and the audit have 18.3); the total
   0.8 + 3.58 + 18.32 = 22.70 ≤ 22.7 is unchanged.
4. Lemma 8.16, last sentence of the proof: the first sentence of Proposition 8.12 in place of ε(γ) gives the first (unmarked) sentence of the lemma (the
   substance is the audits' re-derivations and the blind's Lemma 5.3).
5. Lemma 9.18(a), first paragraph: the proof of Lemma 4.1, with μ′ in place of μ, uses the start |z| = 1 and the condition on s in part (a) only in case (ii)
   of part (a) (the line 'as μs ≥ 0.6' of that proof); the write-up says only that cases (i), (iii) and (b) apply verbatim and concludes 'for all u > 0'.
6. Wording only (no new mathematics): Remark 9.14(a), (d); the paragraphs after Theorem N, after Corollary 9.20 and after Problem 12.7; the Section 12 paragraphs
   after Conjecture 12.1 and Problem 12.5; Remark 9.19(d) (its numbers are the write-up's §5). The upgrades of Lemma 8.11 and of the first sentence of Lemma
   8.16 to unmarked follow the sixth-pass verdict.

**Discrepancies between the sixth write-up (F), the hostile audit (H) and the blind reconstruction (B), and their resolution.**
- Threshold and constant of Theorem N: F γ₀ = 10^28, c = 4·10⁻⁶; H confirms, (G2) binding at ≈10^26.25; B γ₀ ≈ 10^11, c ≈ 10⁻⁶. Paper: F's values; B's after
  Theorem N and in Remark 9.19(b).
- Route to Theorem N: F (DDS clock bound, Lemma 9.15; arrival window by deconvolution with the cut w₂ = 50/(μ−1), Lemma 9.16) versus B (Chebyshev bound for the
  clock; its own window lemma with windows of length 16/γ and a different cut). Paper: F; B described in Remark 9.19(b); Lemmas 9.15, 9.16 marked †.
- Hitting-density constant: F C₅ ≈ 1351 (Lemma 8.20, window [1/16, ∞) via t_♭ = 0.0609); B C₁₆ ≈ 982 (time 1/16 − 16γ⁻², 1 − a₁ in place of 0.2929). Paper:
  only finiteness is used; both quoted in Remark 8.23 [Numerical.].
- Radial bound from ¼: F K_♭ ≤ max{640π, 82.3 + 21.9A_♭^{1/2}} ≤ 640γ^{1/4} numerically; B K ≤ 745 (bathtub window [t − 1/8, t), Lemma 9.10 in Case 6).
  Paper: absolute C₇ (Proposition 8.22); 640 and 745 in Remark 8.23.
- Capture time: F 2γ⁻¹ log γ (from (0.8285 log γ + 1.67)/γ); B 1.25γ⁻¹ log γ by the argument of Lemma 7.7, whose constant 1.5 is †. Paper: F's Lemma 9.17,
  with a note after it.
- Rim kernel: F γ ≥ 200, v ≤ 10⁻³, window r₁ − v^{1/2}/10, constant 0.1; B γ ≥ 10⁴, c₁ = 1/100, c₂ = 0.036, c₃ = 0.075. Paper: F; B in §1.10 and Remark
  9.19(c).
- Far starts and large targets at the time 1: F s = ¾; B s = ½. Paper: F; B in Remark 9.14(d).
- Numerics of the rim kernel: F √v D_v ∈ [0.71, 0.82] (minimum 0.7140); H ∈ [0.728, 0.820] on the range of Lemma 9.18(b) (rows v ≥ 8/γ) and diagonal ≥ 0.6598
  on [4/γ, 10⁻³]; B 0.73–0.89 on its window. Different schemes and sample points; all quoted in Remark 9.19(c); the proved floors are 0.1 and 0.112.
- e-folds at T = 2: F 'about 1.8 at γ = 100 and 2.7 at γ = 1600' (clock scale γ⁻¹ log(γT/2) to the window √2Tγ^{-1/2}); H 'fewer than two e-folds when
  γ ≤ 1600' (at its 'natural scale', apparently γ⁻¹ log γ to γ^{-1/2}). Heuristic only, no proof uses it; the paper keeps F's count with F's convention stated
  (Remark 9.19(d)).
- e^{−1/4}(4π)^{−1/2}: F ≥ 0.2197; H 0.219696… (fix (1)). Paper: 0.2196; the chain 0.2196·5.5·10⁻⁵ ≥ 1.2·10⁻⁵ is unchanged.
- H's m2 asks to add that 'the case a < 1 < r₀ still has no blind reconstruction'; B's Lemma 5.3 (finished after H) proves that case, and the sixth-pass
  verdict records the dependence as closed, so the paper adopts m2's credit wording (Lemma 8.21 is the argument of Lemma 8.16, not an independent route) but
  not that parenthetical. H's 18.3 (large targets) is the rounding corrected to 18.32 above.
- H's m6 compares with 'a power γ^{0.57}', i.e. 0.0544γ^{0.0687} times γ^{1/2}; the paper states the fit as 0.0544γ^{0.0687} for the ratio to γ^{1/2}.

**Open points for the paper auditors.**
1. Check the two new ‡ details and the roundings 4.32·10⁻⁶ and 18.32 (items 1–3 above), and items 4 and 5.
2. Check that removing (∗) and the † of Lemma 8.11 and of the first sentence of Lemma 8.16 matches the sixth-pass verdict, and that the proofs of Proposition
   9.13 and Theorem L at the time 1 use no † statement (the bound e^{H(y)}q_v(a₁,y) ≤ e^{1/4}(40 + 8.5v^{-1/2}) of Case 6 of the proof of (22), used in
   Proposition 8.22 and in Case (d) of the far starts, rests on Corollary 8.13 and Theorem F only; the M̄ bound of Cases (c), (d) is the unmarked first step
   of Proposition 8.12, as in the ‡ paragraph of v5 after Step 5 of Theorem 9.4).
3. Check the §1.10 wording of the disclosure (one search line seen by the blind reconstruction) and of the novelty sentence (one further citing work).
4. Remark 7.10(c) (unchanged from v5) gives E₁τ = 0.451, 0.447 and 0.453 times γ⁻¹ log γ for γ = 10², 10³, 10⁴; the two quadratures of the sixth pass
   (Remark 9.19(c)) give 0.4506 and 0.4474, which agree, but 0.4574 at γ = 10⁴. Not touched in v6 (no new computation was run); flagged only.
5. The seventh pass (constructor G: the two-sided τ_C and the additive log γ of Theorem 1.1) appeared during the writing; it is unaudited and not used.
   Problem 12.4, the additive log γ and Q2(b) are therefore still stated as open in §12.
6. The thresholds γ ≥ 10^28 (Theorem N, Corollary M, Corollary 9.20's lower bound) are the write-up's; the owner's directive on constants was followed (no
   new computations; constants quoted as verified or stated as absolute).

**Reruns** (single thread, < 10 minutes each, from fresh /tmp copies; only to reproduce existing outputs): `check_F.py 2 3 4` 0.4 s, `check_F.py 1 5`
1.0 s (with PYTHONPATH=../general_data, PYTHONDONTWRITEBYTECODE=1), `f2_arrival_density.py` 160 s, `f3_f4_check.py` 5.7 s, `f3_logspace.py` 3.2 s,
`fit_peaks.py` 0.07 s, `check_R5_R6.py` 8.0 s. All outputs reproduced byte for byte, except that the two files with merged standard error
(out_check_234.txt, out_f3_logspace.txt) differ only in the script paths of the warning lines. No `__pycache__` was written into the workspace.

**Build report.** Four pdflatex passes in the fresh directory `/tmp/chemo_v6_20261210_183906` (only `main.tex` copied in, only `main.pdf` copied back):
all exit 0; final log: 0 errors, 0 LaTeX warnings, 0 package warnings, no undefined references or citations, 0 overfull and 0 underfull boxes (passes 3 and 4
print identical output); pdftotext: no '??'; pdfinfo: Title as above, Author 'Curated by Paata Ivanisvili', Creator and Producer empty (as in v5), 51 pages.

## Version 5: FINAL (2026-12-10 16:40 UTC) — both v5 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v5.md`): PASS — the replacements reproduce `main.tex` byte for byte; the merged T ≤ 3/2 wording correct (at T = 3/2 hits with τ_a
just below ½ make T − τ_a − 1 close to 0). Audit 2 confirmation (`AUDIT_paper_2_v5.md`): PASS — R1, R3 verbatim, R2, R4–R6 in substance; the '3/2 < T < 2 … not claimed'
sentence does not overclaim. Final files: `main.tex` md5 `1d55f291fdb99cb70bc380b6dd5a0094`, `main.pdf` md5 `d7cd60c55d85926e103819275b279c96`, 43 pages. Title unchanged.

## Version 5, revision 1 (coordinator, 2026-12-10 16:36 UTC) (confirmed)

Both v5 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v5.md`: R1–R6, 10 pairs; audit 2 `AUDIT_paper_2_v5.md`: R1–R6); no mathematical error; audit 1's decision:
keep (∗) (both fifth-pass checks covered the (∗) statements; only Lemma 8.16's case a < 1 < r₀ is two-audit, no blind). Revision 1 = 11 exact replacements: 4.2 twice
(a1 R1 = a2 R1); Remark 9.12(a) growth (a1 R2a; a2 R2 in substance) and §1.7 'for α ≥ γ^{−3}' (a1 R2b); the ‡ paragraph lists part (i) 14.2γ^{1/2} (a1 R3 = a2 R4);
legend: Proposition 9.13 for |x| < 2(2γ)^{1/2}, extension ‡ (a1 R4); Remark 9.14(a): Lemma 8.16 also in Steps 5(b)–(d) of Theorem 9.4; the γ^{1/2} in front of log γ
from part (iii) alone (a1 R5; a2 R5 in substance); §1.10 audit scope: the write-up's forms of Lemma 9.9 and the shells (a2 R3); Remark 9.14(d) and §§12.1, 12.5: the
obstruction for 1 < T ≤ 3/2 (merged: a1 R6 with a2's T = 3/2 case), for 3/2 < T < 2 expected but not claimed. `main.tex` md5 `1d55f291fdb99cb70bc380b6dd5a0094`;
`main.pdf` md5 `d7cd60c55d85926e103819275b279c96`, 43 pages; four pdflatex passes in `/tmp/chemo_v5_rev1_163447`: 0 errors, 0 warnings, 0 overfull or underfull boxes,
no '??'.

## Version 5 — WRITTEN, NOT YET AUDITED (2026-12-10, paper writer)

**Files.** `main.tex` md5 `034d2e9f82962748a9a0424e89959dcd` (225782 B); `main.pdf` md5 `3bf022e1dca5e1701987205338c30ced`
(814998 B), **43 pages**; `code/README.txt` md5 `4abdef0c88dbe36f00784c57753dd0c5`. Title unchanged: "On gamma-uniform L-infinity
bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions". Author line and pdfauthor `Curated by Paata Ivanisvili`;
the acknowledgment sentence the prescribed acknowledgment sentence appears once (no other company/product names, e-mails,
affiliations or URLs). Build: four pdflatex passes in a fresh /tmp directory, only `main.pdf` copied back; 0 errors, 0 warnings,
no undefined references, no '??' in the text, no overfull or underfull boxes; pdfinfo Creator/Producer empty. v4 backup of the source
was taken from git (`git show HEAD:…`, md5 8936145834ab813a69397615a93b3916); no git write command was run.

**Sources (md5).** `targets/chemotaxis-bound/constructor_E.md` 3e4201391b61cb0091b516ccca134f36; `audit_hostile_E.md`
e9a81827adfa30ccdb168171c9fba736; `blind_statements_E.md` b29d2110d5ea047e0b598af0e0c18a6e; `blind_reconstruction_E.md`
868132bdca836d677789e215b579c4b6; `AUDIT.md` (fifth pass to 'Coordinator's verdict, fifth pass') f89837d4d5f42a63222f2fcf451e4192;
`NOTE.md` 04f3d6f360ef0541d7c4e67978205b06; `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; code in `code_E/`, `code_hostile_E/`,
`code_blind_E/` (md5s below; copies are byte-identical, checked with `cmp`).

**Numbering (v4 → v5).** Sections 1–12 keep their numbers; Section 9 gains §§9.4–9.7. Intro: Theorem K unchanged; **Theorem L is new**
(‖P_t‖_{1→∞} ≤ Cγ^{1/2} log γ, γ ≥ 100, t ≥ 2; constructor's Theorem E); **Corollary M is new** (2.25e-4 γ^{1/2} ≤ N(γ,2) ≤ Cγ^{1/2} log γ
for γ ≥ 4e8, so log N(γ,2)/log γ → 1/2; constructor's Corollary E1). v4 Theorem L (Cγ^{3/4}) → **Theorem 9.4** (label `thm:Lold`, kept
as stepping stone, proof unchanged); v4 Corollary M (bracket [1/2,3/4]) removed, replaced by the new Corollary M. v4 Lemma 9.4 → 9.5,
Remark 9.5 → 9.6, Remark 9.6 → 9.7, Corollary 9.7 → 9.15. New: Lemma 9.8 (drawup, first write-up's Lemma 4), Lemma 9.9 (upcrossings = E2,
blind's proof, 0.15(1+V)γ²e^{−γ/8}), level–shell pairs (P1)/(P2) and eq. (shell), Lemma 9.10 (kernel next to a level = E3), Lemma 9.11
(angular-weighted kernel from a circle = E4, the replacement of (M2D)), Remark 9.12 (planar meaning, variant, numerics), Proposition 9.13
(two clocks = E5), proofs of Theorem L and Corollary M, Remark 9.14 (dependence, constants, log, other times, numerics).
New marker **(∗)** (`\twoaudits`): checked by two passes, but both proofs use Lemma 8.16 in the weak form A(γ) ≤ Cγ^{1/2} at levels
a ∈ [a₁,1) with r₀ > 1 (targets r₁/2 ≤ |y| < 1), checked there by the audits of the third and fifth passes and by no blind
reconstruction. Applied to Proposition 9.13, Theorem L, Corollary M. Lemma 8.16 keeps †.

**Changes.**
1. Abstract: the γ^{3/4} / [1/2,3/4] sentence replaced by the γ^{1/2} log γ bound, the exact exponent 1/2, the mechanism (hitting time of
   a circle next to the target; angular spread before the hit removes the 2-D diagonal singularity at the cost of one log), and "whether
   log γ is needed is open".
2. §1.4 after Corollary B: sup_{t≥2}‖P_t‖ ≲ γ^{1/2} log γ; sentence that Theorem L proves the order up to log γ.
3. §1.7: new Theorem L, Corollary M, the dependence paragraph (at the theorem), mechanism paragraph rewritten (fixed-time split → Theorem
   9.4; two clocks → Theorem L; delay coefficient 1). §1.9 updated.
4. §1.10: novelty (Lemma 9.11, Proposition 9.13 new for this problem; Theorem 9.4 added to the list; fifth-pass search, still 17 citing
   works); "five passes"; version-4 paragraph re-pointed to Theorem 9.4 and "the bracket"; new paragraph **"Results added in version 5"**
   (what the audit and the blind verified; F1–F5 and optional F6–F7, all incorporated; what the blind was given and did not see; which
   parts follow the blind; the ‡ extension; the Lemma 8.16 dependence); marker paragraph: Theorem 9.4 uses no †; definition of (∗).
5. After Lemma 8.16's proof: one sentence (fifth-pass audit re-derived the case a < 1 < r₀; no blind; Theorem L depends on it).
6. Remark 5.2 (route), Remark 7.16 (delay), Corollary 9.15 and the sentence after it: coefficient 1 of log γ, up to 2c^{-1} log log γ,
   optimal "on this route with an L^∞ constant K_* valid for all data" (F7); Corollary 9.15 keeps †.
7. Remark 9.6(b), (c): pointers to the two-clock proof and to the independent computation; Remark 9.7 re-pointed to Theorem 9.4.
8. §11 item (c): exponent exactly 1/2; two computations ≈ 0.055γ^{1/2}. §11 Code paragraph: the three new folders.
9. §12.1: Theorem L gives the conjectured order for t ≥ 2; T ∈ (1,2) and t ≥ 1 unchanged. §12.4: coefficient 1. §12.5: paragraph,
   **Problem 12.7 revised** (is the factor log γ needed, N(γ,2) ≥ cγ^{1/2} log γ? orders of N(γ,1), N(γ,T) for 1 < T < 2), discussion
   (three factors; ingredients described but unproved; numerics; no 2-D analogue of Theorem F needed). Remark 12.8: last sentence now
   points to Lemma 9.11.
Hostile fixes: F1 (Lemma 9.11's proof argues at the level of h, via strong Markov at τ_b and τ_a); F2 (Remark 9.12(a): Φ_h/(2π‖h‖) is the
planar density at radius ρ, angle 0); F3 (sentence after Lemma 9.10: H-distance of order γ); F4 (dependence: at Theorem L, Remark 9.14(a),
§1.10, mark (∗)); F5 (Remark 9.14(e): 2.198 = 0.055γ^{1/2} near |x| = 39.3; 0.052 attributed to a coarser grid); F6 ([RY, Ch. III §3] +
monotone class in the proof of Proposition 9.13); F7 (route wording).

**Code inventory (new folders; all files < 1 MB).**
- `code/exponent/` (constructor E): `constants_E.py` eea0cc82471031eddaec22152e33480e, `constants_E_out.txt` c25a9779f98535c4d7b39af8c136604c.
- `code/exponent_indep/` (hostile E): `e4_green.py` 1a4ee836c27deeba44b097bd45b4cc4e, `e4_green_out.txt` 8a0564b1b90817edbcaced49362dfce4,
  `peaks_bdf2.py` 5a6dc3613e8e1c7e9ced0605cac28bd5, `peaks_100_out.txt` 55a61d38eb16ef968658be4033aa3e22, `peaks_400_out.txt`
  78b7bdc18882873114edc098d9a9f26d, `peaks_1600_out.txt` 1501f82679e7f420299ced3be8d926f7, `peaks_1600_refine_out.txt`
  8d99e361bf50bd7f5486dc1c08363e12, `peaks_1600_dt_out.txt` 7d346caa106fae038c271b907c292c2a.
- `code/exponent_blind/` (blind E): `r3_r4_check.py` 7c6e0a9858ad83af24aaa4157295721b, `out_r3.txt` 922f45cda0170e8b54fb7d2fe15a9f37,
  `out_r4.txt` 7e993a9267eb608734e24f6eb85a809c.
- Not copied: `code_E/run_peaks.py` and its outputs (γ = 1600 value superseded; not quoted; imports `../code_blind_D`).
- Rerun (twice; the second run timed) from fresh /tmp copies, one thread (OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1, PYTHONDONTWRITEBYTECODE=1,
  timeout 900 s each): constants_E 0.1 s; e4_green 4.4 s; peaks 100 / 400 / 1600 / 1600-refine / 1600-dt: 4.0 / 23.5 / 59.6 / 30.6 /
  43.8 s; r3 (four blocks) 45.4 s; r4 0.9 s; all rc = 0. Byte-identical except the elapsed-time stamps "(Ns)" in the peaks progress lines
  and the "real/user/sys" lines that the original peaks_100/400/1600 runs appended. `code/README.txt` updated (header, numbering note,
  layout, commands with times, number map).

**Items for the auditors.**
1. ‡ The extension of Proposition 9.13 from 2a ≤ |x| < 2(2γ)^{1/2} to |x| ≤ 4γ^{1/2} (48γ and 20.1 in place of 24γ and 14.2; also
   (17.3 + 3.55 r₀) with r₀ ≤ 4γ^{1/2} in part (i)), so that far starts |z| > 4γ^{1/2} go through Steps 2–6 of the proof of Theorem 9.4
   instead of the fourth write-up's far-field proposition (which is not in the paper). Check that Steps 2–6 indeed only need |z| > 4γ^{1/2}.
2. Mixed sources: Lemma 9.9 is the blind's proof (statement with e^{−γ/8}; the audit checked the constructor's e^{−3γ/32} proof); the
   finite shell partition uses the constructor's width 2/γ with the blind's finite indexing (P2) (not literally either source); Lemma 9.11
   is the constructor's arcsinh form (3.2) with P_a(τ_b < V) in place of ε(γ,V) and the F1 argument; the large-target case of Theorem L's
   proof is the blind's (Corollary 8.7(b) + Lemmas 8.14, 8.15; claim D₁(ρ,r) ≤ 11.8, then ≤ 16γ^{1/2}).
3. Lemma 9.8 (drawup): written out from the first write-up's Lemma 4 (first-pass audit: "Correct"); proof written for the paper.
4. Marker (∗) and its definition; whether † would be preferred; the dependence sentences at Theorem L, Remark 9.14(a), §1.10, after Lemma 8.16.
5. Remark 9.12(c): the audit's "≤ 0.04" is quoted relative to the write-up's bound (3.2), i.e. with ε(γ,V) in place of P_a(τ_b < V).
6. Corollary 9.15 (†): t'_13 ≤ c^{-1}(log γ + 2 log log γ + log σ^{-1} + C); "exactly 1 on this route with a global K_*" (F7).
7. Credits paragraph "Results added in version 5": what the blind was given (statements R1–R4; Lemma 8.16 with some constant allowed;
   AUDIT.md read only to the fourth-pass verdict).
8. Constants quoted in Remark 9.14(b) (4.3e3 = printed 4259 with C_A = 60; 776 with 7.76; blind 269 + 45.1 C_A) come from proofs with a
   different far-start argument; the paper does not track its own constant.

## Version 4: FINAL (2026-12-10 15:33 UTC) — both v4 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v4.md`): PASS — R1, R2, R4a, R4b verbatim, R3 in substance; the other auditor's changes correct ('{|x| ≤ ϱ}' a real correction);
the nine replacements reproduce revision 1 byte for byte. Audit 2 confirmation (`AUDIT_paper_2_v4.md`): PASS — its fixes in place; 'clock 2𝒜_t' matches Lemma 9.1;
the ‡ paragraph correct (the first step of Prop. 8.12's proof never needs r₀ ≤ 1, so M̄ ≤ 0.0915γ² for every a ≥ r₁, r₀ > a; Steps 5(c), 5(d) ≤ Cr₀³e^{−r₀²/42});
Theorem L and Corollary M use nothing marked †. Final files: `main.tex` md5 `8936145834ab813a69397615a93b3916`, `main.pdf` md5 `52f097e19b33bddb0e163e6c5b09d279`,
37 pages. Title unchanged.

## Version 4, revision 1 (coordinator, 2026-12-10 15:25 UTC) (confirmed)

Both v4 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v4.md`: R1–R4; audit 2 `AUDIT_paper_2_v4.md`: R1a, R1b, R2–R5); no mathematical error. Audit 1's decision
on Lemma 8.16: the weak form A(γ) ≤ Cγ^{1/2} is two-pass for levels a ≥ 1 (Cor. 8.7(b)) but not for a < 1 < r₀; there Steps 5(c), 5(d) of Theorem L need only the
cruder two-pass bound M̄ ≤ 0.0915γ² (Lemmas 8.9, 8.10), so with variant A (R4a credits sentence + a ‡ paragraph after Step 5) Theorem L and Corollary M need no †.
Revision 1 = 9 exact replacements: abstract 'For γ ≥ 100 we prove … for general data and t ≥ 2' (a2 R1a; a1 R3 in substance) and '{|x| ≤ ϱ}' (a2 R1b); the remark
after Lemma 9.1 in a1 R1's wording (a2 R2 in substance); §1.7 'the clock 2𝒜_t' (a1 R2); a1 R4a (credits) and R4b (‡ paragraph); a2 R3–R5 (wording).
`main.tex` md5 `8936145834ab813a69397615a93b3916`; `main.pdf` md5 `52f097e19b33bddb0e163e6c5b09d279`, 37 pages; four pdflatex passes in `/tmp/chemo_v4_rev1_152414`:
0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'.

## Version 4 — WRITTEN, NOT YET AUDITED (2026-12-10)

**Files.** `main.tex` md5 `192361144ae937205873ca1946e4f400` (1596 lines); `main.pdf` md5 `586945d6c2b1d78b2634352c11829611`, **36 pages**
(v3: 31); `code/README.txt` md5 `7d44e89acd162ad93d96b040509cb668`. **Title unchanged:** "On γ-uniform L^∞ bounds for a Fokker–Planck flow
arising in chemotaxis-enhanced reactions". Build: four pdflatex passes in a fresh /tmp directory, only `main.pdf` copied back; 0 errors,
0 warnings, no undefined references, no "??", no overfull or underfull boxes; PDF Author "Curated by Paata Ivanisvili", Creator and
Producer empty. The acknowledgment sentence appears once; a grep of `main.tex`, `code/README.txt`, the new code folders and this file finds
no other company, product or tool names, e-mail addresses or URLs.

**Sources** (`targets/chemotaxis-bound/`, read only): `constructor_D.md` 191c82714c3d1b388755ccfe7227ad49; `audit_hostile_D.md`
39af8aaf568284a62bd43d9ae3db0010; `blind_statements_D.md` 1f2b574d9c200cb3946f008ab413fa5f; `blind_reconstruction_D.md`
8bb26c06860d34c3f003bb6eb2dc80b8; `AUDIT.md` 3d016d55f8628d1a497abcbf8bed988a (fourth pass and coordinator's verdict); `NOTE.md`
72087cdf9f8cd184c1fecbb1535795a9; `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5 (owner directive on constants followed: no new
constants derived; Theorem L is stated with an absolute constant, Theorem K with the two-pass constants 12.2, 1.78 and k_γ).

**Changes.**
1. New **Section 9, "General data: an angular–radial decomposition"**: Lemma 9.1 (skew product = constructor Lemma 2.1; conditional law
   proved with the blind's filtration argument; F4: non-hitting of 0 cited from Lemma 2.1(f); s > 0 as required by the blind), Lemma 9.2
   (moment bound = constructor Lemma 3.1), Theorem 9.3 (= D1, constants 12.2 and 1.78), proof of Theorem K (= D1′, with the duality step
   F2), Lemma 9.4 (bathtub with a mass constraint = constructor Lemma 4.2 = blind Lemma 4.1), proof of Theorem L (= D2: Step 0 reduction to
   t = 2 and Steps 2–6 for starts with |z| > 4γ^{1/2} follow the blind reconstruction §4.1/§4.3, credited in the text; Step 1 from D1;
   Step 2 is F3, Proposition C applied to p_1(z,·); constant not tracked), Remark 9.5 (constants: write-up 10³ via
   k_γ(30.5+5.04γ^{1/2})+700+680γ^{1/4}, blind 790, blind's 1+2√(3π) and √π; origin of 3/4; [Numerical.] the blind's mode sums),
   Remark 9.6 ((‡) 1 < T ≤ 2 with constant C(T−1)^{-1/2}, i.e. F5 written out; (†) D2′ conditional on Theorem I for t ≥ ½), proof of
   Corollary M (F1: γ ≥ 4·10^8 at T = 2; exponent by lim inf / lim sup), Corollary 9.7 ((†) D5: delay coefficient 3/2 for general data
   and 1/2 for data in a fixed disk, granting Remark 5.2 with start time 2; F6), and the lower bound 1 for the coefficient on this route.
2. **Introduction**: new §1.7 "General data" with Theorem K (data in a disk), Theorem L (all data, Cγ^{3/4}, t ≥ 2), Corollary M (exponent
   in [1/2, 3/4]) and a sketch of the mechanism; abstract (new sentence on general data); keyword "skew product"; sentence after
   Corollary B; Organization; Credits: skew product KNOWN [Ga, IM, PR, RY], Theorems K, L and Corollary M new as far as we can tell, four
   passes, new paragraph "Results added in version 4" (what the audit and the blind verified, the six minor and one major change, the failed
   lemma (M2D), the blind's exposure to the claims-only summary), and the dependence of Theorem L on Lemma 8.16 (†) only through A(γ) ≤ Cγ^{1/2}.
3. Remark 5.2 (route): start time 2, lower bound −17 for γ ≥ 4·10^8, coefficient ≤ 3/2 for general data; no (M2D) clause (F6). Remark 7.16
   (delay): sentence on 3/2 and 1/2.
4. Section 11 (numerics): item (c) and the paragraph "Code" (new folders). Section 12: §12.1 last sentence (upper bounds now γ^{3/4} for
   t ≥ 2); §12.4 delay paragraph; §12.5: the paragraph on the linear flow replaced by the new bracket, new **Problem 12.7** (exact
   non-radial exponent; numerically about 1/2 up to a logarithm; is sup_{t≥1} ≤ Cγ^{3/4}?), new **Remark 12.8** ((†) the lemma (M2D) is
   FALSE: p_v(y,y) ≥ 0.008/v for v ≤ 2γ^{-2}; the conditional γ^{1/2} log γ bound is vacuous; F7).
5. Bibliography: [Ga] Galmarino 1963 and [PR] Pauwels–Rogers 1988 added.

**Numbering v3 → v4.** Subsections 1.7–1.9 → 1.8–1.10; new Section 9; v3 Section 9 (half-time) → 10 (Lemma 9.1 → 10.1, Remark 9.2 → 10.2);
numerics 10 → 11; open problems 11 → 12 (Conjecture 11.1 → 12.1, Problem 11.2 → 12.2, Remark 11.3 → 12.3, Problems 11.4–11.6 → 12.4–12.6).
Theorems A–J, Sections 2–8 and Tables 1–2 keep their numbers.

**Code inventory (version 4).** New `code/general_data/` (byte-for-byte copies of `targets/chemotaxis-bound/code_blind_D/`, blind
reconstruction D; `cmp` checked): `radial_modes.py` 690a3f8e7ba8c0530469e5c9325ca7e6 (6267 B), `out_far.txt` 06c6418e32376af9405933fdf8b6ccd8,
`out_fourier_100.txt` 70e150c3976ba6002189b8ecfbff9bfc, `out_fourier_400.txt` d1d3127c64adef21fdbd5872486b0454, `out_fourier_400_refine.txt`
425188c19f2d96d4fc5896a5bc5f4034. New `code/general_data_indep/` (copies of `code_hostile_D/`, hostile audit D): `constants_D.py`
416bde42b3311cf45584706012e1fe9d, `constants_D_out.txt` 6e7471bdc21ce40b46fbe687ba573046. All files < 7 kB. Rerun twice from fresh /tmp copies
(one thread, PYTHONDONTWRITEBYTECODE=1, timeout 900 s): constants_D 0.1 s; far 1.7 s; fourier 100 34.2 s; fourier 400 139.4 s; refine 7.5 s.
All outputs reproduced byte for byte except the elapsed-time stamps "(Ns)" in the progress lines of the fourier runs; constants_D's stdout
equals its output file. Not copied (not quoted): the audit's `skew_product_2d.py`, `radial_theta.py` and the blind's `mc_theta.py`.
`out_far.txt` is kept with its script but not quoted. `code/README.txt` updated (header, numbering note, layout, commands, times, number map).

**Items for the auditors.**
1. Proof of Theorem L is a composite: near field from the write-up (D1 with s = 1), far field from the blind reconstruction (its Steps,
   rewritten here with the paper's lemma numbers); check Step 3 (pathwise bound R*_1 ≤ r_0 + √2Δ) and Step 5(a)–(d) against Corollary 8.13, Lemmas 8.14–8.16 and
   Case 6 of §8.4. The constant is deliberately not tracked (owner directive); Remark 9.5(a) quotes 10³ (write-up, audit-checked) and 790 (blind).
2. Lemma 8.16 (†) is used in Step 5 only as A(γ) ≤ Cγ^{1/2}; its proof (decomposition τ_a = τ_1 + σ) was checked by one pass only.
3. Lemma 9.1: proof combines the blind's conditional-law argument with a measurability argument written here (localized Lipschitz drifts,
   Gronwall) — check it. Remark after Lemma 9.1 on s = 0.
4. (‡) Remark 9.6 (1 < T ≤ 2) is the writer's formulation of F5; Step 2 there uses Proposition C at time ½ after T − ½.
5. (†) Corollary 9.7 and the new sentences of Remark 5.2 are conditional on Remark 5.2 (granted, with start time 2); the lower bound −17 uses
   log((π/2)(2.25·10^{-4})^2) = −16.35.
6. (†) Remark 12.8: the proof (reversibility e^{H(w)}p_u(w,y) = e^{H(y)}p_u(y,w), continuity of the planar kernel, constants 9/64, 0.1311,
   0.004) follows the audit with e^{-1/4} in place of the audit script's cruder e^{-1}.
7. Bibliography entries [Ga] and [PR] were written from memory (volume, pages, year) and should be checked; [RY, Ch. V, §2] and
   [RY, Ch. IV, §2], [RY, Ch. IX, §2] are chapter-level pinpoints.
8. Disclosure: the blind reconstruction saw the claims-only fourth-pass summary in AUDIT.md (stated in §1.10).
9. Remark 9.5(c) numbers: 0.5731 (γ = 100), 1.0786 (γ = 400, refined grid), intermediate bound 4.10 and 12.1/12.7; README maps them.

## Version 3: FINAL (2026-12-10 14:18 UTC) — both v3 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v3.md`): PASS — R1, R3a–R3f, R4 verbatim; R2 and R5 in substance; the other auditor's changes correct (DLMF 8.2.6; Lemma 8.16
uses Prop. 8.12; ε(400) = 0.0147, which its own report had wrongly accepted as 0.0148); the 14 replacements are the whole diff. Audit 2 confirmation
(`AUDIT_paper_2_v3.md`): PASS — R1, R2, R5 verbatim; R3 with its grid wording and 0.2171; R4 as intended; the other changes correct. Final files: `main.tex` md5
`ec2d44e6c12e9cd647910256eda2deda`, `main.pdf` md5 `8b65e9ffb98945129db5071f9a4bc7b1`, 31 pages. Title unchanged: 'On gamma-uniform L-infinity bounds for a
Fokker-Planck flow arising in chemotaxis-enhanced reactions'.

## Version 3, revision 1 (coordinator, 2026-12-10 14:10 UTC) (confirmed)

Both v3 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v3.md`: R1–R5; audit 2 `AUDIT_paper_2_v3.md`: R1–R5); no mathematical error. Revision 1 = 14 exact
replacements: Prop. 8.12 proof '4/u − 0.4267(0.2116u − 0.6437)' (a1 R1); Remark 7.4(d) the actual grid (a2 R3) with the bound 0.2171 (a1 R2; stored max 0.21705);
† on Lemma 8.11, on the explicit ε(γ) of Prop. 8.12 and on Lemma 8.16, and the two §1.9 sentences (a1 R3a–R3f); κ := γ(1+r₁)/2 defined in Lemma 8.11 (a1 R4);
credits: 'thirteen minor changes. Eleven are incorporated: …' and 'The other two concern only material that is not reproduced here: six under-rounded
constants in a proof of the write-up (Remark 11.3), and an annotation of … a script of the write-up, which does not accompany this paper.' (a1 R5 and a2 R4
merged: both agree m9 was not made; m8 concerns a proof not reproduced, disclosed in Remark 11.3); DLMF 8.2.6 (a2 R1); §1.6 'Proposition 8.12, which is
used in the proof of Theorem I; the other is false as stated … and is not needed' (a2 R2); ε(400) = 0.0147 (a2 R5). (STATUS.md's own mention of DLMF 8.2.7 in
earlier sections is historical.) `main.tex` md5 `ec2d44e6c12e9cd647910256eda2deda`; `main.pdf` md5 `8b65e9ffb98945129db5071f9a4bc7b1`, 31 pages; four pdflatex
passes in `/tmp/chemo_v3_rev1_141015`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'.

# Status — paper/chemotaxis-bound

## Version 3 — WRITTEN, NOT YET AUDITED (2026-12-10)

Version 3 awaits the two paper audits. Version 2 (FINAL, 24 pp., record below) is unchanged in git `HEAD`.

- Title (unchanged): "On gamma-uniform L^infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions".
- Files:
  - `main.tex`: md5 `3abfb3fab4e15a959fcc6e83e0390a75` (1396 lines);
  - `main.pdf`: md5 `eecbc73da71451f0a31cb1cb1e5a8b46`, **31 pp.** (version 2: 24 pp.);
  - `code/README.txt`: md5 `8a1c37f3be4c013e82b31947c34fa5f7`.
  - Version 2 in git `HEAD`: `main.tex` `2b14d8f966ed2d885bb6d92e447ba8b8`, `main.pdf` `0d3546f92c4082dc09624b781b27787c`,
    `code/README.txt` `2435f335fa4330377cad6dc6e149356f`.
- Build: four pdflatex passes in a fresh directory under /tmp; only `main.pdf` was copied here. 0 errors, 0 warnings,
  no undefined references or citations, no "??" in the text, no overfull or underfull boxes. The first builds had literal Greek
  case labels (fatal), five hyperref warnings from `\eqref` in a subsection title (fixed with `\texorpdfstring`) and four overfull
  boxes (1.6–40.5pt; removed by rewording or displaying formulas). pdfinfo: title as above, Author "Curated by Paata Ivanisvili",
  Creator and Producer empty.
- Formalities, unchanged: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, the
  acknowledgment sentence in the required wording, once. A grep of `main.tex` for company, product and tool names, e-mail
  addresses and URLs finds only that sentence (arXiv numbers only). The bibliographic database behind "seventeen works citing
  [KNRY]" is not named.

### Sources (md5 at the time of writing; all under `targets/chemotaxis-bound/`)
- `constructor_C.md` `d5397bae4bb213d687cf858089aa6801` (third write-up; 463 lines).
- `audit_hostile_C.md` `40cd017d0d179c7f0eced56c7dec866f` (VALID WITH FIXES; 13 minor fixes, §9).
- `blind_statements_C.md` `3457b15476e0975b2b7859102f717693`.
- `blind_reconstruction_C.md` `b91b9d7dd62523860908a5bb6f5e3898` (R1, R2, R4, R5 proved; R3 with constant ≤ 570; R6: (ii) false).
- `AUDIT.md` `33ee4eabbed31b81ae639a012e1aa3b5` (sections "Third pass" to "Coordinator's verdict, third pass").
- `targets/ROLES.md` `75d172d33b685f923181b853a76e43d5` (owner directive on constants followed: no constant was chased,
  improved or re-derived; values are quoted as verified).
- Code: `code_C/`, `code_hostile_C/` (copied, see below); `code_blind_C/` (not copied; the blind's constants are quoted only in
  remarks, from its report).

### Changes from version 2
1. New §1.6 and Section 8 ("The radial bound on the whole plane"), with full proofs from `constructor_C.md` and the 13 hostile fixes:
   - Theorem I (constructor Theorem 5.1): for γ ≥ 100, t ≥ 1 and radial ρ0, P_tρ0(x) ≤ max{320, 10.7 + 9.7γ^{1/4}} for all x ≠ 0;
     with Corollary B(a) the radial norm has exact order γ^{1/4} for γ ≥ 10^8 (version 2's Problem prob:radial).
   - Theorem J (= version 2's Conjecture conj:F): s f(s; y0) ≤ C_F γ^{1/2}, C_F = (1 + √(2/π)γ^{-1/2})e^{-1/2} ≤ 0.655.
   - Lemma 8.1 (Poisson–Gamma mixture; classical), Propositions 8.2 (F2a, sharp) and 8.4 (F2b), Lemma 8.3, Lemma 8.6 (flux bound),
     Corollary 8.7, Lemmas 8.9–8.11 (Girsanov bound at any level, lag, tail), Proposition 8.12 (item (iii) in the strong form;
     the value ε(100) ≤ 51.4, ε(400) ≤ 0.015 and the monotonicity marked †), Corollary 8.13, Lemmas 8.14–8.16, the proof of
     Theorem I (Cases 1–6; constructor's (α)–(ζ)), Remark 8.17 (dependency list, hostile m7; blind's variant).
   - §8.5: item (ii) of version 2's Conjecture conj:L is false as stated (Proposition 8.18, proof by exact scaling, both passes).
2. Theorem F extended to all x > 0 (e^{H(x)} q_u(x,x) ≤ 8/x² + 4/(x√u)); proof of Theorem 7.5 now via Theorem F (still †);
   Remark 7.4(a), (d) (new numerics, ratio ≤ 0.217) and (e) (blind's 4/x² + 2√2/(x√u)) updated; subsection 7.2 renamed.
3. Erratum (Remark 8.5): version 2's "sup √y p₁ ≤ 0.1962" is false; the supremum is ≥ (8π)^{-1/2} = 0.19947 (DLMF 10.40.1);
   the proved (F2b) constant is (2√e)^{-1}; the false value was used in no proof.
4. Removed: Conjecture conj:F, Proposition prop:Freduction, Lemma lem:transit, Conjecture conj:L, Remark rem:conditional,
   Problem prob:radial, the Olver sentence. Items (ii), (iii) are restated in §8.5.
5. Abstract, keywords, §1.4 (summary), §1.5, Mechanism (§1.7), Organization (§1.8), Credits (§1.9: three passes; "Results added
   in version 3" with what each check verified, the 13 required changes, the blind's exposure to the claims-only summary in
   `AUDIT.md`; novelty of Theorems I and J; markers † one pass, ‡ new in the paper, [Numerical.]).
6. Open problems (Section 11): §11.1 updated (radial order settled; open: c_rad and the decay in T; general data); §11.2
   Problem 11.2 = corrected item (ii*) with exponent H(a′) − H(a), numerics of the audit's solver [Numerical.], Remark 11.3
   († partial results quoted without proof: (ii) on [a₂,1] with c = 0.16, C = 98; (ii*) for a ≥ 2 − r₁ with C = 16.3;
   open on (1, 2 − r₁)); new §11.3 Problem 11.4 (order of τ_C outside the regime (4) of Corollary E; whether log γ is
   needed when L² < γ log γ; two-sided bound when εM0L² ≥ 20πγe^{γ/8}); §11.4 delay (Theorem I gives the same ½, ‡);
   §11.5 non-radial data.
7. Numerics section (now Section 10): item (b) (radial rate proved), item (f) (Theorem I), paragraph "Code" (new folders).
8. Bibliography: added [BMR], [BS], [DLMF], [Fe], [JKB].
9. Markers: macro `\auditonly` renamed `\onepass` (†); new `\newinpaper` (‡) and `\numerical` ([Numerical.]).

### Code inventory (new in version 3; all files < 1 MB; byte-for-byte copies, verified with `cmp`)
`code/radial_bound/` (from `targets/chemotaxis-bound/code_C/`, constructor C):
- `iii_constants.py` `b526167af621e85a44edb8fcf06f8e60`, output `iii_constants_out.txt` `d693bb1c7fba3ec896ec9afc69aeefb6`
- `check_F2b.py` `c9f298feb6d3c5e2c17a3329ad4f8841`, output `check_F2b_out.txt` `8eed7c8d99cdd8f4b807e4049df69f67`
- `check_Fprime.py` `2cadf50f1712531102aab186d490c837`, output `check_Fprime_out.txt` `525dd0eb88f767825d4a8286308102fa`
`code/radial_bound_indep/` (from `targets/chemotaxis-bound/code_hostile_C/`, hostile audit C):
- `hc_constants.py` `81d794c269aa9d017170ebf543f4dc85`, output `hc_constants_out.txt` `2cd8d88c539220f1e161094d42bb3b86`
- `hc_return_part.py` `e4c2acf1e787f63856232f778c118949`, output `hc_return_part_out.txt` `e89bd72d5760836706e48c988d64eccb`
- `hc_return_large_a.py` `fd72dae70b8b05fc43f5035f13545dc5`, output `hc_return_large_a_out.txt` `ec2b7206c1e9e949588bc8bab9881b7c`
- `hc_return_larger_a.py` `49d25b4491192c38e57e75e49671477b`, output `hc_return_larger_a_out.txt` `ac346ae7c6026901a67b517268a71c4f`

Rerun (2026-12-10, fresh copy under /tmp, one thread, `timeout 900`, PYTHONDONTWRITEBYTECODE=1): all exit 0. Times:
iii_constants 0.4 s, check_F2b 2.4 s, check_Fprime 0.7 s (with PYTHONPATH=../radial_kernel), hc_constants 0.3 s,
hc_return_part 224.7 s, hc_return_large_a 5.6 s, hc_return_larger_a 1.4 s; also radial_kernel/besq_density_sup.py 1.2 s.
Outputs identical byte for byte, except: the stored `iii_constants_out.txt` starts with two lines of a numpy RuntimeWarning
(overflow in expm1) that the original run merged from standard error, with the original path; the stored `hc_return_part_out.txt`
and `hc_return_large_a_out.txt` end with the marker lines RETDONE and LARGEDONE appended by the original commands. No number differs.
README documents this and the commands that reproduce the files. `transit_green.py` and `besq_density_sup.py` (radial_kernel/) are
kept but no longer cited; README notes that the latter produced the false 0.1962.

### Items for the auditors
1. Bibliography details written from memory, to be checked: [BMR] Potential Anal. 38 (2013), no. 3, 753–786, arXiv:1009.3513;
   [BS] 2nd ed., Basel, 2002; [DLMF] (eds. Olver, Lozier, Boisvert, Clark), Cambridge, 2010 (the book title contains the agency
   name "NIST"; it is not a company); [Fe] Vol. II, 2nd ed., 1971; [JKB] Vol. 2, 2nd ed., 1995. Also the pointers [Fe, Ch. XIII
   §1], [JKB, Ch. 29], [RY, Ch. V §1, Ch. VII §3, Ch. IX §3, Ch. XI §1], [DLMF 5.6.1, 8.2.7, 8.7.1, 10.25.1, 10.25.2, 10.29.4,
   10.40.1, 10.40.2].
2. Theorem I: its constants use the † value ε(γ) ≤ 51.4; the statement is two-pass because the blind proved max{320,
   4.46 + 3.10γ^{1/4}} independently (and an absolute constant ≤ 570 for Proposition 8.12). Check that §1.9 says this correctly.
3. ‡ items (no check saw them in this form): the sentence in Remark 7.16 (Theorem I gives the same coefficient ½); the Gaussian
   limit sentence in Remark 8.8(a); the paragraph after Proposition 8.18 on admissible exponents.
4. Presentational deviations from `constructor_C.md`, to be checked: Lemma 8.6(a) verifies the ODE for φ directly from the modified
   Bessel equation (DLMF 10.25.1) instead of DLMF 10.13; (21) is proved for μ > 1 only, and Lemma 8.1 and Propositions 8.2, 8.4
   are stated for the formula for all μ > 0; Lemma 8.9 is stated for γ ≥ 4; Lemma 8.10 quotes ≤ 0.0915 directly (the constructor's
   intermediate "= 0.09149" is 0.0914901); the equalities claimed in hostile §3 are unchanged.
5. Remark 11.3 quotes one-pass results on (ii)/(ii*) without proofs (no result depends on them); the §11.2 numerics are from the
   audit's solver only.
6. Problem 11.4 (half-time outside the regime) is my formulation of the open items in the third-pass verdict.
7. Not changed (owner directive): the constants of Theorems G, 7.13 and Corollary H (γ ≥ 4·10^20), although Theorem I would give
   other thresholds.
8. Credits wording about the blind's exposure ("a summary listing the claims ..., with a few words on the methods but without
   proofs") is based on `AUDIT.md`, section "Third pass", and its disclosure line.

**FINAL (version 2; 2026-12-09 04:56 PT).** Version 2, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1_v2.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2_v2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 2b14d8f966ed2d885bb6d92e447ba8b8, `main.pdf` md5 0d3546f92c4082dc09624b781b27787c, 24 pp. History: Version 2: draft (awaiting two paper audits)

Version 1 (13 pp.) is FINAL; its record is kept below under "Version 1 (FINAL) — history".

## Version 2 (draft, 2026-12-09)

- Target: chemotaxis-bound (N178). Version 2 adds the results of the second pass (`targets/chemotaxis-bound/AUDIT.md`,
  "Coordinator's verdict, second pass"):
  - Problem 9.2 of version 1 (`prob:kernel`) is answered positively by Theorem F: e^{H(0)} q_u(r1, r1) ≤ 16 + 4√2 u^{-1/2}, uniformly in γ > 0.
  - Theorem G: for radial probability densities and t ≥ 1, the density on the closed plateau is ≤ 320 + 34 γ^{1/4}; unconditionally it is
    ≤ 320 + 2.6 γ^{1/2}.
  - Corollary H: this order is attained on the open plateau, so the plateau supremum has exact order γ^{1/4}.
  - Also: the boundary layer bound (Theorem 7.13), and the delay coefficient ½ for nonnegative radial data, granting Remark 5.2
    (Corollary 7.15).
  - Still open: the radial bound on the whole plane, non-radial data, and Problem 10.8 (the delay). §10.2 reduces the first to
    Conjecture 10.2 plus two local estimates.
- Files:
  - `main.tex`: md5 `4ce1ea32dbc62d7b2949cef80911dda9` (1100 lines);
  - `main.pdf`: md5 `9fffb679da8b29afda2fb072f40a53af`, **24 pp.** (version 1: 13 pp.);
  - `code/README.txt`: md5 `feca1cf568840a4fa97da889e9b90a37`.
- Build:
  - three pdflatex passes in a scratch directory outside the repository; only `main.pdf` was copied here;
  - no warnings, no undefined references or citations, no overfull or underfull boxes;
  - the first build had five overfull boxes over 5pt (7.4–31.6pt); they were removed by rewording or by displaying long formulas,
    and none remains;
  - pdfinfo: title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Unchanged from version 1:
  - the title;
  - the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor`;
  - the acknowledgment, in the required wording.
  - A grep of `main.tex`, `code/` and this file for company names, e-mail addresses and affiliations finds only the required
    acknowledgment in `main.tex`. The series name of [FOT], which contains a publisher's name, was omitted.
- Version 1 files, as in git `HEAD` (commit fdbdb59f): `main.tex` md5 `cbc7021a33e1480955ccadacd97a7aef`, `main.pdf` md5
  `f40fd326798762bfeb2058789f1c1e65`, `code/README.txt` md5 `7aea7c65b5a472b90d2310710f0e6f8f`. Versions were compared on the TeX
  sources only.

### Sources (md5 at the time of writing)
- `targets/chemotaxis-bound/AUDIT.md` `b892f4c217dbdf93b7923d1784134e3f` (second-pass verdict).
- `constructor_B.md` `e620e3fced4a8cfb425c7d20f7bde1f6` (statements and proofs; scripts in `code_B/`).
- `audit_hostile_B.md` `ff3deb000618d17bc4830122f672d412` (hostile audit; fixes M1–M9; scripts in `code_hostile_B/`).
- `blind_reconstruction_B.md` `aeae89b669cca3425cb480838eec303a`, produced from `blind_statements_B.md`
  `bfcc4420608f164d3e0f9374d2f36135` (level 3: R1–R3, with version 1 of the paper as allowed reading).

### What changed from version 1
- Abstract: one sentence added on the rim kernel, the plateau bound 320 + 34γ^{1/4}, and its sharpness. Keywords: added "resistance
  forms" and "squared Bessel process".
- §1.4:
  - the summary after Corollary B notes the O(γ^{1/4}) bound for radial data near the plateau;
  - the paragraph after Proposition C now says that the radial plateau supremum is unbounded, of exact order γ^{1/4}. This replaces
    "We do not prove that the supremum … is unbounded".
- New §1.5 "The kernel at the rim and the plateau":
  - the problem of version 1 restated as (K) and answered;
  - Theorems F and G and Corollary H;
  - the two-sided bound, the delay consequence, and what remains open.
- §1.6 (Mechanism, old §1.5): a paragraph on the origin of the exponent ¼.
- §1.7 (Organization, old §1.6): rewritten; the novelty sentence moved to §1.8.
- New §1.8 "Credits, novelty and verification":
  - Credits: Proposition C is standard; Lemma 7.3 is the standard resistance-form estimate ([Ku], [BCK]), whose "use for the present
    problem is new as far as we can tell".
  - Novelty: Theorems A, D, F, G, 7.13 and Corollary H.
  - Verification: the first pass, and the second pass (the hostile audit and its corrections; the blind reconstruction as independent
    confirmation, with its constants).
  - (†) marks audit-only items; conjectures, the conditional sketch and numerics are not results.
- Remark 5.2: two sentences added. K_* is used only on the closed plateau; for nonnegative radial data Theorem G gives the coefficient ½.
- New §7 "The radial kernel, the plateau and the boundary layer" (full proofs):
  - §7.1: the radial diffusion and (D1)–(D2); Lemma 7.1; (16)–(18);
  - §7.2: Lemmas 7.2–7.3, the proof of Theorem F, Remark 7.4, Theorem 7.5;
  - §7.3: Lemmas 7.6–7.8 and Proposition 7.9;
  - §7.4: the proof of Theorem G, (20), Remark 7.10;
  - §7.5: Lemma 7.11, Proposition 7.12, Theorem 7.13, the proof of Corollary H, Remark 7.14;
  - §7.6: Corollary 7.15 and Remark 7.16.
- §8 (half-time, old §7): unchanged.
- §9 (numerics, old §8):
  - items (f) and (g) gain one sentence each, citing Theorem G and Corollary H, and Corollary 7.15;
  - the code paragraph names `radial_kernel/` and `radial_kernel_indep/`.
- §10 (open problems, old §9):
  - §10.1: the last sentence after Conjecture 10.1 now gives the new upper bounds;
  - the old §9.2, Problem 9.2 and its discussion, is replaced by §10.2 "The radial bound beyond the boundary layer": Conjecture 10.2
    (old Lemma F), Proposition 10.3, Lemma 10.4, Conjecture 10.5, Remark 10.6 (conditional sketch) and Problem 10.7. The example H̃
    of the old §9.2 moved to Remark 7.4(a);
  - §10.3: the paragraph after Problem 10.8 is rewritten (Corollary 7.15, and the time-integrated I_1 as a direction);
  - §10.4: one paragraph added after Problem 10.9 (the gap γ^{1/2} to γ for general data, and why a two-dimensional analogue of
    Theorem F is needed).
- Bibliography: [BCK], [FOT], [IM] and [Ku] added; 12 items.

### Numbering changes
- Unchanged: Theorems A and D, Corollaries B and E, Proposition C, §§1.1–1.4, every numbered item of §§2–6, equations (1)–(15),
  and Tables 1–2.
- §1.5 is new; old §1.5 → §1.6 and old §1.6 → §1.7; §1.8 is new.
- Old §7 → §8 (Lemma 7.1 → 8.1, Remark 7.2 → 8.2; equations (16), (17) → (21), (22)). Old §8 → §9.
- Old §9 → §10:
  - Conjecture 9.1 → 10.1;
  - Problem 9.2 (`prob:kernel`) is removed; it is (K) of §1.5, answered by Theorem F;
  - Problems 9.3, 9.4 → 10.8, 10.9.
- Lettered results: Theorems F, G and Corollary H are stated in §1.5 and proved in §7.
- Constructor's numbering → paper:
  - Theorem K → Theorem F; Theorem P → Theorem G; Corollary LB → Corollary H;
  - Lemmas R1, R2 → Lemmas 7.2, 7.3;
  - Theorem K′ → 7.5;
  - Lemma V → Step 1 of Lemma 7.6;
  - Lemmas H, E, W → 7.6, 7.7, 7.8; Proposition A → 7.9;
  - Lemma H_a → 7.11; Proposition A_a → 7.12; Theorem P′ → 7.13; Corollary D → 7.15;
  - Lemma F → Conjecture 10.2; (F2) → (F2a), (F2b) and Proposition 10.3;
  - (L)(i) → Lemma 10.4; (L)(ii)–(iii) → Conjecture 10.5; the conditional statement → Remark 10.6.
- The blind's Lemma N corresponds to Lemma 7.1.

### Item table (second pass)
Categories:
- **both**: verified line by line by the hostile audit and also proved independently by the blind reconstruction;
- **hostile-only**: verified by the hostile audit, with no counterpart in the blind reconstruction (marked † in the paper when it is a
  result);
- **blind-only**: appears only in the blind reconstruction; reported in remarks and not used in any proof;
- **new in the paper**: written for version 2; neither check saw it in this form.

| Item (version 2) | Content | Category | Basis |
|---|---|---|---|
| Thm. F (§1.5, proof §7.2) | e^{H(0)}q_u(x,x) ≤ 8/x² + 4/(x√u) for x ≤ r1, all γ > 0; answers (K) | both | constructor Thm. K; blind R1 (variant in Rem. 7.4(e)) |
| Lemmas 7.2, 7.3 | resistance inequality; one-ball bound max{4/m(B), 2θ/t} | both | constructor R1, R2; blind Lemma 1 (2/m(B), 4ρ/u) |
| Thm. G (§1.5, proof §7.4) | plateau ≤ 320 + 34γ^{1/4}; unconditionally 320 + 2.6γ^{1/2} | both | constructor Thm. P; blind R2: max{320, 5.1 + 7.0γ^{1/4}} |
| Cor. H (§1.5, proof §7.5) | ≥ 2·10⁻³ γ^{1/4}T^{-1/2} on the open plateau, γ ≥ 4·10²⁰ | both (statement); hostile-only (the proof, via Thm. 7.13) | constructor Cor. LB (fix M5); blind R3 from γ ≥ 10⁸ with 4.9·10⁻³ |
| Lemma 7.1, (16) | radial formula; start uniform on a circle | both | constructor §1; blind Lemma N |
| (19) | off-diagonal bound on [r1/2, r1]² | both | constructor §7; blind proof of R2 |
| (17), (18) | inward pairs; first passage | hostile-only (content); new in the paper (a.e. form of (18) via Tonelli) | constructor §8.1 |
| Rem. 7.4(a)–(c) | flatness only; limits as u → ∞ and u → 0; off-diagonal | hostile-only | fix M3(a); H̃ example from version 1, §9.2 |
| Rem. 7.4(d) | numerics: ratio ≤ 0.241; √u·kernel 0.40 → 0.8; gap 29.26 vs 2j_{1,1}² | hostile-only (numerics reproduced) | fix M3(b); `kernel_check`, `rim_kernel` |
| Rem. 7.4(e) | blind's variant of Thm. F | blind-only | blind R1 |
| Thm. 7.5 | K′: factor e^{K²/2} on (0, r1 + Kγ^{-1/2}] | hostile-only | constructor K′ |
| Lemma 7.6 | Girsanov bound for the hitting density of the rim; (b) in measure form; (c) | hostile-only; new in the paper (measure form of (b), one-line Step 1) | constructor V, H; fix M1 |
| Lemma 7.7 | E_xτ ≤ 1.5γ⁻¹ log γ | hostile-only | constructor E |
| Lemma 7.8 | window bound for τ_1 | hostile-only | constructor W |
| Prop. 7.9 | ≤ 25γ^{1/4} (proof: 22.2); unconditionally √2 + 1.9γ^{1/2} | hostile-only | constructor A; fix M2 |
| Rem. 7.10(a)–(c) | kernel form; balance; no T-decay; numerics | hostile-only | fix M9; `prop_a_check`, `e2e_check`, `hitting_check` |
| Rem. 7.10(d) | blind constants 5.1 + 7.0γ^{1/4} and 5.2γ^{1/4} | blind-only | blind R2 |
| Lemma 7.11, Prop. 7.12 | H_a (written as the strict bound < 1.25e^{K²/2}γ), A_a ≤ 30e^{K²/2}γ^{1/4} | hostile-only | constructor H_a, A_a; fix M2 in A_a |
| Thm. 7.13 | boundary layer: 320 + 3e^{K²/2} + (34 + 28e^{K²})γ^{1/4} | hostile-only (statement); new in the paper (proof via (18) below the target, Cauchy–Schwarz and continuity) | constructor P′ |
| Rem. 7.14 | blind's proof of Cor. H from γ ≥ 10⁸ | blind-only (not checked by the audit) | blind R3 |
| Cor. 7.15, Rem. 7.16 | I_1 = O(γ^{1/2}); delay ½ log γ + log σ⁻¹ + 10.3, granting Rem. 5.2 | hostile-only; new in the paper (the constant 10.3) | constructor D, §9; fix M7 |
| Conj. 10.2 and its numerics | arrival density s f(s) ≤ C_F γ^{1/2} | conjecture; numerical | constructor Lemma F; `lemmaF_check` |
| Prop. 10.3 | (F2a) + (F2b) ⇒ Conj. 10.2, with C_F = max{1.53C₂, 2.16C₂′}; (F2a) for x ≤ 2(μ+1) | hostile-only; new in the paper (the explicit C_F formula) | constructor §8.3; fix M6 |
| Lemma 10.4 | transit integral ≤ 3.32/(γ(a − r1)) and ≤ 9/γ | hostile-only | constructor (L)(i); fix M4 |
| Conj. 10.5, Rem. 10.6, Probl. 10.7 | local estimates; conditional sketch; problem | conjecture / sketch (labelled); new in the paper (formulations; scaling for a > 1 in Rem. 10.6) | constructor §8.3 |
| §1.5–1.8, §10.1, §10.3, §10.4 additions, Rem. 5.2 addition | summaries and direct consequences | new in the paper | — |

### Hostile-audit fixes (all applied)
- M1: Lemma 7.6(c) uses the prefactor 0.307 (exact value 0.30614); 0.307·2.786 ≤ 0.86 ≤ 0.9.
- M2: Proposition 7.9:
  - window left end 0.606 and coefficient 0.94 (0.931 rounded up);
  - window term 1.88√(γλ) + 15.7γ^{1/4}, λ = 1/(1.88√γ);
  - total (2.75 + 15.7 + 3.74)γ^{1/4} ≤ 22.2γ^{1/4}.
  The same change is made in Proposition 7.12: 2.75 + 27e^{K²/2} ≤ 30e^{K²/2}.
- M3: Remark 7.4(b) gives the limit in (0, 4) for γ > 8 and 0 for γ ≤ 8. Remark 7.4(d) writes 2j_{1,1}² with j_{1,1} = j′_{0,1}.
- M4: Lemma 10.4 uses 3.32 and 0.1338 (1/0.114 ≤ 9).
- M5: proof of Corollary H: μ′ ≥ 1.7·10¹⁰.
- M6: the sentence after Proposition 10.3 and Problem 10.7 name both missing bounds: (F2a) for x > 2(μ+1), and (F2b) on its whole
  range. §1.5 (last paragraph) says that only one of the two bounds is proved, and only on part of its range. §1.8 refers to "a
  precise statement of what Conjecture 10.2 still needs". Proposition 10.3 claims (F2a) only for x ≤ 2(μ+1).
- M7: Corollary 7.15 is for 0 ≤ ρ_0 (nonnegative radial data), and so is the sentence added to Remark 5.2.
- M8: the sharpness of Theorems G and 7.13 is attributed to Corollary H, not to Theorem A(ii) (§1.5, §10.1).
- M9: the hitting-density maxima in Remark 7.10(c) (0.549, 0.451, 0.452, 0.471 γ for γ = 35, 10², 10³, 10⁴) come from the audit's
  independent solver (`hitting_check`), not from the constructor's overflowing values.

### code/ (new in version 2)
Copies of the scripts cited in §7 and §10.2, each with its stored output. They are byte-identical to the originals in
`targets/chemotaxis-bound/`. On 2026-12-09 every script was rerun in a scratch directory, and every output was reproduced byte for byte
with empty standard error.
- `radial_kernel/` (from `code_B/`):
  - `rim_kernel.py` → `rim_kernel_output.txt`;
  - `transit_green.py` → `transit_green_out.txt`;
  - `besq_density_sup.py` → `besq_density_sup_out.txt`;
  - `lemmaF_check.py` → `lemmaF_out.txt` and `lemmaF_out_1e4_b.txt`.
- `radial_kernel_indep/` (from `code_hostile_B/`, written independently during the audit): `constants_check`, `kernel_check`,
  `hitting_check`, `prop_a_check` and `e2e_check`, each `.py` with its `_out.txt`.
- `README.txt`:
  - renumbered (Sections 9, 10.1, 10.3, Conjecture 10.1);
  - author line "Curated by Paata Ivanisvili";
  - mpmath (1.3.0) added to the requirements;
  - layout, commands and run times for both new directories, and the map from paper items to output files.
- `code_blind_B/` is not copied: the paper describes the blind's arguments but does not cite its scripts. No `__pycache__`; every file is
  under 10 KB.

### Flagged items
1. Constants corrected while writing. None changes a stated result:
   - 34 + 28e⁴ = 1562.748, so the layer bound in the proof of Corollary H is 342.2 + 1562.8γ^{1/4}; the constructor and the audit had
     1562.7. The mass bound 0.0983 is unchanged.
   - Lemma 7.11: the value at t_0 is 1.24902e^{K²/2}γ at γ = 100, so the paper writes "< 1.25"; the constructor wrote ≤ 1.2490.
   - Lemma 7.8: δ_0γ^{3/2} = 18.976 at γ = 100; the constructor had 18.97. The bound 19 is unchanged.
   - Lemma 7.6(c) is written with 0.04289γ and 0.01918γ; the exponent −0.0237γ is unchanged.
2. Proof details new in the paper, which neither check saw in this form:
   - Lemma 7.6(b) as a measure statement (continuity of ψ_γ, the Markov property, a partition), and Step 1 via V ≥ b′/2;
   - (18) in a.e. form, with continuity used in the proofs of Theorems G and 7.13; Theorem 7.13 applies (18) below the target and then
     Cauchy–Schwarz;
   - the constant 10.3 in Corollary 7.15 and the formula for C_F in Proposition 10.3;
   - the scaling remark for a > 1 in Remark 10.6, and the sentence on avoiding (D2) by killed Sturm–Liouville problems, after the
     blind's route.
3. The bibliographic data of the new entries [BCK], [FOT], [IM] and [Ku] were written from memory and not checked against the sources.
   Publisher names are omitted, as in version 1. [Ku] and [BCK] are cited without pinpoint locations.
4. Remark 7.4(b): the small-u asymptotic is stated without proof, as standard.
5. Numerics: the γ = 10⁴ row of the Conjecture 10.2 numerics covers only γT ≥ 100; the de Hoog runs at smaller γT timed out. The paper
   states only the two computed values, and `README.txt` says so.
6. The novelty statement in §1.8 rests on the literature searches recorded in the first pass and in `constructor_B.md` §10
   (2026-12-09). No new search was run for this draft.
7. The page count grows from 13 to 24 pp.

## Version 1 (FINAL) — history

- **Result.** Theorem A answers [KNRY, JEMS 2023, Remark 6.3] in the negative: no γ-free bound ‖ρ(t)‖_∞ ≤ C‖ρ₀‖₁ (t ≥ 1) holds for the flat-top Fokker–Planck flow.
  - For γ ≥ 10⁸ and 1 ≤ T ≤ 10⁻⁴γ^{1/2}: ‖ρ(T)‖_∞ ≥ 4.5·10⁻⁴γ^{1/2}/T, and ≥ 4.9·10⁻³γ^{1/4}T^{-1/2} for radial data.
  - Also proved: the radial half-time bound τ_C > L²/(82γ).
  - Verified in targets/chemotaxis-bound/AUDIT.md.
- **Paper.** main.tex / main.pdf (13 pp.), "On γ-uniform L^∞ bounds for a Fokker–Planck flow arising in chemotaxis-enhanced reactions", author line "Curated by Paata Ivanisvili". The code, commands and outputs for the numerics are in code/.
- **Audits.** audit 1: PASS WITH MINOR REVISIONS; audit 2: PASS WITH MINOR REVISIONS; revisions applied, (History) awaiting confirmation.
- **Revisions.** REVISIONS.md.
- Paper audit 2 re-review: **PASS** (2026-12-06 05:57 PT); optional nits: Table 2 (10⁵,1), δ=0.3 entry 0.6145 vs 0.6144 over the exact window;
  '(solver (I))' in the peak-window sentence; README.txt links to targets/ files. Paper audit 1 re-review: **PASS** (2026-12-06 06:28 PT).
- Status: **FINAL** (passed two independent paper audits).

**Present files (checked on 30 December 2026, 08:48 PT):** after the change of the acknowledgment sentence on 22 December 2026, 15:18 PT `main.tex` has the md5 73ba0e805b33969fbee3d9d04b6390c6, and `main.pdf` has 72 pages; a new build of this text gives the same PDF text. The md5 values above are those of the text before that change.
