# Blind reconstruction — bm-energy-real-variable (N151), statements H1 and H2

**Role:** blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions were given; no lemma statements).
**Date:** 2026-12-08. Written incrementally; all sections are now final.

## 0. Blindness record

Read: `targets/ROLES.md`; `NOTE.md` §§1–4 (statement, the method of [MNH], Vasilyev's class, where regularity is used);
the first paragraph of `AUDIT.md`; the published literature: [MNH] = Mashreghi–Nazarov–Havin, St. Petersburg Math. J. 17
(2006) 699–744 (local text copy); [Va] = I. Vasilyev, Anal. PDE 17 (2024), arXiv:2203.16674v5; [BH] = Belov–Havin,
arXiv:1309.7130 (for Borichev's Lemma 1.1).

Not read: `constructor_A.md`, `audit_hostile.md`, `code/`, the rest of `AUDIT.md`, `NOTE.md` §§6–7.

**Contamination, recorded honestly.** Reading `NOTE.md` in one chunk, I also saw §5 ("Case split and route"). It states,
without proof, (a) a necessary condition "(hΩ₁)′ ≤ C₁ ⟹ Ω₁ ≤ P_y∗Ω₁ + C₁y" and (b) that a finite-energy sum of
logarithmic spikes with Σ h_j² = ∞ has no majorant with (hΩ₁)′ bounded above. This is essentially the hint already
given in my task for H2, so it gives no extra information about H1. Everything below, including the proofs of (a) and
(b), was derived independently. The first lines of `AUDIT.md` after its first paragraph list claim names only ("local
Nazarov lemma without regularity", "Nazarov cost"); no proofs were seen.

## 1. Verdicts (summary; details in §§3–5)

| Statement | Verdict | Where |
|---|---|---|
| **H1 as literally stated** (half-open blocks J_j as in [Va], one-sided condition inside each block only) | **INVALID**: explicit counterexample, a step function that is monotone on each block (κ_j ≡ 0) and is not σ-admissible for any σ | §3.2 |
| **H1 corrected** (the one-sided condition also holds across the left end of each block, condition (→ext) below; automatic if Ω is continuous or the blocks are closed) | **VALID**: complete proof, constants tracked | §3.3 |
| **H1 examples** (V_β^→ strictly contains V_β; continuous finite-energy Ω that is neither Lipschitz nor in any V_β) | **VALID**: explicit examples. Caveat: the continuous example is still dominated by a Lipschitz majorant, so it is not new for the energy theorem | §3.4 |
| **H2** (some Ω ≥ 0 in L¹(P) with finite energy admits no majorant Ω₁ ≥ Ω − C in L¹(P) with (hΩ₁)′ bounded above) | **VALID** (the statement is true): explicit logarithmic-spike train. A variant Ω_♯ also defeats every regularization P_ε∗Ω_♯, ε > 0 (the p = ∞ form of the theorem) | §4 |

**Side chosen in H1:** "y to the right of x", i.e. Ω(y) − Ω(x) ≤ κ_j(y − x)^β for x < y. Increments to the right are
controlled and drops are free, so the mass of Ω lies to the left of every high value. Justification in §3.1: the proofs
use regularity only as a lower bound for Ω on an interval next to a near-maximum point, on one side of it; they never
use upper bounds. The reflection x ↦ −x swaps the two sides and preserves everything else, so the two choices are
equivalent. The side does decide which block endpoint needs the extra condition, which is what §3.2 exploits.

**Key ideas.**
- *H1, counterexample.* Spikes of height H_j = 4^j/j² on [2^j, 2^j + 1), at the left ends of the blocks: they are
  invisible to a condition that only bounds increments to the right inside a half-open block. Borichev's lemma (in
  [BH]) turns each spike into a long interval where |f| ≤ e^{−cH_j}, which forces ∫ log|f| dP = −∞.
- *H1, corrected.* (1) Replace Ω by its one-sided shadow Ω̃(x) = sup_{t ≤ x, same block}(Ω(t) − κ_j(x − t)^β). It is
  blockwise two-sided κ_j-Hölder, and by the Vitali covering lemma ∫_{J_j}Ω̃ ≤ 12∫_{J_{j−1}∪J_j}Ω. (2) Run the
  Nazarov–Vasilyev construction on Ω̃; it needs only blockwise Hölder continuity, not absolute continuity. (3) Apply
  [MNH, Theorem 1].
- *H2.* (a) **Lemma N:** if hΩ₁ − C₁x is a.e. nonincreasing, then Ω₁ ≤ P_y∗Ω₁ + C₁y for all y > 0, at every Lebesgue
  point. The proof combines conjugate Poisson integrals, the Cauchy–Riemann equations, Kolmogorov's weak type (1,1)
  estimate and the classical H¹ theorem. (b) At a spike of height H ≤ C₁2^{j−1} near 2^j, take y = H/(2C₁), after
  enlarging C₁ so that C₁ ≥ 1028‖Ω₁ + C‖_{L¹(P)}. The far field is then at most H/8, and Lemma N gives
  ∫_{|t−2^j|≤2^{j−2}+1}(Ω₁ + C) dP ≥ H²/(20C₁4^j). So Σ_j H_j²4^{−j} = ∞ rules out every majorant. (c) The spike
  2^j·min(1, j^{−2} log₊(1/|x − 2^j|)) has H_j = 2^j but energy only O(j^{−2}), because
  E(min(L, log₊(1/|s|))) ≤ C₀L.

Level: **1**. Completeness: §3.2, §3.3, §3.4 and §4 contain complete proofs. They rely on cited published results with
exact hypotheses (§2), and on one regularity-free reading of [MNH §§2.5–2.7] (Lemma R in §2, checked line by line).
Numerical sanity checks (§6) agree.

## 2. Notation and cited results

- dP = p(x)dx, p(x) = 1/(π(1 + x²)). L¹(P) is the space of f with ∫|f| dP < ∞. Throughout, ω = e^{−Ω}.
- Hilbert transform: hf(x) = (1/π) p.v.∫ f(t)[1/(x − t) + t/(1 + t²)] dt for f ∈ L¹(P), so that h(const) = 0. It is
  finite a.e. Conjugate Poisson integral: Q̃_s∗f(x) = (1/π)∫ f(t)[(x − t)/((x − t)² + s²) + t/(1 + t²)] dt. Poisson
  kernel: P_s(x) = s/(π(x² + s²)).
- Blocks as in [Va] and `NOTE.md`: J_0 = [−2, 2), J_j = [2^j, 2^{j+1}), J_{−j} = [−2^{j+1}, −2^j) for j ≥ 1. They are
  indexed from left to right, so J_{j−1} is the left neighbour of J_j, and |J_{j−1}| ≥ |J_j|/2. On J_{j−1} ∪ J_j,
  max p / min p ≤ 17.
- Hol_β(κ, I) is the set of functions on I with |f(x) − f(x′)| ≤ κ|x − x′|^β. [Va]'s class V_β: Ω is absolutely
  continuous on each J_j, Ω|_{J_j} ∈ Hol_β(κ_j, J_j), and K := Σ_j 2^{−|j|}κ_j^{1/(1−β)} < ∞.
- **Reflection.** Let (Rf)(x) = f(−x). R preserves L¹(P) and E(Ω/x) (because (RΩ)/x = −R(Ω/x)), and it maps the
  family of blocks to itself (up to which endpoint is included). It preserves σ-admissibility through
  f ↦ e^{2πiσx}f(−x). Finally h(Rf) = −R(hf), so (h(RΩ₁))′ = R((hΩ₁)′), and one-sided bounds on (hΩ₁)′ are R-invariant.

**[T1] = [MNH, Theorem 1 (§1.14)].** If 0 < ω ≤ 1, L(ω) = ∫ log ω dP > −∞, hΩ ∈ Lip(ℝ) and ‖(hΩ)′‖_∞ < πσ, then ω
is σ-admissible. Hence if ω ≤ e^{−Ω₁+C} (that is, Ω₁ ≥ Ω − C) and Ω₁ satisfies these hypotheses with
‖(hΩ₁)′‖_∞ < πσ, then e^{−Ω₁}·e^{−C} ≤ ω is σ-admissible, and therefore so is ω.

**[R] Lemma R (regularity-free core of [MNH §§2.5–2.7]).** There is an absolute constant A₀ with the following property.
Let I be a bounded interval, 0 < δ ≤ 1, and f ∈ L^∞(I), f ≥ 0, ‖f‖_∞ ≤ δ|I|. Consider the dyadic subintervals of I.
Call a cell a *essential* if ‖f‖_{L^∞(a)} ≥ δ|a|/2, and let A_M be the set of maximal essential cells. Then there is
F ∈ C^∞(ℝ), F ≥ f on I, with supp F ⊂ (3/2)I, ‖(hF)′‖_∞ ≤ A₀δ, ∫F ≤ A₀δ Σ_{a∈A_M}|a|², and F ≤ A₀δ|I| (the last
bound is not needed).

*Why no regularity is needed.* The construction in [MNH] is: long and essential cells, maximal essential cells, tails
t(a) with Σ_{b∈t(a)}|S(b)| = 6|S(a)| (§2.5.6), the regular system r, caps φ_a = δ|a|φ((x − c_a)/|a|) (§2.6.2), and the
derivative estimates I + II + III (§§2.6.4–2.6.6). It uses only f ≥ 0, f ∈ L^∞ and the dyadic structure. In
particular, F ≥ f holds because every point of I where f > 0 lies in some maximal essential cell a, and f ≤ δ|a| there,
since a is long by maximality (or a = I). Regularity of f enters [MNH] only after the lemma, to compare Σ|a|² with ∫f
(their (2.14) and the last step of §2.6.7). [Va] organizes the proof the same way: his local Lemma 2 = Lemma R + his
Lemma 4. I re-checked every step of §§2.5–2.7 in the local text copy. The bound ∫F ≤ A₀δΣ|a|² follows because each
cap has mass ≍ δ|a|² and the tail caps of a carry total mass ≤ 6·const·δ|a|².

**[B] Borichev's lemma = [BH, Lemma 1.1].** For σ > 0 let E_{σ,1} be the set of entire G with |G(z)| ≤ e^{σ|z|} on ℂ
and |G| ≤ 1 on ℝ. There are α = α(σ) ∈ (0, 1/2), h(σ) > 0 and C > 0 such that the following holds. If G ∈ E_{σ,1},
I ⊂ ℝ is an interval with |I| ≥ 1, h ≥ h(σ), and |G(x)| ≤ e^{−hT_I(x)} on ℝ, where T_I is the tent of height 1/2
over I, then |G| ≤ e^{−Ch} on an interval Ĩ with the same centre as I and (1/2)h^α|I| ≤ |Ĩ| ≤ h^α|I|.

**[K] Kolmogorov.** P(|hf| > λ) ≤ K₀‖f‖_{L¹(P)}/λ for f ∈ L¹(P).

**[CT] Classical H¹ fact.** If Δ ∈ L¹(P) and hΔ ∈ L¹(P), then Q̃_s∗Δ = P_s∗(hΔ) for all s > 0.

Both [K] and [CT] are transferred from the circle by x = tan(θ/2), t = tan(φ/2). This substitution maps dP to dθ/2π,
the kernel (1/π)[1/(x − t) + t/(1 + t²)]dt to (1/2π)cot((θ − φ)/2)dφ, P_s∗ to Poisson integrals in the disc, and Q̃_s∗
to the harmonic conjugate vanishing at 0. On the circle, [K] is Kolmogorov's theorem. For [CT]: Δ + iΔ̃ belongs to H^p
for p < 1 by Kolmogorov, and its boundary values lie in L¹, so it belongs to H¹ by Smirnov's theorem. Hence it is the
Poisson integral of its boundary values, so the conjugate Poisson integral of Δ equals the Poisson integral of Δ̃
(Duren, *Theory of H^p spaces*, Ch. 2 and 4).

**[V] Vitali covering lemma** (finite form, in its usual application to the line). If a finite union of intervals
covers a set E, then some pairwise disjoint subfamily, enlarged 3 times, still covers E.

## 3. H1

### 3.1 Choice of side, and where the proofs use regularity

In [MNH] and [Va], regularity of Ω is used in exactly two places.

- **(U1)** On a maximal essential cell a (inside one block), "height² ≲ area": ‖f‖²_a ≲ δ∫_a f + … ([MNH (2.14)],
  [Va, Lemma 4]).
- **(U2)** Sublinear growth: sup_{J_j}Ω = o(2^{|j|}) ([MNH §2.3], [Va (7)–(8)]). It is needed so that a single block
  can be treated with a small δ.

Both arguments take a near-maximum point x₀ and use a lower bound Ω(t) ≥ Ω(x₀) − κ|t − x₀|^β on an interval of
length about half the cell or block lying on **one** side of x₀. Either side works. Upper bounds for Ω are never used:
a majorant only has to be large where Ω is large, and the derivative estimates (Lemma R) involve no regularity. The
condition (→): Ω(y) − Ω(x) ≤ κ_j(y − x)^β for x < y gives, with y = x₀, the bound Ω(t) ≥ Ω(x₀) − κ_j(x₀ − t)^β for all
t < x₀. That is exactly a lower bound to the left of every point. **I choose (→).** By the reflection R of §2, the
choice (←) gives an equivalent theory: R maps one class onto the other and preserves L¹(P), the energy, admissibility,
and bounds on (hΩ₁)′.

The choice matters at the block endpoints. The lower bound to the left of x₀ is needed on an interval of length
comparable to the block even when x₀ is near the **left** end of J_j. So the condition must also see the left
neighbour J_{j−1}. A condition imposed inside half-open blocks [2^j, 2^{j+1}) does not, and this breaks the literal
statement (§3.2).

### 3.2 The literal statement is false

Literal class V_β^→: Ω(y) − Ω(x) ≤ κ_j(y − x)^β for x < y with x, y ∈ J_j, and Σ_j 2^{−|j|}κ_j^{1/(1−β)} < ∞.

**Proposition 3.1.** Let H_j = 4^j/j² and Ω := Σ_{j≥1} H_j·1_{[2^j, 2^j+1)}. Then Ω ≥ 0 and Ω ∈ L¹(P) ∩ L^∞_loc.
Moreover Ω ∈ V_β^→ for every β ∈ (0, 1) with κ_j ≡ 0, but ω = e^{−Ω} is not σ-admissible for any σ > 0. For the
opposite side (←), Ω′ := Σ_j H_j·1_{[2^{j+1}−1, 2^{j+1})} has the same properties. So the literal H1 fails with either
fixed side.

*Proof.*
1. **Membership.** On J_j = [2^j, 2^{j+1}), Ω = H_j on [2^j, 2^j + 1) and 0 after that. So Ω is nonincreasing on each
   block, and (→) holds with κ_j = 0. Ω is bounded on bounded sets.
2. **Finite log integral.** ∫Ω dP ≤ Σ_j (4^j/j²)·1/(π(1 + 4^j)) ≤ Σ_j 1/(πj²) < ∞.
3. **Setting up Borichev's lemma.** Suppose f ∈ L², f ≠ 0, spec f ⊂ [0, σ₀] and |f| ≤ ω a.e. By Paley–Wiener, f
   extends to the entire function F(z) = ∫_0^{σ₀} f̂(ξ)e^{2πiξz} dξ, with |F(z)| ≤ √σ₀‖f‖₂ e^{2πσ₀|z|}. F is
   continuous on ℝ, so |F| ≤ 1 on ℝ and |F| ≤ e^{−H_j} on the closed interval I_j = [2^j, 2^j + 1]. Put
   G := F/max(1, √σ₀‖f‖₂) and σ := 2πσ₀. Then G ∈ E_{σ,1}.
4. **The tent condition.** Take α, h(σ), C from [B] and fix j with 2H_j ≥ h(σ). The tent T_{I_j} equals 0 off I_j and
   is at most 1/2 on I_j. Hence |G| ≤ e^{−2H_j T_{I_j}}: off I_j because |G| ≤ 1, and on I_j because
   |G| ≤ e^{−H_j} ≤ e^{−2H_j T_{I_j}}.
5. **Applying [B].** With h = 2H_j, [B] gives |G| ≤ e^{−2CH_j} on an interval Ĩ_j centred at 2^j + 1/2, with
   (1/2)(2H_j)^α ≤ |Ĩ_j| ≤ (2H_j)^α ≤ 2·4^{jα}. Since α < 1/2, there is j₁(σ) ≥ 5 such that for j ≥ j₁:
   - |Ĩ_j| ≤ 2^{j−3}, so Ĩ_j ⊂ [2^j − 2^{j−4}, 2^j + 1 + 2^{j−4}] ⊂ [2^{j−1}, 2^{j+1}];
   - the Ĩ_j are pairwise disjoint, because 2^j + 1 + 2^{j−4} < 2^{j+1} − 2^{j−3};
   - p ≥ 1/(5π4^j) on Ĩ_j.
6. **Divergence.** Since log|G| ≤ 0 on ℝ,
   ∫_ℝ log|G| dP ≤ −Σ_{j≥j₁} 2CH_j|Ĩ_j|/(5π4^j) ≤ −(C/5π)Σ_{j≥j₁}(2H_j)^α H_j 4^{−j} = −(C/5π)Σ_j 2^α 4^{jα} j^{−2α−2},
   which is −∞.
7. **Contradiction.** G|_ℝ is a nonzero function in L² with spectrum in [0, ∞), that is, a boundary function of
   H²(ℂ₊). Hence ∫ log|G| dP > −∞ (Koosis, *The Logarithmic Integral I*; this is also the starting point of [MNH §1]).
   This is a contradiction. For (←), repeat the argument with I_j = [2^{j+1} − 1, 2^{j+1}]: Ω′ is nondecreasing on each
   block, so κ_j = 0. ∎

**Remark 3.1′ (the method fails for the literal class, without [B]).** Take Ω″ = Σ_{j≥1} 2^j·1_{[2^j, 2^j+1)}. It lies in
V_β^→ with κ_j = 0 and in L¹(P). Proposition 4.2 below, with H_j = 2^j and Σ_j H_j² 4^{−j} = ∞, shows that no
Ω₁ ∈ L¹(P) with Ω₁ ≥ Ω″ − C has (hΩ₁)′ bounded above. So the prescribed two-step method cannot work on V_β^→ as
literally defined, whether or not ω″ happens to be admissible.

### 3.3 Corrected statement and complete proof

**Definition (→ext).** Ω ∈ V_{β,ext}^→ if there are κ_j ≥ 0 with K := Σ_j 2^{−|j|}κ_j^{1/(1−β)} < ∞ and

  Ω(y) − Ω(x) ≤ κ_j(y − x)^β  whenever x < y, y ∈ J_j and x ∈ J_{j−1} ∪ J_j.

*Facts.*
- (a) V_β ⊂ V_{β,ext}^→. [Va, Definition 3] requires an absolutely continuous function on ℝ, so functions in V_β
  are continuous on ℝ. The Hölder bounds on J_{j−1} and J_j therefore chain through the common endpoint, with
  κ_j^ext = 2^{1−β}max(κ_j, κ_{j−1}).
- (b) Suppose Ω satisfies (→) inside each block and Ω(b_j) ≤ limsup_{t↑b_j}Ω(t) at the left endpoint b_j of every
  block. This holds, for instance, if Ω is continuous or if the condition is imposed on closed blocks. Then
  Ω ∈ V_{β,ext}^→ with κ_j^ext = 2^{1−β}max(κ_j, κ_{j−1}). In both (a) and (b),
  Σ_j 2^{−|j|}(κ_j^ext)^{1/(1−β)} ≤ 2Σ_j 2^{−|j|}(κ_j^{1/(1−β)} + κ_{j−1}^{1/(1−β)}) ≤ 6K.

**Theorem 3.2 (corrected H1).** Let 0 < β < 1, Ω ≥ 0 and Ω ∈ L¹(P) ∩ L^∞_loc ∩ V_{β,ext}^→. For every ε > 0 there is
Ω₁ ∈ C^∞ ∩ L¹(P) with Ω₁ ≥ Ω a.e., hΩ₁ ∈ Lip(ℝ) and ‖(hΩ₁)′‖_∞ ≤ ε. Consequently ω = e^{−Ω} is fully admissible.

**Lemma 3.3 (shadow majorant).** Let Ω be as in Theorem 3.2. For x ∈ J_j put
Ω̃(x) := sup{Ω(t) − κ_j(x − t)^β : t ∈ J_j, t ≤ x}. Then:
- (a) Ω ≤ Ω̃ ≤ sup_{J_j}Ω < ∞ on J_j;
- (b) |Ω̃(x) − Ω̃(x′)| ≤ κ_j|x − x′|^β for x, x′ ∈ J_j;
- (c) ∫_{J_j}Ω̃ ≤ 12∫_{J_{j−1}∪J_j}Ω;
- (d) ‖Ω̃‖_{L¹(P)} ≤ 408‖Ω‖_{L¹(P)}.

*Proof.*
- (a) Take t = x to get Ω ≤ Ω̃. For finiteness, pick x ∈ J_{j−1} with Ω(x) ≤ ess sup_{J_{j−1}}Ω. Then (→ext) gives
  Ω(y) ≤ ess sup_{J_{j−1}}Ω + κ_j(3·2^{|j|+1})^β for all y ∈ J_j.
- (b) Let x < x′ in J_j. Subadditivity of s ↦ s^β gives Ω̃(x′) ≥ Ω̃(x) − κ_j(x′ − x)^β. Conversely, terms with t ≤ x
  contribute at most Ω̃(x). For x < t ≤ x′, (→) gives Ω(t) ≤ Ω(x) + κ_j(t − x)^β ≤ Ω̃(x) + κ_j(x′ − x)^β. Hence
  Ω̃(x′) ≤ Ω̃(x) + κ_j(x′ − x)^β.
- (c) Fix λ > 0 and let E_λ = {t ∈ J_j : Ω(t) > λ}. For t ∈ E_λ put r_t := ((Ω(t) − λ)/κ_j)^{1/β} (= ∞ if κ_j = 0) and
  r′_t := min(r_t, |J_j|/2). Then:
  - {Ω̃ > λ} ∩ J_j = ∪_{t∈E_λ}([t, t + r_t) ∩ J_j), and [t, t + r_t) ∩ J_j ⊂ B_t := (t − 2r′_t, t + 2r′_t);
  - since |J_{j−1}| ≥ |J_j|/2, (→ext) with y = t gives Ω > λ on L_t := (t − r′_t, t], and L_t ⊂ J_{j−1} ∪ J_j.

  Take a compact K ⊂ {Ω̃ > λ} ∩ J_j and cover it by finitely many B_t. By [V], some pairwise disjoint B_{t_i} satisfy
  K ⊂ ∪3B_{t_i}. Hence |K| ≤ 12Σ_i r′_{t_i}. The intervals L_{t_i} ⊂ B_{t_i} are disjoint subsets of
  {Ω > λ} ∩ (J_{j−1} ∪ J_j), so Σ_i r′_{t_i} ≤ |{Ω > λ} ∩ (J_{j−1} ∪ J_j)|. Therefore
  |{Ω̃ > λ} ∩ J_j| ≤ 12|{Ω > λ} ∩ (J_{j−1} ∪ J_j)|, and integrating in λ gives (c).
- (d) Use (c) together with max p/min p ≤ 17 on J_{j−1} ∪ J_j. Each block is used twice, so the constant is
  2·12·17 = 408. ∎

(Numerical check of (b) and (c) in §6: the worst ratio in (c) over 200 random examples is 1.99.)

**Lemma 3.5 (local estimate; [Va, Lemma 4] re-proved, with no condition κ ≥ 1).** Let I be a bounded interval,
0 < δ ≤ 1, f ≥ 0, f ∈ Hol_β(κ, Ī) and ‖f‖_∞ ≤ δ|I|. Put c_β := (1 − 2^{−β})/2. For every maximal essential cell a,

  ‖f‖²_a ≤ c_β^{−1}δ∫_a f + c_β^{−β}κ(δ|a|)^{1−β}(∫_a f)^β.

Consequently, the function F of Lemma R satisfies

  ∫F ≤ A₁[∫_I f + κδ^{−β}|I|^{1−β}(∫_I f)^β],  A₁ := 4A₀c_β^{−1}.

*Proof.* Let M = ‖f‖_a = f(x₀) with x₀ ∈ ā. Then M ≤ δ|a|: either a = I, or the parent cell is not essential, so
‖f‖_a < δ|a|. One of [x₀ − |a|/2, x₀] and [x₀, x₀ + |a|/2] lies in ā, and f ≥ M − κ|x − x₀|^β there. Let
υ = (M/κ)^{1/β}.
- If υ ≤ |a|: ∫_a f ≥ ∫_0^{υ/2}(M − κs^β) ds ≥ c_β υM. So M^{1+β} = κυ^βM^β ≤ κc_β^{−β}(∫_a f)^β, and
  M² ≤ M^{1+β}(δ|a|)^{1−β}.
- If υ > |a|: ∫_a f ≥ (|a|/2)(M − κ(|a|/2)^β) ≥ c_β|a|M. So M² ≤ δ|a|M ≤ c_β^{−1}δ∫_a f.

For the consequence: an essential cell has δ|a|² ≤ 4‖f‖²_a/δ. Insert this into ∫F ≤ A₀δΣ|a|², use the estimate just
proved, and apply Hölder's inequality: Σ_a |a|^{1−β}(∫_a f)^β ≤ |I|^{1−β}(∫_I f)^β. Finally c_β^{−β} ≤ c_β^{−1}. ∎

**Proposition 3.4 (global lemma for blockwise Hölder functions; [Va, Lemma 1] without absolute continuity).** Let
0 < β < 1, Φ ≥ 0, Φ ∈ L¹(P), Φ|_{J_j} ∈ Hol_β(κ_j, J_j) for all j, and K = Σ_j 2^{−|j|}κ_j^{1/(1−β)} < ∞. Then for
every ε ∈ (0, 1] there is Φ₁ ∈ C^∞ ∩ L¹(P), Φ₁ ≥ Φ a.e., with hΦ₁ ∈ Lip(ℝ) and ‖(hΦ₁)′‖_∞ ≤ ε.

*Proof.* Write a_j := 4^{−|j|}∫_{J_j}Φ dx. Since p ≥ 1/(5π4^{|j|}) on J_j, Σ_j a_j ≤ 5π‖Φ‖_{L¹(P)}.

*(i) Sublinear growth.* Extend Φ|_{J_j} continuously to J̄_j and let M_j := sup_{J_j}Φ = Φ(x₀), with x₀ ∈ J̄_j.
Apply the case analysis of
Lemma 3.5 on the half of J̄_j next to x₀, which has length 2^{|j|−1}. This gives
∫_{J_j}Φ ≥ c_β·min(M_j^{1+1/β}κ_j^{−1/β}, 2^{|j|}M_j), and hence

  M_j 2^{−|j|} ≤ max{a_j/c_β, (2^{−|j|}κ_j^{1/(1−β)})^{(1−β)/(1+β)}(a_j/c_β)^{β/(1+β)}} → 0 as |j| → ∞.

*(ii) Reduction.* Fix η ∈ (0, 1], to be chosen. Take N so large that M_j ≤ η2^{|j|} for |j| > N, and let
M := max_{|j|≤N}M_j. Then Φ° := (Φ − M)₊ vanishes on the blocks with |j| ≤ N, is still κ_j-Hölder on each J_j, and
satisfies Φ° ≤ Φ. If Φ°₁ works for Φ°, then Φ°₁ + M works for Φ, because h(M) = 0.

*(iii) Construction.* For |j| > N let F_j be the function of Lemma 3.5 with I = J_j, f = Φ°|_{J_j} (extended
continuously to J̄_j) and δ = η. Its
hypothesis ‖f‖_∞ ≤ η|J_j| holds by (ii). Put Φ°₁ := Σ_{|j|>N}F_j. This sum is locally finite, since each point lies
in at most two of the enlarged blocks (3/2)J_j, so Φ°₁ ∈ C^∞ and Φ°₁ ≥ Φ° a.e. On (3/2)J_j we have
p ≤ 16/(9π4^{|j|}), so

  ∫F_j dP ≤ (16A₁/9π)[a_j + η^{−β}κ_j2^{−(1−β)|j|}a_j^β].

By Hölder's inequality, Σ_j κ_j2^{−(1−β)|j|}a_j^β ≤ K^{1−β}(Σ_j a_j)^β. Hence Φ°₁ ∈ L¹(P).

*(iv) Derivative.* For x ∈ ℝ let U(x) := {k : x ∈ 2J_k}; it has at most 3 elements. For k ∈ U(x), Lemma R gives
|(hF_k)′(x)| ≤ A₀η. For k ∉ U(x), x is at distance at least |J_k|/4 from supp F_k, so
(hF_k)′(x) = −(1/π)∫F_k(t)(x − t)^{−2} dt, and |(hF_k)′(x)| ≤ (16/π)4^{−|k|}∫F_k. Therefore

  |Σ_k (hF_k)′(x)| ≤ 3A₀η + (16A₁/π)τ_N(η),  τ_N(η) := Σ_{|k|>N}a_k + η^{−β}(Σ_{|k|>N}2^{−|k|}κ_k^{1/(1−β)})^{1−β}(Σ_{|k|>N}a_k)^β.

The partial sums of Σ hF_k converge in measure to hΦ°₁, by [K]. On compact sets only finitely many k have
k ∈ U(x), so the differentiated series converges locally uniformly. Hence hΦ°₁ agrees a.e. with a C¹ function whose
derivative is bounded by the right-hand side above. Choose η := ε/(6A₀) (or 1 if this is larger than 1). Then choose
N large enough for (ii) and for (16A₁/π)τ_N(η) ≤ ε/2; this is possible because τ_N(η) is a tail of convergent series
with η fixed. Then ‖(hΦ₁)′‖_∞ ≤ ε. ∎

*Proof of Theorem 3.2.* By Lemma 3.3, Ω̃ ≥ Ω satisfies the hypotheses of Proposition 3.4 with the same κ_j.
Proposition 3.4 gives Φ₁ ≥ Ω̃ ≥ Ω a.e., with Φ₁ ≥ 0, Φ₁ ∈ L¹(P) and ‖(hΦ₁)′‖_∞ ≤ ε. By [T1], e^{−Φ₁} ≤ ω is
σ-admissible for every σ > ε/π. Since ε is arbitrary and σ-admissibility is monotone in σ, ω is fully admissible. ∎

**Remark 3.6 (how new is this?).** Theorem 3.2 is Vasilyev's theorem applied to the shadow Ω̃. Two changes make it
work: (1) the absolute continuity in the definition of V_β is not needed (Proposition 3.4 never uses it), and (2) the
one-sided condition only has to produce a blockwise Hölder majorant of comparable L¹(P) mass, and the shadow does
exactly that. The real content of the one-sided extension is Lemma 3.3. The only genuine obstruction is the endpoint
issue of §3.2. In particular, V_{β,ext}^→ allows downward jumps anywhere, including at block endpoints, but no upward
jumps.

### 3.4 Examples

**(E1) Strict inclusions V_β ⊊ V_{β,ext}^→ ⊊ V_β^→.** Let ψ₀(x) := (x − 2)·1_{[2,3)}(x). Every increment to the right
is at most min(y − x, 1) ≤ 2^{1−β}(y − x)^β, so ψ₀ ∈ V_{β,ext}^→ with κ_j ≡ 2^{1−β}. But ψ₀ jumps down at 3, an interior
point of J_1, so it is not Hölder on J_1 and ψ₀ ∉ V_β, for every β. Proposition 3.1 gives an element of
V_β^→ ∖ V_{β,ext}^→. (ψ₀ is bounded with compact support, so its energy is +∞ only because of the jump. The
continuous example (E2) has finite energy.)

**(E2) A continuous, unbounded, finite-energy Ω in V_{β,ext}^→ for every β, which is neither Lipschitz nor in any V_β.**
Let ψ(s) := (1 + s)/2 on [−1, 0], ψ(s) := 1/log(e²/(1 − s)) on [0, 1), and ψ := 0 elsewhere. Then ψ is continuous,
with ψ(0) = 1/2 and ψ(1⁻) = 0, and it is nondecreasing on [−1, 0] and nonincreasing on [0, 1].
- *One-sided bound.* For s < t: if t ≤ 0, ψ(t) − ψ(s) ≤ (t − s)/2 ≤ (t − s)^β/2 when t − s ≤ 1, and ≤ 1/2 ≤ (t − s)^β
  otherwise. If t > 0, ψ(t) − ψ(s) ≤ ψ(0) − ψ(min(s, 0)), which is bounded the same way. So ψ satisfies (→) on ℝ
  with constant 1/2, for every β.
- *Not Hölder.* Near s = 1 the modulus of continuity of ψ is about 1/log(1/|1 − s|). So ψ is in no Hölder class and
  is not Lipschitz.
- *The example.* Put Ω := Σ_{j≥3} h_jψ((x − c_j)/ℓ_j), with h_j = 2^j/j², c_j = 3·2^{j−1} and ℓ_j = 2^{j−2}. The j-th
  bump is supported in [5·2^{j−2}, 7·2^{j−2}], strictly inside J_j.
- *Properties.* Ω is continuous, ≥ 0 and unbounded (sup = h_j/2). It lies in L¹(P), since the j-th bump contributes
  at most 2ℓ_j h_j/(π4^{j}) ≲ j^{−2}. It is in V_{β,ext}^→ with κ_j = 2^{2β−1}2^{j(1−β)}/j². Indeed, Ω(x) ≥ Ω_j(x) for
  x ∈ J_{j−1} ∪ J_j and Ω = Ω_j on J_j, so increments of Ω are bounded by those of Ω_j. Moreover
  Σ_j 2^{−j}κ_j^{1/(1−β)} = 2^{(2β−1)/(1−β)}Σ_j j^{−2/(1−β)} < ∞. Ω is not Lipschitz and not in any V_β (its Hölder
  constant on J_j is +∞).
- *Finite energy E(Ω/x).* The bumps are nonnegative with disjoint supports, so cross terms are ≤ 0 and
  E(Ω/x) ≤ Σ_j E(Ω_j/x). Write Ω_j/x = (h_j/c_j)ψ_j + ρ_jψ_j, where ψ_j = ψ((x − c_j)/ℓ_j) and
  ρ_j = h_j(1/x − 1/c_j). On the support, ‖ρ_j‖_∞ ≤ h_j/(5c_j) and ‖ρ_j′‖_∞ ≤ h_j/(25·4^{j−2}); extend ρ_j to ℝ
  keeping these bounds. Energy is scale invariant, and E(ρu) ≤ 2‖ρ‖²_∞E(u) + 8‖ρ‖_∞‖ρ′‖_∞∫u². Hence
  E(Ω_j/x) ≲ (h_j/c_j)²E(ψ) + (h_j/c_j)(h_j/4^j)2^j ≲ j^{−4}(E(ψ) + 1).
- *E(ψ) < ∞.* Write ψ = ψ_Lip + ψ_log, where ψ_Lip is compactly supported and Lipschitz and ψ_log(s) = Φ(1 − s) − (1 − s)/2
  on [0, 1], with Φ(τ) = 1/(2 + log(1/τ)). Since Φ′ = Φ²/τ, splitting into t ≤ 0, 0 < t < τ/2 and τ/2 ≤ t < τ gives
  ∫∫(Φ(τ) − Φ(t))²/(τ − t)² ≤ 10∫_0^1 Φ(τ)² dτ/τ = 5.

**Caveat.** (E2) answers the question as posed, but it is not a new case of the energy theorem. Replacing the
logarithmic fall of ψ by a linear one on [1, 2] gives a Lipschitz majorant Ω⁺ ∈ L¹(P), with Lipschitz constant
h_j/(2ℓ_j) = 2/j², and the classical Beurling–Malliavin multiplier theorem already applies to Ω⁺. By Remark 3.6, every
Ω ∈ V_{β,ext}^→ has a blockwise Hölder majorant of comparable L¹(P) mass. So the one-sided class reaches beyond
(Lipschitz-majorizable) ∪ (Vasilyev's class) only through the absolute-continuity relaxation. I did not look for
an element of V_{β,ext}^→ outside both, given the time box.

## 4. H2: the two-step method has a genuine limitation (statement true)

**Theorem 4.0.** Let u_L(s) := min{1, L^{−1}log₊(1/|s|)} and Ω_♮ := Σ_{j≥3} 2^j u_{j²}(x − 2^j). Then:
- Ω_♮ ≥ 0 is continuous;
- Ω_♮ ∈ L¹(P), so the log integral is finite;
- E(Ω_♮/x) < ∞;
- for no C ∈ ℝ and C₁ < ∞ is there Ω₁ ∈ L¹(P) with Ω₁ ≥ Ω_♮ − C a.e. and hΩ₁ − C₁x a.e. equal to a nonincreasing
  function.

The last condition covers every reading of "(hΩ₁)′ ≤ C₁": hΩ₁ Lipschitz, or locally absolutely continuous, with
(hΩ₁)′ ≤ C₁ a.e., or (hΩ₁)′ ≤ C₁ in the sense of distributions. Two-sided bounds, as in [T1], are a special case.

### 4.1 Lemma N (Poisson-type upper bound)

**Lemma N.** Let Ω₁ ∈ L¹(P) and C₁ ≥ 0, and suppose hΩ₁ − C₁x is a.e. equal to a nonincreasing function. Then for
every y > 0 and every Lebesgue point x of Ω₁,

  Ω₁(x) ≤ P_y∗Ω₁(x) + C₁y.

*Proof.* Let u(x, s) = P_s∗Ω₁(x) and v(x, s) = Q̃_s∗Ω₁(x). Since P_s + iQ_s = i/(π(x + is)), u + iv is analytic in
ℂ₊ (the regularizing term in Q̃ only adds a real constant to v).

1. **Linear growth of g.** Write g = m + C₁x with m nonincreasing and finite, and g = hΩ₁ a.e. By [K],
   K := sup_λ λP(|g| > λ) < ∞. Take x₀ ≥ 1 with g(x₀) < 0 and let λ = −g(x₀)/2. For y ∈ [x₀, x₀ + λ/C₁],
   g(y) ≤ g(x₀) + C₁(y − x₀) ≤ −λ, so P([x₀, x₀ + λ/C₁]) ≤ 2K/λ. Comparing with the P-measure of
   [x₀, x₀ + min(λ/C₁, x₀)], which is at least min(λ/C₁, x₀)/(5πx₀²), gives
   −g(x₀) ≤ 2max{(10πKC₁)^{1/2}, 10πK}x₀. Also g(x₀) ≤ g(1) + C₁(x₀ − 1). The case x₀ ≤ −1 is symmetric: there,
   g(y) ≥ g(x₀) − C₁(x₀ − y) for y < x₀. And g is bounded on [−1, 1]. Hence |g(x)| ≤ A(1 + |x|) on ℝ.
2. **Differences are integrable.** Fix c > 0 and let D_c := g(· + c) − g = C₁c − (m − m(· + c)). Then D_c ≤ C₁c. Also
   D_c ∈ L¹(P): the function m − m(·+c) is ≥ 0, and its integral over [−R, R] against p equals
   ∫_{−R+c}^{R} m(u)(p(u) − p(u − c)) du plus boundary terms. Here |m(u)| ≤ A′(1 + |u|),
   |p(u) − p(u − c)| ≲_c (1 + |u|)^{−3}, and the boundary terms are O(c/R). So this integral is bounded uniformly in R.
3. **Hilbert transform of a translate.** Put Δ_c := Ω₁(· + c) − Ω₁ ∈ L¹(P). The change of variables r = t + c gives
   h(Ω₁(· + c)) = (hΩ₁)(· + c) − k_c and Q̃_s∗(Ω₁(· + c)) = v(· + c, s) − k_c, with the same finite constant
   k_c = (1/π)∫Ω₁(r)[r/(1 + r²) − (r − c)/(1 + (r − c)²)] dr. So hΔ_c = D_c − k_c a.e., which lies in L¹(P).
4. **Apply [CT].** For all x and s > 0, v(x + c, s) − v(x, s) − k_c = Q̃_s∗Δ_c(x) = P_s∗(D_c)(x) − k_c ≤ C₁c − k_c.
   Since c > 0 is arbitrary, ∂_x v ≤ C₁ in ℂ₊.
5. **Cauchy–Riemann.** ∂_s u = −∂_x v ≥ −C₁. Hence u(x, ε) ≤ u(x, y) + C₁(y − ε) for 0 < ε < y. At a Lebesgue point x
   of Ω₁, u(x, ε) → Ω₁(x) as ε → 0. ∎

(Numerical check in §6: on random sums of bumps, max(f − P_y∗f − y·max(hf)′) = −3.6·10^{−5} ≤ 0.)

### 4.2 The cost of a spike

**Proposition 4.2.** Let Ω ≥ 0 be measurable. Suppose that for each j ≥ j₀ there are a number H_j ≥ 1 and a set
T_j ⊂ [2^j − 1, 2^j + 1] of positive measure with Ω ≥ H_j a.e. on T_j, and that Σ_j H_j²4^{−j} = ∞. Then there is no
Ω₁ ∈ L¹(P) with Ω₁ ≥ Ω − C a.e. such that hΩ₁ − C₁x is a.e. nonincreasing, for any C and C₁.

Quantitatively, any such majorant with g := Ω₁ + C ≥ 0 and C₁ ≥ max(1, 1028‖g‖_{L¹(P)}) satisfies two things. First,
∫_{|t−2^j|≤2^{j−2}+1} g dP ≥ H_j²/(20C₁4^j) whenever H_j ≤ C₁2^{j−1}. Second, at most finitely many j have
H_j > C₁2^{j−1}.

*Proof.* Note hg = hΩ₁, so Lemma N applies to g. Enlarging C₁ is harmless, so assume C₁ ≥ max(1, 1028‖g‖_{L¹(P)}).
Fix j ≥ max(j₀, 4) and pick a Lebesgue point x_j ∈ T_j of g with g(x_j) ≥ H_j.

- **Far field.** Let R = 2^{j−2}. For |t − x_j| > R: if |t| ≤ 2^{j+2}, then P_y(x_j − t) ≤ y(1 + 4^{j+2})4^{2−j}p(t)
  ≤ 257·y·p(t); if |t| > 2^{j+2}, then |x_j − t| ≥ |t|/2 and P_y(x_j − t) ≤ 8y·p(t). So the far part of P_y∗g(x_j)
  is at most 257y‖g‖_{L¹(P)} ≤ C₁y/4.
- **Near field.** On |t − x_j| ≤ R, P_y ≤ 1/(πy) and p(t) ≥ 1/(2.5π4^j).
- **Case H_j ≤ C₁2^{j−1}.** Take y = H_j/(2C₁) ≤ R. Lemma N gives P_y∗g(x_j) ≥ H_j/2. The far part is at most
  C₁y/4 = H_j/8. So the near part is at least 3H_j/8, and therefore ∫_{|t−x_j|≤R} g dP ≥ (3H_j/8)·πy/(2.5π4^j)
  ≥ H_j²/(20C₁4^j).
- **Case H_j > C₁2^{j−1}.** Take y = R. Then P_R∗g(x_j) ≥ H_j − C₁R ≥ H_j/2, the far part is at most C₁R/4 < H_j/8,
  and ∫_near g dP ≥ (3H_j/8)πR/(2.5π4^j) ≥ C₁/80.
- **Summation.** For j ≥ 4 the near intervals [x_j − R, x_j + R] ⊂ [0.75·2^j − 1, 1.25·2^j + 1] are pairwise
  disjoint, because 1.25·2^j + 1 < 1.5·2^j − 1. Summing,
  Σ_{case 1} H_j²/(20C₁4^j) + (C₁/80)·#(case 2) ≤ ‖g‖_{L¹(P)} < ∞. So case 2 occurs finitely often, and
  Σ_j H_j²4^{−j} < ∞, a contradiction. ∎

*Interpretation.* With (hΩ₁)′ ≤ C₁ (C₁ large), a spike of height H at 2^j costs the majorant Lebesgue mass
≥ (3π/16)H²/C₁ within distance 2^{j−2} of the spike. Heuristically the mass sits at scale H/C₁, but only the cruder
localization is proved. This is the converse of the sufficient condition "height² ≲ area" ((U1), [MNH (2.14)]). So
that condition is not an artefact of the Nazarov construction; any majorant meeting the hypotheses of [T1], with any
σ, needs it.

### 4.3 The example: proof of Theorem 4.0

**Lemma 4.4.** Let w_L(s) := min{L, log₊(1/|s|)}. Then E(w_L) ≤ C₀L for L ≥ 1. Equivalently, E(u_L) ≤ C₀/L.

*Proof.* w_L = φ(−log|s|) with φ 1-Lipschitz, so |w(s) − w(t)| ≤ min{L, |log|s/t||}. Also w(s) = w(t) when
|s|, |t| ≥ 1 or |s|, |t| ≤ e^{−L}. By symmetry, E = 2∬_{|t|<|s|}, and a nonzero integrand requires |t| < 1 and
|s| > e^{−L}.
- For e^{−L} < |s| ≤ e: ∫_ℝ min{L, |log|t/s||}²(s − t)^{−2} dt ≤ K/|s|, with K := ∫_ℝ log²|ρ|/(1 − ρ)² dρ < ∞.
  Integrating over s gives at most 2K(L + 1).
- For |s| > e and |t| < 1: w(s) = 0, and the contribution is at most ∫_{−1}^{1}log²(1/|t|) dt·2/(e − 1) = 8/(e − 1).

Hence E(w_L) ≤ 4K(L + 1) + 16/(e − 1) ≤ C₀L. ∎ Numerically (§6), E(w_L)/L increases to about 18 at L = 10, and the
increments E(w_{L+1}) − E(w_L) tend to 2π² ≈ 19.74.

*Proof of Theorem 4.0.*
- **Continuity and log integral.** Ω_♮ is continuous and ≥ 0. Since ∫u_L ≤ 2/L, ∫Ω_♮ dP ≤ Σ_j 2^j(2/j²)/(π(1 + (2^j − 1)²)) < ∞.
- **Energy.** Let k_j := 2^j u_{j²}(x − 2^j)/x = u_{j²}(· − 2^j)(1 + ρ_j), with ρ_j = 2^j/x − 1 on
  supp ⊂ [2^j − 1, 2^j + 1]. There ‖ρ_j‖_∞ ≤ 2^{1−j} and ‖ρ_j′‖_∞ ≤ 2^{2−j}. Then
  E(k_j) ≤ 2E(u_{j²}) + 2[2‖ρ_j‖²E(u_{j²}) + 8‖ρ_j‖‖ρ_j′‖∫u²] ≤ 4C₀/j² + O(4^{−j}). The k_j are nonnegative with
  disjoint supports, so cross terms are ≤ 0; by Fatou, E(Ω_♮/x) ≤ Σ_j E(k_j) < ∞.
- **No admissible majorant.** u_{j²} = 1 on |s| ≤ e^{−j²}. So Proposition 4.2 applies with H_j = 2^j and
  T_j = [2^j − e^{−j²}, 2^j + e^{−j²}], and Σ_j H_j²4^{−j} = Σ_j 1 = ∞. ∎

**Remark 4.5 (regularization does not help).** The energy theorem for p = ∞ is usually applied to ω_ε = e^{−P_ε∗Ω}.
The same obstruction survives. Let Ω_♯ := Σ_{j≥j₀} H_j min{1, L_j^{−1}log₊(r_j/|x − 2^j|)}, with H_j = 2^j/log j,
r_j = 2^j/j² and L_j = log r_j.
- The spike top is |x − 2^j| ≤ 1, where the value is H_j.
- ∫Ω_♯ dP ≲ Σ_j H_j r_j/(L_j4^j) ≈ Σ_j 1/(j³log j) < ∞.
- E(Ω_♯/x) ≲ Σ_j (H_j/2^j)²C₀/L_j ≈ Σ_j 1/(j log²j) < ∞, with the product estimate as above
  (‖ρ_j‖ ≤ 2/j², ‖ρ_j′‖ ≲ 2^{−j}).
- For every ε > 0, P_ε∗1_{[−1,1]}(x) = (1/π)[arctan((1 − x)/ε) + arctan((1 + x)/ε)] ≥ c(ε) := (2/π)arctan(1/(2ε)) > 0
  on [−1/2, 1/2]. So P_ε∗Ω_♯ ≥ c(ε)H_j on [2^j − 1/2, 2^j + 1/2] (and c(ε) ≥ 1/2 for ε ≤ 1/2).

Since Σ_j (c(ε)H_j)²4^{−j} = c(ε)²Σ_j 1/log²j = ∞, Proposition 4.2 rules out majorants of P_ε∗Ω_♯ − C as well,
for every ε > 0.

**What H2 does and does not say.** It says that the real-variable route "majorant Ω₁ ∈ L¹(P) with (hΩ₁)′ bounded
above, then [T1]" cannot prove the energy theorem in the form quoted in `NOTE.md` §1. For p = ∞ that theorem asserts
that ω_ε = e^{−P_ε∗Ω} is fully admissible for every ε > 0, and by Remark 4.5 the route fails for ω_{♯,ε}, for every
ε. H2 does **not** say that any of these weights fails to be admissible: the energy theorem says ω_{♯,ε} is fully
admissible, and that L^p_{ω_♮}, for p < ∞, contains functions with spectrum of arbitrarily small width. A real-variable
proof would have to avoid [T1] in this form, for instance by allowing (hΩ₁)′ to be large on a set of small P-measure,
or by using a different multiplier construction.

## 5. Weak points, dependencies, and comparison

1. **Interpretation of H1.** The INVALID verdict concerns the class as written: one-sided condition only inside the
   half-open blocks of [Va]. If the intended class uses closed blocks, or assumes Ω continuous, Fact (b) of §3.3 puts
   it inside V_{β,ext}^→, and Theorem 3.2 makes H1 VALID. The coordinator should decide which reading is meant. Both
   verdicts are proved here.
2. **Lemma R** (regularity-free form of [MNH §§2.5–2.7]) is the one place where I rely on my own reading of a long
   construction. I checked that F ≥ f uses only that maximal essential cells are long, and that the mass bound
   ∫F ≤ A₀δΣ|a|² comes from the tail identity Σ_{b∈t(a)}|S(b)| = 6|S(a)| and the cap size δ|a|². A hostile auditor
   should re-check these two lines. [Va] uses the same split (his Lemma 2 = Lemma R + Lemma 4), which supports this
   reading. The absolute constant A₀ is not computed.
3. **Black boxes, all published:** [T1] [MNH, Theorem 1]; [B] [BH, Lemma 1.1], with α(σ) < 1/2 as stated there; [K]
   and [CT], classical on the circle and transferred by x = tan(θ/2); and Smirnov's theorem.
4. **Lemma N** is proved in full generality (only "hΩ₁ − C₁x a.e. nonincreasing"). The linear-growth step (Step 1) is
   what makes the translation differences D_c integrable. Without it, [CT] could not be applied.
5. **Comparison with the written proof.** Not done. The blindness rules forbid reading `constructor_A.md`. For the
   coordinator, worth checking there: (i) whether the endpoint problem of §3.2 was noticed; (ii) how discontinuities
   are handled, compared with the shadow in Lemma 3.3; (iii) whether Lemma N is proved for general Ω₁ or only for
   Lipschitz hΩ₁; (iv) the normalization "Σ h_j² = ∞" in `NOTE.md` §5, which presumably means h_j = H_j/2^j, matching
   Σ H_j²4^{−j} = ∞ here.

## 6. Numerical sanity checks (`code_blind/`, nice -n 10, ≤ 2 threads, each run under 1 minute)

| Script | What it checks | Result (`*.txt`) |
|---|---|---|
| `shadow_check.py` | Lemma 3.3 on 200 random one-sided functions (maxima of left cusps, random β, κ) | worst ratio ∫_J Ω̃ / ∫_{J⁻∪J} Ω = **1.99** (lemma: ≤ 12); one-sided condition holds exactly; two-sided Hölder bound for Ω̃ holds to 9·10^{−16} |
| `energy_logspike.py` | Lemma 4.4, E(w_L) via FFT, L = 1, …, 10 | E(w_L)/L = 8.8, 12.4, 14.4, …, 17.9, 18.1, increasing to a limit; increments → 2π² ≈ 19.74, consistent with E(w_L) ≤ C₀L |
| `lemmaN_check.py` | Lemma N on random positive bump sums: f − P_y∗f − y·max(hf)′ ≤ 0 for y ∈ {0.01, 0.1, 1, 10} | max = **−3.6·10^{−5}** ≤ 0 |

These checks only test the statements numerically; they are not part of the proofs.

*Status: final (level 1).*
