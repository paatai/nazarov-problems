# Paper audit 1, version 2 — `paper/turan-small-sets/`

"Turán's lemma with small exceptional sets: partial results on a question of Nazarov" (problem N234)

Auditor: paper auditor 1 (independent; `AUDIT_paper_2_v2.md` was not read).
Version audited: `main.tex` md5 e1e799cdcf317d4b2079708b686521e1 (1284 lines), `main.pdf` md5 4008968a6e30b06b775f20b8798b9121
(30 pp.), source and code as in commit 54e61e30; version 1 is commit 0d2701a3. Both hashes were confirmed at the start.
Only the text file `main.tex` was diffed (`git diff 0d2701a3 54e61e30 -- paper/turan-small-sets/main.tex`); no PDF or other binary
output was diffed or regex-processed (only `pdfinfo`, `md5sum` and the page count were used on PDFs).
Scratch code and outputs: `code_audit1_v2/`; builds in `/tmp`. At most 2 cores, `nice -n 10`, `timeout 600`. No git write command.
Line numbers refer to `main.tex`; theorem numbers to the compiled version 2 (§9 = "Progressions of clusters").

**Status: COMPLETE.**

## Verdict: **PASS WITH FIXES** (F1–F7)

I found no mathematical error in the new material. I re-derived every new statement and proof of §9 line by line: Lemma 9.1,
Theorem 9.2 through Lemmas 9.3 and 9.4, Remark 9.5, Theorem 9.6, Corollary 9.7 and Theorem F, Lemma 9.8, Theorem 9.9,
Corollary 9.10 and Remark 9.11. I also rechecked all 36 explicit numerical constants with 50-digit arithmetic
(`code_audit1_v2/check_constants_v2.txt`, 36/36 PASS).

No theorem, corollary or proof is stronger than the coordinator's second-pass verdict in `targets/turan-small-sets/AUDIT.md`:
- Corollary 9.10 is stated only in the restricted form: (a) has γ ≥ γ₁(s,w) in the class; (b) has the comparable-gap normalization
  ω_k − ω₁ ≤ κ′(k−1)γ together with density n ≥ cks.
- κ′ = 2/c is used in the proof of Corollary 9.7.
- All twelve minor fixes M1–M12 of `audit_hostile_B.md` are applied.

Several descriptive sentences elsewhere, however, claim more than these statements give. Two of them describe Corollary 9.10 more
broadly than its restricted form (F6, F7).

The main items flagged by the writer all check out:
- The blind reconstruction's polynomial-approximation route (Lemmas 9.3 and 9.4) proves Theorem 9.2 with the stated constants.
- Lemma 9.8 is correct as a stand-alone lemma.
- The new claim "for bounded s the class of Theorem F contains that of Theorem D" is correct.
- The [NSV] data (title, volume, issue, pages, arXiv number) agree with Math-Net.ru and zbMATH; [EK], [So] and [Of] also check.

The statements of version 1 (Theorems A–D, Proposition 8.7 = P10) are unchanged. Other checks:
- **Code.** Every script in `code/` reproduces its committed output exactly when run with the arguments that the paper describes.
  - For `thp_66` and `thp_88` the only difference is four lines of solver warnings that the committed files captured from standard
    error.
  - `vw_adversarial.py` needs the argument 3000; its default is 2000 steps (S7).
  - `worst_case.py`, unchanged from version 1, reached the 600 s limit after 17 of its 53 lines, and those 17 are identical.

  Details in §4.
- **Build.** A fresh three-pass build is clean: 30 pages, no warnings. A rebuild pinned to the PDF's creation date is bit-identical to
  the version-2 `main.pdf` in the working tree (md5 4008968a…). The PDF stored in git is still the 22-page version-1 file, since
  commit 54e61e30 holds the PDF until the final version.
- **Writing rule.** The author line, pdfauthor and the required closing line are exactly as prescribed, and there are no company
  names, e-mail addresses or affiliations.

The seven required fixes all concern descriptions of which configurations are covered and which are open (§1.4, §1.5, the
remark after Proposition 8.7, and §12):
- **F1:** a logic slip ("in particular") in §12 item (5).
- **F2:** the hierarchical configurations credited to Corollary 9.10(a) in §12 omit its hypotheses γ ≥ γ₁(s,w) and
  Λ(P) ≤ κ″(n−1)γ.
- **F3:** §1.5 says that neither (12.1) nor a complete Turán lemma is needed "when the clusters have size o(n)". This is broader
  than what is proved, and it is contradicted by the open configurations listed in the next sentence.
- **F4:** the sparse-cluster bullet in §12 has two problems:
  - Its only concrete example is presented as an obstruction in the list of uncovered configurations, yet the example itself is
    covered by the paper's own results after regrouping its frequencies.
  - The bullet says "neither part of Theorem 9.6 applies", but part (b) does apply; it is just useless there.
- **F5:** §12 "The missing ingredients" repeats the overstatement of F3 for progressions ("not needed when s = o(n)", "not the
  obstruction for progressions of clusters of size o(n)"), which the sparse-cluster bullet contradicts.
- **F6:** the sentence added after Proposition 8.7, "Section 9 removes the bound on the cluster size", reads as the unrestricted
  Corollary G, which Remark 9.11(a) itself excludes.
- **F7:** §1.4 credits Corollary 9.10 with "clusters at arbitrary positions whose gaps are comparable" without its density
  condition n ≥ cks (and without the size and interval conditions).

No proof or theorem statement needs to change.

| Item | Verdict |
|---|---|
| Lemma 9.1 (G), sharp constant 100/101 | VALID |
| Lemma 9.3 (VP) | VALID |
| Constants N_a, Σ_a, K_a, ℓ, d and the bound d ≤ 31(s+Λ+1) | VALID |
| Lemma 9.4 (AP) | VALID |
| Theorem 9.2 (VW) and its proof, C_V = 31·1.01·(20C_W + ½) | VALID |
| Remark 9.5(a), (b) | VALID |
| Remark 9.5(c) | VALID; the second route is only sketched and is labelled as such |
| Theorem 9.6 (P) | VALID |
| Corollary 9.7 (K₁, x₀, B, ε_n) and Theorem F | VALID; the class is exactly the verified one |
| §1.4: for bounded s, Theorem F contains Theorem D | VALID; parameters below (optional S5) |
| Lemma 9.8 (MV), constants 0.8458, 0.7153, 0.63 | VALID |
| Theorem 9.9 (G) | VALID |
| Corollary 9.10(a), (b) (x₀, B, ε_n, K_G) | VALID, restricted form |
| Remark 9.11(a)–(c) | VALID; wording of (a) optional S2 |
| §1.4, §1.5, remark after Proposition 8.7, §12: covered and open configurations | **F1–F7** |
| §1.6 novelty, §1.7 verification account | VALID; attribution detail optional S4 |
| [EK], [NSV], [Of], [So] | VALID |
| Consistency with version 1 | VALID |
| §11.1 (N1–N6) against the output files | VALID |
| Code rerun | reproduced; details in §4 |
| Build, metadata, writing rule | PASS |

## Required fixes

**F1. §12, item (5), line 1162 (logic slip).** The second clause concerns the class of Corollary 9.10(a). That class is neither
contained in the class of Theorem F nor in that of Corollary 9.10(b): it allows group widths w up to γ/C − s − 1 and total spread up
to κ″(n−1)γ, much more than κ′(k−1)γ when s is unbounded. So it does not follow "in particular" from the first clause.

- Old: `$P_\nu$ is not of the form considered in Theorem~F or in Corollary~\ref{cor:G}(b); in particular, there is no $\gamma$ with`
- New: `$P_\nu$ is not of the form considered in Theorem~F or in Corollary~\ref{cor:G}(b), and there is no $\gamma$ with`

**F2. §12, "Configurations covered and not covered", line 1171 (overstatement of Corollary 9.10(a)).** "Gaps much larger than their
widths" omits two hypotheses:
- the gap must also be large compared with the group size, since γ ≥ γ₁(s,w) = 3840πC_V(s+w+1);
- the spread condition Λ(P) ≤ κ″(n−1)γ is required.

Without them the sentence is not covered by Corollary 9.10(a). For instance, groups separated by gaps γ, 2γ, 4γ, … have spread of
order 2^kγ, far larger than nγ. Remark 9.11(b) states the class correctly.

- Old: `and hierarchical configurations, in which groups of size $o(n)$, each made of arbitrarily many small clusters, are separated by gaps much larger than their widths, by Corollary~\ref{cor:G}(a).`
- New: `and hierarchical configurations, in which groups of size $o(n)$ and width $w$, each made of arbitrarily many small clusters, are separated by gaps $\gamma\ge\gamma_1(s,w)$ with $\Lambda(P)\le\kappa''(n-1)\gamma$, by Corollary~\ref{cor:G}(a) (Remark~\ref{rem:G}(b)).`

**F3. §1.5, line 197 (statement broader than the results).** Literally, the sentence says that for clusters of size o(n) neither tool
is needed, in any arrangement. But clusters of size o(n) are not covered in general:
- Take k ≍ √n clusters of s ≍ √n frequencies in intervals of length κs, placed at the positions γ₀j(j+1)/2 (0 ≤ j < k) with
  κs < γ₀ < γ₁(s, κs). They satisfy the hypotheses of none of Theorems A, C, D and F, Proposition 8.7 and Corollary 9.10:
  - Λ/n ≈ γ₀/2 → ∞;
  - viewed as a progression with step γ₀, the density is about 2/k;
  - the gaps are not comparable;
  - no single-scale split has γ ≥ γ₁.
- The sparse clusters listed as open in the very next sentence are another example.

§12 states the corresponding facts correctly: Theorem 9.6 "for progressions of clusters" and Theorem 9.9 "for groups … separated by
gaps γ ≥ γ₁(s,w)".

- Old: `Neither the $L^2$ concentration inequality~\eqref{eq:missing} for the slow parts nor a complete Tur\'an lemma with loss $e^{o(k)}$ is needed when the clusters have size $o(n)$.`
- New: `Neither the $L^2$ concentration inequality~\eqref{eq:missing} for the slow parts nor a complete Tur\'an lemma with loss $e^{o(k)}$ is needed for the classes of Theorem~F and Corollary~\ref{cor:G}.`

**F4. §12, bullet "Sparse clusters", line 1175 (example presented as uncovered; "neither part applies").** There are two problems.

First, part (b) of Theorem 9.6 does apply when D < D₁; it merely bounds the spread by (m−1)D₁ + Λ ≫ n.

Second, the computation for the example is right: if h_j = a_j(e^{iΛt} − 1), then ‖h′‖ = Λ‖a‖ ≥ (Λ/2)‖h‖, so every period is
irregular for K = D/(8π) < Λ/2. It does show that the method of Theorem 9.6 fails. But with all a_j ≠ 0 the example is covered by
the paper's own results. Its frequencies are jD and jD + Λ, so n = 2m. Let c = 1/(2·3840πC_V).
- *Case D − Λ ≥ cΛ.* Use Proposition 8.7 with s₀ = 1 (single frequencies, Λ₀ = 0, valid for every γ > 0). The gaps are Λ and
  D − Λ, so γ = min{Λ, D − Λ} ≥ cΛ. The spread satisfies (m−1)D + Λ < mCΛ ≤ (C/c)(n−1)γ.
- *Case D − Λ < cΛ and Λ ≥ 6·3840πC_V.* Use Corollary 9.10(a) with groups {0}, {jD + Λ, (j+1)D} and {(m−1)D + Λ}. Then
  s = 2, w = D − Λ, ω-gaps ≥ Λ = γ, and γ ≥ 3840πC_V(3 + w). The spread is < 2(n−1)γ, so κ″ = 2.
- *Case D − Λ < cΛ and Λ < 6·3840πC_V.* The spread is at most 2·6·3840πC_V·(n−1), so Corollary A (Theorem A) applies.

`check_constants_v2.py` checks this case split on 20 000 random parameter sets. So the example is an obstruction to the argument,
not an uncovered configuration. Also, "multiple" must be "constant multiple" for ‖h′‖ ≥ (Λ/2)‖h‖. The case analysis
uses that all multiples are nonzero; otherwise n can be much smaller than 2m while the spread stays about mD.

- Old: `\item \emph{Sparse clusters}: progressions of clusters with $s$ frequencies spread over an interval of length $\Lambda\gg s$, with step $\Lambda<D<C\Lambda$. Here $\Lambda(P)\asymp m\Lambda$ is much larger than $n$, and $D<D_1$, so neither part of Theorem~\ref{thm:P} applies. The obstruction is real: if every $h_j$ is a multiple of $e^{i\Lambda t}-1$, then $\|h'\|\ge\frac\Lambda2\|h\|$ on $I$, so for $D<4\pi\Lambda$ every period of length $2\pi/D$ is irregular with $K=D/(8\pi)$.`
- New: `\item \emph{Sparse clusters}: progressions of clusters with $s$ frequencies spread over an interval of length $\Lambda\gg s$, with step $\Lambda<D<C\Lambda$. Here $\Lambda(P)\asymp m\Lambda$ is much larger than $n$, and $D<D_1$, so Theorem~\ref{thm:P}(a) does not apply and the bound for the spread in Theorem~\ref{thm:P}(b) is much larger than $n$. The obstruction to the argument of Theorem~\ref{thm:P} is real: if every $h_j$ is a constant multiple of $e^{i\Lambda t}-1$, then $\|h'\|\ge\frac\Lambda2\|h\|$ on $I$, so for $D<4\pi\Lambda$ every period of length $2\pi/D$ is irregular with $K=D/(8\pi)$. This example itself, with all multiples nonzero, is covered by other results: by Proposition~\ref{prop:P10} with $s_0=1$ if $D-\Lambda\ge c\Lambda$ for a suitable absolute constant $c>0$; otherwise by Corollary~\ref{cor:G}(a), with the pairs $\{jD+\Lambda,(j+1)D\}$ and the two end frequencies as groups, if $\Lambda$ is large, and by Theorem~A if $\Lambda$ is bounded. Sparse clusters in general are not covered.`

**F5. §12, "The missing ingredients", line 1183 (same overstatement as F3).** The two new sentences say that the L² concentration
inequality "is not needed when s = o(n)" and that "the behaviour of the slow vector is not the obstruction for progressions of
clusters of size o(n)". The sparse-cluster bullet in the preceding subsection says the opposite for clusters of size s = o(n) spread over
intervals of length Λ ≫ s: there the slow vector is irregular on every period, so it is exactly the obstruction. The explanation
after the colon (one regular period, the cost (2A_N)^{s−1}, few irregular periods) is correct for the progressions of Theorem F,
whose clusters lie in intervals of length O(s). Two replacements in line 1183:

- Old: `It is not needed when $s=o(n)$:`
- New: `It is not needed for the progressions of Theorem~F:`
- Old: `So the behaviour of the slow vector is not the obstruction for progressions of clusters of size $o(n)$.`
- New: `So the behaviour of the slow vector is not the obstruction for progressions of clusters of size $o(n)$ in intervals of length $O(s)$.`

**F6. Remark after Proposition 8.7, line 828 (unrestricted form of Corollary G).** Version 2 adds one sentence to the version-1
remark: "Section~\ref{sec:prog} removes the bound on the cluster size." The remark is about Proposition 8.7, whose normalization
is ω_k − ω₁ ≤ κ′(n−1)γ. Read there, the sentence says that Proposition 8.7 holds for unbounded cluster size. That is the
unrestricted Corollary G, which the second-pass verdict excludes and which Remark 9.11(a) says is not covered: for γ < γ₁ the
spread can be of order κ′(n−1)γ₁ ≫ n. What Section 9 proves:
- Corollary 9.10(b): clusters of s = o(n) frequencies in intervals of length O(s), with ω_k − ω₁ ≤ κ′(k−1)γ and n ≥ cks;
- Corollary 9.10(a): under the (n−1) normalization, only gaps γ ≥ γ₁(s,w), with κ″ = κ′ + 1, since w < γ.

- Old: `Section~\ref{sec:prog} removes the bound on the cluster size.`
- New: `Section~\ref{sec:prog} replaces the bound on the cluster size by $s=o(n)$ for clusters in intervals of length $w=O(s)$ with $\omega_k-\omega_1\le\kappa'(k-1)\gamma$ and $n\ge c\,ks$ (Corollary~\ref{cor:G}(b)); under the normalization $\omega_k-\omega_1\le\kappa'(n-1)\gamma$ used here, it does so only for $\gamma\ge\gamma_1(s,w)$ (Corollary~\ref{cor:G}(a) and Remark~\ref{rem:G}(a)).`

**F7. §1.4, line 177 (hypotheses of Corollary 9.10(b) omitted).** "and for clusters at arbitrary positions whose gaps are comparable
(Theorem 9.9 and Corollary 9.10)" omits the density condition n ≥ cks and does not state the size and interval conditions.
- The density condition is essential. With comparable gaps but n ≪ ks (many single frequencies and a few clusters of unbounded
  size), the configuration lies in the wider class of Remark 9.11(a), which is not covered.
- Without the interval condition, the sentence would include progressions of sparse clusters, which §1.5 and §12 list as open.

- Old: `and for clusters at arbitrary positions whose gaps are comparable`
- New: `and for $k$ clusters of at most $s=o(n)$ frequencies in intervals of length $O(s)$ at arbitrary positions whose gaps are comparable, provided that $n\ge c\,ks$`

Each Old string above occurs exactly once in `main.tex`. Applying all of them to a copy (`code_audit1_v2/apply_fixes.py`) gives a
clean three-pass build: 30 pages, no warnings, no undefined references.

## Optional suggestions

- **S1.** Moved to the required fix F7.
- **S2. Remark 9.11(a), line 1031.** "It does not extend to the normalization …" reads like a negative result. The record says "not
  established, not refuted". Suggested: "Our argument does not extend to the normalization …", and after "… nor Theorem A applies"
  add "; we do not know whether Problem~Q holds on that class".
- **S3.** Moved to the required fix F5.
- **S4. §1.7, line 205.** "The reconstruction found the wider class discussed in Remark 9.11(a)" is true but incomplete: the audit
  found it too (M2 in `audit_hostile_B.md`; §5.3(c) in `blind_reconstruction_B.md`). Suggested: "Both checks identified the wider
  class discussed in Remark~\ref{rem:G}(a), which our methods do not cover."
- **S5. §1.4, line 177, Theorem F ⊃ Theorem D.** One could give the parameters:
  - take κ_F = max{Λ₀/s₀, 1}, c = 1/((κ_D+1)s₀) and φ ≡ s₀;
  - Theorem D's m − 1 ≤ κ_D(n−1) gives n ≥ m/(κ_D+1) = c·m·s₀;
  - then ε_n = log n + O(1), against ½ log n + O(1) for Theorem D.
- **S6. Line 796.** "Theorem~\ref{thm:P} avoids $C_2$ and $M_0$" is true of the proof. But C₂ = 2(2A_N)^{2(s₀−1)}, so the
  constant of Theorem 9.6 contains (2A_N)^{s−1} = √(C₂/2), and a reader may think that the exponential dependence on s disappears.
  - What actually changes is where s enters. In Theorem D and Proposition 8.7, C₂ and M₀ enter the threshold (D_*, γ₀) and the
    condition on x (x₉, x₁₀). In Theorem 9.6 only the constant depends on s, and D₁ is linear. The remark after Theorem 9.6
    (line 960) already says this correctly.
  - The sentence also says "clusters of size o(n)" without the interval condition (compare F3, F5).
  - Suggested replacement for the whole sentence: "Theorem~\ref{thm:P} keeps $C_2$ and $M_0$ out of the threshold and the condition
    on $x$, at the price of the factor $(2A_N)^{s-1}=\sqrt{C_2/2}$ in the constant, and gives Problem~Q for progressions of clusters
    of size $o(n)$ in intervals of length $O(s)$ (Corollary~\ref{cor:Qprog})."
- **S7. Code.**
  - `code/vw_adversarial.py` runs 2000 steps when called without arguments (line 78). The committed `vw_adv.txt` and the numbers of
    N3 ("three restarts of 3000 steps") are reproduced only by `python3 vw_adversarial.py 3000`; without the argument the counts
    for s = 3, 5 differ (for example 42, 37, 36 instead of 43, 41, 34). Make 3000 the default or record the command.
  - `code/thp_66.txt` and `code/thp_88.txt` begin with four lines of solver warnings captured from standard error. They are
    harmless; the data lines are reproduced exactly.
- **S8. `STATUS.md`, line 12.** It does not reproduce the required closing line verbatim. The paper's line 1203 is correct; only the
  internal note differs.

## Detailed checks

### 1. New statements and proofs against the record, with no strengthening

I compared each statement with "Coordinator's verdict, second pass" in `AUDIT.md`, with `constructor_B.md`,
`audit_hostile_B.md` and `blind_reconstruction_B.md`, and then re-derived the proofs.

- **Lemma 9.1.** M is Hermitian with trace 1 − c² and determinant −c²|β|². P(λ|G̃₁|² < μ|G̃₂|²) = μ/(λ+μ) = μ/(2μ+1−c²), which
  increases in μ, and μ increases in |β|. At |β| = 1, μ = c², so the failure probability is ≤ c²/(1+c²) = 1/101. Equality holds for
  a ⊥ b with ‖b‖ = K‖a‖. The cases a = 0 and β = 0 are handled.
- **Lemma 9.3.** Lemma 9.1 is applied with L in place of K. Lemma 7.1 (W) is applied with L/10: at most d compact intervals of total
  length ≤ 10C_W d/L. An interval of length ℓ meets at most ℓ/T + 2 consecutive periods, so the count is ≤ 10C_W d/(LT) + 2d almost
  surely. Each event {τ_k ∈ Z_u} is closed in u, so the count is measurable, and its expectation is ≥ (100/101)r. Hence
  r ≤ (101/100)(10C_W d/(LT) + 2d).
- **Constants before Lemma 9.4.** 3/log 2 = 4.32809 < 4.33. d ≤ 4.33K_a + 13 + N_a = 30.0976(s−1) + 24.7114Λ + 13 ≤ 31(s+Λ+1).
  On a grid with s ≤ 200 and Λ ≤ 200, the largest value of d/(s+Λ+1) is 29.85.
- **Lemma 9.4, factorization step.** If n(f) = 1, then |g′/g| = μ ≤ Λ ≤ K_a. Otherwise Lemma 2.5 (F) is applied to f₀(½+·) with
  m = s − 1 and W = 2:
  - (i) gives deg Q ≤ s − 1 + 2Λ/π = N_a.
  - (ii) gives Σ₂ ≤ Σ_a.
  - (iii) with W′ = 1 gives |R′/R| ≤ 2|z|Σ₂ for complex |z| ≤ 1.
  - (iv): the identity π(s−1+N_a)Σ_a = (π/2)(s−1+Λ/π)(s−1+4Λ/π) holds, and
    |Re β| ≤ √(π/2)(s−1+4Λ/π) ≤ 1.2534(s−1) + 1.5958Λ, since √(π/2) = 1.25331 and 4/√(2π) = 1.59577.
  - (v) with η = 1: |Im β| ≤ Λ + (π/2)(2(s−1)+N_a) + Σ_a = (3π/2+¼)(s−1) + (2+1/π)Λ ≤ 4.9625(s−1) + 2.3184Λ, using
    4.96239 and 2.31831.
  - Summing these bounds gives 6.7159(s−1) + 5.55082Λ ≤ 6.716(s−1) + 5.551Λ ≤ K_a.
  - g has no zeros in the strip |Re z| ≤ 2, which contains the disc |z| < 2. Hence ψ exists with |ψ(z)| ≤ K_a|z| on |z| ≤ 1.
- **Lemma 9.4, approximation step.**
  - Cauchy's estimate gives |a_k| ≤ e^{K_a}.
  - The tail sums are e^{K_a}2^{−ℓ} and Σ_{k>ℓ} k2^{1−k} = 2(ℓ+2)2^{−ℓ}.
  - |e^ψ| ≥ e^{−K_a/2} on real |z| ≤ ½.
  - e^{3K_a/2}2^{−ℓ} ≤ 2^{−ℓ/2−6} is equivalent to ℓ ≥ 3K_a/log 2 + 12.
  - max_{y≥0}(y+2)2^{−y/2} = 2.12295 (at y = 0.8854) < 2.13, and 2.13/32 < 1/10.
  - The identity gQ′ = f′ − (g′/g)f gives |f′ − f̃′| ≤ (1/10)|f′| + (1/10)(K_a+1)|f|.
- **Proof of Theorem 9.2.**
  - C_V = 31·1.01·(20C_W + ½) ≥ 3950 > 7, since C_W = 2π(1+C_H) ≥ 2π.
  - Case K < K_a + 1: there are fewer than (K_a+1)/θ ≤ 7(s+Λ+1)/θ periods.
  - Case K ≥ K_a + 1: Minkowski's inequality gives the vector bounds. If h(τ) = 0 then h̃(τ) = 0; otherwise
    ‖h̃′(τ)‖ > (1−2ε)K‖h(τ)‖ ≥ ((1−2ε)/(1+ε))K‖h̃(τ)‖ ≥ (K/2)‖h̃(τ)‖, using 0.727 ≥ ½.
  - Lemma 9.3 with L = K/2 and LT = θ/2 gives (101/100)(20C_W/θ + 2)d ≤ (101/100)(20C_W + ½)d/θ, since 2 ≤ 1/(2θ) for θ ≤ ¼.
    One witness per irregular period gives distinct i_k (M12).
- **Remark 9.5.**
  - (a): λ′ + 3.81Λ(f_u) ≤ 3.81Λ, since λ′ + Λ(f_u) ≤ Λ. If K ≥ 20K_c then |Q_u′/Q_u| ≥ K/10 − K_c ≥ K/20, and the count is
    (101/100)(20C_W/θ + 2)(s−1+Λ/π). If K < 20K_c, there are fewer than 20K_c/θ periods.
  - (b): Lemma 9.3 with L = K and d = s − 1 gives (101/100)(10C_W/θ + 2)(s−1).
  - (c): For h₀ = e^{iΛt} − 1 there are about Λ/(2π) zeros. Near each, |h₀′/h₀| ≈ 1/|t − t_k| > K on an interval of length 2/K,
    which meets about 2/θ periods; in total about Λ/(πθ). The Edelman–Kostlan density (1/2π)Δ log‖h‖ agrees with [So, Theorem 1].
    The Jensen–Harnack route is described and labelled "we do not give the details"; the m-independent growth bound is plausible if
    one sums the per-component L² Nikolskii-type bounds.
- **Theorem 9.6, period counting.**
  - T ≤ 2π/D₁ ≤ 1/64.
  - There are fewer than 1/(8T) bad periods, of measure < 1/8.
  - Theorem 9.2 with θ = ¼ allows at most 4C_V(s+Λ+1) irregular periods, of measure ≤ 8πC_V(s+Λ+1)/D₁ = 1/16. The end piece has
    measure < 1/16. So |I∖G| < ¼.
  - Lemma 2.2 (NT) on h_{j*} gives |F| ≤ ½, and pigeonholing gives a period W with ∫_W‖h‖² ≥ (T/4)λ²M_*².
- **Theorem 9.6, conclusion.** Lemma 8.5 (PP) with 2TK = ½ gives sup_W|P| ≥ λM_*/√8. The rescaled spread is
  ≤ 2πκ′(n−1) + Λ/(64C_V(s+Λ+1)) ≤ 2πκ′(n−1) + 1/64. Since 8x/(64(n−1)) ≤ x/8, Theorem A with 8x gives u ≤ u₁. Finally
  sup_I|P| ≤ mM_*. Part (b) is immediate.
- **Corollary 9.7.**
  - m − 1 < m ≤ n/(cs) ≤ (2/c)(n−1), so κ′ = 2/c.
  - D₁ = 128πC_V((1+κ)s+1) ≤ 128πC_V(2+κ)s.
  - x < x₀ gives √(8x) < ½ and (K₁x)^{1/3} < ½.
  - 32π/c + 1/8 ≤ K₁.
  - Case D < D₁: (m−1)D₁ + κs ≤ 128πC_V(2+κ)ms ≤ K₁(n−1).
  - ε_n: √8·m(2A_N)^{s−1} ≤ e^{ε_n} with m ≤ n/c and s ≤ φ(n). ε_n ≥ 0, ε_n is nondecreasing and o(n), and monotonicity
    extends the bound to every n ≥ n(P).
  - The paragraph after the corollary is correct: a ≥ 1, c = a^{−2} ∈ (0,1], φ = a√n.
- **Theorem F** is exactly the class 𝒦 of Corollary 9.7, with the same ε_n and B = O(x^{1/3}). This is the verified class: κ′ = 2/c,
  every D > 0, n ≥ cms, s ≤ φ(n) = o(n).
- **Lemma 9.8.**
  - |φ′| ≤ 2Kφ gives φ ≤ e^{2θ}φ(a), β = Ke^θ‖h(a)‖, ‖δ(t)‖ ≤ (t−a)β, and ∫_W|F|² ≥ (T − 3π/γ)‖h(a)‖² = 0.8T‖h(a)‖².
  - Diagonal terms: ≤ T³β²/3. Off-diagonal terms, after integrating by parts: the boundary term is ≤ (3π/2γ)T²β², the integral
    term ≤ (3π/2γ)T²β², total (3π/γ)T²β² = T³β²/5. Together, ∫|Δ|² ≤ (8/15)T³β².
  - Constants: √0.8 − √(8/15)(1/16)e^{1/16} = 0.845840 ≥ 0.8458; 0.8458² = 0.715378 ≥ 0.7153;
    0.7153·e^{−1/8} = 0.631250 ≥ 0.63.
  - The case h(a) = 0 (then h ≡ 0 on W) is trivial. The lemma is correct as a stand-alone statement.
- **Theorem 9.9.**
  - γ₁ > w gives disjoint bands, so k ≤ n.
  - T = 15π/γ ≤ 1/256 and θ = 1/16. There are at most 16C_V(s+w+1) irregular periods, of measure ≤ 16·15π/(3840π) = 1/16.
  - Lemma 9.8 gives sup_W|P|² ≥ 0.63·¼·λ²M_*² = 0.1575λ²M_*², and √0.1575 = 0.3969 ≥ 0.39.
  - The rescaled spread is ≤ 15πκ″(n−1), so u₃ = max{√(8x), (120πκ″x)^{1/3}}. Finally 1/0.39 = 2.564 < 2.6.
- **Corollary 9.10.**
  - (a): x₀ = min{1/32, 1/(960πκ″)} gives u₃ < ½. The class contains γ ≥ γ₁(s,w): restricted form.
  - (b), case γ ≥ γ₁: κs < γ and k ≤ n give Λ(P) ≤ (κ′+1)(n−1)γ.
  - (b), case γ < γ₁: Λ(P) ≤ κ′(k−1)γ₁ + κs ≤ (3840πC_Vκ′(2+κ) + κ)ks ≤ K_G(n−1). K_G is at most the audit's K₂.
  - x₀ and B in (b) are correct, and n(P) = 1 is trivial.
- **Remark 9.11.**
  - (a) is correct as a statement about the scope of (b) (see S2); for s ≤ s₀ the class is covered by Proposition 8.7.
  - (b) is the restricted class.
  - (c) is correct: D_*, γ₀ are e^{O(s₀+Λ₀)}, while D₁ and γ₁ are linear.

No statement is called proved or settled beyond what both checks confirmed: the second pass covers Lemma 9.1, Theorems 9.2, 9.6
and 9.9, and Corollaries 9.7 and 9.10 "in the form stated here". The hostile fixes are all applied:
- M1: κ′ = 2/c, x₀ stated, c = a^{−2} with a ≥ 1.
- M2: restricted form of Corollary 9.10, and Remark 9.11(a).
- M3: Remark 9.5(a).
- M4: the remark after Theorem 9.6.
- M5: N2 ratios 5.0–7.9 and 1.35–1.41; N6 range 0.125–0.61.
- M6: [EK], [So], [Of], [NSV] cited.
- M7: no overlap clause.
- M8: claims wording.
- M9: C_V ≥ 1.
- M10: the N4 caveat D₁ > 10⁶(s+Λ+1), valid since 128πC_V ≥ 1.588·10⁶.
- M11: the Theorem C sentence, and w ≤ γ/C − s − 1.
- M12: witness choice and measurability.

### 2. Items flagged by the writer

1. **Lemmas 9.3, 9.4 and the proof of Theorem 9.2.** I re-derived the blind's route as above. Its constants agree with
   `blind_reconstruction_B.md`: N₀, Σ_*, K₁, D, d there correspond to N_a, Σ_a, K_a, ℓ, d here. VALID.
2. **Lemma 9.8 as a stand-alone lemma.** VALID. The hypotheses (γ-separation, T = 15π/γ, ‖h′‖ ≤ K‖h‖ on W, KT ≤ 1/16) are exactly
   what the proof uses.
3. **Constants of Corollaries 9.7 and 9.10(b).** K₁, x₀, B and ε_n, and K_G, x₀ and B, are all VALID; see §1 and
   `check_constants_v2.txt`.
4. **Remark 9.5(b), (c).** VALID; see §1.
5. **"For bounded s the class of Theorem F contains that of Theorem D, with B = O(x^{1/3}) instead of O(x^{1/6})."** VERIFIED; it
   may stay as it is.
   - Take κ_F = max{Λ₀/s₀, 1}, c = 1/((κ_D+1)s₀) ≤ 1 and φ ≡ s₀.
   - h_j ∈ E_{s₀} with frequencies in [0, Λ₀] ⊂ [0, κ_F s₀].
   - m − 1 ≤ κ_D(n−1) gives n ≥ m/(κ_D+1) = c·m·s₀.
   - Theorem F then gives B(x) = O(x^{1/3}), with constant and x₀ polynomial in s₀ + Λ₀, and ε_n = log n + O(1).
6. **Open configurations, §1.5 and §12.** Fixes F1–F5 above (F6 and F7 concern the same issue elsewhere). The two arguments in §12 are correct:
   - *Quadratic set.* A split as in (5) needs γ ≳ n/κ″. The frequencies with j + 1 < γ/2 have consecutive gaps < γ/2 and so fall in
     one group, of about γ/2 frequencies and width about γ²/8.
   - *Cantor-type set.* At level i the blocks have width (3^i − 1)/2 and the gaps are (3^i + 1)/2.

   The summary after item (5) is labelled "roughly".
7. **§1.7.** It matches `AUDIT.md` for both passes:
   - which items were confirmed by both checks;
   - which statements were given to the reconstruction;
   - that the proofs of Lemma 9.1 (sharp 100/101) and Theorem 9.2 (Lemmas 9.3, 9.4) follow the reconstruction, while the audit
     checked the route sketched in Remark 9.5(c);
   - that both checks did Lemma 9.8 with different constants;
   - that the experiments are evidence only.

   The only gap is the attribution in S4.
8. **[NSV].** Math-Net.ru (paper aa847) gives Algebra i Analiz 14:2 (2002), 214–234, and St. Petersburg Math. J. 14:2 (2003),
   351–366. arXiv math/0108212 is the preprint. zbMATH (Zbl 1030.60040) gives the translated title exactly as in the paper.
   - [EK]: Bull. Amer. Math. Soc. (N.S.) 32 (1995), no. 1, 1–37 (MR 1290398).
   - [So]: Math. Res. Lett. 7 (2000), no. 4, 371–381 (doi 10.4310/mrl.2000.v7.n4.a2).
   - [Of]: Proc. London Math. Soc. (3) 14A (1965), 199–238 (doi 10.1112/plms/s3-14A.1.199).

   All VALID.

§1.6 (novelty) matches audit §4 and is worded "As far as we can tell". Lemma 9.1 is described as elementary and Lemma 9.4 as
routine.

### 3. Consistency with version 1

Apart from the added material (the environment `theoremF` in line 16, the new §9 and the new §11.1), only the following v1 text
changed:
- the abstract;
- the paragraph after Theorem D (extended by one sentence), followed by the new Theorem F and its paragraph (lines 167–177), and the
  section range in line 188;
- §1.5, §1.6, and the new §1.7;
- one sentence each in Remark 7.3(b) (line 690), after the proof of Theorem D (line 796), and in the remark after
  Proposition 8.7 (line 828; F6);
- §12 (item (5), the summary, "Configurations covered and not covered", "The missing ingredients");
- the bibliography.

The statements and proofs of Theorems A–D, Proposition 8.7 (P10), Lemma 7.2 and §§2–8 are unchanged. The added sentences are
consistent with them:
- Theorem D's constants are e^{O(s₀+Λ₀)};
- "Theorem A needs D ≲ s/|E|" and "Theorem D needs s ≲ log(1/|E|)" (line 978) are correct;
- Remark 7.3(b)'s new sentence matches Theorem 9.9.

Other points:
- (12.1) and the t^{s−1} example are kept.
- The v1 sentence about Lemma RF covering D ≥ e^{Cs} was dropped, consistently with Theorem F covering every D.
- §1.5 lists Theorems A, C, D and F, and Corollary 9.10, with their hypotheses (apart from F3).
- §12 item (3) still refers to Theorem D and Proposition 8.7 for fixed s₀, Λ₀, κ, κ′.
- The abstract describes Theorem F accurately (n ≥ cms, s = o(n), intervals of length O(s)) and says "What remains open includes …".

### 4. Code

The scripts were run from a copy (`/tmp/audit1v2_code`) with `nice -n 10 timeout 600` and at most two processes, each
single-threaded. Outputs and lane scripts are copied to `code_audit1_v2/rerun/`. The files in `code/` were not touched.

| Command (`python3 …`) | Committed output | Time (s) | Result |
|---|---|---|---|
| `lemma_g_mc.py` | `lemma_g_mc.txt` | 6 | identical |
| `r1_gauss.py` | `r1_gauss.txt` | 6 | identical |
| `zeros_expect.py` | `zeros_expect.txt` | 14 | identical |
| `vw_count.py poly` | `vw_poly.txt` | 30 | identical |
| `vw_count.py exp` | `vw_exp.txt` | 85 | identical |
| `vw_count.py lat` | `vw_lat.txt` | 77 | identical |
| `vw_adversarial.py 3000` | `vw_adv.txt` | 170 | identical |
| `vw_adversarial.py` (default, 2000 steps) | `vw_adv.txt` | 109 | 5 of 9 lines differ (S7) |
| `theorem_p_check.py 4 4 0.05 20 80 320 1280` | `thp_44.txt` | 49 | identical |
| `theorem_p_check.py 6 6 0.05 30 120 480 1920` | `thp_66.txt` | 468 | identical apart from the 4 warning lines (S7) |
| `theorem_p_check.py 8 8 0.05 40 160 640` | `thp_88.txt` | 504 | identical apart from the 4 warning lines (S7) |
| `verify_ratio.py 4 4 0.05 320` | `ver_44_320.txt` | 9 | identical |
| `verify_ratio.py 6 6 0.05 30` | `ver_66_30.txt` | 56 | identical |
| `verify_ratio.py 6 6 0.05 480` | `ver_66_480.txt` | 66 | identical |
| `constants.py` (version 1) | `constants.txt` | 3 | identical |
| `worst_case.py` (version 1) | `worst_case.txt` | 600, timed out | the 17 lines produced (sanity check, n = 4 and 6) equal the first 17 of 53 |

"Identical" means that standard output equals the committed file byte for byte (`cmp`). For `thp_66` and `thp_88` the committed
files begin with four solver warnings ("Solution may be inaccurate") that were captured from standard error. My reruns print the
same four warnings to standard error, and standard output equals the committed file with those four lines removed. `search.py` is
a module imported by `theorem_p_check.py`, which `verify_ratio.py` imports in turn; it is not run by itself. All scripts except `worst_case.py`
finished well within the limit.

I also checked every number quoted in §11.1 against these outputs:
- N1: 0.0099 at (B, ρ) = (1, 0).
- N2: 25–27, 58–63 and 125–135, ratios 5.00–7.94; at most 5 irregular periods for random sums; lattice ratios 1.35–1.41.
- N3: 9, 19, 43, and 9,9,9 / 19,19,19 / 43,41,34.
- N4:
  - R = 52.3, 3.09, 2.42, 2.63 / 1.77·10⁴, 5.77, 7.23, 6.01 / 41.9, 30.7, 18.3;
  - regular-period ratios in [0.9487, 1.0468];
  - log R/(n−1) ∈ [0.0461, 0.0645] for D > s/x;
  - L(0.05) = 0.45488.
- N5: 2.4126, 1.5342·10⁴, 7.0623.
- N6: 9.1, 22.6, 24.7, 25.0.

All agree.

### 5. Writing rule

- Line 6: `pdfauthor={Curated by Paata Ivanisvili}`, with pdfcreator and pdfproducer empty.
- Line 50: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Line 1203 is exactly the required closing line, and it is the last line before the bibliography.
- There are no affiliations, addresses or e-mail addresses (no "@" in `main.tex`).
- No company names appear in `main.tex` or `code/` apart from that required line.
- This audit file and `code_audit1_v2/` contain none.

### 6. Build

- Fresh three-pass `pdflatex` build of `main.tex` in `/tmp/audit1v2_build` (TeX Live 2023). All passes exited 0.
- 30 pages, 630 558 bytes. The log has 0 overfull or underfull boxes, 0 LaTeX, package or pdfTeX warnings, and 0 undefined
  references or citations. The only match for "warning" is the banner of the `infwarerr` package.
- Rebuilding with `SOURCE_DATE_EPOCH=1796804739 FORCE_SOURCE_DATE=1` (the PDF's creation time) gives md5
  4008968a6e30b06b775f20b8798b9121. This is identical to the working-tree `main.pdf` named in the task, so that PDF is current
  for `main.tex` e1e799cd….
- The PDF in commit 54e61e30 is a different file: md5 08100088535a4db93e23919f0761a4ad, 22 pages, created 7 December. It was
  last committed in 1cc363d1, and the message of 54e61e30 says "PDF held until final". Once the fixes are applied, the final
  commit has to include a rebuilt PDF; with F1–F7 applied the build still has 30 pages.
- The paper directory has no auxiliary files.

## What remains unchecked

- The values of the absolute constants C_H (Lemma 2.8) and hence C_W and C_V. Only their lower bounds C_W ≥ 2π and C_V ≥ 1 enter
  version 2, and these are checked; Lemmas 2.8 and 7.1 are version-1 material.
- The Jensen–Harnack route of Remark 9.5(c), which the paper itself labels as a sketch.
- `code/worst_case.py`, which is unchanged from version 1, was only partly rerun within the 600 s limit (see §4).

# Confirmation round (version 2, revision 1)

Version checked:
- source commit da449156;
- `main.tex` md5 5494e4f70837d406d4e685deed562db7, 1284 lines;
- `main.pdf` md5 b8f7bdd5304e0afbe248123f92ee0376, 30 pp., in the working tree and not committed.

Both hashes were confirmed. I compared `git diff 54e61e30 da449156 -- paper/turan-small-sets/main.tex` as text only. I used the
scripts `code_audit1_v2/word_diff_r1.py` and `code_audit1_v2/sentence_diff_r1.py`; the second one's output is in
`code_audit1_v2/r1_sentence_diff.txt`. No git write command was used.

## Verdict: **PASS**

All of F1–F7 are resolved. The merged texts and the nine extra changes are correct and add no new error or overclaim. Nothing
else in `main.tex` changed. The build is clean, with 30 pages. There are no required fixes.

## F1–F7

| Fix | Line | Revision 1 | Verdict |
|---|---|---|---|
| F1 | 1162 | "in particular" → "moreover" (the other audit's wording) | resolved: no implication is asserted any more |
| F2 | 1171 | my New text verbatim | resolved |
| F3 | 197 | my New text verbatim | resolved |
| F4 | 1175 | my New text verbatim | resolved |
| F5 | 1183 | merged text (below) | resolved |
| F6 | 828 | merged text (below) | resolved |
| F7 | 177 | my text plus a parenthesis | resolved |

None of the eight Old strings of F1–F7 occurs in `main.tex` any more. The New texts of F2, F3 and F4 occur exactly once each.

## Merged and modified texts

- **l. 177 (F7 + O5).** The added parenthesis "(for instance, the largest gap at most a constant times the smallest one)" is
  correct as an example. The max/min condition implies ω_k − ω₁ ≤ κ′(k−1)γ, which is what Corollary 9.10(b) assumes; it is not
  equivalent to it. The size, interval and density conditions of F7 are kept.
- **l. 828 (F6 + R2).** Each clause is correct:
  - "does not remove the bound on the cluster size in general";
  - progressions with s = o(n), intervals of length O(s) and n ≥ cms (Corollary 9.7);
  - arbitrary positions with ω_k − ω₁ ≤ κ′(k−1)γ and n ≥ cks (Corollary 9.10(b));
  - under the (n−1) normalization, only γ ≥ γ₁(s,w) (Corollary 9.10(a), with κ″ = κ′ + 1 since w < γ₁ ≤ γ);
  - for γ < γ₁ and unbounded size, the normalization is not covered, as Remark 9.11(a) says.
- **l. 1183 (F5 + R6 + O3).**
  - (a) restricts the claim to the progressions of Theorem F and spells out their class correctly (n ≥ cms, s = o(n), intervals
    of length O(s)).
  - O3's new claim is right. The proof of Theorem 9.6 (l. 947) gives a period W with ∫_W‖h‖² ≥ (T/4)λ²M_*², where
    λ = (2A_N)^{−(s−1)} and M_* = max_j sup_I|h_j|. So the mean of ‖h‖² over W is at least ¼(2A_N)^{−2(s−1)}M_*².
  - (b) agrees with the sparse-cluster bullet (F4).
- **l. 1162 (F1 + R4).** "moreover" has the same content as F1's ", and".
- **l. 197 (F3 + R1) and l. 1171 (F2 + R5).** These are my texts.

## The nine extra changes

| Line | Change | Check |
|---|---|---|
| 167 | "dense progressions of clusters of any size s = o(n) whose frequencies lie in intervals of length O(s)" | matches Theorem F (n ≥ cms, frequencies in [0, κs]) |
| 177 | "with frequencies in [0, κs]" | Theorem F with c = a⁻², φ(n) = a√n |
| 197 | "in intervals of length O(s)" in the "In particular" sentence | m, s ≍ √n give n ≥ ms/a² |
| 690 | the hypotheses γ ≥ γ₁(s,w) and Λ(P) ≤ κ″(n−1)γ | these are Theorem 9.9's hypotheses |
| 978 | "with frequencies in [0, κs]" | Corollary 9.7's class |
| 1031 | "in intervals of length O(s)" in Remark 9.11(a) | k, s ≍ √n imply n ≥ cks |
| 1164 | "groups of s = o(n_ν) frequencies and width w with s + w small compared with γ" | γ₁ = 3840πC_V(s+w+1); the summary is labelled "roughly" |
| 1171 | "in intervals of length O(s)" | Corollary 9.10(b) assumes frequencies in [0, κs] |
| 1185 | "with Λ(P) ≤ κ″(n−1)γ" | Theorem 9.9's hypothesis |

Each change only adds hypotheses that the cited result has; none makes a claim broader.

## Other changes in `main.tex`

All are correct:
- **l. 177 (S5/O6).** The parameters for the inclusion of Theorem D's class in Theorem F's are right:
  - s = s₀;
  - κ = max{Λ₀/s₀, 1} > 0, so [0, Λ₀] ⊂ [0, κs₀];
  - m ≤ κ_D(n−1) + 1 ≤ (κ_D+1)n gives n ≥ cms₀ with c = 1/((κ_D+1)s₀) ∈ (0, 1];
  - φ ≡ s₀;
  - ε_n = log(√8(κ_D+1)s₀n) + s₀log(2A_N) = log n + O(1).
- **l. 197 (O4).** "γ₁(s,w) is a constant multiple of s+w+1" holds, since γ₁ = 3840πC_V(s+w+1).
- **l. 205 (S4).** My wording.
- **l. 796 (S6).** (2A_N)^{s−1} = √(C₂/2) for s = s₀, and the class is that of Corollary 9.7.
- **l. 852 (O1).** "a ≠ 0" is needed: for a = 0 the event |Y| ≥ (K/10)|X| is certain.
- **l. 960 (O2).** Neither M₀ nor any constant from Lemma 2.2 enters the conditions on x and D of Theorem 9.6.
- **l. 1031 (S2).** My wording.
- **l. 1148 (R3).** "levels off as m grows" fits 9.1, 22.6, 24.7, 25.0, and no number changed.

The diff has exactly 18 changed lines (167, 177, 197, 205, 690, 796, 828, 852, 960, 978, 1031, 1148, 1162, 1164, 1171, 1175, 1183,
1185). Every changed phrase in them is one of the items above. No line was added or removed. `code/` is unchanged.

## Build and writing rule

- A fresh three-pass `pdflatex` build of da449156's `main.tex` in `/tmp/audit1r1_build` has all passes exit 0. The log has 0
  overfull or underfull boxes, 0 undefined references and no warnings apart from the banner of the `infwarerr` package.
- The PDF has 30 pages and 634 872 bytes. Its Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- A rebuild pinned to the working-tree PDF's creation time (`SOURCE_DATE_EPOCH=1796808462`) gives md5
  b8f7bdd5304e0afbe248123f92ee0376. This is identical to the working-tree `main.pdf`, so that PDF matches da449156.
- Lines 6 and 50 (pdfauthor, `\author`) and the required closing line (l. 1203) are unchanged. `main.tex` contains no "@", and the
  only company names are in that line.

## Optional suggestions (not required)

- **l. 1171.** "Clusters of size $s\asymp\sqrt n$ …" leaves the number of clusters implicit. If "size" means "at most s", the
  density condition is not implied. Writing "Sums of $k\asymp\sqrt n$ clusters of size $s\asymp\sqrt n$ …", as Remark 9.11(a)
  does, would make it explicit.
- **l. 960.** Lemma 2.2 is a Turán-type lemma; the Nikolskii-type bound is a consequence of it, as in the proof of Lemma 8.4. So
  "the Nikolskii-type bound obtained from Lemma~\ref{lem:NT}" would be slightly more precise than "… of Lemma~\ref{lem:NT}".
