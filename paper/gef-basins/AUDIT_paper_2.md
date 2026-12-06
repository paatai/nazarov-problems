# Audit of "Neighbouring basins of the gradient flow of the Gaussian entire function potential" (Paper Auditor #2)

## Verdict: PASS WITH MINOR REVISIONS

The theorems (A1)–(A3), Theorem B and Corollary C are correct as stated. I found no error that affects any result. The computer-assisted part is rigorous: the bounds hold uniformly over the ε-ball, rounding is outward, and it reproduces bit for bit from a clean copy. The required revisions are wording and description fixes.

**Required minor revisions**

1. **Check (d), line 776: wrong radii.** The sup-norm disks of the independent cross-check are misstated. In `code/cert_other/cert_core.py` the class is `F_eps(g,R0) = {f : sup_{|z|<=R0+1}|f-g| <= eps}`, and the certified region is `|z| < R0`. The values are `R0 = 5/2` for `g_N` (`cert_N.py:21`) and `R0 = 3` for `g_M` (`cert_M.py:20`). So the sup norm is taken on `{|z| ≤ 7/2}` and `{|z| ≤ 4}`, not on `{|z| ≤ 5/2}` and `{|z| ≤ 3}` as written. Fix the radii, or write "certified on `|z| < R0` for all `f` with `sup_{|z|≤R0+1}|f−g| ≤ 2^{-30}`".
2. **Line 155: wrong sentence number.** "The second sentence of the quotation asserts that N(a) equals the number of saddles connected with a" refers to the wrong sentence. The "Clearly, N_z equals …" sentence is the **fourth** sentence of the quote. The second is the definition of neighbours.
3. **Proof of Proposition B, line 728: the inward normal on the arc A is not justified.** The normal `M_0 − z` on A requires that A, traversed from `c_2` through `M_0 − i r_m` to `c_1`, runs counterclockwise around `M_0`, so that `D_m ⊂ T`. The paper does not show this. `cert_B.py` only prints the angles (128.11° and 96.37°). Proposition D has the analogous argument (line 699: "the rightward ray … meets J only at `Z_0+r`"). A one-line fix: the point `M_0 − i(r_m − 10^{-3})` lies in T, because its downward ray misses `α ⊂ {Im z ≥ d_y}` and crosses J exactly once, at `M_0 − i r_m ∈ A`. The open disk does not meet J, so `int D_m ⊂ T`.
4. **Line 745: the guard claim is too strong.** The paper says "Every evaluation that uses the bounds for h first certifies that the piece lies in `{|z|<R−1}`". This is not literally true for (D4b). In `cert_D.py`, lines 107–110, `nocrit` uses `M.e0` and `M.e1` directly and bypasses the `Pert` guard. The gap is harmless, since `D_+ ⊂ {|z| ≤ Z_0 + r = 1.582} ⊂ {|z| < 2}`. Either route (D4b) through `Pert` or soften the sentence. (D4c does not use the h-bounds.)
5. **Line 781: the negative-controls statement is inaccurate for `negctl.py`.** The paper says the negative controls of `cert_main` "end by stating that all controls behave as expected". Only `negctl_iv.py` does. `negctl.py` prints eight truth values whose expected pattern (all `False` except the seventh) is stated only in its docstring. Also, its inline comment "huge perturbation must break the saddle box" precedes the one line whose expected value is `True`. Reword the paper, or add a final summary line to `negctl.py`.
6. **§11 and line 168: the saddle window is not stated.** The window behind "2,506,802" saddles (Table 3, lines 859–860, and "2.5 million" on line 168) matches neither window given on line 844. For 8000 samples, saddles in `{|s|<18.5}` would number about 3.65·10^6, and those in `{|z|<12}` about 1.54·10^6. The count corresponds to `|s| ≲ 15.3`. State the window used for the double-edge and loop counts. (The other counts do fit `{|z|<12}`: 1,152,023 zeros, 383,906 maxima and 1,919,769 critical points.)

**Optional improvements (nits)**

- Line 603, Lemma bridge(ii): "so `C∖Y` is connected" also uses the fact that removing the closed discrete set `Z_f` from the connected open set `C∖(arc)` keeps it connected. Say so.
- Line 157: the face correspondences (faces of G ↔ maxima, faces of K ↔ basins) are asserted without proof. They are never used, so mark them as informal.
- Lines 618 and 674: in `Q_+`, the endpoints `y*±d_y` are the binary64 results (`cert_D.py:20`: `YT, YB = YS + DY, YS - DY`). They differ from the exact sums by about 1.7·10^{-17}. The convention on line 618 could say so.
- Table 3: "95% bound 1.2·10^{-6}" for 0 events is the one-sided bound (the rule of three). The "exact Poisson 95% intervals" announced on line 844 would give an upper limit of 1.5·10^{-6}.
- The Monte Carlo code of §11 is not included in `code/`. Nothing depends on it, but shipping it would make §11 reproducible.

---

## 0. Scope, constraints and method

- **Sources used.** The paper (`main.tex`, `main.pdf`), its `code/` directory, the NSV TeX source (`/workspace/data/src/P037/`) and the Abreu arXiv:2210.06721 source. I did not open `AUDIT_paper_1.md` or anything under `/workspace/targets/`. I ran no git write command. This report is the only file I wrote in the workspace.
- **Where things ran.** All compilations and program runs used temporary copies under `/tmp/audit2/`. My scratch scripts for the independent checks live there too (`kacrice_check.py`, `melnikov_check.py`, `mtp_check.py`).
- **Environment.** Python 3.12.3, python-flint 0.9.0, mpmath 1.3.0, NumPy 2.5.5, SciPy 1.18.1; TeX Live 2023 (pdfTeX 1.40.25), latexmk 4.83.

## 1. Proofs, checked line by line

Every statement and proof in §§1–10 and §12 was read and checked. Unless noted, each step is correct and complete.

**§2 Preliminaries.**
- **Translations.** `T_w` covariance; `U_{T_w f} = U_f(·+w)`; the cocycle `T_{w'}T_{w''} = e^{−i Im(w' \bar w'')} T_{w'+w''}`.
- **Basic formulas.** `∇U = \bar L − z`, `U_xx = Re w − 1`, `U_yy = −Re w − 1`, `U_xy = −Im w` and `det Hess U = 1−|w|²` all re-derived. In the NSV source, Lemma 7.1 does omit the square in the statement and has it in the proof, as the paper says. Also checked: `div X = 2`; `\bar X = −F/f`; `λ_u = 1+|w| > 2`.
- **Flow lemmas.** Lemma flow is correct. In Lemma sink, `d/dτ|z−a|² = −2 + 2Re(\overline{(z−a)}(z − \overline{g'/g})) ≤ −1` was recomputed. The basin is homeomorphic to a disk. Lemma saddle is correct.
- **Theorem SM.** (SM4) via the suspended field and the centre–unstable manifold is fine.
- **Lemma simple.** The conditioning argument is correct.
- **(N3) orientation remark.** Correct; in fact automatic, since an arc of an integral curve of `∇U` is a set without orientation.

**§3 (A1).**
- **Types and Lemma types (i)–(iv).** The contraction argument, continuity of `p^u` and `p^s`, the C¹ dependence via (SM4) and the implicit function theorem for the crossing time are all correct.
- **Melnikov formula (Lemma melnikov).**
  - The identity `Aa∧b + a∧Ab = (tr A) a∧b` gives `(e^{−2τ}ϑ)' = e^{−2τ} X∧Y`, with `Y = −\overline{(h/f)'}`.
  - Unstable side: `|ϑ_u| ≤ K|X(γ)|` together with `|X(γ(τ))| ≤ C'e^{(λ_u−η)τ}` gives `e^{−2τ}ϑ_u → 0`. This uses exactly `λ_u > 2`.
  - Stable side: `ϑ_s` is bounded.
  - All signs checked. Verified numerically in §2.2 below.
- **Lemma walsh.**
  - The bound `Mel ≤ −A + B‖(h/f)' − iG‖_K`; Walsh's theorem (Mergelyan) on the arc K; the passage `(T_n/f)' → Q' = P` for the Taylor polynomials of `fQ`; Gaussian-rational coefficients.
  - `A, B < ∞` follows from the decay bound.
  - "The complement of an arc is connected" is Hatcher, Proposition 2B.1.
- **Lemma CM.** Correct.
- **Steps 1–4.**
  - Step 1: measurability via `D_n`.
  - Step 2: a countable cover.
  - Step 3: isolated parameters for **every** f. `g'(t_0) ≠ 0` because `X∧D_hΔ ≠ 0`.
  - Step 4: Tonelli on `H × R`, then quasi-invariance. Correct.
- **Remark real.** Verified: `u'(x) = 3x(1−3x²)/(1+3x²)`, `w(0) = 4`, `w(1/√3) = −2`, `u''(0) = 3` and `u''(1/√3) = −3`.

**§4 Proposition global.**
- Borel–Cantelli with outer probability for (a).
- Descending separatrices: either `U → −∞`, which gives a zero via Lemma sink, or convergence to a saddle, which contradicts (d).
- Ascending separatrices converge to a maximum.
- A point in no basin lies on an ascending separatrix.
- All correct.

**§5 (A3).** I re-derived:
- `E F(z)\overline{F(w)} = (1−|z−w|²)e^{z\bar w}`;
- `det DF = |∂F|² − |\bar∂F|² = |f|²(|w|²−1)`;
- the translation identity `F_f(z+w) = e^{w\bar z+|z|²/2} F_{T_z f}(w)` and the resulting constancy of the Rice density;
- the law `2E_2 − E_0`, with `P(2E_2−E_0 > x) = (2/3)e^{−x/2}`, which gives the moments 4/3, 1/3 and 5/3;
- the winding argument: the mean of the fluctuation term is 0 since `E|ξ'_1|^{-1} = √π`, and `E W_R = (2π)^{-1} Im∮\bar z dz = 4R²/π`.

The (A3) proof is correct; §2.1 below checks it independently.

**§6 (A2).**
- **Palm definitions.** Correct, including replacing Q by any set of area 1.
- **Lemma meas.**
  - Capture by rational disks and branch types.
  - The admissibility device (`ε`-level) handles the ascending branches.
  - (c) `a_z = lim Q_k`; (d) by Tonelli.
- **MTP over `Z[i]`.** Correct.
- **Proposition palm.**
  - Covariance uses `T_{a−w}T_w = cT_a` and phase invariance.
  - `μ_f(Q×C) = π Σ_{a∈Q} φ(T_a f)` uses the area-π property, i.e. a balanced allocation.
  - `μ_f(C×Q) = ∫_Q φ(T_{a_z}f) dz`.
- **Proof of (A2).** `E S(a_0) = π E μ^{SZ}(C×Q) = π · 2λ_S = 8/3`, and `E^0_M[deg] = 2λ_S/λ_M = 8`. Correct.

**§7 Neighbours, sectors and bridges.**
- **Lemma sides.** Hartman–Grobman plus continuous dependence.
- **Lemma S0.** The open–closed argument in `C∖E`.
- **Lemma NS.** The identity and the injective map into `{s : n(s,a)=1}`; strictness at a double edge; equality without (L) or (D).
- **Lemma sectors.** Morse lemma; `k ≥ 1` because basins are simply connected; formula (Mincidence).
- **Lemma bridge.**
  - (i) Jordan curve, invariant sides.
  - (ii) the claim about `∂A(m)`, then the connectivity argument (see nit 1).
  - (iii) the third separatrix separates two sectors that lie in the same basin.
- **Lemma Nmeas.** Correct.

**§8 Toolkit and robust configurations.**
- **Lemma box.** Degree −1 via the homotopy to `(x_c−x, y−y_c)`. Separatrices exit through the **open** sides; corners are excluded because `X` points inward on the closed top and bottom sides.
- **Remaining toolkit.** Lemmas trap, zero disk, maximum disk, cauchy, sym and parity, where parity uses the decomposition `α+β = (α−A)+(A+β)`.
- **Proposition D.**
  - Rouché plus Lemma zerodisk; the box lemma.
  - The trap `T` via ray casting, with the inward normals listed and matched to the code's predicates.
  - The parity cover for (D5).
  - The right separatrices enter `T` through `L`; the left ones follow by the symmetry `f^R`.
  - Complete.
- **Proposition B.** Same structure: (B1)–(B4) and (G); the polygon `Π_B` closes along the top side of `Q_s`; conjugation `f^*` handles the second ascending separatrix. Complete apart from revision 3.

**§10 Theorem B.**
- The translation `q = −Z_0` puts `D_+` at the origin, so `a_0 = a_+ + q` exactly on `A'`.
- `P(A') = P(A_D)` by the invariance of `γ` under `T_q`.
- `λ_M E^0_M[deg−M] ≥ P(A_B)` gives the factor 3π.
- Positivity follows from full support: approximate on the disk by a polynomial, and keep the tail small independently.
- `E N_0 ≤ 8/3 − P(A_D)` and `E^0_M[M] ≤ 8 − 3πP(A_B)`.
- Correct.

**§12.**
- Lemma maxmod: `Hess W_s(s)` has eigenvalues `±|w|`; maximum principle. Correct.
- The Remark that degree 1 implies a loop saddle is correct.
- "8 − E^0_M[M] = 4p", given the conjecture, follows from `λ_S/λ_M = 4`.
- The tail remark is consistent with NSV Theorem 1.3.

## 2. Independent verification of the key formulas

### 2.1 Kac–Rice intensities 4/(3π) and 1/(3π)

- **Analytic.** At the origin, conditioned on `F(0) = ξ_1 = 0`, we have `det DF = 2|ξ_2|² − |ξ_0|²` and `p_{F(0)}(0) = 1/π`. Then `E(·)_+ = 4/3` and `E(·)_− = 1/3`, so `λ_S = 4/(3π)` and `λ_M = 1/(3π)`, consistent with `λ_S − λ_M = 1/π` from the winding argument.
- **Palm density of `det Hess U`.** With `x = 1 − 2E_2/E_0`, the weighted density is `∝ |x|·8/(3−x)³`, normalised by 5/3. This gives the paper's `(3/5)·8|x|/(3−x)³` on `(−∞,1)`.
- **Gaussian regression at off-origin points.** This checks the translation invariance and the constants. I built the covariance of `(f, f', f'')` at `z_0` from the kernel `e^{z\bar w}`, mapped it to `(F, ∂F, \bar∂F)`, conditioned on `F = 0`, and used 4·10^6 draws per point. The exact values are 0.424413 for saddles and 0.106103 for maxima.

  | `z_0` | saddles | maxima |
  |---|---|---|
  | 0 | 0.42449 | 0.10599 |
  | 1.3−0.7i | 0.42384 | 0.10614 |
  | −2.1+1.9i | 0.42463 | 0.10614 |

- **Direct count, independent of the paper's code.** I used 3000 GEF samples on `[−2,2]²` and the winding numbers of F on a 0.02 grid. The results are `λ_S = 0.4267 ± 0.0030` and `λ_M = 0.1055 ± 0.0015`.

### 2.2 Melnikov formula, on a numerical example

- **Setup.** I took `g = (1+3z²)e^{−z²}` (the real connection of Remark real, from the saddle `1/√3` down to the saddle 0) and the level `ℓ = 0.1`, so `p = 0.2922495611`.
- **Finite-difference side.** For `f_t = g + t h`, I located the saddles by Newton's method and started the separatrices `10^{-7}` from them along the eigenvectors. I integrated with DOP853 (rtol `10^{-13}`), with an event at `U_t = ℓ`. Then `Δ(t) = p^u − p^s`, and `D_hΔ` is the central difference at `t = ±10^{-4}`.
- **Integral side.** On the segment the time is in closed form: `τ(x) = (1/3)log[(p/(1−3p²))/(x/(1−3x²))]`. The integral was computed with mpmath quadrature, and cross-checked in the τ-parametrisation.

  | `h` | `X(p)∧D_hΔ` (finite differences) | `Mel_g(h)` (integral) | relative difference |
  |---|---|---|---|
  | `i` | 0.6122910088 | 0.6122911039 | 1.6e-7 |
  | `0.5+(0.3+i)z+(0.2−0.7i)z²` | −0.1514601507 | −0.1514601249 | 1.7e-7 |
  | `0.5z²+iz³` | −0.5590638303 | −0.5590639208 | 1.6e-7 |

- **Conclusion.** The formula holds with the paper's conventions (`a∧b = Im(\bar a b)`, `Δ = p^u − p^s`, weight `e^{−2τ}`, `γ(0) = p`). As stated in Remark real, only `Im h` contributes on a real connection.

### 2.3 Mass transport identity and Palm identification

- **Analytic.** The transport `μ^{SZ}` sends exactly two units from each saddle (Proposition global), so `E μ(Q×C) = 2λ_S`. Proposition palm then gives `E S(a_0) = π · 2λ_S = 8/3`. The same argument gives `E^0_M[deg] = 2λ_S/λ_M = 8`.
- **Monte Carlo, written independently of the paper's code.** I used 3200 GEF samples with 200 coefficients. In each sample, `a_0` came from following `X` from the origin, and all saddles in `|s| ≤ 4.6` came from cell winding plus Newton. I traced 180,852 descending separatrices (adaptive arc-length RK4). Results:
  - Every traced separatrix ended at a zero, consistent with (A1).
  - `E S(a_0) = 2.669 ± 0.012`, against 8/3 = 2.667.
  - The Palm average of S over the 3,203 zeros in `|a| < 1` is `2.678 ± 0.013`.
  - The law of `S(a_0)` is {1: .026, 2: .383, 3: .490, 4: .098, 5: .0025, 6: .0003}. This agrees with the paper's law of N (Table 3), as it should, since `N = S` off double edges.
- **Palm test (Proposition palm).** Under the Palm law, `|f'(a_0)|²e^{−|a_0|²} = |(T_{a_0}f)'(0)|²` should be Gamma(2,1).
  - Observed: mean `1.988 ± 0.025` (expected 2); second moment `5.95 ± 0.16` (expected 6); KS test p = 0.92.
  - Control: the zero nearest the origin is not Palm-distributed. It gives mean `2.140 ± 0.026` and KS p = 5·10^{-7}, so the test has power.
  - This confirms the balanced-allocation identification.

## 3. The computer-assisted part: re-run and assessment of rigour

**Re-run.** `cp -r` to `/tmp/audit2` and ran all 19 commands of Table 2.
- **Commands.** `cert_D`, `cert_B`, `ivcheck_D/B`, `negctl`, `negctl_iv`; the robustness runs (`ε = 10^{-6}, 10^{-5}`, `h = 2^{-6}`, repeat); `verify_D/B --load`; `test_core`, `cert_N`, `cert_M`.
- **Results.**
  - All exit with code 0, and every certification run ends with its pass statement.
  - Outputs agree with the stored `*output.txt` files, apart from timings.
  - The Table 1 piece counts are reproduced: D 17,133 and B 16,527. The 17,133 is 16,585 `Pert` evaluations plus the 484 (D4b) boxes and 64 (D4c) arcs.
  - The negative controls behave as documented.
  - `cert_N` and `cert_M` pass; `test_core` prints the expected truth values.
- **Regeneration.** `verify_D.py` and `verify_B.py` **without** `--load` regenerate `wall_D.txt`, `wall_B1.txt` and `wall_B2.txt` **bit for bit** (`cmp`: identical).
- **Timing.** On this VM, `verify_B --load` took 36 s against the 29 s in Table 2. This is machine-dependent; no action needed.

**Uniform over the ε-ball.**
- **Derivative bounds.** Lemma cauchy gives `|h| ≤ ε`, `|h'| ≤ ε` and `|h''| ≤ 2ε` on `|z| ≤ R−1`.
- **Perturbation enclosures.** `alib.Pert` encloses `L_f ∈ L_g + D(0,δ_L)` and `w_f ∈ w_g + D(0,δ_w)`, where
  `δ_L = e1/(|g|−e0) + e0|g'|/(|g|(|g|−e0))` and
  `δ_w = e2/(|g|−e0) + e0|g''|/(|g|(|g|−e0)) + δ_L(2|L_g|+δ_L)`.
  I re-derived both from `L_f − L_g = (gh'−g'h)/(g(g+h))` and the analogous expression for `f''/f`. They are monotone in the enclosure bounds used, and require `|g| > e0`.
- **Conclusion.** Every predicate is therefore certified for all f in the class at once.

**Outward rounding.**
- arb/acb balls at 128 bits, with comparisons true only when certain.
- `up()` and `lo()` inflate float conversions.
- Segments are parametrised exactly as `a + t(b−a)` with dyadic t. Circles are cut into arcs with enclosed normals.
- The (G) geometry is checked in exact rationals from the binary64 vertices.
- An independent re-check of all cells in mpmath interval arithmetic (`ivcheck.py`) passes.

**Logic.** Each certified inequality maps one-to-one onto the hypotheses of Lemmas box, trap, zerodisk, maxdisk and parity, and onto (G).

**Guard.** `Pert` raises an error if a piece leaves `|z| < R−1`. The one evaluation that bypasses it, (D4b), is harmless (revision 4).

**Cross-check (d).** I read `cert_core.py`. The Krawczyk tests, cone blocks, Rouché and trapping tubes are sound. The flood fill over-approximates the component of `{U > c}` by 8-connected grid squares that are not certified low, so it is valid. The only problem is the mis-described radii (revision 1).

**Conclusion.** The computer-assisted proof is rigorous and reproducible.

## 4. NSV's questions: quotation and answers

**Verbatim.** I compared the quote with `section12.tex` (lines 48–82). A word-level diff shows 0 differences in 251 words. Only the TeX macros differ (`\mathbb E` → `\E`, `\Pr{…}` → `\P\{…\}`, `\cite{DSZ}` → "[DSZ]").

**Numbering.**
- Questions share the equation counter, numbered within sections (`\numberwithin{equation}{section}`), and §12 has no numbered displays before them.
- This gives Questions 12.1 (line 4), 12.2 (line 23), **12.3** (line 66), **12.4** (line 72) and **12.5** (line 90).
- §12.3 is "Statistics of the basins" and §12.4 is "The skeleton topology". The paper's citations of these are correct.

**Answers as claimed.**
- **Question 12.3.** Answered negatively as stated: `E N_z = E N_0 ≤ 8/3 − P(A_D) < 8/3`, with `E N_0 = E^0_Z[N]` as well. The predicted 8/3 is shown to be the exact mean of the incidence count `S(a_0)`.
- **The expected "8".** `E^0_M[M] < 8` while `E^0_M[deg] = 8`. The Palm reading of "average at a local maximum" is the natural one.
- **Question 12.4.** Stated to remain open, with only a conditional remark. Accurate.
- **Question 12.5.** Partially answered (loops and 2-edge cuts of the skeleton occur with positive probability). The paper's wording "answers a part of" is accurate.

**Other NSV pointers.** Theorems 1.2, 1.3 and 1.4; Lemmas 2.4–2.6; Lemma 7.1, including the missing square; Lemma 7.2; §6 (the long gradient curve proof); and §9 (perturbations of `z^n − 1`). All correct.

**Abreu (arXiv:2210.06721).** Theorem 1 uses `dν = dz/π` (source line ~398, theorem at ~433–440). The sentence after Theorem 1 gives `|Ω|/3` for maxima, so the footnote's renormalisation to `|Ω|/(3π)` is correct. The §3 remark that the heuristic needs the two identities is accurately cited.

## 5. Citations

- **Keys.** There are 29 `\bibitem`s. All are cited, and there are no undefined citations.
- **Bibliographic data checked** (volume, year, pages):
  - Checked against Crossref or the web: Walsh 1927, Codis–Pogosyan–Pichon 2018, Doye–Massen 2005, Haimi–Koliander–Romero 2022, Abreu 2022, Last–Thorisson 2009, Holroyd–Peres 2005, Lichardová 2000.
  - Matched against my own knowledge of the standard references: NSV07 (GAFA 17 (2007), 887–935), NS10, DSZ04, ST04, HSY92, Kelley 1967, Irwin 1970, Johansson 2017, Mecke 1967, Smale 1961, Peixoto 1962, and the books (Rudin, Perko, Hatcher, Hartman, HPS77, Palis–de Melo, Milnor, Bogachev, Azaïs–Wschebor, HKPV09).
- **Pointers.** These match my knowledge of the books: Rudin Thm 20.5 (Mergelyan), Perko §4.10 (Melnikov's method), Hatcher Prop. 2B.1, Bogachev Thm 2.4.5 (Cameron–Martin), and Azaïs–Wschebor Thms 6.2 and 6.4 (Rice and weighted Rice). I could not verify these fine pointers here: HKR22 §6.8, CPP18 eq. (9), the "30%" in DM05, HP05 Thm 13, LT09 Ex. 4.9 and NS10 §2.2.3.
- **Publishers.** Publisher names are omitted throughout, consistent with the writing rule. This is acceptable.

## 6. Writing rules

- **Author.** `\author{Paata Ivanisvili}` is the only author, and the PDF metadata reads Author = Paata Ivanisvili, with Creator and Producer empty.
- **Company names.** I searched `main.tex` and the PDF text for company names (Cursor, Grok, xAI, OpenAI, Anthropic, Google, Microsoft, Apple, Amazon, NVIDIA, Intel, AMD, Wolfram, MathWorks, GitHub and others). The only match is the final acknowledgment, line 910, just before the bibliography: "This work was done with Grok Bot and Cursor agents."
- **Software names.** The software named (Python, python-flint, Arb, mpmath, NumPy, SciPy) consists of open-source projects, not companies.
- **Code directory.** `code/` contains no company names either.

## 7. Compilation

- `cp -r` to `/tmp/audit2/paper`, removed the stale `main.pdf` and auxiliary files, then ran `latexmk -pdf`.
- Result: exit code 0, 22 pages, no warnings, no undefined references or citations, and no overfull boxes.

## 8. Numerical section (evidence only)

These numbers are consistent with each other and with the theory:
- the intensities;
- the counts in `{|z|<12}`;
- the Poisson interval for 2 events, (0.97–29)·10^{-7};
- the deficit `2·(4/3)·8.0·10^{-7} ≈ 2.1·10^{-6}`, with 95% range 0.26–7.7·10^{-6};
- `4 × 0.01946 = 0.0778`.

The exceptions are the 2,506,802 count (revision 6) and the one-sided bound (nit). My own Monte Carlo (§2.3) independently reproduces `E S(a_0)` and the law of `S(a_0)`.
