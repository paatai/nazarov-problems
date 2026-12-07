# Revisions — paper/polygon-lebesgue

Response to `AUDIT_paper_1.md` (R1–R3, O1–O5) and `AUDIT_paper_2.md` (R1–R3, O1–O6). Both audits returned PASS WITH MINOR
REVISIONS and found no mathematical error. "Old l." refers to the audited `main.tex`; "new l." refers to the revised one. Every change
replaces one line by one line, so old and new line numbers coincide.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `53a871c29da705fddd0ffb13862d63a1`, 945 | `5b7a63464e81863e5b5f6cfe1c710917`, 20 pp. |
| revised | `ae06bf845126a6ab1e3795cef2f94808`, 945 | `2f104c7ef3a65bba199bdbfbb67e5f94`, 20 pp. |

- Three pdflatex passes, in a scratch directory under /tmp, give no warnings, no overfull or underfull boxes and no undefined
  references or citations. The only hit of a case-insensitive search of `main.log` for warning/undefined/overfull/underfull is the
  package name `infwarerr`.
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- No auxiliary files in the repository: only `main.pdf` was copied back from the scratch directory.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is no
  XMP stream; all 29 fonts are embedded. The `\hypersetup` line (l. 5) and the author line
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 36) are unchanged.
- The acknowledgment line is unchanged and is still the last line before the bibliography (l. 918 in both versions). A search of
  `main.tex` and of the PDF text finds no other mention of companies, AI labs or agents.
- The only changed statement is the hypothesis of Lemma 7.5 (audit 2, R1). The other changes are one clause each in the proofs of
  Lemmas 4.3 and 7.5, the wording of Remark 5.2, one convention in §6.1, citations, and comments in §1, §6, §7 and §9. The numbering
  of theorems, equations and tables is unchanged, the page count is unchanged, and `code/` is unchanged. No new unconditional
  mathematical claim was added.
- Source of [NP]: `kkr.tex` was fetched again into /tmp from the archive URL of the task. It redirects to the snapshot
  20230322041041 cited in the paper; the file has 1573 lines and md5 `cb6810181e5f0008c6c37b22b01bcee4`, the copy used by both
  audits. Line numbers of `kkr.tex` below are line numbers of this file (`awk` NR).

## Audit 1

**R1 (old l. 723, new l. 723; the same point as audit 2, R2).**
- Source check: §3 of `kkr.tex` begins at line 735.
  - Item 1) is proved at lines 739–781: the infinite expansion Σ φ̂(k) D_λ(t + kα), ending with "proving (1)." at line 781.
  - The upper bound in item 2) is proved at lines 785–807 ("proving a half of (2)" at line 807).
  - Item 5) is proved at lines 811–834 ("proving (5)." at line 834).
- "these are proved in \cite[\S3, lines 785--834]{NP}." becomes "these are proved in \cite[\S3]{NP}: item 1) in lines 739--781,
  the upper bound in item 2) in lines 785--807 and item 5) in lines 811--834."
- This is the per-item form of audit 2. It covers audit 1's range 739–834 and says which lines prove which item. "The upper bound
  in item 2)" is how the same sentence describes Lemma 7.4(i), and it matches NP's "a half of (2)".

**R2 (old l. 791, new l. 791; merged with audit 2, R3).**
- Source check (`kkr.tex`, §6):
  - the decomposition is at lines 1210–1244, with remainder "small terms" (lines 1236 and 1243);
  - the separation of D̃_{W,λ} from the boundary sums is asserted at lines 1256–1257;
  - the separation of sides with different slopes is at lines 1257–1265 (property (5) and the shear inequality, 1258–1265);
  - the formula at lines 1269–1279 is L_λ = ∬|D̃_{W,λ}| + Σ_α ∬|Σ_{Γ: α_Γ = α} ε(Γ) e^{2πiν_Γλs} Σ_{a_Γλ ≤ m ≤ b_Γλ}
    {αm + λν_Γ} e^{2πim(t+αs)}| + o(log²λ). So the boundary sums are already split into groups of parallel sides.
- The sentence "Corollary~\ref{cor:star-all} is the formula of \cite[\S6, lines 1269--1279]{NP}, where the remainder is
  $o(\log^2\lambda)$." is replaced by a paragraph that says:
  - Corollary 7.8 is the first step towards the formula of [NP]: it makes precise the separation of D̃_λ from the boundary sums
    asserted at lines 1256–1257;
  - what it adds to [NP] is a complete proof of this step, for every polygon and every real λ ≥ 3, with the same remainder
    O_W(log λ log log λ) as in (*). In [NP, §6] the remainder of the decomposition is described as "small terms", and the formula
    has the remainder o(log²λ);
  - Corollary 7.8 does not separate the sides of different slopes, whereas the formula of [NP] does. Up to O_W(log λ), its second
    term is Σ_α ∬_Q|Σ_{Γ: α_Γ = α} ε_Γ B_Γ|. The separation rests on the argument sketched at lines 1257–1265;
  - if no two sides are parallel, this term is Σ_Γ ‖β_Γ‖₁ + O_W(log λ). With Lemmas 6.5 and 7.5(ii), the formula of [NP] then
    becomes the first formula of Theorem 7.9 with o(log²λ) in place of O(log^{3/2}λ), and the proof of Theorem 7.9 carries out the
    argument of [NP] in this case (Lemmas 7.4–7.7).
- This combines the two suggested texts: audit 1's "makes precise the separation … in addition splits the second term" and audit
  2's "first step … which Lemmas 7.4–7.7 carry out … together with [NP, §0, item 2)]".
  - In place of [NP, §0, item 2)] the paragraph cites Lemma 6.5, which proves it, and it adds Lemma 7.5(ii), which is needed to
    drop the sides of rational slope.
  - The line ranges are audit 1's: 1256–1257 for the separation of D̃_λ and 1257–1265 for the slopes. Audit 2's 1255–1265 starts
    at a blank line.
- Checked:
  - NP's second term equals Σ_α ∬_Q|Σ_{Γ: α_Γ = α} ε_Γ B_Γ| up to O_W(log λ). For each side, the closed range adds at most two terms
    of modulus less than 1. The identity {x} = ψ(x) + 1/2 adds (1/2) e(λν_Γ s) Σ_{m ∈ (λa_Γ, λb_Γ)} e(m(t + α_Γ s)), whose L¹ norm on
    Q is at most (1/2)(1 + log(J + 1)).
  - NP's ε(Γ) is +1 when W and the trapezoid T(Γ) below Γ lie on the same side of Γ, that is, when W lies below Γ. This is our ε_Γ.

**R3 (old l. 905, new l. 905, after Question 9.3).**
- Source check: part II of Proposition 2 (lines 1521–1532) states
  L_λ = ∬|D̃_λ| + Σ_j 𝓜_{α_j} I′_λ(α_j) + o(log²λ), where
  I′_λ(α_j) = 𝓜_{α_j}^{−1} ∬|Σ_{Γ: α_Γ = α_j} ε(Γ) e^{2πiν_Γλs} Σ_{a_Γλ ≤ m ≤ b_Γλ} {αm + λν_Γ} e^{2πimt}| dt ds. These quantities
  "satisfy (1)-(4) and two-dimentional analog of (5)".
- The last sentence "In general one would need a version of item 4) of \cite{NP} for the sums $f_{\alpha,\theta,N}$, uniform in
  $\theta$, and control of several slopes of exponent greater than $2$." is replaced by:
  - part II of [NP, §6, Proposition 2] (lines 1521–1532) asserts that certain quantities I′_λ(α_j) attached to the slopes α_j of W
    satisfy items 1)–4) of the main proposition of [NP] and a two-dimensional analogue of item 5);
  - if no two sides are parallel, then 𝓜_{α_Γ} = 4/π, and the quantity attached to the slope of a non-vertical side Γ is
    I′_λ(α_Γ) = (π/4)‖Σ_{λa_Γ ≤ m ≤ λb_Γ} {α_Γm + λν_Γ} e(m·)‖₁ = (π/4)‖β_Γ‖₁ + O_W(log λ);
  - granting item 4) for I′_λ, the answer is yes whenever exactly one side Γ₁ of W has an irrational slope α with μ(α) > 2 and all
    other irrational slopes have exponent 2. As in Remark 7.10, Theorem 7.9 gives
    L_λ(W)/log²λ = (2/π³)(s + s′ − 1) + (4/π) I′_λ(α)/log²λ + o(1), and by item 4) for I′_λ the last quotient has no limit;
  - "We state this only conditionally, since the proof in \cite[\S6]{NP} is an outline.";
  - the remaining text keeps the original requirement, a version of item 4) of [NP] for the sums f_{α,θ,N}, uniform in θ. For
    several slopes of exponent greater than 2 it says what would be needed in addition: to rule out that the oscillations of their
    contributions cancel. The original wording was "control of several slopes"; audit 1's suggestion, "control of their
    interaction", was not used because Lemma 7.7 shows that sides of distinct slopes do not interact in L¹.
- No unconditional claim is added. The only unconditional statement is the evaluation of NP's I′_λ for a single side, which is
  elementary: 𝓜 is the mean of |e((b_Γ − a_Γ)t) − 1| = 2|sin π(b_Γ − a_Γ)t|, which is 4/π, and replacing {·} by ψ and the closed
  range by the open one costs O_W(log λ), as in R2.
- Audit 1 also lists the case in which the other slopes are rational ("NP's Proposition 2 alone"). It is included: the condition on
  the other irrational slopes is then vacuous.
- New l. 913 (discussion of Question 9.4), to avoid citing part II twice with different wording: "In part II of
  \cite[\S6, Proposition~2]{NP} (lines 1521--1532) the contribution of each group of parallel sides is described by quantities that
  satisfy analogues of items 1)--5), but their asymptotics is not determined there." becomes "In part II of
  \cite[\S6, Proposition~2]{NP} the contribution of each group of parallel sides is described by the quantities
  $I'_\lambda(\alpha_j)$ recalled after Question~\ref{q:converse}, but their asymptotics is not determined there."

**Optional suggestions.**
- O1 (old l. 70, new l. 70): applied.
  - The arXiv source of [KL18] (lines 195–199) says: "it follows from the result of Skopina [Sk] (see also [NP], [P2]) that …".
  - "is derived in \cite[\S1]{KL18} from a result of Skopina \cite{Sk}" becomes "is stated in \cite[\S1]{KL18} as a consequence of
    a result of Skopina \cite{Sk}".
- O2 (old l. 915, new l. 915): applied.
  - In the arXiv source of [KLi21] (lines 337–338), the term is
    2π∫_{−π}^{π}|Σ_{0 ≤ k ≤ n₁}{n₂(1 − k/n₁)} e^{ikx}| dx. With x = 2πt and {n₂(1 − k/n₁)} = {αk + θ}, this is 4π²‖f_{α,θ,N}‖₁.
  - "is, in our normalization and up to the factor $4\pi^2$, the norm of $f_{\alpha,\theta,N}$ with …" becomes "equals
    $4\pi^2\|f_{\alpha,\theta,N}\|_1$ with …; the factor $4\pi^2$ comes from their normalization of the $L^1$ norms
    (\S\ref{sec:intro-sawtooth}), so in our normalization this term is $\|f_{\alpha,\theta,N}\|_1$".
- O3 (Remark 5.2, old l. 476, new l. 476): applied.
  - Added: "For large $n$ in it, $q_n<q_n^{1+\eps}\le a_{n+1}q_n<q_{n+1}$, so Theorem~\ref{thm:main} applies with the same $n$ at
    $\lambda=q_n$ and at $\lambda=q_n^{1+\eps}$".
  - "is close to $2/\pi^3$ at $\lambda=q_n$ and at most …$+o(1)$ at $\lambda=q_n^{1+\eps}$" becomes "equals $\frac2{\pi^3}+o(1)$
    at $\lambda=q_n$ and …$+o(1)$ at $\lambda=q_n^{1+\eps}$".
  - Check: a_{n+1} ≥ q_n^ε and q_{n+1} = a_{n+1}q_n + q_{n−1} > a_{n+1}q_n; for large n, q_n ≥ 2 and λ ≥ 8. At λ = q_n^{1+ε} the
    main term is (2/π³)(1 + 2ε)log²q_n = (2/π³)(1 − (ε/(1 + ε))²)log²λ. The error is o(log²λ) because Theorem 1.3 involves A_n
    and not a_{n+1}. Both audits derived this value (audit 1, D6; audit 2, Part 1).
- O4 (Theorem 6.7, l. 634): applied, as a convention where the boundary sums are defined.
  - Old l. 495, new l. 495, adds "In sums such as $\sum_\Gamma\eps_\Gamma B_\Gamma$ and $\sum_\Gamma\|\beta_\Gamma\|_1$ the index
    $\Gamma$ runs over the non-vertical sides."
  - This covers M_λ and the display of Theorem 6.7, and also Proposition 6.8, Corollary 7.8 and Theorem 7.9. Theorem 6.7 itself is
    unchanged.
- O5 (a numerical companion of Proposition 6.4 in `code/`): not applied.
  - The numerics of the paper are evidence only, and no proof uses them.
  - Audit 1 blind-checked Proposition 6.4 for general polygons as VALID (D2); its numerical cross-check N1 is recorded in
    `AUDIT_paper_1.md`.
  - A new script and new numbers in §8 would be unaudited material at the confirmation stage.

## Audit 2

**R1 (Lemma 7.5, old l. 737, new l. 737).**
- "$\lambda\ge5/(b_\Gamma-a_\Gamma)$" becomes "$\lambda\ge\max\bigl(3,5/(b_\Gamma-a_\Gamma)\bigr)$".
- In the proof (old l. 745, new l. 745), "in particular $J\ge3$ and $\log J=\log\lambda+O_W(1)$." becomes "…, where
  $\log\lambda>1$ since $\lambda\ge3$." The rest of the proof is unchanged.
  - Since log λ > 1, the additive constants in (i)–(iii) are absorbed.
  - log J ≤ log λ + log(b_Γ − a_Γ), and log J ≥ log λ + log(3(b_Γ − a_Γ)/5) because J ≥ λ(b_Γ − a_Γ) − 2 ≥ (3/5)λ(b_Γ − a_Γ).
  - (iii) holds as stated: e^{−√log J} ≤ C_W e^{−√log λ}.
- Every use of the lemma satisfies the new hypothesis (`grep lem:boundary-sums`):
  - Proof of Corollary 7.8 (l. 788): Lemma 7.5(i) is used "for large λ", that is, for λ ≥ max_Γ max(3, 5/(b_Γ − a_Γ)). Below this,
    for λ ≥ 3, M_λ ≤ Σ_Γ (λ(b_Γ − a_Γ) + 1)/2 is bounded, and log λ log log λ ≥ log 3 · log log 3 > 0.
  - The forward reference in §6 (l. 644; see O1 below) refers to the same bound.
  - Proof of Theorem 7.9 (l. 802–810): "We may assume that λ is large", and the second assertion is asymptotic as λ → ∞.
  - Remark 7.10 (l. 818): J(λ) is the counting function defined in the lemma, and the lemma is applied at λ_n, λ′_n → ∞.
  - There is no other use.

**R2 (l. 723; audit 2 cites l. 722).** The same point as audit 1, R1; see there. The per-item wording suggested here is the one used.

**R3 (l. 791 and l. 136).**
- l. 791: see audit 1, R2.
- Old l. 136, new l. 136: "…attached to the side $\Gamma$, as in \cite[\S6]{NP}; Theorem~\ref{thm:shifted} below evaluates …"
  becomes "…attached to the side $\Gamma$, as in \cite[\S6]{NP}. With $o(\log^2\lambda)$ in place of $O(\log^{3/2}\lambda)$, this
  formula is, in substance, what the formula of \cite[\S6, lines 1269--1279]{NP} gives for polygons without parallel sides (see the
  discussion after Corollary~\ref{cor:star-all}); Theorem~\ref{thm:shifted} below evaluates …".
  - This is audit 2's text, rephrased, with a pointer to the precise statement after Corollary 7.8.
- The novelty sentence (l. 143) is unchanged. It does not claim Theorem 7.9. Theorem 1.6 remains claimed because it needs the
  asymptotics of the slope contributions, which [NP] leave open and Theorem 7.3 provides.

**Optional suggestions.**
- O1 (old l. 644, new l. 644; audit 2 cites l. 646): applied.
  - "(Corollary~\ref{cor:star-all})" becomes "(Lemma~\ref{lem:boundary-sums}(i) and the proof of Corollary~\ref{cor:star-all})".
  - Lemma 7.5(i) proves the bound for large λ, and the proof of Corollary 7.8 extends it to every λ ≥ 3.
- O2 (proof of Lemma 7.2, l. 697–698: at most one of P₊ and P₋ is nonempty): not applied.
  - The remark is correct: P₊ ≠ ∅ forces γ > 0, and P₋ ≠ ∅ forces γ < 0.
  - It only improves the constant 4 to 3, and nothing uses the constant. The proof as written is correct.
- O3 (proof of Lemma 4.3, old l. 367, new l. 367): applied. The last sentence now ends "…$\le\frac{27.1}cJ_1^3$, and the factor
  $2$ from the symmetry gives $\Sigma_2\le\frac{54.2}cJ_1^3\le\frac{55}cJ_1^3$."
- O4 (title of the printed translation of [NP], l. 935): not applied.
  - We could not consult the printed translation, and its title is known here only from secondary records. zbMATH (Zbl
    0859.42011) gives "On the behavior of the Lebesgue constants for two-dimensional Fourier sums over polygones", with a
    misspelling. A citing paper gives the same title, spelled "polygons".
  - The entry keeps the title of `kkr.tex`, the file from which all quotations are taken. §1.4 already says that the printed
    translation was not compared.
- O5 (line ranges of the outline of [NP, §6] at l. 140/141 and l. 669): applied.
  - Old l. 141, new l. 141: "\cite[\S6, lines 1206--1290]{NP}" becomes "\cite[\S6, lines 1246--1279]{NP}", the range used at
    l. 669. It covers the inhomogeneous sums (1246–1252), the separation (1256–1265) and the formula (1269–1279).
  - The decomposition keeps its own citation, [NP, §6, lines 1210–1245], at l. 544.
- O6 (§8, a numerical illustration of Theorem 1.6): not applied, for the reason given under audit 1, O5. Audit 2's own experiment
  (a triangle with three quadratic-irrational slopes, λ ≤ 6400) is recorded in `AUDIT_paper_2.md`, Part 5.

## Files
- Changed: `main.tex` (lines 70, 136, 141, 367, 476, 495, 644, 723, 737, 745, 791, 905, 913, 915); `main.pdf` (recompiled);
  `STATUS.md` (version, page count, the Lemma 7.5 row, the verdicts on the statements beyond the verified list, the Status section,
  and one line appended to the Audits log). New: `REVISIONS.md`. `code/` is unchanged.
- Kept in /tmp only: `kkr.tex`, the arXiv sources of [KL18] and [KLi21], the zbMATH record and the build directory.
- Repository note: commits 09622ce and 897c78a, made for other targets, already contain `main.tex` of this revision; 897c78a
  contains the final version (md5 `ae06bf84…`). `main.pdf`, `REVISIONS.md` and `STATUS.md` are not yet committed.
