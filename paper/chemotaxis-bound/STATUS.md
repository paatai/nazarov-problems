# Status — paper/chemotaxis-bound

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
- **Audits.** audit 1: PASS WITH MINOR REVISIONS; audit 2: PASS WITH MINOR REVISIONS; revisions applied, awaiting confirmation.
- **Revisions.** REVISIONS.md.
- Paper audit 2 re-review: **PASS** (2026-12-06 05:57 PT); optional nits: Table 2 (10⁵,1), δ=0.3 entry 0.6145 vs 0.6144 over the exact window;
  '(solver (I))' in the peak-window sentence; README.txt links to targets/ files. Paper audit 1 re-review: **PASS** (2026-12-06 06:28 PT).
- Status: **FINAL** (passed two independent paper audits).
