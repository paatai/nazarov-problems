# Revisions — paper/respectable-interior

Response to `AUDIT_paper_1.md` (required R1–R3, optional S1–S10) and `AUDIT_paper_2.md` (required R1–R2, optional O1–O9).
Both audits returned PASS WITH MINOR REVISIONS with no mathematical error. "Old l." refers to the audited `main.tex`, "new l." to
the revised one. Every change replaces text inside a line, so the file still has 819 lines and old and new line numbers coincide.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `16aa988f47c4d93b53e6a199ca776408`, 819 | `d134a56012a6a679c8d7fb8107f1a51a`, 16 pp. |
| revised | `bc7af58d49deeb668b170bf19b36c3f1`, 819 | `afcd015320de914d8ad439d66d4b49ce`, 16 pp. |

- Three pdflatex passes (in a scratch copy) give no warnings, no overfull or underfull boxes and no undefined references or
  citations. The only match of "warning" in `main.log` is the name of the package `infwarerr`.
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- No auxiliary file is in the paper directory (the build was done in /tmp and only `main.pdf` was copied).
- PDF metadata: the Title is unchanged, the Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer are empty.
  The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged.
- The prescribed acknowledgment sentence is unchanged (l. 777) and is still the last line before the bibliography, in `main.tex`
  and in the PDF. A grep of `main.tex` and of the PDF text finds no other mention of companies, labs or software agents.
- No statement of a theorem, proposition, lemma, corollary or question changed, except that the weights in the definition of
  Λ(r) in Proposition 9.2 are renamed from (a, b) to (x, y) (audit 2 O1; notation only). The changed proofs are those of
  Lemma 3.2(i) (one clause), Proposition 8.2 (one word, and the name of a vector) and Proposition 9.2 (the same renaming). The other
  changes are in the abstract, the MSC line, the introduction, Remarks 3.4, 5.1 and 5.2, Section 9 and Section 10.
- The page count is unchanged (16).

## Audit 1

**R1 (abstract, overclaim at p = 2).**
- Old l. 53, new l. 53. "As the arc shrinks, the distance and the Hankel norm of the sum of a fixed function and a transplanted
  one decouple as $\ell^p$ sums." becomes "As the arc shrinks, the distance to the Hardy class of the sum of a fixed function and
  a transplanted one decouples: it tends to the $\ell^p$ sum of the two distances. The Hankel norm of the sum tends to the
  $\ell^p$ sum of the two Hankel norms if $p>2$, and is asymptotically at most this sum if $p=2$."
- Checked against Theorem 4.8 and its sources: the distance limit holds for every p ∈ [2, ∞) (Proposition 4.5), the upper bound
  for the Hankel norm for every p (Proposition 4.6), and the Hankel limit only for p > 2 (Proposition 4.7). The p = 2 lower
  bound is not claimed (Remark 4.9) and is listed as open (§10, item 5). "The two distances" are d_Φ and d_{εV_rW} = εd_W
  (Proposition 3.3(b)); likewise h_{εV_rW} = εh_W (Proposition 3.3(a)).
- The auditor's wording ("asymptotically at most …, with equality in the limit for p > 2") is correct. The new text names the
  case p = 2 explicitly, as the task asked. This also settles audit 2's O5.

**R2 (Remark 5.2, BNP Theorem 4.4).**
- Old l. 548, new l. 548. "and they show that the respectable functions are exactly the functions in the $L^p$-closure of the
  regularly approximable ones \cite[Theorem~4.4]{BNP}." becomes "and they show that a function $\Phi\notin H^p(\M_{m,n})$ is
  respectable if and only if it lies in the $L^p$-closure of the regularly approximable functions \cite[Theorem~4.4]{BNP}."
- Checked against the BNP source (`data/src/P045/newestlpap.tex`). Theorem 4.4 begins "Let
  Φ ∈ L^p(M_{m,n}) ∖ H^p(M_{m,n}). The following are equivalent", and (i) ⟺ (ii) is the statement now quoted. Their definition
  of "regularly approximable" also requires Φ ∉ H^p.
- The old wording was false as stated. Respectable functions lie outside H^p by definition (l. 156, as in BNP), but the closure
  also meets H^p. For example, εΦ₀ is regularly approximable (best approximant 0, and the maximizing vectors of diag(ζ̄, 0) form
  the line spanned by e₁), and εΦ₀ → 0 as ε → 0.
- The next sentence ("In particular every regularly approximable function is respectable …") is unchanged and remains correct,
  since regularly approximable functions lie outside H^p by definition.

**R3 (§9, "each runs on one core", and the programs).**
- Scripts changed: `weird_U.py`, `block_family.py`, `family_2x2.py` and `focus_r090.py` now run
  `os.environ.setdefault(v, "1")` for v = `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` before `import numpy`, exactly as
  `transport_check.py` already did. `bnp_weird.py` and `transport_check.py` are unchanged.
- The fix was checked with `threadpoolctl`, installed in /tmp only.
  - With the old import order, NumPy's OpenBLAS ran with 8 threads, one per core of this machine. (The second OpenBLAS copy,
    loaded by SciPy after `bnp_weird` set the variables, ran with 1.)
  - After the fix, both copies run with 1 thread, in each of the four programs.
- Reruns. All five programs were run from a scratch copy of `code/`, as `python3 name.py > name.txt`. Each was pinned to one core
  with `taskset`, using two cores in total. Each process had a single thread, and its user time equalled its real time:
  `weird_U.py` 3.0 s real, 2.9 s user; `block_family.py` 0.7 s, 0.6 s; `focus_r090.py` 90.6 s, 90.6 s; `transport_check.py`
  1.6 s, 1.5 s; `family_2x2.py` 764.6 s, 764.4 s.
- Outputs are unchanged.
  - `weird_U.txt`, `block_family.txt` and `transport_check.txt` are byte-identical to the committed files.
  - `focus_r090.txt` differs only in two wall-clock entries (45 s → 44 s and 48 s → 47 s).
  - `family_2x2.txt` differs only in one entry of its `sec` column (379 → 380 in the row ε = 1, r = 0.95).
  - Every number is reproduced, so the committed outputs are kept, and no number in the paper changes.
  - `weird_U.py` was run once more after its final docstring edit; its output is again byte-identical.
- Old l. 671, new l. 671: the sentence "each runs on one core and is run as \texttt{python3 name.py > name.txt}" is now true and
  is kept.
- Docstrings, which change no output:
  - `weird_U.py`: "(single core, about one minute)" becomes "(single core, a few seconds)"; the program takes about 3 s.
  - `block_family.py`: the weights in the formula for LB(r) = Λ(r) are renamed (x, y), as in the paper (audit 2 O1), and the
    local variables `a, b` in `LB` become `x, y`.
  - `block_family.py`: "LB(r) is a one-dimensional integral" becomes "LB(r) is computed from the one-dimensional integrals
    int_T (x + y P_r^{1/p'})^{p'} dm … by adaptive quadrature and a maximization over the direction of (x, y)" (audit 2 R2).
  - The rerun of `block_family.py` with these changes reproduces `block_family.txt` byte for byte.

**Optional suggestions.**
- S1 (constant 1 in Proposition 8.2): declined, as instructed. The improvement would be a new claim needing separate checks, so
  it is not added, not even as a remark.
  - A remark would either have to contain the orthogonality argument, making it a proved statement outside the audited text, or
    assert the improvement without proof. Neither is needed.
  - The text after Proposition 8.2 makes no claim that ½ is sharp.
- S2 (explicit maximizing vector Ψ ⊕ 0 in Remark 7.3): declined. The present proof (Theorem 2.4 for the 2 × 2 function U, plus
  zero rows) is complete and was found VALID by both audits. The explicit vector would add new mathematical content that both
  auditors would have to check again.
  - That content is the identity UΨ = z̄(Ψ⁻¹Q)* ∈ H²₋(M₂), which follows from U = z̄Q*A⁻¹ (equivalent to A² = QQ*) and
    A⁻¹Ψ = (Ψ*)⁻¹. I checked it; it could be added in a later version.
- S3: applied. Old l. 650, new l. 650: "unitarily equivalent" becomes "isometrically equivalent". `vect` is an isometry of
  H^q(S₂^{2,2}) onto H^q(C⁴), and H^q is not a Hilbert space for q ≠ 2.
- S4: applied. Old l. 364, new l. 364: "… holds for $V_\psi F:=(F\circ\psi)(\psi')^{1/p}$ as well." gains ", with
  $V^\#_\psi:=\bar c\,R_{\bar\mu}V^\#_rR_\lambda$ in part~(d)".
  - Check: the pairing is bilinear and |c| = 1, so ⟨cR_μ̄V_rR_λΦ, c̄R_μ̄V^#_rR_λΘ⟩ = ⟨V_rR_λΦ, V^#_rR_λΘ⟩ = ⟨R_λΦ, R_λΘ⟩ = ⟨Φ, Θ⟩,
    by the rotation invariance of m and Proposition 3.3(d).
  - Rotations map H^{p'}_0 onto itself, because (R_νΘ)^(j) = ν^jΘ̂(j).
- S5: applied. Old l. 540, new l. 540: "while it is of size at most …" becomes "while, for $0<\delta\le2$ and $1-r<\delta/2$, it is
  of size at most …". These are the hypotheses of the cited Lemma 3.1(e).
- S6: applied. Old l. 318, new l. 318: "because $\phi_r$ maps null sets of $\T$ to null sets" becomes "because $\phi_r$ and
  $\phi_r^{-1}=\phi_{-r}$ map null sets of $\T$ to null sets". Both directions are needed for ‖F∘φ_r‖_∞ = ‖F‖_∞.
- S7: applied; this is the same point as audit 2 R1 (l. 121 and l. 717, see there).
- S8 (notation): applied for (a, b) and declined for Q.
  - (a, b): the weights of Proposition 9.2 are renamed (x, y), as audit 2 O1 proposes (see there).
  - Q is declined because the two meanings never occur in the same statement or proof. Q is the Wiener–Masani factor in §2.4,
    Theorem 2.5, §9.1 and Proposition 9.2, and an approximant in Lemma 2.1, Proposition 4.5, Remark 5.2, Corollary 6.3,
    Lemma 7.1 and Proposition 8.2.
  - The name of the factor follows BNP §5, and renaming it would touch many lines and the code (`BNPWeird.Q`, `Q_at`).
- S9: applied. Old l. 656, new l. 656: in the proof of Proposition 8.2 the constant vector c becomes w ("$F=x_0w^t$ for a constant
  vector $w\ne0$", "$|x_0(\zeta)|\,|w|$", "$(H_Gx_0)w^t$"), since c denotes ess inf ρ two lines later.
- S10: applied. Old l. 680, new l. 680: "$\max|U^*U-I|\le2.2\cdot10^{-13}$ and $\max|AU^*-zQ|\le3.8\cdot10^{-14}$" becomes
  "$\max|U^*U-I|$ and $\max|AU^*-zQ|$ are of order $10^{-13}$ or smaller".
  - These rounding errors depend on the machine. Audit 1's multithreaded run gave 5.1e-13 and 5.3e-14, which the new wording
    also covers.
  - The exact single-threaded values (2.2e-13 and 3.8e-14) are in `weird_U.txt` and `family_2x2.txt`.

## Audit 2

**R1 (the value of r₀ is admissible, not "the threshold").**
- Old l. 121, new l. 121. "… an explicit block-diagonal family for which the threshold $r_0$ of Theorem~A is determined by $h_U$
  and a one-dimensional integral." becomes "… an explicit block-diagonal family for which a sufficient condition for weirdness,
  and hence an admissible value of $r_0$ in Theorem~A, is given in terms of $h_U$ and one-dimensional integrals."
  - The auditor's parenthesis "(a sufficient condition for weirdness)" is worked into the sentence, since an admissible value
    is not itself a condition.
- Old l. 717, new l. 717. "For block-diagonal functions, the threshold in Theorem~A can be expressed through $h_U$ and a
  one-dimensional integral." becomes "For a block-diagonal family, an admissible value of $r_0$ in Theorem~A can be expressed
  through $h_U$ and one-dimensional integrals."
  - "A block-diagonal family" replaces "block-diagonal functions", since only the family of Proposition 9.2 is treated.
- Check: Proposition 9.2 gives "Ψ_r is weird whenever Λ(r) > T", and Λ(r) → (1 + ε^p)^{1/p} > T. So sup{r : Λ(r) ≤ T} < 1 is an
  admissible r₀ in Theorem A for Φ = Φ₀ and W = 0 ⊕ U, which is weird by Lemma 2.2. It is not shown to be the least one.

**R2 (what Λ(r) is).**
- Old l. 751, new l. 751. "and $\Lambda(r)$ is an explicit one-dimensional integral." becomes "and $\Lambda(r)$ is a maximum, over
  the ratio $x/y$, of quotients built from the one-dimensional integrals $\int_\T(x+yP_r^{1/p'})^{p'}\,dm$." (The weights are
  now x, y; see O1.)
- Old l. 771, new l. 771 (§10, item 3). "since $\Lambda(r)$ is a one-dimensional integral" becomes "Since $\Lambda(r)$ is computed
  from one-dimensional integrals"; the item is also reworded for O6.
- The same correction is made at l. 121 and l. 717 (R1) and in the docstring of `block_family.py` (audit 1, R3).

**Optional suggestions.**
- O1 (weights (a, b) → (x, y) in Proposition 9.2): applied. The weights matched U's parameters (a, b) = (0.3, 0.38), and after R2
  both meanings would have stood in one sentence of l. 751.
  - Old l. 738, new l. 738 (definition of Λ(r)); old l. 744, 746 and 748, new l. 744, 746 and 748 (proof: G = diag(yV^#_{−r}z,
    xΘ_U), ⟨Ψ_r, G⟩ = y + xε, ‖G(ζ)‖_{S₁} = x + yP_{−r}^{1/p'}, (x, y) = (ε^{p−1}, 1), (x + yu)^{p'} ≥ x^{p'} + y^{p'}u^{p'}); and
    l. 751.
  - With (x, y), the last step of the proof is literally the first inequality of (4.1), with (a, b) = (ε, 1). No x or y is used
    for anything else in §9.
  - The same renaming is made in `block_family.py`.
- O2 (closed form of Λ(r) for ε = 1): declined. It is a new claim: the symmetry under x/y ↔ y/x is a short change-of-variables
  argument, but the quasi-concavity on which the closed form depends is not proved in the audit.
- O3 ("the crossing point" presumes a unique crossing): applied. Old l. 751, new l. 751: after "Table~\ref{tab:block} gives the
  crossing point $r_0$, where $\Lambda(r_0)=T$, with $h_U$ replaced by … $(a,b)=(0.3,0.38)$" the text now continues "At the
  sampled radii $\Lambda(r)$ increases with $r$, which suggests that $r_0$ is the only crossing point and hence an admissible
  value in Theorem~A for this family; since $h_{\rm asc}\le h_U$ and the monotonicity of $\Lambda$ is not proved, these values of
  $r_0$ are evidence only."
  - Check against `block_family.txt`: for each of the four pairs (p, ε), the values at 1 − r = 10⁻¹, 10⁻², 10⁻³, 10^{−3.5},
    10⁻⁴, 10⁻⁵ and 10⁻⁶ increase strictly.
- O4 (1 − h_U is bounded only from above): applied. Old l. 694, new l. 694: "So the gap $1-h_U$ appears to be between $0.004$ and
  $0.024$ for these parameters;" becomes "So $1-h_U\le1-h_{\rm asc}$, which lies between $0.004$ and $0.024$ for these
  parameters, and $1-h_U$ lies in this range if the ascent finds the maximum;".
  - The range 0.004–0.024 is kept, to agree with Remark 2.6; the extreme values in Table 1 are 0.004552 and 0.023622.
- O5 (abstract): applied through audit 1 R1 (l. 53).
- O6 (§10, item 3, which family): applied. Old l. 771, new l. 771 now reads "Find an explicit $r_0$ in Corollary~B(iii). For
  $m,n\ge3$, Proposition~\ref{prop:block} also shows that $\Phi_0$ is not an interior point of $\Rp$, using the family
  $\Phi_0+\eps V_r(0\oplus U)$ in place of the family $\Phi_0+\eps V_r(U\oplus0)$ of Corollary~B(iii). Since $\Lambda(r)$ is
  computed from one-dimensional integrals, a rigorous upper bound for $h_U$ smaller than $1$ would give an explicit admissible
  $r_0$ for this other family."
- O7 (MSC): applied. Old l. 49, new l. 49: "Secondary 41A10, 30J10" becomes "Secondary 41A50, 47A56" (best approximation;
  operator- and matrix-valued functions). The paper studies neither Blaschke products nor approximation by polynomials. The
  primary codes 47B35 and 30H10 are unchanged.
- O8 (suppress the pdfTeX banner): declined. The PDF metadata were to stay unchanged; the banner names only the TeX engine,
  not the author or a company; and 22 of the project's 39 papers, including large-spaces and polygon-lebesgue, keep it.
- O9 (reference for the dislocation framework): declined. Lemma 4.4 is already placed by [Li] and the remark before it, and the
  paper claims no novelty for its idea. A new reference would need a bibliographic check and a precise statement of how
  Lemma 4.4 relates to that framework, which is more than a minor revision.

## Files
- Changed: `main.tex`; `main.pdf` (recompiled); `code/weird_U.py`, `code/block_family.py`, `code/family_2x2.py`,
  `code/focus_r090.py`; `STATUS.md`. New: `REVISIONS.md`.
- Unchanged: `code/bnp_weird.py`, `code/transport_check.py`, and all five output files in `code/`.
- Kept in /tmp only: the build, the reruns and the thread check.
- While this revision was in progress, two commits for other targets (85ad97b, 4ddb9f0) recorded intermediate states of
  `main.tex` and of the four programs. The md5 sums above refer to the final files.
