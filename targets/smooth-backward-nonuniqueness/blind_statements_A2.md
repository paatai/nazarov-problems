Curated by Paata Ivanisvili

# Statements for the blind reconstruction of the second part (level 1): hypotheses and conclusions only

Allowed reading: this file, `blind_statements_A.md` and `blind_reconstruction_A.md` in this folder (an independent, checked proof of Theorems 1–3; you may use it and its lemmas), `targets/ROLES.md`, and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder (in particular `constructor_A*.md`, `audit_*`, `AUDIT.md`, `explicit_example.md`), the folders `targets/backward-uniqueness*`, `targets/smooth-backward-uniqueness`, `targets/nonsmooth-decay`, the folder `paper/`, the sheets `problems/N180*`, `N181*`, `N182*`, `PROGRESS.md`, `STATE.md`, git history, and keyword searches of the repository.

## Setting
As in `blind_statements_A.md`: H is a separable real Hilbert space, A a bounded self-adjoint operator on H, equation (1.1) (Ax)′ = −x + G(x) for t > 0, condition (1.2) on G.
"BU" (backward uniqueness for (1.1)) means: two solutions in L^∞((0,∞);H) that agree on [t′,∞) for some t′ > 0 agree on (0,∞).
A *weight sequence* is a sequence M = (M_l)_{l≥0} of positive numbers with M_0 = 1 such that M_l/l! is log-convex. The class C{M} is quasi-analytic if and only if Σ_{l≥1}M_{l−1}/M_l = ∞ (Denjoy–Carleman).
For Borel sets B let 1_B(A) be the spectral projection of A.

You may use the following fact, which is proved elsewhere in this project: if C{M} is quasi-analytic, then BU holds for every bounded self-adjoint A and every G with (1.2) and sup_x‖D^lG(x)‖ ≤ C^{l+1}M_l for some C and all l ≥ 2.

## Claims
**Theorem 5 (all classes that are not quasi-analytic).** Let M be a weight sequence with Σ_lM_{l−1}/M_l < ∞. Then for every γ ∈ (0,1/4] the maps P and G of Theorems 1 and 2 (in `blind_statements_A.md`) can be chosen with ‖P^{(l)}(t)‖ ≤ C^{l+1}M_l (t ∈ ℝ, l ≥ 0) and ‖D^lG(x)‖ ≤ C^{l+1}M_l (x ∈ ℓ², l ≥ 1).
Consequently, for a weight sequence M: BU holds for all A and all G of class C{M} with (1.2) if and only if C{M} is quasi-analytic.

**Theorem 9 (linear version; forms that are not symmetric).** For a weight sequence M the following are equivalent:
(i) C{M} is quasi-analytic;
(ii) for every Hilbert space H, every bounded self-adjoint A on H, every T > 0 and every 𝓑 ∈ C^∞([0,T];L(H)) with Re⟨𝓑(t)v,v⟩ ≥ α|v|² for some α > 0 and ‖𝓑^{(l)}(t)‖ ≤ C^{l+1}M_l for some C (l ≥ 0): if e ∈ L²(0,T;H), Ae ∈ H¹(0,T;H), (Ae)′ = −𝓑(t)e and (Ae)(T) = 0, then e = 0;
(iii) for all Hilbert spaces V ⊂ H (dense, continuous) and all sesquilinear forms a(t;·,·) on V, of class C{M} in t ∈ [0,T], with Re a(t;v,v)+λ|v|² ≥ α‖v‖_V² (α > 0), backward uniqueness holds: if u ∈ L²(0,T;V), u′ ∈ L²(0,T;V′), u′+A(t)u = 0 and u(T) = 0, then u = 0.

**Theorem 6 (operators for which BU holds).** Let A be a bounded self-adjoint operator on H, γ ∈ [0,1/4], L = 8/(1−γ), and N_k = dim Ran 1_{[2^{−k}/L, 2^{−k}L]}(A) ∈ {0,1,…,∞} (k ≥ 1).
(a) There is a constant C_γ, depending only on γ, such that BU holds for every G with (1.2) and sup‖DG‖ ≤ γ, provided that Σ_{k≥1}e^{−C_γN_k} = ∞. In particular BU holds for all such G if liminf_kN_k < ∞, for example for A = diag(2^{−n}).
(b) Suppose that there are gaps (α_n,β_n) ⊂ (0,∞)∖σ(A) with α_n → 0 and inf_n(β_n−α_n)/(β_n+α_n) > γ. Then BU holds for every G with Lip(G) ≤ γ, G(0) = 0; no smoothness is needed.

**Theorem 7 (operators for which BU fails).** Let A be a bounded self-adjoint operator on H and γ ∈ (0,1/4]. There is q_γ > 1 such that the following holds. If (1/log k)·dim Ran 1_{(q_γ^{−k−1}, q_γ^{−k}]}(A) → ∞ as k → ∞, then there are G with (1.2) and sup‖DG‖ ≤ γ, and two bounded C^∞ solutions of (1.1) on [0,∞), for this A on this H, that agree for t ≥ t_* and differ at every t ∈ [0,t_*).
Examples: A = diag(n^{−a}), a > 0; the multiplication by ξ_1/(1+|ξ|²)^{1/2} on L²(ℝ³).

**Remark 8.** If A ≥ 0 and DG(x) is self-adjoint for all x, then BU holds under (1.2).

## What to deliver
Complete proofs or refutations, in this order of priority: Theorem 5, Theorem 6(a), Theorem 7, Theorem 9, Theorem 6(b), Remark 8. If a statement is wrong or needs a hypothesis, say exactly which.
