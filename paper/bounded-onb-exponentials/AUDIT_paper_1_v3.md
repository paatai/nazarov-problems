# Paper audit 1 — version 3 of `paper/bounded-onb-exponentials/`

Object: `main.tex` md5 `2da3a2b86b75ce79c15c2a53352962f5` (equal to commit 74cba5c2), `main.pdf` md5
`56d449f62bb49385d4b1ca21a49d8d0b` (working tree; its text is identical to a fresh build of this `main.tex`), 28 pages.
Read: `STATUS.md`; `targets/bounded-onb-exponentials/AUDIT.md` (fourth-pass verdict); `constructor_D.md`,
`audit_hostile_D.md`, `blind_reconstruction_D.md`; the sources of the citations ([BE] preprint, [La2] full text, DLMF
§§10.10, 10.17). No other paper auditor's report was read. Scratch scripts and outputs are in `code_audit1_v3/`.

## Verdict: PASS WITH FIXES

I found no mathematical error in §7. Every explicit constant reproduces in independent ball arithmetic, all
inequalities between them hold, and every script in `code/` that I reran reproduces its stored output. The required
fixes fall into four groups:

- the constant 1 in (1.1), on which the constant 5266 depends, is not what the theorem of [BE] states (R1, R2);
- a misattribution to Muldoon (R3);
- the labelling of the reconstruction's constants and the pass numbering (R4, R5);
- numerical and heuristic statements in §7.7 and §8 that are stated as facts or are numerically inaccurate (R6, R7).

None of them changes a theorem.

## Required fixes

Each old text occurs exactly once in `main.tex`. `code_audit1_v3/check_fix_strings.py` checks this, applies all
seventeen replacements to a copy in /tmp and compiles it: four pdflatex passes, 28 pages, no undefined references,
and the same two overfull boxes as the unpatched file.

**R1 (Lemma 7.1(b), proof; the constant in (1.1)).** The paper takes (1.1) from [NOT, (9)] with constant 1, and
since version 3 it uses it in the proofs: the constant 5266 is (n₀(3,½)+3)^{1/2} = 5265.65, by Lemma 7.1(b). The
theorem of [BE] (PAMS 134 (2006), 3243–3246; preprint checked) says, for an (n+1)-dimensional shift-invariant space
and p ∈ (0,2]:

‖f‖_{L^∞[a+δ,b−δ]} ≤ 2^{2/p²}((n+1)/δ)^{1/p}‖f‖_{L^p[a,b]}.

For p = 2, [a,b] = 3I and δ = 1 this is (1.1) with the extra factor 2^{1/2}, which would give
(2(n₀+3))^{1/2} ≈ 7447 instead of 5266. The constant-1 form is true. It is the first step of the proof in [BE]
(display (3) of the preprint), and `audit_spotchecks.txt` (1) checks it numerically. The lemma should prove it,
since the argument takes five lines.

Old:
```tex
(b) For a set $\Xi$ of $N$ points, \eqref{eq:BE} says that $K_{\one_{3I}}(x,x)\le N$ for $x\in I$, so by
```
New:
```tex
(b) For a set $\Xi$ of $N$ points, \eqref{eq:BE} holds with the constant $1$; this is the first step of the proof in \cite{BE}, while the theorem of \cite{BE} as stated gives, for $p=2$, the additional factor $2^{1/2}$. We include the argument. The space $\cH(\Xi)$ is $N$-dimensional and invariant under translations, and no nonzero element of it vanishes on an interval. Let $(v_k)$ be an orthonormal basis of $\cH(\Xi)$ in $L^2([-\frac12,\frac12])$. Since $\int_{-1/2}^{1/2}\sum_k|v_k|^2=N$, there is $y_0\in[-\frac12,\frac12]$ with $\sum_k|v_k(y_0)|^2\le N$, that is, $|v(y_0)|^2\le N\int_{-1/2}^{1/2}|v|^2$ for $v\in\cH(\Xi)$. Applied to $v(\cdot+x-y_0)\in\cH(\Xi)$, this gives $|v(x)|^2\le N\int_{x-1}^{x+1}|v|^2\le N\int_{3I}|v|^2$ for $x\in I$; an affine change of variables gives \eqref{eq:BE} for every interval. Hence $K_{\one_{3I}}(x,x)\le N$ for $x\in I$, so by
```

**R2 (after Lemma 7.1).** The sentence is false. (1.1) also enters the proof of the kernel bound in §8
(K ≤ 9.49N, 51.7N, stated in italics and proved there), as well as Remarks 2.6 and 8.1.

Old:
```tex
Part~(b) is the only place where \eqref{eq:BE} enters our proofs. It is used for finitely many $n$ (depending on $m$) in the proofs of Theorems~\ref{thm:F}--\ref{thm:H}.
```
New:
```tex
Among the proofs of the theorems, part~(b) is the only place where \eqref{eq:BE} enters; it is used for finitely many $n$ (depending on $m$) in the proofs of Theorems~\ref{thm:F}--\ref{thm:H}. Elsewhere \eqref{eq:BE} is used only in remarks and in the kernel bound of Section~\ref{sec:open}.
```

**R3 (§1.4, monotonicity in the order).** Muldoon's theorem, as quoted in [La2, §2] and correctly stated in
Remark 7.10, concerns J_ν(ν)/J_{ν+1}(ν) (equal order and argument). It is not the monotonicity of
J_{ν+1}(x)/J_ν(x) in ν at fixed x. That monotonicity follows from [La2, Theorem 2], whose statement I verified:
for all real ν and real x ≠ 0 with J_{ν+1}(x) ≠ 0, ∂_ν[xJ_ν(x)/J_{ν+1}(x)] ≥ 2. A spot check in
`audit_spotchecks.txt` (2) gives a minimum of 2.00025.

Old:
```tex
is known (Muldoon \cite{Mu}, Landau \cite[Theorem~2]{La2}; Remark~\ref{rem:monotone}).
```
New:
```tex
is known: it follows from a theorem of Landau \cite[Theorem~2]{La2}, which extends a result of Muldoon \cite{Mu} for equal order and argument (Remark~\ref{rem:monotone}).
```

**R4 (constants of the reconstruction, quoted without proof).** These constants must be labelled as independent
checks that are not proved in the paper.

R4a (§1.5). Old:
```tex
The constants $8.88$ and $5266$ were checked by the audit only.
```
New:
```tex
The constants $8.88$ and $5266$ were checked by the audit only. The other constants obtained by the reconstruction and quoted here ($177$, $10.72$, $2190$, and $T_i\le2.62,\ 13.39,\ 18.57$) are reported as independent checks; their proofs are not part of this paper, and we do not claim them.
```
R4b (after the proof of Theorem G). Old:
```tex
An independent proof (Section~\ref{subsec:verification}) gives $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$.
```
New:
```tex
The independent reconstruction of Section~\ref{subsec:verification} reports $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$; its proofs are not reproduced here, and we do not claim these values.
```

**R5 (§1.5, pass numbering).** The paper's "third pass" is the fourth pass of `AUDIT.md`: constructor C, the third
pass in the record, was not audited and is not used. The paper should say so.

Old:
```tex
The results were checked in three passes, each consisting of an adversarial audit,
```
New:
```tex
The results were checked in three audited passes (in the project record they are the first, second and fourth passes; the third recorded pass was not audited, and nothing from it is used here), each consisting of an adversarial audit,
```

**R6 (scope: numerical or heuristic statements stated as facts).**

R6a (§8). Theorem H(b) leaves open every case with min(n,m) unbounded, for example m ≍ log n, not only m ≍ n.

Old:
```tex
By Theorem~\ref{thm:H}(b) the essential case is $m\asymp n$.
```
New:
```tex
By Theorem~\ref{thm:H}(b) what remains open is the case in which both $n$ and $m$ are large; we discuss $m\asymp n$, which contains Problem~\ref{prob:two}.
```
R6b (§8). The degradation in m is observed numerically, at one D/n and m ≤ 8, not proved.

Old:
```tex
through a quantity that degrades exponentially in $m$:
```
New:
```tex
through a quantity that, numerically, degrades roughly geometrically in $m$:
```
R6c (§8). The n^{1/2} growth rests on n = m = 32 and 64 only. In `equal_l1.txt` the ratios from 64 to 32 are 1.29,
1.36, 1.38 (L = 1.24) and 1.38, 1.39 (L = 3).

Old:
```tex
\emph{Cancellation is needed.} Write the degree-order Gram--Schmidt basis of $V$ as $u_j=\sum_{k\ge n}Q_{kj}U_k$. For $m=n$ the coefficient norms $\max_j\sum_k|Q_{kj}|$ grow with $n$, roughly like $n^{1/2}$ in the range computed:
```
New:
```tex
\emph{Cancellation appears to be needed (numerical evidence).} Write the degree-order Gram--Schmidt basis of $V$ as $u_j=\sum_{k\ge n}Q_{kj}U_k$. For $m=n$ the coefficient norms $\max_j\sum_k|Q_{kj}|$ were computed only for $n=32$ and $n=64$; they increase by factors between $1.29$ and $1.39$, which is compatible with growth like $n^{1/2}$ but does not determine a rate:
```
R6d (§8). The stored values are 0.153, 0.084, 0.060, 0.088, 0.046, 0.032, 0.016, 0.013, 0.008 and 0.007, so the
stated range is wrong at both ends.

Old:
```tex
(the mean of $|Q_{n+j,j}|^2$ is between $0.01$ and $0.15$)
```
New:
```tex
(the mean of $|Q_{n+j,j}|^2$ is between $0.007$ and $0.153$)
```
R6e (§8). Old:
```tex
is off by a factor that grows with $n$, and a proof for $m\asymp n$ must use cancellation in
```
New:
```tex
is off by a factor that increases from $n=32$ to $n=64$; if this persists, a proof for $m\asymp n$ has to use cancellation in
```
R6f (Remark 7.20(c)). "Cannot" is drawn from three numbers at a single D/n and n.

Old:
```tex
So the method of Proposition~\ref{prop:HDm} cannot be uniform in $m$, and neither can the bound through $\lambda_{\min}(G)$ above the switching point.
```
New:
```tex
So, numerically, neither the method of Proposition~\ref{prop:HDm} nor the bound through $\lambda_{\min}(G)$ above the switching point gives a constant uniform in $m$.
```

**R7 (numerical statements that are false as written).**

R7a (proof of Theorem G). For m = 3 and n ≥ n₀ the constant is 649.4918… (`hd3_and_sep.txt`:
[649.492 ± 4.79e-4]; `audit_constants.txt`), which is greater than 649.49. This does not affect 5266.

Old:
```tex
gives $C\le649.49$
```
New:
```tex
gives $C\le649.50$
```
R7b (Remark 7.20(a)). `dual_gram.txt` gives 0.56045 and 2.05449, so the "at most" values were rounded down.

Old:
```tex
are at most $0.560$ and $2.054$
```
New:
```tex
are at most $0.561$ and $2.055$
```
R7c (Remark 7.20(a)). `dual_gram.txt` gives 1.16815. Old:
```tex
$\sup_{|t|\le1/3}|r_l|\le1.168$
```
New:
```tex
$\sup_{|t|\le1/3}|r_l|\le1.169$
```
R7d (§1.3). The Chebyshev block U_k∘t_{1.24} (k < n) alone has supremum 1.691188 on I for n ≥ 128
(`audit_spotchecks.txt` (3)). That gives the good-pair constant b_{1.24}(m_{1.24}M_{1.24})^{1/4} = 1.50276, not
"at most 1.50"; version 2's Remark 6.10(a) correctly says 1.503.

Old:
```tex
numerically the bases of the proofs are bounded on $I$ by $1.69$ for all computed $m\le8$, giving good-pair constants at most $1.50$
```
New:
```tex
numerically the bases of the proofs are bounded on $I$ by $b_{1.24}=1.6912$ for all computed $m\le8$, giving good-pair constants at most $1.503$
```
R7e (Remark 7.20(b)), for the same reason. Old:
```tex
the corresponding good-pair constants are at most $1.50$.
```
New:
```tex
since the Chebyshev block itself comes close to $b_{1.24}$, the corresponding good-pair constants are at most $b_{1.24}(m_{1.24}M_{1.24})^{1/4}<1.503$.
```

## Optional suggestions

- O1 (§1.1, after (1.1)). Add one sentence noting that (1.1), with constant 1, is the first step of the proof in
  [BE], and that the theorem there gives the factor 2^{1/2}.
- O2 (§8 kernel bound). The argument of R1 with a window of length a gives |v(x)|² ≤ (N/a)∫_{x−a}^{x+a}|v|². That
  is, K ≤ 6.33N and 34.5N instead of 9.49N and 51.7N (`audit_constants.txt`).
- O3 (Remark 7.20(a)). The values |a₁| ≤ 0.197 and 0.68 come from `bessel_checks.py`, on boundary and interior
  points. `worpitzky_check.py` reports 0.1957 and 0.6779 on boundaries only. Cite both scripts.
- O4 (Remark 7.20(b)). m = 3 was computed only up to n = 512: the n = 1024 and 2048 runs have m ∈ {2,4,8}.
  The values 0.72, 0.48, 0.27, 0.0070 are maxima over n ∈ {32,128,512}; for m = 8 the range is 0.0060–0.0070.
- O5 (§1.3, version-2 text). "An independent proof gives 2.86" for Theorem D could get the same label as R4.
- O6. Two overfull boxes remain, 2.05 pt (lines 904–906) and 2.10 pt (lines 1015–1016).

## What was checked

1. **§7, line by line.** Everything below is correct, and checked against the stated hypotheses.
   - Reductions: Lemma 7.1, including the symmetry Ξ_{n,m,−D} = −Ξ_{n,m,D} and Ξ_{m,n,−D} = Ξ_{n,m,D} − D.
   - The construction and (7.2).
   - The structure lemma: (pE)_k = p(−i∂_Λ)γ_k, the Bell recursion, and the Riccati equation.
   - Node spacing (Lemma 7.9) and the constants (7.8).
   - The dual-vector criterion, Lemma 7.3(b).
   - Theorem E: the T₀ and T₁ closed forms against direct sums; the Sonin argument above; λ_max(A) and ‖X‖².
   - Theorem F: non-stationary phase, M_{jl} in closed form, and the Sylvester certification.
   - Theorem G, including the n ≥ 19 threshold and n = 1.
   - Lemma 7.15. It uses DLMF (10.10.2) with exactly the hypotheses there, J_{ν−1}(z) ≠ 0 and ν ≠ 0, −1, −2, …
     Worpitzky's theorem is used with |b_j| ≤ ¼ ⇒ approximants in |w| < ½ and value in |w| ≤ ½, as in [LW,
     pp. 35–36]. The limit is identified in (c) by the contraction 𝔰_j with Lipschitz constant (θ/(2−θ))², and
     ρ ≤ (1−θ)/2 is exactly what (a) needs.
   - Lemmas T and Z, Prop. 7.19, and Theorem H: (a) the thresholds 9.7006m − 10.7006 and 10m; (b) good pairs
     transfer to e_D·𝓗(Ξ_{m,n,−D}) = 𝓗(Ξ_{n,m,D}), and C̃ is monotone.
   - Proposition 7.6 (moved from version 2): identical up to notation and the harmless extension to l ≥ 0.
2. **Constants** (`audit_constants.py/.txt`, arb at 256 bits, from the printed formulas; no code from `code/` used).
   - r, β, c′, c_Δ, c″, a₋ and η̄ agree to the printed digits.
   - Theorem E: T₀ = 1.788172, T₁ = 4.204937, B_V = 9.985931, C = 8.873292 < 8.8733.
   - Above the switching point: λ_max(A) = 4.701780, ‖X‖² ≤ 0.738329, a(0.36) = 3.037092, B_V = 11.838098,
     C = 7.599453 < 7.5995.
   - HD₃: T_i = 21.97510, 91.91229, 96.47168; B_V = 231.0270; C = 205.2858.
   - Theorem F, ε = ½: δ = 0.551286, a(δ) = 2.88991; K_m = 61.2516, 66.6358, 72.0199; α ≥ 0.119580, 0.0141264,
     0.00117807, each certified by Sylvester's criterion; n₀ ≈ 3.2694e5, 2.7727e7, 4.6571e9; C(n ≥ n₀) = 62.647,
     649.4918, 8993.00; (n₀+m)^{1/2} ≤ 571.79, 5265.65, 68243.
   - Proposition 7.6: 0.857793 > 0.854701 and 4.56958. The §8 kernel constants are 9.4835 and 51.666.
3. **Citations.**
   - [La2, Theorem 2]: verified; R3 fixes the attribution to Muldoon.
   - [BE]: verified; R1 fixes the constant.
   - DLMF (10.10.2) and (10.17.3): verified.
   - [LW], [Sz] and [Mu] match their uses. [Mu] matches ref. [16] of [La2].
4. **Scope.**
   - "C(m) effective but not computed for m ≥ 4" is accurate (Remark 7.20(a)).
   - The n^{1/2} growth (R6c), m ≍ n (R6a), "cannot be uniform" (R6f) and the reconstruction's constants (R4) needed
     fixes.
   - Problems 8.2 and 8.3 are stated accurately, with sufficiency, non-necessity and the kernel condition all
     correct.
   - The pass numbering needed R5.
5. **Version-2 material.** `git diff 6489b1d1 74cba5c2` shows 397 insertions and 22 deletions. The deletions are
   the reorganised §1.5 and §8 introduction and the move of Prop. `remainders` into §7; no version-2 statement
   changed.
6. **Bibliography.** The data of [BE], [La], [La2], [LW], [Mu], [NOT] and [Sz] and all theorem and equation numbers
   cited are correct.
7. **Scripts.** All non-search scripts were rerun. Eight outputs are byte-identical to the stored files, and three
   differ only in the runtime line. `equal_l1` is identical, and the sampled lines of `equal_kernel` and
   `fixed_m_scan` are identical. All the numbers of Remarks 7.10 and 7.20 and of §8 were compared with the stored
   outputs. Details are in `code_audit1_v3/rerun_comparison.txt`.
8. **Formalities.**
   - Author line and pdfauthor: exactly "Curated by Paata Ivanisvili".
   - Acknowledgment: exactly "This work was done with Grok Bot and Cursor agents."
   - No other company names.
   - Clean rebuild in /tmp: four passes, no undefined or multiply defined references, 28 pages, PDF text identical
     to the shipped `main.pdf`.

Files in `code_audit1_v3/`:
- `audit_constants.py` and `.txt`;
- `audit_spotchecks.py` and `.txt`: (1.1) with constant 1 on sample multisets, Landau's Theorem 2, and the Chebyshev
  block supremum;
- `check_fix_strings.py` and `fix_strings_check.txt`;
- `rerun_comparison.txt`.
