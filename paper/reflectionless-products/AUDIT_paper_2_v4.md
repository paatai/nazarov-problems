# Paper audit 2, version 4 — `paper/reflectionless-products/`

Auditor: paper auditor 2 (version 4), 2026-12-10. Protocol read first: `targets/ROLES.md` (standards, writing rule,
owner directive on constants). No git write command was run. I did not open `AUDIT_paper_1_v4.md` or
`code_audit1_v4/`. No new constant was computed; the only runs are the six existing scripts of `code/`, rerun from
a fresh /tmp copy. Files written: this report and `code_audit2_v4/rerun_v4_scripts.sh`.

## Verdict: PASS WITH FIXES

There is no fatal or serious issue. The new mathematics (§1.6, Section 11, the §12 updates) holds up under
reconstruction and line-by-line checking, the code reproduces exactly and the build is clean. Seven required fixes,
all local text edits: one moderate fix (credit for Theorem U) and six minor ones (a misquoted numerical tolerance,
two inaccurate sentences in Remark 11.13(b), a missing hypothesis in a (‡) sentence, marker scope, one
bibliographic author order). Exact Old/New strings are in §8.

## 0. Files audited
- `main.tex`: md5 `8c73eafba40cc524fc78d8e013a06af6`, 302,621 bytes. Matches the task and `STATUS.md`.
- `main.pdf` (working tree): md5 `28cbabb578a8e5ef59437d124bba0d4f`, 831,806 bytes, 57 pages. Matches.
- Sources read: `targets/reflectionless-products/AUDIT.md` (fourth pass and the coordinator's verdict on it),
  `audit_hostile_D.md`, `constructor_D.md`, `blind_reconstruction_D.md`.
- Label numbers below come from the `.aux` file of my rebuild. Examples: Lemma 3.4 = pointwise criterion,
  Lemma 8.5 = screening, Remark 11.7 = rem:U, Lemmas 11.9–11.12 = ext/HS/contfield/dirichlet, Remark 11.13 = rem:T,
  Proposition 11.14, Lemma 11.16 = SA, Theorem 11.17 = AH, Theorem 11.21 = IA, Lemma 12.1 = gap lemma.

## 1. Reconstructions before reading Section 11, then comparison (check 1)

Before writing (a)–(c), I read only the statements in §1.6 and the earlier material they use.
Notation: σ = β/2, k(t) = sign(t)|t|^{-β}, and W_ν is the renormalized field (1.3).

### (a) Why (H1) excludes a t_+^{σ-1} term (Theorem V)
**Reconstruction.**
1. Let ν = (a t_+^{σ-1} + b t_+^σ) dt with a > 0. Every term of the (H1) integrand is nonnegative, so
   ∬_{[0,1]^2}|t-τ|^{-β} dν dν ≥ a² ∬|t-τ|^{-β} t^{σ-1} τ^{σ-1}.
2. That integrand is homogeneous of degree 2(σ-1) - β = -2, so the double integral diverges logarithmically.
   With τ = tu it equals ∫_0^1 t^{-1}(∫_0^{1/t}|1-u|^{-β}u^{σ-1}du) dt = ∞, because the inner integral increases to
   a finite positive limit.
3. Reaching the hypotheses of Theorem U:
   - (H1) gives W_ν = c ν-a.e. (Lemma 3.4);
   - m_1|_(0,∞) ≪ ν makes this hold Lebesgue-a.e. on (0,∞);
   - Lemma 8.2(b) turns that into σ-harmonicity on (0,∞).

**Comparison.** The paper's proof is the same argument. The computation is Remark 6.1(a): same substitution, inner
limit 2B(β/2,1-β), which I rechecked. The proof also notes that the integrand is nonnegative. No gap.
§1.7's pointer "(Proposition G)" for the failure of (H1) should be "(Remark 6.1(a))", since Proposition G does not
state it (optional S1).

### (b) The one-sided window argument of Theorem T
**Reconstruction.** Let (a,b) be a gap with ν({b}) = 0, so ν((b,b+h)) > 0 for all h > 0. For s ∈ (a,b) and ν-a.e.
t ∈ J = (b,b+h): c - W(s) = ∫[k(t-τ) - k(s-τ)] dν(τ). Average over ν|_J.
1. The self-interaction ∬_{J×J} k(t-τ) dν dν vanishes because k is odd. This needs absolute convergence, which is
   (H1) on J. (H1) is also what makes W = c ν-a.e.
2. The interaction of the window with s is ∫_J (τ-s)^{-β} dν.
3. The rest of ν lies in (-∞,a] ∪ [b+h,∞). For such τ and s < t in (a,b+h), k(t-τ) - k(s-τ) < 0.
4. Hence the field of ν - ν|_J at s is at least c. Let s ↑ b, then h ↓ 0 (monotone convergence). This gives
   ∫_{(b,b+1)}(τ-b)^{-β} dν < ∞, so b is admissible, W(b) ≥ c, and W(b-) = W(b).
5. Part (ii) follows by reflection and part (iii) from strict monotonicity on the gap (Lemma 12.1). Without (H1) the
   argument fails, as t_+^{σ-1} dt shows.

**Comparison.** The paper uses a window [b,b+ε] inside a fixed [b,b+δ] and lets ε → 0. It bounds the interaction of
the window with (b+ε,b+δ] by -(τ-b)^{-β}, where I used monotonicity of the far field. The cancellation sits in the
same place and (H1) enters for the same two reasons. I checked every step:
- the decomposition W = V + W_f, including the renormalization;
- absolute convergence of both double integrals;
- oddness, and the sign for t ≤ b+ε < τ;
- continuity of W_f on (a,b+δ) and both monotone-convergence steps;
- W_ν̌(t) = -W_ν(-t), part (iii), and the statement in R^d.

No gap.

### (c) The two-atom threshold (Theorem Z(i), r_* > 2)
**Reconstruction.**
1. Take atoms at -r < -1 followed by [0,∞). By Theorem X(ii), ν = w_far ω_{-r} + w_near ω_{-1} + b t_+^σ dt.
2. The unrenormalized field of ω_{-1} vanishes on (0,∞) (consistent with Lemma 8.5). Relative to the half-line value,
   its field is k(1-r) - 𝒬(r) at -r and -m_0 at its own atom. The measure t_+^σ contributes D_0|y|^{1-σ}, and
   c_β D_0 (2-β)/(2β) = m_0.
3. Eliminating b gives w_near·Υ(r) = (a positive quantity). So a solution with positive weights exists iff
   Υ(r) > 0, and then b > 0.
4. Υ = m_0 r^{1-σ} - (r-1)^{-β} - 𝒬(r) is a sum of strictly increasing functions, with Υ(1+) = -∞ and Υ(∞) = ∞.
5. r_* > 2: 𝒬(2) ≥ 2^{-β}m_0. With x = 2^{-σ}, Υ(2) ≤ m_0(2x - x²) - 1 < m_0 - 1 < 0.

**Comparison.** The paper (Lemma 11.16, Theorem 11.17, proof of Theorem Z) uses the normalization y_0 = -1,
y_1 = -s and the cross product of the two rows. I recomputed:
- n_0 = D_0 s^{1-σ-β}Υ(1/s);
- n_1 = D_0(ϑ(s) + m_0 s^{1-σ}) > 0;
- n_2 = s^{-β}(m_0² - ϑ(s)ϑ(1/s)) > 0.

These agree with my elimination. Both proofs of m_0 < 1 are correct: the direct one, and the one via
e^{-f(σ)} with f'' > 0 from the trigamma function. No gap.

## 2. The rest of Section 11, including the one-pass (†) items
**Checked line by line, all correct:**
- Lemmas 11.1, 11.2, 11.3 and 11.6.
- Theorem U: the asymptotics of q, Λ_θ < ∞ exactly on (0,1+β), strict convexity, the two roots σ and 1+σ, and
  Deny's theorem as quoted.
- Theorem V; Lemmas 11.9 (with the exponent 1+σ), 11.10 and 11.11.
- Corollaries W and Y (C = bq^{1+σ}/(wc_β)); Theorem X(i)–(v); Lemma 11.16(a)–(d).
- Theorem 11.17(a) and (b): the perturbation E(s) → 0 and the signed maximal minors; Theorem Z(ii).

**One-pass items.**
- **Lemma 11.12 (†).** Correct. The decomposition with χ_e and Lemma 11.9(b), (c) is right, and ρ ≥ h follows
  from Fatou. ν_0 = (ρ-h)1_O dt is finite, satisfies (H1) and is σ-harmonic, so it vanishes by Lemma 3.4 and
  Theorem F. Part (b) gives h = O(|x-e|^σ); part (c) follows from Lemma 11.11.
- **Proposition 11.14 (†).** Correct. W(0) = -S_ν; W(0-) = -S_ν by monotone and dominated convergence;
  c = -S_ν from V_ν(λt) = λ^α V_ν(t), with ν(λ^{-1}N) = 0.
- **Theorem 11.21 (†).** Every step correct: kernel bounds, contraction, the characterization,
  Ξ_y(t) = (1-y)^{-β}ϑ((1-t)/(1-y)), det 𝒜_0 = -D_0 s^{1-σ-β}Υ(1/s), ‖ℛ‖ ≤ Cd, and Step 6 positivity.
- **Theorem X (†) parts**, namely the representation on the bounded components in (ii) and part (iii): correct.
  I also checked the unmarked parts (iv) and (v).
- **Remarks 11.8(b), 11.15(b) (†).** Correct.
- **Remark 11.13(b).** It carries two (†) markers, on its citations of Lemma 11.12(c) and Proposition 11.14. It is
  correct, provided Lemma 11.12 is applied with O = (b,b+δ/2) and U = (b,b+δ). It contains two inaccurate
  sentences (F4, F5).
- **Remark 11.7(b) (†).** Correct. I compared it with the arXiv text of [CLZC]. Theorem 1 there assumes
  u ∈ L_α, u > 0 in R^n_+, u ≡ 0 outside, and (-Δ)^{α/2}u = 0 in R^n_+ in the distributional sense.
  (x_n)_+^{α/2-1} is in L_α and satisfies these hypotheses, so the warning stands. The remark says "nonnegative"
  where the arXiv version says "positive" (optional S4).

**(‡) additions.**
- After Lemma 11.16: correct. The signs also need ϑ(0+) = ϑ(∞) = 0 besides Lemma 12.1 (optional S5).
- Remark 11.22(a): the heuristic is correct; E_0 ∝ Υ(1/(1-p)).
- Remark 8.6(b): the sentence lacks "k-reflectionless" and a condition on the interval (F3).

## 3. Whole-paper consistency (check 2)
**Problems, conjecture and open status.**
- Problem 3 (prob:gaps) is "answered under (H1)" (Theorem T(iii)), and the paper says it is open without (H1).
- Lemma AC is stated as open, with the hostile audit's m5 wording.
- Problem 1 (prob:full) is open, including under (H1).
- Conjecture 1 (conj:growth) is proved only in the class of Theorem X (Theorem X(v)) and stated as open in general.
- The self-similar results of version 3 are unchanged, and Proposition 11.14 is presented as a remark-level
  addition.
- The last four sentences of the abstract, §1.6, §1.8 and §12 agree with the theorems. I found no leftover version-3 contradiction
  and no overclaim, apart from F2 and the marker scope (F6).

**Numbering and cross-references.** The rebuild has no undefined references and no "??". All references resolve to
the intended objects after the insertion of §1.6 and Section 11. I spot-checked about 60 references against the
`.aux` file. There are no hard-coded internal numbers; the remaining hard-coded numbers cite external works.

**Credits and novelty against `AUDIT.md`.**
- Lemma 11.3 is credited as the fractional Weyl lemma ([BB], [FW], [Fa]): correct.
- Theorem U is credited to [BKK, Theorem 3] for functions, and Remark 11.7(a) calls the Choquet–Deny route new:
  correct.
- But the last sentence of §1.7's credits calls "Theorem U for measures" new. The hostile audit's M1, adopted by the
  coordinator, says Theorem HL′ is known in substance (BKK08 together with the fractional Weyl lemma) and only its
  proof is new. Required fix F2.
- T, V, X, Z, 11.21, W and Y are "new as far as we can tell", matching HL, GAP, G, G1, AH and IA.

**Verification paragraph (§1.9).** It describes four passes correctly, consistent with `AUDIT.md`:
- the blind reconstruction proved U, V, T, X and Z, and 11.21 only in outline;
- the hostile audit found no fatal or serious issue, and its required changes are listed as applied;
- the list of items checked by at most one check equals the (†) list. One sentence lists "it obtained b > 0 in Theorem X(ii) from Theorem K" among the differences
of the reconstruction, but the paper's proof (line 1819) and the constructor's write-up do the same (optional S3).

## 4. Markers (check 3)
- **(†)** at lines 355, 356, 380, 1685, 1695, 1745, 1799 (twice), 1803, 1835 and 1919. This matches the list in
  `STATUS.md` and §1.9:
  - Theorem 11.21 (the statement and its mention in §1.6);
  - the representation on the bounded components in Theorem X(ii), and Theorem X(iii);
  - Lemma 11.12 and Proposition 11.14;
  - Remarks 11.7(b), 11.8(b) and 11.15(b).

  The two markers at line 1799 are on citations of Lemma 11.12(c) and Proposition 11.14 inside Remark 11.13(b).
- **(‡)** exactly three times, at lines 1053, 1865 and 1955.
- **[numerical]** at lines 380, 1912, 1957 and 2089. The values r_* = 2.2267698, 2.4039690, 2.7272227 for
  β = 0.3, 0.5, 0.8 agree with `r_star_scan_output.txt` and `indep_rstar_output.txt`.
- **Scope gap.** Statements resting only on (†) results carry no marker where they are cited outside their
  statements:
  - §12 after Lemma 12.1 cites Theorem X(iii);
  - the §12 paragraphs after Problems 2 and 4 cite Theorem 11.21;
  - so do Remark 11.15(a), §1.7 and §1.8.

  Meanwhile Remark 11.13(b) does mark such citations. Fix F6 adds one sentence to the marker paragraph.

## 5. Numerical values against the stored outputs
All numbers in the text agree with the stored outputs except F1:
- r_* and p_*; the eleven β values from 2.0139 to 2.9849; |Λ-1| ≤ 2.3e-41.
- Closed-form agreement 7e-6, 2.4e-9 and 1.5e-14; thresholds 1.4e-6, 1e-9 and 1e-11.
- Atom equations: ≤ 3e-15 at the atoms. On the half-line, ≤ 3.5e-14 for β ≤ 0.5 and ≤ 4.5e-6 for β = 0.8.
  All weights are positive.
- p(0.001) and p(0.9); the 14 values of d; p(0.2) = 0.644419261768 for N = 12 to 32; relative error 3.2e-9;
  5e-13 for β = 0.5, d ≤ 0.6.
- **Exception (F1).** Remark 11.22(b) says "3.5·10^{-6} for all the computed cases". The stored maxima of
  |W - W(0)| over the two test points are 7.58e-7, 3.00e-6 and 1.70e-5 for β = 0.3, 0.5 and 0.8. The largest is at
  β = 0.8, d = 0.9, point 2d/3. The figure 3.48e-6 is the maximum at the point d/3 only. The source,
  `constructor_D.md` line 850, says "only 2·10^{-5}".

## 6. Code (check 4)
Script `code_audit2_v4/rerun_v4_scripts.sh`. Each run uses a fresh copy in /tmp (final run:
`/tmp/audit2v4_code_gcMxlC`) and one thread: OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and NUMEXPR_NUM_THREADS are set
to 1, and numpy here uses OpenBLAS. Timeout 900 s per run. An earlier run with two further thread variables
(`/tmp/audit2v4_code_cSathA`) gave the same results.

| run | rc | time (s) | stdout vs stored |
|---|---|---|---|
| check_kernel_tail | 0 | 0.6 | identical |
| r_star_scan | 0 | 1.5 | identical |
| atoms_halfline 0.3 / 0.5 / 0.8 | 0 | 0.9 / 1.3 / 1.7 | identical |
| indep_rstar | 0 | 10.4 | identical |
| indep_phi_poisson | 0 | 0.4 | identical |
| interval_atom 0.5 conv | 0 | 4.8 | identical |
| interval_atom 0.3 / 0.5 / 0.8 curve | 0 | 20.9 / 20.7 / 19.7 | identical |

- The interval_atom runs print the 170-byte `RuntimeWarning` (log1p, line 87) on stderr, as `STATUS.md` says.
- All 17 md5 sums in `code/` match `STATUS.md`, and so do the sizes of `main.tex` and `main.pdf`.

## 7. Build and formalities (check 5)
**Build.** Four pdflatex passes in `/tmp/audit2v4_build_2165244`:
- every pass exits with code 0, giving 57 pages;
- 0 errors and no LaTeX or package warnings;
- no undefined references or citations, no overfull or underfull boxes, no "??" in the text.

**Compared with the working-tree PDF.** The rebuilt PDF has md5 `356a20cf…`, which differs only because of
timestamps. The `pdftotext -layout` output is identical.

**Formalities.**
- The author line in the source (`\author{\NoCaseChange{...}}`) and the PDF Author field are both exactly
  "Curated by Paata Ivanisvili". The PDF Title is correct; Creator and Producer are empty.
- The required acknowledgment sentence appears exactly once, at line 2093 (`\subsection*{Acknowledgments}`), and
  once in the PDF.
- There are no other company or product names, e-mail addresses, affiliations or visible URLs. The hits I checked
  were "mathematical", a DLMF title, and a publisher name.
- The 14 hidden `\href` links are all DOI links displayed as "doi:…", as in version 3.

**Bibliography: the seven new entries, verified online.**
- [BB] Studia Math. 133 (1999), no. 1, 53–92: matches.
- [BKK] Probab. Theory Related Fields 140 (2008), 345–381: matches. Theorem 3 there is the Martin representation
  with outer charge, as cited.
- [Bu] Commun. Pure Appl. Anal. 15 (2016), no. 2, 657–699, doi as given: matches. Theorem 2.10 there is the
  Dirichlet-problem statement used in the paper.
- [CD] C. R. Acad. Sci. Paris 250 (1960), 799–801, title as given: matches.
- [De] Séminaire Brelot–Choquet–Deny, Théorie du potentiel 4 (1959/60), exposé no. 5: matches.
- [FW] Commun. Contemp. Math. 18 (2016), no. 1, 1550012, title as given: matches.
- **[CLZC]** Volume, issue, pages, DOI and title match. The author order does not. The publisher's page lists
  L. Zhang, C. Li, W. Chen, T. Cheng; the arXiv version 1409.4106 lists W. Chen, C. Li, L. Zhang, T. Cheng. The
  entry pairs the arXiv order with the journal data (F7).

## 8. Required fixes
Each Old string below was checked with Python `str.count` on `main.tex` (md5 `8c73eafb…`) and occurs exactly once.

**F1. Minor, numerical misquote. Remark 11.22(b), line 1957.** The sentence reads "...and to 3.5·10^{-6} for all
the computed cases".
- Old: `$3.5\cdot10^{-6}$`
- New: `$1.7\cdot10^{-5}$`

**F2. Moderate, credit. §1.7, line 393.** This brings the paper in line with hostile M1 and `AUDIT.md`.
- Old: `; so is Theorem~\ref{thm:U} for measures, whose point is that atoms and singular parts are excluded rather than assumed away.`
- New: `. Theorem~\ref{thm:U} is known in substance (\cite[Theorem~3]{BKK} with the fractional Weyl lemma); its Choquet--Deny proof is new as far as we can tell.`

**F3. Minor, the (‡) sentence in Remark 8.6(b), line 1053.** As written it omits "k-reflectionless". It also allows
an interval sticking out of the half-line: [0,∞) minus (-1,2) is [2,∞), and there Theorem V gives other measures.
Two edits in the same sentence:
- (a) Old: `the only measures with \eqref{eq:H1}`
- (a) New: `the only $k$-reflectionless measures with \eqref{eq:H1}`
- (b) Old: `a half-line minus one bounded open interval.`
- (b) New: `a closed half-line minus one bounded open interval contained in it.`

**F4. Minor, accuracy. Remark 11.13(b), line 1799.** For t_+^{σ-1}, the renormalized field W_ν equals 2/β on (0,∞)
(Lemma 8.3(a) with p = -σ). It is the unrenormalized integral that vanishes (Proposition G(i)).
- Old: `$W\equiv0$ on $(0,\infty)$ but $W(0-)=-\infty$`
- New: `$W_\nu$ is constant on $(0,\infty)$ but $W_\nu(0-)=-\infty$`

**F5. Minor, accuracy. Remark 11.13(b), line 1799.** Not all self-similar measures are singular near 0;
t_+^{β/2} dt is self-similar and absolutely continuous.
- Old: `which are singular near $0$.`
- New: `which can be singular near $0$ (Theorem~\ref{thm:L}(ii)).`

**F6. Minor, marker scope. §1.9, "Markers", line 403.** See §4.
- Old: `which no proof uses.`
- New: `which no proof uses. Statements that rest on marked statements carry the same qualification.`

**F7. Minor, bibliography. Entry [CLZC], line 2119.**
The entry keeps the arXiv author order (W. Chen, C. Li, L. Zhang, T. Cheng) and labels the published order.
- Old: `Discrete Contin. Dyn. Syst. \textbf{36}`
- New: `published (authors L.~Zhang, C.~Li, W.~Chen, T.~Cheng) in Discrete Contin. Dyn. Syst. \textbf{36}`

## 9. Optional suggestions
Each Old string occurs exactly once.
- **S1. §1.7 pointer.**
  - Old: `since \eqref{eq:H1} excludes the smaller power (Proposition~\ref{prop:G})`
  - New: `since \eqref{eq:H1} excludes the smaller power (Remark~\ref{rem:G}(a))`
- **S2. Abstract.** Slabs are not bounded sets.
  - Old: `If the support is a half-space minus finitely many bounded slabs,`
  - New: `If the support is a half-space minus finitely many slabs of finite width,`
- **S3. §1.9.**
  - Old: `it obtained the coefficient $b>0$ in Theorem~\ref{thm:X}(ii) from Theorem~\ref{thm:K}, and it did not treat`
  - New: `it obtained the coefficient $b>0$ in Theorem~\ref{thm:X}(ii) from Theorem~\ref{thm:K}, as the proof here does, and it did not treat`
- **S4. Remark 11.7(b)**, to match the arXiv statement exactly.
  - Old: `asserts that a nonnegative function $u$ in the class $\mathcal L_\alpha$ of that paper that vanishes outside the half-space $\R^n_+$ and solves`
  - New: `asserts that a function $u$ in the class $\mathcal L_\alpha$ of that paper that is positive in the half-space $\R^n_+$, vanishes outside it and solves`
- **S5. The (‡) sentence after Lemma 11.16.**
  - Old: `and the signs in (d) are those forced by Lemma~\ref{lem:gap} on the two gaps of $\omega_{-1}$.`
  - New: `and the signs in (d) are those forced by Lemma~\ref{lem:gap} on the two gaps of $\omega_{-1}$, given $\vartheta(0+)=\vartheta(\infty)=0$.`
- **S6. Remark 11.7(a).** Optionally add the sentence of hostile M1: combined with the fractional Weyl lemma,
  [BKK, Theorem 3] gives Theorem U.
- **S7.** In the proof of Lemma 11.9(a), the case split in the half-line kernel bound is unnecessary, because
  x + |y| ≥ |y|.

## 10. For the coordinator
- **No fatal or serious issue.** The verdict PASS WITH FIXES rests on F1–F7, all text edits. Rebuild the PDF after
  applying them; F7 changes the bibliography.
- **Fixes compile.** I applied F1–F7 to a copy of `main.tex` in `/tmp/audit2v4_fixtest_Nil1` and ran three pdflatex
  passes: 57 pages, 0 errors, no warnings, no undefined references, no overfull boxes, no "??". The changed
  sentences render as intended.
- **One-pass items.** I checked the (†) items completely and found no error. Whether that changes their markers is
  the coordinator's decision.
- **[CLZC].** The online check confirms the author order of the published version (F7). The published abstract still
  states the classification for u ≥ 0. I did not check whether the published definition of solution adds a
  regularity hypothesis; Remark 11.7(b) honestly says the published version was not compared.
- **Bibliography.** Titles and data of [BB], [FW], [CD] and [De] were verified online and match. The issue number of
  [BKK] is omitted, which is acceptable.
- **DOI links.** The hidden DOI `\href` links remain, as in version 3.
- **Independence.** I did not open auditor 1's files. No git write command was run. Apart from scratch
  directories in /tmp, I wrote only my report and `code_audit2_v4/`.

## Confirmation of revision 1

Checked 2026-12-10, about 14:00 UTC, against commit `cb887e26`.

**Verdict: PASS.** Revision 1 is correct and complete, and no further fix is required.

**Files.**
- `main.tex`: md5 `4dc20d0dea52b09d8bf41e707d52bdfb`.
- Working-tree `main.pdf`: md5 `e36a69ca5b91a5af231819e920bacaef`, 57 pages, PDF Author "Curated by Paata Ivanisvili".
- The parent commit's `main.tex` (`git show HEAD~1:…`) has md5 `8c73eafba40cc524fc78d8e013a06af6`, which is the
  audited source.

**(a) My fixes are in place.**
- F3(b) and F6 are applied exactly.
- F1, F2, F3(a), F5 and F7 use the other auditor's wording, which carries the same substance:
  - F1: 1.7·10^{-5}, "largest deviations occurring at d = 0.9". This is true for both test points and all three β:
    the maxima of |W(d/3) - W(0)| and |W(2d/3) - W(0)| all occur at d = 0.9.
  - F2: Theorem U is "known in substance", following from [BKK, Theorem 3] together with Lemmas 11.3 and 11.6.
    Only the Choquet–Deny proof is claimed as new. This matches hostile M1. There is no circularity, since
    Lemma 11.6 is proved before Theorem U.
  - F3(a): "the only k-reflectionless measures".
  - F5: "like the measures ν_{λ,κ} of Theorem L(ii)". These fall under Proposition 11.14: κ lies in
    (1+β/2, 1+β), (H1) holds, and they are k-reflectionless.
  - F7: the arXiv order first, then the published order L. Zhang, C. Li, W. Chen, T. Cheng. That order matches
    the publisher's page.
- F4 uses the other auditor's constant: "W_ν ≡ 2/β on (0,∞) (Lemma 8.3(a),(c)) but W_ν(0-) = -∞".

**(b) The other changes are correct.**
- **The constant 2/β.** Lemma 8.3 applies with ν_γ = t_+^γ dt exactly and γ = β/2 - 1, which lies in (-1, β-1)
  (first case of A). So p = 1 + γ - β = -β/2, A(γ) = 0 by (c), and W = -1/p = 2/β.
  - Direct check, with σ = β/2: for t > 0, the near and far parts of the field give
    t^{-σ}[B(σ,1-β) - B(β-σ,1-β)] = 0, because β - σ = σ. The renormalization term is
    ∫_1^∞ τ^{-σ-1} dτ = 1/σ = 2/β.
  - For t < 0, W(t) = 2/β - |t|^{-σ}B(σ,σ), which tends to -∞ as t → 0-.
- **Remark 11.7(b), "positive in the half-space".** This matches Theorem 1 of arXiv:1409.4106 (u > 0 in R^n_+),
  and is my optional S4 verbatim.
- **Remark 11.20(b).** The stored `atoms_halfline_b0{3,5,8}` outputs give positive weights for
  {0,0.5,0.9}, {0,0.7,0.95} and {0,0.8,0.97,0.995}, each followed by [1,∞), for β = 0.3, 0.5 and 0.8.
  p_* = 0.5509, 0.5840 and 0.6333, so only {0,0.5,0.9} has its second atom below p_*.
- **Item (o).** The stored quadrature checks W(t) - W(1) cover exactly the two-atom measure above threshold,
  {0,0.7,0.95} and {0,0.5,0.9}. The four-atom set is not checked. The maximum at the atoms is 2.89e-15, within
  the stated 3·10^{-15}.

**(c) Nothing else changed.**
- `git diff --stat HEAD~1 HEAD` shows that only `main.tex` changed among the paper sources. Both versions have
  2166 lines, and exactly 9 lines differ (393, 403, 1053, 1685, 1799, 1912, 1957, 2089 and 2119).
- A character-level comparison of these lines shows only the 11 listed replacements.
- The marker counts are unchanged: 14 `\onepass`, 6 `\newinpaper`, 7 `\numerical`. So are the author line and the
  acknowledgment.

**(d) Fresh build.** Four pdflatex passes in `/tmp/audit2v4_rev1_build_0SBT`:
- every pass exits with code 0, giving 57 pages;
- 0 errors and 0 warnings;
- no undefined references, no overfull or underfull boxes, no "??" in the text.

The `pdftotext` output, in both raw and `-layout` modes, is identical to that of the working-tree PDF. Only the
PDF md5 differs (`564709ee…`), because of timestamps.
