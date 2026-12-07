STATUS (2026-12-07 17:55 UTC): COMPLETE. Verdicts: A1 VALID (complete proof, §1); A2 VALID (complete proof, §2). Literature for A2 in §3:
known in substance from Junk–Lacoin 2025, which is sharper, modulo the finiteness of p*. JL assert p* < ∞ in their abstract; we found no
proof of it in their text, and §2 supplies one.

# Blind reconstruction A (level 1) — target polymer-tails

Level: 1 (statements only). Inputs used: `blind_statements_A.md`, `NOTE.md` §§1–5, the source (HKLN, arXiv:2107.12738, TeX in
`data/src/P131/`), general literature downloaded to `/tmp/pt_blindA/`. Not opened: `constructor_A.md`, `NOTE.md` §6, any audit file,
`blind_statements_B.md`, `code_A/`. Hence the step "compare with the written proof" is left to the coordinator.

## 0. Conventions and elementary facts

Conventions of `NOTE.md` §2: γ simple random walk on ℤ^d (d ≥ 1 is enough below; the note has d ≥ 3), P_{x,s} its law with γ_s = x,
q_t^z = P_{0,0}(γ_t = z); ξ(x,t) i.i.d. under Q; w(x,t) = e^{βξ(x,t)}/c(β) (i.i.d., > 0, ⟨w⟩ = 1). For s ≤ t,

  Z^t_{y,s} := E_{y,s}[ ∏_{j=s}^{t} w(γ_j, j) ]   (starting site included),   Z^t := Z^t_{0,0},

Z^∞_{y,s} := lim_t Z^t_{y,s} (exists Q-a.s. in [0,∞): positive martingale in t, a tool we may use), Z := Z^∞_{0,0}, Φ := −ln Z ∈ (−∞, +∞]
(Φ = +∞ iff Z = 0). Weak disorder: Q(Z > 0) = 1. Throughout β > 0 (β ≠ 0 suffices; for β = 0, w ≡ 1 and Z ≡ 1).

(F0) *Mean one, locality.* Z^t_{y,s} is a measurable function of {ξ(x,j) : s ≤ j ≤ t}, and ⟨Z^t_{y,s}⟩ = 1 (Fubini: along a path the sites
(γ_j, j) have distinct times, so the weights on a path are independent with mean 1). Hence, by Fatou, ⟨Z^∞_{y,s}⟩ ≤ 1.

(F1) *Stationarity.* The i.i.d. field is invariant under space-time shifts, and Z^∞_{y,s} is the same measurable function of the shifted
field as Z^∞_{0,0}; so the family (Z^∞_{y+z, s+m})_{y∈ℤ^d} has the law of (Z^∞_{y,s})_{y∈ℤ^d}. Under weak disorder, Q(Z^∞_{y,s} > 0) = 1 for
all (y,s).

(F2) *Non-degeneracy.* If ξ is non-degenerate and β ≠ 0, w is non-degenerate with ⟨w⟩ = 1, so Q(w < 1) > 0 and Q(w > 1) > 0 (if, say,
Q(w < 1) = 0, then w − 1 ≥ 0 has mean 0, so w = 1 a.s.). Since {w < 1} = ∪_m {w ≤ e^{−1/m}} and {w > 1} = ∪_m {w ≥ e^{1/m}}, there are
δ > 0 and κ > 0 with

  p_− := Q(w ≤ e^{−δ}) > 0,   p_+ := Q(w ≥ e^{κ}) > 0,

and p_−, p_+ < 1 (otherwise ⟨w⟩ ≤ e^{−δ} < 1, resp. ⟨w⟩ ≥ e^{κ} > 1). δ, κ, p_± depend only on β and the law of ξ.

(F3) *Staying in a box (exact Dirichlet eigenfunction).* Let Λ_r := {x ∈ ℤ^d : |x|_∞ ≤ r}, ρ_r := cos(π/(2r+2)) and
A_n := {γ_j ∈ Λ_r for 0 ≤ j ≤ n−1}. Then P_{0,0}(A_n) ≥ ρ_r^n for all n ≥ 0.
*Proof.* f(x) := ∏_{i=1}^d cos(π x_i/(2r+2)) on Λ_{r+1} satisfies 0 ≤ f ≤ 1, f(0) = 1, f = 0 on Λ_{r+1} \ Λ_r (some |x_i| = r+1). For
x ∈ Λ_r all neighbours lie in Λ_{r+1}, and cos(a+h) + cos(a−h) = 2 cos a cos h gives (1/2d) Σ_{i,±} f(x ± e_i) = ρ_r f(x). Put
g_n(x) := E_x[f(γ_n) ∏_{j<n} 1_{Λ_r}(γ_j)] for x ∈ Λ_{r+1} (well defined: on the event, γ_n ∈ Λ_{r+1}). Then g_0 = f and, by induction,
g_n = ρ_r^n f on Λ_{r+1}: for x ∉ Λ_r and n ≥ 1 both sides vanish; for x ∈ Λ_r, g_n(x) = (1/2d) Σ_{i,±} g_{n−1}(x ± e_i) = ρ_r^{n−1}·ρ_r f(x).
Hence P_{0,0}(A_n) ≥ E_{0,0}[f(γ_n) 1_{A_n}] = g_n(0) = ρ_r^n. ∎
*Quantitative choice.* For 0 ≤ y ≤ 1, e^{−y} ≤ 1 − y + y²/2 ≤ 1 − y/2, so cos θ ≥ 1 − θ²/2 ≥ e^{−θ²} for 0 ≤ θ ≤ 1. With
r := max{1, ⌈π/√(2κ)⌉} we have θ = π/(2r+2) ≤ π/4 < 1 and (2r+2)² ≥ 4(r+1)² ≥ 2π²/κ, hence ρ_r ≥ e^{−θ²} ≥ e^{−κ/2}.

(F4) *Markov property at a fixed time n (quenched).* For t ≥ n and an event A ∈ σ(γ_0, …, γ_n),
E_{0,0}[1_A ∏_{j=n}^t w(γ_j, j)] = Σ_y P_{0,0}(A, γ_n = y) Z^t_{y,n}.

## 1. Claim A1 — VALID

**Statement.** β > 0, c(β) < ∞, ξ non-degenerate (no compact support, no weak disorder). There are C_A, u_A > 0 (depending on d, β, law
of ξ) with Q(Φ > u) ≥ ½ exp(−C_A u^{1+d}) for u ≥ u_A.

**Key idea.** Up to time L − 1 every path started at (0,0) stays in the space-time cone K_L := {(x,j) : 0 ≤ j ≤ L−1, |x|_1 ≤ j}, which has
≍ L^{d+1} sites. If all weights in K_L are ≤ e^{−δ}, every path pays e^{−δL}. What remains is the partition function started at time L. It
uses only the environment at times ≥ L, so it is independent of the cone event and has mean ≤ 1, and Markov's inequality controls it. No
re-entry problem arises, because the cone lies entirely before time L.

**Proof.** Fix an integer L ≥ 1 and let E := {w(x,j) ≤ e^{−δ} for all (x,j) ∈ K_L}; Q(E) = p_−^{|K_L|}. Since
#{x : |x|_1 ≤ j} ≤ (2j+1)^d ≤ (2L)^d for j ≤ L−1, |K_L| ≤ 2^d L^{d+1}.

Every nearest-neighbour path with γ_0 = 0 has |γ_j|_1 ≤ j, so (γ_j, j) ∈ K_L for 0 ≤ j ≤ L−1. Hence for t ≥ L, on E,

  Z^t = E_{0,0}[ ∏_{j=0}^{L−1} w(γ_j, j) · ∏_{j=L}^{t} w(γ_j, j) ] ≤ e^{−δL} M^t,   M^t := E_{0,0}[ ∏_{j=L}^{t} w(γ_j, j) ] = Σ_y q_L^y Z^t_{y,L}.

By (F0), M^t is measurable with respect to G_{≥L} := σ(ξ(x,j) : j ≥ L) and ⟨M^t⟩ = 1. Let M := liminf_t M^t (G_{≥L}-measurable;
⟨M⟩ ≤ 1 by Fatou). Since Z = lim_t Z^t a.s., on E we get Z ≤ e^{−δL} M. The event E is σ(ξ(x,j) : j ≤ L−1)-measurable, hence
independent of M. By Markov's inequality Q(M ≥ 2) ≤ ½, so

  Q(Z < 2e^{−δL}) ≥ Q(E ∩ {M < 2}) = Q(E) Q(M < 2) ≥ ½ p_−^{|K_L|}.

Given u > 0, take L := ⌈(u + ln 2)/δ⌉ (so L ≥ 1 and 2e^{−δL} ≤ e^{−u}). Then {Z < 2e^{−δL}} ⊂ {Z < e^{−u}} = {Φ > u}, and

  Q(Φ > u) ≥ ½ exp(−|K_L| ln(1/p_−)) ≥ ½ exp(−2^d L^{d+1} ln(1/p_−)).

For u ≥ u_A := max{ln 2, δ}: L ≤ (u + ln 2)/δ + 1 ≤ 2u/δ + u/δ = 3u/δ. Hence Q(Φ > u) ≥ ½ exp(−C_A u^{d+1}) with

  C_A := 2^d (3/δ)^{d+1} ln(1/p_−),   u_A := max{ln 2, δ}.  ∎

**Remarks.** (i) The proof uses only that w ≥ 0 are i.i.d. with mean 1 and Q(w < 1) > 0. It uses neither c(β′) < ∞ for β′ ≠ β, nor compact
support, nor weak disorder, nor d ≥ 3. In strong disorder (Z = 0 a.s.) the statement is trivial, and the proof covers it anyway. (ii) The same
bound holds for every finite horizon: Q(Z^t < e^{−u}) ≥ ½ exp(−C_A u^{d+1}) for t ≥ L (Markov applied to M^t). (iii) This is only the lower
bound (R−) of `NOTE.md` §2. It says nothing about the conjectured matching upper bound (R+). For ξ unbounded below the true tail can be
much heavier (e.g. Gaussian: lower the single weight w(0,0)), which is consistent with a lower bound.

## 2. Claim A2 — VALID

**Statement.** ξ non-degenerate, c(β) < ∞, weak disorder. There are c_C, C_C > 0 with Q(Φ < −u) ≥ c_C e^{−C_C u} for large u, and
⟨Z^l⟩ = ∞ for l > C_C. Hence (L) and (M) of `NOTE.md` §2 are false.

**Key idea.** Use a favourable thin tube Λ_r × {0, …, n−1}. Its cross-section (2r+1)^d is fixed and its length n ≍ u, so the cost is
p_+^{(2r+1)^d n} = e^{−O(u)}. The walk stays in the tube with probability ≥ cos(π/(2r+2))^n ≥ e^{−κn/2} (exact Dirichlet eigenfunction),
while it collects e^{κn}. The net gain e^{κn/2} beats any bounded ratio sup w / (2d): following a single path would not work for bounded
small-β weights. The downstream partition functions at the finitely many exit points use only times ≥ n, so they are independent of the
tube. Weak disorder makes their minimum ≥ η > 0 with probability ≥ ½, uniformly in n by stationarity.

**Proof.** Let κ, p_+ be as in (F2), r := max{1, ⌈π/√(2κ)⌉}, so ρ_r ≥ e^{−κ/2} by (F3). By (F1) and weak disorder,
m_n := min_{y ∈ Λ_{r+1}} Z^∞_{y,n} is a.s. positive (a minimum of finitely many a.s. positive variables), and its law does not depend on n.
So there is η ∈ (0,1] (depending on d, β, law of ξ) with Q(m_n ≥ η) ≥ ½ for all n.

Fix n ≥ 1 and let F := {w(x,j) ≥ e^{κ} for all x ∈ Λ_r, 0 ≤ j ≤ n−1}; Q(F) = p_+^{(2r+1)^d n}. For t ≥ n, dropping all paths that leave Λ_r
before time n (all weights are ≥ 0) and using (F4):

  Z^t ≥ E_{0,0}[ 1_{A_n} ∏_{j=0}^{n−1} w(γ_j, j) ∏_{j=n}^{t} w(γ_j, j) ] ≥ 1_F e^{κn} Σ_{y ∈ Λ_{r+1}} P_{0,0}(A_n, γ_n = y) Z^t_{y,n}.

On A_n, γ_n ∈ Λ_{r+1}, so the sum ranges over finitely many y. Letting t → ∞ (each Z^t_{y,n} → Z^∞_{y,n} a.s.) gives

  Z ≥ 1_F e^{κn} P_{0,0}(A_n) m_n ≥ 1_F (e^{κ} ρ_r)^n m_n ≥ 1_F e^{κn/2} m_n.

F is σ(ξ(x,j) : j ≤ n−1)-measurable and m_n is σ(ξ(x,j) : j ≥ n)-measurable, so they are independent, and

  Q(Z ≥ η e^{κn/2}) ≥ Q(F) Q(m_n ≥ η) ≥ ½ p_+^{(2r+1)^d n}.

Given u ≥ 0, take n := ⌈(2/κ)(u + ln(1/η))⌉ + 1. Then η e^{κn/2} > e^u and n ≤ (2/κ)(u + ln(1/η)) + 2, so for all u ≥ 0

  Q(Φ < −u) = Q(Z > e^u) ≥ c_C e^{−C_C u},   C_C := (2/κ)(2r+1)^d ln(1/p_+),
                                              c_C := ½ exp(−(2r+1)^d ln(1/p_+) [2 + (2/κ) ln(1/η)]).

*Moments.* For l ≥ C_C: ⟨Z^l⟩ = ∫_0^∞ l s^{l−1} Q(Z > s) ds ≥ l c_C ∫_1^∞ s^{l−1−C_C} ds = ∞. In particular ⟨Z^l⟩ = ∞ for l > C_C. ∎

**Consequences for (L) and (M).** HKLN work with compactly supported non-degenerate ξ and α_dλ < 1. That region is contained in weak
disorder, and compact support gives c(β) < ∞. In d ≥ 3 the region is non-empty: λ(β) → 0 as β → 0 and π_d < 1. So A2 applies there:
- (L) is false. Its upper half Q(Φ < −u) ≤ exp(−c u^{1+d/2}) would contradict c_C e^{−C_C u}, since u^{1+d/2}/u → ∞. Indeed no bound
  exp(−c u^{γ}) with γ > 1 holds. (Its lower half is true and weaker than A2.) The density reading of HKLN is refuted too: a density bound
  f_Φ(−v) ≤ exp(−c v^{1+d/2}) for large v would integrate to Q(Φ < −u) ≤ exp(−c′ u^{1+d/2}).
- (M) is false: ⟨Z^l⟩ = ∞ for every l > C_C, so ln⟨Z^l⟩ ≍ l^{1+2/d} fails. HKLN's remark that "only a finite number of moments is
  finite" (made for Gaussian ξ) therefore holds for every non-degenerate ξ in weak disorder.
- Both hypotheses are needed: in strong disorder Z = 0 a.s., so Q(Φ < −u) = 0; for β = 0, Z ≡ 1.

**By-product: finiteness of the Junk–Lacoin exponent.** Let W := lim_t E_{0,0}[∏_{j=1}^t w(γ_j,j)], so Z = w(0,0) W. The same proof with
the tube Λ_r × {1, …, n} (stay in Λ_r for times 0..n, probability ≥ ρ_r^{n+1}) gives Q(W > e^u) ≥ c′ e^{−C_C u}, hence ⟨W^p⟩ = ∞ for
p ≥ C_C. With W_n := E_{0,0}[∏_{j=1}^n w(γ_j,j)], Fatou gives sup_n ⟨W_n^p⟩ ≥ ⟨W^p⟩ = ∞, so p*(β) := inf{p : sup_n ⟨W_n^p⟩ = ∞} ≤ C_C < ∞
throughout weak disorder. (In strong disorder p* = 1 trivially.)

## 3. Literature for A2 (what is already known)

1. **HKLN (the source), concluding remark 3.** For Gaussian ξ "only a finite number of moments for Z is finite", hence they expect an
   exponential left tail. For ξ unbounded above, a single path suffices. Fix the straight path j ↦ j e_1. Then
   Z ≥ (2d)^{−n} ∏_{j<n} w(j e_1, j) · Z^∞_{n e_1, n}. Independence and Jensen (⟨(Z^∞)^l⟩ ≥ ⟨Z^∞⟩^l > 0 in weak disorder) give
   ⟨Z^l⟩ ≥ [(2d)^{−l} c(lβ)/c(β)^l]^n ⟨Z^∞⟩^l. This tends to ∞ as n → ∞ once ln c(lβ) − l ln c(β) > l ln(2d). Since
   (1/l) ln c(lβ) → β·ess sup ξ, that happens for large l iff β·ess sup ξ − ln c(β) > ln(2d). It always holds when ξ is unbounded above.
   It fails for compactly supported ξ at small β, which is exactly the HKLN regime. There one path gains at most (sup w/(2d))^n → 0, and
   the tube of §2 is needed: the walk stays in the tube with probability ≥ ρ_r^n, and (e^κ ρ_r)^n ≥ e^{κn/2} → ∞.
2. **S. Junk, H. Lacoin, *The tail distribution of the partition function for directed polymers in the weak disorder phase*, Comm. Math.
   Phys. 406 (2025), Paper No. 48; arXiv:2405.04335.** We read the TeX of the final arXiv version in /tmp; numbering below is the arXiv one.
   The arXiv HTML page has the same numbering. `NOTE.md` §3 cites "(2.2)", "(2.5)" and "Corollary 2.4(ii)"; this looks like another
   version's numbering, and the coordinator may want to align it.
   - Assumption (2.3): ⟨e^{βξ}⟩ < ∞ for all β ≥ 0. No assumption on the lower tail of ξ. This is stronger than A2's c(β) < ∞, but compact
     support qualifies.
   - Definition (2.6): p*(β) := inf{p > 0 : sup_n ⟨W_n^p⟩ = ∞}.
   - Theorem 2.1: in weak disorder, Q(sup_n W_n > u) ≍ Q(sup_{n,x} Ŵ_n(x) > u) ≍ Q(W_∞ > u) ≍ u^{−p*(β)}.
   - Corollary 2.8(ii): p*(β) ≥ 1 + 2/d. Corollary 2.11: p* = q* in weak disorder.
   - The abstract and introduction state p*(β) ∈ [1+2/d, ∞).

   Consequence for compactly supported ξ, using Z = w(0,0)·W with w(0,0) ∈ [e^{−D}, e^{D′}] independent of W:
   Q(Φ < −u) = Q(Z > e^u) ≍ e^{−p*(β) u}. Also ⟨Z^l⟩ < ∞ iff l < p*(β): Fatou gives ⟨W^l⟩ ≤ sup_n ⟨W_n^l⟩ < ∞ for l < p*, and the tail
   gives ⟨W^{p*}⟩ = ∞. This is sharper than A2, since it gives the exact exponential rate p* and the matching upper bound.
   **So the refutation of (L) and (M) is known (Junk–Lacoin 2025), given p* < ∞.**

   Caveat (checked): we found no proof of p*(β) < ∞ in the JL text. Their Corollary 2.6, the lower bound Q(sup_n W_n ≥ A) ≥ cA^{−p*}, is
   proved by letting p ↓ p* through exponents with sup_n⟨W_n^p⟩ = ∞, which presupposes that such p exist. For ξ unbounded above, finiteness
   follows from item 1. For upper-bounded ξ, including the compact-support case of the conjecture, it needs an argument. The by-product
   of §2 supplies one, with the explicit bound p*(β) ≤ C_C = (2/κ)(2r+1)^d ln(1/p_+).
3. **Other properties of p\*** (we checked these only for finiteness). Junk, *Fluctuations of partition functions … beyond the L²-phase*
   (arXiv:2202.02907) proves p* ≥ 1 + 2/d for bounded-above ξ. Junk, *Local limit theorem … beyond the L²-phase* (arXiv:2307.05097,
   JEMS 2025) shows in Thm 1.2(ii) that p* is strictly decreasing for finitely supported ξ, and its proof uses p*(β) − ε as a real number.
   Zygouras' review (arXiv:2401.01757, SPA 2024, §on L^p-moments) restates these. None of them states or proves p* < ∞ explicitly.
4. **Searches.** OpenAlex works citing HKLN (W3186795253): three 2026 preprints (arXiv:2605.09377, 2605.23222, 2611.02998). Their TeX
   (grepped) contains nothing on (L), (M) or (R−). The first two contain only Talagrand-type bounds Q(Z < e^{−u}) ≤ c e^{−u²/c} for
   Gaussian noise in the semi-discrete model: (R+)-type upper bounds with exponent 2, not relevant to A2. arXiv:2605.23222 cites JL 2025
   (their bibitem [JL25]) only as "lower tail estimates in the general case".
   OpenAlex works citing JL (W4407152963): 11 works, titles screened, none on this question. Two web searches turned up nothing further.
   **Status of A2: KNOWN in substance (JL 2025, sharper).** We found no written instance of the elementary tube proof, of the version
   needing only c(β) < ∞ (JL need all exponential moments), or of an explicit proof that p* < ∞ for bounded environments. These are
   "new as far as we can tell", but elementary and plausibly folklore.

Heuristic remark (not a claim): the HKLN exponent 1 + d/2 is what a favourable region of diffusive width ≍ √u and duration ≍ u costs
(volume u^{1+d/2}). A tube of width O(1) suffices, because staying in a fixed box costs only a constant rate −ln ρ_r per step, and the
favourable weights pay for that rate once r is large. So the cost is linear in u.

## 4. Numerics (evidence only)

`code_blindA/check_box.py` runs in under 1 s, single-threaded. It checks two inputs:
- (F3): exact dynamic programming for P(A_n), d = 1, 2, 3, r = 1, 2, 4, 8, 1 ≤ n ≤ 81. min_n P(A_n)/ρ_r^n = 1/ρ_r > 1, attained at
  n = 1 where P(A_1) = 1 (e.g. 1.4142 for r = 1). The empirical decay rate matches −ln ρ_r, e.g. 0.14384 vs 0.14384 for r = 2. For r = 8
  in d = 2, 3 the rate has not converged by n = 81 (0.0129–0.0148 vs 0.0153), as expected from the spectral gap.
- The cone count |K_L| ≤ 2^d L^{d+1} for d ≤ 3, L ≤ 8.

The proofs do not rely on these checks.

## 5. Summary for the coordinator

- **A1: VALID.** The light cone K_L of the first L time steps contains every path. Making all its ≤ 2^d L^{d+1} weights ≤ e^{−δ} costs
  p_−^{|K_L|}. On that event Z ≤ e^{−δL} M, where M is the partition function restarted at time L, independent of the cone, with
  ⟨M⟩ ≤ 1. Markov gives Q(M < 2) ≥ ½. Take L ≍ u/δ.
  C_A = 2^d(3/δ)^{d+1} ln(1/p_−), u_A = max{ln 2, δ}. No weak disorder, no compact support, any d.
- **A2: VALID.** Make the tube Λ_r × [0, n) favourable (w ≥ e^κ), at cost p_+^{(2r+1)^d n}. The Dirichlet eigenfunction
  ∏cos(πx_i/(2r+2)) gives P(stay) ≥ cos(π/(2r+2))^n ≥ e^{−κn/2}. In weak disorder the downstream minimum over the exit layer Λ_{r+1}
  is ≥ η with probability ≥ ½, independent of the tube and uniformly in n. Take n ≍ 2u/κ.
  C_C = (2/κ)(2r+1)^d ln(1/p_+). Moments ⟨Z^l⟩ = ∞ for l ≥ C_C. (L) and (M) are false, in the tail and in the density readings.
  Known in substance from JL 2025 Thm 2.1 (with p* < ∞, which our argument proves).
- The comparison with `constructor_A.md` is not done here (blindness rule).
