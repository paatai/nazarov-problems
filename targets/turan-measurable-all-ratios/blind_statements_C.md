Curated by Paata Ivanisvili

# N129, measurable sets, all ratios: statements for a blind reconstruction (Setting and Claims only)

## Setting

n >= 1, m = n-1. p(t) = sum_{j=1}^{n} c_j e^{i lambda_j t}, lambda_1 < ... < lambda_n real, c_j complex (repeated frequencies: functions
t^k e^{i lambda t}; all claims extend by continuity). I is a bounded interval, E a measurable subset of I, |E| = Lebesgue measure > 0.
GM_E(p) = exp( (1/|E|) int_E log|p| dt ) <= sup_E|p|.  Gaps: mu_j = lambda_{j+1} - lambda_j. Spread: S = lambda_n - lambda_1.
Target (T4): sup_I|p| <= (4|I|/|E|)^{n-1} e^{o(n)} sup_E|p|, uniformly in E and the frequencies, for a fixed ratio |E|/|I|.

## Claims

**Theorem U (absolute constant 21, all n, all measurable sets, all ratios, all real frequencies).**
  sup_I |p| <= (21 |I| / |E|)^{n-1} GM_E(p) <= (21 |I| / |E|)^{n-1} sup_E |p|.

**Theorem G (constant 4, no large gaps, any spread).** Let n >= 2 and mu_j <= 2.19/|I| for all j. Then for every measurable E in I
  sup_I |p| <= n (49/60)^{1/2} (4|I|/|E|)^{n-1} sup_E |p|.

**Theorem S (symmetric lists).** Let n >= 2, lambda_j + lambda_{n+1-j} = c for all j, and mu_j <= pi/|I| for all j. Then for every measurable E in I
  sup_I |p| <= (49/60)^{1/2} (4|I|/|E|)^{n-1} sup_E |p|.

**Theorem F (all lists).** With K = sum_j ( ceil(mu_j|I|/2.19) - 1 ) <= (|I|/2.19) * (sum of the gaps larger than 2.19/|I|):
  sup_I |p| <= (n+K)(4|I|/|E|)^{n-1+K} sup_E |p|.
So (T4) holds for all families of lists in which the gaps larger than 2.19/|I| have total length o(n/|I|).

**Lemma Z (refined zero count).** Let all c_j be different from 0, alpha < beta, l = beta - alpha, and let N be the number of zeros of p (with multiplicity) in
the vertical strip alpha < Re z < beta. For real x let ang_j(x) in [0,pi] be the angle between c_{j+1}e^{i lambda_{j+1}x} and c_j e^{i lambda_j x}. Then
2 pi N <= sum_{j=1}^{n-1} [ mu_j l + ang_j(alpha) + ang_j(beta) ].

**Corollary Z1.** (Langer) N <= n-1 + S l/(2 pi). If all gaps of the list are <= pi/l, then no p != 0 in the span has more than n-1 zeros in an open vertical strip of
width l; so det( e^{i lambda_j T_k} ) is different from 0 for all distinct complex T_1,...,T_n in such a strip.

**Proposition M (moving zeros).** Let all gaps be <= h, L > 0, hL <= 2.19, let t^ be n-2 points of [0,L], and for s in [0,L] let q_s be the function of the span
(unique up to a factor) that vanishes on t^ and at s. Then for 0 <= x* < x <= L the function s -> |q_s(x)/q_s(x*)| decreases on (x*,x) and increases on (x,L].

The only results that are quoted: Turan's lemma for two intervals with the constant 4e (for U), the exact interval theorem sup_I|p| <= (49/60)^{1/2}(4|I|/|J|)^{n-1} sup_J|p|, J an
interval (`turan-exact-l2/constructor_A.md`, (1.2); for G, S, F), and Goluzin's inequality for univalent functions (for G).
