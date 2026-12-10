# Paper audit 2 — `paper/one-sided-morgan-distribution/` (version 1)

*A sharp one-sided Morgan theorem with one condition in distribution* (problem N130).

Curated by Paata Ivanisvili.

## Header

- Audited files: `main.tex` md5 `c351c37e8c362a52cb99a54e1b48777b` (commit `a6fac085`, 772 lines, 93 931 bytes); working-tree `main.pdf` md5 `e7927867638357ded574d92a8b932988` (19 pages, not committed). I checked both md5s at the start of the audit, three times while working, and again after writing this report. They match the brief every time.
- Date: 2026-12-10.
- Read in the repository: `main.tex` (all 772 lines); `STATUS.md`; all 14 programs and 14 outputs in `code/`; `targets/one-sided-distribution-uncertainty/AUDIT.md` (the coordinator's verdict); and, as needed, `NOTE.md`, `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `blind_statements_A.md`, the original programs in `code_A/`, `code_hostile_A/` and `code_blind_A/` (with the stored `.out` files), the problem sheet of N130, the catalog entries of P004/P005, the Russian OCR of P004 (`data/pdf/P004.txt`) and the archived English file of P005 (`data/pdf/arch_paper.tex`).
- Literature read outside the repository:
  - Demange's memoir, §1.6, pp. 24–27, and its reference list (open copy on Numdam, `https://www.numdam.org/item/10.24033/msmf.431.pdf`);
  - the Bonami–Demange survey, §7 and its reference list (open copy on the journal's repository RACO);
  - Havin's survey, §2.2;
  - the scanned copy of Dzhrbashyan's paper, pp. 7–11;
  - the DOI registry records of all 13 DOIs in the bibliography and of the three proposed new ones;
  - the records of the BD survey's journal issue (EuDML, DMLE, Dialnet; MR2264204, Zbl 1107.30021);
  - the arXiv records of the five preprints.
- Scratch folder for my own programs and outputs: `paper/one-sided-morgan-distribution/code_audit2/`. The paper's programs were rerun, and every build was made, from copies in `/tmp`.
- No version-control write operation was run. `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` were not modified.
- I did not read the other paper audit (`AUDIT_paper_1.md`, `code_audit1/`).

## Verdict: PASS WITH FIXES

**Mathematics.** I found no mathematical error in any theorem, proposition, lemma, corollary or proof. Theorem M (Theorem 4.3, Steps 1–7), Theorem 1.3 in both cases, Lemma R, Lemma 2.1, the propositions of §§3, 6 and 7, Example 6.3 and Remarks 4.4–4.7 were rederived line by line. Theorem 1.3 is proved completely by the explicit construction of §5, so the passage from N93's analytic function to f, which N93 leaves to the reader, is not needed anywhere.

**Agreement with the coordinator's verdict.** The paper states exactly what the verdict says:
- Theorem M is VERIFIED;
- N130 is a modest PARTIAL answer;
- (a)–(c) without localization, and (LOC), remain OPEN;
- Theorem M with the sharp constant is new as far as we can tell;
- the half-plane version is known in substance (Dzhrbashyan 1957 together with the rearrangement lemma).

**What the fixes concern.** The twelve required fixes concern a mistranslated sentence, numbers quoted from an unconverged quadrature, two inaccurate provenance or record statements, two wrong cross-references, a remark that the memoir it hedges on now settles, and bibliographic data. None of them changes a theorem.

- F1: a sentence of Nazarov's Russian is mistranslated as an impossibility statement (line 73).
- F2: the misprint in N93 is on lines 2223 and 2226 of the English file, not 2222 (line 116).
- F3: Corollaries 4.8 and 4.9 are listed as "checked by both passes", but the blind reconstruction never treated them (lines 167, 440, 448).
- F4: Remark 5.2 can now be settled. After a reflection, the threshold functions of Theorem 1.3 satisfy the hypotheses (1.32) of Demange's Theorem 1.6.5 at \(ab=\sin(\pi/p)\). So they are examples of the "solutions for \(ab=\sin(\pi/p)\)" that Demange says he does not know (lines 495, 171).
- F5: delete the open problem §9 item 6, which F4 settles (line 669).
- F6: Example 6.3 is in the setting of Theorem M itself, not of Theorem M "with the roles exchanged" (line 561).
- F7: the proof of Proposition 7.2 applies Theorem M, but its hypothesis (H1) is that of Theorem 4.3 (line 605).
- F8: the values in §8 item 6 for \(q<2\), \(|x|\ge1\) come from an unconverged quadrature in `r2_extremal.py`. Corrected values are given (line 654).
- F9: the range "1.53 to 1.99" in §8 item 12 is for one of three base points only (line 659).
- F10: the BD entry is missing its volume, 57 (line 705).
- F11: add the DOIs of BDJ, In and LL (lines 708, 735, 744).
- F12: §8 item 8 says the ratios for \(p=3,5,10\) come from "a direct quadrature, which is not among the programs", but `h1_kernel_and_constants.py` prints them (line 655).

**The Dzhrbashyan half-line question.** The remark after Theorem 1 of [Dz] assumes integrability of \(f(t)e^{p(t)}\) on the ray \((0,+\infty)\), together with \(f\in L^1(\mathbb R)\). Havin's survey agrees. The paper's "a half-line" is therefore correct, and \(\mathbb R_-\) follows by the reflection \(t\mapsto-t\) (§4; optional S8).

Five points need a coordinator decision (end of report). The most important are the Morgan/Nazarov attribution of the one-sided theorem and how the corrected numbers of F8 are to be sourced.

## 1. Mathematics

Every proof was read line by line and rederived. "Own check" refers to a program in `code_audit2/` that shares no code with `code/`. Numbers refer to the compiled paper.

| Item | How checked | Result |
|---|---|---|
| Definition 1.1, Problem 1.2, §2.1 (rearrangement form (2.1)) | Rederived the equivalence of the majorant in distribution with a bound on the decreasing rearrangement of \(f\chi_{\mathbb R_-}\) | Correct |
| Lemma R and its applied form (2.2) | Rederived as the bathtub principle [LL, Thm 1.14] with the shift; checked the hypothesis on the weight (non-increasing) and the role of \(t_0\). Own check A3: an exhaustive search over all \(8!\) arrangements in 50 random instances (minimum slack 0); 40 hill-climbing runs with the Step 6 weight \(m_R\) and random weights (minimum relative slack \(6.6\times10^{-5}\)); (2.2) for the functions of Example 6.3 with the weights \(m_R\), \(r^{-3}\), \((1+r^2)^{-1}\) (minimum slack \(1.08\)) | Correct; the equality case and the necessity of the shift and of monotonicity are confirmed by the rerun of `h2` |
| Lemma 2.1 (half-disc harmonic measure) | Rederived \(k_U\), \(a_U\) from the conformal map of the half-disc onto the half-plane; (i)–(iii) rederived. In (ii), \(2U/(U^2-1)\le 8/(3U)\iff U\ge2\), with equality at \(U=2\) | Correct |
| Proposition 3.1 (i)–(iii) | Rederived (Gaussian examples, the identity for \(c_p\), the tail bounds for \(a,b\ge\max\{1,t_0\}\)) | Correct |
| Propositions 3.2, 3.3, Remark 3.4, Proposition 3.5 | Rederived (Paley–Wiener/Hardy space facts (H-a), (H-b); the arctan bound; Lemma R with \(w=(1+r^2)^{-1}\); the extension to arbitrary \(\psi\)) | Correct |
| Lemmas 4.1, 4.2 | Rederived; Lemma 4.1(iii) via \((p-1)^{1/q}p^{1/p}q^{1/q}=p\), which turns \(B'>c_p(B)\sin^q\gamma\) into \(B^{1/p}B'^{1/q}>b_2(p)\) | Correct |
| Theorem 4.3 (Theorem M), Steps 1–7 | Rederived every step, including the constants that `STATUS.md` §7 item 6 asks to recheck: the mean-value bound \(y_u^q\le u\sin^q\gamma+q2^{q-1}u^{1-1/q}\) in 4a (it needs \(u\ge1\) and \(\eps\le1\), both in force); the concavity bound and \(\int_0^\pi\sin\tau\log\frac\pi{\pi-\tau}\,d\tau=1.648\le\pi\) in 4b; \(r^{q-1}/(1+r^{2q})\le1\); the Fatou step and the null sets under \(\xi\mapsto-\lvert\xi\rvert^q\) in Step 5; the monotonicity of \(m_R\), the Bernoulli step for both signs and the constant \(q/2+1+1/(2q)\) in Step 6. The leading coefficients of \(\log U\) are \((c+\delta)\sin^q\gamma/\pi\) (upper bound) and \(B'/\pi\) (lower bound). Own check A2: at the threshold, (J) holds as an identity for the threshold functions with \(p\ne2\), and the two coefficients balance exactly | Correct, with the sharp constant |
| Remark 4.4 (log-integral form) | Rederived the writer's expansion (`STATUS.md` §7 item 4): the two lower bounds for \(m_R\), the choice \(\tilde R=R^{1/(1-\eta)}\), the dilation invariance, the case of an infinite integral, and the sparse-bump example (cost \(o(\log R)\), slope \(2\pi\)) | Correct |
| Remarks 4.5, 4.6, 4.7 | 4.5: exact computation for the Gaussian. 4.6: rederived from Carleman's formula (arc term \(\frac{c+\delta}\pi J_qR^{q-1}\), half-line term \(-\frac{B'}\pi\frac{R^{q-1}}{q^2-1}\)); own check A4 (closed form of \(J_s\), all six ratios). 4.7: matches [N93, §2.3, (B)] | Correct |
| Corollaries 1.4, 4.8, 4.9; Corollary 1.5 (proof in §7) | Rederived (conjugation \(\overline{\hat f}\mapsto\overline f\); Proposition 3.1(iii); the convexity inequality in the proof of Corollary 1.5) | Correct |
| Lemma 5.1 | Rederived \(H'(\theta)=q\sin((q-1)\theta+\pi/q)/\sin^{q+1}\theta\) and the location of the maximum (\(q+1/q<3\)) | Correct |
| Theorem 1.3 | Both cases rederived: \(\log\lvert E\rvert\), the three bullet points, the uniform \(L^1\) bound on horizontal lines, the contour shift, the minimization (4.1), the identity \(B_*^{1/p}B'^{1/q}=b_2(p)\) and the choice of \(\mu\); for \(1<p<2\), \(f=\overline{\hat h}\) keeps both bounds on \(\mathbb R_-\). The bounds hold with a constant factor and no loss in the exponent. Own checks A1 (quadrature on the real axis, no contour shift) and A1b (steepest-descent contour) | Correct. The values quoted in §8 item 6 are not (F8) |
| Remark 5.2 | Checked against Demange's Theorem 1.6.5 and the remark on p. 26 | Can be settled (F4) |
| Proposition 6.1, Remark 6.2, (O1)–(O3) | Rederived (outer function, Fejér means, both sides); Remark 6.2's \(\sigma\le\frac17\Rightarrow\kappa\le\frac16\) matches [N93, l. 2677–2694] | Correct |
| Example 6.3 (i)–(iii) and the last two paragraphs | Rederived \(r_0=\sqrt{\log(4/3)/\pi}=0.302609\), \(X_0(\delta)\), the union bound for \(0<s<2\), \(J\subset\mathbb R_-\), the full-period argument; the closing paragraph is labelled heuristic | Correct. The \(t_1\) sentence is redundant (S1); line 561 cites the wrong statement (F6) |
| Definition 7.1, (LOC), (LOC′) and the paragraph after it | Rederived (\(K'>\max\{K,1\}\); the support hypothesis is essential, as the trivial split shows) | Correct |
| Proposition 7.2 | Rederived; the argument is right, but it gives \(h\) only the growth hypothesis (H1), so the theorem to apply is Theorem 4.3 | Correct after F7 |
| Proposition 7.3 (Ingham with the cosine weight), the Runge paragraph | Rederived \(K(s)=2\ell\cos(\pi s\ell)/(\pi(1-4s^2\ell^2))\), \(\sum_{m\ge1}\frac1{4m^2a^2-1}=\frac12-\frac\pi{4a}\cot\frac\pi{2a}\), the Schur test and the bound \(\frac1L\cot\frac\pi{2L\lvert J\rvert}\); the necessity of \(L\lvert J\rvert>1\) via [Ru, Thm 13.6]. Own check A5: optimized frequency configurations (\(n\le32\)) never get below the bound (minimum ratio \(1.25\)) | Correct |
| Remark 7.4 and the heuristic paragraphs | Labelled \([\)heuristic\(]\); the restricted claims match the hostile audit's F4 | Consistent |

## 2. Numerics

### 2.1 Reruns of the paper's programs

I copied `code/*.py` to a fresh directory in `/tmp` and ran all 14 programs there, single-threaded. Every output was compared byte for byte with `code/`.

- **Exit codes.** All 14 programs exit with code 0. The standard-error output contains only warnings that change no printed value:
  - in `h1`, a quadrature round-off warning, and an overflow in the maximum of \(r^{q-1}/(1+r^{2q})\) on a grid up to \(10^8\) (the printed maximum is \(0.893583\));
  - in `lemma_r_and_spread`, an invalid power in the branch that `np.where` discards.
- **Outputs.** 13 outputs are byte-identical to `code/`. The output of `h6_ingham.py` differs in two round-off entries of order \(10^{-15}\) (\(-1.02\) vs \(-1.42\) and \(-2.05\) vs \(-1.57\), in units of \(10^{-15}\)). An earlier rerun with the default multithreaded linear algebra reproduced the stored file exactly, and neither entry is quoted in the paper.
- **Programs.** All 14 are byte-identical to the originals in `targets/…/code_A`, `code_hostile_A` and `code_blind_A`.
- **Blind-reconstruction outputs.** The five outputs are byte-identical to the stored `.out` files, as §10 says.
- **Run times.** At most 7.3 s, except `h4_morgan_extremal.py` (37.9 s; the paper says about 40) and `h5_example_3_3.py` (30.8 s; the paper says about 70). The latter is machine-dependent (optional S9).
- **Software versions.** They match the versions listed on line 673 exactly.

### 2.2 Quoted numbers

`code_audit2/f2_section8_numbers_check.py` looks up every computed value of §8 in the stored output of the program named there, pairing each quoted value with the printed string it rounds (output: `f2_section8_numbers_check_output.txt`). All are found.

| §8 item | Status |
|---|---|
| 1–5, 7, 9–11 | Every value is in the named output and correctly rounded (e.g. item 1: \(2.46\times10^{-11}\) → "\(2.5\cdot10^{-11}\)"; item 3: \(-1.878\times10^{-1}\), \(-7.860\times10^{-1}\), \(-4.430\times10^{1}\) → "0.188, 0.786, 44.3"; item 10: 6 × 120 = 720 configurations, minimum 1.3915) |
| 6 | First two sentences correct (2.617, \(8.18\times10^{-10}\)). The decay values for \(q<2\) and \(\lvert x\rvert\ge1\) are inaccurate: see §2.3 and F8. The values for \(q=2\) are correct |
| 8 | Values correct (`h1`: 3.2005, 2.4391, 2.0000, 1.7069, 1.4850, 1.2929). The clause saying the last three come from "a direct quadrature, which is not among the programs" is false: `h1` prints them (lines 46–48 of its output). F12; `STATUS.md` §5 repeats the error |
| 12 | Values correct, but "the Jensen gap stays bounded (\(1.53\) to \(1.99\))" reports the base point \(i/2\) only; the same output gives \(6.08\) to \(7.92\) at \(2i\) and \(26.6\) to \(35.8\) at \(10i\). F9 |

Elsewhere:
- Remark 4.6 quotes 3.20, 2.44, 2.00, 1.71, 1.49, 1.29, which are `h1`'s values rounded.
- In Example 6.3, \(r_0\approx0.3026\) and \(t_1=(9\log2/\pi)^{1/2}=1.409\approx1.41\) are correct.
- The closing paragraph of Example 6.3 matches `h7` (constant about \(\pi/5.00\); exceptional sets within \([-2.236\,T,0]\)).

### 2.3 §8 item 6: an unconverged quadrature (F8)

`r2_extremal.py` computes \(f\) and \(f_1\) on \(x<0\) by integrating along the horizontal line through the saddle point. It places break points at \(c\pm\{60,8,2,\frac12\}\rho\), where \(\rho=(2\pi\lvert x\rvert/(\mu q))^{1/(q-1)}\), uses a tanh–sinh rule of maximal degree 10, and checks no error.

**Why it fails for \(q<2\).** The saddle is much narrower than \(\rho\) (width about 20 against \(\rho\approx638\) at \(q=1.25\), \(x=-1\)). In addition, the horizontal line is not the steepest-descent direction, so the integrand oscillates along it. With the same integrand and break points, the quadrature's own error estimate on the worst subinterval is \(7.2\times10^{-2}\) of the value (\(q=1.5\), \(x=-2\)) and \(2.8\times10^{-1}\) (\(q=1.25\), \(x=-1\)).

**Symptom in r2's own output.** Its column "\(\lvert f\rvert\)/saddle-prediction" jumps (1.0009, 0.9077, 0.9770, 0.8457, 1.2442 at \(q=1.25\)), whereas for a converged computation it tends to 1.

**Independent computations.** Two methods share no code with `r2`:
- A1: quadrature on the real axis, with no contour shift, at 41–245 digits, with error estimates of about \(10^{-40}\) relative;
- A1b: integration along the steepest-descent contour, validated against A1 to all printed digits in three cases.

| \(q\) | quantity | `r2` prints | converged (A1b; A1 where computed) |
|---|---|---|---|
| 1.25 | \(-\log\lvert f(-3)\rvert/3^p\) | 471.50470 | 471.50560 |
| 1.5 | same | 31.73817 | 31.73862 |
| 2 | same | 9.80601 | 9.80601 |
| 1.25 | \(\log\lvert f_1(x)\rvert+B_*\lvert x\rvert^p\), \(x=-0.5,-1,-2,-3\) | \(-0.8296\), \(-2.6342\), \(-4.4369\), \(-5.0643\) | \(-0.8296\), \(-2.5376\), \(-4.2693\), \(-5.2829\) (A1 at \(-1\): \(-2.53758\)) |
| 1.5 | same | \(-0.2856\), \(-1.1444\), \(-2.1334\), \(-2.7272\) | \(-0.2856\), \(-1.1444\), \(-2.1392\), \(-2.7396\) (A1 at \(-2\): \(-2.13921\)) |
| 2 | same | \(-0.4368\), \(-0.8760\), \(-1.4224\), \(-1.7764\) | identical |

**Consistency check.** With the converged values, the ratio to `r2`'s own saddle-point prediction at \(x=-3\) becomes \(1.000\) for \(q=1.25\) and \(q=1.5\), instead of \(1.244\) and \(1.012\).

**Effect on the paper.** No conclusion changes: \(-\log\lvert f\rvert/\lvert x\rvert^p\) still approaches \(B_*\), and \(\log\lvert f_1\rvert+B_*\lvert x\rvert^p\) stays bounded above, decreasing slowly. A1 shows that the local rate \(-d\log\lvert f_1\rvert/d\lvert x\rvert^p\) decreases to \(B_*\) from above, i.e. a slowly decaying prefactor. Only the quoted digits and the range "between \(-5.1\) and \(-0.29\)" are wrong. That range also exceeds the evaluated points, which are four, not the whole interval.

### 2.4 Independent checks (`code_audit2/`)

| Program | What it checks | Result |
|---|---|---|
| `a1_threshold_direct_quadrature.py` | Theorem 1.3, \(f_1\) on \(x<0\) by quadrature on the real axis (no contour shift), precision adapted to the size of \(f_1\), with error estimates | Confirms the contour shift; \(\log\lvert f_1\rvert+B_*\lvert x\rvert^p\) bounded above; local rates decrease to \(B_*\); \(B_*^{1/p}B'^{1/q}=b_2(p)\) to 10 digits |
| `a1b_threshold_steepest_descent.py` | \(f\) and \(f_1\) along the steepest-descent contour; the item 6 quantities; diagnosis of `r2`'s quadrature | Table of §2.3 |
| `a2_sector_jensen_threshold.py` | The half-disc inequality (J) for \(H=G\circ Z\) built from the threshold function, \(q=1.25,1.5,1.75,2\), \(U\le10^8\) | (J) is an identity to \(2\times10^{-25}\) (no zeros in the half-disc); the ray and negative-axis slopes tend to \(\pm B'/\pi\); the arc term tends to \(-\mu\cos(\pi/q)\). So the \(\log U\) coefficients of Step 7 balance exactly at the threshold, for \(p\ne2\) as well |
| `a3_lemma_R_adversarial.py` | Lemma R and (2.2) against exhaustive, hill-climbed and applied configurations | No violation (§1) |
| `a4_halfplane_constant_closed_form.py` | Remark 4.6: \(J_s=\sqrt\pi\,\Gamma(\frac s2+1)/\Gamma(\frac s2+\frac32)\); both forms of the constant; ratios to \(b_2(p)\) for six \(p\); the limit \(2/(q^2-1)\) | Ratios 3.2005421, 2.4390821, 2, 1.706876, 1.485048, 1.2928532; the limit is reached (slowly for \(q\) near 1) |
| `a5_ingham_adversarial.py` | Proposition 7.3: the identities, and minimization of \(\lambda_{\min}/\text{bound}\) over gaps (Nelder–Mead for \(n\le8\), bounded quasi-Newton for \(n=16,32\)) | Identities to \(2\times10^{-31}\); minimum ratio 1.2548 (\(L\lvert J\rvert=2\), \(n=32\)); never below 1 |
| `f2_section8_numbers_check.py` | §2.2 | All values found |
| `f_required_fixes_check.py` | Each Old string of F1–F12 and S1–S10 occurs exactly once in `main.tex` (line printed) and no New string occurs. All fixes, and then all fixes and suggestions, are applied to copies in `/tmp`, each built with four passes | All 29 Old strings (18 in F1–F12, 11 in S1–S10) unique; both copies build with exit code 0, 19 pages, no warnings, no undefined references, no overfull or underfull boxes, no "??" |

At the end of the audit every program in `code_audit2/` was rerun from a copy in `/tmp`. Every output agrees byte for byte with the stored one, except a printed wall-clock time in `a1` (2.1 s against 2.2 s). Run times: `a1` 51 s, `a5` 19 s, the others under 10 s.

## 3. Claims against the verified record

| Verdict item (`AUDIT.md`) | Place in the paper | Status |
|---|---|---|
| Theorem M VERIFIED (pointwise or \(L^1\)-tail on one side, distribution on the other; roles exchangeable) | Theorem M, Theorem 4.3, Corollary 1.4 | Agrees |
| Sharp constant, also at the threshold | Theorem 1.3, Proposition 3.1(ii) | Agrees (threshold for \(p\ne2\) marked as checked by the blind reconstruction only) |
| N130 → PARTIAL (modest) | abstract ("partial answer"), §1.4 | Agrees |
| (a)–(c) without localization and (LOC) OPEN | §1.2 (bold sentence), §1.4, §7 ("open" labels), §9 items 1–2 | Agrees |
| Theorem M with the sharp constant NEW AS FAR AS WE CAN TELL | §1.5 "Novelty" | Agrees |
| Half-plane version KNOWN IN SUBSTANCE (Dzhrbashyan 1957 + layer cake) | §1.3, §1.5, Remark 4.6, abstract | Agrees |

- **The hostile audit's fixes.** F1 (support hypothesis in (LOC′), new proof of Proposition 7.2), F2 (Example 6.3), F3 (Ingham constant), F4 (Remark 7.4 restricted), F5 (minor points), F6 (Dzhrbashyan, Havin) and F7 (closing paragraph of Example 6.3 made heuristic) are all incorporated. I checked each against `audit_hostile_A.md`. The false claims named in F4 and F7 are gone.
- **Verification markers.** They agree with the record, with one exception. Line 167 lists Corollaries 4.8 (order level) and 4.9 (polynomial exceptional sets) as "checked by both passes". The blind reconstruction proved only R1–R6 (`AUDIT.md`, l. 21–30): Theorem M with roles exchanged, sharpness, the trivial case and the \(H^2\) characterization, finitely many centres (Corollary 1.5), (LOC′), and Ingham. It never treated these two corollaries; only the hostile audit did (F3).
- **Code.** The claims of §10 ("unchanged copies", reruns, byte-identical blind outputs) are correct (§2.1).
- **Not recorded.** The record does not assess the novelty of the threshold functions; see decision 2.

## 4. Literature

| Source | What was checked | Result |
|---|---|---|
| [N92] = P004, p. 121 (quotation, line 70) | Russian text against the OCR `data/pdf/P004.txt` (l. 170–182) | The text is right. The translation (line 73) renders "Хорошего аналога для убывания по распределению здесь получить не удается" as "A good analogue for decay in distribution cannot be obtained here", i.e. as an impossibility statement. The verb "не удается" says that the author does not succeed (compare Nazarov's own English in N93, l. 1692: "though we do not succeed very much"). F1. The italics in the translation are not in the original (S2) |
| [N93] English file | All quoted line ranges (l. 1689–1693, 2100–2111, 2142–2158, 2196–2227, 2256–2331, 2339–2344, 2374–2378, 2677–2694, 2880–2902) | Correct, except the misprint \((\sin\frac\pi2)^q\), which is on l. 2223 and 2226, not 2222 (F2), and the quoted sentence "Constants … are the best possible", which ends on l. 2159 (S3). N93 attributes the theorem, both parts (A) and (B), to Morgan (l. 2140), and states it for \(p\ge2\), \(f\in S\) (Remark 4.7 notes this) |
| [Mor] Morgan 1934 | Not accessible to me (the publisher's page requires a browser check) | Attribution conflict, decision 1 |
| [Dem] Demange 2009, §1.6 (pp. 24–27) | Theorem 1.6.5 (p. 25), the remark on p. 26, Lemma 1.6.6 (p. 27), reference [23] | Theorem 1.6.5 is for \(1<p<2\) and \(f\in S'(\mathbb R^d)\), with the conditions (1.32) \(f e^{2\pi p^{-1}a^p\lvert x_1\rvert^p}\chi_+(x_1)\in S'\) and \(\hat fe^{2\pi q^{-1}b^q\lvert\xi_1\rvert^q}\chi_+(\xi_1)\in S'\); \(f=0\) if \(ab>\sin(\pi/p)\). The memoir prints \(\lvert x_1\rvert^q\) for \(\lvert\xi_1\rvert^q\), a misprint. With \(B=2\pi a^p/p\) and \(B'=2\pi b^q/q\), \(ab=\sin(\pi/p)\iff B^{1/p}B'^{1/q}=b_2(p)\), as Remark 5.2 says. The quotation on line 116 is exact. Right after it, Demange explains that Nazarov's entire function, whose bounds lose \(o(\lvert x\rvert^p)\) in the exponent, gives solutions only for \(ab<\sin(\pi/p)\) (p. 27). The functions of Theorem 1.3 have no such loss, so they are solutions at \(ab=\sin(\pi/p)\) (F4, F5). [23] is N93. Demange credits the one-sided version to Nazarov (p. 24: "Nazarov gave in [23] an interesting analogue of Theorem 1.1.6, which can be called a one-sided uncertainty principle") |
| [BD] survey | §7, Theorem 7.2 ("One-sided Morgan type", the same statement), reference [33]; bibliographic data | Volume 57 (2006), Vol. Extra, 1–36: the journal issue's records and MR2264204, Zbl 1107.30021 agree (F10). No DOI exists; there is an open copy on RACO. BD, §7: "Previous one-sided versions of Morgan's Theorem are due to Nazarov [33]", where [33] is N93 |
| [BDJ] | Bibliographic data | DOI 10.4171/RMI/337 (vol. 19, no. 1, 23–55): F11 |
| [Dz] Dzhrbashyan 1957 | Theorem 1 (p. 9), the remark after its proof (pp. 10–11), in the scanned copy | The description on line 118 is accurate. **Half-line question:** the remark replaces the integrability of \(f(t)e^{p(\lvert t\rvert)}\) on \(\mathbb R\) by \(f\in L^1(\mathbb R)\) and the integrability of \(f(t)e^{p(t)}\) on the ray \((0,+\infty)\), so \(\Phi\) is analytic only in a half-plane. Havin calls these pairs "unilaterally sufficient". The hostile audit's \((-\infty,0)\) is the reflected form. "A half-line" is correct, and the reflection \(t\mapsto-t\) transfers the statement to \(\mathbb R_-\) (S8 makes this explicit). I also rederived Remark 4.6's half-plane constant from Carleman's formula and Lemma R (§1) |
| [Hv] Havin's survey, §2.2 | The quotation on line 118 | Exact |
| [HJ] pp. 128–137, [Le] Lectures 24–25 | Not accessible to me either | The paper's disclosure (§1.5, §9 item 5) is adequate |
| [In] Ingham 1936 | The cosine-weight argument; bibliographic data | Correct; DOI 10.1007/BF01180426, issue no. 1 (F11) |
| [LL] Theorem 1.14 | The bathtub principle | Correct; DOI 10.1090/gsm/014 (2nd edition, 2001) (F11) |
| [Ru] Theorem 13.6 (Runge) | Statement used | Correct; no DOI exists |
| AB, Ben, Dem, Ga, HJ, Hv, Le, Mor, N92, PW | DOIs and metadata in the DOI registry | All ten DOIs resolve to the cited works, with matching volume, issue, pages and year |
| CGP, HW, JPR, Lys, Mal | arXiv records | Identifiers, titles, authors and years match. Cited only as related work; contents not checked |
| [SOS] | Author line | "Curated by Paata Ivanisvili", as the author rule requires for citations of the collection's own papers |

The five entries without a DOI named in `STATUS.md` §7 item 9 resolve as follows:
- BDJ, In and LL have DOIs (F11);
- BD and Ru have none, and neither do N93 (which has a Zbl number instead) or Dz.

## 5. Build and formalities

- **Build.** I built `main.tex` alone in a fresh directory in `/tmp`, with four compilation passes in non-stop mode with halt on error.
  - Every pass exits with code 0.
  - The result has 19 pages and 39 fonts, all embedded.
  - The final log has no warnings, no undefined references or citations, no overfull or underfull boxes, and no rerun request.
  - The text has no "??".
  - The extracted text is identical to that of the working-tree `main.pdf`.
- **Metadata.** Title as in line 48; author "Curated by Paata Ivanisvili" (`pdfauthor`, line 9); Creator and Producer empty.
- **Author line.** Line 49 is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- **Acknowledgment.** Line 696 is exactly the one prescribed sentence. It occurs once in `main.tex`, and nowhere in `code/` or `STATUS.md`.
- **Names, e-mails, affiliations.** `main.tex`, the PDF text and `code/` contain no e-mail address, affiliation, or company or product name apart from the prescribed acknowledgment. Line 673 lists the numerical software and its versions (decision 4).

## Required fixes

Each fix gives the line of `main.tex`, the problem, the old text and the new text. Every Old string occurs exactly once in `main.tex`, and no New string occurs (`code_audit2/f_required_fixes_check.py`). A copy with F1–F12 applied builds cleanly (19 pages; §2.4). F8 also needs a coordinator decision on where its numbers are to be sourced (decision 3).

**F1.** Line 73 (translation of the P004 quotation). "Хорошего аналога … здесь получить не удается" says that the author does not succeed in obtaining a good analogue, not that one cannot exist. The present translation attributes to Nazarov an impossibility claim that he did not make. That claim would also contradict the paper's own framing of the question as open.

Old:
```tex
\emph{A good analogue for decay in distribution cannot be obtained here.
```
New:
```tex
\emph{I do not succeed in obtaining a good analogue for decay in distribution here.
```

**F2.** Line 116. In the English file of N93, \((\sin\frac\pi2)^q\) is printed on l. 2223 and l. 2226. Line 2222 reads "\(x\to-\infty\), \(x\in\mathbb R\), and".

Old:
```tex
(and l.~2222 prints $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$)
```
New:
```tex
(and l.~2223 and~2226 print $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$)
```

**F3.** Line 167, and the headers of Corollaries 4.8 and 4.9 (lines 440, 448). The blind reconstruction proved only its statements R1–R6 (`AUDIT.md`, l. 21–30), and none of them is the order-level form or the polynomial-growth corollary. These two corollaries were checked by the hostile audit only ("Cor. 2.4–2.6 VALID (minor)"; Corollary 1.5, the finitely-many-centres case, is R4 and stays in the list). They need the † marker that the paper uses for single-pass results.

Old (line 167):
```tex
Corollaries~\ref{cor:loc}, \ref{cor:order}, \ref{cor:poly}, Lemma~R,
```
New:
```tex
Corollary~\ref{cor:loc}, Lemma~R,
```
Old (line 167):
```tex
Results marked \auditonly\ were checked by the hostile audit only: Proposition~\ref{prop:noscale},
```
New:
```tex
Results marked \auditonly\ were checked by the hostile audit only: Corollaries~\ref{cor:order} and~\ref{cor:poly}, Proposition~\ref{prop:noscale},
```
Old (line 440):
```tex
\begin{corollary}[order level]\label{cor:order}
```
New:
```tex
\begin{corollary}[order level \auditonly]\label{cor:order}
```
Old (line 448):
```tex
\begin{corollary}[exceptional sets growing polynomially at the origin]\label{cor:poly}
```
New:
```tex
\begin{corollary}[exceptional sets growing polynomially at the origin \auditonly]\label{cor:poly}
```

**F4.** Line 495 (Remark 5.2) and line 171 ("What we could access"). The memoir is openly available, and §1.6 settles the question that the remark leaves open.
- Theorem 1.6.5 assumes, for \(1<p<2\) and \(f\in S'(\mathbb R^d)\), that \(fe^{2\pi p^{-1}a^p\lvert x_1\rvert^p}\chi_+(x_1)\) and \(\hat fe^{2\pi q^{-1}b^q\lvert\xi_1\rvert^q}\chi_+(\xi_1)\) are in \(S'\), where \(\chi_+\) is smooth, vanishes on \((-\infty,1]\) and equals 1 near \(+\infty\).
- The functions of Theorem 1.3 at the threshold satisfy \(\lvert f(x)\rvert e^{B\lvert x\rvert^p}\le C\) and \(\lvert\hat f(\xi)\rvert e^{B'\lvert\xi\rvert^{p'}}\le C\) on \(\mathbb R_-\). After \(x\mapsto-x\) these bounds hold on \((0,\infty)\), and the weighted functions are bounded, hence tempered.
- With \(B=2\pi a^p/p\) and \(B'=2\pi b^q/q\), the threshold is \(ab=\sin(\pi/p)\).
- Demange's remark on p. 26 says that he knows no solution there. On p. 27 he explains that Nazarov's entire function, whose bounds carry \(o(\lvert x\rvert^p)\) in the exponent, gives solutions only for \(ab<\sin(\pi/p)\).

So the threshold functions are solutions in exactly the sense of the remark. The marker ‡ can stay.

Old (line 495):
```tex
We could not consult \cite[\S1.6]{Dem} beyond the statement quoted in Section~\ref{sec:known}, so we do not know whether these functions are ``solutions'' in the sense of that remark; we record the observation for the reader.
```
New:
```tex
After the reflection $x\mapsto-x$ these bounds hold on $(0,\infty)$, and bounded functions are tempered distributions; so for $1<p<2$ the reflected functions satisfy the hypotheses (1.32) of \cite[Theorem~1.6.5]{Dem} (with $d=1$) with $ab=\sin(\pi/p)$. They are not zero, so they are examples of ``solutions for $ab=\sin(\pi/p)$'' in the sense of the remark quoted in Section~\ref{sec:known}, which follows the proof of \cite[Theorem~1.6.5]{Dem}.
```
Old (line 171):
```tex
Havin's survey \cite[\S2.2]{Hv}, and the English file of \cite{N93}.
```
New:
```tex
Havin's survey \cite[\S2.2]{Hv}, the English file of \cite{N93}, and \S1.6 of Demange's memoir \cite{Dem} (pp.~24--27).
```

**F5.** Line 669 (§9 item 6). After F4 the open problem is settled. Delete the whole line:

Old:
```tex
\item \emph{Demange's critical case.} Check Remark~\ref{rem:demange} against \cite[\S1.6]{Dem}.
```
New: (nothing; the line is removed, so §9 has five items).

**F6.** Line 561 (end of Example 6.3). Theorem M takes the time side pointwise (or as an \(L^1\) tail) and the frequency side in distribution. In Example 6.3 the time side is pointwise (\(\lvert f_X\rvert\le\frac32\varphi\), item (i)) and the frequency side is in distribution (item (ii)). So \(f_X\) is in the setting of Theorem M itself. Corollary 1.4, which exchanges the roles, is the wrong reference.

Old:
```tex
Each $f_X$ is, of course, covered by Theorem~M with the roles exchanged (Corollary~\ref{cor:exchange}).
```
New:
```tex
Each $f_X$ is, of course, in the setting of Theorem~M, since its time side is bounded pointwise by $\frac32\varphi$.
```

**F7.** Line 605 (proof of Proposition 7.2). By (LOC′)(i), \(h=f_1\) on \(\mathbb R_-\) satisfies only the growth condition (H1) (with \(BK^{-p}\)), not hypothesis (i) of Theorem M. Theorem 4.3 is the statement with hypothesis (H1); Lemma 4.2 shows that (i) implies (H1), not the converse.

Old:
```tex
Theorem~M gives $h\equiv0$
```
New:
```tex
Theorem~\ref{thm:Mgen} gives $h\equiv0$
```

**F8.** Line 654 (§8 item 6). For \(q<2\) and \(\lvert x\rvert\ge1\), the values printed by `r2_extremal.py` come from an unconverged quadrature (§2.3). The converged values are 471.50560 and 31.73862 at \(x=-3\). The four evaluated values of \(\log\lvert f_1\rvert+B_*\lvert x\rvert^p\) lie between \(-5.2829\) and \(-0.2856\), not between \(-5.1\) and \(-0.29\), and there are four points, not the interval. The sentence also does not say what \(f\) is (the inverse Fourier transform of \(E\)).

Old:
```tex
At $x=-3$, $-\log|f(x)|/|x|^p$ equals $471.505$, $31.738$, $9.806$ against $B_*=471.529$, $31.825$, $\pi^2$ for $q=1.25,1.5,2$, and $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits; for $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ stays between $-5.1$ and $-0.29$ on $[-3,-0.5]$.
```
New:
```tex
For the inverse Fourier transform $f$ of $E$, $-\log|f(x)|/|x|^p$ at $x=-3$ equals $471.506$, $31.739$, $9.806$ against $B_*=471.529$, $31.825$, $\pi^2$ for $q=1.25,1.5,2$, and $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits; for $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ at $x=-0.5,-1,-2,-3$ lies between $-5.29$ and $-0.28$. For $q<2$ and $|x|\ge1$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point is not converged (it prints $471.505$, $31.738$, and $-5.0643$ at $q=1.25$, $x=-3$); the values above come from a quadrature on the real axis with error control and agree with an integration along the steepest-descent contour.
```

**F9.** Line 659 (§8 item 12). The range \(1.53\) to \(1.99\) is that of the base point \(i/2\) only. The same output reports the base points \(2i\) and \(10i\), and the range of \(R\) is not stated.

Old:
```tex
for a Gaussian plus a bump at $-5$ the Jensen gap stays bounded ($1.53$ to $1.99$)
```
New:
```tex
for a Gaussian plus a bump at $-5$ the Jensen gap stays bounded as $R$ grows from $50$ to $3200$ ($1.53$ to $1.99$ at the base point $i/2$, $6.08$ to $7.92$ at $2i$, $26.6$ to $35.8$ at $10i$)
```

**F10.** Line 705 (bibliography, [BD]). The year is printed in the place of the volume. The survey is in Collect. Math. **57** (2006), Vol. Extra (Número Extraordinario 1), 1–36 (MR2264204, Zbl 1107.30021).

Old:
```tex
Collect. Math. \textbf{2006}, Vol. Extra, 1--36.
```
New:
```tex
Collect. Math. \textbf{57} (2006), Vol. Extra, 1--36.
```

**F11.** Lines 708, 735, 744 (bibliography). Three of the five entries without a DOI have one. The DOI registry confirms the title, volume, issue and pages; Ingham's paper is in issue no. 1.

Old (line 708):
```tex
Rev. Mat. Iberoamericana \textbf{19} (2003), no.~1, 23--55.
```
New:
```tex
Rev. Mat. Iberoamericana \textbf{19} (2003), no.~1, 23--55, \href{https://doi.org/10.4171/RMI/337}{doi:10.4171/RMI/337}.
```
Old (line 735):
```tex
Math. Z. \textbf{41} (1936), 367--379.
```
New:
```tex
Math. Z. \textbf{41} (1936), no.~1, 367--379, \href{https://doi.org/10.1007/BF01180426}{doi:10.1007/BF01180426}.
```
Old (line 744):
```tex
Graduate Studies in Mathematics \textbf{14}, Amer. Math. Soc., Providence, RI, 2001.
```
New:
```tex
Graduate Studies in Mathematics \textbf{14}, Amer. Math. Soc., Providence, RI, 2001, \href{https://doi.org/10.1090/gsm/014}{doi:10.1090/gsm/014}.
```

**F12.** Line 655 (§8 item 8). `h1_kernel_and_constants.py` prints the ratios for all six values of \(p\), including \(p=3,5,10\) (lines 43–48 of its output: "ratio to b2=1.7069", "1.4850", "1.2929"). The clause saying that they come from a quadrature outside the programs is false. `STATUS.md` §5 should be corrected with the revision.

Old:
```tex
$3.2005$, $2.4391$, $2$ for $p=1.25,1.5,2$ (and $1.7069$, $1.4850$, $1.2929$ for $p=3,5,10$ by a direct quadrature, which is not among the programs)
```
New:
```tex
$3.2005$, $2.4391$, $2$, $1.7069$, $1.4850$, $1.2929$ for $p=1.25$, $1.5$, $2$, $3$, $5$, $10$
```

## Optional suggestions

All Old strings below occur exactly once in `main.tex` and do not overlap the required fixes. A copy with F1–F12 and S1–S10 applied builds cleanly (§2.4).

**S1.** Line 554 (Example 6.3(ii)). The union bound is proved for \(0<s<2\), and \(\Psi(t)<2\) for every \(t>0\), so the detour through \(t_1\) is not needed.

Old:
```tex
This covers the levels $\Psi(t)<1$, i.e.\ $t>t_1=(9\log2/\pi)^{1/2}\approx1.41$, which is all a distribution majorant needs; in fact it covers all $t>0$.
```
New:
```tex
Since $\Psi(t)<2$ for every $t>0$, this covers all $t>0$.
```

**S2.** Line 73. The italics in the translation are not in the original.

Old:
```tex
Here [6] is Morgan's paper \cite{Mor},
```
New:
```tex
The emphasis is ours. Here [6] is Morgan's paper \cite{Mor},
```

**S3.** Line 116. The statement starts with the attribution on l. 2140, and the quoted sentence ends on l. 2159. Demange's theorem is for \(1<p<2\) only.

Old:
```tex
in the form of \cite[\S2.3, l.~2142--2158]{N93}
```
New:
```tex
in the form of \cite[\S2.3, l.~2140--2159]{N93}
```
Old:
```tex
Demange \cite[Theorem~1.6.5]{Dem} proved a one-sided Morgan theorem with
```
New:
```tex
For $1<p<2$, Demange \cite[Theorem~1.6.5]{Dem} proved a one-sided Morgan theorem with
```

**S4.** Line 116 (only if the coordinator keeps the present attribution; see decision 1). Record that the attribution of the one-sided version is disputed in the literature.

Old:
```tex
Two-sided integral conditions of Beurling--H\"ormander type are treated in \cite{BDJ,BD}.
```
New:
```tex
Demange \cite[\S1.6]{Dem} and the survey \cite[\S7]{BD} attribute the one-sided version to Nazarov \cite{N93}, whereas \cite[l.~2140]{N93} attributes the whole theorem to Morgan \cite{Mor}. Two-sided integral conditions of Beurling--H\"ormander type are treated in \cite{BDJ,BD}.
```

**S5.** Line 171. "is the hostile audit's \auditonly" reads awkwardly.

Old:
```tex
is the hostile audit's \auditonly;
```
New:
```tex
was made by the hostile audit only \auditonly;
```

**S6.** Line 427 (Remark 4.6). Give the closed form of \(J_s\), so that the ratios can be checked by hand (`a4` confirms it).

Old:
```tex
J_s=\int_0^\pi\sin^{s+1}\theta\,d\theta .
```
New:
```tex
J_s=\int_0^\pi\sin^{s+1}\theta\,d\theta=\frac{\sqrt\pi\,\Gamma(\frac s2+1)}{\Gamma(\frac s2+\frac32)} .
```

**S7.** Line 167. Lemma 2.1 was checked by both passes (hostile: `h1`; blind: `r1_harmonic_measure`, `r1_kernel_symbolic`), but it is in neither list.

Old:
```tex
Lemmas~\ref{lem:H1} and~\ref{lem:cp},
```
New:
```tex
Lemmas~\ref{lem:kernel}, \ref{lem:H1} and~\ref{lem:cp},
```

**S8.** Line 118 (Dzhrbashyan). Make the half-line explicit (§4).

Old:
```tex
on a half-line, in which case $\Phi$ is analytic only in a half-plane
```
New:
```tex
on the half-line $(0,+\infty)$ (equivalently, after the reflection $t\mapsto-t$, on $\Rm$), in which case $\Phi$ is analytic only in a half-plane
```

**S9.** Line 673. `h5` took 30.8 s here, against "about 70 seconds" in the paper.

Old:
```tex
and \texttt{h5\_example\_3\_3.py} (about $70$ seconds)
```
New:
```tex
and \texttt{h5\_example\_3\_3.py} (between $30$ and $70$ seconds, depending on the machine)
```

**S10.** Line 55 (abstract; see decision 1). This is a neutral wording that does not depend on who first proved the one-sided version.

Old:
```tex
which is Morgan's one-sided constant.
```
New:
```tex
which is the constant of the one-sided Morgan theorem.
```

## Decisions for the coordinator

1. **Attribution of the one-sided theorem (Morgan or Nazarov).**
   - N93 (l. 2140) attributes the whole theorem, including the one-sided part (B) with \(b_2(p)\), to Morgan 1934.
   - Demange (§1.6, p. 24) and the Bonami–Demange survey (§7) attribute the one-sided version to Nazarov, citing N93.
   - Nazarov's own wording in P004 ("the conclusion of Morgan's theorem remains valid if …") does not settle it.
   - I could not access Morgan's paper.

   Affected places: the abstract ("which is Morgan's one-sided constant", line 55), lines 140 and 460 ("the sharpness part of Morgan's theorem"), and "Morgan's extremal function" for N93's function of l. 2256–2331 (lines 653, 683). The title and keywords use "Morgan theorem" only as a name, as BD do ("One-sided Morgan type"). My recommendation: neutral wording (S10, and "the extremal function of [N93]") plus S4, unless someone can read Morgan 1934.
2. **Novelty of the threshold functions for \(p\ne2\).** After F4, Theorem 1.3 at the threshold answers a question that Demange (2009) states explicitly as open. On the other hand:
   - N93 (l. 2160–2161) says that in case (B) an example "attaining" \(b_2(p)\) exists. The quotation marks are in the original, and Demange reads that example as one with \(o(\lvert x\rvert^p)\) losses.
   - The threshold construction was checked only by the blind reconstruction (and now by this audit).
   - Havin–Jöricke and Levin were not accessible.

   The paper currently says "For Theorem 1.3 we make no novelty claim" (line 169), and the record does not assess this. F4 states only the mathematical fact. Whether to upgrade the novelty statement is the coordinator's decision. I recommend keeping "no novelty claim" and letting Remark 5.2 speak.
3. **Sourcing the corrected numbers of F8.** Options:
   - (a) Copy `code_audit2/a1_threshold_direct_quadrature.py` and `code_audit2/a1b_threshold_steepest_descent.py`, with their outputs, into `code/`. Both are self-contained and run unchanged from any directory (51 s and 6 s). This needs:
     - two rows in the table of §10, e.g. `\texttt{a1\_threshold\_direct\_quadrature.py} & paper audit & Theorem~\ref{thm:sharp}: $f_1$ by quadrature on the real axis\\` and `\texttt{a1b\_threshold\_steepest\_descent.py} & paper audit & Theorem~\ref{thm:sharp}: $f$, $f_1$ on the steepest-descent contour; Section~\ref{sec:numerics}, item~6\\`;
     - "four sources … and the paper audit" in the first sentences of §10;
     - "\texttt{a1\_threshold\_direct\_quadrature.py} (about \(50\) seconds)" in the run-time sentence.

     `a1` prints wall-clock times, so its output is not byte-reproducible unless that print is removed.
   - (b) Keep `r2` as the only source and quote only its converged values (\(q=2\), and \(x=-0.5\) for all \(q\)), dropping the others.
   - Changing `r2_extremal.py` itself would break the "unchanged copies" statement of §10.

   I recommend (a).
4. **Software names on line 673.** The paper names the numerical software and its versions (Python, NumPy, SciPy, SymPy, mpmath). This is standard practice and is done in the other papers of the collection, but the coordinator should confirm that it is compatible with the rule on tool names.
5. **`STATUS.md`** (the writer's file, not mine to edit). With the revision, update:
   - §5: the \(p=3,5,10\) ratios are printed by `h1` (F12); `h5` takes 31 s on another machine;
   - §7 items 5 and 9, which F4 and F10–F11 settle;
   - the label map (Remark 5.2 is no longer hedged).

## Own scripts and outputs (`code_audit2/`)

| Program | Output | Purpose |
|---|---|---|
| `a1_threshold_direct_quadrature.py` | `a1_threshold_direct_quadrature_output.txt` | Theorem 1.3: \(f_1\) by quadrature on the real axis with error control (§2.3, §2.4) |
| `a1b_threshold_steepest_descent.py` | `a1b_threshold_steepest_descent_output.txt` | Theorem 1.3: \(f\), \(f_1\) on the steepest-descent contour; the item 6 values; diagnosis of `r2` (§2.3) |
| `a2_sector_jensen_threshold.py` | `a2_sector_jensen_threshold_output.txt` | (J) in the half-disc for the threshold functions with \(p\ne2\) (§2.4) |
| `a3_lemma_R_adversarial.py` | `a3_lemma_R_adversarial_output.txt` | Lemma R and (2.2) (§1) |
| `a4_halfplane_constant_closed_form.py` | `a4_halfplane_constant_closed_form_output.txt` | Remark 4.6 (§1, §2.4) |
| `a5_ingham_adversarial.py` | `a5_ingham_adversarial_output.txt` | Proposition 7.3 (§1, §2.4) |
| `f2_section8_numbers_check.py` | `f2_section8_numbers_check_output.txt` | Every computed value of §8 in the named output (§2.2) |
| `f_required_fixes_check.py` | `f_required_fixes_check_output.txt` | Uniqueness of every Old string and builds of the patched copies (§2.4) |

The `f*` programs take the path of `main.tex` or `code/` as an argument and only read it. All programs were run from copies in `/tmp`.

## Confirmation round (revision 1)

Date: 2026-12-10 (UTC). Revision 1 is commit e46ef551. I compared its `main.tex` word by word with version 1 (`git show a6fac085:paper/one-sided-morgan-distribution/main.tex`; 43 lines inserted, 42 deleted). I also read `AUDIT_paper_1.md` and the fix table of `STATUS.md` (R1–R8). No git command that writes was run. `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` were not modified. The new scratch files are `code_audit2/c1_*` and `code_audit2/c2_*` (C4).

### Files checked

| file | md5 | check |
|---|---|---|
| `main.tex` | `e9de86bb97d9b56cd4400b5bc819318c` | matches the brief and `STATUS.md`; identical to the file in commit e46ef551 |
| `main.pdf` (working tree) | `c8cdcbd87fcabbae3d2e3f26f8f48030` | matches; 20 pages, 777 740 bytes |
| `STATUS.md` | `f8cbd8257727ccbbc9b6bb150d6785ea` | matches |
| `AUDIT_paper_1.md` | `6e699b567c186f72b75e290e30d1509e` | as listed in `STATUS.md` R1 |
| `code/a1_threshold_direct_quadrature.py` and output | `a795313874facf5261e1af11e6ce933b`, `292dfbb34053fedfa3d2f60b24ec0a28` | byte-identical to the files in `code_audit2/` |
| `code/a1b_threshold_steepest_descent.py` and output | `88ec43c8dbca0e91aa3676677ecf858b`, `cde6472d4597765ebefd2cf79566f691` | byte-identical to the files in `code_audit2/` |
| `data/pdf/arch_paper.tex` (English file of [N93]) | `347f6f8b717c4c5e0c658726c2e49bb3` | l. 1682, 2116, 2138–2162, 2196, 2220–2228, 2339–2349; reference 9 |
| Demange's memoir (third-party PDF kept in `/tmp`) | `66866d4a4a7569e26050db7f5221f62c` | the same copy as the other two readers; p. 7 and §1.6 (pp. 24–32) |
| Dzhrbashyan 1957 (scan kept in `/tmp`) | `302a718a89e0a0053eb3229523e90eab` | the remark on pp. 10–11 |
| `targets/one-sided-distribution-uncertainty/blind_reconstruction_A.md` | `e285f16a2e670fb7aedc0589478c85eb` | Lemma A |
| `catalog/papers/P004.md` | `8cf288ab47f355132487254440a7bad5` | the nature of [N92] |

The three md5 values of the brief were checked first and again at the end.

### Verdict: FAIL

All twelve of my required fixes are in Revision 1: eight exactly as I specified them, and four (F1, F4, F6, F8) in merged or ruled wording. All are correct except two details, and both details come from my own round-1 texts. The other audit's fixes, the merged edits, the attribution and literature rulings and the writer's additions are correct. The build is clean and the formalities are met. Two statements are still wrong:

- **R1.** §8 item 7 and the `r2_extremal.py` row of the §10 table say that r2's quadrature has not converged "for \(q<2\) and \(\lvert x\rvert\ge1\)". At \(q=1.5\), \(x=-1\) it has converged. There the quadrature routine's own error estimate is at most \(4\cdot10^{-33}\) of the value, and r2's \(\log\lvert f\rvert\) and \(\log\lvert f_1\rvert\) agree with a1b to within \(2\cdot10^{-29}\). This is why r2 prints the correct \(-1.1444\) at that point. The statement holds for \(q=1.25\), \(\lvert x\rvert\ge1\) and for \(q=1.5\), \(\lvert x\rvert\ge1.5\), where the error estimates lie between 0.047 and 0.45 of the value. The overstatement is mine (§2.3, F8 and decision 3(b) of my report), and the ruling's wording took it over.
- **R2.** §1.5 lists "§1.6 of Demange's memoir (pp. 24–27)" among the sources read. §1.6 runs from p. 24 to p. 32, and Chapter 2 starts on p. 33. Pages 24–27 run up to Lemma 1.6.6 and contain everything the paper uses. The page range comes from my F4b.

Both are text-only changes, given as three Old/New pairs at the end of this section. No theorem, proof or quoted number changes. A copy of `main.tex` with the three replacements builds cleanly and still has 20 pages (C5).

### C1. My required fixes

| fix | in Revision 1 | check |
|---|---|---|
| F1 (translation, l. 73) | the other audit's wording "I have not been able to obtain a good analogue …" (A1 F4) | same sense as mine; "The emphasis is ours." follows the quotation (S2) |
| F2 (misprint lines, l. 116) | verbatim | l. 2223 and 2226 print \((\sin\frac\pi2)^q\); A1's range l. 2196–2228 is also right, since l. 2228 ends the reduction |
| F3 (Corollaries 4.8 and 4.9) | verbatim (l. 167, 440, 448) | † in both headers; moved from "Checked by both passes" to the † list |
| F4 (Remark 5.2; access list) | Remark 5.2 merged with A1 F7a, as ruled; access list with "(pp. 24–27)" | Remark 5.2 is correct (C3, item 1); the page range is R2 |
| F5 (§9 item 6) | deleted | §9 has five items |
| F6 (Example 6.3, last sentence) | merged with A1 F2 | correct, including the writer's parenthesis (C3, item 6) |
| F7 (Proposition 7.2) | verbatim (l. 605) | — |
| F8 (§8 item 7) | rewritten, as ruled | every quoted number is correct. These are 471.506, 31.739 and 9.806; the twelve values, which lie between \(-5.29\) and \(-0.28\); r2's 471.505, 31.738 and \(-5.064\) against a1b's \(-5.283\); and r2's ratios 0.846 and 1.244 at \(q=1.25\). a1b agrees with a1 at all six points where both compute, to all digits a1b prints (four or five decimals). The r2 sentence is R1 |
| F9 (§8 item 12) | verbatim (l. 659) | — |
| F10 ([BD] volume) | verbatim (l. 709) | — |
| F11 (three DOIs) | verbatim (l. 712, 736, 745) | — |
| F12 (§8 item 8) | verbatim (l. 655) | — |

No Old string of F1–F12 remains in `main.tex`. I checked this with the lists of `f_required_fixes_check.py`.

### C2. The other audit's fixes and the edits made with them

- **A1 F1, F4, F7, F8, F12** coincide with my F7, F1, F4 + F5, F12 and F11 (C1).
- **A1 F2**, merged with my F6: correct (C3, item 6).
- **A1 F9** was superseded by the ruling (my F8).
- **A1 F3.** l. 2140–2159 (C3, item 3), l. 2196–2228, and l. 2223 and 2226 are all right.
- **A1 F5.** "announced, with proofs in [N93]": `catalog/papers/P004.md` says the note is an announcement without proofs and that the proofs are in P005 = [N93].
- **A1 F6.** On p. 10 the scan's text layer is garbled but legible, and it agrees with the other audit's quotation "f(t) ∈ L₁(−∞,+∞) и f(t)e^{p(t)} ∈ L₁(0,+∞), то функция Φ(z) будет аналитической в верхней полуплоскости Im z > 0". So "(0,+∞)" and "the upper half-plane" are right. Condition (4) involves Φ only through \(\log\lvert\Phi(u)\Phi(-u)\rvert\), so the reflection sentence is right too.
- **A1 F10.** The output of `check_theorem_M_constants` shows the grid δ = 1/2, X ∈ {5, 50, 300}, s ∈ {0.9, 0.3, 10⁻², 10⁻⁵, 10⁻¹⁰}, with largest ratio 0.9753 (output l. 21).
  - For well-separated bumps the measure is \(\sqrt{\log(1/s)/\pi}+2\sqrt{\log(\delta/s)/\pi}\).
  - Its ratio to \(3\sqrt{\log(2/s)/\pi}\) tends to 1 as s → 0.
  - So "the factor 3 cannot be lowered" is right.
- **A1 F11.** r6 prints the minima 13.0892, 4.2393, 2.4453, 1.9520 and 1.6472 of the exact minimum of \(\int_J\lvert q\rvert^2\) divided by the bound. All five are correctly rounded down.
- **A1 suggestions**, all applied correctly:
  - S1: \(r_2=\max\{2,1+t_0\}\), so \(U\ge r_2^q\) implies \(U\ge2\), and both (4.5) and (4.6) hold.
  - S2, merged with my S5.
  - S3: C3, item 7.
  - S4, merged with my S3.
  - S5: N93 l. 2142–2143 assume \(p\in[2,\infty)\), \(f\in S\).
  - S6: N93 labels the result Corollary 2.3 at l. 2116 and calls it Theorem 2.3 at l. 1682, 2339–2340 and 2349.
  - S7 = my S1; S9: C3, item 6; S10 = my S9; S11 = my F9.
  - S12: [Ben] before [BD], [Hv] before [HJ].
  - S13: "in substance".
- **My suggestions** S2, S3, S4, S6, S7 (C3, item 8), S8 and S10 are applied correctly.
- **Rulings.**
  - The eight neutral-attribution edits read correctly.
  - The attribution note matches its three sources: N93 l. 2140 with reference 9 (Morgan, J. London Math. Soc. 9), Demange p. 25, and [BD] §7 ("Previous one-sided versions of Morgan's Theorem are due to Nazarov [33]").
  - The gap sentence in "Novelty" is accurate.
  - The software names in §10 are kept, as ruled.

None of these edits introduces an error.

### C3. The writer's flagged points (`STATUS.md` R7)

1. **Remark 5.2: correct.**
   - Demange uses the paper's Fourier convention: \(\hat f(y)=\int f(x)e^{-2i\pi xy}\,dx\), on p. 7.
   - (1.32) is transcribed correctly for d = 1, and the memoir does print \(\lvert x_1\rvert^q\) in the second condition, so the misprint note is right. χ₊ is as stated.
   - The identity holds: \(B^{1/p}B'^{1/p'}=(2\pi/p)^{1/p}a\,(2\pi/p')^{1/p'}b=2\pi ab/(p^{1/p}p'^{1/p'})\).
   - The reflection argument is complete: after \(x\mapsto-x\) both weighted functions are bounded and measurable, hence tempered.
   - The last sentence renders p. 27 faithfully ("this example gives a solution for any ab < sin(π/p)"). The losses \(e^{o(\lvert x\rvert^p)}\) and \(e^{o(\lvert\operatorname{Im}z\rvert^p)}\) are those of (1.35) and of the bound before it.
   - The rest of §1.6 (pp. 28–32: Theorems 1.6.7, 1.6.8, 1.6.11, Lemma 1.6.10, Remarks 1.6.9, 1.6.12) concerns p = 2 only and does not affect the remark.
2. **Attribution page.** The writer is right. Demange's sentence "Nazarov gave in [23] an interesting analogue of Theorem 1.1.6 …" is on p. 25, under the running head "1.6. ONE-DIRECTIONAL CONDITIONS 25". My report says p. 24 (§4 table and decision 1), which is wrong. The paper gives no page number there, so nothing changes.
3. **l. 2140–2159.** Correct. l. 2140 is the attribution, l. 2142–2156 the theorem (both parts), and l. 2158–2159 the quoted sentence.
4. **§8 item 7.** See R1. My round-1 report gave error estimates at only two points. `c1_r2_convergence_all_points.py` replicates r2's integrand, break points and quadrature call (it reproduces every value r2 prints) at all of r2's points. Results for \(q<2\), \(\lvert x\rvert\ge1\), where "estimate" is the largest error estimate of the quadrature routine on one of r2's ten subintervals, divided by the value, and "error" is r2's \(\log\lvert\cdot\rvert\) minus a1b's:

   | \(q\) | \(x\) | \(f\): estimate | \(f\): error | \(f_1\): estimate | \(f_1\): error |
   |---|---|---|---|---|---|
   | 1.25 | −1 | 2.7e−1 | −9.7e−2 | 2.8e−1 | −9.7e−2 |
   | 1.25 | −1.5 | 3.3e−1 | −2.3e−2 | (not printed by r2) | |
   | 1.25 | −2 | 4.5e−1 | −1.7e−1 | 4.5e−1 | −1.7e−1 |
   | 1.25 | −3 | 3.0e−1 | +2.2e−1 | 3.0e−1 | +2.2e−1 |
   | 1.5 | −1 | 3.8e−33 | −1.5e−29 | 2.1e−33 | −1.7e−29 |
   | 1.5 | −1.5 | 4.7e−2 | −3.0e−4 | (not printed by r2) | |
   | 1.5 | −2 | 6.9e−2 | +5.8e−3 | 7.2e−2 | +5.8e−3 |
   | 1.5 | −3 | 1.1e−1 | +1.2e−2 | 1.1e−1 | +1.2e−2 |

   At \(x=-0.5\) for all \(q\), and for \(q=2\) at all \(x\), the estimates are at most \(2.2\cdot10^{-7}\) and the errors at most \(7\cdot10^{-12}\). The agreement at \(q=1.5\), \(x=-1\) is therefore not chance: the quadrature converged there.
5. **The new §1.5 sentence** describes my audit correctly. I re-derived every proof, including those of the statements marked †, ∗ and ‡, reran all programs, and found no error that changes a theorem.
6. **Example 6.3: both additions are correct.**
   - **The parenthesis.** Fix X, and let \(s=C_Xe^{-B't^2}\) with t large.
     - For large t the superlevel intervals of the two Gaussian terms overlap, so \(\{\xi<0:\lvert\hat f_X(\xi)\rvert>s\}\) is an interval with right end 0 and left end \(-X-\sqrt{\log(\delta/s)/\pi}+o(1)\).
     - Since \(\sqrt{\log(\delta/s)/\pi}=t\sqrt{B'/\pi}+O(1/t)\), its length is \(X+t\sqrt{B'/\pi}+o(1)\).
     - So the length is at most t for all large t exactly when \(B'<\pi\).
   - **The normalization note.**
     - \(\|f_X\|_2^2/\|\varphi\|_2^2=1+\delta^2+2\delta e^{-\pi X^2/2}\in[1,(1+\delta)^2]\).
     - κ = σ/(1−σ) depends only on Σ, L and λ (l. 502–509).
     - The bound \(\kappa\ge\delta^2/(4L\beta_\Sigma)-1\) is unchanged when f is scaled, because the lower bound δ/2 for \(\lvert\hat f_X\rvert\) on J and \(\beta_\Sigma^{1/2}\) scale by the same factor.
7. **Havin quotation.** The extension is verbatim against the copy of the survey text I read in round 1. The gloss on (19) (the pointwise majorization \(\lvert f(t)\rvert\le M(\lvert t\rvert)\), \(\lvert\hat f(\lambda)\rvert\le N(\lvert\lambda\rvert)\)) is right. The new clause on [HJ] matches Havin's "The results of this section (with their proofs and references) can be found in [HJ], p.128-137".
8. **Lemma 2.1.** The qualification is accurate. With \(y_0=1\), Lemma A of the blind reconstruction has the same kernels, the bounds of (i) and the inequality (iii). Its arc bound is \(Q_R\le32\sin\psi/(\pi R)\) for \(R\ge2\), against \(8\sin\tau/(3\pi U)\) in (ii).
9. **Item numbering.** The writer is right: the threshold item is §8 item 7, and item 6 is the extremal function of [N93]. My report's "item 6" (§1 table, §2.3, F8, decision 3) and the "item 6" printed by a1b mean item 7. F8's Old string and line number were right, so the fix landed in the right place.

### C4. Reruns

All from fresh copies in `/tmp`:
- `a1b_threshold_steepest_descent.py`: output byte-identical to `code/` (about 6 s).
- `r2_extremal.py`: byte-identical (about 3 s), so the r2 values quoted in item 7 are the ones it prints.
- `a1_threshold_direct_quadrature.py`: identical except one printed running time, "[34.7s]" against "[34.9s]" on the line \(q=1.25\), \(x=-1\) (about 51 s in total).
- The 28 version-1 files of `code/` are unchanged since a6fac085. Only the four files above were added.
- New: `c1_r2_convergence_all_points.py` (12 s), which loads a1b from the same folder, and `c2_remaining_fixes_check.py`, with their outputs.

### C5. Build and formalities

- **Build.** I built in a fresh directory in `/tmp` with four compilation passes in non-stop mode with halt on error, and every pass exits 0.
  - The final log has no LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request.
  - The extracted text contains no "??".
  - The PDF has 20 pages, and all fonts are embedded.
  - The extracted text, plain and with layout, is identical to that of the working-tree `main.pdf`, and both files have 777 740 bytes; the md5 differs only through the build timestamps.
- **Metadata.** The PDF title is the paper's title, the author is "Curated by Paata Ivanisvili", and Creator and Producer are empty. The author line in `main.tex` is unchanged.
- **Names.** There is no e-mail address in `main.tex` or the PDF text. The prescribed sentence appears once, as the acknowledgment, and no other company or product name occurs.
- **Patched copy.** The copy with R1a, R1b and R2 also builds with four clean passes and has 20 pages.

### C6. Notes (no change required)

- The closing remark printed by a1 (in `code/`, an unchanged copy) also says that r2 "is inaccurate for q<2 and |x|>=1", one sentence after noting agreement at \(q=1.5\), \(x=-1\). The paper does not quote it, and the copy must stay unchanged, so I leave it.
- `STATUS.md` repeats the R1 statement in R3 (row "A1 F9 / A2 F8"), in R7 item 4 ("happens to agree") and in the r2 row of the code table, and the R2 page range in R1. These should be updated with the revision.
- Optional: §8 item 7 uses "paper audit 2" before §10 defines it; "(Section~\ref{sec:code})" after the first use would help.

### Corrections to my round-1 report

Four statements in my round-1 report are wrong:
- Demange's attribution sentence is on p. 25, not p. 24.
- The threshold examples are §8 item 7, not item 6.
- r2's quadrature converged at \(q=1.5\), \(x=-1\). So §2.3 and F8 should say "unconverged for \(q=1.25\), \(\lvert x\rvert\ge1\) and \(q=1.5\), \(\lvert x\rvert\ge1.5\)", and the list of r2's converged values in decision 3(b) also includes \(q=1.5\), \(x=-1\).
- §1.6 of the memoir ends on p. 32, not p. 27.

The first two do not affect the paper. The last two are R1 and R2.

### Required changes (exact Old/New)

Each Old string occurs exactly once in `main.tex` (`c2_remaining_fixes_check_output.txt`).

**R1a.** Line 654 (§8 item 7). Old:
```tex
For $q<2$ and $|x|\ge1$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged:
```
New:
```tex
For $q=1.25$ and $|x|\ge1$, and for $q=1.5$ and $|x|\ge1.5$, the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged:
```

**R1b.** Line 689 (§10, row of `r2_extremal.py`). Old:
```tex
Theorem~\ref{thm:sharp} (not converged for $q<2$, $|x|\ge1$);
```
New:
```tex
Theorem~\ref{thm:sharp} (not converged for $q=1.25$, $|x|\ge1$ and for $q=1.5$, $|x|\ge1.5$);
```

**R2.** Line 171 (§1.5, "What we could access"). Old:
```tex
\S1.6 of Demange's memoir \cite{Dem} (pp.~24--27),
```
New:
```tex
pp.~24--27 of \S1.6 of Demange's memoir \cite{Dem},
```
If the writer has read the whole section, `\S1.6 of Demange's memoir \cite{Dem} (pp.~24--32),` is equally correct.

### Files added to `code_audit2/` in this round

| Program | Output | Purpose |
|---|---|---|
| `c1_r2_convergence_all_points.py` | `c1_r2_convergence_all_points_output.txt` | error estimates and actual errors of r2's quadrature at every point it prints (C3, item 4) |
| `c2_remaining_fixes_check.py` | `c2_remaining_fixes_check_output.txt` | uniqueness of the Old strings of R1a, R1b, R2, and builds of the unpatched and patched copies (C5) |

## Confirmation round (revision 2)

Date: 2026-12-10 (UTC). Revision 2 is commit 43c5f3f5. As before, no git command that writes was run, and `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` were not modified. No new files were added to `code_audit2/`.

### Files checked

| file | md5 | check |
|---|---|---|
| `main.tex` | `bfd7969f88fe8d3f71aaca20f9e0b388` | matches the brief; identical to the file in commit 43c5f3f5 |
| `main.pdf` (working tree) | `0fc7e21a81e114004f6b5b6580180c04` | matches the brief; 20 pages, 778 081 bytes |
| `STATUS.md` | `2eb1e537944fc1f7f246a0764c75ba88` | not given in the brief; recorded here |

### Verdict: PASS

All three required changes of my revision-1 confirmation are made correctly, and nothing else in `main.tex` changed.

### Checks

- **Exactly three changes.** Against `git show e46ef551:paper/one-sided-morgan-distribution/main.tex`, the diff touches lines 171, 654 and 689 only (3 lines inserted, 3 deleted). Applying the three stated replacements to the revision-1 file reproduces revision 2 byte for byte. Each Old string occurred once in revision 1 and no longer occurs.
- **Line 654 (R1a).** The new text is "For $q=1.25$, $|x|\ge1$ and for $q=1.5$, $|x|\ge1.5$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged (at $q=1.5$, $x=-1$ it has converged and agrees with \texttt{a1b}):".
  - It states the same range as my R1a.
  - I checked the parenthetical against `c1_r2_convergence_all_points.py`, rerun from fresh copies in `/tmp` with output byte-identical to the stored one. At q = 1.5, x = −1 the largest error estimate on r2's subintervals is 3.8·10⁻³³ of the value for f and 2.1·10⁻³³ for f₁. r2's log|f| and log|f₁| differ from a1b's by 1.5·10⁻²⁹ and 1.7·10⁻²⁹, and r2 prints a1b's −1.1444.
  - The range itself is confirmed by the same output: the estimates are between 0.047 and 0.45 at every printed point with q = 1.25, |x| ≥ 1 or q = 1.5, |x| ≥ 1.5.
  - The rest of the item is unchanged and correct (C1 of the revision-1 round).
- **Line 689 (R1b)** and **line 171 (R2)**: my New texts, verbatim.
- **`STATUS.md`.** The new Revision 2 table and the in-place annotations (§10 note, R7 item 4, the r2 row of the code table) are accurate. One record entry still has the old page range: the R1 inputs table, line 22, "§1.6 (pp. 24–27)". It is not part of the paper, and annotating it is optional.
- **Build.** I built in a fresh directory in `/tmp` with four compilation passes in non-stop mode with halt on error.
  - Every pass exits 0.
  - The final log has no LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request.
  - The extracted text contains no "??".
  - The PDF has 20 pages, and all fonts are embedded.
  - The extracted text, plain and with layout, is identical to that of the working-tree `main.pdf`, and both files have 778 081 bytes.
- **Formalities.** These are unchanged:
  - the PDF title is the paper's title, the author is "Curated by Paata Ivanisvili", and Creator and Producer are empty;
  - the author line is unchanged;
  - there is no e-mail address in `main.tex` or the PDF text;
  - the prescribed sentence appears once, as the acknowledgment.
