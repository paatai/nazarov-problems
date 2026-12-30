Curated by Paata Ivanisvili

# Paper audit 1 of 2: `paper/sqg-gradient-growth-2/main.tex` (N165), version 1

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 3 minor, 2 cosmetic issues (Section 2); 3 changes on the sheet (Section 5). No theorem, constant or proof has to be changed.
Object: commit df0d7c180, `main.tex` md5 cd4db5ad44f9a8dcdf571e31d04621f8, 13 pages. Started 30 December 2026, 02:26 PT; finished 02:43 PT. The report of the second auditor was not opened. Only after my own derivation I read the hostile audit H and compared the paper word by word with the audited text T.

## 1. Statements
| Statement | Own check | Result |
|---|---|---|
| Theorem 1.1 | scaling, 2D divides 2D₂, κ^{−1+3ε}/(Cℓ) ≥ M^α for 4ε ≤ 1−α; the plane by [L1, Theorem 3] (mean zero, not 0) | VALID |
| Theorem 1.2 | Sections 2–7; the trivial case in which (2.2) fails | VALID |
| (2.1), bounds of g, k⁻, e | constants π^{−1/2}, 1/(2√π), 1/(2π), 2/(πx₁) recomputed; decay by images | VALID |
| Proposition 3.1 | monotone iteration; signs; (c) by normal derivatives of positive kernels; numerically for D = 20: strain 0.21, all monotonicities, ψ_* ≥ 0.21·min{1,x₁}·min{1,x₂} | VALID |
| Lemmas 3.2, 3.3, (3.2) | killing rate ≥ c log D on {ψ_∞ < 2}; second difference of q ≤ CDμ²q; gluing at x₂ = ±D₂/2, oddness, exponent D₂/(4D²) ≥ κ^{−ε/2} | VALID (one word of explanation is missing, issue 5) |
| Lemma 4.1 | (4.2), (4.3) also for negative and mixed ν, μ (20 000 random paths); separation of the two divergent terms, truncated integrals ≤ ℓ^C(1+log²); the identity for R; 36 descents could not make J negative (min −0.001 = discretization) | VALID |
| Proposition 4.2 | (4.6) at θ = 0, ±1; every term of 𝒜′; commutators; (4.9), (4.10); sizes at t = 0 | VALID |
| Lemma 5.1 | constants s_i, supports (27/32 against 3/4), the zero mode of 𝐤, ‖f₃‖₃ ≤ κ^{ε/15}, n·c₁ > 5 | VALID |
| (6.1)–(6.4), Lemma 6.1 | matrix 𝔹 (four entries), ∫e ≤ C, channel, orders, last statement also when the trajectory leaves the front zone or starts outside | VALID |
| (6.10), domains, Lemmas 6.2, 6.3 | also where ρ = 1; frozen R; one more derivative for ∂₂^{j+1}v₂ is available | VALID |
| Proposition 6.4 | losses k₀−2n, exponents ε/11 → ε/12, remainder, lower bound of b | VALID |
| **Lemma 7.1 (new proof, read by nobody before)** | bathtub step, S = [0,e] in the two cases, s ≥ ρ/4 on the rest, ∫ds/ρ(s) ≤ Cℓ; 4 000 random configurations with κ down to 10^{−30}: ρI²/(ℓaP₀) ≤ 1.32 | VALID |
| **Lemma 7.2 (new constant 1)** | ∂₁u_{*1} ≤ γs₁ by evenness and the signs (6.7); all other coefficients are powers of κ or ℓ^{−1/2}; C₄ comes from first derivatives only, so it does not depend on C₁ | VALID |
| Lemma 7.3 | block norms; the distance of the strips when h varies by a factor 1+γι | VALID |
| **Proposition 7.4 (new constants)** | the four parts give 𝒲′ ≤ 3𝒲+κ^{K/3}; e^{3T} ≤ κ^{−3C₀}; K ≥ 40+12C₀, N ≥ K/c₂: no circle in the order of the constants | VALID |
| End of the proof, Remark 8.1 | x₁* ≤ Cκ^{1−ε} by continuity; 𝒲(T) ≥ cκ⁶; the maximum principle | VALID |

## 2. Issues, with complete texts
All five were applied together to a copy: three runs, no errors, no undefined references, 13 pages (`n165_AUDIT_paper_2_1_code/fixes.diff`). Issues 1 to 3 are necessary.

**Issue 1 (minor).** Section 1.2, "Growth of gradients", line 62. **Wrong credit.** [KN] does not use a hyperbolic point. Kiselev and Nazarov perturb a stable shear flow and prove growth of high Sobolev norms (H^s, s ≥ 11); they write: "we will consider a technically simpler but less singular case of a shear flow" (arXiv:1106.4591, remark 3 after Theorem 1.1). [HK] is cited correctly (odd–odd symmetry, ‖∇²ω‖_∞ ≥ e^{γT} or blow-up).

Old:
```latex
That a hyperbolic point of the flow compresses fronts strongly is classical for this equation, see Constantin, Majda and Tabak \cite{CMT}; for the equation without dissipation see also Kiselev and Nazarov \cite{KN} and He and Kiselev \cite{HK}.
```
New:
```latex
That a hyperbolic point of the flow compresses fronts strongly is classical for this equation, see Constantin, Majda and Tabak \cite{CMT}. For the equation without dissipation Kiselev and Nazarov \cite{KN} proved that high Sobolev norms can grow by arbitrarily large factors near a shear flow; He and Kiselev \cite{HK} used a hyperbolic point and obtained exponential growth of $\|\nabla^2\theta\|_\infty$, unless the solution becomes singular.
```

**Issue 2 (minor).** Section 1.2, "Growth of gradients", line 62. **Two different solutions are mixed.** In arXiv:2611.11705v1 the travelling dipole with the energy–Casimir argument gives Theorem 1.1: finite energy, (log_* t/t)·log(2+‖∇ω(t)‖_∞) → ∞, that is, almost exponential growth. The double exponential growth is Theorem 1.2; that solution has infinite energy and comes from the Bahouri–Chemin cross on the torus, without a dipole and without an energy–Casimir argument. Moreover the second variation in [CZ] is coercive only under two constraints, which fix the impulse and the translation (their (3.10)); the translation is a neutral direction in both papers. So "in our problem it is not" is not the right contrast.

Old:
```latex
Recently Chen and Zhang \cite{CZ} proved double exponential growth of the vorticity gradient for the Euler equation on $\R^2$, at the hyperbolic point behind a travelling dipole, with an energy--Casimir argument in which the second variation is coercive. In our problem it is not.
```
New:
```latex
Recently Chen and Zhang \cite[Theorem~1.1]{CZ} constructed solutions of the Euler equation on $\R^2$ with finite energy whose vorticity gradient grows almost exponentially for all large times. They use the hyperbolic point behind a travelling dipole, which they control by an energy--Casimir argument with a second variation that is coercive at fixed impulse and modulo translations. (Their solution with double exponential growth \cite[Theorem~1.2]{CZ} has infinite energy and comes from another flow.) Our argument does not use coercivity.
```

**Issue 3 (minor).** bibliography, [CEF2], line 508. The paper has appeared: J. Funct. Anal. 289 (2025), no. 9, 111086 (DOI 10.1016/j.jfa.2025.111086).

Old:
```latex
\emph{Null-Lagrangians and calibrations for general nonlocal functionals and an application to the viscosity theory}, preprint, arXiv:2312.11636 (2023).
```
New:
```latex
\emph{Null-Lagrangians and calibrations for general nonlocal functionals and an application to the viscosity theory}, J. Funct. Anal. \textbf{289} (2025), no.~9, Paper No.~111086; arXiv:2312.11636.
```

**Issue 4 (cosmetic).** Section 6.2, line 296. 𝒟_{1/2} is used in Sections 7.3 and 7.4, but 𝒟_λ is defined for 1 ≤ λ ≤ 2 only.

Old:
```latex
For $1\le\lambda\le2$ let
\[
\mathcal D_\lambda=
```
New:
```latex
For $\frac12\le\lambda\le2$ let
\[
\mathcal D_\lambda=
```

**Issue 5 (cosmetic).** proof of Lemma 3.2, line 130. The lower bound for ψ_∞ is proved for x₁ ≤ A/2, and ψ_∞ ≥ 2 is known for x₁ ≥ A. For A/2 < x₁ < A one needs the monotonicity from Proposition 3.1(a), which is not mentioned. (The same remark covers the proof of Lemma 3.3.)

Old:
```latex
So $\{\psi_\infty<2\}\cap(0,D)$ lies in
```
New:
```latex
By (a) $\psi_\infty$ is non-decreasing on $(0,\frac D2)$. So $\{\psi_\infty<2\}\cap(0,D)$ lies in
```

## 3. Optional
1. Lemma 6.1, "for |X₂| ≤ 1 X₁ grows exponentially in τ at a rate ≥ c": add the reason, "(this is needed only if $|X_1|>(Cs_1)^{1/2}$; then $|X_2|\le(Cs_1)^{1/2}$ and $-u_{*1}\ge\frac12U_0(X_1)\ge cX_1$; otherwise $e\le Cs_1$)".
2. Section 1.3: "is controlled for all times" → "is controlled up to the time $C\ell$" (Proposition 4.2 is for t ≤ T₀).
3. Section 1.2: the sheet names a second source for "G is unbounded, without a rate": Jeong and Kim, Anal. PDE 17 (2024), Remark 4.3 (sketched there).
4. Letters with two or more meanings: A (constant in Section 3, set in Section 5), b (4a in Section 5, ∂₁B later), h (ψ−ψ_* in Section 4, width later), e (killing rate, error in Lemma 6.1, shift in Section 7). Each use is defined; no confusion in a proof.
5. Lemma 5.1: "n ≥ C/ε" can be n ≥ 150/ε (n·ε/25 = 6 > 5).
6. Issue numbers in the bibliography as in [L1] (CMT 6, CV 5, De 3, HK 5, HMRW 1–2, KNV 3, MX 1, DKSV 1).
7. One page is 1.5 pt too high.

## 4. References and credits
Opened: [L1] version 3 (Theorems 1, 2, 3 are quoted correctly), [CEF1] (Theorem 1.3(b): family of supersolutions above and subsolutions below the leaf, fractional Laplacian of any order 2s; the credit "in substance" is right), [CEF2], [CZ] (issue 2), [GL], [HK], [KN] (issue 1), [KNV] (the sentence "At this moment we do not know how sharp the upper bound (1) is"; the paper gives its content correctly). [AAC]: credit for the local calibration confirmed through [CEF1]. Data checked in databases: [AAC], [CEF1], [CEF2], [GL]. The entries CMT, CV, DKSV, De, Dr, HK, HMRW, KM, KN, KNV, McS, MX agree with the bibliography of [L1] (version 3, two paper audits). Not opened: CMT, CV, DKSV, De, Dr, HMRW, KM, McS, MX, AAC (used as in [L1] and on the sheet).
Novelty: two searches (30 December 2026) for a lower bound with a rate for the critical equation found none. The upper bound Ce^{CM} is described correctly; Choi (2023) has exp(C_γM^γ), γ > 1, which is weaker.
Question of the source: the paper does not claim to settle it; the statements "we do not know whether G is bounded by a power of M" and "whether G(M) ≥ cM" are right.
Formal points: author line, pdfauthor, acknowledgments sentence, no other names of companies, no addresses, no undefined references: in order. STATUS.md: correct (18 references, list of deviations complete by the word comparison with T).

## 5. Sheet N165 (`problem.tex` md5 34cc461ede18bc30e8f304ec1fd3828c)
I read all sentences about this paper: header, Theorem A with its viscous form, "Proof in brief" (i)–(v), the limit of the method, credit, "What remains open", audit records and papers. They agree with the paper, except for the following places. All three changes were tried in a copy (no errors).

**S1** (minor, necessary; the same error as issue 2), line 99. Old:
```latex
Chen and Zhang \cite{CZ} (preprint, November 2026) prove double exponential growth of the vorticity gradient for the Euler equation on $\R^2$ at a hyperbolic point, also with an energy--Casimir argument, but with a coercive second variation.
```
New:
```latex
Chen and Zhang \cite[Theorem~1.1]{CZ} (preprint, November 2026) prove almost exponential growth of the vorticity gradient for solutions of the Euler equation on $\R^2$ with finite energy, at the hyperbolic point behind a travelling dipole, also with an energy--Casimir argument, but with a second variation that is coercive at fixed impulse and modulo translations. (Their solution with double exponential growth has infinite energy and comes from another flow.)
```

**S2** (cosmetic: two papers are quoted there; this is the place on Theorem A′), line 109. Old:
```latex
\emph{Proof in brief} (complete proof in the paper quoted at the end of this section).
```
New:
```latex
\emph{Proof in brief} (complete proof in the first paper quoted at the end of this section).
```

**S3** (after the merge of the two paper audits), line 202. Old:
```latex
\texttt{paper/sqg-gradient-growth-2/main.pdf} (version~1, 13~pp.; draft, paper audits pending).
```
New:
```latex
\texttt{paper/sqg-gradient-growth-2/main.pdf} (version~1.1, 13~pp.; paper final, passed two independent paper audits).
```

## Work log
- 02:33 PT: first complete reading of the source with own derivation of every displayed formula in Sections 2 to 8. No wrong step found so far. Next: numerical tests, compiled PDF, target folder (T, H, B), quoted results, references, sheet.
- 02:39 PT: tests (`n165_AUDIT_paper_2_1_code/`): (4.3), (4.6), Lemma 7.1 (worst quotient 1.3), steady flow and J ≥ 0 (36 descents): all as claimed. Word diff with the audited text T: only the places named in STATUS.md differ; all verified. [L1], Theorems 1–3 (version 3): quoted correctly. [KN] opened: it uses a **shear flow**, not a hyperbolic point (issue for Section 1.2).
- 02:40 PT: opened: [CEF1] arXiv v2 (Theorem 1.3(b) is the calibration with sub- and supersolutions: credit right), [CEF2] (has appeared: J. Funct. Anal. 289 (2025), no. 9, 111086), [CZ] arXiv v1 (**the paper mixes two different solutions**: energy–Casimir and dipole give almost exponential growth, Theorem 1.1; the double exponential growth, Theorem 1.2, comes from the Bahouri–Chemin cross), [GL], [KN]. Other entries agree with the audited list of [L1]; [AAC], [CEF1], [GL] checked in databases.
- 02:43 PT: report complete; all texts of Sections 2 and 5 tested by a build.
