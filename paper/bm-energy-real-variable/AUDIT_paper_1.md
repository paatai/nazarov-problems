# Paper audit 1: `paper/bm-energy-real-variable/` (problem N151)

Role: paper auditor 1 (`targets/ROLES.md`). Audited files: `main.tex` (md5 `f1136e8237223cb94132f12dfc2f66ff`, commit
e449fbb2), working-tree `main.pdf` (md5 `5d3ce439cd63a2c9c837c7e71a85a113`, 13 pages), `STATUS.md`, `code/`. Reference record:
`targets/bm-energy-real-variable/AUDIT.md` (coordinator's verdict, lines 39–46), with `constructor_A.md` (the write-up),
`audit_hostile.md`, `blind_reconstruction.md`, `NOTE.md` and `problems/N151-*/problem.tex`. I did not open
`AUDIT_paper_2.md` or `code_audit2/`. I ran no git write command. In the repository I wrote only this report and
`code_audit1/`. Third-party sources went to `/tmp` only.

## Verdict: PASS WITH FIXES (all fixes minor)

I checked all the mathematics line by line and found no error. This includes the writer's own additions marked ‡: the
general Proposition 3.3 with its constants 2·4^7, 40, 80 and the multiplicity-two claim, and Theorem A for ε > 1. The
results and their novelty labels match the verified record (`AUDIT.md`). Four places misreport how a result was
verified:

- R1: the §1.4 "Verification" paragraph says the hostile audit "reran the numerical checks". The record does not
  support this.
- R2: the same paragraph says "Theorems A and B are therefore verified by both passes". This is too broad. The blind
  reconstruction proved Theorem B only for β < 1. The particular weight of Theorem A was checked, by the hostile audit
  alone, only for 0 ≤ ε ≤ 1.
- R5: the statement of Proposition 3.3 carries no ‡ marker, although its general form is new in the paper.
- R6: Lemmas 5.1 and 5.2 carry no † marker, although only the hostile audit checked them.

The bibliographic data of all 14 references are correct. R3: the novelty paragraph names a preprint and "Vasilyev's
multidimensional papers" without citing them; I identified all three works. R4: a remark on one script's constant
("an earlier constant") has no support in any file. The six scripts reproduce their stored outputs byte for byte. The
build is clean, and the author line, PDF metadata and acknowledgment follow `ROLES.md`.

## Required fixes (all minor)

I checked every Old string below: each occurs exactly once in `main.tex`. The script `code_audit1/check_fixes.py` does
this check. It then applies all fixes in this report, required and optional, to a copy in `/tmp` and compiles it with
four pdflatex passes. The result has 0 errors, 0 warnings, no overfull or underfull boxes and no "??", and it is 14
pages long. The log is `code_audit1/check_fixes.log`.

**R1 (minor; claim not in the record).** §1.4 says the hostile audit "reran the numerical checks". Neither
`audit_hostile.md` nor `AUDIT.md` records a rerun of the write-up's scripts. The hostile audit's only numerical work is
its own script `check_lemmaH_example.py`, which tests the original and the corrected example of Remark 7.5
(`audit_hostile.md`, lines 260–263). The paper writer reran all six scripts (`run_reruns.sh`), as §8 already says.

Old:
```
and reran the numerical checks;
```
New:
```
and checked the original and the corrected example of Remark~\ref{rem:growth} numerically;
```

**R2 (minor; claim broader than the record).** The sentence "Theorems A and B are therefore verified by both passes"
overstates the record in two places.

- For Theorem B: `blind_reconstruction.md`, Theorem 3.2 (line 187), is stated and proved for "0 < β < 1" only. The case
  β = 1 was checked only by the hostile audit, which re-derived the write-up's proof and reduced the case to BM1
  (`audit_hostile.md` line 112).
- For Theorem A: the particular weight was checked only by the hostile audit, and only for 0 ≤ ε ≤ 1. The write-up's
  (B2) reads "For every ε ∈ (0, 1]", and the hostile audit re-derived (B2). The blind reconstruction used its own
  weights. The extension to ε > 1 is the writer's. The ‡ marker for it sits only at the end of the proof, and the
  statement of Theorem A is unmarked.

The parenthesis after the sentence corrects only part of this.

Old:
```
Theorems~\ref{thmA} and~\ref{thmB} are therefore verified by both passes (for Theorem~\ref{thmA}, the blind reconstruction proved the existence of such weights with its own examples, and the particular weight of Theorem~\ref{thmA} was checked by the hostile audit);
```
New:
```
Theorems~\ref{thmA} and~\ref{thmB} are therefore verified by both passes, with these qualifications: for Theorem~\ref{thmA}, the blind reconstruction proved the existence of such weights with its own examples, and the particular weight of Theorem~\ref{thmA} was checked by the hostile audit for $0\le\eps\le1$ (the extension to $\eps>1$ is \newinpaper, see the end of its proof); for Theorem~\ref{thmB}, the blind reconstruction treated $0<\beta<1$ only, and the case $\beta=1$, which reduces to Theorem BM1 (Remark~\ref{rem:known}), was checked by the hostile audit only;
```

**R3 (minor; works named without citation).** The novelty paragraph (line 134) ends with "a 2026 preprint on radial
Beurling–Malliavin multipliers in $\R^d$, and Vasilyev's multidimensional papers", with no bibliographic data. A reader
cannot find these works. Nothing in `ROLES.md` requires leaving them out: `audit_hostile.md` §11 (line 286) names the
preprint "Wei 2026", and no company name is involved. I identified the three works:

- L. Wei, *Radial Beurling–Malliavin multipliers: a characterization and sharp logarithmic criteria*,
  arXiv:2611.35593. It was submitted on 2026-11-26, and I checked the title and author on its arXiv page. It is also the
  newest of the 40 works citing [MNH06] and one of the 4 works citing [Va24] in OpenAlex, both counts checked today.
- I. Vasilyev, *On the multidimensional Nazarov lemma*, Proc. Amer. Math. Soc. **150** (2022), no. 4, 1601–1611,
  DOI 10.1090/proc/15805 (Crossref).
- I. Vasilyev, *The Beurling and Malliavin theorem in several dimensions*, Math. Ann. **391** (2025), no. 4, 6057–6072,
  DOI 10.1007/s00208-024-03071-9 (Crossref). It also cites [Va24].

R3a. Old:
```
a 2026 preprint on radial Beurling--Malliavin multipliers in $\R^d$, and Vasilyev's multidimensional papers.
```
New:
```
a 2026 preprint on radial Beurling--Malliavin multipliers in $\R^d$ \cite{Wei26}, and Vasilyev's multidimensional papers \cite{Va22,Va25}.
```
R3b. Old:
```
\bibitem[Va24]{Va24}
```
New:
```
\bibitem[Va22]{Va22} I.~Vasilyev, \emph{On the multidimensional Nazarov lemma}, Proc. Amer. Math. Soc. \textbf{150} (2022), no.~4, 1601--1611; DOI 10.1090/proc/15805.

\bibitem[Va24]{Va24}
```
R3c. Old:
```
arXiv:2203.16674. (Numbering of the arXiv version.)
```
New:
```
arXiv:2203.16674. (Numbering of the arXiv version.)

\bibitem[Va25]{Va25} I.~Vasilyev, \emph{The Beurling and Malliavin theorem in several dimensions}, Math. Ann. \textbf{391} (2025), no.~4, 6057--6072; DOI 10.1007/s00208-024-03071-9.

\bibitem[Wei26]{Wei26} L.~Wei, \emph{Radial Beurling--Malliavin multipliers: a characterization and sharp logarithmic criteria}, preprint, 2026, arXiv:2611.35593.
```
These fixes keep the bibliography in alphabetical order. If the coordinator prefers not to add references, the
alternative is to delete both mentions. I do not recommend that.

**R4 (minor; statement not supported).** The `shadow_check.py` item in §8 (line 418) says "the script's message says
$20$, an earlier constant". No file documents an earlier constant 20. The script's docstring says "Claim of the lemma:
int_J S <= 20 int_{[-1/2,1)} Omega", and `blind_reconstruction.md` Lemma 3.3(c) gives 12. The output agrees with both
bounds: the worst ratio is 1.9899 ≤ 12 ≤ 20.

Old:
```
the script's message says $20$, an earlier constant
```
New:
```
the script's message tests the weaker bound $20$
```

**R5 (minor; missing marker).** Proposition 3.3 is stated for general $a_j\in[2^j,2^{j+1}]$, with the writer's
constants. The paragraph after the proof (line 202) says that this generality and these constants are ‡, but the
statement itself carries no marker. Under the convention of §1.4, an unmarked statement reads as checked by both passes.
Neither pass proved the general form: the write-up proved the case $a_j=x_j$ with disjoint $N_j$, and the blind
reconstruction proved the case $a_j=2^j$. Elsewhere the paper puts the marker at the start of the statement body (Theorem
C, Proposition D, Theorem 6.1, Theorem 7.2, Proposition 7.3).

Old:
```
Let $\Om\ge0$ be measurable. Suppose that for every $j\ge j_0$
```
New:
```
\newinpaper\ (In this generality; see the paragraph after the proof.) Let $\Om\ge0$ be measurable. Suppose that for every $j\ge j_0$
```

**R6 (minor; missing markers).** Lemma 5.1 (the write-up's Lemma 1) and Lemma 5.2 (the write-up's Lemma 2, "the
Nazarov cost criterion") are unmarked, but only the hostile audit checked them: `AUDIT.md` line 26 says "Lemmas 1, N
valid, Lemma 2 VALID WITH FIXES (minor)", and that is the hostile audit's finding. The blind reconstruction proved
Theorem B by another route (a shadow majorant, then its own Proposition 3.4 after Vasilyev) and never treats these two
statements. Both are free-standing results rather than standard facts of §2. Under the convention of §1.4 they need †.
The sentence "the proofs written here ... were checked line by line by the hostile audit" does not mark the statements.

R6a. Old:
```
There is an absolute constant $A_0\ge1$ with the following property.
```
New:
```
\onepass\ There is an absolute constant $A_0\ge1$ with the following property.
```
R6b. Old:
```
Let $\Om\ge0$, $\Om\in L^1(P)\cap L^\infty_{\mathrm{loc}}$, with $N_\delta(\Om)<\infty$ for every $\delta\in(0,1]$.
```
New:
```
\onepass\ Let $\Om\ge0$, $\Om\in L^1(P)\cap L^\infty_{\mathrm{loc}}$, with $N_\delta(\Om)<\infty$ for every $\delta\in(0,1]$.
```

## Optional suggestions

Each Old below also occurs exactly once in `main.tex`. They stay unique after the required fixes, and
`check_fixes.py` applies them too.

**O1 (proof of Theorem 6.1, part (b), additive constants).** By definition s = φ − π⌊φ/π⌋ − π/2, so
s ≡ φ − π/2 (mod π). Hence "s + const ≡ φ" holds only up to a constant. This is harmless, because a constant phase does
not affect outerness, but the line should carry the constant, as in [MNH, §1.10].
Old: `$-hM=s+\mathrm{const}\equiv\phi\equiv\pi\sigma x+h\Om_1\pmod\pi$`
New: `$-hM=s+\mathrm{const}\equiv\phi+\mathrm{const}\equiv\pi\sigma x+h\Om_1+\mathrm{const}\pmod\pi$`
The symbol φ also has two meanings: it is 2πσx + 2g in the paragraph before the proof and πσx + g in the proof.
Consider renaming one of them.

**O2 and O8 (Vasilyev's numbering).** The journal version (Anal. PDE 17 (2024), no. 9) uses the same numbers as the
arXiv version: Theorem 1, Lemmas 1, 2, 4 and Theorems A, B, as I checked in the publisher's text. Only the page reference
[Va24, p. 10] in the proof of Lemma 5.1 needs the arXiv version. I checked that arXiv p. 10 contains the estimates S₁,
S₂, S₃ for neighbouring, smaller and larger cells.
O2. Old: `\cite[Theorem~1]{Va24} (numbering of the arXiv version).`
New: `\cite[Theorem~1]{Va24} (the same number in the arXiv and journal versions).`
O8. Old: `(Numbering of the arXiv version.)`
New: `(Page references are to the arXiv version; its theorem and lemma numbers agree with the journal version.)`
The match is case-sensitive, so O8 is unique before and after R3c.

**O3 (§1.4, where the proofs come from).** The paper says "the proofs written here are those of the original
write-up". Two proofs differ from the write-up: the proof of Lemma N uses the blind reconstruction's normalization with
the exact constant k_c (STATUS item 4), and Proposition 3.3 uses the writer's constants.
Old: `the proofs written here are those of the original write-up, with the fixes above, and were checked line by line by the hostile audit.`
New: `the proofs written here are those of the original write-up, with the fixes above (the proof of Lemma~\ref{lem:N} uses the normalization of the blind reconstruction), and were checked line by line by the hostile audit, except where marked.`

**O4 (Remark 3.4).** The remark says "the rest of the proof is unchanged", but that proof starts from
Ω₂ = Ω₁ + C₀ ≥ 0, which uses Ω₁ ≥ Ω − C₀, and this is not a hypothesis of the remark. The argument does work, with
different constants. Lemma N needs no positivity, and with y_j = H_j/(4C₁) one gets P_y∗Ω₁(ξ_j) ≥ H_j/4. The far part is
bounded through Ω₁⁺ in place of Ω₂, and the near part gives ∫_{N_j}Ω₁⁺ ≥ πH_j²/(32C₁).
Old: `and the rest of the proof is unchanged.`
New: `and the rest of the proof applies to $\Om_1$ itself, with $\Om_1^+$ in place of $\Om_2$ and $y_j=H_j/(4C_1)$; only the constants change.`

**O5 (end of Example 6.2).** In the proof of Theorem C only the indices n > n₀ carry logarithmic pieces, and n₀
depends on η. The bound |f| ≤ Const·e^{−Ω₁} gives zeros of order at least N_j, not exactly N_j.
Old: `The zeros of the resulting $f$ sit at the centres $x_j$, with multiplicity $\lceil\theta_j\rceil$.`
New: `The resulting $f$ vanishes at each centre $x_j$ with $j>n_0$ to order at least $\lceil\theta_j\rceil$.`

**O6 (notation clash).** K₀ is the constant of Kolmogorov's inequality in (F1), and it is reused as K₀ = 8π²/c in the
proof of Proposition 7.3. Four Old/New pairs rename the second one:
`$K_0=8\pi^2/c$` → `$K_*=8\pi^2/c$`; `$\theta=\delta s/(K_0A_1)$` → `$\theta=\delta s/(K_*A_1)$`;
`$\theta/(\delta s)=1/(K_0A_1)$` → `$\theta/(\delta s)=1/(K_*A_1)$`; `8\pi^2H'|I|/K_0` → `8\pi^2H'|I|/K_*`.

**O7 (§1.4, what the blind reconstruction was given).** The blind reconstruction was not given Theorems A and B as
stated in the paper. Its H2 was an existence statement for ε = 0 ("some Ω ≥ 0 in L¹(P) with finite energy admits no
majorant ..."), and its H1 had the one-sided condition inside the blocks only (`blind_reconstruction.md` lines 3, 26
and 29; `AUDIT.md` line 20). The rest of the paragraph explains this, but its first clause does not.
Old: `A \emph{blind reconstruction}, given only the hypotheses and the claimed conclusions of Theorems~\ref{thmA} and~\ref{thmB},`
New: `A \emph{blind reconstruction}, given only the statements (no proofs) of an existence form of Theorem~\ref{thmA} for $\eps=0$ and of a form of Theorem~\ref{thmB},`

**O9 (related works not mentioned).** I did not read these in full and checked only their arXiv pages.
- P. Lissy, *Effective multipliers for weights whose log are Hölder continuous. Application to the cost of fast
  boundary controls for the 1D Schrödinger equation*, arXiv:2502.04859 (2025). It gives a simple, explicit proof of BM1
  for weights whose logarithm is Hölder continuous with exponent less than 1, using a modified Hilbert transform and
  harmonic extension. This is a real-variable-flavoured proof in the setting of the classes V_β. The novelty paragraph
  could list it next to [KK24].
- A. Bergman, *A remark on the Beurling–Malliavin theorem in several variables*, arXiv:2512.07271 (2025). It concerns
  radial functions and simplifies an argument of Vasilyev.
- A. Bergman, arXiv:2509.21229 (2025), on doubling weights in Toeplitz kernels.

None of the three abstracts mentions one-sided conditions, obstructions to majorants, or quantized phases.

**O10 (proof of Proposition 7.3, cosmetic).**
- With I = [0, Ts] closed, there are T + 1 spike positions in I, not T. The bounds have room for this.
- For y_m at an endpoint of I, the interval W_m sticks out of I, and the covering inequality holds only on I. Using
  W_m ∩ I changes nothing, since y ≥ s + w.

**O11 (novelty paragraph, [BeHa15]).** I checked the survey in its arXiv version (arXiv:1309.7130). Its section "On
the proofs of the BM-theorem" describes the original energy proof and real-variable proofs of BM1 only, so the
paper's claim that "the survey [BeHa15] gives no elementary proof" holds. Its first lemma, Lemma 1.1, is Borichev's
lemma. Whether an audit pass may be cited in the paper is the coordinator's decision. If so:
Old: `The survey \cite{BeHa15} and the papers \cite{HM03a,HM03b} were not checked against their full text.`
New: `The papers \cite{HM03a,HM03b} were not checked against their full text; the survey \cite{BeHa15} was checked in its arXiv version.`

## What I verified independently

### 1. Mathematics (line by line)

- **§2, standard facts.** I checked these against MNH:
  - (F1), Kolmogorov;
  - (F2), the M. Riesz–Smirnov identity v(·, y) = P_y∗(hF), with normalization v(0, 1) = 0;
  - (F3);
  - (F4), E(u) = 4π²∫|ξ||û|² = 2πD(U): I redid the Fourier computation ∫|e^{2πihξ} − 1|²h^{−2}dh = 4π²|ξ|;
  - (F5);
  - (F6): I re-derived E(fg) ≤ 2‖g‖²E(f) + 16‖g‖‖g′‖∫f² from ∫min(2‖g‖, ‖g′‖|t|)²t^{−2}dt = 8‖g‖‖g′‖.

  The normalization of h in §2 matches the definition in MNH §1.7, kernel 1/(x−t) + t/(t²+1). The form of
  [MNH, Theorem 1] used in §2 matches the statement in MNH §1.14.
- **Lemma 3.1 (Lemma N).** Correct. I checked the substitution identity for k_c, including the formula
  k_c = π^{−1}∫Ω₁(r)(r/(1+r²) − (r−c)/(1+(r−c)²))dr and its integrability (STATUS item 4). I also checked
  hΔ_c = D_c − k_c ∈ L^∞, the application of (F2) to Δ_c, ∂_x v ≤ C₁, the Cauchy–Riemann step and the Lebesgue-point
  limit. The two-sided version is also correct.
- **Proposition 3.3, general form (‡; STATUS item 1).** Correct, constants included.
  - |t − ξ_j| ≥ 2^{j−3} − 1 ≥ 2^{j−4} off N_j.
  - (t − ξ_j)^{−2} ≤ 4^{4−j} ≤ 2·4^7/(1+t²) for |t| ≤ 2^{j+3}.
  - |ξ_j| ≤ 2^{j+1} + 1 ≤ 2^{j+2} ≤ |t|/2, hence (t − ξ_j)^{−2} ≤ 8/(1+t²) for |t| > 2^{j+3}.
  - Dominated convergence gives T′_j → 0.
  - The near part gives ∫_{N_j}Ω₂ ≥ πH_j²/(8C₁).
  - N_j ⊂ [7/8·2^j, 17/8·2^j], so 1 + t² ≤ 5·4^j.
  - This gives the factor 1/(40C₁), and the bound 80C₁‖Ω₂‖ follows by the multiplicity-two claim, since
    17/8·2^j < 7/8·2^{j+2}.
- **Theorem A, including ε > 1 (‡; STATUS item 2).** Correct.
  - Support [5/4·X_j, 7/4·X_j] ⊂ J_j; vanishing on (−∞, 20] (5/4·16 = 20).
  - r_j = 2^{j−2}e^{−j/4} ≥ 2^{0.639j−2}.
  - ∫Ω_j dP ≤ (8/(25π))h_j/L_j ≤ 4j^{−3/2}.
  - E(Ω_j/x) ≤ 4π²h_j²/L_j + 16(1+‖χ₀′‖)h_j²/L_j² = O(j^{−2}), including the bound ‖g_j′‖ ≤ (1+‖χ₀′‖)X_j^{−2}.
  - P_ε mass of [−a, a] equals (2/π)arctan(a/ε) ≥ 1/2 iff a ≥ ε. Since r_j → ∞, this holds for every fixed ε > 0 once
    j is large.
  - Σ(H_j/2)²4^{−j} = ¼Σ1/j = ∞.
- **Lemma 4.1.** Correct. D(V) = π∫_{e^{−L}}^1(L²r)^{−1}dr = π/L, ∫ψ_L ≤ 2/L and ∫ψ_L² ≤ 4/L².
- **Remarks 3.2, 3.4, 4.2, 4.3.**
  - Remark 4.2: the cells of length at most H_j/δ containing x_j are essential, and each maximal cell contributes at
    least h_j²/(4δ).
  - Remark 4.3: I checked the flat top r_je^{−L_j} = 1 of Ω♯, c(ε) = (2/π)arctan(1/(2ε)), and the energy series
    Σ1/(j log²j) < ∞.
  - Remark 3.4: correct, with the wording caveat in O4.
  - Remark 3.2: I did not recheck it beyond the outline, as STATUS item 14 says.
- **Theorem B, Lemmas 5.1 and 5.2.**
  - Steps 1–4 of the proof of Theorem B are correct: H/2^{|j|} → 0 from κ_j2^{−|j|(1−β)} ≤ S^{1−β}; the ρ-window;
    the β = 1 case.
  - The constants in Lemmas 5.1 and 5.2 are correct: #N(a) ≤ 11; τ finite; η ≤ 6A₀ with a limiting argument;
    additivity.
  - The claim that V_β lies in the class of Theorem B is correct: (1.1) holds with 2^{1−β}max(κ_j, κ_{j⁺}), and the sum
    is controlled since 2^{−|j|} ≤ 2·2^{−|j⁺|} (STATUS item 7).
  - Lemma 5.1(d) cites [MNH, §2.6.8] and [Va24, p. 10], and both locators are right. MNH §2.6.8, "Estimating the
    norm ‖F′‖∞", treats points at positive distance from ∪2b, and MNH §2.6.6 defines the neighbours N(a). Page 10 of
    the arXiv version has the estimates S₁, S₂, S₃.
- **Remark 5.4 (STATUS item 8).** I checked the lemma against the source of arXiv:1309.7130, where it is the first
  lemma of §1, hence Lemma 1.1: "the smallness of a function f ∈ E_{σ,1} is contagious ... |f| ≤ e^{−hT_I} on ℝ ⟹
  |f| ≤ e^{−Ch|I|} on Ĩ", with α(σ) ∈ (0, 1/2) and |Ĩ| ≍ h^{α}|I|. The application in the remark is correct:
  - take I of length 1 and h = 2H_j;
  - the bound ∫Ω dP ≤ Σ(πj²)^{−1} holds;
  - the contributions to ∫log|f| dP are of order 4^{jα}j^{−2−2α}, so their sum diverges.
- **Theorem C and Example 6.2.** Correct.
  - Theorem C (a), (b), (c) and (e): ℓ_n ≥ 1/D(0), 1 + x² ≥ (1+x_n²)/10, ‖Φ‖₁ ≤ 4(1+log 2), the bound for g_M′,
    and the bound for |P_ε∗Ψ_n − Ψ_n|.
  - Example 6.2: θ_j = 4·2^jj^{−3/2}, (D1) ≤ j^{−3/2} + 2^{−j}, (D2).
  - Theorem 6.1: correct apart from O1. The condition "Lipschitz minus nondecreasing" gives J₁ ≥ −2K/π, which is
    the direction needed in [MNH, §1.11]. MNH's own sentence, "the difference of a Lipschitz function and a monotone
    decreasing function", must be read as a sum, since its two cases are "s Lipschitz" and "s decreasing". The
    paper's wording is the correct one.
- **Proposition 7.3.** All constants are correct:
  - cH′ = 6A₁ and (f1)–(f4);
  - the bound 5A₁|I| + cH′|I| < 2cH′|I|;
  - Σ_n N_n ≤ T/100;
  - G-sum ≤ (48/s)Σ N_nℓ_n;
  - the case split, with 2cH′|I| = H′|I|/19200;
  - the final bound H′|I|/25 > 2cH′|I|.
- **Markers.** The † and ‡ markers are correct everywhere except at Proposition 3.3 (R5), Lemmas 5.1 and 5.2 (R6), and
  the statement of Theorem A for ε > 1, which R2 covers in §1.4. The [numerical] tags are correct: no proof uses
  numerical evidence.

### 2. Claims compared with the record, and honesty

| result in the paper | label in the record (`AUDIT.md`; table in `audit_hostile.md` §11) | paper |
|---|---|---|
| Theorem A (write-up's Prop. B) | VERIFIED by both passes, NEW AS FAR AS WE CAN TELL | "new as far as we can tell"; see R2 for ε > 1 |
| Theorem B (write-up's Thm. A) | verified, KNOWN IN SUBSTANCE | Remark 5.5 and the novelty paragraph say "known in substance"; see R2 for β = 1 |
| Theorem C (Thm. D + Ex. C) | hostile only; new, modest | † and "new as far as we can tell, but modest" |
| Proposition D (Prop. F) | hostile only; new, internal interest | † and "new but of internal interest" |
| Theorem 6.1 (Thm. 1′) | hostile only; KNOWN (Baranov–Havin) | †, credited to [BaHa06, Thms. 1.2, 1.4] |
| Theorem 7.2 (Thm. R) | hostile only; (ii) through [BaHa06, Thm. 1.2] | †, called "a restatement" |
| Remark 7.5 (§8 example) | example wrong, replaced by the hostile audit's | wrong example stated as wrong, corrected one credited |

- **Scope.** The scope of the obstruction is stated honestly. The abstract says "the first step cannot be carried
  out" and "A real-variable proof of the energy theorem remains open". Theorem A rules out every use of [MNH, Theorem 1]
  or of its one-sided refinement [MNH, §1.11] on a minorant of e^{C₀}ω_ε, because σ-admissibility through Theorem 1
  needs exactly Ω₁ ≥ Ω_ε − C. Remark 3.4 adds the L^p version. The interpretation paragraph is labelled heuristic.
- **The quoted question.** I checked it against MNH (St. Petersburg Math. J. 17 (2006)). The first paragraph is on
  p. 729 and the theorem is on p. 730 (STATUS item 12). Both elisions "[...]" leave the meaning unchanged. [BM1] in the
  quote is [BM62].
- **Novelty paragraph.** It matches `audit_hostile.md` §11. MNH §1.18 describes the Belov–Havin obstruction as the
  paper says. The counts "40 works citing [MNH06]" and "4 works citing [Va24]" are still right in OpenAlex today: the
  newest citing work is Wei, 2026-11-26.
- **The §1.4 verification paragraph.** The fixes the hostile audit required are all incorporated. The blind
  reconstruction's endpoint finding (Remark 5.4) is reported correctly. R1 and R2 correct the two inaccuracies; O7 is a
  smaller one.

### 3. Literature

- **The bibliography.** All 14 entries are correct:
  - [MNH06]: Algebra i Analiz 17:5 (2005) 3–68; St. Petersburg Math. J. 17 (2006) 699–744;
    DOI 10.1090/S1061-0022-06-00926-5;
  - [Va24]: Anal. PDE 17 (2024), no. 9, 3355–3369; DOI 10.2140/apde.2024.17.3355; arXiv:2203.16674;
  - [BaHa06]: Funktsional. Anal. i Prilozhen. 40:4, 3–21; Funct. Anal. Appl. 40 (2006) 249–263;
    DOI 10.1007/s10688-006-0042-z;
  - [BeHa15]: Operator Theory, Springer 2015, 581–607; DOI 10.1007/978-3-0348-0667-1_2; arXiv:1309.7130;
  - [BeHa04]: Mat. Fiz. Anal. Geom. 11 (2004), no. 4, 380–407 (Russian), as in the reference list of MNH;
  - [BM62]: Acta Math. 107, 291–309;
  - [HM03a], [HM03b]: Canad. J. Math. 55(6), 1231–1263 and 1264–1301;
  - [MP07]: Illinois J. Math. 51(2), 499–511;
  - [KK24]: Lobachevskii J. Math. 45(4), 1841–1849;
  - [Li26]: A. Limani, arXiv:2604.24900, 2026-04-27;
  - [Dur70], [HJ94], [Koo92]: standard data.
- **Vasilyev's numbering (STATUS item 6).** Theorem 1 and Lemmas 1–4 have the same numbers in the arXiv version and in
  the journal version. `problem.tex`'s "Thm. 1.1" is therefore wrong in both versions; see the coordinator list.
- **[BeHa15, Lemma 1.1] (STATUS item 8).** This is Borichev's lemma; see §1 above. I also checked the survey's claim
  against its arXiv text, the paper's claim that the survey gives no elementary proof of the energy theorem (O11).
- **Uncited works.** For the unnamed 2026 preprint and Vasilyev's multidimensional papers, see R3; for other related
  works, see O9.

### 4. Code

I reran the six scripts with `code_audit1/rerun_audit1.sh`. It copies them to a fresh `mktemp -d /tmp/...` directory
and runs each script on one thread (OMP, OPENBLAS, MKL and NUMEXPR threads set to 1) under `nice -n 10` and
`timeout 900`. The environment had Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1. All exit codes were 0. The log is
`code_audit1/rerun_audit1.log`.

| script | wall time | output md5 | compared with |
|---|---|---|---|
| `check_energy_logspike.py` | 1.25 s | `84a1296e…` | identical to `rerun_check_energy_logspike.txt` |
| `check_lemmaN.py` | 1.32 s | `196cf8f2…` | identical to `rerun_check_lemmaN.txt` |
| `energy_logspike.py` | 0.44 s | `f4b800b5…` | identical to `energy_logspike.txt` and `rerun_…` |
| `lemmaN_check.py` | 3.75 s | `96a35ee0…` | identical to `lemmaN_check.txt` and `rerun_…` |
| `shadow_check.py` | 37.3 s | `fd0ab0d0…` | identical to `shadow_check.txt` and `rerun_…` |
| `check_lemmaH_example.py` | 0.30 s | `48286c7a…` | identical to `check_lemmaH_example.txt` and `rerun_…` |

- **Agreement with the paper and STATUS.** The md5s and the origins agree with the STATUS table. The values quoted in
  §8 and in the text agree with the outputs:
  - 0.4467, 0.6281, 0.7903, 0.8933;
  - −1.10·10^{−6};
  - 8.79 → 18.05;
  - −3.6·10^{−5};
  - 1.9899 and 8.88·10^{−16};
  - 0.876, 0.986, 0.9997.
- **The write-up's quoted values.** The write-up quotes 0.45, 0.63, 0.79, 0.89 and −1.1·10^{−6} (`constructor_A.md`
  lines 197–199 and 230–232), which matches the paper's claim that the two scripts reproduced its values.
- **Cross-check between two independent scripts.** E(w_L) = L²E(ψ_L), so the write-up's script and the blind
  reconstruction's script can be compared. They agree to three or four digits: E(ψ_L) = 8.786, 6.185, 3.895, 2.204 for
  L = 1, 2, 4, 8 from `energy_logspike.txt`, against 8.786, 6.185, 3.895, 2.203 from `rerun_check_energy_logspike.txt`.
- **Shadow constants, 20 against 12.** These are consistent: the script tests the weaker bound, and the observed
  worst case is 1.99 (see R4).
- **Model in `shadow_check.py`.** The script models the mirror-image condition, with mass to the left of high values
  and a neighbour of half length, as Remark 5.5(ii) says.

### 5. Build and form

- **Build.** I compiled the paper with four pdflatex passes in `/tmp/bm-audit1-build`. The log has 0 errors, 0
  warnings, 0 overfull and 0 underfull boxes, and no undefined references or citations. The PDF text contains no "??".
  The output has 13 pages and 459266 bytes, the same size as the working-tree `main.pdf`.
- **PDF md5.** The md5 of my PDF differs from the stored one (`a3cf6451…` against `5d3ce439…`) only through the
  creation date: the `pdftotext` output of the two files is byte-identical.
- **Author and metadata.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is set, and the PDF Author field is
  exactly "Curated by Paata Ivanisvili". Creator and Producer are empty.
- **Acknowledgment.** The unnumbered Acknowledgments subsection contains exactly the sentence prescribed in
  `ROLES.md` (line 54), once, and nothing else.
- **Names and addresses.** There are no other company or product names, e-mails, affiliations or URLs. "Cambridge
  University Press" occurs only as a publisher in [Koo92]. "arXiv" occurs in three places: as a bibliographic
  identifier (lines 433, 449, 455), in the novelty paragraph ("The novelty searches covered arXiv and web searches",
  line 134), and in "numbering of the arXiv version" (line 250). STATUS (lines 22–23) mentions only the novelty
  paragraph and misses line 250. This is harmless.
- **Build with all fixes.** With all fixes in this report applied, the paper still builds cleanly, on 14 pages (§
  Required fixes).

## For the coordinator

1. `problems/N151-*/problem.tex` (line 66) cites `\cite[Thm.~1.1]{Va24}`. In both the arXiv version and the journal
   version the result is Theorem 1, so this should read `\cite[Thm.~1]{Va24}`. I did not edit anything under
   `problems/`.
2. STATUS items 6 and 8 are resolved. The journal numbering equals the arXiv numbering, and [BeHa15, Lemma 1.1] is
   Borichev's lemma, as used in Remark 5.4.
3. STATUS (lines 22–23) says that outside the bibliography the word "arXiv" occurs once more, in the novelty paragraph
   (line 134). It also occurs at line 250, "numbering of the arXiv version". If O2 is applied, that occurrence
   disappears.
4. The record (`AUDIT.md`, lines 33–34 and 43) says the blind reconstruction verified the write-up's Theorem A (the
   paper's Theorem B), but `blind_reconstruction.md` Theorem 3.2 covers only 0 < β < 1. The case β = 1 reduces to BM1
   and is hostile-only. The fix R2 states this in the paper; the record could add the same qualification.
5. The two preprints by Wei 2026 and Lissy 2025 could be noted in `NOTE.md`'s openness re-check. Neither touches the
   open question as far as their abstracts show.
6. The PDF md5 changes with every build because of the timestamp, while the text is stable. If the paper is rebuilt
   after the fixes, STATUS's md5 for `main.pdf` must be updated.

## Confirmation of revision 1

Checked files:
- `main.tex` with md5 `bfec27cebd108c6ef0fee4b7b3beda87`, from commit d053208e. It is identical to the working tree.
- The working-tree `main.pdf`, with md5 `a700500952c92c18512a70dea937642b` and 14 pages.

The check script is `code_audit1/confirm_rev1.py` and its log is `code_audit1/confirm_rev1.log`. As before, I did not
open the other auditor's report or folder. I took the other auditor's four replacements from the coordinator's request
and from `git diff e449fbb2 d053208e`.

**Verdict: FAIL.** One replacement is wrong; everything else is confirmed. The one fix needed is:

Old (it occurs exactly once in the new `main.tex`):
```
1866--1874.
```
New:
```
1841--1849.
```

- **(a) My fixes.** R1, R2, R3a, R3b, R3c, R4, R5, R6a and R6b are in place exactly as I specified them.
- **(b) The other auditor's four replacements.**
  - **(i), end of the proof of Theorem A: correct, and consistent with R2.** The step in question is the ε > 0 bound.
    The case ε = 0 is the sentence just before it, and the hostile audit also checked that case: the write-up's (B2)
    covers "ε ∈ (0, 1]" and adds "The same holds with Ω_ε replaced by Ω". So R2's "for 0 ≤ ε ≤ 1" and (i)'s "for
    0 < ε ≤ 1" agree. "The extension to all ε > 0" in (i) is the same claim as "the extension to ε > 1" in R2. The
    parenthesis in (i) about the blind reconstruction's own weights repeats the qualification in R2.
  - **(ii), Example 6.2: correct.** In the proof of Theorem C, only indices n > n₀ carry the pieces N_nΦ_n, and every
    other term of Ω₁ is nonnegative. So |f| ≤ Const·e^{−Ω₁} ≤ Const·(|x − x_j|/(4ℓ_j))^{N_j} near x_j on ℝ, with
    N_j = ⌈θ_j⌉. Since f is real-analytic, it vanishes at x_j to order at least N_j. This is my O5 with the reason
    added.
  - **(iii), abstract: correct.** The abstract now says the local lemma was "proposed as a step towards the energy
    theorem". This matches §7, where the implication from the local lemma to (QN) is only sketched ("not verified",
    Remark 7.5) and the local form (QN-loc) is refuted by Proposition 7.3. The old wording, "that would give the
    energy theorem", overclaimed.
  - **(iv), [KK24] pages: wrong.** Three independent sources give Lobachevskii J. Math. 45 (2024), no. 4, 1841–1849
    for Khabibullin–Kudasheva: the publisher's Crossref deposit (DOI 10.1134/S1995080224601395), OpenAlex and
    zbMATH. The pagination of issue 4 in Crossref is contiguous: pp. 1833–1840 Kalimullin–Puzarenko, pp. 1841–1849
    Khabibullin–Kudasheva, pp. 1850–1865 Kulguskin–Tapkin. Pages 1866–1873 belong to a different article,
    Sevostyanova, "Invariants of equivalence classes on the set of tight frames" (DOI 10.1134/S1995080224601413). The
    original "1841--1849" was right, and §3 of this report lists 1841–1849.
- **(c) Nothing else changed in `main.tex`.** Applying the 13 replacements to the `main.tex` of e449fbb2 reproduces
  the new `main.tex` byte for byte. Two related changes outside `main.tex` are correct:
  - STATUS's count of 18 files in `code/` (11 `.txt`) matches the directory;
  - `problems/N151-*/problem.tex` now cites `\cite[Thm.~1]{Va24}`.
- **(d) Fresh build.** I ran four pdflatex passes in `/tmp`. The result has 14 pages and 461633 bytes, with 0 errors,
  0 warnings, 0 overfull and 0 underfull boxes, no undefined references and no "??". Its `pdftotext` output is
  identical to that of the working-tree `main.pdf`, and the PDF Author field is "Curated by Paata Ivanisvili".
- **Build with the fix applied.** It is still clean and gives 14 pages and 461633 bytes. The only text difference is
  "1866–1874" → "1841–1849" in [KK24].
- **For the coordinator.** After the fix, the STATUS line for revision 1 should no longer say "R4 ([KK24] pages
  1866–1874)".

## Confirmation of revision 2

Checked files:
- `main.tex` with md5 `00fea530c416f3a966f42c599a7268e9`, from commit f6411ff4. It is identical to the working tree.
- The working-tree `main.pdf`, with md5 `54ac0c92cf7dbb5f3926385deea0f65e` and 14 pages.

The check script is `code_audit1/confirm_rev2.py` and its log is `code_audit1/confirm_rev2.log`.

**Verdict: PASS.**

- **(a) The fix.** [KK24] now reads "Lobachevskii J. Math. \textbf{45} (2024), no.~4, 1841--1849." The string
  "1866--1874." no longer occurs.
- **(b) The diff.** `git diff d053208e f6411ff4 -- paper/bm-energy-real-variable/main.tex` is this one line. Applying the
  single replacement '1866--1874.' → '1841--1849.' to the revision-1 `main.tex` reproduces the revision-2 `main.tex`
  byte for byte.
- **(c) Fresh build.** I ran four pdflatex passes in `/tmp`. The result has 14 pages and 461633 bytes, with 0 errors and
  0 warnings. The only "warning" in the log is the description line of the package infwarerr. There are 0 overfull and
  0 underfull boxes, no undefined references and no "??". The `pdftotext` output is identical to that of the
  working-tree `main.pdf`. The PDF Author field is "Curated by Paata Ivanisvili".

With this, every required fix of both audits is in place and correct.
