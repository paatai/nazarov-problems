# Constructor D — factory-moments / N186: sufficiency half of the local characterization, 0 < α < 1

Curated by Paata Ivanisvili

Continuation run, 2026-12-20. Tags: [proved] (complete proof written here, not audited),
[conditional on X], [numerical], [failed], [to prove]. Nothing in this file has been audited or blind-reconstructed.

## Status summary (read this first)
The coordinator stopped this attack early, about 35 minutes after it began. A preprint [L] claims the opposite of the target
statement (see the note below). **No sufficiency theorem was proved.** What is written here: (a) the regularity lemma of step (1) of the
suggested route, proved in a sharper form, with constant 1 and including the endpoints: e_n(f;·) is already Δ_n-regular, so the maximal
envelope e*_n is not needed (Lemma D1, Corollary D2) [proved]; (b) a general necessary condition on any consistent sandwich: the gaps
T_n = h_n − g_n decrease in the Bernstein order. For barrier-type sandwiches g_n, h_n = Q_n ∓ c·B_nΦ_n this condition involves only
the barrier and not the approximants (Lemma D3) [proved]; (c) the plain cumulative barrier Φ = Σ_{i≥l} e_{2^i}(f;·) of step (2)
violates that condition for a single narrow bump (Proposition D4: route [failed]; proof given as a sketch). Steps (3)–(4)
(consistent localized sandwiches), the endpoint analysis and the pointwise analogue were not reached and are **not** claimed.

## Note on [L]
[L] = C. D. Long, *Stopping-time moments of Bernoulli factories*, preprint 2612.01357v1 (12 Dec 2026, hexagonmath.org/abs/2612.01357v1;
unrefereed, primarily AI-generated text, independent review pending). As relayed by the coordinator (I have **not** read or checked [L]),
its Theorem 2.5 / Proposition 2.7 claim that **the sufficiency half of Conjecture D fails for every α > 0**. The claimed counterexample is
a continuous target that satisfies sup_p Σ_ℓ 2^{ℓα} e_{2^ℓ}(f;p) < ∞, yet every factory for it has an infinite α-th moment on a residual
subset of an interior interval. Its Proposition 2.4 claims the necessity half for α < 1, endpoints included. The target claim of this
file is therefore claimed false in [L]. Nothing proved below contradicts [L]: Lemmas D1–D3 are general facts, and Proposition D4 is a
negative result about one route. The heuristic remark in §4 is consistent with [L].

## 0. Notation
q ≥ 1, M > 0, Π_q = polynomials of degree ≤ q, Δ_n(p) = max{√(p(1−p)/n), 1/n},
e_n(f;p) = min_{P∈Π_q} sup_{y∈[0,1]} |f(y) − P(y)| (1 + |y−p|/Δ_n(p))^{−M} (the minimum exists: the inner sup is a convex coercive function
of P on a finite-dimensional space; constructor_A §2). [BF] = `paper/bernoulli-factory/main.tex`; [BF, Lemma 2.2]: (b) Δ_n(y) ≤ Δ_n(x) + |y−x|,
(c) Δ_{2n} ≤ Δ_n ≤ 2Δ_{2n}; both hold on all of [0,1], endpoints included. B_nΦ = Σ_k Φ(k/n) p_{n,k}; c^{(n)}_k = degree-n Bernstein coefficient;
H_{2n,n}(k,·) = hypergeometric law ([BF, Lemma 2.1]).

## 1. Step (1): regularity of the local numbers

**Lemma D1** [proved]. For every bounded f, q ≥ 1, M > 0, n ≥ 1 and p, y ∈ [0,1]:
  e_n(f;y) ≤ (1 + |y−p|/Δ_n(p))^M · e_n(f;p).

*Proof.* Let P attain e_n(f;p) and t := |y−p|/Δ_n(p). For z ∈ [0,1] put u := |z−y|/Δ_n(y). By [BF, Lemma 2.2(b)],
Δ_n(y) ≤ Δ_n(p) + |y−p| = (1+t)Δ_n(p), hence |z−p|/Δ_n(p) ≤ |z−y|/Δ_n(p) + t ≤ u(1+t) + t, i.e.
1 + |z−p|/Δ_n(p) ≤ (1+u)(1+t). Therefore
|f(z) − P(z)|(1+u)^{−M} ≤ e_n(f;p)(1 + |z−p|/Δ_n(p))^M (1+u)^{−M} ≤ (1+t)^M e_n(f;p).
Take the sup over z; the left side is then ≥ e_n(f;y) (P is a competitor at y). ∎

**Corollary D2** [proved]. (a) For M' ≥ M the maximal envelope e*_n(p) := sup_y e_n(f;y)(1 + |y−p|/Δ_n(p))^{−M'} equals e_n(f;p)
(take y = p for ≥; Lemma D1 for ≤). So step (1) of the suggested route holds with C = 1 and the envelope is superfluous.
(b) e_{2n}(f;p) ≤ e_n(f;p) ≤ 2^M e_{2n}(f;p). *Proof:* Δ_{2n} ≤ Δ_n gives weight_{2n} ≤ weight_n; Δ_n ≤ 2Δ_{2n} gives
1 + |y−p|/Δ_{2n} ≤ 2(1 + |y−p|/Δ_n), i.e. weight_n ≤ 2^M weight_{2n}; minimize over P.
(c) Two-sided form: with HNP Lemma 12 (Δ_n(p)/Δ_n(y) ≤ 2(1 + |y−p|/Δ_n(p)), constructor_A (Δ)(ii)), Lemma D1 with p, y swapped gives
e_n(f;p) ≤ (1 + |y−p|/Δ_n(y))^M e_n(f;y) ≤ 2^M (1+t)^{2M} e_n(f;y), t = |y−p|/Δ_n(p).

*Caveat.* D1 is regularity at the single scale Δ_n. The cumulative sum Σ_{i≥l} e_{2^i}(f;·) is regular only at the finest scale present,
not at the scale Δ_{2^l}; see Proposition D4.

## 2. A barrier-only necessary condition

**Lemma D3** [proved]. (a) If g_n, h_n satisfy (iv) of HNP Result 3 along n, 2n, then T_n − T_{2n} ∈ B^+_{2n}, where T_n := h_n − g_n.
(b) If, moreover, g_n = Q_n − c·B_nΦ_n and h_n = Q_n + c·B_nΦ_n (c > 0, arbitrary Q_n ∈ Π_n, Φ_n ≥ 0), then for every 0 ≤ k ≤ 2n:
  Σ_j H_{2n,n}(k,j) Φ_n(j/n) ≥ Φ_{2n}(k/2n),
whatever the approximants Q_n are.
*Proof.* (a) T_n − T_{2n} = (h_n − h_{2n}) + (g_{2n} − g_n), a sum of two elements of B^+_{2n}. (b) T_n = 2c·B_nΦ_n; by elevation
[BF, Lemma 2.1(a)] the k-th degree-2n coefficient of T_n − T_{2n} is 2c(Σ_j H_{2n,n}(k,j)Φ_n(j/n) − Φ_{2n}(k/2n)); apply (a). ∎

So in steps (2)–(3) of the suggested route the barrier must be "supermedian" under one hypergeometric averaging step at every degree,
by itself. The approximants Q_n cannot help, because the upper and lower conditions enter with opposite signs.

## 3. The plain cumulative barrier fails

**Proposition D4** (route [failed]; proof below is a sketch, not checked in full). Let Φ_n(x) := Σ_{i≥l} e_{2^i}(f;x) for n = 2^l, the
plain cumulative barrier of step (2) (so Φ_{2n} = Φ_n − e_n(f;·)). Then the condition of Lemma D3(b) fails for single narrow bumps:
for f = ½ + a ψ((y−½)/w) (ψ a smooth bump, supp ψ ⊂ (−1,1), ψ(0) = 1, 0 < a ≤ ¼) and n = 2^l ≈ 1/w, the left side at the coefficient
k with k/2n nearest to ½ is O(a), while the right side is ≳ a log(1/w). Hence no constant multiple of the plain cumulative
barrier gives a consistent sandwich uniformly over the class {sup_p Σ_ℓ 2^{ℓα} e_{2^ℓ}(f;p) < ∞} (the failure ratio is unbounded as
w → 0, and both sides are homogeneous in a).

*Sketch.* (i) Lower bound at the centre: if Δ_{2^i}(x) ≥ C_q w and |x − ½| ≤ Δ_{2^i}(x)/2, then e_{2^i}(f;x) ≥ c_{q,M} a. The window
|y−x| ≤ Δ_{2^i}(x) carries weight ≥ 2^{−M} and contains the bump. A degree-q polynomial that is within ε of ½ off an interval of relative
length O(w/Δ) is within (1 + O(q²w/Δ))ε of ½ on the whole window (Remez inequality), so a − ε ≤ (1+o(1))ε. With x = k/2n, |x − ½| ≤ 1/(4n),
this applies to all i with l ≤ i ≤ min{2l, log_4(1/(C_q²w²))} − O(1), about l/2 ≈ ½ log_2(1/w) levels when n ≈ 1/w. So Φ_{2n}(x) ≳ a log(1/w).
(ii) Upper bound off the centre: for |y − ½| ≥ 2w, P ≡ ½ gives e_{2^i}(f;y) ≤ a (2Δ_{2^i}(y)/|y−½|)^M (constructor_A §7). With M > 1, averaging over
J/n ~ H_{2n,n}(k,·), whose spread is ≍ Δ_n(½) ≍ n^{−1/2}, gives E e_{2^i}(f;J/n) ≲ a 2^{−(i−l)/2} + a P(|J/n − ½| < 2w). The last probability
is O((nw + 1)n^{−1/2}) = O(n^{−1/2}) for n ≈ 1/w, so it is summable against the ≲ log(1/w) unresolved levels; levels with Δ_{2^i} ≲ w
contribute O(a) in total. So E Φ_n(J/n) = O(a). ∎ (sketch)

This makes precise constructor_A's remark (§7, D1) that "one averaging step at scale Δ_n flattens peaks of width Δ_m ≪ Δ_n". A working
barrier must be smoothed at scale Δ_n with heights that decrease in n, as in constructor_A Lemma B1. That costs (w/δ)^α at distance δ from
a bump of width w, whereas the local condition charges (w/δ)^{2α}.

## 4. Remark (heuristic, no claim) — consistent with [L]
For bump configurations with Σ_j (w_j/δ_j)^{2α} < ∞ = Σ_j (w_j/δ_j)^{α} (δ_j = distance from p to the j-th bump), the local condition can
hold while every known localized barrier (constructor_A Lemma B1, and the plain cumulative barrier by D4) has an infinite moment cost. If
the (w/δ)^α loss is forced for every consistent sandwich, such configurations, placed densely in an interval, would give a counterexample to
sufficiency of the type claimed in [L] ("infinite moment on a residual set"). [to prove]; not pursued, per the coordinator's stop instruction.

## 5. Ledger (constructor D)
| id | claim | tag |
|---|---|---|
| D1 | e_n(f;y) ≤ (1+\|y−p\|/Δ_n(p))^M e_n(f;p), all p, y ∈ [0,1] (endpoints included), constant 1 | [proved] |
| D2 | envelope e*_n = e_n for M' ≥ M; e_{2n} ≤ e_n ≤ 2^M e_{2n}; two-sided regularity | [proved] |
| D3 | consistency forces T_n − T_{2n} ∈ B^+_{2n}; for barrier sandwiches, a condition on the barrier alone | [proved] |
| D4 | plain cumulative barrier Σ_{i≥l} e_{2^i} violates D3(b) for a narrow bump (ratio ≍ log(1/w)) | route [failed] (sketch) |
| S | sufficiency of sup_p Σ_ℓ 2^{ℓα} e_{2^ℓ}(f;p) < ∞ for (U_α), 0 < α < 1 (steps (3)–(4)) | not proved; **claimed false in [L]** |
| S′ | the same for f whose irregularity lies in a compact subinterval of (0,1) | not proved; claimed false in [L] (interior counterexample) |
| P | pointwise analogue (finite sum at every p ⇒ (P_α)) | not attempted |
| H | §4 heuristic: the (w/δ)^α loss of localized barriers is forced | [to prove] |

No code was written (`code_D/` not created). No numerics were run.
