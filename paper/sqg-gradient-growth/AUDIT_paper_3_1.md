Curated by Paata Ivanisvili

# Paper audit 3_1 (hostile), version 3 of `paper/sqg-gradient-growth` (problem N165)

**State of 09:16 PT, 22 December 2026: notes only, no verdict.** The audit of draft 1 (`main.tex` md5 7f0adb183d6f9bdbacfddf8572be4575, 26 pages, exponents a < 4/7) was stopped at 09:08 PT, because the paper is rewritten with a stronger theorem (every exponent below 2/3, `targets/sqg-gradient-growth-4`). These notes cover the parts of draft 1 that stay. The verdict will be given for the new draft.

`main.tex` was not changed. The file of the other auditor was not opened.

## A. Parts that stay: what was checked in draft 1

Every line below was derived again by me. "Right" means: correct as printed, hypotheses complete, proof complete.

| part of draft 1 | result |
|---|---|
| Section 1.1, 1.2: definition of G, scaling, (1.3)–(1.5), statements of Theorems 3, 4, 5 | right |
| Section 2: (2.1)–(2.4), symmetries | right; constants ½δ, log(1/δ), 2 recomputed; ς²·ς = ς in the symmetry argument |
| **Proposition 3.1** (functional p, set D, time-dependent front) | **right.** Transport: ∂p/∂Θ = Z−y, ∂p/∂y = −w, ∂p/∂t = −λ(p+yw)+κ∫_y^ZΛB. Dissipation: all terms cancel except 𝔅(Z+σ)−𝔅(Z♭)−B(Z♭)(Z+σ−Z♭) ≥ 0. Only smoothness near z and boundedness elsewhere are used, so the jump of p♭ at ∂D is harmless. The sign of the term with D is right |
| Lemma 3.2 (front B) | right. The formula P_a*(yf′) = y(P_a*f)′−aΛ(P_a*f) follows from yP_a = aQ_a; the equation was also checked numerically in Fourier variables (relative residual 4·10⁻⁹) |
| Lemma 3.3 (a)–(d) | right; in (d) the step Z ≥ 2δ is there (erratum E3). Random test: constants 4, 3, 8, 1.3 |
| Lemma 4.1, (4.4)–(4.8) (steady state for f(r) = (\|r\|−s)₊sgn r) | right; the strips d(x) ≤ s^{1/2}, d(y) ≤ Cs^{1/2} in (c) recomputed |
| Lemmas 5.1–5.4 | right; the series in 5.1(ii) is 0.50898 (< 0.52); erratum E1 is in the text (set 𝒩_{s/20}, cut-off supported in 𝒩_{s/16}) |
| Lemmas 6.1–6.7, Corollary 6.5 | right, except the constant in (6.2), see B4 |
| Lemma 7.1, **Proposition 7.2, Proposition 7.3 (recursion)**, Section 7.3 | **right.** I₃: the folding gives exactly −∬_{y,y′>0}ww′𝐊(Φ−Φ′) (checked numerically to 14 digits); Schur's test gives a constant that does not depend on δ. The hypothesis is made on the whole interval [0, log(1/κ)] (erratum E2) |
| all comparisons of exponents | right: 66 comparisons and 21 equalities in exact arithmetic, written down from the text (`code_audit_v3_1/exponents_own.py`) |
| Section 8 (Theorem 3), Section 9 (Theorem 4), Section 10 (Theorem 5) | word for word version 2 except labels and cross-references (compared sentence by sentence with `main_v2.tex`, md5 077bc4fa…); new is only the proof of Theorem 1 at the end of Section 9: right (ε = (4/7−a)/10, κ = C₀/M, data of mean zero, then Theorem 4; upper bound from Miao–Xue and Theorem 4) |

Errata E1–E3 of `targets/sqg-gradient-growth-3/constructor_A2.md`: all three are in draft 1. The better exponents of the blind reconstruction there (a < 3/5) are not claimed.

## B. Points to use in the new version

**B1 (error in a remark; MINOR, but it concerns exactly the number 2/3).** Section 1.5, "What remains open", last but one line of the 2/3 remark: "this leads to the condition $b\ge\kappa^{1/3}$". The inequality is reversed. The fluid from the second front is at the height e^{−λT}/b above O at the time T with e^{λT} = b/κ, that is, at the height κ/b². It stays above the scale b if and only if κ/b² ≥ b, that is, b ≤ κ^{1/3}. Then b/κ ≤ κ^{−2/3}, which is the bound that the text wants. (The same slip is in `targets/sqg-gradient-growth-3/constructor_A.md`, Section 5: "h₀ ≥ κ^{1/3} and the ratio is h₀/κ ≤ κ^{−2/3}".)
- Old: `this leads to the condition $b\ge\kappa^{1/3}$.`
- New: `this leads to the condition $b\le\kappa^{1/3}$, and then $b/\kappa\le\kappa^{-2/3}$.`

**B2 (missing credit; MINOR).** The configuration of Theorem 2 — a steady state that is stable in L² by conserved quadratic functionals in a symmetry class, hyperbolic points fixed by the symmetries, a small perturbation near them — was used before by S. A. Denisov for the two-dimensional Euler equation (steady state cos x + cos y; superlinear and, on finite intervals, exponential growth of the vorticity gradient). Kiselev and Nazarov say after their Theorem 1.1 (Remark 3) that his arguments can also be used for the SQG equation; He and Kiselev say in their introduction why the extension is not clear: his argument bounds ‖u‖_∞ by ‖θ‖_p with p < ∞. Both papers are cited in draft 1, Denisov is not. Sources opened: arXiv:0908.3466v1 (Section 2), arXiv:1106.4591, arXiv:1903.07485; data compared with Crossref.
- Section 1.3, *Credit for the proof of Theorem 2*. Old: `He and Kiselev \cite{HK} produce the exponential growth of the second derivatives near a hyperbolic point, too.`
- New: `For the two-dimensional Euler equation Denisov \cite{De} used a similar configuration to obtain growth of the vorticity gradient: a steady state that is stable in $L^2$ because of conserved quadratic functionals, hyperbolic points that are fixed by symmetry, and a small perturbation near them. The use of his argument for the surface quasi-geostrophic equation is discussed in \cite[Section~1]{KN} and \cite[Section~1]{HK}. He and Kiselev \cite{HK} produce the exponential growth of the second derivatives near a hyperbolic point, too.`
- New reference: `\bibitem[De]{De} S.~A. Denisov, \emph{Infinite superlinear growth of the gradient for the two-dimensional Euler equation}, Discrete Contin. Dyn. Syst. \textbf{23} (2009), no.~3, 755--764; arXiv:0908.3466.`

**B3 (accuracy; MINOR; point W2 of the hostile audit of the target).** Section 1.4: "Proposition 3.1 says that pointwise ∂_tp+u·∇p+κΛp ≤ …". This holds when Θ takes its values between inf B and sup B everywhere. In the application Θ has size one outside the box, and there is one more term.
- Old: `Proposition~\ref{prop:p} says that pointwise`
- New: `If $\Theta$ takes its values between $\inf B$ and $\sup B$, then Proposition~\ref{prop:p} says that pointwise`
- Old: `whatever the front does along itself, and the dissipation has the right sign.`
- New: `whatever the front does along itself, and the dissipation has the right sign. In the proof these conditions hold only in a box around $O$, and the box gives additional small terms.`

**B4 (constant; MINOR).** (6.2): with |∇χ| ≤ κ^{−1} the error term Cκ²(1+‖∇χ‖_∞) is at most Cκ, not κ. Write `C\cL\,m\,\|\nabla\chi(t)\|_\infty+C\kappa`. All uses stay as they are.

**B5 (status).** The date line "Draft of version 3, …; the proofs of Theorems 1 and 2 are being checked" must become `Version 3, 22 December 2026` at the merge. No other sentence of draft 1 says that something is being checked.

## C. Citations checked for draft 1

- Kiselev–Nazarov–Volberg, arXiv v1, page 2: quotation and (1) exact. Miao–Xue v6, Theorem 1.1, Remark 1.1; Constantin–Vicol, Theorem 2.5; Kiselev–Nazarov, Theorem 1.1: as quoted. The other sources of version 2 were compared in paper audits 3 and 4; the numbers of the formulas (3.5), (3.6), (3.27), (3.28), (4.12) of Guo–Luo, Remarks 1.1 and 4.3 of Jeong–Kim and Theorems A.8, A.9 of Drivas–Elgindi–Jeong v3 were looked up again.
- **McIntyre–Shepherd, (7.11), opened (open-access copy of the journal text):** J(Q,q) = −∫₀^q{y₀(Q+q̃)−y₀(Q)}dq̃, "which apart from sign convention is just the density of 'EP wave activity' appearing in the exact generalized Eliassen–Palm theorem noted by Killworth & McIntyre (1985)". With Q = B(y) and q = Θ−B this is −p. So the sentences on p in Sections 1.3 and 3.1 are right.
- New references of draft 1, compared with Crossref, all right: Constantin–Majda–Tabak (Nonlinearity 7 (1994), no. 6, 1495–1533), Dritschel (J. Fluid Mech. 191 (1988), 575–581), Holm–Marsden–Ratiu–Weinstein (Phys. Rep. 123 (1985), 1–116), Killworth–McIntyre (161 (1985), 449–492), McIntyre–Shepherd (181 (1987), 527–565).
- Denisov: not cited in draft 1; see B2.
- Search for earlier lower bounds of G (22 December 2026): none found.

## D. Form of draft 1

Author line and pdfauthor right; disclosure sentence exactly once; no other names of products or companies. Three runs: 26 pages, no overfull line, no undefined reference.

## E. Preparation: first reading of `targets/sqg-gradient-growth-4/proof_A.tex` (md5 24a8c781…), exponents below 2/3

One complete reading, every step derived again. **No error found.** This is no verdict: the verdict will be about the new `main.tex`.

*Checked by hand and by own programs* (`code_audit_v3_1/new_exponents_own.py`, `new_checks_own.py`):
- Symmetry class and frequencies: below 5/4 only sin(y/2) (1/2) and cos(3x/4)sin(y/2) (√13/4); 5/4 only e; then 3/2.
- (5.6), (5.7), the equations for q₁′, n₁′ (also by quadrature), the cancellation of q₁n₁, the constant: the sharp rate under D₊ ≤ νP is about 0.1785, the paper has 0.17892 < 0.179.
- Lemma 4.1: the even part (support of g(ψ)^e in {|e| ≤ Cs}, ‖ψ^e‖_{H¹} ≤ Cb) and (c) with the multiplier m ∈ {0,½,1}.
- Lemma 5.1(ii): the viscous term across the jump of σ is Cκ log(1/κ). Proposition 5.4: both rounds; gains 0.055, 0.111, 0.158, 0.166 in the first round, M ≤ κ^{0.361} in the second, b ≥ κ^{0.3534}.
- Lemma 6.2: the sign of every term of D_tχ, with the factors (1−χ_j); x₁(t) ≤ κ^{27ε}: the exponent is 28.67ε+….
- Lemma 6.2, numerical test (`cutoff_test.py`, evidence only): D_tχ + β|∇χ| ≤ 0 at 1.6·10⁷ points on all scales near the grid, for the model flow with stream function sin ax sin y and the most harmful perturbation of size β; the set {χ = 1} contains {|x| ≤ r₁, Y₀ ≤ y ≤ 2π−r₁}. A control with the speed 0.95λ₀ instead of (1+ε)λ₀ in y₁, x₁ fails at once, as it must.
- Lemmas 6.3, 6.4, Section 7: 46 comparisons of exponents in exact arithmetic, all right; the four printed identities in "Sizes" are right.

*Small points for the new text (all MINOR):*
- **E1.** (6.2) there is (6.2) of draft 1: write `+C\kappa` (see B4).
- **E2.** Section 4.3: "So O is a hyperbolic point of u_b." In the new symmetry class O is not a fixed point, u_{b,1} is not bounded at y = 0 (it contains bς′(y)), and u_{c,1}(O) = ∂_yΨ^e(O) is O(b), not 0. The proof does not need more than (4.11). Write: "So, up to velocities of the size O(b log(1/κ)), the flow near O is that of a hyperbolic point." Only O″ = (0,π) is fixed by a symmetry. The same care is needed in the introduction (credit of Denisov, B2: his hyperbolic points are fixed by symmetry; here this holds for O″ and, in the y-direction, for the line y = 0).
- **E3.** Lemma 5.2 needs P > 0; in Proposition 5.4 Gronwall's lemma is applied to √P on the whole interval. Add: "(where P = 0 replace P by P+η and let η → 0)".
- **E4.** Section 1, idea: "the fluid from the jumps … does not reach the vicinity of the line x = 0 up to the time T" — except along the line y = 0, as Lemma 6.2 says.
- **E5.** The reason for the limit 2/3 is right in `constructor_A.md`, Section 5 (b³ ≪ κ, twice). The sentence of draft 1 with the reversed inequality (B1) must not be carried over.
- **E6 (optional, context for the two-mode estimate).** That finitely many negative directions of the conserved quadratic form leave only finitely many growing modes is a general principle for linear Hamiltonian equations: Z. Lin, C. Zeng, Mem. Amer. Math. Soc. 275 (2022), no. 1347. For the Euler equation near the cellular flow sin x sin y and its rescalings see G. Cao-Labora, M. Colombo, M. Dolce, P. Ventura, arXiv:2601.23040 (January 2026, preprint). No source was found for the SQG equation or for the explicit bound 0.179. One sentence of context would be fair; nothing in the proof depends on it.
