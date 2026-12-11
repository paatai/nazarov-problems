# Paper audit 2, version 10 — reflectionless-products (N060)

Curated by Paata Ivanisvili

Audited: commit `bc1f9bbf`; `main.tex` md5 `49c5e905f8ab0be936400ea15d3c1428`; `main.pdf` md5
`bbb52d39d1e56129b34311b9dc88a8db`, 114 pp. Record compared: `constructor_L.md`, `audit_hostile_L.md`,
`blind_statements_L.md`, `blind_reconstruction_L.md`, the end of `AUDIT.md`: the twelfth-pass verdict and the coordinator's correction of
08:40 UTC. The current `AUDIT.md` md5 is `6cd2ca3d93ad8664a7ce40136ce7cdbc`; `STATUS.md` lists `4ecd976c…`, from before the
correction. I did not open the other auditor's report or scratch folder. Scratch files are in `code_audit2_v10/`.

## Verdict: PASS WITH FIXES

Section 17 is mathematically correct and complete. I found no gap in any proof. Two kinds of problems need fixing:

1. **Markers and record.** The paper follows the twelfth-pass verdict but not the coordinator's correction of 08:40 UTC, which was
   appended after the writer finished. Under that correction, the comparison principle, the pinned barriers and the two-row lemma
   are single-pass. The paper presents them as two-pass, unmarked, in §1.13, §1.10 and after Corollary 17.4. There are also
   three smaller record or marker problems:
   - "sharp constant" appears twice without †.
   - "recomputed every suspicious value" overstates what the audit did.
   - The extension of Theorem 17.18 to every minimizer via Lemma `unique` was added in writing but is not marked ‡ or recorded.
2. **One mathematical error, in a remark.** Remark 17.19 states the conjectured continuum gap law with the wrong normalization.
   The bound it calls "plausible" is false numerically.

## Required fixes

Each old string below occurs exactly once in `main.tex`. This was checked by `code_audit2_v10/check_fixes.py`, with its output in
`check_fixes.txt`. With all twelve replacements applied, the scratch copy builds in four passes with exit code 0, 114 pp., and
no warnings, overfull or underfull boxes, or undefined references.

### R1. Single-pass status of the comparison principle, the pinned barriers and the two-row lemma

The `AUDIT.md` correction says: "the comparison principle L.1, the pinned barriers L.1a and the two-row lemma L.H2 are, as statements,
checked by the hostile audit only (single pass)". The blind's routes indeed use none of them:
- R2(a) is proved by convexity.
- R2(b) is proved from R4 and R1 at t=0.
- R3(b) is proved by the four-point inequality.

The paper's proofs of Corollary 17.4, Lemma 17.8 and Theorem 17.12 use them. Theorems 17.14 and 17.16 and Corollary 17.17 use
only Corollary 17.4. By the v7 precedent in §1.13, those three statements keep no marker, because the blind proved them without
these tools. Line 3275 already does this for Corollary 17.5.

R1a (Lemma 17.2):
```
old: Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence.
new: \onepass\ Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence.
```
R1b (Corollary 17.3):
```
old: Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$.
new: \onepass\ Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$.
```
R1c (Lemma 17.11):
```
old: Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$ with
new: \onepass\ Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$ with
```
R1d (§1.13, the two-pass and single-pass lists):
```
old: So Lemma~\ref{lem:equilibria}, the comparison principle with Corollaries~\ref{cor:barrier} and~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging}, \ref{lem:logconvex} and~\ref{lem:tworows}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks. Corollaries~\ref{cor:reflection} and~\ref{cor:mergestab} as stated,
new: So Lemma~\ref{lem:equilibria}, Corollary~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging} and~\ref{lem:logconvex}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks; the proofs of Corollary~\ref{cor:uniqueness}, Lemma~\ref{lem:merging} and Theorem~\ref{thm:HM} given here use the comparison principle, Corollary~\ref{cor:barrier} and Lemma~\ref{lem:tworows}, but the reconstruction proved these three statements without them, so they carry no marker. The comparison principle, Corollaries~\ref{cor:barrier}, \ref{cor:reflection} and~\ref{cor:mergestab} and Lemma~\ref{lem:tworows} as stated,
```
R1e (after Corollary 17.4: the proof given here was checked by the audit only):
```
old: with a proof confirmed by both checks of the twelfth pass; the blind reconstruction proved them by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.
new: and both checks of the twelfth pass confirmed these statements: the audit checked the proof given here, and the blind reconstruction proved them by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.
```
R1f (§1.10):
```
old: exist and are unique up to translation, and a comparison principle holds (Lemmas~\ref{lem:equilibria} and~\ref{lem:comparison} and Corollary~\ref{cor:uniqueness}).
new: exist and are unique up to translation (Lemma~\ref{lem:equilibria} and Corollary~\ref{cor:uniqueness}), and \onepass\ a comparison principle holds (Lemma~\ref{lem:comparison}).
```

### R2. Remark 17.19: the normalization of the conjectured continuum gap law

The measure ν of Theorem 17.18 has mass M⋆ = ν⋆([0,1)) per period. Corollary 17.17 gives the gap γ_r ≥ κ_β²(c_r+c_{r+1})/Σc,
with Σc = M_n ≤ M⋆. So its continuum form is the bound κ_β²·ν({a})/M⋆, not κ_β·ν({a}).

The stated bound is false. Equilibria are invariant under scaling of the weights. The stored output `code/check_L2.txt`
(β=½, p=100, K=300) gives the gap next to an atom carrying ¼ of the mass as 0.4309 × ¼ ≈ 0.108. For ν⋆ = (3/2)m₁ + ½δ₀
plus atoms of small total mass, or for the largest atom of the paper's example (M⋆ = 2, weight ½), the stated bound is
κ_β·½ = 0.125, which exceeds that gap of about 0.108.
```
old: a linear lower bound $\kappa_\beta\nu(\{a\})$ for both gaps next to every atom $a$
new: a linear lower bound $\kappa_\beta^2\nu(\{a\})/M_\star$ for both gaps next to every atom $a$
```

### R3. Sharpness of κ_β is single-pass but appears unmarked twice

§1.13 lists "the sharpness of κ_β" as checked by at most one check. The blind did not address it, and the sharpness step after
the proof of Lemma 17.7 (line 3309) is marked †.
```
old: with the sharp constant $\kappa_\beta$ (Lemma~\ref{lem:riemann})
new: (Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp)
```
```
old: Lemma~\ref{lem:riemann} is elementary, with a sharp constant.
new: Lemma~\ref{lem:riemann} is elementary; \onepass\ its constant is sharp.
```

### R4. §1.13 overstates the audit's high-precision rechecks

`code_hostile_L/t_HM.txt` reads "flagged 927; rechecked 25". The audit also rechecked the 12 worst cases at 50 and 80 digits
(`t_HM2.txt`), the 6 most negative L.9 cases at 40 digits (`t_L9mp.txt`), and 3 large extreme cases. Remark 17.20 states this
correctly ("every case it recomputed").
```
old: and it recomputed every suspicious double-precision value with $40$ to $80$ digits
new: and it recomputed the worst and a sample of the other suspicious double-precision values with $40$ to $80$ digits
```

### R5. The extension of Theorem 17.18 to every minimizer was added in writing

Lemma `unique` states that any two minimizers give translates of each other, and the conclusions of Theorem 17.18 are invariant
under translation. So the extension is correct. However, the record covers only "the limit minimizer" (`AUDIT.md` verdict), and
constructor L lists Lemma `unique` as "not used". The step is therefore an addition in writing that neither check saw, which is
the definition of ‡ in the Markers paragraph. It rests on the † Lemma `unique`, and §1.13 does not list it.
```
old: \onepass\ By Lemma~\ref{lem:unique}, every minimizer of $\cI$ gives a translate of $\nu$
new: \newinpaper\ By \onepass\ Lemma~\ref{lem:unique}, every minimizer of $\cI$ gives a translate of $\nu$
```
```
old: The consequence for product measures in $\R^d$ after Theorem~\ref{thm:NSfalse}, by Theorem~\ref{thm:A}, was added in writing; neither check saw it.
new: The consequence for product measures in $\R^d$ after Theorem~\ref{thm:NSfalse}, by Theorem~\ref{thm:A}, and the extension of Theorem~\ref{thm:NSfalse} to every minimizer by Lemma~\ref{lem:unique} were added in writing; neither check saw them.
```

## Optional suggestions

Each old string listed here also occurs exactly once (`code_audit2_v10/check_optional.txt`).

- **O1. §18 restatements of the extension.** The extension is restated in §18, at "and, by \onepass\ Lemma~\ref{lem:unique}, for
  all of them" and at "by Theorem~\ref{thm:NSfalse} and \onepass\ Lemma~\ref{lem:unique}, their non-atomic part is absolutely
  continuous". These could carry \newinpaper as well, matching how §1.10 repeats the ‡ for the R^d consequence.
- **O2. Remark 17.19 is provable.** With the R2 normalization, the remark's bound follows in a few lines from Corollary 17.17:
  - The gaps of ν_n next to T_n(p_j) are at least κ_β²w_j/M⋆.
  - T_n(p_j) converges to T(p_j), and the atom weights are preserved.
  - Lower semicontinuity of ν on open sets then gives the bound.

  The remark could say "follows … by a limit argument" instead of "is plausible". If the proof is written out, mark it ‡.
- **O3. A stronger form of Corollary 17.17.** The same density argument applied to the first expression in Theorem 17.16(iii)
  gives γ_r ≥ κ_β·max(c_r, c_{r+1})/Σc, that is (DG_{κ_β}). As m → 0 every particle is an atom and the minima tend to 1. This is
  consistent with the numerics: the atom gaps over κ_βW are at least 1.514. It would improve the constants of Theorem 17.18 to
  PLG(4M⋆/κ_β). If added, mark it ‡.
- **O4. Remark 16.15.** Remark 16.15 still says "A proof of \eqref{eq:LG} has to quantify this depletion", followed by the new
  sentence saying that Section 17 proves (LG) by another route. Suggest "A proof along these lines would have to quantify this
  depletion".
- **O5. Theorem `discreteunique` in §1.10.** The † sentence on Theorem `discreteunique` could note that its first statement is now
  confirmed by both checks of the twelfth pass, as said after Corollary 17.4.
- **O6. The blind's form of the third bound.** The blind received the third bound of Theorem 17.16 in the form 2κ_β²max(W,W′).
  The stronger first expression follows from Lemma 17.8, which is two-pass, by the given proof, so §1.13's "with its three bounds"
  is acceptable. A parenthetical would be more exact.
- **O7. `STATUS.md`.** Update the `AUDIT.md` md5 in `STATUS.md`, which is not part of `main.tex`.

## Checks performed

**(a) Section 17 read as a referee, before consulting the record.** Every definition is stated before use, and every proof is
complete and correct.

| Statement | What I verified |
|---|---|
| Lemma 17.1 | Correct; its existence proof uses Lemma `nomerge`. |
| Lemma 17.2 | Index ranges, simplicity, strictness. |
| Corollaries 17.3–17.6 | All four. |
| Lemma 17.7 | The identity for w(u); the ψ_R and ψ_L parts; I(0) = W^{1−β}[(κ^{−β}−1)/β − 1/(1−β)] ≥ 0 iff κ ≤ κ_β; monotonicity of h. |
| Lemma 17.8 | The barrier ρ ∈ Ω; the fields; the Riemann cells inside [0,1); θ + κ_βpℓ = x − ζ; the pinned comparison; part (ii) by reflection. |
| Lemma 17.10 | Log-convexity via Cauchy–Schwarz. |
| Theorem 17.12 | The ε→0 start: the diagonal limit gives η⁰ = (1+1/R_g)^{−1}, strictly monotone. Closedness: the end cases use positive averages; the interior case uses the sign pattern and Lemma 17.11 with a_τ = ψ(u_τ+δ), ρ_τ = R_δ(u_τ). |
| Theorem 17.14 | Steps (a)–(g), including the block cases with 𝒱(1−δ) = 𝒱(δ), the merged energy, continuity at t = 0 via the piecewise-linear transport, the Jacobian −diag(c)^{−1}L_ext, and the implicit-function branch with velocity η. |
| Theorem 17.16 | Parts (i)–(iii) and the ratios. |
| Corollary 17.17 | The density, compactness and uniqueness argument. |
| Theorem 17.18 | Uses Theorem 16.12(a) with κ = 2κ_β², so 4M⋆/κ = 2M⋆/κ_β²; Theorem ND(iv) for the limit minimizer. |

The example constants are also correct: M⋆ = 2, PLG(4/κ_β²), and |S∩[0,1)| ≥ κ_β²/4. The ‡ R^d paragraph is consistent with
Theorem A. The only mathematical error is in Remark 17.19 (R2).

**(b) Markers.**
- The two-pass statements match R1–R6.
- The † marks on Corollaries 17.5 and 17.6, Remark 17.13, Remark 17.15 and the one-atom paragraph are correct.
- The ‡ on the R^d consequence is correct.
- Missing marks are the subject of R1, R3 and R5.

**(c) Consistency.**
- No sentence says that (NS) under (H1), or (LG), is open. I grepped "open" and "(NS)" everywhere, including §§1, 15, 16 and 18.
- The §1.13 record matches `AUDIT.md`, `blind_statements_L.md` and the blind's file list and black boxes (Lemmas `periodic` and
  `potential`, Corollary `periodic`, Theorem 16.12(a), and (NS)), except where R1 and R4 apply.
- Nothing claims that N060 is solved. §18 keeps (H1-loc), a singular non-atomic part, and the full description open.

**(d) Hostile fixes.** All five are applied:
1. Lemmas 16.5–16.8 and Theorem 16.12 are used as confirmed by both checks.
2. Step (d) moves an end point of the block other than the merged particle.
3. Step (b) uses 𝒱(1−δ) = 𝒱(δ).
4. [GK] is credited at the comparison principle and at Corollary 17.4.
5. Remark 17.20 includes the double-precision caveat and notes that the n = 173 case was not rechecked.

**(e) Formalities.**
- The title, the `\author` line ("Curated by Paata Ivanisvili"), `pdfauthor` and the acknowledgment sentence are identical to
  version 9.
- The acknowledgment sentence occurs once, and the only names in the source are in it.
- All 28 URLs are on doi.org. There are no e-mail addresses.

**(f) Build.** I built in a fresh directory, `/tmp/refl_v10_audit2_build_1796978277`, with four pdflatex passes and
SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1.
- All passes exited with code 0.
- The log shows 0 errors and 0 warnings, no undefined references, no '??', and no overfull or underfull boxes.
- The PDF has 114 pp., and its md5 `bbb52d39d1e56129b34311b9dc88a8db` is identical to the committed `main.pdf`.

**(g) Numbers.**
- Every number in Remark 17.20 and item (u) matches the stored outputs: `check_L2.txt`, `stretch_test.txt`,
  `med_adversarial.txt`, `adjacent_atoms.txt` and `hm_test.txt`, `hm_check2.txt`, `hm_check3.txt`, `hm_check4.txt`.
- The import structure described in item (u) is correct.
- My one rerun, `adjacent_atoms.py` at nice 10 with 2 threads, exited with code 0. Its standard output is byte-identical to
  `code/adjacent_atoms.txt` with the warning lines removed (md5 `b5deb5c5f2a01fb820b81424dc2e1a1d`). The warning went to the
  error stream.

## Confirmation of revision 1

**PASS.**

Audited: commit `9dd3a79c`; `main.tex` md5 `876f828f23c7676eb7471dbf3188748c`; `main.pdf` md5
`de6c77b2fe9338d1571cd9f06a1e9184`, 114 pp.; compared with the pre-revision commit `bc1f9bbf`. I did not open the other auditor's
report or scratch folder. Scratch files: `code_audit2_v10/check_rev1.py` with its output `check_rev1.txt`,
`check_rev1_reconstruct.txt` and `builddir_rev1.txt`.

**(a) My required fixes are applied.**
- R1a, R1b, R1c, R1d, R2, R3a, R3b, R4, R5a and R5b appear verbatim, each new string exactly once, and none of the old texts
  remains.
- R1e and R1f are in the other auditor's wording, each exactly once. Both say what my fixes required:
  - R1e: the statements after Corollary 17.4 were confirmed by both checks, the audit with the proof given here and the blind
    reconstruction by convexity.
  - R1f: the comparison principle in §1.10 is split off into its own sentence and marked †.

**(b) None of the 13 changes introduces an error or overclaim.**
- Applying exactly these 13 replacements to `bc1f9bbf` reproduces the committed `main.tex` byte for byte, so nothing else
  changed.
- Ten replacements are my own, and I had checked them before.
- The new abstract sentence (F7) is correct. Corollary 17.17 is for period 1. Dilating a P-periodic equilibrium by 1/P keeps it
  k-reflectionless, since the kernel is homogeneous, and leaves the weights unchanged, so every gap scales by P. Hence the gap
  divided by the period is at least (1−β)^{2/β}(c_r+c_{r+1})/Σc. The old wording was false for periods below 1.
- The R1e wording refers to "the proof above", which is the proof of Corollary 17.4. That proof was checked by the audit, and the
  blind's convexity route is the one in `blind_reconstruction_L.md`. "The real-analytic dependence on the weights keeps its
  marker" remains correct.
- The R1f wording is correct.

**(c) Clean build.** I built in a fresh directory, `/tmp/refl_v10_audit2_rev1_build_1796979863`, with four pdflatex passes and
SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1.
- All passes exited with code 0.
- The log shows 0 errors and 0 warnings, no undefined references, and no overfull or underfull boxes. Its only "rerun" lines are
  package information, and `main.out` is unchanged.
- The PDF text contains no '??'. The PDF has 114 pp.; its author metadata is "Curated by Paata Ivanisvili", and Creator and
  Producer are empty.
- The md5 `de6c77b2fe9338d1571cd9f06a1e9184` is identical to the committed `main.pdf`.

## Confirmation of revision 2

**PASS.**

Audited: commit `55b28811`; `main.tex` md5 `934dcd478bc98261a6501cae65e02b57`; `main.pdf` md5
`4c69a685f6f3427589957031d43e88f8`, 114 pp. I did not open the other auditor's report. Scratch files:
`code_audit2_v10/check_rev2.txt` and `builddir_rev2.txt`.

**The change.** The only change in `main.tex` since `9dd3a79c` removes the comma in "$0\le t\le1-W$, (Lemma~". That comma
was left by my R3a replacement, which did not include the comma before "with the sharp constant", and my check missed it.
- Revision 1 plus this single replacement equals the committed `main.tex` byte for byte.
- The old string is gone, the new string occurs once, and no other "$, (Lemma~" remains.
- The §1.10 sentence now reads correctly: "A one-sided Riemann inequality, … for $0<W\le1$ and $0\le t\le1-W$
  (Lemma~\ref{lem:riemann}; † the constant $\kappa_\beta$ is sharp), shows that …".

**Clean build.** I built in a fresh directory, `/tmp/refl_v10_audit2_rev2_build_1796980092`, with four pdflatex passes and
SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1.
- All passes exited with code 0.
- The log shows 0 errors and 0 warnings, no undefined references, no overfull or underfull boxes, and no rerun request;
  `main.out` is unchanged.
- The PDF text contains no '??'. The PDF has 114 pp., and its author metadata is "Curated by Paata Ivanisvili".
- The md5 `4c69a685f6f3427589957031d43e88f8` is identical to the committed `main.pdf`.
