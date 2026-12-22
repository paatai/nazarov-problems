Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (target separated-bumps, second part)

**Version audited:** md5 `3ee03e490d83e73cba629ecc74571124` (141 lines, 01:00 PT, 22 December 2026).
**Audit:** 01:01–01:45 PT, 22 December 2026. No `blind_*` file was opened. The sparse reduction (Section 3 of the file) was checked in `constructor_A.md`, Sections 7 and 8, and in the sources; the blind reconstruction cited there was not used.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Proposition 1, Lemma 2, Lemma 3 | **VALID** |
| Theorem A (a), (b), linear constants | **VALID** (conventions M1, M2) |
| Corollary A′ (Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg, all Young functions) | **VALID**; the statements agree word by word with the source |
| Theorem B (a), weak type | **VALID** (convention M1) |
| Theorem C (a), weak type | **VALID** (convention M1); confirmed by a second, shorter proof (Section 5, R1) |
| Section 4, optimality of 1+I₁, 1+I₂ | **VALID WITH FIXES** (M3, M4: normalization, n = 1) |
| Section 5 (explanations) | one sentence is false (M5); it is not used |
| Header, "not in his preprint / no earlier proof was found"; proposed sheet text | **needs corrections of credit** (C1–C6) |

No gap was found. All fixes are fully specified below, and no proof changes.

## 2. What was checked

| Step | Check |
|---|---|
| Principal cubes, (2), (3) | u_Q ≤ 2u_{π(Q)}. If F′ ⊊ F are in 𝓕, then F is an ancestor of F′ in the tree (compare the two chains from the top), so u_{F′} > 2u_F and i(F′) ≥ i(F)+1. (3) from the definition of i. |
| (4), (5) | u_Q^pv(Q) = a_Q^{p−1}u(Q). 2^{−l−1} < a_Q ≤ 1/κ_Q ≤ 2^{−r}. κ_Q < ∞, because u(Q)v(Q) > 0. |
| Lemma 2 | u_{F_i} ≤ 2^{−(m−i)}u_{F_m}; two cases N ≤ 1/δ, N > 1/δ; Hölder; v_Q varies by a factor < 4^{p−1}; generations by (S). |
| (6), (7) | For fixed j the numbers i(F)−j, F ∋ x, are distinct, so (B) applies at λ = h(x). F is (0,r(F))-rich by (A). |
| Classes, both bounds, summation | Partition of S_R. Regular: 2^{1−j} from disjoint maximal cubes. l+1+log P ≤ (l+1)P for P ≥ 1. Both double series converge for 1 < p < ∞. |
| Lemma 3 | (P2) uses r(Q) ≤ l < r_*(F,j) and i(Q) = i(F)−j. (P4). Bad cubes: factor 4·(1/8). 3/4+7/8−1 = 5/8. Identity (9). Telescoping: every member of 𝒫 except Q₀ is a part of exactly one P. Q is a part of π(Q): a member of 𝒫 strictly between is neither in 𝓕 nor in 𝒢. d(5/8‖b) ≥ ½log 8 > 1 for b < 1/32; b > 0 since Q ⊂ F. The bound for N is uniform in Q₀. |
| 2.1 (Theorem A) | Left-continuous version has the same functional; ⟨Φ(u/λ_Q)⟩ ≤ 1 at the infimum by monotone convergence. λ_Q ∈ [2^{i+r−1},2^{i+r+1}), s/8 < 2^n < s, g(2^n) > 2^{−r−7}, n ≥ −r−5. #{i: h ∈ W(i,r)} = #𝒩_r. Values 0 and ∞ of Φ, Φ(0) > 0, unbounded u are covered. |
| 2.2 (Theorem B) | t_r < ∞ because β → ∞; 16/log 2 < 24; grouping of the r by dyadic t_r; P = C_pα(1)C_α. |
| 2.3 (Theorem C) | Scaling ψ → ψ/inf ψ; for fixed i the sum over r is ≤ C_pm_i; m_i against the integral over the neighbouring interval nearer to 1. |
| Homogeneity and duality | (p,u,v) → (p′,v,u) gives K₂, L₂; exponents 1/p, 1/p′, p−1 are consistent. |
| Section 3 | Lerner–Nazarov, Lemma 6.6 (arXiv numbering): correct. Lacey–Sawyer–Uriarte-Tuero, Theorem 1.8 (1.9), weak type ⇔ dual testing, and Theorem 1.11 (1.12), both for 1 < p ≤ q < ∞: correct. The direct proof in `constructor_A.md`, Lemma 7.1, is complete. |
| Corollary A′ | Source, (7), (8), Conjectures 1, 2: bump B on v^{−1/p} with B̄ ∈ B_p, bump A on u^{1/p} with Ā ∈ B_{p′}; the weak type uses (8) only. Substitution σ = v^{1−p′} correct. B̄(2s) ≥ sτ if b(τ) < s; layer cake formula. Finite I implies t/Φ(t) → 0 for every nondecreasing Φ. |
| Section 4 | Formula for ‖u‖_{Φ,I}; three cases for K₁ and K₂; lower bound; duality with the weak norm. |
| Consistency check | Gives the mixed A_p–A_∞ bound; correct. |

**Numerics** (`code_audit_A2/`, own programs, no part of a proof). (1) `testing_bounds.py`: random abstract sparse families of depth up to 10, exact worst v by a greedy linear program; ∫(Σu_Q1_Q)^pv/(X u(R)) stays bounded in the depth for Theorems A (four Φ, two of them with t/Φ(t) far from monotone), B and C, p = 1.4, 2, 3; largest value 6.6. (2) `label_sets.py`: 8661 random step functions Φ, u, with values 0 and ∞ of Φ: mass outside W at most 0.053 (allowed 0.125); (B), (C) hold. (3) `lemma3_entropy.py`: towers with many crossing cubes: relative entropy of good cubes ≥ 2.3, Carleson sums at most 0.32 of the bound. (4) `optimality.py`: K₁, K₂ within the stated bounds, ∫|Hu|^pv/(1+I_m) between 0.1 and 0.4 for m ≤ 40. (5) `corollary_reduction.py`.

## 3. Required fixes: mathematics and conventions

**M1.** Add to Section 0: *"In all suprema the cubes with u(Q)v(Q) = 0 are omitted. In Theorem B, ρ_Q(u) = ∞ is possible; then ρ_Qα(ρ_Q) = ∞."* (ρ_Q and ψ(u_Q) are not defined for u(Q) = 0; tα(t) → ∞ because C_α < ∞.)
**M2 (2.1, first lines).** The left-continuous version of Φ satisfies Φ(t) ≥ t only for t > 1 (example: Φ = 0 on [0,1), Φ(t) = t for t ≥ 1). Write "g ≤ 1 on (1,∞)". Nothing else changes: s ≤ 1+Φ(s) is trivial for s ≤ 1, and g is used at 2^n with n ≥ 1 and in the integral.
**M3 (Section 4, normalization).** For the functions Φ₁(t) = B(t^{1/p′}) of Corollary A′ a dilation is not enough to get Φ(1) = 1 and Φ(t) ≥ t for t ≥ 1. Write: *"Replace Φ by Φ(ct)/Φ(c), where c is a minimum point of Φ(t)/t on [1,∞). Since Φ(t)/t^θ is nondecreasing, this changes ‖·‖_{Φ,Q} and I only by factors that depend on Φ."*
**M4 (Section 4).** Say that the example is for n = 1 and that "I₁ < ∞ is necessary" means: necessary for a bound that depends only on K₁, K₂.
**M5 (Section 5).** "κ can fall and rise again along nested cubes that carry the same mass. But for this the mass must change its heights" is false. If u = H1_E and Φ is constant on long intervals, then κ_Q = 2y/Φ^{−1}(y), y = |Q|/|E|, oscillates along nested cubes Q ⊃ E, with one height only. Correct: *"What matters is κ at a fixed level relative to the principal cube. W(i,r) depends only on i and r; so a crossing cube Q and π(Q) must have different distributions of the label, and this costs a fixed amount of information."*

## 4. Required fixes: credit and literature

**C1 (Theorem A(b), Conjecture 2).** It is true that Pavlov does not state a weak type result. But his Theorem 1.2 is a one-sided testing inequality. Applied to (w,σ,p′,A) it is the dual testing condition, and with Theorem 1.8 of Lacey–Sawyer–Uriarte-Tuero it gives Conjecture 2 for all Young functions at once. The sheet N020 already says so; the header of the audited file must say it too.
**C2 (general growth functions).** His proof also covers them after changes of constants: convexity is used only in the normalization (his 2.1), in Lemma 2.1 (which proves I₁ < ∞) and in (8), where for nondecreasing Φ one has γ(2^{L−h}) ≤ 2^hγ(2^L). His G is I₁/log 2. So Theorem A is new only in form; new are the shorter proof and the remarks on optimality.
**C3 (Theorem B): an earlier special case was missed.** X. Cen, arXiv:2611.22097v1 (17 November 2026, unrefereed; automated assistance disclosed by the author), **Lemma 2.3**: for all 1 < p < ∞, if 1 ≤ ρ ≤ H and u_Q^{p−1}v_Qρ_Q ≤ B, then ∫_R(Σu_Q1_Q)^pv ≤ C_pB(1+log H)u(R). This is the testing inequality of Theorem B for α constant on [1,H]. By Minkowski's inequality it also gives Theorem B for, e.g., α(t) = (1+log t)^{1+ε}, but not for every α with C_α < ∞. Zhou writes in Section 8 that his method is not restricted to p = 2. To be cited as well: Treil–Volberg, Theorem 2.6 (p = 2, α²), and Lacey–Spencer, Theorem 1.6 (all p, under ∫α^{−1/p}dt/t < ∞, with the remark that it is not known whether this is sharp; Theorem B shows that it is not).
**C4 (Theorem C).** Rahm states Conjecture 2.1 for the operators of his paper, fractional sparse operators with 0 ≤ α < d. Theorem C is the case α = 0. For 0 < α < d the conjecture is false (R2). Lerner's (6.4) is quoted correctly; inf ψ > 0 is implicit there and necessary (test u constant).
**C5 (Section 4).** The example is that of Treil–Volberg, Section 9 (u = 1_{[−1,1]}, v = 1/ψ(1/|x|), p = 2), in a truncated form and for all p; it must be cited. Their Remark 9.1 is the analogue for entropy bumps.
**C6 (header).** Replace the last sentence of the credit box by: *"For the optimality in the form of Section 4, for Theorem B with p ≠ 2 and all α with C_α < ∞, and for Theorem C no earlier proof was found."*

## 5. Remarks of the auditor (mine; one check each; not needed for the claims)

**R1. Short proof of the testing inequality of Theorem C.** Let inf ψ = 1, L₁ = 1, m_i = sup_{[2^i,2^{i+1})}1/ψ; Σm_i ≤ CD_ψ as in 2.3. If π(Q) = F and j(Q) = j, then u_Q^{p−1}v_Q ≤ m_{i(F)−j}. Let 𝒞_{j,s} be the class given by j(Q) = j and 2^{−s−1}m_{i(F)−j} < u_Q^{p−1}v_Q ≤ 2^{−s}m_{i(F)−j}, s ≥ 0. The proof of Lemma 2 applies, and E(𝒞_{j,s}) ≤ 2^{−s}Σ_Fm_{i(F)−j}2^{1−j}u(F) ≤ 2^{1−s−j}(Σ_im_i)u(R), since the numbers i(F), F ∋ x, are distinct. Sum the p-th roots over j ≥ −1, s ≥ 0. ∎ (No labels, no entropy. The proof works for locally finite measures u, v and sparse operators.)

**R2. For 0 < α < d, p = q, Rahm's Conjecture 2.1 is false.** Let q = min(p,p′), 0 < δ < q−1, ε(t) = (1+|log₂t|)^{1+δ}, s = (1+δ)/q < 1. Take β = 2^b with β^α ≥ 8, X_k = β^{(d−α)k}(k+1)^s, and integers c_k = ⌈X_k/∏_{i<k}c_i⌉; then ∏_{i≤k}c_i ∈ [X_k,2X_k] and c_k ≤ β^d/2. Start with the unit cube, keep in every retained cube of side β^{−k+1} exactly c_k subcubes of side β^{−k}, and let w be the normalized indicator of the union after N steps. For a retained cube of generation k, |Q|^{α/d}⟨w⟩_Q ∈ [½(k+1)^{−s},(k+1)^{−s}] and |log₂⟨w⟩_Q| ≤ C(k+1); other cubes are compared with these. So with μ = ν = w both characteristics are bounded uniformly in N. The retained cubes are a sparse family S, and T_{α,S}w ≥ ½Σ_{k≤N}(k+1)^{−s} → ∞ on the support of w. ∎ (Checked numerically, `fractional_counterexample.py`. For α = 0 this is impossible: averages double along principal cubes. For Orlicz bumps the analogous failure is in Z. He, *Failure of separated critical log–loglog bumps for fractional potentials*, Zenodo, 4 December 2026, DOI 10.5281/zenodo.24804996, unrefereed; I read only the abstract.)

**R3.** Theorem B holds with ⟨M(u1_Q)⟩_Q/u_Q in place of ρ_Q, although tα(t) need not be doubling: if ρ_Q ≤ cρ*_Q, use the function tα̃(t) = max(1,t/c)·α(max(1,t/c)), for which C_{α̃} ≤ cC_α.
**R4.** The power of C_α in Theorem B is right: with α constant on [1,H] it gives the upper bound of Cen's Theorem 1.2, whose logarithmic exponent max(1/p,1/p′) is optimal by his Theorem 1.1.

## 6. Novelty

* Theorem A(a) for Young functions, with a linear constant: **known** (Pavlov, 20 December 2026). (b) for Young functions: **follows directly** from his Theorem 1.2. General Φ: his proof with other constants. The proof here is different in its organization and shorter.
* Section 4: a quantitative form of a known example; **new in this form** as far as I can tell.
* Theorem B: p = 2 Zhou; p ≠ 2, α constant on [1,H]: Cen. **Full range of α for p ≠ 2, and the weak type: new as far as I can tell**, but close to these two papers.
* Theorem C (Lerner's conjecture (6.4)): **new as far as I can tell**. Lerner (2022) has u_Q ≥ 1 with ψ(t) ≤ Ce^{√t}, and an additional factor for u_Q < 1. The proof is short (R1).

*Searches* (22 December 2026): arXiv API (bump, entropy bump, two-weight, sparse, one-supremum, Orlicz bump; all hits 2024–2026 by title), Semantic Scholar citations of Lerner 2022, Rahm 2023, Lacey–Spencer 2015, Zenodo and DataCite by title and description, web. OpenAlex was not available. *Read:* Cruz-Uribe–Reznikov–Volberg (introduction), Lerner 2022, Lacey–Spencer, Rahm–Spencer 2018, Rahm 2023, Pavlov (complete), Zhou (introduction, Section 8), Cen (introduction, Sections 2.2, 3.3), Treil–Volberg (Sections 1, 2, 9), Wu (introduction).

## 7. Wording that I accept for the sheet N020

```latex
\emph{Extensions} (\texttt{constructor\_A2.md}). Let $\Phi_1,\Phi_2\colon[0,\infty)\to[0,\infty]$ be nondecreasing with $\Phi_i(t)\ge t$ for $t\ge1$, and let $I_1$, $I_2$ be the integrals in \eqref{eq:I}, taken from $1$ to $\infty$. Then (a) and (b) hold with the bounds $C\bigl(((1+I_1)K_1)^{1/p}+((1+I_2)K_2)^{1/p'}\bigr)$ and $C((1+I_2)K_2)^{p-1}$, $C=C(n,p,T)$. So Conjectures~1 and~2 of \cite{CURV} are true for all Young functions. Conjecture~1, with the same dependence on the integral, is due to Pavlov \cite[Theorems~1.1 and~1.2]{Pa}; Conjecture~2 also follows from \cite[Theorem~1.2]{Pa} and \cite[Theorem~1.8]{LSUT}. The order of the factors $1+I_i$ cannot be improved (a truncated form of the example in \cite[Section~9]{TV}, $n=1$).

The same method gives: (i) separated entropy bumps with the first power of the penalty suffice for all $1<p<\infty$ (for $p=2$ this is \cite[Theorem~2.6]{Zh}; for all $p$ and penalties that are constant on a bounded range see \cite[Lemma~2.3]{Ce}; under a stronger integrability condition \cite[Theorem~1.6]{LS}); (ii) the conjecture of Lerner \cite[(6.4)]{Le22} on the bumps $\psi(\langle u\rangle_Q)$ is true.
```

Not accepted: "new" for Conjectures 1 and 2; "Rahm's Conjecture 2.1" without "for α = 0"; "no earlier proof was found" for Theorem B without Cen.

**Also to be corrected elsewhere (not by me):** `paper/separated-bumps/main.tex` (md5 b8968efc…): Theorem on entropy bumps, paragraph after it (Cen is not cited); "the theorem for sparse operators by Rahm [Conjecture 2.1]" (add α = 0); the list "What is new" (C1–C3).
