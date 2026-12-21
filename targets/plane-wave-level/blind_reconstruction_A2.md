# Blind reconstruction A2 (level 2): L2 and L4 for the random plane wave at levels ℓ ≠ 0

Curated by Paata Ivanisvili.

**Role and level.** Blind reconstructor A, **level-2 reconstruction**. Input: the
statements without proofs in `blind_statements_A2.md` (Lemmas E, MF, K, ∂, the Assembly,
the rectangle version). Everything below is my own proof unless an external theorem is
cited, and for each cited theorem I check its hypotheses.

**Reading.** I read `blind_statements_A2.md`, my level-1 file `blind_reconstruction_A.md`
(cited as [L1]; unchanged), `targets/plane-wave-variance/constructor_A.md` (cited as
[PV]), and the literature, kept in /tmp: Beliaev–McAuley–Muirhead 2022 (cited as [BMM22]),
Gass–Stecconi (their Kac–Rice statement), and Di Bernardino–Shevchenko–Todino
arXiv:2406.01725 (cited as [DST]; it cites Estrade–León 2016 for its Lemma EL). I opened no other file in `targets/plane-wave-level/`
and no planning notes.

## 0. Status log

- 2026-12-21 06:49 PT: file created. The proofs of E, MF, ∂, K and the Assembly were planned
  before writing.
- 2026-12-21 06:53 PT: §3 (E), §4 (MF) and §5 (∂) written.
- 2026-12-21 06:55 PT: §6 (K) written. DST's Lemma EL / Thm TCL checked in /tmp, as a
  cross-check only.
- 2026-12-21 06:57 PT: §7 (Assembly → L2) and §8 (rectangles → L4) written.
- 2026-12-21 07:10 PT: numerics. The spectral identity of K is confirmed; MF and E hold in
  18/18 sampled cases (§9).
- 2026-12-21 07:12 PT: final pass (references to [L1] Lemma 3.1(d),(e) fixed; DST constant
  checked). Verdicts: E, MF, K (one cited step), ∂, Assembly, Rectangles VALID; L2 and L4
  VALID at level 2.

## 1. Verdicts

| Item | Verdict | Route |
|---|---|---|
| E (topological identity) | VALID | own proof: holes ↔ σ = −1 curves (via [L1] Lemma 3.1), χ(Q) = 1 − h(Q) |
| MF (Morse formula) | VALID | own proof: Hopf Umlaufsatz + argument principle on ∂E_R; (g1)–(g5) by Bulinskaya |
| K (Var χ_int ≤ C_ℓ R³) | VALID, with one cited step | two-point Kac–Rice with signed marks; Taylor expansion in the cross-covariance; the linear term cancels spectrally |
| ∂ (E χ_∂² + E P_R² ≤ C R²) | VALID | Rolle: P_R ≤ 1 + N_∂/2, \|χ_∂\| ≤ N_∂; local Jensen in the complexified angle; Minkowski |
| Assembly | VALID | the four-term identity + [L1] Thm 4.12 / Cor 4.14 |
| Rectangle version | VALID | same proofs with straight sides; vertex term in {0,…,4}; ∫_{S¹}\|\hat 1_{RD}\|² dσ ≤ C R |
| **L2** | **VALID (level 2)** | Var N_ℓ(R) ≤ C_{ℓ,γ} R^{10/3+γ} for every fixed ℓ |
| **L4** | **VALID (level 2)** | upper bound R^{10/3+γ} on RD for N_ES and N_LS at every ℓ; with [BMM22] the two-sided bound |

The cited step in K is the second-factorial-moment Kac–Rice formula with signed,
discontinuous marks (§6.1). All its hypotheses are checked, but the weighted form is
obtained from the standard statement by approximation, not quoted verbatim (§10).

## 2. Conventions

F is the random plane wave on ℝ², with covariance J_0(|x − y|) and spectral measure
dσ/(2π) on S¹. As in [L1] §2, ∇F ~ N(0, I/2), and the Hessian H = ∇²F is independent of
∇F(x) at the same point. Write a = tr H/2, b = (H_11 − H_22)/2, c = H_12. These are
independent with variances 1/4, 1/8, 1/8, det H = a² − b² − c², and F = −tr H = −2a
(Helmholtz). I use "a.s." for "with probability one, simultaneously for all R in a
countable set", or for all R > 0 when this is stated.

Notation from the brief: E_R(u) = {x ∈ D̄(R) : u(x) ≥ ℓ}; P_R is the number of components
of E_R meeting ∂D(R); a *hole* of a compact set Q ⊂ ℝ² is a bounded component of ℝ² ∖ Q;

  χ_int(R) = Σ_{x ∈ D(R), ∇F(x)=0, F(x)>ℓ} sgn det ∇²F(x),
  χ_∂(R) = Σ_{y ∈ ∂D(R), (F|_{∂D(R)})'(y)=0, ∂_rF(y)>0, F(y)>ℓ} ε(y),

with ε(y) = +1 at a local maximum and −1 at a local minimum of F|_{∂D(R)}. Also

  N_∂(R) = #{critical points of F|_{∂D(R)}}.

From [L1] I reuse Lemma 3.1 (the inner sign σ of a level curve, the bijection of level
curves with pits and islands, components of {u ≥ ℓ} as closures of islands), Lemma 2.1 and
Corollary 3.4 (regularity and measurability), and Theorem 4.12 / Corollaries 4.13–4.14
(the bound on Var N^<_ℓ for ℓ ≥ 0, and on islands for ℓ ≤ 0).

## 3. Lemma E (topological identity) — VALID

**Statement (brief).** Let u be a real-analytic solution of Δu + u = 0 on ℝ², ℓ a regular
value of u, and suppose no y ∈ ∂D(R) has u(y) = ℓ and ∂_τu(y) = 0. Then
N^>_ℓ(R) − N^<_ℓ(R) = χ(E_R) − P_R.

**Proof.**

*Step 1 (structure of E_R).* The level set Z := {u = ℓ} is a 1-dimensional embedded
analytic submanifold (ℓ is regular). By the transversality hypothesis, Z meets the circle
C := ∂D(R) at finitely many points (the "corners"), each transversally: Z ∩ C is the zero
set of the analytic function θ ↦ u(R e^{iθ}) − ℓ, and that function is not identically
zero because its zeros are simple. Near an interior point of D(R) with u = ℓ, E_R is a
smooth half-plane. Near a point of C with u > ℓ, it is the closed disc. Near a corner, it
is the intersection of two closed half-planes with transversal smooth boundaries, i.e. a
closed quadrant. Moreover E_R is the closure of its interior: a point of E_R with u = ℓ is a
limit of points with u > ℓ, by regularity of ℓ in D(R) and transversality on C. Hence E_R is
a compact topological 2-manifold with boundary (smooth except at the finitely many corners),
with finitely many components Q_1, …, Q_m, and ∂E_R is a finite disjoint union of piecewise
smooth Jordan curves.

*Step 2 (components missing C).* Let Q be a component of E_R with Q ∩ C = ∅. Then Q is a
compact subset of D(R). Points of D(R) ∖ E_R have u < ℓ, so Q is relatively open in
{u ≥ ℓ}: near q ∈ Q ⊂ D(R), E_R and {u ≥ ℓ} coincide, and E_R is locally connected.
Q is also closed, so Q is a compact component of {u ≥ ℓ}. By [L1] Lemma 3.1(e), the
components of {u ≥ ℓ} are exactly the closures of the islands (bounded or not). Q is
compact and contained in D(R), so Q = Ī for an island I with Ī ⊂ D(R). Conversely, the
closure Ī of an island I with Ī ⊂ D(R) is a compact component of {u ≥ ℓ} inside D(R), hence a component of
E_R missing C. This gives

  m − P_R = N^>_ℓ(R).   (E.1)

*Step 3 (holes lie in D(R)).* Let Q be a component of E_R and H a hole of Q (a bounded
component of ℝ² ∖ Q). Let y ∈ ℝ² ∖ Q with |y| ≥ R. Since Q is closed, some disc B(y, δ)
misses Q. That disc is connected and meets ℝ² ∖ D̄(R), which is connected, unbounded and
disjoint from Q. So y lies in the unbounded component of ℝ² ∖ Q. Hence H ⊂ D(R).

Moreover ∂H ⊂ D(R). ∂H ⊂ Q (the boundary of a component of the complement of a closed set
lies in the set), and ∂H ⊂ H̄ ⊂ D̄(R). Let q ∈ ∂H ∩ C. If u(q) > ℓ, then all points of D̄(R)
near q lie in Q, so the points of H near q would lie outside D̄(R), which is impossible. If
u(q) = ℓ, q is a corner, where E_R is locally a closed quadrant (Step 1). Other components
of E_R are at positive distance from q, so near q the complement ℝ² ∖ Q is a connected
three-quarter disc, and it meets ℝ² ∖ D̄(R). Then the points of H near q would be in the
unbounded component, which is again impossible. So ∂H ⊂ D(R).

*Step 4 (holes ↔ σ = −1 curves).* Let H be a hole of Q and q ∈ ∂H. Then q ∈ Q ∩ D(R) and
u(q) = ℓ: if u(q) > ℓ, a neighbourhood of q would lie in Q, contradicting q ∈ ∂H. So
∂H ⊂ Z ∩ D(R). Take a small disc B around q, split by Z into the side B⁺ = {u > ℓ} and the
side B⁻ = {u < ℓ}. Then B⁺ ∪ (Z ∩ B) ⊂ Q (connected to q, inside D(R), u ≥ ℓ), and
B⁻ ∩ Q = ∅. H has points in B, necessarily in B⁻, and B⁻ is connected, so B⁻ ⊂ H. Hence
Z ∩ B ⊂ ∂H. So ∂H ∩ Γ is open and closed in the level curve Γ through q, i.e. Γ ⊂ ∂H.
Thus ∂H is a union of level curves Γ. Each is contained in D(R), so it is bounded and
closed, hence compact, i.e. a Jordan curve rather than a properly embedded line. H lies on the {u < ℓ} side of each, and Q on the {u > ℓ} side.

  (i) *H ⊂ ins(Γ) for each boundary curve Γ of H.* H is connected and disjoint from Γ, so
  H ⊂ ins(Γ) or H ⊂ ext(Γ). Suppose H ⊂ ext(Γ). Then the exterior collar of Γ is {u < ℓ}
  and lies in H, so no point of Γ is a limit of Q ∩ ext(Γ). Hence Q ∩ ext(Γ) is clopen in Q,
  and it is empty because Q ⊃ Γ is connected. Then ext(Γ) is connected and disjoint from Q,
  so it lies in a single component of ℝ² ∖ Q. That component is unbounded and contains H,
  a contradiction. So H ⊂ ins(Γ), and the inner side of Γ is {u < ℓ}, i.e. σ(Γ) = −1.

  (ii) *∂H is one curve.* If Γ_1 ≠ Γ_2 ⊂ ∂H, then H ⊂ ins(Γ_1) ∩ ins(Γ_2), so the two
  disjoint Jordan curves are nested, say Γ_2 ⊂ ins(Γ_1). Then Γ_1 ⊂ ext(Γ_2), and the points
  of H near Γ_1 lie in ext(Γ_2), contradicting H ⊂ ins(Γ_2). So ∂H = Γ_H, a single curve.
  H is open, and relatively closed in the connected set ins(Γ_H) (it does not meet
  ∂H = Γ_H), so H = ins(Γ_H).

  (iii) *Conversely*, let Γ ⊂ D(R) be a level curve with σ(Γ) = −1. Its outer collar
  ({u > ℓ}, inside D(R)) is connected and lies in E_R, hence in one component Q_Γ, and
  Γ ⊂ Q_Γ. The inner collar is {u < ℓ}, so no point of Γ is a limit of Q_Γ ∩ ins(Γ).
  This set is therefore clopen in Q_Γ, and it is empty. Hence ins(Γ) is a connected open
  subset of ℝ² ∖ Q_Γ with boundary Γ ⊂ Q_Γ, so it is a component of ℝ² ∖ Q_Γ, i.e. a hole
  of Q_Γ, with boundary Γ.

The maps H ↦ Γ_H and Γ ↦ ins(Γ) are mutually inverse, between holes of components of E_R
and σ = −1 level curves contained in D(R). By [L1] Lemma 3.1(d) (with the convex set G = D(R)), the latter number is N^<_ℓ(R).
(Transversality also shows that a level curve contained in D̄(R) lies in D(R): touching C
would mean tangency. So "U ⊂ D(R)" ⟺ "Ū ⊂ D(R)" in Step 2.) Therefore

  Σ_Q h(Q) = N^<_ℓ(R),   (E.2)

where h(Q) is the number of holes of Q.

*Step 5 (Euler characteristic).* Each component Q is a compact connected planar
2-manifold with boundary whose complement has h(Q) bounded components. Its boundary curves
are the outer boundary and the boundaries of the h(Q) holes, one curve per hole by Step 4.
So Q is homeomorphic to a closed disc with h(Q) open discs removed, and χ(Q) = 1 − h(Q).
Independently of Step 4(ii), Alexander duality in S² = ℝ² ∪ {∞} gives the same: Q is a
compact ENR, so Ȟ¹(Q) = H¹(Q), and H̃_0(S² ∖ Q) ≅ Ȟ¹(Q). Hence b_1(Q) = h(Q), b_0(Q) = 1
and b_2(Q) = 0, since Q ≠ S².
Summing, with (E.1)–(E.2):

  χ(E_R) = m − N^<_ℓ(R) = N^>_ℓ(R) + P_R − N^<_ℓ(R).   ∎

*Hypotheses used.* The Jordan curve theorem and [L1] Lemma 3.1, which was proved at level 1
for every C^∞ function u with ℓ a regular value. So Lemma E does not use the Helmholtz
equation; it is pure planar topology given regularity and transversality.

*A.s. hypotheses for F.* ℓ is a regular value of F a.s. ([L1] Lemma 2.1, Bulinskaya for
(F − ℓ, ∇F)). The transversality condition holds a.s. for each fixed R, by Bulinskaya for
θ ↦ (F(Re^{iθ}) − ℓ, ∂_θF(Re^{iθ})), a C¹ process of one variable with values in ℝ² whose
values have a bounded density (F(y) and ∂_τF(y) are independent, N(0,1) and N(0,1/2)).

## 4. Lemma MF (Morse formula) — VALID

**(g1)–(g5) hold a.s.**, for each fixed R, and hence simultaneously for all R in a countable
set. I use Bulinskaya's lemma (Azaïs–Wschebor 2009, Prop. 1.20): if X: I → ℝ^{d+1} is a
random field on a compact I ⊂ ℝ^d with C¹ paths, and the densities of X(t) are bounded
near u uniformly in t, then a.s. X never takes the value u.

- (g1): X = (∇F, F − ℓ) on ℝ² (d = 2). The law of (∇F(x), F(x)) is N(0, diag(½, ½, 1)).
- (g2): X = (∇F, det ∇²F), with ∇F(x) ⊥ ∇²F(x). ∇F(x) has a bounded density, and so does
  det ∇²F(x) = a² − b² − c² (density ≤ 4, [L1] Lemma 6.5).
- (g3): X(θ) = (F(Re^{iθ}) − ℓ, ∂_τF(Re^{iθ})) (d = 1). F(y) ⊥ ∂_τF(y), with laws N(0,1)
  and N(0,½).
- (g4): put g(θ) = F(Re^{iθ}). Then g' = R∂_τF and g'' = R²∂_ττF − R∂_rF, evaluated at
  y = Re^{iθ}. Take X = (g', g''). Here ∂_τF(y) ~ N(0,½) is independent of
  (∂_ττF(y), ∂_rF(y)), and Var(R²∂_ττF − R∂_rF) = (3/8)R⁴ + R²/2 > 0.
- (g5): X(θ) = ∇F(Re^{iθ}) ∈ ℝ² (d = 1), with law N(0, I/2).

In each case the paths are C^∞ and the Gaussian law of X(t) is nondegenerate with
covariance independent of t (stationarity and isotropy). So the densities are uniformly
bounded.

**The identity (deterministic, given (g1)–(g5) and the transversality of E).** Write
E = E_R(F) and C = ∂D(R).

*Interior term.* By (g1) and (g5), ∇F ≠ 0 on ∂E. The zeros of ∇F in E lie in
int E = D(R) ∩ {F > ℓ}. They are nondegenerate by (g2), hence finite in number, and the
index of ∇F at such a zero x is sgn det ∇²F(x). For each component Q of E, the argument
principle (degree theory for planar vector fields: excise small discs around the zeros) gives

  2π Σ_{x ∈ Q, ∇F(x)=0} sgn det ∇²F(x) = Σ_{β ⊂ ∂Q} Δ_β arg ∇F,   (MF.1)

where the sum is over the boundary curves β of Q, oriented with Q on the left, and Δ_β is
the change of a continuous argument along β.

*Turning.* Hopf's Umlaufsatz for piecewise C¹ Jordan curves, with exterior angles in
(−π, π) at the corners, says that turning(T) + Σ (exterior angles) = 2π for a
counterclockwise curve. Here T is the unit tangent, and corners are transversal
intersections of Z with C, so they are not cusps. By §3, ∂Q consists of the outer curve
(counterclockwise) and one curve per hole (clockwise, contributing −2π). Hence

  Σ_{β ⊂ ∂Q} [turning_β(T) + Σ_{corners of β} ext. angles] = 2π(1 − h(Q)) = 2πχ(Q).   (MF.2)

Subtract (MF.1) from (MF.2). It remains to show that, summed over all β, the quantity
turning(T) + ext. angles − Δ arg ∇F equals 2πχ_∂(R). Split each β into *level arcs* (in
Z ∩ D(R), possibly whole level curves) and *boundary arcs* (maximal arcs of C ∩ {F ≥ ℓ},
or all of C).

*(a) Level arcs contribute 0.* On a level arc, Q lies on the side where F increases, so
the inward normal of Q is ∇F/|∇F| = J T, where J is rotation by +π/2 (Q on the left). Thus
arg ∇F = arg T + π/2 along the arc, and turning(T) = Δ arg ∇F exactly.

*(b) Boundary arcs.* A boundary arc is traversed counterclockwise on C (Q ⊂ D̄(R) lies on
the left), with T = J n, where n is the outer radial normal. With polar angle θ, the turning
from θ_1 to θ_2 is θ_2 − θ_1. Put φ := arg(∂_rF + i ∂_τF) = arg ∇F − θ. It is continuous
along C by (g5), and Δ arg ∇F = (θ_2 − θ_1) + Δφ. So turning − Δ arg ∇F = −Δφ.

*(c) Corners.* Let a boundary arc β run from the corner c_1 to the corner c_2. F ≥ ℓ on β
and ∂_τF ≠ 0 at corners by (g3), so ∂_τF(c_1) > 0 and ∂_τF(c_2) < 0, i.e. φ(c_1) ∈ (0, π)
and φ(c_2) ∈ (−π, 0). The level-arc tangent is T = J^{−1}∇F/|∇F|, with argument
θ + φ − π/2, and the circle tangent has argument θ + π/2. The exterior angle at c_1 (from
level arc to circle) is therefore π − φ(c_1) ∈ (0, π). At c_2 (from circle to level arc) it
is (φ(c_2) − π) + 2π = π + φ(c_2) ∈ (0, π).

*(d) Counting.* Let φ̃ be the continuous lift of φ along β with φ̃(c_1) = φ(c_1), and write
φ̃(c_2) = φ(c_2) + 2πK with K ∈ ℤ. The contribution of β and its two end corners is

  −(φ(c_2) + 2πK − φ(c_1)) + (π − φ(c_1)) + (π + φ(c_2)) = 2π(1 − K).

The points of β where φ̃ ∈ 2πℤ are exactly the critical points y of F|_C on β with
∂_rF(y) > 0. Interior points of β have F > ℓ. Points with ∂_rF < 0 have φ ∈ π + 2πℤ, and
∂_rF = 0 at a critical point is excluded by (g5). At such a y the crossing is transversal:
d(∂_τF)/dθ = g''/R ≠ 0 by (g4). It is downward if y is a local maximum of F|_C (∂_τF goes
from + to −), and upward if y is a local minimum. Since φ̃ starts in (0, π) and ends in
(2πK − π, 2πK), the net number of downward crossings of 2πℤ is 1 − K. So the contribution
is 2π Σ_{y ∈ β, ∂_rF(y) > 0} ε(y). If C ⊂ {F > ℓ}, the single boundary curve C has no
corners. Its contribution is 2π − (2π + Δ_Cφ) = −Δ_Cφ = 2π × (net downward crossings), the
same sum over all of C. If C ∩ E = ∅, there are no boundary arcs and χ_∂ = 0.

Summing over all components and curves: 2πχ(E) − 2πχ_int(R) = 2πχ_∂(R). ∎

*Checks.* For f = x_1 on D(1) with ℓ = −2: χ = 1, χ_int = 0, and the boundary maximum at
(1,0) has ∂_rf = 1 > 0 and counts +1. The minimum at (−1,0) has ∂_rf < 0 and does not
count. For f = |x|² + ηx_1 (0 < η small) with ℓ = ½: E is an annulus (χ = 0). The interior
minimum lies below ℓ. The boundary maximum (θ = 0) and minimum (θ = π) both have
∂_rf > 0, giving +1 − 1 = 0. The identity does not use Δu + u = 0. It is the planar
stratified Morse formula, but proved here directly, so no Morse theorem on manifolds with
corners is invoked. The only classical inputs are the argument principle (∇F ≠ 0 on ∂Q) and
the Umlaufsatz (piecewise C¹ Jordan curves without cusps).

**Measurability.** On the full-measure event where (g1)–(g5) and transversality hold,
χ_int, χ_∂ and N_∂ are locally constant functions of F|_{D̄(R+1)} in the C² topology. By the
implicit function theorem, nondegenerate zeros of ∇F and of g', transversal crossings, and
their signs persist under C²-small perturbations, and no new ones appear near ∂E or C.
Hence these counts are Borel. P_R = χ_int + χ_∂ + N^<_ℓ(R) − N^>_ℓ(R) a.s. is then measurable,
by [L1] Cor 3.4 for N^≷.

## 5. Lemma ∂ (boundary terms) — VALID

**Claim.** For R ≥ R_0 := 4 and every ℓ: E N_∂(R)² ≤ C R², hence E χ_∂² + E P_R² ≤ C R², with
C independent of ℓ.

*Deterministic bounds.* |χ_∂| ≤ N_∂. For P_R: if F − ℓ has no zero on C, then P_R ≤ 1.
Otherwise its zeros on C are simple by (g3), and they split C into arcs, alternately in
{F > ℓ} and {F < ℓ}. By Rolle, each arc between consecutive zeros contains a critical point
of F|_C, so #zeros ≤ N_∂. Each component Q of E meeting C contains a whole closed arc of
C ∩ {F ≥ ℓ} (the maximal arc through any point of Q ∩ C is connected, lies in E, and so lies
in Q), and distinct components contain distinct arcs. Hence P_R ≤ max(1, #zeros/2)
≤ 1 + N_∂/2.

*Second moment of N_∂ (local Jensen).* F extends to an entire function on ℂ², and so does
g(w) = F(R cos w, R sin w) on ℂ. Its real critical points are the zeros of g' on [0, 2π).
Take m = ⌈2πR⌉ centres θ_j = 2πj/m, so that the intervals [θ_j − 1/(2R), θ_j + 1/(2R)] cover
the circle, and put y_j = Re^{iθ_j}. For |w − θ_j| ≤ 2/R, write w = θ + iτ. Then, for R ≥ 4:

- the imaginary part of (R cos w, R sin w) has modulus R|sinh τ| ≤ 2.1;
- its real part lies within distance 3 of y_j.

By [PV] Lemma P4 (|u(x + iy)| ≤ 2e^ρ sup_{D(x,ρ)}|u| for |y| ≤ ρ/(96e)) with ρ = 600, we
get |g| ≤ M_j := 2e^{600} sup_{D(y_j, 603)} |F| on |w − θ_j| ≤ 2/R. By Cauchy,
|g'| ≤ R M_j on |w − θ_j| ≤ 1/R. Also g'(θ_j) = R∂_τF(y_j). Jensen's formula for g' on
the disc of radius 1/R then gives

  #{zeros of g' in |w − θ_j| ≤ 1/(2R)} ≤ log_+(M_j/|∂_τF(y_j)|)/log 2.

Summing over j, N_∂ ≤ Σ_{j=1}^m log_+(M_j/|∂_τF(y_j)|)/log 2. Each summand has L² norm
≤ C, uniformly in j and R:

- log_+ M_j ≤ 601 + log_+ sup_{D(y_j,603)}|F|, and sup_{D(y,603)}|F| has Gaussian tails
  ([PV] Lemma P1 and Borell–TIS, or [PV] Lemma P2 with Cauchy–Schwarz);
- ∂_τF(y_j) ~ N(0, ½), and E log²_+(1/|N(0,½)|) < ∞.

By Minkowski, ‖N_∂‖_2 ≤ C m ≤ C' R. So E N_∂² ≤ C R², and

  E χ_∂² + E P_R² ≤ E N_∂² + E(1 + N_∂/2)² ≤ C R².   ∎

(Only stationarity, analyticity and [PV] Lemma P4 are used. The bound does not depend on ℓ.)

## 6. Lemma K (Var χ_int(R) ≤ C_ℓ R³) — VALID, with one cited step

### 6.0 Gaussian inputs

Let V(x) = (∇F(x), ∇²F(x)) ∈ ℝ⁵, with coordinates (F_1, F_2, F_11, F_22, F_12). It is
centred and stationary, and Σ_0 = Cov V(0) = diag(½, ½) ⊕ Cov(H) is nondegenerate. Put
r(z) = Cov(V(0), V(z)) ∈ ℝ^{5×5}. Its entries are ±∂^γ K(z) with K(z) = J_0(|z|) and
2 ≤ |γ| ≤ 4. Spectrally, r_{ab}(z) = ∫_{S¹} c_{ab}(λ) e^{iλ·z} dσ(λ)/2π, with c_{ab}
polynomial in λ, hence bounded on S¹. The Bessel asymptotics (or [PV] Lemma J) give
‖r(z)‖ ≤ C_r (1 + |z|)^{−1/2}.

(N1) *(∇F(0), ∇F(z)) is nondegenerate for z ≠ 0.* If a·∇F(0) + b·∇F(z) = 0 a.s., then
(a·λ) + (b·λ)e^{iλ·z} = 0 for σ-a.e. λ, hence for all λ ∈ S¹ by continuity. If b ≠ 0, then
on the open arc where b·λ ≠ 0 we get e^{iλ·z} = −(a·λ)/(b·λ) ∈ ℝ, so λ·z ∈ πℤ there. This is
impossible: λ ↦ λ·z is a non-constant analytic function of the angle. So b = 0, and then
a = 0.

(N2) *Var(F(0) | ∇F(0), ∇F(z)) > 0.* If F(0) = a·∇F(0) + b·∇F(z) a.s., then
1 = i(a·λ) + i(b·λ)e^{iλ·z} on S¹. Adding the identities at λ and −λ gives
1 = −(b·λ) sin(λ·z), which fails at λ ⊥ b.

(N3) *Joint law at large lag.* Σ(r) := [[Σ_0, r], [r^T, Σ_0]] ≥ (λ_min(Σ_0) − ‖r‖) I.
Fix c_0 = λ_min(Σ_0)/2 and r_0 with C_r(1 + r_0)^{−1/2} ≤ c_0. Then for |z| ≥ r_0 the
10-vector (V(0), V(z)) has covariance Σ(r(z)) ≥ c_0 I.

(N4) *Hypotheses of [BMM22] Assumption a:minimal* (BMM.tex, lines 186–200), needed for
their Prop. p:vb (E N_crit(D_R)² ≤ c R⁴, from Muirhead 2019 Thm 1.3):

- F is C³ (indeed analytic);
- Var F = 1 and Cov ∇F = ½ I;
- the derivatives of the covariance of order ≤ 2 tend to 0 at ∞ (J_0 and its
  derivatives are O(|z|^{−1/2}));
- ∇²F(0) is nondegenerate;
- (F(x), F(0), ∇F(x), ∇F(0)) is nondegenerate for x ≠ 0. By the spectral argument of (N1),
  a relation gives (α + iγ·λ)e^{iλ·x} + (β + iδ·λ) = 0 on S¹. Now e^{i|x|cos(t − t_0)} has
  nonzero Fourier coefficients i^n J_n(|x|) for all n > |x|, and multiplying by a nonzero
  trigonometric polynomial of degree ≤ 1 cannot give degree ≤ 1. The vanishing of the
  product's coefficients for |n| ≥ 2 is a constant-coefficient recurrence of order ≤ 2. It
  would force the coefficients i^n J_n(|x|) to be geometric for large n, but they are
  nonzero and decay superexponentially. Hence α = γ = 0, and then β = δ = 0.

All hold. Letting the level window of Prop. p:vb grow (monotone convergence; the bound
c R⁴ is uniform in the window) gives E N_crit(S)² < ∞ for every bounded square S. By
stationarity, this is uniform over translates of a fixed square.

### 6.1 The two-point formula (the cited step)

Put ψ(h) = det h · 1(−tr h > ℓ) for h ∈ Sym_2. Since F = −tr ∇²F and det ∇²F ≠ 0 at
critical points (g2), χ_int(R) = Σ_{x ∈ D(R), ∇F(x)=0} w(x) with
w(x) = sgn det ∇²F(x) · 1(F(x) > ℓ), and ψ(h) = w|det h|. Define

  ρ_1 = E[ψ(∇²F(0))] · p_{∇F(0)}(0) = E[det H · 1(−tr H > ℓ)]/π,
  ρ_2(z) = ∫∫ ψ(h)ψ(h') p_{(∇F(0),∇²F(0),∇F(z),∇²F(z))}(0, h, 0, h') dh dh'   (z ≠ 0),

where the density is taken in the 3-dimensional coordinates of Sym_2. By (N1) the
right-hand side is a well-defined conditional expectation: ρ_2(z) is
E[ψψ' | ∇F(0) = ∇F(z) = 0] p_{∇F(0),∇F(z)}(0,0). Then

  E χ_int(R) = ρ_1 |D(R)|,   E χ_int(R)² = E Σ_x w(x)² + ∫∫_{D(R)²} ρ_2(y − x) dx dy.   (K.1)

*Justification.* The unweighted versions, E N_crit(B) = ∫_B ρ_1^{abs} and
E[N_crit(B)N_crit(B')] − E N_crit(B ∩ B') = ∫_B∫_{B'} ρ_2^{abs} (with |det| in place of ψ),
are the Kac–Rice factorial-moment formula. This is Azaïs–Wschebor 2009, Thms 6.2–6.3, as
restated in Gass–Stecconi, thm03. Its hypotheses: ∇F: ℝ² → ℝ² is a C¹ Gaussian field;
∇F(x) is nondegenerate; and (∇F(x), ∇F(y)) is nondegenerate for x ≠ y, by (N1). Both sides
are finite by (N4).

For marks I use the weighted version: the same formula with bounded *continuous* weights
g(∇²F(x)) g'(∇²F(y)) inserted. This is AW Thm 6.4 for one point. For two points it is the
same area-formula / approximate-identity proof, which [DST, Lemma EL] (after Estrade–León
2016, Prop. 1.2) carries out in L² for this field and this mark on squares. Then pass from
continuous w_n → w, |w_n| ≤ 1, converging at every h with det h ≠ 0 and tr h ≠ −ℓ.

- *Left side:* the a.s. finitely many critical points avoid det = 0 (g2) and F = ℓ (g1).
  The convergence is dominated by N_crit(D(R))² ∈ L¹.
- *Right side:* for a.e. z, the conditional law of H_0 given ∇F(0) = ∇F(z) = 0 gives no
  mass to {tr h = −ℓ} (by (N2)) or to {det h = 0}. For the latter: the conditional covariance
  of H_0 is nondegenerate except on the zero set of a real-analytic function of z that is
  nonzero for large |z|, which is a null set. The convergence is dominated by
  ρ_2^{abs} ∈ L¹(D(R)²).

This is the one step I cite rather than prove line by line (see §10).

### 6.2 The estimate

From (K.1): Var χ_int = E Σ_x w² + ∫∫_{D(R)²} (ρ_2(y − x) − ρ_1²) dx dy. The integral is
absolutely convergent, since |ρ_2| ≤ ρ_2^{abs}.

*(0) Diagonal.* E Σ_x w² ≤ E N_crit(D(R)) = ρ_1^{abs} π R².

*(I) Lags |z| ≤ r_0.* Tile ℝ² by squares S_k of side r_0. Then
∫∫_{|y−x| ≤ r_0} ρ_2^{abs} ≤ Σ_{k : S_k ∩ D(R) ≠ ∅} Σ_{k' ∼ k} E[N_crit(S_k) N_crit(S_{k'})],
where k' ∼ k means equal or adjacent. This is ≤ 9 Σ_k E N_crit(3S_k)² ≤ C (R/r_0)² by (N4)
and stationarity. Together with ∫∫_{|y−x| ≤ r_0} ρ_1² ≤ C r_0² R², part (I) is O(R²).

*(II) Lags |z| > r_0.* Here ρ_2(z) = Φ(r(z)), where for ‖r‖ ≤ c_0

  Φ(r) = ∫∫ ψ(h)ψ(h') p_{Σ(r)}(0, h, 0, h') dh dh',

and p_{Σ(r)} is the centred Gaussian density with covariance Σ(r) ≥ c_0 I, by (N3).
Φ(0) = ρ_1², by the factorisation of p_{Σ(0)}. Because Σ(r) is uniformly elliptic, p_{Σ(r)}
and its first two r-derivatives are bounded by C(1 + |v|)⁴ e^{−c|v|²}, uniformly. The weight
ψ ⊗ ψ does not depend on r and grows polynomially. So Φ ∈ C²({‖r‖ ≤ c_0}) and

  |Φ(r) − ρ_1² − DΦ(0)[r]| ≤ C_2 ‖r‖²,

with C_2 uniform for ℓ in compacts. Hence

  |∫∫_{|y−x|>r_0} (ρ_2 − ρ_1²)| ≤ Σ_{a,b} |DΦ(0)_{ab}| |∫∫_{|y−x|>r_0} r_{ab}(y−x)|
      + C_2 ∫∫_{D(R)²} ‖r(y−x)‖².

- *Quadratic term:* ≤ C π R² ∫_{|z| ≤ 2R} (1 + |z|)^{−1} dz ≤ C R³.
- *Linear term (spectral cancellation):* ∫∫_{|y−x| ≤ r_0} |r_{ab}| ≤ C r_0² R². And

    ∫∫_{D(R)²} r_{ab}(y − x) dx dy = ∫_{S¹} c_{ab}(λ) |\hat 1_{D(R)}(λ)|² dσ(λ)/2π,

  with \hat 1_{D(R)}(λ) = ∫_{D(R)} e^{iλ·y} dy = 2πR J_1(R) for |λ| = 1. So the linear term
  is at most C · 4π² R² J_1(R)² ≤ C R, since |J_1(R)| ≤ C R^{−1/2}.

Altogether Var χ_int(R) ≤ C(R² + R² + R + R³) ≤ C_ℓ R³ for R ≥ 1, with C_ℓ bounded for ℓ in
compacts. ∎

*Consistency.* For squares [−N,N]² and u ∉ {0, ±1}, [DST, Thm TCL] gives
Var φ(f, T_N, u) ∼ V(u) · ½ L_1(T_N) L_2(T_N) ≍ N³. This is a CLT normalisation, with the
variance asymptotics in their Prop. th:variance, for the "modified Euler characteristic"
φ = χ_int with the mark 1(−tr ∇²f ≥ u), as in their Lemma EL. Their hypotheses are just
"f the standard Berry field, u ∉ {0, ±1}", which hold here. Their constant is
V(u) = φ(u)² u² (u² − 1)² · (8π²)^{−1}((1 − √2)/3 + ln(1 + √2)) > 0 for u ∉ {0, ±1}, with
φ the standard normal density. So R³ is the true order at those levels, and K cannot be
improved there. I do not need their result, because the
proof above covers discs and rectangles (§8).

### 6.3 Where K uses the specific structure of the random plane wave

Beyond stationarity and smoothness, K uses:

1. **The spectral measure lives on the circle S¹.** On S¹, |\hat 1_{D(R)}|² = 4π²R²J_1(R)²
   is O(R), whereas at λ = 0 it equals π²R⁴: the unit circle sits where \hat 1_{D(R)} has
   decayed. This is what kills the linear term. For a stationary field whose covariance derivatives merely
   decay like |z|^{−1/2}, the linear term could be of order ∫∫ |y − x|^{−1/2} ≍ R^{7/2},
   and K would fail. This is the decisive use.
2. **The decay ‖r(z)‖ ≲ |z|^{−1/2} of the derivatives of J_0 up to order 4.** It makes the
   quadratic term R³ (R² log R would need |z|^{−1} decay).
3. **The Helmholtz equation F = −tr ∇²F.** The mark {F > ℓ} is a half-space condition on
   the Hessian, so Kac–Rice can be run on the 5-vector (∇F, ∇²F). The 6-vector
   (F, ∇F, ∇²F) is degenerate, which rules out the textbook marked Kac–Rice corollaries
   that require (f, ∇f, g) nondegenerate with g = (F, ∇²F).
4. **Nondegeneracy (N1)–(N2) and a:minimal (N4).** These use that σ is the full uniform
   measure on S¹: e.g. (N1) fails for spectral measures on finitely many points.
5. **Finite second moments of critical-point counts in bounded squares** ([BMM22] /
   Muirhead 2019), under (N4).

## 7. Assembly — VALID; hence L2 VALID (level 2)

For fixed R, almost surely ℓ is regular, transversality holds, and (g1)–(g5) hold (§3, §4).
Then E and MF give χ(E_R) = χ_int + χ_∂ and N^> − N^< = χ(E_R) − P_R, so

  N^>_ℓ = N^<_ℓ + χ_int + χ_∂ − P_R,   N_ℓ = N^<_ℓ + N^>_ℓ = 2N^<_ℓ + χ_int + χ_∂ − P_R,

using N_ℓ = N^< + N^> from [L1] Lemma 3.1. All terms are measurable (§4).

*ℓ ≥ 0.* Use Var(X_1 + … + X_k) ≤ k Σ Var X_i and Var X ≤ E X². With [L1] Thm 4.12
(Var N^<_ℓ(R) ≤ C_γ R^{10/3+γ}), K and ∂, for R ≥ 4:

  Var N^>_ℓ ≤ 4(Var N^<_ℓ + Var χ_int + E χ_∂² + E P_R²) ≤ C(R^{10/3+γ} + R³ + R²),
  Var N_ℓ ≤ 2(Var N^<_ℓ + Var N^>_ℓ) ≤ C R^{10/3+γ}.

*ℓ < 0.* −F is again a random plane wave. Its islands at level −ℓ are the pits of F at ℓ,
and vice versa, and N_ℓ(R; F) = N_{−ℓ}(R; −F). So the case ℓ > 0 applied to −F gives the
claim. Equivalently, as in the brief: [L1] Cor 4.14 bounds Var N^>_ℓ for ℓ ≤ 0, and the
identity gives N^<_ℓ = N^>_ℓ − χ_int − χ_∂ + P_R.

*1 ≤ R ≤ 4.* N^<_ℓ + N^>_ℓ = N_ℓ ≤ N_crit(D(R)): every bounded pit or island in D(R) contains
an extremum of F, and these faces are disjoint. And E N_crit(D(4))² < ∞ by (N4). So the
bound holds for all R ≥ 1 after enlarging C.

Hence, for every ℓ ∈ ℝ and γ > 0, Var N_ℓ(R) + Var N^>_ℓ(R) + Var N^<_ℓ(R) ≤ C_{ℓ,γ} R^{10/3+γ}
for all R ≥ 1. **L2: VALID (level-2 reconstruction).** The constant is uniform for ℓ in
compacts: in K through C_2 and DΦ(0), in ∂ not at all, in [L1] Thm 4.12 as stated there.

## 8. Rectangle version — VALID; hence L4 VALID (level 2)

Let T = RD, with D an open rectangle centred at 0; by isotropy D = (−α, α) × (−β, β).

**E on T.** Hypotheses: ℓ regular, transversality on the four open sides, and F(v) ≠ ℓ at
the four vertices. These hold a.s.: Bulinskaya on each side as in §3, and F(v) ~ N(0,1).
Step 1 gains vertex corners: if F(v) > ℓ, E_T is locally the closed quadrant T̄. Step 3 is
unchanged: ℝ² ∖ T̄ is connected and unbounded. At a point of ∂H ∩ ∂T with F > ℓ, the points
of T̄ nearby lie in Q, and at a corner on an open side the complement is locally a
three-quarter disc. Step 4 uses only that Γ ⊂ T implies ins(Γ) ⊂ T, true for convex T.
Hence N^>_ℓ(T) − N^<_ℓ(T) = χ(E_T) − P_T.

**MF on T.** Genericity, a.s. (Bulinskaya on segments, and Gaussian vectors at vertices):

- (g1), (g2);
- (g3′) transversality on the open sides;
- (g4′) nondegenerate critical points of F restricted to each open side;
- (g5′) ∇F ≠ 0 on ∂T;
- (g6′) both tangential derivatives of F at each vertex are nonzero.

Let n be the outward normal of each side, and N_v = {s n_in + t n_out : s, t ≥ 0} the outward
normal cone at the vertex v. Then

  χ(E_T) = χ_int(T) + χ_sides(T) + χ_vert(T),
  χ_vert(T) = #{v : F(v) > ℓ, ∇F(v) ∈ int N_v} ∈ {0, …, 4},

where χ_sides is the sum of ε(y) over critical points y of F|_{side} with ∂_nF(y) > 0 and
F(y) > ℓ.

*Proof.* As in §4, with one change. Along a boundary arc β (a maximal arc of
∂T ∩ {F ≥ ℓ}), each vertex v of T in β is a corner of ∂Q with exterior angle π/2, and the
sides contribute no turning. With φ = arg ∇F − arg n, continuous on each open side, one gets
Δ_β arg ∇F = Σ_{side pieces} Δφ, because arg n is constant on each side piece. Let Φ be the
lift with Φ(c_1) = φ(c_1), continuous along sides and jumping by −π/2 at each vertex (n turns
by +π/2 there). Write Φ(c_2) = φ(c_2) + 2πK. Then

  contribution of β = (π/2)#v − [Φ(c_2) − Φ(c_1) + (π/2)#v] + (π − φ(c_1)) + (π + φ(c_2))
                    = 2π(1 − K),

and 1 − K is the net number of downward crossings of 2πℤ by Φ. These occur continuously at
side critical points with ∂_nF > 0 (+1 at maxima, −1 at minima, as in §4), or at a vertex
jump. A downward jump by π/2 crosses 2πℤ iff Φ(v−) mod 2π ∈ (0, π/2), i.e. iff ∇F(v) lies
strictly between n_in and n_out = J n_in, i.e. iff ∇F(v) ∈ int N_v. Endpoint cases are
excluded by (g6′). A jump never crosses upward. The loop case ∂T ⊂ {F > ℓ} is identical
(4 · π/2 = 2π). Check: on T = (−1, 1)² with f = x_1 + x_2 and ℓ = −10, we have χ = 1,
χ_int = χ_sides = 0, and only v = (1,1) has ∇f ∈ int N_v. ∎

**∂ on T.** Let N_∂(T) be the number of critical points of F on the four open sides. Then
|χ_sides| ≤ N_∂(T), and by Rolle on each side, #{zeros of F − ℓ on ∂T} ≤ N_∂(T) + 4. So
P_T ≤ 1 + (N_∂(T) + 4)/2. For each side, parametrised by arclength s, s ↦ F(side(s)) is
entire. Use windows of length 1 centred at s_j, complex discs of radius 2 around s_j
(imaginary displacement ≤ 2), Cauchy on radius 1, and Jensen for the zeros of the derivative
in radius ½. Together with [PV] Lemma P4, this gives
N_∂(T) ≤ Σ_j log_+(M_j/|∂_τF(s_j)|)/log 2 over ≍ R windows. Hence E N_∂(T)² ≤ C R², and
E χ_sides² + E P_T² ≤ C R². (Cross-check: this is [BMM22] Prop. p:vb, second inequality, for
tangency points on the sides.)

**K on T.** The proof of §6 is unchanged except for the linear term:

  ∫∫_{T²} r_{ab}(y − x) = ∫_{S¹} c_{ab} |\hat 1_T|² dσ/2π,
  \hat 1_T(λ) = (2 sin(Rαλ_1)/λ_1)(2 sin(Rβλ_2)/λ_2).

On S¹, |\hat 1_T|² ≤ 16 min(R²α², λ_1^{−2}) min(R²β², λ_2^{−2}). Near λ = (±1, 0) this is
≤ C min(R², t^{−2}) in the angle t, and similarly near (0, ±1); it is ≤ C elsewhere. So
∫_{S¹}|\hat 1_T|² dσ ≤ C R. The quadratic term is ≤ |T| ∫_{|z| ≤ diam T} C(1 + |z|)^{−1} dz
≤ C R³, and the near-diagonal tiling is the same. So Var χ_int(T) ≤ C_ℓ R³.

**Assembly on T.** A.s. N^>_ℓ(T) = N^<_ℓ(T) + χ_int(T) + χ_sides(T) + χ_vert(T) − P_T, with
|χ_vert| ≤ 4, and N_ℓ(T) = N^< + N^>. [L1] §8 transfers [L1] Thm 4.12 / Cor 4.14 to RD.
Together with K and ∂ on T, as in §7, Var N^>_ℓ(RD) + Var N_ℓ(RD) ≤ C_γ R^{10/3+γ} for every ℓ.
By [L1] §8, N_ES(RD, ℓ) = N^>_ℓ(RD) and N_LS(RD, ℓ) = N_ℓ(RD) a.s. Hence

  Var N_ES(RD, ℓ) + Var N_LS(RD, ℓ) ≤ C_{ℓ,γ} R^{10/3+γ}   for all ℓ ∈ ℝ, γ > 0.

With [BMM22] Cor. c:Variance RPW (checked at level 1, [L1] §8: level ranges
(−∞, 0) ∪ (0, 0.87) ∪ [1, ∞) for N_ES and |ℓ| ≥ 1 for N_LS; its Dini-derivative input from
the BMM smoothness paper was not re-checked), this gives cR³ ≤ Var ≤ C_γ R^{10/3+γ} in those
ranges. **L4: VALID (level-2 reconstruction)**, the lower half by citation.

## 9. Numerics (evidence only; ≤ 1 core, `nice -n 10`, outputs < 1 kB)

- `code_blind_A/k_spectral_l2.py` → `k_spectral_l2.out`. This checks the spectral
  cancellation in K.
  - ∫∫_{D(R)²} J_0(|x−y|) matches 4π²R²J_1(R)² to all printed digits for R = 5, 10, 20, 40, 80.
    Divided by R it stays ≤ 25.1 ≈ 8π, the maximum of 4π²R J_1(R)², since J_1(R)² ≤ 2/(πR).
  - Without cancellation, ∫∫|J_0(|x−y|)| / R^{7/2} → 6.01.
  - The quadratic term ∫∫ J_0(|x−y|)² / R³ → 5.33.
  - For T = R(−1,1) × (−½,½), ∫_{S¹}|\hat 1_T|² dσ / R stays near 100 for R = 10 … 160.
- `code_blind_A/mf_identity_l2.py` → `mf_identity_l2.out`. This checks MF
  (χ(E_R) = χ_int + χ_∂) and E (N^> − N^< = χ − P_R) on exact Helmholtz solutions
  u = √(2/M) Σ cos(λ_k·x + φ_k), |λ_k| = 1, on D(4). χ is computed from the pixel complex,
  the critical points by Newton refinement, and the boundary critical points by root
  finding. **Result: 18/18 cases satisfy both identities exactly**: three fields on D(4)
  and three on D(8), at ℓ ∈ {0.5, 1.2, −0.7}. On D(8), χ ranges over −1 … 7, with
  N^> ≤ 3, N^< ≤ 2 and P_R ≤ 5, so the boundary terms, holes and islands are all
  exercised. These are identities for deterministic Helmholtz solutions, so this tests
  the sign conventions of MF and the bookkeeping of E, not the probabilistic lemmas.

## 10. Weakest points

1. **K, the marked two-point Kac–Rice formula (§6.1).** The unweighted second factorial
   moment formula is cited with its hypotheses checked: Azaïs–Wschebor Thm 6.3, as restated
   in Gass–Stecconi, thm03, with C¹ paths, (N1), and E N_crit² < ∞. The version with bounded
   continuous marks at two points is the same proof (AW Thm 6.4 does one point; [DST]
   Lemma EL does the L² approximation for exactly this mark on squares). I did not find it
   stated verbatim for factorial moments in a source I read line by line. The passage to
   the discontinuous mark sgn det · 1(F > ℓ) is my own dominated-convergence argument. It
   uses an a.e.-z nondegeneracy of the conditional law of H_0, argued by analyticity in z,
   without computing that conditional covariance explicitly.
2. **K, near-diagonal integrability.** This rests on E N_crit(square)² < ∞, i.e. [BMM22]
   Prop. p:vb ← Muirhead 2019 Thm 1.3. I checked its hypothesis a:minimal for the RPW
   ((N4)), not its proof.
3. **K, C² regularity of Φ on {‖r‖ ≤ c_0}.** This is differentiation under the integral
   with uniform ellipticity from (N3). It is routine, but the derivative bounds are not
   written out.
4. **L4 depends on the level-1 transfer of L1 to rectangles** ([L1] §8, "verbatim, with
   constants depending on D"), which is a sketch. Also, the lower bound cR³ in L4 is cited
   from [BMM22], whose Dini-derivative input (BMM "smoothness", Prop. 2.20) I did not
   re-check.
5. **MF** is my own Umlaufsatz / argument-principle computation, not a cited stratified
   Morse theorem. Its sign conventions are checked on three explicit examples (§4, §8) and
   numerically (§9).
6. ∂ uses [PV] Lemma P4 (the complexification bound, VALID in [PV]) with R ≥ 4. The
   constants are not tracked.

None of these is a gap I believe to be false. Item 1 is the only one where the proof is
"standard but not checked line by line in a source".

## 11. External inputs and their hypotheses

- **Bulinskaya's lemma** (AW 2009, Prop. 1.20): needs C¹ paths into ℝ^{d+1} over a
  d-dimensional parameter set, and locally bounded densities. Checked in §4 and §8 for each
  of (g1)–(g6′).
- **Kac–Rice factorial moments** (AW 2009, Thms 6.2–6.4; Gass–Stecconi thm03): needs a C¹
  Gaussian field ℝ² → ℝ² and nondegeneracy at one and at two distinct points. Checked by
  (N1) and the independence ∇F ⊥ ∇²F. See §10 item 1 for the weights.
- **[BMM22] Prop. p:vb / Muirhead 2019 Thm 1.3** (second moments of critical points and of
  boundary tangencies): needs Assumption a:minimal, checked in (N4).
- **[BMM22] Cor. c:Variance RPW** (the lower bound in L4): checked at level 1 ([L1] §8).
- **[DST] Thm TCL / Lemma EL**: hypotheses "standard Berry field, u ∉ {0, ±1}". Used only
  as a consistency check (R³ is sharp on squares) and as support for item 1 of §10.
- **Planar topology**: the Jordan curve theorem, Alexander duality for compact ENRs in S²
  (§3), Hopf's Umlaufsatz for piecewise C¹ Jordan curves without cusps, and the argument
  principle / planar degree theory (§4).
- **[PV] Lemmas P1, P2, P4, J**: VALID in [PV] (read at level 1).
- **[L1]**: Lemma 3.1, Lemma 2.1, Cor 3.4, Lemma 6.5, Thm 4.12, Cors 4.13–4.14, §8. These are
  my own level-1 results; L1 was recorded VALID.
