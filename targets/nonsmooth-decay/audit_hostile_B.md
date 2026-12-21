# Hostile audit B — nonsmooth-decay (N180), `constructor_B.md` (C^{1,α} threshold)

Curated by Paata Ivanisvili

Audited version: `targets/nonsmooth-decay/constructor_B.md`, md5 `cd35febf906f5462bb288fec76fe6392`, 508 lines, together with
`code_B/check_frozen_symbol.py` and its output. Imported statements checked against `paper/nonsmooth-decay/main.tex`
(Theorem `thm:BCP`, Lemmas `lem:energy`, `lem:NZH1`, `lem:multiplier`, Theorem `thm:sobolev`, Theorem `thm:power`,
Corollary `cor:threshold`, Remark `rem:C1`) and against the sheet `problems/N180-*/problem.tex`. The files
`blind_reconstruction_B.md` and `blind_statements_B.md` were not opened.

Timestamps (Pacific): started Mon Dec 21 01:27 PST 2026; file created Mon Dec 21 01:35 PST 2026.

Status of this file: COMPLETE (verdicts in §9). Appends: 01:38, 02:01, 02:04, 02:06, 02:09 PST.

## 0. Plan
1. Lemma F (frozen symbol), line by line; numerics with random A (not only diagonal, indefinite) and non-normal P₀.
2. Lemma M′: kernel bounds (K), the log factor, hypothesis (a) of `thm:BCP`, duality; Weis 2001 Thm 3.4 as second route.
3. §4.3 frozen identity; Lemma H (absorption, weak derivative, γ → 1); Remark H′.
4. Lemma C; Proposition B1 (fixed point, identification in L², windows, continuity of D𝒢 along x).
5. Lemma E; Theorem B2 (Δ_τP bound, windows, bootstrap to C¹).
6. Consistency with the verified record (sheet items (iv), (v), (vi)); definition of weak solution.
7. Literature: NZ (Theorem 1.3, Remarks 1.2, 1.4), Pogan–Zumbrun, maximal regularity, degenerate / forward–backward
   equations, citing works of NZ through Dec 2026.
8. Verdicts.

## 1. First-pass findings (01:35 PST)
- Lemma F: the identities iωAm = I − (I − P₀)m, m·iωA = I − m(I − P₀), m′ = −m(iA)m, m″ = 2m(iA)m(iA)m and the
  three bounds re-derived; no gap found so far.
- Lemma M′: (K) re-derived from the second-order symbol bounds; the middle range of the Hörmander sum has at most
  1 + log₂(|t|/|s|) terms and ∫_{|v|>2} v^{−2}(1 + log₂|v|) dv < ∞, so the log factor is harmless. Details below.
- Lemma H: the absorption ‖v‖₂ ≤ γ‖v‖₂ + ‖χ′Aw‖₂ is legitimate because v = χ(x(·+τ) − x) ∈ L² for bounded x;
  details below.

## 2. Line-by-line check of §4 (Lemma F, Lemma M′, Lemma M, §4.3) (01:38 PST)

### 2.1 Lemma F — no error found
- Complexification: for real T, ‖T(u+iv)‖² = ‖Tu‖² + ‖Tv‖² (the cross terms are 2⟨Tu,Tv⟩ − 2⟨Tv,Tu⟩ = 0 in the
  real part and cancel in the imaginary part), so ‖T_ℂ‖ = ‖T‖; in particular ‖P₀‖ ≤ γ on ℍ_ℂ.
- ‖(I+iωA)u‖² = ‖u‖² + 2Re⟨u,iωAu⟩ + ω²‖Au‖², and ⟨u,iωAu⟩ = −iω⟨u,Au⟩ ∈ iℝ because A_ℂ is self-adjoint. So
  I + iωA is bounded below by 1; it is normal (it commutes with I − iωA), so its range is dense and closed: it is
  invertible with ‖(I+iωA)^{−1}‖ ≤ 1. Neumann series for I − (I+iωA)^{−1}P₀ gives ‖m‖ ≤ 1/(1−γ). Correct.
- m′ = −m(iA)m (derivative of an inverse of an affine family), m″ = −m′(iA)m − m(iA)m′ = 2m(iA)m(iA)m. Correct.
- iωAm = (iωA + I − P₀)m − (I − P₀)m = I − (I − P₀)m, norm ≤ 1 + (1+γ)/(1−γ) = 2/(1−γ); same for m·iωA. Hence
  ‖ωm′‖ = ‖m(iωAm)‖ ≤ 2/(1−γ)² and ‖ω²m″‖ = 2‖(m iωA)(m iωA)m‖ ≤ 8/(1−γ)³. Correct; no normality of P₀ and no
  commutation with A is used anywhere. ω = 0 is included (m(0) = (I − P₀)^{−1}).
- Conjugation: A and P₀ commute with the conjugation J of ℍ_ℂ, J(iωA + I − P₀)J = −iωA + I − P₀, so Jm(ω)J = m(−ω)
  and T_m preserves real functions. Correct.
- Sanity: scalar A = 1, P₀ = γ gives |ωm′| = |ω|/(ω² + (1−γ)²) ≤ 1/(2(1−γ)), well inside 2/(1−γ)².

### 2.2 Lemma M′ — no error found
- Littlewood–Paley: φ = ψ − ψ(2·) ≥ 0 (ψ even, nonincreasing on [0,∞)), supp φ ⊂ {1/2 ≤ |ω| ≤ 2}; the telescoping
  Ψ_J = ψ(2^{−J}·) − ψ(2^{J+1}·) ∈ [0,1], Ψ_J → 1 on ℝ∖{0}. |S_j| = 2(2^{j+1} − 2^{j−1}) = 3·2^j. Correct.
- On S_j, ‖m^{(k)}‖ ≤ κ_k|ω|^{−k} ≤ 2^kκ_k2^{−jk}; Leibniz gives ‖m_j^{(k)}‖_∞ ≤ Cκ2^{−jk} (k ≤ 2),
  ‖ωm_j‖_∞ ≤ 2^{j+1}κ₀, ‖(ωm_j)″‖ = ‖2m_j′ + ωm_j″‖ ≤ Cκ2^{−j}. m is C^∞ in operator norm (real-analytic), so m_j is
  C_c^∞ in operator norm. κ = κ₂ dominates κ₀, κ₁ since 1/(1−γ) ≤ 2/(1−γ)² ≤ 8/(1−γ)³. Correct.
- (K): ∫fe^{iωt}dω = −t^{−2}∫f″e^{iωt}dω for f ∈ C_c²; with |S_j| = 3·2^j this gives
  ‖K_j(t)‖ ≤ Cκmin{2^j, 2^{−j}t^{−2}} and ‖K_j′(t)‖ ≤ Cκmin{2^{2j}, t^{−2}}. Correct (re-derived).
- Σ_j min{2^j, 2^{−j}t^{−2}} ≤ C|t|^{−1} (two geometric series split at 2^j ≈ |t|^{−1}); uniform convergence in
  operator norm on {|t| ≥ δ}; K continuous on ℝ∖{0} in operator norm, as `thm:BCP` requires. ∫‖K_j‖ ≤ 4Cκ.
- Hörmander condition: for |t| > 2|s| the segment [t−s, t] lies in {|r| ≥ |t|/2}; the three-entry minimum is right.
  Summation: Σ_{2^j ≤ 1/|t|}|s|2^{2j} ≤ (4/3)|s|t^{−2}; the middle range 1/|t| < 2^j ≤ 1/|s| has at most
  1 + log₂(|t|/|s|) terms, each ≤ |s|t^{−2}; Σ_{2^j > 1/|s|}2^{−j}t^{−2} ≤ 2|s|t^{−2}. Substituting t = sv,
  ∫_{|t|>2|s|}|s|t^{−2}(1 + log₂(|t|/|s|))dt = ∫_{|v|>2}v^{−2}(1 + log₂|v|)dv < ∞, independent of s. The log factor is
  the usual price of using sup bounds on two derivatives; it is integrable. Correct.
- Hypothesis (a) of `thm:BCP`: for u bounded with compact support, u ∈ L¹ ∩ L²; K_j ∈ L¹(ℝ;𝓛(ℍ_ℂ)), so K_j*u is
  continuous, in L² (Young), and (K_j*u)^ = m_jû (Fubini, ∫∫‖K_j(t−s)‖‖u(s)‖ = ‖K_j‖₁‖u‖₁ < ∞); hence
  T_{m_j}u = K_j*u a.e. For t with d = dist(t, supp u) > 0 (every t ∉ supp u, since the essential support is closed),
  Σ_j‖K_j(t−s)‖ ≤ Cκ/d on supp u, and dominated convergence gives Σ_{|j|≤J}K_j*u(t) → ∫K(t−s)u(s)ds. Also
  T_{mΨ_J}u → T_mu in L² (dominated convergence on the Fourier side), so a.e. along a subsequence. Correct.
- `thm:BCP` as stated in the paper (Hilbert 𝔼, T bounded on L² with norm ≤ N₀, K norm-continuous on ℝ∖{0}, (a) for
  bounded compactly supported u, Hörmander (b)) is the standard Benedek–Calderón–Panzone theorem (no size condition
  is needed; the Calderón–Zygmund decomposition of a bounded compactly supported f has bounded compactly supported
  bad parts, so (a) on that class suffices; weak (1,1) ≤ C(N₀+B), then Marcinkiewicz on (1,3/2] and Riesz–Thorin on
  [3/2,2] give C(N₀+B)/(p−1)). Applied with N₀ = κ₀ and B ≤ Cκ: hypotheses met.
- Duality for p > 2: m(ω)* = ((iωA + I − P₀)*)^{−1} = (−iωA + I − P₀*)^{−1} = (iω(−A) + I − P₀*)^{−1}; −A is bounded
  self-adjoint and P₀* is real with ‖P₀*‖ = ‖P₀‖ ≤ γ, so Lemma F and the p' < 2 case apply to m*, with the same
  constant. ⟨T_mu, g⟩ = ⟨u, T_{m*}g⟩ is Plancherel. The norming step is legitimate: T_mu ∈ L², and testing against
  g = 1_{I∩{‖T_mu‖≤n}}‖T_mu‖^{p−2}T_mu ∈ L² ∩ L^{p'} and letting n → ∞, I ↑ ℝ (monotone convergence) gives
  ‖T_mu‖_p ≤ Cκ(p−1)‖u‖_p. Correct.
- Is it true that operator-norm Mikhlin bounds suffice in Hilbert space? Yes. For Rademacher r_j,
  𝔼‖Σr_jT_jx_j‖² = Σ‖T_jx_j‖² ≤ sup‖T‖²Σ‖x_j‖² = sup‖T‖²𝔼‖Σr_jx_j‖², so every bounded set in 𝓛(ℍ_ℂ) is R-bounded
  with R₂-bound sup‖T‖ (L^q versions differ by Kahane–Khintchine constants). Weis, Math. Ann. 319 (2001) 735–758,
  Theorem 3.4 (UMD X, Y; m ∈ C¹(ℝ∖{0};𝓛(X,Y)) with {m(ω)} and {ωm′(ω)} R-bounded ⇒ T_m bounded on L^p, 1 < p < ∞)
  applies as stated: Hilbert spaces are UMD with the scalar UMD constant, m is C^∞ in operator norm, and the two
  families are bounded by Lemma F. The Hilbert-space case is older (J. T. Schwartz, CPAM 14 (1961); Benedek–Calderón–
  Panzone 1962). The density remark (4) for Weis's domain is also correct. Lemma M is a valid second route.
- Novelty: Lemma M′ is known in substance. Apart from Weis/Schwartz, the periodic analogue for degenerate equations
  d/dt(Mu) = Au + f is C. Lizama and R. Ponce, *Periodic solutions of degenerate differential equations in
  vector-valued function spaces*, Studia Math. 202 (2011), no. 1, 49–63, Corollary 3.4: in a Hilbert space, periodic
  L^p well-posedness ⇔ {ik} ⊂ ρ_M(A) and sup_k‖ikM(ikM − A)^{−1}‖ < ∞. With M = A (ours) and their "A" = −(I − P₀),
  ikM(ikM − A)^{−1} = I − (I − P₀)m(k), bounded by 2/(1−γ) exactly as in Lemma F. The constructor does not claim
  novelty for M′, so this is a remark, not a fix. The uniformity in A, P₀ is the point used, and it holds.

### 2.3 §4.3 frozen identity — correct
v ∈ L², Av ∈ H¹(ℝ) ⇒ (Av)′^ = iωAv̂ (A bounded commutes with the Fourier transform); (iωA + I − P₀)v̂ = F̂ a.e.,
so v̂ = mF̂. No invertibility of A is needed. Correct.

## 3. Lemma H and Remark H′ (01:38 PST)

### 3.1 Lemma H — no error found
- v = χw, w = x(·+τ) − x: v ∈ L²(ℝ;ℍ) because supp χ ⊂ (t₀−h, t₀+h) ⊂ (0,∞) (h ≤ t₀/2) and x is bounded (in fact
  x ∈ L²_loc suffices). Av = χ(Ax(·+τ) − Ax) ∈ H¹(ℝ) because Ax ∈ H¹_loc((0,∞)).
- (Av)′ = χ′Aw + χ((Ax)′(·+τ) − (Ax)′) = χ′Aw − v + χΔ_τ𝒢(x): correct, so (Av)′ + v = F with F ∈ L².
- §4.3 with P₀ = 0: ‖v‖₂ ≤ ‖F‖₂ ≤ ‖χΔ_τ𝒢(x)‖₂ + ‖χ′Aw‖₂ ≤ γ‖v‖₂ + ‖χ′Aw‖₂ (pointwise, χ ≥ 0). Absorption is
  legitimate because ‖v‖₂ < ∞ was established first. (Equivalently: ∫⟨(Av)′, v⟩ = 0 by `lem:energy` and compact
  support, so ∫‖v‖² = ∫⟨F, v⟩; this is NZ's energy identity in integrated form.)
- ‖Aw(t)‖ = ‖∫_t^{t+τ}(Ax)′‖ ≤ (1+γ)‖x‖_∞τ (AC representative of Ax; ‖𝒢(x)‖ ≤ γ‖x‖ from 𝒢(0) = 0). Correct.
- Constant: with ‖χ′‖_∞ ≤ 4/h and |supp χ′| ≤ h one gets ‖χ′‖_{L²} ≤ 4h^{−1/2}; the stated 4√2h^{−1/2} is a valid (loose)
  upper bound. Not an error.
- Difference quotients ⇒ weak derivative: for Φ = Σφ_ke_k with φ_k ∈ C_c^∞(I) and τ < dist(supp Φ, ∂I),
  ∫⟨x, Φ(·−τ)⟩ = ∫⟨x(·+τ), Φ⟩, so ∫⟨x, (Φ(·−τ)−Φ)/τ⟩ = ∫⟨(x(·+τ)−x)/τ, Φ⟩, of modulus ≤ M‖Φ‖₂; the left side tends
  to −∫⟨x, Φ′⟩ (uniform convergence on a fixed compact, x ∈ L¹_loc). Density of such Φ in L²(I;ℍ) and Riesz give
  g ∈ L²(I;ℍ), ‖g‖₂ ≤ M; taking Φ = φe shows ∫xφ′ = −∫gφ (Bochner), so x is a.e. equal to c + ∫_{t₀}^t g (apply the
  scalar fact to ⟨x − ∫g, e⟩ for a countable dense set of e). Correct.
- γ → 1: the constant (1+γ)/(1−γ) blows up, consistent with B5 (at γ = 1, A = 0, 𝒢 = Id, no regularity). For A = 0
  the lemma gives x = 𝒢(x) ⇒ x = 0, as it must.
- Observation (strengthening, not a fix): boundedness of x is not needed. For any weak L²_loc solution, Minkowski gives
  ‖χ′Aw‖₂ ≤ (4/h)(1+γ)τ‖x‖_{L²(t₀−h,t₀+2h)}, hence x ∈ H¹_loc and continuous; since H¹_loc ⊂ L^∞_loc, B1 and B2 then
  hold, locally, for every weak L²_loc solution as well (all their estimates are local).

### 3.2 Attribution of Lemma H (fix to the literature paragraph, not to the mathematics)
NZ step 2 (TeX source of arXiv:2203.14862, lines 684–725) uses γ = 1/4 only in (forlater),
d/dt⟨AΔ_τx/τ, Δ_τx/τ⟩ ≤ −|Δ_τx/τ|², and in |AΔ_τx/τ| ≤ 2S_τ|x|; with a general γ < 1 these read ≤ −2(1−γ)|Δ_τx/τ|²
and ≤ (1+γ)S_τ|x|, and Corollary `techcor` applied to h = AΔ_τx/(2(1−γ)τ) gives the same conclusion with constants
(1+γ)²/(1−γ)². Step 1 similarly needs only −2(1−γ)|x|². So NZ's proof of steps 1–2 is complete for every γ < 1 after
a change of constants, exactly as their footnote to Remark 1.2 says. Lemma H is therefore KNOWN in substance (NZ
Remark 1.2 with steps 1–2); the constructor's proof is a correct, shorter alternative. The literature verdict in §1
of the constructor ("asserted with a sketch") should say this. The paper restricted `lem:NZH1` to γ ≤ 1/4 by caution,
not because the argument fails.

### 3.3 Remark H′ — correct
`lem:energy` (NZ Lemma 2.3; hypotheses x ∈ L²_loc, Ax ∈ H¹_loc) gives d/dt⟨Ax,x⟩ ≤ −2(1−γ)‖x‖² a.e.; integrating over
(s,t) ⊂ (0,∞) and letting s → 0, t → ∞ gives ∫_0^∞‖x‖² ≤ ‖A‖‖x‖²_∞/(1−γ). The covering (h = δ/2, t₀ ∈ δ + (δ/2)ℕ₀,
windows (t₀−h, t₀+2h) of length 3δ/2 at spacing δ/2, so at most 3 overlaps) is right; the constant 32 is a valid upper
bound. Consequence noted correctly: x ∈ H¹((δ,∞)) and x(t) → 0, without a rate, for every γ < 1.
- Re-check of 3.2 against the NZ source (02:00 PST): NZ Corollary `techcor` (source l. 589–598) needs h, y ∈ L²(0,∞) and
  (d/dt)⟨h,y⟩ ≤ −|y|² + f. Step 1 gives x ∈ L²(0,∞) (with exponential tail) for every γ < 1, so y = Δ_τx/τ and
  h = AΔ_τx/(2(1−γ)τ) are in L²(0,∞) for fixed τ, and the rescaled inequality holds. So the extension to every γ < 1 is
  indeed routine, as the NZ footnote to Remark 1.2 (source l. 471–475) says. 3.2 stands.

## 4. Lemma C and Proposition B1 (appended 02:01 PST)

### 4.1 Lemma C — no error found
- The continuous representative comes from Lemma H (valid for every γ < 1, §3); `lem:NZH1` is not needed.
- P(t) = D𝒢(x(t)) is continuous in operator norm because (C¹_γ) assumes D𝒢 continuous in operator norm and x is
  continuous. This is the hypothesis that matters. The sheet's example (v) (paper Corollary `cor:C1`, via Johanis–Zajíček
  Theorem 34) gives 𝒢 ∈ C¹(ℍ;ℍ) in exactly this sense (Fréchet derivative, norm-continuous), so B3's comparison with (v)
  compares like with like.
- Chain rule: at a Lebesgue point t of x′ the curve is differentiable with derivative x′(t) (Bochner, x(t) − x(s) = ∫_s^t x′),
  and Fréchet differentiability of 𝒢 at x(t) gives (𝒢∘x)′(t) = P(t)x′(t). 𝒢∘x is absolutely continuous (Lipschitz map of
  an absolutely continuous curve), and ℍ has the Radon–Nikodým property, so 𝒢∘x is the integral of its a.e. derivative.
  Correct. (One cannot instead quote the end of NZ step 2, which differentiates 𝒢(x) for 𝒢 ∈ C^∞ with bounded
  derivatives; the constructor's argument is the right one for C¹.)
- (Ax)′ = Ax′ since A is bounded; Ay = −x + 𝒢(x) a.e., and the right side is absolutely continuous with derivative
  −y + Py ∈ L²_loc. Hence Ay ∈ H¹_loc, (Ay)′ = −y + Py, and ‖Ay‖ ≤ (1+γ)‖x‖_∞. Correct.

### 4.2 Proposition B1 — no error found
- v = χy ∈ L², Av = χAy ∈ H¹, and (Av)′ + v − P₀v = χ₁(P − P₀)v + χ′Ay (re-derived). χ′Ay ∈ L² ∩ L^∞ because
  Ay = −x + 𝒢(x) is bounded although nothing is known a priori about y. This is the key point, and it is right.
- §4.3 gives v = Φ(v), Φ(u) = T_m[χ₁(P − P₀)u + χ′Ay]. Φ is a contraction on L² (constant ε/(1−γ) ≤ 1/2) and on
  X = L² ∩ L^p with the max norm (constant ε·max{(1−γ)^{−1}, K_p} ≤ 1/2); X is complete. The fixed point ṽ ∈ X and v ∈ L²
  are both fixed points of the L²-contraction, so v = ṽ ∈ L^p. No a priori L^p bound on v is used. This is Step 3 of the
  paper's `thm:sobolev` (Neumann series in X, identification in L²), with the bounded measurable B(t) replaced by
  P(t) − P₀, which is small on the window. Correct.
- The stated bound ‖v‖_p ≤ 2‖Φ(0)‖_p follows from ‖ṽ‖_p ≤ K_pε‖ṽ‖_p + ‖Φ(0)‖_p, using only the L^p bound. Correct.
- Windows: h < t₀/4 keeps (t₀ − 2h, t₀ + 2h) inside (0,∞); ‖P(t) − P₀‖ ≤ ε for |t − t₀| ≤ 2h (B1 needs only |t − t₀| < h;
  the 2h is used in B2). Correct.
- Role of continuity of D𝒢 along x: essential and correctly placed. For merely Lipschitz 𝒢, P(t) is replaced by a
  bounded measurable family that cannot be made close to a constant on a window, and the same scheme gives only
  γ ≤ γ_p. This is consistent with `thm:power` (x′ ∉ L^p_loc for p ≥ 1/β, Lipschitz 𝒢) and with γ_p^opt ≤ C/√p. For C¹ 𝒢,
  γ enters only through γ < 1 (uniform bounds for the frozen symbol, Lemma F). Correct.
- Hölder claim ‖x(t) − x(s)‖ ≤ |t − s|^{1−1/p}‖x′‖_{L^p(s,t)}: correct.
- Remarks (a)–(c): correct. (b) is not used.
- The paper's sentence after `thm:sobolev` (l. 619: "The same proof with 𝒢 ∈ C¹ … gives nothing more, since B(t) is
  then D𝒢(x(t)), still only a bounded measurable family") gives a wrong reason: for 𝒢 ∈ C¹ and continuous x the
  family D𝒢(x(t)) is norm-continuous, and B1 uses exactly that. The constructor's proposed correction of that sentence
  (its §9) is right. No theorem of the paper is affected.

## 5. Lemma E and Theorem B2 (appended 02:01 PST)

### 5.1 Lemma E — no error found
u_h − u_{h/2} = h^{−1}∫_t^{t+h/2}(u(s + h/2) − u(s))ds (re-derived); Hölder's inequality gives
‖u_h − u_{h/2}‖ ≤ h^{−1}(h/2)^{1−1/p+β}M ≤ Mh^{β−1/p}, using only s ∈ (a, b + τ₀) and h/2 ≤ τ₀. The geometric series gives
(C₁ − 1)/2 = (1 − 2^{−(β−1/p)})^{−1}. Lebesgue differentiation for Bochner functions (one-sided averages at Lebesgue
points) identifies the uniform limit with u a.e. The identity u_δ(t) − u_δ(s) = δ^{−1}∫_s^{s+δ}(u(r+δ) − u(r))dr for
t = s + δ and the three-term estimate give the constant C₁. The sup bound is right. Correct.

### 5.2 Theorem B2 — no error found
- p > (1+α)/α (so p > 2), β = α(1 − 1/p), β − 1/p = α − (1+α)/p > 0. Correct.
- (Aw_τ)′ = −w_τ + P(·+τ)w_τ + Δ_τP·y (re-derived from Lemma C). Then (Av)′ + v − P₀v = χ₁(P(·+τ) − P₀)v + F₂.
  v ∈ L² ∩ L^p needs y ∈ L^p on (t₀ − h, t₀ + 2h) ⊂ (0,∞), which B1 gives. Correct.
- Window: t ∈ (t₀ − h, t₀ + h) and τ ≤ h give |t + τ − t₀| < 2h, so ‖χ₁(P(·+τ) − P₀)‖ ≤ ε. Absorption in L^p uses
  ‖v‖_p < ∞ (B1). Correct.
- ‖χ′Aw_τ‖_p ≤ ‖χ′‖_∞(1+γ)τ‖y‖_{L^p(I′)} by Minkowski's integral inequality and (Ay)′ = −y + Py. This uses the
  derivative form from Lemma C, not the cruder bound ‖Ay‖ ≤ (1+γ)‖x‖_∞ used in B1; that is what produces the factor τ.
  Correct.
- ‖Δ_τP(t)‖ ≤ H‖x(t+τ) − x(t)‖^α ≤ H(τ^{1−1/p}‖y‖_{L^p(I′)})^α. Both points lie in the closed ball of radius ‖x‖_∞,
  where the Hölder bound is assumed. Correct.
- τ ≤ h ≤ 1 and β ≤ 1 give τ ≤ τ^β; M < ∞. Correct.
- Lemma E with a = t₀ − h/2, τ₀ = h/4, b = t₀ + h/4: (a, b + τ₀) = (t₀ − h/2, t₀ + h/2) and
  u ∈ L^p(a, b + 2τ₀) = L^p(t₀ − h/2, t₀ + 3h/4). Correct.
- Patching on a compact interval (Lebesgue number ≤ the smallest τ₀ of a finite cover; far pairs from boundedness);
  x ∈ C¹ with x′ = ỹ; θ = α − (1+α)/p → α as p → ∞. Correct.
- Strengthening (not a fix): only a uniform Hölder bound on the compact set K = x([t₀ − h, t₀ + 2h]) is used. If D𝒢 is
  only locally α-Hölder (each point has a neighbourhood where it is α-Hölder), it is uniformly α-Hölder on K: pairs
  closer than a Lebesgue number δ use a local constant, and the others satisfy
  ‖D𝒢(u) − D𝒢(v)‖ ≤ 2γ ≤ 2γδ^{−α}‖u − v‖^α. So B2 holds for every 𝒢 ∈ C² with sup‖D𝒢‖ ≤ γ < 1, without assuming
  D²𝒢 bounded on bounded sets (which can fail in infinite dimensions). B3's parenthetical can be relaxed accordingly.

## 6. B3, B4, B4′, B5; consistency with the verified record; weak solutions (appended 02:01 PST)
- B3 follows from B2. The sheet's "Also open: non-Lipschitz examples with 𝒢 ∈ C^{1,α}" and the paper's open problem
  "Intermediate regularity" (γ ≤ 1/4, D𝒢 globally α-Hölder, sup‖D𝒢‖ ≤ γ, bounded decaying solution not Lipschitz near
  some t₀) are both answered negatively by B2, which needs less (γ < 1, Hölder on bounded sets, bounded solution, not
  necessarily decaying). Correct.
- "(v) is sharp in the Hölder scale": the 𝒢 of (v) has a logarithmic modulus of D𝒢 at x(1) (Remark `rem:C1`(b)), so it is
  in no C^{1,α}; and ‖x′(t)‖ ≍ √(log 1/|t − 1|) lies in every L^p_loc, as B1 requires. Consistent.
- NZ Remark 1.4 with r = 2 is covered "in the weaker form C¹ solutions". Honest: B2 gives C^{1,θ}, which is neither
  weaker nor stronger than H²_loc; H² is not claimed.
- B4: the range γ < 1 cannot be enlarged *over all A* (B5 uses A = 0). Whether γ = 1 can be reached for special A (for
  example A injective with closed range) is not addressed and is not claimed. Correct as stated.
- B5: A = 0, 𝒢 = Id. x ∈ L²_loc, Ax = 0 ∈ H¹_loc, 0 = −x + x: a weak solution by the common definition. Correct.
- B4′: the paper's γ_p^opt (l. 678) is defined with L^p_loc, over all separable real Hilbert spaces, all bounded
  self-adjoint A and all 𝒢 with Lip ≤ γ, 𝒢(0) = 0. With (C¹_γ) in place of the Lipschitz class, B1 gives the property for
  every γ < 1 and 𝒢 = Id, A = 0 kills it at γ = 1, so the C¹ threshold is 1 for every p. Lemma H gives threshold 1 for
  p = 2 in the Lipschitz class. Correct. (For C¹ maps on ℍ, sup‖D𝒢‖ = Lip(𝒢), so the two classes are comparable.)
- Item (vi): its counterexamples use Lipschitz, non-C¹ 𝒢 and p > 2; Theorem `thm:power` has β ≥ c_*γ² and needs
  β < 1/2 for x ∈ H¹_loc, which Lemma H forces for every γ < 1. The paper's construction has β small (κ − 1 < 5·10⁻⁶,
  Remark `rem:power`(b)), so there is no conflict. B1 says these curves cannot be realised by C¹ 𝒢 with γ < 1, in
  agreement with Remark `rem:C1`(c).
- Item (iv) (closed range ⇒ Lipschitz solutions for Lipschitz 𝒢; A ≤ 0 ⇒ only 0): no interaction with B1–B3, no conflict.
- Weak solution: NZ (source l. 442–443), the paper (l. 55) and the sheet all use x ∈ L²_loc((0,∞);ℍ), Ax ∈ H¹_loc, the
  equation a.e. The constructor uses the same definition plus x ∈ L^∞; Lemma H in fact needs only x ∈ L²_loc (§3.1).

## 7. Literature and novelty (appended 02:04 PST)
Searches: the NZ TeX source (arXiv:2203.14862, kept in /tmp only); OpenAlex citing works of NZ (work W4293193617):
0 as of 2026-12-21; the publisher's listing (Kinet. Relat. Models 15 (2022) 729–752) also shows 0 citations; web searches
for follow-ups by the authors, by Pogan, and on degenerate, mixed-type and forward–backward evolution equations.
- NZ itself. Theorem 1.3 (𝒢 ∈ C^∞, bounded derivatives, sup‖D𝒢‖ ≤ 1/4): C^∞. Remark 1.2 (with footnote): γ < 1
  "with essentially no change". Remark 1.4: 𝒢 ∈ C^r gives H^r_loc / C^{r−1}_loc, stated without separate proof. NZ
  contain no Hölder-scale statement. Steps 1–2 of their proof are Lemma H for every γ < 1 (§3.2).
- Talk abstract (K. Zumbrun, Princeton, 9 Feb 2023, joint work with F. Nazarov): announces, for (d/dt)Ax = −x + G(x),
  G(0) = 0, |dG| ≤ γ < 1, that L²_loc solutions small in L^∞ "are C¹ for t > 0". Read literally for G ∈ C¹ this is false
  (sheet item (v)); presumably the smoothness of the paper was implicit. B2 supplies a precise sufficient hypothesis
  (dG Hölder on bounded sets), and (v) shows mere continuity of dG is not enough. The constructor's §1 does not mention
  this abstract; it does not change any verdict but belongs in the literature paragraph.
- Pogan–Zumbrun (Kinet. Relat. Models 12 (2019) 1–36; J. Differential Equations 264 (2018) 6752–6808): stable and
  center manifolds for bilinear 𝒢; no regularity statement of B1/B2 type.
- Maximal regularity with continuous coefficients (the mechanism of B1): J. Prüss, R. Schnaubelt, J. Math. Anal. Appl. 256
  (2001), no. 2, 405–430 — u′ = A(t)u + f with A(·) continuous into 𝓛(X₁, X), each A(s) with maximal regularity ⇒
  maximal L^p regularity; parabolic, forward, nondegenerate. Same freezing idea, different setting.
- Maximal regularity on the line (the frozen problem when A is invertible): A. Mielke, Math. Ann. 277 (1987) 121–134
  (Hilbert space: type p ⇔ ‖(B − is)^{−1}‖ ≤ C/(1+|s|)); W. Arendt, M. Duelli, J. Evol. Equ. 6 (2006) 773–790,
  Theorem 2.4 (UMD: ⇔ R-bisectorial and invertible). Linear, autonomous, invertible generator; the uniformity in a
  degenerate A of Lemma F/M′ is not stated there, but follows from the same multiplier theorem.
- Operator-valued multipliers: L. Weis, Math. Ann. 319 (2001) 735–758, Thm 3.4; J. T. Schwartz (1961) and
  Benedek–Calderón–Panzone (1962) in Hilbert space. Periodic degenerate analogue: C. Lizama, R. Ponce, Studia Math. 202
  (2011) 49–63, Cor. 3.4 (§2.2).
- Degenerate equations d/dt(Mv) = Lv + f: A. Favini, A. Yagi, Ann. Mat. Pura Appl. 163 (1993), and the monograph
  *Degenerate Differential Equations in Banach Spaces*, Monographs and Textbooks in Pure and Applied Mathematics 215
  (1999): parabolic type
  (−L(t) generating analytic semigroups), initial value problems. R. E. Showalter, *Hilbert Space Methods for Partial
  Differential Equations*, EJDE Monograph 01 (1994), Ch. V, Thm 4.2 (M ≥ 0, elliptic L, Hölder f ⇒ Mu ∈ C¹) is also
  one-signed. Neither covers indefinite M.
- Mixed type / forward–backward: F. Paronetto, J. Funct. Anal. 212 (2004), *Existence results for a class of evolution
  equations of mixed type*, (Ru)′ + Au = f with R non-invertible and indefinite: existence; time regularity (Theorem 3.11,
  H¹ in time) only for R ≥ 0, and Remark 3.14 states that for R of both signs such a regularity result is not available.
  R. Beals, J. Funct. Anal. 34 (1979) 1–20, and W. Greenberg, C. V. M. van der Mee, V. Protopopescu, *Boundary Value
  Problems in Abstract Kinetic Theory* (Operator Theory: Advances and Applications, 1987): linear half-range boundary
  value problems, no interior time
  regularity with nonsmooth nonlinearities.
- Kinetic literature: the derivative singularities known there (at the grazing set, at the boundary) concern smooth
  collision operators and boundary behaviour, not interior regularity under nonsmooth 𝒢.

Novelty assessment.
- Lemma F: elementary; the key identity is the one behind Lizama–Ponce Cor. 3.4. Not new as a technique; the explicit
  uniformity in (A, P₀) is the point used, and it is correct.
- Lemma M′: KNOWN in substance (Hilbert-space operator-valued Mikhlin theorem; Weis 2001; Mielke 1987 and Arendt–Duelli
  2006 for line problems). The constructor does not claim novelty for it.
- Lemma H: KNOWN in substance (NZ Remark 1.2 with steps 1–2, valid for every γ < 1 after changing constants). The
  constructor's proof (difference quotients through the frozen multiplier with P₀ = 0, localised by a cutoff) is a
  correct and shorter presentation, but it is the integrated form of NZ's energy identity (§3.1), so neither the
  statement nor the method is new. The constructor's description "NZ give only a sketch" understates NZ.
- B1, B2, B3: NEW AS FAR AS WE CAN TELL as statements about this equation (indefinite, possibly non-injective A;
  nonlinear 𝒢 ∈ C¹ or C^{1,α}; interior regularity of bounded weak solutions without boundary data). No written source
  proves C¹ under a C^{1,α} hypothesis or W^{1,p}_loc for all p under C¹; NZ Remark 1.4 needs C² for C¹ and is unproved.
  The methods are standard (freezing in the style of Prüss–Schnaubelt, operator-valued multipliers, Besov-to-Hölder).
  The result was expected by the authors (talk abstract), which lowers its surprise value but not its correctness.

## 8. Numerical checks of this audit (`code_audit_B/`, nice -n 10, one thread each) [evidence only]
- `check_lemmaF.py` → `check_lemmaF_output.txt` (2 min 20 s). (a) 120 random cases per γ ∈ {0.25, 0.5, 0.9, 0.99}:
  random orthogonally rotated A (indefinite, some kernel, eigenvalues over 7 decades) not diagonal in the basis of P₀;
  P₀ Gaussian, nilpotent, Jordan-like, rank one, complex, near a multiple of I; 301 frequencies. Largest ratios to the
  bounds 1/(1−γ), 2/(1−γ)², 8/(1−γ)³: 0.9985 / 0.202 / 0.064 (γ = 0.25), smaller for larger γ. (b) Nelder–Mead
  maximisation over (diagonal B = ωA, P₀ real or complex, n ≤ 3): sup ratios 1.0000 / 0.212 / 0.068 (γ = 0.25),
  1.0000 / 0.169 / 0.042 (γ = 0.5), 1.0000 / 0.073 / 0.008 (γ = 0.9). The bound on ‖m‖ is attained (ω = 0, P₀ = γI);
  the derivative bounds are not sharp. (c) Identities iωAm = I − (I − P₀)m, m iωA = I − m(I − P₀): relative residual
  ≤ 2·10⁻⁹.
- `check_kernel_indefinite.py` → `check_kernel_indefinite_output.txt` (1 min 27 s). Indefinite A = diag(s_n2^{−n}),
  alternating and random signs, N = 8, 16, 24, 32; six couplings with ‖P₀‖ = γ (Gaussian, down/up shift, rank one,
  nilpotent, skew). The two-sided Green function is built from the ordered real Schur form of S·C and a Sylvester
  equation; its Fourier transform equals m(ω) to relative error ≤ 5·10⁻⁸ (this checks hypothesis (a) of `thm:BCP` for the
  explicit kernel). sup|t|‖K‖, sup t²‖K′‖ and sup_s∫_{|t|>2|s|}‖K(t−s) − K(t)‖dt stay bounded as N grows: for γ = 0.25 about
  0.41 / 0.60 / 0.54 at every N; for γ = 0.9 at most 1.51 / 2.34 / 1.53, with no growth from N = 16 to 32. This extends
  the constructor's check (A > 0 only) to the indefinite, non-causal case and checks the Hörmander integral directly.
- `check_lemmaH.py` → `check_lemmaH_output.txt` (29 s). Ratios (left side)/(right side) of Lemma H in localised form
  (sup over J = (t₀ − h, t₀ + 3h/2)), and of the absorption step ‖v‖₂(1−γ) ≤ ‖χ′Aw‖₂. (a) Linear 𝒢 = P, A indefinite
  (N = 12, scales 1 … 2^{−11}), P Gaussian / nilpotent / skew with ‖P‖ = γ ∈ {0.25, 0.9, 0.99}, h from 0.4 to 0.001:
  every solution is explicit; the Gram-matrix pencil bound sup_c‖x′‖²_{L²(I)}/avg_J‖x‖² (an upper bound over ALL
  solutions of the system) gives ratio ≤ 0.123, so Lemma H holds for all solutions of these systems up to quadrature
  error; true ratios ≤ 0.044; absorption ratios ≤ 0.515. (b) Nonlinear, non-differentiable 𝒢 = γQ·(c·tri(·/c)) with a
  random orthogonal Q, A = diag(2^{−n}), N = 8, 12, γ ∈ {0.5, 0.9, 0.99}, stiff Radau solves: true ratios ≤ 0.024,
  absorption ratios ≤ 0.30. Consistent with Lemma H; the constant is far from sharp (not chased).
- `check_frozen_Lp.py` → `check_frozen_Lp_output_{plus,alt}.txt` and `…_{plus,alt}_large.txt` (13–30 s each; added
  02:09 PST). Direct test of Corollary F, the crux of B1, on the forcing that breaks L^∞: y = T_mf with
  f = Σ_n 1_{I_n}e_n, I_n = (1 − 2^{1−n}, 1 − 2^{−n}) disjoint, ‖f‖_∞ = 1, ‖f‖_p ≤ 1; A = diag(s_n2^{−n}) with all signs
  + or alternating; P₀ ∈ {0, γ·down-shift, γ·up-shift, γ·Gaussian, γ·nilpotent}; exact exponential integration in the
  ordered Schur basis (anti-causal block backward). Maximum over the couplings of ‖y‖_p, p = 2, 4, 8, 16:
  γ = 0.5: nearly flat from N = 12 to 20 (at N = 20, A > 0: 0.90 / 1.01 / 1.23 / 1.53; alternating: 0.79 / 0.80 /
  0.91 / 1.03).
  γ = 0.9, A > 0: L² 2.02, 2.13, 2.18, 2.20, 2.21, 2.21, 2.21 and L¹⁶ 4.27, 5.21, 5.83, 6.21, 6.42, 6.54, 6.62 for
  N = 12, 16, 20, 24, 28, 32, 40 (increments shrinking geometrically; the coupling chain has length ≈ 1/(1−γ) = 10
  modes, so saturation needs N ≫ 10); alternating signs: L¹⁶ 2.10 (N = 12) … 2.67 (N = 40), converging the same way.
  Meanwhile ‖y‖_∞ grows without bound: ≈ 0.26√N for P₀ = 0, and roughly linearly in N (19.7 at N = 40) with the
  down-shift coupling. So T_m is uniformly bounded on L^p but not on L^∞ for these A, P₀, as Corollary F and the sheet's
  "Obstacle" item say; no sign of slow (for example logarithmic) growth of the L^p norms in N.

## 9. Verdicts (appended 02:06 PST)

No mathematical error was found in any audited statement. Every step of §4–§7 of `constructor_B.md` was re-derived
(sections 2–6 above), the imported theorems (`thm:BCP`, Weis Thm 3.4, `lem:energy`) were checked against their exact
hypotheses, and the numerics (§8) agree.

- **Lemma F: VALID.** No fix.
- **Lemma M′: VALID.** No fix. Known in substance (§2.2, §7); the constructor claims no novelty for it.
- **Lemma H: VALID WITH FIXES — attribution only, no mathematical change.**
  Fix H1: in the ledger row H ("NZ prove γ ≤ 1/4 and sketch γ < 1"), in the paragraph after the statement of Lemma H
  ("for 1/4 < γ < 1 it is the local part of NZ Remark 1.2, for which NZ give only a sketch"), and in the literature
  verdict of §1, say instead: NZ's proof of steps 1–2 (arXiv:2203.14862, proof of Theorem 1.3) works verbatim for every
  γ < 1 — (first) and (forlater) become ≤ −2(1−γ)|·|², |AΔ_τx/τ| ≤ (1+γ)S_τ|x|, and Corollary `techcor` applies to
  h = AΔ_τx/(2(1−γ)τ) — as the footnote to their Remark 1.2 says; so Lemma H and Remark H′ are known in substance, and
  the proof given here is an alternative proof. Consequently the sheet/paper changes proposed in the constructor's §9
  for l. 101, 127, 289 and the remark after `thm:sobolev` should cite NZ Remark 1.2 (with the steps 1–2 argument) as the
  source, with Lemma H as a short proof, rather than present the extension to γ < 1 as new.
  (Not a fix: ‖χ′‖_{L²} ≤ 4h^{−1/2}, so the stated 4√2 is a valid but loose constant.)
- **B1: VALID.** No fix. (Strengthening available: by §3.1 it holds locally for every weak L²_loc solution, bounded
  or not.)
- **B2: VALID.** No fix. (Strengthening available: a locally α-Hölder D𝒢 suffices, §5.2.)
- **B3: VALID.** No fix to the mathematics. Optional edits: the parenthetical "𝒢 ∈ C² with D²𝒢 bounded on bounded sets"
  can be relaxed to "𝒢 ∈ C²" (§5.2); the literature paragraph should mention the 2023 talk abstract (§7), which
  announced "C¹ for t > 0" under |dG| ≤ γ < 1 without a Hölder hypothesis, false for merely C¹ G by item (v).

Also checked and correct: §4.3, Lemma M (Weis route), Remark H′, Lemma C, Lemma E, Remarks B4, B4′, B5; consistency
with sheet items (iv), (v), (vi) and with the common definition of weak L²_loc solution. The paper's sentence after
`thm:sobolev` (l. 619) gives a wrong reason ("still only a bounded measurable family"), as the constructor says.

Novelty: B1, B2, B3 NEW AS FAR AS WE CAN TELL (methods standard); Lemma H and Lemma M′ KNOWN in substance; Lemma F
elementary.

Status: COMPLETE (Mon Dec 21 02:06 PST 2026).
