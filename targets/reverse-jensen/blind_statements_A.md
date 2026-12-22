Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `reverse-jensen`, problem(s) N174)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N174-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/reverse-jensen/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/reverse-jensen/blind_reconstruction_A.md` and code in `targets/reverse-jensen/code_blind_A/`.

## Setting
E is a Lusin space (homeomorphic to a Borel subset of a compact metric space). FNV = M. Frazier, F. Nazarov, I. Verbitsky, J. London Math. Soc. (2) 90 (2014), 903–918, arXiv:1403.3945. FNV prove, for Brownian motion killed on leaving Ω and conditioned to hit y, E_{x,y}[exp∫_0^ζq(X_t)dt] ≤ exp(C·E_{x,y}[∫_0^ζq(X_t)dt]) (their (1.10)), by estimating
iterated kernels, and ask for a probabilistic proof. A *continuous additive functional* A of a right-continuous strong Markov process Z with lifetime ζ: A_0 = 0, t ↦ A_t adapted, nondecreasing, continuous and finite on [0,ζ), constant after ζ, A_{t+s} = A_t+A_s∘θ_t. Its potential operator is Ug(w) = E_w∫_0^ζg(Z_t)dA_t, g ≥ 0 measurable; so U1(w) = E_w[A_ζ].

## Claims
**P1 (general form).** Let Z be a right-continuous strong Markov process on E and A a continuous additive functional (for instance A_t = ∫_0^{t∧ζ}q(Z_s)ds with q ≥ 0 measurable). Let μ be a σ-finite measure on E, K ≥ 2, and d : E×E → [0,∞) Borel with d(u,w) ≤ K max{d(u,v), d(v,w)} for all u, v, w (d need not be symmetric). Suppose U(w,B) ≤ ∫_Bμ(dz)/d(w,z) for all w ∈ E and measurable B
(1/0 := ∞), and that for some γ > 1 the operator Σ_{k≥0}γ^kU^k is bounded on L²(μ), with norm Σ_γ. Then for **every** x ∈ E: E_x[e^{A_ζ}] ≤ exp(C∫_Eμ(dz)/d(x,z)), C = C(K,γ,Σ_γ).
**P2 (main claim: conditioned processes; contains (1.10) of FNV).** Let X be a right-continuous strong Markov process on E with a symmetric Green function: a σ-finite measure 𝔪 and a Borel function G : E×E → (0,∞], G(u,w) = G(w,u), with E_w∫_0^ζg(X_t)dt = ∫G(w,z)g(z)𝔪(dz), and G(·,y) excessive for each y. Assume that G is quasi-metrically modifiable with constant κ: there is m : E → (0,∞) such that
ϱ(u,w) = m(u)m(w)/G(u,w) satisfies ϱ(u,w) ≤ κ(ϱ(u,v)+ϱ(v,w)). Let q ≥ 0 be Borel, A_t = ∫_0^{t∧ζ}q(X_s)ds, ω = q𝔪, Tg = ∫G(·,z)g(z)ω(dz), and ‖T‖_{L²(ω)→L²(ω)} < 1. For x, y with G(x,y) < ∞ let P_{x,y} be the law of X started at x and conditioned to hit y (Doob transform with h = G(·,y)). Then
E_{x,y}[e^{A_ζ}] ≤ exp(C·E_{x,y}[A_ζ]), C = C(κ,‖T‖) < ∞. The proof should be probabilistic: an argument about the conditioned process and its additive functional (for instance with an explicit supermartingale e^{A_t}Φ(X_t), Φ ≥ 1, Φ(x) ≤ exp(C·E_{x,y}[A_ζ])), without pointwise estimates of iterated kernels.
**P3 (the geometric hypothesis cannot be dropped).** For every ρ ∈ (0,1) and every R < ∞ there are a finite state space, a symmetric Markov chain on it (with killing), q ≥ 0 and two states x, y such that ‖T‖ = ρ, E_{x,y}[A_ζ] ≤ 4ρ and E_{x,y}[e^{A_ζ}] ≥ R.
**P4 (exit from an arbitrary open set).** In P2 drop the assumption ‖T‖ < 1. Let V ⊂ E be open, τ_V = inf{t > 0 : X_t ∉ V}∧ζ, and suppose that T_Vg(w) = E_w∫_0^{τ_V}g(X_t)q(X_t)dt has norm < 1 on L²(V,ω). Then for x ∈ V with G(x,y) < ∞: E_{x,y}[exp∫_0^{τ_V}q(X_t)dt] ≤ exp(C(κ,‖T_V‖)·E_{x,y}[∫_0^ζq1_V(X_t)dt]).
**P5 (literature).** No probabilistic proof of (1.10) is in print, and P1, P3, P4 are not in print. Check this (Khas'minskii's lemma; conditional gauge theorems of Chung, Zhao, Cranston, Falkner; Chen–Song; Hansen; Bogdan and coauthors on Schrödinger perturbations; Frazier–Verbitsky; Grigor'yan–Verbitsky; citing papers of FNV).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
