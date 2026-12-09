# Paper audit 1: `paper/poincare-cube-lp/`, version 1 (problem N205)

- Audited: `main.tex` md5 `8744af80e829ceb08eaff1d390039bec` (source commit e100fb9b); `main.pdf` md5
  `ec8e0663480abf8276977b5604a3ba48` (working tree, 14 pp.); `code/` (79 files).
- Read: `STATUS.md`; `targets/poincare-cube-lp/AUDIT.md` (coordinator's verdict), `constructor_A.md`,
  `audit_hostile_A.md`, `blind_reconstruction_A.md`; INV17 (`data/pdf/P117.txt`), INV18, KP20 (arXiv:1909.04274),
  DIR26 (arXiv:2407.12674), DIRX26 (arXiv:2602.20462). This audit was independent: no other paper audit was read.
- Scratch code and text outputs: `code_audit1/` (listed at the end). No git writes; `main.tex` not edited.

## Verdict: PASS WITH FIXES

Every proof is correct. Every claim marked ‡ ("new in this write-up") is proved or rigorously certified, and I
re-derived or re-computed each of them independently. All certification scripts in `code/` reproduce their stored
outputs exactly from a copy of the directory, and so do the two scripts whose paths the writer changed.

An independent re-certification of Theorem C(a) gives the same minimal gap, 0.0022515930981733 on [1.11, 1.112]. It uses
mpmath interval arithmetic instead of arb, and sums all 20002 levels without the symmetry reduction. An independent
re-evaluation of all twelve U(p) entries of Table 2 agrees to 12 digits.

The scope, credit, bibliography, author line, acknowledgment and build are in order. There are two required fixes, both
local and neither touching a proof: a wrong entry in Table 2 (row p = 1), and a description of `r5_cube.py` that is off
by one level.

## Required fixes

**R1. Table 2, row p = 1, column "2^{-1/p}·2/π".** The entry is 0.63661, but 2^{-1}·2/π = 1/π = 0.318309886…;
0.63661 is 2/π. The last column (0.63661, from κ_1 = T_1 ≥ 2/π, explained in the caption) is correct.

Old (unique):
```
$1$ & $0.88317$ & $n=1000$, $p=1.02$ & -- & $0.63661$ & $0.63661$\\
```
New:
```
$1$ & $0.88317$ & $n=1000$, $p=1.02$ & -- & $0.31830$ & $0.63661$\\
```
1/π = 0.3183098… rounded down is 0.31830, which follows the column's convention. The other entries of this column
(p ≥ 1.02) are correct. Writing `--` instead of `$0.31830$` would also be acceptable.

**R2. §5.3, origin of the N_j (`r5_cube.py`).** The text says "with F=1 for (2k−n)/√n ≥ 1.6". In the script the
free levels are k = m+1, …, m+K with K = ⌈1.6√n/2⌉ = ⌈0.8√n⌉, and F = 1 only from level m+K+1. The last free level
has (2k−n)/√n = (2K−1)/√n ≥ 1.6. For n = 20001 this is level m+114, with (2k−n)/√n = 227/√20001 = 1.605 and
F = N_114/10^6 = 0.999986 ≠ 1. The same holds for n = 1001 (level m+26, 1.612). The sentence is therefore false by one
level. It is not used in the proof, because the definition of f_* in §5.3 (F(k) = 1 for m+115 ≤ k ≤ n) is correct.

Old (unique):
```
with $F=1$ for $(2k-n)/\sqrt n\ge1.6$ and $\lceil0.8\sqrt n\rceil$ free levels (script \texttt{r5\_cube.py})
```
New:
```
with free values on the $\lceil0.8\sqrt n\rceil$ levels $\frac{n+1}2\le k\le\frac{n-1}2+\lceil0.8\sqrt n\rceil$ and $F=1$ above them, so that $F$ saturates at $(2k-n)/\sqrt n\approx1.6$ (script \texttt{r5\_cube.py})
```

## 1. Claims marked ‡ and the other items of the task

| claim | status | how checked |
|---|---|---|
| gain (2−p)/8·E g² in Theorem A | **proved** | Re-derived Prop. 3.1 line by line. At η = 1/3: (1−η)^δ(W₁−W₂) = (p/2)(2^{−δ}−(1−δ)) − δ/48 ≥ δ((1−log 2)/2 − 1/48) = 0.132593…δ, using 2^{−δ} ≥ 1−δ log 2 and p ≥ 1; then W₁−W₂ ≥ that, > δ/8; and Φ_p ≥ (W₁−W₂)(E a²+E b²) = (W₁−W₂)E g², because W₁ ≥ W₁−W₂ and \|m\|^p ≥ W₁m². Numerically min_p (W₁−W₂)/δ = 0.2862 (limit 1−log 2−1/48 as p→2). |
| s_p s_{p'} ≤ 1 | **proved** | INV18 Lemma 2.2 with α = p', β = p gives M ≥ ((p'−1)/(p')^p)(\|x\|^p − y^p/s_{p'}^p), with equality at y = 0 (16), so M(0,0) = 0. The case b = 0 of the two-point inequality (17) is (E1). Prop. E then gives s_{p'} ≤ 1/s_p. Numerically: max on p = 1.005,…,1.995 is 0.999997 (p = 1.995); the products 0.58493, 0.94543, 0.99868 at p = 1.1, 1.5, 1.9 match the printed 0.585, 0.945, 0.9987; (1/s_p − s_{p'})/δ² = 0.11887 at δ = 10⁻³, matching 0.1188…. |
| U(1.1122) = 0.99981 | **certified** | Rerun of `cert_table_exact.py`: 0.999808226895 (n = 4000, p = 1.113). My own evaluator (`indep_U.py`: own level formula, data round(v·10⁹)/10⁹, mpmath iv at 30 digits, p as the exact decimal) gives the same 12 digits. 0.99981 is the round-up. |
| κ_p ≤ 0.99764 on [1.11, 1.112] | **certified** | Own enclosure: R_p(f_*) ≤ 0.997374372 on [1.11, 1.112] (≤ 0.997375). R < 1 and 1/p ≥ 1/1.112, so κ_p ≤ 0.997375^{1/1.112} = 0.9976391 ≤ 0.99764. Direct enclosure of (N⁺/D⁻)^{1/p} with p as an interval: ≤ 0.9976385. |
| κ₁ ≥ 0.63661 | **correct direction** | 2/π = 0.6366197…. A lower bound must be rounded down, and 0.63661 < 2/π < 0.63662. (1.3) writes 2/π = 0.63661… (truncation), which is also correct. The only problem in this row is R1. |
| Theorem B, Case 1b with radius 1/3 | **proved** | g_k/λ_k → 0 in the finite-dimensional space, so the bounds \|g\|, \|∇g\| ≤ 1/3 hold eventually. Theorem A (radius 1/3 for every p ∈ (1,2), hence for p = 2−δ_k) and Φ_p(λf) = \|λ\|^pΦ_p(f) give Φ ≥ 0, a contradiction. The case λ_k < 0 is covered because E[x_j g_k/λ_k] = 0. |
| Appendix A, step (c) | **proved** | Kolmogorov/Doob: P(sup_k\|T^h_k − kh²\| > ε) ≤ (2/3)Th²/ε². Uniform convergence of Z^h is in probability, and almost sure along a subsequence. Upper bound for h²σ_h: the Blumenthal argument, using a√(τ+s) − a√τ ≤ as/2 for τ ≥ 1. Lower bound: \|B_t\| < a√t on [1, t₀] for t₀ < τ∧T, with a positive margin by compactness; this is implicit in the text (suggestion S4). The events \|B₁\| = a and \|B_T\| = a√T have probability 0. U_N² = h²σ_h, X_N = X^h_{σ_h}, and {k < σ_h} is determined by ε₁,…,ε_k. Uniform integrability: L^{2/p} bound from E max\|X_k\|² ≤ 4T. Bounded convergence for (h²σ_h)^{p/2}. Steps (a), (b) and (d) are also correct. |
| `cert_table_exact.py`, `stopped_walk_output.txt` | **reproduced** | Both reproduce their stored outputs exactly from a copy of `code/` (`rerun_outputs/`). The claim in §8 that min R_p = 1 "is attained only by τ ≡ 1" is not visible in the stored output, which prints only the first minimiser. `stopped_walk_ties.py` confirms it: for n = 14, 18 and p = 1.2, 1.5, 1.8, exactly 4 of the 96 rules have R_p = 1, all of them τ ≡ 1, and all others have R_p ≥ 1.0977. The Davis ratio maximum is 1.05355, printed as 1.054. |

None of the ‡ items is used in the proofs of Theorems A–C(a) or Propositions D, E, as the paper says. They are now
audited, so the legend "await audit" can be updated (S2).

## 2. Proofs

- **Lemma 2.2** (binomial series). The bound \|∏_{j=2}^{2k−1}(p−j)\| ≤ δ(2k−2)! gives
  C(p,2k) ≤ p(p−1)δ/(2k(2k−1)) ≤ δ/6 for k ≥ 2, and (2.3) follows. Correct.
- **Lemma 2.4** (two-point) and **Lemma 2.5** (zeros: Sturm/Wronskian comparison, DLMF 13.7.1 asymptotics,
  monotonicity on [0, s_α]). Correct.
- **Proposition 3.1 and Theorem A.** Pointwise facts checked: \|a\|+\|b\| ≤ η, Q_± ≤ η²−b², \|f\| = β + x₁a. Also
  checked: concavity giving W₁, using β²+η²−b² ≤ (1+η)²; the binomial bound with \|t\| ≤ (η−\|b\|)/(1−\|b\|) ≤ η and
  β^{−δ} ≤ (1−η)^{−δ}; the Poincaré inequality on Ω_{n−1} for a and b; and E g² = E a² + E b².
  - η = 1/3: as in the table above.
  - η = 1/2, p ≤ 3/2: the tangent line of 3^{p−2} at 3/2 and concavity of q. I recomputed q(1) = 0.074549,
    q(3/2) = 0.030235 and the p² coefficient −0.18286.
  - Remark 3.4: (3.3) at η = 1/2 holds up to p = 1.69713 ("≈ 1.70"), and the limit radius is 0.4457153.

  All correct.
- **Remark 3.5** (second variation, †; Φ_p(x₁+εx₂) = (p/2)δε² + O(ε⁴)) and **Remark 3.6** (original form, †).
  Spot-checked; consistent.
- **Lemma 4.1 and Theorem B.** Checked:
  - joint continuity of ∂_pΦ_p;
  - Case 1a, mean value theorem with ∂_pΦ → −2c₀;
  - Case 1b, as in the table above;
  - Case 2: Taylor with ξ ≥ 1/2, t_k^p ≥ t_k², Q_p(h) = 2^{p−1}E\|∇h\|^p/(p(p−1)), and
    ∂_p log Q_p(h*)\|_{p=2} = log 2 − 3/2 = −0.80685 < −0.8;
  - the conclusion κ_{p,n} = 1 > s_{p'}.

  The statement on admissible p_n (paragraph after Theorem B, and Remark 4.2) follows from Theorem C and the
  monotonicity of κ_{p,n} in n. Correct.
- **Proposition D.** Checked:
  - the implicit-function argument, with the zero isolated near 1 and no zero on [0, 1−ρ];
  - M'' − xM' + 2M = −N₂;
  - the Wronskian identity, 2e^{−1/2}M(1) = −∫₀¹e^{−x²/2}(1−x²)² dx;
  - I_{k+2} = (k+1)I_k − e^{−1/2}, giving M(1) = −(e^{1/2}I₀ − 1) and s'(2) = −σ;
  - p' = 2 + δ/(1−δ).

  σ = 0.2053430673212239988454 (mpmath); e^{1/2}I₀ = 1.4106861346424479977. Correct.
- **Proposition E and Appendix A.** As in the table above. For the application to INV18's M, see the s_p s_{p'} row.
  1/s_p = 1 − σδ + O(δ²) follows from s'(2) = −σ at α = 2−δ. Correct.
- **Ceiling remark and credit.**
  - The final remark of INV18 §3.2 (inequality (29) implies (25), "will definitely give some estimate for the square
    function but not the sharp one") and the statement in INV18 §1 on dyadic square functions are quoted accurately.
  - The paper says "we do not claim the ceiling as new". This matches the coordinator's verdict: the ceiling is
    implicit in INV18 §3.2, credited, not claimed.
- **Corollary F.** Checked: h_A and h_{A^c} have disjoint supports; KP20 Theorem 1.1 applied to A and to A^c gives
  4μ(1−μ) = 1 − (E f)²; \|∇f\|² takes integer values; and \|E f\|^p ≥ (E f)². Correct, and correctly presented as an
  immediate corollary of KP20.
- **Remark 7.1.** (b): the values 0.7244/0.6464 and 2.856·10⁻⁴/3.000·10⁻⁴ are recomputed. (c): majority on 3 bits has
  R_p = (3/4)2^{p/2}, which is below 1 iff p < 2 log₂(4/3) = 0.830. Correct.

## 3. Theorem C certification

Everything was rerun from a copy of `code/` in `/tmp` (`code_audit1/rerun_all.sh`). Outputs are in
`code_audit1/rerun_outputs/`, and the comparison is in `diff_report.txt`:

| script / run | result vs stored output |
|---|---|
| `r5_certify.py` run 1 (57 intervals) and run 2 (step 1/20000, 2244 intervals) | identical: ALL CERTIFIED, gaps 0.00225159309817331107… on [1.11, 1.112] and 0.00226757176571… on [1.11215, 1.1122] |
| `cert_upper.py` on [1,1.1] (n = 1000), [1.1,1.1115], [1.1115,1.1122] (n = 4000), [1.1,1.109] (n = 2000) | identical |
| `cert_table.py`, `cert_table_exact.py` (incl. 1.1122) | identical |
| `check_A5.py` (writer changed `CODE_A = './'`) | identical apart from timing lines; runs from the `code/` directory |
| `r5_verify_full.py` (60 digits, all levels) | identical |
| `r5_cube.py` (writer changed the output path to the cwd) | runs from a copy of `code/` and writes `h_n…_K…_p….txt` into the cwd. R_{1.1122} = 1.0063145, 0.9997456, 0.9973501, 0.9970005 for n = 1001, 4001, 20001, 40001 (paper: 1.0063, 0.99975, 0.99735, 0.99700). The optimiser is not bit-reproducible: the rerun profile for n = 20001 differs from the stored N_j by up to 133·10⁻⁶. This does not matter, because the certificate is the stored file (S6). |
| `stopped_walk.py` 14, 18 | identical |

Independent checks (`code_audit1/indep_check.py`, `indep_U.py`):
- **Exact data.** `r5_F_n20001.txt` has 114 increasing integers from 38170 to 999986 < 10⁶, and
  `r5_F_n20001_values.txt` equals N_j/10⁶ exactly. E f_* = 0 exactly; 230 levels have G > 0, and there are 115
  distinct values of \|F\|. Part (b) uses the data round(v·10⁹)/10⁹, as stated in §5.4.
- **Enclosures and outward rounding.**
  - Monotonicity of c·y^t in t gives (5.3) and (5.4).
  - My mpmath-iv code (30 digits) converts each rational to an enclosing interval and takes the max/min of the two
    endpoint powers.
  - Over all levels it certifies the same 57 intervals. The minimal gap has lower end 0.00225159309817331 on
    [1.11, 1.112]; there sup E\|∇f\|^p ≤ 0.855293104282465 and inf E\|f\|^p ≥ 0.857544697380638.
  - The printed bounds 0.855293104283 (rounded up), 0.857544697380 (rounded down) and gap 0.0022515930981733
    (rounded down) are therefore safe.
- **Coverage.**
  - Part (a): the intervals [1+(i−1)/500, 1+i/500], i ≤ 56, and [139/125, 5561/5000] are exact rationals, contiguous,
    and run from 1 to 1.1122 (asserted in the script).
  - Part (b): the binary64 endpoints of consecutive runs coincide (1.1, 1.1115), and float(1.1122) − 1.1122 =
    +7.7·10⁻¹⁷ > 0. The cover is therefore gap-free on [1, 1.1122].
  - Theorem C(b)'s "n ≥ 4000 on [1, 1.1122]" uses the n = 1000 functions on [1, 1.1] together with monotonicity in n.
- **Table 1.** The bounds are the 40-digit values rounded up: 0.94956019 → 0.949561, 0.9735492 → 0.973550,
  0.99902044 → 0.999021, 0.99417994 → 0.994180, 0.99985612 → 0.999857, 0.9998785 → 0.999879. The n = 2000 values
  0.995586 and 0.999893 match the rerun.
- **Table 2.**
  - All 12 U(p) values were recomputed independently, and each printed value is the round-up of the rigorous one
    (0 mismatches).
  - All s_{p'} and 2^{−1/p}·2/π entries for p ≥ 1.02, and the lower-bound column, are correct round-downs of 30-digit
    values (0 mismatches).
  - The only error is the p = 1 entry of R1.
- **§5.3 cross-check.** The 60-digit E\|f_*\|^p at p = 139/125 and 5561/5000 agree with the certified lower bounds to
  all 20 printed digits. The R values 0.895465…, 0.938397…, 0.995155…, 0.997150…, 0.997350… match.

## 4. Scope

- Problem 1.9 (sup_n p_n < 2, equivalently a uniform p₀ < 2) is stated correctly. The text after it correctly says
  what a positive answer gives: κ_p = 1 > s_{p'} on [p₀, 2), and failure of first-order sharpness by Prop. D. It also
  correctly says what Prop. E excludes.
- The abstract says the uniform question "remains open".
- §1.5 says "This is evidence, not proof". §8 says "evidence only; none of them is used in a proof", that the minima
  are upper bounds within each class, and that κ_p = min(1, κ_p^G) is "only a guess".
- Problem 8.1 is correctly called a necessary condition, since κ_p ≤ κ_p^G by the CLT.

No overclaiming found.

## 5. Bibliography and credit

The following were checked against the sources, with the theorem and equation numbers verified:
- INV17: CRAS 355 (2017) 1072–1076. The quotation is on p. 1075 and is verbatim; pdftotext drops primes, so the
  source's "s p" is s_{p'}.
- INV18: Discrete Analysis 2018:1; Theorem 1.1; Lemma 2.2, (16), (17); Corollary 2.3; (3), (4), (5), (6), (7); §1;
  §3.2 with (25), (29); §3.5.1 with (41)–(43), including "widely believed c₁ = T₁ = √(2/π)"; (47), (48); Lemmas A.1,
  A.2.
- Davis, Duke 43 (1976) 697–704.
- KP20, PAMS 148 (2020) 4213–4224, Theorem 1.1.
- DIR26, Theorem 1.10, p ≥ 1.00114.
- DIRX26, Theorem 1.3, the sharp p = 1 Boolean inequality.
- Tal93, BG99, BELP08, Led96, DLMF 13.7.1.

No replacements are needed.

The credit paragraph matches the coordinator's verdict in AUDIT.md:
- A2: radius 1/3 uniformly in n (Theorem A, the blind's version);
- A7: κ_{p,n} = 1 near 2 in each fixed n (Theorem B);
- A5: κ_p < 1 on [1, 1.1122] (Theorem C, with (b) marked †);
- A1: the expansion of s_{p'} (Prop. D, "probably classical");
- the ceiling credited to INV18 §3.2 and not claimed;
- the Boolean case an immediate corollary of KP20.

One relevant reference is missing; it is optional (S1).

## 6. Formalities and build

- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. pdfauthor is "Curated by Paata Ivanisvili"
  (pdfinfo), with pdfcreator and pdfproducer empty. The running heads read "Curated by Paata Ivanisvili".
- Acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No other company or product names in `main.tex` or `code/`. The only grep hits are "Bellman", which contains "llm".
  No e-mails, `\thanks` or `\address`.
- Clean build in `/tmp/audit1_build` (3× pdflatex): exit 0, 14 pages, no errors, no undefined or multiply defined
  references. There is one `Overfull \vbox (3.27pt too high)` on page 1 (S5). The underfull hboxes are only in the
  `sloppypar` list of §9.

## Optional suggestions

- **S1 (recommended). Cite the strict improvement at p = 1.** Ivanisvili, Li, van Handel and Volberg prove C₁ < π/2
  for the best constant in E\|f − E f\| ≤ C₁E\|∇f\|, that is, T₁ > 2/π. So 2/π is not the best known lower bound at
  p = 1.
  - Old: `so $\frac2\pi\le\kappa_1\le\sqrt{2/\pi}$, and it is widely believed`
    New: `so $\frac2\pi\le\kappa_1\le\sqrt{2/\pi}$, the first inequality being strict by \cite{ILvHV}, and it is widely believed`
  - Add before `\bibitem[INV17]{INV17}`:
    `\bibitem[ILvHV]{ILvHV} P.~Ivanisvili, D.~Li, R.~van Handel and A.~Volberg, \emph{Improving constant in end-point Poincar\'e inequality on Hamming cube}, arXiv:1811.05584.`
    Please check its publication data.
  - Optionally add "(improved in \cite{ILvHV})" to the Table 2 caption after `$\kappa_1=T_1\ge2/\pi$`.
- **S2. Update the ‡ legend once the paper audits are complete.**
  Old: `Statements marked \newinpaper{} are new in this write-up and await audit.`
  New, for example: `Statements marked \newinpaper{} are new in this write-up; they were checked by the audits of the paper.`
- **S3. Make p_n canonical in Problem 1.9.** The "Equivalently" clause already makes the problem precise.
  Old: `Is $\sup_np_n<2$?`
  New: `Let $p_n=\min\{q\in[1,2):\Phi_p\ge0\text{ on }\R^{\Om_n}\text{ for all }p\in[q,2)\}$; the minimum exists because $\{p\in[1,2]:\Phi_p\ge0\text{ on }\R^{\Om_n}\}$ is closed. Is $\sup_np_n<2$?`
  For n = 1 this gives p_1 = 1, which is consistent with Lemma 2.4.
- **S4. Appendix A(c), the lower bound for h²σ_h.**
  Old: `these facts give $h^2\sigma_h\to\tau\wedge T$`
  New: `these facts, together with $\max_{1\le t\le t_0}(|B_t|-a\sqrt t)<0$ for $t_0<\tau\wedge T$, give $h^2\sigma_h\to\tau\wedge T$`
- **S5.** Remove the 3.27 pt overfull vbox on page 1, which is cosmetic.
- **S6. §5.3.** After `rounded to six decimals.` add: `The optimizer is not bit-for-bit reproducible; the certificate is the stored file.`
  A rerun reproduces the quoted R values, but the rounded profile differs from the stored N_j by up to 1.3·10⁻⁴.
- **S7. Abstract.** κ_p is defined there for 1 < p < 2, but the abstract then states κ_p < 1 on [1, 1.1122].
  Old: `For $1<p<2$ let $\kappa_p$ be the best constant`
  New: `For $1\le p\le2$ let $\kappa_p$ be the best constant`
- **S8 (`STATUS.md`, not the paper).** Item 3 says "then exponent 1/p ≤ 1/1.112"; it should say 1/p ≥ 1/1.112,
  because R < 1 gives R^{1/p} ≤ R^{1/1.112}. The conclusion 0.99764 is correct.

## Files in `code_audit1/`

- `rerun_all.sh`: reruns the certification scripts from a `/tmp` copy of `code/` and diffs the results against the
  stored outputs. The outputs are in `rerun_outputs/`, including `diff_report.txt` and
  `stopped_walk_output_rerun.txt`.
- `indep_check.py`, with outputs `indep_check_C_a.txt`, `indep_check_fast.txt` and `indep_check_spsp.txt`. It covers:
  - the independent re-certification of Theorem C(a);
  - R ≤ 0.997375 and κ ≤ 0.99764 on [1.11, 1.112];
  - the values file;
  - the lower-bound columns of Table 2;
  - s_p s_{p'};
  - the constants of Theorem A;
  - σ and other miscellaneous values.
- `indep_U.py` → `indep_U.txt`: independent recomputation of the U(p) column of Table 2.
- `stopped_walk_ties.py` → `stopped_walk_ties.txt`: every stopping rule with R_p = 1.
- `r5_cube_rerun.txt`: R values from rerunning `r5_cube.py`.

## Confirmation round (revision 1)

Audited: source commit e90500ca, `main.tex` md5 `9495575877e7d4d8e362222d6af3d6a2` (identical to the working tree),
`main.pdf` md5 `6fc59e6db4461511a7554f354b3eb377` (working tree, 14 pp.). Reference: `REVISIONS.md`,
"Version 1, revision 1".

### Verdict: PASS

**1. My fixes are resolved.** Both are applied verbatim.
- R1: Table 2, row p = 1 now reads `-- & $0.31830$ & $0.63661$`.
- R2: the §5.3 sentence on `r5_cube.py` now has exactly the text I proposed. It renders correctly on p. 9; the next
  line is set slightly loose, but TeX gives no box warning.

**2. The other auditor's changes introduce no error.**
- **§1.2, ", for stopping times with ‖τ^{1/2}‖_q < ∞".** This is the hypothesis of INV18 (4) verbatim
  ("s_q‖T^{1/2}‖_q ≤ ‖B_T‖_q, q ≥ 2, ‖T^{1/2}‖_q < ∞"). It is also necessary: for the hitting time of 1, B_τ = 1 but
  Eτ^{q/2} = ∞.
- **§7.1, "0.11877…".** I recomputed the limit at 120 digits (`code_audit1/confirm_r1.py`, output `confirm_r1.txt`).
  From the expansion, 1/s_p − s_{p'} = (σ² + σ − 2s₂)δ² + O(δ³) with s₂ = s''(2)/2 = 0.0643649587…, so the limit is
  **0.1187789252148…**. Richardson extrapolation from δ = 10⁻⁵ and 10⁻⁶ gives the same value to 12 digits, and the
  stored `check_A1.txt` gives 0.11878836 at δ = 10⁻⁴. So "0.11877…" is correct. The old "0.1188…" overstated the limit,
  and my original audit (§1, row s_p s_{p'}) was wrong to call it matching.
- **After Theorem B, "so the infimum of the admissible p_n depends on n".** This is correct. For n = 1 every
  p₁ ∈ (1,2) is admissible (Lemma 2.4), so the infimum is 1. For n ≥ 4000 every admissible p_n exceeds 1.1122. Unlike
  the old wording, it does not prejudge Problem 1.9, and it is consistent with Remark 4.2.

**3. Nothing else changed.**
- `git diff e100fb9b e90500ca -- paper/poincare-cube-lp/main.tex` has 5 changed lines (numstat 5/5).
- The word-level diff consists of exactly the five changes above.
- `code/` is unchanged between the two commits.

**4. Clean rebuild** from `git show e90500ca:…/main.tex` in `/tmp/audit1_build_r1`, 3× pdflatex:
- exit 0 on every pass; 0 errors; no undefined or multiply defined references;
- 14 pages; Author "Curated by Paata Ivanisvili", Creator and Producer empty; acknowledgment unchanged;
- the only box warnings are the unchanged 3.27 pt overfull vbox on p. 1 and the underfull hboxes in the §9 file list;
- the `pdftotext` text of the rebuild is identical to that of the working-tree `main.pdf`.
