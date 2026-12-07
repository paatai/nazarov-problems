# Revisions — paper/green-potential

Reviser's report on the two paper audits `AUDIT_paper_1.md` and `AUDIT_paper_2.md`. Both audited `main.tex` md5 383f2998…, `main.pdf`
md5 d8672b88… (18 pp.) and gave the verdict PASS WITH MINOR REVISIONS, with no mathematical error found. The audit reports were not edited.
Every wording about the source was checked against `data/src/P011/main.tex` (cited below as "source l. N").

| File | old md5 | new md5 |
|---|---|---|
| `main.tex` | 383f2998ae9acf7055572f369b8f9257 | a4c64725207ee0f67f8387c6a9cbc71e |
| `main.pdf` | d8672b881952f4331906b05aed772bfd (18 pp.) | 69db8f08bf549512e0018b2c69854ac8 (19 pp.) |
| `code/check_constants.py`, `code/check_constants.txt` | unchanged | unchanged |

Line numbers refer to `main.tex`. Up to old l. 845 the old and new numbers coincide. After that, new = old + 8, because of the new
Remark 7.6 (new ll. 846–852 plus one blank line). All other changes replace text inside a line, and each paragraph is one source line.
The theorem, equation and section numbering is unchanged: all 60 labels have the same numbers as before, checked on the `.aux` files of
both builds. The only new label is `rem:Ebelow` = Remark 7.6.

## Required changes

### Audit 1 R1: (R3) is not contained in (R2)
- **Old l. 111 → new l. 111.** The old sentence was "Clearly (R4) is contained in (R3) and in (R5), and (R3) and (R5) are contained in
  (R2)." The new text is: "Clearly (R4) is contained in (R3) and in (R5), and (R5) is contained in (R2). In (R3) the weight $w$ is positive
  almost everywhere, while no condition is imposed on $v$."
- **Option chosen: reword, keeping the definition of (R3) unchanged** (the auditor's first option). Reasons:
  - (R3) = "$w^{-1}\in L^1$" is the natural class for its stated purpose. Trigonometric polynomials and continuous functions lie in
    $L^2(w^{-1})$, so boundedness on them is the same as boundedness on $L^2(w^{-1})$. This purpose involves only $w$.
  - Adding "$v>0$ a.e." would add a condition unrelated to that purpose.
- **Check of every use of (R2)/(R3) after the change.**
  - New l. 107 (definition of (R3)) concerns only $w$. Correct.
  - Table (ll. 140–148), Theorem C row: (R1)–(R3) and (R5) yes, (R4) no. Here $w\ge c_1$, so $w^{-1}\in L^\infty\subset L^1$; and
    $v>0$ except at $t=1$, which gives (R2). Correct.
  - Table, Theorem D row: no for (R2)–(R5). The weight $w$ vanishes on a set of positive measure (Theorem D, l. 131). So (R2) and (R5)
    fail, $w^{-1}\notin L^1$ makes (R3) fail (as the new sentence says, $w>0$ a.e. in (R3)), and (R4) ⊂ (R3) makes (R4) fail. Correct.
  - Summary (l. 151): "(8.2), (8.3), (8.5), (8.6) are not necessary in (R1)–(R3) and (R5)" holds by the Theorem C pair. "We do not
    know whether (8.4) is necessary in (R2)–(R5)" does not use the inclusion, and the definition of (R3) is unchanged. Correct.
  - Remark 5.5 (l. 533): $w\ge c_1$ gives (R3), and together with $v>0$ off $t=1$ it gives (R2). Correct.
  - Problem 8.3 (old l. 891 → new l. 899): "The same question in the classes (R3), (R4) and (R5)". Since (R3) is not contained in (R2),
    the (R3) question is not a special case of the (R2) question, and the problem does not say that it is. Correct as written.
  - Old ll. 848 and 888 (new ll. 856 and 896), and the new Remark 7.6 (new l. 847), mention only (R4). Unaffected.

### Audit 1 R2 = audit 2 R1: attribution of the $M_v^{1/2}\cdot M_w^{1/2}$ formulation, and test functions (merged)
- **What the source says.**
  - Introduction, for $T_\sigma$ ("uniform boundedness"): source ll. 232–239 and 245–247, display (0.4) at l. 280, Theorem 0.1 at
    l. 291, and Theorem 0.2 at l. 332.
  - Introduction, for $T_0$: Theorem 0.2(4), source ll. 348–350: "$T_0$ is bounded from $L^2(w^{-1})$ to $L^2(v)$, or, equivalently,
    the operator $M_v^{1/2}T_0M_w^{1/2}$ is bounded in $L^2$".
  - The form $M_v^{1/2}\cdot M_w^{1/2}$ is therefore used for the Haar multipliers $T_\sigma$ **and** for the positive operator $T_0$.
    Both audits mention only $T_\sigma$, so the merged text names both operators.
  - §8 never writes $M_v$ or $M_w$ (grep). It defines $H$ "first on trigonometric polynomials" (source l. 1971–1972), uses
    "$H$ … from $L^2(w^{-1})$ to $L^2(v)$" (source l. 2013, 2083, 2109), and the proof of Theorem 8.2 takes "continuous real valued
    functions" (source l. 2120).
- **Old l. 103 → new l. 103.** The old sentence was "In their introduction Nazarov, Treil and Volberg formulate the two-weight problem as
  the boundedness on $L^2$ of $M_v^{1/2}HM_w^{1/2}$ …; this makes sense for weights that vanish on sets of positive measure." The new
  text is: "In their introduction Nazarov, Treil and Volberg note that the boundedness of their dyadic operators $T$ (the Haar multipliers
  $T_\sigma$, uniformly in $\sigma$, and the positive operator $T_0$) from $L^2(w^{-1})$ to $L^2(v)$ is equivalent to the boundedness on
  $L^2$ of $M_v^{1/2}TM_w^{1/2}$, where $M_u$ is multiplication by $u$. In Section 8 they consider, in the same notation, the boundedness
  of $H$ from $L^2(w^{-1})$ to $L^2(v)$. For $H$ the formulation of their introduction becomes the boundedness of $M_v^{1/2}HM_w^{1/2}$
  on $L^2$, which makes sense for weights that vanish on sets of positive measure." The next sentence ("Their proof of Theorem 8.2 works
  with continuous test functions") is kept.
  - The text says, as audit 1 requires, that NTV97 state the form for their dyadic operators and not for $H$.
  - It also contains audit 2's points: "same notation in Section 8"; the $H$-version is our transcription; it makes sense for vanishing
    weights.
- **Old l. 107 → new l. 107 ((R3)).** "boundedness on trigonometric polynomials, which is the literal setting of [NTV97], is the same
  as" became "boundedness on trigonometric polynomials, on which $H$ is first defined in [NTV97, Section 8], or on continuous functions,
  which are the test functions in the proof of [NTV97, Theorem 8.2], is the same as".
  - This is audit 2's text, plus the true fact (source l. 1972) that §8 first defines $H$ on trigonometric polynomials.
  - The equivalence follows from Lemma 2.5: continuous functions contain the trigonometric polynomials, so they are dense in
    $L^2(w^{-1})$, and they lie in $L^2(w^{-1})$ because $w^{-1}\in L^1$.
- **Old l. 231 → new l. 231.** "which is the formulation of [NTV97]." became "the formulation used in the introduction of [NTV97] for their
  dyadic operators (Section 1.2)." This is audit 1's text, with "dyadic model operators" shortened to "dyadic operators", the term used
  at l. 103. It covers audit 2's "(there for Haar multipliers)" and $T_0$.
- **Consequential change, old l. 533 → new l. 533 (last sentence of Remark 5.5).** It contained the same phrase "which is the literal
  setting of [NTV97]", which neither audit listed. It now reads: "Since $w^{-1}\in L^\infty$, trigonometric polynomials and continuous
  functions belong to $L^2(w^{-1})$, so $H$ is bounded on them; this is the setting of [NTV97, Section 8] described in (R3)."

### Audit 2 R2: "same paragraph" → "preceding paragraph"
- **Old l. 100 → new l. 100.** The text now reads "which they recall in the preceding paragraph". Checked: Zheng's condition, Sarason's
  question, Nazarov's counterexample and [TVZ] are in the paragraph at source ll. 2009–2022. "Those found before" is at source l. 2026,
  in the next paragraph.

## Optional suggestions

### Audit 1
- **O1 (Prop. 4.2: 1 + 2/d → 2/d): applied.** Old ll. 355, 359 → new ll. 355, 359. This is a strengthening; see the flagged section
  below.
- **O2 (Prop. 4.3(c): $Q^3$ → $Q^{5/2}$ with $\varrho=1/w$): declined.** The exponent plays no role. Also, the $\varrho=v$,
  $(vw)^{-1/2}$ form of the proof of (c) is reused verbatim in Prop. 4.4 ("Conclude as in the proof of Proposition 4.3(c)") and
  announced at l. 408.
- **O3 (Remark 5.5: reasons for $\log w,\log v\in L^1$): applied.** Old l. 533 → new l. 533 adds ", because $\log c_1\le\log w\le w$,
  $v\le1$ and $\int_\T\log v\,dm=-2\log2$".
  - Check: $\int\log|1-t|\,dm=0$, so $\int\log v\,dm=-\log4$.
  - Numerically, the midpoint rule with $4\cdot10^6$ nodes gives $-1.3862940$, against $-2\log2=-1.3862944$.
- **O4 (tags (8.1)–(8.6) next to Lemma 8.1, Corollary 8.2, Problems 8.3, 8.4): applied** as one sentence in §1.1. Old l. 94 → new
  l. 94: "The tags (8.1)–(8.6) always denote the conditions above; they are unrelated to Lemma 8.1, Corollary 8.2 and Problems 8.3 and
  8.4 in Section 8 of the present paper." The numbering was left unchanged, so that the cross-references in `STATUS.md` and in both
  audits stay valid.
- **O5 (name the arXiv versions of [LSSU], [LSUT]): applied**, after checking the versions.
  - Change: old l. 918 → new l. 926 reads "arXiv:1201.4319v11. Theorem numbers refer to this arXiv version". Old l. 921 → new l. 929
    reads "arXiv:1001.4043v7. …".
  - Checked on the arXiv abstract pages: v11 (1 Mar 2014, "Final Version. To appear in Duke") and v7 (17 Mar 2011) are the latest versions.
  - Checked in the e-print sources of exactly these versions, downloaded to `/tmp` only:
    - LSSU v11: theorems share the equation counter, numbered within sections. In §1 the first display is unnumbered, then come (1.1) and
      (1.2) (`e:Poisson`). `t:main` is Theorem 1.3, with hypotheses and conclusion as in the paper's Theorem 6.3, and the sufficiency proof
      is split with Part II.
    - LSUT v7: the counter is shared in the same way. The tenth `\section` is "A Counterexample to the Pivotal Conditions", and
      `t.example` is its first numbered item, so it is Theorem 10.1. There σ = Σ s_j^k δ at the zeros of Hω, with s_j^k = (1/3)^k(2/3)^k,
      as in the paper.
- **O6 (abstract: scope in the same sentence): applied**, merged with audit 2's O6. Old l. 46 → new l. 46: "… and that none of the
  other conditions is, the condition on $H_0$ for weights that may vanish on sets of positive measure."
  - Audit 1's "the last one" was replaced by "the condition on $H_0$", which is unambiguous.
  - "Weights that may vanish" is class (R1), in words, since the classes are defined only in §1.2.

### Audit 2
- **O1 (proof of Theorem E: state $\|\widehat W_N\|_1\|\widehat V_N\|_1\le\frac95 64^{-N}<1$): applied.** Old l. 843 → new l. 843.
- **O2 (Lemma 7.1(a): reason for boundedness): applied.** Old l. 693 → new l. 693 adds "Consequently $W_N\le1/(2\eps_N)$, as
  $s_z\le1$, and $V_N\le1/(2\eps_N)$, as $\omega(\R)=1$." This uses the disjointness of the $J_z$, proved in the preceding sentence.
- **O3 (Jacobian in the copy bound): applied.** Old l. 723 → new l. 723.
  - The audit calls this display (7.3); it is printed as (7.2), `eq:copybound`, while (7.3) is `eq:gradP`.
  - New text: "The substitution $y=T_n(t)$, with Jacobian $8^{-n}$, gives $\Hl(\varphi\widehat W_n)(T_nx)=\Hl((\varphi\circ T_n)W_n)(x)$,
    $\|\Hl(\varphi\widehat W_n)\|^2_{L^2(\widehat V_n)}=8^{-n}\|\Hl((\varphi\circ T_n)W_n)\|^2_{L^2(V_n)}$ and
    $\|\varphi\|^2_{L^2(\widehat W_n)}=8^{-n}\|\varphi\circ T_n\|^2_{L^2(W_n)}$".
  - Both identities were rederived. They follow from $dy=8^{-n}dx$, $\widehat V_n(T_nx)=V_n(x)$ and $\widehat W_n(T_nx)=W_n(x)$. They
    also use the fact that the affine map $T_n(x)=2^{-n}+8^{-n}x$ takes the truncation at $(\epsilon,\delta)$ to the truncation at
    $(8^{-n}\epsilon,8^{-n}\delta)$.
- **O4 ((G2): "at most two" → "at most one"): declined.** It halves $C_\sigma$, but only the finiteness of $C_\sigma$ matters, and the
  auditor calls the current text harmless. The change would alter a verified constant in (G2) and in $C'$ of Prop. 6.4.
- **O5 ("Lacey, Sawyer, Shen, Uriarte-Tuero and Lacey"): applied.** Old l. 46 → new l. 46 (abstract): "of Lacey, Sawyer, Shen and
  Uriarte-Tuero, completed by Lacey". Old l. 156 → new l. 156: "of Lacey, Sawyer, Shen and Uriarte-Tuero [LSSU], completed by Lacey
  [L]". Old l. 612 → new l. 612: "We use the following theorem of Lacey, Sawyer, Shen and Uriarte-Tuero, completed by Lacey." This is
  consistent with l. 622 and with LSSU v11 ("the analysis of the 'local' problem being carried out in part II").
- **O6 (abstract scope): applied**, merged with audit 1's O6; see above.
- **O7 (Theorem E for weights bounded above and below): applied** as the new Remark 7.6 (new ll. 846–852), plus one clause in §1.3 (old
  l. 138 → new l. 138). Theorem E itself is unchanged. This is a strengthening; see the flagged section below.

## Changes that strengthen a statement (both auditors: please re-check)

### S1. Proposition 4.2: $\|H\|\le\frac2d\|w\|_{L^1}^{1/2}\|v\|_{L^1}^{1/2}$ (was $1+\frac2d$)
Source of the suggestion: audit 1, O1 and Part I, B2. Location: new ll. 355 (statement) and 359 (proof).

Argument, verified completely:
- $Hf=\tilde f-i\hat f(0)$ with $\tilde f(e^{i\theta})=\frac1{2\pi}\,\mathrm{p.v.}\int f(e^{i\tau})\cot\frac{\theta-\tau}2\,d\tau$ and
  $\hat f(0)=\frac1{2\pi}\int f(e^{i\tau})\,d\tau$.
- For $e^{i\theta}\in J$ the function $f$ vanishes near $e^{i\theta}$, since $\operatorname{dist}(I,J)>0$. So
  $Hf(e^{i\theta})=\frac1{2\pi}\int f(e^{i\tau})(\cot\alpha-i)\,d\tau$ with $\alpha=\frac{\theta-\tau}2$, without principal value.
- Since $\cot\alpha$ is real, $|\cot\alpha-i|^2=\cot^2\alpha+1=\sin^{-2}\alpha$. Also $2|\sin\alpha|=|e^{i\theta}-e^{i\tau}|\ge d$.
- Hence $|Hf|\le\frac2d\|f\|_{L^1}$ on $J$, and by (2.2)
  $\|Hf\|_{L^2(v)}^2\le\frac4{d^2}\|v\|_{L^1}\|w\|_{L^1}\|f\|^2_{L^2(w^{-1})}$.
- The identity $|\cot\alpha-i|=1/|\sin\alpha|$ was also checked numerically in `/tmp` (grid on $(0,\pi)$, error $2\cdot10^{-13}$).
- Nothing else in the paper uses the constant; §8 uses Prop. 4.2 only qualitatively.

### S2. Remark 7.6 (new): Theorem E also holds for weights bounded below by positive constants, with $B+1$ in place of $B$
Source: audit 2, O7. Location: new ll. 846–852. The clause added at new l. 138 is "; by Remark 7.6, this remains true for weights that
are, in addition, bounded below by positive constants". The remark also says that, in particular, the constants in (8.2)–(8.4) are not
controlled by $\|H\|$ in the class (R4) (compare Problem 8.4). That is immediate, since weights bounded above and below are in (R4).

Argument, verified completely. Let $w,v$ be bounded weights and $\eps>0$.
- **Norm of $H$.** For $f\in L^2((w+\eps)^{-1})$ put $f_1=fw/(w+\eps)$ and $f_2=f\eps/(w+\eps)$.
  - $\int|f_1|^2/w=\int|f|^2w/(w+\eps)^2\le\int|f|^2/(w+\eps)$, and $f_1=0$ where $w=0$, so $f_1\in L^2(w^{-1})$.
  - $\int|f_2|^2/\eps=\int|f|^2\eps/(w+\eps)^2\le\int|f|^2/(w+\eps)$.
  - Both $f_j$ are in $L^2$, and $H$ is unitary there, so $\|Hf_j\|^2_{L^2(v+\eps)}=\|Hf_j\|^2_{L^2(v)}+\eps\|f_j\|_2^2$.
  - With $\|f_1\|_2^2\le\|w\|_\infty\|f_1\|^2_{L^2(w^{-1})}$, $\|Hf_2\|^2_{L^2(v)}\le\|v\|_\infty\|f_2\|_2^2$ and
    $\|f_2\|_2^2=\eps\|f_2\|^2_{L^2(\eps^{-1})}$, the triangle inequality gives
    $\|H\|_\eps\le(\|H\|^2+\eps\|w\|_\infty)^{1/2}+(\eps(\|v\|_\infty+\eps))^{1/2}\to\|H\|$ as $\eps\to0$.
  - This is the four-pair splitting of §8, with constant $U=\eps$; the cross pairs are trivial because the weights are bounded.
- **(8.2) and (8.3).** The Poisson extension of $w+\eps$ is $w(z)+\eps$, with derivative $w'$, and similarly for $v$.
  - Hence $C_{8.2}(\eps)\ge G(|v'|^2(w+\eps))(z)/(v(z)+\eps)\ge G(|v'|^2w)(z)/(v(z)+\eps)\to G(|v'|^2w)(z)/v(z)$ for each $z$.
  - So $\liminf_{\eps\to0}C_{8.2}(\eps)\ge\sup_zG(|v'|^2w)/v=C_{8.2}$. The same argument applies to (8.3).
- **$\|H_0\|$.**
  - Every admissible $f$ for $(w,v)$ (so $f\ge0$, $\|f\|_{L^2(w^{-1})}\le1$, and $f=0$ a.e. on $\{w=0\}$) satisfies
    $\|f\|_{L^2((w+\eps)^{-1})}\le\|f\|_{L^2(w^{-1})}$, and likewise for $g$.
  - The density $fg\,\frac{|w'|}{w+\eps}\frac{|v'|}{v+\eps}(1-|z|)$ increases to $fg\,\frac{|w'|}{w}\frac{|v'|}{v}(1-|z|)$ as
    $\eps\downarrow0$, since $w(z),v(z)>0$ on $\D$.
  - By monotone convergence, $\liminf_{\eps\to0}\|H_0\|_\eps\ge\|H_0\|$.
- **Conclusion.** Given $C$, take a pair from the proof of Theorem E with $\|H\|\le B$ and constant $>C$. These are the pairs
  $(w_n,v)$ of Corollary 5.6, or the single copies.
  - For $\eps$ small, $(w+\eps,v+\eps)$ has $\|H\|\le B+1$ and constant $>C$.
  - Its weights are bounded and $\ge\eps$.
- **Numerical sanity check of the norm bound** (scratch in `/tmp`, not saved): 300 random examples on $\mathbb C^n$ ($8\le n<40$), with
  $H$ the DFT multiplier $i(I-2P_+)$, weights vanishing at random points, and $\eps\in[10^{-4},10]$. The left side never exceeded the
  right; the largest value of left minus right was $-0.0117$.

No other new claims were added.

## Build, metadata, hygiene
- **Build.** Three `pdflatex` passes in `paper/green-potential/`.
  - The pass-3 log has no warnings, no undefined references or citations, no over- or underfull boxes, and no rerun request.
  - Output: 19 pages, 484 890 bytes. The page added at the end holds the second half of the bibliography.
  - `latexmk -c` removed the auxiliary files. The directory now contains only `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`, the
    two audit reports, `code/` and `code_audit2/`.
  - An independent rebuild in `/tmp` gives identical `pdftotext` output.
- **Metadata** (`pdfinfo`): Author "Curated by Paata Ivanisvili"; Creator and Producer empty; no engine banner in the file.
  - Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, unchanged.
  - The acknowledgment line is unchanged, compared character by character with the old file.
  - A name scan of `main.tex` and of the PDF text finds no company or product names other than in that line.
- **Code.** No change affects `code/check_constants.py`: none of its 47 checks concerns a changed statement.
  - Rerun single-threaded (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`), in under 1 s. The output is byte-identical to
    `code/check_constants.txt`: 47 `[OK ]`, 0 failures, "ALL CHECKS PASSED".
  - The new elementary facts were checked by hand and numerically in `/tmp`: $|\cot\alpha-i|=1/|\sin\alpha|$,
    $\int\log v\,dm=-2\log2$, $\frac95 64^{-N}<1$, and the Remark 7.6 norm bound. These checks were not added to the script.
- **Hygiene.**
  - Edited only `main.tex` and `main.pdf`; created `REVISIONS.md`; updated `STATUS.md` (§Status and §Audits).
  - The arXiv sources (LSSU v11, LSUT v7) and all scratch files are in `/tmp` only. No git write command was run.
