# Blind reconstruction B — heat-smoothing-real (N213), second pass, level 1

Curated by Paata Ivanisvili.

Level 1: only the statements R1–R5 of `blind_statements_B.md` were used. Read: `targets/ROLES.md`, `blind_statements_B.md`,
`NOTE.md`, `AUDIT.md` (it contains only first-pass material), `paper/heat-smoothing-real/main.tex`. Not read: `constructor_B.md`,
`code_B/`, `audit_hostile_B.md`, `code_hostile_B/`. (`constructor_A.md` was not needed.) Code: `code_blind_B/`.

## Verdict (level 1): VALID — all five statements reconstructed and proved as stated, with the stated constants

| | result | extra hypotheses | constants: reconstruction vs stated |
|---|---|---|---|
| R1 | proved (real and complex g) | none | min{mk, n} and n^{1−1/p}(min{mk, n})^{1/p}: identical |
| R2 | proved (immediate from R1) | none | (mε)^{1/p}, c = 1 − (mε)^{1/p}: identical |
| R4 | proved | none | (1 − c^r)^{q/r} and (1 − c^r)^{1/(mr)}: identical |
| R3 | proved | none | λ = n − n^{1−1/p}(min{m(n−d), n})^{1/p}: identical |
| R5 | proved | none | a_p, b_p identical; prefactor 2 (√2 for p ≥ 2, 2^{1−p/4} for p < 2 also works) |

No discrepancy and no counterexample. The one idea behind R1, R2 and R4 is the pointwise inequality |D_i(g^m)| ≥ |D_i g|^m for real g
and odd m (Lemma P below): it turns the L^{2m} (resp. L^{mq}) influence sum of g into the L^2 (resp. L^q) influence sum of g^m,
a polynomial of degree ≤ mk. Oddness of m is used once, in Lemma P (t ↦ t^m must be monotone). For even m the monotone substitute
φ(g) = |g|^{m−1}g does satisfy Lemma P (for h > 0, φ(c+h) − φ(c−h) = ∫_{c−h}^{c+h} m|t|^{m−1} dt is smallest at c = 0, where it
equals 2h^m), but it is not a polynomial, so the degree count fails.
R3 is R1 plus the reflection f = w_{[n]}g; R5 is Hölder plus Bonami plus Hoeffding.
Numerics (§6, evidence only): no violation of R1 for n ≤ 10; the largest ratio found is exactly k (characters w_S), so the constant
mk appears not to be sharp.

## 0. Notation and two elementary tools

Notation as in `blind_statements_B.md`. For a function h and a coordinate i, D_i h = Σ_{S∋i} ĥ(S) w_S, so
E (D_i h)^2 = Σ_{S∋i} ĥ(S)^2 and Σ_i E(D_i h)^2 = Σ_S |S| ĥ(S)^2 (Parseval).

**Lemma P (pointwise inequality, m odd).** Let m ≥ 1 be odd and a, b real. Then |a^m − b^m|/2 ≥ |(a − b)/2|^m.
Consequently, for every real function g on Ω_n and every i, |D_i(g^m)| ≥ |D_i g|^m pointwise.

*Proof.* Put c = (a+b)/2, h = (a−b)/2, so a = c+h, b = c−h and
a^m − b^m = Σ_j C(m,j) c^{m−j} h^j (1 − (−1)^j) = 2 Σ_{j odd} C(m,j) c^{m−j} h^j.
For odd j and odd m the exponent m − j is even, so every term c^{m−j} h^j has the sign of h (or vanishes). Hence
|a^m − b^m| = 2 Σ_{j odd} C(m,j) c^{m−j} |h|^j ≥ 2|h|^m (the term j = m). Apply this with a = g(x), b = g(σ_i x):
D_i(g^m)(x) = (a^m − b^m)/2 and D_i g(x) = (a − b)/2. ∎

Remarks. (i) Equality for m ≥ 3 holds iff a = b or a = −b. (ii) Lemma P is false for even m (a = −b ≠ 0 gives a^m − b^m = 0) and
false for complex a, b (a = 1, b = e^{2πi/m}). This is the only place where "m odd" and "real" are used; complex g is handled by
averaging over rotations (Lemma R).

**Lemma R (rotation average).** For 1 ≤ p < ∞ and w ∈ ℂ, ∫_0^{2π} |Re(e^{−iξ}w)|^p dξ/2π = γ_p |w|^p with
γ_p = ∫_0^{2π} |cos ξ|^p dξ/2π ∈ (0, 1]. (Write w = |w|e^{iφ} and substitute ξ ↦ ξ + φ.) Since D_i is real-linear with real
coefficients, D_i Re(e^{−iξ}g) = Re(e^{−iξ} D_i g), and Re(e^{−iξ}g) is real of degree ≤ deg g.

## R1 — PROVED as stated (no extra hypothesis; same constants)

*Claim.* p = 2m, m odd, g ∈ 𝒫^n_k real: Σ_i ‖D_i g‖_p^p ≤ min{mk, n} ‖g‖_p^p, and ‖Δg‖_p ≤ n^{1−1/p}(min{mk, n})^{1/p}‖g‖_p.

*Proof (real g).* Let h = g^m. It is real, and deg h ≤ min{mk, n}: a product of m multilinear polynomials of degree ≤ k, reduced
with x_i^2 = 1, has degree ≤ mk, and no Walsh function has degree > n. By Lemma P, (D_i g)^{2m} = |D_i g|^{2m} ≤ (D_i h)^2
pointwise. Hence
Σ_i ‖D_i g‖_p^p = Σ_i E(D_i g)^{2m} ≤ Σ_i E(D_i h)^2 = Σ_S |S| ĥ(S)^2 ≤ min{mk, n} Σ_S ĥ(S)^2 = min{mk, n} E g^{2m}
= min{mk, n}‖g‖_p^p.
For the second bound, Δg = Σ_i D_i g, Minkowski and Hölder on the sum over i:
‖Δg‖_p ≤ Σ_i ‖D_i g‖_p ≤ n^{1−1/p} (Σ_i ‖D_i g‖_p^p)^{1/p} ≤ n^{1−1/p} (min{mk, n})^{1/p} ‖g‖_p. ∎

*Complex g.* Let g be complex of degree ≤ k and g_ξ = Re(e^{−iξ}g) (real, degree ≤ k). By Lemma R and the real case,
Σ_i ‖D_i g‖_p^p = γ_p^{−1} ∫ Σ_i ‖D_i g_ξ‖_p^p dξ/2π ≤ γ_p^{−1} min{mk, n} ∫ ‖g_ξ‖_p^p dξ/2π = min{mk, n}‖g‖_p^p,
and the Bernstein bound follows by the same Minkowski–Hölder step. ∎

*Remarks.* The proof gives the sharper intermediate bound Σ_i ‖D_i g‖_p^p ≤ E[g^m Δ(g^m)] (the L^2 Dirichlet form of g^m).
The trivial half "≤ n‖g‖_p^p" also follows from ‖D_i g‖_p ≤ ‖g‖_p. The constant mk is not attained by w_S (which gives k);
sharpness is not claimed and not needed. Numerical checks: §6.

## R2 — PROVED as stated (immediate from R1)

Let p = 2m, m odd, 0 < ε < 1/m, and g real or complex with deg g = k ≤ εn. Then mk ≤ mεn < n, so min{mk, n} = mk ≤ mεn, and
R1 gives ‖Δg‖_p ≤ n^{1−1/p}(mεn)^{1/p}‖g‖_p = (mε)^{1/p} n ‖g‖_p. Since mε < 1, c := 1 − (mε)^{1/p} ∈ (0, 1), so Problem prob:L1
(paper lines 172–174: ε, c > 0 depending only on p, all n, all real g ∈ 𝒫^n_k with k ≤ εn) holds at p ∈ {2, 6, 10, 14, …} with
any ε ∈ (0, 1/m) and this c (e.g. p = 6, ε = 1/6: c = 1 − 2^{−1/6} = 0.1091). Problem prob:sym (paper lines 464–466) is the
restriction of prob:L1 to symmetric g, so it holds with the same ε, c. ∎

*Consequence (via the paper's Corollary D with θ = 1 − ε; not part of R2).* For these p, (B) holds with c_B = 1 − (mε)^{1/p}, hence
(W) and (C1) hold with c′ = c = c_B on levels d ≥ (1 − ε)n (all real f, and within symmetric functions). This agrees with R3 below.

## R4 — PROVED as stated (no extra hypothesis; same constants)

Fix n, 1 < q < ∞, r = max{q, q′}, m ≥ 1 odd, 0 < c < 1, K₀ ≥ 0, and assume
(H) ‖Δh‖_q ≤ (1 − c) n ‖h‖_q for every real h ∈ 𝒫^n_{K₀} (resp. every symmetric real h ∈ 𝒫^n_{K₀}).

*Step 1 (Clarkson, one coordinate at a time).* For every h and every i,
  ‖D_i h‖_q^q ≤ (‖h‖_q^r − ‖E_i h‖_q^r)^{q/r}.                                                    (1)
Apply Clarkson's inequalities (Clarkson 1936, Thm 2; any measure space, real or complex scalars; the forms are those of the
paper's proof of Lemma B) to u = h, v = h∘σ_i, for which (u+v)/2 = E_i h, (u−v)/2 = D_i h and ‖v‖_q = ‖u‖_q = ‖h‖_q:
- q ≥ 2 (r = q): ‖E_i h‖_q^q + ‖D_i h‖_q^q ≤ ½(‖u‖_q^q + ‖v‖_q^q) = ‖h‖_q^q, which is (1) with q/r = 1;
- 1 < q < 2 (r = q′): ‖E_i h‖_q^{q′} + ‖D_i h‖_q^{q′} ≤ (½‖u‖_q^q + ½‖v‖_q^q)^{q′−1} = ‖h‖_q^{q(q′−1)} = ‖h‖_q^{q′}, so
  ‖D_i h‖_q^{q′} ≤ ‖h‖_q^{q′} − ‖E_i h‖_q^{q′}; raising to the power q/q′ = q/r gives (1).

*Step 2 (average over i).* Since 0 < q/r ≤ 1, x ↦ x^{q/r} is concave on [0, ∞); by Jensen and (1),
  (1/n) Σ_i ‖D_i h‖_q^q ≤ (‖h‖_q^r − (1/n) Σ_i ‖E_i h‖_q^r)^{q/r}.
By the power-mean inequality (x ↦ x^r convex), Minkowski, and Σ_i E_i h = Σ_i (h − D_i h) = nh − Δh,
  (1/n) Σ_i ‖E_i h‖_q^r ≥ ((1/n) Σ_i ‖E_i h‖_q)^r ≥ ‖h − Δh/n‖_q^r.
If h satisfies (H), then ‖h − Δh/n‖_q ≥ ‖h‖_q − ‖Δh‖_q/n ≥ c‖h‖_q ≥ 0, so
  (1/n) Σ_i ‖D_i h‖_q^q ≤ (1 − c^r)^{q/r} ‖h‖_q^q     for every h as in (H).                       (2)

*Step 3 (power trick).* Let g be real (resp. symmetric real) of degree k with mk ≤ K₀, and h = g^m. Then h is real, deg h ≤ mk ≤ K₀
(so h ∈ 𝒫^n_{K₀}), and h is symmetric if g is (h = F^m∘|·| when g = F∘|·|). By Lemma P, |D_i g|^{mq} ≤ |D_i h|^q pointwise, and
‖h‖_q^q = E|g|^{mq}. With (2):
  (1/n) Σ_i ‖D_i g‖_{mq}^{mq} ≤ (1/n) Σ_i ‖D_i h‖_q^q ≤ (1 − c^r)^{q/r} ‖g‖_{mq}^{mq}.
Finally, by Minkowski and Hölder over i,
  ‖Δg‖_{mq} ≤ Σ_i ‖D_i g‖_{mq} ≤ n^{1−1/(mq)} (Σ_i ‖D_i g‖_{mq}^{mq})^{1/(mq)} ≤ n^{1−1/(mq)} (n(1 − c^r)^{q/r})^{1/(mq)} ‖g‖_{mq}
  = (1 − c^r)^{1/(mr)} n ‖g‖_{mq}. ∎

*Remarks.* (a) The hypothesis is used for the single function h = g^m only, so (H) may be restricted to the class {g^m}.
(b) K₀ need not be an integer. (c) Complex g (not asked): applying the real conclusion to Re(e^{−iξ}g) and Lemma R with exponent mq
gives the same two bounds. (d) Iterated form: Problem prob:L1 at q with (ε, c) gives prob:L1 at mq with (ε/m, 1 − (1 − c^r)^{1/(mr)})
(take K₀ = εn for each n). (e) Consistency with R1: at q = 2, (H) holds on 𝒫^n_{K₀} with 1 − c = K₀/n (K₀ < n), and R4 gives
Σ_i ‖D_i g‖_{2m}^{2m} ≤ (2K₀ − K₀²/n)‖g‖_{2m}^{2m}, weaker than R1's K₀ = mk: R1 uses Parseval where R4 uses Clarkson.

## R3 — PROVED as stated (no extra hypothesis; same λ)

Let p = 2m, m odd, 1 ≤ d ≤ n, k = n − d, B = n^{1−1/p}(min{mk, n})^{1/p}, λ = n − B (note 0 ≤ λ ≤ n, since min{mk, n} ≤ n).
Let f ∈ 𝒯^n_d be real and g = w_{[n]} f. By the paper's Lemma refl (lines 205–211), g is real, g ∈ 𝒫^n_k, ‖g‖_p = ‖f‖_p,
‖Δf‖_p = ‖(n − Δ)g‖_p, ‖e^{−tΔ}f‖_p = e^{−nt}‖e^{tΔ}g‖_p, and (n − Δ)f = w_{[n]}Δg (from ΔM = M(n − Δ)). By R1, ‖Δg‖_p ≤ B‖g‖_p.
- ‖Δf‖_p = ‖ng − Δg‖_p ≥ n‖g‖_p − ‖Δg‖_p ≥ (n − B)‖g‖_p = λ‖f‖_p.
- 𝒫^n_k is finite-dimensional and Δ-invariant and ‖Δ‖ ≤ B on it, so (F5) gives ‖e^{tΔ}g‖_p ≤ e^{Bt}‖g‖_p for t ≥ 0, hence
  ‖e^{−tΔ}f‖_p = e^{−nt}‖e^{tΔ}g‖_p ≤ e^{−(n−B)t}‖f‖_p = e^{−λt}‖f‖_p.
- Poincaré form, directly: |f|^{p−2}f = f^{p−1} and, by Hölder,
  E[(Δf) f^{p−1}] = n E f^p − E[((n − Δ)f) f^{p−1}] ≥ n‖f‖_p^p − ‖(n − Δ)f‖_p ‖f‖_p^{p−1} = n‖f‖_p^p − ‖Δg‖_p ‖f‖_p^{p−1}
  ≥ (n − B)‖f‖_p^p = λ‖f‖_p^p.
  (Equivalently: the semigroup bound for all small t and Lemma deriv give φ′(0) ≤ −pλφ(0).) ∎

*Remarks.* λ > 0 iff mk < n. For n − d ≤ εn with mε < 1: λ ≥ (1 − (mε)^{1/p}) n ≥ (1 − (mε)^{1/p}) d, i.e. (W) and (C1) with
c = 1 − (mε)^{1/p} on levels d ≥ (1 − ε)n, the same as R2 + Corollary D. At k = 0 (d = n): B = 0, λ = n, sharp (f = w_{[n]}).

## R5 — PROVED as stated (no extra hypothesis; same constants, slightly better prefactor available)

Tools: (i) Hoeffding: P(Σ_i x_i ≥ s) = P(Σ_i x_i ≤ −s) ≤ e^{−s²/(2n)} for s ≥ 0 (E e^{θΣx_i} = cosh^n θ ≤ e^{nθ²/2}, θ = s/n).
(ii) (F3) of the paper (Bonami): for g of degree ≤ k and Q ≥ 2, ‖g‖_Q ≤ (Q − 1)^{k/2}‖g‖_2.
(iii) Hölder: for an event A and u > 1, E[|f|^p 1_A] ≤ ‖f‖_{pu}^p P(A)^{1−1/u}.

*Claim.* With e^{a_p k} as the moment constant and b_p as the Hölder exponent, for real (or complex) f of degree ≤ k and each of the
two events A_± = {±Σ_i x_i ≥ s}:
  E[|f|^p 1_{A_±}] ≤ e^{a_p k} e^{−b_p s²/(2n)} ‖f‖_p^p.                                            (3)
With s² = 2n(a_p k + λ)/b_p the right side is e^{−λ}‖f‖_p^p, and adding the two events gives R5 (the events overlap only at s = 0,
which only helps).

*p ≥ 2 (u = 2, b_p = ½).* ‖f‖_{2p} ≤ (2p − 1)^{k/2}‖f‖_2 ≤ (2p − 1)^{k/2}‖f‖_p (by (ii) with Q = 2p, and ‖f‖_2 ≤ ‖f‖_p).
So E[|f|^p 1_{A_±}] ≤ (2p − 1)^{pk/2}‖f‖_p^p P(A_±)^{1/2} ≤ e^{(p/2)log(2p−1) k} e^{−s²/(4n)} ‖f‖_p^p, which is (3).

*1 < p < 2 (u = 4/p, b_p = 1 − p/4).* By log-convexity of r ↦ ‖f‖_r (Lyapunov), with 1/2 = θ/p + (1 − θ)/4, i.e.
θ = p/(4 − p) ∈ (1/3, 1): ‖f‖_2 ≤ ‖f‖_p^θ ‖f‖_4^{1−θ} ≤ ‖f‖_p^θ (3^{k/2}‖f‖_2)^{1−θ}, hence (f ≠ 0)
‖f‖_2 ≤ 3^{k(1−θ)/(2θ)}‖f‖_p = 3^{k(2−p)/p}‖f‖_p, and ‖f‖_4 ≤ 3^{k/2}‖f‖_2 ≤ 3^{k(4−p)/(2p)}‖f‖_p. Therefore
E[|f|^p 1_{A_±}] ≤ ‖f‖_4^p P(A_±)^{1−p/4} ≤ 3^{(4−p)k/2} e^{−(1−p/4)s²/(2n)} ‖f‖_p^p = e^{a_p k} e^{−b_p s²/(2n)}‖f‖_p^p,
which is (3). ∎

*Remarks.* (a) Using P(|Σx_i| ≥ s) ≤ 2e^{−s²/(2n)} once instead of two separate events gives the prefactor 2^{1/u′} = √2 (p ≥ 2) and
2^{1−p/4} (p < 2) in place of 2. (b) The constants are uniform as p ↓ 1 (a_p → (3/2) log 3, b_p → 3/4) because the route avoids the
factor (p − 1)^{−k/2} of (F3) by interpolating between L^p and L^4. (c) Other Hölder exponents give other admissible pairs
(a, b) = ((p/2) log(pu − 1), 1 − 1/u) for p ≥ 2; the statement uses u = 2.

## 6. Numerical evidence [numerical — evidence only, not proof]

Scripts in `code_blind_B/`, run single-threaded at `nice -n 10` (two processes at most); outputs stored next to them.
Maximizations are local (L-BFGS-B from random starts and from perturbed characters), so they give lower bounds for the true
suprema; float64 throughout.

- **Lemma P** (`r1_checks.py`, part A; every output file starts with it): 10^6 random pairs per m ∈ {1, 3, 5, 7, 9}, including
  1000 near-equality pairs b ≈ −a. The minimum of (|a^m − b^m|/2)/|(a − b)/2|^m is 1.000000000000 (equality at b = −a). The
  inequality fails for m = 2 (a = 1, b = −1) and for complex numbers (a = 1, b = e^{2πi/3}).
- **R1, all real and complex g on small cubes** (`r1_checks.py`, output `r1_checks_main.txt`): p ∈ {6, 10}, 3 ≤ n ≤ 10, all k for
  n ≤ 8, and k ≤ 4 or k ≥ n − 1 for n ∈ {9, 10} (89 cells). Per cell: 200 random g with spread-out coefficients, 6 random-start
  and up to 8 structured-start (perturbed characters and pairs of characters) L-BFGS maximizations over real coefficients, and
  3 random plus up to 4 structured starts over complex coefficients. **No cell exceeds min{mk, n}.** In every cell the largest value found is exactly k (attained by characters w_S, |S| = k); the ratio
  found/min{mk, n} is 1/m whenever mk ≤ n. Example: p = 6, n = 10, k = 3 gives 3.00000 against the bound 9.
- **Bernstein form** (same file, part B′): max ‖Δg‖_p/‖g‖_p over real g of degree ≤ k, compared with n^{1−1/p}(min{mk, n})^{1/p}.
  For p = 6: k = 1: 1.000 (bound 5.35, 6.79, 8.18 at n = 6, 8, 10); k = 2: 2.506 at n = 6, 8, 10 (bounds 6, 7.63, 9.18); k = 3:
  4.17 (bound 9.83 at n = 10); k = n − 1: 5.42, 7.43, 9.43 (bound n). For p = 10 similar (2.78 at k = 2, 4.99 at k = 3, n = 10).
  No violation.
- **Control, exponents not covered by R1** (`r1_checks_control.txt`): p ∈ {3, 4, 8}, n ∈ {4, 6, 8, 9}, real g, 72 cells. Here
  too the largest ratio found is exactly k. So on small cubes the oddness of m is not visible in the inequality itself; only the
  proof needs it (Lemma P with a polynomial power).
- **Symmetric g, larger n** (`r1_checks_sym.txt`): n ∈ {30, 60, 120}, p ∈ {4, 6, 10}, polynomials of degree ≤ k in |x|
  (Chebyshev basis): all ratios ≤ 0.33 · min{mk, n}, and tiny for small k.
- **R4** (`r3_r4_r5_checks.py`, output `r3_r4_r5_checks.txt`): inequality (2) with the function's own c_h, for random h of every
  degree, n ∈ {4, 6, 8}, q ∈ {1.25, 1.5, 2, 3, 4, 6}: largest LHS/RHS 0.994 (n = 4, q = 1.25, c_h = 0.007). The full chain
  through h = g^m (m ∈ {1, 3, 5}, q ∈ {1.25, 1.5, 2, 3}, n ∈ {6, 8}): largest ratios 0.67 (influence form) and 0.57 (Bernstein
  form). (Constant h gives 0/0 and is skipped; there both sides vanish.)
- **R3** (same file): min over f ∈ 𝒯^n_d of E[(Δf)f^{p−1}]/E f^p, p ∈ {6, 10}, n ∈ {6, 8, 10}, d ≥ n − 3: always ≥ λ (for
  example 9.000 against λ = 1.818 at p = 6, n = 10, d = 9; equality λ = n at d = n).
- **R5** (same file): symmetric f of degree k ≤ 4, n ∈ {100, 400}, p ∈ {1.25, 1.5, 2, 4, 6}, λ ∈ {0, 1, 3} (117 cells): the
  largest E[|f|^p 1{|Σx_i| ≥ s}]/‖f‖_p^p found is below 2e^{−λ} in every cell; apart from the trivial cells k = λ = 0 (s = 0,
  ratio 1) the margin is at least a factor 8.3.

*What the numerics do not show.* They are small-n, local searches; they support but do not prove R1. The pattern "maximum = k"
suggests the stronger inequality Σ_i ‖D_i g‖_p^p ≤ k‖g‖_p^p for all p ≥ 2 [numerical, n ≤ 10 only; open]. It is true for k = 1
(Σ_i |ĝ({i})|^p ≤ (Σ_i ĝ({i})^2)^{p/2} ≤ ‖g‖_2^p ≤ ‖g‖_p^p) and at p = 2, and would give Problem prob:L1 for every p ≥ 2 with every
ε < 1. I found no proof: the power trick needs a monotone power that is also a polynomial, i.e. g^m with m odd.

## 7. Comparison with the written proof

Per the task, the constructor's file was not read, so the comparison with the written proof is left to the coordinator. The
reconstruction uses only the paper's standard facts (F3), (F5), Lemma refl, Lemma deriv (optional), Clarkson's inequalities in
the form of the paper's Lemma B proof, Bonami hypercontractivity and Hoeffding's inequality.
