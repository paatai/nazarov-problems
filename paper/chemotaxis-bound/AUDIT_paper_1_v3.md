# Paper audit 1 — version 3 of `paper/chemotaxis-bound/`

Audited: `main.tex` md5 `3abfb3fab4e15a959fcc6e83e0390a75` (commit `b2cea8f8`); working-tree `main.pdf` md5
`eecbc73da71451f0a31cb1cb1e5a8b46`, 31 pages, text identical to a fresh build of this `main.tex`.
Sources: `STATUS.md` (section "Version 3"), and in `targets/chemotaxis-bound/`: `constructor_C.md`, `audit_hostile_C.md`,
`blind_statements_C.md`, `blind_reconstruction_C.md`, `AUDIT.md` (coordinator's verdict, third pass).
Script: `code_audit1_v3/check_fixes.py`, output `code_audit1_v3/check_fixes_out.txt`.

## Verdict: PASS WITH FIXES

The mathematics of Section 8 and of the version-3 changes in Section 7 is correct. Every inequality, quantifier and cited
hypothesis was checked, and no error affects a stated result. Theorem I, with Corollary B, does give the exact order
γ^{1/4}; Theorem J gives C_F ≤ 0.655; Proposition 8.18 is proved. Five required fixes remain:

- two printed numerical claims are false because of rounding (R1, R2);
- the one-pass markers of Section 8 are incomplete (R3);
- an undefined symbol appears in the statement of Lemma 8.11 (R4);
- hostile fix m9, which §1.9 reports as incorporated, was not made (R5).

Each fix is given below as an exact Old/New pair. Each Old occurs exactly once in `main.tex`, and still exactly once when
the fixes are applied in the order listed. The copy with all eleven pairs applied builds cleanly: four pdflatex passes,
0 errors, 0 warnings, no undefined references, no bad boxes, no "??", 31 pages. The patched passages were read in the
`pdftotext` output.

## Required fixes

**R1. Proof of Proposition 8.12, monotonicity (line 1029).**

The printed expression is not an upper bound. With v_* = ((1+r_1)/2)u − √2, the derivative equals
4/u − 0.426777(0.211681u − 0.643625). All three printed coefficients are rounded in the unsafe direction: at u = 10 the
derivative is −0.228722, while the printed "upper bound" is −0.228847.

The conclusion survives: the corrected bound below is negative at u = 10 and decreasing in u. The constructor wrote "has
u-derivative ..."; the paper's "is at most" is new in version 3.

Old:
```
is at most $4/u-0.4268(0.2117u-0.6436)$
```
New:
```
is at most $4/u-0.4267(0.2116u-0.6437)$
```

**R2. Remark 7.4(d) (line 621), [Numerical.].**

`code/radial_bound/check_Fprime_out.txt` covers exactly the grid of the remark: γ ∈ {10², 10³, 10⁴}, x from 0.6 to 1.5,
and 10⁻³ ≤ u ≤ 10. It gives "max ratio 0.21705" (at x = r_1, u = 10), which exceeds the printed 0.217.

Old:
```
is at most $0.217$ times the bound of Theorem~\ref{thm:F}
```
New:
```
is at most $0.2171$ times the bound of Theorem~\ref{thm:F}
```

**R3. One-pass markers in Section 8.**

The paper defines † as "checked by one pass only". Version 2 applied it to the lemmas of a proof checked only by the
audit (Lemmas 7.6–7.8 and Proposition 7.9 behind Theorem G), even though the blind reconstruction proved the theorem
itself with lemmas of its own.

Three items of Section 8 have no counterpart in `blind_reconstruction_C.md`:
- Lemma 8.11 (tail);
- the explicit bound ε(γ) of Proposition 8.12;
- Lemma 8.16 (density at the target).

Remark 8.17(e) says the blind used other arguments "in place of" Lemmas 8.11 and 8.16, and §1.9 says it proved
Proposition 8.12 "with an absolute constant at most 570 in place of ε(γ)". Moreover, the bound A(γ) ≤ 7.76γ^{1/2} of
Lemma 8.16 is derived from the marked value ε(γ) ≤ 51.4. Yet all three items are unmarked, and §1.9 says the proof of
Theorem I "uses no statement marked † except the numerical bound ε(γ) ≤ 51.4".

The other ingredients do have blind counterparts, with constants at least as good: Corollaries 8.7 and 8.13 and
Lemmas 8.9, 8.10, 8.14 and 8.15 (blind §4, Steps 1–3 and 6). Theorem I itself is correctly unmarked (see "Markers"
below).

After R3b and R3c, the proof's phrase "This proves the first two sentences" still refers to the two sentences before
"Moreover".

R3a (Lemma 8.11). Old:
```
Let $\gamma\ge100$, $a\in[a_1,1)$ and $r_0\in(a,1]$, and put
```
New:
```
\onepass{} Let $\gamma\ge100$, $a\in[a_1,1)$ and $r_0\in(a,1]$, and put
```
R3b (Proposition 8.12). Old:
```
restricted to $[\frac14,\infty)$, has a density at most
```
New:
```
restricted to $[\frac14,\infty)$, has a density bounded by an absolute constant. \onepass{} More precisely, this density is at most
```
R3c (Proposition 8.12). Old:
```
In particular this density is bounded by an absolute constant. \onepass{} Moreover,
```
New:
```
Moreover,
```
R3d (Lemma 8.16). Old:
```
Let $\gamma\ge100$, $a\ge a_1$ and $r_0>a$. Then the law
```
New:
```
\onepass{} Let $\gamma\ge100$, $a\ge a_1$ and $r_0>a$. Then the law
```
R3e (§1.9, "Results added in version 3"). Old:
```
it did not reproduce the value $51.4$ or the monotonicity of $\varepsilon$, which are therefore marked~\onepass.
```
New:
```
it did not reproduce the bound $\varepsilon(\gamma)$, its value $51.4$, its monotonicity, or Lemmas~\ref{lem:tail} and~\ref{lem:densitya}, which are therefore marked~\onepass.
```
R3f (§1.9, last paragraph). Old:
```
The proof of Theorem~\ref{thm:I} uses no statement marked~\onepass{} except the numerical bound $\varepsilon(\gamma)\le51.4$ of Proposition~\ref{prop:iii}, which enters only its constants; the statement of Theorem~\ref{thm:I} was proved independently, with smaller constants, by the blind reconstruction of the third pass.
```
New:
```
The proof of Theorem~\ref{thm:I} uses no statement marked~\onepass{} except Lemmas~\ref{lem:tail} and~\ref{lem:densitya} and the explicit bound $\varepsilon(\gamma)$ of Proposition~\ref{prop:iii}, whose numerical value $\varepsilon(\gamma)\le51.4$ enters only its constants; the statement of Theorem~\ref{thm:I} was proved independently, with smaller constants and lemmas of its own, by the blind reconstruction of the third pass (Remark~\ref{rem:global}(e)).
```

**R4. Undefined κ in Lemma 8.11.**

The statement uses κ, which is defined only inside the proof of Lemma 7.7 (line 688). Remark 8.17(a) says the proof of
Theorem I does not use that lemma, and §9 uses κ for a different quantity (line 1180).

Old:
```
$v_*:=\kappa\gamma^{-1/2}-\sqrt2$ and $R_*:=(\gamma/4-1)/v_*$
```
New:
```
$\kappa:=\gamma(1+r_1)/2$, $v_*:=\kappa\gamma^{-1/2}-\sqrt2$ and $R_*:=(\gamma/4-1)/v_*$
```

**R5. Hostile fix m9 was not made, but §1.9 lists it as incorporated.**

`targets/chemotaxis-bound/code_C/check_F2.py` has no annotation; its only commit is the constructor's (`6ed6ca5c`). It is
also not among the scripts copied to `code/radial_bound/`, so no file of the paper is affected.

The pair below makes §1.9 accurate. The alternative, annotating that script outside the paper, would make the current
sentence true.

R5a. Old:
```
required thirteen minor changes, all incorporated:
```
New:
```
required thirteen minor changes; twelve are incorporated:
```
R5b. Old:
```
an annotation of an underflowing part of a script that is not used here; and the upgrade of the failure of item~(ii) of Section~\ref{sec:itemii} from numerical evidence to a proved statement, by exact scaling (Proposition~\ref{prop:iifalse}).
```
New:
```
and the upgrade of the failure of item~(ii) of Section~\ref{sec:itemii} from numerical evidence to a proved statement, by exact scaling (Proposition~\ref{prop:iifalse}). The thirteenth asks for an annotation of an underflowing part of a script of the third write-up, which is not used here and does not accompany this paper.
```

## What was verified

**1. Section 8, line by line.**

§8.1:
- The squared Bessel process of dimension 2 − 2μ with μ = γ/8, and its scaling.
- The killed density as the h-transform (h(y) = y^μ) of BESQ(2+2μ).
- Lemma 8.1 (Poisson–Gamma mixture).
- Proposition 8.2, i.e. (F2a), p_1 ≤ (2√(2πμ))^{-1}, including sharpness.
- Lemma 8.3.
- Proposition 8.4, i.e. (F2b), p_1 ≤ (2√e)^{-1}y^{-1/2}.
- Lemma 8.6, the flux bound 2μ ≤ Φ′ ≤ 2μ + (πh)^{-1/2}. Checked: the Laplace transform y^{μ/2}K_μ(√(2λy)) and its ODE,
  the comparison with BESQ(0) via Dambis–Dubins–Schwarz on an enlarged space, and the weak-* selection.
- Theorem J: C_F = (1 + √(2/π)γ^{-1/2})e^{-1/2} ≤ 0.655, with the other case
  (1.5271/(2√(2π)))γ^{1/2} ≤ 0.305γ^{1/2}.
- Corollary 8.7 and Remark 8.8.

§8.2:
- Lemma 8.9: the Girsanov bound at any level a ≥ r_1, using V ≥ −(γ/2+1).
- Lemma 8.10: ℓ = 16γ⁻², maximum 4.4079 at w = 1 + √5, e^{0.1632}, 0.0915.
- Lemma 8.11:
  - the drift is at most −v_* on [a, R_*], and R_* > 1;
  - the exit probability through the top, from the scale function;
  - the pathwise comparison and the Gaussian tail.
- Proposition 8.12: the Markov property at t − ℓ, v_* ≥ 7.12, the reduction to 1 − a ≤ 0.2929, and the monotonicity
  (valid after R1).
- The values ε(100) = 51.31 and ε(400) = 0.0148 agree with `code/radial_bound_indep/hc_constants_out.txt` (51.31004629,
  0.01474607749; rigorous supremum 51.361369 ≤ 51.37).

§8.3:
- Corollary 8.13.
- Lemma 8.14: the a.e. form of (firstpassage), with y ↑ a by (D1).
- Lemma 8.15 (bathtub), both cases A ≥ 2 and A < 2.
- Lemma 8.16: τ_a = τ_1 + σ by the strong Markov property, 4C_F ≤ 2.62, and 51.4 ≤ 5.14γ^{1/2}.

§8.4: all six cases of the proof of Theorem I and their constants; they agree with the hostile audit's table.

§8.5: Proposition 8.18 (item (ii) is false by scaling) and the ‡ paragraph.

Section 7:
- Theorem F for all x > 0: the proof uses only that H is nonincreasing.
- Theorem 7.5 via Theorem F, and Remark 7.16 (‡).
- Remark 7.4(e) matches the blind's linear averaging (2/m(B) in place of 4/m(B)).

**2. Hostile fixes m1–m13 (`audit_hostile_C.md` §9).**

- m1–m7 are applied:
  - m2 as a direct ODE check;
  - m4 as 1.5271;
  - m5 as "exponential";
  - m6 in Case 2;
  - m7 in Remark 8.17(a).
- m8 is disclosed in Remark 11.3; the stated constants are unchanged, and the proof is not reproduced.
- m9 is not made; see R5.
- m10 is applied more cautiously than asked: equality of the supremum and the limit is stated only as [Numerical.].
- m11 and m13 are applied in Remark 11.3 and §11.
- m12 is applied as Proposition 8.18.

**3. Erratum (Remark 8.5).** The remark is correct: √x p_1(x,x) = ½√x e^{−x}I_μ(x) → (2√(2π))^{-1} = 0.199471..., so the
supremum is ≥ 0.19947, which refutes version 2's 0.1962. The numbers 0.198255, 0.199459, 0.199471 and 0.198146,
0.199338, 0.199458, 0.199470 agree with `code/radial_bound/check_F2b_out.txt`.

**4. Markers.**

- † is on 11 items (lines 631, 644, 684, 702, 718, 785, 801, 809, 839, 1019, 1306); R3 adds three.
- ‡ is on 3 items (Remark 7.16, Remark 8.8, and the §8.5 paragraph), matching STATUS.md.
- [Numerical.] is on 7 items (lines 621, 774, 854, 911, 968, 1303, 1322).

Theorem I, statement and marker: accurate. The blind proved max{320, 4.46 + 3.10γ^{1/4}}, which implies the printed
bound. Its proof used Lemma 7.7, which is marked †; the blind re-checked that lemma line by line (its §7). The audit
checked the paper's proof, including the ball-arithmetic bound on ε. So the statement is two-pass, and the one-pass value
51.4 affects only how the paper's own proof reaches its constants; after R3f, §1.9 says this precisely.

**5. Consistency.**

- The abstract, §§1.4–1.9 and the organization paragraph agree with Sections 7–11.
- "Results added in version 3" agrees with the blind's record: R1, R2 and R4–R6 proved; R3 for a ∈ [r_1, 1) with 570; the
  erratum found. It also correctly discloses that the blind saw the claims-only summary (`AUDIT.md` lines 60–71).
- Novelty agrees with the verdict.
- Problem 11.4 covers two of the verdict's open items: the two-sided form outside the regime, and whether log γ is
  needed. Problem 11.6 covers the third, non-radial data.
- No reference to a removed label remains.

**6. Build and formalities.**

- The four-pass build is clean in fresh /tmp directories, for both the original and the patched copy.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are as required, and the PDF Author field is
  "Curated by Paata Ivanisvili".
- The sentence "This work was done with Grok Bot and Cursor agents." occurs exactly once, in both the source and the PDF.
- There are no other company or product names, e-mails, URLs or affiliations; the only near-hits are arXiv identifiers and
  the title "NIST Handbook".
- The bibliography entries [BMR], [BS], [DLMF], [Fe] and [JKB] (STATUS item 1) match the standard references.

## Optional suggestions

- S1. Remark 8.8(a): "the first case of the proof loses nothing" could read "the argument of the first case, with this
  choice of h, loses nothing".
- S2. Problem 11.4: "where the lower bound of Theorem D(i) is not available" is exact only for ω = 1. Theorem D(i)
  applies up to 4π(ω+4)γe^{γ/8} ≥ 20πγe^{γ/8}. Consider "where Theorem D(i) does not apply in general".
- S3. Remark 8.5 could add that version 2's consequence "C_F ≤ 0.43" is withdrawn with the value 0.197.
- S4. §1.9 or Remark 8.17(e) could note that the blind re-checked Lemma 7.7, which its proof of Theorem I uses.

## Confirmation of revision 1

**Result: PASS.** No further fix is required.

Audited: commit `e492dcb8`, `main.tex` md5 `ec2d44e6c12e9cd647910256eda2deda` (the working tree is identical);
working-tree `main.pdf` md5 `8b65e9ffb98945129db5071f9a4bc7b1`, 31 pages. Compared against the audited source
`b2cea8f8` (`git diff --word-diff`), and the 14 replacements against `STATUS.md`, "Version 3, revision 1".

(a) **My fixes are in place.** For each fix, the Old string is gone and the New string is present (checked with the
pairs of `code_audit1_v3/check_fixes.py`).
- R1, R3a–R3f and R4 appear verbatim.
- R2 is applied in substance: Remark 7.4(d) gives the bound 0.2171, and the grid now matches the script.
  `check_Fprime.py` uses:
  - for γ = 10², eight values of x in [0.6, 1.5];
  - for γ = 10³, seven values of x in [r_1, 1];
  - for γ = 10⁴, six values of x in [r_1, 0.8];
  - five values of u, from 10⁻³ to 10.

  My original R2 note said the remark's grid was exactly the stored one, which was imprecise; audit 2's correction is
  right.
- R5 is applied in substance. The credits now say "Eleven are incorporated", and the list covers m1–m7 and m10–m13. The
  closing sentence names the other two, m8 and m9, as concerning only material not reproduced here. That matches
  `audit_hostile_C.md` §5 and Remark 11.3. "all incorporated" no longer occurs.

(b) **The other changes are correct.**
- DLMF 8.2.6 is γ*(a,z) = z^{−a}P(a,z), checked on the DLMF page for §8.2; 8.2.7 is the integral representation.
- §1.6 now says Proposition 8.12 is used in the proof of Theorem I, which is true: Lemma 8.16 uses it in two places. It
  also says item (ii) is not needed, which agrees with Remark 8.17(a) and with the Section 8 introduction ("it is not
  used").
- ε(400) = 0.0147 is the correct rounding of 0.01474607749 (`hc_constants_out.txt`). The constructor's output prints
  0.01475, so 0.0148 was a double rounding. My original report wrongly said 0.0148 agreed with the stored value.

(c) **Nothing else changed.** The diff touches 10 source lines in 8 hunks, and every changed word belongs to one of the
14 listed replacements.

(d) **Fresh build** (`/tmp/audit1v3_rev1_confirm`, four pdflatex passes):
- 0 errors and 0 warnings; the only "rerun" lines in the log are rerunfilecheck information lines;
- 0 undefined references, 0 overfull or underfull boxes, no "??";
- 31 pages, with the PDF Author field "Curated by Paata Ivanisvili";
- the acknowledgment sentence appears once;
- the `pdftotext` output is byte-identical to that of the working-tree `main.pdf`.
