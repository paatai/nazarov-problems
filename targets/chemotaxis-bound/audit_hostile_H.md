# Hostile audit H — chemotaxis-bound (N178), eighth pass (constructor_H.md)

Curated by Paata Ivanisvili

Audited file: `constructor_H.md` (671 lines, "version 3 (2026-12-10)", md5 `86fc5155748f8f6eca68c77b840b3939`, checked before starting and again
before writing), code `code_H/` (`check_T.py`, `out_A.txt`–`out_D.txt`).
Context read: `ROLES.md`; `NOTE.md`; `AUDIT.md` (passes 1–7, the coordinator's seventh-pass verdict, the eighth-pass entry); `audit_hostile_G.md`; the paper,
version 7 (`paper/chemotaxis-bound/main.tex`: thm:O, thm:P, cor:Q, lem:rep, lem:masscomp, lem:early, lem:trap, the "Regularity" paragraph of prop:pass,
prop:T0, rem:gap, prob:twosided); KNRY = arXiv:2004.06441 (TeX `data/src/P126/main.tex`: Theorem 1.1 and the text after it, the §2 heuristics, Theorem 3.3, §9).
Auditor code and outputs: `code_hostile_H/` (four scripts, six outputs). Every run used one thread at nice 10, at most two runs at a time, and each run took
under four minutes. The constructor's parts (C) and (D) were rerun into `/tmp` and reproduce `code_H/out_C.txt` and `code_H/out_D.txt` exactly.
No git write command was run.

## Overall verdict

**No numbered result fails.** Every lemma, proposition, theorem, corollary and example tagged [proved] in constructor_H is correct as stated. One
sentence of commentary is not proved (F1), and one parenthetical remark in Example 3.7 needs a fix (F2). The results that carry the pass:
- Lemma 2.2 (the Feynman–Kac representation of the consumed mass);
- Proposition 3.3 (Lemma T′: C = 1 on windows of length ≥ γ/4);
- Proposition 3.6 (Lemma T exactly as posed in rem:gap(b), so the question of prob:twosided is answered yes);
- Theorems H, H′ and H2 (the two-sided formula τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}} in all regimes, for radial data);
- Corollary 4.3 (in the gap regime, the formula L²/max{γ, log(εM₀)} and the source's sharpness belief fail).

Four minor fixes are required. None changes a main statement:
- **F1.** The sentence "(T) in the form posed must lose a factor of order 1/(εθ)" is not proved. Only its conditional premise is, and it is not clear that
  the premise is ever met. The sentence should be reworded; no result depends on it.
- **F2.** Example 3.7's potential is C^{1,1}, not C², so it does not literally satisfy "every hypothesis used in the proof of Proposition 3.3".
- **F3.** Attribution. Example (b) of Corollary 4.3 refutes the necessity reading of the source ("exactly when γ ≫ log(εM₀)"). The source's sharpness belief
  itself is refuted by example (a).
- **F4.** Ledger: (S6) has had one earlier check, not two.

**Numerics (evidence only).** Along actual solutions of the coupled system:
- the inequality of Proposition 3.3(c) holds with a margin of at least 23 at γ = 100 and 44 at γ = 400;
- the inequality of Proposition 3.6 holds with a margin of about 10⁴.

A Monte Carlo check confirms the identities of Lemma 3.2 term by term; the residual is Euler bias that shrinks linearly with the time step. It also gives
E|X_u|² ≤ 0.374 against the proved 2.01, and EJ/(θw/γ) ≥ 20 against the proved 1.66.

**Novelty.** No published work proves a lower bound on the chemotactic half-time, a two-sided half-time bound, or a trapped-reaction estimate for this
system. Propositions 3.3 and 3.6, Theorems H, H′ and H2, and Corollaries 4.3 and R are NEW AS FAR AS WE CAN TELL (§10).

## 1. Per-claim verdicts

| # | claim (constructor_H lines) | verdict |
|---|---|---|
| 1 | §1.3: Lemma B1 and Proposition T0, re-derived (l. 119–134) | **VALID** |
| 2 | Lemma 2.1 and the strong solution X^{x,t} (l. 139–171) | **VALID** (optional O2) |
| 3 | Lemma 2.2, Feynman–Kac (2.1)–(2.2) (l. 173–207), including (S6) | **VALID** |
| 4 | Lemma 3.1, E\|X_u\|² ≤ 2.01 up to τ_C (l. 213–246) | **VALID** (optional O1) |
| 5 | Lemma 3.2, virial and potential identities, Cauchy–Schwarz (l. 248–263) | **VALID** |
| 6 | Proposition 3.3 = Lemma T′ (l. 265–286) | **VALID** |
| 7 | Remark 3.4 (l. 287–297) | **VALID** |
| 8 | Lemma 3.5 (l. 299–321) | **VALID** |
| 9 | Proposition 3.6 = Lemma T as posed (l. 323–350) | **VALID** |
| 10 | "(T) in the form posed must lose a factor of order 1/(εθ)" (l. 15–17, 352–355) | **NOT PROVED**; reword (F1). Affects no result |
| 11 | Proposition S (l. 357–373) | **VALID** |
| 12 | Example 3.7 (l. 375–400) | **VALID WITH FIXES** (F2) |
| 13 | Theorem H (l. 406–428) | **VALID** |
| 14 | Theorem H′ (l. 430–444) | **VALID** |
| 15 | Theorem H2 (l. 446–472) | **VALID** |
| 16 | Corollary 4.1 (l. 474–488) | **VALID** |
| 17 | Lemma 4.2 (l. 490–500) | **VALID** |
| 18 | Corollary 4.3 and §0 item 5 (l. 502–532, 33–39) | **VALID WITH FIXES** (F3, attribution only; all arithmetic is correct) |
| 19 | Corollary R and the comparison with KNRY §9 and §2.2 (l. 538–559) | **VALID** (optional wording O3) |
| 20 | Remark 5.1, tagged [failed] (l. 561–566) | **VALID** as a [failed] tag |
| 21 | Ledger and dependencies (l. 622–653) | **VALID WITH FIXES** (F4) |
| 22 | §6 numerics (l. 570–618) | match the committed outputs; (C) and (D) reproduce exactly |

## 2. §1.3 and Lemma 2.1

**Lemma B1, first bound.**
- For R ≥ 1, RH′(R) = −χA_H(R) = −γ/4, so (F3) gives d(R²/2) = (2 − γ/4)dt + 2(R²/2)^{1/2}dβ. This is the squared Bessel equation of dimension
  2 − 2μ with μ = γ/8.
- Pathwise uniqueness for that equation makes R²/2 equal to the squared Bessel process Y until Y first reaches ½. That happens before Y reaches 0, so
  τ₁ ≤ T₀.
- The Göing-Jaeschke–Yor law, T₀ =ᵈ x/(2G_μ) from x = |y|²/2, gives |y|²/(4G_μ). For μ ≥ 1, G_μ dominates a standard exponential, so
  P(τ₁ ≤ s) ≥ e^{−|y|²/(4s)}.

Correct. The second bound (Paley–Zygmund) is the paper's.

**Proposition T0.** lem:masscomp gives M(½,t) ≥ ∫ρ₁(y,0)P(|X^{H,y}_t| < ½)dy − D(t) for t ≤ τ_C. On {τ₁ ≤ s}, the remaining time t − τ₁ is at least ½.
So the strong Markov property at τ₁ (lem:rep(a)) and (F6) at |z| = 1 give the factor c₃. Correct. Lemma B1 and Proposition T0 have now been checked by two
hostile passes (G and this one).

**Lemma 2.1.**
- (i) The Hessian eigenvalues of Φ̃(·,u) are −χρ₂ + χA/r² ∈ [−γ, γ/2] and −χA/r² ∈ [−γ/2, 0]. So b is in fact γ-Lipschitz; the stated 3γ/2 is a correct,
  weaker bound (O2, no change needed).
- (ii) K₁ < ∞ because H²(ℝ²) ⊂ L^∞ and ρ₁ ∈ C([0,T′]; H²). The bounds on ∂_u b and ∂_u k and the Hölder bound on k are right.
- (iii) The sign ∂_uΦ̃ ≥ 0 is the key point, and it is right: ∂_uA(r,u) = −ε∫_0^r ρ₁ρ₂ v dv ≤ 0 and ∂_uΦ̃ = −χ∫_0^{|x|}∂_uA v^{−1}dv.
  - The normalization Φ̃(0,u) = 0 is essential: ∂_uΦ itself has no sign, because the logarithmic kernel changes sign at distance 1.
  - The C^{1,2} regularity at the origin (D²Φ̃(0,u) = −(χρ₂(0,u)/2)I) follows from the stated limits of φ″ and φ′/r.

## 3. Lemma 2.2 (Feynman–Kac) and (S6)

This lemma is the passage from one particle to D. I checked each step against its hypotheses.

1. *Backward equation.* The time-reversed coefficients b̂(x,ŝ) = b(x,T−ŝ) and k̂ are bounded on ℝ²×[0,T−t]. b̂ is Lipschitz in x (Lemma 2.1(i)) and in ŝ
   (Lemma 2.1(ii)); k̂ is α-Hölder in x and Lipschitz in ŝ. So the parabolic Hölder hypotheses of [Fr, Ch. 1] hold globally.
2. *Decay.* f has compact support, so the Gaussian bounds for Γ and its derivatives give Gaussian decay of ψ, ∇ψ, D²ψ and ∂_uψ on [t, T−δ]. Interior Schauder
   estimates would also do.
3. *Feynman–Kac.* The stochastic integral has a bounded integrand on [s, T−δ]. The limit δ → 0 uses only boundedness and continuity of ψ up to u = T.
4. *Duality.* g(u) = ⟨ρ₁(u), ψ(u)⟩ pairs a Lipschitz L²-valued map with a C¹ one, so g is absolutely continuous. Integrating by parts (ρ₁, ψ ∈ H², and
   ρ₁b ∈ H¹ because b ∈ W^{1,∞}) gives g′ = 0. The limit δ → 0 uses ‖ρ₁(T−δ) − ρ₁(T)‖₁ → 0, from (S1).
5. *Extension.* Both sides of (2.1) are finite measures in f and agree on C_c^∞, so they agree on bounded Borel f. (2.2) follows with f ≡ 1 and (S5).

**(S6)** is used in step 4. It had been checked once before: by hostile G (R2), in the proof of prop:pass, which the seventh-pass verdict lists as single
pass. I re-derived it. By (S1) and Lemma 2.1(i), each of Δρ₁, ∇ρ₁·∇Φ, ρ₁ΔΦ = −χρ₁ρ₂ and ερ₁ρ₂ lies in L^∞_loc([0,∞); L²). The equation holds in
distributions, so the distributional derivative of t ↦ ρ₁(t) ∈ L² lies in L^∞_loc(L²). Hence the map is in W^{1,∞}_loc(L²), that is, locally Lipschitz,
and the equation holds in L² for a.e. t. Correct.

**How particles in B_{1/2} are followed.** The particle started at x at time t moves by X^{x,t} with the actual drift on all of [t,T], and is not kept
in B_{1/2}; (2.2) counts its killing wherever it happens. Restricting the x-integral in (2.2) to B_{1/2} is legitimate because the integrand is nonnegative.
This is exactly what Proposition 3.3(c) does. So M(½,t) is the mass in B_{1/2} at the start of the window, followed afterwards by the full flow. Lemma 2.2
holds for every T; no τ_C restriction enters here.

## 4. Lemma 3.1 (second moment up to τ_C)

This is the only place where t + w ≤ τ_C is used, through the bathtub bound (F2). Checked:
- **(a)** Y = |X|² solves dY = b₁(u,Y)du + σ(Y)dβ, where β is a standard Brownian motion (Lévy's characterization, since |e| = 1).
- **(b)** b₂ is bounded (|b₂| ≤ 4 + γ/2) and γ-Lipschitz. σ(y) = 2√2√(y⁺) satisfies |σ(y) − σ(y′)|² ≤ 8|y − y′|. Pathwise uniqueness, plus weak existence
  through |X^{H,x′}|², gives (Yamada–Watanabe) a strong solution with the law of |X^{H,x′}|².
- **(c)** b₁ ≤ b₂ means A(√y,u) ≥ A_H(√y) for all y ≥ 0 and u ≤ T ≤ τ_C. That is (F2), which also covers r ≥ 1, where A_H = θ/4.
  - The direct proof in the parenthesis (l. 232–234) is complete. The local time of Y − Z at 0 vanishes by [RY IX.3.3], because d⟨Y−Z⟩ ≤ 8|Y−Z|du.
  - In Tanaka's formula the martingale part is a true martingale: E∫(σ(Y) − σ(Z))² ≤ 8E∫(Y + Z) < ∞, since |X_u| ≤ |x| + γ(u−t) + √2|W_u − W_t|.
  - On {Y > Z}, b₁(v,Y) − b₂(Z) ≤ b₂(Y) − b₂(Z) ≤ γ(Y − Z). Gronwall gives E(Y_u − Z_u)⁺ = 0, and continuity gives Y ≤ Z for all u, a.s.
  - The same argument gives the monotone coupling in the initial value.
- **(d)** For |x′| ≥ ½ ≥ |x|: E Y_u ≤ E Z^{(|x|²)}_u ≤ E Z^{(|x′|²)}_u = E|X^{H,x′}_v|². Average against e^H on {|x′| ≥ ½} and use the invariance (F4),
  extended to f = |y|² by monotone convergence. This gives E Y_u ≤ E_{π_H}|y|²/π_H(|y| ≥ ½).
- **(e)** π_H(B_{1/2}) ≤ ½, because e^{H−H(0)} = 1 on B_{r₁} ⊃ B_{1/2} and ∫e^{H−H(0)} ≥ π/2. The tail term is 4(2/e)^{12.5}/21 = 0.00412 at γ = 100 and
  decreases in γ. So E Y_u ≤ 2·1.0042 ≤ 2.01.

Hostile attempts:
- ρ₂ outside B₁ (where η > 0 on B₂ \ B₁) only increases A, so it cannot break b₁ ≤ b₂.
- A start on |x| = ½ with a fully eaten core gives a flat well bottom. Numerically, E|X|² then tends to about 0.36.
- The bathtub bound is needed at u = T = τ_C itself; there D(τ_C) = πθ/2 ≤ πθ/2.

**O1 (optional).** I did not confirm that the cited comparison theorem [RY IX.3.7] is stated for a time-dependent drift b₁(u,y). The direct
Tanaka–Gronwall argument covers it, so make that the proof and cite RY only for IX.3.3 and Tanaka's formula.

## 5. Lemma 3.2, Proposition 3.3, Remark 3.4

**Lemma 3.2.**
- (a) Itô gives d|X|² = (4 + 2X·b)du + 2√2X·dW, with X·b = −χA. The stochastic integral is a martingale.
- (b) Itô for Φ̃ ∈ C^{1,2} gives dΦ̃ = (∂_uΦ̃ + |b|² + ΔΦ̃)du + √2 b·dW, with ΔΦ̃ = −χρ₂; the integrand is bounded by √2γ. The three signs in the inequality
  are right: ∂_uΦ̃ ≥ 0, −EΦ̃(X_T,T) ≥ 0, and Φ̃(x,t) ≥ −γ|x|²/4.
- (c) χA(R) = R|b|, then Cauchy–Schwarz on Ω×[t,T].

The Monte Carlo check (§9, M2 and M3) confirms (a) and (b) term by term, including the sign of the time-dependent term.

**Proposition 3.3.**
- α ≥ 2w − (K₂ − |x|²)/2 ≥ 2w − 1.005 > 0 uses Lemma 3.1 at u = T.
- E∫R² ≤ K₂w uses Lemma 3.1 at each u, and Fubini.
- Cauchy–Schwarz gives E∫|b|² ≥ α²/(K₂w); this needs α ≥ 0, which holds.
- For w ≥ 25, (2w − 1.005)²/(2.01w²) ≥ 1.9108 (and it increases in w). The boundary term satisfies −γ|x|²/4 ≥ −γ/16 ≥ −w/4. So χEJ ≥ 1.66w.
- (b) follows from J ≤ θw and concavity of j ↦ 1 − e^{−εj}. (c) is (2.2) restricted to B_{1/2}, and (3/2)(1 − e^{−1}) = 0.948.

The only hypotheses used are γ ≥ 100 (for Lemma 3.1(e)), w ≥ γ/4 and t + w ≤ τ_C. If τ_C = ∞, the bathtub bound holds for all u. Sanity check: per particle,
E[1 − e^{−εJ}] ≤ 1 − e^{−εθw}, and the claimed factor 3/(2γ) is ≤ 1.

**Remark 3.4.**
- (a) (0.995)²/2.01 = 0.4925. U(t) ⊃ B_{γ^{−1/2}}, because Φ̃ ≥ −γ|y|²/4. And 0.24·0.632 = 0.152 ≥ 0.15.
- (b) The list of hypotheses actually used is accurate; see F2 for how Example 3.7 uses it.

## 6. Lemma 3.5, Proposition 3.6 and F1

**Lemma 3.5.**
- On B̄_{2δ}, Φ̃ ≥ −γ(2δ)²/4 = −0.04 and 2δ ≤ 0.1, so σ is at most the hitting time of B̄_{2δ}.
- *Comparison.* R − R̄ has no martingale part. While both exceed δ, its derivative is ≤ R^{−1} − R̄^{−1} < 0 wherever R > R̄. So R ≤ R̄ on [t,S], and the case
  analysis at T̄ is right. R̄ has the law of |B| up to its hitting time of δ (lem:trap, Step 1).
- *Occupation time.* |z − x| ≤ 0.6 for |z| ≤ 2δ, and |B̄_{2δ}| = 4πδ². So E_xO ≥ δ²E₁(0.27), and E₁(0.27) = 0.984933 (recomputed).
  sup_y E_yO ≤ δ²(1 + log(h/δ²)). The strong Markov property is applied at T. And h/δ² = 25γ/3.

**Proposition 3.6.**
- For |y| ≤ ½ and s + w′ ≤ τ_C: G(y,s) ≥ (2w′ − 1.005)²/(2.01w′) − 0.04 = 0.08045 − 0.04. On {σ ≤ t + ⅓}, σ + w′ ≤ t + 1 ≤ τ_C.
- The space–time process (X_u, u) has drift (b(x,u), 1), which is Lipschitz in (x,u) on [0,T′] by Lemma 2.1(i)–(ii). So it is strong Markov, and the
  conditional expectation given F_σ equals G(X_σ,σ)/χ on {σ ≤ t + ⅓}.
- Hence E∫_t^{t+1}ρ₂ ≥ (0.04044θ/γ)P(σ ≤ t + ⅓) ≥ 0.0397θ/(γ(1 + log 25γ)).
- The second claim follows from J ≤ θ and concavity.
- *Consequences.* (1 − e^{−εθ})/ε ≥ 0.632θ min{1, 1/(εθ)}; εθ ≤ γ²/c under χγ/ε ≥ c (since θ = γ/χ); 0.0396·0.632 = 0.02503; and 1 + log(25γ) ≤ γ^{1/2}
  for γ ≥ 100 (8.82 ≤ 10 at γ = 100, and the left side grows more slowly).

So (T) of rem:gap(b) holds under the hypotheses of thm:P (which include χγ/ε ≥ c and γ ≥ γ₀ ≥ 1000), with C = 7/2 and κ = 0.0249 min{1,c} ∈ (0,1],
which depends only on c. It holds for all t ≥ 0 with t + 1 ≤ τ_C. This answers the second question of prob:twosided.

**F1 (the necessity claim).**
- *Where it is.* §0 item 1 (l. 15–17) says: "when εθ = γ²/c and γ is large, no bound of the form (T) with C < 2 holds at a time when ‖ρ₁(t)‖₁ ≤ 2M(½,t).
  So (T) in the form posed must lose a factor of order 1/(εθ)". The text after Proposition 3.6 (l. 352–355) repeats the conclusion, and so does the
  eighth-pass entry in AUDIT.md ("a loss of order 1/(εθ) is necessary in the posed form").
- *What is proved.* The first sentence is correct: at such a time, ∫_t^{t+1}∫ρ₁ρ₂ ≤ ‖ρ₁(t)‖₁/ε ≤ 2cθγ^{−2}M(½,t).
- *What is missing.* The second sentence needs an admissible solution (the hypotheses of thm:P with εθ = γ²/c and γ large) and a time t ∈ [1, τ_C − 1] with
  M(½,t) > 0 and ‖ρ₁(t)‖₁ ≤ 2M(½,t). A time with M(½,t) > πγ^C/(2κε) would also do, since ∫_t^{t+1}∫ρ₁ρ₂ < πθ/(2ε) before τ_C. Neither is exhibited.
- *Why it is doubtful.* Under (1.6), ‖ρ₁(t)‖₁ ≥ M₀ − πθ/2 for t ≤ τ_C. So the premise needs about half of ρ₁ to sit in B_{1/2} at least one unit of time
  before τ_C. Meanwhile, by Proposition 3.3, each trapped particle is killed at an average rate of at least 1.66εθ/γ ≍ γ over windows of length γ/4.
  Heuristically the trapped mass is consumed about as fast as it arrives, which works against the premise.

Fix: state only the conditional ("(T) with C < 2 fails at every t ≤ τ_C − 1 with ‖ρ₁(t)‖₁ ≤ 2M(½,t), if such times exist"), or tag the necessity claim
[heuristic]. Correct the AUDIT.md entry the same way. Nothing else depends on the claim: Proposition 3.6 and every consequence use the consumed-mass form.

## 7. Proposition S and Example 3.7

**Proposition S.**
- (1) ∫(4 − 2χA)e^φ r dr = ∫(2r²e^φ)′dr = 0. The boundary terms vanish because e^φ ≤ (2/e)^{γ/8}r^{−γ/4} for r ≥ 1. So E_{π_Φ}[χA] = 2.
- (2) rφ′ = −χA is absolutely continuous even for Borel ρ₂, which gives E|∇Φ̃|² = χE[ρ₂].
- (3) Cauchy–Schwarz.
- (4) The radial law under π_Φ has a density ∝ e^{φ−h} with respect to the law under π_H. This density is nonincreasing, since (φ − h)′ = −χ(A − A_H)/r ≤ 0
  by the bathtub bound. Chebyshev's integral inequality, applied with the nondecreasing r², gives E_{π_Φ}R² ≤ E_{π_H}R² ≤ 1.0042.

Step (4) handles an intact core correctly: no lower bound on ∫e^{Φ̃} is needed.

**Example 3.7.**
- (i) e^{Φ̃} ≤ e^{−qγ/8} = γ^{−1} off B_{r_c} (because r_c² ≥ ½), and ∫e^{Φ̃} ≥ 2π/(qγ). So ∫ρ₂dπ_Φ ≤ qθ + θγ^{−1}·4π·qγ/(2π) = 3qθ.
  - My quadrature gives ∫ρ₂dπ_Φ = 0.369, 0.0556 and 0.0074 for γ = 10², 10³, 10⁴, against 3q = 1.105, 0.166 and 0.0221. The values are the same for
    η = 1_{B₁} and η = 1_{B₂}.
- (ii) The invariance argument is right: e^{Φ̃} ∈ C^{1,1} is a stationary weak solution, and with a bounded Lipschitz drift the Fokker–Planck equation has
  unique solutions among finite measures. Also π_Φ(B_{1/2}) ≥ ½ (computed: 0.90, 0.97, 0.99).

**F2.**
- *The problem.* The parenthesis in (ii), "which satisfies every hypothesis used in the proof of Proposition 3.3, Remark 3.4(b)", is not literally right,
  and neither is the conclusion "on the basis of those hypotheses alone". Remark 3.4(b) lists the regularity of Lemma 2.1, i.e. Φ̃ ∈ C^{1,2}. Here ρ₂ jumps
  at r_c, so D²Φ̃ jumps there and Φ̃ is only C^{1,1}.
- *What is unaffected.* Statement (ii) itself is proved, by invariance.
- *Fix, either one:*
  - (a) replace the jump by a continuous monotone ramp on [r_c − δ′, r_c], lowering the inner level so that the eaten mass stays ≤ πθ/2; the bounds change
    by a factor 1 + o(1) as δ′ → 0;
  - (b) note that Itô's formula holds for W^{2,∞}_loc functions of a nondegenerate diffusion (Krylov), so the proof of Proposition 3.3 applies verbatim to
    this potential.

## 8. §§4–5 and the ledger

**Theorem H.**
- a := min{Λ₁, Λ₂ − log Λ₂} satisfies Λ_T/2 ≤ a ≤ Λ_T and ae^a ≤ e^{Λ₂}.
- At s = L²/(4a) + ½, Proposition T0 gives M(½,s) ≥ c₃M₀e^{−a} − 2πθ ≥ c₃M₀e^{−a}/2, since c₃M₀e^{−a} ≥ 14γθ ≥ 4πθ.
- Apply Proposition 3.3(c) on [s, s+w]; under the contradiction hypothesis, w ≥ γ/4 and s + w < τ_C. With 1 − e^{−x} ≥ 0.632 min{x,1}, this gives
  D(s+w) ≥ 0.474(c₃/γ)min{x,1}M₀e^{−a}.
- If x ≥ 1, D(s+w) ≥ 6.64θ. If x < 1, D(s+w) ≥ 0.1185·14θ = 1.659θ > πθ/2.
- No relation among ε, χ and γ is used: Proposition T0 needs γ ≥ 1000 and the support hypothesis, and Proposition 3.3 needs γ ≥ 100.

**Theorem H′.** Proposition T0's bound is monotone in t, so M(½,t) ≥ c₃M₀e^{−a}/2 on [s, s+k]. Proposition 3.6 is applied on k unit windows. The constants:
0.02503·510/2 = 6.38, and 0.02503·510/8 = 1.596 > π/2 = 1.571 (narrow, but correct).

**Theorem H2.**
- *Lower bound.* The minimum in Λ_A is at most log 2 + m, so Λ_A ≤ max{γ, 8m + 8 log 2} ≤ 9Q*. With 16(ω+4) ≤ 128, Theorem A gives the bound.
- *Upper bound, Case 1* is cor:Q(a).
- *Upper bound, Case 2.* Λ_T ≥ m − γ/2 ≥ m/2.
  - (2a) is Theorem H.
  - (2b) log(εM₀) > m − log(γm), and a_B > m − 3 log γ − log m − C₁ ≥ m/2. This uses that y/2 − log y increases on [2,∞), and the choice of γ₆(c). Then
    Theorem B applies.

This answers prob:twosided for radial data. The threshold B₂(c) ≥ B₁(c) is larger than cor:Q's, and it is stated explicitly.

**Corollary 4.1.** The identity m = log(εM₀) + min{log L², log(1/(εθ))} holds. For Q ≤ 2Q* in the case log(εM₀) > 2γ: the choice of γ₆(c) gives
log(M₀/θ) ≥ log(εM₀)/2. Parts (a) and (b) follow.

**Lemma 4.2.**
- KNRY Theorem 3.3 (TeX l. 975) allows χ = 0, so (S1) and (S6) hold. Lemma 2.2 with b ≡ 0 then gives ρ₁(T) ≤ e^{TΔ}ρ₁(0).
- |x − y| ≥ L/2 − 2 ≥ L/4, since L ≥ 8.
- D(t) ≤ εθ∫_0^t∫_{B₂}ρ₁, by 1 − e^{−z} ≤ z; |B₂|/(4πs) = 1/s; and E₁(z) ≤ e^{−z}/z.
- At t = L²/(64λ), the bound is θ/λ ≤ θ < πθ/2.

**Corollary 4.3.**
- (a) m = N + 2 log B and Λ_T = N + log(B/C₅). L² ≥ γΛ_T for large N, which gives the displayed two-sided bound. Also log(εM₀) = 2 log B < B, so
  L²/max{γ, log(εM₀)} = L²/B, while τ_Cγ/L² → 0.
- (b) The hypotheses hold: εM₀/γ = e^{KB}/B ≥ B (because e^y ≥ y² for y > 0), M₀/θ ≥ B, and χγ/ε = B²e^N ≥ 1. log(εM₀) = KB, and m = KB + N = Q* for large N.
  τ_D > e^N/(64KB) by Lemma 4.2. So τ_D/τ_C ≥ (KB+N)/(256KB)·(1 + o(1)).
- (c) 4L²/Q* + 2 ≤ 6L²/Q* exactly when L² ≥ Q*.

**F3 (attribution).**
- *What the source says.* KNRY's text after Theorem 1.1, quoted correctly at l. 520–523, makes three statements:
  1. a belief that (1.7) is sharp up to a logarithmic correction in γ;
  2. a sufficient condition: chemotaxis "can significantly improve reaction rates if γ ≫ log(M₀ε)";
  3. "only if γ is sufficiently large".
- *What each example refutes.* Example (a) refutes statement 1 in the gap regime. Example (b) refutes neither 2 nor 3: in (b), γ = B ≥ B₂(1) is large. What
  (b) refutes is the necessity reading, "significant improvement exactly when γ ≫ log(εM₀)". That reading is version 7's paraphrase, and it is implicit in the
  sharpness belief combined with τ_D ≍ L²/log(εM₀).
- *Where it is misattributed.* Corollary 4.3(b) itself says this correctly (l. 523–525: (b) shows that the condition is "not necessary", (a) that Theorem 1.1
  is not sharp). But §0 item 5(c) calls the necessity reading "the source's belief as read in version 7 of the paper", and the coordinator's AUDIT.md entry
  drops the qualifier: "the source's belief fails (an unbounded gain τ_D/τ_C with γ ≪ log(εM₀))". Both attach the failure of the belief to (b).

Fix: attribute the failure of the sharpness belief to (a), and present (b) as refuting the necessity reading. Add one sentence saying that the source's literal
sufficient condition, and its "only if γ is sufficiently large", are consistent with (b).

**Corollary R.**
- *Lower bound.* D(t) ≤ εθM₀t.
- *Upper bound.* M(½,t₀) ≥ c₃M₀/8 − πθ/2 ≥ c₃M₀/16, since M₀/θ ≥ C₆γ ≥ 8π/c₃. Then Proposition 3.3(c) applies, and q = 16πγθ/(3c₃M₀) ≤ ½ exactly when
  M₀/θ ≥ C₆γ. Finally 0.632·27 = 17.06 ≥ 16π/3 = 16.76.
- *Quotations.* The quotations of KNRY §9 (TeX l. 3174–3214) and the heuristic τ_C ∼ L²/γ + 1/(M₀ε) (§2, l. 857–860) are verbatim.

**O3 (optional).** "is thus proved up to a factor γ in the second term" refers to the upper bound; say "the upper half of the heuristic". Only π/(2εM₀) is
proved on the lower side, plus L²/γ under the conditions of Theorem A.

**Remark 5.1.** The three obstructions are real. In particular, ∂_u(Φ(x,u) − Φ(0,u)) = −(χ/2π)∫log(|x−y|/|y|)∂_uρ₂(y,u)dy has a kernel of both signs. The
tag [failed] is appropriate.

**F4 (ledger).**
- *The inconsistency.* l. 649 says "(S1)–(S6), (F1)–(F6), (F9)–(F11) are verified (two passes)", while l. 84 says that (S6) was "verified pass 7".
- *The facts.* (S6) is the "Regularity" paragraph of prop:pass, which the seventh-pass verdict lists as single pass (hostile only). It has now been
  re-derived here (§3).
- *Fix.* List (S6) as one earlier pass (hostile G, R2) plus this audit. Likewise, (F7) and (F8) now have two hostile checks (G and H), but no blind
  reconstruction unless blind H covers them.

## 9. Numerics (evidence only; `code_hostile_H/`)

**M1. The coupled system** (`coupled_check.py`, outputs `out_coupled_a.txt`, `out_coupled_b.txt`).
- *Scheme.* Radial finite volumes for n = 2πrρ₁, with Scharfetter–Gummel fluxes for V = log r + Φ, implicit Euler, and ρ₂ = θη exp(−ε∫ρ₁). η = 1 on B₁,
  with a smooth cutoff on [1, 1.2]. ρ₁(0) is a Gaussian ring of width 0.3 at |x| = L − 1.
- *Accuracy.* Mass balance holds to 10⁻¹². The consumed mass computed from ρ₁ and from ρ₂ agrees to 2.5·10⁻³ (relative). Halving h and dt (case A) changes
  nothing at the printed precision.
- *What the table shows.* "Ratio" is the left side divided by the right side of the claimed inequality, minimized over all windows [t, t+w] ⊂ [0, τ_C] on a
  0.02 grid. The "density" column is the D-increment divided by εwM(½,t), in units of θ/γ.

| case | γ | ε | M₀ | L | τ_C | Prop. 3.3(c), w = γ/4: min ratio (windows) | density / (θ/γ) | Prop. 3.6: min ratio |
|---|---|---|---|---|---|---|---|---|
| A | 100 | 10⁻² | 30 | 8 | 16.4 | no window fits | — | 9.3·10³ |
| B | 100 | 10⁻³ | 100 | 8 | 47.4 | 23.2 (1117) | 34.4 | 9.5·10³ |
| C | 100 | 3·10⁻³ | 15 | 16 | 111.6 | 26.3 (4310) | 38.1 | 9.5·10³ |
| D | 400 | 2·10⁻³ | 40 | 8 | 114.7 | 43.8 (733) | 59.6 | 2.0·10⁴ |
| E | 100 | 1 | 1.2 | 8 | ∞ (M₀ < π/2) | 68.5 (2746) | (εθw > 1) | 1.2·10⁴ |
| F | 100 | 10 | 1.2 | 8 | ∞ | 84.8 (378) | (εθw > 1) | 2.6·10⁴ |

In cases A–D nearly all of ρ₁ is trapped (the maximum of M(½,t)/M₀ is at least 0.99). By τ_C the core has been eaten from the inside out:
ρ₂/(θη) ≈ 0 for r ≤ 0.2, 0.08 at r = 0.5 and 0.47 at r = 0.7. The smallest density met on a window of length γ/4 is 34–60 θ/γ. This agrees with the
constructor's prescribed-history values (24–64 θ/γ).

**M2. Monte Carlo of the linear flow** (`mc_identities.py`, outputs `out_mc_01.txt`, `out_mc_23.txt`).
- *Setup.* γ = 100, w = 25, 4000 paths, Euler–Maruyama with dt = 5·10⁻⁴, starts |x| = ½ and 0.
- *Histories* (each reaches eaten mass exactly πθ/2): a thinning core (r_c = 0.75, q → 0.111); an expanding hole (r_c → r₁ by u = 5); a narrow intact core
  of radius 2γ^{−1/2} inside a growing eaten annulus; and the worst static thinned core, q = 0.131.
- *Results:*
  - the virial identity (a) holds to 0.5%, and the potential identity (b) to 0.7–2.1%;
  - the Cauchy–Schwarz ratio is 0.38–0.82, so at most 1 as it must be;
  - max_u E|X_u|² ≤ 0.374;
  - EJ/(θw/γ) = 25.2, 31.2, 45.7 and 20.0.

**M3. Time-step check** (`mc_dt_check.py`, output `out_mc_dt.txt`). The residual (right side minus left side) of the potential identity on [0,5]:
- expanding hole: 7.55, 4.16 and 2.44 for dt = 10⁻³, 5·10⁻⁴ and 2.5·10⁻⁴;
- static thinned core: 1.58, 1.10 and 0.89.

Both extrapolate linearly to about 0.7, an error of the spatial tables that is the same for both. So the time-dependent term, E∫∂_uΦ̃ ≈ 2.9 here, enters
with the stated sign; a sign error would leave a residual of about 5.9.

**M4. Arithmetic** (`arith_checks.py`, output `out_arith.txt`): E₁(0.27) = 0.984933; (2w − 1.005)²/(2.01w²) = 1.91085 at w = 25; the value 0.08045 at
w′ = ⅔; and the Example 3.7 quadratures of §7.

**Limits.** All runs have γ ≤ 400, far from the gap regime. They cannot test uniformity over all depletion histories, and they prove nothing.

## 10. Literature and novelty

Searches done (2026-12-10):
1. **OpenAlex** `filter=cites:W4302571180` (KNRY, journal record): 17 citing works, the same set as in pass 7. The relevant ones:
   - Gong–Kiselev, one dimension (Commun. Math. Sci. 22 (2024), no. 5; arXiv:2103.14623);
   - An–Kiselev–Yao, flux-limited chemotaxis (J. Math. Biol. 92 (2026), no. 4, article 57; arXiv:2508.13704);
   - Andrade–Kiselev, anomalous diffusion (a SIAM journal, 2026; arXiv:2412.19940).

   None has a lower bound on the chemotactic half-time, a two-sided bound, or a reaction-rate bound in terms of the trapped mass for this system. The other
   citing works are unrelated (Keller–Segel well-posedness, Fokker–Planck surveys, tumour models).
2. **arXiv API.** Queries, with result counts:
   - abs:chemotaxis AND abs:reaction AND abs:"half-time" (0);
   - abs:chemotaxis AND abs:"reaction enhancement" (0);
   - abs:chemotaxis AND abs:"Feynman-Kac" (1, a numerical PDE method);
   - au:Kiselev AND abs:chemotaxis (9, all known; the only 2026 item, arXiv:2603.11508, is a chemotaxis–fluid regularity result);
   - abs:"Keller-Segel" AND abs:absorption AND abs:radial (0);
   - abs:chemotaxis AND abs:fertilization (8, known or unrelated);
   - abs:chemotaxis AND abs:reaction AND abs:"lower bound" (3, unrelated: travelling waves, an inflammation model, a coral-fertilization fluid model);
   - ti:chemotaxis AND ti:reaction (16, known or unrelated);
   - abs:chemotactic AND abs:absorbing AND abs:reaction (2, both known);
   - abs:"Keller-Segel" AND abs:consumption AND abs:time AND abs:radial (0).
3. **Two web searches.** One looked for two-sided half-time bounds for the KNRY system and its 2025–2026 follow-ups. The other looked for lower bounds on the
   reaction rate in terms of trapped mass, and for Feynman–Kac or virial arguments, for radial Keller–Segel with an absorbing reaction. They returned only
   KNRY, the flux-limited paper, a 2026 review of Keller–Segel results (where virial identities are used for blow-up), and unrelated blow-up and
   particle-approximation works.
4. **Read: An–Kiselev–Yao, Theorem 1.1 and §5.** Its reaction phase uses a Gaussian lower bound for fundamental solutions with drift bounded by v₀
   (Lemmas 5.1–5.2). That gives a density floor ρ₁ ≥ a c₂ v₀²M₀ on B₁, off a small set (Lemma 5.3). The argument needs bounded drift; the KNRY drift has size
   γ, and KNRY §9 explains why no such floor holds there. Theorem 1.1 of that paper covers a "risky reaction" regime for the flux-limited model, with reaction
   term 1/(εv₀²M₀).

Verdicts:
- **NEW AS FAR AS WE CAN TELL:**
  - Propositions 3.3 and 3.6 (trapped-reaction estimates, uniform over depletion histories, for the classical Keller–Segel drift; the mechanism is
    Feynman–Kac duality, virial and potential identities along the actual time-dependent potential, Cauchy–Schwarz, and a second-moment bound by comparison
    with the flat-top flow);
  - Theorems H and H′;
  - Theorem H2 (the first two-sided half-time bound with chemotaxis for this system; KNRY prove the upper bound (1.7), and a lower bound only for τ_D, with
    χ = 0);
  - Corollary 4.3 (the failure of the sharpness belief and of the necessity reading in the gap regime);
  - Corollary R for the KNRY system. Its flux-limited analogue (An–Kiselev–Yao, Theorem 1.1) is KNOWN, but it neither implies nor is implied by Corollary R.
- **New statement, standard technique:** Proposition S (two integrations by parts against a Gibbs measure, then Cauchy–Schwarz) and Lemma 3.5 (a planar
  occupation-time bound).
- **KNOWN:** Lemma 4.2 (KNRY Theorem 1.1, second half, and §2.1, with an explicit constant, as constructor_H says); Lemma 2.2 (classical Feynman–Kac duality).

## 11. Required fixes (all minor and fully specified; none changes a main statement)

| fix | where | what |
|---|---|---|
| **F1** | §0 item 1 (l. 15–17); after Proposition 3.6 (l. 352–355); AUDIT.md eighth-pass entry | Replace "must lose a factor of order 1/(εθ)" by the conditional statement, or tag it [heuristic] (§6) |
| **F2** | Example 3.7(ii) (l. 382–384) | Smooth the jump of ρ₂ at r_c, or cite Itô's formula for W^{2,∞}_loc (Krylov) (§7) |
| **F3** | §0 item 5(c) (l. 36–39); AUDIT.md eighth-pass entry; one added sentence in Corollary 4.3(b) (l. 519–525) | Attribute the failure of the sharpness belief to (a); present (b) as refuting the necessity reading only (§8) |
| **F4** | ledger (l. 649) | (S6): one earlier pass plus this audit, not two passes (§8) |
| O1 | Lemma 3.1(c) (l. 231–234) | Optional: make the direct Tanaka–Gronwall argument the proof |
| O2 | Lemma 2.1(i) | Optional: the Lipschitz constant is γ (3γ/2 is also correct) |
| O3 | after Corollary R (l. 558–559) | Optional: "proved up to a factor γ" refers to the upper half of the heuristic |

## 12. Most dangerous step

1. **Lemma 3.1, used at the end of the window in Propositions 3.3 and 3.6** (most dangerous). It is the only step that needs the window to end by τ_C. It
   compares a process that has a time-dependent drift and a non-Lipschitz noise coefficient with the flat-top flow. And its constant enters the C = 1
   statement directly: a second-moment bound growing with γ would force longer windows and change Theorem H. Each ingredient holds:
   - the bathtub bound A ≥ A_H for all r up to τ_C;
   - Yamada–Watanabe uniqueness for the comparison equation;
   - the vanishing local time and the Tanaka–Gronwall argument;
   - the monotone coupling, and averaging against the exact invariant measure e^H.
2. **Lemma 2.2, the passage to D(t+w) − D(t).** It needs Friedman's theory for the backward equation with the actual time-dependent drift and killing,
   and the L²-Lipschitz regularity (S6), which had been checked only once. Both hold (§3).
3. **The sign of ∂_uΦ̃ in Lemma 3.2(b).** It depends on the normalization at the origin and on radial symmetry. It is right analytically (§2), and
   numerically (§9, M3).
