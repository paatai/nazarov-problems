# Paper audit 1, version 4: `paper/reflectionless-products/` (N060)

Auditor: paper auditor 1 (fourth version). Audited files: `main.tex` md5 `8c73eafba40cc524fc78d8e013a06af6` (commit `a332a5e9`),
working-tree `main.pdf` md5 `28cbabb578a8e5ef59437d124bba0d4f` (57 pages), `STATUS.md` ("Version 4"), `code/`. Compared with
version 3 (commit `17ed157d`) and with the fourth-pass records (`targets/reflectionless-products/AUDIT.md`, `constructor_D.md`,
`audit_hostile_D.md`, `blind_reconstruction_D.md`, `blind_statements_D.md`). I did not open the other auditor's report or folder.
No new constants were computed: the only scripts run are the six existing scripts of `code/` and my own checks of
strings, files and builds. Theorem and section numbers below are those of the fresh build.

## Verdict: PASS WITH FIXES

The mathematics of §1.6 and Section 11 is correct. I found no fatal or serious problem, and all nine required fixes are minor.
Two concern statements in remarks: the value of the field of t_+^{σ−1} (R1) and the claim that the self-similar measures of
Proposition 11.14 are singular (R2). One is a missing hypothesis in a sentence marked ‡ (R3). One is a novelty claim for Theorem U
that goes beyond the hostile audit and the coordinator's verdict (R4). Two are bibliographic: the [CLZC] hypothesis (R5) and
author order (R6). Three describe the stored numerical outputs inaccurately (R7–R9).

## Required fixes (all graded minor)

Each Old string occurs exactly once in `main.tex`, and no New string occurs there. The nine fixes were applied in order to a
copy of `main.tex` in `/tmp`, and four pdflatex passes on the copy gave 0 errors, 0 warnings, 0 undefined references, 0
overfull and 0 underfull boxes, 57 pages. The script is `code_audit1_v4/check_old_strings.py` and its log is
`code_audit1_v4/check_old_strings_log.txt`.

**R1 (minor, mathematics; Remark 11.13(b), line 1799).** With the renormalized field \eqref{eq:field}, Lemma 8.3(a) with
γ = σ−1 = β/2−1 ∈ (−1, β−1), p = γ+1−β = −β/2 and A(β/2−1) = 0 (Lemma 8.3(c)) gives W ≡ −1/p = 2/β on (0,∞). It is the
unrenormalized integral that vanishes (Proposition G). The conclusion W(0−) = −∞ is right.
- Old: `$k$-reflectionless, $W\equiv0$ on $(0,\infty)$ but $W(0-)=-\infty$.`
- New: `$k$-reflectionless, $W\equiv2/\beta$ on $(0,\infty)$ (Lemma~\ref{lem:powerfield}(a),(c)) but $W(0-)=-\infty$.`

**R2 (minor, mathematics; Remark 11.13(b), line 1799).** Proposition 11.14 covers t_+^{β/2}dt, which is λ-self-similar of
exponent 1+β/2 ∈ (β, 1+β) and absolutely continuous (Theorem S), so "which are singular near 0" is false as a description of the
whole class.
- Old: `(\onepass\ Proposition~\ref{prop:selfsimedge}), which are singular near $0$.`
- New: `(\onepass\ Proposition~\ref{prop:selfsimedge}), which can be singular near $0$, like the measures $\nu_{\lambda,\kappa}$ of Theorem~\ref{thm:L}(ii).`

**R3 (minor, mathematics, ‡ addition; Remark 8.6(b), line 1053).** Corollary Y is about k-reflectionless measures, but the
sentence omits this hypothesis, so as written it is false: for example, Lebesgue measure on [0,1]∪[2,∞) satisfies (H1) and
m_1|_{supp ν} ≪ ν.
- Old: `the only measures with \eqref{eq:H1} and $m_1|_{\supp\nu}\ll\nu$ whose support`
- New: `the only $k$-reflectionless measures with \eqref{eq:H1} and $m_1|_{\supp\nu}\ll\nu$ whose support`

**R4 (minor, credit; §1.7, line 393).** The sentence calls Theorem U for measures new. The hostile audit (M1 and its novelty
table) labels Theorem HL′ (= Theorem U) "KNOWN IN SUBSTANCE": it is [BKK08, Theorem 3] for functions, and the passage to measures
is routine. Only the Choquet–Deny proof is "a new route, as far as we can tell". The coordinator's list of new results (AUDIT.md,
fourth pass) omits HL′ ("known for functions — credit BKK08"). §1.9 (line 401) already uses the right credit, so §1.7
contradicts it.
- Old: `are new as far as we can tell; so is Theorem~\ref{thm:U} for measures, whose point is that atoms and singular parts are excluded rather than assumed away.`
- New: `are new as far as we can tell. Theorem~\ref{thm:U} is known in substance: it follows from the case of functions \cite[Theorem~3]{BKK} together with Lemmas~\ref{lem:weyl} and~\ref{lem:edge}; what is new, as far as we can tell, is its proof by the theorem of Choquet and Deny, which works directly with measures.`

**R5 (minor, quotation; Remark 11.7(b), line 1685).** Theorem 1 of arXiv:1409.4106 (checked on the arXiv page) assumes
u(x) > 0 for x ∈ ℝⁿ₊, not u ≥ 0. The counterexample (x_n)_+^{α/2−1} is positive on ℝⁿ₊, so the remark's conclusion stands.
- Old: `asserts that a nonnegative function $u$ in the class $\mathcal L_\alpha$ of that paper that vanishes outside the half-space $\R^n_+$ and solves`
- New: `asserts that a function $u$ in the class $\mathcal L_\alpha$ of that paper that is positive in the half-space $\R^n_+$, vanishes outside it and solves`

**R6 (minor, bibliography; [CLZC], line 2119).** The entry gives the DCDS article with the arXiv author order. The arXiv order is
W. Chen, C. Li, L. Zhang, T. Cheng (arXiv page; this matches the label). Crossref gives the published order for doi
10.3934/dcds.2016.36.1721 as L. Zhang, C. Li, W. Chen, T. Cheng. STATUS.md asks auditors to check this order.
- Old: `W.~Chen, C.~Li, L.~Zhang and T.~Cheng, \emph{A {L}iouville theorem for $\alpha$-harmonic functions in $\R^n_+$}, Discrete Contin. Dyn. Syst. \textbf{36} (2016), no.~3, 1721--1736, \href{https://doi.org/10.3934/dcds.2016.36.1721}{doi:10.3934/dcds.2016.36.1721}; arXiv:1409.4106.`
- New: `W.~Chen, C.~Li, L.~Zhang and T.~Cheng, \emph{A {L}iouville theorem for $\alpha$-harmonic functions in $\R^n_+$}, arXiv:1409.4106; published, with the authors in the order L.~Zhang, C.~Li, W.~Chen and T.~Cheng, in Discrete Contin. Dyn. Syst. \textbf{36} (2016), no.~3, 1721--1736, \href{https://doi.org/10.3934/dcds.2016.36.1721}{doi:10.3934/dcds.2016.36.1721}.`

**R7 (minor, description of numerics; Remark 11.20(b), line 1912).** The only four-atom set computed, {0,0.8,0.97,0.995}, has
its second atom 0.8 above p_* for all three β (p_* = 0.55092, 0.58402, 0.63333). So "for three- and four-atom sets … below the
threshold" is not supported for four atoms. The constructor (constructor_D.md, lines 828–829) claims the below-threshold case for
three atoms only. The stored outputs `atoms_halfline_b0{3,5,8}_output.txt` show positive weights for all three sets and all three β.
- Old: `For three- and four-atom sets, positive solutions of \eqref{eq:system} are found also when the second atom lies below the two-atom threshold $p_*$, for instance for $\{0,0.5,0.9\}\cup[1,\infty)$ and all three values of $\beta$.`
- New: `Positive solutions of \eqref{eq:system} are found for the three-atom sets $\{0,0.5,0.9\}$ and $\{0,0.7,0.95\}$ and the four-atom set $\{0,0.8,0.97,0.995\}$, followed by $[1,\infty)$, for all three values of $\beta$; in $\{0,0.5,0.9\}$ the second atom lies below the two-atom threshold $p_*$.`

**R8 (minor, description of numerics; Remark 11.22(b), line 1957).** In the stored `interval_atom_curve_b08_output.txt`,
d = 0.9 gives W(2d/3) − W(0) = −1.70·10⁻⁵, which exceeds the stated 3.5·10⁻⁶ "for all the computed cases". The maxima over d are
7.6·10⁻⁷ (β = 0.3), 3.0·10⁻⁶ (β = 0.5) and 1.7·10⁻⁵ (β = 0.8), each at d = 0.9. The constructor wrote "only 2·10⁻⁵". The bound
5·10⁻¹³ for d ≤ 0.6 and β = 0.5 is correct (maximum 4.5·10⁻¹³).
- Old: `and to $3.5\cdot10^{-6}$ for all the computed cases.`
- New: `and to $1.7\cdot10^{-5}$ for all the computed cases, the largest deviations occurring at $d=0.9$.`

**R9 (minor, description of numerics; §12.3 item (o), line 2089).** The stored outputs contain quadrature checks of W_ν − W_ν(1)
for one two-atom measure and the two three-atom measures for each β, but none for the four-atom measure. The quoted bounds
3·10⁻¹⁵, 3.5·10⁻¹⁴ and 4.5·10⁻⁶ hold for the checked measures (maxima 2.89·10⁻¹⁵, 3.48·10⁻¹⁴, 4.48·10⁻⁶).
- Old: `and a direct quadrature of $W_\nu(t)-W_\nu(1)$ for the resulting measures, which is`
- New: `and a direct quadrature of $W_\nu(t)-W_\nu(1)$ for the measures with the two three-atom sets and for one two-atom measure, which is`

## Optional suggestions (not required)

- O1. The ‡ sentence after Lemma 11.16 (line 1865) says that "the signs in (d) are those forced by Lemma 12.1". Lemma 12.1 forces
  the monotonicity and the infinite limits at the atom; the signs on (0,1) and (1,∞) then also use ϑ(0+) = 0 and ϑ(∞) = 0. A more
  precise wording: "the monotonicity in (d) is the one forced by Lemma~\ref{lem:gap} on the two gaps of $\omega_{-1}$".
- O2. Step 1 of the proof of Lemma 11.3 says that u_g is C^∞ on I, but it estimates derivatives only up to order 2. Order 2 is what
  is used, so "of class $C^2$" (or a remark that the same bound holds for every order) would match the proof.
- O3. The near-atom step of Theorem 11.17(b) was checked by the hostile audit only (the blind reconstruction used far atoms).
  §1.9 discloses this, but a † on that part would be consistent with the marker convention.
- O4. In §1.9, "the reconstruction proved Theorems U, V, T, X and Z from their statements" is slightly broad for Theorem X. The
  blind statement R4 lacked the bounded-component representation and X(iii), which carry †. The same paragraph says so, so this
  is only wording.
- O5. The `\raggedbottom` at line 2071 (already in version 3) is redundant now that the preamble has `\raggedbottom`. It is
  harmless.

## What was verified

**Section 11 and §1.6, line by line.**
- Lemma 11.1 (L on C² functions; maximum principle).
- Lemma 11.2: mollification, with O_ε an open interval (hostile fix present); the bound
  ∫ν_ε(1+|t|)^{−1−β} ≤ 2^{1+β}∫(1+|τ|)^{−1−β}dν.
- Lemma 11.3, the fractional Weyl lemma, credited to [BB], [FW], [Fa]: Bucur's theorem, the averaged kernel m(z) (substitution
  r = |z|w), continuity of m, the tail bound, uniform convergence and the identification ν = ρ dt.
- Lemma 11.6 (no atom at an edge): P_I(x,p) → ∞.
- Theorem U, proof by Choquet–Deny: a convolution equation in log t; the support generates ℝ; strict convexity of Λ_θ; exactly the
  two roots σ and 1+σ; the densities t_+^{σ−1} and t_+^σ.
- Theorem V ((H1) excludes t_+^{σ−1}; ν ≠ 0).
- Lemmas 11.9–11.12, Theorem T (window average at a non-atom endpoint), Proposition 11.14.
- Theorem X(i)–(iv), with the growth b R^{1+β/2}/(1+β/2) + O(R^{β/2}); the supports with two gaps.
- Corollaries W and Y (Corollary Y: affine maps T_q(t) = q(1+t), atom at 0).
- Lemma 11.16, Theorem 11.17 and Theorem Z: Υ continuous and increasing, Υ(1+) = −∞, Υ(∞) = ∞, and both arguments for r_* > 2;
  every finite number of gaps (n atoms + half-line give n bounded gaps).
- Theorem 11.21 (Neumann series for small δ, with the quantifier "for every sufficiently small δ > 0" as fixed).
- Remarks 11.7–11.22.
- Hostile fixes M1 and m1–m5 are present (credit for the Weyl lemma and for BKK08; O_ε open; small δ; a constant in the half-line
  kernel bound; [CLZC] authors).

**Markers.**
- † is on Theorem 11.21, the bounded part of Theorem X(ii), X(iii), Lemma 11.12, Proposition 11.14 and the three remark parts,
  as listed in STATUS.md and as required by the blind statements (R4 lacked the bounded-component representation and X(iii)).
- ‡ is on the three additions: after Lemma 11.16 (see O1), the heuristic d → 0 in Remark 11.22(a), and Remark 8.6(b) (see R3).

**Consistency.**
- Problem 3 is answered only under (H1); Conjecture 1 holds in the finite-gap class.
- The full description, Problem 3 without (H1), equality W(b−) = c at a non-atom endpoint and σ-harmonicity on the interior of the
  support (Lemma AC, not named in the paper) are all stated as open (lines 329, 396, 1799, 1970, 1997).
- The abstract, introduction, scope and open problems do not overclaim, apart from R4.

**Bibliography.**
- [BB]: zbMATH 0923.31003; Studia Math. 133 (1999), no. 1, 53–92; title as printed.
- [FW]: Crossref; Commun. Contemp. Math. 18 (2016), no. 1, 1550012; title as printed.
- [CD]: zbMATH 0093.12802; C. R. Acad. Sci. Paris 250 (1960), 799–801.
- [De]: Numdam; Séminaire Brelot–Choquet–Deny 4 (1959/60), exposé 5.
- [BKK]: Probab. Theory Related Fields 140 (2008), no. 3–4, 345–381.
- [CLZC]: see R5 and R6. No stale [CDL] remains, and DLMF has no visible URL.

**Code** (log `code_audit1_v4/rerun_v4_log.txt`, script `code_audit1_v4/rerun_v4_scripts.sh`).
- The six new scripts were rerun from a fresh /tmp copy (one thread, one core, 900 s limit). All 11 outputs are byte-identical to
  the stored files, with return code 0.
- `interval_atom.py` prints a floating-point warning on stderr, as item (o) says.
- The md5s of all 17 new files match STATUS.md. Every file in `code/` is under 1 MB (largest 25 KB), and there is no `__pycache__`.
- All other numbers quoted in §11, Remark 11.20(b), Remark 11.22(b) and item (o) agree with the stored outputs: r_*, p_*, the
  eleven-β scan (2.0139 to 2.9849), |Λ−1| ≤ 2.3·10⁻⁴¹, the hypergeometric agreement, the n_0 threshold, the Poisson relative error
  3.2·10⁻⁹, p(0.001), p(0.9), and p(0.2) for N = 12 to 32. The exceptions are R8 and R9.

**Build** (log `code_audit1_v4/build_log.txt`, script `code_audit1_v4/build_check.sh`).
- Four pdflatex passes in /tmp gave 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes, and no "??".
  The PDF has 57 pages and its text is identical to the working-tree PDF.
- The author line and PDF author are exactly "Curated by Paata Ivanisvili". The acknowledgment "This work was done with an AI assistant Bot
  and an AI assistant agents." appears exactly once. There are no other company or product names and no e-mails, affiliations or visible
  URLs.
- The preamble `\raggedbottom` and `\enlargethispage{2pt}` are harmless (pages 1 and 10 render normally), and the
  `\emergencystretch=3em` in item (o) is local to the list.

## For the coordinator

1. Verdict: PASS WITH FIXES, with nine minor fixes R1–R9. All Old strings are unique, and the patched copy builds cleanly.
2. R4 is a credit decision: the paper's §1.7 claims Theorem U for measures as new, which contradicts the hostile audit (HL′ known
   in substance) and your fourth-pass list of new results.
3. R6: the published DCDS author order differs from the arXiv order. The label [CLZC] follows the arXiv order, and the New text
   records both.
4. The DOI links are `\href` targets on doi.org with visible text "doi:…", as in version 3. No URL is visible in the text.
5. No new constants were computed. Only the six existing scripts were rerun, and they reproduce byte for byte.
6. R7–R9 correct the description of stored numerical outputs only. They do not affect any proved statement.

## Confirmation of revision 1

**Result: PASS.** Checked on 2026-12-10, about 14:00 UTC. Commit `cb887e26`; `main.tex` md5
`4dc20d0dea52b09d8bf41e707d52bdfb`, identical to the committed object; working-tree `main.pdf` md5
`e36a69ca5b91a5af231819e920bacaef`, 57 pages. I did not open the other auditor's report or folder.

(a) and (c), my fixes and nothing else. `code_audit1_v4/confirm_rev1.py` (log `code_audit1_v4/confirm_rev1_log.txt`) takes
the audited source, git object `cb887e26~1:main.tex` (md5 `8c73eafb…`), and applies 11 replacements:
- my R2–R9 exactly as specified;
- my R1 in the notation `$W_\nu\equiv2/\beta$ on $(0,\infty)$ (Lemma~\ref{lem:powerfield}(a),(c)) but $W_\nu(0-)=-\infty$`;
- the other auditor's Remark 8.6(b) change ("a closed half-line minus one bounded open interval contained in it.");
- the other auditor's legend sentence after "which no proof uses.".

Each Old occurred exactly once when applied, and the result is byte-identical to the committed `main.tex` (md5 `4dc20d0d…`).
So all my fixes are in place and nothing else in `main.tex` changed.

(b), the other changes.
- R1 in the W_ν notation matches the rest of Remark 11.13(b), which writes W_ν(b−). The value 2/β is unchanged.
- Remark 8.6(b) is correct and more precise than before. Corollary Y covers measures in the class of Theorem X with
  G₁ = (p,q) ⊂ (0,∞), so G₁ lies in the closed half-line [0,∞). It gives p = 0 and ν = w (T_q)_#ν^{(2−β)/(2β)}, whose support
  {0} ∪ [q,∞) = [0,∞) \ (0,q) has this form. It also excludes [0,p] ∪ [q,∞) for p > 0. Reflections t ↦ −t preserve
  k-reflectionlessness, (H1) and m₁|_{supp ν} ≪ ν, so "up to affine maps" also covers half-lines (−∞,a].
- The legend sentence "Statements that rest on marked statements carry the same qualification." is correct. It makes the
  † and ‡ qualifications transitive, which can only make the paper more conservative. It contradicts nothing in §1.9, which
  reports what each check confirmed.

(d), fresh build. Script `code_audit1_v4/build_check.sh`, log `code_audit1_v4/build_log_rev1.txt`: four pdflatex passes on one
core in `/tmp/audit1_v4_build_wivxsQ`.
- All four passes returned 0; there are 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes, and
  no "??" in the log or the PDF text.
- The PDF has 57 pages and its pdftotext output is identical to that of the working-tree PDF. The PDF md5 differs only
  through embedded timestamps.
- The PDF author is "Curated by Paata Ivanisvili". The acknowledgment sentence occurs once, and "an AI assistant" and "an AI assistant" occur only
  there. There are no visible URLs or e-mail addresses.
- The three revised passages checked (Remark 11.13(b), Remark 8.6(b), legend) appear in the PDF text.
