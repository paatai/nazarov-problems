Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `bellman-equation-solvability`, problem(s) N012)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N012-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/bellman-equation-solvability/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/bellman-equation-solvability/blind_reconstruction_A.md` and code in `targets/bellman-equation-solvability/code_blind_A/`.

## Setting
**Setting.** D⊂ℝ^d has interior Ω≠∅. 𝒞⊂ℝ^d is a closed set with ℝ𝒞=𝒞 that spans ℝ^d (directions of chords; often 𝒞=ℝ^d), 𝒦⊂ℝ^d is a closed set with sβ∈𝒦 for β∈𝒦, s ≥ 0 (directions of drifts; often 𝒦={0}). Moves: a *chord move* from x to x+α or x−α, probability ½ each (0≠α∈𝒞; x, x±α∈D), with gain F(x,α)∈[0,∞); a *drift move* from x to x−β (0≠β∈𝒦; x, x−β∈D), with gain H(x,β)∈[0,∞). A set of admissible moves is given.
A move from x∈Ω is *internal* if x+sα∈Ω for |s|<1, resp. x−sβ∈Ω for 0 ≤ s<1. If D is convex, every move from a point of Ω is internal. The bonus is g:D→[−∞,∞), upper semicontinuous on Ω. A strategy is a finite tree of admissible moves; its value is the expected sum of the gains plus the expected bonus at the leaves. *The Bellman function* B(x) is the supremum of the values of all strategies starting at x.

The infinitesimal gains are continuous functions f:Ω×𝒞→[0,∞), f(x,sα)=s²f(x,α), and h:Ω×𝒦→[0,∞), h(x,sβ)=s h(x,β) for s ≥ 0. Hypotheses, for x∈Ω:
 (I) the admissible moves from x are exactly the internal ones;
 (G1) F(x,α) ≥ f(x,α)−o(|α|²) as α→0 in 𝒞, H(x,β) ≥ h(x,β)−o(|β|) as β→0 in 𝒦;
 (G2) (*additive gains*) F(x,α) ≤ ∫_{−1}^1(1−|t|)f(x+tα,α)dt, H(x,β) ≤ ∫_0^1h(x−tβ,β)dt for all internal moves.

*The interpreted Bellman equation.* For p∈ℝ^d and a symmetric matrix A let 𝓜(x;p,A) be the larger of max_{α∈𝒞,|α|=1}[½Aα·α+f(x,α)] and max_{β∈𝒦,|β|=1}[−p·β+h(x,β)] (the second is omitted if 𝒦={0}); 𝓜[φ](x)=𝓜(x;∇φ(x),D²φ(x)). The equation is
 (E) 𝓜[V]=0:
the supremum of (generator applied to V)+(gain) over all controls is 0 *and is attained at a control ≠ 0*. For non-smooth V it is understood in the viscosity sense: V∈C(G), G open, is a *supersolution* in G if 𝓜[φ](x_0) ≤ 0 whenever φ∈C² near x_0∈G, φ ≤ V near x_0, φ(x_0)=V(x_0); a *subsolution* if 𝓜[φ](x_0) ≥ 0 whenever φ ≥ V near x_0, φ(x_0)=V(x_0); a *solution* if both.

**Problem (P):** find V:D→ℝ, continuous in Ω, such that
 (P1) V ≥ g on D; (P2) V is a supersolution of (E) in Ω and a solution in {x∈Ω: V(x)>g(x)};
 (P3) liminf_{s↑1}V(x+s(y−x)) ≥ V(y) whenever an admissible move leads from x∈Ω to y∈D∖Ω;
 (P4) V(x) ≥ ½(V(x+α)+V(x−α))+F(x,α), V(x) ≥ V(x−β)+H(x,β) for the admissible moves from points x∈D∖Ω (void if there are none).

## Claims
**Claim 1 (Theorem A; main claim).** Assume (I), (G1), (G2), B>−∞ on D, and B locally bounded from below in Ω. Equivalent are:
 (1) the estimate holds: B<∞ on D and B is locally bounded from above in Ω;
 (2) problem (P) has a solution;
 (3) there is V:D→ℝ, continuous in Ω, which is a supersolution of (E) in Ω and satisfies (P1), (P3), (P4).
In this case B is a solution of (P), and B ≤ V for every V as in (3); so B is the least solution. No smoothness of B is assumed. If 𝒞=ℝ^d, then B is locally concave in Ω, and at almost every point of {x∈Ω: B(x)>g(x)} it is twice differentiable and (E) holds literally. Problem (P) can have other solutions.

**Claim 2 (Theorem B; neither (I) nor (G2) can be dropped, for either implication).** *Sufficiency* is the statement "if (P) has a solution, then the estimate (1) holds"; *necessity* is the statement "if (1) holds, then B itself solves (E) in {x∈Ω: B>g}". In (i)–(iv) 𝒞=ℝ^d, 𝒦={0}, f=0 (so (E) is max_{|α|=1}D²Vα·α=0), and all chords with x, x±α∈D are admissible.
 (i) *Long chords, sufficiency fails.* Let √2 ln 2<ε<1 (√2 ln 2=0.980…), D={x∈ℝ²: x_1² ≤ x_2<x_1²+ε²}, F=0, g(x)=e^{x_1} if x_2=x_1² and g=−∞ otherwise. Then B(x)=sup⟨e^φ⟩ over dyadic step functions φ on [0,1) with (⟨φ⟩,⟨φ²⟩)=x and ⟨φ²⟩_J−⟨φ⟩_J²<ε² for all dyadic J. With r=(ε²−x_2+x_1²)^{1/2} the function b_ε(x)=((1−r)/(1−ε))exp(x_1+r−ε) is continuous on D, C^∞ in Ω, equal to g on D∖Ω,
 and solves (E) classically in Ω; it solves (P). But B(a,3a²)=+∞ for ln 2 ≤ a<ε/√2, and these are points of Ω.
 (ii) *Long chords, necessity fails.* Let O={2 ≤ |x_1| ≤ 3, 0 ≤ x_2 ≤ 1}, M=[−½,½]×[0,1), D=O∪M∪([−3,3]×[1,2]) (a comb; compact, connected), F=0, g=−|x|² on O, g=−20 on D∖O. Then −20 ≤ B ≤ −4, but B is not a viscosity solution of (E) in {x∈Ω: B>g}. In fact B(x) ≤ −4−x_2²−(1−x_2)²|x_1| on M, with equality for x_1=0.
 (iii) *Non-additive gain, sufficiency fails.* D=[−1,1], g=0, F(x,α)=α⁴/(1−|x|)⁴ for |x|<1. Then V=1 solves (P), and B=+∞ on (−1,1).
 (iv) *Non-additive gain, necessity fails.* D=[−1,1], g=0, F(x,α)=α⁴. Then 0<B(x) ≤ 1−x² on (−1,1), and B is not a viscosity solution of (E) in (−1,1).

**Claim 3 (Theorem C; the five problems treated in the source).** In all of them all moves with positions in D (and α∈𝒞, β∈𝒦) are admissible.
 (a) *Theorem 2.1, equation (2.7).* D={e^{x_1} ≤ x_2 ≤ Ce^{x_1}}, 1<C ≤ ∞, F=f=4(α_2/x_2)², g=0, 𝒞=ℝ², 𝒦={0}. D is not convex if C<∞. Nevertheless B=8(ln x_2−x_1) is a classical solution of (2.7), and V ≥ B in Ω for every continuous viscosity supersolution V ≥ 0 of (2.7) in Ω. So B is the least solution, as in Theorem A.
 (b) *§3.1, two weights.* D={u,v ≥ 0, uv ≤ 1} (not convex), F=f=4|α_1||α_2|, g=0, 𝒞=ℝ², 𝒦={0}. Then B=16√(uv)−4uv is a classical solution of (E), and V ≥ B in Ω for every continuous viscosity supersolution V ≥ 0 of (E) in Ω. Again B is the least solution.
 (c) *§3.3, Carleson embedding, and §4, Burkholder's inequality.* Here D is convex and Theorem A applies: the Bellman function solves the interpreted equation in Ω and is the least supersolution with (P1), (P3), (P4). For the Carleson embedding this is the necessity of (3.11), which the source leaves open.
 (d) *§3.2, inverse Hölder inequality: the equation is not sufficient.* Let C>1, p>1, D={x: e^{x_2} ≤ x_1<Ce^{x_2}} (x_1=⟨w⟩, x_2=⟨ln w⟩), F=0, g=x_1^p, 𝒞=ℝ², 𝒦={0}; so B(x)=sup⟨w^p⟩ over positive dyadic step functions w on [0,1) with (⟨w⟩,⟨ln w⟩)=x and ⟨w⟩_J<C exp⟨ln w⟩_J for all dyadic J. Let a∈(0,1) and λ∈(1,2) be the solutions of (1−a)e^a=1/C=λ(2−λ). Then 1<ln 2/ln λ<1/a. If
 ln 2/ln λ<p<1/a, then (P) has a solution V_p that is C^∞ in Ω, continuous on D, equal to x_1^p for x_1=e^{x_2}, and satisfies x_1^p ≤ V_p ≤ Kx_1^p on D (the bounds required in the source); but B=+∞ at some points of Ω, so the inverse Hölder inequality with exponent p is false. Explicitly V_p(x)=(e^{−pa}/(1−pa))e^{p(x_2−σ)}(1+pσ), where σ=σ(x)∈[−a,0) solves C(1+σ)e^{−σ}=x_1e^{−x_2}, and K=(1−a)^p/(1−pa).

**Claim 4 (Theorem D; a natural example for B(iv)).** Let 𝔹(x)=sup{|{f ≥ x}|: ∫_0^1f=0, ‖Sf‖_∞ ≤ 1} be the dyadic Chang–Wilson–Wolff function of Nazarov–Vasyunin–Volberg and B(x,t)=𝔹(x/√t), t>0. Its interpreted Bellman equation is ½B_xx−B_t=0. B is a viscosity solution of it in no non-empty open subset of {0<x<√3·√t}. (Here a chord in x and a drift in t are coupled, so the problem is not literally of the form above; the mechanism is that of B(iv).)
**Claim 5 (literature; relation to the sheet).** Read the question in the source (Nazarov–Treil–Volberg 2001, *Bellman function in stochastic control and harmonic analysis*, §5, fifth bullet, and §§1–2) and say whether Claims 1–4 answer it, fully or in part. Check which parts are in print (viscosity theory of Bellman equations; Slavin–Vasyunin, Vasyunin, Ivanisvili–Osipov–Stolyarov–Vasyunin–Zatitskiy on Bellman functions and minimal concave functions on nonconvex domains; Stolyarov–Zatitskiy; Osękowski; 2020–2026 preprints).
(For Claim 4 you may use the facts of Nazarov–Vasyunin–Volberg on the dyadic Chang–Wilson–Wolff Bellman function that you find in their paper; state them exactly.)

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
