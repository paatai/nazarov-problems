# Constructor A — `maxima-basin-tails` (N067(b): tails of the number M of basins at a typical local maximum)

STATUS: PROVED (pending hostile audit and blind reconstruction) — there are absolute C, c > 0 with
exp(−C N²) ≤ P⁰{M ≥ N} ≤ C exp(−c √N (log N)^{3/2}) for all N ≥ 3, which contains the target
exp(−½N² log N − CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N (log N)^{3/2}). The order of decay remains open.

Curated by Paata Ivanisvili

Last update: Mon Dec 21 2026, 01:08 PST

## Claims ledger

| id | claim | tag | depends on |
|---|---|---|---|
| Lit | no prior tail bound for M in the literature (§2) | literature check | NSV07 §12.3, NS10, Ab22, DSZ04, repository notes, arXiv/OpenAlex/web searches |
| 4.1 | f ∈ 𝒫₀, every basin with m in its closure has diam ≤ ρ ⇒ M(m) ≤ ρ² | [proved] (new, elementary) | NSV Thm 1.2 (area π, part of 𝒫₀) |
| 4.2 | E[#(local maxima in [0,1)²)²] < ∞ | [proved] | Gass–Stecconi 2024 Thm 1.1 (hypotheses checked) |
| 4.3 | P⁰{M ≥ N} ≤ C exp(−c√N (log N)^{3/2}), N ≥ 2 | [proved] (new) | 4.1, 4.2, N066 Lemma U2 (⇐ NSV Thm 1.4), Palm formula (P0) of [P] |
| 5.1–5.7 | Cauchy bounds, coordinates, maximum disk with \|m\| ≤ 2^{−N}, channel, disc, funnel for f near z^N − R^N | [proved] (new; 5.3 imported) | [P] Lemmas maxdisk, trap, flow(b), sink; N066 Lemma 3.2(iii) (β-bounds) |
| 5.8 | robust star: sup_{\|z\|≤R+½}\|f − (z^N − R^N)\| ≤ (R/2)^N/(100N), N ≥ 100, ½ ≤ R ≤ √N/3 ⇒ M_f(m) ≥ N | [proved] (new) | 5.1–5.7 |
| 6.1 | small-ball bound with general radius | [proved] | proof of N066 Lemma 4.1 |
| 6.2 | R = ½: P(f ∈ λ_N 𝓕) ≥ exp(−½N² log N − 7.5N²) | [proved] | 6.1, N066 (4.1) and §4 estimates |
| 6.3 | R = √N/3: P(f ∈ λ_N 𝓕) ≥ exp(−10N²) | [proved] (new) | 6.1 |
| 6.4 | P⁰{M ≥ N} ≥ 3π exp(−10N²) (N ≥ 100); ≥ exp(−10⁵N²) (N ≥ 1) | [proved] (new) | 5.8, 6.2, 6.3, (P0), translation covariance |
| 7 | main theorem (both bounds, N ≥ 3) | [proved] | 4.3, 6.4 |
| R6.4 | the enlargement R ≍ √N does not transfer directly to N066 | [heuristic, not checked] | — |
| Num | margins of §5 and simulations of the star for N ≤ 24 | [numerical] | `code_A/` |

## 0. Readings (done, 00:31–00:37 PST)

- `targets/ROLES.md` (constructor protocol); `targets/SIXTH_PASS_CANDIDATES.md` §1 (plan, route, risks).
- Sheet `problems/N067-*/problem.tex`: part (b) "Determine the order of decay of P⁰{M > m}"; nothing proved; numerics
  E⁰M ≈ 7.922, P⁰(M > 20) ≈ 7.1e-4.
- Sheet `problems/N066-*/problem.tex` and `targets/basin-tails/constructor_A.md`, `AUDIT.md`, `audit_hostile.md`:
  Theorem U (area-π argument + NSV long-gradient-curve theorem, which is NSV **Theorem 1.4** — the constructor file's
  "1.3" is the audited numbering slip), the flower certification (coordinates φ(v) = r e^{v/N}, perturbation term E,
  funnel = channel ∪ disc, Bernoulli bound Re β ≥ 0.415 on |v| ≤ 1), and the small-ball Lemma 4.1.
- `targets/gef-basins/constructor_A2.md` (§1.3 (S5) Kac–Rice, (S9) measure theory; §6 Def. 6.0 Palm via Campbell),
  `targets/gef-basins/AUDIT.md`, `NOTE.md`, and `paper/gef-basins/main.tex` ([P] below): Palm expectation
  E⁰_M[φ] = λ_M^{-1} E Σ_{m ∈ 𝓜_f ∩ Q} φ(T_m f), Q = [0,1)², λ_M = 1/(3π); measurability Lemmas "meas" and "Nmeas"
  (Borel version of M_g(0)1_{𝓜_g}(0)); Lemma "sectors" (the basins whose closure contains a maximum m are exactly the
  basins containing a sector at m); toolkit lemmas "maximum disk", "zero disk", "trap", "Cauchy"; support lemma;
  Theorem B (proof of E⁰M < 8, the template for the Palm lower bound).

## 1. Original plan (00:37 PST; kept for the record — the final argument is in §§4–7)

**Upper bound (U).** On the a.s. set 𝒫₀ of [P]: if a maximum m ∈ Q has M(m) ≥ N, then N disjoint basins of area π
have m in their closures, so one of them has diameter > ρ := √N/2 and its closure meets D̄(0, ρ). N066 Lemma U2
(NSV Thm 1.4 + union bound) bounds the outer probability of this by C e^{−cρ(log ρ)^{3/2}}. Palm conversion:
P⁰{M ≥ N} = 3π E Y_N, Y_N = #{m ∈ 𝓜 ∩ Q : M(m) ≥ N} ≤ X·1{Y_N ≥ 1}, X = #(𝓜 ∩ Q); Cauchy–Schwarz needs E X² < ∞.
For E X² < ∞: critical points of U are the zeros of the C^∞ Gaussian field F = f' − z̄ f : R² → R²; cite a
finiteness-of-moments theorem for zeros of Gaussian fields (Gass–Stecconi, arXiv:2305.17586, to be read and its
hypotheses checked: regularity and non-degeneracy of the 1-jet (F(x), DF(x))), or prove p = 2 by two-point Kac–Rice.

**Lower bound (L).** Star g(w) = w^N − r^N, r = 1/2. Key simplification found while planning: the saddles are not
needed. It suffices to certify, for every f with sup_{|w|≤1}|f − g| ≤ ε:
1. a "maximum disk" D_m = D̄(0, δ₀), δ₀ = r/2 ([P] Lemma "maximum disk": f ≠ 0, |(f'/f)'| < 1 on D_m, and
   ⟨∇U_f(z), z⟩ < 0 on ∂D_m), giving a nondegenerate local maximum m with D_m ⊂ A(m) (every ascending curve meeting
   D_m converges to m);
2. for each k, a funnel K_k (channel along the ray arg w = 2πk/N from |w| = δ₀ to the zero, plus a disc around the
   zero r ω^k, in the coordinates v = N log(ω^{-k} w / r)) that is forward invariant for the descending flow, contains
   exactly one zero a_k and no critical point, and contains the point p_k = δ₀ ω^k ∈ ∂D_m.
Then the descending curve from p_k terminates at a_k while its ascending curve converges to m, so m ∈ closure B(a_k)
for N distinct zeros a_k: M(m) ≥ N for every such f. The angular drift towards the zero ray near the maximum is only
of size N e^x ≈ N (δ₀/r)^N in v-coordinates, so ε must be exponentially small (ε ≈ δ₀^N / poly(N)); this costs only
O(N²) in the small-ball exponent, so the target shape exp(−½N² log N − CN²) is unaffected. Then: small-ball estimate
(N066 Lemma 4.1 redone for general ε), translation T_q to put the maximum in Q, and
P⁰{M ≥ N} ≥ 3π P(∃ m ∈ 𝓜 ∩ Q, M(m) ≥ N).

**Literature (about 30 min).** NSV07 §1 and §12.3; Nazarov–Sodin ICM 2010 §2.2.3; Abreu 2022 (Remark 6);
Douglas–Shiffman–Zelditch 2004; repository literature notes (`targets/gef-basins/literature.md`, basin-tails audit §6);
arXiv/web search for tails of the number of basins at a maximum.

## 2. Literature findings (00:37–00:39 PST; searches logged)

Verdict: **no tail statement on M was found; the target is open as far as we can tell.** Details:
- **NSV07** (arXiv:math/0510654v3, read in /tmp): §12.3 ends with "It is also interesting to look at the decay of the
  tails of M. Probably, some lower bound can be extracted from the analysis of perturbations of the polynomial z^n − 1
  similar to the one we did in Section 9." No statement on M elsewhere; §1 states Theorems 1.2 (partition), 1.3 (basin
  diameter), 1.4 (long gradient curve), 1.5 (distance to the sink), 1.6, 1.7; none concerns M.
  Theorem 1.4 verbatim: "Let R ⩾ 1. The probability of the event that there exists a gradient curve joining ∂Q(0, R)
  with ∂Q(0, 2R) does not exceed Ce^{−cR(log R)^{3/2}}", Q(w, s) the square of centre w and side 2s.
- **Nazarov–Sodin, ICM 2010, §2.2.3** (arXiv:1003.4237): mean of M "we expect that its average equals 8"; no tails.
- **Abreu 2022** (JFAA 28, arXiv:2210.06721): identities (1), (2) and Remark 6 concern means only.
- **Douglas–Shiffman–Zelditch 2004**: densities of critical points (elliptic model); no basins.
- **Repository notes**: `targets/gef-basins/literature.md` item C6 ("tails of N_z, M: no prior result found",
  2026-12-06); `targets/basin-tails/audit_hostile.md` §6 (71 citers of NSV screened; nothing on neighbour or basin counts).
- **New searches (2026-12-21)**:
  - arXiv API (sorted by date): "Gaussian entire function" ∧ basin; "gradient flow" ∧ "Gaussian entire";
    "gravitational allocation"; "random zeroes" ∧ transportation; "Gaussian entire function" ∧ "local maxima";
    "Gaussian entire function" ∧ "critical points"; spectrogram ∧ "local maxima" ∧ Gaussian; basins ∧ "local maximum" ∧
    random ∧ tail. Only NSV07, Abreu 2022, Holden–Peres–Zhai, Chatterjee–Peled–Peres–Romik, Feldheim–Haimi–Koliander–Romero
    (arXiv:2406.20003), Haimi–Odelius–Romero (arXiv:2510.06821): none treats basins at a maximum.
  - OpenAlex: works citing NSV07 (W2080797741) published after 2025-06-01 (8 works) and all 15 works citing Abreu 2022
    (W4309583150). The only basin-related item is an unrefereed single-author preprint deposited 2026-12-09
    (DOI 10.5281/zenodo.25026503), which claims E N_z < 8/3 (the question of sheet N065, where the project's verified
    answer is the same inequality) and states explicitly: "No numerical value of E N_z, neighbour-count tail, or maximum-degree law is asserted."
    It does not concern the tails of M, so the stop rules of the task do not apply.
  - One web search ("tail probability number of basins meeting at a local maximum Gaussian entire function gradient
    flow Nazarov Sodin Volberg"): only the sources above.
- **Tool found for the Palm conversion**: L. Gass, M. Stecconi, *The number of critical points of a Gaussian field:
  finiteness of moments*, Probab. Theory Related Fields 190 (2024), 1167–1197, DOI 10.1007/s00440-024-01273-5,
  arXiv:2305.17586, **Theorem 1.1** (verbatim, real case): "Let p, d be positive integers, U be an open subset of R^d and
  F be a Gaussian random field from U to R^d with a.s. C^p sample paths. Assume that, for every x ∈ U, the random Gaussian
  vector (∂^α F(x))_{|α|≤p−1} is non-degenerate. Then for every compact subset K of U, E[#Z(F, K)^p] < +∞", where
  Z(F, K) = {x ∈ K : F(x) = 0}. Used below with d = p = 2 and F = f' − z̄ f. (Bibliographic data checked against the
  publisher's DOI record.)

## 3. Conventions and imported facts (written 00:47–00:52 PST)

[P] = `paper/gef-basins/main.tex` (verified; lemma names are its `\label`s). [N066] = `targets/basin-tails/constructor_A.md`
(verified, see `targets/basin-tails/AUDIT.md`: Theorem U "VALID WITH FIXES" (numbering only), Theorem L and Lemma 4.1 "VALID").

- f(z) = Σ_{k≥0} ξ_k z^k/√k!, ξ_k i.i.d. standard complex Gaussian; H = entire functions (locally uniform topology), γ = law
  of f. U_f = log|f| − |z|²/2, ∇U = U_x + iU_y = conj(f'/f) − z, ⟨a, b⟩ = Re(a b̄). Gradient curves = maximal integral
  curves of X = −∇U on C \ 𝒵_f ("descending"); "ascending" = traversed backwards. For a simple zero a, B(a) = {a} ∪ {z : the
  gradient curve of z terminates at a} ([P] §2). w = (f'/f)'; Hess U has eigenvalues −1 ± |w| ([P] (2.2)).
  For a local maximum m, **M(m) = number of distinct basins whose closures contain m.**
- Translations ([P] §2): (T_q f)(z) = f(z+q) e^{−z q̄ − |q|²/2}; T_q is continuous on H, preserves γ, U_{T_q f} = U_f(· + q);
  zeros, critical points (with types), gradient curves and basins of T_q f are those of f shifted by −q.
- 𝒫₀ ([P] §6): translation- and phase-invariant set containing a Borel set of full measure; for f ∈ 𝒫₀ all zeros are
  simple, all critical points nondegenerate and isolated, every basin is open, bounded by finitely many gradient curves, of
  area π (NSV Theorem 1.2), distinct basins are disjoint, and deg(m) < ∞ (so M(m) ≤ deg(m) < ∞ by [P, Lemma sectors]).
- Palm measure ([P] §5): for Borel phase-invariant φ ≥ 0, E⁰_𝓜[φ] = λ_M^{-1} E Σ_{m∈𝓜_f∩Q} φ(T_m f), Q = [0,1)²,
  λ_M = 1/(3π) (Abreu 2022, Theorem 1); M_f(m) = M_{T_m f}(0). By [P, Lemma Nmeas] there is a Borel function on H equal to
  M_g(0)1_{𝓜_g}(0) for g ∈ 𝒫₀, and by [P, Lemma meas(b)] f ↦ Σ_{m∈𝓜_f∩Q} φ(T_m f) has a Borel version. Hence, with
  Y_N(f) := #{m ∈ 𝓜_f ∩ Q : M_f(m) ≥ N} (Borel version, exact on 𝒫₀):

  **(P0)  P⁰{M ≥ N} = 3π E Y_N.**

- Deterministic toolkit of [P]: Lemma flow (a),(b); Lemma sink (every gradient curve with liminf |z(τ) − a| = 0 at a
  simple zero a terminates at a); Lemma trap; Lemma maxdisk: *if D is a closed disk with centre z₀, f ≠ 0 and |w| < 1 on D,
  and ⟨∇U(z), z − z₀⟩ < 0 on ∂D, then U has exactly one critical point m in D, a nondegenerate local maximum in the
  interior of D, and every ascending gradient curve that meets D stays in D and converges to m.*
- (NSV-1.2) NSV Theorem 1.2 (partition, area π); (NSV-1.4) NSV Theorem 1.4 (long gradient curve; verbatim in §2).
- [N066, Lemma U2] (imported, verified): there are absolute C₁, c₁ > 0 such that for ρ ≥ 256
  P*(∃ basin B : B̄ ∩ D̄(0, ρ) ≠ ∅, diam B > ρ) ≤ C₁ e^{−c₁ρ(log ρ)^{3/2}} (outer probability). Its proof uses only
  NSV-1.4, translation invariance and boundedness of basins on 𝒫₀; nothing about the point 0 being special.
- [GS, Theorem 1.1] Gass–Stecconi (§2 above).

## 4. Upper bound [proved; imports N066 Lemma U2 (hence NSV Theorems 1.2, 1.4) and Gass–Stecconi Theorem 1.1]

**Lemma 4.1 (area; deterministic) [proved, new but elementary].** Let f ∈ 𝒫₀, m a local maximum of U_f and ρ > 0. If every
basin B with m ∈ B̄ has diam B ≤ ρ, then M(m) ≤ ρ².

*Proof.* Let B_1, …, B_n be distinct basins with m ∈ B̄_j. For z ∈ B_j, |z − m| ≤ diam B̄_j = diam B_j ≤ ρ, so
B_j ⊂ D̄(m, ρ). Distinct basins are disjoint, and each has area π (NSV-1.2, part of 𝒫₀). Hence nπ ≤ πρ². As n ≤ M(m) was
arbitrary (and M(m) < ∞), M(m) ≤ ρ². □

**Lemma 4.2 (second moment) [proved; imports GS Theorem 1.1].** Let X(f) = #(𝓜_f ∩ Q) (Borel by [P, Lemma meas(b)]).
Then E X² < ∞.

*Proof.* Let F = f' − z̄f. Then Crit(f) = F^{-1}(0) \ 𝒵_f ([P] §2), so X ≤ #Z(F, Q̄), Q̄ = [0,1]². F is a centred Gaussian
field R² → R² ≅ C with real-analytic (in particular C²) paths. We check the hypothesis of [GS, Thm 1.1] with p = d = 2:
for every x ∈ R² the Gaussian vector J_x = (F(x), ∂₁F(x), ∂₂F(x)) ∈ C³ ≅ R⁶ is non-degenerate.
- x = 0: F(0) = f'(0) = ξ₁; ∂₁F = f'' − f − z̄f', ∂₂F = i f'' + i f − i z̄ f' (from ∂₂ z̄ = −i, ∂₂ f = i f'), so
  ∂₁F(0) = √2 ξ₂ − ξ₀, ∂₂F(0) = i(√2 ξ₂ + ξ₀). Thus J_0 = A(ξ₀, ξ₁, ξ₂)^T with A = [[0,1,0],[−1,0,√2],[i,0,i√2]],
  det A = 2√2 i ≠ 0. (ξ₀, ξ₁, ξ₂) has an everywhere positive density on C³ ≅ R⁶ and A is a real-linear bijection of R⁶,
  so J_0 has a positive density, i.e. it is non-degenerate.
- general x: from f(z + x) = e^{z x̄ + |x|²/2} (T_x f)(z) one gets F_f(x + z) = e(z) F_{T_x f}(z) with
  e(z) = e^{z x̄ + |x|²/2} (the terms x̄ T_x f cancel). Differentiating at z = 0: J_x(f) = B_x J_0(T_x f) with
  B_x(u₀, u₁, u₂) = e^{|x|²/2}(u₀, u₁ + x̄u₀, u₂ + i x̄ u₀), a complex-linear bijection. T_x f has law γ, so J_0(T_x f) has
  the law of J_0, and J_x is non-degenerate.
[GS, Thm 1.1] (U = R², K = Q̄) gives E[#Z(F, Q̄)²] < ∞, hence E X² < ∞. □

(Remark: the first moment E X = λ_M = 1/(3π) is classical; the second moment is the only extra input, and any p > 1 would do.)

**Theorem 4.3 (upper bound) [proved].** There are absolute C, c > 0 such that for all N ≥ 2
  P⁰{M ≥ N} ≤ C exp(−c √N (log N)^{3/2}).

*Proof.* Let N ≥ 4·256² and ρ = √N/2 ≥ 256. Let E_ρ be the event of [N066, Lemma U2] and A' ⊇ E_ρ a Borel set with
P(A') = P*(E_ρ) (a measurable cover; it exists for every outer measure induced by a probability measure).
Claim: Y_N(f) ≤ X(f) 1_{A'}(f) for f ∈ 𝒫₀. Clearly Y_N ≤ X. If Y_N(f) ≥ 1, pick m ∈ 𝓜_f ∩ Q with M(m) ≥ N > N/4 = ρ².
By Lemma 4.1 some basin B with m ∈ B̄ has diam B > ρ, and B̄ ∩ D̄(0, ρ) ∋ m since |m| ≤ √2 < ρ; so f ∈ E_ρ ⊂ A'.
By (P0), the claim, Cauchy–Schwarz and Lemma 4.2,
  P⁰{M ≥ N} = 3π E Y_N ≤ 3π E[X 1_{A'}] ≤ 3π (E X²)^{1/2} P(A')^{1/2} ≤ 3π (E X²)^{1/2} C₁^{1/2} e^{−(c₁/2)ρ(log ρ)^{3/2}}.
For N ≥ 16, log ρ ≥ ¼ log N, so the exponent is ≥ (c₁/32) √N (log N)^{3/2}. For 2 ≤ N < 4·256² enlarge C. □

*What is new here:* Lemma 4.1 (the maximum-centred version of [N066, Lemma U1]) and the Palm conversion (P0) + Lemma 4.2.
[N066]'s Theorem U concerned the point-stationary quantity N₀ = N(a₀) and needed no Palm conversion; for M the typical
maximum is a Palm object, and a superpolynomially small *probability* of "some maximum in Q has M ≥ N" must be turned into
a bound on the *expected number* of such maxima, which is where the second moment enters.

## 5. Lower bound, deterministic part: the robust star [proved; new] (written from 00:54 PST)

### 5.1 Setting and mechanism
Fix an integer N ≥ 100 and a radius R ∈ [½, √N/3]. Put
  ω = e^{2πi/N},  g(z) = g_{N,R}(z) = z^N − R^N,  ε = ε_{N,R} = (R/2)^N/(100N),  R₁ = R + ½,
  𝓕 = 𝓕_{N,R} = {f ∈ H : sup_{|z|≤R₁} |f(z) − g(z)| ≤ ε},  h = f − g.
Note ε/R^N = 2^{−N}/(100N) ≤ 10^{−34}. Coordinates: φ(v) = R e^{v/N}, v = x + iy, t = e^x, S = {|y| < π}; φ is a holomorphic
covering C → C \ {0}, injective on S, with |φ(v)| = R e^{x/N}, arg φ(v) = y/N, (φ(v)/R)^N = e^v, φ' = φ/N,
ω^k φ(v) = φ(v + 2πik). Where f(φ(v)) ≠ 0 put W_f(v) = N U_f(φ(v)). Regions:
- maximum disk D_m = D̄(0, R/2) (in the z-plane);
- channel T = [x_L, −0.7] × [−½, ½] with x_L = −N log 2 − 1; disc D_a = {|v| ≤ 1}; funnel K = T ∪ D_a (in the v-plane);
- entrance points p_k = ω^k R/2 = ω^k φ(−N log 2) ∈ ∂D_m ∩ ω^k φ(T).
All z-sets used lie in D̄(0, R e^{1/N}).

Mechanism. g has the N simple zeros Rω^k and, as g'(0) = g''(0) = 0, U_g has a nondegenerate maximum at 0 (Hess = −I).
On D_m the flow is radial up to an angular drift towards the zero rays of relative size (|z|/R)^N ≤ 2^{−N}. Along each zero
ray, the channel from |z| = R/2 to the zero is a funnel for the descending flow. So the gradient curve through p_k starts at
the maximum and ends at the k-th zero, and the maximum lies on the closure of N distinct basins. Saddles are never located.
The perturbation must be below the angular drift at the channel entrance, hence exponentially small relative to |g| ≍ R^N;
in the probability this costs only O(N²) (Section 6). R = ½ gives the target's ½N² log N; R = √N/3 removes the log.

### 5.2 Estimates
**Lemma 5.1 (Cauchy).** For f ∈ 𝓕 and |z| ≤ R e^{1/N}: |h| ≤ ε, |h'| ≤ 2.15ε, |h''| ≤ 9.21ε.

*Proof.* s := R₁ − R e^{1/N} = ½ − R(e^{1/N} − 1) ≥ ½ − (√N/3)(1.006/N) ≥ 0.4664 for N ≥ 100 (e^u − 1 ≤ 1.006u for
0 ≤ u ≤ 0.01). D̄(z, s) ⊂ D̄(0, R₁), and Cauchy's estimate gives |h^{(j)}(z)| ≤ j! ε s^{−j}; 1/0.4664 ≤ 2.15, 2/0.4664² ≤ 9.21. □

**Lemma 5.2 (coordinates).** Let f ∈ 𝓕, z = φ(v), f(z) ≠ 0.
(a) ∇W_f(v) = conj(z f'(z)/f(z)) − |z|² = N conj(φ'(v)) ∇U_f(z); so ∇W_f(v) = 0 iff ∇U_f(z) = 0.
(b) If Z is a gradient curve of U_f with values in φ(V), V ⊂ S open, then d/dτ φ^{-1}(Z) = −(N/|Z|²) ∇W_f(φ^{-1}(Z)).
So gradient curves of U_f in φ(V) and integral curves of −∇W_f in V \ φ^{-1}(𝒵_f) are the same oriented curves up to an
increasing change of parameter.
(c) z g'/g = Π(v) := N e^v/(e^v − 1); Π(v) v = N β(v) with β(v) = v/(1 − e^{−v}); |g(z)| = R^N |e^v − 1|;
|Π| = N t/|e^v − 1|; and
  W_{g,x} = −N t (cos y − t)/|e^v − 1|² − |z|²,   W_{g,y} = N t sin y/|e^v − 1|².
(d) Put E = (z h' − h Π)/f. Then z f'/f = Π + E, ∇W_f = ∇W_g + conj(E), and where |h| < |g|:
  |E| ≤ (|z| |h'| + |h| |Π|)/(|g| − |h|).

*Proof.* (a) ∇ = 2∂_{z̄} and ∂_{v̄}(U∘φ) = conj(φ') (∂_{z̄}U)∘φ, so ∇W_f = N conj(φ') ∇U_f(φ) = z̄ (conj(f'/f) − z).
(b) d/dτ φ^{-1}(Z) = N Ż/Z = −(N/Z) ∇U_f(Z) = −(N/|Z|²) Z̄ ∇U_f(Z), and Z̄ ∇U_f(Z) = ∇W_f by (a).
(c) z g'/g = N z^N/(z^N − R^N) = N e^v/(e^v − 1). With e^v = t e^{iy}: Π = N (t² − t e^{iy})/|e^v − 1|². By (a),
∇W_g = conj(Π) − |z|², so W_{g,x} = Re Π − |z|² and W_{g,y} = −Im Π. Also Π v = N v/(1 − e^{−v}).
(d) z f'/f − z g'/g = z(h'g − hg')/(fg) = (z h' − h · z g'/g)/f, and |f| ≥ |g| − |h|. □
(This is [N066, Lemma 3.1] with the central factor z of the flower removed and r = ½ replaced by R.)

**Lemma 5.3 (Bernoulli function) [imported: N066 Lemma 3.2(iii), verified].** For |v| ≤ 1: Re β(v) ≥ 0.415 and
|β(v)| ≤ 1.585. For |v| = 1: |e^v − 1| ≥ 0.232.

*Proof (recalled).* For |v| < 2π, β(v) = 1 + v/2 + Σ_{k≥1} B_{2k} v^{2k}/(2k)! with |B_{2k}|/(2k)! = 2ζ(2k)/(2π)^{2k}. For
|v| ≤ 1 the terms with k ≥ 2 sum to at most 0.00143, so Re β ≥ 1 − ½ − 1/12 − 0.00143 ≥ 0.415 and |β| ≤ 1.585. On |v| = 1,
|e^v − 1| = |v| |e^v|/|β(v)| ≥ e^{−1}/1.585 ≥ 0.232. □  ([numerical] exact values: min Re β = 0.582, max |β| = 1.582,
min_{|v|=1} |e^v − 1| = 0.632; `code_A/margins.txt`.)

**Lemma 5.4 (maximum disk).** For f ∈ 𝓕: f ≠ 0 and |w_f| ≤ ½ on D_m; ⟨∇U_f(z), z⟩ < 0 on ∂D_m; and
|∇U_f(0)| ≤ 2^{−N}/(40N). Consequently ([P, Lemma maxdisk], z₀ = 0) U_f has exactly one critical point m in D_m; it is a
nondegenerate local maximum, |m| ≤ 2^{−N}, and every ascending gradient curve that meets D_m stays in D_m and converges to m.

*Proof.* For |z| ≤ R/2, using R ≥ ½: |g| ≥ R^N(1 − 2^{−N}); |g'| = N|z|^{N−1} ≤ (2N/R) 2^{−N} R^N ≤ 4N 2^{−N} R^N;
|g''| ≤ N²(R/2)^{N−2} = (4N²/R²) 2^{−N} R^N ≤ 16N² 2^{−N} R^N. With Lemma 5.1 and ε = 2^{−N}R^N/(100N):
|f| ≥ 0.99 R^N, |f'/f| ≤ (4N + 1) 2^{−N}/0.99 ≤ 5N 2^{−N}, |f''/f| ≤ (16N² + 1) 2^{−N}/0.99 ≤ 17N² 2^{−N}. Hence
|w_f| = |f''/f − (f'/f)²| ≤ 17N² 2^{−N} + 25N² 4^{−N} ≤ ½. On |z| = R/2,
⟨∇U_f(z), z⟩ = Re(z f'/f) − |z|² ≤ (R/2)(5N 2^{−N} − R/2) < 0, as R/2 ≥ ¼ > 5N 2^{−N}. At 0, f'(0) = h'(0), so
|∇U_f(0)| = |f'(0)/f(0)| ≤ 2.15ε/(0.99R^N) ≤ 2^{−N}/(40N). The maximum disk lemma applies. Localisation: put
G(s) = ⟨∇U_f(sm), m⟩, s ∈ [0, 1] (the segment lies in D_m). Since Hess U_f has eigenvalues −1 ± |w_f| ≤ −½,
G'(s) = ⟨Hess U_f(sm) m, m⟩ ≤ −½|m|², and G(1) = 0. So ½|m|² ≤ G(0) ≤ |∇U_f(0)| |m|, i.e. |m| ≤ 2|∇U_f(0)| ≤ 2^{−N}. □

**Lemma 5.5 (channel).** For f ∈ 𝓕: f ≠ 0 on φ(T); W_{f,x} < 0 on T; W_{f,y} > 0 on the top side [x_L, −0.7] × {½}
and W_{f,y} < 0 on the bottom side [x_L, −0.7] × {−½}.

*Proof.* On T: t ∈ [e^{x_L}, e^{−0.7}] = [2^{−N}/e, 0.4966]; |z| = R e^{x/N} ∈ [(R/2) e^{−1/N}, R];
|e^v − 1| ∈ [1 − t, 1 + t] ⊂ [0.5034, 1.4966]; cos y ≥ cos ½ ≥ 0.8775 > t. So |g| ≥ 0.5034 R^N > ε ≥ |h| and f ≠ 0.
Also |Π| ≤ N t/0.5034 ≤ 2.0137 N t. By Lemmas 5.1 and 5.2(d),
  |E| ≤ (2.15 R ε + 2.0137 N t ε)/(0.5034 R^N − ε) ≤ (2.15 R + 2.0137 N t) 2^{−N}/(50.3 N).     (5.1)
*x-component.* The first term of W_{g,x} is ≤ 0, so W_{g,x} ≤ −|z|² ≤ −(R²/4) e^{−2/N} ≤ −0.06. By (5.1) with t ≤ 1 and
R ≤ N, |E| ≤ 4.17 · 2^{−N}/50.3 < 2^{−N}. So W_{f,x} = W_{g,x} + Re E < 0.
*Top side.* W_{g,y} = N t sin ½/|e^v − 1|² ≥ 0.4794 N t/1.4966² ≥ 0.214 N t. As t ≥ 2^{−N}/e, i.e. 2^{−N} ≤ e t, (5.1) and
R/N ≤ 1/(3√N) ≤ 1/30 give |E| ≤ (2.15 e R/(50.3 N) + 2.0137 · 2^{−N}/50.3) t ≤ (0.0039 + 0.041 · 2^{−N}) t ≤ 0.005 t.
Hence W_{f,y} = W_{g,y} − Im E ≥ 0.214 N t − 0.005 t > 0. *Bottom side:* W_{g,y}(x, −½) = −W_{g,y}(x, ½), and the same
bound holds with the opposite sign. □

(The top/bottom margins are the only exponentially small ones: both sides of the inequality carry the factor t ≈ 2^{−N}
at the channel entrance; this is what fixes ε ≍ 2^{−N} R^N.)

**Lemma 5.6 (disc around the zero).** For f ∈ 𝓕: f has exactly one zero a in φ(D_a), counted with multiplicity; it lies in
φ(int D_a) and is simple; U_f has no critical point in φ(D_a); and ⟨∇W_f(v), v⟩ > 0 for |v| = 1.

*Proof.* On D_a: |x| ≤ 1, |z| ∈ [0.99 R, 1.0101 R], |e^v − 1| ≤ e^{|v|} − 1 ≤ 1.7183.
*Zero.* On ∂D_a, |g| = R^N |e^v − 1| ≥ 0.232 R^N > ε ≥ |h| (Lemma 5.3). φ is injective on S ⊃ D_a, so φ(∂D_a) is a Jordan
curve bounding φ(int D_a). The zeros of g are the points φ(2πik), k ∈ Z, and |2πik| < 1 only for k = 0; so g has exactly
one zero in φ(int D_a), namely R = φ(0), and it is simple. Rouché's theorem gives the first two claims.
*No critical point.* At a critical point f' = z̄ f, so |f'| = |z| |f|. On φ(D_a), |g'| = N |z|^{N−1} ≥ N R^{N−1}/e
(x ≥ −1), so |f'| ≥ N R^{N−1}/e − 2.15ε ≥ 0.3678 N R^{N−1}; and, using R² ≤ N/9,
|z| |f| ≤ 1.0101 R (1.7183 R^N + ε) ≤ 1.7358 R² R^{N−1} ≤ 0.1929 N R^{N−1}. So |f'| > |z| |f| on φ(D_a): there is no
critical point, and f'(a) ≠ 0.
*Arc.* For |v| = 1, Lemma 5.2: ⟨∇W_f(v), v⟩ = Re((Π + E) v) − |z|² x = N Re β(v) + Re(E v) − |z|² x. Here
|z|² ≤ 1.0202 R² ≤ 0.1134 N; |Π| = N |β(v)| ≤ 1.585 N and |g| ≥ 0.232 R^N give
|E| ≤ (1.0101 R · 2.15ε + 1.585 N ε)/(0.2319 R^N) ≤ (2.18 R + 1.585 N) 2^{−N}/(23.19 N) < 2^{−N}. With Lemma 5.3,
⟨∇W_f(v), v⟩ ≥ 0.415 N − 0.1134 N − 2^{−N} > 0.30 N > 0. □

(The constraint R ≤ √N/3 is used only here; R ≥ ½ only in Lemmas 5.4 and 5.5.)

**Lemma 5.7 (funnel).** Let f ∈ 𝓕 and let Γ be a gradient curve of U_f with Γ(τ₀) ∈ φ(K). Then Γ terminates at the zero
a of Lemma 5.6.

*Proof* ([N066, Lemma 3.5], verbatim up to the references). (i) The right side {−0.7} × [−½, ½] of T lies in int D_a
(0.49 + 0.25 < 1), and the horizontal sides of T meet ∂D_a at (−√3/2, ±½), with x_L < −√3/2. So ∂K is the Jordan curve
made of L = {x_L} × [−½, ½], the segments [x_L, −√3/2] × {±½} and the arc {e^{iθ} : |θ| ≤ 5π/6}; and K ⊂ S.
(ii) φ(K) ∩ 𝒵_f = {a} (Lemmas 5.5, 5.6), and φ(K) contains no critical point of U_f (Lemma 5.5 with Lemma 5.2(a);
Lemma 5.6).
(iii) f ≠ 0 on φ(∂K) (Lemmas 5.5, 5.6), so Y = −∇W_f is real-analytic near ∂K. For the inward normals ν: on L, ν = e_x and
⟨Y, ν⟩ = −W_{f,x} > 0; on the top segment ν = −e_y and ⟨Y, ν⟩ = W_{f,y} > 0; on the bottom segment ν = e_y and
⟨Y, ν⟩ = −W_{f,y} > 0; on the arc ν = −v and ⟨Y, ν⟩ = ⟨∇W_f(v), v⟩ > 0. All four conditions were proved on closed pieces,
so they hold at the corners for both normals. By [P, Lemma trap], an integral curve of Y lying in K at some time lies in
int K at all later times of its existence.
(iv) Let τ* = sup{τ ≥ τ₀ : Γ([τ₀, τ]) ⊂ φ(K)}. If τ* < τ₊, then Γ(τ*) ∈ φ(K) \ {a} (a is not on Γ), and near τ* the curve
φ^{-1}∘Γ is a reparametrised integral curve of Y (Lemma 5.2(b)) that lies in K at time τ*; by (iii) it lies in int K
on [τ*, τ* + η) for some η > 0, contradicting the definition of τ*. So Γ([τ₀, τ₊)) ⊂ φ(K).
(v) If liminf_{τ↑τ₊} |Γ(τ) − a| > 0, then Γ eventually stays in a compact subset of φ(K) \ 𝒵_f, so by [P, Lemma flow(b)]
it accumulates at critical points of U_f in φ(K); there are none. Hence the liminf is 0, and Γ terminates at a by
[P, Lemma sink] (a is simple). □

### 5.3 The star certificate
**Proposition 5.8 (robust star) [proved].** Let N ≥ 100, R ∈ [½, √N/3], f ∈ 𝓕_{N,R}, and let m be the local maximum of
Lemma 5.4 (|m| ≤ 2^{−N}). Then:
(a) for k = 0, …, N−1, f has exactly one zero a_k in ω^k φ(D_a); it is simple, and a_0, …, a_{N−1} are pairwise distinct;
(b) for each k, the gradient curve Γ_k of U_f through p_k = ω^k R/2 starts at m and terminates at a_k; hence
m ∈ closure(B(a_k)) for every k;
(c) consequently M_f(m) ≥ N;
(d) (a)–(c) hold verbatim for λ f, λ ∈ C \ {0}, with the same m and a_k (U_{λf} = U_f + log|λ|).

*Proof.* *k = 0.* p_0 = R/2 = φ(−N log 2), and −N log 2 ∈ (x_L, −0.7), so p_0 ∈ φ(T) ⊂ φ(K). By Lemma 5.4,
p_0 ∉ 𝒵_f and ∇U_f(p_0) ≠ 0, so Γ_0 is a nonconstant gradient curve. Forward: Γ_0 terminates at a_0 := a (Lemma 5.7).
Backward: Γ_0 meets D_m at p_0, so (Lemma 5.4) Γ_0(τ) ∈ D_m for τ ≤ τ₀ and Γ_0(τ) → m as τ ↓ τ₋. Every point of Γ_0 has
Γ_0 as its gradient curve, so Γ_0 ⊂ B(a_0), and m = lim_{τ↓τ₋} Γ_0(τ) ∈ closure(B(a_0)).
*General k.* Put f_k(z) = f(ω^k z). As g(ω^k z) = g(z), f_k − g = h(ω^k ·), so f_k ∈ 𝓕. Since U_{f_k}(z) = U_f(ω^k z),
the rotation z ↦ ω^k z maps zeros, critical points (with their types) and gradient curves of U_{f_k} onto those of U_f.
The case k = 0 for f_k, rotated, gives: a unique zero a_k of f in ω^k φ(D_a), which is simple; a local maximum of U_f in
ω^k D_m = D_m, which is m by the uniqueness in Lemma 5.4; and the gradient curve of U_f through ω^k p_0 = p_k, which starts
at m and terminates at a_k.
*Distinctness.* φ(D_a) ⊂ {z ≠ 0 : |arg z| ≤ 1/N}, and the closed sectors ω^k {|arg z| ≤ 1/N} are pairwise disjoint since
2π/N > 2/N. So the a_k are distinct, B(a_0), …, B(a_{N−1}) are N distinct basins, and m lies in the closure of each:
M_f(m) ≥ N. □

*Remarks.* (i) Only the ascending flow on D_m and the descending flow in the N funnels are certified; no saddle, no
separatrix and no global property of the flow is used, and the conclusion holds for every f ∈ 𝓕 (not only on 𝒫₀).
(ii) What is imported: [P, Lemmas maxdisk, trap, flow, sink] (deterministic, verified) and [N066, Lemma 3.2(iii)] (the
β-bounds). What is new: the star configuration, the maximum disk with its localisation, the long channel reaching into the
maximum disk (in [N066] the channel started at a saddle box), and the margin bookkeeping for R up to √N/3.

## 6. Lower bound, probabilistic part [proved] (written from 00:56 PST)

**Lemma 6.1 (small ball) [proved: the proof of N066 Lemma 4.1 with the weights ρ₁^k].** Let ρ₁ ≥ 1, let
p(z) = Σ_{k=0}^n c_k z^k/√k! with |c_k| ≤ 1, let η ∈ (0, 1], and let K ≥ n be an integer with
Σ_{k>K} ρ₁^k/√k! ≤ η/(2√π). Put δ_k = min(1, η √k!/(2(K+1) ρ₁^k)). Then
  P(sup_{|z|≤ρ₁} |f − p| ≤ η) ≥ exp(−Φ),   Φ = log 2 + 4(K+1) + 2 Σ_{k=0}^K log(1/δ_k).

*Proof.* The events G_k = {|ξ_k − c_k| ≤ δ_k} (0 ≤ k ≤ K) and G_∞ = {Σ_{k>K} |ξ_k| ρ₁^k/√k! ≤ η/2} are independent.
On their intersection, sup_{|z|≤ρ₁} |f − p| ≤ Σ_{k≤K} δ_k ρ₁^k/√k! + η/2 ≤ (K+1) η/(2(K+1)) + η/2 = η (c_k = 0 for k > n).
P(G_k) = π^{-1} ∫_{D(c_k, δ_k)} e^{−|u|²} dA(u) ≥ δ_k² e^{−(|c_k| + δ_k)²} ≥ δ_k² e^{−4}. By Markov's inequality and
E|ξ| = √π/2, P(G_∞^c) ≤ (2/η)(√π/2) Σ_{k>K} ρ₁^k/√k! ≤ ½. Multiply. □

**Lemma 6.2 (R = ½; target shape) [proved].** For N ≥ 100 and λ_N = (N!)^{−1/2},
  P(f ∈ λ_N 𝓕_{N,1/2}) ≥ exp(−½ N² log N − 7.5 N²).

*Proof.* Here R₁ = 1 and λ_N 𝓕_{N,1/2} = {sup_{|z|≤1} |f − p| ≤ η} with p = λ_N g_{N,1/2}, i.e. c_N = 1,
c_0 = −2^{−N}(N!)^{−1/2}, c_k = 0 otherwise, and η = λ_N ε_{N,1/2} = 4^{−N}/(100 N √N!). Take ρ₁ = 1 and K the least
integer ≥ N with (K+1)! ≥ 16π/η², as in [N066, Lemma 4.1]. Tail: Σ_{k>K} 1/√k! ≤ 2/√((K+1)!) ≤ 2η/√(16π) = η/(2√π).
For k ≤ K, k! < 16π/η² (by minimality of K if K > N; if K = N, because 16π/η² = 16π · 16^N (100N)² N! > N!), so
η√k!/(2(K+1)) < 2√π/(K+1) < 1 and
log(1/δ_k) = Λ − ½ log k! with Λ = log(2(K+1)/η). Thus Φ = log 2 + 4(K+1) + 2(K+1)Λ − Σ_{k≤K} log k!, which is
[N066, (4.1)] with ε' = η. Estimates for N ≥ 100:
- Δ := log(16π/η²) − log N! = log(16π) + N log 16 + 2 log(100N) ≤ 3N. Since log(m+1)! ≥ log N! + (m+1−N) log(N+1) for
  m ≥ N, the integer m = N − 1 + ⌈Δ/log(N+1)⌉ ≥ N satisfies log(m+1)! ≥ log N! + Δ, so K ≤ N + Δ/log(N+1) and
  K + 1 ≤ N + 1 + 3N/log N ≤ 1.662 N.
- With log N! ≤ (N + ½) log N − N + 1: Λ = log(2(K+1)) + log(100N) + N log 4 + ½ log N!
  ≤ ½ N log N + (log 4 − ½) N + 2.25 log N + 6.31 ≤ ½ N log N + 1.06 N.
- 2(K+1)Λ ≤ 2(N + 1 + 3N/log N)(½ N log N + 1.06 N) = N² log N + 2.12N² + N log N + 2.12N + 3N² + 6.36N²/log N
  ≤ N² log N + 6.57 N².
- Σ_{k≤K} log k! ≥ Σ_{k≤N} (k log k − k) ≥ ∫_1^N t log t dt − N(N+1)/2 ≥ ½ N² log N − 0.76 N² ([N066, §4], verified).
- log 2 + 4(K+1) ≤ 0.07 N².
Hence Φ ≤ ½ N² log N + 7.4 N², and Lemma 6.1 applies. □
([numerical] exact Φ − ½N² log N: 3.91 N² at N = 100, decreasing to 2.94 N² at N = 10⁴; `code_A/margins.txt`.)

**Lemma 6.3 (R = √N/3; no logarithm) [proved; new].** For N ≥ 100 and λ_N = (N!)^{−1/2},
  P(f ∈ λ_N 𝓕_{N,√N/3}) ≥ exp(−10 N²).

*Proof.* Let R = √N/3, ρ₁ = R₁ = R + ½, p = λ_N g_{N,R}: c_N = 1, c_0 = −R^N/√N!, c_k = 0 otherwise. Since
N! ≥ (N/e)^N, |c_0| ≤ (√e/3)^N ≤ 1. The event is {sup_{|z|≤ρ₁} |f − p| ≤ η} with η = λ_N ε_{N,R} = (R/2)^N/(100 N √N!) ≤ 1.
Take K = 3N. For N ≥ 100:
- ρ₁² = N/9 + √N/3 + ¼ ≤ (1/9 + 1/30 + 1/400) N ≤ 0.147 N (as √N ≥ 10).
- log(1/η) = log(100N) + ½ log N! − (N/2) log N + N log 6 ≤ (log 6 − ½) N + 1.25 log N + 5.11 ≤ 1.43 N.
- Tail: Σ_{k>K} ρ₁^k/√k! ≤ (ρ₁^{K+1}/√((K+1)!)) Σ_{j≥0} (ρ₁/√(K+2))^j ≤ 1.3 ρ₁^{K+1}/√((K+1)!), since
  ρ₁²/(K+2) ≤ 0.05. With log m! ≥ m log m − m: log(ρ₁^{K+1}/√((K+1)!)) ≤ ½(K+1)(log(ρ₁²/(K+1)) + 1)
  ≤ ½(K+1)(log 0.049 + 1) ≤ −1.008(K+1) ≤ −3.02 N. So the tail is ≤ 1.3 e^{−3.02N} ≤ e^{−1.43N}/(2√π) ≤ η/(2√π).
- Each term: log(1/δ_k) = max(0, log(2(K+1)) + log(1/η) + k log ρ₁ − ½ log k!), and
  k log ρ₁ − ½ log k! ≤ ½ k log(e ρ₁²/k) ≤ ρ₁²/2 ≤ 0.0735 N (the maximum of ½k log(a/k) is a/(2e)). With
  log(6N + 2) ≤ 0.065 N: log(1/δ_k) ≤ 1.57 N.
Hence Φ ≤ log 2 + 4(3N + 1) + 2(3N + 1)(1.57 N) ≤ 9.42 N² + 15.2 N + 4.7 ≤ 9.6 N². □
([numerical] exact Φ: 3.73 N² at N = 100, decreasing to 2.69 N² at N = 10⁴; `code_A/margins.txt`.)

**Theorem 6.4 (lower bound) [proved].** For N ≥ 100,
  P⁰{M ≥ N} ≥ 3π exp(−10 N²)   and   P⁰{M ≥ N} ≥ 3π exp(−½ N² log N − 7.5 N²).
Consequently P⁰{M ≥ N} ≥ exp(−C N²) for all N ≥ 1, with the absolute constant C = 10⁵.

*Proof.* Let R ∈ {½, √N/3}, q = (1 + i)/2, and A = {f ∈ H : T_q f ∈ λ_N 𝓕_{N,R}}. A is closed (T_q is continuous and
λ_N 𝓕_{N,R} is closed), and P(A) = P(f ∈ λ_N 𝓕_{N,R}) because T_q preserves γ. Let f ∈ A ∩ 𝒫₀. By Proposition 5.8 (with
(d), applied to T_q f/λ_N ∈ 𝓕_{N,R}), U_{T_q f} has a local maximum m' with |m'| ≤ 2^{−N} and M_{T_q f}(m') ≥ N. By
translation covariance m = m' + q is a local maximum of U_f with M_f(m) = M_{T_q f}(m') ≥ N, and m ∈ D̄(q, 2^{−N}) ⊂ Q.
So Y_N(f) ≥ 1 on A ∩ 𝒫₀, and by (P0), P⁰{M ≥ N} = 3π E Y_N ≥ 3π P(A ∩ 𝒫₀) = 3π P(f ∈ λ_N 𝓕_{N,R}). Lemmas 6.2 and 6.3
give the two bounds. For 1 ≤ N < 100, P⁰{M ≥ N} ≥ P⁰{M ≥ 100} ≥ 3π e^{−10⁵} ≥ e^{−10⁵ N²}; for N ≥ 100,
3π e^{−10N²} ≥ e^{−10⁵ N²}. □

*Remark (scale).* The second bound is the target's lower bound; it uses the audited small-ball computation of [N066]
almost verbatim. The first bound is stronger for large N: the star of radius √N/3 places its N zeros where about N/9 are
expected, an overcrowding at scale √N, whose cost is of order N² (as for hole events at that scale), whereas a star of
bounded radius forces N zeros into a bounded disc, which costs ½ N² log N (Krishnapur's overcrowding theorem). The
analogous enlargement does not transfer directly to [N066] (tails of N₀): there the flower's central zero pins the angular
structure near |z| ≈ 1, where it has relative size R^{−N}, so ε would have to be super-exponentially small, which brings
back a term of order N² log N [heuristic, not checked].

## 7. Main result [proved, pending audit]

**Theorem (N067(b)).** There are absolute constants C, c > 0 such that, for every N ≥ 3,
  exp(−C N²) ≤ P⁰{M ≥ N} ≤ C exp(−c √N (log N)^{3/2}).
In particular exp(−½ N² log N − C N²) ≤ P⁰{M ≥ N} ≤ C exp(−c √N (log N)^{3/2}) for all N ≥ 3, which is the target.

*Proof.* Theorem 4.3 and Theorem 6.4. □

So γ_M(N) := −log P⁰{M ≥ N} satisfies c √N (log N)^{3/2} − C ≤ γ_M(N) ≤ C N². The order of decay remains open.

*What is imported and what is new (summary).*
- Imported, verified in this repository: [P] (Palm formula and measurability, 𝒫₀, Lemmas sectors, maxdisk, trap, flow, sink,
  translation covariance); [N066] Lemma U2 (with NSV Theorems 1.2 and 1.4 behind it), Lemma 3.2(iii) (β-bounds), the proof of
  Lemma 4.1 (small ball) and the bound Σ_{k≤N} log k! ≥ ½N² log N − 0.76N².
- Imported from the literature: NSV Theorems 1.2 and 1.4; Abreu 2022 Theorem 1 (λ_M = 1/(3π)); Gass–Stecconi 2024
  Theorem 1.1 (hypotheses checked in Lemma 4.2).
- New: Lemma 4.1, Lemma 4.2, Theorem 4.3 (the Palm conversion for maxima), Section 5 (robust star), Lemmas 6.1 (as stated,
  with general radius), 6.3, Theorem 6.4, and the main theorem.

## 8. Numerics [numerical; evidence only] (written 01:06 PST)

- `code_A/margins.py` → `code_A/margins.txt`: the margins of Lemmas 5.3–5.6 evaluated on grids for
  N ∈ {100, 150, 200, 400, 1000, 3000} and R ∈ {½, √N/3}. All ratios |perturbation|/|main term| are far below 1; the
  smallest margin is the top side of the channel (Lemma 5.5), ratio |E|/W_{g,y} ≤ 2.1·10⁻⁵ (N = 100, R = 3.33).
  Exact values: min_{|v|≤1} Re β = 0.582, max |β| = 1.582 (Lemma 5.3 uses 0.415 and 1.585); min W_{g,y}/(Nt) = 0.479 on the
  top side (Lemma 5.5 uses 0.214); arc margin min ⟨∇W_g, v⟩/N = 0.58 (R = ½) and 0.69 (R = √N/3) (Lemma 5.6 uses 0.30).
  The exact small-ball exponents are below the bounds of Lemmas 6.2 and 6.3 (quoted after those lemmas).
- `code_A/sim_star.py` → `code_A/sim_star.txt` (rerun with unbuffered output and capped descents, exit 0): for
  N ∈ {8, 12, 16, 24} (below the range N ≥ 100 of the proof), R ∈ {½, max(½, √N/3)}, four perturbation shapes h (random
  coefficients up to degree 3N, constant, z^{N/2}, z) normalised to sup_{|z|≤R+½} |h| = s ε, and s ∈ {1, 10³, 10⁶}
  (96 cases). Ascending curves from the N points ω^k R/2 (RK4, time 30) and descending curves from the same points and from
  40N points on |z − m| = R/4 (unit speed, step R/(40N), at most 4000 steps).
  - s = 1 (the tolerance of 𝓕) and s = 10³: all 64 cases pass: the N ascents end at one maximum m (spread ≤ 8·10⁻¹⁴,
    |∇U(m)| ≤ 5·10⁻¹⁶), the descent from ω^k R/2 ends at the zero near Rω^k for every k, and the descents from the circle
    reach all N ring zeros, none unfinished. For s = 1 also |m| ≤ 2^{−N} in all 32 cases (e.g. tilt, N = 24, R = ½:
    |m| = 2.5·10⁻¹¹ ≤ 2^{−24} ≈ 6·10⁻⁸).
  - s = 10⁶: all 24 cases with N ≥ 12 still pass (in one case 2 of the 480 circle descents stay unfinished; all 12 zeros are
    still reached). 5 of the 8 cases with N = 8 fail (constant and tilt shapes for both R; the z^{N/2} shape for R = ½, where
    the ascents no longer end at one point): there the perturbation has relative size 10⁶ · 2^{−8}/800 ≈ 5 and is not small
    (for tilt the maximum moves to |m| ≈ 0.45 and only 0–2 basins are reached).
  This illustrates that the certificate is far from tight (the margin in N is large), but it is evidence only.

## 9. What would change on the N067 sheet (after audit)

- Header line "Our progress": "(b) open" → "(b) partial: exp(−Cm²) ≤ P⁰{M > m} ≤ C exp(−c√m (log m)^{3/2}) for m ≥ 2;
  the order of decay remains open" (equivalent to §7, since {M > m} = {M ≥ m + 1}).
- Section "Previous results": unchanged (it records the literature: nothing on (b) before this work).
- Section "Our progress": replace "Part (b) (the decay of P⁰{M > m}) remains open; nothing is proved there." by the theorem
  of §7 and add to the mechanism paragraph: upper bound — N basins of area π whose closures contain the maximum lie in a disc
  of radius equal to their largest diameter, so one has diameter > √N/2 and passes near the maximum, which NSV's
  long-gradient-curve theorem makes superpolynomially unlikely; the Palm conversion uses a finite second moment of the
  number of maxima in a unit square (Gass–Stecconi). Lower bound — for every entire f with
  sup_{|z|≤R+½} |f − λ(z^N − R^N)| ≤ λ(R/2)^N/(100N), with R = √N/3, the potential has a maximum within 2^{−N} of 0 and the
  gradient curve through ω^k R/2 runs from it to the k-th zero, so M ≥ N; this event costs e^{−O(N²)} (with R = ½ it costs
  e^{−½N² log N − O(N²)}, which is the shape NSV's remark suggests). The heuristic "e^{−Cm²} via a hole" is superseded.
  Audit record line: add `targets/maxima-basin-tails/AUDIT.md`.
- The simulated tail (P⁰{M > m + 1}/P⁰{M > m} ≈ 0.5 for m = 15, …, 20) is consistent with both bounds.
- Nothing changes on the N066 sheet (the Remark after Theorem 6.4 explains why the enlargement does not transfer directly).

## 10. Points an auditor should attack hardest

1. **Palm conversion (P0) and Lemma 4.2.** The identity P⁰{M ≥ N} = 3π E Y_N with the Borel versions of [P, Lemmas meas(b),
   Nmeas]; the measurable cover A' of the outer-probability event of [N066, Lemma U2]; and the hypothesis check of
   Gass–Stecconi Theorem 1.1 for F = f' − z̄f: C² paths, and non-degeneracy of (F, ∂₁F, ∂₂F)(x) for every x (the matrix A
   at x = 0 and the translation identity F_f(x + z) = e^{z x̄ + |x|²/2} F_{T_x f}(z)).
2. **Lemma 5.5, top and bottom sides near the channel entrance**, where t ≈ 2^{−N}/e: the only exponentially small margins.
   Check (5.1), the use of 2^{−N} ≤ e t, and that the channel indeed starts at x_L = −N log 2 − 1 < −N log 2.
3. **Lemma 5.6 for large R**: the terms |z|² x in the arc condition and |z| |f| in the no-critical-point inequality grow
   like R²; R ≤ √N/3 is used only here.
4. **Lemma 5.7 and Proposition 5.8(b)**: the funnel overlaps the maximum disk; p_k lies on ∂D_m and in ω^k φ(T); the
   backward half of Γ_k converges to m by the maximum disk lemma, the forward half ends at a_k by the funnel; conclude
   m ∈ closure B(a_k).
5. **Lemma 6.3 (new arithmetic)**: |c_0| ≤ 1; the tail condition with K = 3N; the bound k log ρ₁ − ½ log k! ≤ ρ₁²/2;
   the final 9.6N². Lemma 6.2 is [N066, (4.1)] with ε' = 4^{−N}/(100N√N!) instead of 2^{−N−1}/(100N√(N+1)!).
6. **Theorem 6.4**: the localisation |m| ≤ 2^{−N} (Lemma 5.4), needed to put the maximum in Q after the translation T_q.

## Work log (Pacific time)
- 00:31–00:37 readings (§0); 00:37–00:47 plan (§1), file created, literature (§2).
- 00:47–00:52 conventions and upper bound (§§3–4); 00:54–00:58 robust star and probabilistic part (§§5–7);
  `code_A/margins.py` run.
- 01:00–01:08 hypothesis check of Gass–Stecconi Theorem 1.1 against the text, self-check of §§4–6, `code_A/sim_star.py`
  rerun (unbuffered), §§8–10, header and ledger. Constructor work ends here; next step is the hostile audit.
