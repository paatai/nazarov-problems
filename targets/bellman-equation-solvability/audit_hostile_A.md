Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N012: is solvability of the interpreted Bellman equation necessary, and is it sufficient?)

Audited file: `constructor_A.md`, md5 `f63d01f05211c063f54fc7f3c01c2dcf` (unchanged from the start to the end of this audit). Sheet: md5 `c2c92491a9ac1e891fc9e8a358f0e92c`.
Audit started 16:25 PT, first version saved 16:33 PT, final version 16:51 PT, 21 December 2026. The blind reconstruction was not opened.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem A | VALID WITH FIXES (F1: a test function in Lemma 1(b) is only C¹; F2: wording of (P3)). Both minor, repairs complete | PARTLY KNOWN: method standard, the case without gains is close to Oberman and Oberman–Ruan; as an answer to N012, with gains, drifts and long moves, NEW AS FAR AS WE CAN TELL |
| Theorem B (i)–(iv) | VALID WITH FIXES (F2, F3). All four examples are correct for the definition of "necessity" that is given there. But that definition is not "solvability is necessary", see F3 | (i) KNOWN in substance (Slavin–Vasyunin); (ii)–(iv) elementary, not found |
| Theorem C (a), (b) | VALID | formulas for B known; minimality among viscosity supersolutions not found |
| Theorem C (c) | VALID WITH FIXES (F5: one sentence for Burkholder; F6: (3.11) is misprinted in the source) | consequence of Theorem A; for the Carleson embedding B is known explicitly |
| Theorem C (d) | VALID as stated (half-open domain); F4 gives the statement for the closed domain of the source | PARTLY KNOWN: V_p is Vasyunin's function, Theorem 2_∞ of his 2003 paper; the comparison with the dyadic problem not found |
| Theorem D | VALID | PARTLY KNOWN: the decisive computation is in Nazarov–Vasyunin–Volberg, §2.6 |
| Title of the report and proposed sheet text, item (B) | NOT ACCEPTABLE AS WRITTEN (F3): "in general it is neither necessary nor sufficient" and "neither hypothesis can be dropped, for either implication" are false if the implication is "estimate ⇒ solvable", which is how item (A) states it. The corrected text is in `code_audit_A/n012_text.tex` | |

No fatal error was found. Everything named in the task was checked; Section 9 lists what was not opened.

## 2. The question and the reading (point 1 of the task)

One text copy of the source was read completely; a second, independent copy was compared at the decisive places (§3.3 with (3.11), p. 24, §5). The quotations in the report and on the sheet are exact. Relevant places:
- §2.3.4: (2.7) is "not well defined"; "to get the equation one has to require, for example that supremum is attained at some α≠0"; "if B is C²-smooth, then the Bellman function *must* satisfy this equation. However, […] it does not make a lot of sense proving that the Bellman equation is necessary"; §2.3.5: solutions are not unique (add linear functions).
- §3.3, p. 24: "we did not prove that the Bellman Equation in this sense (supremum is attained at non-zero α) is necessary."
- §5, fifth bullet: "its solvability is not equivalent to our original problem. We do not know if it is necessary, because we do not know apriori that B is smooth, and we do not know if it is sufficient."

*Is (E) a fair reading?* Yes. For V∈C² and a control (α,β) the expression is q(α)+l(β), q homogeneous of degree 2, l of degree 1. If its supremum is 0, then q ≤ 0, l ≤ 0, and the value 0 at (α,β)≠0 means q(α)=0 with α≠0 or l(β)=0 with β≠0; so the reading of the source is exactly 𝓜[V]=0. For non-smooth V the viscosity sense is the standard one for Bellman equations. It is also not foreign to the source: its reference [6]
(Krylov) replaces the Bellman equation for controls in an unbounded set by the *normed* Bellman equation sup_α m(α)[L^αv+f^α]=0 (Chapter 6); with m=1/|α|², 1/|β| for the non-zero controls this is (E). This credit is missing in the report. The restriction "solution only where V>g" is natural too: the source says that the bonus does not enter the equation but gives an inequality; in the five problems of the source {B>g}=Ω.

*What is answered.* (i) Is the true Bellman function a solution: yes if all moves from Ω are internal and gains are additive, no in general. (ii) Does solvability imply the estimate: yes under the same hypotheses, no in general, and not for the inverse Hölder inequality of the source. Does a solution identify the Bellman function: only as the least solution, also on convex domains. (iii) Is *solvability* necessary for the estimate: yes, always (Proposition N below; not in the report).
Not answered: for which non-convex domains the equation characterizes the dyadic Bellman function; uniqueness classes. The sheet text says this.

## 3. Theorem A, line by line

*Lemma 0.* Correct. B>−∞ is needed (and assumed) to exclude ∞−∞ in (∗). Finite trees, so no measurability question.

*Lemma 1, Step 1 (restriction to lines).* Correct. After subtraction of (t−t_0)⁴ the contact is strict. min(v−Ψ_η) ≤ 0 gives |y'_η|² ≤ Cη and u(t*) ≤ ψ(t*) for limit points, so y_η→z+t_0e, an interior point. Ψ_η has the derivatives ψ'(t_η), ψ''(t_η) in the direction e. 𝓜 ≤ 0 at y_η is used for the single direction e; f, h are continuous. The sign of the drift term is right: −∇Ψ·e+h ≤ 0.
*Step 2.* (2a), (2b) correct; the function ψ in (2b) exists since only ψ'<0 and a small value at t_3 are required.
*Step 3 (a).* P''=2f(x+tα,α) is continuous, so χ−P∈C². Taylor's formula with integral remainder gives the weight 1−|t|. Correct.
*Step 3 (b).* **Gap (F1).** Here P'=h(x−β+tβ,β) is only continuous, so χ+P is only C¹, but Step 1 is proved for ψ∈C². (A C¹ function need not have a C² minorant with the same value and slope: −|t|^{3/2}.) Repair: replace P by a function with polynomial derivative, F1 below. In all applications h is constant along drifts, so nothing else changes.

*(3)⇒(1).* Rescaling: s²∫_{−1}^1(1−|t|)f(x+tsα,α)dt=∫_{−s}^s(s−|τ|)f(x+τα,α)dτ, increasing in s because f ≥ 0. The limits use continuity or (P3). The integral may be +∞; then no V exists, and by (1)⇒(2) B is not finite, so there is no contradiction. V∈C(Ω) gives local boundedness. Correct; (G1) is not used.

*(1)⇒(2), (i).* Midpoint concavity along the directions of 𝒞, local boundedness, Bernstein–Doetsch: concave on segments, Lipschitz along 𝒞 with uniform constants; as 𝒞 contains a basis, B is locally Lipschitz. (P3): the chords with centre x+½(1+s)α and half-length ½(1−s)|α| are internal and hence admissible by (I); b(s_n)−b(1) ≥ 2^{−n}(b(0)−b(1)); b is concave on [0,1), so the limit exists. Drifts: B(x−sβ) ≥ B(x−β)+H ≥ B(x−β). Correct.
*(ii)* Correct with (G1) at the fixed point x_0 only.
*(iii)* This is the heart (item 1 of the report's list). Checked: {B>g} is open (g usc, value −∞ allowed, then c may be +∞ and one takes any small ε); |x−x_0|⁴ does not change the 2-jet; 𝓜[φ] is continuous because the maxima are over compact sets; v=B on the annulus ϱ/2 ≤ |x−x_0| ≤ ϱ, so v∈C(Ω); a function touching v from below touches B or φ−ε; in the second case D²ψ ≤ D²φ and ∇ψ=∇φ; Q⊂Ω is compact, so v=B near D∖Ω.
The end can be shortened: v satisfies (P1), (P3), it satisfies (P4) because v=B on D∖Ω and v ≤ B, and it is a supersolution; so (3)⇒(1) applied to V=v gives B ≤ v at once. Long moves from Q' are covered because Lemma 1 is used on their whole segments. No circularity.
*(iv)* Correct (Aleksandrov; "twice differentiable" means a second order Taylor expansion).
*Unbounded D, D∖Ω, 𝒞≠ℝ^d:* all arguments are local in Ω or along one segment; no compactness of D is used. If D is convex, [x,y)⊂Ω for x∈Ω, y∈D, so (I) is no restriction there.
*Non-uniqueness example* c(x_2−x_1²): correct.

*Two simplifications (proved here, optional).*
(1) "Locally bounded from above" in (1) is automatic: if B<∞ on D, B is concave on segments of the directions of a basis e_1,…,e_d∈𝒞 in Ω. If w is concave on [−2ϱ,2ϱ] and w ≥ −m, then w(t) ≤ 2|w(0)|+m for |t| ≤ ϱ. Apply this successively in the directions e_1,…,e_d.
(2) *Bounds.* For M:D→ℝ locally bounded from above in Ω: B ≤ M if and only if (P) has a solution V ≤ M. (If B ≤ M, take V=B; if V ≤ M, then B ≤ V.) This is the form that matches estimates with constants, and it is in the sheet text.
(3) *(P4) is not a hidden discrete hypothesis on convex domains.* Let D be convex, gains additive, V and the gains continuous on D, V a supersolution in Ω. For x∈D∖Ω and a move x→x±α put y_s=(1−s)y+sx_0 with x_0∈Ω. For s>0 the points x_s, (x±α)_s lie in Ω and (1−s)α∈𝒞, so V(x_s) ≥ ½(V((x+α)_s)+V((x−α)_s))+F(x_s,(1−s)α); s→0 gives (P4). Same for drifts. In the sheet text.

**Proposition N (solvability is always necessary; auditor's addition).** *Let all internal moves from points of Ω be admissible (perhaps also others), let (G1) hold, and let g be finite on D and locally bounded from below in Ω. If B is finite on D and locally bounded in Ω, then (P) has a solution. The least solution of (P) is the Bellman function B_0 ≤ B of the problem in which the moves from points of Ω are the internal ones only, with the gains F_0=min(F,∫_{−1}^1(1−|t|)f(x+tα,α)dt), H_0=min(H,∫_0^1h(x−tβ,β)dt).*
*Proof.* Fewer moves and smaller gains: B_0 ≤ B. The reduced problem satisfies (I) and (G2), and (G1), because by homogeneity and continuity the integrals are f(x,α)+o(|α|²), h(x,β)+o(|β|). g ≤ B_0 ≤ B, so B_0 is finite and locally bounded, and Theorem A applies to it. (P1)–(P4) are the same conditions for both problems: (P2) involves only f, h, g, (P3) only internal moves (F2), (P4) only moves that start in D∖Ω, which were not changed. ∎
So what can fail without (I) or (G2) is that B *itself* is a solution, and that a solution bounds B (it bounds B_0). The report has half of this in its §7 ("the equation belongs to the problem with internal moves only").

## 4. Theorem B

**(i)** The formulas for ∂b_ε, D²b_ε were derived by hand and checked symbolically: with u=x_1+r−ε, D²b_εα·α=−κ(α_2−2(u+ε)α_1)², κ=e^u/(4r(1−ε))>0. b_ε=e^{x_1} at r=ε. (P3) by continuity; (P4) void since x_2±α_2 ≥ (x_1±α_1)² with x_2=x_1² forces α=0. So b_ε solves (P). *B=+∞ at (a,3a²):* the geometric variable has mean 1 and variance 2; on J_m the averages of φ_n are a(m+1), a²(m+1)²+2a² for all m ≤ n; 2a²<ε²; 0<2a², so the point is in Ω; ⟨e^{φ_n}⟩ ≥ Σ_{k<n}2^{−k−1}e^{ak} ≥ n/2 for e^a ≥ 2. The interval ln 2 ≤ a<ε/√2 is non-empty exactly for ε>√2 ln 2. Correct. Slavin–Vasyunin, Theorem 2d, gives B=+∞ at *all* points off the parabola for constants ≤ ε, ε ≥ √2 ln 2.
B>−∞ and local lower bound: chord with half-length √(x_2−x_1²) in the direction (1,2x_1), internal. (I) fails, (G1), (G2) hold.

**(ii)** Checked by hand and on a grid (step 1/12, all grid chords): D is compact and connected, g is usc, U=−4−x_2² is a concave majorant of g, −|x|² too (13<20). *Alternative (A)/(A')*: if no end has second coordinate ≥ 1, the end outside M lies in O, |α_1| ≥ 3/2, the other end has |first coordinate| ≥ 1, hence is in O; both have first coordinates of modulus ≥ 2 and of different sign, so |α_1| ≥ 2+|Y_1|. *Stopping:* Y∈M because every earlier chord has both ends in M; E Y=x (bounded stopping time). *Two majorants:* they are used at the same node, one per event, and each is concave, so the conditional payoff after the chord is at most the average of the majorant at the two ends.
(A): −|Y|²−|α|² ≤ −Y_1²−Y_2²−(2+|Y_1|)² ≤ −4−Y_2²−4|Y_1|. Leaf: −20 ≤ −7. N: −4−Y_2²−α_2². Then S ≥ ½(1−x_2)² on N, S ≥ 4|Y_1| off N, and E|Y_1| ≥ |x_1|. So B ≤ −4−x_2²−(1−x_2)²|x_1| on M, equality at x_1=0 by the chord to (±2,y). φ=−4−x_2²−x_1² touches from above at (0,y), 𝓜[φ]=−1. Correct. Grid: 0 violations of the alternative among 21348 chords, minimal slack of the bound 0, attained at x_1=0.
Note that U solves (P). So (P) *is* solvable in this example, in agreement with Proposition N.

**(iii)** Correct: (1−|x|)-scaled chords have gain 1/16 at every point of (−1,1). **(iv)** Correct: |α| ≤ 1, so F ≤ α² and the value is ≤ E X²−x²; B ≥ (1−|x|)⁴; B is concave, so continuous; a solution of V''=0 on (−1,1) with boundary limits 0 vanishes. (V=0 and V=1 solve (P) here.) In (iii), (iv) D is convex, so (I) holds and only (G2) fails; (G1) holds with f=0.

## 5. Theorem C

**(a)** By hand: on the line x+s(1,x_2) the quotient is c(1+s)e^{−s} ≤ c<C and >1 between the two zeros of e^s−c(1+s); f=4/(1+s)²; P=−8 ln(1+s); the concave function V+P is ≥ P(s_±) at the ends; Σλ_±s_±=0 gives V(x) ≥ 8 ln c. W is a classical solution, with the discrete inequality −4 ln(1−t²) ≥ 4t². Boundary points correct. Lemma 1, Step 3 is used on an open interval; the argument is local. VALID. Numerically the random walk on this line gives 8 ln c up to 10^{−5}.

**(b)** By hand: T_λ preserves Ω, segments, |α_1α_2|; the infimum over λ keeps the internal discrete inequality and is a function w(p), p=√(uv); radial chords give G=w+4p² midpoint concave, G ≥ 0, so concave; tangential chords stay in Ω for τ<1 and give G(p)−G(p') ≥ 8(p²−p'²); concavity transfers the slope 8(p+p')→16 from p',p→1 to the left; G(0+) ≥ 0. So w ≥ 16p−4p². Second differential −2p(a_1−a_2)²−4p²a_1a_2+4p²|a_1a_2|: checked. Discrete inequality: checked. Boundary uv=0, uv=1: checked. VALID. Independent check: dynamic programming with *only* the two families of internal chords converges to 16p−4p² (error 0.47, 0.24, 0.12 for 50, 100, 200 points).

**(c)** *Carleson embedding, as stated in §3.3.* State (F,𝐟,M), process x^{n+1}=x^n+α ξ^n plus the drift in M; "key property 3" with 0 ≤ ΔM ≤ M is the drift inequality followed by the chord inequality; two consecutive drifts equal one. A leaf can be completed by admissible data (φ constant or two-valued, μ_J=M|J|), and truncation gives the converse, so B is the Bellman function of the source. D is convex, 𝒞=ℝ³, 𝒦={(0,0,m):m ≥ 0}, h=m𝐟² constant along drifts, so (I), (G1), (G2) hold. B ≤ 4F, B>0 in Ω. Theorem A applies. VALID. Independent check: the explicit formula of Melas and Vasyunin–Volberg (arXiv:0803.2247, (1.6)–(1.7)) has largest eigenvalue of D²B equal to 0 (10^{−15}) and B_M>𝐟² at random points.
*(3.11) is misprinted in the preprint of the source (F6):* it reads sup_α{½Σ∂²B α_jα_k+(∂B/∂M)α_4}=0, without the gain 𝐟²α_4 and with the wrong sign, although 3', 3'' below it are right.
*V_0=4(F−𝐟²/(1+M)).* It solves (P), it is affine in F, and its Hessian is degenerate also in the plane (𝐟,M) (kernel (𝐟,1+M)). So the remark of the source, p. 24, that it "does not satisfy the Bellman equation" is not right in the literal reading. V_0≠B near F=𝐟²: the estimate by Minkowski's inequality is correct.
*Burkholder, as stated in §4.1.* D={|𝐟|^p ≤ F} convex, 𝒞={|α_1|=|α_2|} closed, symmetric, spans ℝ³; no chord starts at F=|𝐟|^p; B>g in Ω; B ≤ (|𝐠|+2(p*−1)F^{1/p})^p: ‖g−𝐠‖ ≤ (p*−1)‖f−𝐟‖ ≤ 2(p*−1)F^{1/p}. Theorem A applies. One sentence is missing (F5): that finite trees with the bonus |𝐠|^p at leaves with F>|𝐟|^p give the function of the source.

**(d)** By hand and symbolically: n!c_n=n−1−(2^n−2)L^n; c_2=0.0195, 3!c_3=0.00185, s_4=14L⁴=3.2317>3, s_{n+1}−s_n ≥ (2L)^4(2L−1)=1.43>1 for n ≥ 4; q is concave on [0,1], q(0)>0, q(1)=0. So 1<ln 2/ln λ<1/a. Derivatives of V_p, D²V_pα·α=(Ap²(p−1)e^{pτ}/σ)(α_2−e^{−τ}α_1/C)², V_p/x_1^p increasing from 1 to K: all correct (1+pσ>0 because p<1/a). Staircase: averages μ^l/(2−μ), (l+1)ln μ, quotient C'=1/(μ(2−μ))∈(1,C); the truncation keeps both averages; ⟨w_n^p⟩ ≥ n/2. VALID.
*Closed domain (F4).* In the source the domain is Ω_c={1 ≤ x_1e^{−x_2} ≤ c}. There moves start at the upper boundary, and (P4) is a discrete condition. For p>ln 2/ln λ no finite V satisfies it: the staircase with μ=λ runs on the upper boundary and gives V ≥ Σ2^{−k−1}λ^{kp}=∞. So on Ω_c problem (P) has no solution, and the failure of sufficiency must be stated for the *equation* and the bounds 1, 2 of the source, not for (P).
This is possible in a clean form: a=a(C) is continuous, so p<1/a(c') for some c'>c; the function V_p for c' is C^∞ near every point of Ω_c off the lower boundary, solves (E) there, has the right boundary values and x_1^p ≤ V ≤ K'x_1^p. In the sheet text. The same remark applies to B(i), and the report makes it there.

## 6. Theorem D

*Facts.* (N1) is (1) in §2.3 of arXiv:2204.01336, for τ∈(−1,1). (N2): §2.2 (continuity), §2.5 (𝔹 ≤ 1/(1+x²)). (N3): §2.4, for all supersolutions, smooth or not (by convolution). All as quoted. *Proof.* ½φ_xx−φ_t=κ''(Φ)e^{−s²}/(2t): checked. A solution gives 𝔹=pΦ+q on an interval J∋s_0, p ≥ 0; p=0 contradicts (N2) by concavity and monotonicity of ϑ; p>0 contradicts (N1), since the mean of Φ after a small step τ is Φ(x)+τ⁴x(3−x²)e^{−x²/2}/12+O(τ⁶) (checked by series expansion). Strictly inside (0,√3), as claimed. VALID. Credit: that Φ violates the Bellman inequality for small τ if 0<x<√3 is stated in §2.6 of that paper; item (A) of the sheet N034 is the version for pieces αΦ+β.

## 7. Literature (own search: arXiv, publishers' pages, web, references of the papers)

Searched: viscosity solutions together with Bellman function, dyadic, martingale inequality, square function; least supersolution and necessity or sufficiency of the Bellman equation; viscosity characterization of concave, biconcave, directional and rank-one envelopes; value functions of discrete martingale control and of control with unbounded coefficients; dyadic reverse Hölder exponents; non-convex Bellman domains. Opened (relevant passages): the source (complete); arXiv 0709.4332, 0803.2247, 1006.2633, 1106.3899, 1412.5350, 1501.00097, 1605.03155, 1801.03383, 1809.06469, 1710.01346, 2204.01336, 2305.03523; Vasyunin 2003.

- *Discrete level.* That the discrete main inequality with an obstacle is solvable if and only if the estimate holds is known in many cases (Burkholder; Nazarov–Vasyunin–Volberg §2.3; Holmes–Volberg, arXiv:1809.06469, Theorems 1.5, 1.6: "necessary and sufficient for the solvability of the obstacle problem").
- *From infinitesimal to discrete on convex domains* for smooth or distributional supersolutions: the source, pp. 17 and 22; "verification theorems" for smooth solutions on convex domains: Vasyunin–Volberg, arXiv:1006.2633, §5. That B satisfies the equation is there a "supposition" that leads to the candidate (arXiv:0803.2247, §2, II).
- *Viscosity solutions.* Crandall–Ishii–Lions; value functions of singular control problems: standard. Without gains: **A. Oberman, Proc. AMS 135 (2007)**, and **A. Oberman, Y. Ruan, Arch. Ration. Mech. Anal. 224 (2017), 955–984, Theorem 2.13**: for a closed-under-sign set of directions that spans, the directionally convex envelope is the unique viscosity solution of max{u−g,−λ_𝒟(D²u)}=0 on a bounded domain, under a condition that gives continuity up to the boundary. Up to boundary conditions this is Theorem A for F=H=0, with Burkholder's restricted concavity as a special case. *This credit is missing in the report and must be on the sheet.* Related: Blanc–Rossi, J. Math. Pures Appl. 127 (2019) (games with small steps for λ_j(D²u)=0).
- *BMO-type domains.* In arXiv:2305.03523 (reference ISVZ of the sheet), Theorem 2.2.3 and the text after (2.2.3): minimal locally concave functions are affine along a segment through every interior point, and the homogeneous Monge–Ampère equation holds almost everywhere. Stolyarov–Zatitskiy, §7, call duality for dyadic problems on domains an open direction.
- *Non-convex dyadic problems.* Slavin–Vasyunin, Trans. AMS 363 (2011), §5.5: all b_δ, δ ≥ ε, are candidates on the same strip and the dyadic function is b_{δ(ε)}, δ(ε)>ε. Slavin–Vasyunin, IMRN 2016, no. 13, 4078–4102 (arXiv:1501.00097): since the strip is not convex, local concavity must be strengthened to "α-concavity". So the failure of sufficiency for the dyadic BMO is implicit in the literature; the report says "known in substance", which is right.
- *C(d).* V_p agrees with Vasyunin's B_max(x;p,C) (Theorem 2_∞ of the 2003 paper) to 40 digits. Dyadic and non-dyadic critical exponents are known to differ for A_1 (Melas 2005). The threshold ln 2/ln λ for the dyadic A_∞ condition was not found.
- *Viscosity sense for the harmonic analysis Bellman equation, or the general question of N012:* not found.

## 8. Fixes (exact replacement text)

**F1** (Lemma 1, Step 3, last two sentences). Replace "(b) Let u(t)=v(x−β+tβ), P'(t)=h(x−β+tβ,β). In the same way (2b) shows that u−P is non-decreasing. So v(x)−v(x−β)=u(1)−u(0) ≥ ∫_0^1h(x−β+tβ,β)dt." by:
"(b) Let u(t)=v(x−β+tβ) and k(t)=h(x−β+tβ,β) for t in a compact interval T' that contains [0,1] in its interior and is mapped into Ω. Let δ>0, and let P be a polynomial with k−δ ≤ P' ≤ k on T'. If χ∈C² touches u−P from below at an interior point t_0 of T', then χ+P∈C² touches u from below, so −χ'(t_0)−P'(t_0)+k(t_0) ≤ 0 and χ'(t_0) ≥ 0. By (2b) u−P is non-decreasing. So v(x)−v(x−β) ≥ P(1)−P(0) ≥ ∫_0^1k(t)dt−δ. Let δ→0."

**F2** ((P3) in the definition of (P)). Replace "whenever an admissible move leads from x∈Ω to y∈D∖Ω" by "whenever an internal admissible move leads from x∈Ω to y∈D∖Ω". (In Theorem A nothing changes. In Theorem B (i), (ii) the segment of a long chord may leave D near y, and then the old condition has no meaning.)

**F3** (title; heading of Theorem B; §7; §11(B)). Title: replace "in general it is neither necessary nor sufficient" by "in general a solution need not give the estimate, and the Bellman function need not be a solution (although (P) is still solvable whenever the estimate holds)". Theorem B, heading: replace "(neither (I) nor (G2) can be dropped, for either implication)" by "(without (I) or (G2) a solution need not give the estimate, and B need not be a solution)"; add at the end of the definition of *necessity*: "This is the question whether B solves the equation. That (P) has *some* solution if the estimate holds is always true if all internal moves are admissible, (G1) holds and g is finite and locally bounded from below." §7: add Proposition N. §11: use the text of this audit.

**F4** (C(d), and the sheet). Add: "On the closed domain {e^{x_2} ≤ x_1 ≤ Ce^{x_2}} of the source take V_p for a constant C_1>C with p<1/a(C_1): it is C^∞ and solves (E) at all points with x_1>e^{x_2}, also on the upper boundary, has the values x_1^p on the lower one and satisfies x_1^p ≤ V ≤ Kx_1^p; the inequality with exponent p is false. (P4) on the upper boundary is a discrete condition that no finite function satisfies for these p."

**F5** (C(c), Burkholder). Add: "B is the Bellman function of the source: a leaf (𝖿,𝗀,F) with |𝖿|^p<F can be followed by the chord to (𝖿±δ,𝗀±δ,|𝖿±δ|^p), where ½(|𝖿+δ|^p+|𝖿−δ|^p)=F, which does not decrease the value because |t|^p is convex; conversely, truncate the Haar expansions."

**F6** (C(c)). Replace "This is (3.11) with the drift and the gain written out" by "This is (3.11) with the gain 𝖿²α_4, which is missing in the preprint of the source, and with the sign of the drift corrected".

**F7** (§8 and the sheet). Add the credits: Krylov, *Controlled Diffusion Processes*, Chapter 6 (normed Bellman equation); Oberman–Ruan 2017; Slavin–Vasyunin 2016; Vasyunin 2003, Theorem 2_∞, for V_p; Nazarov–Vasyunin–Volberg, §2.6, for Step 3 of Theorem D.

All fixes are minor and complete. F3 changes the wording of the answer, not a proof.

## 9. Not checked

The original PDF of the source was not available (its host did not answer), only the two text copies. Melas 2005 and Krylov's book were not opened (for Krylov only the publisher's description of Chapter 6 and papers that quote it); of the book of Vasyunin and Volberg (2020) only the front matter and the first pages were accessible. §10 of the report (other targets) was not audited.

## 10. Files

- `code_audit_A/n012_text.tex`, md5 `fb5e8094f6f8f5cb2bec6d86c19c8f3e`: section "Our progress" (about 2⅓ pages; two pages without the Remark and the outlines of the proofs of Theorems 2 and 3, which are marked as deletable), header line, one new item for "Previous results" and seven bibliography entries as comments. Compiled in a copy of the sheet under /tmp: no errors, no overfull lines, no undefined references, 6 pages. Statements that are the auditor's additions are listed at the top of the file. DOIs and page numbers were checked against the DOI records.
- `code_audit_A/check_audit_A.py`, md5 `b73515b7ad7788e05294ac7dbcbfc3e9`: numerical and symbolic checks (about 10 s). The constructor's script was also run; its output is as claimed.
