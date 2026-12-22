Curated by Paata Ivanisvili

# SKETCH — N203, order of log T(n) for fixed deletion probability

Started 04:40 PT, 22 December 2026. This file is updated as the work goes on; the newest part is at the end.

Goal of the task: narrow the gap c(log n)(log log n) <= log T(n) <= C_q (log n)^3 (log log n)^6 by a power of log n:
(a) an upper bound with exponent 2 or 2 + o(1), or (b) a lower bound (log n)^{1+c}.

## 0. Literature after October 2026 (04:45 PT)

- arXiv (newest first, queries "trace reconstruction", "deletion channel", "insertion-deletion reconstruction",
  "separating words", "k-deck"): nothing on the worst-case problem after the three manuscripts of September/October 2026.
  New and relevant only indirectly: arXiv:2612.21244 (superpolylogarithmic lower bound for separating words, 13 Dec 2026),
  arXiv:2612.13417 (separating words with O(n^{1/4+o(1)}) states, 8 Dec 2026), arXiv:2610.41110 (deck reconstruction for
  restricted classes). To be looked at for (b) and for the deck connection, not for the order of log T(n).
- DataCite: the two upper-bound manuscripts (DOIs 10.83295/argy-99np, 10.83295/wutv-gb4e, records of 31 Oct 2026) and BVW.
  Nothing else.
- Web: a manuscript version of Burudgunte–Valiant–Wang of 2 November 2026 is mentioned on a formalization site; the
  statement is the same (exp(p^{-7/3}(log n)^c)). A seminar abstract (23 Oct 2026) calls n^{log log n} "almost matching".
- Verdict: the gap on the sheet is the current state.

## 1. Where the cube comes from in UB1 (read 04:45–05:05 PT)

Notation of UB1: stage j has a probe (a k-point correlation of bits of one trace, latest anchor at the first difference d)
whose difference generating function H_j satisfies |H_j(e^{-a_j+iθ})| >= e^{-B_j} for some |θ| <= 5a_j.

- Scale step: a_{j+1} ≈ q a_j^2. Reason: the new probe multiplies 2-4 copies of the old one with phases e^{iθ_s m_s},
  |θ_s| up to 10^4 a_j (the old pivot only carries information on an arc of angular size ≈ a_j of the unit circle,
  by the Poisson kernel). A statistic of the trace can only use generating-function values in the retention disc
  |w - q| <= p, which near w = 1 is the parabola η >= φ^2/(2p) (η = radial damping, φ = angle). So phases of size a_j
  need damping of size a_j^2 on the gaps. This is the CLT: a window of length L is blurred by √L.
  Hence log(1/a_j) doubles at each step, and there are b ≈ log_2(log n) steps.
- Cost step: B_{j+1} = 8 B_j. Here 8 ≈ 6 + 1.2 + margin:
  * 6: in the phase test all products of 2, 3 or 4 Fourier values agree up to Λ = e^{-6B}. The 4-products of the chain
    d_j - d_{j-1} contain two reference pairs, each with deficit <= R = G/M, where G <= 1.003 is the Poisson-averaged
    deficit and M ≈ 0.21–0.42 is the minimal weight of a vertex cover (Cauchy weights). So 2R can be up to ≈ 5–6.
  * 1.2: the Gaussian mask of width σ = (2.4B)^{1/2}/t must be written as a superposition of e^{(-t+iω)Y}; the tilt
    costs e^{t^2σ^2/2r}·(...) <= e^{1.203B}. The width is forced by the spread of the next pivot angle (weight f(u)).
- The final interpolation (masks expanded by their compact Fourier representations) costs again
  Σ_h 4^{b-h}·(R_h/t_h)·B_h = 8^b·poly(b): 4 copies per step, times R/t = 2 per level (R_h must absorb the phases of up
  to 4^{b-h} overlapping masks), times the growth of B.
- So log T ≈ B_b ≈ 8^b = (log n)^{log_2 8} = (log n)^3. In the companion UB2 the factor is 7.98 (exponent 2.997).

Heuristic consequence: for this whole paradigm the exponent is log_2(cost factor per squaring of the scale). The scale
squaring is forced by the parabola. The cost factor is at least the order r of the invariant that is needed
(power spectrum r = 2, bispectrum r = 3), because each Fourier value may have deficit ≈ 1 (|F|, |G| ≈ e^{-E} on the
whole arc). So the method cannot give less than (log n)^{1} and gives (log n)^{log_2 3} ≈ (log n)^{1.585} at best if
bispectra always suffice and nothing else is lost; the present losses (cover weight M < 1/2, the 4-product chain,
the tilt) give 8.

Mirror image in the lower bound QLB: one step of depth b doubles log N b times and multiplies the number of factors of
the old score by 2^b (forced binary subtree: every odd vertex has at least 2 active children). So the cost per doubling
is exactly 2, and the gain is only additive (N^{-1/4} per level from the shared displacement of two siblings), which
gives d ≈ c·log log n. A lower bound (log n)^{1+c} would need a construction in which every odd vertex needs at least 3
active children per doubling of log N (bispectrum-hard pairs at every scale): cost per doubling 3 would give
log T ≈ (log n)^{log_2 3}.

## 2. Plan (05:05 PT)

1. Read QLB Sections 5–7 to see exactly why two active children survive (2-point correlation of the sign pattern under a
   shared displacement V and independent displacements H_u), and whether a sign pattern can be chosen whose shared
   2-point terms also cancel (then at least 3 children per odd vertex).
2. In parallel: can the per-step cost of UB1 be lowered below 8 (bispectrum chain with deficit sum 3 + o(1); tilt o(1))?
   Even a factor 6 would give exponent log_2 6 = 2.58 < 3, a power improvement.
3. At least one idea in the opposite direction (could log T be (log n)^{1+o(1)}?).
