# Status — paper/continuous-factorization

- Target: continuous-factorization (P131-Q2; problem N215). The question is whether the factorization formula of Hurth, Khanin,
  Navarro Lameda and Nazarov extends to the fully continuous case. It is stated in concluding remark 2 of §1 of *On a factorization
  formula for the partition function of directed polymers* (arXiv:2107.12738; J. Stat. Phys. 190 (2023), no. 10, Paper No. 165).
  Remark 1, on the full sub-ballistic regime, is also relevant.
  - §1.1 quotes remarks 1 and 2 verbatim from `data/src/P131/Factorization_discrete_v2.tex`: remark 1 is at lines 375–376 and
    remark 2 at lines 380–381 (p. 3 of the arXiv PDF). The quotation was compared with the source after whitespace
    normalisation and is identical.
  - Display (1.1) restates Theorem 2.3 of the source (lines 646–660).
- Answer, with the scope of `targets/continuous-factorization/AUDIT.md` (coordinator's verdict, 10:03 PT): **partial (modest)**.
  - The setting is model (W): the Brownian polymer in Gaussian white noise in time, mollified in space by a bounded,
    non-negative, compactly supported φ. This is Kifer's continuous setting, with d ≥ 3 and the whole open L² region.
  - In this setting the formula holds with a polynomial rate for every σ < 1, and also in the full sub-ballistic range.
  - Its tilted form holds at every endpoint, and the untilted form fails along ballistic rays.
  - **Open:** fields correlated in time (shear invariance fails, and the annealed kernel replaces p_{t−s}), non-Gaussian
    fields, and weak disorder beyond L². The abstract, §1.3 (Scope) and §7 all say this.
- Paper: `main.tex` / `main.pdf`, **11 pp.**, titled "The factorization formula for continuum Brownian polymers in the
  sub-ballistic range".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or e-mail.
  - PDF Title and Author are set; Creator and Producer are empty (checked with `pdfinfo`).
  - Built with four pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files
    removed.
  - The only mention of companies or software agents is the required last line before the bibliography. A text search of
    `main.tex`, `STATUS.md` and `code/` found no other names.
  - The companion paper (N216) is cited as [PT26] with its exact title.
- Written from `targets/continuous-factorization/`: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md` and `AUDIT.md`.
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

## Fixes and where they were applied
1. Hostile audit, Prop. 8 needs β ≠ 0. Proposition 1.3 assumes 0 < β² < β²_{L²}. The sentence after it explains that δ ≡ 0 at
   β = 0, and the positivity step in §6 uses β > 0 ("since β > 0, 𝔪 > c_v").
2. Novelty is INCREMENTAL (hostile audit and coordinator). The paper credits as follows.
   - The abstract and §1.5 say that the formula with a polynomial rate for σ < 3/4 is due to Cosco–Nakajima–Nakashima
     [CNN22, Thm B.1]. They also say that [CNN22, Rem. B.2] states the extension to |y − x| = o(t − s).
   - Shear invariance is known [CC18, (4.1.5)], [CNN22, (4.16)] (§1.5 and after Lemma 3.4).
   - [CCM20, Lemma 2.3] covers the diffusive scale (§1.5).
   - The unrefereed preprint [Sh26] (Poisson environment, same shear and Cameron–Martin route, no rates) is cited neutrally in
     §1.5, after Theorem 1.1 in "What is new", and in Problem 7.2.
   - New, as far as we can tell: the rates for 3/4 ≤ σ < 1, the full sub-ballistic statement with the explicit bound (1.3),
     the zero-displacement exponent (d−2)/(d+2), and Proposition 1.3.
3. Blind reconstruction, better exponent (d−2)/d. The evenness of R removes the first-order Cameron–Martin term. This is used in
   Proposition 5.1 and in θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d} in Theorem 1.2. The constructor's exponent (d−2)/(2(d−1)) is
   kept as Remark 5.2.
4. Blind reconstruction, M1 holds for every t − s ≥ 1 with a larger constant. Not used: the paper states t − s ≥ t₀ =
   4^{(d+2)/(d−2)}.
5. Bibliographic corrections:
   - [MSZ16] is in Electron. Commun. Probab., not EJP as in `NOTE.md`.
   - [Ju25] is in J. Eur. Math. Soc., not AoP as in `audit_hostile.md`.
   - The DOI of [Ki97] is 10.1007/s004400050100.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verdict in `AUDIT.md`. "BEYOND" means beyond the verified list:
these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of remarks 1–2; (1.1) restates [HKLN23, Thm 2.3] | from the source |
| §1.2, §2.1–2.2 | Model (W); isonormal W; chaos kernels f_n, g_n^{(a)}, h_n^{(a)}; (2.1); disjoint windows ⟹ product formula and independence; δ by (1.2) | from `NOTE.md` and constructor §1; the disjoint-window argument as written BEYOND |
| Remark 2.1 | Feynman–Kac identification; the tilted point-to-line functions are exponentially tilted ones | standard; not used |
| Lemma 2.2 | (i) K ≤ R(0)ρ²/(2(d−2)), and β²K < 1 gives (A) with M = 1, ϱ = β²K, so β²_{L²} ≥ 1/K; (ii) (A) in the whole L² region; (iii) sup_x E_x e^{κβ²I_∞} ≤ M/(1−κϱ) | verified (constructor Lemma 3) |
| Lemma 2.3 | Uniform exponential moments: sup_x E_x e^{γI_∞} ≤ 2e^{γR(0)η+3ρ²/(2η)}E_0e^{γI_∞} | verified (constructor Lemma 4) |
| Lemma 3.1 | Second moments are replica functionals; ‖f_n 1_G‖² = (4πt)^{d/2}∫…, independent of y; second moments ≤ 𝔪 under (A) | verified (constructor Lemma 1) |
| Lemma 3.2, Cor. 3.3 | One long gap: L_k(T) ≤ c₁k^{d/2}T^{1−d/2}max a_{l−1}a_{k−l}; point-to-line rates C_A T^{1−d/2} | verified (constructor Lemma 5, Cor. 5′) |
| Lemma 3.4, (3.1) | Shear invariance I_n^{W^u}(f) = I_n^W(f∘S_u^{×n}); (a)–(c) and translation | verified (constructor Lemma 2); KNOWN ([CC18, (4.1.5)], [CNN22, (4.16)]); proof included |
| Prop. 4.1 | Zero displacement: ⟨(A − P_τ)²⟩ ≤ C_Gτ^{1−d/2} + C_E(τ/t)²; ⟨\|A − Z^∞Z_{−∞}\|⟩ ≤ C_F t^{−(d−2)/(d+2)} for t ≥ t₀ | verified (constructor Prop. 6); exponent NEW as far as we can tell |
| Thm 1.1 | Tilted factorization at every endpoint, L¹ error ≤ C_F(t−s)^{−(d−2)/(d+2)}, t − s ≥ t₀ | verified (Theorem 1); the Poisson analogue without a rate is in [Sh26] |
| Cor. 4.2 | L² form with truncations at τ = (t−s)^{4/(d+2)}; independent factors | verified (constructor's Corollary in §5) |
| (5.1), Prop. 5.1 | ‖Z^{∞,(a)} − Z^∞‖²_{L²} = 2(𝔪 − c_a); 0 ≤ 𝔪 − c_a ≤ K₅\|a\|^{2(d−2)/d}, C_D = (2K₅)^{1/2}, 0 < \|a\| ≤ 1 | verified (the exponent of blind reconstruction Lemma 9, accepted in `AUDIT.md`); BEYOND: the constants p₀, q₀, M₀, c₀, K₅ as written |
| Remark 5.2 | Without the symmetry step: exponent (d−2)/(2(d−1)) and the corresponding θ(σ) | verified (constructor Prop. 7) |
| Remark 5.3 | d = 3: e₁ − e₁^a = ‖R‖₁\|a\|/(8π) + O(\|a\|²), hence ‖Z^{∞,(a)} − Z^∞‖ ≥ β(‖R‖₁\|a\|/(4π))^{1/2}(1 + O(\|a\|)); drift exponent ≤ ½ | BEYOND (first-order computation written for the paper; the constant ‖R‖₁/(8π) agrees with check (4) of `code/first_order.py`) |
| Thm 1.2 | (1.3): ⟨\|δ\|⟩ ≤ C_F(t−s)^{−(d−2)/(d+2)} + C′(\|y−x\|/(t−s))^{(d−2)/d} for \|y−x\| ≤ t−s; (a) every σ < 1 with θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d}; (b) full sub-ballistic range | verified (Theorem 2 with the blind exponent); KNOWN for σ < 3/4 ([CNN22, Thm B.1]); NEW: the rates for 3/4 ≤ σ < 1, and (b) with (1.3) |
| Prop. 1.3, §6 | Ballistic rays, β > 0: \|⟨\|δ\|⟩ − c_∞(v)\| ≤ C₃(t−s)^{−(d−2)/(d+2)}, C₃ = C_F + 8·3^{(d−2)/4}(𝔪C_A)^{1/2}, c_∞(v) > 0 (first chaos, Plancherel); c_∞(v) ≤ C′\|v\|^{(d−2)/d} | verified with the fix β > 0 (Prop. 8; blind M3); NEW as far as we can tell |
| §7 | Problems 7.1–7.4: time-correlated fields, non-Gaussian fields, beyond L², sharp exponents (with numerics) | open; the numerics are evidence only |

## Items flagged for the paper auditors (statements beyond the verified list)
1. Proposition 5.1 with the exponent (d−2)/d.
   - Its symmetry step (E₀[e^{β²I(0,L)}Y] = 0 by the evenness of R) and the explicit constants p₀, q₀, M₀, c₀, K₅ are as written.
   - The better exponent was checked by the blind reconstruction and accepted by the coordinator. The hostile audit checked only
     the constructor's weaker exponent, which is now Remark 5.2.
2. Remark 5.3: the d = 3 Green's function with drift, e^{(a·z−\|a\|\|z\|)/2}/(4π\|z\|), the expansion of e₁ − e₁^a, and the
   Cauchy–Schwarz step e_k^a ≤ e_k.
3. §1.5 says that at x = y the bound of [CNN22, Thm B.1] gives, "as far as we can see", the exponent (d−2)/(4(d−1)). This is
   taken from `audit_hostile.md` (it is derived from the displayed bound, not stated by CNN).
4. Descriptions of the literature that were not re-read in full for this paper, as quoted in `NOTE.md` and `audit_hostile.md`:
   - [CNN22, Thm B.1, Rem. B.2, (4.16)], [CC18, (4.1.5)], [CCM20, Lemma 2.3], [Va06, Thm 2.9], [Ki97, Thm 6.1] and
     [Si95, Thm 2];
   - [Ju25] and [JL26];
   - [HKN26a]: abstract only;
   - [Sh26]: an unrefereed preprint; the description "shear invariance and a Cameron–Martin estimate, no rates" comes from
     the hostile audit;
   - [GRZ18, Mu22], for the effective diffusivity of the annealed path measure under time correlations (§1.3 and
     Problem 7.1).
5. §1.3 says that the proofs use the exact δ-correlation in time in three places. Also check the formulation of Problem 7.1:
   the annealed kernel, the sheared covariance C(r, x + ru), and the suggested first step.
6. The disjoint-window paragraph of §2.1: contractions vanish, the product formula holds, and F and G are independent.
7. The explicit constants and thresholds: C_G, C_E, c₂ = d·2^{d/2+1}, C_F and t₀ = 4^{(d+2)/(d−2)} (Prop. 4.1); C′ = 2𝔪^{1/2}C_D
   (Thm 1.2); C₃ (Prop. 1.3); the bound β²_{L²} ≥ 2(d−2)/(R(0)ρ²).
8. Problem 7.4: the numerical first-order values ⟨δ̃²⟩ ≈ 0.035β²t^{−1/2} and ⟨δ²⟩ ≈ β²(‖R‖₁t^{σ−1}/(2π) + 0.035t^{−1/2}).
   These are terms of order β² only and serve as evidence; no proof depends on them.

## References
Seventeen items.
- Checked against sources kept in /tmp (arXiv TeX, not in the repository) or in `data/src/` (git-ignored):
  - [HKLN23] (`data/src/P131/Factorization_discrete_v2.tex`): the quote (lines 375–376 and 380–381) and Theorem 2.3
    (lines 646–660).
  - [HKN26b] (arXiv:2605.23222 TeX): lines 257–259, where white-in-time behaviour is called a technical condition; line 494,
    where the extension to non-zero slopes in continuous space would be "a simple consequence of shear-invariance"; and
    line 497.
- Bibliographic data checked on Crossref (DOI lookups) and the arXiv API:
  - [CC18] arXiv:1805.10899 (Comets, Cosco; 2018).
  - [CCM20] JSP 179 (2020), no. 3, 713–728, doi:10.1007/s10955-020-02539-7 (arXiv:1902.04104).
  - [CNN22] SPA 151 (2022), 127–173, doi:10.1016/j.spa.2022.05.010 (arXiv:2005.12689).
  - [GRZ18] CMP 363 (2018), no. 2, 351–388, doi:10.1007/s00220-018-3202-0 (arXiv:1710.00344).
  - [HKLN23] JSP 190 (2023), no. 10, Paper No. 165, doi:10.1007/s10955-023-03172-w (arXiv:2107.12738).
  - [HKN26a] arXiv:2605.09377 and [HKN26b] arXiv:2605.23222: titles and authors from the arXiv API; preprints, May 2026.
  - [Ju25] JEMS (2025), published online, doi:10.4171/jems/1650 (arXiv:2307.05097).
  - [JL26] arXiv:2611.02998 (Junk, Lacoin; preprint, November 2026).
  - [Ki97] PTRF 108 (1997), no. 1, 29–65, doi:10.1007/s004400050100.
  - [MSZ16] ECP 21 (2016), 12 pp., doi:10.1214/16-ECP18.
  - [Mu22] AAP 32 (2022), no. 3, 2028–2062, doi:10.1214/21-AAP1727 (arXiv:1706.09345).
  - [Nu06] Probability and its Applications, 2nd ed., 2006, doi:10.1007/3-540-28329-3. The publisher name is omitted.
  - [Si95] Fund. Math. 147 (1995), no. 2, 173–180, doi:10.4064/fm-147-2-173-180.
  - [Va06] AIHP 42 (2006), no. 5, 521–534, doi:10.1016/j.anihpb.2005.08.002.
  - [Sh26]: an open-access repository record (no. 24847035). Its title, author (Y. Shmalo), date (4 December 2026) and type
    (preprint) were checked through the repository's API. It is cited as an unrefereed preprint.
  - [PT26]: the companion paper `paper/polymer-tails/main.tex`, with its exact title.

## Reproducibility (`code/`)
`code/first_order.py` is copied from `targets/continuous-factorization/code_hostile/`; only its docstring was changed, to use the
paper's numbering. It uses d = 3 and φ = 1_{B(0,1/2)}, and runs in about 3 s. Its output is `code/first_order_out.txt`.

A rerun reproduced the output of the original script exactly. The script computes the β²-coefficients of the second moments of
the tilted and untilted errors (Fourier integrals), and the first-order drift constant. Evidence only; no proof depends on it.

## Checksums
- `main.tex` md5 `2c03e970d891d62d7341e9194fe47bae`
- `main.pdf` md5 `8129ee876d58cbf1fd9d84e5ec7d17d2`
- 11 pages.

## Status
**awaiting two independent paper audits**
