# Paper audit 2, version 5 — `paper/chemotaxis-bound/`

Paper: "On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions" (problem N178).
Audited files: `main.tex` md5 `034d2e9f82962748a9a0424e89959dcd` (1778 lines), working-tree `main.pdf` (43 pages), `STATUS.md` (Version 5), `code/README.txt`, `code/exponent/`, `code/exponent_indep/`, `code/exponent_blind/`, and the sources in `targets/chemotaxis-bound/` (`AUDIT.md` fifth-pass entries, `constructor_E.md`, `audit_hostile_E.md`, `blind_statements_E.md`, `blind_reconstruction_E.md`, `constructor_A.md`).
Focus: consistency, credits, literature and code. The audit also covered the mathematics of Sections 9.4–9.7 and the build.
Audit scripts: `code_audit2_v5/check_fixes.py` and `code_audit2_v5/rerun_compare.sh`.

## Verdict: PASS WITH FIXES

No error affects a stated theorem.

- **Mathematics.** Theorem L, Corollary M, Proposition 9.13, Lemmas 9.8–9.11 and the ‡ extension to starts with |x| ≤ 4γ^{1/2} are correct.
- **Required fixes.** There are six. Two are mathematical slips inside proofs or remarks: a false numerical inequality (4.19 should be 4.2), and a wrong asymptotic claim in Remark 9.12(a). Three are credit or marker statements that describe the checks inaccurately (R3, R4, R5). One is a remark about other times that claims more than its own argument shows (R6).
- **Fix check.** Every Old string occurs exactly once in `main.tex`. A copy with all fixes applied builds cleanly, as described below.

## Required fixes

Each Old string below occurs exactly once in `main.tex`. The fixes are applied in the order listed, and each Old string is still unique after the earlier fixes. `check_fixes.py` holds the same strings verbatim and confirms all of this. It then builds the fixed copy in a fresh temporary directory with four pdflatex passes: 0 errors, 0 warnings, 0 overfull or underfull boxes, 0 undefined references, no "??", 43 pages.

### R1. Lemma 9.9 (proof): false constant 4.19

The proof claims e^{1/2}(1−e^{−1/2})^{−1} ≤ 4.19, but e^{1/2}/(1−e^{−1/2}) = 1.64872/0.39347 = 4.1902. The same slip appears in the blind reconstruction, line 82. With 4.2 the conclusion still holds, since 4.2/32 + 1/64 = 0.1469 ≤ 0.15. The lemma as stated is unaffected.

R1a. Old:
```
\le4.19\,e^{-\gamma/8}$. Moreover
```
New:
```
\le4.2\,e^{-\gamma/8}$. Moreover
```

R1b. Old:
```
the claim follows from $4.19/32+1/64\le0.15$.
```
New:
```
the claim follows from $4.2/32+1/64\le0.15$.
```

### R2. Remark 9.12(a): wrong growth claim as α → 0

The right side of (eq:circle) contains the term 2.954·ϑ(α)P_a(τ_b<V)J_a(V)‖h‖. Since ϑ(α) ~ (π/α)^{1/2} and P_a(τ_b<V) > 0, the bound grows like α^{−1/2} at fixed γ and V, not like log(1/α). Only the arcsinh term gives (4b/a)·log(1/α)·2.954√π. The audit E §7 notes the same: "the γ=100 bound grows like α^{−1/2}". The rest of the remark is fine, because for the values of α used the ϑ-term is exponentially small in γ.

Old:
```
As $\alpha\to0$ the bound grows like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$.
```
New:
```
As $\alpha\to0$ the terms of~\eqref{eq:circle} without $\vartheta(\alpha)$ grow like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$; the term with $\vartheta(\alpha)$ grows like $2.954\sqrt\pi\,\P_a(\tau_b<V)J_a(V)\,\alpha^{-1/2}$, with a coefficient exponentially small in $\gamma$ for $V\le2$ (Lemma~\ref{lem:upcross}).
```

### R3. §1.10, "Results added in version 5": what the audit checked

The paper says the audit "found Lemmas 9.9 and 9.10, the shells, … valid". That is not what the audit checked:

- **Lemma 9.9.** The fifth-pass audit checked the write-up's Lemma E2, which has the rate e^{−3γ/32} and a different proof (drawup applied to R² after Dambis–Dubins–Schwarz). Lemma 9.9 as stated, with 0.15γ²(1+V)e^{−γ/8}, and its proof come from the blind reconstruction (R4). No audit saw it. The paper says so correctly after Lemma 9.9, at line 1353, so the credit sentence contradicts the paper's own disclosure.
- **The shells.** The audit checked the write-up's countable family of shells at rational levels. The paper uses finitely many shells â_k = γ^{1/4} − 2k/γ of width 2/γ.

Old:
```
It found Lemmas~\ref{lem:upcross} and~\ref{lem:nextlevel}, the shells, Proposition~\ref{prop:twoclock} and Corollary~\ref{cor:M} valid,
```
New:
```
It found Lemma~\ref{lem:nextlevel}, Proposition~\ref{prop:twoclock}, Corollary~\ref{cor:M} and the write-up's forms of Lemma~\ref{lem:upcross} (with the rate $e^{-3\gamma/32}$) and of the shells valid,
```

### R4. The ‡ paragraph after Proposition 9.13: incomplete list of changes

The paragraph says that extending the range from 2a ≤ |x| < 2(2γ)^{1/2} to |x| ≤ 4γ^{1/2} "changes only the bounds" 24γ and 1+14.2γ^{1/2}. Part (i) also changes. The write-up has K_γ(17.3+10.1γ^{1/2}) (`constructor_E.md` line 188, from 3.55·2√2 ≤ 10.1). The paper uses 2πk_γ(17.3+3.55r_0) with r_0 ≤ 4γ^{1/2}, which gives 17.3+14.2γ^{1/2}. The extension itself is correct, and I checked it: Steps 2–6 of the proof of Theorem 9.4 need only r_0 > 4γ^{1/2}, and part (i) stays O(γ^{7/4}e^{−γ/16}). Only its description is incomplete.

Old:
```
changes only the bounds $V/(b^2\alpha_0)<24\gamma$ and $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ of its proof into
```
New:
```
changes only the bound $17.3+3.55r_0\le17.3+10.1\gamma^{1/2}$ in part~(i) of its proof into $17.3+3.55r_0\le17.3+14.2\gamma^{1/2}$ and the bounds $V/(b^2\alpha_0)<24\gamma$ and $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ in part~(iii) into
```

### R5. Remark 9.14(a): "the factor γ^{1/2} … comes from this bound alone"

This is false as a statement about the proof. Several other parts give O(γ^{1/2}) without Lemma 8.16:

- the large targets give (11.8/2π)(12.2+1.78r_0) with r_0 up to 4γ^{1/2};
- part (ii) of Proposition 9.13 gives k_γ(12.2+1.78a) with a ≤ γ^{1/4}.

What comes from the weak form of Lemma 8.16 alone is the factor γ^{1/2} in front of log γ. With a density bound O(1), part (iii) would give O(log γ). The sentence follows F4 of `audit_hostile_E.md` ("comes entirely from it"), which has the same imprecision.

Old:
```
the factor $\gamma^{1/2}$ of Theorem~\ref{thm:L} comes from this bound alone.
```
New:
```
the factor $\gamma^{1/2}$ in front of $\log\gamma$ in Theorem~\ref{thm:L} comes from this bound alone (the other parts of the proof give $O(\gamma^{1/2})$).
```

### R6. Remark 9.14(d), §12.1 and §12.5: the obstruction for 1 < T < 2 exists only for T ≤ 3/2

Remark 9.14(d) says that for 1 < T < 2 the argument does not extend directly, because the hits with τ_a ∈ [T−1, 1/2) are covered by neither tool. For T > 3/2 that set is empty.

I checked that the proof then goes through at time T with constants depending on T:

- **Part (i).** It uses (eq:Kgamma) at the time T − 1/2 ≥ 1.
- **Part (ii).** It needs the Markov split at v − 1 with v > T − 1/2 > 1, and Lemma 9.2 at time v − 1 > T − 3/2 > 0. This gives E_aϑ(A_{v−1}) ≤ 12.2 + 1.78a(T−3/2)^{−1/2}.
- **Part (iii).** It uses Lemma 8.16 on [1/2, ∞) and Lemma 9.11 with V = T − 1/2 ≤ 2.
- **Elsewhere.** Theorem 9.3 with s = T − 1 covers the large targets and shell targets with r_0 < 2a. Remark 9.7 covers the far starts, and Step 2 at time T the targets near the origin.

This suggests C(T−3/2)^{−1/2}γ^{1/2}log γ for t ≥ T ∈ (3/2, 2). At T = 3/2, the hits just before the time 1/2 still defeat part (ii).

The minimal fix corrects the claim without adding a new result. Promoting the extension to a ‡ remark is optional suggestion S7.

R6a. Old:
```
For $1<T<2$ the argument does not extend directly: at the time $T$, the hits with $\tau_a\in[T-1,\frac12)$ are covered
```
New:
```
For $1<T\le\frac32$ the argument does not extend directly: at the time $T$, the hits with $\tau_a\in[T-1,\frac12)$ (for $T=\frac32$, those with $\tau_a$ close to $\frac12$) are covered
```

R6b. Old:
```
bounded away from $0$. For $t\ge T\in(1,2)$ the best bound we know is
```
New:
```
bounded away from $0$. For $\frac32<T<2$ there are no such hits, and the argument appears to extend with constants depending on $T$; no check has seen this, and we do not claim it. For $t\ge T\in(1,2)$ the best bound we have proved is
```

R6c (§12.1). Old:
```
for $t\ge T\in(1,2)$ the best upper bound we know is
```
New:
```
for $t\ge T\in(1,2)$ the best upper bound we have proved is
```

R6d (§12.5). Old:
```
For $1<T<2$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d).
```
New:
```
For $1<T<2$ see Remark~\ref{rem:Lnew}(d).
```

## Optional suggestions (not required)

- **S1. §1.7.** "is $O(1+\log^+(1/\alpha))$ (Lemma 9.11)": add "up to a term exponentially small in $\gamma$" (see R2).
- **S2. §1.7.** "which is optimal on that route": say "with an $L^\infty$ constant valid for all data", matching the F7 wording after Corollary 9.15 (line 1509) and in §1.10.
- **S3. Remark 9.14(a).** "uses Lemma 8.16 only in part (iii)": Step 5 of the proof of Theorem 9.4, used for the far starts, also cites Lemma 8.16. It does so at levels r ≥ r_0/4 > γ^{1/2} ≥ 1, where the remark's next sentence (Corollary 8.7(b)) applies. One clause would make "only" exact.
- **S4. Lemma 9.8 (drawup).** It is unmarked, which fits the convention:
  - it is Lemma 4 of the first write-up;
  - the first-pass audit judged it "Correct", and `audit_hostile_E.md` line 63 re-checked it;
  - the fifth-pass blind used it as a given tool (L4).

  The paper never states this provenance. STATUS item 3 says the written-out proof is new. A clause in §1.10 would close the gap.
- **S5. Shells.** The family â_k = γ^{1/4} − 2k/γ combines the write-up's width 2/γ with the blind's finite indexing (4/γ). One clause in §1.10 could say so. R3 covers the required part.
- **S6. Problem 12.7.** Note that Conjecture 12.1 at T = 2 predicts "yes" to the first question.
- **S7. Other times.** With a ‡ mark, Remark 9.14(d) could state C(T−3/2)^{−1/2}γ^{1/2}log γ for t ≥ T ∈ (3/2, 2), with the four modifications listed under R6. Problem 12.7 would then ask only about 1 ≤ T ≤ 3/2 and the log.
- **S8. §12.5.** "would need matching lower bounds for all three" is a heuristic. Consider "along the lines of this proof".

## What I verified

### 1. Consistency

- **Abstract and §1.7.** Theorem L, Corollary M, the bracket for the exponent of N(γ,2) and the delay statement match Section 9 and §12. There is no surviving v4 claim (Corollary M of v4, "[1/2, 3/4]", "C γ^{3/4} at t ≥ 2" as the best bound, "(M2D)" as a tool). The diff against v4 was read in full.
- **Section 9 numbering.** The numbering matches the STATUS map: Remark 9.5→9.6, 9.6→9.7, Corollary 9.7→9.15; new Lemmas 9.8–9.11, Remark 9.12, Proposition 9.13 and Remark 9.14. All `\ref`s resolve. The text matches Problem 12.7 and Remark 12.8.
- **Delay coefficient.** It is "exactly 1" only on the route of Remark rem:route, everywhere it occurs (abstract, §1.7, Corollary 9.15, Remark 12.8, §1.10), and always stated conditionally. The KNRY bound has 2, radial or fixed-disk data have 1/2.

### 2. Credits and markers against `AUDIT.md`

- **The "Results added in version 5" paragraph.** It is accurate, except R3.
- **Fixes F1–F7.** All are incorporated as `audit_hostile_E.md` §9 asks:
  - F1: a.e. target, argued at the level of h;
  - F2: the planar meaning of Φ_h;
  - F3: the radial factor next to the target, after Lemma 9.10;
  - F4: Remark 9.14(a) and (∗), with R5 as the wording fix;
  - F5: γ=1600 gives 0.055γ^{1/2} at |x| ≈ 39.3;
  - F6: the strong Markov property with parameter, [RY, Ch. III §3] plus monotone class;
  - F7: the delay wording.
- **Source of each proof.** Lemma 9.9 is from the blind (disclosed). The write-up is followed otherwise, with Corollary 8.7(b) in place of Lemma 8.16 for a ≥ 1.
- **The ‡ extension of Proposition 9.13.** It is correct (see R4).
- **The (∗) legend.** It is accurate. Theorem L and Corollary M were checked by two passes, but both the write-up and the blind use Lemma 8.16 in the weak form A(γ) ≤ Cγ^{1/2} at levels in [a_1, 1) with r_0 > 1. Lemma 8.16 is still †. The sentence after its proof matches `audit_hostile_E.md` (re-derivation of the case a<1<r_0).
- **Novelty claims.** They match `audit_hostile_E.md` §8. Theorem L and Corollary M are new; Proposition 9.13 and Lemma 9.11 are "new for this problem as far as we can tell"; the drawup is "elementary".

### 3. Bibliography and literature

- The bibliography is identical to v4: 20 entries, all cited, every cite key defined.
- The only new citation is [RY, Ch. III §3], Revuz–Yor 3rd ed., where Chapter III §3 is "Strong Markov property". It is appropriate.
- I independently re-ran the OpenAlex query `cites:W4302571180` (KNRY, doi 10.4171/jems/1247). It returns 17 citing works, matching "still seventeen". From the titles, none is about the L¹→L^∞ constant of this flow.

### 4. Mathematics of 9.4–9.7 at referee level

- **Lemma 9.8.** Checked: scale function e^{β_*y}, the level-crossing sum, and the Gaussian tail with m ≥ β_*u.
- **Lemma 9.9.** Correct, apart from R1.
- **Shells (eq:shell).** For (P2), the H-difference is ≤ (γ/4)(2/γ) = 1/2, and a/ρ ≤ 2.3.
- **Lemma 9.10.** Checked.
- **Lemma 9.11.** Checked:
  - the first-passage identity at the level of h;
  - the bound on {τ_b ≥ v} with A_v ≥ v/b²;
  - the arcsinh integral;
  - the "In particular" clause.
- **Remark 9.12.** Correct apart from R2.
- **Proposition 9.13.** Checked:
  - α_0 = 1/(8r_0²) on G ∩ {τ_a ≥ 1/2};
  - measurability of the events in F_{τ_a};
  - parts (i)–(iii) with their constants;
  - the ‡ range.
- **Proof of Theorem L.** The partition of targets is exhaustive and each case is bounded as stated.
- **Corollary M and Remark 9.14(c).** Correct, including ∫_{b²α_0}^{3/2} dv/v ≤ log(48γ).
- **Corollary 9.15.** Correct, with the conditional delay.
- **Errors found.** Only R1, R2 and R6 (and the descriptions in R4, R5).

### 5. Code

- **Checksums and sizes.** md5s of all files in `code/exponent/`, `code/exponent_indep/` and `code/exponent_blind/` match STATUS.md. They are byte-identical to their sources, and every file is < 1 MB. The `README.txt` number map is consistent with the outputs.
- **Reruns.** `rerun_compare.sh` reruns every script on one thread (OMP/BLAS/NUMBA threads = 1) in a scratch copy, with `timeout 300`, using the README commands. Every output is identical to the stored one after removing the "(Ns)" stamps, and the stored peaks files also contain blank and real/user/sys lines, which the README discloses.

| Output | Rerun time |
|---|---|
| `constants_E_out.txt` | < 1 s |
| `e4_green_out.txt` | 5 s |
| `peaks_100_out.txt` | 4 s |
| `peaks_400_out.txt` | 25 s |
| `peaks_1600_out.txt` | ≈ 60 s |
| `peaks_1600_refine_out.txt` | ≈ 32 s |
| `peaks_1600_dt_out.txt` | ≈ 45 s |
| `out_r3.txt` | ≈ 46 s |
| `out_r4.txt` | < 1 s |

  No run exceeded 5 minutes, so none was skipped.
- **The γ=1600 peak.** "0.055γ^{1/2}" in §1.7, Remark 9.14(e) and §12 comes from `peaks_1600_refine_out.txt`: the maximum over r_0 is 2.1984 at r_0 = 39.25, and 2.1984/40 = 0.0550. The values 0.574 and 1.083 come from `peaks_100_out.txt` and `peaks_400_out.txt`. The coarse-grid row of `peaks_1600_out.txt` (start grid 35–40) is lower, as the audit E §7 explains.
- **The "≤ 0.04" ratio.** In Remark 9.12(b) it comes from `e4_green_out.txt`, column `ratio` = e·R_λ / bound(3.2), with worst value 0.035. The script's bound(3.2) is the right side of (eq:circle) with P_a(τ_b<V) replaced by the write-up's ε(γ,V). This is exactly what the remark says: "with P_a(τ_b<V) replaced by the upper bound of the write-up for it".

### 6. Build and formalities

- **Build.** Four pdflatex passes in a fresh `/tmp` directory: 0 errors, 0 warnings (the only "warning" match in the log is the `infwarerr` package banner), 0 overfull or underfull boxes, no undefined references, no "??", 43 pages. The pdftotext output of the stored `main.pdf` is identical to that of the fresh build.
- **Author and metadata.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is present. PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty, Title as above.
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." occurs exactly once (line 1712), and nowhere else is a company or product named.
- **Contact details and URLs.** There are no e-mails, URLs, affiliations or `\url`/`\href`, and no DOIs in the bibliography. "NIST" occurs only in the DLMF title.

### Not done

- I did not pursue constants, per the owner directive.
- The other parts of the paper (Sections 1–8 and 10–12, unchanged since v4) were checked only for consistency with the v5 changes.

## Confirmation of revision 1

**Verdict: PASS.**

Checked: commit `08437283`, `main.tex` md5 `1d55f291fdb99cb70bc380b6dd5a0094`, working-tree `main.pdf` md5 `d7cd60c55d85926e103819275b279c96`. Both md5s match the request, and the working-tree `main.tex` equals the committed one.
Script: `code_audit2_v5/confirm_rev1.py`, output in `code_audit2_v5/confirm_rev1_out.txt`.

### (c) Nothing else changed

The line diff `git diff 9fdb8d34 08437283 -- main.tex` touches 10 lines: 328, 347, 349, 1350 (two replacements), 1411, 1456, 1484, 1490, 1649 and 1695.

The script writes out the revision as 13 Old/New pairs, by hand from the diff. These are STATUS.md's 11 replacements, with Remark 9.14(a) and (d) each split in two. Each Old occurs exactly once in `9fdb8d34`. Applying the 13 pairs to `9fdb8d34` gives the new `main.tex` byte for byte, so nothing else changed.

### (a) My fixes are in place

| Fix | Status |
|---|---|
| R1 (4.2, twice) | Applied verbatim. |
| R3 (§1.10 audit scope) | Applied verbatim. |
| R2 (Remark 9.12(a)) | In substance, correctly. The arcsinh term gives 2.954√π(8b/a)·½log(1/α) = 2.954√π(4b/a)log(1/α)‖h‖. The ϑ-term grows like α^{−1/2}, since ϑ(α) ~ (π/α)^{1/2}. Its factor P_a(τ_b<V) ≤ 0.15γ²(1+V)e^{−γ/8} by Lemma 9.9, with c = max{a,1}. |
| R4 (‡ paragraph) | In substance. All three uses of \|x\| < 2(2γ)^{1/2} are now listed, with 3.55·2√2 = 10.04 ≤ 10.1 → 3.55·4 = 14.2. No other step of the proof uses an upper bound on r_0: part (i) needs only r_0 ≥ 1 and part (ii) only a. |
| R5 (Remark 9.14(a)) | In substance, and improved: the factor γ^{1/2} in front of log γ comes "from this bound in part (iii) alone". |
| R6 (Remark 9.14(d), §§12.1, 12.5) | In substance. See below. |

For R6:
- The obstruction is stated for 1 < T ≤ 3/2, with my parenthetical for T = 3/2.
- For 3/2 < T < 2 the remark reads "there are no such hits, since τ_a < 1/2 gives T−τ_a−1 > T−3/2", which is correct and is exactly what part (ii) needs. It then says "expect … C(T)γ^{1/2}log γ; no check has seen this, and we do not claim it", which does not overclaim.
- "Best bound proved here" now appears in both Remark 9.14(d) and §12.1. §12.5 restricts the obstruction to 1 < T ≤ 3/2.
- Problem 12.7 is unchanged and still accurate, since nothing is claimed for T ∈ (3/2, 2).

### (b) The other changes are correct

- **§1.7, "O(1+log^+(1/α)) for α ≥ γ^{−3}".** Correct. For α ≥ γ^{−3} and V ≤ 2:
  - the ϑ-term is at most C(1+γ^{3/2})γ²e^{−γ/8}, and γ^{7/2}e^{−γ/8} ≤ 37.3 for γ ≥ 100;
  - J_a(V) and b/a are bounded for a ≥ a_1;
  - arcsinh√(V/(b²α)) ≤ C + ½log^+(1/α).

  The proof uses α_0 = 1/(8r_0²) ≥ 1/(128γ) ≥ γ^{−3}, so it stays in this range.
- **Legend, "(∗) on Proposition 9.13 for |x| < 2(2γ)^{1/2} (its extension … marked ‡ after its proof)".** Correct. It matches the statement of Proposition 9.13 (range 2a ≤ |x| ≤ 4γ^{1/2}, mark (∗)) and the ‡ paragraph after its proof. Keeping (∗) agrees with my v5 assessment of the legend.
- **Remark 9.14(a), "also in Steps 5(b)–(d) of the proof of Theorem 9.4".** Correct. Step 5(b) and Step 5(c) cite Lemma 8.16 directly, and Step 5(d) uses A = A(γ) in the bound 2(Ap)^{1/2}. This also settles my optional suggestion S3. The change "reached in part (iii) from starts r_0 ≥ 2a > 1" is consistent with this.

### (d) Build

- Four pdflatex passes of the new `main.tex` in a fresh temporary directory: every pass exits 0.
- The log has 0 errors, 0 warnings, 0 overfull or underfull boxes and 0 undefined references; the text has no "??".
- 43 pages, PDF Author "Curated by Paata Ivanisvili".
- The pdftotext output of the fresh build is identical to that of the working-tree `main.pdf`.
