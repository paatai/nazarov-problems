# Constructor G (seventh pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Seventh pass, 2026-12-10, version 1. Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**, **[heuristic]**. Paper labels refer to
`paper/reflectionless-products/main.tex` (version 6). Everything in this file is UNAUDITED.

## 0. Summary

**Main finding [proved]: the window arguments of the paper do not need (H1).** The only place where (H1) entered them is the pointwise
criterion `lem:pointwise` (W_ν = c ν-a.e.). I replace it with an extension of the pairing ℓ_ν to test functions that are Lipschitz on finitely
many windows and jump only at *admissible* points (Lebesgue-a.e. point is admissible, by `lem:derivative`(b), with no hypothesis beyond restricted
growth). For such a test function the self-interaction inside a window is never integrated against the kernel: the difference G(τ) − G(t)
vanishes when G is constant there, and is O(|t−τ|) when G is Lipschitz there. The only singular interactions are across the cut points, and they
are absolutely integrable when the cut points are admissible (Lemma 2.1). The approximation of such a G by Lipschitz functions converges in the
pairing (Lemma 2.2). So the reflectionless condition passes to these test functions (Proposition 2.3) and gives a *window identity*
(Proposition 2.5), which is the integrated form of "W_ν = c on the support", valid for every k-reflectionless measure.

Standing assumptions for the statements below: ν ≠ 0 is k-reflectionless, meaning restricted growth and ℓ_ν(g) = 0 for every g ∈ Lip₀(ℝ) with ∫g dν = 0.
**(H1) is not assumed anywhere.** Notation: S = supp ν, A is the set of atoms, A′ = Ā∖A, σ = β/2.

- **Proposition 2.5 (window identity) [proved].** Assume ν is not a single atom. There is c ∈ ℝ such that Γ_Ω(g) = c∫_Ω g dν for every window
  Ω = (a,b] with a < b admissible and every g that is Lipschitz on [a,b]. Here Γ_Ω(g) = ½∬_{Ω×Ω}k(t−τ)(g(t)−g(τ))dν dν + ∫_Ω g W^Ω dν, and
  W^Ω is the renormalized field of ν|_{ℝ∖Ω}, shifted by a constant (Definition 2.4). Formally, Γ_Ω(g) = ∫_Ω g W_ν dν. If Ω has finite energy,
  this holds literally, and then c is the value of the field on the support (Remark 2.6).
- **Theorem 3.1 [proved].** Every atom of ν is an isolated point of S. This is Theorem IP without (H1). Consequently every atom p is admissible
  and W_ν(p) = c (Corollary 3.3).
- **Theorem 4.1 [proved].** Let (a,b) be a component of ℝ∖S with b < ∞ and ν({b}) = 0. Then b is admissible and W_ν(b−) = W_ν(b) ≥ c. The mirror
  statement holds at a. Every bounded gap has an atom at one of its endpoints, and this atom is an isolated point of S. These are Theorem T and
  Corollary T″ without (H1). **Problem prob:gaps is answered positively for all k-reflectionless measures.**
- **Theorem 4.3 [proved].** W_ν(e) = c at every admissible point e of S that is not an endpoint of a gap (at atoms by Corollary 3.3). This is a
  pointwise form of `lem:pointwise` without (H1); what (H1) adds is only that ν-a.e. point is admissible. Consequences: W_ν = c Lebesgue-a.e. on S,
  and, with Proposition 7.1, W_ν = c ν-a.e. on ℝ∖A′. The proof is a one-line comparison on windows (e,y] with y ↓ e. It gives a second proof of
  Theorem 5.2 that does not use the maximum principle.
- **Theorems 5.1 and 5.2 [proved].** Theorem MP and Theorem AC hold without (H1). Combined with Theorem 3.1: on every open interval J ⊂ S,
  W_ν = c Lebesgue-a.e., ν is σ-harmonic, and ν|_J = ρ dt with ρ continuous and positive (Corollary AC′ without (H1)).
- **Corollary 6.1 [proved]. Problem prob:full is answered positively without (H1):** supp ν = ℝ implies ν = b·m₁. In ℝ^d, every reflectionless
  product measure m_{d−1}⊗ν with full support is b·m_d, with no condition beyond the definition (via Theorem A).
- **Corollary 6.2 [proved].** supp ν = [0,∞) implies ν = b t_+^{β/2}dt (Corollary V″ without (H1)). More generally, if ν((−∞,0)) = 0 and ν is
  σ-harmonic on (0,∞), then ν = b t_+^{β/2}dt. The singular Martin mode a t_+^{β/2−1} of Theorem U is removed by the defect identity
  ℓ_ν(g) = a²Θ g(0) (Lemma 6.3), not by (H1).
- **Corollaries 6.4 and 6.5 [proved].** A support without isolated points forces ν to be b m₁, b(t−p)_+^{β/2}dt or b(p−t)_+^{β/2}dt. The structure
  ν = Σ_{a∈A}ν({a})δ_a + ρ1_{int S}dt + ν|_{A′} holds. These are Corollaries perfect and structure without (H1).
- **Target 2.** The two candidates named in the task are excluded [proved]. An atom in the interior of the support, with any accompanying
  density (for instance |t−p|^{−α}), is impossible by Theorem 3.1. A full support other than b·m₁ is impossible by Corollary 6.1. **Whether (H1)
  itself is automatic is not decided**, but it is no longer used by any result above, and it is reduced to the accumulation set of atoms:
  **Proposition 7.1 [proved]: E(K) = ∬_{K×K}|k|dνdν < ∞ for every compact K ⊂ ℝ∖A′.** So (H1) holds whenever A′ = ∅ (atoms locally finite).
  The new ingredient at the one-sided endpoints of int S is a scale-invariant Harnack inequality read off from the Poisson kernel (Lemmas 7.2
  and 7.3). Consequences [proved]: off A′ there is no density ≳ |t−t_0|^{−α} with α ≥ 1−β/2 (Corollary 7.4); Theorem S holds without (H1)
  when the atoms accumulate only at 0 (Corollary 7.5); and every (H1)-result of the paper applies when A′ = ∅, for instance to supports that are a
  half-line minus finitely many intervals (Corollary 7.6). The one-pass `lem:dirichlet` and Corollary T′ also hold without (H1) (Remark 7.7).
  **Proposition 7.8 [proved]:** a k-reflectionless ν with ν([−R,R]) = o(R^{β/2}) is a single atom. This is a two-sided Theorem K under a
  stronger growth condition, and it contains Theorem F. **Corollary 7.9 [proved]:** a λ-self-similar k-reflectionless ν (ν(λB) = λ^κν(B)), not
  a multiple of δ_0, has κ > β/2, and it satisfies (H1) if A′ ⊂ {0}. So self-similar clusters, symmetric or not, never violate (H1).
  **Proposition 7.10 [proved]:** the energy of the pairs straddling any point x is locally finite, so (H1) can fail at x only through a
  one-sided energy.
  Smallest missing lemma (Lemma H1-loc, §7): every point of A′ has a neighbourhood of finite energy.
- **Target 1 (Lemma NS) is not reached.** Proved: ν(A′) = ν(A″), where A″ is the set of points of A′ that are limits of atoms from both sides;
  A″ is disjoint from int S, from the atoms and from the gap endpoints (Lemmas 8.1 and 8.2). After this pass, NS is the only missing piece of the
  structure theorem, with or without (H1). Missing lemma: NS itself, in the form ν(A″) = 0. Heuristics are in §8.
- **[numerical] (§9).** Symmetric self-similar clusters at 0 (code_G), with one or two atoms per scale period: every positive configuration
  whose field vanishes on the atoms has κ ∈ (1, 1+β), above the threshold β/2 below which (H1) fails at 0. The zeros with κ ≤ β/2 have a
  negative weight. Corollary 7.9 now proves the absence of (H1)-violating self-similar clusters; the numerics locate the actual zeros.

Most dangerous steps, for the auditors:
1. Lemma 2.2, the convergence of ℓ_ν(G_n) to the extended pairing. It uses only the admissibility of the cut points.
2. Step 4′ of Theorem 5.1, which obtains minimality without integrability of the first variation. It uses convexity, monotone convergence, and
   Fatou's lemma, which happens to point in the favourable direction. Theorem 5.2 and Corollary 6.1 do not depend on it: they also follow from
   Theorem 4.3, whose proof is a pointwise kernel comparison plus Proposition 2.5.
3. Lemma 7.3 and the case analysis of Proposition 7.1, which rest on the structure of ν off Ā (Corollary 6.5(a)) and on a Harnack inequality
   read off from the explicit Poisson kernel of `lem:weyl`.
4. The tail bound |A_2| ≤ C_0Sε(R) in Proposition 7.8, and the use of `lem:Qmoment` for two-sided measures (its statement is two-sided). The
   algebra of (7.2), (7.3) and the tail bound was checked numerically (§9).

## 1. Setting, two elementary lemmas, cited results

Throughout, β ∈ (0,1), σ = β/2, k(t) = sign(t)|t|^{−β}, k(0) = 0, and ν is a locally finite Borel measure on ℝ with restricted growth. Let
κ(t,τ) = k(t−τ) − k(−τ)1_{|τ|>1}. Then W_ν(t) = ∫κ(t,τ)dν(τ) at admissible t (eq:field). A point t is *admissible* if ∫_{|τ−t|<1}|k(t−τ)|dν(τ) < ∞;
since k(0) = 0, an atom at t itself does not matter.

**Lemma 1.1 (admissible points) [proved].** (a) Lebesgue-almost every point is admissible. (b) Let c be admissible and
η_c(h) = ∫_{0<|τ−c|<h}|τ−c|^{−β}dν(τ). Then η_c(h) → 0 as h ↓ 0, and ν((c−h,c+h)∖{c}) ≤ h^β η_c(h). (c) For every M > 0,
∫_{0<|τ−c|<M}|τ−c|^{−β}dν(τ) ≤ η_c(1) + ν((c−M,c+M)) < ∞.

*Proof.* (a) is `lem:derivative`(b) (two-pass), which uses only restricted growth and Tonelli. (b) η_c(1) < ∞ by admissibility. The sets
{0<|τ−c|<h} decrease to ∅ as h ↓ 0, so η_c(h) → 0 by dominated convergence. On these sets |τ−c|^{−β} ≥ h^{−β}, which gives the mass bound.
(c) On {|τ−c| ≥ 1}, the integrand is at most 1. ∎

**Cut-point inequality (1.1).** If min(t,τ) ≤ e < max(t,τ), then |k(t−τ)| = |t−τ|^{−β} ≤ (max(t,τ) − e)^{−β}. If min(t,τ) < e ≤ max(t,τ), then
|k(t−τ)| ≤ (e − min(t,τ))^{−β}. Both hold because |t−τ| is at least each of the two distances.

**Lemma 1.2 (reflection) [proved].** Let ν̌(E) = ν(−E) and ǧ(t) = g(−t). Then:
- ν̌ has restricted growth, and ℓ_ν̌(ǧ) = −ℓ_ν(g) for mean-zero g ∈ Lip₀. Hence ν̌ is k-reflectionless iff ν is.
- t is admissible for ν̌ iff −t is admissible for ν, and then W_ν̌(t) = −W_ν(−t).
- κ̌(t,τ) := k(t−τ) − k(−τ)1_{|τ|>1} satisfies κ̌(−t,−τ) = −κ(t,τ).

*Proof.* Substitute t ↦ −t and τ ↦ −τ in the definition of ℓ (with ψ̌) and in eq:field. One has k(−x) = −k(x), H_{ǧ,ψ̌}(−t,−τ) = H_{g,ψ}(t,τ),
and k(ǧν̌)(−t) = −k(gν)(t). The same substitution gives ℓ_ν̌(ǧ) = −ℓ_ν(g) and the formula for W_ν̌. ∎
(This is Remark K(a) of the paper; I re-derive it because I use it with the window functionals of §2.)

**Cited results, with exact hypotheses and status.** The status is as recorded in `AUDIT.md`. "Two-pass" means a hostile audit and a blind
reconstruction, both rated VALID or VALID WITH FIXES. I re-checked every step that I use.

| Paper result | What is used | Hypotheses | Status |
|---|---|---|---|
| `lem:local`(b) | ℓ_ν(g) = ½∬_{J×J}k(t−τ)[g(τ)−g(t)]dνdν + ∫_{ℝ∖J}k(gν)dν, absolutely convergent | restricted growth; g ∈ Lip₀, ∫g dν = 0; J bounded open with dist(supp g, ℝ∖J) > 0 | two-pass (part of Theorem A, first pass) |
| eq:farbound (in `lem:truncated`) | \|k(t−τ)−k(−τ)\| ≤ βR^{2+β}\|τ\|^{−1−β} for \|t\| < R−1, \|τ\| ≥ R | none (mean value theorem) | elementary, re-checked |
| `lem:truncated` | ℓ_ν(g) = −lim_{ε→0}∫g W_ε^{(J)} dν | restricted growth only | used in the two-pass Prop G; re-checked |
| `lem:derivative`(b) | Lebesgue-a.e. point admissible; W_ν ∈ L¹_loc(dt); ∫W_νφ′dt = −∫Lφ dν | restricted growth only | two-pass (ingredient of Theorems MP/AC, fifth pass) |
| `lem:gap` | ν ≠ 0: every point of a component of ℝ∖supp ν is admissible; W_ν is C¹ there with W_ν′ = −β∫\|t−τ\|^{−1−β}dν < 0 | restricted growth only | two-pass (ingredient of Theorem GAP, fourth pass) |
| `lem:weyl`, `lem:edge` | σ-harmonic on O ⇒ ν\|_O = ρdt, ρ continuous, Poisson formula; no atom at an edge of an interval of σ-harmonicity | restricted growth; ∫Lφ dν = 0 for φ ∈ C_c^∞(O) | two-pass (Lemma P, fourth pass; known: fractional Weyl lemma) |
| Theorem U | ν((−∞,0)) = 0 and σ-harmonic on (0,∞) ⇒ ν = (a t_+^{σ−1}+b t_+^σ)dt, a, b ≥ 0 | restricted growth only | two-pass (Theorem HL′, fourth pass) |
| Theorem F | a finite k-reflectionless ν ≠ 0 is a single atom | definition only, no (H1) | two-pass (first pass, Prop 4.1) |
| Prop M | W_ν constant Lebesgue-a.e. ⟺ ν = c m₁ | restricted growth only | two-pass (B7, second pass) |
| Prop G(i),(ii) and the bounds on e in its proof | ∫k(t−τ)τ_+^{σ−1}dτ = 0 for t > 0; 0 < e(x) ≤ 2/β on (0,1); ≤ B(1−β,β/2) on [1,2]; ≤ 2\|λ\|2^{1−λ}x^{λ−1} for x ≥ 2 (λ = σ−1); Θ = ∫e(x)x^λdx > 0 | — | two-pass (first pass, Prop 5.1); bounds re-checked |
| `lem:powerfield`, Theorem I | the renormalized field of t_+^σdt is constant on (0,∞), and t_+^σdt is k-reflectionless | — | two-pass (B1/B1u, second pass) |
| `lem:field`(a) | W^{(J)} = W_ν + C_J at admissible t ∈ J | restricted growth only | elementary, re-checked |
| `lem:window` (far bound) and eq:CF | \|∫_{\|τ\|>1/2}κ(t,τ)dν\| ≤ C_F for t ∈ [0,¼] | restricted growth only (mean value theorem) | two-pass (sixth pass, part of IP); re-checked |
| `lem:average` | ∫_a^{2a}Ψ ≤ (3a)^{1−β}/(1−β)·ν((a,4a]) + 2^β a∫_{(4a,1/2]}τ^{−β}dν | ν locally finite (Tonelli only) | two-pass (sixth pass) |
| `lem:cusp` (first statement) | V(t) − V(p) = w(1−β)^{−1}\|t−p\|^{1−β} + o(\|t−p\|) at an admissible atom p with W_ν(p) = c | restricted growth | two-pass (fifth pass, part of MP/R) |
| Theorem S, `lem:selfsim`(b) | self-similar half-line k-reflectionless ⇒ κ ≥ 1+β/2; for κ > β/2, (H1) ⟺ finite off-diagonal energy on [1,λ²)² | (H1) only if κ ≥ β | two-pass (C6, third pass) |
| `lem:Qmoment` | if ∫(1+\|τ\|)^{−β}dν < ∞, then Q_ν(g) = ∬k(t−τ)[g(τ)−g(t)]dνdν converges absolutely for g ∈ Lip_c, and for k-reflectionless ν ≠ 0 there is Λ with Q_ν(g) = Λ∫g dν | ν locally finite on ℝ (two-sided), moment condition; no (H1) | two-pass (part of Theorem K, second pass) |
| proofs of Theorems MP, AC, R(a), Cor. structure | reused with the changes stated | as in the paper, plus my replacements | two-pass (fifth and sixth passes); the corollaries are one-pass (†) where so marked in the paper |
| Theorem A | reduction ℝ^d ↔ ℝ | ν locally finite | two-pass |

## 2. The extended pairing and the window identity (no (H1))

**Definition 2.0.** A *window* is an interval Ω = (a,b] with a < b, both endpoints admissible. 𝒢 is the class of functions
G = Σ_{i=1}^N g_i 1_{Ω_i}, where the Ω_i are pairwise disjoint windows and each g_i is Lipschitz on Ω̄_i. E(G) is the finite set of endpoints of
the Ω_i (the *cut points*), and L = max_i Lip(g_i). Fix R ≥ 2 with ∪Ω̄_i ⊂ (−R+2, R−2), and set J = (−R,R).

**Lemma 2.1 (absolute convergence) [proved].** Let G ∈ 𝒢.
(a) I_G := ∬_{J×J}|k(t−τ)||G(τ)−G(t)|dν(t)dν(τ) is finite.
(b) Let H be a bounded Borel function with supp H ⊂ (−R+1, R−1) and ∫H dν = 0 (for instance H = G with ∫G dν = 0). For t ∉ J,
k(Hν)(t) = ∫k(t−τ)H(τ)dν(τ) converges absolutely, and ∫_{ℝ∖J}|k(Hν)|dν ≤ C_R‖H‖_{L¹(ν)}, where
C_R = ν({R ≤ |t| < 2R}) + β2^{1+β}R∫_{|t|≥2R}|t|^{−1−β}dν(t) < ∞.
We put ℓ̃_ν(G) = ½∬_{J×J}k(t−τ)[G(τ)−G(t)]dν dν + ∫_{ℝ∖J}k(Gν)dν. If moreover G ∈ Lip₀, then ℓ̃_ν(G) = ℓ_ν(G) by `lem:local`(b).

*Proof.* (a) Take (t,τ) ∈ J×J with G(τ) ≠ G(t). The points of E(G) cut ℝ into finitely many cells, all of the form (u,v], (−∞,v] or (u,∞):
the Ω_i, on which G = g_i, and the complementary intervals, on which G = 0. Since G(τ) ≠ G(t), t and τ do not lie in a common complementary cell.
So either they lie in the same window Ω_i, or they lie in different cells. In the first case
|k(t−τ)||G(τ)−G(t)| ≤ L|t−τ|^{1−β} ≤ L(2R)^{1−β}. In the second case there is e ∈ E(G) with min(t,τ) ≤ e < max(t,τ), because the cells are
left-open and right-closed. Then (1.1) and |G(τ)−G(t)| ≤ 2‖G‖_∞ bound the integrand by 2‖G‖_∞(max(t,τ)−e)^{−β}. For fixed e, the ordered pairs
with t ≤ e < τ contribute at most 2‖G‖_∞ν(J)∫_{(e,R)}(τ−e)^{−β}dν(τ), and the pairs with τ ≤ e < t contribute the same bound. By Lemma 1.1(c),
I_G ≤ L(2R)^{1−β}ν(J)² + 4‖G‖_∞ν(J)Σ_{e∈E(G)}∫_{(e,R)}(τ−e)^{−β}dν(τ) < ∞.
(b) For t ∉ J and τ ∈ supp H we have |t−τ| ≥ 1, so |k(t−τ)| ≤ 1 and |k(Hν)(t)| ≤ ‖H‖_{L¹(ν)}. For |t| ≥ 2R, use ∫Hdν = 0 to write
k(Hν)(t) = ∫[k(t−τ)−k(t)]H(τ)dν(τ). For |τ| < R the points between t−τ and t have modulus at least |t| − |τ| ≥ |t|/2, so the mean value theorem
gives |k(t−τ)−k(t)| ≤ β|τ|(|t|/2)^{−1−β} ≤ β2^{1+β}R|t|^{−1−β}. Integrate over {R ≤ |t| < 2R} and {|t| ≥ 2R}; C_R is finite by local finiteness
and restricted growth. ∎

**Lemma 2.2 (approximation) [proved].** Let G ∈ 𝒢. There are G_n ∈ Lip₀(ℝ) with:
- supp G_n ⊂ (−R+1, R−1) and |G_n| ≤ ‖G‖_∞;
- G_n → G pointwise, and ν({G_n ≠ G}) → 0;
- δ_n := ∬_{J×J}|k(t−τ)||h_n(τ)−h_n(t)|dν dν → 0, where h_n = G_n − G.

*Proof.* Let n_0 satisfy 2/n_0 < min{|e−e′| : e ≠ e′ in E(G)} and 2/n_0 < 1. Let n ≥ n_0. For each e ∈ E(G), the interval (e, e+2/n) lies in one cell.
Define G_n = G outside U_n = ∪_{e∈E(G)}(e, e+1/n), and G_n(t) = G(e) + n(t−e)[G(e+1/n) − G(e)] for t ∈ [e, e+1/n]. Here G(e) is the value at e,
which belongs to the cell to the left of e, where G is Lipschitz up to and including e. G_n is continuous at e and at e+1/n and Lipschitz on every
cell, so G_n ∈ Lip₀, with support in supp G ∪ ∪_e[e, e+1/n] ⊂ (−R+1, R−1). It interpolates linearly between two values of G, so |G_n| ≤ ‖G‖_∞.
Every t eventually lies outside U_n, so G_n → G pointwise, and ν({G_n ≠ G}) ≤ Σ_eν((e,e+1/n)) → 0.

The function h_n is supported in U_n, and |h_n| ≤ 2‖G‖_∞. On (e, e+2/n) it is Lipschitz with constant L_n ≤ 2n‖G‖_∞ + L: on (e, e+1/n] the
slope of G_n is at most n·2‖G‖_∞ and that of G at most L, h_n = 0 on [e+1/n, e+2/n), and h_n is continuous at e+1/n.

The integrand |k(t−τ)||h_n(τ)−h_n(t)| is symmetric in (t,τ) and vanishes unless t ∈ U_n or τ ∈ U_n. So
δ_n ≤ 2Σ_e∫_{τ∈(e,e+1/n)}∫_{t∈J}|k(t−τ)||h_n(τ)−h_n(t)|dν(t)dν(τ). Fix e and τ ∈ (e, e+1/n).
- (i) t ≤ e. Then |k(t−τ)| ≤ (τ−e)^{−β} by (1.1), and |Δh_n| ≤ 4‖G‖_∞. Contribution: at most 4‖G‖_∞ν(J)η_e(1/n).
- (ii) e < t < e+2/n. Then |Δh_n| ≤ L_n|t−τ|, so the integrand is at most L_n|t−τ|^{1−β} ≤ L_n(2/n)^{1−β}. By Lemma 1.1(b), the contribution is at
  most L_n(2/n)^{1−β}ν((e,e+2/n))² ≤ (2n‖G‖_∞+L)(2/n)^{1−β}(2/n)^{2β}η_e(2/n)² = 2^{1+β}(2‖G‖_∞+L/n)n^{−β}η_e(2/n)².
- (iii) t ≥ e+2/n. Then t−τ ≥ t−e−1/n ≥ (t−e)/2, so |k(t−τ)| ≤ 2^β(t−e)^{−β}, and |Δh_n| ≤ 4‖G‖_∞. Contribution: at most
  4‖G‖_∞2^βν((e,e+1/n))∫_{(e,R)}(t−e)^{−β}dν(t).
All three tend to 0 as n → ∞, by Lemma 1.1(b),(c) and ν((e,e+1/n)) → 0. E(G) is finite, so δ_n → 0. ∎

**Proposition 2.3 (extended pairing) [proved].** Let ν be k-reflectionless, G ∈ 𝒢, and ∫G dν = 0. Then ℓ̃_ν(G) = 0.

*Proof.* If ν = 0 there is nothing to prove. Otherwise fix ψ_0 ∈ Lip₀ with supp ψ_0 ⊂ (−R+1, R−1) and ∫ψ_0 dν = 1; enlarge R if necessary.
Let G_n be as in Lemma 2.2, and λ_n = ∫G_n dν. Then λ_n → ∫G dν = 0 by dominated convergence (bounded functions, one compact support, pointwise
convergence). G_n − λ_nψ_0 ∈ Lip₀ has mean zero, so 0 = ℓ_ν(G_n − λ_nψ_0) = ℓ̃_ν(G_n − λ_nψ_0) by Lemma 2.1. Put H_n = h_n − λ_nψ_0, which also
has mean zero. Then
ℓ̃_ν(G_n − λ_nψ_0) − ℓ̃_ν(G) = ½∬_{J×J}k(t−τ)[H_n(τ)−H_n(t)]dνdν + ∫_{ℝ∖J}k(H_nν)dν.
- The double integral has modulus at most ½δ_n + ½|λ_n|I_{ψ_0}, where I_{ψ_0} < ∞ because ψ_0 is Lipschitz; this tends to 0.
- By Lemma 2.1(b), applied to H_n (bounded, mean zero, supported in (−R+1,R−1)), the far part has modulus at most
  C_R‖H_n‖_{L¹(ν)} ≤ C_R(2‖G‖_∞ν(U_n) + |λ_n|‖ψ_0‖_{L¹(ν)}) → 0.
Hence ℓ̃_ν(G) = lim_n ℓ̃_ν(G_n − λ_nψ_0) = 0. ∎

**Definition 2.4 (window functionals).** For a window Ω = (a,b] and t ∈ Ω put
W^Ω(t) = ∫_{ℝ∖Ω}κ(t,τ)dν(τ) − C_Ω, where C_Ω = ∫_Ω k(−τ)1_{|τ|>1}dν(τ).
For g Lipschitz on [a,b] put
Γ_Ω(g) = ½∬_{Ω×Ω}k(t−τ)(g(t)−g(τ))dν(t)dν(τ) + ∫_Ω g W^Ω dν, and F(Ω) = Γ_Ω(1) = ∫_Ω W^Ω dν.
Formally W_ν = ∫_Ω k(·−τ)dν(τ) + W^Ω on Ω, and Γ_Ω(g) is "∫_Ω g W_ν dν" with the self-interaction written in antisymmetrized form.

**Lemma 2.4 [proved].** Let Ω = (a,b] be a window with Ω̄ ⊂ (−R+2, R−2).
(a) For every t ∈ Ω, the integral defining W^Ω(t) converges absolutely, and ∫_Ω∫_{ℝ∖Ω}|κ(t,τ)|dν(τ)dν(t) < ∞. Hence W^Ω ∈ L¹(ν|_Ω), and Γ_Ω(g)
is well defined. The double integral in Γ_Ω(g) is bounded by Lip(g)|Ω|^{1−β}ν(Ω)².
(b) Let Ω_1,…,Ω_N be pairwise disjoint windows in (−R+2, R−2), g_i Lipschitz on Ω̄_i, and G = Σg_i1_{Ω_i} with ∫G dν = 0. Then
ℓ̃_ν(G) = −Σ_iΓ_{Ω_i}(g_i).

*Proof.* (a) Let t ∈ Ω and τ ∉ Ω.
- If |τ| ≥ R, then |κ(t,τ)| = |k(t−τ)−k(−τ)| ≤ βR^{2+β}|τ|^{−1−β} by eq:farbound; this is ν-integrable by restricted growth.
- If |τ| < R, then |k(−τ)1_{|τ|>1}| ≤ 1. Also, τ ≤ a < t gives |k(t−τ)| ≤ (t−a)^{−β}, and t ≤ b < τ gives |k(t−τ)| ≤ (τ−b)^{−β}, by (1.1).
For fixed t ∈ (a,b) both bounds are finite. For t = b, ∫_{(b,R)}(τ−b)^{−β}dν(τ) < ∞ by Lemma 1.1(c). Integrating over t ∈ Ω:
∫_Ω∫_{ℝ∖Ω}|κ| ≤ ν(Ω)[βR^{2+β}∫_{|τ|≥R}|τ|^{−1−β}dν + ν(J)] + ν((−R,a])∫_Ω(t−a)^{−β}dν(t) + ν(Ω)∫_{(b,R)}(τ−b)^{−β}dν(τ),
which is finite by Lemma 1.1(c). Moreover |C_Ω| ≤ ν(Ω). The bound on the double integral is immediate.

(b) Put G_i = g_i1_{Ω_i} ∈ 𝒢 and N_i = ½∬_{J×J}k(t−τ)[G_i(τ)−G_i(t)]. Each N_i converges absolutely by Lemma 2.1(a), and the near part of ℓ̃_ν(G) is
Σ_iN_i. Split J×J into Ω_i×Ω_i, Ω_i×(J∖Ω_i), (J∖Ω_i)×Ω_i and (J∖Ω_i)², the first factor carrying t. The integrand vanishes on the last piece. Each
of the other three pieces converges absolutely, as a sub-integral of an absolutely convergent integral. Exchange the names of the variables on
(J∖Ω_i)×Ω_i and use that k is odd; the two mixed pieces are then equal, and
N_i = −½∬_{Ω_i²}k(t−τ)(g_i(t)−g_i(τ)) − ∫_{Ω_i}g_i(t)∫_{J∖Ω_i}k(t−τ)dν(τ)dν(t).
For t ∈ Ω_i, ∫_{ℝ∖Ω_i}κ(t,τ)dν = ∫_{J∖Ω_i}k(t−τ)dν − ∫_{J∖Ω_i}k(−τ)1_{|τ|>1}dν + ∫_{ℝ∖J}[k(t−τ)−k(−τ)]dν (on ℝ∖J, |τ| ≥ R > 1). All three parts
converge absolutely, by the proof of (a). Combine the second part with C_{Ω_i}; the combination is −C_J with C_J = ∫_Jk(−τ)1_{|τ|>1}dν(τ). This gives
Γ_{Ω_i}(g_i) = −N_i − C_J∫G_i dν + ∫_{Ω_i}g_i(t)∫_{ℝ∖J}[k(t−τ)−k(−τ)]dν(τ)dν(t).
Sum over i and use ∫Gdν = 0. On (supp G)×(ℝ∖J) the integrand of the last term is bounded by ‖G‖_∞βR^{2+β}|τ|^{−1−β}, so Fubini applies. Since
∫G(t)k(−τ)dν(t) = 0 and ∫G(t)k(t−τ)dν(t) = −k(Gν)(τ), the sum of the last terms is −∫_{ℝ∖J}k(Gν)dν. Hence
Σ_iΓ_{Ω_i}(g_i) = −Σ_iN_i − ∫_{ℝ∖J}k(Gν)dν = −ℓ̃_ν(G). ∎

**Proposition 2.5 (window identity) [proved].** Let ν ≠ 0 be k-reflectionless and not a single atom. There is a unique c ∈ ℝ such that
Γ_Ω(g) = c∫_Ω g dν for every window Ω and every g Lipschitz on Ω̄; in particular F(Ω) = c ν(Ω).

*Proof.* By Theorem F (two-pass, no (H1)), ν is not finite. So ν({|t| > R}) = ∞ for every R. Then there is M > R with ν((R,M)) > 0 or
ν((−M,−R)) > 0. Choosing admissible endpoints in (R−1,R) and (M,M+1) (Lemma 1.1(a)), resp. in (−M−1,−M) and (−R,−R+1), we get *far windows* of
positive mass outside [−R+1, R−1], for every R.

Let Ω, Ω′ be windows with Ω̄∩Ω̄′ = ∅ and ν(Ω′) > 0, and g Lipschitz on Ω̄. Then G = g1_Ω − (∫_Ωg dν/ν(Ω′))1_{Ω′} ∈ 𝒢 has mean zero. By
Proposition 2.3 and Lemma 2.4(b), applied with R so large that both windows lie in (−R+2,R−2),
Γ_Ω(g) = (∫_Ω g dν/ν(Ω′))F(Ω′).   (2.1)
Put c(Ω′) = F(Ω′)/ν(Ω′) for windows of positive mass. Given two such windows Ω′_1, Ω′_2, choose a far window Ω″ of positive mass disjoint from
both closures. (2.1) with (Ω, g) = (Ω′_j, 1) gives c(Ω′_j) = c(Ω″) for j = 1, 2. So c(Ω′) =: c does not depend on Ω′. For arbitrary (Ω, g), apply
(2.1) with a far window Ω′ disjoint from Ω̄. Uniqueness holds because some window has positive mass. ∎

**Remark 2.6 (relation with (H1)) [proved].** Suppose E(Ω) := ∬_{Ω×Ω}|k|dνdν < ∞ for a window Ω. By Tonelli, ∫_Ω|k(t−τ)|dν(τ) < ∞ for ν-a.e. t ∈ Ω,
and by Lemma 2.4(a) the exterior part converges at every t ∈ Ω. So ν-a.e. t ∈ Ω is admissible, and splitting eq:field over Ω and ℝ∖Ω gives
W_ν(t) = [∫_Ω k(t−τ)dν(τ) − C_Ω] + [W^Ω(t) + C_Ω] = W^i(t) + W^Ω(t), where W^i(t) = ∫_Ω k(t−τ)dν(τ). Fubini (justified by E(Ω) < ∞) and
antisymmetrization give ∫_Ω gW^i dν = ½∬_{Ω²}k(t−τ)(g(t)−g(τ)). Hence Γ_Ω(g) = ∫_Ω gW_ν dν. Consequences:
- If (H1) holds, Proposition 2.5 is equivalent to W_ν = c ν-a.e. (`lem:pointwise`), and c is the value of the field on the support.
- More generally, let O be open with E(I) < ∞ for every compact interval I ⊂ O. Then W_ν ∈ L¹_loc(ν|_O), since ∫_I|W^i|dν ≤ E(I) and
  W^Ω ∈ L¹(ν|_Ω). The locally finite signed measure μ = (W_ν − c)ν|_O vanishes on every window Ω with Ω̄ ⊂ O. Let [a,b] ⊂ O. The admissible
  points are dense, so there are windows (a_n,b_n] with a_n ↓ a, b_n ↓ b and [a_n,b_n] inside a fixed compact interval of O. Then
  μ((a,b]) = lim μ((a,b_n]) − lim μ((a,a_n]) = lim μ((a_n,b_n]) = 0, by continuity from above of the finite measures |μ| restricted to that
  compact interval. The intervals (a,b] with [a,b] ⊂ O form a π-system generating the Borel sets of O, so μ = 0 (apply the π-λ theorem to the
  positive and negative parts on each compact interval of O). Hence W_ν = c ν-a.e. on O, with the global constant c.

## 3. Isolated atoms without (H1)

In §§3–6, ν ≠ 0 is k-reflectionless and c is the constant of Proposition 2.5 (if ν is a single atom, every statement below is trivial). Let 0 be an
atom of weight w = ν({0}) > 0. As in the paper (eq:CF), put
C_F = (4^β+1)ν({½ < |τ| ≤ 2}) + β2^{β−1}∫_{|τ|>2}|τ|^{−1−β}dν(τ) and C_1 = |c| + C_F;
for 0 < r ≤ ¼ put Ψ(r) = ∫_{(r,1/2]}(τ−r)^{−β}dν(τ) ∈ [0,∞]. By Tonelli, Ψ is Borel.

**Lemma 3.2 (window inequality) [proved].** Let 0 < a < r ≤ ¼, with a and r admissible and ν((a,r]) > 0. Then Ψ(r) ≥ w r^{−β} − C_1.

*Proof.* Ω = (a,r] is a window, Ω ⊂ (0,¼], so C_Ω = 0. By Proposition 2.5, c ν(Ω) = F(Ω) = ∫_Ω∫_{ℝ∖Ω}κ(t,τ)dν(τ)dν(t), and the double
integral converges absolutely (Lemma 2.4(a)). For t ∈ Ω, split ℝ∖Ω into {0}, P = [−½,a]∖{0}, (r,½] and {|τ| > ½}. On the first three pieces
1_{|τ|>1} = 0, and k(t−0) = t^{−β}, k(t−τ) = (t−τ)^{−β} > 0 for τ ∈ P (since τ ≤ a < t), and k(t−τ) = −(τ−t)^{−β} for τ > r. So
∫_{ℝ∖Ω}κ(t,τ)dν(τ) = w t^{−β} + L_a(t) − R_r(t) + F_far(t),
where L_a(t) = ∫_P(t−τ)^{−β}dν ≥ 0, R_r(t) = ∫_{(r,1/2]}(τ−t)^{−β}dν, and F_far(t) = ∫_{|τ|>1/2}κ(t,τ)dν. By the estimate in the proof of
`lem:window` (mean value theorem; restricted growth only), |F_far(t)| ≤ C_F for t ∈ [0,¼]. For t ≤ r < τ, (τ−t)^{−β} ≤ (τ−r)^{−β}, so
0 ≤ R_r(t) ≤ Ψ(r) < ∞ (r admissible, Lemma 1.1(c)). Also w t^{−β} ≤ w a^{−β} on Ω. So the terms wt^{−β}, R_r and F_far are ν-integrable on Ω, and
hence so is L_a (the total is integrable). Integrating, and using t^{−β} ≥ r^{−β} on Ω and L_a ≥ 0:
c ν(Ω) ≥ w r^{−β}ν(Ω) − Ψ(r)ν(Ω) − C_Fν(Ω).
Divide by ν(Ω) > 0. ∎

**Theorem 3.1 (isolated atoms; Theorem IP without (H1)) [proved].** Every atom p of ν is an isolated point of S: ν((p−ε,p+ε)∖{p}) = 0 for some
ε > 0.

*Proof.* Translations preserve everything (restricted growth, admissibility, ℓ). By Lemma 1.2, so does the reflection t ↦ −t. As in the proof of
Theorem IP in the paper, if p is not isolated we may assume p = 0 and ν((0,r]) > 0 for every r > 0. Let r ∈ (0,¼] be admissible. Since
ν((a,r]) ↑ ν((0,r]) > 0 as a ↓ 0, and admissible points are dense, there is an admissible a ∈ (0,r) with ν((a,r]) > 0. By Lemma 3.2,
Ψ(r) ≥ wr^{−β} − C_1. This holds for Lebesgue-a.e. r ∈ (0,¼] (Lemma 1.1(a)). For s ∈ (0,⅛], integrate over (s,2s):
∫_s^{2s}Ψ(r)dr ≥ w s(2s)^{−β} − C_1 s. By `lem:average` (Tonelli only),
w ≤ (2^β3^{1−β}/(1−β))ν((s,4s]) + 4^β∫_{(4s,1/2]}(s/τ)^β dν(τ) + 2^βC_1 s^β.
As s ↓ 0: ν((s,4s]) ≤ ν((0,4s]) → 0; the integrands (s/τ)^β1_{(4s,1/2]}(τ) are bounded by 4^{−β} and tend to 0 pointwise, so the middle term tends to
0 by dominated convergence with respect to the finite measure ν|_{(0,1/2]}; and C_1s^β → 0. This contradicts w > 0. ∎

*Where (H1) used to enter.* In the paper (Remark IPhyp(a)), (H1) is used twice: for W_ν = c ν-a.e. on the window, and for Fubini/antisymmetry
on Ω×Ω. Both are replaced by Proposition 2.5. The cut point a > 0 keeps the atom outside the window, so its singular push wt^{−β} is bounded on Ω
for each fixed a. The constant a^{−β} never enters the final inequality.

**Corollary 3.3 [proved].** (a) Every atom p is admissible, and W_ν(p) = c. (b) An isolated point of S is an atom, and no atom lies in int S.
(c) A is relatively open in Ā, A′ = Ā∖A is closed, and A′ ∩ int S = ∅.

*Proof.* (a) By Theorem 3.1, (p−ε,p+ε)∩S = {p} for some ε ∈ (0,1). Then ∫_{|τ−p|<1}|k(p−τ)|dν ≤ ε^{−β}ν((p−1,p+1)) < ∞, so p is admissible.
Points of (p−ε,p) and (p,p+ε) are admissible (`lem:gap`). Take admissible u ∈ (p−ε,p) and v ∈ (p,p+ε), and Ω = (u,v]; then ν(Ω) = w_p := ν({p}).
F(Ω) = w_pW^Ω(p). Moreover W_ν(p) = ∫_{ℝ∖Ω}κ(p,τ)dν + w_pκ(p,p) = W^Ω(p) + C_Ω − w_pk(−p)1_{|p|>1} = W^Ω(p), since κ(p,p) = −k(−p)1_{|p|>1} and
C_Ω = w_pk(−p)1_{|p|>1}. Proposition 2.5 gives w_pW_ν(p) = c w_p.
(b) If x is isolated in S, then 0 < ν((x−ε,x+ε)) = ν({x}). An atom is isolated, so it is not an interior point.
(c) This is the argument of Corollary structure(a) of the paper, with Theorem 3.1 in place of Theorem IP. ∎

## 4. Gaps without (H1)

**Theorem 4.1 (Theorem T without (H1)) [proved].** Let (a,b) be a component of ℝ∖S, −∞ ≤ a < b ≤ ∞.
(i) If b < ∞ and ν({b}) = 0, then b is admissible and W_ν(b−) = W_ν(b) ≥ c.
(ii) If a > −∞ and ν({a}) = 0, then a is admissible and W_ν(a+) = W_ν(a) ≤ c.
(iii) If (a,b) is bounded, then ν({a}) > 0 or ν({b}) > 0, and this atom is an isolated point of S (Theorem 3.1).

*Proof.* (i) We have b ∈ S and ν((a,b]) = 0, so m_y := ν((b,y]) > 0 for every y > b. Fix δ ∈ (0,1] and x ∈ (a,b). The point x is admissible by
`lem:gap`. Let ν_f = ν|_{ℝ∖(x,b+δ]} and Φ = W_{ν_f}, that is, Φ(t) = ∫_{ℝ∖(x,b+δ]}κ(t,τ)dν(τ).
- If ν_f = 0, then ν is finite, so it is a single atom (Theorem F). That atom would lie in (b,b+δ], and then b ∉ S, a contradiction. So ν_f ≠ 0.
- ν_f vanishes on (a,b+δ], since (a,b) is a gap and ν({b}) = 0. By `lem:gap`, applied to ν_f, Φ is C¹ on (a,b+δ), in particular continuous at b.

For admissible y ∈ (b, b+δ/2], Ω_y = (x,y] is a window with ν(Ω_y) = m_y. For t ∈ (b,y], ℝ∖Ω_y is the disjoint union of (y,b+δ] and
ℝ∖(x,b+δ]. Hence ∫_{ℝ∖Ω_y}κ(t,τ)dν = ∫_{(y,b+δ]}k(t−τ)dν − ∫_{(y,b+δ]}k(−τ)1_{|τ|>1}dν + Φ(t), where each part converges absolutely: the
first is bounded by ∫_{(y,b+δ]}(τ−y)^{−β}dν < ∞ (since t ≤ y < τ, and y is admissible). Integrating against ν over (b,y] (Ω_y carries no mass on
(x,b]) and using C_{Ω_y} = ∫_{(b,y]}k(−τ)1_{|τ|>1}dν:
F(Ω_y) = ∫_{(b,y]}∫_{(y,b+δ]}k(t−τ)dν(τ)dν(t) + ∫_{(b,y]}Φ dν − m_yC′, where C′ = ∫_{(b,b+δ]}k(−τ)1_{|τ|>1}dν(τ).
For b < t ≤ y < τ, k(t−τ) = −(τ−t)^{−β} ≤ −(τ−b)^{−β}. With F(Ω_y) = c m_y (Proposition 2.5), dividing by m_y > 0 gives
∫_{(y,b+δ]}(τ−b)^{−β}dν(τ) ≤ m_y^{−1}∫_{(b,y]}Φ dν − C′ − c.
Let y ↓ b through admissible points. The left side increases to ∫_{(b,b+δ]}(τ−b)^{−β}dν (monotone convergence). The right side tends to
Φ(b) − C′ − c, because |m_y^{−1}∫_{(b,y]}Φdν − Φ(b)| ≤ sup_{(b,y]}|Φ − Φ(b)| → 0. Hence ∫_{(b,b+δ]}(τ−b)^{−β}dν(τ) ≤ Φ(b) − C′ − c < ∞.

Within distance 1 of b, ν lives on (−∞,a] (at distance ≥ b−a, if a > −∞), on (b,b+δ], and on (b+δ,b+1), where |k(b−τ)| ≤ δ^{−β}. So b is
admissible. Splitting eq:field at b, which is legitimate by absolute convergence,
W_ν(b) = Φ(b) + ∫_{(b,b+δ]}κ(b,τ)dν = Φ(b) − ∫_{(b,b+δ]}(τ−b)^{−β}dν − C′ ≥ c.
For t ∈ (a,b), W_ν(t) = Φ(t) − ∫_{(b,b+δ]}(τ−t)^{−β}dν(τ) − C′. Here (τ−t)^{−β} ↑ (τ−b)^{−β} as t ↑ b, so monotone convergence and the
continuity of Φ give W_ν(b−) = W_ν(b).

(ii) Apply (i) to ν̌ (Lemma 1.2) at the gap (−b,−a), whose right endpoint −a is not an atom: W_ν̌(−a) ≥ č, i.e. W_ν(a) ≤ −č, and similarly for the
limit. It remains to show č = −c. Take a window Ω = (u,v] of positive ν-mass with u, v admissible and not atoms (atoms are countable). Its
reflection [−v,−u) differs from the ν̌-window (−v,−u] by a ν̌-null set. The substitution of Lemma 1.2 (κ̌(−t,−τ) = −κ(t,τ), and
k(−(−τ))1 = −k(−τ)1 in C_Ω) gives F_ν̌((−v,−u]) = −F_ν((u,v]). Since ν̌((−v,−u]) = ν(Ω), č = −c.

(iii) If ν({a}) = ν({b}) = 0, then (i), (ii) and the strict monotonicity of W_ν on (a,b) (`lem:gap`) give c ≤ W_ν(b−) < W_ν(a+) ≤ c, which is
absurd. ∎

**Corollary 4.2 [proved]. Problem prob:gaps has a positive answer for every k-reflectionless measure:** every bounded gap of S has an atom of ν at
one of its endpoints, and this atom is an isolated point of S. In ℝ^d (Theorem A), at least one of the two hyperplanes bounding a bounded gap of
the support of a reflectionless product measure carries a positive multiple of its surface measure, and has a slab neighbourhood meeting the
support only in this hyperplane.

**Theorem 4.3 (the field at admissible points of the support) [proved].** Let e be admissible with ν({e}) = 0.
(a) If ν((e,e+h)) > 0 for every h > 0, then W_ν(e) ≥ c.
(b) If ν((e−h,e)) > 0 for every h > 0, then W_ν(e) ≤ c.
Consequently, W_ν(e) = c at every admissible point e ∈ S, with the possible exception of the non-atom endpoints of the components of ℝ∖S
(countably many), where (a) or (b) gives the one-sided inequality of Theorem 4.1. At atoms, W_ν = c by Corollary 3.3(a). In particular,
W_ν = c Lebesgue-a.e. on S, since Lebesgue-a.e. point is admissible (`lem:derivative`(b)).

*Proof.* (a) Let y > e be admissible. Ω_y = (e,y] is a window with m_y = ν(Ω_y) > 0. Let t ∈ Ω_y and τ ∉ Ω_y with τ ≠ e. If τ < e, then
t − τ > e − τ > 0, so k(t−τ) < k(e−τ). If τ > y, then 0 < τ − t < τ − e, so k(t−τ) = −(τ−t)^{−β} < −(τ−e)^{−β} = k(e−τ). The compensator
k(−τ)1_{|τ|>1} is the same for t and e, so κ(t,τ) ≤ κ(e,τ). The point τ = e is ν-null. Both integrals converge absolutely (Lemma 2.4(a), and
admissibility of e), so
∫_{ℝ∖Ω_y}κ(t,τ)dν(τ) ≤ ∫_{ℝ∖Ω_y}κ(e,τ)dν(τ) = W_ν(e) − ∫_{Ω_y}κ(e,τ)dν(τ).
Subtract C_{Ω_y} = ∫_{Ω_y}k(−τ)1_{|τ|>1}dν. Since κ(e,τ) + k(−τ)1_{|τ|>1} = k(e−τ) = −(τ−e)^{−β} for τ ∈ Ω_y,
W^{Ω_y}(t) ≤ W_ν(e) + η⁺(y), where η⁺(y) = ∫_{(e,y]}(τ−e)^{−β}dν(τ).
Integrate over Ω_y and use Proposition 2.5: c m_y = F(Ω_y) ≤ m_y(W_ν(e) + η⁺(y)). Divide by m_y. As y ↓ e through admissible points,
η⁺(y) ≤ η_e(y−e) → 0 (Lemma 1.1(b)). Hence c ≤ W_ν(e).
(b) Apply (a) to ν̌ at −e (Lemma 1.2): W_ν̌(−e) ≥ č = −c (proof of Theorem 4.1(ii)), and W_ν̌(−e) = −W_ν(e).
For the consequence: if e ∈ S∖A fails the hypothesis of (a) or of (b), then ν vanishes on an open interval with endpoint e, which then lies in
ℝ∖S; so e is an endpoint of a component of ℝ∖S. There are countably many such endpoints. ∎

So, without (H1), the field equals c not just in the integrated sense of Proposition 2.5 but at every admissible two-sided point of the support.
Under (H1), ν-almost every point is admissible (`lem:pointwise`), and Theorem 4.3 recovers W_ν = c ν-a.e. Without (H1), what is missing for the
pointwise criterion is exactly the ν-a.e. admissibility, and by Proposition 7.1 (§7, whose proof does not use Theorem 4.3) it can fail only on
A′. Indeed, let K = [a,b] ⊂ ℝ∖A′. Then E(K) < ∞, so by Tonelli ∫_K|k(t−τ)|dν(τ) < ∞ for ν-a.e. t ∈ K. For t ∈ (a,b), the rest of the integral
defining admissibility is at most dist(t,{a,b})^{−β}ν((t−1,t+1)). So ν-a.e. point of (a,b) is admissible, and ℝ∖A′ is a countable union of such
intervals (a,b). **Hence W_ν = c ν-a.e. on ℝ∖A′, without (H1)** [proved].

## 5. Maximum principle and absolute continuity without (H1)

Let V(x) = ∫_{x_0}^x(W_ν(t) − c)dt, with c from Proposition 2.5. V is absolutely continuous, by `lem:derivative`(b).

**Theorem 5.1 (Theorem MP without (H1)) [proved].** Let I = (a,b) be a bounded open interval whose endpoints are admissible and not atoms, with
ν(I) > 0, and suppose I contains no atom. Then V(y) = max_{Ī}V for every y ∈ I ∩ S. The same conclusion holds for every bounded open I with
ν(I) > 0 and no atom in I. To see this, exhaust I by intervals I_n ↑ I of the first kind and use the continuity of V.

*Proof.* I follow the proof of Theorem MP in the paper (two-pass) and list every change. Let m = ν(I), ν_I = ν|_I, ν^e = ν|_{ℝ∖I}, and fix x_0 ∈ I.

*Step 1′.* ν^e ≠ 0: otherwise ν is finite and nonzero, so it is a single atom by Theorem F, while ν_I ≠ 0 is atomless. By `lem:gap`, applied to
ν^e (whose support misses I), every point of I is admissible for ν^e, and W^e := W_{ν^e} is C¹ on I with (W^e)′ < 0. At points x ∈ I admissible
for ν, W_ν = W^i + W^e − C_I, where W^i(x) = ∫_Ik(x−τ)dν(τ) and C_I = ∫_Ik(−τ)1_{|τ|>1}dν. By Tonelli, W^i ∈ L¹(I,dt), since
∫_I|x−τ|^{−β}dx ≤ 2|I|^{1−β}/(1−β). By `lem:derivative`(b), W_ν ∈ L¹(I,dt). So W^e ∈ L¹(I,dt), as in the paper.
**New: W^e ∈ L¹(ν_I).** Since ν({b}) = 0, W^e = W^Ω + C_I on I, where Ω = (a,b]. By Lemma 2.4(a), W^Ω ∈ L¹(ν|_Ω). Put c′ = c + C_I. The paper's
(EL), "W^i + W^e − c′ = 0 ν-a.e. on I", is *not* used.

*Steps 2 and 3* are unchanged; they use no (H1). U^i(x) = (1−β)^{−1}∫_I|x−τ|^{1−β}dν(τ) is continuous, and U^i(x) − U^i(y) = ∫_y^xW^idt (Fubini;
|k(t−τ)| is integrable in t on Ī, uniformly in τ). G(x) = ∫_{x_0}^x(W^e−c′)dt is C² and concave on I, and extends continuously to Ī since
W^e ∈ L¹(I,dt). V_0 = U^i + G satisfies V_0′ = W_ν − c a.e. on I, so V − V_0 is constant on Ī. Φ(μ) = −(2(1−β))^{−1}∬|x−y|^{1−β}dμdμ − ∫Gdμ is
finite for every finite μ ≥ 0 on Ī. K is the set of such μ with μ(Ī) = m.

*Step 4′ (ν_I minimizes Φ on K).* Let μ_1 ∈ K. With F_0, Q_0 and Q_1 as in the paper, Q_0 is strictly increasing with values in I and F_0∘Q_0 = id.
So T := Q_1∘F_0 is a nondecreasing map I → Ī with T∘Q_0 = Q_1 and T_#ν_I = μ_1. Let Q_s = (1−s)Q_0 + sQ_1, μ_s = (Q_s)_#(m_1|_{(0,m)}) and
φ(s) = Φ(μ_s). As in the paper, φ is convex on [0,1]: for u > v, Q_s(u) − Q_s(v) is nonnegative and affine in s, r ↦ −r^{1−β}/(2(1−β)) is convex
on [0,∞), and −G is convex. So φ(1) − φ(0) ≥ (φ(s)−φ(0))/s for s ∈ (0,1].

As s ↓ 0 these difference quotients decrease. Their integrands D_s(u,v) and E_s(u) decrease to D_0(u,v) = −½|Δ_0|^{−β}(g(u)−g(v))sign(Δ_0) and
E_0(u) = −(W^e(Q_0(u)) − c′)g(u), where Δ_0 = Q_0(u)−Q_0(v) ≠ 0 for u ≠ v and g = Q_1 − Q_0 = (T−id)∘Q_0. They are bounded above by their values
at s = 1, which are bounded functions. By monotone convergence for decreasing families bounded above by an integrable function,
φ(1) − φ(0) ≥ ∬D_0 + ∫E_0 ∈ [−∞,∞).
Here ∫E_0 is finite, because W^e − c′ ∈ L¹(ν_I) (Step 1′) and |g| ≤ |I|. Since T is nondecreasing, sign(Δ_0)(g(u)−g(v)) = |ΔT| − |Δ_0|, where
ΔT = T(Q_0u) − T(Q_0v). The image of du dv under (Q_0,Q_0) is ν_I⊗ν_I, and the diagonal is null since ν_I is atomless. Hence
φ(1) − φ(0) ≥ 𝒟(T) := −½A(T) + ½B_I − ∫_I(W^e − c′)(T − id)dν,
where A(T) = ∬_{I×I}|t−τ|^{−β}|T(t)−T(τ)|dνdν ∈ [0,∞] and B_I = ∬_{I×I}|t−τ|^{1−β}dνdν < ∞.

*Approximation.* Extend T to ℝ by T(a+) on (−∞,a] and T(b−) on [b,∞), and put T_n(x) = n∫_x^{x+1/n}T(y)dy. Each T_n is nondecreasing and
Lipschitz, with values in Ī, so g_n := T_n − id is Lipschitz on [a,b]. Also T_n(x) → T(x+), so T_n → T at every continuity point of T, hence
ν_I-a.e. (T has countably many discontinuities, and ν_I is atomless). By Fatou, A(T) ≤ liminf A(T_n). By dominated convergence (bound
|W^e − c′|·|I|), ∫(W^e−c′)(T_n−id)dν → ∫(W^e−c′)(T−id)dν. Therefore
𝒟(T) ≥ limsup_n 𝒟(T_n).
Since T_n is nondecreasing and Lipschitz, k(t−τ)(g_n(t)−g_n(τ)) = |t−τ|^{−β}|T_n(t)−T_n(τ)| − |t−τ|^{1−β} is absolutely integrable, and
𝒟(T_n) = −½∬_{I×I}k(t−τ)(g_n(t)−g_n(τ))dνdν − ∫_I(W^e − C_I − c)g_n dν = −[Γ_Ω(g_n) − c∫_Ω g_n dν] = 0,
by Definition 2.4 (W^Ω = W^e − C_I on I, and ν({b}) = 0) and Proposition 2.5. Hence 𝒟(T) ≥ 0 and Φ(μ_1) ≥ Φ(ν_I).
(Fatou's lemma enters 𝒟 with a minus sign. This is the favourable direction: it bounds 𝒟(T) from *below*, which is all that minimality needs.)

*Step 5* (Frostman inequality) is unchanged: compare with μ_1 = mδ_x along the linear interpolation. All energies are finite, and
d/dt Φ((1−t)ν_I + tmδ_x)|_{t=0} = ∫_IV_0dν − mV_0(x). This gives V_0 ≤ V̄ on Ī, with equality ν_I-a.e., hence on supp ν_I ⊇ I∩S (V_0 is
continuous). Finally, V − V_0 is constant on Ī. ∎

**Theorem 5.2 (Theorem AC and Corollary AC′ without (H1)) [proved].** Let J ⊂ S be an open interval. Then J contains no atom. Moreover W_ν = c
Lebesgue-a.e. on J, ν is σ-harmonic on J, and ν|_J = ρdt with ρ continuous and positive on J, given by the Poisson formula (eq:Poisson) on every
bounded open I with Ī ⊂ J.

*Proof.* J ⊂ int S, so it contains no atom (Corollary 3.3(b)). Let I = (a′,b′) with [a′,b′] ⊂ J and admissible endpoints. They are not atoms,
since J has none. ν(I) > 0 because I ⊂ S, and Theorem 5.1 gives V = max_{Ī}V on I∩S = I. So V is constant on I. Exhausting J by such I (admissible
points are dense) shows that V is constant on J, and W_ν = V′ + c = c a.e. on J. The rest is the paper's proof of Theorem AC, which uses
`lem:derivative`(b) and `lem:weyl` only: for φ ∈ C_c^∞(J), ∫Lφdν = −∫W_νφ′dt = −c∫φ′dt = 0. Positivity: given x ∈ J, choose I ∋ x as above with
J∖Ī ≠ ∅. Then ν(J∖Ī) > 0, and P_I(x,·) > 0 on ℝ∖Ī. ∎

**Second proof of Theorem 5.2, without Theorem 5.1 [proved].** Let J ⊂ S be an open interval. No point of J is an endpoint of a component of
ℝ∖S, the atoms are countable, and Lebesgue-a.e. point is admissible (`lem:derivative`(b)). So Theorem 4.3 gives W_ν = c Lebesgue-a.e. on J. Then
∫Lφdν = −∫W_νφ′dt = 0 for φ ∈ C_c^∞(J), and `lem:weyl` gives ν|_J = ρdt with ρ continuous; in particular J contains no atom. Positivity is as
above. ∎

The two proofs are independent: the first uses the transport argument of Theorem 5.1, the second the one-sided comparison of Theorem 4.3. Both
rest on Proposition 2.5. In the same way, Theorem 4.3 and Proposition M give Corollary 6.1 directly: if S = ℝ, then W_ν = c Lebesgue-a.e. on ℝ.

## 6. Consequences without (H1)

**Corollary 6.1 (prob:full) [proved].** If supp ν = ℝ, then ν = b m₁ for some b > 0. Consequently, by Theorem A, every reflectionless product
measure m_{d−1}⊗ν on ℝ^d with full support is a multiple of m_d.

*Proof.* Theorem 5.2 with J = ℝ gives W_ν = c Lebesgue-a.e. on ℝ. The first statement of Proposition M (two-pass), which assumes only local finiteness
and restricted growth, gives ν = b m₁. b > 0 since ν ≠ 0. ∎

**Lemma 6.3 (defect of the half-line Martin kernels) [proved].** Let a, b ≥ 0 and ν = (a t_+^{σ−1} + b t_+^σ)dt. Then ν has restricted growth, and
ℓ_ν(g) = a²Θ g(0) for every g ∈ Lip₀(ℝ) with ∫g dν = 0, where Θ = π cot(πβ/2) B(β/2, 1−β) > 0 is the constant of Proposition G. In particular, ν is
k-reflectionless iff a = 0.

*Proof.* Write λ = σ − 1 and ρ(t) = a t^λ + b t^σ for t > 0. Restricted growth holds since λ > −1 and σ − 1 − β < −1.
*The field is constant on (0,∞).* Every t > 0 is admissible, since ρ is bounded near t. For the t^λ part, ∫k(t−τ)τ^λdτ = 0 absolutely
(Proposition G(i)), so its renormalized field equals −∫_{τ>1}k(−τ)τ^λdτ, a constant. For the t^σ part, the field is constant on (0,∞) by
`lem:powerfield` (it is the k-reflectionless measure of Theorem I). Let g be as in the statement, with supp g ⊂ (−R+1, R−1) and J = (−R,R). By
`lem:field`(a), W^{(J)} = W_ν + C_J is constant, say C″, on (0, R−1).
*Truncation.* For t ∈ (0, R−1) and 0 < ε < 1, the set {|t−τ| < ε} lies in J. So W^{(J)}_ε(t) = C″ − E_ε(t), where
E_ε(t) = ∫_{|t−τ|<ε}k(t−τ)dν(τ) converges absolutely, by local integrability of k and of ρ. By `lem:truncated` and ∫gdν = 0,
ℓ_ν(g) = −lim_{ε→0}∫g(C″ − E_ε)dν = lim_{ε→0}∫_0^∞ g(t)E_ε(t)ρ(t)dt.
*Scaling.* E_ε = aE^1_ε + bE^2_ε, with E^1_ε(εx) = ε^{1−β+λ}e_1(x) and E^2_ε(εx) = ε^{1−β+σ}e_2(x), where
e_1(x) = ∫_{y>0,|x−y|<1}k(x−y)y^λdy and e_2(x) = ∫_{y>0,|x−y|<1}k(x−y)y^σdy. Substitute t = εx, use 2 − β + 2λ = 0 (so 2 − β + λ + σ = 1 and
2 − β + 2σ = 2):
∫_0^∞ gE_ερ dt = a²∫g(εx)e_1(x)x^λdx + abε∫g(εx)[e_1(x)x^σ + e_2(x)x^λ]dx + b²ε²∫g(εx)e_2(x)x^σdx.
*Bounds.* Proposition G's proof gives 0 < e_1(x) ≤ C min(1, x^{λ−1}). For e_2: if 0 < x < 2, then |e_2(x)| ≤ 3^σ∫_{|x−y|<1}|x−y|^{−β}dy ≤ 2·3^σ/(1−β).
If x ≥ 2, then e_2(x) = ∫_0^1v^{−β}[(x−v)^σ − (x+v)^σ]dv, and the mean value theorem gives |(x−v)^σ − (x+v)^σ| ≤ 2vσ(x/2)^{σ−1}, so
|e_2(x)| ≤ C x^{σ−1}. Hence:
- e_1x^λ is integrable on (0,∞) (Proposition G), and g(εx) → g(0) boundedly. By dominated convergence, the first term tends to a²Θg(0).
- |e_1|x^σ ≤ C min(x^σ, x^{β−2}) and |e_2|x^λ ≤ C min(x^λ, x^{β−2}) are integrable on (0,∞), since λ > −1 and β − 2 < −1. So the second term is O(ε).
- g(εx) = 0 for x ≥ R/ε, and ∫_0^{R/ε}|e_2|x^σdx ≤ C + C∫_1^{R/ε}x^{β−1}dx ≤ C + C(R/ε)^β/β. So the third term is O(ε^{2−β}).
Hence ℓ_ν(g) = a²Θg(0). If a > 0, take g = φ − (∫φdν/∫ψdν)ψ, with φ, ψ ∈ Lip₀, φ(0) = 1, ψ ≥ 0, supp ψ ⊂ (1,2) and ψ ≢ 0. Then ∫ψdν > 0, ∫gdν = 0
and ℓ_ν(g) = a²Θ ≠ 0. ∎

**Corollary 6.2 (half-lines) [proved].** (a) Let ν ≠ 0 be k-reflectionless with ν((−∞,0)) = 0 and σ-harmonic on (0,∞). Then ν = b t_+^σdt with
b > 0. (b) If supp ν = [0,∞), then ν = b t_+^σdt. This is Corollary V″ without (H1). In ℝ^d it gives the same conclusion as Corollary V″ for
reflectionless product measures whose support is a closed half-space.

*Proof.* (a) Theorem U (two-pass; no (H1)) gives ν = (a t_+^{σ−1} + b t_+^σ)dt, and Lemma 6.3 gives a = 0. (b) (0,∞) ⊂ S, so Theorem 5.2 gives
σ-harmonicity on (0,∞); apply (a). ∎

**Corollary 6.4 (supports without isolated points; Corollaries W′ and perfect without (H1)) [proved].** If ν is non-atomic, or more generally if S has
no isolated points, then ν is b m₁, b(t−p)_+^σdt or b(p−t)_+^σdt for some b > 0 and p ∈ ℝ.

*Proof.* By Theorem 3.1, atoms are isolated points of S, so ν is non-atomic in both cases. By Theorem 4.1(iii), S has no bounded gap, so S is a
closed interval. If S is bounded, ν is finite, hence a single atom (Theorem F), which is impossible. So S = ℝ, S = [p,∞) or S = (−∞,p]. Apply
Corollary 6.1, Corollary 6.2(b) (after translation), or Corollary 6.2(b) for ν̌ (Lemma 1.2). ∎

**Corollary 6.5 (structure; Theorem R(a) and Corollary structure without (H1)) [proved].**
(a) Let O be a component of ℝ∖Ā. Then O∩S is empty or a nondegenerate interval Λ, relatively closed in O. ν|_O is absolutely continuous, with a
density that is continuous and positive on int Λ.
(b) A′ is closed, A′ ⊂ S∖int S, and A′ contains no atom.
(c) ν = Σ_{a∈A}ν({a})δ_a + ρ1_{int S}dt + ν|_{A′}, with ρ continuous and positive on int S, and ν σ-harmonic on int S. ν|_{A′} has no atoms, it
carries the singular continuous part of ν, and it vanishes if A′ is countable.
(d) Every atom is the common endpoint of two components of ℝ∖S. Every bounded component of ℝ∖S has an isolated atom at one of its endpoints.

*Proof.* The proofs of Theorem R(a) and of Corollary structure in the paper use exactly Theorem T(iii), Theorem AC, Theorem IP, Corollary AC′ and the
fact that an isolated point of S is an atom. Replace them by Theorem 4.1(iii), Theorem 5.2, Theorem 3.1 and Corollary 3.3(b); the proofs go through
word for word. (Theorem R(a) is two-pass; Corollary structure is one-pass (†) in the paper. I re-read both proofs, which are short.) ∎

**Remark 6.6 (the gap next to an atom) [proved].** Remark gapbound holds without (H1), with the same constants: w ≤ K(N_0 + C_1)g^β when an atom of
weight w at 0 is followed by a gap (0,g) with g ≤ ⅛. Here N_0 < ∞ by Corollary 3.3(a). *Proof:* for every admissible r ∈ (g,¼], Lemma 3.2 applies
with an admissible a ∈ (0,g) (gap points are admissible by `lem:gap`), because (a,r) is a neighbourhood of g ∈ S, so ν((a,r]) > 0. Then follow
`lem:average` with s = g, as in the paper. ∎

## 7. Is (H1) automatic? Reduction to the accumulation set A′

For a Borel set B put E(B) = ∬_{B×B}|k(t−τ)|dν(t)dν(τ) ∈ [0,∞]; the diagonal contributes nothing, since k(0) = 0. (H1) says E(I) < ∞ for bounded I.

**Lemma 7.2 (scale-invariant Harnack inequality) [proved].** Let ν be σ-harmonic on an open interval O, with continuous density ρ (`lem:weyl`).
Let I = (c′,d′) be bounded with Ī ⊂ O, let θ ∈ (0,½], and let x, x′ ∈ [c′+θ|I|, d′−θ|I|]. Then ρ(x) ≤ C_H(θ)ρ(x′), with
C_H(θ) = (2θ)^{−σ}(1 + θ^{−1}).

*Proof.* By eq:Poisson, ρ(x) = ∫_{ℝ∖Ī}P_I(x,y)dν(y), with P_I(x,y) = c_β((x−c′)(d′−x))^σ((y−c′)(y−d′))^{−σ}|x−y|^{−1} ≥ 0. For y ∉ Ī,
P_I(x,y)/P_I(x′,y) = [(x−c′)(d′−x)/((x′−c′)(d′−x′))]^σ·|x′−y|/|x−y|. The numerator is at most |I|²/4, and the denominator is at least
θ(1−θ)|I|² ≥ θ|I|²/2, so the first factor is at most (2θ)^{−σ}. Since |x−y| ≥ θ|I| and |x′−y| ≤ |I| + |x−y|, the second factor is at most 1 + θ^{−1}.
Integrate P_I(x,y) ≤ C_H(θ)P_I(x′,y) against ν ≥ 0. ∎

**Lemma 7.3 (finite energy at a one-sided endpoint) [proved].** Let ν be k-reflectionless and b ∈ S with ν({b}) = 0. Suppose there are η, δ > 0
with ν((b−η,b)) = 0 and (b,b+δ) ⊂ S. Then E((b−η, b+δ/4]) < ∞. The mirror statement holds.

*Proof.* By Theorem 4.1(i), b is admissible: N := ∫_{(b,b+δ)}(τ−b)^{−β}dν(τ) < ∞. By Theorem 5.2, ν|_{(b,b+δ)} = ρdt, with ρ continuous and
positive, and ν is σ-harmonic on (b,b+δ). Put δ′ = δ/4, I_j = (b + 2^{−j−1}δ′, b + 2^{−j}δ′] and m_j = ν(I_j) for j ≥ 0. Then
(b, b+δ′] = ∪_jI_j, and since (τ−b)^{−β} ≥ (2^{−j}δ′)^{−β} on I_j,
Σ_j(2^{−j}δ′)^{−β}m_j ≤ N.   (7.1)
Since ν vanishes on (b−η, b], E((b−η,b+δ′]) = Σ_{j,j′}∬_{I_j×I_{j′}}|k|dνdν (Tonelli). Let M = ν((b,b+δ′]).
- *Separated pairs, j′ ≥ j+2.* For t ∈ I_j and τ ∈ I_{j′}, t − τ > 2^{−j−1}δ′ − 2^{−j−2}δ′ = 2^{−j−2}δ′. So the pair (j,j′) contributes at most
  4^β(2^{−j}δ′)^{−β}m_jm_{j′}. Summed over j′ and j, with the symmetric pairs: at most 2·4^βMN.
- *Neighbouring pairs, |j−j′| ≤ 1.* Let D_j = I_j ∪ I_{j+1} = (b + 2^{−j−2}δ′, b + 2^{−j}δ′], and Ĩ_j = (b + 2^{−j−3}δ′, b + 2^{−j+1}δ′). The closure
  of Ĩ_j lies in (b, b+δ), |Ĩ_j| = (15/8)2^{−j}δ′, and every point of D_j has distance at least 2^{−j−3}δ′ = |Ĩ_j|/15 from ℝ∖Ĩ_j. Lemma 7.2 with
  θ = 1/15 gives sup_{D_j}ρ ≤ C_H inf_{D_j}ρ ≤ C_H m_j/|I_j| = 2C_H m_j(2^{−j}δ′)^{−1}. With ℓ_j = |D_j| = ¾·2^{−j}δ′ and
  ∬_{D_j×D_j}|t−τ|^{−β}dtdτ = 2ℓ_j^{2−β}/((1−β)(2−β)), we get ∬_{D_j×D_j}|k|dνdν ≤ C m_j²(2^{−j}δ′)^{−β}, with C depending only on β.
  Every neighbouring pair (j,j′) lies in D_{min(j,j′)}×D_{min(j,j′)}, and each D_j×D_j is used for at most three pairs. By m_j ≤ M and (7.1), the
  neighbouring pairs contribute at most 3CMN.
So E((b−η, b+δ′]) ≤ (2·4^β + 3C)MN < ∞. ∎

**Proposition 7.1 (finite energy away from A′) [proved].** Let ν be k-reflectionless. Then E(K) < ∞ for every compact K ⊂ ℝ∖A′. Consequently,
(H1) holds iff every point of A′ has a neighbourhood of finite energy. In particular, (H1) holds if A′ = ∅, that is, if every bounded set
contains only finitely many atoms.

*Proof.* *Local step.* Every x ∉ A′ has an open neighbourhood U_x with E(U_x) < ∞.
- If x ∉ S, take U_x ⊂ ℝ∖S; then E(U_x) = 0.
- If x ∈ A, Theorem 3.1 gives U_x = (x−ε,x+ε) with ν|_{U_x} = ν({x})δ_x; then E(U_x) = ν({x})²|k(0)| = 0.
- If x ∈ int S, take U_x = (x−r,x+r) with [x−2r,x+2r] ⊂ int S. By Theorem 5.2, ν|_{U_x} = ρdt with ρ ≤ ‖ρ‖_{L^∞(U_x)} < ∞ (ρ is continuous on
  the closure), and E(U_x) ≤ ‖ρ‖²_∞∬_{U_x²}|t−τ|^{−β}dtdτ < ∞.
- Otherwise x ∈ S∖(Ā ∪ int S). Let O be the component of ℝ∖Ā containing x, and Λ = O∩S, a nondegenerate interval, relatively closed in O
  (Corollary 6.5(a)). Since x ∉ int S and int Λ ⊂ int S, x is an endpoint of Λ lying in O. Say Λ lies to the right of x (otherwise use ν̌, Lemma
  1.2). Then (x−η, x) ⊂ O∖Λ ⊂ ℝ∖S for some η > 0, (x, x+δ) ⊂ int Λ for some δ > 0, and ν({x}) = 0 since x ∉ A. Lemma 7.3 gives
  E((x−η, x+δ/4]) < ∞, and we take U_x = (x−η, x+δ/4).
*Globalization.* Cover the compact K by finitely many U_{x_1}, …, U_{x_n}, and let λ > 0 be a Lebesgue number of this cover. If t, τ ∈ K and
|t−τ| < λ, then t and τ lie in a common U_{x_i}. Hence E(K) ≤ Σ_iE(U_{x_i}) + λ^{−β}ν(K)² < ∞ (Tonelli). ∎

So, after this pass, **(H1) can fail only at the accumulation set A′ of atoms, and the smallest missing lemma for Target 2 is:**

> **Lemma H1-loc (missing).** Let ν be k-reflectionless and x ∈ A′. Then E((x−r,x+r)) < ∞ for some r > 0.

Near a point x ∈ A′ the energy is built from three parts. The first is the pair interactions Σ_{i≠j}w_iw_j|p_i−p_j|^{−β} of the atoms accumulating
at x. The second is the interactions of the atoms with the absolutely continuous pieces in the gaps between them; these are finite piece by piece
(Lemma 7.3 and Theorem 3.1), but there are infinitely many pieces. The third is the energy of ν|_{A′}. The self-similar measures ν_{λ,κ} of Theorem L
(A′ = {0}) satisfy (H1) iff κ > β/2, and the reflectionless ones have κ > 1 + β/2 (Theorem Q). Corollary 7.9 below shows that no
self-similar cluster, one-sided or two-sided, violates (H1); §9 tests symmetric clusters of this type numerically. For general clusters, no
argument of this pass controls the first part from the reflectionless condition: the window identity at a window containing infinitely many
atoms involves exactly the quantity whose finiteness is in question. **[failed]** I did not find a proof or a counterexample.

**Corollary 7.4 (prob:H1-type candidates) [proved].** Let ν be k-reflectionless and t_0 ∉ A′. Then ν has no density comparable to
|t−t_0|^{−α}, 1 − β/2 ≤ α < 1, on a one-sided neighbourhood of t_0, and no singular continuous part near t_0. In particular, both candidates of
the task are excluded: an atom with such a density next to it (also by Theorem 3.1), and a full support other than b m₁ (also by Corollary 6.1).

*Proof.* Such a density has infinite energy on every neighbourhood of t_0: ∬_{(t_0,t_0+r)²}|t−τ|^{−β}(t−t_0)^{−α}(τ−t_0)^{−α}dtdτ = ∞ when
2 − 2α − β ≤ 0, by the scaling computation of Remark G(a). This contradicts Proposition 7.1. The singular continuous part is carried by A′
(Corollary 6.5(c)). ∎

**Corollary 7.5 (Theorem S without (H1) when A′ ⊂ {0}) [proved, citing two-pass results].** Let ν ≠ 0 be λ-self-similar of exponent κ on
[0,∞) and k-reflectionless, and suppose that the atoms of ν accumulate at no point of (0,∞), for instance because [1,λ) contains finitely many
atoms. Then κ ≥ 1 + β/2, and κ = 1 + β/2 only for ν = c t_+^{β/2}dt.

*Proof.* If κ < β, this is Theorem S (two-pass, C6), which does not assume (H1) in that range. If κ ≥ β, then κ > β/2. As recorded with Theorem S
(`lem:selfsim`(b), part of C6), (H1) is then equivalent to E([1,λ²)) < ∞. By hypothesis A′ ⊂ {0}, so [1,λ²] is a compact subset of ℝ∖A′, and
Proposition 7.1 gives E([1,λ²]) < ∞. Theorem S applies. ∎

This removes the restriction noted after Theorem S in the paper, on "densities comparable to |t−t_0|^{−γ} near a point t_0", for this class.

**Corollary 7.6 (locally finite atoms) [proved; the consequences inherit the status of the cited results].** Let ν be k-reflectionless, and suppose
every bounded set contains finitely many atoms (A′ = ∅). Then ν satisfies (H1), so every result of the paper stated under (H1) applies to ν. This
holds in particular when supp ν = [0,∞)∖(G_1∪…∪G_n) with finitely many bounded open intervals G_i. Then the isolated points of S are the
degenerate components, finitely many, and they are the only atoms (Theorem 3.1). So Corollary I.4 of the sixth pass (Theorems X, AH(a), Z(i) and
Corollary Y under (H1) alone; one-pass (†), via Theorem X′) holds for these supports without (H1).

*Proof.* A compact interval is a compact subset of ℝ∖A′ = ℝ, so Proposition 7.1 gives (H1). For the supports above, a nondegenerate component
contains no isolated point of S, and every atom is an isolated point of S. ∎

**Remark 7.7 (`lem:dirichlet` and Corollary T′ without (H1)) [proved, for the step that used (H1); the rest keeps its one-pass (†) status].** In
`lem:dirichlet`, (H1) is used once: the finite measure ν_0 = (ρ − h)1_O dt ≤ ν|_O must satisfy (H1), so that `lem:pointwise` and Theorem F
give ν_0 = 0. In its setting Ō ∩ A′ = ∅. Indeed, U ∩ Ā = ∅, because ν|_U = ρdt has no atoms and U is open. An endpoint of O outside U is a gap
endpoint, which is not an atom (`lem:edge`), has no atoms on its gap side, and has no atoms in O ⊂ U on the other side. So Proposition 7.1 gives
E_{ν_0}(ℝ) = E_{ν_0}(O) ≤ E_ν(Ō) < ∞, and the proof goes through without (H1). The paper deduces Corollary T′ from Theorem T(iii), Theorem AC and
`lem:dirichlet`(c). The first two are now available without (H1) (Theorems 4.1 and 5.2), so Corollary T′ holds without (H1) as well. Its
conclusion: at a non-atom endpoint b of a gap such that some (b,b+δ) contains no atom, W_ν is continuous near b and W_ν(b) = c.

### 7.1 Self-similar clusters cannot violate (H1)

**Proposition 7.8 (slow growth on both sides) [proved].** Let ν be k-reflectionless with ν([−R,R]) = o(R^{β/2}) as R → ∞. Then ν is a single
atom. No (H1) is assumed. This contains Theorem F (finite measures), and it is a two-sided analogue of Theorem K under a stronger growth condition
(Theorem K, for supports in a half-line, needs only ∫_{[1,∞)}τ^{−β}dν < ∞).

*Proof.* Put N(r) = ν([−r,r]) and T(R) = ∫_{|t|>R}|t|^{−β}dν(t). The function η(r) = sup_{r′≥r}N(r′)r′^{−β/2} is finite for r ≥ 1 and decreases
to 0. Splitting {|t| > R} into the shells 2^jR < |t| ≤ 2^{j+1}R, j ≥ 0,
T(R) ≤ Σ_j(2^jR)^{−β}N(2^{j+1}R) ≤ η(R)R^{−β/2}Σ_j2^{−jβ}2^{(j+1)β/2} = C_βη(R)R^{−β/2}.
In particular ∫(1+|τ|)^{−β}dν < ∞, so `lem:Qmoment` (part of the proof of Theorem K, two-pass) applies: Q_ν(g) = ∬k(t−τ)[g(τ)−g(t)]dν(t)dν(τ)
converges absolutely for g ∈ Lip_c, and there is Λ ∈ ℝ with Q_ν(g) = Λ∫g dν for every g ∈ Lip_c.

It suffices to show that ν((0,∞)) = 0 or ν((−∞,0)) = 0. Translations preserve k-reflectionlessness and the growth hypothesis, so then, for every
p, ν((p,∞)) = 0 or ν((−∞,p)) = 0, and supp ν is a single point. Suppose instead that both are positive.

Fix S > 0 and R ≥ 2S. Let ψ_R(t) = min(t,S) on [0,R], ψ_R(t) = S(2 − t/R) on [R,2R], and ψ_R = 0 on [2R,∞). Then ψ_R is 1-Lipschitz on [0,∞)
with ψ_R(0) = 0. It is nondecreasing on [0,R], and (S/R)-Lipschitz on [R/2,∞), where it equals S on [R/2,R]. Also ψ_R increases with R. Let
g_+ = ψ_R on (0,∞) and g_+ = 0 on (−∞,0], and g_−(t) = g_+(−t); both lie in Lip_c. Let ν⁺ = ν|_{(0,∞)} and let ν̌⁻ be the reflection of ν|_{(−∞,0)}.
For a measure μ on (0,∞) put A(μ) = ∬k(t−τ)[ψ_R(τ)−ψ_R(t)]dμ(t)dμ(τ).

Split Q_ν(g_+) according to the signs of t and τ, which is legitimate by absolute convergence. Pairs with t, τ ≤ 0 contribute 0. Pairs with
t > 0 ≥ τ contribute −∬(t+|τ|)^{−β}ψ_R(t), since k(t−τ) = (t+|τ|)^{−β}. Pairs with τ > 0 ≥ t contribute the same amount. Hence
A(ν⁺) − 2C_R = Λ∫ψ_Rdν⁺,  where C_R = ∬_{t>0≥τ}(t+|τ|)^{−β}ψ_R(t)dν(t)dν(τ) ≥ 0.   (7.2)
The same computation for g_−, with the substitution t ↦ −t, gives Q_ν(g_−) = −A(ν̌⁻) + 2C′_R = Λ∫ψ_Rdν̌⁻, that is,
A(ν̌⁻) − 2C′_R = −Λ∫ψ_Rdν̌⁻,  where C′_R = ∬_{t<0≤τ}(|t|+τ)^{−β}ψ_R(|t|)dν(t)dν(τ) ≥ 0.   (7.3)

*Bound on A(μ)* for μ ∈ {ν⁺, ν̌⁻}, so that μ((0,r]) ≤ N(r) and ∫_{(R,∞)}t^{−β}dμ ≤ T(R). Write A(μ) = A_1 + A_2, where A_1 is the integral over
(0,R]². There ψ_R is nondecreasing and k(t−τ) has the sign of t−τ, so the integrand of A_1 is ≤ 0. The integrand of A_2 is symmetric, so
|A_2| ≤ 2∬_{t>R}|t−τ|^{−β}|ψ_R(t)−ψ_R(τ)|dμ(τ)dμ(t). Let t > R.
(i) τ ≤ R/2. Then t−τ ≥ t/2 and |ψ_R(t)−ψ_R(τ)| ≤ S. Contribution: at most 2^βS N(R/2)T(R).
(ii) τ > R/2 and |t−τ| ≤ R. The integrand is at most (S/R)|t−τ|^{1−β} ≤ SR^{−β}. It vanishes unless min(t,τ) < 2R, so t, τ < 3R. Contribution:
at most SR^{−β}N(3R)².
(iii) τ > R/2 and |t−τ| > R. The integrand is at most S|t−τ|^{−β}, and it vanishes unless u = min(t,τ) < 2R. Let v = max(t,τ). Then v > R and
v − u > R > u/2, so |t−τ| = v−u > v/3. Contribution, over both assignments of (u,v) to (t,τ): at most 2·3^βS N(2R)T(R).
Hence |A_2| ≤ C_0Sε(R), with ε(R) = N(2R)T(R) + R^{−β}N(3R)² and C_0 = 2(2^β + 2·3^β + 1). By the bound on T, ε(R) ≤ C′_βη(R)² → 0.

*Conclusion.* From (7.2), A_1 ≤ 0 and C_R ≥ 0: Λ∫ψ_Rdν⁺ + 2C_R ≤ C_0Sε(R). From (7.3): −Λ∫ψ_Rdν̌⁻ + 2C′_R ≤ C_0Sε(R). Fix R_0 ≥ 2S with
ν((0,R_0]) > 0 and ν([−R_0,0)) > 0. For R ≥ R_0 we have ψ_R ≥ ψ_{R_0}, so ∫ψ_Rdν⁺ ≥ a, ∫ψ_Rdν̌⁻ ≥ a′, and C_R ≥ c_1, where
a = ∫ψ_{R_0}dν⁺, a′ = ∫ψ_{R_0}dν̌⁻ and c_1 = ∬_{0<t≤R_0, −R_0≤τ<0}(t+|τ|)^{−β}min(t,S)dν(t)dν(τ) are positive (positive integrands on sets of positive
measure). If Λ > 0, then Λa ≤ C_0Sε(R) → 0, which is impossible. If Λ < 0, then |Λ|a′ ≤ C_0Sε(R) → 0, which is impossible. So Λ = 0, and then
2c_1 ≤ C_0Sε(R) → 0, a contradiction. ∎

**Corollary 7.9 (self-similar clusters) [proved].** Let λ > 1, and let ν be k-reflectionless, not a multiple of δ_0, with ν(λB) = λ^κν(B) for
all Borel sets B. Then κ > β/2. If, moreover, the atoms of ν accumulate at no point other than 0 (A′ ⊂ {0}; for instance, finitely many atoms in
{1 ≤ |t| < λ}), then ν satisfies (H1). There is no symmetry assumption.

*Proof.* Let N(r) = ν([−r,r]). If κ < 0, then N(1) ≥ N(λ^{−j}) = λ^{−jκ}N(1) for all j ≥ 0 forces N(1) = 0, and by scaling ν = 0. If κ = 0, then
N(λ^{−j}) = N(1) for all j, so ν({0}) = N(1) and ν({0 < |t| ≤ 1}) = 0, and by scaling ν is a multiple of δ_0. So κ > 0. Then ν({0}) = 0, N(1) > 0, and N(λ^j) = λ^{jκ}N(1)
for j ∈ ℤ, so λ^{−κ}N(1)r^κ ≤ N(r) ≤ λ^κN(1)r^κ for r > 0.
- κ < β/2. Then N(r) = o(r^{β/2}), and Proposition 7.8 makes ν a single atom cδ_p. The scaling forces p = 0, which is excluded.
- κ = β/2. Since κ < β, `lem:Qmoment` applies. Substituting t = λt′, τ = λτ′ gives Q_ν(g(·/λ)) = λ^{2κ−β}Q_ν(g) and ∫g(·/λ)dν = λ^κ∫g dν.
  Since κ ≠ β, Λ = 0. If ν((0,∞)) = 0 or ν((−∞,0)) = 0, then ν (or ν̌) lives on a half-line, and Theorem S in the case κ < β excludes it
  (two-pass, no (H1); via Theorem K). Otherwise a⁺ = ν([1,λ)) and a⁻ = ν((−λ,−1]) are positive, because ν([λ^j,λ^{j+1})) = λ^{jκ}a⁺ and ν ≠ 0 on
  (0,∞), and similarly on (−∞,0). By the proof of Proposition 7.8, (7.2) with Λ = 0 and A_1 ≤ 0 gives 2C_R ≤ C_0Sε(R), and here ε(R) is bounded,
  since N(r) ≤ Cr^{β/2} and T(R) ≤ CR^{−β/2} by the shell bound. As R → ∞, C_R increases to
  C_∞ = ∬_{t>0≥τ}(t+|τ|)^{−β}min(t,S)dν(t)dν(τ), by monotone convergence. For every j with λ^j ≥ S, the pairs t ∈ [λ^j,λ^{j+1}),
  −τ ∈ [λ^j,λ^{j+1}) contribute at least S(2λ^{j+1})^{−β}λ^{2jκ}a⁺a⁻ = S(2λ)^{−β}a⁺a⁻, since 2κ = β. So C_∞ = ∞, a contradiction.
- Hence κ > β/2.
For (H1), let D_j = {λ^{j−1} ≤ |t| < λ^j} and K_j = {λ^{j−2} ≤ |t| ≤ λ^{j+1}} = λ^jK_0. The substitution t = λ^jt′ gives
E(K_j) = λ^{j(2κ−β)}E(K_0), and E(K_0) < ∞ by Proposition 7.1, since K_0 is a compact subset of ℝ∖A′. Since ν({0}) = 0, by Tonelli
E((−1,1)) = Σ_{j,j′≤0}∬_{D_j×D_{j′}}|k|dνdν. The pairs with |j−j′| ≤ 1 lie in K_j×K_j for j = max(j,j′), so they contribute at most
3Σ_{j≤0}E(K_j) < ∞, since 2κ > β. For j′ ≤ j−2, t ∈ D_j and τ ∈ D_{j′}, we have |t−τ| ≥ λ^{j−1}(1−λ^{−1}), so these pairs contribute at most
Σ_{j≤0}(λ^{j−1}(1−λ^{−1}))^{−β}ν(D_j)N(λ^{j−2}) ≤ CΣ_{j≤0}λ^{j(2κ−β)} < ∞. The pairs with j ≤ j′−2 are symmetric. So E((−1,1)) < ∞, and by
scaling E((−λ^m,λ^m)) = λ^{m(2κ−β)}E((−1,1)) < ∞ for every m. ∎

So the self-similar candidates for a failure of (H1), which are the clusters of §9 and their asymmetric versions with any number of atoms per
scale period, are excluded rigorously. The numerical observation of §9 is now a theorem. Corollary 7.5 is the one-sided case.

**Proposition 7.10 (energy across a point) [proved].** Let ν be k-reflectionless and not a single atom, and let a < b be admissible,
Ω = (a,b]. For every p ∈ [a,b),
X_Ω(p) := ∬_{τ∈(a,p], t∈(p,b]}(t−τ)^{−β}dν(t)dν(τ) ≤ (c − W^Ω(b))·ν((p,b]),  with c − W^Ω(b) = c − W_ν(b) + ∫_{(a,b)}(b−τ)^{−β}dν(τ) < ∞.
In particular, for every x ∈ ℝ and r > 0, E((x−r,x+r)) = E((x−r,x]) + E((x,x+r)) + 2X with X < ∞. So (H1) can fail at x only through
one of the two one-sided energies, never through pairs straddling x. This is used nowhere else in this file.

*Proof.* For S > 0 let g = min(·−p, S) on (p,b] and g = 0 on (a,p]. Then g is Lipschitz on [a,b], 0 ≤ g ≤ S, and Proposition 2.5 gives
Γ_Ω(g) = c∫_Ωg dν. Split the first term of Γ_Ω(g), which converges absolutely, into the four blocks given by (a,p] and (p,b]. The block
(a,p]² gives 0. The block (p,b]² is ≥ 0, since g is nondecreasing there and k(t−τ) has the sign of t−τ. The two mixed blocks together give
C(S) = ∬_{τ∈(a,p], t∈(p,b]}(t−τ)^{−β}g(t)dν(t)dν(τ). For t ∈ Ω and τ ∉ Ω, κ(t,τ) ≥ κ(b,τ) (as in the proof of Theorem 4.3), so
W^Ω(t) ≥ W^Ω(b) on Ω, and ∫_ΩgW^Ωdν ≥ W^Ω(b)∫_Ωg dν. Hence C(S) ≤ (c − W^Ω(b))∫_Ωg dν ≤ (c − W^Ω(b))·S·ν((p,b]). As S ↓ 0, g/S increases
to 1 on (p,b], so C(S)/S ↑ X_Ω(p) by monotone convergence. The formula for W^Ω(b) is Definition 2.4 with κ(b,τ) + k(−τ)1_{|τ|>1} = k(b−τ) on Ω.
For the last statement, choose admissible a ≤ x−r and b ≥ x+r; the straddling part of E((x−r,x+r)) is at most X_{(a,b]}(x). ∎

For instance, let ν be λ-self-similar with ν((0,∞)) > 0 and ν((−∞,0)) > 0, and let a < 0 < b be admissible. For every j ≤ 0 with
λ^{j+1} ≤ min(|a|,b), the pairs t ∈ [λ^j,λ^{j+1}), −τ ∈ [λ^j,λ^{j+1}) contribute at least (2λ)^{−β}a⁺a⁻λ^{j(2κ−β)} to X_{(a,b]}(0), with a⁺, a⁻
as in the proof of Corollary 7.9. If κ ≤ β/2, these contributions are bounded below, so X_{(a,b]}(0) = ∞. Proposition 7.10 together with
Theorem S (the one-sided case) therefore gives a second proof of κ > β/2 in Corollary 7.9, without `lem:Qmoment`.

*Heuristic route to Lemma H1-loc [heuristic].* If (H1) fails at x ∈ A′, then the blow-ups ν(x + r·)/ν((x−r,x+r)) have, on average over the
scales r, growth of order at most R^{β/2}. If such blow-ups were k-reflectionless, a borderline form of Proposition 7.8 (growth O(R^{β/2}), as
in the case κ = β/2 of Corollary 7.9) would make them single atoms. Neither step is proved here. The first needs uniform control of the tails in
the reflectionless condition; the second needs the averaged growth to be upgraded to a bound at every scale.

## 8. Lemma NS (Target 1): what is proved, and what is missing

Let A″ ⊂ A′ be the set of points that are limits of atoms from the left *and* from the right.

**Lemma 8.1 [proved].** A′∖A″ is countable. Hence ν(A′) = ν(A″), with or without (H1).

*Proof.* Let x ∈ A′ not be a limit of atoms from the left. Then there is l_x < x with (l_x,x)∩A = ∅, hence (l_x,x)∩Ā = ∅: a point of Ā in the open
interval (l_x,x) would be a limit of atoms lying in (l_x,x). If x < x′ are two such points, then x ∉ (l_{x′},x′), because x ∈ Ā. So
(l_x,x)∩(l_{x′},x′) = ∅. The intervals (l_x,x) are pairwise disjoint and nonempty, so there are countably many such x. The same holds on the right.
A′ contains no atom (Corollary 6.5(b)), so ν vanishes on the countable set A′∖A″. ∎

**Lemma 8.2 [proved].** A″ is disjoint from int S, from A, and from every endpoint of a component of ℝ∖S. Every neighbourhood of a point of A″
contains infinitely many atoms on each side, each of them isolated in S (Theorem 3.1), and hence infinitely many gaps on each side.

*Proof.* A″ ⊂ A′, which misses int S and A (Corollary 6.5(b)). An endpoint of a gap has an atom-free open interval on one side. Every atom is the
common endpoint of two gaps (Corollary 6.5(d)). ∎

So **NS is equivalent to ν(A″) = 0** [proved], and by Corollary 6.5 NS is the only missing piece of the structure theorem
ν = Σ_{a∈A}ν({a})δ_a + ρ1_{int S}dt, now with or without (H1). The window identity holds for windows centred at points of A″, but it does not
separate ν|_{A″} from the atoms nearby.

*Observations [proved], valid without (H1).* V(x) = ∫_{x_0}^x(W_ν − c)dt is constant on every component of int S (Theorem 5.2). V is strictly concave
on every gap (`lem:gap`, which needs no (H1)). V has a strict local minimum at every atom: the first statement of `lem:cusp` needs only an
admissible atom and restricted growth, and its second statement needs W_ν(p) = c, which is Corollary 3.3(a). So near a point of A″, V
oscillates: strict minima at the atoms, concave arcs in the gaps.

*Heuristic [heuristic].* The candidate counterexample of the paper's discussion after NS is a Cantor-type compact set K, carrying a non-atomic part
of ν, with isolated atoms in its complementary intervals accumulating at every point of K. The window identity at a window (a,b] with a, b in
two gaps says that the mean of the formal field over the window is c. By Theorem 4.3, W_ν = c at every admissible point of K that is not a gap
endpoint, with no (H1); in particular Lebesgue-a.e. on K. Under (H1), also ν|_K-a.e. Meanwhile W_ν is strictly decreasing in each gap and equal to c
at each atom. Nothing in this pass excludes such a balance. A proof of NS would have to use the pairing with test functions whose support meets K
in a set of positive ν-measure, beyond the windows of §2.

**Smallest missing lemma for Target 1:** NS in the form ν(A″) = 0 (equivalently, ν(A′) = 0). **[failed]** No proof and no counterexample.

## 9. Numerics (evidence only) [numerical]

Script: `code_G/sym_cluster.py`; output: `code_G/sym_cluster_output.txt` (8.6 KB, double precision, nice 10, one thread, 3.7 s).

*Family.* ν = Σ_{j∈ℤ}λ^{jκ}Σ_iw_i(δ_{θ_iλ^j} + δ_{−θ_iλ^j}), with 1 = θ_0 < θ_1 < … < λ and w_0 = 1. Then A′ = {0}. By symmetry the normalized
field is odd, and W(λt) = λ^{κ−β}W(t) exactly. So W = 0 at all atoms iff W(θ_i) = 0 for every i. (H1) fails at 0 iff κ ≤ β/2. For κ > β/2,
(H1) holds, and then (by `lem:pointwise`) the measure is k-reflectionless iff W = 0 on the atoms. The question tested: is there a zero (κ, w) with
κ ≤ β/2? That would be an (H1)-violating candidate. (For κ ≤ β/2 the pointwise criterion is not available; the reflectionless property of such a
zero would still have to be proved. The question did not arise, and by Corollary 7.9 such a zero could not be k-reflectionless.)

*One atom per period (θ = 1).* The zero κ* of κ ↦ W(1) on the grid (0.01, 1+β−0.01):

| β | λ = 1.1 | 1.5 | 2 | 5 | 30 | 10³ | 10⁶ |
|---|---|---|---|---|---|---|---|
| 0.1 | 1.000100 | 1.001547 | 1.004177 | 1.017777 | none | none | none |
| 0.3 | 1.000519 | 1.006034 | 1.014815 | 1.056911 | 1.143520 | none | none |
| 0.5 | 1.001461 | 1.012862 | 1.028827 | 1.100515 | 1.247693 | 1.372426 | none |
| 0.8 | 1.004931 | 1.028954 | 1.057030 | 1.173575 | 1.414525 | 1.607288 | none |
| 0.95 | 1.008340 | 1.040317 | 1.074723 | 1.213276 | 1.502009 | 1.726880 | none |

"none" means no sign change on the grid (for large λ the zero, if any, is near 1+β, where the series converges slowly). In every case
min_{κ≤β/2}W(1) > 0 (for example 0.772 at β = 0.5, λ = 10⁶, and 0.520 at β = 0.95, λ = 10⁶). So in this family every zero found lies in
(1, 1+β), above β/2, and (H1) holds there; numerically κ* → 1 as λ ↓ 1. (The one-sided family of Theorem L has its zeros in (1+β/2, 1+β), by
Theorem Q.) The code's paired sum Σ[k(t−q) + k(t+q)] is exactly eq:field, because the compensators −k(∓q)1_{q>1} of a symmetric pair cancel.
So, by `lem:pointwise`, each zero found gives a symmetric k-reflectionless cluster [numerical]. The script's monotonicity flag is unreliable
(overflow at the ends of the grid), and uniqueness of κ* is not claimed.

*Two atoms per period.* Atoms ±λ^j (weight λ^{jκ}) and ±θλ^j (weight wλ^{jκ}), 1 < θ < λ. A two-dimensional Newton solve in `sym_cluster.py`
converged in none of the 45 cases, so `code_G/two_atom.py` (output `two_atom_output.txt`, 8.8 KB, 2.7 s) uses linearity instead. Write
W = f + wg, where f and g are the fields of the one-atom clusters through 1 and θ. Then W vanishes on all atoms iff D(κ) = f(1)g(θ) − f(θ)g(1) = 0
and w = −f(1)/g(1) > 0. Scan: β ∈ {0.3, 0.5, 0.8}, λ ∈ {2, 4, 20}, θ = λ^e for e ∈ {0.05, 0.25, 0.5, 0.75, 0.95}, 400 values of κ in
(0.005, 1+β−0.005), sign changes refined by Brent's method (residuals ≤ 10⁻⁹).
- Every zero with w > 0 has κ ∈ (1, 1+β). For θ = λ^{1/2} it is the one-atom cluster of ratio λ^{1/2} (w = θ^κ). Others occur for λ = 20,
  e ∈ {0.25, 0.75}: for instance κ = 1.1171 (β = 0.3) and κ = 1.2123 (β = 0.5).
- Every zero with κ ≤ β/2 has w < 0, so it is not a measure. Example: for θ = λ^{1/2}, κ = β/2 and w ≈ −1.1, an alternating-sign
  configuration.
- Caveats: zeros of even multiplicity are not detected, and near κ = 1+β the truncated sums overflow (NaN values, discarded).
So, in 45 two-atom families, no positive configuration with κ ≤ β/2 makes the field vanish on the atoms. Evidence only. Corollary 7.9 proves
this for every self-similar measure, with any number of atoms per period and without symmetry.

*Check of the algebra in Proposition 7.8.* `code_G/check_prop78.py` (output `check_prop78_output.txt`) tests 200 random finite atomic measures
on both sides of 0, with random β, S and R ≥ 2S. In every case the decompositions (7.2) and (7.3) hold to relative accuracy 10⁻⁹, A_1 ≤ 0, and
|A_2| ≤ C_0Sε(R); the largest ratio |A_2|/(C_0Sε(R)) was 0.033. These identities do not use the reflectionless property. Evidence only.

## 10. Ledger

| Claim | Statement (short) | Tag | Uses |
|---|---|---|---|
| Lemma 1.1 | admissible points: a.e.; small-mass bound; local integral | [proved] | `lem:derivative`(b) |
| Lemma 1.2 | reflection ν ↦ ν̌ | [proved] | definitions |
| Lemma 2.1 | extended pairing ℓ̃_ν absolutely convergent on 𝒢 | [proved] | (1.1), Lemma 1.1, eq:farbound |
| Lemma 2.2 | Lipschitz approximation G_n, δ_n → 0 | [proved] | Lemma 1.1(b),(c) |
| Prop 2.3 | ℓ̃_ν(G) = 0 for mean-zero G ∈ 𝒢 | [proved] | Lemmas 2.1, 2.2, `lem:local`(b) |
| Lemma 2.4 | W^Ω ∈ L¹(ν|_Ω); ℓ̃ = −ΣΓ_{Ω_i} | [proved] | (1.1), eq:farbound, Fubini |
| Prop 2.5 | window identity Γ_Ω(g) = c∫_Ωg dν | [proved] | Prop 2.3, Lemma 2.4, Theorem F |
| Remark 2.6 | finite energy on O ⇒ W_ν = c ν-a.e. on O | [proved] | Tonelli, Fubini |
| Lemma 3.2, Thm 3.1 | atoms are isolated (IP without (H1)) | [proved] | Prop 2.5, `lem:window` (far bound), `lem:average` |
| Cor 3.3 | atoms admissible, W_ν(p) = c; A′ closed, misses int S | [proved] | Thm 3.1, Prop 2.5 |
| Thm 4.1, Cor 4.2 | gap endpoints (T without (H1)); prob:gaps answered | [proved] | Prop 2.5, `lem:gap`, Theorem F |
| Thm 4.3 | W_ν(e) = c at every admissible two-sided point of S; W_ν = c Lebesgue-a.e. on S, and ν-a.e. off A′ | [proved] | Prop 2.5, Lemma 2.4, Lemma 1.1; Prop 7.1 for the last part |
| Thm 5.1 | maximum principle without (H1) | [proved] | Prop 2.5, Lemma 2.4, MP Steps 2, 3, 5 |
| Thm 5.2 | AC and AC′ without (H1) | [proved], two independent proofs | Thm 5.1 or Thm 4.3; Cor 3.3, `lem:weyl` |
| Cor 6.1 | prob:full answered: supp ν = ℝ ⇒ ν = b m₁ | [proved] | Thm 5.2 or Thm 4.3; Prop M |
| Lemma 6.3 | defect ℓ_ν(g) = a²Θg(0) for (a t^{σ−1} + b t^σ)_+ | [proved] | Prop G, `lem:powerfield`, `lem:truncated` |
| Cor 6.2 | half-line ⇒ b t_+^σ dt | [proved] | Theorem U, Lemma 6.3, Thm 5.2 |
| Cor 6.4 | perfect support ⇒ b m₁ or b(±(t−p))_+^σ | [proved] | Thms 3.1, 4.1, F, Cors 6.1, 6.2 |
| Cor 6.5 | structure theorem without (H1), modulo ν|_{A′} | [proved] (re-reads the one-pass proof of Cor structure) | R(a)/structure proofs with 3.1, 4.1, 5.2 |
| Remark 6.6 | gap bound next to an atom | [proved] | Lemma 3.2, `lem:average` |
| Lemma 7.2 | Harnack inequality from the Poisson kernel | [proved] | `lem:weyl` |
| Lemma 7.3 | finite energy at one-sided endpoints | [proved] | Thm 4.1, Thm 5.2, Lemma 7.2 |
| Prop 7.1 | finite energy on compact subsets of ℝ∖A′ | [proved] | Thm 3.1, Thm 5.2, Cor 6.5, Lemma 7.3 |
| Cor 7.4 | no α ≥ 1−β/2 power singularity off A′ | [proved] | Prop 7.1 |
| Cor 7.5 | Theorem S without (H1) when A′ ⊂ {0} | [proved] | Theorem S, `lem:selfsim`(b), Prop 7.1 |
| Cor 7.6 | A′ = ∅ ⇒ (H1); finitely many gaps ⇒ Cor I.4 without (H1) | [proved]; consequences one-pass (†) | Prop 7.1, Thm 3.1, Cor I.4 |
| Remark 7.7 | `lem:dirichlet`, Cor T′ without (H1) | [proved] for the (H1) step; otherwise (†) | Prop 7.1, `lem:edge` |
| Prop 7.8 | ν([−R,R]) = o(R^{β/2}) ⇒ single atom (contains Theorem F) | [proved] | `lem:Qmoment` (Theorem K, two-pass) |
| Cor 7.9 | self-similar ⇒ κ > β/2; (H1) if A′ ⊂ {0} | [proved] | Prop 7.8, `lem:Qmoment`, Theorem S (κ < β), Prop 7.1 |
| Prop 7.10 | energy across a point: X_Ω(p) ≤ (c − W^Ω(b))ν((p,b]) | [proved] | Prop 2.5, Lemma 2.4, monotone convergence |
| Lemma H1-loc | finite energy near points of A′ | missing [failed] | — |
| Lemmas 8.1, 8.2 | ν(A′) = ν(A″); A″ location | [proved] | Cor 6.5 |
| NS | ν(A″) = 0 | missing [failed] | — |
| §9 | symmetric clusters (one or two atoms per period): positive zeros only for κ ∈ (1, 1+β) | [numerical]; κ > β/2 proved in Cor 7.9 | code_G |
