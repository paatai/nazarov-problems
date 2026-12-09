# STATUS — paper/poincare-cube-lp

Status: **FINAL (version 1; 2026-12-09 07:35 PT). Version 1, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 9495575877e7d4d8e362222d6af3d6a2, `main.pdf` md5 6fc59e6db4461511a7554f354b3eb377, 14 pp. History: Version 1: draft (awaiting two paper audits)** (2026-12-09). `main.tex` md5 `8744af80e829ceb08eaff1d390039bec`,
`main.pdf` md5 `ec8e0663480abf8276977b5604a3ba48`, **14 pp.** Not committed: the writer ran no git commands that write.

- Title: *On the sharp constant in the L^p Poincaré inequality on the Hamming cube for 1 < p < 2*
- Problem: N205. The sharp constant κ_p in s_{p'}(E|f|^p − |Ef|^p)^{1/p} ≤ (E|∇f|^p)^{1/p} on {−1,1}^n, 1 < p < 2
  (Ivanisvili–Nazarov–Volberg, C. R. Math. 2017, p. 1075: "But when p → 2 our constant seems to be pretty good"). The question is
  **not** answered (AUDIT.md: PARTIAL, modest). The paper proves Theorems A–C and Propositions D–E, Corollary F, and states
  sup_n p_n < 2 as the open problem (Problem 1.9). The numerics (min R_p = 1 for p ≥ 1.12, Gaussian crossover p_* ≈ 1.1156) are
  presented as evidence only (§8).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` and `code/` for company and product names, e-mail patterns, `\address`, `\email` and `\thanks`
  finds only the acknowledgment line. The only URL is the DLMF chapter in the bibliography.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `8744af80e829ceb08eaff1d390039bec` | amsart, 604 lines |
| `main.pdf` | `ec8e0663480abf8276977b5604a3ba48` | **14 pages** |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 79 text files (34 `.py`, 24 `.txt`, 21 `.json`), 850 KB in total, largest 265 KB |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), three passes in `/tmp/pcl-build`. No LaTeX or hyperref warnings,
  no undefined references or citations. **No overfull box above 5pt.** One overfull `\vbox` of 3.27pt on page 1 (title page,
  while `\output` is active), cosmetic. Eight underfull `\hbox`es in the `sloppypar` file list of §9, cosmetic.
- PDF metadata: Title as above (ASCII), Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject, Keywords empty.
- No PDF, download or build product is in `code/`; build files stayed in `/tmp/pcl-build`, reruns in `/tmp/pcl-work`.
  `main.pdf` was copied into the paper folder, as for the other papers.

## Contents (paper numbering)

- §1: the question with the verbatim remark of INV17 (Q1, Q2); known results (§1.2: INV17, INV18, BELP08, Davis 1976,
  Kahn–Park 2020, DIR26 Thm 1.10, DIRX26 Thm 1.3 at p = 1 as context); Theorems A, B, C, Proposition D (§1.3); Proposition E and
  Corollary F (§1.4); Problem 1.9 (§1.5); credits, novelty and verification (§1.6).
- §2: notation, Φ_p, the Poincaré identity (2.1); Lemma 2.2 (binomial series), Lemma 2.4 (two-point inequality, κ_{p,1} = 1),
  Lemma 2.5 (zeros s_α).
- §3: Proposition 3.1 (inequality (R2.1) with radius η), proof of Theorem A (η = 1/3 for all p, η = 1/2 for p ≤ 3/2);
  Remark 3.4 (limits of the method); Remark 3.5 † (second variation); Remark 3.6 † (original radii, certified on whole ranges,
  limit 0.43128…).
- §4: Lemma 4.1 (first-order Jensen test on the affine extremals), proof of Theorem B (Cases 1a, 1b, 2), Remark 4.2 (on p_n).
- §5: level formula, monotone enclosures and outward rounding (§5.2), part (a) on Ω_20001 (§5.3), part (b) † (§5.4, Table 1
  cover, Table 2 upper bounds).
- §6: proof of Proposition D (Wronskian).
- §7: Proposition E discussion, s_p s_{p'} ≤ 1 ‡, stopped walks; proof of Corollary F; Remark 7.1 ((a) †, (b) †, (c)).
- §8: open problems (Problem 8.1, Gaussian version) and the numerical evidence.
- §9: computations (each file, its source pass, usage).
- Appendix A: proof of Proposition E (supermartingale, Shepp-type stopping time, Skorokhod transfer, T → ∞).

## Numbering map (paper ↔ verification passes)

| paper | constructor A | blind reconstruction A | hostile audit A | proof followed |
|---|---|---|---|---|
| Theorem A | A2 (§2) | R2 (radius 1/3, all p) | §2: VALID WITH FIXES (F2.1–F2.3) | blind R2 |
| Remark 3.6 † | A2, conditions (i), (ii) | — | §2, `check_A2.py` | constructor, with hostile's certificates |
| Lemma 4.1, Theorem B | A7a, A7 (§2b) | R3 (three regimes) | §3: VALID (F3.1) | constructor, using Theorem A with radius 1/3 |
| Theorem C(a) | — | R5 (f_* on Ω_20001, arb 160 bits) | — | blind R5 |
| Theorem C(b) †, Tables 1–2 | A5 (§5) | — | §6: VALID WITH FIXES (F6.1–F6.3), `check_A5.py` | constructor, hostile's values |
| Proposition D | A1 (§1) | R1 | §1: VALID | blind R1 |
| Proposition E, Appendix A | A3/"A4" (§3) | R4 | §4: VALID; novelty S1; F4.1–F4.3 | blind R4 |
| Corollary F | A4 (§4) | R6 | §5: VALID (F5.1) | both (same argument) |
| §8 numerics | A6 (§6) | r3, r5 exploration | §7: correctly labelled | — |

## Hostile-audit fixes (`audit_hostile_A.md`)

| fix | where in the paper | done |
|---|---|---|
| S1: ceiling implicit in INV18 §3.2 + §1 | §1.4 after Prop. E; §1.6 credits ("we do not claim the ceiling as new") | yes |
| F2.1: radii certified on whole p-ranges | Remark 3.6: η = 0.43 on all of (1, 2), η = 1/2 on (1, 1.51], η = 0.431 on [1.999, 2) | yes |
| F2.2: limit radius 0.43128, not 0.4315 | Remark 3.6: η_* = 0.431280860644…; 0.4315 fails | yes |
| F2.3: closed forms of m_1'(0), m_2'(0) | Remark 3.6, with the values 0.35196863…, 2.33138907… at η = 0.3 | yes |
| F3.1: p_n > 1.1 (n ≥ 1000), p_n > 1.1122 (n ≥ 4000) | Remark 4.2, §1.3 after Thm B, §1.6 | yes |
| F4.1: labels | the paper has its own labels (Prop. E, Cor. F) | yes |
| F4.2: references (INV18 Lemma 2.2, Cor. 2.3, (5), (6)) | §1.2, §1.4, Lemma 2.5, §7 | yes |
| F4.3: the excursion step in the ceiling proof | not applicable: the paper uses the blind's proof (Appendix A, steps (b)–(d)) | n/a |
| F5.1: cite DIR26 Thm 1.10 | §1.2 and Remark 7.1(b), with the explicit comparison of the two functionals | yes |
| F6.1: U(1.109) = 0.99702 | Table 2 and the sentence before it | yes |
| F6.2: stale table entries | Table 2 recomputed (0.98877, 0.99250, 0.99523 at p = 1.1, 1.104, 1.107) | yes |
| F6.3: lower bound at p = 1 is 2/π | (1.3) and Table 2: κ_1 = T_1 ≥ 2/π, entered as 0.63661 (rounded **down**; the audit wrote 0.63662) | yes |

## Item table

Marks in the paper: † = checked by the hostile audit only; ‡ = new in the paper, awaiting audit; unmarked = both.

| item | status |
|---|---|
| Theorem A (local minimality, uniform in n), Theorem B, Theorem C (κ_p < 1 on [1, 1.1122]), Proposition D, Proposition E (ceiling; credited to INV18 §3.2), Corollary F, Lemma 4.1 | **both** |
| Theorem C(b) and Table 1 (cover), Table 2 values except p = 1.1122, Remark 3.5 (second variation), Remark 3.6 (original radii, η_*), Remark 7.1(a) (DIRX conditional), 7.1(b) (DIR comparison), p_n > 1.1 / 1.1122 for n ≥ 1000 / 4000, check of the outward rounding and the binary64 endpoints | **hostile-only** † |
| radius 1/3 for every p and the proof of Theorem A (with η = 1/2 for p ≤ 3/2), the certificate f_* on Ω_20001 and its 60-digit cross-check, `r2_condC_check`, `r2_chain_check`, local search of Remark 3.4, Remark 7.1(c) (exhaustive Boolean check, n ≤ 4), the odd Gaussian family and the n = 1001…40001 values in §5.3, the three-regime proof of Theorem B (mentioned in Remark 4.2 only), the self-contained Brownian proof of Proposition E | **blind-only** |
| the gain (2 − p)/8·E g² in Theorem A; s_p s_{p'} ≤ 1 (Prop. E applied to the M of INV18 Lemma 2.2); κ_p ≤ 0.99764 on [1.11, 1.112] (from the R5 run); U(1.1122) = 0.99981 in Table 2; `cert_table_exact.py` (exact-decimal p); the rerun output `stopped_walk_output.txt`; Theorem B's proof written with radius 1/3 in Case 1b | **new in the paper** ‡ |

## Flagged items (for the paper audits)

1. ‡ Theorem A's quantitative gain: (1 − η)^δ(W_1 − W_2) ≥ δ((1 − log 2)/2 − 1/48) = 0.132593…δ > 0.1325δ > δ/8 at η = 1/3
   (§3). Uses 2^{−δ} ≥ 1 − δ log 2 and p ≥ 1.
2. ‡ s_p s_{p'} ≤ 1 (§7): relies on reading INV18 Lemma 2.2 with α = p', β = p, the obstacle constant (p' − 1)/(p')^p and
   equality at y = 0 (INV18 (16)), and on the case b = 0 of INV18 (17) being (E1). Please re-check against INV18.
3. ‡ Table 2 entry U(1.1122) = 0.99981 (from `cert_table_exact.txt`: 0.999808226895, test function n = 4000 optimized at
   p = 1.113) and κ_p ≤ 0.99764 on [1.11, 1.112] (from 0.855293104283/0.857544697380 ≤ 0.997375, then exponent 1/p ≤ 1/1.112).
4. Table 2's lower-bound entry at p = 1 is 0.63661 (2/π rounded down), not the audit's 0.63662, because a lower bound must be
   rounded down.
5. Theorem B's proof is the constructor's, but Case 1b now invokes Theorem A with the blind's radius 1/3. Any radius that is
   uniform as p → 2 suffices, so this is only a substitution, but no pass has read this exact text.
6. Appendix A follows the blind's R4. Step (c) (convergence h²σ_h → τ ∧ T via the crossing property after τ, and uniform
   integrability) is the most delicate step; the constructor's version had the gap F4.3, which is not used here.
7. Remark 7.1(c) and the radius 1/3 are blind-only; the hostile audit checked the constructor's radii (Remark 3.6) instead.
8. The credits paragraph (§1.6) summarizes the literature searches of `constructor_A.md` §7 and `audit_hostile_A.md` §8
   (OpenAlex citing works of INV17 and INV18; arXiv searches through November 2026). The DIR26 bibliographic data are copied
   from `paper/beckner-cube/main.tex`.
9. Changes to copied code: `check_A5.py` line 13 `CODE_A = './'` (was an absolute path); `r5_cube.py` line 63 writes to the current
   directory (was a `/tmp` path). `r5_F_n20001_values.txt` is derived from `r5_F_n20001.txt` (N_j/10^6, six decimals), because
   `r5_verify_full.py` reads one number per line and no comment lines.
10. Cosmetic: overfull `\vbox` 3.27pt on page 1.

## Reruns (all in `/tmp/pcl-work`, outputs compared with the stored ones)

- `r5_certify.py` (both runs): identical to `code_blind_A/r5_certify_output.txt`.
- `cert_upper.py` on [1, 1.1], [1.1, 1.1115], [1.1115, 1.1122] (n = 1000, 4000) and [1.1, 1.109] (n = 2000), and
  `cert_table.py`: identical to the hostile's `rerun_cert_*.txt` apart from `time` lines.
- `check_A1.py`, `check_A2.py`, `check_A5.py`, `check_A7a.py`, `r1_r4_numerics.py`, `r2_condC_check.py`, `r2_chain_check.py`,
  `r6_check.py`: identical to the stored outputs apart from `time` lines.
- New runs: `r5_verify_full.py` (20002 levels, 60 digits; E|f_*|^p at p = 1.112 and 1.1122 coincides with the certified lower
  bounds to all 20 printed digits), `cert_table_exact.py` (agrees with `cert_table.py` at binary64 p to all printed digits),
  `stopped_walk.py`. Timing lines were removed from the stored copies.
- Not rerun (logs included as stored): the searches `search_full.py`, `search_blocks.py`, `crossover_sym.py`, `continuation.py`,
  `push_crossover.py`, `mixed_test.py`, `gauss1d.py`, `search_small_n.py`, `r3_small_n.py`, `r5_search.py`, `r5_gauss.py`,
  `r5_cube.py`, `r2_numerics.py`.

## Sources read

| file | md5 |
|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` |
| `targets/poincare-cube-lp/AUDIT.md` | `d405cc78e96072153a61d640f2abf7fe` |
| `targets/poincare-cube-lp/NOTE.md` | `bb79f15e23230a9beb7c84180a9a2a10` |
| `targets/poincare-cube-lp/constructor_A.md` | `b5b9cb2a5a34e0bd1a0116a0e99ed30e` |
| `targets/poincare-cube-lp/audit_hostile_A.md` | `425f97df56e9fa9f5eda83e3c317f228` |
| `targets/poincare-cube-lp/blind_reconstruction_A.md` | `f1ecde026d37fde2817b592a932b9234` |
| `problems/N205-sharp-constant-in-the-l-p-poincar-inequality-on/problem.tex` | `d762b53aaadffbaff9245360d9c9b7f0` |

House style follows the final papers in `paper/` (amsart, lettered main results, (†)/(‡) marks, computations section).

## Code checksums (`code/`, md5)

```
d1d3d69c11bf17ca2f7c77abdd709e0f  cert_table_exact.py
3cc00f77f8d4bcb21fbdc46eceb924f0  cert_table_exact.txt
0ac0cdcc8be9df2e005094ca524267c7  cert_table_output.txt
2a7d07f57f5d2207faa000150c8a4b87  cert_table.py
9be08b3f7152176b2c3dea647710ceb5  cert_upper_1.0_1.1.txt
1de2812d1d4aff32a4b269ea26885fe7  cert_upper_1.1_1.1115.txt
312e3df08d33a1c75471bdf6ac4b93d4  cert_upper_1.1115_1.1122.txt
21a3df2ac4ac79090faba8f493a9e984  cert_upper_n2000_1.1_1.109.txt
7fb4f1d5355de38baa30c5fe38a5089d  cert_upper.py
6938c30524b8f7b20aad77427c4519e6  check_A1.py
4925691bcce8e90646814bac751a96cf  check_A1.txt
f984bbb2ec5e5ddcd108a14f3328257e  check_A2_closed_forms.txt
e61165e06e5e4e105079e8e901a56648  check_A2.py
616d21f982657c5474a238aff2dc2ad0  check_A2.txt
b74979793a554c83c0ecb15c535d0696  check_A5.py
e7b2fb4c673174b8a48bb3cad091769b  check_A5.txt
3747c5c728a6bc875503b01e16e1d60a  check_A7a.py
d3bb98351047855428ff30c100eb7a47  check_A7a.txt
e6ab83b13eea88e87e6d216d0781fc0c  check_misc.txt
5524944550da345baad280b5be89753a  continuation.py
a3d75cf40160ce97b823659ed465f446  crossover_sym.py
d65ada6d4a3f97827a455aa5b2c6d12f  gauss1d.py
ad07c812e42675c351677b53572c9501  log_blocks.txt
e016f3d8fc7411c0f43e014ce08995ec  log_cont1000.txt
89d47b00e0eb34fd6bf0ddb5f0aae1a1  log_cont2000.txt
52f064ac84354ff04aac5572576c28ab  log_cross.txt
2ad532cbe4290fa2b53ff91f3bfcb955  log_full.txt
896d7703deeb76f1c2c365aa151c444b  log_gauss.txt
df3c618defe2b3de301b7b7a61985cf9  log_mixed1000.txt
25be986b94aaa38fa4f9bbbc10de0e18  log_mixed2000.txt
ebf1ea34426ba21ad812e9ad9fab93f1  log_push2000.txt
a167892f9477cf985fa077569dd664dd  log_push4000.txt
bdd4278a830d332f187a63277f8db583  mixed_test.py
a49709b97f891b2d127a555754d4e4e8  push_crossover.py
368744b0dc73eaff57f42ad55a031152  r1_r4_numerics_output.txt
49f67e0a73ebc8dcb7a386808863ffca  r1_r4_numerics.py
d42b7cdfd93b37a05e3ffcb195a007ec  r2_chain_check_output.txt
823c116491348543ad3b003cb3735e7a  r2_chain_check.py
2bfa5dbe7b9ef2d7fc4df7e346453f87  r2_condC_check_output.txt
775fd62f782adca6c175231b369a7f13  r2_condC_check.py
f0f78d08cf6f720b700811557ac9b0b5  r2_numerics_output.txt
3e9615f25920d8f890e6a63c261adbbf  r2_numerics.py
dc50565b269475351846a44a82a3a7d4  r3_small_n_output.txt
bb2c462634923aa7be540c7c7a9f2e8c  r3_small_n.py
81dadbf9bb743f0e67a6b650e6a71790  r5_certify_output.txt
2eedc21980701e2ef71e4dac591e2b8c  r5_certify.py
79d4b83d42e1c98672daf3a6bb45c837  r5_cube.py
7aadfceba3203f0a1d820d627ab91a35  r5_exploration_output.txt
a6a7637323479d2bf474368509b2d3ba  r5_F_n20001.txt
1bea1ad5e2b252f3b7187588c8641103  r5_F_n20001_values.txt
1a0a309472caa04918e845a7f66fdd27  r5_gauss.py
b3c87024ccecc51baebdc8fd13110b9d  r5_search.py
9c7a6ec059a9d3e78cbbd468401f7372  r5_verify_full_output.txt
d3817d33d31b26896f8b70af9ccfaf6d  r5_verify_full.py
678eba4227a5dabfa38d70a0d4bd8cc0  r6_check_output.txt
8ba728c8aa0d17a95ba08d92c6890603  r6_check.py
14c43db63d7dbb712418c91dfe21f5ec  ratio.py
b9b3f36b2ee558114195d594e6a4a2e6  results_blocks_1_1_1_10.json
27b3042efb1f3e30d637401f113cad3e  results_blocks_1_1_24.json
bfbf78dd9e4a29493001358a636d52e2  results_blocks_1_40.json
5be884c2af23b79fcf23570ec73f8ac2  results_blocks_2_24.json
51b40e2edf4136c72a323149b47eeeed  results_crossover_n1000.json
d4f88d493c0548bf51c6301781ddcc6f  results_crossover_n200.json
e34bff23e4ab578104fcfe0eba049b11  results_crossover_n500.json
80bf5028a685ff3f2e94302823663c6a  results_full_n5.json
d0753352918846597c237a4af8c60017  results_full_n6.json
524dcf549e0c836ab881edf76b3883ce  results_full_n7.json
32890051e6cb9ca74760766be5c65b60  results_full_n8.json
bdfadb6daefe49e7bdb3386abddc8e23  results_mixed_m1000.json
cd4515e1d7d1628f24d81c94903f0c66  results_mixed_m2000.json
4dfdba8d691d5346ceeaab8a4eb8c823  search_blocks.py
276a4afccb190ebcb39c2fc35d3ac1af  search_full.py
19d48dcf142f9e3b318c225fdb88a4ad  search_small_n.py
2e5c8e76a4f25132d66cc9c6055229dc  search_small_n.txt
2deae137f70f4e11e2bcd31778b4b3a4  stopped_walk_output.txt
49d0c738c4a5c8d1ced41817675d7031  stopped_walk.py
82b8ba7aa9988b364ea818a3ed1549ee  testfun_asym_n2000.json
5049a06a6ab4a33324f4b4189988d68e  testfun_asym_n4000.json
ca3fb328074f6ffa592ee9a6d8384bc0  testfun_n2000.json
```
