# Paper audit 1, version 5 — `paper/flotation-homothety/` (N123)

Auditor: paper auditor 1 (v5). 2026-12-10, 13:07–13:29 UTC. Owner directive on constants respected: no constant was
re-derived, improved or interval-certified; the existing scripts in `code/` were rerun and their outputs compared
with the paper. I did not open `AUDIT_paper_2_v5.md` or `code_audit2_v5/`, and ran no git write command.

Files audited: `main.tex` md5 d4888138dfb4da6ff20276bc8bf15f87 (commit 2d735da3), working-tree `main.pdf` md5
8004380a79b621b9ab9ecee8e2d854e5 (46 pages), `STATUS.md` (top section "Version 5"), `code/`. Both md5s were confirmed
at the start and at the end of the audit; nothing outside this report and `code_audit1_v5/` was written.

## Verdict: PASS WITH FIXES

No mathematical error. Theorem 1.9 and Section 7 are proved completely and correctly, the statements are those the
fifth pass verified, and the six hostile fixes F1–F6 are applied. The build is clean, and the four new scripts
reproduce their recorded outputs byte for byte. Five minor fixes are required (eight Old/New pairs):

- two printed bounds are rounded the unsafe way (R1, R2);
- one (†) marker is missing (R3);
- the outline in §1.3 states the high-frequency inversion without its λ-range (R4);
- the quoted hint of the second blind reconstruction is incomplete (R5).

Every Old string occurs exactly once in `main.tex`. With all fixes applied (required and optional), a copy builds
with 0 errors, 0 warnings, no overfull or underfull boxes and 46 pages (`code_audit1_v5/check_fixes.py`, output in
`code_audit1_v5/check_fixes_output.txt`).

## Required fixes (all graded minor)

### R1 (minor, numerical): blind coefficient K₄ in Remark 7.4 is rounded down

`code/constants_blind_E_output.txt` prints `K4 <= 2.062015` (upper endpoint, printed with `%.6f`). The middle
candidate of the formula, `(1 + c1 C+/S- + w2 + 2(1 + c1 C+/S-))/2`, is 2.0620155, so "2.0620" is below the
certified bound. The slip comes from `blind_reconstruction_E.md` (lines 59, 159, 325). It is harmless:
`C_N <= 4.0788` stays correct, because the script encloses K₂ + λ₀K₄ directly (4.078763), and Theorem 7.3 is still
implied term by term (3.2540 + 0.4·2.0621 = 4.0788… ≤ 4.1626).

R1a, Old:
```tex
+1.2753\,d_1d_3+2.0620\,d_2^2 ,
```
New:
```tex
+1.2753\,d_1d_3+2.0621\,d_2^2 ,
```
R1b, Old:
```tex
since $2.0620\,d_2^2\le2.0620\lambda_0d_2^2/\lambda$
```
New:
```tex
since $2.0621\,d_2^2\le2.0621\lambda_0d_2^2/\lambda$
```

### R2 (minor, numerical): γ_u lower bounds for other κ at the end of §7.6 are rounded up

`code/constants_E_output.txt`, under "Sensitivity", prints `gamma_u >= 1.1179e-08, 4.4652e-08, 1.0029e-07,
1.7793e-07` for κ = 0.02, 0.04, 0.06, 0.08. The paper writes "γ_u ≥ … 4.5·10⁻⁸ … 1.8·10⁻⁷", which the script does
not give. These values are not used in any proof.

Old:
```tex
\gamma_u\ge1.1\cdot10^{-8}$, $4.5\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.8\cdot10^{-7}$
```
New:
```tex
\gamma_u\ge1.1\cdot10^{-8}$, $4.4\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.7\cdot10^{-7}$
```

### R3 (minor, markers): Lemma 7.7 lacks its (†) marker

§1.9 says "Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale} … were checked only by the hostile audit … they are
marked \onepass", and STATUS lists Lemma 7.7 as one-pass. Lemma 7.2 carries the marker ("\onepass\ Assume …");
Lemma 7.7 does not.

Old:
```tex
Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$ with $f_<\in C^4(\T)$ $\pi$-periodic. Then
```
New:
```tex
\onepass\ Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$ with $f_<\in C^4(\T)$ $\pi$-periodic. Then
```

### R4 (minor, statement range): the §1.3 outline of the proof of Theorem 1.9

The outline says that L_λ "can be inverted with a constant independent of λ" and that "Together these give … and
Proposition~\ref{prop:Cprime} applies". Proposition 7.5 holds only for λ ≤ sin(κ/16) (this was hostile fix F4,
applied in §7.6, Remark 8.7 and §1.9). The proof treats sin(κ/16) < λ ≤ 2/5 separately, by Proposition 6.8
(`prop:rig3`): see "Case λ₁ < λ ≤ λ₀" in the proof of Theorem 1.9(a).

R4a, Old:
```tex
on the frequencies above $\kappa/\lambda$ the linearisation $\cL_\lambda$ can be inverted with a constant independent of $\lambda$ (Proposition~\ref{prop:hf})
```
New:
```tex
for $\lambda\le\sin(\kappa/16)$ and on the frequencies above $\kappa/\lambda$ the linearisation $\cL_\lambda$ can be inverted with a constant independent of $\lambda$ (Proposition~\ref{prop:hf})
```
R4b, Old:
```tex
Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies.
```
New:
```tex
Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies; for $\lambda>\sin(\kappa/16)$, Proposition~\ref{prop:rig3} applies directly.
```

### R5 (minor, credits): the quoted hint of the second blind reconstruction understates the hint

§1.9 and Remark 7.6(iii) quote the hint as ``Poisson summation and Carlson's inequality on the classes modulo 4''.
The constructor's one-line strategy, which `AUDIT.md` (fifth pass) says was the hint, is in `constructor_E.md`
item 3: "Neumann series plus Bohr–Favard above |k|β₀ = 3; on the band, the classes k ≡ 0, 2 (mod 4), Poisson
summation and the Carlson inequality". `blind_reconstruction_E2.md` (lines 137 and 254) confirms that the hint
contained the Neumann-series and Bohr–Favard step. The paper uses x_c = 3, so the quotation below matches its
notation.

R5a (§1.9), Old:
```tex
together with the one-line strategy of the write-up (``Poisson summation and Carlson's inequality on the classes modulo $4$'') as a hint
```
New:
```tex
together with the one-line strategy of the write-up (``Neumann series plus Bohr--Favard above $|k|\beta_0=3$; on the band, the classes $k\equiv0,2\pmod4$, Poisson summation and the Carlson inequality'') as a hint
```
R5b (Remark 7.6(iii)), Old:
```tex
which was given the strategy ``Poisson summation and Carlson's inequality on the classes modulo $4$'' as a hint
```
New:
```tex
which was given the one-line strategy of the write-up as a hint
```

## Optional suggestions

Each Old string below occurs exactly once, and all of them were applied in the test build.

- O1 (abstract; same point as R4). Old:
  `on an inversion of the linearisation at the disc on the modes $|k|>\kappa/\lambda$ with a constant independent of $\lambda$,`
  New:
  `on an inversion of the linearisation at the disc on the modes $|k|>\kappa/\lambda$, for $\lambda\le\sin(\kappa/16)$, with a constant independent of $\lambda$,`
- O2 (§1.4). m_k = cos β₀ + i^k(β₀/λ) sinc(kβ₀) also depends on β₀ through cos β₀ and β₀/λ, so it is not literally a
  function of kβ₀ alone. Old: `the multiplier $m_k$ is a fixed function of $k\arcsin\lambda$;`
  New: `the multiplier $m_k$ is, up to the factors $\cos\beta_0$ and $\beta_0/\lambda$, a fixed function of $k\beta_0$, $\beta_0=\arcsin\lambda$;`
- O3 (§1.4; same point as R4). Old: `is then bounded on $C(\T)$ uniformly in $\lambda$ by`
  New: `is then bounded on $C(\T)$ uniformly in $\lambda\le\sin(\kappa/16)$ by`
- O4 (Remark 7.6(ii)). With the rounded coefficient 36.95, the displayed asymptotic is off by 0.0015κ⁻², which
  O(κ²)·κ⁻² does not absorb. The form is the one the hostile audit verified (F3), so this is optional. Old:
  `$C_L(\kappa)=36.95\,\kappa^{-2}(1+O(\kappa^2))+O(\kappa^{-1/4})$; the leading coefficient $36.9515$ was computed`
  New:
  `$C_L(\kappa)=c_L\kappa^{-2}(1+O(\kappa^2))+O(\kappa^{-1/4})$ with $c_L=36.9515\ldots$; this leading coefficient was computed`
- O5 (§1.7). For lower bounds such as radii, the constant that implies a claim is larger, not smaller. Old:
  `certified it or a smaller constant that implies it`
  New: `certified it or a better constant that implies it`
- O6 (§7.7). `constants_E.py` rounds its "<=" lines for constants outward (function `cu`, rounding up); only the
  γ_u, λ and sensitivity lines are rounded to nearest. Old: `It prints values rounded to the nearest digit: the lines`
  New: `Its bounds on the constants are rounded outward, but some lines print values rounded to the nearest digit: the lines`
- O7 (no Old/New). Remark 7.6(iii), "by a route without Neumann series": the paper's own proof of Proposition 7.5
  never uses the term (Step 3 is a perturbation bound). "without a separate high-frequency step (Step 3 of the proof
  of Proposition~\ref{prop:hf})" would be clearer.
- O8 (no Old/New, inherited from v4). §8.5 "Open problems" and §8.7 "Non-smooth limits and open problems" have
  overlapping titles.

## What was verified

### 1. Theorem 1.9 and Section 7, line by line

- **Lemma 7.1 (key identity), parts (a)–(c).** Also the (†) rewriting with (h² + h′²)′ = 2h′ϱ. Part (c) needs only
  λ < 1, as the hostile audit and the blind reconstruction both observed.
- **Lemma 7.2.** The formulas for the endpoint maps τ_σ and the bounds (b)–(c).
- **Theorem 7.3.**
  - Steps 1–5, the formulas for K₁, K₂, K₃ and C_N = max(K₁ + λ₀K₃, K₂).
  - The final form (d₃ + d₂/λ)(d₂ + d₁/λ).
  - This answers old Problem 7.6, now Problem 8.6, positively for λ₀ = 2/5.
- **Remark 7.4.** Logic correct; the only issue is the coefficient fixed by R1.
- **Proposition 7.5 (only for 0 < κ ≤ ½ and 0 < λ ≤ sin(κ/16)).**
  - The residue classes mod 4 and the multipliers m^(0), m^(2).
  - The cut-offs w and v = 2F₆ − F₃, and the convex-sequence criterion.
  - m_lo = 71/480, m_mid ≥ 0.15787, m_hi ≥ 0.68167.
  - The high part via Bohr–Favard, with c_κ − πb_κ/(2x_c) > 0.
  - Carlson's inequality with Plancherel normalisation, and Poisson periodisation.
  - The bounds n₀ₐ, n₀_b, n₂ₐ, n₂_b and the assembly in Step 5.
- **Remark 7.6.** (i) is correct: the limit 1/(1 − sinc κ) and 1 − sinc κ ≤ κ²/6. (ii) has F3 applied. For (iii), see R5.
- **Lemma 7.7 and Proposition 7.8.**
  - The derivatives D_uU, D_uV, D_uA, D_u[V/PS³], D_u[U²C/P²S⁵] and Υ with its partials.
  - The a- and e-constants, and the α-constants taken from the proof of Proposition 5.10 (`prop:A`).
  - The absorption λ⁴d₃² ≤ λ₀²η₀λ²d₃ and its companions.
- **Remark 7.9.** (i) is a correct specialisation, and (ii) gives (T1) without κ⁻³.
- **§7.6, Theorem 1.9(a).**
  - The case split: λ > λ₁ goes through Proposition 6.8, using d₃ ≤ γ_u ≤ Γ₃λ₁ < Γ₃λ.
  - For λ ≤ λ₁: the smooth part (Bernstein, ‖V_N‖ ≤ 3, giving B_<), the rough part (Bohr–Favard twice, giving B_>;
    L_λ f_>‴ = −(I − V_{N₀})N‴; Proposition 7.5 applied to G = f_>″…; the tame bound, giving K_Σ), and the absorption
    A_<B_< + (4A_>B_>C_LK_Σ + A_qλ₁)γ_u ≤ ½.
  - The final step through Proposition 5.12, using 2A₀γ_u ≤ c₀′.
- **Theorem 1.9(b).** Lemma `normalise` with C₃ ≤ 122.24 and γ_u′ = γ_u/C₃ ≥ 1.87·10⁻⁹; Γ′ ≤ 2.2859·10⁻⁷ ≤ γ_u; and
  λ ≤ π((1 + Γ′)/(1 − Γ′))²/9 ≤ 0.349067 ≤ 2/5 for D > 7/18 (Proposition `limit`(b)). It is uniform in
  D ∈ (7/18, ½) and assumes h_{AK} ∈ C³ (F5).
- **Hypotheses of cited results.** Those of Lemmas 5.1 (`B1`), 5.9 (`E`), 5.11 (`Rprime`), 5.13 (`normalise`),
  6.1 and 6.2 (`chordid`, `chordid2`), and of Propositions 2.4 (`reform`), 2.6(b) (`limit`), 5.10 (`A`),
  5.12 (`Cprime`) and 6.8 (`rig3`) are satisfied where they are used.
- **The six hostile fixes are applied.**
  - F1: 2.2993·10⁻⁷ in §7.6, Table 3, §1.9 and §7.7.
  - F2: 0.349067 in §7.6, §1.9 and §7.7.
  - F3: O(κ²) in Remark 7.6(ii) and §1.9.
  - F4: the range λ ≤ sin(κ/16) at the end of §7.6, in Remark 8.7 and in §1.9. The §1.3 outline is missing it (R4).
  - F5: h_{AK} ∈ C³ in Theorem 1.9(b).
  - F6: C_A′ in Section 7, §1.9 and §7.7.

### 2. Items flagged by the writer

- **Rounding.** 2.299350e-07 is printed rounded to nearest, so the true value is ≥ 2.2993495·10⁻⁷ > 2.2993·10⁻⁷.
  0.349066 is printed rounded to nearest, so the true value is < 0.3490665 < 0.349067. Both printed values in the
  paper are on the safe side. They agree with the hostile enclosures 2.299349553·10⁻⁷ and 0.3490661696, and the
  explanation in §7.7 is logically correct (but see O6).
- **κ = 0.091.**
  - The rule matches the script's output line "largest kappa on the grid 0.001*j with A_< B_<(kappa) <= 1/4 →
    kappa = 0.091", and A_<B_< increases with κ.
  - The statement that neither verification checked it is accurate: the first blind report says "κ = 0.091 is the
    value at which C_L is claimed", and the hostile audit scanned only C_Lκ², not γ_u(κ).
  - It is harmless, because no proof uses the maximality of κ. The γ_u values printed for other κ, however, are
    rounded the unsafe way (R2).
- **(‡) C³ corollaries are correct.**
  - Corollary 1.4 is stated for every m ≥ 2.
  - The Leibniz/Faà di Bruno step of the proof of Corollary 1.6 works in C³.
  - For K in the C^{3,α} class, h_{T⁻¹K} ∈ C³, so Theorem 1.9(b) (which requires h_{AK} ∈ C³) applies with
    γ = 1.87·10⁻⁹ when D > 7/18.
  - In Corollary 1.7 the branch D ≤ 7/18 uses only sup-norm closeness, through [ANRSY, Theorem 1.1].
- **The new title is accurate.** "uniform local rigidity in C³" refers to Theorem 1.9, and "C² limits" to Theorem 1.1
  and its corollaries. The title in `\title` and in `pdftitle` is the same.

### 3. Consistency

- **The diff from v4 (164f6cda) to v5 is confined to:**
  - title and metadata;
  - abstract;
  - §§1.3–1.9;
  - two forward references in Section 6 (the introduction of `sec:below`, and the heuristic after Proposition 6.10);
  - the new Section 7 (old lines 1401–1427 onward);
  - Section 8 (Question (Q) paragraph, Problem 8.6, Remark 8.7).

  The bibliography is unchanged. The v4 material is otherwise untouched.
- **Numbering (from `main.aux`).**
  - Theorem 1.9 is `thm:uniform3`.
  - Section 7: 7.1 `lem:keyid`, 7.2 `lem:endpoint`, 7.3 `thm:tame`, 7.4 `rem:tameblind`, 7.5 `prop:hf`, 7.6 `rem:CL`,
    7.7 `lem:twoscale`, 7.8 `prop:twoscale`, 7.9 `rem:twoscale`; equations (7.1)–(7.2); Table 3.
  - Section 8: 8.1 `rem:multipliers`, 8.2 `rem:routes`, 8.3 `prob:local`, 8.4 `prob:m2`, 8.5 `rem:m3`, 8.6 `prob:tame`
    (old 7.6), 8.7 `rem:conditional`.
  - All internal references use `\ref`. The only hard-coded statement numbers are inside citations, or ("Theorems 5.4
    and 5.5") refer to [BMT].
- **Abstract, introduction, scope and open problems agree.**
  - Question (Q) is open, and Theorem 1.9 does not answer it.
  - Uniform C² rigidity (Problem 8.4) and non-smooth limits are open.
  - The organisation paragraph includes Sections 7 and 8.
- **§1.9 credits match `AUDIT.md`, `audit_hostile_E.md` and both blind reports**, apart from R5.
  - The hostile verdict: "valid with fixes", no fatal or serious issue, six minor fixes.
  - The observation that λ < 1 suffices.
  - The first blind reconstruction: γ_u = 1.097·10⁻⁶ and γ_u′ = 8.97·10⁻⁹; it did not reconstruct Proposition 7.5.
  - The second blind reconstruction: 1016.58, 9.557/κ², the lower bound 724.85, a different route, and the
    monotonicity proof (E2 lines 166–168).
- **The (†) markers** agree with STATUS, apart from R3.

### 4. Code

- **Files.** md5s and sizes of the eight new files and `code/README.md` match STATUS. There are 38 files in `code/`,
  none ≥ 1 MB.
- **Reruns.** I copied `code/` to `/tmp/a1v5_rerun_131631` and ran each script on one thread (taskset -c 0, all
  thread variables 1). Exit status 0, empty stderr, and all four outputs byte-identical to the recorded ones. Times:
  `constants_E.py` 0.20 s, `constants_hostile_E.py` 0.15 s, `constants_blind_E.py` 0.07 s, `certify.py` 4.52 s;
  the paper says 0.2, 0.15, 0.07 and 4.8 s.
- **`constants_E.py` against the paper.** Every number in Table 3 and in the text agrees, in particular:
  - δ̄, κ_t, c_τ; K₁, K₂, K₃, C_N (Theorem 7.3: 3.7252, 4.1626, 5.5059, 5.9276).
  - λ₁ ∈ [5.68746, 5.68747]·10⁻³.
  - m_mid, m_hi; the three terms of C_L: 8.396619, (n₀ₐn₀_b)^{1/4} = 6.95009, (n₂ₐn₂_b)^{1/4} = 4462.854;
    C_L = 4478.2005 ≤ 4478.3.
  - A_max, a_W, a_Λ, the e- and α-constants, A_<, A_>, A_0, A_q (2.2200, 7.5917, 179.50, 14.761).
  - B_<, B_>, K_Σ; A_<B_< ≤ 0.24926; the γ_u entries 7.2426·10⁻⁵, 1.4673·10⁻⁶, 2.2993·10⁻⁷.
  - γ_u′ ≥ 1.873364·10⁻⁹; Γ′ ≤ 2.2859·10⁻⁷.
  - Remark 7.9(i)–(ii): 193.11 ≤ 193.2, 79.54 ≤ 79.6, 2.3593, 13.045, 190.76.
  - The output ends with "all checks passed".
  - The only mismatch is the sensitivity line (R2).
- **`constants_hostile_E.py`.** The output reads "86 OK, 3 FAIL", and the three failures are exactly the two printed
  values that F1 and F2 corrected, as §7.7 and README say. The leading coefficient is 36.95149786, and
  C_L(0.091) ≤ 4478.200474 supports "4478.21" in §1.9.
- **`constants_blind_E.py`.** K₁ 1.098567, K₂ 3.253957, K₃ 1.275216, K₄ 2.062015 (R1), C_N 4.078763; A_< 2.516822,
  A_> 8.386256, A_0 152.941495, A_q 20.486049; γ_u = 1.0970·10⁻⁶ and γ_u′ = 8.9738·10⁻⁹. All agree with
  Remarks 7.4 and 7.9(iii) and §7.6, except K₄.
- **`certify.py`.** It runs with ctx.prec = 120, as the paper says. C_L(0.091) ≤ 1016.5737 supports ≤ 1016.58;
  1/(1 − sinc 0.091) ≥ 724.8502 supports ≥ 724.85; κ²C_L^cf at κ = ½ is ≤ 9.55618, giving 9.557/κ².
- **README.** The version 5 section agrees with all of the above.

### 5. Build and hygiene

- **Build.** Four pdflatex passes in `/tmp/a1v5_build_132112`: 0 errors, 0 warnings, no undefined references, no
  overfull or underfull boxes, 46 pages, and no "??" in the pdftotext output. The extracted text is identical to that
  of the working-tree `main.pdf`, after normalising whitespace.
- **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the PDF Author is exactly "Curated by Paata
  Ivanisvili". PDF Creator and Producer are empty.
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." occurs exactly once, in both the source
  and the PDF.
- **Names and links.** No other company or product names, e-mails or affiliations. The only links are the seven
  doi.org `\href`s, printed as "doi:…", unchanged since v4, where both audits accepted them. No URL is printed.

## For the coordinator

- The verdict is PASS WITH FIXES, with five minor required fixes (R1–R5, eight Old/New pairs). All Old strings are
  unique, and the fixed copy builds cleanly (`code_audit1_v5/check_fixes.py`).
- R1 and R2 are slips of the same kind as F1 and F2: printed decimals rounded the unsafe way.
  - R1 originates in `blind_reconstruction_E.md` ("K₄ ≤ 2.0620"), which `AUDIT.md` (fifth pass) repeats. Consider
    noting the correct value 2.0621 there.
  - After R1, the rounded figures give 3.2540 + 0.4·2.0621 = 4.07884, while the paper keeps C_N ≤ 4.0788 (Remark 7.4,
    §8.6, STATUS). That stays correct, because the script encloses K₂ + λ₀K₄ directly (4.078763). If you prefer the
    rounded figures to add up, change all three to 4.0789.
- R2 concerns statements that the paper already says no verification checked. The fix only corrects the rounding
  direction.
- STATUS.md does not mention K₄ or the κ-sensitivity values, so R1 and R2 need no STATUS change. R3 makes the paper
  agree with STATUS's (†) table.
- After the fixes, `main.pdf` must be rebuilt. The current working-tree PDF matches the audited `main.tex`.

## Progress log

- 13:07 md5s of `main.tex` and `main.pdf` match the task statement.
- Before 13:16: read ROLES.md, STATUS v5, the fifth pass of AUDIT.md, `audit_hostile_E.md` and the v4→v5 diff.
  Re-derived Section 7 by hand: Lemmas 7.1, 7.2 and 7.7, Theorem 7.3, Propositions 7.5 and 7.8, and §7.6 with
  Theorem 1.9(b). Checked the six hostile fixes. Found R3 and R4.
- 13:16–13:20 Checked the code md5s; reran the four scripts from /tmp on one thread; outputs byte-identical. Compared
  the numbers with the paper and found R1 and R2.
- 13:20–13:27 Checked the hint quotation (R5), the four-pass build, hygiene, numbering, and the uniqueness of every
  Old string (with a test build of the fixed copy).
- 13:29 Report finalised.

## Confirmation of revision 1

2026-12-10, 13:31–13:35 UTC. Revision 1 is commit ebe367cb. `main.tex` md5 867f75fbdd2441e1a88525390ec90663 is the
same in the working tree and in the commit. The working-tree `main.pdf` md5 is 1b1ebb3a7959f6dca3741f74cbb75a57,
46 pages. Owner directive respected: no constants were computed. No git writes; only this report was edited. I did
not open the other auditor's report or folder.

**Verdict: PASS.**

- **(a) My fixes are in place.** Script `/tmp/a1v5_confirm_rev1.py` takes `main.tex` at 2d735da3 and applies, in
  turn, my eight replacements R1a–R5b (the Old/New strings of `code_audit1_v5/check_fixes.py`) and the coordinator's
  four further replacements. Each Old string occurred exactly once. The result is byte-identical to `main.tex` at
  ebe367cb (255633 bytes). The changes appear in the PDF text: "2.0621" in both places, "4.4·10⁻⁸" and "1.7·10⁻⁷",
  "(†) Assume" in Lemma 7.7, "Proposition 6.8 applies directly", the full hint in §1.9, and "the one-line strategy of
  the write-up as a hint" in Remark 7.6(iii).
- **(b) The four other changes are correct.**
  - §1.7, "a better constant that implies it (a smaller upper bound, or a larger radius)". Correct: a smaller
    certified upper bound, or a larger certified radius, implies the stated one. This also covers my optional O5.
  - §1.9, the new sentence on Lemma 6.2 (`lem:chordid2`). Lemma 6.2 is marked (†). §1.8 says that in the fourth
    pass only the hostile audit re-derived its identities. In the fifth pass, the write-up took it from the fourth
    pass (`constructor_E.md` line 52), the blind reconstruction's proof of Proposition 7.8 starts from
    "lem:chordid2(d)" (`blind_reconstruction_E.md` line 251), and the hostile audit does not re-derive it.
  - §1.4, "a function of k arcsin λ that depends on λ only through two parameters close to 1". Correct: on each class,
    m^(c) depends on λ only through cos β₀ and ς = β₀/λ, using ς·sinc(2β₀) = cos β₀. This also covers my optional O2.
  - §7.4, "only through the parameters cos β₀ and ς, which stay in fixed intervals near 1 (Step 1 of the proof
    below)". Correct: Step 1 of the proof of Proposition 7.5 states ς ∈ [1, b_κ] and cos β₀ ≥ c_κ.
- **(c) Nothing else changed in `main.tex`.** This follows from the byte-identity in (a). The diff has 11 changed
  lines, all accounted for by the 12 replacements. The `STATUS.md` entry "Version 5, revision 1" describes exactly
  these replacements.
- **(d) Fresh build.** Four pdflatex passes in `/tmp/a1v5_rev1_build_133259`: 46 pages, 0 errors, 0 warnings, no
  undefined references, no overfull or underfull boxes, and no "??". After whitespace normalisation, the pdftotext
  output is identical to that of the working-tree `main.pdf`. The PDF Author is "Curated by Paata Ivanisvili", and
  the acknowledgment appears exactly once.
