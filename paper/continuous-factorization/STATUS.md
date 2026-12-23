Curated by Paata Ivanisvili

## Version 1.4 (19:35 PT, 22 December 2026): two credits and exact references; the paper stays FINAL

Section 1.3 now names Theorem 1.5 of L. Gerolla, M. Hairer and X.-M. Li, Nonlinearity 39 (2026), no. 11, Paper No. 115016 (arXiv:2407.13215): the factorization with a polynomial rate for σ < 1 − 1/κ, for noise that is white in time with a spatial covariance of exact order |x|^(−κ), 2 < κ < d, and small β. For κ > 4 these rates cover a part of the range 3/4 ≤ σ < 1; the paragraph "What is new" says so. The covariances of the present paper have compact support, so the statements of the paper are not contained in that theorem. The notes in Section 7 now cite `paper/coloured-noise-factorization`, Theorems 3 and 4, in place of the problem sheet. Two new references. The text was prepared by the paper audits of `paper/coloured-noise-factorization` (`patches_elsewhere/` there).
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `5818b74034e7e7122e2d0110cedb529a`, `main.pdf` md5 `cc3a56a56a3e5659ff1576a9c592ef9e`, 12 pages.
The text before (commit 807d3bcb): `main.tex` md5 `4b742d05d1cfae74d302b3421038d34f`, `main.pdf` md5 `90c2963a7ce110d149b58afdc0d71403`. The record of that text follows.

## Version 1.3 (04:17 PT, 22 December 2026): fields correlated in time; the paper stays FINAL

The last sentence of the abstract, the last sentence of Section 1.3 and the first paragraph of Section 7 no longer say that the three further cases are untouched. New: a dated note after Problem 7.1 (fields correlated in time: theorem for Gaussian fields and small β, drift m, tilted form, the two non-Gaussian classes, what stays open). The note after Problem 7.3 now says that the L¹ form is false for β between the two thresholds. The bibliography is unchanged ([N215] was already there).
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.3".
Acknowledgments: standard acknowledgment sentence.
12 pages. `main.tex` md5 `4b742d05d1cfae74d302b3421038d34f`, `main.pdf` md5 `90c2963a7ce110d149b58afdc0d71403`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `f612d548cea9772bd5fafb291e35e277`, `main.pdf` md5 `579d7b9ed7808157bebfd74ee91130af`; its record follows.

## Version 1.2 (02:25 PT, 22 December 2026): a note on the region beyond L²; the paper stays FINAL

The problem "Beyond the L² region" is answered for the model of the paper and every β below the critical value β_c, with factors on disjoint time windows and a polynomial rate (sheet N215; by-product of N214). A dated note after the problem states the result and what is not claimed.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
12 pages. `main.tex` md5 `f612d548cea9772bd5fafb291e35e277`, `main.pdf` md5 `579d7b9ed7808157bebfd74ee91130af`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `5c16ff2e15ba917f5043f457f3422e22`, `main.pdf` md5 `3b4d706f64bcc3b8a58fa290681c9dbd`; its record follows.

## Version 1.1 (00:22 PT, 22 December 2026): one credit and status sentences; the paper stays FINAL

Credit to V. Vargas (2006), Theorem 2.9, made exact: for the Brownian polymer in a Poisson environment the factorization for |y−x| ≤ A√(t−s) without a rate, in the whole L² region; with shear invariance and the Cameron–Martin formula it gives the versions without a rate for |y−x| = o(t−s) and, with tilted limits, for all endpoints. The Poisson part of Problem 7.2 is answered, with the rates of this paper, on the problem sheet N215 (`targets/polymer-factorization-poisson/AUDIT.md`). Changed: the last sentence of the abstract, one sentence of Section 1.3, two of Section 1.5, one of Section 7; a dated note after Problem 7.2. Reference [N215] added.

No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
12 pages. `main.tex` md5 `5c16ff2e15ba917f5043f457f3422e22`, `main.pdf` md5 `3b4d706f64bcc3b8a58fa290681c9dbd`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the audited text: `main.tex` md5 `8c3d1489d0c29255d154da5416a74263`, `main.pdf` md5 `07fde04473a6e4750103690818990db1`; its record follows.

# Status — paper/continuous-factorization

- Target: continuous-factorization (P131-Q2; problem N215). The question is whether the factorization formula of Hurth, Khanin,
  Navarro Lameda and Nazarov extends to the fully continuous case. It is stated in concluding remark 2 of §1 of *On a factorization
  formula for the partition function of directed polymers* (arXiv:2107.12738; J. Stat. Phys. 190 (2023), no. 10, Paper No. 165).
  Remark 1, on the full sub-ballistic regime, is also relevant.
  - §1.1 quotes remarks 1 and 2 verbatim from `data/src/P131/Factorization_discrete_v2.tex`: remark 1 is at lines 376–377 and
    remark 2 at lines 381–382 (p. 3 of the arXiv PDF). The quotation was compared with the source after whitespace
    normalisation and is identical.
  - Display (1.1) restates Theorem 2.3 of the source (lines 647–660).
  - These line numbers were corrected in revision 1 (audit 2 O8). The draft's version of this file said 375–376, 380–381 and
    646–660.
- Answer, with the scope of `targets/continuous-factorization/AUDIT.md` (coordinator's verdict, 10:03 PT): **partial (modest)**.
  - The setting is model (W): the Brownian polymer in Gaussian white noise in time, mollified in space by a bounded,
    non-negative, compactly supported φ, with d ≥ 3 and the whole open L² region.
    - This is the continuous setting of Kifer, to which HKLN compare their formula.
    - Kifer's paper itself could not be checked (paywalled). Revision 1 therefore removed the paper's parenthetical
      description of his setting (audit 2 O7).
  - In this setting the formula holds with a polynomial rate for every σ < 1, and also in the full sub-ballistic range.
  - Its tilted form holds at every endpoint, and the untilted form fails along ballistic rays.
  - **Open:** fields correlated in time (shear invariance fails, and the annealed kernel replaces p_{t−s}), non-Gaussian
    fields, and weak disorder beyond L². The abstract, §1.3 (Scope) and §7 all say this.
  - Since revision 1 (audit 1 R2), Problem 7.3 records an obstruction for the Poisson environment: [Sh26, Theorem 1.5] shows
    that the L¹ form with two infinite, overlapping factors fails at some weak-disorder points outside L². Beyond L², the
    question is therefore posed for factors on disjoint time windows.
- Paper: `main.tex` / `main.pdf`, **12 pp.** (revision 1; the audited draft had 11 pp.), titled "The factorization formula for
  continuum Brownian polymers in the sub-ballistic range".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or e-mail.
  - PDF Title and Author are set; Creator and Producer are empty (checked with `pdfinfo`).
  - Revision 1 was built with four pdflatex passes in a scratch directory (`/tmp/cf_rev1_build/`). The log has no warnings, no
    undefined references and no over- or underfull boxes. Only `main.pdf` was copied back, and there are no auxiliary files in
    the paper directory.
  - The only mention of companies or software agents is the required last line before the bibliography. A text search of
    `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/` found no other names.
  - The companion paper (N216) is cited as [PT26] with its exact title.
- Written from `targets/continuous-factorization/`: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md` and `AUDIT.md`. Revision 1 was made from `AUDIT_paper_1.md` and `AUDIT_paper_2.md`; see
  `REVISIONS.md`.
  - Constructor-to-paper numbering:

    | Constructor | Paper |
    |---|---|
    | Lemma 1 | Lemma 3.1 |
    | Lemma 2 (shear) | Lemma 3.4 |
    | Lemma 3 | Lemma 2.2 |
    | Lemma 4 | Lemma 2.3 |
    | Lemma 5, Cor. 5′ | Lemma 3.2, Cor. 3.3 |
    | Prop. 6 | Prop. 4.1 |
    | Corollary (L² form) | Cor. 4.2 |
    | Prop. 7 | Prop. 5.1 (better exponent), Remark 5.2 (constructor's exponent) |
    | Theorem 1 | Theorem 1.1 |
    | Theorem 2 | Theorem 1.2 |
    | Prop. 8 | Prop. 1.3 (proof in §6) |

  - Constants were renamed to avoid clashes:
    - 𝔪 = M/(1−ϱ);
    - p₀, q₀, M₀, c₀, K₅ in Prop. 5.1;
    - κ in Lemma 2.2(iii);
    - h = 2τ/t in the proof of Prop. 4.1.
  - Revision 1 left all numbering unchanged. All 48 labels and 17 bibliography entries were compared with a rebuild of the
    audited draft.

## Audit record
- Audited draft: commit 57eda8f, 11 pp.
  - `main.tex` md5 `2c03e970d891d62d7341e9194fe47bae`
  - `main.pdf` md5 `8129ee876d58cbf1fd9d84e5ec7d17d2`
- **Paper audit 1:** `AUDIT_paper_1.md`, md5 `8387f883b9d872d55c32d7c0548a7dae`. Verdict **PASS WITH FIXES**, with no mathematical
  error. Every lemma, proposition and remark was re-derived line by line, including the eight flagged items.
  - Its fresh build matches the committed PDF once dates and ID are masked, and the script reproduces its output byte for byte.
  - R1: credit for the sub-ballistic range, which [CNN22, Rem. B.2] asserts (abstract, §1.5, "What is new").
  - R2: Problem 7.3. The L¹ form with overlapping infinite factors requires ⟨Z^t_{0,0}Z^{0,t}_0⟩ → 1, and [Sh26, Thm 1.5]
    shows that this fails in the Poisson model.
  - R3: the wording of the second use of white noise in §1.3.
  - R4: the title of Remark 5.3.
  - R5: Lemma 2.2 at β = 0.
  - Optional suggestions O1–O7.
- **Paper audit 2:** `AUDIT_paper_2.md`, md5 `630cc6c66729ff26bed683a11e0e4304`. Verdict **PASS WITH FIXES**, with no mathematical
  error. Every proof was re-derived by hand.
  - Its rebuild is byte-identical to the committed PDF once dates and ID are masked. Its own numerical checks are in
    `code_audit2/`.
  - RF1: qualify [CNN22, Rem. B.2], since the bound of their Thm B.1 tends to zero only if |y−x| = o((t−s)^{3/4}).
  - RF2: a complete description of [Sh26].
  - RF3: add [Sh26, Thm 1.5] to Problem 7.3.
  - RF4: "four places" in §1.3.
  - RF5: the title of Remark 5.3.
  - Optional suggestions O1–O8.
- **Revision 1** (`REVISIONS.md`) applies all required fixes, using one text per passage as specified by the coordinator.

  | Passage | Text used |
  |---|---|
  | Abstract | R1 |
  | §1.5, the sentence on Rem. B.2 | RF1 |
  | §1.5, the sentence on [Sh26] | RF2 |
  | "What is new" | R1 |
  | §1.3 | RF4, with the second item worded as in R3 |
  | Title of Remark 5.3 | RF5 |
  | Lemma 2.2 | R5 |
  | Problem 7.3 | R2 (RF3 not added, since R2 contains its content) |

  - Optional suggestions applied:
    - audit 1 O1 (L² convergence of the product series);
    - audit 1 O3;
    - audit 1 O4 (= audit 2 O4);
    - audit 1 O5 (publisher of [Nu06]);
    - one note on the [CNN22] numbering (audit 1 O6 / audit 2 O2);
    - audit 2 O7 (Kifer's setting).
  - Declined: audit 2 O5, because it adds a new numerical value.
  - Applied in this file only: audit 1 O7 and audit 2 O8.
- Revision 1, 12 pp.:
  - `main.tex` md5 `8c3d1489d0c29255d154da5416a74263`
  - `main.pdf` md5 `07fde04473a6e4750103690818990db1`
- A word diff against commit 57eda8f shows 12 changed lines (38, 79, 121, 123, 138, 176, 177, 363, 368, 409, 428 and 458), all
  listed in `REVISIONS.md`.
- **Re-review of revision 1, paper audit 2** (appendix of `AUDIT_paper_2.md`, file md5 now cd7d1608…; 2026-12-08 11:22 PT): **PASS**.
  RF1, RF2, RF4 and RF5 applied; the new Problem 7.3 (audit 1's R2) covers RF3; nothing else changed; the build reproduces the
  committed PDF; no required fix remains.
- **Re-review of revision 1, paper audit 1** (appendix of `AUDIT_paper_1.md`, file md5 now 0432de5b…; 2026-12-08 11:23 PT): **PASS**.
  All five fixes applied or correctly replaced by the chosen texts; only the listed passages changed; numbering, `code/` and the
  md5 values check out; the 12-page PDF rebuilds cleanly and matches; no required fix remains.

## Fixes and where they were applied
1. Hostile audit, Prop. 8 needs β ≠ 0. Proposition 1.3 assumes 0 < β² < β²_{L²}. The sentence after it explains that δ ≡ 0 at
   β = 0, and the positivity step in §6 uses β > 0 ("since β > 0, 𝔪 > c_v").
2. Novelty is INCREMENTAL (hostile audit and coordinator). The paper credits as follows.
   - The abstract and §1.5 say that the formula with a polynomial rate for σ < 3/4 is due to Cosco–Nakajima–Nakashima
     [CNN22, Thm B.1].
   - [CNN22, Rem. B.2] (audit 1 O7). In the audited draft only §1.5 mentioned it; this file wrongly said "the abstract and
     §1.5". Since revision 1:
     - the abstract says that Cosco, Nakajima and Nakashima "also assert the full sub-ballistic range" (R1);
     - §1.5 cites [CNN22, Rem. B.2] and adds that the right side of the bound of [CNN22, Thm B.1] is, for every horizon, at
       least a positive constant times min{1, |y−x|²(t−s)^{−3/2}}, so it tends to zero only if |y−x| = o((t−s)^{3/4}) (RF1);
     - the abstract and "What is new" claim *a proof* of the full sub-ballistic statement (R1).
   - Shear invariance is known [CC18, (4.1.5)], [CNN22, (4.16)] (§1.5 and after Lemma 3.4). Since revision 1 the [CNN22]
     bibitem says that its theorem and equation numbers are those of the published version, and that (4.16) is (4.17) in the
     arXiv version.
   - [CCM20, Lemma 2.3] covers the diffusive scale (§1.5).
   - The unrefereed preprint [Sh26] is cited neutrally in §1.5, after Theorem 1.1 in "What is new", and in Problems 7.2
     and 7.3. Its description in §1.5 was completed in revision 1 (RF2); see flagged item 4 below.
   - New, as far as we can tell: the rates for 3/4 ≤ σ < 1, a proof of the full sub-ballistic statement with the explicit
     bound (1.3), the zero-displacement exponent (d−2)/(d+2), and Proposition 1.3.
3. Blind reconstruction, better exponent (d−2)/d. The evenness of R removes the first-order Cameron–Martin term. This is used in
   Proposition 5.1 and in θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d} in Theorem 1.2. The constructor's exponent (d−2)/(2(d−1)) is
   kept as Remark 5.2.
4. Blind reconstruction, M1 holds for every t − s ≥ 1 with a larger constant. Not used: the paper states t − s ≥ t₀ =
   4^{(d+2)/(d−2)}.
5. Bibliographic corrections:
   - [MSZ16] is in Electron. Commun. Probab., not EJP as in `NOTE.md`.
   - [Ju25] is in J. Eur. Math. Soc., not AoP as in `audit_hostile.md`.
   - The DOI of [Ki97] is 10.1007/s004400050100.
   - In revision 1, [Nu06] gained its publisher and place, "Springer-Verlag, Berlin" (audit 1 O5).
6. Paper audits: revision 1, as recorded above and in `REVISIONS.md`.

## Contents and status of the results
Numbering is as in the compiled paper and is unchanged by revision 1. "Verified" refers to the verdict in `AUDIT.md`. "BEYOND"
marks items beyond that verified list; both paper audits re-derived every one of them and found them correct.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of remarks 1–2; (1.1) restates [HKLN23, Thm 2.3] | from the source |
| §1.2, §2.1–2.2 | Model (W); isonormal W; chaos kernels f_n, g_n^{(a)}, h_n^{(a)}; (2.1); disjoint windows ⟹ product formula, independence and L² convergence of the product series; δ by (1.2) | from `NOTE.md` and constructor §1. The disjoint-window argument was BEYOND and was re-derived by both paper audits; revision 1 adds the one-line L² justification (audit 1 O1) |
| Remark 2.1 | Feynman–Kac identification; the tilted point-to-line functions are exponentially tilted ones | standard; not used |
| Lemma 2.2 | (i) K ≤ R(0)ρ²/(2(d−2)), and 0 < β²K < 1 gives (A) with M = 1, ϱ = β²K, so β²_{L²} ≥ 1/K; (ii) (A) for 0 < β² < β²_{L²}, and for β = 0 with M = 1 and any ϱ ∈ (0,1); (iii) sup_x E_x e^{κβ²I_∞} ≤ M/(1−κϱ) | verified (constructor Lemma 3); the β = 0 case was added in revision 1 (audit 1 R5) |
| Lemma 2.3 | Uniform exponential moments: sup_x E_x e^{γI_∞} ≤ 2e^{γR(0)η+3ρ²/(2η)}E_0e^{γI_∞} | verified (constructor Lemma 4) |
| Lemma 3.1 | Second moments are replica functionals; ‖f_n 1_G‖² = (4πt)^{d/2}∫…, independent of y; second moments ≤ 𝔪 under (A) | verified (constructor Lemma 1) |
| Lemma 3.2, Cor. 3.3 | One long gap: L_k(T) ≤ c₁k^{d/2}T^{1−d/2}max a_{l−1}a_{k−l}; point-to-line rates C_A T^{1−d/2} | verified (constructor Lemma 5, Cor. 5′) |
| Lemma 3.4, (3.1) | Shear invariance I_n^{W^u}(f) = I_n^W(f∘S_u^{×n}); (a)–(c) and translation | verified (constructor Lemma 2); KNOWN ([CC18, (4.1.5)], [CNN22, (4.16)], published numbering); proof included |
| Prop. 4.1 | Zero displacement: ⟨(A − P_τ)²⟩ ≤ C_Gτ^{1−d/2} + C_E(τ/t)²; ⟨\|A − Z^∞Z_{−∞}\|⟩ ≤ C_F t^{−(d−2)/(d+2)} for t ≥ t₀ | verified (constructor Prop. 6); exponent NEW as far as we can tell |
| Thm 1.1 | Tilted factorization at every endpoint, L¹ error ≤ C_F(t−s)^{−(d−2)/(d+2)}, t − s ≥ t₀ | verified (Theorem 1); the Poisson analogue without a rate is in [Sh26] |
| Cor. 4.2 | L² form with truncations at τ = (t−s)^{4/(d+2)}; independent factors | verified (constructor's Corollary in §5) |
| (5.1), Prop. 5.1 | ‖Z^{∞,(a)} − Z^∞‖²_{L²} = 2(𝔪 − c_a); 0 ≤ 𝔪 − c_a ≤ K₅\|a\|^{2(d−2)/d}, C_D = (2K₅)^{1/2}, 0 < \|a\| ≤ 1 | verified (the exponent of blind reconstruction Lemma 9, accepted in `AUDIT.md`). The constants p₀, q₀, M₀, c₀, K₅ as written were BEYOND and were re-derived by both paper audits |
| Remark 5.2 | Without the symmetry step: exponent (d−2)/(2(d−1)) and the corresponding θ(σ) | verified (constructor Prop. 7) |
| Remark 5.3 | Title since revision 1: "An upper bound for the drift exponent in d = 3" (RF5). For d = 3 and β > 0: e₁ − e₁^a = ‖R‖₁\|a\|/(8π) + O(\|a\|²), hence ‖Z^{∞,(a)} − Z^∞‖ ≥ β(‖R‖₁\|a\|/(4π))^{1/2}(1 + O(\|a\|)); drift exponent ≤ ½ | BEYOND (first-order computation written for the paper), re-derived by both paper audits; the constant ‖R‖₁/(8π) agrees with check (4) of `code/first_order.py` |
| Thm 1.2 | (1.3): ⟨\|δ\|⟩ ≤ C_F(t−s)^{−(d−2)/(d+2)} + C′(\|y−x\|/(t−s))^{(d−2)/d} for \|y−x\| ≤ t−s; (a) every σ < 1 with θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d}; (b) full sub-ballistic range | verified (Theorem 2 with the blind exponent). KNOWN for σ < 3/4 ([CNN22, Thm B.1]). The full sub-ballistic range is asserted in [CNN22, Rem. B.2] but is not implied by the bound of their Thm B.1. NEW: the rates for 3/4 ≤ σ < 1, and a proof of (b) with (1.3) |
| Prop. 1.3, §6 | Ballistic rays, β > 0: \|⟨\|δ\|⟩ − c_∞(v)\| ≤ C₃(t−s)^{−(d−2)/(d+2)}, C₃ = C_F + 8·3^{(d−2)/4}(𝔪C_A)^{1/2}, c_∞(v) > 0 (first chaos, Plancherel); c_∞(v) ≤ C′\|v\|^{(d−2)/d} | verified with the fix β > 0 (Prop. 8; blind M3); NEW as far as we can tell |
| §7 | Problems 7.1–7.4: time-correlated fields, non-Gaussian fields, beyond L², sharp exponents (with numerics). Problem 7.3 was reformulated in revision 1 (audit 1 R2): the L¹ form with two infinite, overlapping factors requires ⟨Z^t_{0,0}Z^{0,t}_0⟩ → 1, which fails for the Poisson environment at some weak-disorder points outside L² [Sh26, Thms 1.3 and 1.5]; beyond L² the question is posed for factors on disjoint windows | open; the numerics are evidence only |

## Items flagged for the paper auditors, with the outcome of the two audits
1. Proposition 5.1 with the exponent (d−2)/d.
   - Its symmetry step (E₀[e^{β²I(0,L)}Y] = 0 by the evenness of R) and the explicit constants p₀, q₀, M₀, c₀, K₅ are as written.
   - The better exponent was checked by the blind reconstruction and accepted by the coordinator. The hostile audit checked only
     the constructor's weaker exponent, which is now Remark 5.2.
   - Outcome: re-derived by both paper audits; correct.
2. Remark 5.3: the d = 3 Green's function with drift, e^{(a·z−\|a\|\|z\|)/2}/(4π\|z\|), the expansion of e₁ − e₁^a, and the
   Cauchy–Schwarz step e_k^a ≤ e_k.
   - Outcome: correct. Audit 2 also checked the Green's function numerically.
   - The title overclaimed; it was changed in revision 1 (RF5), and "and β > 0" was added (audit 1 O4 = audit 2 O4).
3. §1.5 says that at x = y the bound of [CNN22, Thm B.1] gives, "as far as we can see", the exponent (d−2)/(4(d−1)). This is
   taken from `audit_hostile.md`: it is derived from the displayed bound and not stated by CNN.
   - Outcome: confirmed by both paper audits.
   - Both audits also showed that the bound tends to zero only if |y−x| = o((t−s)^{3/4}), which led to RF1.
4. Descriptions of the literature that were not re-read in full for the draft, as quoted in `NOTE.md` and `audit_hostile.md`:
   [CNN22, Thm B.1, Rem. B.2, (4.16)], [CC18, (4.1.5)], [CCM20, Lemma 2.3], [Va06, Thm 2.9], [Ki97, Thm 6.1], [Si95, Thm 2],
   [Ju25], [JL26], [HKN26a] (abstract only), [Sh26], and [GRZ18, Mu22] (effective diffusivity under time correlations, §1.3
   and Problem 7.1). Outcome:
   - [CNN22]: Thm B.1 and Rem. B.2 were confirmed by both audits. Audit 1 read the accepted manuscript of the published version,
     where Rem. B.2 asserts the sub-linear range; this led to R1 and RF1.
   - [CNN22, (4.16)]: this is the published numbering; it is (4.17) in arXiv v1. Revision 1 adds a note to the bibitem.
   - [CC18, (4.1.5)], [CCM20, Lemma 2.3], [Va06, Thm 2.9], [HKN26a], [HKN26b], [Ju25], [JL26] and [GRZ18, Mu22] were confirmed.
   - [Si95, Thm 2] was confirmed by audit 1.
   - [Ki97] is paywalled and could not be checked by either audit. Revision 1 removed the parenthetical description of Kifer's
     setting in §1.3 (audit 2 O7).
   - [Sh26] is an unrefereed preprint, read in full by both audits. Its description in §1.5 since revision 1 (RF2):
     - It uses shear invariance and a Cameron–Martin estimate.
     - It works in the whole weak-disorder region of the Poisson model, in L^p for some p > 1, with factors on disjoint time
       windows. There it obtains the tilted factorization for all endpoints and the untilted one for |y−x| = o(t−s), without
       rates (Thm 1.3; Cor. 1.4 gives infinite factors in L^{p/2}).
     - For d ≥ 3 it shows that the L¹ form with two infinite, overlapping factors fails at some points of the weak-disorder
       region outside the L² region (Thm 1.5).
     - Problem 7.3 cites Theorems 1.3 and 1.5 (audit 1 R2).
5. §1.3 lists the places where the proofs use the exact δ-correlation in time. Since revision 1 it says **four places** (RF4,
   with the second item worded as in audit 1 R3):
   - the annealed point-to-point function equals p_{t−s}(y−x);
   - second moments are exponential functionals, local in time, of the difference of two independent Brownian motions;
   - the law of the noise is invariant under shears;
   - the noise in disjoint time windows is independent (§2.1).

   The first three do not survive correlations in time. The fourth survives only for windows farther apart than the range of
   the correlations. The draft said "three places", and its second item was worded so that it would survive time correlations.
   Both audits confirmed the formulation of Problem 7.1: the annealed kernel, the sheared covariance C(r, x + ru), and the
   suggested first step.
6. The disjoint-window paragraph of §2.1: contractions vanish, the product formula holds, and F and G are independent.
   - Outcome: confirmed by both audits.
   - Revision 1 adds the one-line reason for the L² convergence of the product series (audit 1 O1).
7. The explicit constants and thresholds: C_G, C_E, c₂ = d·2^{d/2+1}, C_F and t₀ = 4^{(d+2)/(d−2)} (Prop. 4.1); C′ = 2𝔪^{1/2}C_D
   (Thm 1.2); C₃ (Prop. 1.3); the bound β²_{L²} ≥ 2(d−2)/(R(0)ρ²).
   - Outcome: confirmed by both audits.
   - The β = 0 edge case of Lemma 2.2 was fixed (R5).
8. Problem 7.4: the numerical first-order values ⟨δ̃²⟩ ≈ 0.035β²t^{−1/2} and ⟨δ²⟩ ≈ β²(‖R‖₁t^{σ−1}/(2π) + 0.035t^{−1/2}).
   These are terms of order β² only and serve as evidence; no proof depends on them.
   - Outcome: confirmed by both audits.
   - Audit 2's independent large-t limit is 0.03478. The paper keeps "≈ 0.035" and does not add the new value (audit 2 O5,
     declined).

### For the confirmation of revision 1
All new texts in the paper are the auditors' own texts, except the two items below. Revision 1 adds no mathematical claim that
the audits did not supply.
- The [CNN22] note: "Theorem and equation numbers are those of the published version; its (4.16) is (4.17) in the arXiv
  version."
- The [Nu06] imprint "Springer-Verlag, Berlin".

## References
Seventeen items.
- Checked against sources kept in /tmp (arXiv TeX, not in the repository) or in `data/src/` (git-ignored):
  - [HKLN23] (`data/src/P131/Factorization_discrete_v2.tex`):
    - the quote, lines 376–377 and 381–382;
    - Theorem 2.3, lines 647–660;
    - line 664, where the formula is compared with [Si95, Theorem 2] and [Ki97, Theorem 6.1].
  - [HKN26b] (arXiv:2605.23222 TeX):
    - lines 239–240, "Kifer considered the continuous space-time setting";
    - lines 257–259, where white-in-time behaviour is called a technical condition;
    - line 494, where the extension to non-zero slopes in continuous space would be "a simple consequence of
      shear-invariance";
    - line 497.
- Bibliographic data checked on Crossref (DOI lookups) and the arXiv API:
  - [CC18] arXiv:1805.10899 (Comets, Cosco; 2018).
  - [CCM20] JSP 179 (2020), no. 3, 713–728, doi:10.1007/s10955-020-02539-7 (arXiv:1902.04104).
  - [CNN22] SPA 151 (2022), 127–173, doi:10.1016/j.spa.2022.05.010 (arXiv:2005.12689). Theorem and equation numbers are those
    of the published version; (4.16) is (4.17) in arXiv v1 (audit 1 O6, audit 2 O2).
  - [GRZ18] CMP 363 (2018), no. 2, 351–388, doi:10.1007/s00220-018-3202-0 (arXiv:1710.00344).
  - [HKLN23] JSP 190 (2023), no. 10, Paper No. 165, doi:10.1007/s10955-023-03172-w (arXiv:2107.12738).
  - [HKN26a] arXiv:2605.09377 and [HKN26b] arXiv:2605.23222: titles and authors from the arXiv API; preprints, May 2026.
  - [Ju25] JEMS (2025), published online, doi:10.4171/jems/1650 (arXiv:2307.05097).
  - [JL26] arXiv:2611.02998 (Junk, Lacoin; preprint, November 2026).
  - [Ki97] PTRF 108 (1997), no. 1, 29–65, doi:10.1007/s004400050100. Theorem 6.1 is cited as in [HKLN23]. The paper itself is
    paywalled and was not read by the writer or by either paper audit.
  - [MSZ16] ECP 21 (2016), 12 pp., doi:10.1214/16-ECP18.
  - [Mu22] AAP 32 (2022), no. 3, 2028–2062, doi:10.1214/21-AAP1727 (arXiv:1706.09345).
  - [Nu06] Probability and its Applications, 2nd ed., Springer-Verlag, Berlin, 2006, doi:10.1007/3-540-28329-3. The publisher
    and place were added in revision 1 (audit 1 O5); the publisher is per Crossref.
  - [Si95] Fund. Math. 147 (1995), no. 2, 173–180, doi:10.4064/fm-147-2-173-180.
  - [Va06] AIHP 42 (2006), no. 5, 521–534, doi:10.1016/j.anihpb.2005.08.002.
  - [Sh26]: an open-access repository record (no. 24847035). Its title, author (Y. Shmalo), date (4 December 2026) and type
    (preprint) were checked through the repository's API. It is cited as an unrefereed preprint, and both paper audits read
    it in full.
  - [PT26]: the companion paper `paper/polymer-tails/main.tex`, with its exact title.

## Reproducibility (`code/`)
`code/first_order.py` is copied from `targets/continuous-factorization/code_hostile/`; only its docstring was changed, to use the
paper's numbering. It uses d = 3 and φ = 1_{B(0,1/2)}, and runs in about 3 s. Its output is `code/first_order_out.txt`.

A rerun reproduced the output of the original script exactly, and both paper audits reproduced it byte for byte. The script
computes the β²-coefficients of the second moments of the tilted and untilted errors (Fourier integrals), and the first-order
drift constant. Evidence only; no proof depends on it.

## Checksums
- Revision 1, 12 pages:
  - `main.tex` md5 `8c3d1489d0c29255d154da5416a74263`
  - `main.pdf` md5 `07fde04473a6e4750103690818990db1`
- Audited draft (commit 57eda8f), 11 pages:
  - `main.tex` md5 `2c03e970d891d62d7341e9194fe47bae`
  - `main.pdf` md5 `8129ee876d58cbf1fd9d84e5ec7d17d2`

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 8c3d1489…, `main.pdf` md5
07fde044…, 12 pp.). Credit as recorded in `targets/continuous-factorization/AUDIT.md` and printed in the paper: σ < 3/4 with a polynomial
rate is due to Cosco–Nakajima–Nakashima, who also assert the full sub-ballistic range; new as far as we can tell: the rates for
3/4 ≤ σ < 1, a proof of the full sub-ballistic statement with an explicit bound, the zero-displacement exponent and the ballistic-ray
failure (β > 0); N215 PARTIAL (modest). Marked final 2026-12-08 11:27 PT.

(History) The draft was awaiting two independent paper audits; both returned PASS WITH FIXES. Revision 1 was awaiting confirmation by
both paper auditors; both re-reviews returned PASS.
