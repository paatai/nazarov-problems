# Paper audit 1, version 7 — N060

Paper: *Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres*
(`paper/reflectionless-products/`). Paper auditor 1 for version 7, 2026-12-10.

## 1. Header

### Audited files (commit cc260dd5)

The paper folder is unchanged at the current HEAD (8a6c2c00); the two later commits touch only `STATE.md`, another target and
`targets/reflectionless-products/` (`AUDIT.md`, `constructor_H.md`, `code_H/`).

| File | md5 | Note |
|---|---|---|
| `main.tex` | `041ab09f85a27e5f0003c655647b28a2` | 3045 lines |
| `main.pdf` | `342aef49629956f76e9cedb1bb6760dc` | 86 pages, 1,092,295 bytes |
| `STATUS.md` | `33ee263078045e9dd3f08dab94b02709` | top section "Version 7" |
| `code/window_defect.py` | `efd7204b0b29df5163e90c9852330790` | item (r) |
| `code/window_defect_output.txt` | `5ec50b935cbb032e550d9ea0ee18aa44` | item (r) |
| `code/check_windows.py` | `293cf62828565b73b8006809a1cf09fb` | item (r) |
| `code/check_windows_output.txt` | `e027b6655a047daefedf53644d8ae6b9` | item (r) |
| `code/check_prop78.py` | `220c785b5c929a8c19f8feddc03c3dfd` | item (r) |
| `code/check_prop78_output.txt` | `2d6e8246f32fefa4e104b8fe00540cc0` | item (r) |

### Compared with

- Version 6 (FINAL): commit e884e1a6, `main.tex` md5 `9c8ce8e3147f69194a8a59a2bc0d4460`. The diff
  `git diff e884e1a6 cc260dd5 -- paper/reflectionless-products/main.tex` (467 insertions, 35 deletions) was read in full.
- Seventh-pass records in `targets/reflectionless-products/`: `constructor_G.md` (`bf9740bdb3b502f955b068710ebef479`),
  `audit_hostile_G.md` (`5bc7d0ed6fc019862370fdcc9b841d8f`), `blind_statements_G.md` (`a0c6fd2dd85a331ca509be5eaa0a74f6`),
  `blind_reconstruction_G.md` (`58076dbf8de59a52dc640a59eb4df7de`), and `AUDIT.md` at cc260dd5 (`d9e96eb9b205950ccaaf30db5f079784`),
  section "Coordinator's verdict, seventh pass". The working-tree `AUDIT.md` (`b299830d9f6bdf4957ec3ba5829f4a81`) differs only by an
  appended eighth-pass entry; that entry and the eighth-pass files were not used.
- `targets/ROLES.md` (`75d172d33b685f923181b853a76e43d5`).

### Scripts

The three item (r) scripts were rerun single-threaded from a copy in `/tmp`
(`OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`; Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1, mpmath 1.3.0).
No audit scripts were needed, so `code_audit1_v7/` was not created.

Not opened: `AUDIT_paper_2_v7.md` and the other auditor's folder. No git write command was run.

## 2. Verdict: **PASS WITH FIXES**

The new mathematics (§1.9 and Section 14) is correct under the standing assumption of Section 14. I found no gap in the limit
interchanges without (H1), and no cited result that needs (H1). The lists of statements that lose (H1) are correct, and so is the
vacuity claim for Theorem R(c) and Propositions 12.5 (FAT) and 12.6 (TH). The formalities pass, the clean rebuild reproduces `main.pdf`
byte for byte, and the three item (r) scripts reproduce their stored outputs exactly.

Two things need fixing, both in wording. §1.9 does not exclude ν = 0 (fix 1). Two passages of the verification record say that the
blind reconstruction proved Proposition WI, while it proved the window identity only for its own class of intervals, as the coordinator's
verdict records (fixes 2 and 3). No proof, number or marker changes.

## 3. Required fixes

### Fix 1 — line 481 (§1.9, standing assumption)

Old:

```latex
In this subsection $\nu$ is $k$-reflectionless, with no further assumption, $S=\supp\nu$,
```

New:

```latex
In this subsection $\nu\ne0$ is $k$-reflectionless, with no further assumption, $S=\supp\nu$,
```

Why: by the definition at line 111 (restricted growth and ℓ_ν(g) = 0 for mean-zero g), the zero measure is k-reflectionless, and "not a
single atom" does not exclude it. With ν = 0 allowed, two statements of §1.9 are false:

- Proposition WI (lines 493–499) asserts a *unique* c, but for ν = 0 every c ∈ ℝ satisfies (1.6).
- The paraphrase of Proposition 14.22 in the †-paragraph of line 545, "If $\nu([-R,R])=o(R^{\beta/2})$, then $\nu$ is a single atom",
  fails for ν = 0.

Section 14 is correct, because its standing assumption (line 2445) is "$\nu\ne0$ is $k$-reflectionless", and the proof of WI uses it:
its first step, "By Theorem F, ν is not finite", needs ν ≠ 0, since Theorem F is stated for ν ≠ 0. Constructor G's Proposition 2.5 and
the blind statements also assume ν ≠ 0. No other statement of §1.9 changes meaning; "if ν ≠ 0" in Corollary V* becomes redundant and can
stay.

### Fix 2 — line 582 (§1.12, "Results added in version 7"), two sentences

(a) Old:

```latex
So Proposition~\ref{prop:WI}, Theorems~\ref{thm:IPs} and~\ref{thm:Ts}, Corollaries~\ref{cor:ACs} and~\ref{cor:Ms}, the first statement of Corollary~\ref{cor:Vs} and Proposition~\ref{prop:FE} were confirmed by both checks, and the statement in $\R^d$ in Corollary~\ref{cor:Ms} follows from Theorem~\ref{thm:A}.
```

New:

```latex
So Theorems~\ref{thm:IPs} and~\ref{thm:Ts}, Corollaries~\ref{cor:ACs} and~\ref{cor:Ms}, the first statement of Corollary~\ref{cor:Vs} and Proposition~\ref{prop:FE} were confirmed by both checks, and so was Proposition~\ref{prop:WI} in the form proved by the reconstruction, for intervals whose endpoints have finite upper density or are screened by a gap (Remark~\ref{rem:blindroutes}(b)); the statement in $\R^d$ in Corollary~\ref{cor:Ms} follows from Theorem~\ref{thm:A}.
```

(b) Old:

```latex
the reconstruction proved these three statements without them, so they carry no marker.
```

New:

```latex
the reconstruction proved Corollary~\ref{cor:ACs} and Proposition~\ref{prop:FE}, and Proposition~\ref{prop:WI} in this form, without them, so these three statements carry no marker.
```

Why: the blind reconstruction proved the window identity only for intervals whose endpoints are "good" (ν([e−h,e+h]) ≤ Mh for small
h) or are screened by a ν-null interval (`blind_reconstruction_G.md`, Definitions 3.1 and 3.3, Proposition 3.5). It did not prove the
identity for every window (a,b] with admissible endpoints, which is the class in Proposition WI. The coordinator's verdict records exactly
this: "Verified by two passes, all without (H1): the window identity (Proposition 2.5; the blind's own form for good or screened
windows)". The paper itself says so at line 500, in Remark 14.27(b), and earlier on line 582 ("along the way it proved
Theorem T*(i),(ii), the window identity in its own form, …"). Only the two sentences above drop the qualification.

With the qualification stated, WI can stay unmarked, as the verdict implies. The marker rule at line 584 assigns † "as listed above",
and the list then says what each check proved. Marking the extension to all windows with † would also be correct, but it is not needed
and is more invasive. The other two claims in these sentences are accurate. The blind proved AC* with its own maximum principle (blind R3,
Proposition 6.1) and FE with the bound ρ ≤ C(t−x)^σ (blind R6, Lemma 8.1), without the marked statements.

### Fix 3 — line 2787 (Remark 14.27, first sentence)

Old:

```latex
proved Proposition~\ref{prop:WI}, Theorems~\ref{thm:IPs}
```

New:

```latex
proved Proposition~\ref{prop:WI} for the intervals described in (b), Theorems~\ref{thm:IPs}
```

Why: this is the same overstatement as in fix 2; item (b) of the same remark describes the intervals correctly.

All old strings above were checked to occur exactly once in `main.tex`.

## 4. Optional suggestions

1. **Line 121 (§1.2):** "Without (H1), every $k$-reflectionless measure satisfies an integrated form of this identity on intervals
   with admissible endpoints (Proposition WI)." Proposition WI excludes single atoms (and, after fix 1, ν = 0). For these the identity is
   trivial (hostile G, O1), but the paper does not say so. Suggest "every $k$-reflectionless measure that is not a single atom
   satisfies …".
2. **Lines 582 and 2791, the size of the defect:**
   - §1.12 has "including the exact defect $\Theta g(0)$".
   - Remark 14.28(a) has "exactly by the defect $\Theta g(0)$ of Lemma~\ref{lem:defect}".

   The defect of Lemma 14.11 is $a^2\Theta g(0)$, here $A^2\Theta g(0)$, as the displayed prediction in Remark 14.28(a) says. For
   (A,B) = (2,1) the script prints 4Θ. Suggest "$A^2\Theta g(0)$" in Remark 14.28(a), and "the exact defect of
   Lemma~\ref{lem:defect}" in §1.12.
3. **Line 2791, Remark 14.28(a):** "and $g\in\{1,t,t^2\}$". As item (r) states, g = t and g = t² were used only for
   (A,B) ∈ {(1,0),(1,1)} on three of the six windows, so 126 = 3·(30 + 12). Suggest "for $g=1$, and in some cases also for $g(t)=t$
   and $g(t)=t^2$ (item~(r))". Separately, the script's "relative error" is |Γ − pred|/(1 + |pred|); this is harmless.
4. **Line 582:** "by quadrature for $t_+^{\sigma-1}\dd t$ alone and mixed with $t_+^\sigma\dd t$". The 126 cases also include
   $t_+^\sigma\dd t$ alone, (A,B) = (0,1). This is not an overclaim.
5. **Line 2847 (§15, discussion of Problem 3):** "Without \eqref{eq:H1}, the field need not be constant $\nu$-almost everywhere, but
   …" is carried over from version 6. Version 7 knows that W_ν = c ν-almost everywhere off A′ († Remark 14.17), and no example of
   non-constancy is known, but "need not" reads as a claim that such examples exist. Suggest "Without \eqref{eq:H1}, the field is
   known to be constant $\nu$-almost everywhere only off $A'$ (Remark~\ref{rem:FEfield}), but …".
6. **Markers of the ℝ^d sentences (STATUS item 3):** the sentences in T* and M* are unmarked, the one in V* carries †, and the one in
   IP* carries ‡. All four follow from the statement on the line by Theorem A. The choices follow the verdict, which names
   Corollary 4.2 with its ℝ^d sentence and the ℝ^d form of R4, but not that of V*. They are defensible, and §1.12 lists them. If kept,
   §1.12 could also say that the statement in ℝ^d in Theorem T* follows from Theorem A, as it does for M*.
7. **Proposition 14.22, Corollary 14.24 and Remark 14.28(c):** these use S for a positive parameter ("Fix $S>0$ and let $R\ge2S$",
   "$\lambda^j\ge S$", "$C_0S\eps(R)$"), while S = supp ν throughout Section 14 (line 2445). Suggest another letter.
8. **Remark 14.21 (line 2729) and line 545:** "Lemma~\ref{lem:dirichlet} … hold[s] without \eqref{eq:H1}" is meant for
   k-reflectionless ν, which is the standing assumption of Section 14 and §1.9. Lemma 11.12 itself is stated for measures that need not
   be reflectionless. Adding "for $k$-reflectionless $\nu$" would rule out the other reading.
9. **Line 547:** Corollary W is listed among the † statements without (H1). It also follows from the two-pass statements T*(iii),
   Theorem F, M* and V* (first statement). This is conservative and fine as is.
10. **Lemma 14.7 (line 2542):** this lemma is unmarked, although its proof uses Lemma 14.5(a), and §1.12 lists "the lemmas of §14.1 as
    stated" as audit-only. The blind proved the same inequality only for endpoints with the density bound (Remark 14.27(c)). That puts
    Lemma 14.7 in the same position as Proposition WI. Leaving it unmarked follows the version 6 convention for the lemmas in the proof
    of Theorem IP (Lemmas 13.2 and 13.4 and Proposition 13.5 are unmarked). If the reviser wants the record complete, fix 2(a) could say
    "and so were Proposition~\ref{prop:WI} and Lemma~\ref{lem:windowH1free} in the form proved by the reconstruction".

## 5. Checks performed

### 5.1 Mathematics of §1.9 and Section 14

**Standing assumptions.** Section 14 assumes ν ≠ 0, k-reflectionless, without (H1) (line 2445), and "not a single atom" in
§§14.2–14.4 (lines 2540 and 2676). §1.9 lacks ν ≠ 0 (fix 1).

**Preliminaries (lines 2451–2455).** η_e → 0, (14.1), the density of admissible non-atoms, and the cut-point inequalities are correct.

**§14.1.**
- Lemma 14.2: (a) the cell decomposition and the cut-point bound with (14.1); (b) the mean-value bound, and C_R < ∞ by restricted
  growth.
- (14.3): the value is independent of R and equals ℓ_ν on Lip₀; it is defined only for mean zero (fix F1 of the hostile audit, applied).
- Lemma 14.4: all three pair estimates, including the Lipschitz constant L_n of h_n and the case t ≥ e + 2/n with t near another cut
  point.
- Lemma 14.5: (a) the integrability of W^Ω; (b) the decomposition of N_i, the constant C_J, and Fubini at infinity via (3.3);
  (c) the limit with ψ₀, with λ_n → 0, δ_n → 0 and Lemma 14.2(b).
- Proof of WI: (14.6); the independence of c, shown via far windows; existence and uniqueness, which need ν ≠ 0 and "not a single atom"
  through Theorem F; and the identification of c with the field under (H1), via Tonelli, the admissibility of ν-a.e. t ∈ Ω,
  antisymmetry and Lemma 3.4.
- Compared with constructor G, Proposition 2.5, and with hostile G §1 (F1–F3, O1).

**§14.2.**
- Lemma 14.7: the split of ℝ∖Ω, R_r ≤ Ψ(r) by the admissibility of r, and the integrability of L_u.
- Proof of IP*: almost every r suffices, and Lemma 13.4 uses only Tonelli's theorem.
- Corollary 14.8: atoms are admissible with W(p) = c via W^Ω(p) = W_ν(p); A′ is closed and A′ ⊂ S∖int S.
- Theorem T*:
  - (i): ν_f ≠ 0 by Theorem F; Φ is continuous by Lemma `gap`; the monotone limit as y ↓ b; W(b−) = W(b).
  - (ii): reflection, with č = −c shown on windows whose endpoints are not atoms.
  - (iii): the contradiction c ≤ W(b−) < W(a+) ≤ c.
- Theorem 14.9: κ(t,τ) ≤ κ(e,τ), η_e(2(y−e)) → 0, and the almost-everywhere statement.

**§14.3.**
- Theorem 14.10:
  - W^e is ν-integrable, via W^Ω.
  - Step 4 extends Q₁ by one-sided limits (F3).
  - T_n is Lipschitz, nondecreasing and Ī-valued, and T_n → T ν_I-a.e., since I contains no atom.
  - Fatou's lemma is used in the favourable direction, and dominated convergence handles the linear term.
  - 𝒟(T_n) = 0 follows from WI with g_n = T_n − id.
  - General I is handled by exhaustion.
- AC*: both proofs, and their independence (Theorem 14.9 versus Theorem 14.10).
- M*.
- Lemma 14.11 (the defect a²Θg(0)): the scaling, the bounds on e₁ and e₂, and the error terms O(ε) and O(ε^{2−β}).
- V*: the first proof uses the admissibility of 0 from T*(i); the second uses Lemma 14.11; and the ‡ alternative.
- Corollaries 14.12 and 14.13 and Remark 14.14.

**§14.4.**
- Lemma 14.15 (the constant C_H(θ)) and Lemma 14.16.
- Proposition FE, all cases.
- Remark 14.17 and Corollaries 14.18 and 14.19.
- Corollary 14.20: the atoms are the finitely many isolated points of S, so A′ = ∅, and FE gives (H1).
- Remark 14.21.
- Proposition 14.22, including the tail bound, the splitting signs, A₁ ≤ 0 and |A₂| ≤ C₀Sε(R).
- Corollary 14.24 (atoms accumulating only at 0; F2), Proposition 14.25 and Lemma 14.26.
- Remarks 14.27 and 14.28, checked against the records and the outputs.

**Cited results free of (H1) as stated.** Theorems F, U and A; Proposition M; Proposition G; Lemmas 2.5(b), 3.1(a), 3.2, 8.2(b),
8.3(c), 11.3 and `gap`; Lemma 3.4, which is used only under (H1); Proposition 13.5 and Lemma 13.4, which use only Tonelli's theorem;
the parts of the proof of Theorem MP that Theorem 14.10 reuses (Step 1 up to the integrability of W^e, and Steps 2, 3 and 5); and
the proofs of Corollary 13.8 and Theorem R(a). This agrees with hostile G §2.

**Lists at the end of §1.9 (line 547; STATUS item 4).**
- Two-pass, from IP*, T*, AC*, M* and V*: T, V, AC, V′, IP, R(d), M′, AC′, M″, V″ and T″ (first statement).
- †: MP, R(a),(b), W, W′, T′, Corollaries 13.8 and 13.9, Lemma 11.12 and Remark 13.10.
- Under the stated condition, via Corollary 14.20: X, X′, Z(i), AH(a), Y and X″.
- Vacuous: Theorem R(c) and Propositions 12.5 and 12.6 concern atoms that are limits of points of the support, and there are none by
  IP*.
- The statements that keep (H1) are listed correctly, and the question whether (H1) is automatic is labelled as open.
- STATUS "Proof details" item 3 is correct, including Theorem L: the reflectionless ν_{λ,κ} have κ > β > β/2, so they satisfy (H1).
- Line 478 says that the results of §1.8 hold without (H1) "with the markers given there". This is correct, because X″ concerns only
  supports of the type in Corollary 14.20.

### 5.2 Markers and the verification record (§1.12)

Every new statement in §1.9 and Section 14 carries the marker that §1.12 assigns to it:

- †: the lemmas of §14.1 as stated; Corollaries 14.8, 14.12, 14.13, 14.18, 14.19, 14.20 and 14.24; Theorems 14.9 and 14.10;
  Lemmas 14.11, 14.15, 14.16 and 14.26; Propositions 14.22 and 14.25; Remarks 14.14, 14.17 and 14.21; and the second statement of V*
  and its ℝ^d sentence.
- ‡: the ℝ^d sentence of IP*, and the alternative argument in the proof of V*.
- [numerical]: Remark 14.28 and item (r).
- Unmarked: WI, IP* on the line, T*, AC*, M*, V* (first statement) and FE.

On STATUS item 2: the rule "statements that rest on marked statements carry the same qualification" is respected for AC* and FE,
whose blind proofs avoid the marked lemmas. For WI it is respected only in the blind's form, which is the subject of fixes 2 and 3.

The §1.12 description of the blind's access matches `blind_reconstruction_G.md` §11. It was given statements only, the audit record up
to the sixth pass, the notes, the version 6 paper and the role description. The paper results it used (Lemmas 2.5(b), 8.2(b), 11.3 and
`gap`, Theorem U and Proposition M) are unmarked and free of (H1).

The description of the audit's checks, of its three required changes (F1–F3) and of its literature search matches
`audit_hostile_G.md`. Remark 14.27(a)–(f) matches §§2–9 of the blind reconstruction (STATUS item 5). Apart from the WI point, I found no
overclaim.

### 5.3 Consistency

- The abstract, §1.1, §1.2 (see optional suggestion 1), §§1.6–1.8, Method, Scope and Organization agree with §1.9 and Section 14.
- Remarks 8.13(b), 11.13(a) and 13.11 now point to Section 14 correctly.
- Problems 1 (line 2800) and 3 (line 2830) are marked "answered". They are answered by M* and T*(iii), both of which are two-pass.
- In §15, (NS) is stated as ν(A″) = 0, which is equivalent to ν(A′) = 0 by † Lemma 14.26, together with a note on the version 6 form.
- (H1-loc) is stated as open. The claim "if (H1-loc) holds, all statements that assume (H1) hold" is correct, by FE, Proposition 14.25
  and compactness.
- No passage still calls open something that version 7 settles. The version 6 sentence after Corollary M″ was updated (line 458).
- Line 2847 is the subject of optional suggestion 5.

### 5.4 Formalities

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is at line 54 and `pdfauthor` at line 5. pdfinfo reports Author "Curated by
  Paata Ivanisvili", with empty Creator and Producer.
- The acknowledgment sentence prescribed by ROLES.md occurs verbatim and exactly once in the source (line 2946), and once in the PDF
  text. The two names in it occur nowhere else.
- No other company, AI or product names appear. The only matches of the search were the words "passage" and "mathematical" and a
  bibliography title.
- There are no e-mail addresses, affiliations, `\thanks` or `\address`. All 23 URLs point to https://doi.org.
- Clean rebuild: four pdflatex passes in the fresh directory `/tmp/audit1_v7_build_1796938820`, with
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`. Results:
  - 0 errors.
  - 0 LaTeX, package or pdfTeX warnings; the only log line containing "warning" is the `infwarerr` package banner.
  - 0 overfull or underfull boxes.
  - No undefined references or citations, and no "??" in the log or in the pdftotext output.
  - The log reports "Output written on main.pdf (86 pages, 1092295 bytes)".
  - The md5 of the rebuilt PDF equals `342aef49629956f76e9cedb1bb6760dc`.
- STATUS item 1: a PDF size of 1,092,295 bytes is acceptable. The 1 MB limit in ROLES.md is for data files.

### 5.5 Numerics (item (r) and Remark 14.28)

| Script | Rerun | Result |
|---|---|---|
| `check_windows.py` | a few seconds | byte-identical to `check_windows_output.txt` |
| `check_prop78.py` | a few seconds | byte-identical to `check_prop78_output.txt` |
| `window_defect.py` | 600 s wall time, empty stderr | byte-identical to `window_defect_output.txt` |

The code files are byte-identical to the copies in the records. The numbers quoted in the paper match the outputs:

- 126 cases, since 126 = 3 × (30 + 12).
- The maximum error is 1.56e−17. Item (r) quotes it as 1.6·10⁻¹⁷; Remark 14.28(a) and §1.12 quote it as (at most) 2·10⁻¹⁷.
- Θ = 44.749992169813, 16.474873499707 and 6.9800805178392.
- The example β = ½, (A,B) = (1,3), Ω = (−1,2.5] gives c = 0 and Γ = −16.474873499707.
- The differences in check 1 are at most 9.06e−16, consistent with "at most 10⁻¹⁵".
- Theorem J measures:
  - For the reflectionless C, |W(−1) − W(0)| ≤ 7.66e−19, consistent with "up to 10⁻¹⁸".
  - For the other C, the differences are 0.33, 0.556 and 0.853.
  - |W(0.7) − W(0)| ≤ 1.2e−18, so the field is constant on [0,∞).
- 200 trials with maximum ratio 0.0333, quoted as 0.033.

The owner directive was respected: no constants were pursued, and no computation beyond these reruns was made.

## Confirmation of revision 1

**Checked.** Commit 8c376f5e:
- `main.tex` md5 `dba85253df4256a2d16c12f68c498253`. It still has 3045 lines: the 15 replacements are made in place on 11 lines, so the
  line numbers above remain valid.
- `main.pdf` md5 `0786e93f6478e2487e9b0a417ccc0cbf`.
- `STATUS.md` (md5 `ec1e9501fa9cb300833972b2caab097b`), top section "Version 7, revision 1".

I read `git diff cc260dd5 8c376f5e -- paper/reflectionless-products/main.tex` in full. The other auditor's report and folder were not
opened.

**Verdict: PASS.**

**(a) Required fixes.**
- Fix 1 is applied verbatim (line 481).
- Fix 2 is replaced by an equivalent version. §1.12 (line 582) now says three things:
  - the reconstruction proved the window identity "in its own form, for intervals whose endpoints have finite upper density or are
    screened by a gap";
  - "Proposition WI for these intervals" was confirmed by both checks;
  - in its stated generality, Proposition WI was checked by the audit only.

  Line 501 adds the matching † sentence. This is the alternative that §3 above calls also correct (marking the general form with †), and
  it agrees with the coordinator's seventh-pass verdict. I checked every mention of Proposition WI: no other passage claims both checks
  for it without this qualification.
- Fix 3 is applied verbatim (line 2787).

**(b) The 15 changes.** I read each one in context. None introduces an error or overclaim.
- Line 121 is correct. For a single atom wδ_p the identity holds with c = W_ν(p) (hostile G, O1).
- Line 315 is correct. (H1) restricts the self-similar measures to which the proof applies (Lemma `selfsim`(b)). Whether a
  k-reflectionless measure can fail (H1) is open: see line 547 and §15.1. Corollary 14.24 settles only the case where the atoms accumulate
  only at 0.
- Lines 481, 501, 582 (the three edits on the window identity) and 2787: see (a).
- Line 547 ("that assume (H1)") is correct.
- Line 582 ("the exact defect of Lemma 14.11") and line 2791 ("$A^2\Theta g(0)$", and "$g=1$, and in some cases also $g(t)=t$ and
  $g(t)=t^2$ (item~(r))") agree with the stored output. For (A,B) = (2,1) the printed defect is 4Θ, and 126 = 3·(30 + 12).
- Line 2721 ("a translate of") is correct: (H1) and the reflectionless property are invariant under translation.
- Line 2773: the added justification is correct. Since g = min(· − p, s) > 0 on (p,b] and C(s) ≥ 0, either ∫_Ω g dν > 0 and
  c ≥ W^Ω(b), or ν((p,b]) = 0 and both sides vanish.
- Line 2847 is correct by † Remark 14.17 (W_ν = c ν-almost everywhere off A′).

Non-blocking remark (no change needed). Now that WI is † in its stated generality, note that the proofs of Theorems IP* and T* given
here use WI on windows with merely admissible endpoints: through Lemma 14.7 for IP*, and for y ↓ b in T*(i). Both proofs need WI only
for endpoints that can be chosen with finite upper density or in a gap. Both theorems were also proved independently by the blind
reconstruction. So leaving them unmarked, as §1.12 does, is consistent; this is the point of optional suggestion 10.

**(c) Clean build.** Four pdflatex passes in the fresh directory `/tmp/audit1_v7_rev1_build_1796941142`, with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`:
- 0 errors.
- 0 LaTeX, package or pdfTeX warnings. The only log line containing "warning" is the `infwarerr` banner; the lines containing "rerun"
  are the `rerunfilecheck` banner and an Info line.
- 0 overfull or underfull boxes.
- No undefined references or citations, and no "??" in the log or in the pdftotext output.
- The log reports "Output written on main.pdf (86 pages, 1092591 bytes)".
- The md5 of the rebuilt PDF is `0786e93f6478e2487e9b0a417ccc0cbf`, identical to the committed PDF.
- pdfinfo reports Author "Curated by Paata Ivanisvili", empty Creator and Producer, and CreationDate and ModDate 2026-12-09 04:40:00 UTC.
- The author line and the acknowledgment sentence are unchanged; the sentence occurs once (line 2946).

Erratum to §3: the sentence cited there as "line 500" ("We follow the write-up of the seventh pass; …") is on line 501.

No git write command was run.
