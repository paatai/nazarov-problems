Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (target separated-bumps, second part; problems N020, N021)

**Version audited:** md5 `3ee03e490d83e73cba629ecc74571124` (141 lines, 01:00 PT, 22 December 2026).
**Audit:** 01:01–02:15 PT (final version), 22 December 2026. No `blind_*` file was opened. Section 3 of the audited file was checked with `constructor_A.md` (Sections 7, 8) and the published sources, not with the blind reconstruction that it also cites.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Proposition 1, Lemma 2, Lemma 3 | **VALID** |
| Theorem A (a), (b), constants linear in 1+I₁, 1+I₂ | **VALID** (conventions M1, M2) |
| Corollary A′ (Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg for all Young functions) | **VALID**; statements compared word by word with the source |
| Theorem B, strong and weak type | **VALID** (convention M1) |
| Theorem C, strong and weak type | **VALID** (convention M1); confirmed by a second, shorter proof (R1) |
| Section 3 (from (T) to T) | **VALID** |
| Section 4 (optimality) | **VALID WITH FIXES** (M3, M4) |
| Section 5 (explanations) | one sentence is false (M5); it is not used in any proof |
| Header ("not in his preprint", "no earlier proof was found") and proposed sheet text | **corrections of credit are necessary** (C1–C6) |

Overall: **VALID WITH FIXES.** No gap was found. All fixes are specified below; no proof changes.

## 2. What was checked

**2.1 Line by line** (every item recomputed)

| Step | Result |
|---|---|
| Principal cubes, (2), (3) | If F′ ⊊ F are in 𝓕, then F is an ancestor of F′ in the tree of principal cubes, so u_{F′} > 2u_F and i(F′) ≥ i(F)+1. (3) follows from i(Q) = i(F)−j. |
| (4), (5) | u_Q^pv(Q) = a_Q^{p−1}u(Q); 2^{−l−1} < a_Q ≤ 1/κ_Q ≤ 2^{−r}. |
| Lemma 2 | u_{F_i} ≤ 2^{−(m−i)}u_{F_m}; the cases N ≤ 1/δ, N > 1/δ; Hölder; v_Q varies by a factor < 4^{p−1} on 𝒞_F; generations by (S). |
| (6), (7) | For fixed j the numbers i(F)−j, F ∋ x, are distinct, so (B) can be used at λ = h(x). It is essential that h does not depend on Q; this is so in all three applications. |
| Classes, two bounds, summation | Partition of S_R. l+1+log P ≤ (l+1)P. Both double series converge for every p > 1. |
| Lemma 3 | (P1)–(P4); bad cubes 4·(1/8); 3/4+7/8−1 = 5/8; identity (9); telescoping (each member of 𝒫 except Q₀ is a part of exactly one member); Q is a part of π(Q) (also if the cube between them is Q₀); b > 0; d(5/8‖b) ≥ ½log(1/(4b)) > ½log 8 > 1. The bound for N does not depend on Q₀. |
| 2.1 of the file (Theorem A) | ⟨Φ(u/λ_Q)⟩ ≤ 1 at the infimum (monotone convergence, left-continuity). λ_Q ∈ [2^{i+r−1},2^{i+r+1}), s/8 < 2^n < s, g(2^n) > 2^{−r−7}, n ≥ −r−5. #{i : h ∈ W(i,r)} = #𝒩_r. |
| 2.2 (Theorem B) | t_r < ∞ since β → ∞; 16/log 2 < 24; dyadic grouping of the t_r; P = C_pα(1)C_α. |
| 2.3 (Theorem C) | Scaling by inf ψ; the integral over the neighbouring dyadic interval nearer to 1. |
| Section 3 | Lerner–Nazarov, Lemma 6.6; Lacey–Sawyer–Uriarte-Tuero, Theorem 1.8 (weak type ⇔ dual testing) and Theorem 1.11 (strong type), both for 1 < p ≤ q < ∞. Lemma 7.1 of `constructor_A.md` is complete. Infinite S: monotone convergence. |

**2.2 The points named in the task**

* *Reduction from Young functions.* Source, (7), (8), Conjectures 1 and 2: bump B on v^{−1/p} with B̄ ∈ B_p, bump A on u^{1/p} with Ā ∈ B_{p′}; the weak type uses (8) only. With (v^{1−p′}, u) in place of (u,v) this is exactly Theorem A with Φ₁(t) = B(t^{1/p′}), Φ₂(t) = A(t^{1/p}). B̄(2s) ≥ sτ if B(τ)/τ < s; layer cake formula: correct. The integral condition gives t/Φ(t) → 0 for every nondecreasing Φ, so the normalization Φ(t) ≥ t is always possible. Lerner's (6.3) is the same statement.
* *N021.* It concerns convex Φ and p = 2 and is settled by the verified first part. The audited file adds only the constants. The answer on that sheet does not change.
* *Measurability.* Φ is monotone, hence Borel; h is measurable with countable range; all sums are finite.
* *Degenerate weights.* If u(Q)v(Q) = 0, the cube contributes nothing. If ‖u‖_{Φ,Q} = ∞ or ρ_Q(u) = ∞ and the supremum is finite, then v = 0 a.e. on Q, so such cubes do not occur in S_R. Where u = 0 no label is needed, because only the measure u dx is used. The values 0 and ∞ of Φ, Φ(0) > 0 and unbounded u are covered. Only the conventions have to be written down (M1).
* *General p.* p enters only through the inequalities of Hölder and Minkowski and the convergence of Σ2^{−(p−1)r} and ∫₀t^{p−2}dt. Nothing is special for p = 2, and p < 2, p > 2 need no separate treatment. The substitution (p,u,v) → (p′,v,u) gives K₂, L₂, and the exponents 1/p, 1/p′, p−1 are consistent. The consistency check with the mixed A_p–A_∞ bound is correct.
* *Optimality.* Formula for ‖u‖_{Φ,I}, the three cases for K₁ and K₂, the lower bound and the duality with the weak norm: correct for normalized Φ.

**2.3 Numerics** (`code_audit_A2/`; own programs; no part of a proof)

* `testing_bounds.py`: random sparse trees of depth ≤ 10, exact worst v (greedy linear program). ∫(Σu_Q1_Q)^pv/(X u(R)) for Theorems A (four Φ, two of them with t/Φ(t) far from monotone), B, C and p = 1.4, 2, 3: at most 6.6, not growing with the depth.
* `long_chains.py`: the same for chains of up to 400 generations: at most 7.7, bounded. (I₁ is taken up to T = max u/λ_Q. This is legitimate, since Φ may be replaced by ∞ beyond T; for p = 1.4 and two of the Φ the full integral diverges.)
* `label_sets.py`: 8661 random pairs of step functions Φ and u, also with values 0 and ∞ of Φ: mass outside W at most 0.053 (allowed 0.125); (B) and (C) hold.
* `lemma3_entropy.py`: nested crossing cubes (two generations): relative entropy of the good cubes ≥ 2.3 (> 1 needed), Carleson sums ≤ 0.32 of the bound.
* `optimality.py`: K₁, K₂ within the stated bounds; ∫|Hu|^pv/(1+I_m) between 0.1 and 0.4 for m ≤ 40. `corollary_reduction.py`: the inequality of Corollary A′. `fractional_counterexample.py`: R2.
* The author's programs reproduce `code_A2/results.txt` exactly. But in all recorded runs no two crossing cubes are nested (Carleson constant 1.00), so they do not test the entropy step.

## 3. Required fixes: mathematics and conventions

**M1 (Section 0).** Add: *"In all suprema the cubes with u(Q)v(Q) = 0 are omitted. ρ_Q(u) = ∞ is possible; then ρ_Qα(ρ_Q) = ∞."* (ρ_Q and ψ(u_Q) are not defined for u(Q) = 0. tα(t) → ∞, because C_α < ∞.)

**M2 (2.1).** After the passage to the left-continuous version one has Φ(t) ≥ t only for t > 1 (example: Φ = 0 on [0,1), Φ(t) = t for t ≥ 1). Write "g ≤ 1 on (1,∞)". Nothing else changes: s ≤ 1+Φ(s) is trivial for s ≤ 1.

**M3 (Section 4, "after normalization").** A dilation is not enough for Φ(1) = 1 together with Φ(t) ≥ t. Write: *"Choose c with 0 < Φ(c) < ∞ and replace Φ(t) by max{Φ(ct)/Φ(c), t}. If Φ(t)/t^θ is nondecreasing, the new function has the properties used here, ‖·‖_{Φ,Q} is at most C(Φ) times the new functional, and the new integral is infinite if I₁ = ∞."* Proof: ⟨Φ(u/μ)⟩ ≤ A implies ‖u‖_{Φ,Q} ≤ max(A,1)^{1/θ}μ. Let Ψ(t) = Φ(ct)/Φ(c). If Ψ(t) ≥ ηt on [1,∞), the two integrals are comparable. If Ψ(t_k) = η_kt_k, t_k → ∞, η_k → 0, then θ < 1 and Ψ(t) ≤ t on [η_k^{1/(1−θ)}t_k, t_k], where the new integrand is 1/t.

**M4 (Section 4).** Say that the example is for n = 1 and the Hilbert transform, and that "I₁ < ∞ is necessary" means: necessary for a bound that depends only on K₁ and K₂.

**M5 (Section 5).** "κ can fall and rise again along nested cubes that carry the same mass. But for this the mass must change its heights" is false. For u = H1_E and Φ constant on long intervals, κ_Q = 2y/Φ^{−1}(y), y = |Q|/|E|, falls and rises along nested cubes Q ⊃ E, with one height only. Correct: *"What matters is κ at a fixed level relative to the principal cube. W(i,r) depends only on i and r. So the label must have different distributions on a crossing cube Q and on π(Q), and this gives a fixed amount of information about the label."*

## 4. Required fixes: credit

**C1 (Conjecture 2, Theorem A(b)).** Pavlov does not state a weak type result, but his Theorem 1.2 is a one-sided testing inequality. Applied to (w,σ,p′,A) it is the dual testing condition; with Theorem 1.8 of Lacey–Sawyer–Uriarte-Tuero this gives Conjecture 2 for all Young functions. The sheet N020 says this under "What remains open"; the header of the audited file and the paragraph "Credit" of the sheet must agree with it.

**C2 (general Φ).** Pavlov's proof covers nondecreasing Φ after changes of constants. He uses convexity only in the normalization (his 2.1), in Lemma 2.1 (which proves I₁ < ∞) and in (8), where monotonicity gives 2^h in place of 2^{h/p}. His G is I₁/log 2.

**C3 (Theorem B): an earlier special case was missed.** X. Cen, arXiv:2611.22097v1 (17 November 2026, unrefereed; automated assistance disclosed by the author), **Lemma 2.3**: for all 1 < p < ∞, if 1 ≤ ρ ≤ H and u_Q^{p−1}v_Qρ_Q ≤ B, then ∫_R(Σu_Q1_Q)^pv ≤ C_pB(1+log H)u(R). This is the testing inequality of Theorem B for α constant on [1,H]. His proof uses the hypotheses only on the selected cubes and at the root. So one can apply it to the cubes with 2^{2^k} ≤ ρ_Q < 2^{2^{k+1}} and sum with Minkowski's inequality: this gives Theorem B for, e.g., α(t) = (1+log t)^{1+ε}, but not for all α with C_α < ∞. To be cited as well: Zhou, Section 8 ("not restricted to entropy bumps or to the exponent 2"; for p ≠ 2 he outlines Orlicz bumps only); Treil–Volberg, Theorem 2.6 (p = 2, α²); Lacey–Spencer, Theorem 1.6 (all p, ∫α^{−1/p}dt/t < ∞; they say that it is not known whether this is sharp; Theorem B shows that it is not).

**C4 (Theorem C).** Rahm states Conjecture 2.1 in the setting of his paper, fractional sparse operators T_{α,S} with 0 ≤ α < d. Theorem C is the case α = 0. For 0 < α < d the conjecture is false (R2). Lerner's (6.4) is quoted correctly; inf ψ > 0 is not written there, but it is necessary (constant u).

**C5 (Section 4).** The example is that of Treil–Volberg, Section 9 (p = 2) and Remark 9.2 (all 1 < p < ∞): u = 1_{[−1,1]}, v(x) = ψ(1/|x|)^{−(p−1)} for |x| ≥ 1, ψ the fundamental function. If v is restricted to |x| ≤ 2^m, one gets the quantitative form of Section 4. This must be cited. Not in their text: the quantitative form, and Φ that are not equivalent to convex functions.

**C6 (header).** Replace the last sentence of the credit box by: *"The example of Section 4 is due to Treil and Volberg. For Theorem B with p ≠ 2 and all α with C_α < ∞, and for Theorem C, no earlier proof was found."*

## 5. Remarks of the auditor (mine; not needed for the claims)

**R1. Short proof of the testing inequality of Theorem C.** Let inf ψ = 1, L₁ = 1, m_i = sup_{[2^i,2^{i+1})}1/ψ; Σm_i ≤ CD_ψ as in 2.3 of the file. If π(Q) = F and j(Q) = j, then u_Q^{p−1}v_Q ≤ m_{i(F)−j}. Let 𝒞_{j,s}, s ≥ 0, be the class of the cubes with j(Q) = j and 2^{−s−1}m_{i(F)−j} < u_Q^{p−1}v_Q ≤ 2^{−s}m_{i(F)−j}. The proof of Lemma 2 applies to it, and E(𝒞_{j,s}) ≤ 2^{−s}Σ_Fm_{i(F)−j}2^{1−j}u(F) ≤ 2^{1−s−j}(Σ_im_i)u(R), because the numbers i(F), F ∋ x, are distinct. Sum the p-th roots over j ≥ −1 and s ≥ 0. ∎ No labels and no entropy are needed. The proof works for sparse operators and locally finite measures.

**R2. For 0 < α < d and p = q, Rahm's Conjecture 2.1 is false.** Let q = min(p,p′), 0 < δ < q−1, ε(t) = (1+|log₂t|)^{1+δ}, s = (1+δ)/q < 1. Take β = 2^b with β^α ≥ 8 and β^{d−α} ≥ 2, X_k = β^{(d−α)k}(k+1)^s, and integers c_k = ⌈X_k/∏_{i<k}c_i⌉, k ≥ 1. Then ∏_{i≤k}c_i ∈ [X_k,2X_k] and c_k ≤ β^d/2. Start with the unit cube; in every retained cube of side β^{−k+1} keep exactly c_k subcubes of side β^{−k}; let w be the normalized indicator of the union after N steps. For a retained cube of generation k, |Q|^{α/d}⟨w⟩_Q ∈ [½(k+1)^{−s},(k+1)^{−s}] and |log₂⟨w⟩_Q| ≤ C(k+1). For the other cubes one has the same upper bounds, since t(1+|log₂t|)^c is almost increasing. So for μ = ν = w both characteristics of the conjecture are bounded uniformly in N. The retained cubes form a sparse family S, and T_{α,S}w ≥ ½Σ_{k≤N}(k+1)^{−s} → ∞ on the support of w. ∎ (For Orlicz bumps the analogous failure is announced in Z. He, *Failure of separated critical log–loglog bumps for fractional potentials*, Zenodo, 4 December 2026, DOI 10.5281/zenodo.24804996, unrefereed; I read only the abstract.)

**R3.** Theorem B also holds with ⟨M(u1_Q)⟩_Q/u_Q in place of ρ_Q, although tα(t) need not be doubling: if ρ_Q ≤ cρ*_Q, use tα̃(t) = β(max(1,t/c)) with β(t) = tα(t); then C_{α̃} ≤ cC_α.

**R4.** With α constant on [1,H] Theorem B gives the upper bound of Cen's Theorem 1.2. According to his Theorem 1.1 and Corollary 1.3 (not checked by me) the logarithmic exponent max(1/p,1/p′) in it is optimal. So the power of C_α in Theorem B is right.

## 6. Novelty

* Theorem A(a) for Young functions, with the linear constant: **known** (Pavlov, 20 December 2026). Theorem A(b) for Young functions: **follows directly** from his Theorem 1.2. General Φ: **new only in form**. The proof is organized differently and is shorter.
* Section 4: **known example** (Treil–Volberg); the quantitative form follows from it by truncation.
* Theorem B: p = 2 Zhou; all p with α constant on [1,H]: Cen. **All α with C_α < ∞ for p ≠ 2, and the weak type: new as far as I can tell**, but close to these two papers.
* Theorem C (Lerner's conjecture (6.4)): **new as far as I can tell.** Lerner (2022) has the cubes with u_Q ≥ 1, if ψ(t) ≤ Ce^{√t}, and an additional factor for u_Q < 1. The proof is short (R1).

*Searches, 22 December 2026:* arXiv (about 20 queries: separated bump, entropy bump, one-supremum, Orlicz bump, two-weight sparse; all hits of 2024–2026 by title), citations of Lerner 2022, Rahm 2023 and Lacey–Spencer 2015 in a citation index, Zenodo and DataCite by title and description, web. OpenAlex was not available. *Read:* Pavlov (complete); Cen (Sections 1, 2, 3.3); Zhou (Sections 1, 2, 8); Treil–Volberg (Sections 1, 2, 9); Lerner 2022; Lacey–Spencer; Rahm–Spencer; Rahm; Cruz-Uribe–Reznikov–Volberg and Wu (introductions).

## 7. Wording that I accept for the sheet N020

```latex
\emph{Extensions} (\texttt{constructor\_A2.md}).
\begin{itemize}
\item \emph{All growth functions, and the constants.} Let $\Phi_1,\Phi_2\colon[0,\infty)\to[0,\infty]$ be nondecreasing with \eqref{eq:I} and $\Phi_i(t)\ge t$ for $t\ge1$, let $\|u\|_{L^{\Phi_i}_Q}=\inf\{\lambda>0\colon\langle\Phi_i(u/\lambda)\rangle_Q\le1\}$ as before (now this need not be a norm), and let $I_1$, $I_2$ be the integrals in \eqref{eq:I}, taken over $(1,\infty)$. Then \textup{(a)} and \textup{(b)} hold with the bounds $C\bigl(((1+I_1)K_1)^{1/p}+((1+I_2)K_2)^{1/p'}\bigr)$ and $C((1+I_2)K_2)^{p-1}$, $C=C(n,p,T)$. In particular, Conjectures~1 and~2 of \cite{CURV} are true for all Young functions. For Young functions \textup{(a)}, with the same dependence on the integrals, is due to Pavlov \cite[Theorems~1.1 and~1.2]{Pa}, and \textup{(b)} also follows from \cite[Theorem~1.2]{Pa} and \cite[Theorem~1.8]{LSUT}. The order of the factors $1+I_i$ cannot be improved; this follows from the example of Treil and Volberg \cite[Section~9]{TV}.
\item \emph{Entropy bumps.} Let $\rho_Q(u)=1+u(Q)^{-1}\int_Qu\log^+(u/\langle u\rangle_Q)$, let $t\alpha(t)$ be nondecreasing and $\int_1^\infty\frac{dt}{t\alpha(t)}<\infty$. If $\sup_Q\langle u\rangle_Q^{p-1}\langle v\rangle_Q\,\rho_Q(u)\alpha(\rho_Q(u))<\infty$ and $\sup_Q\langle v\rangle_Q^{p'-1}\langle u\rangle_Q\,\rho_Q(v)\alpha(\rho_Q(v))<\infty$, then the strong type $(p,p)$ inequality holds, $1<p<\infty$; the second condition alone gives the weak type $(p,p)$ inequality. For $p=2$ the strong type is due to Zhou \cite[Theorem~2.6]{Zh}. For all $p$ and $\alpha$ constant on a bounded range the testing inequality is due to Cen \cite[Lemma~2.3]{Ce}. Before, the stronger condition $\int_1^\infty\alpha(t)^{-1/p}\frac{dt}t<\infty$ (and the same with $p'$) was needed \cite[Theorem~1.6]{LS}.
\item \emph{Bumps that depend on the averages.} Let $\psi$ be nonincreasing on $(0,1)$ and nondecreasing on $(1,\infty)$, $\inf\psi>0$, $\int_0^\infty\frac{dt}{t\psi(t)}<\infty$. The same is true for the conditions $\sup_Q\langle u\rangle_Q^{p-1}\langle v\rangle_Q\psi(\langle u\rangle_Q)<\infty$ and $\sup_Q\langle v\rangle_Q^{p'-1}\langle u\rangle_Q\psi(\langle v\rangle_Q)<\infty$. This proves a conjecture of Lerner \cite[(6.4)]{Le22}; it is the case $\alpha=0$ of \cite[Conjecture~2.1]{Ra}.
\end{itemize}
```

The key Ce is already in the bibliography of the sheet. Ra must be added: R. Rahm, *Off-diagonal two weight bumps for fractional sparse operators*, Anal. Math. 49 (2023), 253–259, arXiv:2101.02123.

Not accepted: "new" for Conjectures 1 and 2 or for the example of Section 4; "Rahm's Conjecture 2.1" without "α = 0"; "no earlier proof was found" for Theorem B without Zhou and Cen.

## 8. The same corrections elsewhere (for the recorder; I changed nothing)

* `problem.tex` of N020, paragraph "Credit": "New, as far as we can tell: part (b) in this generality" contradicts the remark under "What remains open". Proposed: "Part (b) is not stated in these papers; it also follows from \cite[Theorem~1.2]{Pa} and \cite[Theorem~1.8]{LSUT}. New, as far as we can tell, is the proof below."
* `problem.tex` of N021, paragraph "Credit": "New, as far as we can tell: (b) for all Φ with (4)": the same correction (p = 2).
* `AUDIT.md`, "Known and new", third item, and (2), (4) in "Extension": the same (C1, C4, C5).
* `paper/separated-bumps/main.tex` (md5 `b8968efc1a730bcd394b9ee5cbadf7c6`; read only in parts, not audited). After Theorem 1.5 (entropy bumps): Cen is not cited. After Theorem 1.6: "the theorem for sparse operators by Rahm" only for α = 0. "What is new": Theorem 1.1(b) for Young functions follows from Pavlov's Theorem 1.2; the optimality is new only in its quantitative form; Theorem 1.5(a) has Cen's special case. Treil–Volberg, Section 9 and Remark 9.2, are cited there correctly.
