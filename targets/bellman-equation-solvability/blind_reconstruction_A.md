Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `bellman-equation-solvability`, problem N012

Monday 21 December 2026 (Pacific time). Level 1: only the hypotheses and the claimed conclusions were given.
Read: the brief `blind_statements_A.md`, `targets/ROLES.md`, `problems/N012-*/problem.tex`, the source [NTV01] (preprint PDF, 31 pp.),
Nazarov–Vasyunin–Volberg [NVV] (arXiv:2204.01336v1), the literature named in §7, and the two rules files of the task. No other file of this target or of another
target was opened; no git command was used.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| 1 (Theorem A), all assertions | **VALID** | §§1–2 |
| 2 (Theorem B) (i), (ii), (iii), (iv) | **VALID**, all four | §3 |
| 3 (d) (inverse Hölder) | **VALID** | §4.1 |
| 3 (a) (Theorem 2.1 of the source) | **VALID** | §4.2 |
| 3 (b) (two weights) | **VALID** | §4.3 |
| 3 (c) (Carleson embedding, Burkholder) | **VALID** (uses Burkholder's theorem for B<∞) | §4.4 |
| 4 (Theorem D) | **VALID** | §5 |
| 5 (literature) | Claims 1–4 answer the question for the interpretation named in the source; see §7 for what is in print | §7 |

No statement needs a correction. Slightly stronger facts found on the way: in Claim 2 (i) and Claim 3 (d) B=+∞ on *all* of Ω (3.1, 4.1); in Claim 2 (ii) a better bound
holds (3.2). A remark of the *source* is wrong when read literally (4.4): its function 4(F−𝐟²/(1+M)) does satisfy the interpreted equation (3.11).

**Route.** A viscosity supersolution of (E) satisfies the *integrated* inequality on every segment inside Ω (Lemmas 1, 2). With (I), (G2), (P3), (P4) it therefore majorizes
the value of every strategy (Lemma 3): this is (3)⇒(1) and minimality. Conversely B satisfies the dynamic programming inequality, is continuous, and is a supersolution
(Lemma 4). It is a subsolution in {B>g}, because otherwise it could be lowered near one point to another function as in (3), against minimality. The examples of Claim 2 break exactly
the two steps of Lemma 3 where (I) and (G2) are used.

## 1. Conventions and lemmas

S is the unit sphere of ℝ^d. 𝒞∩S is compact and non-empty; 𝒦∩S is compact, and non-empty if 𝒦≠{0}. So 𝓜(x;p,A) is a maximum of continuous functions over compact parameter sets:
it is continuous in (x,p,A)∈Ω×ℝ^d×Sym(d) and nondecreasing in A. By homogeneity 𝓜[φ](z) ≤ 0 is equivalent to

(1.1) ½D²φ(z)α·α+f(z,α) ≤ 0 for all 0≠α∈𝒞, and −∇φ(z)·β+h(z,β) ≤ 0 for all 0≠β∈𝒦.

"φ touches V from below at z" means: φ is C² near z, φ ≤ V near z, φ(z)=V(z); similarly "from above".

**Lemma 1 (chords).** Let G⊂ℝ^d be open, V∈C(G), 0≠α∈ℝ^d, c∈C(G), and suppose ½D²φ(z)α·α+c(z) ≤ 0 whenever φ touches V from below at z∈G.
If s>0 and x+tα∈G for |t| ≤ s, then

 V(x) ≥ ½(V(x+sα)+V(x−sα))+∫_{−s}^{s}(s−|t|)c(x+tα)dt.

*Proof.* Write v(t)=V(x+tα), k(t)=c(x+tα), |t| ≤ s, and suppose the inequality fails. For δ>0 let u∈C²([−s,s]) solve u''=−2k+2δ, u(±s)=v(±s).
Since u(0)=½(u(s)+u(−s))−½∫(s−|t|)u''dt=½(v(s)+v(−s))+∫(s−|t|)k dt−δs², we can fix δ>0 with u(0)>v(0). So −m:=min_{[−s,s]}(v−u)<0.
Write points as z=x+tα+y with y⊥α, and take ρ>0 such that T={|t| ≤ s, |y| ≤ ρ}⊂G. Let Φ_N=V−u(t)+N|y|² have its minimum m_N over T at z_N=(t_N,y_N). Then
m_N ≤ −m, so N|y_N|² ≤ −m−V(z_N)+u(t_N) is bounded and y_N→0. Along a subsequence t_N→t_*, and v(t_*)−u(t_*)=lim(V(z_N)−u(t_N)) ≤ limsup m_N ≤ −m, so t_* is a
minimum point of v−u with value −m<0. As v−u=0 at ±s, |t_*|<s. For large N, z_N is interior to T, and φ(z)=u(t)−N|y|²+m_N touches V from below at z_N. Hence
0 ≥ ½D²φ(z_N)α·α+c(z_N)=½u''(t_N)+c(z_N)=δ+c(z_N)−k(t_N)→δ, a contradiction. ∎

**Lemma 2 (drifts).** Let G be open, V∈C(G), 0≠β∈ℝ^d, c∈C(G), and suppose −∇φ(z)·β+c(z) ≤ 0 whenever φ touches V from below at z∈G. If s>0 and
x−tβ∈G for 0 ≤ t ≤ s, then V(x) ≥ V(x−sβ)+∫_0^s c(x−tβ)dt.

*Proof.* For some η>0 the segment {x−tβ: −η ≤ t ≤ s} is in G. Let v(t)=V(x−tβ), k(t)=c(x−tβ) on [−η,s], and suppose v(0)<v(s)+∫_0^s k. For δ>0
take k̃∈C¹ with |k̃−k| ≤ δ/2 on [−η,s] and u(t)=v(s)+∫_t^s(k̃−δ)dτ. Then u'=−k̃+δ ≥ −k+δ/2, u(s)=v(s), and u(0) ≥ v(s)+∫_0^s k−(3/2)δs>v(0) if δ is small; fix such δ.
Put u_L(t)=u(t)−L·max(−t,0)³∈C². This changes nothing for t ≥ 0, keeps u_L' ≥ −k+δ/2, and for L large (v−u_L)(−η)>0. So min_{[−η,s]}(v−u_L) is negative and is not attained at
−η or s. The penalization of Lemma 1 (points z=x−tβ+y, y⊥β) gives points z_N in the interior of a tube, with y_N→0 and t_N→t_*∈(−η,s), at which φ(z)=u_L(t)−N|y|²+m_N
touches V from below. Since −∇φ(z_N)·β=u_L'(t_N), we get 0 ≥ u_L'(t_N)+c(z_N) ≥ δ/2+c(z_N)−k(t_N)→δ/2, a contradiction. ∎

**Lemma 3 (comparison).** Suppose every admissible move from a point of Ω is internal, and (G2) holds. Let V be as in (3) of Claim 1. Then the value of every strategy starting
at x∈D is ≤ V(x); so B ≤ V on D.

*Proof.* V satisfies the discrete inequalities for all admissible moves from all x∈D. For x∈D∖Ω this is (P4). Let x∈Ω and let x→x±α be admissible, hence internal. By (1.1),
Lemma 1 applies in G=Ω with c=f(·,α): for 0<s<1,

 V(x) ≥ ½(V(x+sα)+V(x−sα))+∫_{−1}^1 (s−|t|)_+ f(x+tα,α)dt.

Let s↑1. The integrals increase to ∫_{−1}^1(1−|t|)f(x+tα,α)dt ≥ F(x,α), by monotone convergence and (G2), and liminf V(x±sα) ≥ V(x±α)>−∞ by continuity if x±α∈Ω and by (P3)
if x±α∈D∖Ω. So V(x) ≥ ½(V(x+α)+V(x−α))+F(x,α). For a drift move from x∈Ω use Lemma 2 with c=h(·,β), s<1, and let s↑1 in the same way. Now induct on the depth of the tree. Depth
0: the value is g(x) ≤ V(x) by (P1). If the first move is x→x±α with subtrees T_±, the value is F(x,α)+½(val T_++val T_−) ≤ F(x,α)+½(V(x+α)+V(x−α)) ≤ V(x); the same for a drift. ∎

**Lemma 4 (the Bellman function).** Suppose B:D→ℝ is finite.
 (a) B(x) ≥ g(x); B(x) ≥ ½(B(x+α)+B(x−α))+F(x,α) and B(x) ≥ B(x−β)+H(x,β) for all admissible moves from x∈D. So (P1), (P4) hold for B.
 (b) If every internal move from a point of Ω is admissible and B is locally bounded in Ω, then B is locally Lipschitz in Ω and concave on every segment in Ω with direction in 𝒞.
 (c) If moreover every admissible move from a point of Ω is internal, then B satisfies (P3).
 (d) If the assumptions of (b) and (G1) hold, then B is a supersolution of (E) in Ω.

*Proof.* (a) The one-point tree gives B ≥ g. Given δ>0 choose strategies from x±α with values ≥ B(x±α)−δ and put the move x→x±α in front; the same for drifts.

(b) Let 0≠α∈𝒞 and let I be a segment in Ω of direction α. Chords with both ends in I are internal, and F ≥ 0, so B is midpoint concave on I, and it is bounded on compact
subsegments. Such a function b is concave: iterating b(s) ≥ ½(b(s+h)+b(s−h)) gives b(s) ≥ (1−2^{−k})b(s+h)+2^{−k}b(s−(2^k−1)h), hence b(s+h)−b(s) ≤ 2^{−k}·2sup|b| for |h| ≤ 2^{−k}ρ;
so b is continuous, and a continuous midpoint concave function is concave. Take a basis α_1,…,α_d∈𝒞 of ℝ^d. In the corresponding coordinates B is concave in each variable separately and
locally bounded by some M. A concave b with |b| ≤ M on [−ρ,ρ] satisfies |b(h)−b(0)| ≤ 2M|h|/ρ. Changing one coordinate at a time we get a local Lipschitz bound.

(c) Chords: let x∈Ω, y=x+α∈D∖Ω, x→x±α admissible, hence x+tα∈Ω for |t|<1. For s∈(0,1) let z_s=x+sα. The chord from z_s with the ends y=z_s+(1−s)α and z_{2s−1}=z_s−(1−s)α is internal,
hence admissible, so b(s):=B(z_s) satisfies b(s) ≥ ½(B(y)+b(2s−1)). With 1−s_k=2^{−k}, k ≥ 0, we have 2s_k−1=s_{k−1}, so b(s_k)−B(y) ≥ 2^{−k}(b(0)−B(y))→0. Since b is concave on (−1,1),
lim_{s↑1}b(s) exists, and it is ≥ B(y). Drifts: y=x−β∈D∖Ω, z_s=x−sβ∈Ω for 0 ≤ s<1; the drift from z_s by (1−s)β∈𝒦 to y is internal, so B(z_s) ≥ B(y)+H(z_s,(1−s)β) ≥ B(y).

(d) Let φ touch B from below at x_0∈Ω and let α∈𝒞∩S. For small s>0 the chord x_0±sα is internal, so by (a) and (G1)
0 ≥ ½(φ(x_0+sα)+φ(x_0−sα))−φ(x_0)+F(x_0,sα) ≥ s²(½D²φ(x_0)α·α+f(x_0,α))−o(s²). Divide by s². For β∈𝒦∩S: 0 ≥ φ(x_0−sβ)−φ(x_0)+H(x_0,sβ) ≥ s(−∇φ(x_0)·β+h(x_0,β))−o(s).
Only the pointwise form (fixed x) of (G1) is used. ∎

## 2. Claim 1 (Theorem A): VALID

Assume (I), (G1), (G2), B>−∞ on D, B locally bounded from below in Ω.

**(2)⇒(3)** is trivial: a solution of (P) is a V as in (3).

**(3)⇒(1), and B ≤ V.** By (I) and Lemma 3, B ≤ V on D. V is real valued on D and continuous in Ω, so (1) holds.

**(1)⇒(2): B is a solution of (P).** By (1) and the standing assumptions B:D→ℝ is locally bounded in Ω. By (I) and Lemma 4, B is continuous in Ω, satisfies (P1), (P3), (P4) and is a
supersolution of (E) in Ω. *Thus B itself is a function as in (3).* It remains to prove the subsolution property in U={x∈Ω: B(x)>g(x)}, which is open because B−g is lower semicontinuous in Ω.

Let φ touch B from above at x_0∈U and suppose 𝓜[φ](x_0)<0. Put ψ(x)=φ(x)+κ|x−x_0|², κ>0. For |x−x_0| ≤ r ≤ 1 we have 𝓜[ψ] ≤ 𝓜[φ]+κ(1+2r). Since 𝓜[φ] is continuous near x_0, we can choose
κ>0 and r>0 such that K={|x−x_0| ≤ r}⊂Ω, φ is C² near K, φ ≥ B on K and 𝓜[ψ]<0 on K. Choose γ with g(x_0)<γ<B(x_0)=φ(x_0). As g is upper semicontinuous and φ is continuous, after
decreasing r we have g<γ<φ−ε_0 on K for some ε_0>0. Let 0<ε<min(ε_0,κr²/4) and define

 W=min(B,ψ−ε) on K, W=B on D∖K.

On r/2 ≤ |x−x_0| ≤ r we have ψ−ε ≥ φ+κr²/4−ε>B, so W=B off the ball |x−x_0|<r/2. We check that W is as in (3).
 * W is real valued on D, continuous in Ω, and W ≤ B.
 * W is a supersolution of (E) in Ω: off {|x−x_0| ≤ r/2} it equals B. If χ touches W from below at z in the interior of K, then either W(z)=B(z), χ touches B from below at z, and 𝓜[χ](z) ≤ 0;
 or W(z)=ψ(z)−ε, χ touches ψ−ε from below at z, so ∇χ(z)=∇ψ(z), D²χ(z) ≤ D²ψ(z) and 𝓜[χ](z) ≤ 𝓜[ψ](z)<0.
 * (P1): W ≥ g, since B ≥ g on D and ψ−ε ≥ φ−ε_0>g on K.
 * (P3): for y∈D∖Ω, W=B at y and near y (K is a compact subset of Ω), and B satisfies (P3).
 * (P4): for x∈D∖Ω, W(x)=B(x) ≥ ½(B(x+α)+B(x−α))+F(x,α) ≥ ½(W(x+α)+W(x−α))+F(x,α); the same for drifts.

By (3)⇒(1), B ≤ W on D. But W(x_0) ≤ φ(x_0)−ε=B(x_0)−ε. This contradiction proves 𝓜[φ](x_0) ≥ 0. So B solves (P). ∎

**Least solution.** Every solution V of (P) is as in (3), so B ≤ V; and B is a solution. No smoothness was assumed.

**The case 𝒞=ℝ^d.** By Lemma 4(b) B is concave on every segment in Ω, so it is locally concave. Imported: *Aleksandrov's theorem* ([CIL], Theorem A.2: a semiconvex φ:ℝ^N→ℝ is twice differentiable
almost everywhere, i.e. has a second order Taylor expansion with remainder o(|h|²)). Apply it to −B on small balls: a concave function on a ball is Lipschitz on a smaller concentric ball and extends from
there to a concave function on ℝ^d (infimum of its supporting affine functions). So for a.e. x∈Ω there are p, A with B(x+h)=B(x)+p·h+½Ah·h+o(|h|²). At such x∈U, for every δ>0 the polynomials
q_±(y)=B(x)+p·(y−x)+½A(y−x)·(y−x)±δ|y−x|² touch B at x from above (+) and from below (−), so 𝓜(x;p,A−2δI) ≤ 0 ≤ 𝓜(x;p,A+2δI). With δ→0, 𝓜(x;p,A)=0: this is (E) at x with p=∇B(x), A=D²B(x).

**Other solutions.** d=1, 𝒞=ℝ, 𝒦={0}, F=f=0, g=0, all chords admissible. On D=[−1,1], B=0, and V=1 is also a solution of (P): V''=0, (P3) is clear, and (P4) is void since no chord in D is centred
at ±1. On D=[0,∞), V(x)=x is a second solution even with the same boundary value V(0)=g(0)=0. A natural example is in 4.4. ∎

**Where the hypotheses are used.** (3)⇒(1) uses "admissible ⇒ internal" and (G2). (1)⇒(2) uses "internal ⇒ admissible" and (G1) for the supersolution property, and *also* the comparison (3)⇒(1), i.e.
"admissible ⇒ internal" and (G2), for the subsolution property. This explains why each of (I), (G2) is needed for both implications.

## 3. Claim 2 (Theorem B): VALID, all four examples

In all examples 𝒞=ℝ^d, 𝒦={0}, f=0; (G1) holds since F ≥ 0=f, and internal chords are admissible. (E) is the equation λ_max(D²V)=0.

### 3.1 Example (i)

*B as a supremum over step functions.* If φ is a dyadic step function as in the claim, let X_J=(⟨φ⟩_J,⟨φ²⟩_J)∈D. Then X_J=½(X_{J+}+X_{J−}), and on the smallest intervals φ is constant, so X_J lies on
Γ={x_2=x_1²}. If X_{J+}=X_{J−}, there is no move (α=0 is not a move); then replace the subtree at J by the better one of the subtrees at J_±. We get a strategy with value ≥ ⟨e^φ⟩. Conversely, a strategy with a leaf
off Γ has value −∞, and a strategy with all leaves on Γ defines a step function φ with value ⟨e^φ⟩. So the formula for B holds. From x=(m,m²+v)∈D, v>0, the one chord x→(m±√v,(m±√v)²) is admissible and has both ends
on Γ; so B>0 on D. Hence all hypotheses of Claim 1 except (I) hold ((G2) is 0 ≤ 0).

*b_ε solves (P).* Here D∖Ω=Γ and Ω={x_1²<x_2<x_1²+ε²}. On D we have 0<r ≤ ε, and r=ε on Γ, so b_ε=e^{x_1}=g on Γ, b_ε is continuous on D and C^∞ in Ω. Let c=e^{−ε}/(1−ε)>0, b=b_ε=c(1−r)e^{x_1+r}.
From r²=ε²−x_2+x_1² we get r_1=x_1/r, r_2=−1/(2r), and

 b_1=c e^{x_1+r}(1−r−x_1), b_2=(c/2)e^{x_1+r}, b_11=−(c/r)e^{x_1+r}(r+x_1)², b_12=(c/(2r))e^{x_1+r}(r+x_1), b_22=−(c/(4r))e^{x_1+r}.

So D²b=−(c/r)e^{x_1+r} n⊗n with n=(r+x_1,−½)≠0: negative semidefinite with a one-dimensional kernel. Hence λ_max(D²b)=0 in Ω, i.e. (E) holds classically. (P1): b=g on Γ, g=−∞ elsewhere. (P3): b is continuous on
D. (P4) is void: Γ consists of extreme points of the convex set {x_2 ≥ x_1²}⊃D, so no chord in D is centred on Γ.

*B(a,3a²)=+∞ for ln 2 ≤ a<ε/√2.* The interval is non-empty since ε>√2 ln 2, and x_2−x_1²=2a²∈(0,ε²), so the point is in Ω. Let P_k=(a(k+1),a²(k+1)²+2a²)∈Ω and Q_k=(ak,a²k²)∈Γ, k ≥ 0. Then P_0=(a,3a²) and
½(Q_k+P_{k+1})=((k+1)a,½(k²+(k+2)²+2)a²)=((k+1)a,(k²+2k+3)a²)=P_k. Strategy: from P_k go to Q_k (stop) or P_{k+1}, for k=0,…,n−1; from P_n go to Γ by the one-chord move above. All positions are in D and the value is
≥ Σ_{k<n}2^{−k−1}e^{ak} ≥ n/2, since e^a ≥ 2. So B(a,3a²)=+∞. (In terms of φ: φ=ak on [2^{−k−1},2^{−k}).) So (P) is solvable and (1) fails. ∎

*Stronger: B=+∞ on all of Ω.* The affine maps T_c(x)=(x_1+c,x_2+2cx_1+c²) preserve D, chords and v(x)=x_2−x_1², and g∘T_c=e^cg; so B∘T_c=e^cB, and B=+∞ where v(x)∈[v_0,ε²), v_0=2ln²2. If this is known for some v_0 and
v(x)=v∈[v_0/2,v_0), take the chord from x to Q=(x_1−s,(x_1−s)²)∈Γ and P'=2x−Q; v(P')=2v−2s² takes all values in (0,2v] for 0 ≤ s<√v, so we can choose P'∈D with v(P')∈[v_0,ε²), and B(x) ≥ ½(B(Q)+B(P'))=+∞. Iterate.

### 3.2 Example (ii)

D is the comb with outer teeth O, middle tooth M and bar T=[−3,3]×[1,2]; D is compact and connected. g is upper semicontinuous since O is closed and −|x|² ≥ −10>−20 on O. (G2) is 0 ≤ 0. (I) fails: for 0<x_2<1 the chord
(0,x_2)→(±2,x_2) is admissible but not internal.

*Majorant.* Let V_0(x)=−max(4,x_1²)−x_2² (concave on ℝ²), w=1−x_2, and

 V=V_0 on O∪T, V(x)=−4−x_2²−w²|x_1|/(1−|x_1|) on M.

Since −4−x_2²=−5+2w−w², we have V=−5+2w−w²/(1−|x_1|) on M. Clearly V ≤ V_0 on D. V ≥ g: on O, V=−|x|²=g; on T∖O, V ≥ −13; on M, |x_1|/(1−|x_1|) ≤ 1 gives V ≥ −6.

*Claim: V(x) ≥ ½(V(x+α)+V(x−α)) whenever x, x±α∈D.*
 (A) x∈O∪T: V(x)=V_0(x) ≥ ½(V_0(x+α)+V_0(x−α)) ≥ ½(V(x+α)+V(x−α)).
 (B) x∈M; by symmetry 0 ≤ x_1 ≤ ½; here 0<w ≤ 1. Put θ=x_1/(1−x_1)∈[0,1], so V(x)=−4−x_2²−θw².
 (B1) Both ends y=x±α have |y_1|<1. Then y∈M∪T and V(y)=Ṽ(y), where Ṽ(y)=−5+2w−(w_+)²/(1−|y_1|)−(w_−)², w=1−y_2 (on T∩{|y_1|<1} we have w ≤ 0 and V_0=−4−y_2²=−5+2w−w²). Ṽ is concave on the strip
 |y_1|<1: (w,s)↦(w_+)²/s is convex on ℝ×(0,∞) (perspective of (w_+)²) and nonincreasing in s, and s=1−|y_1| is concave. This gives the inequality.
 (B2) One end y has |y_1| ≥ 1. Use V ≤ V_0 at both ends: the right side is at most −4−x_2²−α_2²−½Σ_±((x_1±α_1)²−4)_+. If |α_2| ≥ w, then α_2² ≥ w² ≥ θw² and we are done. If |α_2|<w, both ends have second coordinate
 <1, so they are in O∪M. The end y is in O, so |y_1| ≥ 2; the other end has first coordinate 2x_1−y_1 of modulus ≥ 1, so it is not in M, and it is in O as well. The two ends have first coordinates of opposite signs (their mean is
 x_1 ≤ ½), so the right one has first coordinate ≥ 2+2x_1, and ½((2+2x_1)²−4) ≥ 4x_1 ≥ θ ≥ θw² (as 1−x_1 ≥ ½). Done.

By induction on the depth of trees, as in Lemma 3, B ≤ V on D. So B ≤ V_0 ≤ −4, B ≥ g ≥ −20, and on M

 B(x) ≤ −4−x_2²−(1−x_2)²|x_1|/(1−|x_1|) ≤ −4−x_2²−(1−x_2)²|x_1|.

For x_1=0 the chord (0,x_2)→(±2,x_2) gives B(0,x_2) ≥ −4−x_2²: equality.

*B is not a solution.* B is bounded, so it is continuous in Ω by Lemma 4(b), and (1) holds. Let z=(0,ζ), 0<ζ<1; then z∈Ω and B(z)=−4−ζ²>−20=g near z. Near z we have x_1² ≤ (1−x_2)²|x_1|, so φ(x)=−4−x_2²−x_1² touches B
from above at z, and 𝓜[φ](z)=max_{|α|=1}(−α_1²−α_2²)=−1<0. So B is not a subsolution of (E) in {x∈Ω: B>g}. ∎

### 3.3 Example (iii)

(I) holds (D is convex, all chords are admissible); (G2) fails since F>0=f. V=1 is a solution of (P): V ≥ g, V''=0, (P3) is clear, (P4) is void at ±1. From x∈(−1,1) the chord with α=(1−|x|)/2 has gain 1/16 and both ends in
(−1,1). The tree with n generations of such moves has value n/16. So B=+∞ on (−1,1). ∎

### 3.4 Example (iv)

(I) holds, (G2) fails. V(x)=1−x² satisfies V(x)−½(V(x+α)+V(x−α))=α² ≥ α⁴=F since |α| ≤ 1, and V ≥ g, so B ≤ 1−x² (induction on trees). For |x|<1 the chord α=1−|x| gives B(x) ≥ (1−|x|)⁴>0. So (1) holds, {x∈Ω: B>g}=(−1,1), and B is
continuous there (Lemma 4(b)). If B were a viscosity solution of (E), then Lemma 1 with c=0 for B and for −B would make B concave and convex, hence affine on (−1,1); but 0<B ≤ 1−x²→0 at both ends forces B=0, a contradiction. ∎

## 4. Claim 3 (Theorem C)

### 4.1 Part (d), inverse Hölder: VALID

*The numbers.* (1−a)e^a decreases from 1 to 0 on [0,1] and λ(2−λ) decreases from 1 to 0 on [1,2], so a∈(0,1), λ∈(1,2) are unique. λ<2 gives ln 2/ln λ>1. The inequality ln 2/ln λ<1/a means 2^a<λ, i.e. 2^a(2−2^a)>λ(2−λ)=(1−a)e^a, i.e.

 ψ(a):=1−(2^a−1)²−(1−a)e^a>0.

With L=ln 2, ψ(a)=Σ_{k≥2}c_k a^k/k!, c_k=(k−1)−(2^k−2)L^k. Here c_2=1−2L²>0 (L²=0.4804…), and c_k<0 for k ≥ 4: (2^4−2)L^4=3.23…>3, and if (2^k−2)L^k>k−1 with k ≥ 4, then (2^{k+1}−2)L^{k+1} ≥ 2L(2^k−2)L^k>1.38(k−1) ≥ k. So
a^{−3}ψ(a)=c_2/(2a)+c_3/6−Σ_{k≥4}|c_k|a^{k−3}/k! is strictly decreasing on (0,1], and it vanishes at a=1 since ψ(1)=0. Hence ψ>0 on (0,1), for every C>1.

*B as a supremum over weights.* As in 3.1, with positions (⟨w⟩_J,⟨ln w⟩_J); here a strategy may stop at any x∈D with bonus x_1^p. If x_1>e^{x_2}, continue instead with the chord to (w_±,ln w_±), w_±=x_1±(x_1²−e^{2x_2})^{1/2}>0: the mean of w_±
is x_1, the mean of ln w_± is ½ln(w_+w_−)=x_2, both ends are in D, and ½(w_+^p+w_−^p) ≥ x_1^p. So it is enough to consider strategies ending on Γ={x_1=e^{x_2}}, and these are the step functions w.

*V_p.* q(σ)=(1+σ)e^{−σ} has q'(σ)=−σe^{−σ}>0 for σ<0, q(−a)=(1−a)e^a=1/C, q(0)=1. So for x∈D, where 1 ≤ x_1e^{−x_2}<C, there is a unique σ(x)∈[−a,0) with Cq(σ)=x_1e^{−x_2}; σ is continuous on D, C^∞ in Ω, and σ=−a exactly on Γ. Put
u=x_2−σ and A=e^{−pa}/(1−pa)>0 (as p<1/a). Then

 x_1=C(1+σ)e^u, x_2=u+σ, V_p=Ae^{pu}(1+pσ).

On Γ: V_p=(e^{−pa}/(1−pa))e^{p(x_2+a)}(1−pa)=e^{px_2}=x_1^p. In the coordinates (u,σ), σ<0, we have dx_1=Ce^u((1+σ)du+dσ), dx_2=du+dσ, dV_p=Ape^{pu}((1+pσ)du+dσ). Comparing coefficients in dV_p=V_1dx_1+V_2dx_2 gives

 V_1=(Ap²/C)e^{(p−1)u}, V_2=−Ap(p−1)e^{pu}:

the gradient depends on u only. Moreover σdu=C^{−1}e^{−u}dx_1−dx_2, so ∇u=(e^{−u}/(Cσ))n with n=(1,−Ce^u); and ∇V_1=V_1'(u)∇u, ∇V_2=V_2'(u)∇u with V_2'(u)=−Ce^uV_1'(u). So

 D²V_p=(Ap²(p−1)e^{(p−2)u}/(C²σ)) n⊗n.

As σ<0 and p>1, this is negative semidefinite of rank one: λ_max(D²V_p)=0, i.e. (E) holds classically in Ω.

*Bounds.* V_p/x_1^p=(A/C^p)m(σ), m(σ)=(1+pσ)(1+σ)^{−p}, m'(σ)=−p(p−1)σ(1+σ)^{−p−1}>0 for σ∈[−a,0). At σ=−a the quotient is 1, and as σ→0 it tends to A/C^p=e^{−pa}((1−a)e^a)^p/(1−pa)=(1−a)^p/(1−pa)=K. So x_1^p ≤ V_p<Kx_1^p on D.

*(P).* (P1) is the lower bound, (P2) the classical equation, (P3) the continuity on D, and (P4) is void: D⊂{x_2 ≤ ln x_1}, a convex set, and all points of Γ are extreme points of it. So V_p solves (P).

*B=+∞.* Let μ∈[2^{1/p},λ); this interval is non-empty since p>ln 2/ln λ, and μ>1. Let Q_k=(μ^k,k ln μ)∈Γ and P_k=(μ^k/(2−μ),(k+1)ln μ), k ≥ 0. Then ½(μ^k+μ^{k+1}/(2−μ))=μ^k/(2−μ) and ½(k+(k+2))=k+1, i.e. P_k=½(Q_k+P_{k+1}). At P_k,
x_1e^{−x_2}=1/(μ(2−μ))∈(1,C), because 1<μ<λ; so P_k∈Ω. The strategy "from P_k to Q_k (stop) or P_{k+1}", k<n, stopped at P_n, has value ≥ Σ_{k<n}2^{−k−1}μ^{kp} ≥ n/2, since μ^p ≥ 2. So B=+∞ at P_0=(1/(2−μ),ln μ)∈Ω. The weights
are w=μ^k on [2^{−k−1},2^{−k}), and ⟨w^p⟩ ≤ const·⟨w⟩^p fails. ∎

*Stronger: B=+∞ on all of Ω.* The affine maps (x_1,x_2)→(cx_1,x_2+ln c), c>0, preserve D, chords and R(x)=x_1e^{−x_2}, and multiply g by c^p; so B=+∞ where R(x)∈[R_0,C), R_0=1/(μ_0(2−μ_0)), μ_0=2^{1/p}. If this is known for some R_0>1 and R(x)²≥R_0, R(x)<R_0, take the chord from x to
Q=(q,ln q)∈Γ, 0<q ≤ x_1, and P'=2x−Q; R(P')=q(2x_1−q)e^{−2x_2} takes all values in (0,R(x)²], so P'∈D with R(P')∈[R_0,C) is possible, and B(x)=+∞. So R_0 can be replaced by R_0^{1/2}; iterate.

*Remark (closed domain of the source).* The source uses 1 ≤ x_1e^{−x_2} ≤ C. The conclusion "solvable with the required bounds, but the inequality is false" is the same there: take C'>C with p<1/a(C') (a depends continuously on C). The restriction of V_{p,C'} to the closed domain is C^∞ in
a neighbourhood of the upper boundary, satisfies (E) and x_1^p ≤ V ≤ K'x_1^p, while B=+∞ as above. For the closed domain (P4) is not void on the upper boundary; this is why D is taken half-open.

### 4.2 Part (a), Theorem 2.1 of the source: VALID

Put ρ(x)=ln x_2−x_1, so D={0 ≤ ρ ≤ ln C}, Ω={0<ρ<ln C}, and let V_0=8ρ.

*V_0 is a classical solution:* D²V_0=diag(0,−8/x_2²), so ½D²V_0α·α+4α_2²/x_2²=0 for all α.

*B ≤ V_0.* For x,x±α∈D: V_0(x)−½(V_0(x+α)+V_0(x−α))=−4ln(1−α_2²/x_2²) ≥ 4α_2²/x_2²=F(x,α), and V_0 ≥ 0=g. Convexity of D is not used. Induct on trees.

*Descending strategies.* Fix t∈(0,1) and let δ(τ)=τ−ln(1+τ) ≥ 0; then δ(τ) ≤ δ(−t) for |τ| ≤ t (because δ(t) ≤ δ(−t)). From X∈D with ρ(X)>δ(−t) move by α=(t,tX_2). Then

(4.1) ρ(X+sα)=ρ(X)−δ(st), |s| ≤ 1.

So the segment [X−α,X+α] is in D, and in Ω if X∈Ω, although D is not convex; both moves lower ρ by at least δ(t)>0. Stop when ρ ≤ δ(−t). The tree starting at x is finite. Let N be the (bounded) number of steps. Each step lowers ρ in the mean by
½(δ(t)+δ(−t))=−½ln(1−t²), and the final value of ρ is in [0,δ(−t)], so

(4.2) E N ≥ (ρ(x)−δ(−t))/(−½ln(1−t²)), and the expected gain is 4t²·E N ≥ 8(ρ(x)−δ(−t))·t²/(−ln(1−t²))→8ρ(x) as t→0.

Hence B ≥ V_0 on D (trivially if ρ(x)=0), and B=8(ln x_2−x_1).

*Minimality.* Let V ≥ 0 be a continuous viscosity supersolution of (2.7) in Ω. If [x−α,x+α]⊂Ω, Lemma 1 with s=1 and c(z)=4α_2²/z_2² gives V(x) ≥ ½(V(x+α)+V(x−α))+∫_{−1}^1(1−|t|)·4α_2²/(x_2+tα_2)²dt, and the integral is −4ln(1−α_2²/x_2²) ≥ 4α_2²/x_2². So along the
descending strategy from x∈Ω, whose segments are in Ω by (4.1), V(x) ≥ E V(X_N)+4t²E N ≥ 4t²E N→8ρ(x). So V ≥ B in Ω.

*Relation to (P).* B solves (P): (P1), (P2), (P3) are clear and (P4) is the discrete inequality above. If V:D→ℝ is as in (3) of Claim 1, then V ≥ B on D: in Ω as shown; if ρ(x)=0, B(x)=0; if ρ(x)=ln C use (P4) with α=(t,tx_2): V(x) ≥ ½(B(x+α)+B(x−α))→B(x) as t→0. ∎

### 4.3 Part (b), two weights: VALID

Write m=m(x)=(uv)^{1/2}∈[0,1], V_0=16m−4m², Ω={u,v>0, uv<1}.

*V_0 is a classical solution.* With a_1=α_1/u, a_2=α_2/v: ½D²V_0α·α=−2m(a_1²+a_2²)+(4m−4m²)a_1a_2, and 4|α_1α_2|=4m²|a_1a_2|. If a_1a_2 ≥ 0, the sum is −2m(a_1−a_2)² ≤ 0, with equality for α=(u,v)≠0. If a_1a_2<0, it is
−2m(a_1²+a_2²)−(4m−8m²)|a_1a_2| ≤ −2m(|a_1|−|a_2|)² ≤ 0, because −4m+8m² ≤ 4m for m ≤ 1. So (E) holds, with the maximum attained in the radial direction.

*B ≤ V_0.* Let x,x±α∈D, m=m(x), y=m(x+α), z=m(x−α), all in [0,1]. Since m(·) is concave on the quadrant, m ≥ ½(y+z). Also m²−½(y²+z²)=−α_1α_2. If α_1α_2 ≥ 0: V_0(x)−½(V_0(x+α)+V_0(x−α))=16(m−½(y+z))+4α_1α_2 ≥ 4|α_1α_2|. If α_1α_2<0, write
V_0=8θ(m)+4m², θ(m)=2m−m², which is increasing and concave on [0,1]; then the difference is 8(θ(m)−½(θ(y)+θ(z)))+4|α_1α_2| ≥ 4|α_1α_2|, since θ(m) ≥ θ(½(y+z)) ≥ ½(θ(y)+θ(z)). With V_0 ≥ 0=g, induction on trees gives B ≤ V_0; in particular B is finite.

*B ≥ V_0.* D, F, g are invariant under (u,v)→(cu,v/c), c>0, so B is, and B=:κ is constant on {uv=1}. Let uv=1 at x and b(s)=B(sx)+4s², 0 ≤ s ≤ 1. The chord from sx with α=τx has F=4τ²; so by Lemma 4(a) b(s) ≥ ½(b(s+τ)+b(s−τ)) for 0 ≤ s−τ<s+τ ≤ 1. B is bounded, so b
is concave, hence continuous, on (0,1); the dyadic iteration from the end points gives b(s) ≥ (1−s)b(0)+sb(1) for dyadic s, hence for all s∈[0,1]. As b(0) ≥ 0,

(4.3) B(sx) ≥ s(κ+4)−4s² (uv=1 at x, 0 ≤ s ≤ 1).

At x use the chord α=t(u,−v), whose ends (u(1±t),v(1∓t)) have product 1−t², with F=4t², and (4.3) with s=(1−t²)^{1/2}: κ ≥ (1−t²)^{1/2}(κ+4)−4(1−t²)+4t², i.e. κ+4 ≥ 8t²/(1−(1−t²)^{1/2})=8(1+(1−t²)^{1/2})→16. So κ ≥ 12, and (4.3) gives
B(sx) ≥ 16s−4s²=V_0(sx). On the axes V_0=0 ≤ B. Hence B=V_0=16√(uv)−4uv on D.

*Minimality.* Let V ≥ 0 be a continuous viscosity supersolution in Ω and V_*(m)=inf{V(u,v): uv=m²}, 0<m<1. For chords with [x−α,x+α]⊂Ω, Lemma 1 (c=4|α_1α_2| is constant) gives V(x) ≥ ½(V(x+α)+V(x−α))+4|α_1α_2|. Radial chords α=(τ/s)x at points with uv=s² give
V_*(s) ≥ ½(V_*(s+τ)+V_*(s−τ))+4τ² for 0<s−τ<s+τ<1. So b(s)=V_*(s)+4s² is midpoint concave and ≥ 0 on (0,1). It is locally bounded (b(s+h) ≤ 2b(s)−b(s−h) ≤ 2b(s)), hence concave as in Lemma 4(b). The chords α=t(u,−v) at points with uv=m² have segments in {0<uv ≤ m²}⊂Ω, and give
V_*(m) ≥ V_*(m(1−t²)^{1/2})+4t²m², i.e. b(m)−b(m−h) ≥ 8t²m²=8mh(1+(1−t²)^{1/2}) with h=m−m(1−t²)^{1/2}. Dividing by h and letting t→0, the left derivative satisfies b'(m−) ≥ 16m. As b is concave, b'(s−) ≥ b'(m−) ≥ 16m for s<m<1; m→1 gives b'(s−) ≥ 16 on (0,1). Since b ≥ 0,
b(s) ≥ 16s, i.e. V_*(s) ≥ 16s−4s². So V ≥ B in Ω.

*Relation to (P).* B solves (P): it is continuous on D, B ≥ 0, and it satisfies the discrete inequality for all chords in D. If V is as in (3) of Claim 1, then V ≥ B on D: on the axes B=0 ≤ V; if uv=1, (P4) with α=t(u,−v), t→0, gives V(x) ≥ B(x). ∎

### 4.4 Part (c), Carleson embedding and Burkholder: VALID

In this section F and 𝐟 are coordinates, as in the source, and chords carry no gain.

**Carleson embedding** (§3.3 of the source). x=(F,𝐟,M), D={𝐟² ≤ F, 0 ≤ M ≤ 1}, which is convex; 𝒞=ℝ³, no gain on chords; 𝒦={(0,0,b): b ≥ 0} with H(x,β)=h(x,β)=b𝐟²; g=0. The coordinate 𝐟 is constant along a drift, so ∫_0^1h(x−tβ,β)dt=H(x,β): (G1), (G2) hold; (I) holds since D is
convex and all moves are admissible. The strategies give the function of the source: at an interval J first the drift by b=μ_J/|J|, then the chord to the children; the partial sums of the series are values of finite trees, and conversely a finite tree with a leaf at (F,𝐟,M) on J' is completed by a two-valued f on J' and
by adding M|J'| to μ_{J'}, which only increases the sum and keeps the Carleson condition.
B ≥ 0=g. V=4(F−𝐟²/(1+M)) is continuous and concave on D (𝐟²/(1+M) is a perspective function), ∂V/∂M=4𝐟²/(1+M)² ≥ 𝐟² for 0 ≤ M ≤ 1, and V ≥ 0. Integrating along chords and drifts in D we get (P4), and V satisfies all other conditions of (3). So (1) holds, and by Claim 1 B is a solution of (P) and the
least V as in (3). The set {B>g}∩Ω is Ω: if M>0 and 𝐟≠0, the drift by M gives B ≥ M𝐟²>0; if 𝐟=0, make first a short chord in the 𝐟-direction. So in all of Ω, in the viscosity sense and a.e. in the literal sense,

 max{ max_{|α|=1}½D²Bα·α, 𝐟²−∂B/∂M }=0,

which is (3.11) with the supremum attained at a non-zero control. (As printed, (3.11) lacks the profit term 𝐟²α_4 and has the opposite sign of the drift; the inequalities 3', 3'' that follow it show that this equation is meant.) The source says "we did not prove that the Bellman Equation in this sense … is necessary".

*A correction to the source.* The source adds that 4(F−𝐟²/(1+M)) "does not satisfy the Bellman equation (3.11)" in the sense that the supremum is attained only at α=0. This is not so: the function is affine in F, so D²Vα·α=0 for α=(1,0,0), and the supremum 0 is attained at this non-zero control. It is a *second solution of
(P)*, different from B (on F=𝐟² it equals 4M𝐟²/(1+M), while B=M𝐟² there). The same happens for every function u+const·F produced by Burkholder's elimination of F. So in this problem the interpreted equation does not single out the Bellman function; minimality does.

**Burkholder** (§4 of the source, 1<p<∞). x=(𝐟,𝐠,F), D={|𝐟|^p ≤ F}, convex; 𝒞={α∈ℝ³: |α_1|=|α_2|} is closed, ℝ𝒞=𝒞, and it contains (1,1,0), (1,−1,0), (0,0,1), so it spans ℝ³; 𝒦={0}, no gain, g(x)=|𝐠|^p. (I), (G1), (G2) hold. Strategies give the function of the source: a leaf at x with F>|𝐟|^p can be continued by
the chord α=(h,h,½(|𝐟+h|^p−|𝐟−h|^p)) with h>0, ½(|𝐟+h|^p+|𝐟−h|^p)=F, which ends on ∂D and does not lower the bonus since |·|^p is convex. B ≥ g ≥ 0. Imported: Burkholder's theorem (Theorem 4.1 of the source: for 1<p<∞ and finite Haar sums f=Σc_Ih_I, g=Σε_Ic_Ih_I, ε_I=±1, ‖g‖_p ≤ C_p‖f‖_p). Applied to f−𝐟, g−𝐠 it
gives B(x)^{1/p} ≤ |𝐠|+2C_pF^{1/p}. So (1) holds and Claim 1 applies. For x∈Ω the chord ±(h,h,0) with small h>0 gives B(x) ≥ ½(|𝐠+h|^p+|𝐠−h|^p)>|𝐠|^p, so {B>g}∩Ω=Ω and max_{α∈𝒞,|α|=1}½D²Bα·α=0 in all of Ω in the viscosity sense. (P4) is void: on F=|𝐟|^p strict convexity forces α_1=0, then α_2=0 and α_3=0. ∎

## 5. Claim 4 (Theorem D): VALID

[NVV] define Sf=(Σa_J²χ_J)^{1/2} for f=Σa_Jh_J, ∫f=0, where h_J=∓1 on the left/right half of J, and 𝔹(x)=sup{μ{f ≥ x}: ‖Sf‖_∞ ≤ 1}. By scaling B(x,t)=𝔹(x/√t)=sup{μ{f ≥ x}: ∫f=0, S²f ≤ t}, t>0. A control a≠0 moves (x,t) to (x±a,t−a²), so its generator is a²(½∂_x²−∂_t), and the interpreted
equation is ½B_xx−B_t=0. Only the definition of 𝔹 is used below.

**Step 1 (facts).** (a) 𝔹 is nonincreasing, and 𝔹=1 on (−∞,0] (take f=0).
(b) For all x and |a|<√t,

(5.1) B(x,t) ≥ ½(B(x+a,t−a²)+B(x−a,t−a²)):

take f=−a+f_+ on the left half and f=a+f_− on the right half, where f_± are rescaled copies of test functions for (x±a,t−a²).
(c) 𝔹(ξ)<1 for ξ>0: if P=μ{f ≥ ξ}, then ‖f‖_2²=∫S²f ≤ 1 and 0=∫f ≥ ξP−(1−P)^{1/2}, so ξ²P² ≤ 1−P, which bounds P away from 1.
(d) 𝔹 is constant on no interval (ξ_1,ξ_2)⊂(0,∞). Suppose 𝔹=k there; k<1 by (c). Fix ξ_0<ξ' in it. For large n put a=ξ_0/n and start the walk (X,T)→(X±a,T−a²) at (ξ_0,1); stop it when X/√T ≥ ξ' or after n steps. Then T ≥ 1−ξ_0²/n and 0 ≤ X ≤ ξ'+a, so X/√T changes by O(1/n) per step, and for large n it is <ξ_2 at the end,
where therefore B ≥ k by monotonicity. The path with n steps to the left keeps X/√T ≤ ξ_0 (after j=yn steps this ratio is ξ_0(1−y)/(1−ξ_0²y/n)^{1/2}, and (1−y)² ≤ 1−y ≤ 1−ξ_0²y/n for n ≥ ξ_0²), so it is not stopped earlier, and it ends at X=0, where B=1. Iterating (5.1), k=B(ξ_0,1) ≥ k+2^{−n}(1−k)>k, a contradiction.

**Step 2 (the equation forces 𝔹=c_1+c_2Φ).** Suppose B is a viscosity solution of ½B_xx−B_t=0 in an open set U≠∅, U⊂{0<x<√3·√t}. Then B is continuous in U. We may take U to be a ball; then J={x/√t: (x,t)∈U}⊂(0,√3) is an open interval. If ψ touches 𝔹 from below at ξ∈J, then φ(x,t)=ψ(x/√t) touches B from below at a point of U
with x/√t=ξ, and ½φ_xx−φ_t=(ψ''+ξψ')/(2t). So ψ''(ξ)+ξψ'(ξ) ≤ 0; similarly ≥ 0 if ψ touches from above. Let Φ(ξ)=∫_ξ^∞e^{−s²/2}ds: Φ'<0 and Φ''+ξΦ'=0. Write 𝔹=G∘Φ on J. For ψ=χ∘Φ we have ψ''+ξψ'=χ''(Φ)Φ'². So on the interval Φ(J) both G and −G satisfy the hypothesis of Lemma 1 with c=0; G is concave and convex, hence affine:

 𝔹=c_1+c_2Φ on J, and c_2>0 by Step 1 (a), (d).

**Step 3 (contradiction).** So in U B equals u=c_1+c_2Φ(x/√t), which is C^∞ with u_t=½u_xx. Fix (x,t)∈U. By Taylor's formula in a, with u_tt=¼u_xxxx and u_xxt=½u_xxxx,

 ½(u(x+a,t−a²)+u(x−a,t−a²))=u+a²(½u_xx−u_t)+a⁴(½u_tt−½u_xxt+u_xxxx/24)+O(a⁶)=u−(a⁴/12)u_xxxx+O(a⁶).

By (5.1), u_xxxx ≥ 0 at (x,t). But u_x=−c_2t^{−1/2}e^{−ξ²/2}, ξ=x/√t, and (e^{−ξ²/2})'''=(3ξ−ξ³)e^{−ξ²/2}, so u_xxxx=c_2t^{−2}(ξ³−3ξ)e^{−ξ²/2}<0 for 0<ξ<√3. Contradiction. ∎

*Remarks.* √3 is exact: [NVV, §2.6] prove 𝔹=cΦ on [√3,∞), so there B solves the equation. The mechanism is that of B(iv): against a solution of the infinitesimal equation a finite move has the extra gain −(a⁴/12)u_xxxx+O(a⁶), which is positive for 0<ξ<√3. The two key facts can be quoted: "𝔹 is strictly decreasing on [0,∞)" is
[NVV, §2.5], and the failure of the Bellman inequality for Φ, all small steps and 0<x<√3 is stated in [NVV, §2.6]. So Claim 4 is a short corollary of [NVV]. On (0,1) it also follows from the jumps of 𝔹' on a dense set; the new range is (1,√3), where [NVV] say that they have no clear idea about 𝔹.

## 6. Remarks on the statements

1. (G1) is needed only for each fixed x∈Ω. (I) and (G2) enter the *necessity* proof through the comparison principle.
2. (P3) cannot be omitted: D=[−1,1], F=f=0, g=10 at ±1, g=0 in (−1,1), all chords admissible. Then B=10 on D, while V=0 in (−1,1), V(±1)=10 satisfies (P1), (P2), (P4).
3. The function −4−x_2²−(1−x_2)²|x_1| of Claim 2 (ii) is not concave on M (for x_1>0 its Hessian has determinant −4(1−x_2)²), so it is not itself a majorant with the discrete inequality; the proof has to pass through a smaller concave function, as in 3.2.
4. Claim 3 (a), (b): minimality needs only V ≥ 0 and the equation in Ω, not (P3), (P4), because the optimal strategies use short chords and stay in Ω.
5. The interpreted equation is weak whenever some chord direction carries no gain and V may be affine in it (4.4). "Solvability" in Claim 1 is therefore really the existence of a finite supersolution with (P1), (P3), (P4); the new information about B is the subsolution property.
6. Special cases checked against Claim 1: d=1, D=[−1,1], F(x,α)=f(x,α)=α², g=0 gives B=1−x² and ½B''+1=0; D=Ω=ℝ, F=f=0, g bounded and upper semicontinuous gives B=sup g, with (P3), (P4) void; 𝒞=ℝe_1∪ℝe_2 on [0,1]², F=f=0, gives the least separately concave majorant.

## 7. Claim 5 (literature; relation to the sheet)

**Does it answer the question?** §5, fifth bullet of [NTV01]: "if we find a way to interpret the equation, its solvability is not equivalent to our original problem. We do not know if it is necessary, because we do not know apriori that B is smooth, and we do not know if it is sufficient." With the interpretation proposed there (supremum
attained at a non-zero α) and the viscosity sense for non-smooth functions, Claims 1–4 give:
 * *yes to both*, without any smoothness, for all problems with (I), (G1), (G2); this covers all dyadic problems on convex domains with additive gains, in the source §3.3 and §4 (Claims 1, 3(c));
 * *no to both* in general, for nonconvex domains (long chords) and for non-additive gains (Claim 2); for a problem of the source itself, §3.2, sufficiency fails (Claim 3(d)); for a natural non-additive problem necessity fails (Claim 4);
 * for the two other nonconvex problems of the source (§2.3, §3.1) the equation is still correct and B is its least solution (Claims 3(a), (b)).

The question is methodological and fixes no class of problems. So this is a complete answer *for this interpretation of "solution"* (viscosity sense plus the side conditions (P1), (P3), (P4)), not for every conceivable one; e.g. nothing is said about the existence of C² solutions.

**What is in print** (papers opened by me unless marked †).
 * *Claim 1.* Special case F=H=0, 𝒦={0} (B is then an envelope): A. Oberman, Proc. AMS 135 (2007) 1689–1694 (the convex envelope is the viscosity solution of max{u−g,−λ_1(D²u)}=0, with a stochastic control interpretation; abstract and introduction seen); A. Oberman, Y. Ruan, arXiv:1605.03155 (ARMA 2017), Theorem 2.13: for a symmetric spanning
 direction set 𝒟, on a bounded domain and with their compatibility condition (12), the 𝒟-convex envelope is the unique viscosity solution of max{u−g,−λ_𝒟(D²u)}=0 with u=g on the boundary. The tools are standard: Perron's method and Aleksandrov's theorem ([CIL] = Crandall–Ishii–Lions, arXiv:math/9207212, Theorems 4.1, A.2), and "value function = viscosity
 solution" for controlled diffusions. That B is the least function with the *discrete* inequalities is classical (Burkholder; [NTV01] §§1.1, 2.3.3; Volberg's lectures arXiv:1106.3899, Lemma in §5.1). On strip-like nonconvex domains the *non-dyadic* Bellman function is the minimal locally concave function: Stolyarov–Zatitskiy (arXiv:1412.5350, main theorem;
 arXiv:2204.12719, Theorem 4.4), Ivanisvili–Osipov–Stolyarov–Vasyunin–Zatitskiy (arXiv:1205.7018), Ivanisvili–Stolyarov–Vasyunin–Zatitskiy (arXiv:2305.03523, abstract seen). The first paper says (end of its §7) that the analogous duality for dyadic problems has not been studied in this way. I found no paper with the equivalence of Claim 1 for chords with gains
 and drifts, and no use of viscosity solutions for the necessity question in the Bellman function literature.
 * *Claim 2 (i)* is essentially in Slavin–Vasyunin (arXiv:0709.4332, Trans. AMS 363 (2011)): Theorem 2c says that b_ε is the Bellman function of the non-dyadic problem for ε<1, Theorem 2d that the dyadic one is +∞ off the lower boundary for ε ≥ √2 ln 2 (closed strips). The conclusion about the equation is not drawn there. Claims 2 (ii)–(iv): not found.
 * *Claim 3.* (a): B=8(ln x_2−x_1) is in the source (§2.3.5). (b): B=16√(uv)−4uv is the exact function by Vasyunin–Volberg (2006)†, as quoted in the sheet. Minimality among viscosity supersolutions in Ω: not found. (c): the exact functions are known and were found by solving Monge–Ampère equations: for Carleson, Melas (2005)† and Vasyunin–Volberg
 (arXiv:0803.2247, Theorem 2); for Burkholder, Burkholder (1984)† and Vasyunin–Volberg (arXiv:1006.2633, Theorem 1; they note that the function is not C² on some hyperplanes). So for these two problems necessity could also be read off from explicit formulas; I checked the Carleson one numerically (§8). (d): V_p is *exactly* the Bellman function of the *non-dyadic*
 A_∞ problem: Vasyunin, St. Petersburg Math. J. 15 (2004) 49–79, Theorem 2_∞ (with r_+=−σ, s_+=a), and Theorem 1_∞ there has the sharp constant (1−a)^p/(1−pa)=K and the sharp range p<1/a. The dyadic failure for ln 2/ln λ<p<1/a is parallel to Slavin–Vasyunin's Theorem 2d and to the known smaller dyadic range for A_1 weights (Melas†, Osękowski 2013);
 I did not find it stated for the A_∞ condition used here.
 * *Claim 4* is not stated in [NVV] but is a short corollary of §§2.4–2.6 there (see §5). Related: Holmes–Volberg, arXiv:1809.06469 (discrete square function problems as obstacle problems, "heat envelopes"), and Stolyarov–Vasyunin–Zatitskiy–Zlotnikov, arXiv:2102.11568 (abstract seen: for tail estimates of martingales with bounded square function a supersolution is used, because the
 reduction to a known Bellman function "does not work exactly").
 * Searches: arXiv listings for "Bellman function" with dyadic/martingale/concave/viscosity up to December 2026, web searches, and the list of 101 works citing [NTV01] in a citation index (titles only). The 2020 book of Vasyunin and Volberg has a chapter on stochastic control and Bellman functions; I saw only its table of contents and preview, so it should be checked for remarks on necessity.

**Literature verdict.** NEW AS FAR AS I CAN TELL: Claim 1 in the stated generality, Claims 2 (ii)–(iv), the failure of sufficiency in 3 (d), the minimality in 3 (a), (b). KNOWN OR NEARLY KNOWN: 2 (i) (combination of two printed theorems), 4 (short corollary of [NVV]), the formulas for B in 3 (a), (b), and the function V_p with its bounds in 3 (d).

## 8. Numerics (evidence only)

`code_blind_A/check_examples.py` (log beside it): relative size of λ_max of the Hessians of b_ε and V_p below 10^{−15} at random points; the partial sums of 3.1; the majorant of 3.2 on 1.4 million random admissible chords (minimal gap 0) and value iteration on a grid of step 1/8 for the comb, where the grid value stays below both bounds and equals −4−x_2² on x_1=0;
1<ln 2/ln λ<1/a and x_1^p ≤ V_p ≤ Kx_1^p for nine values of C between 1.0001 and 10^6; the discrete two-weight inequality; the sign change of Φ−(mean of Φ) at √3 with the predicted size (a⁴/12)(ξ³−3ξ)e^{−ξ²/2}.
`code_blind_A/check_carleson.py`: the exact function of Vasyunin–Volberg (Theorem 2 of arXiv:0803.2247) satisfies the equation of 4.4 at random points, and so does 4(F−𝐟²/(1+M)).

## References

[NTV01] F. Nazarov, S. Treil, A. Volberg, *Bellman function in stochastic control and harmonic analysis*, Oper. Theory Adv. Appl. 129 (2001) 393–423 (section and formula numbers from the 31-page preprint).
[NVV] F. Nazarov, V. Vasyunin, A. Volberg, *On a Bellman function associated with the Chang–Wilson–Wolff theorem: a case study*, arXiv:2204.01336v1.
[CIL] M. Crandall, H. Ishii, P.-L. Lions, *User's guide to viscosity solutions of second order partial differential equations*, Bull. AMS 27 (1992) 1–67, arXiv:math/9207212.
