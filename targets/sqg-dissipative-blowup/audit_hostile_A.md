Curated by Paata Ivanisvili

# Hostile audit A — target `sqg-dissipative-blowup` (problem N164)

22 December 2026, 04:36–05:01 PT. Audited: `constructor_A.md`, md5 1a6d7beb1b6d848bdeefe7ffc2c4d623 (the same at the end). No `blind_*` file was opened. Own programs: `code_audit_A/` (evidence, not proof). [S] = L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation*, version of 14 December 2026 (md5 bac21976bf7f10e9092c22ad02768911), the file of my reading `catalog/recheck/deep_check_N169_A.md`; Sections 6–8 were read again for this audit.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (blow-up for all small α with a force in C([0,T];C^{1,ϵ}), arbitrarily small there; without smallness also with zero datum) | **VALID**, given Sections 6–8 of [S] |
| Propositions 3.1, 4.1, 5.1 (one strip with a growing wave, slowly varying linear flow, small dissipation, error d_*^{16}r) | **VALID** |
| Lemma 6.1 (truncation), Lemma 7.1 (recursion), Section 8 (force) | **VALID** |
| **Lemma R** (global regularity gives bounds in H^m that are uniform on balls) | **VALID**, standard |
| 9.3 (no dissipation; the plane with compact support), 9.4 (continuation in C^{1,ϵ}) | VALID |
| (S1)–(S4) | quoted correctly, with all hypotheses, and used inside their range |
| Proposed sheet text | acceptable **with the fixes F1–F5** (scope, credit, wording) |
| Novelty of Theorem 1 | new as far as I can tell |

**Overall: VALID WITH FIXES.** All fixes concern the sheet text. I found no gap in the proof. **The question of N164 (no force) is not answered for any α**; the constructor says so clearly.

## 2. The six points of the order

**(1) External input.** Compared with pages 21–29 and 31–33 of [S] (page 30, the shear on the torus, is not used).
- (S1) = (6.1)–(6.5). The formula of Lemma 6.1 was derived again with a general field Φ (no condition on its divergence is needed). The error rule "Z_s − 𝓕(Z) = F gives pF/(1+Z_y)" is the sentence after (6.2).
- (S2) = Lemma 6.2, Remark 6.3, (6.12), (6.13). [S] needs m ≥ 7, and m ≥ 8 for the differences; used with m ≥ 9. The variants of (6.10) (at most j derivatives in y; H^i_xL²_y) are part of the lemma. The Lipschitz dependence on λ is Remark 6.3.
- (S3) = (7.3), Lemma 7.1, (7.15), (7.18). [S] assumes B ≥ 0. Here B can have both signs; this is harmless, because (S3) is used only at B = 0, λ = λ_f, and B is part of the small perturbation. For |k| ≥ 2 positivity follows from Lemma 7.1 since 𝓑_κ increases with κ.
- (S4) = (8.1), (8.2), Lemma 8.1, (8.7). The estimates (2.4), (2.5) for the derivatives in ρ are not in [S]; the short proof in 2.6 is correct (I recomputed all exponents for i ≤ 5).
- *Dissipation.* None of (S1)–(S4) contains it, and none is applied to an equation with dissipation. The dissipative term enters only as a source for Υ in Step 3 of Section 5. This is the right decision, because (−Δ)^α does not preserve the constant regions of θ_Z.
- Not used: Sections 9, 11–13 of [S], and its fixed point theorem.

**(2) One strip.** *Proposition 3.1.* Powers of L: the evolution at |k| = 1 costs L^{12}, the length of the interval L^{14}, so 26 against the tolerance 28; the loop through the other modes costs r₀²L^{26+12} = L^{−6}. The terms of first order in Z^{(1)} move |k| = 1 to 0 or 2, so they do not appear in the block |k| = 1. The form with 𝖡 is conserved, because ⟨𝓑v,𝔧𝓑v⟩ is real. Step 7 loses no derivative, since ∂_yT₀ is bounded and lowers the number of y-derivatives by one at the same total order. *Proposition 4.1.* The order A₃, then A₂ and A₀ is possible, since C_q and P_q depend only on (3.1). *Proposition 5.1.* The key estimate is (5.3): the norm |ξ₁| + 𝔴^{−1}|ξ₂| grows at the rate C𝔴, and ∫𝔴 ≤ CL. So the loss is e^{CL} with C independent of α, although the interval has length L^{13} and the field has gradients of size 1. In Step 3 every new error either contains ∇Υ or d (a factor d_*) or is quadratic; 16 steps with 10 derivatives each fit into k+190. The final error M^{259}d_*^{17} is below d_*^{16}r. The sign of 𝖠₂₁ is that of (8.2) in [S].

**(3) The force.** f = Σ(E_j + 𝓔_j·∇θ_j + Σ_{j<k}u_k·∇θ_j) is an identity. I recomputed all exponents: own error H_j^{−3} (the largest terms are the truncation, H_jD_j^{−1} = H_j^{−7} up to logarithms, and the insertion, H_j²R_j^{−1}, which uses R_j ≥ H_j^6), older velocity at most H_j^{−146−16C₁}, younger velocity at most H_k^{−80}, where H^{1/100} pays for δ^{−ϵ}. The sum converges uniformly on [0,T] in C^{1,ϵ}, and each term is smooth up to T; so f is continuous with values in C^{1,ϵ} at the time T. Smallness: Σ(k+1)H_k^{−2} ≤ CH₁^{−2}. Zero datum: only finitely many strips are present near t = 0, so θ extends smoothly to t < 0 and can be cut off; correct.

**(4) Blow-up and parameters.** θ is a finite sum on [0,T′] for every T′ < T. On [t_j^+,T) the gradient is ≥ cν_j at a point where all younger strips vanish and the older ones contribute o(1), and ∫ν_jdt = S_j − 1 → ∞. The order of the constants in 7.1 has no circle: c_*, C_*, τ, c₂, C₂ (from b), then K₁, C₁, C₃, C₄, then K₉, A(9), then ϖ, α₀, ϵ, and Γ₁ after α. K₉ does not depend on α; this is what makes **α₀ positive**. Test: for three sets of invented values of c₂, C₂, λ_c, K₉, A(9) all inequalities of Sections 7 and 8 hold together for a suitable Γ₁, for 1894, 18505 and 184615 strips (`exponents.py`); α₀ is then 3·10^{−9}, 7·10^{−11} and 7·10^{−13}. The true constants are not known, but "small α" means extremely small.

**(5) Lemma R.** Correct. The limit φ is only in H^{m+2}, but Φ(t) is smooth for t > 0 because α > 0, so the hypothesis applies to it.

**(6) Novelty and status:** Sections 5 and 6.

## 3. Line-by-line check

| Item | Result |
|---|---|
| 2.1–2.6 | correct |
| Prop. 3.1, Steps 1–7 | correct |
| Prop. 4.1: existence, uniqueness, oddness, five derivatives in η | correct; one derivative in (x,y) per derivative in η, q = m+12 suffices |
| (5.2) | correct. The weight (1+Y²)^{1/2+α} is preserved by (−Δ)^α exactly at this decay; the constant ~ 1/α is absorbed by Γ₁ |
| (5.3), (5.4), Steps 1–5 | correct. Step 5 (smoothing) uses only uniform continuity for fixed parameters |
| Lemma 6.1 (a)–(d) | correct; for ℓ ≤ \|X\| ≤ 𝖫 only V₂ is compared, and the factor [λW_x] of V₁ vanishes there |
| (7.1)–(7.6) | correct |
| (7.4), (7.12) | derived again; also tested with a random trace-free M(t), errors 10^{−6}, 4·10^{−10} |
| (F1)–(F3), (7.7)–(7.10), (7.13) | correct. Strip j+1 is inserted before the wave of strip j appears: t_{j+1}^{in} ≤ t_j^w, since i(j+1) ≤ j−1 |
| 8.1–8.5 | correct |
| 9.1, 9.2 | correct |
| 9.3 | correct. For α = 0 it gives forced blow-up for the inviscid equation in the plane with compact support |
| 9.4 | correct. Q → 0 as h → 0 for a smooth θ, so the maximum over (x,h) is attained |
| 9.5 | correct |
| 10, `KILLTESTS.md` | read; labelled as heuristic, and not needed for the theorem |

## 4. Attempts to refute

1. *Regularity theory.* Solutions that are bounded in C^δ with δ > 1−2α are smooth (Constantin–Wu). Here the critical norm must therefore blow up. It does: a_jδ_j^{−(1−2α)} = ν_jδ_j^{2α} ≥ H_j^{0.98}.
2. *Small data.* ‖θ₀‖_∞ is tiny, but the critical norm of θ₀ is about H₁^{0.99}. No conflict with global regularity for small critical norms.
3. *Maximum principle, energy.* ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞ + ∫‖f‖_∞ and the L² balance hold; the amplitudes a_j tend to 0 very fast.
4. *Critical dissipation.* For α = ½ the construction fails, as it must: ∫δ_j^{−2α}dt is small only because δ_j^{−1} = H_j^{O(1/ϖ)} and α ≪ ϖ.
5. *Is it trivial?* (a) Take the unforced inviscid solution of [S] and f := Λ^{2α}θ. This f is 2α derivatives rougher than θ, and θ is not Lipschitz at the time T; so f is not in C^{1,ϵ}. (b) For a self-similar profile the force is in C^{1,ϵ} only if the residual is smaller than every power that occurs. So one needs approximate solutions of high accuracy. The theorem is not trivial.
6. *Hidden loss of smoothness of the force.* Each f_k is smooth up to T; only the tail of the series limits the regularity. The bounds give a little more than C^{1,ϵ}, but not C²: one more derivative of E_j costs δ_j^{−1}, which is more than H_j^{100}.

## 5. Novelty

Searched on 22 December 2026: arXiv (10 queries on forced, dissipative, supercritical and singular SQG, active scalars, vortex layer cascades; all works of L. Martínez-Zoroa; all 2026 abstracts with SQG and singularity or dissipation), web (4 queries), and the sweeps `sweep2_F.md` and `sweep3_D.md` of this project, which cover the preprint servers Hexagon and Zenodo. **No earlier result with a singularity for SQG itself with force, with or without dissipation, was found.** Nearest works (the text of the first two and of the last one was opened):
- D. Córdoba, Ó. Domínguez, J. Lucas-Manchón, L. Martínez-Zoroa, arXiv:2608.17192 (August 2026): forced generalized SQG with velocity γ ∈ (0,1) derivatives more singular, no dissipation, force in L¹_tH^κ. The authors write that "SQG (that is, γ = 0) is out of the scope of our approach".
- D. Córdoba, L. Martínez-Zoroa, F. Zheng, Arch. Ration. Mech. Anal. 250 (2026), no. 3, 38, DOI 10.1007/s00205-026-02198-0: hypodissipative Navier–Stokes, |∇|^α, α < (22−8√7)/9, force in L¹_tC^{1,ε}∩L^∞_tL². The same type of statement.
- D. Li, J. Rodrigo, Comm. Math. Phys. 286 (2009), 111–124: singularities with supercritical dissipation and no force for "generalized" SQG equations, by radial solutions of constant sign (review in zbMATH; text not accessible). For SQG radial solutions do not move, so this is another equation.
- P. Constantin, A. Tarfulea, V. Vicol, Comm. Math. Phys. 335 (2015), 93–141: forced *critical* SQG on 𝕋² is globally regular for forces in L^∞∩H¹ that do not depend on time.

**Verdict: new as far as I can tell.** The mechanism of one strip is due to [S], the idea of a C^{1,ε} force to Córdoba, Martínez-Zoroa and Zheng. New are: insertion of the strips shortly before they are needed, with N_ϖ strips stretching each new one; the error d_*^{16} for one strip with dissipation; the explicit sum without a fixed point.

## 6. Does Theorem 1 justify "partial" for N164? Opinion

**Yes, but only with the word "force" in the first sentence, in the index and in the short title. The literature status stays STILL OPEN.** Reasons for:
1. It is the same equation in the same range, and the only change is a force that may be arbitrarily small in a class in which the equation has a continuation criterion (9.4). The singularity comes from the dynamics.
2. It restricts the possible answers. For α < α₀ no proof of global regularity can work that survives a small force in C^{1,ϵ}. For α = ½ there are proofs that survive forces (Constantin–Tarfulea–Vicol, forces in L^∞∩H¹ that do not depend on time). So small α really differs from α = ½.
3. The literature treats such theorems as steps towards the problem without force (Euler, Navier–Stokes, generalized SQG).
4. With Lemma R the problem is reduced to finite cascades.

Reasons against, which the sheet must not hide:
1. The question asks about f = 0, and Theorem 1 decides it for no α.
2. The force does exactly what the dissipation forbids without it: it inserts every strip late. The three obstructions in `KILLTESTS.md` are avoided, not overcome.
3. α₀ is not estimated and extremely small.

If "partial" is reserved for answers to a part of the question as posed, then N164 should stay "open" and the theorem should stand on the sheet as a related result. This is a decision for the coordinator; I would choose "partial", in the modest sense used for other sheets.

## 7. Required fixes (all in the sheet text of Section 13)

- **F1 (scope).** The first words must be: "Partial result for the equation with a force; the question itself (no force) stays open for every α."
- **F2 (well-posedness).** "The equation is locally well posed in $C^{1,\epsilon}$ with such forces, so the singularity is not contained in the force" is not proved in the file. Replace it by what 9.4 proves (text below).
- **F3 (number).** "removes only a fraction $H_j^{-1/3}$" should be "at most a fraction $H_j^{-2/5}$", the bound in (7.10).
- **F4 (dependence).** Say in the statement that the proof uses Sections 6–8 of the unrefereed manuscript [S].
- **F5 (credit).** Add arXiv:2608.17192, Li–Rodrigo and Constantin–Tarfulea–Vicol. In "Previous results" of the sheet, "none constructs a singularity" should read "none constructs a singularity for this equation without force".

## 8. Wording that I accept for the sheet

```latex
\textbf{Partial result for the equation with a force; the question itself (no force) stays open for every $\alpha$.}
Write $\Lambda=(-\Delta)^{1/2}$.
\begin{theorem*}
There are $\alpha_0,\epsilon\in(0,\frac14)$ such that for all $\alpha\in(0,\alpha_0)$ and $\kappa>0$ there are $T\in(0,1]$,
$\theta\in C^\infty([0,T)\times\T^2)$ and $f\in C^\infty([0,T)\times\T^2)\cap C([0,T];C^{1,\epsilon}(\T^2))$ with
$\sup_t\|f(t)\|_{C^{1,\epsilon}}\le\kappa$,
\[
\theta_t+u\cdot\nabla\theta+(-\Delta)^{\alpha}\theta=f,\quad u=\nabla^\perp\Lambda^{-1}\theta,\qquad
\int_0^T\|\nabla\theta(t)\|_\infty\,dt=\infty .
\]
Without the bound by $\kappa$ one can take $\theta(0,\cdot)=0$.
\end{theorem*}
\noindent The proof uses the linear and weakly nonlinear theory of one periodic wave in Sections~6--8 of Silvestre's manuscript \cite{Sil26}
(unrefereed; read twice in full by this project). The number $\alpha_0$ is not estimated; the proof gives an extremely small value.

\noindent\emph{Meaning.} As long as $\int\|\nabla\theta\|_\infty dt$ and $\int\|f\|_{C^{1,\epsilon}}dt$ are finite, the norm of $\theta$ in $C^{1,\epsilon}$
stays bounded. So the solution leaves the class $C^{1,\epsilon}$ at the time $T$, while the force stays in it and can be arbitrarily small there. In
particular, for $\alpha<\alpha_0$ a proof of global regularity without force cannot consist of estimates that survive such forces. For
$\alpha=\frac12$ there are proofs that survive forces (Constantin, Tarfulea and Vicol \cite{CTV15}, for forces in $L^\infty\cap H^1$ that do not depend on time).

\noindent\emph{Reduction.} Let $0<\alpha<\frac12$ and $m\ge3$. If every mean-zero $\theta_0\in C^\infty(\T^2)$ has a global smooth solution without force, then
for all $A,T$ the norms $\|\theta(t)\|_{H^m}$, $0\le t\le T$, are bounded uniformly for $\|\theta_0\|_{H^m}\le A$. So for a singularity without force it is enough
to construct, in a fixed ball of $H^3$ and on a fixed time interval, solutions with arbitrarily large gradient. (Standard argument.)
```

The paragraph "Idea of the proof" of the constructor is acceptable with F3. Credit: "The strips and the growing wave are due to Silvestre \cite{Sil26}, the idea of a force of class $C^{1,\varepsilon}$ to C\'ordoba, Mart\'inez-Zoroa and Zheng \cite{CMZ26} (hypodissipative Navier--Stokes). For generalized SQG equations with a more singular velocity and a force, without dissipation, see \cite{CDLM26}. The theorem is new as far as we can tell."

## 9. Numerical evidence (own code)

| File | What | Result |
|---|---|---|
| `exponents.py` | all inequalities of Sections 7, 8 at once, in logarithms, extreme and random R_j | hold at Γ₁ = 10⁷, 10⁹, 10^{10} and at two larger values each |
| `kinematics.py` | (7.4), (7.12); growth of \|v\| for (7.14), L = 30 to 3000 | log-growth between 0.17L and 2.4L, no later loss, L^{11}z between 0.7 and 1.3 |
| `truncation.py` | Lemma 6.1 with tails \|Y\|^{−1−2α}, D = 10 to 80 | errors times D grow linearly in log D, as claimed |
| `spectrum.py` | λ_c, positivity for \|k\| ≥ 2, (7.15), (7.18), (8.2) of [S], front width 0.3 | λ_c = 0.6194; λ_c−λ_f = 9.0μ²; constant in (7.15) ≤ 0.84 for all μ; G(pF)(0) = 0.29 > 0 |
| `wave_pde.py` | full nonlinear equation on the cylinder with dissipation d = 10^{−3}, 10^{−4}, 10^{−5} | 𝖠₂₁ grows as predicted; the relative change caused by d is linear in d (from −10d at s = 10 to −62d at s = 40) |

## 10. Optional remarks

1. *A larger α₀* (idea, not checked). The slowly growing wave is needed in [S], where nothing may be inserted. With a force one could try steady waves that bifurcate from the shear at λ_c: their amplitude does not depend on L, a strip would act during a time CΓ_j/H_j, and α₀ might become moderate.
2. 9.3 for α = 0 is of interest for N169, where the plane with compactly supported data is not settled without force. It could be mentioned there in one sentence.
3. In 9.3 with α > 0 in the plane the force is smooth but not compactly supported, since Λ^{2α}θ is not.
