Curated by Paata Ivanisvili

# N012: solvability of the interpreted Bellman equation is equivalent to the estimate when all moves run inside the state space (e.g. convex state space) and gains are additive; in general it is neither necessary nor sufficient

Problem: N012 (Nazarov–Treil–Volberg 2001, §5, fifth bullet). Role: constructor A, seventeenth pass.
Started 15:44 PT, 21 December 2026; target fixed 15:55 PT; this version 16:21 PT.

## Claims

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

**Theorem A.** Assume (I), (G1), (G2), B>−∞ on D, and B locally bounded from below in Ω. Equivalent are:
 (1) the estimate holds: B<∞ on D and B is locally bounded from above in Ω;
 (2) problem (P) has a solution;
 (3) there is V:D→ℝ, continuous in Ω, which is a supersolution of (E) in Ω and satisfies (P1), (P3), (P4).
In this case B is a solution of (P), and B ≤ V for every V as in (3); so B is the least solution. No smoothness of B is assumed. If 𝒞=ℝ^d, then B is locally concave in Ω, and at almost every point of {x∈Ω: B(x)>g(x)} it is twice differentiable and (E) holds literally. Problem (P) can have other solutions.

**Theorem B (neither (I) nor (G2) can be dropped, for either implication).** *Sufficiency* is the statement "if (P) has a solution, then the estimate (1) holds"; *necessity* is the statement "if (1) holds, then B itself solves (E) in {x∈Ω: B>g}". In (i)–(iv) 𝒞=ℝ^d, 𝒦={0}, f=0 (so (E) is max_{|α|=1}D²Vα·α=0), and all chords with x, x±α∈D are admissible.
 (i) *Long chords, sufficiency fails.* Let √2 ln 2<ε<1 (√2 ln 2=0.980…), D={x∈ℝ²: x_1² ≤ x_2<x_1²+ε²}, F=0, g(x)=e^{x_1} if x_2=x_1² and g=−∞ otherwise. Then B(x)=sup⟨e^φ⟩ over dyadic step functions φ on [0,1) with (⟨φ⟩,⟨φ²⟩)=x and ⟨φ²⟩_J−⟨φ⟩_J²<ε² for all dyadic J. With r=(ε²−x_2+x_1²)^{1/2} the function b_ε(x)=((1−r)/(1−ε))exp(x_1+r−ε) is continuous on D, C^∞ in Ω, equal to g on D∖Ω,
 and solves (E) classically in Ω; it solves (P). But B(a,3a²)=+∞ for ln 2 ≤ a<ε/√2, and these are points of Ω.
 (ii) *Long chords, necessity fails.* Let O={2 ≤ |x_1| ≤ 3, 0 ≤ x_2 ≤ 1}, M=[−½,½]×[0,1), D=O∪M∪([−3,3]×[1,2]) (a comb; compact, connected), F=0, g=−|x|² on O, g=−20 on D∖O. Then −20 ≤ B ≤ −4, but B is not a viscosity solution of (E) in {x∈Ω: B>g}. In fact B(x) ≤ −4−x_2²−(1−x_2)²|x_1| on M, with equality for x_1=0.
 (iii) *Non-additive gain, sufficiency fails.* D=[−1,1], g=0, F(x,α)=α⁴/(1−|x|)⁴ for |x|<1. Then V=1 solves (P), and B=+∞ on (−1,1).
 (iv) *Non-additive gain, necessity fails.* D=[−1,1], g=0, F(x,α)=α⁴. Then 0<B(x) ≤ 1−x² on (−1,1), and B is not a viscosity solution of (E) in (−1,1).

**Theorem C (the five problems treated in the source).** In all of them all moves with positions in D (and α∈𝒞, β∈𝒦) are admissible.
 (a) *Theorem 2.1, equation (2.7).* D={e^{x_1} ≤ x_2 ≤ Ce^{x_1}}, 1<C ≤ ∞, F=f=4(α_2/x_2)², g=0, 𝒞=ℝ², 𝒦={0}. D is not convex if C<∞. Nevertheless B=8(ln x_2−x_1) is a classical solution of (2.7), and V ≥ B in Ω for every continuous viscosity supersolution V ≥ 0 of (2.7) in Ω. So B is the least solution, as in Theorem A.
 (b) *§3.1, two weights.* D={u,v ≥ 0, uv ≤ 1} (not convex), F=f=4|α_1||α_2|, g=0, 𝒞=ℝ², 𝒦={0}. Then B=16√(uv)−4uv is a classical solution of (E), and V ≥ B in Ω for every continuous viscosity supersolution V ≥ 0 of (E) in Ω. Again B is the least solution.
 (c) *§3.3, Carleson embedding, and §4, Burkholder's inequality.* Here D is convex and Theorem A applies: the Bellman function solves the interpreted equation in Ω and is the least supersolution with (P1), (P3), (P4). For the Carleson embedding this is the necessity of (3.11), which the source leaves open.
 (d) *§3.2, inverse Hölder inequality: the equation is not sufficient.* Let C>1, p>1, D={x: e^{x_2} ≤ x_1<Ce^{x_2}} (x_1=⟨w⟩, x_2=⟨ln w⟩), F=0, g=x_1^p, 𝒞=ℝ², 𝒦={0}; so B(x)=sup⟨w^p⟩ over positive dyadic step functions w on [0,1) with (⟨w⟩,⟨ln w⟩)=x and ⟨w⟩_J<C exp⟨ln w⟩_J for all dyadic J. Let a∈(0,1) and λ∈(1,2) be the solutions of (1−a)e^a=1/C=λ(2−λ). Then 1<ln 2/ln λ<1/a. If
 ln 2/ln λ<p<1/a, then (P) has a solution V_p that is C^∞ in Ω, continuous on D, equal to x_1^p for x_1=e^{x_2}, and satisfies x_1^p ≤ V_p ≤ Kx_1^p on D (the bounds required in the source); but B=+∞ at some points of Ω, so the inverse Hölder inequality with exponent p is false. Explicitly V_p(x)=(e^{−pa}/(1−pa))e^{p(x_2−σ)}(1+pσ), where σ=σ(x)∈[−a,0) solves C(1+σ)e^{−σ}=x_1e^{−x_2}, and K=(1−a)^p/(1−pa).

**Theorem D (a natural example for B(iv)).** Let 𝔹(x)=sup{|{f ≥ x}|: ∫_0^1f=0, ‖Sf‖_∞ ≤ 1} be the dyadic Chang–Wilson–Wolff function of Nazarov–Vasyunin–Volberg and B(x,t)=𝔹(x/√t), t>0. Its interpreted Bellman equation is ½B_xx−B_t=0. B is a viscosity solution of it in no non-empty open subset of {0<x<√3·√t}. (Here a chord in x and a drift in t are coupled, so the problem is not literally of the form above; the mechanism is that of B(iv).)

**Status: PROVED (constructor's claim, not yet audited).** *Not claimed:* a description of all state spaces for which the equation characterizes the dyadic Bellman function; the exact range of p in C(d); uniqueness classes for (P); novelty of the methods (standard viscosity theory), of b_ε and √2 ln 2 (Slavin–Vasyunin 2011), of the all-interval function behind V_p (Vasyunin 2003), or of the formulas for B in C(a), (b).

| Claim | Tag |
|---|---|
| Theorem A | [proved], self-contained except for Aleksandrov's theorem (only for "literally at almost every point"); a test on D=[−1,1] with a running gain and a bonus agrees: discrete Bellman function = solution of the obstacle problem up to 5·10^{−8} [numerical, not used] |
| Theorem B | [proved]; for (ii) a grid computation (step 1/8, all grid chords) agrees [numerical, not used; `code_A/check_examples.py`] |
| Theorem C (a), (b), (d) | [proved], self-contained; the formulas in (d) were also checked numerically (same script) |
| Theorem C (c) | [proved] from Theorem A and the two known estimates (Carleson embedding theorem, Burkholder's theorem) |
| Theorem D | [proved] from three facts of the source paper, (N1)–(N3) below |

## 1. The question and the reading

The source interprets sup_α[L^αv+f^α]=0, its (1.8), by requiring that the supremum be attained at a non-zero control, and says (§5): "if we find a way to interpret the equation, its solvability is not equivalent to our original problem. We do not know if it is necessary, because we do not know apriori that B is smooth, and we do not know if it is sufficient." "Necessary" means there that the Bellman function
must satisfy the equation (§2.3.4: "if B is C²-smooth, then the Bellman function must satisfy this equation. However, in most situations it is rather hard to show that the Bellman function is smooth […], so it does not make a lot of sense proving that the Bellman equation is necessary"); "sufficient" means that a solution gives the estimate. We use the words in this sense; the sheet N012 asks the same two questions. For C² functions (E) is the literal
reading: for a control (α,β) the expression ½D²Vα·α+f(x,α)−∇V·β+h(x,β) is the sum of a function of α homogeneous of degree 2 and a function of β homogeneous of degree 1; so its supremum is 0 and is attained at some (α,β)≠0 if and only if 𝓜[V]=0. *Additivity.* (G2) holds in C(a) because s↦s^{−2} is convex and ∫_{−1}^1(1−|t|)dt=1 (Jensen), in C(b) with equality because f does not depend on x, and trivially if F=0.

## 2. Two lemmas

A function v:D→(−∞,∞] is called a *discrete supersolution* if v ≥ g on D and
 (∗) v(x) ≥ ½(v(x+α)+v(x−α))+F(x,α), v(x) ≥ v(x−β)+H(x,β) for all admissible moves.

**Lemma 0 (Bellman principle).** If B>−∞ on D, then B is a discrete supersolution. If v is a discrete supersolution, then B ≤ v.
*Proof.* The trivial strategy gives B ≥ g; an admissible move followed by nearly optimal strategies from its end points is a strategy, which gives (∗). For the second statement, induction on the depth of the tree shows that every strategy from x has value ≤ v(x). ∎

**Lemma 1 (from infinitesimal to discrete).** Let v∈C(Ω) be a supersolution of (E) in Ω.
 (a) If α∈𝒞, [x−α,x+α]⊂Ω, then v(x) ≥ ½(v(x+α)+v(x−α))+∫_{−1}^1(1−|t|)f(x+tα,α)dt.
 (b) If β∈𝒦, [x−β,x]⊂Ω, then v(x) ≥ v(x−β)+∫_0^1h(x−tβ,β)dt.

*Proof. Step 1 (restriction to lines).* Let z∈ℝ^d, e≠0, and u(t)=v(z+te) for t in an open interval T with z+te∈Ω for t∈T. *If ψ∈C² touches u from below at t_0∈T (ψ ≤ u near t_0, ψ(t_0)=u(t_0)), then ½ψ''(t_0)+f(z+t_0e,e) ≤ 0 if e∈𝒞, and −ψ'(t_0)+h(z+t_0e,e) ≤ 0 if e∈𝒦.* Subtract (t−t_0)⁴ from ψ; then u>ψ for 0<|t−t_0| ≤ ϱ, ϱ small. Write points as y=z+te+y', y'⊥e, and let
Z={|t−t_0| ≤ ϱ, |y'| ≤ ϱ}; for small ϱ, Z⊂Ω. For η>0 let Ψ_η(y)=ψ(t)−|y'|²/η, and let y_η=z+t_ηe+y'_η be a minimum point of v−Ψ_η on Z. The minimum is ≤ v(z+t_0e)−ψ(t_0)=0, so |y'_η|²/η ≤ ψ(t_η)−v(y_η) ≤ const and y'_η→0 as η→0; if t^* is a limit point of t_η, then u(t^*) ≤ ψ(t^*), so t^*=t_0. Hence y_η is an interior point of Z for small η, and Ψ_η+const touches v from
below there. So 𝓜[Ψ_η](y_η) ≤ 0. The derivatives of Ψ_η at y_η in the direction e are ψ'(t_η) and ψ''(t_η); by homogeneity ½ψ''(t_η)+f(y_η,e) ≤ 0 if e∈𝒞, and −ψ'(t_η)+h(y_η,e) ≤ 0 if e∈𝒦. Let η→0.

*Step 2 (two facts about w∈C(T)).* (2a) *If every C² function touching w from below has second derivative ≤ 0 at the point of contact, then w is concave.* Otherwise there are q_1<q<q_2 in T and an affine ℓ with ℓ=w at q_1 and q_2, w(q)<ℓ(q). For small η>0 the function ψ=ℓ+η(t−q_1)(t−q_2) satisfies w(q)<ψ(q), and ψ=w at q_1, q_2. So w−ψ has a minimum over [q_1,q_2] at an interior point; there ψ+const touches w from below, but ψ''=2η>0.
(2b) *If every C² function touching w from below has derivative ≥ 0 at the point of contact, then w is non-decreasing.* Otherwise w(t_1)>w(t_2) for some t_1<t_2 in T; take t_3∈T, t_3>t_2, and η>0 with w(t_1)+ηt_1>w(t_2)+ηt_2. Choose ψ∈C² with ψ'<0 on [t_1,t_3], ψ(t)=−ηt on [t_1,t_2] and ψ(t_3)<w(t_3)−w(t_2)−ηt_2. Then (w−ψ)(t_2) is smaller than (w−ψ)(t_1) and (w−ψ)(t_3), so w−ψ has a minimum over [t_1,t_3] at an interior point,
where ψ+const touches w from below and ψ'<0.

*Step 3.* (a) Let u(t)=v(x+tα), P''(t)=2f(x+tα,α) on an open interval containing [−1,1]. If χ∈C² touches u+P from below at t_0, then χ−P touches u from below, so ½(χ''−P'')(t_0)+f(x+t_0α,α) ≤ 0, i.e. χ''(t_0) ≤ 0. By (2a) *u+P is concave*. So u(0) ≥ ½(u(1)+u(−1))+½(P(1)+P(−1))−P(0), and ½(P(1)+P(−1))−P(0)=½∫_{−1}^1(1−|t|)P''(t)dt. (b) Let u(t)=v(x−β+tβ), P'(t)=h(x−β+tβ,β). In the same way
(2b) shows that u−P is non-decreasing. So v(x)−v(x−β)=u(1)−u(0) ≥ ∫_0^1h(x−β+tβ,β)dt. ∎

## 3. Proof of Theorem A

(2)⇒(3) is trivial.

**(3)⇒(1).** Let V be as in (3). *V satisfies (∗) for all admissible moves;* then B ≤ V by Lemma 0, and (1) follows. For x∈D∖Ω this is (P4). Let x∈Ω and consider an admissible chord move; it is internal, so [x−sα,x+sα]⊂Ω for 0<s<1. By Lemma 1(a) for sα and the homogeneity of f (substitute τ=ts)
 V(x) ≥ ½(V(x+sα)+V(x−sα))+∫_{−s}^s(s−|τ|)f(x+τα,α)dτ.
Let s↑1. The integrals increase to ∫_{−1}^1(1−|τ|)f(x+τα,α)dτ ≥ F(x,α) by (G2), and liminf V(x±sα) ≥ V(x±α) by continuity if x±α∈Ω and by (P3) if not. In the same way Lemma 1(b) for sβ gives V(x) ≥ V(x−sβ)+∫_0^sh(x−τβ,β)dτ, and s↑1 gives V(x) ≥ V(x−β)+H(x,β).

**(1)⇒(2).** Assume (1). By Lemma 0, B satisfies (P1) and (P4). We show the rest of (P) for B; the minimality is then the inequality B ≤ V just proved.

*(i) Regularity and (P3).* Let e∈𝒞. Since F ≥ 0, B is midpoint concave on every segment of direction e in Ω; it is locally bounded, so it is concave on these segments, and on compact parts of Ω it is Lipschitz in the direction e with a constant given by bounds of B. As 𝒞 spans ℝ^d, B is locally Lipschitz in Ω. If 𝒞=ℝ^d, B is concave on every ball in Ω. *(P3) for a chord move from x to y=x+α:* let b(s)=B(x+sα), 0 ≤ s ≤ 1. The chord with centre x+½(1+s)α and end points
x+sα, y is internal, so b(½(1+s)) ≥ ½(b(s)+b(1)). For s_n=1−2^{−n} this gives b(s_n)−b(1) ≥ 2^{−n}(b(0)−b(1)). As b is concave on [0,1), lim_{s↑1}b(s) exists in [−∞,∞); so it is ≥ b(1). *(P3) for a drift move from x to y=x−β:* the drift move from x−sβ to y is internal, so B(x−sβ) ≥ B(y).

*(ii) B is a supersolution in Ω.* Let φ∈C², φ ≤ B near x_0, φ(x_0)=B(x_0), α_0∈𝒞, |α_0|=1. For small τ>0, by (∗) and (G1), φ(x_0) ≥ ½(φ(x_0+τα_0)+φ(x_0−τα_0))+τ²f(x_0,α_0)−o(τ²); divide by τ² and let τ→0: ½D²φ(x_0)α_0·α_0+f(x_0,α_0) ≤ 0. If β_0∈𝒦, |β_0|=1, then φ(x_0) ≥ φ(x_0−τβ_0)+τh(x_0,β_0)−o(τ), so −∇φ(x_0)·β_0+h(x_0,β_0) ≤ 0.

*(iii) B is a subsolution in {x∈Ω: B(x)>g(x)}.* This set is open: B is continuous and g is upper semicontinuous. Let x_0 belong to it, φ∈C², φ ≥ B near x_0, φ(x_0)=B(x_0), and suppose that 𝓜[φ](x_0)<0. Adding |x−x_0|⁴ to φ we may assume φ>B for 0<|x−x_0| ≤ ϱ. The function 𝓜[φ] is continuous; so for small ϱ we have 𝓜[φ]<0 on the closed ball Q with centre x_0 and radius ϱ, and Q⊂{B>g}. The lower semicontinuous function B−g has a
positive minimum c on Q. Let 0<ε<c be smaller than the minimum of φ−B over {ϱ/2 ≤ |x−x_0| ≤ ϱ}. Put v=min(B,φ−ε) on Q, v=B on D∖Q. Then:
 – v=B outside Q'={|x−x_0|<ϱ/2}, v is continuous in Ω, v ≤ B, v(x_0)=B(x_0)−ε;
 – v ≥ g, since φ−ε ≥ B−ε>g on Q;
 – v is a supersolution of (E) in Ω: this is local; outside the closure of Q' v=B, and inside Q a function touching v from below at a point touches B or φ−ε from below there; B is a supersolution by (ii), and φ−ε is one because 𝓜 is non-decreasing in A and 𝓜[φ−ε]=𝓜[φ]<0;
 – v has property (P3): if y∈D∖Ω, then y∉Q, so v=B near y.
*v satisfies (∗).* If v(x)=B(x), then (∗) for v at x follows from (∗) for B, since v ≤ B. If v(x)<B(x), then x∈Q'⊂Ω, and the argument in (3)⇒(1) for points of Ω applies to v, since it uses only that v is a supersolution in Ω with (P3), and (I), (G2). So v is a discrete supersolution and B ≤ v by Lemma 0. But v(x_0)<B(x_0). This contradiction shows 𝓜[φ](x_0) ≥ 0. So B solves (P).

*(iv) The literal equation, 𝒞=ℝ^d.* By Aleksandrov's theorem the locally concave function B has at almost every x_0∈Ω an expansion B(x)=T(x)+o(|x−x_0|²), T(x)=B(x_0)+p·(x−x_0)+½A(x−x_0)·(x−x_0). For η>0 the functions T±η|x−x_0|² touch B from above and from below at x_0. If B(x_0)>g(x_0), then 𝓜(x_0;p,A+2ηI) ≥ 0 ≥ 𝓜(x_0;p,A−2ηI); let η→0: 𝓜(x_0;p,A)=0. ∎

**Non-uniqueness.** Let D={x_2 ≥ x_1²}, F=0, g=0 on x_2=x_1², g=−∞ inside. Then B=0, but c(x_2−x_1²) solves (P) for every c ≥ 0, with the same boundary values. So a solution gives the estimate, but only the least one is the Bellman function. Another example is in §5(c).

## 4. Proof of Theorem B

**(i)** *The formula for B.* A strategy of finite value has all its leaves on the parabola x_2=x_1²; such strategies correspond to the step functions φ in the claim (the node J has the position (⟨φ⟩_J,⟨φ²⟩_J)∈D), and the value is ⟨e^φ⟩.
*The equation.* In Ω we have 0<r<ε<1. Put u=x_1+r−ε, b_ε=(1−r)e^u/(1−ε). From r²=ε²−x_2+x_1²: ∂_1r=x_1/r, ∂_2r=−1/(2r), ∂_1u=1+x_1/r=(u+ε)/r, ∂_2u=−1/(2r). Hence
 ∂_2b_ε=(e^u/(1−ε))[(1−r)∂_2u−∂_2r]=(e^u/(1−ε))·(1/(2r))·r=e^u/(2(1−ε)),
 ∂_1b_ε=(e^u/(1−ε))[(1−r)(1+x_1/r)−x_1/r]=(e^u/(1−ε))(1−r−x_1)=e^u(1−u−ε)/(1−ε).
Both are functions of u only. With κ=e^u/(4r(1−ε))>0 this gives ∂_2²b_ε=−κ, ∂_1∂_2b_ε=2(u+ε)κ, ∂_1²b_ε=−4(u+ε)²κ, i.e. D²b_εα·α=−κ(α_2−2(u+ε)α_1)² ≤ 0, with equality for α=(1,2(u+ε)). So b_ε solves (E). On x_2=x_1² we have r=ε, b_ε=e^{x_1}=g. b_ε is continuous on D, so (P3) holds. D∖Ω is the parabola x_2=x_1², and no chord starts there: x_2±α_2 ≥ (x_1±α_1)² gives, after summation, α_1=0 and then α_2=0. So
(P4) is void, and b_ε solves (P).
*The estimate is false.* Let ln 2 ≤ a<ε/√2, n ≥ 1. Let φ_n=ak on [2^{−k−1},2^{−k}) for 0 ≤ k<n, and φ_n=a(n+1)±√2a on the two halves of [0,2^{−n}). Let j be a random variable with P(j=i)=2^{−i−1}, i=0,1,…; its mean is 1 and its variance is 2. The function φ_∞=ak on [2^{−k−1},2^{−k}), k=0,1,…, has on J_m=[0,2^{−m}) the distribution of a(m+j), so mean a(m+1) and variance 2a². On J_n the functions φ_n and φ_∞ have the
same mean and variance, and they coincide outside J_n; so φ_n has mean a(m+1) and variance 2a²<ε² on J_m for all m ≤ n. On all other dyadic intervals φ_n is constant. So φ_n is admissible at the point (a,a²+2a²)=(a,3a²)∈Ω for every n, and ⟨e^{φ_n}⟩ ≥ Σ_{k<n}2^{−k−1}e^{ak} ≥ n/2, because e^a ≥ 2. ∎
(Points of the upper boundary would admit moves, and (P4) would be an additional discrete condition there; this is why the upper boundary is removed, here and in C(d). On the closed strip one can take b_{ε'} with ε<ε'<1: it solves (E) also at the points of the upper boundary x_2=x_1²+ε², has the right values on the lower one, and does not majorize B.)

**(ii)** Let U(x)=−4−x_2². We have g ≤ U on D (|x_1| ≥ 2 on O; U ≥ −8 on D) and g ≤ −|x|² on D (|x|² ≤ 13). U is concave, so U is a discrete supersolution and −20 ≤ g ≤ B ≤ U ≤ −4. The function g is upper semicontinuous, since O is closed and g ≥ −10 on O. For 0 ≤ y<1 the chord from (0,y) to (±2,y)∈O gives B(0,y) ≥ −4−y²=U(0,y); so B=U there.
*Exits from M.* Let Y∈M and let ±α be a chord from Y with at least one end not in M. *Then (A) both ends lie in O and |α_1| ≥ 2+|Y_1|, or (A') |α_2| ≥ 1−Y_2.* If an end has second coordinate ≥ 1, this is (A'). Otherwise the ends lie in M∪O and one of them, say Y+α, lies in O; so |α_1| ≥ 2−½, |Y_1−α_1| ≥ 1>½, and Y−α∈O as well. As |Y_1| ≤ ½, Y_1+α_1 and Y_1−α_1 have different signs and absolute values ≥ 2, so |α_1| ≥ 2+|Y_1|.
*The bound.* Let x∈M and consider a strategy from x; let X_0=x, X_1,… be the random positions, a martingale. Let Y be the position at the first node that is a leaf or from which the strategy makes a chord with an end not in M; so Y∈M and E Y=x. Let N be the event that at this node there is a chord for which (A) fails and hence (A') holds. The final payoff g is ≤ −|·|² and ≤ U. The functions −|·|² and U are concave, so given this node the expected payoff is
 – if (A) holds, at most −½(|Y+α|²+|Y−α|²)=−|Y|²−|α|² ≤ −Y_1²−Y_2²−(2+|Y_1|)² ≤ −4−Y_2²−4|Y_1|;
 – if the node is a leaf, equal to −20 ≤ −4−Y_2²−4|Y_1|;
 – on N at most ½(U(Y+α)+U(Y−α))=−4−Y_2²−α_2² ≤ −4−Y_2²−(1−Y_2)².
As E Y_2²=x_2²+E(Y_2−x_2)², the value of the strategy is at most U(x)−E[S], where S=(Y_2−x_2)²+4|Y_1| off N and S=(Y_2−x_2)²+(1−Y_2)² on N. On N we have S ≥ ½(1−x_2)² ≥ (1−x_2)²|Y_1|, as |Y_1| ≤ ½; off N we have S ≥ 4|Y_1| ≥ (1−x_2)²|Y_1|. So E[S] ≥ (1−x_2)²E|Y_1| ≥ (1−x_2)²|x_1|, and B(x) ≤ −4−x_2²−(1−x_2)²|x_1| on M.
*Conclusion.* Let 0<y<1, x_0=(0,y)∈Ω; B(x_0)=−4−y²>−20=g(x_0). The function φ(x)=−4−x_2²−x_1² satisfies φ(x_0)=B(x_0) and φ ≥ B near x_0, since x_1² ≤ (1−x_2)²|x_1| for |x_1| ≤ (1−x_2)². But max_{|α|=1}½D²φα·α=−1<0. So B is not a subsolution at x_0. ∎ (The equation itself is solvable here: U solves (P).)

**(iii)** V=1 satisfies V ≥ g, V''=0, (P3); no chord starts at ±1. For |x|<1 the chord with α=½(1−|x|) stays in (−1,1) and its gain is 1/16. Making such a move N times from every position gives the value N/16. ∎

**(iv)** A chord in [−1,1] has |α| ≤ 1, so F ≤ α² and the value of a strategy from x with end position X is at most E(X²)−x² ≤ 1−x². One chord with α=1−|x| gives B(x) ≥ (1−|x|)⁴>0=g. If B were a solution of (E), i.e. of V''=0, in (−1,1), then by (2a) for B and −B it would be affine; since B(x)→0 as x→±1 it would vanish. ∎

## 5. Proof of Theorem C

**(a)** Let V ≥ 0 be a continuous supersolution of (2.7) in Ω, x∈Ω, c=x_2e^{−x_1}∈(1,C), e=(1,x_2). At x+se the quotient (second coordinate)/exp(first coordinate) is c(1+s)e^{−s}. The strictly convex function e^s−c(1+s) is negative at 0 and positive at −1 and at +∞; let −1<s_−<0<s_+ be its zeros. For s_−<s<s_+ the quotient lies in (1,c], so x+se∈Ω. Here f(x+se,e)=4/(1+s)², so with P(s)=−8 ln(1+s), P''=2f(x+se,e), Step 3 of Lemma 1 shows that V(x+se)+P(s)
is concave on (s_−,s_+). Near s_± it is ≥ P(s_±)−o(1), as V ≥ 0. With λ_± ≥ 0, λ_−+λ_+=1, λ_−s_−+λ_+s_+=0, and ln(1+s_±)=s_±−ln c,
 V(x) ≥ λ_−P(s_−)+λ_+P(s_+)=−8Σλ_±(s_±−ln c)=8 ln c=8(ln x_2−x_1)=:W(x).
The function W satisfies ½D²Wα·α+f(x,α)=0 for all α, so it is a classical solution. For all chords with x, x±α∈D, W(x)−½(W(x+α)+W(x−α))=−4 ln(1−(α_2/x_2)²) ≥ F(x,α), and W ≥ 0=g; so B ≤ W by Lemma 0. So B is locally bounded, B ≥ 0, and (∗) holds for B; the continuity of B in Ω and step (ii) in the proof of Theorem A use only short chords, so B is a continuous supersolution in Ω, and B ≥ W in Ω by what was proved. On x_2=e^{x_1}, W=0 ≤ B. If
x_2=Ce^{x_1}, then x±s(1,x_2)∈Ω for small s>0 and B(x) ≥ ½(W(x+s(1,x_2))+W(x−s(1,x_2)))→W(x). So B=W on D. ∎

**(b)** Here Ω={u,v>0, uv<1}. Call v:Ω→[0,∞) *internally admissible* if v(x) ≥ ½(v(x+α)+v(x−α))+4|α_1α_2| whenever [x−α,x+α]⊂Ω. Continuous supersolutions V ≥ 0 have this property by Lemma 1(a), and so has B (if finite) by Lemma 0. *An internally admissible v satisfies v ≥ W_0:=16√(uv)−4uv.* For λ>0 the map T_λ(u,v)=(λu,v/λ) preserves Ω, segments and |α_1α_2|. So v∘T_λ, and hence v̂=inf_λv∘T_λ ≤ v, is internally admissible; v̂ depends only on p=√(uv), v̂=w(p), 0<p<1.
 *Radial chords* α=τ(u,v): the ends have the parameters p±q, q=τp, and |α_1α_2|=q². So w(p) ≥ ½(w(p+q)+w(p−q))+4q² for 0<q<min(p,1−p), i.e. G(p)=w(p)+4p² is midpoint concave; G ≥ 0, so G is concave on (0,1).
 *Tangential chords* α=τ(u,−v), 0<τ<1: uv=p²(1−s²τ²) at x+sα, so the chord lies in Ω, both ends have the parameter p'=p(1−τ²)^{1/2}, and |α_1α_2|=τ²p²=p²−p'². So w(p) ≥ w(p')+4(p²−p'²), i.e. G(p)−G(p') ≥ 8(p²−p'²) for 0<p'<p<1.
By concavity a difference quotient of G on [q,q'] is at least one on [p',p] if q'<p', so at least 8(p+p'); let p',p→1: G(q')−G(q) ≥ 16(q'−q) for 0<q<q'<1. As G(q) ≥ 0, letting q→0 we get G(q') ≥ 16q'. So v ≥ w(p) ≥ 16p−4p²=W_0.
 *W_0 solves (E):* with p=√(uv), a_1=α_1/u, a_2=α_2/v, ½D²W_0α·α+4|α_1α_2|=−2p(a_1−a_2)²−4p²a_1a_2+4p²|a_1a_2|. If a_1a_2 ≥ 0 this is −2p(a_1−a_2)² ≤ 0, and 0 for α=(u,v). If a_1a_2<0 it is ≤ −8p(1−p)|a_1a_2|<0, since (a_1−a_2)² ≥ 4|a_1a_2|.
 *W_0 is a discrete supersolution* (source, §3.1): the function −4uv contributes 4α_1α_2 to W_0(x)−½(W_0(x+α)+W_0(x−α)). If α_1α_2 ≥ 0, use that √(uv) is concave. If α_1α_2<0, then √(uv)−½(√(u_+v_+)+√(u_−v_−)) ≥ √(uv)−√(uv−|α_1α_2|) ≥ |α_1α_2|/(2√(uv)) ≥ ½|α_1α_2|, so the difference is ≥ 8|α_1α_2|−4|α_1α_2|=F.
So 0 ≤ B ≤ W_0, and B ≥ W_0 in Ω. If uv=0, then W_0=0 ≤ B. If uv=1, tangential chords give B(x) ≥ W_0(p=(1−τ²)^{1/2})+4τ²→12=W_0(x) as τ→0. So B=W_0. ∎ (That W_0 is the exact Bellman function is due to Vasyunin and Volberg, reference VV of the sheet.)

**(c)** *Carleson embedding.* D={(F,𝖿,M): 𝖿² ≤ F, 0 ≤ M ≤ 1}, 𝒞=ℝ³, no gain on chords, 𝒦={(0,0,m): m ≥ 0}, gain m𝖿², g=0. The "key property" of the source is the drift inequality followed by the chord inequality. (G1), (G2) hold with equality, D is convex. B is the true Bellman function sup |I|^{−1}Σ_{J⊂I}μ_J⟨φ⟩_J² (⟨φ²⟩_I=F, ⟨φ⟩_I=𝖿, |I|^{−1}Σ_{J⊂I}μ_J=M, |K|^{−1}Σ_{J⊂K}μ_J ≤ 1 for dyadic K⊂I): strategies correspond to truncated sums, and any φ, μ with the averages
prescribed at the leaves complete a strategy without decreasing its value. By the embedding theorem 0 ≤ B ≤ 4F. In Ω={𝖿²<F, 0<M<1} we have B>0=g (a drift, after a small chord in 𝖿 if 𝖿=0). So by Theorem A
 max{ max_{|α|=1}½D²Bα·α, 𝖿²−∂B/∂M }=0 in Ω, in the viscosity sense and literally almost everywhere.
This is (3.11) with the drift and the gain written out; it says that the inequalities 3', 3'' of the source hold and that at each point one of them is an equality (in some direction). The source writes at the end of §3.3: "we did not prove that the Bellman Equation in this sense (supremum is attained at non-zero α) is necessary". (B was found explicitly later: Melas 2005, and Vasyunin–Volberg 2009 from the Monge–Ampère equation; so here the equation can also be read off from the formula.)
 *Non-uniqueness.* The function V_0=4(F−𝖿²/(1+M)) of the source solves (P): it is ≥ 0, smooth and concave on D, ∂V_0/∂M=4𝖿²/(1+M)² ≥ 𝖿² on D, so (∗) holds on D; it is affine in F, so 𝓜[V_0]=0, attained at α=(1,0,0). But V_0≠B: by Minkowski's inequality and the embedding theorem B ≤ (|𝖿|M^{1/2}+2(F−𝖿²)^{1/2})²→M𝖿² as F→𝖿², while V_0→4M𝖿²/(1+M)>M𝖿² if M𝖿≠0. (The source says that V_0 is not the Bellman function and does not satisfy the equation; the first is right, the second is
not right in the literal reading.)
 *Burkholder's inequality.* D={x=(𝖿,𝗀,F): |𝖿|^p ≤ F}, 1<p<∞, F=H=0 (gains), 𝒦={0}, 𝒞={α: |α_1|=|α_2|}, g=|𝗀|^p. 𝒞 is closed, ℝ𝒞=𝒞, and it spans ℝ³; D is convex. By Burkholder's theorem B ≤ (|𝗀|+2(p^*−1)F^{1/p})^p, so B is locally bounded. B>g in Ω by strict convexity of |t|^p (small chord α=(δ,δ,0)). No chord of 𝒞 starts at a point with F=|𝖿|^p. So B solves max{D²Bα·α: |α_1|=|α_2|, |α|=1}=0 in Ω in the viscosity sense and is the least supersolution V ≥ |𝗀|^p with (P3). ∎

**(d)** *The formula for B.* Strategies whose leaves lie on x_1=e^{x_2} correspond to step functions w, with value ⟨w^p⟩. A leaf at (m,ν)∈D with m>e^ν can be followed by the chord to the points (m±δ,ln(m±δ)), δ=(m²−e^{2ν})^{1/2}, of this curve (their mean is (m,ν)); by Jensen's inequality this does not decrease the value.
 *The exponents.* t(2−t) decreases on [1,2]. We claim 2^a(2−2^a)>(1−a)e^a for 0<a<1; then 2^a<λ, i.e. a ln 2<ln λ, ln 2/ln λ<1/a (and λ<2 gives ln 2/ln λ>1). With L=ln 2, 2·2^a−4^a−(1−a)e^a=Σ_{n≥2}c_na^n, n!c_n=n−1−(2^n−2)L^n; c_2>0, c_3>0 (2−6L³=0.0018…), and c_n<0 for n ≥ 4: s_n=(2L)^n−2L^n satisfies s_4=3.23…>3 and s_{n+1}−s_n ≥ (2L)^n(2L−1)>1 for n ≥ 4. So q(a)=Σ_{n≥2}c_na^{n−2} is concave on [0,1], q(0)=c_2>0, q(1)=4−4−0=0; hence q>0 on (0,1).
 *The solution.* (1+σ)e^{−σ} increases on [−a,0] from (1−a)e^a=1/C to 1, with derivative −σe^{−σ}>0 for σ<0. So σ(x) is well defined and continuous on D, C^∞ in Ω, σ=−a if x_1=e^{x_2}, −a<σ<0 in Ω. Let A=e^{−pa}/(1−pa)>0, τ=x_2−σ; so x_1=Ce^τ(1+x_2−τ), V_p=Ae^{pτ}(1+p(x_2−τ)). Differentiating the relation for τ: ∂τ/∂x_2=−1/σ, ∂τ/∂x_1=1/(Ce^τσ). As ∂V_p/∂τ=Ap²σe^{pτ} for fixed x_2, we get
 ∂V_p/∂x_1=(Ap²/C)e^{(p−1)τ}, ∂V_p/∂x_2=−Ap(p−1)e^{pτ}.
Both depend on τ only. Differentiating again, D²V_pα·α=(Ap²(p−1)e^{pτ}/σ)(α_2−e^{−τ}α_1/C)² ≤ 0, since σ<0 and p>1, with equality for α=(Ce^τ,1). So V_p solves (E). By x_1=Ce^τ(1+σ), V_p/x_1^p=AC^{−p}(1+pσ)/(1+σ)^p; the logarithmic derivative of this function of σ is p(1−p)σ/((1+pσ)(1+σ))>0 on (−a,0), so it increases from its value at σ=−a, which is AC^{−p}(1−pa)/(1−a)^p=1, to its value AC^{−p}=(1−a)^p/(1−pa)=K at σ=0 (here C^{−1}=(1−a)e^a is used twice). So g=x_1^p ≤ V_p ≤ Kx_1^p, with V_p=g for x_1=e^{x_2}. V_p is continuous on D, so (P3) holds; no chord starts at a point with x_1=e^{x_2} (strict convexity of exp), so (P4) is void. So V_p solves (P).
 *The estimate is false.* As λ^p>2, we can choose μ∈(1,λ) with μ^p ≥ 2; C'=1/(μ(2−μ))<C and C'>1. Let J_l=[0,2^{−l}). The infinite staircase w_∞=μ^k on [2^{−k−1},2^{−k}), k=0,1,…, has on J_l the averages ⟨w_∞⟩=Σ_{i≥0}2^{−i−1}μ^{l+i}=μ^l/(2−μ) and ⟨ln w_∞⟩=(l+1)ln μ, with quotient ⟨w_∞⟩/exp⟨ln w_∞⟩=C'. For n ≥ 1 let w_n=w_∞ outside J_n and w_n=m±(m²−e^{2ν})^{1/2} on the two halves of J_n, where m=μ^n/(2−μ), ν=(n+1)ln μ; here m>e^ν, because C'>1. Then w_n>0 has on J_n the same averages m, ν (of w_n and of ln w_n) as w_∞; hence it has the same averages as w_∞ on J_l for all l ≤ n,
and the quotient there is C'<C. On all other dyadic intervals w_n is constant. So w_n is admissible at the point (1/(2−μ),ln μ)∈Ω for every n, and ⟨w_n^p⟩ ≥ Σ_{k<n}2^{−k−1}μ^{pk} ≥ n/2. ∎

## 6. Proof of Theorem D

A dyadic step with coefficient a leads from (x,t) to (x±a,t−a²), without gain; so the generator is a²(½∂_x²−∂_t), and the supremum over a∈ℝ is 0 and attained at some a≠0 if and only if ½B_xx−B_t=0. *Facts used* (Nazarov–Vasyunin–Volberg, St. Petersburg Math. J. 33 (2022), 633–659; arXiv:2204.01336): (N1) 𝔹(x) ≥ ½[𝔹((x+τ)/(1−τ²)^{1/2})+𝔹((x−τ)/(1−τ²)^{1/2})], |τ|<1 (§2.3, (1)); (N2) 𝔹 is continuous and non-increasing, 𝔹=1 on (−∞,0] and
𝔹(x) ≤ 1/(1+x²)<1 for x>0 (§§2.2, 2.5); (N3) with Φ(s)=∫_s^∞e^{−y²/2}dy the function ϑ=𝔹∘Φ^{−1} is concave on (0,√(2π)) (§2.4).

*Step 1.* Suppose that B is a viscosity solution of ½B_xx−B_t=0 in an open set G⊂{0<x<√3·√t}, (x_0,t_0)∈G, s_0=x_0/√t_0∈(0,√3). Let κ∈C² touch ϑ from below at σ_1=Φ(s_1), s_1 close to s_0. Then φ(x,t)=κ(Φ(x/√t)) touches B from below at (s_1√t_0,t_0)∈G. With s=x/√t and χ=κ∘Φ we have ½φ_xx−φ_t=(χ''+sχ')/(2t), χ'=−κ'e^{−s²/2}, χ''=κ''e^{−s²}+sκ'e^{−s²/2}, so ½φ_xx−φ_t=κ''e^{−s²}/(2t). Hence κ''(σ_1) ≤ 0; in the same way
κ''(σ_1) ≥ 0 if κ touches from above. By (2a) for ϑ and −ϑ, ϑ is affine near Φ(s_0): 𝔹=pΦ+q on an open interval J, s_0∈J⊂(0,√3), and p ≥ 0 since 𝔹 is non-increasing.
*Step 2: p≠0.* If p=0, then ϑ is constant on Φ(J). Being concave and non-decreasing, ϑ is then constant on Φ(J) and everywhere to the right of it; but ϑ=1 on [Φ(0),√(2π)). So 𝔹=1 on J, contrary to (N2).
*Step 3: p>0 is impossible.* Let U(x,t)=Φ(x/√t); it satisfies U_t=½U_xx. For small τ the points (s_0±τ)/(1−τ²)^{1/2} lie in J, and (N1) gives Φ(s_0) ≥ ½(U(s_0+τ,1−τ²)+U(s_0−τ,1−τ²)). By Taylor's formula the right side is, at (s_0,1),
 U+τ²(½U_xx−U_t)+τ⁴(½U_tt−½U_xxt+U_xxxx/24)+O(τ⁶)=U−(τ⁴/12)U_xxxx+O(τ⁶),
since U_tt=¼U_xxxx, U_xxt=½U_xxxx. From U_x(x,1)=−e^{−x²/2} we get U_xxxx(x,1)=(x³−3x)e^{−x²/2}<0 for 0<x<√3. So the right side exceeds Φ(s_0) for small τ≠0, a contradiction. ∎

For x>√3·√t one has 𝔹=cΦ(x/√t) (same paper, §2.6), a classical solution. The reason for the failure is the same as in Theorem B (iv): by Step 3 one long step is better than any number of short ones replacing it, so the gain of long steps is not seen by the infinitesimal equation.

## 7. How this bears on N012, and what stays open

The two "we do not know" of the source are answered for the reading it proposes. *Necessity:* missing smoothness of B is not an obstacle; B satisfies the equation in the viscosity sense (and, when all chord directions are allowed, literally almost everywhere) as soon as all moves are internal and gains are additive, in particular on convex state spaces. *Sufficiency:* under the same hypotheses a solution (even a supersolution) gives the estimate, so solvability *is* equivalent to the original problem, but it does not single out the Bellman
function, which is the least solution. Two things can break each implication: long moves whose segment leaves the state space, and gains of long moves that short ones cannot collect. For the problems treated in the source: necessary and sufficient for Theorem 2.1, the two-weight inequality, the Carleson embedding and Burkholder's inequality; not sufficient for the inverse Hölder inequality. (There the source passes from the state space with constant c to the one with constant c², which contains all segments between admissible points; C(d) shows that some enlargement is unavoidable.)
In general the equation belongs to the problem with internal moves only: Theorem A applies to it for every D. For the strip in B(i) the least solution is b_ε, the Bellman function of BMO with *all* intervals (Slavin–Vasyunin, Theorem 2c; that it is the minimal locally concave function is also contained in the reference IOSVZ of the sheet), and the dyadic Bellman function is larger: it is b_δ|_D with δ=δ(ε)>ε for ε<√2 ln 2, another solution of the same equation with the same boundary values, and +∞ off the parabola for ε ≥ √2 ln 2 (Theorem 2d; constants ≤ ε).
*Open:* for which non-convex state spaces the equation characterizes the dyadic Bellman function; uniqueness classes for (P).

## 8. Literature

*Read:* the source (author version; §§1.1, 2.3, 3.1–3.3, 4.1, 5); Slavin–Vasyunin, arXiv:0709.4332 (Theorems 1c, 1d, 2c, 2d); Nazarov–Vasyunin–Volberg, arXiv:2204.01336, §§1–2; Vasyunin–Volberg, arXiv:0803.2247 (introduction, Theorems 1–2); Vasyunin 2003 (Theorem 1_∞). *Searched (15:45–16:13 PT):* several web searches (viscosity solutions and least supersolutions in the Bellman function method; necessity and sufficiency of the Bellman equation; dyadic inverse Hölder exponents); nothing on the question of N012 was found.
| Claim | Verdict |
|---|---|
| Theorem A | NEW AS FAR AS WE CAN TELL as an answer to the question; the method (value functions are viscosity solutions, bump argument, minimality) is standard (Crandall–Ishii–Lions), and for F=H=0 it is the known theory of the concave envelope (Oberman 2007). That minimal locally concave functions satisfy the equation almost everywhere is noted by Paata Ivanisvili, Stolyarov, Vasyunin, Zatitskiy (reference ISVZ of the sheet) |
| Theorem B (i) | KNOWN in substance: b_ε, the staircase function and √2 ln 2 are in Slavin–Vasyunin; the reading as failure of sufficiency is ours |
| Theorem B (ii)–(iv) | elementary examples; not found in the literature |
| Theorem C (a), (b) | the formulas for B are known (source §2.3.5; Vasyunin–Volberg 2007); the statements on arbitrary supersolutions were not found |
| Theorem C (d) | 1/a and K=(1−a)^p/(1−pa) are Vasyunin's sharp exponent and constant for weights with the condition on *all* intervals (2003, Theorem 1_∞, where a=s_+), which also confirms V_p; the comparison with the dyadic staircase was not found, but may be known |
| Theorem D | the version for classical solutions is item (A) of the sheet N034 (verified in this project); the viscosity version is a small extension |

## 9. Steps an auditor should attack hardest

1. Theorem A, (1)⇒(2)(iii): the modified function v satisfies the *discrete* inequality for long moves that start in Q'. It uses Lemma 1 for v on whole segments, (I), and (P3) for v.
2. Lemma 1, Step 1: restriction of viscosity supersolutions to lines (penalization in the orthogonal directions); (2b) and the sign of the drift term.
3. The standing hypothesis "B>−∞, locally bounded from below in Ω" (automatic if g is finite on D and locally bounded from below in Ω), and the regularity step (i) when 𝒞≠ℝ^d.
4. Theorem B (ii): the alternative (A)/(A'), the stopping rule for Y (one end of the chord may stay in M), and the two different majorants of g used off N and on N.
5. Theorem B (i), Theorem C (d): that b_ε, V_p have all properties required in (P), with the upper boundary removed; the inequality ln 2/ln λ<1/a.
6. Theorem C (b): the infimum over the group T_λ, and the limit p→1 in the slope estimate.
7. Theorem D uses (N1)–(N3) from the source paper.

## 10. Other targets considered

N019 (first choice, dropped after the literature check): a precise answer is public. A. Tkachman, MathOverflow question 496561 (June 2025), states with a sketch of proof that a positive dyadic operator with coefficients Δ_Q is bounded from L^p(μ) to L^p(ν) if and only if Δ_Q=α_Q^{1/p}β_Q^{1/p'} with α, β Carleson with respect to μ, ν, for arbitrary measures, and remarks that this gives "endless variants of bump conditions". So "A_2 bumped by Carleson sequences" makes sense for all measures and is
necessary and sufficient for sparse operators; this should be recorded on the sheet N019. N010, N027: research level. N016, N028: no precise statement in sight. N026: no mechanism for exact equality. N021: covered by a recorded claim. N029, N033, N034: what is left concerns constants or exact values.

## 11. Proposed sheet text

```latex
\section{Our progress}
claimed, audit pending

\begin{quote}
\textbf{Answer.} Read the Bellman equation as in \cite{NTV01}: the supremum is $0$ and is attained at a non-zero control; for non-smooth functions in the viscosity sense. A move $x\to x\pm\alpha$ is \emph{internal} if its open segment lies in the interior $\Omega$ of the state space; on a convex state space all moves from points of $\Omega$ are internal. The gain is \emph{additive} if a long move gains at most $\int_{-1}^1(1-|t|)f(x+t\alpha,\alpha)\,dt$, where $f$ is the infinitesimal gain (similarly for drifts).
\begin{itemize}
\item[(A)] If all moves from points of $\Omega$ are internal and gains are additive, the equation is necessary \emph{and} sufficient: the estimate holds if and only if the equation, with the natural side conditions (majorant of the bonus, lower semicontinuity at the boundary along moves), has a solution. The Bellman function is then the least solution; no smoothness is assumed. The solution is in general not unique.
\item[(B)] Neither hypothesis can be dropped, for either implication. For example, for dyadic $\mathrm{BMO}$ with constant $\varepsilon$, $\sqrt2\ln2<\varepsilon<1$, the equation for $\sup\langle e^\varphi\rangle$ has a finite smooth solution on the whole state space $x_1^2\le x_2<x_1^2+\varepsilon^2$ with the right boundary values, but the estimate is false (the function and the threshold are from \cite{SV}). On a comb-shaped planar domain there is a finite Bellman function that does not satisfy its equation.
\item[(C)] For the problems treated in \cite{NTV01}: the equation is necessary and sufficient for Theorem~2.1 and for the two-weight inequality (3.1), although their state spaces are not convex (there $8(\log x_2-x_1)$ and $16\sqrt{uv}-4uv$ are the least non-negative supersolutions), and, by (A), for the Carleson embedding theorem, where the necessity of (3.11) was left open, and for Burkholder's inequality. It is not sufficient for the inverse H\"older inequality of \S3.2: for every $A_\infty$ constant $C>1$ there is an interval of exponents $p>1$ for which the equation has a smooth solution $V$ on $e^{x_2}\le x_1<Ce^{x_2}$ with the right boundary values and with $x_1^p\le V\le Kx_1^p$, but the dyadic inequality with exponent $p$ is false.
\item[(D)] The dyadic Chang--Wilson--Wolff function $\mathbb B(x/\sqrt t)$ of \cite{NVV} is a viscosity solution of its equation $\frac12B_{xx}=B_t$ on no open subset of $\{0<x<\sqrt3\,\sqrt t\}$.
\end{itemize}
\end{quote}
\emph{Open:} for which non-convex state spaces the equation characterizes the dyadic Bellman function. The methods in (A) are standard in the theory of viscosity solutions; the statement is new as far as we can tell.

% bibliography entries to add
\bibitem{SV} L.~Slavin and V.~Vasyunin, \emph{Sharp results in the integral-form John--Nirenberg inequality}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{363} (2011), no.~8, 4135--4169; DOI 10.1090/S0002-9947-2011-05112-3; arXiv:0709.4332.
\bibitem{NVV} F.~Nazarov, V.~Vasyunin and A.~Volberg, \emph{On a Bellman function associated with the Chang--Wilson--Wolff theorem: a case study}, St.\ Petersburg Math.\ J. \textbf{33} (2022), no.~4, 633--659; DOI 10.1090/spmj/1719; arXiv:2204.01336.
```

Further references used above: V. Vasyunin, *The sharp constant in the reverse Hölder inequality for Muckenhoupt weights*, St. Petersburg Math. J. 15 (2004), no. 1, 49–79, DOI 10.1090/S1061-0022-03-00802-1; V. Vasyunin, A. Volberg, *Monge–Ampère equation and Bellman optimization of Carleson embedding theorems*, Amer. Math. Soc. Transl. Ser. 2, 226 (2009), 195–238, DOI 10.1090/trans2/226/16, arXiv:0803.2247; A. Melas, *The Bellman functions of dyadic-like maximal operators and related inequalities*, Adv. Math. 192 (2005), 310–340,
DOI 10.1016/j.aim.2004.04.013; M. Crandall, H. Ishii, P.-L. Lions, *User's guide to viscosity solutions of second order partial differential equations*, Bull. Amer. Math. Soc. 27 (1992), 1–67, DOI 10.1090/S0273-0979-1992-00266-5; A. Oberman, *The convex envelope is the solution of a nonlinear obstacle problem*, Proc. Amer. Math. Soc. 135 (2007), 1689–1694, DOI 10.1090/S0002-9939-07-08887-9.
