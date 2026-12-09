# Paper audit 1 — version 3 of `paper/boundary-doubling-cones/` (N099)

- Audited: `main.tex` md5 fe31f3e69612028c5349f563ff288290 (= commit eab4d9cc; unchanged during the audit), working-tree
  `main.pdf` md5 14866729d981a63339559e433531c35d (35 pp.; its text equals that of a fresh build of the source).
- Independent: no other auditor's report or scratch folder was opened. Read: `STATUS.md` (v3 sections),
  `targets/boundary-doubling-lipschitz/AUDIT.md`, `constructor_C.md`, `audit_hostile_C.md`, `blind_reconstruction_C.md`
  (and, for §1.6 only, the verdict tables of `blind_reconstruction_B.md`).
- Scratch: `code_audit1_v3/` (scripts and `.txt`). No git writes; `main.tex` and `code/` were not modified.

## Verdict: **PASS WITH FIXES**

All mathematics of Section 10 and of Remark 11.1 is correct, including the new Gram-matrix proof of Lemma 10.11 and all its
uses. I found no mathematical error in any statement. Both certificate scripts reproduce their stored outputs byte for byte,
and the certificate is rigorous. Sections 2–9 are byte-identical to the final version 2. The six required fixes are all
about wording or form:

- R1: §1.6 misdescribes the original proof of Lemma 10.11.
- R2: the proof of Corollary 10.23 says one check is done in exact arithmetic when the code does it in double precision.
- R3: an Euler-defect formula in Remark 11.1 is wrong, and an unproved non-applicability claim is not labelled.
- R4: a GGK citation names the wrong chapter.
- R5: an overfull hbox of 2.48pt.
- R6: [Ke] is listed in the bibliography but never cited.

`code_audit1_v3/apply_fixes_check.py` checks that each old text below occurs exactly once in `main.tex`. It applies all six
fixes to a scratch copy under /tmp and rebuilds it with four pdflatex passes. The result: 0 errors, 0 undefined
references, 0 LaTeX warnings and 0 overfull boxes, still 35 pp. The only remaining message is the pre-existing underfull
vbox on p. 6.

## Required fixes

### R1. §1.6 Verification (l. 239): the original proof of Lemma 10.11 was not incomplete
The constructor's Lemma 3.2 (`constructor_C.md`, l. 212–216) proves c_Q > 0 by compactness of the torus. Suppose the window
integrals tend to 0 along s_n. Pass to a subsequence with e^{iν_k s_n} → e^{iθ_k}. Then Q(s_n − ·) converges uniformly on
[0,1] to an exponential sum whose window integral vanishes, so all q_k = 0. This argument is complete and correct. The
hostile audit marked it VALID ("Compactness of the torus and linear independence of distinct exponentials"), and the blind
reconstruction (R2) used the same argument.

STATUS describes it as "a positive almost periodic function has a positive infimum", but that phrase does not occur in
`constructor_C.md`. The counterexample 2 − cos s − cos(√2 s + 1) is not relevant here. For any phases θ_k the window
integral is positive, so it is positive on the whole torus and not only on the orbit {(e^{iν_k s})_k}. The paper's new
Gram-matrix proof is also correct and is better, since it gives an explicit bound.

Old:
```tex
the proof of Lemma~\ref{lem:trig}, which replaces an incomplete argument of the original write-up,
```
New:
```tex
the proof of Lemma~\ref{lem:trig}, which replaces the compactness argument of the original write-up (confirmed by the adversarial audit) by an explicit lower bound,
```

### R2. Proof of Corollary 10.23, part (a) (l. 1249): the star-shapedness test is not exact
In `code/certify_gauge.py`, `boundary_polygon()` computes the consecutive cross products of the outer nodes in double
precision (`cross = P0[:,0]*P1[:,1] - P0[:,1]*P1[:,0]; assert cross.min() > 0`). Only the triangle orientations and the
boundary-chain identity are checked with `Fraction`. The property itself holds.
`code_audit1_v3/check_polygon_exact.py` recomputes the cross products exactly on the same four meshes. All are positive,
the smallest is 1.049·10⁻², and the polygon winds once around 0. So only the description needs to change. (Alternatively,
the check could be made exact with `Fraction` and the output regenerated, but that changes the code md5.)

Old:
```tex
In exact rational arithmetic on the floating-point coordinates, the script checks that every triangle is positively oriented, that the outer nodes sorted by angle have positive consecutive cross products, so that $P_I$ is star-shaped with respect to $0$, and that the oriented edges of the triangles, after cancelling each edge against an oppositely oriented copy, are exactly the $144$ edges of $\partial P_I$.
```
New:
```tex
In exact rational arithmetic on the floating-point coordinates, the script checks that every triangle is positively oriented and that the oriented edges of the triangles, after cancelling each edge against an oppositely oriented copy, are exactly the $144$ edges of $\partial P_I$; in double precision it checks that the outer nodes sorted by angle have positive consecutive cross products, so that $P_I$ is star-shaped with respect to $0$ (these cross products exceed $10^{-2}$, far above the rounding error).
```

### R3. Remark 11.1 (l. 1309): Euler defect of a rotating tilt, and an unlabelled claim
For f(y′) = φ(r) r ψ(θ − β log r) with r = |y′|, we have E_f = f − r∂_r f = βφ(r) r ψ′(·) − r²φ′(r) ψ(·). The paper drops
the second term. That term is Dini small for slowly varying φ, for example φ = 1/log log(1/r), but the displayed formula is
wrong as written.

There is a second problem. η_Ω is an infimum over admissible frames, so "Corollary 9.5 does not apply" is proved only in
these coordinates. The task requires everything in this remark beyond the pointwise bound to be proved or labelled. The
replacement below states only what is true.

Old:
```tex
the Euler defect $\beta\phi(|y'|)|y'|\psi'(\cdot)$ is small but not Dini small, and neither Corollary~\ref{cor:iterE} nor Section~\ref{sec:spiralvertex} applies.
```
New:
```tex
the Euler defect in these coordinates is $\beta\phi(|y'|)|y'|\psi'(\cdot)-|y'|^2\phi'(|y'|)\psi(\cdot)$, which for $\beta\ne0$, nonconstant $\psi$ and, say, $\phi(r)=1/\log\log(1/r)$ is small but not Dini small; so Corollary~\ref{cor:iterE} does not apply in these coordinates, and Section~\ref{sec:spiralvertex} does not apply since the domain is not spiral-invariant.
```

### R4. §10.4, classical fact (1) (l. 1072): GGK chapter for det₃
In Gohberg–Goldberg–Krupnik, Ch. IX ("Regularized Determinants", pp. 159–168) sets up the general extension theory of
regularized determinants. The higher-order determinants det_p, including det₃, are the subject of Ch. XI ("Regularized
Determinants of Higher Order", pp. 187–200), whose stated purpose is to enlarge Ch. IX to higher order. I checked this
against the table of contents and the chapter abstracts. Safe wording:

Old:
```tex
\cite[Ch.~9]{Si}, \cite[Ch.~IX]{GGK}
```
New:
```tex
\cite[Ch.~9]{Si}, \cite[Chs.~IX and~XI]{GGK}
```

### R5. Proof of Proposition P (l. 1291): overfull hbox (2.48pt), so the build is not clean
This is the only overfull box in the build. Moving the identity into a display removes it; I tested this in /tmp, and the
page count stays at 35.

Old:
```tex
gives $\|\Rea(e^{\mu t}\varphi)\|^2=\frac12e^{2at}\|\varphi\|^2+\frac12\Rea(e^{2\mu t}c)$. Integrating,
```
New:
```tex
gives
\[
\|\Rea(e^{\mu t}\varphi)\|^2=\tfrac12e^{2at}\|\varphi\|^2+\tfrac12\Rea(e^{2\mu t}c).
\]
Integrating,
```

### R6. §1.4, method paragraph (l. 227): [Ke] is listed but never cited
`\bibitem[Ke]{Ke}` (Keldysh 1951) appears in the bibliography, but no `\cite{Ke}` occurs anywhere. The text credits
"Keldysh's completeness theorem (see [Ma])".

Old:
```tex
as in Keldysh's completeness theorem (see \cite{Ma})
```
New:
```tex
as in Keldysh's completeness theorem \cite{Ke} (see also \cite{Ma})
```

## Optional suggestions (not required)

1. **Abstract (l. 56) and §1.1 (l. 78), two occurrences:** "which are invariant under spiral similarities but not under
   dilations" → "… but in general not under dilations". The cones are dilation invariant for β = 0 or constant ψ (§1.3,
   after Proposition D, states this correctly). The abstract could also mention ψ ∈ C².
2. **§1.6, pass 2.** In its H2 and H3, blind reconstruction B also proved a version of Corollary F.1 (with an unspecified
   constant C(L)) and qualitative versions of Corollaries G.3–G.4. It did not prove Theorem G in general, G.2, or the
   explicit constants. "Corollary F.1 and Theorem G … by the adversarial audit" is therefore conservative and acceptable.
   If wanted, add "; the blind reconstruction obtained versions of Corollaries F.1, G.3 and G.4 without explicit
   constants".
3. **§1.6, pass 1.** Remark 4.9, the equivalence from hostile Proposition H, was checked only by the adversarial audit and
   the v1 paper audits (STATUS: "hostile only … not used in any proof"). If remarks count as results, write "other than
   Lemma~\ref{lem:flat} and Remark~\ref{rem:equiv}, Proposition~\ref{prop:unit}" and "Lemma~\ref{lem:flat} and the
   equivalence in Remark~\ref{rem:equiv}, whose proofs were supplied by the adversarial audit,".
4. **§1.6:** "the adversarial audit re-certified Corollary~\ref{cor:explicit} with separately written interval code".
   The independent script certifies the τ bounds, the tiling and the gradients. It checks the containment Σ_β ⊂ P_I only
   by sampling (Remark 10.25 says so), and its last interval ends at the double nearest 1.15, which lies 8.9·10⁻¹⁷ below
   1.15. Suggest "re-certified the bounds of Corollary~\ref{cor:explicit} … with a sampled check of the containment".
5. **Corollary 10.23(d):** "every operation is rounded outward by the relative amount $10^{-12}$". In the code the padding
   follows either a single operation or a short chain (at most about 6 operations) on nonnegative quantities. The error
   per padded step is below 10⁻¹⁵, so rigour holds, but "every step" would be more accurate. The box enlargement in the
   code is 10⁻¹²(1+|lo|+|hi|) per coordinate, which is at least what the paper states.
6. **Remark 10.25:** "for all $\beta\in[1,1.15]$". The blind reconstruction's double-precision gauge covered
   β ∈ [0.99, 1.15].
7. **Remark 11.1:** e(r) is defined only for r < r₀. Write "for $17t<R$ and $4t<r_0$" and "$17\rho_0<R$ and
   $4\rho_0<r_0$".
8. **Lemma 10.10 (l. 989):** take χ₀ real, as in l. 935 and l. 1009. Realness is used in the formula for
   \overline{Dϑ_n}.
9. **Proposition 10.20 proof (l. 1208):** "By Fubini's theorem this holds on a set of positive area, so
   tan θ_g ≥ |β| sin ϑ₁". Applying the circle argument to a band ϑ₁′ ∈ (ϑ₁ − δ, ϑ₁ + δ) gives τ_g ≥ |β| sin ϑ₁ − ε on a
   set of positive area, which is the precise form of this step.
10. **Lemma 10.16:** add "if f ≡ 0 there is nothing to prove", since the proof factorizes f.
11. **§1.3 and Theorem Y:** a "trigonometric polynomial" here has arbitrary real frequencies ν_k − ν_l, so the limit
    profile is almost periodic but not periodic. Saying "with real frequencies" once would prevent misreading. The
    statement itself is correct.
12. **Underfull vbox on p. 6** (badness 10000, while \output is active). Cosmetic and pre-existing.
13. **Not paper text:** item 1 of STATUS's "V3 flagged items" mischaracterizes the constructor's argument; see R1.

## Record of checks

**Lemma 10.11 (priority).** The phases e^{iν_k(s−1)} are absorbed into c_k with ‖c_k‖ = ‖q_k‖. The Gram matrix
G_kl = ∫₀¹ e^{i(ν_k−ν_l)u} du is Hermitian and does not depend on the window position s. It is positive definite because
distinct exponentials are linearly independent on (0,1), so g₀ > 0. Vector-valued coefficients are handled by expanding
the c_k in an orthonormal basis: Σ_j Σ_{k,l} G_kl a_{kj} ā_{lj} ≥ g₀ Σ‖c_k‖². This is correct.

**Uses of Lemma 10.11 in Theorem Y** are correct:
- the two-sided bounds c|s|^{2n}e^{(2+2a)s} ≤ H ≤ C|s|^{2n}e^{(2+2a)s};
- the choice of s_*;
- the bound for N_h, with Lemma 2.1 for the middle range;
- G(s) = Σ⟨q_k,q_l⟩e^{i(ν_k−ν_l)s}/(2+2a+i(ν_k−ν_l)) ≥ e^{−(2+2a)}c_Q > 0.

The limit is N_h(0,e^s) − Π(s) → 0 with Π(s) = log(2^{2+2a}G(s+log 2)/G(s)), the logarithm of a ratio of positive
trigonometric polynomials. The error is O(1/|s|), and O(e^{(σ−a)s}) when n = 0. Statement and proof agree.

**Section 10, line by line.** Everything listed here is correct:
- Lemmas 10.1–10.3; the identities (10.6)–(10.9); Lemma 10.8;
- Theorem S (a)–(d): Fredholm of index 0, [RS, VI.14], symmetries, location, resolvent bounds; Remark 10.9;
- Lemma 10.10; Theorem X (Laplace transform, contour shift, Plancherel);
- Lemmas 10.13–10.17: ν_k ≥ k/4, the embedding, block linearization, the scalar inequality ≤ 9|z|^q, the rank-one det₃
  identity, Hadamard quotients;
- Lemma 10.17 in its new formulation: Phragmén–Lindelöf with exponent α = π/(2θ₀) > 2 ⇔ θ₀ < π/4, and the Plancherel
  bound ∫dτ/((1+σ)²+τ²)² = π/(2(1+σ)³);
- Theorem U, Corollary U.1 (m_X from Lemma 10.2) and Remark 10.18;
- Lemma 10.19 (a)–(e); Theorem U′ (the factor e^{(1+2‖g‖∞)Re μ}, and (1+|μ|)² ≤ 8(|μ|²+1/4));
- Propositions 10.20 and 10.21, Corollary 10.22;
- the chart formula (10.24) with f = 4/((1+r²)²+4β²r²);
- the radial monotonicity in (b): the derivative −(1+c²)+βcψ′ is below −(1−|c|)² when |βψ′| < 2;
- Lemma 10.27: [GT 8.12] gives H², then [GT 9.15] gives W^{2,p}, with uniqueness from [GT 9.17] at p = 2;
- Proposition P: |C| < A for ν ≠ 0, A + Re C = ‖Re φ‖²/(1+a) for ν = 0, the constancy criterion and periodicity, and
  liminf N > 0;
- Remark 10.28, whose example is labelled numerical, with existence stated as unproved.

**Corollary 10.23, reruns.** Both runs used `OMP/OPENBLAS/MKL_NUM_THREADS=1`, `nice -n 10`, and no bytecode written to
`code/`.
- `certify_gauge.py`: 160 s. The output equals `code/certify_gauge_output.txt` (md5 f9911a89…). It gives τ ≤ 0.9035,
  0.9377, 0.9717, 0.9972 (OK) and 1.0141 on [1.15, 1.17] (FAIL), the tiling 144/144, gradient errors ≤ 1.17·10⁻¹⁵, and
  containment F ≤ −1.31·10⁻².
- `independent_certificate_check.py`: 140 s. The output equals the stored file (md5 d2170501…). It gives 0.8903, 0.9235,
  0.9565, 0.9811, and containment margins 8.6–9.2·10⁻³.

**Corollary 10.23, rigour of the code** (checked by reading the code):
- The τ² enclosure is sound: each padded step is either one correctly rounded operation or a few operations on
  nonnegative terms. Monotonicity in β and r² is used correctly (f_hi at (r²_lo, b₁), f_lo at (r²_hi, b₂), x² has its
  maximum 1 at r² = 1). The ±10⁻¹⁰ margin on G covers both the rounding of G ∓ EG and the exact gradient error.
- The sub-triangle boxes cover every triangle (m = 16, so i/m is exact in binary).
- The β-subintervals share exact double endpoints. The first interval starts at the double 0.99 < 1, and the last ends at
  nextafter(1.15) > 1.15.
- The containment Lipschitz constants L_z and L_β are correct, with sample spacing ≤ 2·10⁻⁵, 41 values of β, and the
  ρ-range enlarged by hs.
- The tiling degree argument is correct; its float cross-product step is the subject of R2.

**Remark 11.1.** E_f = −|w′|a′(|w′|)·w′ ≤ e(|w′|)|w′|. This gives η ≤ 4e(4t), and Corollary 9.5 with 5.76·4 = 23.04
applies (requiring 4e(4ρ₀) ≤ 4/33). The example a = u/log log(1/r) checks out: ∫ r|a′| dr/r = 1, and |∇f| = 1/log log
for y′ ⊥ u. "We expect … not checked" and "heuristic … no proof" are labelled. The remaining problem is R3.

**Credit and citations.**
- Agmon–Nirenberg, Kondrat'ev and Keldysh are credited as methods known in substance, and the statements are "new as far
  as we can tell" (Theorem X is known in substance).
- [RS, Thm VI.14] is the analytic Fredholm theorem; [Ti, §5.61] is Phragmén–Lindelöf in a sector (p. 177); [Ti, §8.24] is
  Hadamard factorization (p. 250), with §8.22 giving the convergence exponent.
- [GT, Thm 8.12] (global W^{2,2}) and [GT, Thm 9.15, Lemma 9.17] (W^{2,p}) are consistent with standard use.
- [Si, Ch. 9] covers regularized determinants and [Si, Ch. 1] Weyl's inequality.
- [GGK]: see R4.
- §1.6 matches `AUDIT.md` for Proposition D, Lemma 4.6, Corollary F.1 and Theorem G; see R1 and optional items 2–4.

**Versions 1–2.** `git diff 768c7c96 eab4d9cc` (v2 revision 1 against v3) has no hunk between v3 l. 245 and l. 842, so
§§2–9 are byte-identical to the final version 2. The front-matter hunks, §11 (Problem 3, Lemma M, Remark 11.2,
constraints) and the new bibliography entries are consistent with the body. Proposition D's following paragraph now
points to the vertex analysis. The parts of §§2–9 used in §§10–11 are Definition 1.3 (η), Theorem E, Remark 9.4 and
Corollary 9.5; their statements match those uses.

**Formalities.**
- The scratch build in /tmp/audit1_v3_build (4 passes, `nice -n 10`) exits 0 with no undefined references. It has one
  overfull hbox (R5) and one underfull vbox (p. 6).
- PDF: Title "The boundary doubling index at conical points of Lipschitz domains", Author "Curated by Paata Ivanisvili",
  empty Creator and Producer, 35 pp.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are exact.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- There are no company names other than in that mandated sentence, and no e-mail addresses.

## Files in `code_audit1_v3/`
- `rerun_certify_gauge.txt`, `rerun_certify_gauge.status.txt` (exit 0, 160 s, empty stderr): rerun of
  `code/certify_gauge.py`.
- `rerun_independent_check.txt`, `rerun_independent_check.status.txt` (exit 0, 140 s, empty stderr): rerun of
  `code/independent_certificate_check.py`.
- `check_polygon_exact.py` / `.txt`: the exact version of the star-shapedness test (R2).
- `apply_fixes_check.py` / `.txt`: uniqueness of the old texts R1–R6 and a clean scratch build with all fixes applied.

## Confirmation round (version 3, revision 1)

**Inputs.**
- Commit 0536f9b0, the working tree's `main.tex` (md5 71dd587d97faa833618625687d5992a8, identical to the commit) and
  `main.pdf` (md5 332149adbfa11a0df22000cf8d10813e, working tree), 36 pp.
- `git diff eab4d9cc 0536f9b0 -- main.tex`: 17 hunks, all listed in the fix table of `STATUS.md`. The commit changes only
  `main.tex`, `STATUS.md` and `STATE.md`. The code md5s are those of revision 0, so the round-1 reruns of both
  certificate scripts still apply.
- I judged audit 2's merged changes from the diff and the fix table alone. I did not open `AUDIT_paper_2_v3.md` or
  `code_audit2_v3/`.

### Verdict: **PASS**

No fix remains. Every required fix is applied, no change introduces an error, and the build and formalities are clean.

**Required fixes.**
- **R1 (§1.6).** It now reads "the proof of Lemma 10.11 through the Gram matrix, with the explicit constant g₀ (the
  positivity of c_Q, which is all that Theorem Y uses, was proved in the original write-up by a compactness argument on a
  torus and confirmed by both checks)". This is audit 2's merged wording. It credits the original proof as complete,
  which matches `constructor_C.md` Lemma 3.2, the hostile verdict VALID and the blind reconstruction's R2. "All that
  Theorem Y uses" is correct: its proof uses only c_Q > 0 and the upper bound C_Q.
- **R2 (Corollary 10.23(a)).** My wording is adopted verbatim: exact checks of the orientations and the edge chain, and
  the cross products in double precision, exceeding 10⁻². A new first sentence of the proof says what is exact (the
  orientations, the edge chain and the gradients), what is outward-rounded interval arithmetic (the bound in (d)) and
  what is plain double precision (the cross products and the values of F_β). This matches the code.
- **R3 (Remark 11.1).** Verbatim. The Euler defect now includes the term −|y′|²φ′ψ, and the remark now says that
  Corollary 9.5 fails only "in these coordinates" and that Section 10 does not apply because the domain is not
  spiral-invariant.
- **R4.** The citation is now [GGK, Chs. IX and XI].
- **R5.** The identity in the proof of Proposition P is displayed, and the build has no overfull box.
- **R6.** §1.4 now reads "Keldysh's completeness theorem [Ke] (see also [Ma])". [Ke] is cited once, and all 25
  bibliography keys are cited, with none missing.
- `code_audit1_v3/confirm_r1.txt` shows that each old text is gone and each new text occurs exactly once.

**Merged audit 2 changes and other edits: no new error.**
- **§1.3, "resolvent bounds outside every larger double sector".** Correct. Theorem S(c) gives bounds on Γ_{θ₀} for every
  θ₀ > θ_*, and S(d) gives bounds in every strip |Re μ| ≤ γ < γ₁. The former "outside it" overstated, since these
  constants degenerate at the sector itself.
- **Corollary 10.23(a), the covering argument.** The dropped clause about interior edges was not needed. The
  winding-number argument is complete as written: the triangle boundaries sum to ∂P_I as chains, and each positively
  oriented triangle has winding number 0 or 1 about z.
- **Corollary 10.23(d).** "Every operation, or short chain of operations on nonnegative quantities" matches the code.
- **Remark 10.25.** The blind check's range is now [0.99, 1.15].
- **Remark 10.28 and §11, the case β = 2.** "No gauge has θ_g < π/4" now rests on Proposition 10.20, which is correct:
  2/√1.64 ≈ 1.56 > 1. The value 52° stays labelled as numerical.
- **My optional items adopted:**
  - 1: "in general not under dilations" in the abstract and §1.1. The abstract also adds ψ ∈ C², matching
    Proposition D's ψ ∈ C²(ℝ/2πℤ).
  - 3: Remark 4.9 is now listed with Lemma 4.6.
  - 4: the re-certification is limited to the bounds, with a sampled containment check.
  - 6, 7, 8 and 10.
  - 9: the band argument in Proposition 10.20 is correct. The ϑ whose circles lie in Σ form an open set. For almost
    every circle near ϑ₁, τ_g ≥ |β| sin ϑ₁ − ε on a set of positive length, so Tonelli's theorem gives positive area.
  - 11: "real, possibly incommensurable, frequencies".
  - 13: the STATUS flagged item.
- **Not adopted:** optional item 12 (the underfull vbox on p. 6). This is acceptable.

**The optional pass-2 adaptation and the account in §1.6.**
- **Correction to my optional item 2.** Blind reconstruction B's H2 is proved "with the explicit bound"
  (`blind_reconstruction_B.md`, l. 17 and l. 487). It reads sup N_h ≤ 2e^{C(L)Σβ_j}N_h with C(L) = 41√(1+L²) from H1.
  So "without explicit constants" would have been wrong for Corollary F.1. The writer's sentence, "a version of
  Corollary F.1 and qualitative versions of Corollaries G.3 and G.4", is accurate.
- **The rest of §1.6** matches `AUDIT.md` and the pass records:
  - pass 1 includes the hostile-only items Lemma 4.6, Remark 4.9 and Proposition D;
  - pass 2: Theorem F was confirmed by both checks, and F.1 and G with G.2–G.4 by the hostile audit;
  - pass 3: the blind list S, X, Y, U, U′, U.1, 10.20, 10.21, P and 10.22, and Corollary 10.23 in double precision;
  - "each version … two further audits" holds for versions 1–3;
  - the Gram-matrix proof, the formulation of Lemma 10.17 and Remark 11.1 are indeed "covered only by the two audits of
    its present version"; this report checked all three.

**Build and formalities.**
- Builds: scratch builds in /tmp/audit1_v3r1_build and /tmp/audit1_v3r1_confirm, each with 4 passes of
  `timeout 600 nice -n 10 pdflatex`.
- Log: every pass exits 0. There are no errors, undefined references, LaTeX warnings, overfull boxes or rerun requests.
  The only message is the earlier cosmetic underfull vbox on p. 6.
- PDF: 36 pp. (five bibliography entries move to p. 36); Title the paper title; Author "Curated by Paata Ivanisvili";
  Creator and Producer empty. The text of the working-tree PDF equals the fresh build's.
- Source: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are exact. The acknowledgment
  "This work was done with Grok Bot and Cursor agents." appears exactly once.
- No company or product names appear in the PDF text or the source beyond that sentence.

**Files.** `code_audit1_v3/confirm_r1.py` / `.txt` (exit 0, "ALL CHECKS PASS").
