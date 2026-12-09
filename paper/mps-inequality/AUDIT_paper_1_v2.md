# Paper audit 1, version 2: `paper/mps-inequality/` (N138)

Audited files: `main.tex` (md5 `0e6caafc60fda57d8b89a33fc7591a1d`) and code from commit `1a961cfd`, and the working-tree `main.pdf` (md5 `5be0c04d8a39c399b49a85a20d490799`; not committed, see §7), against version 1 (`724d6d11`) and the record in `targets/mps-inequality/` (`AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`) plus `STATUS.md`. Scratch work is in `code_audit1_v2/`. Third-party sources were kept in `/tmp` only.

## Verdict: **PASS WITH FIXES**

The mathematics of version 2 is correct. Every new statement matches the record and none is strengthened. Every proof in Section 6 checks line by line, and all constants recompute independently. The required fixes concern citations and four numbers in Remark 6.11. None of them affects a theorem, proof or constant.

## Required fixes

Each fix gives the location, the exact old text (unique in `main.tex`) and the exact new text.

**F1. Proof of Lemma 6.2 (`lem:bessel`), Montgomery–Vaughan citation.** The inequality used is Theorem 2, inequality (1.6), of [MV]: |Σ′_{r,s} u_r ū_s/(λ_r−λ_s)| ≤ πδ⁻¹ Σ_r |u_r|², with δ = min_{r≠s}|λ_r−λ_s|. Theorem 1 of [MV] is the cosecant version, so the paper should cite Theorem 2. The bibliography entry was checked against the paper (J. London Math. Soc. (2) 8 (1974), 73–82) and is correct.
- Old: `By the generalized Hilbert inequality of Montgomery and Vaughan \cite{MV}, $|\sum_{k\ne l}b_k\bar b_l/(\mu_k-\mu_l)|\le\pi\sum_k|b_k|^2$`
- New: `By the generalized Hilbert inequality of Montgomery and Vaughan \cite[Theorem~2, inequality~(1.6)]{MV}, $|\sum_{k\ne l}b_k\bar b_l/(\mu_k-\mu_l)|\le\pi\sum_k|b_k|^2$`

**F2. Remark 6.11 (`rem:numerics`), first paragraph.** ε⁻² + 2 log(1/ε) + 2.47 at ε = 0.12 equals 76.15497… (also printed as 76.1550 by `bounds_check.py`). The remark ends with "Values are rounded to the digits shown", so 76.16 is wrong.
- Old: `against the bound $\eps^{-2}+2\log\frac1\eps+2.47=76.16$.`
- New: `against the bound $\eps^{-2}+2\log\frac1\eps+2.47=76.15\ldots$.`

**F3. Remark 6.11, second paragraph: random-phase upward leakage.** The sentence covers all three named scripts (`dual_check.py`, `dual_indep.py`, `dual_indep_C.py`). The figure 0.117 holds only for `dual_check.py`, where the maximum is 0.1166 (run of 32 with 32 frequencies above). In `protected_runs_indep/dual_indep.txt`, with η = 0.03, ε = 0.25 and random phases, the run {1,…,64} with 2^15 frequencies in ½+ℤ above it has upward leakage **0.2132** (row `Thm B a=  64 u=rand`, `leak(theta=0.5, 2^15 pts)=0.2132`). This exceeds the stated 0.117 and is still far below the bound 6.762. The largest value over both scripts for runs of length at least 32 is 0.2132. The claims "sup norms at most 2.80" (both scripts give at most 2.793) and "relative errors at most 0.127" (at most 0.127) remain true.
- Old: `and the upward leakage is at most $0.117$ for runs of length at least $32$`
- New: `and the upward leakage is at most $0.214$ for runs of length at least $32$`

**F4. Remark 6.11, second paragraph: T₀ contribution.** For the configuration of `dual_indep_C.py` (a = 500, b = 16384, τ = ½, u_n = (−1)ⁿ), the T₀ contribution is (1/π)Σ_{k=0}^{499}Σ_{n=0}^{16383} 1/((501+n)(n+k+3/2)) = **0.51149993**. I evaluated it exactly with digamma functions (`code_audit1_v2/t0_check.py`); the script prints 0.5115. Rounded to the digits shown, this is 0.511, not 0.512. "Within 4%" stays true, since the ratio to the bound 0.52792 is 0.9689.
- Old: `the contribution $0.512$ of $T_0$`
- New: `the contribution $0.511$ of $T_0$`

**F5. Section and lemma numbers of the survey [JS].** The bibliography entry cites the published survey (Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76, DOI 10.21494/ISTE.OP.2024.1173), which is open access and was checked. Its numbering differs from arXiv:2311.17714v1:

| Item | arXiv v1 | Published |
|---|---|---|
| Section with the McGehee–Pigno–Smith proof | §3.3 | §3.2 (its §3.3 is "Strongly multidimensional sets") |
| MPS theorem | Theorem 3.9 | Theorem 3.8 |
| Dual-function lemma | Lemma 3.11 | Lemma 3.9 |
| Lemmas used in its proof | Lemmas 3.12–3.17 | Lemmas 3.10–3.15 |
| Lemma defining g_{j,k} | Lemma 3.15 | Lemma 3.13 |

§2.2 is the same in both versions. The lemma numbers in the paper are explicitly marked as arXiv v1 numbers and are correct for v1. However, `\cite[\S3.3]{JS}` appears twice with no qualifier, and for the cited (published) version it points to the wrong section. The factor-3 slip noted in the paper is also in the published version ("≤ 3η Σ 2^{−j}" in the proof of (2) in Lemma 3.9). Replace:
- (a) §1.3, paragraph after Corollary E. Old: `in the form of the survey \cite[\S3.3]{JS}, built from $\Gamma$ alone`. New: `in the form of the survey \cite[\S3.2]{JS}, built from $\Gamma$ alone`
- (b) §1.6 (Credits and novelty). Old: `in the form of the survey \cite[\S3.3]{JS}, with the ranks of a run in $\Lambda$ as weights`. New: `in the form of the survey \cite[\S3.2]{JS}, with the ranks of a run in $\Lambda$ as weights`
- (c) Paragraph after the statement of Lemma 6.4 (`lem:mps`). Old: `in the survey \cite[\S3.3]{JS}: the dual function of Lemma~3.11 there, built in its proof through Lemmas~3.12--3.17 (in the numbering of arXiv:2311.17714v1), where the factors $g_j$ appear in Lemma~3.15.` New: `in the survey \cite[\S3.2]{JS}: the dual function of Lemma~3.9 there, built in its proof through Lemmas~3.10--3.15, where the factors $g_j$ appear in Lemma~3.13 (in arXiv:2311.17714v1 these are Section~3.3, Lemma~3.11, Lemmas~3.12--3.17 and Lemma~3.15).`
- (d) Same paragraph. Old: `In the proof of Lemma~3.11 in \cite{JS} the error`. New: `In the proof of Lemma~3.9 in \cite{JS} (Lemma~3.11 in arXiv:2311.17714v1) the error`

## Checks performed

### 1. New statements against the record (no strengthening)
I read the text diff `git diff 724d6d11 1a961cfd -- paper/mps-inequality/main.tex` (text only); it matches "What changed" in `STATUS.md`.

| Statement in version 2 | Paper constant | Record / recomputed constant | Result |
|---|---|---|---|
| Thm A: two blocks, each in one coset, Λ₁ below Λ₂ | W/313.5 | C_B + C_C = 251.5523 + 61.9352 = 313.4875 | OK |
| Thm B: bottom run, arbitrary frequencies above | 251.6 | 251.5523 | OK |
| Thm C: top run, arbitrary frequencies below | 61.94 | 61.9352 | OK |
| Thm D: any lattice run, ranks in Λ | 260.1 | 260.0688 | OK |
| Cor E: k runs ⇒ ρ ≥ 1/(260.1k); at least 1/(260.1ρ) − 1 non-integer gaps | — | follows from Thm D | OK |

- Remark 6.8 (refinements) is correct; it uses Σ_{r=ℓ+1}^{ℓ+m} 1/r ≤ log(1+m/ℓ) and min{260.1, 2x} ≤ 260.1·min{1, x}.
- Remark 6.10's blind constants match `blind_reconstruction_B.md` and `two_block_direct/constants.txt`: 916.80, 90.46, 1008, 958 and 1916 = 2·958.
- The blind reconstruction's "JKSW Theorem 1.3" pointer, which is wrong, is not used in the paper.
- "130.05" (Corollary E against Proposition 1.1(a)) is correct: 1/(260.1k) > 1/(2H_N) exactly when H_N > 130.05k.

### 2. Proofs (Section 6) checked line by line
- **Hardy-space paragraph:** correct; see suggestion S5.
- **Lemma 6.1:** correct.
- **Lemma 6.2:** the identity with b, b′ is correct, and Theorem 2 of [MV] gives the constant 2 (see F1). Lemma 6.2 is also [MV, Corollary 2, (1.8)] with T = 1 after the substitution λ_r = 2πμ_r, which gives 1 + 1/δ ≤ 2.
- **Lemma 6.3:** absolute convergence, Fubini and s_i ≥ K + i are all correct.
- **Lemma 6.4:**
  - (i) is correct.
  - (ii): ‖|f|^♮‖₂ ≤ √2‖f‖₂ and κ = 1/(1−2^{−1/2}) = 2+√2 are correct.
  - (iii): the concavity step x ≤ E_η(1−e^{−ηx}) on [0,1] and the telescoping are correct.
  - (iv): the H^∞ vanishing argument and 2β2^{−j(n)} < 4β/R(n) are correct.
- **Lemma 6.5:** |v_δ| ≤ 1 and ‖v_δ−1‖₂² = δ/(2+δ) are correct.
- **Lemma 6.6:** E₁(½) = 0.559774 ≤ 0.56.
- **Proposition 6.7:**
  - (a) and (b) are correct.
  - (c): splitting at i = (m+1)/2 and ∫_0^{1/2} log(1+1/y) dy = log(3/2) + ½ log 3 = 0.954771 < 0.955 are correct; 0.56 + 2·0.955 = 2.47.
  - (d): the inequality n_i − σ_k ≥ i+k−1, the k = 1 terms H_ℓ/ℓ, and the integral comparison (the terms decrease in both variables) are correct. The value is π²/6 and (1+π²/6)/π = 0.841909 < 0.8420. The D part is correct (Lemma 6.2, and 2ℓ < 2^{j₀+2}).
- **Proofs of Theorems A–D and Corollary E:** the hypotheses of Proposition 6.7 and Lemma 6.1 hold, and every intermediate value quoted matches `independent_checks.txt`: E_η = 58.98…, 30.35…, 60.38…; ρ₀ = 0.5786…, 0.4575…, 0.5677…; L = 23.51…, 1.6230…, 24.203… + 1.811… = 26.014….
- **Choice of parameters:** "which minimize … to the digits shown" is confirmed by a grid search in `independent_checks.py`. The grid minima are C_B 251.5516, C_C 61.93516, C_D 260.06869, all equal to the stated constants to the digits shown.
- **Packaging of Proposition 6.7:** sound. Theorem B uses (a)–(c) with ℓ = 0, Theorem C uses (a), (b), (d) with ε = 0, and Theorem D uses (a)–(d); the hypotheses on Σ are the ones each theorem supplies.

### 3. Flagged items
- **Montgomery–Vaughan:** see F1. Read from the original paper.
- **[JKSW] Theorem 1.4:** arXiv:2409.07093 has only v1. There, Theorem 1.4 is the Ingham/Nazarov statement, and the paragraph after it says that Ingham proved the L¹ inequality for T > 1/γ in [In1] and for T = 1/γ with A₁ = ½ in [In2], later improved by Mordell. The paper's citation is correct and already says "arXiv:2409.07093v1". The published version (J. Fourier Anal. Appl. 31 (2025), no. 2, Paper 23, DOI 10.1007/s00041-025-10156-9) could not be accessed; the bibliography data agrees with Crossref.
- **Survey numbering:** see F5.
- **Questions 8.1–8.3 (and 8.4–8.5):** all factual claims check out:
  - C^{(1)} = C_ℤ by translation invariance, and C(1) = inf_k C^{(k)}.
  - The dyadic-twist sets are 1-separated (junction gap 2 + θ_{i+1} − θ_i > 1) and have at most m runs.
  - For those sets Corollary E is weaker than 1/(2H_N), since 2H_N ≈ 1.39m.
  - r_N ≥ 0.92 matches Section 7.5 (0.923).
  - The cross-coset gaps in 8.3(a) are at least 1 + min{θ, 1−θ}.
  - All gaps in Table 7.1 lie in [1.58, 1.98].
  - The "within 4%" claim is true (3.1%).

  Wording suggestions are in S9–S10.
- **`bounds_check.txt` tail bound:** not used by the paper. Remark 6.11 cites `bounds_check.py` only for the J-sum (part (a)) and states 0.5234 only as a lower bound. I evaluated the double sum exactly with the closed form (1/π)Σ_{c=0}^{ℓ−1}(H_ℓ−H_c)/(ℓ−c), checked by brute force for ℓ = 1, 3, 7. At ℓ = 10⁴ it is **0.5235669 ≥ 0.5234**, and the bound is 0.5239103. The lower bound is also supported by the partial sum 0.523408 of positive terms in `checks_elementary.txt`. Part (b) of `bounds_check.txt` is indeed wrong: its partial sum 0.52277 plus "tail ≤ 2.0e−06" is below the true value by 8·10⁻⁴; see S4.

### 4. Ingham's inequality at the critical length
The reference is A. E. Ingham, *A further note on trigonometrical inequalities*, Proc. Cambridge Philos. Soc. 46 (1950), no. 4, 535–537, DOI 10.1017/S0305004100026098. The bibliography entry [In2] agrees with Crossref.

The statement, read from the publisher's public abstract, is as follows. Let f(t) = Σ_{n=N}^{N′} a_n e^{−λ_n t i} with real λ_n, λ_n − λ_{n−1} ≥ γ > 0, and γT = π. Then |a_n| ≤ (1/T)∫_{−T}^{T}|f(t)| dt for N ≤ n ≤ N′. With λ_n = 2πμ_n, μ-gaps at least 1, γ = 2π and T = ½, this is exactly (1.2): ∫_I|f_{Λ,a}| ≥ ½ max|a_j|.

The bibliography entry [In1] (Math. Z. 41 (1936), no. 1, 367–379) also agrees with Crossref. The paper's §1.2 attribution is correct.

### 5. Scripts rerun
`code_audit1_v2/rerun.sh` copies the scripts of `code/protected_runs/`, `code/protected_runs_indep/` and `code/two_block_direct/` to `/tmp` and runs them with at most 2 threads, `nice -n 10` and `timeout 600`. It then compares each output byte for byte with the stored `.txt`. The log is `code_audit1_v2/rerun.log`.
- All 8 scripts exit 0. Run times: `dual_indep.py` 255 s, `dual_check.py` 43 s, `checks_elementary.py` 27 s, `dual_indep_C.py` 24 s, the rest under 10 s.
- **All 8 outputs are byte-identical** to the stored files.
- The `.py` files are byte-identical to the originals in `targets/mps-inequality/code_B`, `code_hostile_B` and `code_blind_B`.

I cross-checked every number in Remarks 6.9–6.11 against the outputs:
- Remark 6.9:
  - leakages 0.534/1.473/2.233/2.998/3.509;
  - |T_*(−1)| = 1.157;
  - each factor 8 in L adds about 0.765, against (1/π)|T_*(−1)| log 8 = 0.766;
  - cut leakage at most 0.143.
- Remark 6.11:
  - J-sum at most 9.41 (maximum 9.4025, reproduced independently for m = 1, 2, 5, 10, 100, 1000);
  - 0.14 (0.1391);
  - eigenvalue 1.973 (1.972623);
  - sup norm 2.80 (2.793) against the bound 33.84;
  - relative error 0.127 against the bound 1.117;
  - 0.559 (0.5587) against 6.762;
  - 2.818 against 23.51;
  - downward leakage 0.495 against 1.623;
  - T₀ bound 0.528;
  - sup norm 6.46 against 58.98;
  - grid sizes 2^20 and 2^19.

All of these are correct except 76.16 (F2), 0.117 (F3) and 0.512 (F4).

### 6. Author line and hygiene
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are exact. The fresh PDF shows Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- A search of `main.tex` and the new code directories found no other company name, no e-mail address and no affiliation; `\address`, `\email` and `\thanks` are absent.

### 7. Fresh build
- I copied `main.tex` alone to `/tmp/audit1v2_build` and ran three passes of `pdflatex -interaction=nonstopmode` under `nice -n 10` and `timeout 600`; all exited 0.
- `main.log` has no warnings, no undefined references or citations, and no overfull or underfull boxes; the final pass reports no rerun request.
- The output has **17 pages**.
- I did not compare the built PDF with the committed one beyond md5, which differs only because of PDF timestamps and IDs.
- Process note: the audited version-2 `main.pdf` (md5 `5be0c04d…`) is only in the working tree, which is why `git status` reports it as modified. The `main.pdf` in commit `1a961cfd` and in HEAD is still the version-1 PDF (md5 `7cf3615c…`). After applying F1–F5, rebuild the PDF and commit it together with the source.

## Optional suggestions
- **S1 (§1.6):** change "follows from the generalized Hilbert inequality of Montgomery and Vaughan \cite{MV}" to "… \cite[Theorem~2]{MV}". Optionally add after the proof of Lemma 6.2 that the lemma is also [MV, Corollary 2, (1.8)] with T = 1.
- **S2 (§1.2):** make the [In2] pointer precise, e.g. "Ingham \cite[Theorem]{In2}"; the note has one theorem. Optionally give his normalization: gaps at least γ, γT = π, |a_n| ≤ (1/T)∫_{−T}^{T}|f|.
- **S3 (Remark 6.11):** name `protected_runs_indep/checks_elementary.py` as the source of the figures 0.14, 0.5234 and 1.973. Optionally state the exact value 0.52357 of the double sum at ℓ = 10⁴, which follows from the closed form above.
- **S4 (code directory):** add a note, for example in `STATUS.md` or a short README next to `protected_runs/bounds_check.txt`, saying that the "+tail<=" figures in part (b) are not valid bounds and are not used by the paper. Do not change the output itself, since that would break the byte-for-byte reproducibility.
- **S5 (Hardy-space paragraph):** make the continuity step explicit, e.g. "…exist almost everywhere and equal $\psi^\natural$ and, by continuity of $\exp$, $\exp(-\psi^\natural)$, which is therefore a bounded function whose Poisson integral is $G$."
- **S6 (paragraph after Lemma 6.3):** "follows from Cauchy's theorem … on the disc slit along $(-1,0]$" needs a limiting argument for general V ∈ H^∞. Say "For polynomials $V$, Lemma 6.3 also follows from …", or "Formally, …".
- **S7 (Remark 6.9, first two sentences):** "need not be bounded … We have no proof of this" reads as a claim followed by a disclaimer. Suggested wording: "We expect that without the cutoffs, that is, with $\eps=0$, the upward leakage in Proposition 6.7(c) is not bounded uniformly in the number of frequencies above the run; we have no proof of this, but numerically it grows like a logarithm."
- **S8 (proof of Proposition 6.7(d)):** add "If $\ell=0$, then $\Sigma=\emptyset$ and there is nothing to prove", because H_ℓ/ℓ is used.
- **S9 (Question 8.1):** "Does $C^{(k)}$ decay more slowly than $1/k$?" could read "Is $kC^{(k)}\to\infty$?".
- **S10 (paragraph after Question 8.1):** "would need a dual function adapted to all runs at once" states a heuristic as fact; consider "would seem to need".

## Scratch files (`code_audit1_v2/`)
- `rerun.sh` and `rerun.log`: the rerun and byte-for-byte comparison of the 8 scripts.
- `independent_checks.py` and `independent_checks.txt` (mpmath, written from the paper's formulas only):
  - constants and intermediate values, with a grid check of the parameter choice;
  - E₁(½), 0.954771 and (1+π²/6)/π;
  - the exact double sum for ℓ = 1, …, 10⁴;
  - the J-sum, using the closed form J(K,δ) = (1+δ)^K log(1+1/δ) − Σ_{k<K}(1+δ)^{K−1−k}/(k+1), checked against quadrature;
  - the other quoted numbers.
- `t0_check.py` and `t0_check.txt`: the exact T₀ contribution behind F4.

## Confirmation round (version 2, revision 1)

Checked: source commit `5662bfaa`, with `main.tex` md5 `736429ecf718872713c5643731b850d6` (the same in the commit and the working tree), and the working-tree `main.pdf`, md5 `aabd031aa76fe5f45c1aa4cced803544`, 17 pages, not committed. I also read `REVISIONS.md`, "Version 2, revision 1".

### Verdict: **PASS**

**F1–F5 are resolved, and nothing else changed.**
- I read the text diff `git diff 1a961cfd 5662bfaa -- paper/mps-inequality/main.tex`. It changes exactly six lines (6 insertions, 6 deletions), which are the paragraphs carrying F1, F2–F4 and F5(a)–(d).
- `code_audit1_v2/confirm_r1.py` (output in `confirm_r1.txt`) applies the exact old → new texts of F1, F2, F3, F4 and F5(a)–(d) above to `main.tex` of `1a961cfd`. Each old text occurs exactly once.
- The result is **byte-identical** to `main.tex` of `5662bfaa` (md5 `736429ec…` for both).
- None of the replaced texts remains in the new source: `\cite[\S3.3]{JS}`, `76.16`, `$0.117$`, `$0.512$`, the old Lemma 3.11 pointer and the unnumbered MV citation are all gone.
- Between the two commits the paper's `code/` directory, the author line, the `pdfauthor` field and the acknowledgment are unchanged. The other changed files are only audit reports, audit scratch directories, `REVISIONS.md` and `STATUS.md`.

**Fresh build.** I copied `main.tex` alone to `/tmp/audit1v2r1_build` and ran three passes of `pdflatex` under `nice -n 10` and `timeout 600`.
- All three passes exited 0.
- `main.log` has no warnings, no undefined references or citations, no overfull or underfull boxes, and no "may have changed" messages.
- The output has **17 pages**. `pdfinfo` shows Author "Curated by Paata Ivanisvili", with Creator and Producer empty.

Optional suggestions S1–S10 remain optional. The process note in §7 still applies: commit the rebuilt version-2 `main.pdf` together with the source.
