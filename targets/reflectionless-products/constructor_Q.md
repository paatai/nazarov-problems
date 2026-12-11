# Constructor Q (seventeenth pass): a variational characterization of all k-reflectionless measures, and rigidity

Target: `targets/reflectionless-products/` (N060). Paper: `paper/reflectionless-products/main.tex`, version 14 (FINAL).
Scratch: `code_Q/check_signs.py` (sign check only). Tags: **[proved]**, **[conditional on X]**, **[failed]**. Labels below are v14 labels.

## 0. Summary

* **Theorem Q** [proved]. For ν ≠ 0 locally finite with restricted growth, (a) ⇔ (b) ⇔ (c), with one and the same
  constant c in (b) and (c). The hypothesis "not a single atom" is not needed (Remark Q.6).
  (b)⇒(a) and (c)⇒(a) use only restricted growth, plus two lemmas of §2 of the paper (lem:local(b), eq:farbound) whose
  standing hypothesis is restricted growth alone. (a)⇒(b) is prop:WI for good windows, and (a)⇒(c) is thm:windowmin.
  Both checks confirmed these two results in that form (seventh pass, rem:blindroutes(b); fourteenth pass).
  The weak forms (b₀) and (c₀) below, which ask for one exhausting sequence of windows, test functions supported inside
  the window, and constants that may depend on the window, already imply (a).
* **Corollary Q (rigidity)** [proved, conditional only on prop:WI for good windows and thm:F, both confirmed by both
  checks]. It holds in a stronger form than the one asked. Let ν and ν′ be k-reflectionless, ν ≠ 0 not a single atom,
  and ν = ν′ outside some compact set. Then ν = ν′, and their constants coincide. No equality of the constants, no
  equality of the masses and no condition on the window are needed. The hypothesis "not a single atom" is necessary:
  ν = δ_{0.1} and ν′ = δ_{−0.1} have the same constant 0 and the same mass in the good window (−1,1], and they agree
  outside it.
  The proof does not use quantile functions or strict convexity, because that route [failed] for atoms (§4.3). Instead,
  the far field of a nonzero compactly supported signed measure has no zeros near ±∞, while the window identity forces
  it to vanish ν-a.e. outside the compact set, and ν is infinite by thm:F.
* **Consequence in ℝ^d** [proved, via thm:A]. Two reflectionless product measures that agree outside a slab coincide,
  unless one of them is a multiple of the surface measure of a single hyperplane.

## 1. Definitions used (all make sense under restricted growth alone)

ν is a locally finite Borel measure on ℝ with restricted growth, ∫(1+|t|)^{-1-β} dν < ∞. The objects below are those of
§subsec:defs, eq:WOmega, eq:Gamma and §subsec:goodwindows: k(t) = sign(t)|t|^{-β} with k(0) = 0, κ(t,τ) = k(t−τ) −
k(−τ)1{|τ|>1}, ℓ_ν, V_β(z) = −|z|^{1−β}/(1−β), W^Ω, Γ_Ω, U_Ω(s) = cs − ∫_a^s W^Ω and 𝒥_Ω = E_Ω^{(c)}.

A *good window* is Ω = (a,b], a < b, whose endpoints have finite upper density: ν([e−h,e+h]) ≤ Mh for 0 < h ≤ h₀.

**Lemma Q.0 (well-posedness without (a))** [proved]. Let ν have restricted growth.
1. A point of finite upper density is admissible and is not an atom. For x < y and ε > 0 there is a good window (a,b]
   with a ∈ (x−ε,x) and b ∈ (y,y+ε).
2. For a good window Ω, the integral defining W^Ω(t) converges absolutely for every t ∈ [a,b], and W^Ω ∈ C[a,b].
   Hence U_Ω ∈ C¹[a,b] with U_Ω′ = c − W^Ω.
3. Γ_Ω(g) converges absolutely for every g that is Lipschitz on [a,b].
4. 𝒥_Ω^{(c)}(T) is finite for every nondecreasing T : Ω → [a,b].
5. W^Ω is nonincreasing on [a,b]. It is strictly decreasing if and only if ν(ℝ∖[a,b]) > 0. Under (a), thm:F guarantees
   this, which is how lem:goodwindow(b) uses it.

*Proof.* (1) is the proof of lem:goodwindow(a), which uses only local finiteness and the Lebesgue–Besicovitch theorem.

(2) is the proof of lem:goodwindow(b) without its last sentence. The steps are as follows.
* ν({a}) = ν({b}) = 0.
* For t ∈ [a,b] and τ < a, 0 < k(t−τ) ≤ (a−τ)^{-β}. For τ > b, 0 < −k(t−τ) ≤ (τ−b)^{-β}. These bounds are
  ν-integrable near a and near b by admissibility.
* For |τ| ≥ R = 2(|a|+|b|)+2, |κ(t,τ)| ≤ β|t|(|τ|/2)^{-1-β}, which is integrable by restricted growth. On the
  remaining bounded set the integrand is bounded.
* Dominated convergence gives absolute convergence and continuity, because κ(·,τ) is continuous on [a,b] for τ ∉ [a,b].
* The subtracted constant has modulus at most ν(Ω).

(3) On Ω × Ω, |k(t−τ)(g(t)−g(τ))| ≤ Lip(g)(b−a)^{1−β}. W^Ω is bounded, and ν(Ω) < ∞.

(4) V_β is bounded on [−(b−a), b−a], U_Ω is bounded, and T is Borel.

(5) For a ≤ s < t ≤ b, W^Ω(s) − W^Ω(t) = ∫_{τ∉[a,b]} [k(s−τ) − k(t−τ)] dν(τ). The integrand is positive, since k is
strictly decreasing on each half-line. ∎

So (b) and (c) are meaningful for every ν with restricted growth. The strict convexity of U_Ω (item 5) is used only in
the uniqueness part of thm:windowmin, never in (b)⇒(a) or (c)⇒(a).

## 2. The key relation between ℓ_ν and Γ_Ω

**Lemma Q.1** [proved; the single-window case of lem:windowfun(b), whose proof uses only restricted growth]. Let ν have
restricted growth, let Ω = (a,b] be an interval with ν({b}) = 0 (for example a good window), and let g ∈ Lip₀(ℝ) satisfy
supp g ⊂ (a,b) and ∫g dν = 0. Then

  ℓ_ν(g) = −Γ_Ω(g).

*Proof.* Let J = (a,b), a bounded open set with η := dist(supp g, ℝ∖J) > 0. By lem:local(b) (§2, standing hypothesis:
restricted growth),

  ℓ_ν(g) = I + E,  I = ½∬_{J×J} k(t−τ)[g(τ)−g(t)] dν dν,  E = ∫_{ℝ∖J} k(gν) dν,

and both terms converge absolutely. Since ν({b}) = 0, the sets J×J and Ω×Ω differ by a ν⊗ν-null set, so the first
term of Γ_Ω(g) is −I.

For the second term, fix R ≥ 2 with [a,b] ⊂ (−R+1, R−1). Let τ ∈ supp g and t ∉ J. Then |t−τ| ≥ η, so
|κ(τ,t)| ≤ η^{-β} + 1 when |t| < R. When |t| ≥ R, eq:farbound (§2) gives |κ(τ,t)| ≤ βR^{2+β}|t|^{-1-β}. Hence
sup_{τ∈supp g} ∫_{ℝ∖J} |κ(τ,t)| dν(t) < ∞, and Fubini's theorem gives

  ∫_Ω g W^Ω dν = ∫_{ℝ∖Ω} [∫ g(τ)k(τ−t) dν(τ) − k(−t)1{|t|>1}∫g dν] dν(t) − (∫_Ω k(−τ)1{|τ|>1} dν)∫g dν.

The last two terms vanish because ∫g dν = 0. Since k is odd, ∫ g(τ)k(τ−t) dν(τ) = −k(gν)(t). Using ν({b}) = 0
again, ∫_Ω g W^Ω dν = −E. So Γ_Ω(g) = −I − E = −ℓ_ν(g). ∎

**Lemma Q.2 (first variation)** [proved; restricted growth only]. Let Ω be a good window, c ∈ ℝ, and g ∈ Lip₀(ℝ) with
supp g ⊂ (a,b). Put L = Lip(g) and η = dist(supp g, {a,b}). For |ε| < ε₀ := min(1/(2L), η/(‖g‖_∞+1)), the map
T_ε = id + εg sends Ω into [a,b] and is nondecreasing. Moreover

  d/dε|_{ε=0} 𝒥_Ω^{(c)}(T_ε) = c∫_Ω g dν − Γ_Ω(g).

*Proof.* If x ∉ supp g, then T_ε(x) = x. If x ∈ supp g ⊂ [a+η, b−η], then |εg(x)| < η. For x > y,
T_ε(x) − T_ε(y) ≥ (1 − |ε|L)(x−y) ≥ (x−y)/2.

*Pair term.* For x ≠ y, put z = x−y and h = g(x) − g(y), so |h| ≤ L|z|. For |ε| < ε₀, z + εh has the sign of z and
|z + εh| ≥ |z|/2. Since V_β ∈ C¹(ℝ∖{0}) with V_β′ = −k,

  |∂_ε V_β(z+εh)| = |k(z+εh)h| ≤ 2^β L|z|^{1−β} ≤ 2^β L(b−a)^{1−β}.

On the diagonal the integrand is V_β(0) = 0. By the mean value theorem and dominated convergence (ν(Ω)² < ∞), the
derivative of the pair term at 0 is −½∬ k(x−y)(g(x)−g(y)) dν dν, using k(0) = 0. This is minus the first term of
Γ_Ω(g).

*Exterior term.* U_Ω ∈ C¹[a,b] (Lemma Q.0(2)) and |∂_ε U_Ω(x+εg(x))| ≤ ‖U_Ω′‖_∞‖g‖_∞. Dominated convergence gives the
derivative ∫(c − W^Ω)g dν. ∎

## 3. Theorem Q

**Theorem Q** [proved]. Let ν ≠ 0 be locally finite with restricted growth. The following are equivalent.
* (a) ν is k-reflectionless.
* (b) There is c ∈ ℝ with Γ_Ω(g) = c∫_Ω g dν for every good window Ω and every g Lipschitz on [a,b].
* (c) There is c ∈ ℝ such that, for every good window Ω, 𝒥_Ω^{(c)}(T) ≥ 𝒥_Ω^{(c)}(id) for every nondecreasing
  T : Ω → [a,b].

The constant in (b) and in (c) is unique, and the two constants coincide. If ν is not a single atom, it is the constant
of prop:WI. If ν = wδ_p, it is W_ν(p) = w k(p)1{|p|>1}. If ν is not a single atom, the minimizer in (c) is unique ν-a.e.
(thm:windowmin).

Each of (a), (b) and (c) is equivalent to each of the following weak forms, where Ω_n = (a_n,b_n] are good windows with
a_n → −∞ and b_n → +∞, and the constants c_n may depend on n.
* (b₀) Γ_{Ω_n}(g) = c_n∫g dν for every g ∈ Lip₀ with supp g ⊂ (a_n,b_n).
* (c₀) For every g ∈ Lip₀ with supp g ⊂ (a_n,b_n), ε = 0 is a critical point (for instance a local minimum) of
  ε ↦ 𝒥_{Ω_n}^{(c_n)}(id + εg).

Such sequences exist by Lemma Q.0(1).

*Proof.*

**(b)⇒(b₀) and (c)⇒(c₀).** Take any exhausting sequence of good windows and c_n = c. In the case (c), T_ε is admissible
for |ε| < ε₀ (Lemma Q.2), so ε = 0 is a minimum of a function that is differentiable at 0.

**(c₀)⇒(b₀).** Lemma Q.2 gives Γ_{Ω_n}(g) = c_n∫g dν.

**(b₀)⇒(a)** [proved; restricted growth only]. Let g ∈ Lip₀ with ∫g dν = 0. Choose n with supp g ⊂ (a_n,b_n). Lemma Q.1
and (b₀) give ℓ_ν(g) = −Γ_{Ω_n}(g) = −c_n∫g dν = 0.

**(a)⇒(b) and (a)⇒(c), ν not a single atom.** prop:WI holds for all windows, and good windows are windows by
Lemma Q.0(1). Its good-window case is the one confirmed by both checks (rem:blindroutes(b); §19 uses only this case).
thm:windowmin applies with the same c. Both checks confirmed it in the fourteenth pass; the reconstruction noted that
it needs ν ≠ 0, which is assumed here. Its standing hypotheses (§19: ν ≠ 0 k-reflectionless, not a single atom) are
exactly the present ones.

**Single atom.** If ν = wδ_p, then (a) holds (prop:B), and (b) and (c) hold with c₀ = w k(p)1{|p|>1} (Remark Q.6).

**Uniqueness and equality of the constants.** Since ν ≠ 0, Lemma Q.0(1) gives a good window Ω with ν(Ω) > 0, and
ν((a,b)) > 0 because b is not an atom. By inner regularity, ν([a+δ, b−δ]) > 0 for some δ > 0. Let
g(x) = min{1, (2/δ)·dist(x, ℝ∖(a+δ/2, b−δ/2))}. Then g ∈ Lip₀, 0 ≤ g ≤ 1, supp g ⊂ (a,b), g = 1 on [a+δ, b−δ], and
∫g dν > 0. Then:
* (b) determines c = Γ_Ω(g)/∫g dν.
* (c) determines its constant by the same formula, through Lemma Q.2.
* Every c_n in (b₀) or (c₀) with ν((a_n,b_n)) > 0 equals this value. Indeed (a) holds, so prop:WI applies on Ω_n to
  these g; for a single atom, Remark Q.6 gives the same conclusion.

So all the constants agree with the prop:WI constant. ∎

**Remark Q.3 (a local-to-global statement)** [proved]. By (c₀)⇒(a)⇒(c), it suffices that id is a critical point of the
window energy along Lipschitz perturbations supported inside each window of one exhausting sequence, with
window-dependent constants. Then id is a global minimizer over all nondecreasing T, for every good window and with one
universal c. It is the unique minimizer ν-a.e. unless ν is a single atom. No a priori relation between the constants of different windows is needed. The constant drops out
for mean-zero g, and its universality is a consequence of (a).

**Remark Q.4 (the competitor class cannot be enlarged)** [proved]. In (c) the competitors are rearrangements
T_#(ν|_Ω). Minimality over all measures of mass ν(Ω) on [a,b] fails whenever ν|_Ω has an atom p ∈ (a,b), for example
for the lattice Σδ_m (prop:B).

Indeed, p is isolated in supp ν (thm:IPs), so Φ(x) = ∫_{Ω∖{p}} V_β(x−y) dν(y) + U_Ω(x) is C² near p. Replacing wδ_p by
(w/2)(δ_{p−h} + δ_{p+h}) changes 𝒥 by

  (w²/4)V_β(2h) + (w/2)[Φ(p+h) + Φ(p−h) − 2Φ(p)] = −(w²/4)(2h)^{1−β}/(1−β) + O(h²) < 0

for small h, because V_β(0) = 0 is the maximum of V_β.

**Remark Q.5 (what (b) needs at the endpoints).** The full (b), with g not vanishing at a and b (for example g = 1), is
not reached by first variations, since id + εg leaves [a,b]. It is obtained from (a) through prop:WI, whose proof
approximates g1_Ω by Lipschitz functions at the admissible cut points (lem:windowapprox) and uses far windows (thm:F).

**Remark Q.6 (single atoms)** [proved]. Let ν = wδ_p and let Ω be a good window. Endpoints of good windows are not
atoms, so either p ∈ (a,b) or p ∉ [a,b].
* If p ∉ [a,b], then ν(Ω) = 0, so Γ_Ω ≡ 0 and 𝒥_Ω ≡ 0.
* If p ∈ (a,b), the self-term of Γ_Ω vanishes because k(0) = 0, and W^Ω ≡ −w k(−p)1{|p|>1} = c₀ on [a,b]. So
  Γ_Ω(g) = c₀ w g(p) = c₀∫_Ω g dν.
* With this c₀, U_Ω(s) = c₀s − c₀(s−a) is constant, so every T is a minimizer: (c) holds but uniqueness fails. For
  c ≠ c₀, U_Ω is strictly monotone and id is not a minimizer.

So Theorem Q holds for single atoms, while the uniqueness clause of thm:windowmin genuinely needs "not a single atom".

## 4. Local rigidity

**Lemma Q.7 (the far field has no zeros near ±∞)** [proved; elementary]. Let σ ≠ 0 be a finite signed Borel measure on
[a,b], a < b, put ρ = max(|a|,|b|) > 0, and let F_σ(t) = ∫k(t−τ) dσ(τ) for t ∉ [a,b]. Then:
* F_σ is continuous on ℝ∖[a,b];
* |F_σ(t)| ≤ ‖σ‖·dist(t,[a,b])^{-β}, which tends to 0 as |t| → ∞;
* there is T₀ > ρ with F_σ(t) ≠ 0 for every |t| ≥ T₀.

*Proof.* Continuity and the bound follow by dominated convergence, since |k(t−τ)| ≤ dist(t,[a,b])^{-β}.

*Expansion for t → +∞.* Let t ≥ 2ρ. For τ ∈ [a,b],

  (t−τ)^{-β} = t^{-β}(1−τ/t)^{-β} = t^{-β} Σ_{n≥0} a_n(τ/t)^n,  a_n = Π_{j<n}(β+j)/(j+1) ∈ (0,1].

The series converges uniformly in τ, because |τ/t| ≤ ½. Integrating term by term gives
F_σ(t) = t^{-β} Σ_n a_n M_n t^{-n}, where M_n = ∫τ^n dσ.

*A nonzero moment.* Polynomials are uniformly dense in C[a,b], and σ ≠ 0, so some M_n ≠ 0. Let N be the least such n.

*Conclusion for t → +∞.* Since |M_n| ≤ ‖σ‖ρ^n,

  |t^{β+N}F_σ(t) − a_N M_N| ≤ ‖σ‖ρ^N Σ_{j≥1}(ρ/t)^j ≤ 2‖σ‖ρ^{N+1}/t → 0.

Since a_N M_N ≠ 0, F_σ(t) ≠ 0 for all large t.

*t → −∞.* Here k(t−τ) = −|t|^{-β}(1+τ/|t|)^{-β}. The same computation gives |t|^{β+N}F_σ(t) → −(−1)^N a_N M_N ≠ 0. ∎

**Corollary Q (local rigidity, strong form)** [proved; uses prop:WI for good windows and thm:F, both confirmed by both
checks]. Let ν and ν′ be k-reflectionless, with ν ≠ 0 not a single atom. Suppose there is a compact interval [a,b] with
ν(B) = ν′(B) for every Borel set B ⊂ ℝ∖[a,b]. Then ν = ν′, and the constants c, c′ of prop:WI coincide.

*In the form asked.* Let ν, ν′ be k-reflectionless with the same c, let Ω = (a,b] be good for both, and suppose ν = ν′
outside Ω and ν(Ω) = ν′(Ω). Since a is an atom of neither measure, ν = ν′ outside [a,b], so ν = ν′. Three of these
hypotheses are not needed:
* the same constant c;
* the same mass in Ω;
* the goodness of Ω.

A reflectionless measure that is not a single atom is determined by its restriction to the complement of any bounded
set.

*Proof.* Let D = ℝ∖[a,b], and let σ = (ν−ν′)|_{[a,b]}, a finite signed measure.

*Step 0.* If ν′ were 0 or a single atom, then ν′(D) < ∞. Hence ν(D) < ∞ and ν would be finite, contradicting thm:F (a
finite nonzero k-reflectionless measure is a single atom). So prop:WI applies to both measures. Let c and c′ be their
constants. By thm:F, ν(ℝ) = ∞, so ν({|t| > T}) = ∞ for every T.

*Step 1 (exterior identity).* Let Ω₁ = (a₁,b₁] be a good window for ν with [a₁,b₁] ⊂ D. Since D is open and ν = ν′ on
D, Ω₁ is good for ν′ as well, and ν|_{Ω₁} = ν′|_{Ω₁}. prop:WI for both measures gives, for every g Lipschitz on
[a₁,b₁],

  Γ^ν_{Ω₁}(g) = c∫g dν,  Γ^{ν′}_{Ω₁}(g) = c′∫g dν.

The self-interaction terms coincide. To compare the window fields, let t ∈ [a₁,b₁] and split
ℝ∖Ω₁ = [a,b] ∪ (D∖Ω₁):
* on D∖Ω₁ the two measures agree, and κ(t,·) is absolutely integrable there (Lemma Q.0(2)), so these parts cancel;
* on [a,b], κ(t,·) is bounded, because dist(t,[a,b]) > 0;
* the constants subtracted in eq:WOmega, ∫_{Ω₁} k(−τ)1{|τ|>1} dν and the same with ν′, coincide.

Hence W^{Ω₁}_ν(t) − W^{Ω₁}_{ν′}(t) = ∫_{[a,b]} κ(t,τ) dσ(τ) = F_σ(t) − C(σ), where C(σ) = ∫k(−τ)1{|τ|>1} dσ(τ).

Put h = F_σ − C(σ) − (c−c′), which is continuous on [a₁,b₁]. Subtracting the two identities gives ∫_{Ω₁} g h dν = 0 for
all Lipschitz g. Lipschitz functions are dense in C[a₁,b₁], so the finite signed measure hν|_{Ω₁} vanishes, and h = 0
ν-a.e. on Ω₁.

*Step 2 (covering).* By Lemma Q.0(1), every t ∈ D lies in the interior of such a window. By Lindelöf, countably many of
these interiors cover D. So h = 0 ν-a.e. on D.

*Step 3 (the constant).* By Step 0, there are t_n ∈ D with |t_n| → ∞ and h(t_n) = 0. Since F_σ(t_n) → 0
(Lemma Q.7), C(σ) + c − c′ = 0. Hence F_σ = 0 ν-a.e. on D.

*Step 4.* If σ ≠ 0, Lemma Q.7 gives T₀ > ρ with F_σ ≠ 0 on {|t| ≥ T₀} ⊂ D. Then ν({|t| ≥ T₀}) = 0, contradicting
Step 0. So σ = 0, ν = ν′, C(σ) = 0 and c = c′. ∎

**Necessity of "not a single atom"** [proved]. ν = δ_{0.1} and ν′ = δ_{−0.1} are k-reflectionless (prop:B). Both have
constant c = w k(p)1{|p|>1} = 0 and mass 1 in the good window Ω = (−1,1]. They agree, being zero, outside Ω, yet they are
distinct. So the formulation asked fails exactly for single atoms.

**Further consequences** [proved]. Let ν be k-reflectionless and not a single atom.
* If σ ≠ 0 is a compactly supported finite signed measure with ν + σ ≥ 0, then ν + σ is not k-reflectionless.
* Two distinct k-reflectionless measures, neither a single atom, differ on an unbounded set: ν − ν′ is not compactly
  supported.

**Consequence in ℝ^d (via thm:A)** [proved; thm:A was confirmed by both checks in the first pass]. Let d ≥ 2 and
s ∈ (d−1,d). Let μ = m_{d−1}⊗ν and μ′ = m_{d−1}⊗ν′ be reflectionless for the s-Riesz transform, and suppose μ(E) = μ′(E)
for every Borel set E ⊂ {x : |x_d| > T}. If μ is not a multiple c𝓗^{d−1}|_{ℝ^{d−1}×{p}} (c ≥ 0) of the surface measure of
one hyperplane, then μ = μ′.

*Proof.* By thm:A, ν and ν′ are k-reflectionless. For Borel B ⊂ ℝ∖[−T,T], ν(B) = μ([0,1)^{d−1}×B) = ν′(B). The
measure μ is not of the excluded form exactly when ν ≠ 0 is not a single atom. Corollary Q gives ν = ν′, so μ = μ′. ∎

The same holds after a common rigid motion of both measures (rem:reduction(b)). So a reflectionless product measure
other than a weighted hyperplane is determined by its restriction to the complement of any slab parallel to its
hyperplanes. By thm:A, Theorem Q also characterizes all reflectionless product measures. Take m_{d−1}⊗ν with ν of
restricted growth, which by thm:A(ii) is the same as restricted growth at infinity of the product. It is reflectionless
if and only if ν satisfies (b), if and only if ν satisfies (c). In words: if and only if, in every good window, the
second factor minimizes its confined window energy among its monotone rearrangements.

### 4.3 The suggested route through quantile functions [failed in general; proved in a special case]

Let Q and Q′ be the quantile functions of ν|_Ω and ν′|_Ω on (0,m), with m = ν(Ω) = ν′(Ω). Steps 1–3 above give
c + C_Ω(ν) = c′ + C_Ω(ν′). The constant subtracted in eq:WOmega is C_Ω(ν) = ∫_Ω k(−τ)1{|τ|>1} dν. So, on measures of
mass m, the two window energies differ only by a constant, and J_ν = J_{ν′} =: J up to that constant.

*Rearrangement case* [proved]. Suppose ν′|_Ω = T_#(ν|_Ω) and ν|_Ω = S_#(ν′|_Ω) for nondecreasing maps T and S. This
holds, for example, when both restrictions are non-atomic, or more generally when their atoms occupy the same quantile
intervals. Then thm:windowmin for ν and for ν′ gives J(ν′) ≥ J(ν) ≥ J(ν′), and uniqueness gives T = id ν-a.e., so
ν = ν′.

*General case* [failed]. Suppose ν′|_Ω splits an atom of ν|_Ω, so that Q′ is non-constant on an interval where Q is
constant. Then along the interpolation R_s = (1−s)Q + sQ′, the pair term contains V_β(s(Q′(u)−Q′(v))) for u and v in the
atom's interval. Its right derivative at s = 0 is −∞ (compare Remark Q.4), so thm:windowmin gives no comparison. What
fails here is the method, not the statement: the statement holds by Corollary Q, which is why the proof above uses the
far field instead.

## 5. Claim ledger

| Claim | Status | Depends on (v14 label, verification status) |
|---|---|---|
| Lemma Q.0 (well-posedness under restricted growth) | [proved] | proofs of lem:goodwindow(a),(b) without its last sentence; elementary |
| Lemma Q.1: ℓ_ν(g) = −Γ_Ω(g) | [proved] | lem:local(b), eq:farbound (§2; standing hypothesis restricted growth; first pass, thm:A, both checks) |
| Lemma Q.2 (first variation) | [proved] | Lemma Q.0; dominated convergence |
| (b₀)⇒(a), (c₀)⇒(a); hence (b)⇒(a) and (c)⇒(a) | [proved] | Lemmas Q.1 and Q.2 only; restricted growth, no "not a single atom" |
| (a)⇒(b) | [proved] | prop:WI, good-window case (seventh pass, both checks, rem:blindroutes(b)); the general-window case, audit only, is not used |
| (a)⇒(c), with uniqueness | [proved] | thm:windowmin (fourteenth pass, both checks; needs ν ≠ 0, not a single atom) |
| Uniqueness and equality of the constants | [proved] | Lemma Q.2, prop:WI |
| Theorem Q for single atoms; uniqueness fails there | [proved] | prop:B (first pass, both checks); direct computation (Remark Q.6) |
| Remark Q.4: no minimality over all measures when there is an atom | [proved] | thm:IPs (seventh pass, both checks) |
| Lemma Q.7 (far field) | [proved] | elementary |
| Corollary Q, strong form | [proved] | prop:WI, good windows (both checks); thm:F (first pass, both checks); Lemmas Q.0 and Q.7 |
| Necessity of "not a single atom" (δ_{0.1} versus δ_{−0.1}) | [proved] | prop:B |
| Consequence in ℝ^d | [proved] | thm:A (first pass, both checks) + Corollary Q |
| Quantile route | [failed] in general; [proved] in the rearrangement case | thm:windowmin |

These results have not yet been audited or blind-reconstructed in the sense of ROLES.md. The proofs above are complete
relative to the cited v14 results.

**Sign check** [numerical; evidence only, not used in any proof]. `code_Q/check_signs.py` uses a random finite discrete
measure with 15 atoms, 6 of them in Ω = (0.1, 2.9], and β = 0.4.
* Lemma Q.2: the central difference of ε ↦ 𝒥_Ω^{(0.7)}(id+εg) is −14.8022709254, against c∫g − Γ_Ω(g) = −14.8022709326.
* Lemma Q.1: for a mean-zero g, ℓ_ν(g) (computed as ½Q_ν(g), as in lem:Q(a)) is −6.265314290820254, against
  −Γ_Ω(g) = −6.265314290820255.
