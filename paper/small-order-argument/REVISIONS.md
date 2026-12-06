# Revisions — paper/small-order-argument

Response to `AUDIT_paper_1.md` (R1–R4, O1–O10) and `AUDIT_paper_2.md` (R1–R2, O1–O6). Both audits returned PASS WITH MINOR
REVISIONS on the same `main.tex` (sha256 prefix `cf2a33a6f0d117cb`). "Old l." refers to the audited `main.tex`; "new l."
refers to the revised one.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `bac6b88a6344361d57fd8938aab21ca3`, 591 | `45d0b8a6b2f6ab17120e128ec7e2598f`, 12 pp. |
| revised | `5e0b5fdbafb3eb4fb9f28ac37eac21a2`, 628 | `979a8a1055ef9696ff72a1ac99d89d16`, 13 pp. |

- Three pdflatex passes give no warnings, no overfull boxes and no undefined references (`main.log`), and `pdftotext` shows
  no "??". Auxiliary files were removed with `latexmk -c`.
- The PDF metadata are unchanged: Author "Curated by Paata Ivanisvili", with Creator and Producer empty. The author line is
  unchanged.
- The prescribed acknowledgment line is unchanged and is still the last line before the bibliography (new l. 610).
- The extra page comes from Proposition 3.4 and its proof (new l. 359–388), the two new references, and the longer
  description of the numerics in §6.
- The constants are unchanged: C_A = 85.1856… < 85.19 and κ*(ρ) ≥ 1 − 86ρ. The sharper constant C_A ≈ 67.4 of audit 1 O1
  is **not** adopted.
- `code/`:
  - `percircle.py` and `aligned.py` were rewritten to use exact bin masses (audit 2 R1), and their outputs were regenerated.
  - The new script `flat_discs.py` writes `flat_discs.txt` (audit 2 O6).
  - `check_constants.py`, `thmB_check.py`, `cage.py` and their outputs are unchanged.
  - All files are smaller than 1 MB, and `__pycache__` was removed.

## Audit 1

**R1 (abstract: "non-constant").**
- Done in new l. 48 (old l. 47): "For every non-constant entire function $f$ of order $\rho<1$ and every $\eps>0$".

**R2 (§1.3: only the middle zeros give O(M) monotone pieces).**
- Done in new l. 137 (old l. 136). The sentence now reads: "…and their contribution to $F_s'$ is the restriction to the
  circle of a rational function of degree $2M$, so that off this set this contribution has $O(M)$ monotone pieces of
  controlled size, while the other terms have small total variation."

**R3 (§1.3: only the logarithm of n(Ks)/n(s/K) averages to O(ρ log K); check which quantity the proof uses).**
- Done in new l. 137. The first two sentences are the auditor's text.
- The final clause now says what the proof does: "So Lemma~\ref{lem:good} bounds the deficiency by a truncated multiple of
  $\log\bigl(H(Ks)/n(s/K)\bigr)$, where $H\ge n$ is a smoothed counting function, plus a term that is small when $n(s/K)$
  is large; only logarithms are averaged."
- Check of the proof: it uses the right quantity, and no change was needed.
  - Lemma 4.1 bounds 1 − X(s) by min{1, C₃ℓ(s)} + min{1, C₂/N′}, where ℓ(s) = log(H(Ks)/n(s/K)).
  - In §4.3, ℓ(s) is written as [φ(w+c) − φ(w−c)] + ψ(w−c), with φ = log H(e^u).
  - The function h that is averaged involves only increments of φ and the bounded function φ′₊ ∈ [0, 1].
  - The bound for its mean is an increment of φ. The mean of the ratio n(Ks)/n(s/K) is never used.

**R4 (Remark 3.3(iii): prove the sharpness claim or label it numerical).**
- *Proved.* The new Proposition 3.4 (`\label{prop:sharp}`, new l. 359–388) completes the argument of O10.
  - The setting: m zeros at the origin and M zeros at (1−d)e^{iθ_j}, with θ_j = π((2L−1)j+1)/(m+M/2). The hypothesis
    (L−1)M < m − ½ gives 0 < θ_1 < … < θ_M < 2π, and with L = 1 it holds for all m, M ≥ 1.
  - The circle |z| = 1 then has N′ = m, M middle zeros and Φ = 0, for every K ≥ 2.
  - The conclusion is liminf_{d→0}(1 − X_d(1)) ≥ μ/(2+μ).
- *Proof.*
  - Off the θ_j, the branch G_d converges pointwise to G_0(θ) = (m + M/2)θ + π#{j: θ_j < θ}, because the Poisson kernel is
    an approximate identity.
  - G_0 maps [0, 2π] minus {θ_j} injectively onto [0, 2π(m+M)] minus the M disjoint intervals [2πLj, 2πLj + π]. Each of
    these contains exactly one translate of Ī, for an open interval I ⊂ (0, π).
  - The reverse Fatou lemma with the closed set Ī + 2πZ gives limsup ν_1(I) ≤ m|I|/(m + M/2).
  - Rotating ν_1 does not change X, so the normalization of the branch is harmless.
- *Remark 3.3(iii)* (new l. 356) now cites the proposition: "On a single circle the linear order in $\mu$ cannot be
  improved: by Proposition~\ref{prop:sharp}, for all integers $m,M\ge1$ and every $\eps>0$ there is a polynomial for
  which, at $s=1$ and for every $K\ge2$, we have $N'=m$, $M$ middle zeros, $\Phi=0$, and $1-X(1)\ge\mu/(2+\mu)-\eps$."
- *Ratio sentence.* It now uses the new Table 1: δ is 28 to 29 times the observed deficiency for the aligned rows with
  d = 10⁻⁴ (0.6529/0.0235 = 27.8, 1.3015/0.0459 = 28.4, 1.2995/0.0443 = 29.3).
- *Other references to the proposition.*
  - §1.3 (new l. 137): "on a single circle the linear order is attained (Proposition~\ref{prop:sharp})".
  - §7, "Where Theorem A loses" (new l. 601): "(Proposition~\ref{prop:sharp} and Table~\ref{tab:circle})".
  - §6: the aligned configurations are now the polynomials f_d of the proposition with L = 5.

**O1 (C_A ≈ 67.4 by using (H3) as an identity).**
- Not adopted, as instructed: C_A = 85.1856… < 85.19 and κ*(ρ) ≥ 1 − 86ρ are kept.
- The auditor's wording for this case is used in §4.1 (new l. 403): "so the choice above is essentially optimal for these
  formulas".

**O2.** Done (new l. 60): "the following two sentences".

**O3.** Done (new l. 119): "In the other direction, $\kappa^*(\rho)<1$ for every $\rho\in(0,1)$."

**O4.** Done (new l. 144): "Only the explicit bound \eqref{eq:B} is new; it is elementary. We also note that Fryntov's
construction works for every $\rho\in(0,1)$."

**O5.** Done (new l. 607). Missing lemma (ii) now uses the auditor's wording: a bound O(γ² + 1/N′), where γ is the growth
rate of log n on a fixed neighbourhood of the interval, together with an averaging over log r that controls the mean of γ²
at the chosen radii.

**O6.** Done (new l. 142).
- New reference [ZK]: N. V. Zabolotskii and O. V. Kostyuk, *Regular growth of various characteristics of entire functions
  of order zero*, Math. Notes 100 (2016), no. 3–4, 380–390. The data were checked on the journal's page.
- The sentence: "For functions of order zero of strongly regular growth, the regular growth of $\log|f|$ and of $\arg f$ in
  the $L^p[0,2\pi]$ metric is studied in \cite{ZK}; we make no regularity assumptions."

**O7.** Done.
- (H3) now reads H(T) = m + Σ_k min{1, T/|a_k|} = n(T) + T Σ_{|a_k|>T} |a_k|⁻¹ (new l. 184).
- Its proof is replaced by a one-line Tonelli argument (new l. 193), which no longer needs n(R)/R → 0.

**O8.** Done (new l. 166): "\cite[Lecture~4, Section~4.2]{Le}". Section 4.2 of Levin's lectures is "The Hadamard theorem";
this was checked against the table of contents.

**O9 (K ≥ 2 could be K > 2).** Not adopted. As the auditor notes, it is harmless: for K = 2 the hypothesis η + β < 1
cannot hold, so the statement of Lemma 3.2 has the same content either way.

**O10.** Adopted as Proposition 3.4; see R4.

## Audit 2

**R1 (Table 1 and the related sentences of §6 and §7 report histogram noise).** Done with option A.
- *(a) Code.*
  - `percircle.py` computes exact bin masses with `pl_bin_masses`, my own implementation of the auditor's algorithm. These
    are the masses of the B equal bins of T under the image of dθ by the piecewise linear interpolant of F_s(2πi/J). The
    function checks that the masses add up to 2π.
  - It reports δ_obs = 1 − (B/2π)·(smallest mass) for (J, B), (2J, B) and (2J, 4096).
  - The zero sets are unchanged: same seed and same order of random draws. `aligned.py` uses the same routine.
- *Unit checks (scratch, in `/tmp`).*
  - An exactly linear branch gives relative masses 1 ± 3·10⁻¹⁴.
  - For a nonlinear branch, the masses agree with brute-force sampling of the interpolant to 3·10⁻⁷.
  - The closed-form branch agrees with a numerically unwrapped argument to 4·10⁻¹⁴, up to a constant multiple of 2π.
  - For the first ρ = 0.1 circle, inverting F_s at the bin edges by Newton's method, with no interpolation, gives
    δ_obs = 5.6465·10⁻⁵ for B = 256 and 5.6467·10⁻⁵ for B = 4096, the values of `percircle.py`.
- *Convergence.*
  - Doubling J changes δ_obs by at most 3.0·10⁻⁷ in `percircle.txt` and 1.0·10⁻⁷ in `aligned.txt`.
  - Using B = 4096 changes it by at most 1.4%. The largest change is in the equispaced row m = 400, M = 40.
- *New values.* They agree with the auditor's table, and there are 0 violations of δ_obs ≤ δ.

  | configuration | new δ_obs |
  |---|---|
  | regular, ρ = 0.05 | 5.4·10⁻⁷, 2.9·10⁻⁷, 1.6·10⁻⁷ |
  | regular, ρ = 0.1 | 5.6·10⁻⁵, 3.1·10⁻⁵, 3.3·10⁻⁵ |
  | equispaced | 2.2·10⁻⁴, 2.3·10⁻³, 1.1·10⁻⁴, 9.7·10⁻⁵, 2.5·10⁻⁵ |
  | clusters, M = 10 | 0.00464, 0.00094, 0.00703 |
  | clusters, M = 40 | 0.01012, 0.00797, 0.00638 |
  | aligned | 0.0235, 0.0459, 0.0443, 0.0336, 0.0027 |

- *(b) §6, "One circle" (new l. 572).*
  - The estimator is described with the auditor's text.
  - The convergence statement is made quantitative: "When the number of points is doubled the values change by at most
    $3\cdot10^{-7}$, and when $B$ is increased to $4096$ they change by at most $2\%$; up to this accuracy
    $\delta_{\rm obs}\le1-X(s)$. (Counting the sample points in each bin instead would introduce errors of order $10^{-3}$
    here.)"
- *(c) Table 1 (new l. 574–595).*
  - New values as printed by the scripts: (1.6–5.4)·10⁻⁷; (3.1–5.6)·10⁻⁵; 0.0009–0.0070; 0.0064–0.0101; and the aligned rows
    0.0235, 0.0459, 0.0443, 0.0336, 0.0027.
  - A row for the five equispaced configurations was added (O5).
- *(d) §6 (new l. 572).* "For the regular configurations the lemma is vacuous ($\delta>1$), while the observed deficiency
  is below $10^{-4}$." The aligned sentence now reads "within $0.004$ of $\mu/(2+\mu)$, the lower bound of
  Proposition~\ref{prop:sharp} as $d\to0$" in place of "close to $\mu/2$".
- *(e) §7 (new l. 601).* "the observed deficiencies are more than $9000$ times smaller than $\mu$". The smallest ratio
  μ/δ_obs over the six regular circles is 0.556/5.65·10⁻⁵ ≈ 9850.

**R2 (Remark 3.3(iii)).** Proved as Proposition 3.4; see audit 1 R4. The bound μ/(2+μ) is the one in the auditor's
argument.

**O1.** Done (new l. 483): "If $C_A\rho\ge1$ there is nothing to prove, since $\kappa=0$ is admissible."

**O2.** Done.
- Remark 5.3(iii) (new l. 561) begins: "Within the family \eqref{eq:fryntov}, the choice $T=e^{1/\rho}$ nearly
  optimizes, for small $\rho$, the bound given by this argument." It now ends with the flat-disc radii (O6).
- In the same spirit, §7 "Budget" (new l. 605) now speaks of the discs of the proof, not of the function: "For Fryntov's
  function with $T=e^{1/\rho}$ we have $\Delta=1/\rho$, and the discs $D_k$ of the proof of Theorem~\ref{thm:B} have
  relative radius $\sigma<e^{-\Gamma}<e^{-0.92/\rho}$, …". The old text said that the function has "an exponentially small
  ℓ", which the flat-disc computation does not support for T = 10, ρ = ½.

**O3.** Done (new l. 603): "below $10^{-11}$, the level of rounding errors, for $(16000,0.05)$".

**O4.** Done (new l. 142).
- New reference [MR]: J. Miles and J. Rossi, Pacific J. Math. 174 (1996), no. 1, 195–214. The data were checked on the
  journal's page.
- The sentence: "Lower bounds for $|zf'/f|$ by a fixed fraction of $n(r)$ on a set of $\theta$ of positive measure, for
  $r$ in a set of positive logarithmic density, are classical (see \cite[Theorem~1]{MR}); Lemma~\ref{lem:circle} needs a
  lower bound for $\re(zf'/f)$ outside a set of measure $O(M/N')$, together with control of its total variation there."

**O5.** Done. §6 describes the equispaced configurations: m zeros at 0 and M zeros at (1−d)e^{2πij/m}, 0 ≤ j < M, with
s = 1 and B = 512. Table 1 has a row for them.

**O6.** Partly adopted.
- The new script `flat_discs.py` writes `flat_discs.txt`.
  - It bisects on σ for max |P| < sin(π/128) on the circle |z − T^k| = σT^k, sampling 16384 points.
  - The product is truncated as in `thmB_check.py`.
- For T = 10 and ρ = ½ it gives relative radii 0.4320, 0.3873 and 0.3603 for k = 3, 4, 5, against e^{−Γ} = 0.0606. These
  agree with the auditor's 0.43, 0.39 and 0.36.
- They are quoted at the end of Remark 5.3(iii), and the script is described in §6.
- The auditor's thin-sector area fraction (at least 0.0066) is not included, because I did not recompute it.

## Other changes
- `\newtheorem{proposition}[theorem]{Proposition}` was added to the preamble.
- `aligned.py` now uses the angles of Proposition 3.4 in the form π((2L−1)j+1)/(m+M/2), which is the same set as before. It
  prints μ/(2+μ) and the change of δ_obs from J to 2J points, and its docstring refers to Proposition 3.4.
