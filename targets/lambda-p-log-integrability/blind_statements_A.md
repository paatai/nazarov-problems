Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `lambda-p-log-integrability`, problem N127)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N127-*/problem.tex`, `problems/N129-*/problem.tex` (for the exact statement of Nazarov's form of Turán's lemma), `problems/N132-*/problem.tex`;
- the literature: Rudin, *Trigonometric series with gaps* (1960); Hare, Pacific J. Math. 131 (1988); Miheev, Anal. Math. 9 (1983); Astashkin, J. Funct. Anal. 266 (2014); Bourgain, Acta Math. 162 (1989);
  Fournier, Colloq. Math. 51 (1987); and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/lambda-p-log-integrability/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/lambda-p-log-integrability/blind_reconstruction_A.md` and code in `targets/lambda-p-log-integrability/code_blind_A/`.

## Setting
𝕋 = ℝ/2πℤ with normalized Lebesgue measure μ. For Λ ⊂ ℤ, L²_Λ is the space of f ∈ L²(𝕋) with spectrum in Λ. For p > 2 let
λ_p(Λ) = sup{‖f‖_p/‖f‖_2 : 0 ≠ f ∈ L²_Λ} and K_p(Λ) = sup{∫log^{(p−2)/2}(1 + 1/|f|)dμ : f ∈ L²_Λ, ‖f‖_2 = 1}. On the sheet, (b)_p is λ_p(Λ) < ∞ and (c)_p is K_p(Λ) < ∞.
Λ is a Λ(2)-set (Rudin) if ‖f‖_2 ≤ C‖f‖_1 on L²_Λ. A Hilbert cube of dimension k is a set {a + Σ_iε_id_i : ε ∈ {0,1}^k} with nonzero integers d_i (the sums may coincide).

## Claims
**C1 (gluing finite sets).** Let F_1, F_2, … be finite nonempty subsets of ℤ. There are integers n_j ≥ 1 and m_j, not depending on p, such that the sets Λ_j = m_j + n_jF_j are pairwise disjoint and
Λ = ⋃_jΛ_j satisfies, for every p > 2: sup_jλ_p(F_j) ≤ λ_p(Λ) ≤ C_p sup_jλ_p(F_j), and sup_jK_p(F_j) ≤ K_p(Λ) ≤ C_p(1 + sup_jK_p(F_j)), with C_p depending only on p.

**C2 (finite form of the conjecture).** Let p, q > 2. (a) "(b)_p ⇒ (c)_q for every Λ ⊂ ℤ" holds if and only if sup{K_q(F) : F ⊂ ℤ finite, λ_p(F) ≤ C} < ∞ for every C < ∞. (b) "(c)_p ⇒ (b)_q for every
Λ ⊂ ℤ" holds if and only if sup{λ_q(F) : F ⊂ ℤ finite, K_p(F) ≤ C} < ∞ for every C < ∞.

**C3 (direction (ii) and the Λ(2)-set problem).** Let p > 2 and K_p(Λ) < ∞. (a) Λ is a Λ(2)-set: ‖f‖_2 ≤ 2(exp((2K_p(Λ))^{2/(p−2)}) − 1)‖f‖_1 on L²_Λ. (b) Hence a set with (c)_p that is not a Λ(q)-set for any
q > 2 would be a Λ(2)-set that is not Λ(q) for any q > 2. (c) If every Λ(2)-set of integers is a Λ(q)-set for some q > 2, then for every p > 2 and C < ∞ there are q > 2 and C' < ∞ with λ_q(Λ) ≤ C' for
every Λ ⊂ ℤ with K_p(Λ) ≤ C.

**C4 (arithmetic necessary conditions).** Let p > 2. (a) |Λ ∩ P| ≤ 1 + 2(πe²K_p(Λ)|P|)^{2/p} for every finite arithmetic progression P. (b) Every Hilbert cube contained in Λ has dimension at most
(2/log 2)(8K_p(Λ))^{2/(p−2)}. (The values of the absolute constants do not matter.)

**C5 (general orthonormal systems).** There is an orthonormal sequence (ψ_k) on a probability space such that sup{𝔼log^s(1 + 1/|f|) : f in the closed span, ‖f‖_2 = 1} < ∞ for every s > 0, while
sup_k‖ψ_k‖_q = ∞ for every q > 2.

**C6 (a test family).** For finite F ⊂ ℤ^r define λ_p(F), K_p(F) with functions on 𝕋^r. Let log_4(8/3) < α < 1, δ = 2^{−(1−α)r}, and let F_r ⊂ {0,1}^r contain each point independently with probability δ. With probability
tending to 1 as r → ∞: λ_4(F_r)^4 ≥ (1/16)(3·4^α/8)^r → ∞; every arithmetic progression of ℤ^r meets {0,1}^r in at most two points; and F_r contains no Hilbert cube of dimension k (nonzero d_i ∈ ℤ^r) for every k with
(1−α)2^k > log_2(2k+2). Moreover F_r can be replaced by a finite set of integers with an arbitrarily small change of any given finite number of the constants λ_q and K_p. Consequently: if for some p > 4, some such α and
some C the probability of {K_p(F_r) ≤ C} does not tend to 0, then "(c)_p ⇒ (b)_4" fails for some Λ ⊂ ℤ.

**C7 (literature).** C1, C2, C3(b),(c), C4(b), C6 are not in print; C4(a) is known in substance (Mandelbrojt's theorem quoted on the sheet, with dilations); whether every Λ(2)-set is a Λ(q)-set for some q > 2 is an
open problem (the Λ(2)-set problem). Check this, including the literature of 2024–2026.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: C1 (the upper bound for K_p is the main point), C2, C3, C4, C5, C6, C7.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
