# Constructor A — plane-wave-level (N225, the random plane wave at levels ℓ ≠ 0)

Curated by Paata Ivanisvili

Role: Constructor A (protocol of `targets/ROLES.md`). Tags: [proved — audit pending] = complete proof written here, not yet
audited; [conditional on X]; [numerical]; [heuristic]; [failed]. Nothing below counts as proved until a hostile audit and a
blind reconstruction have passed. Third-party sources were read in /tmp only. The nodal proof that is transplanted is
`targets/plane-wave-variance/constructor_A.md` (verified: AUDIT.md there, with fix M1); it is cited below as **[Nodal]**,
with its lemma names (P1–P6, Lemma 2, G, 3′, B, 4′, Prop. 5′, Lemma J, 7′–10′, Prop. 11′, Theorem C′, Corollary V).

**Changelog — version 2 (Mon Dec 21 2026, 06:31 PT).** Applies exactly the fixes of `audit_hostile_A.md` §7; no theorem,
proof step or tag changes otherwise.
- F1 (attribution): Di Bernardino–Shevchenko–Todino (arXiv:2406.01725; ALEA 23 (2026)) is cited in §2.5, at Lemma K and in
  Remark C.2. Their φ(f, T, u) is our χ_int, and for squares Lemma K is in print; our Lemma K is an independent proof for discs.
- R1: in Remark C.2 the Fourier bound reads C R²·min·min (was C R·min·min); the conclusion ∫_{S¹}|1̂_{Λ_R}|²dσ ≤ CR stands.
- R2: in Remark A.2(3) the boundary layer is RD ∖ (R − (1 + L)/r_D)D (was RD ∖ (R − 1/r_D − L)D); the area bound is unchanged.
- R3: in Lemmas ∂ and ∂′, +|ℓ| replaces +ℓ (needed for ℓ < 0).
- R4: Proposition O, Consequence 1 now states what is proved: no Φ bounded on {sup_{D(z,20)}|u| ≤ 1.2c, s_A ≥ 0.5c}, rather
  than no function Φ. The same wording is applied where this is restated (§1, §7.1, §9 item 1).
- R5 (cosmetic): in the proof of Proposition R the threshold 180 log R is now 167 log R.

## 0. Status log (PT, Mon Dec 21 2026)
- 03:04 start. Read ROLES.md, SEVENTH_PASS_CANDIDATES §6, the N225 sheet, [Nodal] in full, its AUDIT.md, hostile audit and
  blind brief.
- 03:10–03:30 literature (§2): Priya (TeX source), BMM25 and BMM22 (TeX sources), Rivera–Vanneuville, Beliaev–McAuley–
  Muirhead–Rivera, McAuley 2026, works citing BMM22.
- 03:30–04:20 analysis: complete list of the places where ℓ = 0 is used (§3); the (−)/(+) asymmetry; a one-sided version of
  the flow-box stability (Lemma 2^±); an explicit obstruction for the (+) side (Proposition O).
- 04:20–04:35 Gass–Stecconi and Muirhead (critical-point moments; exact hypotheses, §2.5); numerical check of Proposition O
  (`code_A/obstruction.py`, ALL OK); island simulation started (`code_A/islands_sim.py`).
- 04:35–04:45 writing §1–§5 and §7–§11 (Theorem A, Proposition O, conditional Theorem B, ledger, obstacles, numerics).
- 04:45–04:57 new route for (b): the Euler characteristic of the excursion set. Lemma E (N^> − N^< = χ(E_R) − P_R), Morse
  formula, Kac–Rice variance bound R³ for χ_int, boundary terms; Theorem C (§6) proves (b) for N_ℓ at every level with no
  cap input and no anti-clustering.
- 04:57–05:10 consistency pass; Proposition R and Lemma ∂′ (reduction of (a) for N_ℓ to concentration of χ_int, §6.6);
  Lemma K rewritten so that near-diagonal pairs need only Muirhead's second moment; ledger and obstacles updated.
- 05:10–05:25 hostile self-audit of §3–§7 (no errors found beyond a false remark in §9, removed); numerical test of Lemmas E
  and MF (`code_A/euler_check.py`: 60/60 samples exact after fixing a pixel-cut artifact); Euler-characteristic literature
  note (§2.5).
- 05:25–05:40 new partial result for (a): Theorem D (§7.5), the lower tail of N_ℓ and N^>_ℓ at speed R (exponent 8), via a
  height-weighted island count (Lemmas U_0, H, M^H); the upper tail is reduced to Lemma U (shallow maxima). Refined obstacle
  analysis (§9 item 2; smoothed Euler characteristic route rejected, §7.4); §1, §2.6, §3, §8–§10 updated.
- 05:40–05:44 hostile self-audit of §7.5 (retraction argument of Lemma H, arc count in (L1a), J-count in (L1b), loss
  budget 8/16, median comparisons, exponents); no errors found. Final consistency pass. Closing: file final at 05:44.

## 1. Results of this pass (summary)
F is the random plane wave (RPW), fixed level ℓ. For a real function u on ℝ² and R > 0 put
- N_ℓ(R; u) := number of connected components of {u = ℓ} contained in the open disc D(R) (the count of the task);
- N^<_ℓ(R; u) := number of bounded components V of {u < ℓ} with V̄ ⊂ D(R) ("pits");
- N^>_ℓ(R; u) := number of bounded components U of {u > ℓ} with Ū ⊂ D(R) ("islands").
By F ↦ −F (again an RPW), N^>_ℓ(R;F) has the law of N^<_{−ℓ}(R;F), and N_ℓ has the law of N_{−ℓ}.

**Theorem A (the easy side) [proved — audit pending].** Fix ℓ ≥ 0. For every integer m ≥ 3 there are c, C > 0 (depending
on m and ℓ, uniform for ℓ in compact sets) such that for all R ≥ 1, ε ∈ (0,1), with m^<_R a median of N^<_ℓ(R) := N^<_ℓ(R;F):
  P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C exp(−c ε^{3+6/m} R / log⁵(e/ε)).
Hence (a) for every γ > 0: P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ} R), and (b) Var N^<_ℓ(R) ≤ C_γ R^{10/3+γ}.
Equivalently (F ↦ −F): for every ℓ ≤ 0 the same holds for N^>_ℓ(R), the number of components of the excursion set
{F ≥ ℓ} contained in D(R), i.e. for the excursion count N_ES(·, ℓ) of BMM22/BMM25 at all levels ℓ ≤ 0. The same proof works
for dilates RD of a fixed bounded convex open D ∋ 0, in particular for BMM's boxes and rectangles (Remark A.2).

**Corollary A′ (pinning the variance exponent at negative levels) [proved — audit pending, given Theorem A and BMM22].** For
every ℓ < 0, every open rectangle D centred at 0 and every γ > 0: c R³ ≤ Var N_ES(RD, ℓ) ≤ C_γ R^{10/3+γ} for R ≥ R_0. The
lower bound is the BMM22 corollary for the RPW (label c:Variance RPW in the arXiv source, quoted in §2.3); before this pass
the best upper bound was R^{7/2} (BMM25).

**Structure at level ℓ (Lemma T, Lemma P3^−, Lemma 2^±) [proved — audit pending].** If ℓ is a regular value of u then
N_ℓ(R;u) = N^<_ℓ(R;u) + N^>_ℓ(R;u) (bijection between bounded level curves and bounded components of {u ≠ ℓ}). For ℓ ≥ 0
every bounded component of {u < ℓ} (u ∈ 𝒮, any ℓ ≥ 0, no regularity needed) has area ≥ πj_{0,1}²; no such bound exists on
the (+) side. Lemma 2 of [Nodal] holds one-sidedly: robust pits (resp. islands) of f survive as distinct pits (resp. islands)
of f + g. So the whole proof of [Nodal] Theorem C′ goes through for N_ℓ except two counts: islands near the few "bad" cells
(multiplicity) and small islands in the boundary layer.

**Proposition O (the obstruction is real) [proved].** Let ℓ > 0, c := ℓ/J_0(j_{1,2}) (< 3.34ℓ), z := (j_{1,2}, 0). For every
n ≥ 20 the function u_n := cJ_0(|x|) + (c/10)J_n(|x|)cos nθ (an element of the Cameron–Martin space of the RPW) satisfies,
uniformly in n, sup_{ℝ²}|u_n| ≤ 1.1c and s_A(u_n − ℓ; z) := max_{2≤|x−z|≤3}|u_n − ℓ| ≥ 0.6c, while {u_n = ℓ} has at least
n/17 − 2 components contained in D(z,2) (tiny loops around local maxima of height ≤ (c/10)(3.76)^n/n! above ℓ). The same
holds on a sup-norm neighbourhood of u_n. Consequently no bound K_0^ℓ(u;z) ≤ Φ(sup_{D(z,20)}|u|, s_A(u − ℓ;z)) with Φ
bounded on {sup_{D(z,20)}|u| ≤ 1.2c, s_A ≥ 0.5c} holds for level curves (Lemma 7′ and Prop. 11′ of [Nodal] fail at
ℓ ≠ 0), P6's area count fails on the (+) side, and for every k, P(at least k components of {F = ℓ} lie in D(z,2)) > 0.
This confirms the coordinator's obstacle analysis.

**Theorem C (target (b) at every level) [proved — audit pending].** For every ℓ ∈ ℝ and γ > 0 there is C (depending on γ,
uniform for ℓ in compact sets) such that for all R ≥ 1
  Var N_ℓ(R) + Var N^>_ℓ(R) + Var N^<_ℓ(R) ≤ C R^{10/3+γ}.
So (b) holds for the level-set count N_ℓ, and (Remark C.2) for BMM's N_LS(·, ℓ) and N_ES(·, ℓ) on boxes and rectangles at
every level. Proof (§6): with E_R := {F ≥ ℓ} ∩ D̄(R) and P_R := number of components of E_R meeting ∂D(R),
N^>_ℓ − N^<_ℓ = χ(E_R) − P_R (Lemma E: holes of the components of E_R are exactly the pits); χ(E_R) = χ_int + χ_∂ (Morse
formula, Lemma MF), where χ_int is the signed count of critical points of F in D(R) above ℓ and χ_∂ a boundary term;
Var χ_int ≤ CR³ (Lemma K: Kac–Rice; the term linear in the covariance is O(R²) because the Fourier transform of 1_{D(R)} is
O(R^{1/2}) on the unit circle); E χ_∂² + E P_R² ≤ CR² (Lemma ∂); and Theorem A for N^<. The exponent 10/3 comes from the
pits alone.

**Corollary C′ [proved — audit pending, given BMM22].** For D an open rectangle centred at 0 and γ > 0:
cR³ ≤ Var N_LS(RD, ℓ) ≤ C_γR^{10/3+γ} for |ℓ| ≥ 1, and cR³ ≤ Var N_ES(RD, ℓ) ≤ C_γR^{10/3+γ} for
ℓ ∈ (−∞,0) ∪ (0,0.87) ∪ [1,∞) (R ≥ R_0; lower bounds: BMM22, §2.3).

**Proposition R (what (a) for N_ℓ needs, exactly) [proved — audit pending].** Fix ℓ ≥ 0 and p > 3. Then
P(|N_ℓ(R) − m_R| > εR²) ≤ C exp(−cε^pR) for all R ≥ 1, ε ∈ (0,1) holds if and only if the same holds for χ_int(R) (with its
median), possibly with other constants (§6.6).

**Theorem B (the full level count) [conditional on Lemma M_ℓ].** Fix ℓ ≠ 0. If the anti-clustering Lemma M_ℓ (§7.2) holds
with exponent q, then for every m ≥ 3 and ε ∈ (0,1): P(|N_ℓ(R) − m_R| > εR²) ≤ C exp(−c ε^{p} R/log^{C}(e/ε)) with
p := max(3 + 6/m, q); the same for N^>_ℓ(R). With q ≤ 3 this is target (a).

**Theorem D (the lower tail of N_ℓ at speed R) [proved — audit pending].** Fix ℓ ≥ 0. There are c, C > 0 such that for all
R ≥ 1, ε ∈ (0,1):
  P(N_ℓ(R) < m_R − εR²) + P(N^>_ℓ(R) < m^>_R − εR²) ≤ C exp(−c ε⁸ R/log⁴(e/ε)),
and (F ↦ −F) the same for N_ℓ and N^<_ℓ at ℓ ≤ 0. The upper tail satisfies the same bound up to an additive
2P(S_{ε/64}(R) > εR²/2), where S_t(R) is the number of local maxima of F in D(R) with values in (ℓ, ℓ + t), and
E S_{ε/64}(R) ≤ εR²/320 (Lemma U_0, Kac–Rice). Proof (§7.5): a height-weighted island count Ñ (weight 0 below height ε/16,
1 above ε/8, linear in between) concentrates two-sided at speed R. Islands of height > t_0 contain a disc of radius
≍ (t_0/K)^{1/2}, which gives a deterministic multiplicity bound, and the Lipschitz weight absorbs height shifts.
Shallow islands only add to N^>_ℓ. So two-sided speed-R concentration of N_ℓ (exponent 8) would follow from
**Lemma U** (upper large deviations of shallow maxima, §7.5): P(S_{ε/64}(R) > εR²/2) ≤ C exp(−cε^qR).

**Smallest missing lemma (for (a) only; (b) is done).** By Proposition R, (a) for N_ℓ is *equivalent* to
**Lemma χ:** P(|χ_int(R) − m| > εR²) ≤ C exp(−cε^{3+γ}R), where χ_int(R) := Σ sgn det ∇²F(x) over critical points
x ∈ D(R) of F with F(x) > ℓ (the Euler characteristic of the excursion set up to boundary terms; Lemma χ with any
exponent p ∈ (3,4) in place of 3 + γ gives (a) for N_ℓ with exponent p, hence a variance exponent 4 − 2/p < 7/2 by the
same route — though (b) is already proved). A sufficient condition in the language of the Lévy method is
**Lemma M_ℓ (anti-clustering of islands, Lévy-robust form)** — off an event of probability ≤ C exp(−cθ^q R), every union of
discs D(z_i, r_i) (1 ≤ r_i ≤ R) with Σ r_i² ≤ θR² contains at most Cθ log^C(e/θ) R² islands. Evidence (§7.3): Muirhead's
second-moment theorem for critical points in height windows, a heuristic, and simulation. Not proved here; Proposition O
shows that Lemma M_ℓ cannot be proved cell by cell from bounds on (sup|u|, s_A).

**Literature verdict (§2).** Priya's Theorem 1.6 is the nodal count only (the word "level" does not occur in the paper).
BMM25 Theorem 4 / Corollary 2 cover N_ES and N_LS at every level ℓ for boxes Λ_R, giving R^{7/2} for the RPW, and BMM25 says
explicitly that Priya's proof "does not extend to general levels/fields". No concentration bound at rate R and no variance
bound below R^{7/2} at any ℓ ≠ 0 is in print as far as we found. Theorems A, C and D are new (as far as we can tell). (a)
for N_ℓ itself remains open: its lower half holds at speed R with exponent 8 (Theorem D), and the full statement is
conditional (Theorem B; Lemma χ; Lemma U).

## 2. Literature (step 1; sources read in /tmp, statements checked against the TeX sources)

### 2.1 Priya (arXiv:2012.10302; Ann. Inst. Henri Poincaré Probab. Stat. 62 (2026) 1926–1968)
Theorem 1.6 (label thmrpw): F_ν centred stationary Gaussian on ℝ² with spectral measure ν a probability measure on S¹
without atoms; N_R(F_ν) = number of **nodal** components in D(R); then P(|N_R/(πR²) − c_NS(ν)| > ε) ≤ A exp(−a_ν ε^{16}/ω_ν(1/R)),
ω_ν the modulus of continuity of the distribution function of ν (ω_ν(1/R) ≍ 1/R for the RPW); also for counts of a given
nesting tree. Theorem 1.8 (label thmlowerbound): P(N_R/(πR²) ≤ κ) ≥ e^{−C_κR} (rate R is sharp). The word "level" does not
occur in the source; the proof uses the zero set only. **Verdict: Theorem 1.6 does not cover ℓ ≠ 0.**

### 2.2 Beliaev–McAuley–Muirhead 2025 (arXiv:2303.07823 v2; Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025) 713–745)
Counts: N_ES(R) (resp. N_LS(R)) = number of components of {f ≥ ℓ} (resp. {f = ℓ}) contained in the box Λ_R = [−R/2,R/2]^d
(intersecting Λ_R but not its boundary). Assumption (label a:gen): f stationary, C³ (in fact a C^{3+} condition), max_{|α|≤2}
|∂^αK(x)| → 0, spectral measure whose support contains an open set or a sphere. Theorem (label t:vub): for every ℓ ∈ ℝ and
⋆ ∈ {ES, LS}, Var N_⋆(R) ≤ cR^d ∫_{Λ_{2R}} K̃, K̃(x) = sup_{|y−x|≤1}|K(y)|; c may be taken c′(1 + ℓ^{2d}). Corollary (label
c:vf2; "Cor. 2" in the task): for the monochromatic random wave, Var N_⋆(R) ≤ cR^{(3d+1)/2} (= R^{7/2} in d = 2), **at every
level ℓ and for both ES and LS**. Their discussion: the trivial bound R^{2d} via critical points ("each excursion (resp.
level) set component contains (resp. surrounds) at least one critical point"); Priya's improvement at ℓ = 0 "is deduced
from the exponential concentration of the nodal component count, and the proof does not extend to general levels/fields";
the concentration bounds of [RV19, BMR20] "do not lead to improved bounds on the variance".

### 2.3 Beliaev–McAuley–Muirhead 2022 (Probab. Math. Phys. 3 (2022) 105–144; arXiv:1908.10708)
N_ES(D_R, ℓ) = components of {f ≥ ℓ} contained in D_R = RD, D an open rectangle centred at 0 (N_LS similarly). Theorem (label
t:fluctuations RPW): for the RPW, if the limiting density c_ES has a positive lower (or negative upper) Dini derivative at
ℓ ≠ 0, then N_ES(D_R, ℓ) has fluctuations of order at least R^{3/2} ("P(a ≤ X_R ≤ b) ≤ 1 − c_2 whenever b − a ≤ c_1R^{3/2}"),
hence Var ≥ cR³; the same for LS. Corollary (label c:Variance RPW): this holds for N_ES when ℓ ∈ (−∞,0) ∪ (0,0.87) ∪ [1,∞) and
for N_LS when |ℓ| ≥ 1. (So at those levels any concentration bound P(|X − m| > εR²) ≤ Ce^{−cε^pR} must have p ≥ 2: take
ε ≍ R^{−1/2}.)

### 2.4 Other concentration results
Rivera–Vanneuville, *Quasi-independence for nodal lines* (AIHP 2019; arXiv:1711.05009), concentration theorem (label
t.concentration_NS): lower deviations only, under |κ(x)| ≤ C|x|^{−α} with α > 4. Beliaev–Muirhead–Rivera, *A covariance
formula for topological events of smooth Gaussian fields* (Ann. Probab. 2020; arXiv:1811.08169), Corollary (label
c:con_euc): P(N(sB)/(s^d Vol B) ≤ c_N − ε) ≤ c_4 s^{2d−α+δ} under κ ≤ c|x|^{−α} — vacuous for the RPW (α = 1/2). McAuley
(arXiv:2601.04002, 2026) assumes integrable / power-decaying covariance with exponent > d — excludes the RPW. A forward search
of works citing BMM22 and two web searches found nothing on concentration or variance at ℓ ≠ 0 for the RPW.

### 2.5 Moments of critical points (used in Lemma K and §7.3)
Muirhead, *A second moment bound for critical points of planar Gaussian fields in shrinking height windows* (Statist.
Probab. Lett. 2020; arXiv:1901.11336), Theorem (label t:smb): under Condition 1 (κ ∈ C⁶; (f(0), f(x), ∇f(0), ∇f(x))
non-degenerate for x ≠ 0; max_{|α|≤2}|∂^ακ(x)| → 0) and Condition 2 (spectral support not contained in two lines),
E[N_R[a,b]²] ≤ c min{R⁴(b−a)² + R²(b−a), R⁴}, N_R[a,b] = number of critical points in the domain of size R with values in
[a,b]. The paper states explicitly that the RPW satisfies these conditions. Gass–Stecconi (arXiv:2305.17586), moments of all
orders of zero/critical counts, require non-degenerate jets and state: "Theorem 1 is not applicable to the Berry random wave
model … ∆f + f = 0 … The adaptation of the proof to this model is still a work in progress." So for the RPW only the second
moment of the number of critical points is available in print (as far as we found); a (2+δ)-th moment is not.

**Euler characteristic.** BMM22 (introduction, TeX source) stress that component counts are non-local, "in contrast with
'local' functionals, such as the length of a level set, the number of critical points, or the Euler characteristic of an
excursion set", and cite for the latter Estrade–León (*A central limit theorem for the Euler characteristic of a Gaussian
excursion set*, Ann. Probab. 44 (2016) 3849–3878; short-range fields) and Cammarota–Marinucci–Wigman (*Fluctuations of the
Euler–Poincaré characteristic for random spherical harmonics*, Proc. Amer. Math. Soc. 144 (2016) 4759–4775), noting that for
the Euler characteristic "the variance reduction also occurs at certain non-zero levels". For the planar RPW itself,
Di Bernardino–Shevchenko–Todino (arXiv:2406.01725; ALEA Lat. Am. J. Probab. Math. Stat. 23 (2026); "DST24") study
φ(f, T, u) := #{local extrema of f above u in the interior of T} − #{saddles of f above u in the interior of T}, which is
exactly our χ_int when T is a square. Their variance proposition gives, for every u ∈ ℝ,
(2N)^{−3} Var φ(f, [−N,N]², u) → c₀ φ(u)² u² (u² − 1)², with φ(u) the standard Gaussian density and c₀ > 0 an explicit
absolute constant (not the c_0 of Lemma K). So Lemma K (Var χ_int ≲ R³) is in print for squares; Lemma K below is an
independent proof of the upper bound for discs (only an upper bound is needed). We found no use, in these sources, of
the identity (components) − (holes) = χ to transfer bounds between component counts; Lemma E shows that the whole
non-locality of N_ℓ is carried by the pits N^<_ℓ.

### 2.6 Verdict
Before this pass, open at every ℓ ≠ 0: no exponential concentration at rate R and no variance bound below R^{7/2}, for N_ℓ,
N_ES or N_LS. Theorem A (below) gives both for N_ES at ℓ ≤ 0 (equivalently pits at ℓ ≥ 0), Theorem C gives the variance
bound R^{10/3+γ} for N_ℓ, N_ES and N_LS at every level, and Theorem D gives lower deviations at rate R for N_ℓ at every
level — as far as we can tell for the first time.

## 3. Where ℓ = 0 is used in [Nodal] (complete list; first task)
V = reused verbatim (possibly with u replaced by u − ℓ); C = changes (how); F = fails at ℓ ≠ 0 (replacement).

| [Nodal] item | use of ℓ = 0 | at level ℓ |
|---|---|---|
| §6.1 coefficient space, 𝒮, Borel maps ζ ↦ u_ζ restricted to compacts | none | V |
| §6.1 measurability of N(R;·) off E_sing | 0 regular value; Lemma 2 | C: E^ℓ_sing := {ℓ critical value of u_ζ} (Borel, fix M1(i)); Lemma 2 with F_1 = u_0 − ℓ for N_ℓ, Lemma 2^− for N^< (§5.1) |
| §6.2 (Iso), (Lévy′), (GC′) | none | V |
| P1 mean value, P2 Agmon–Hörmander, P4 complex extension | none (they concern u, h_a) | V; bounds for u − ℓ follow by adding ℓ |
| P3 Faber–Krahn | −Δ\|u\| = \|u\| on every nodal domain ("say u > 0 on Ω": symmetry u ↦ −u) | C on the (−) side (Lemma P3^−: −Δw = w − ℓ ≤ w for w = ℓ − u, any ℓ ≥ 0, no regularity needed); **F on the (+) side** (−Δw = w + ℓ; Proposition O: islands of arbitrarily small area) |
| P5 Bulinskaya, P(\|F\| ≤ A) ≤ A | level 0 | C (trivial): ℓ regular a.s.; P(\|F(x) − ℓ\| ≤ A) ≤ A |
| P6 (a)–(c) Jordan-curve facts | none (u − ℓ) | V; plus surjectivity (Lemma T) |
| P6 counting #{Γ : ins Γ ⊂ G} ≤ \|G\|/A_0, N ≤ R²/j_{0,1}² | P3 | C: holds for (−)-type curves / pits; for all curves only ≤ \|G\|/A_0 + #{local maxima of u in G with value > ℓ} (coordinator's corrected form — verified, §4.3); **F** as a cap for N_ℓ |
| §6.4 net, (S_r) | none | V |
| Lemma 2 flow box | Z(F_1), F_1 arbitrary smooth | V with F_1 = f − ℓ; one-sided refinement Lemma 2^± (new, §5.1) |
| Lemma G grid zeros | G(w) = u(k,w), \|u(k,0)\| > e^{−2R} | C (constants): G(w) = u(k,w) − ℓ, E^ℓ_grid with \|u(k,0) − ℓ\| ≤ e^{−2R} |
| Lemma 3′ | Large part: none; Small part and "m > R²/64": P6 | C for (−)-type (Lemma 3′_−); **F** for (+)-type (needs Lemma M_ℓ) |
| Lemma B boundary layer | Small part: P6 | C for pits (Lemma B_−); **F** for islands (needs Lemma M_ℓ) |
| Lemma 4′ | none | V |
| Prop. 5′ (E_nd) | α-critical for u; density of F(0) at 0 | C (trivial): α-critical for u − ℓ; density of F(0) at ℓ ≤ (2π)^{−1/2}; constants unchanged |
| Lemma J (Jensen + two constants) | none | V |
| Lemma 7′ local Bezout | (i) ≤ 1 component inside D(z,r) by P6 | C: (i) for (−)-type; (ii)–(iii) V with G = u − ℓ and sup\|u\| + ℓ; **F** for (+)-type (Proposition O) |
| Lemma 8′ small ball | max\|u\| on the annulus | C (trivial): s^ℓ_A := max\|u − ℓ\|; same constant (density bound) |
| Lemmas 9′, 10′ | none beyond s_A | V (with s^ℓ_A) |
| Prop. 11′ multiplicity | via 7′(i) and 3′ | C for (−)-type (Prop. 11′_−); **F** for level curves (Lemma M_ℓ) |
| Theorem C′ | stability via Lemma 2; B_f = cells with α-critical points of f | C: N^<: Lemma 2^− + 11′_− + B_−; N_ℓ two-sided: conditional; height-weighted island count Ñ (Theorem D, §7.5): Lemma 2^+ + Lemma H, local Bezout 7′_−(ii)–(iii) on good cells, the height–area bound (Lemma M^H) in place of P6/Lemma 3′ elsewhere, Lemma 10′ and a global L² bound for the high-amplitude cells; gives the lower tail of N_ℓ |
| Corollary V | cap N ≤ R²/j_{0,1}² a.s. | C: cap holds for N^< (every u); **F** for N_ℓ (no cap, Prop. O); replaced: Var N_ℓ via Theorem C (§6), no cap needed |
| Remark 2 (boxes) | P6 for convex boxes | C: same changes (Remark A.2) |

## 4. Structure at level ℓ [all proved here]

### 4.1 Setting
Everything in [Nodal] §6.1–§6.4 is used unchanged: Ω_0, γ_∞, u_ζ, h_a (u_{ζ+a} = u_ζ + h_a), 𝒮, B (closed unit ball of
ℓ²), (Iso), (Lévy′), (GC′), Lemmas P1, P2, P4, the net {z_i}_{i∈I} of D̄(R_+), R_+ = R + 40, D_i = D̄(z_i,1), M_r = (2r+1)²,
|I| ≤ 9R², (S_r). For x ∈ ℝ² and v a C¹ function, x is **α-critical for v − ℓ** if |v(x) − ℓ| ≤ α and |∇v(x)| ≤ α.

**Lemma P5_ℓ [proved, from the Bulinskaya-type lemma cited in [Nodal] P5].** E^ℓ_sing := (ℝ^ℕ ∖ Ω_0) ∪ {ζ ∈ Ω_0 : ℓ is a
critical value of u_ζ} is a Borel null set. For ζ ∉ E^ℓ_sing, Z(u_ζ − ℓ) := {u_ζ = ℓ} is a smooth 1-manifold, its bounded
components are smooth Jordan curves, and every compact set meets finitely many components. P(|F(x) − ℓ| ≤ A) ≤ A, and
P(|∇F(x)| ≤ B) ≤ B², with F(x) ⊥ ∇F(x).
*Proof.* Y := (F − ℓ, ∂_1F, ∂_2F): ℝ² → ℝ³ is C¹ and Y(x) ~ N((−ℓ,0,0), diag(1,½,½)) has a bounded density, so a.s. Y never
vanishes (Azaïs–Wschebor, Props. 6.11–6.12, the same use as in [Nodal] P5). Borel: E^ℓ_sing ∩ Ω_0 = ∪_n {ζ : ∃x ∈ D̄(n),
u_ζ(x) = ℓ, ∇u_ζ(x) = 0}, the preimage under the Borel map ζ ↦ u_ζ|_{D̄(n)} ∈ C¹(D̄(n)) of a closed set (limits of such
points exist by compactness of D̄(n)) — this is fix M1(i) of the nodal audit. The density of F(x) is ≤ (2π)^{−1/2} < ½. ∎

### 4.2 Pits, islands, and the tree bijection
For u ∈ 𝒮 with ℓ a regular value and Γ a bounded component of Z(u − ℓ), let ins(Γ), ext(Γ) be the bounded and unbounded
components of ℝ² ∖ Γ, and Ω(Γ) the component of {u ≠ ℓ} containing the one-sided open collar of Γ inside ins(Γ) ([Nodal]
P6(a) applied to u − ℓ; P6(a)–(c) use only ∇(u − ℓ) ≠ 0 on Γ and planar topology, so they hold verbatim:
Ω(Γ) ⊂ ins(Γ), Γ ⊂ ∂Ω(Γ), Γ ↦ Ω(Γ) injective, ins(Γ) ⊂ conv(Γ)). Γ is of **(−)-type** if Ω(Γ) ⊂ {u < ℓ} and of
**(+)-type** if Ω(Γ) ⊂ {u > ℓ}.

**Lemma T (tree bijection) [proved — audit pending].** Let u ∈ 𝒮 and ℓ a regular value of u. Then Γ ↦ Ω(Γ) is a bijection
from the bounded components of Z(u − ℓ) onto the bounded components of {u ≠ ℓ}, and Γ ⊂ D(R) ⟺ the closure of Ω(Γ) lies in
D(R). Consequently
  N_ℓ(R;u) = N^<_ℓ(R;u) + N^>_ℓ(R;u),  N^<_ℓ(R;u) = #{(−)-type Γ ⊂ D(R)},  N^>_ℓ(R;u) = #{(+)-type Γ ⊂ D(R)}.
*Proof.* Surjectivity. Let V be a bounded component of {u ≠ ℓ}. (1) ∂V ⊂ Z(u − ℓ): if x ∈ ∂V had u(x) ≠ ℓ, a disc around x
inside {u ≠ ℓ} would meet V, hence lie in V, so x ∈ V, impossible for open V. (2) Local picture: for x ∈ Z(u − ℓ) there is a
disc D_x around x with D_x ∩ Z(u − ℓ) a single smooth arc splitting D_x into two half-discs on which u − ℓ has opposite
signs. If x ∈ ∂V, V meets D_x, each half-disc is connected and inside {u ≠ ℓ}, so it lies in V or misses V; exactly one lies
in V (both would give u − ℓ both signs on the connected set V ⊂ {u ≠ ℓ}). (3) Let x* ∈ V̄ maximize the first coordinate
over the compact V̄; x* ∈ ∂V. Let Γ* be the component of Z(u − ℓ) through x*. By (2), Γ* ∩ ∂V is open in Γ* (points of the
arc through y ∈ Γ* ∩ ∂V are limits of points of the half-disc lying in V) and it is closed, so Γ* ⊂ ∂V ⊂ V̄; in particular Γ*
is bounded, a Jordan curve, and Γ* ⊂ {x_1 ≤ x*_1}. The half-plane {x_1 > x*_1} is connected, unbounded and misses Γ*, so it
lies in ext(Γ*). As x_1|_{Γ*} is maximal at x*, the tangent of Γ* at x* is vertical, so for D_{x*} small the points x* + te_1
(0 < t small) lie in one half-disc H_2 and x* − te_1 in the other, H_1. The points x* + te_1 are not in V̄, so H_2 ∩ V = ∅ and
H_1 ⊂ V by (2). H_2 is connected, misses Γ* and meets ext(Γ*), so H_2 ⊂ ext(Γ*). Since x* ∈ ∂ins(Γ*) (Jordan curve theorem),
D_{x*} meets ins(Γ*), necessarily in H_1 (the arc lies in Γ*); hence H_1 ⊂ ins(Γ*) and, V being connected and disjoint from
Γ*, V ⊂ ins(Γ*). The inner collar of Γ* contains points of H_1 ⊂ V, so Ω(Γ*) = V.
Discs. If Γ ⊂ D(R) then Ω(Γ) ⊂ ins(Γ) ⊂ conv(Γ), a compact subset of D(R), so the closure of Ω(Γ) lies in D(R); conversely
Γ ⊂ ∂Ω(Γ). Components of Z(u − ℓ) contained in D(R) are bounded. Every bounded component of {u ≠ ℓ} lies in {u < ℓ} or in
{u > ℓ}. ∎

**Lemma P3^− (Faber–Krahn on the (−) side) [proved, from the cited Faber–Krahn inequality].** Let u be a C² solution of
Δu + u = 0, ℓ ≥ 0, and V a bounded component of {u < ℓ} (ℓ need not be a regular value). Then |V| ≥ A_0 := πj_{0,1}² (> 18.1),
with strict inequality if ℓ > 0. Hence for every open G: #{bounded components V of {u < ℓ} with V ⊂ G} ≤ |G|/A_0; for every
u ∈ 𝒮, N^<_ℓ(R;u) ≤ R²/j_{0,1}² ≤ 0.18R²; and if ℓ is regular, #{(−)-type Γ : ins(Γ) ⊂ G} ≤ |G|/A_0.
*Proof.* As in (1) above, ∂V ⊂ {u = ℓ} (the argument used only that V is a component of an open set). Put w := ℓ − u > 0 on
V, w = 0 on ∂V; −Δw = Δu = −u = w − ℓ. For 0 < δ < sup_V w let v_δ := (w − δ)_+ on V and 0 elsewhere: Lipschitz, not ≡ 0,
with compact support {w ≥ δ} ∩ V̄ ⊂ V; so v_δ ∈ H¹_0(V), ∇v_δ = 1_{w>δ}∇w a.e., and integrating by parts
  ∫|∇v_δ|² = ∫∇w·∇v_δ = ∫(−Δw)v_δ = ∫(w − ℓ)v_δ = ∫v_δ² − (ℓ − δ)∫v_δ.
For δ < ℓ (or δ ↓ 0 when ℓ = 0, as in [Nodal] P3) this gives λ_1(V) ≤ 1, and λ_1(V) < 1 if ℓ > 0. Faber–Krahn (Chavel,
*Eigenvalues in Riemannian geometry*, Ch. IV; valid for open sets of finite area) gives λ_1(V) ≥ πj_{0,1}²/|V|. The counting
statements follow since distinct components are disjoint, and Ω(Γ) ⊂ ins(Γ) ⊂ G for (−)-type Γ (Lemma T). ∎

**Lemma I (islands) [proved].** Let u ∈ 𝒮, ℓ ∈ ℝ, U a bounded component of {u > ℓ}. (i) U contains a local maximum point x_U
of u with u(x_U) > ℓ (u = ℓ on ∂U by (1), so max_Ū u is attained in U); distinct islands give distinct x_U. Hence, for ℓ
regular and G open, #{Γ : ins(Γ) ⊂ G} ≤ |G|/A_0 + #{local maxima of u in G with value > ℓ} (ℓ ≥ 0) — the coordinator's
corrected form of P6, verified. (ii) Let t_U := u(x_U) − ℓ and K := sup_{D(x_U,1)}|∇²u|. Then D(x_U, min(1, (2t_U/K)^{1/2})) ⊂ U
(Taylor at the critical point x_U). In particular an island of diameter < s ≤ 2 has height t_U ≤ Ks²/8, i.e. x_U is
(Ks²/8)-critical for u − ℓ: small islands sit at near-critical points of u − ℓ.
*Proof of (ii).* For |y − x_U| < r := min(1, (2t_U/K)^{1/2}), u(y) ≥ u(x_U) − K|y − x_U|²/2 > ℓ; the disc is connected and
contains x_U, so it lies in U. If diam U < s ≤ 2 then 2r < s, so r < 1, r = (2t_U/K)^{1/2} and t_U < Ks²/8. ∎

### 4.3 The obstruction
**Proposition O [proved; numerically double-checked in `code_A/obstruction.py`].** Let ℓ > 0, r_0 := j_{1,2} ≈ 7.0156 (the
second positive zero of J_1, a local maximum of J_0, J_0(r_0) ≈ 0.3001), c := ℓ/J_0(r_0), b := c/10, z := (r_0, 0), and for
n ≥ 20, in polar coordinates x = r(cos θ, sin θ),
  u_n(x) := cJ_0(r) + bJ_n(r) cos nθ = h_a  with a_0 = c, a_{(n,c)} = b/√2, all other a_j = 0 (so a ∈ ℓ²).
Then: (i) sup_{ℝ²}|u_n| ≤ 1.1c; (ii) s_A(u_n − ℓ; z) := max{|u_n(x) − ℓ| : 2 ≤ |x − z| ≤ 3} ≥ 0.6c; (iii) for each k with
(2|k| + 1)π/n ≤ 0.19 (at least n/17 − 2 values of k), the open polar sector S_k := {|r − r_0| < ½, |θ − 2πk/n| < π/n} lies in
D(z,2), u_n < ℓ on ∂S_k, and u_n(p_k) − ℓ = bJ_n(r_0) > 0 at p_k := r_0(cos(2πk/n), sin(2πk/n)); hence {u_n = ℓ} has at least
n/17 − 2 components contained in D(z,2), each inside an island of u_n of height ≤ b(3.76)^n/n!; (iv) there is
η_n ∈ (0, 0.1c] such that (iii) holds for every continuous v with sup_{D̄(z,20)}|v − u_n| < η_n, and such v have
sup_{D(z,20)}|v| ≤ 1.2c and s_A(v − ℓ;z) ≥ 0.5c; (v) for every k ≥ 1,
P(at least k components of {F = ℓ} are contained in D(z,2)) > 0, and the same for islands.
*Proof.* (i) |J_k| ≤ 1. (ii) At x = z − (5/2)e_1 (r = r_0 − 2.5, θ = 0): u_n − ℓ = c(J_0(r_0 − 2.5) − J_0(r_0)) + bJ_n(r_0 − 2.5),
J_0(4.5156) ≈ −0.3169 and 0 ≤ bJ_n(4.52) ≤ b(2.26)^{20}/20! < 10^{−12}c, so |u_n(x) − ℓ| ≥ 0.61c. (iii) Facts used:
J_0′ = −J_1 > 0 on (j_{1,1}, j_{1,2}) and < 0 on (j_{1,2}, j_{1,3}) with j_{1,1} ≈ 3.83, j_{1,3} ≈ 10.17, so on [r_0 − ½, r_0 + ½]
J_0 ≤ J_0(r_0) with equality only at r_0, and J_0(r_0 ± ½) ≤ J_0(r_0) − 0.035 (J_0(6.5156) ≈ 0.2625, J_0(7.5156) ≈ 0.2642);
|J_n(r)| ≤ (r/2)^n/n! for r ≥ 0 (Poisson's integral, Watson §3.3), J_n > 0 on (0, j_{n,1}) and j_{n,1} > n ≥ 20 (Watson
§15.3). Rays θ = (2πk ± π)/n: cos nθ = −1, so u_n = cJ_0(r) − bJ_n(r) < cJ_0(r) ≤ ℓ.
Arcs r = r_0 ± ½: u_n ≤ c(J_0(r_0) − 0.035) + b(3.76)^n/n! < ℓ since (3.76)^n/n! ≤ (3.76)^{20}/20! < 2·10^{−7}. So u_n < ℓ on ∂S_k, while
u_n(p_k) = ℓ + bJ_n(r_0) > ℓ. Any point (ρ cos φ, ρ sin φ) of S_k satisfies |ρe^{iφ} − r_0| ≤ |ρ − r_0| + ρ|φ| < ½ + 7.52·0.19
< 2 when (2|k|+1)π/n ≤ 0.19, so S_k ⊂ D(z,2); the number of such k is 2⌊(0.19n/π − 1)/2⌋ + 1 ≥ 0.19n/π − 2 ≥ n/17 − 2.
The component U_k of {u_n > ℓ} containing p_k is connected, meets S_k and misses ∂S_k, so U_k ⊂ S_k, and ∂U_k ⊂ {u_n = ℓ}
(by (1) of Lemma T's proof) lies in S_k. A component C of {u_n = ℓ} meeting S_k is connected and misses ∂S_k, so C ⊂ S_k;
∂U_k ≠ ∅ gives at least one such C per k, and the S_k are disjoint. Heights: on S_k, u_n − ℓ ≤ bJ_n(r) ≤ b(3.76)^n/n!.
(iv) Take η_n := min(0.1c, min_k min_{∂S_k}(ℓ − u_n), bJ_n(r_0)) > 0 (continuous functions on compact sets); the proof of
(iii) used only the strict inequalities on ∂S_k and at p_k, so it is valid for any continuous v (for the components of
{v = ℓ}; no regularity is needed); the two bounds follow from (i), (ii). (v) Let K := D̄(z,20) and A_η := {ζ ∈ Ω_0 :
sup_K|u_ζ| < η}. Since u_ζ − u_n = u_{ζ−a}, P(sup_K|F − u_n| < η) = γ_∞(A_η + a), which is positive iff γ_∞(A_η) > 0, because
γ_∞(· + a) and γ_∞ are equivalent for a ∈ ℓ² (Cameron–Martin theorem; Bogachev, *Gaussian Measures*, §2.4). And
γ_∞(A_η) = P(sup_K|F| < η) > 0: F|_K is a centred Gaussian random element of the separable Banach space C(K), whose law has a
closed linear subspace as topological support (Bogachev, §3.6), so 0 is in the support. Apply (iv) with n ≥ 17(k + 2). ∎

**Consequences [proved].** Let K_0^ℓ(u;z) := #{components Γ of Z(u − ℓ) with d(Γ,z) < 2}. By (iv)–(v) and P5_ℓ there are
u ∈ 𝒮 with ℓ a regular value (samples of F in the neighbourhood of (iv)), sup_{D(z,20)}|u| ≤ 1.2c, s_A(u − ℓ;z) ≥ 0.5c and
K_0^ℓ(u;z) ≥ n/17 − 2, for every n ≥ 20. Hence:
1. no Φ bounded on {sup_{D(z,20)}|u| ≤ 1.2c, s_A(u − ℓ;z) ≥ 0.5c} satisfies K_0^ℓ(u;z) ≤ Φ(sup_{D(z,20)}|u|, s_A(u − ℓ;z))
   for all such u (in particular, no Φ nondecreasing in sup|u| and nonincreasing in s_A, which is the form Lemma 7′ and
   Prop. 11′ would need) — Lemma 7′ fails for level curves at every ℓ ≠ 0 (for ℓ < 0 use −u_n), and so does the proof of
   Prop. 11′, whose good cells are exactly those where sup|u| and 1/s_A are controlled;
2. the area count of P6 fails on the (+) side: D(z,2) has area 4π < A_0 and contains ≥ n/17 − 2 level curves;
3. there is no deterministic cap: sup_{u∈𝒮, ℓ regular} N_ℓ(R;u) = ∞ for R ≥ 10, and P(N_ℓ(R) ≥ k) > 0 for every k.
The islands of (iii) have heights ≍ b(e r_0/(2n))^n: each x_U is α-critical for u − ℓ with α = height, so these cells belong to
the exceptional set B_f of the stability argument. The issue is not stability but multiplicity: Prop. 5′ makes the number of
bad *cells* small, but nothing bounds the number of islands *per* bad cell.
The verbatim route therefore fails for N_ℓ exactly where the coordinator said: P3/P6 on the (+) side, hence Lemma 3′ (small
part), Lemma B (small part), Lemma 7′(i), Prop. 11′ and the cap in Corollary V. Everything else transfers (§3, §7.1); the variance
is recovered by a different route (Theorem C, §6).

## 5. The easy side: Theorem A (pits at ℓ ≥ 0; excursion components at ℓ ≤ 0)
Throughout §5, ℓ ≥ 0 is fixed. Constants called "absolute" in [Nodal] stay absolute; R_0 may depend on ℓ.

### 5.1 One-sided stability
For a continuous loop γ: S¹ → ℝ² and q ∉ γ(S¹), wind(γ,q) is the winding number. We use: (W1) for a smooth Jordan curve γ,
wind(γ,q) = ±1 on ins(γ) and 0 on ext(γ); (W2) wind(γ_s, q) is constant along a continuous family of loops avoiding q.

**Lemma 2^± (one-sided flow-box stability) [proved — audit pending].** Let F_1, G, μ, ν, 𝒮, W_Γ be as in [Nodal] Lemma 2
(F_1 ∈ C^∞(ℝ²), G ∈ C(ℝ²); Γ ∈ 𝒮 iff Γ is a bounded component of Z(F_1) with (a) |F_1| > μ or |∇F_1| > ν at every point of
W_Γ := {d(·,Γ) < μ/ν}, and (b) sup_{W_Γ}|G| < μ), and let Ψ: Γ × (−μ,μ) → A_Γ be the flow box of its proof (F_1(Ψ(p,s)) = s;
Ψ a diffeomorphism onto the open set A_Γ ⊂ W_Γ; the A_Γ, Γ ∈ 𝒮, pairwise disjoint). For Γ ∈ 𝒮 put L_±(Γ) := Ψ(Γ × J_±),
J_+ := (0,μ), J_− := (−μ,0), and let Ω(Γ) be the component of {F_1 ≠ 0} containing the inner collar of Γ. Then:
(i) exactly one of L_+(Γ), L_−(Γ) lies in ins(Γ) (the other lies in ext(Γ)), and that one is contained in Ω(Γ); so Γ is of
(−)-type (Ω(Γ) ⊂ {F_1 < 0}) iff L_−(Γ) ⊂ ins(Γ);
(ii) there is an injective map Γ ↦ V′_Γ from the (−)-type elements of 𝒮 into the set of bounded components of
{F_1 + G < 0}, with closure(V′_Γ) ⊂ conv(W_Γ); likewise an injective map from the (+)-type elements of 𝒮 into the bounded
components of {F_1 + G > 0}, with the same localization. No regularity of F_1 + G is needed.
*Proof.* (i) L_±(Γ) are connected and disjoint from Γ = Ψ(Γ × {0}) (injectivity of Ψ), so each lies in ins(Γ) or in ext(Γ).
A_Γ ∖ Γ = L_+ ∪ L_−, and A_Γ is an open neighbourhood of Γ = ∂ins(Γ) = ∂ext(Γ) (Jordan curve theorem), so A_Γ meets both
ins(Γ) and ext(Γ); hence one of L_± lies in ins(Γ) and the other in ext(Γ). The one in ins(Γ) is a connected subset of
{F_1 ≠ 0} with Γ in its closure, i.e. an inner collar, so it lies in Ω(Γ). F_1 < 0 on L_−, F_1 > 0 on L_+.
(ii) Let Γ ∈ 𝒮 be of (−)-type; μ′ := sup_{W_Γ}|G| < μ, s_+ := (μ + μ′)/2, γ_s := Ψ(·, s) (a smooth Jordan curve for each
s ∈ (−μ,μ); γ_0 = Γ), γ^+ := γ_{s_+}, L′ := Ψ(Γ × (−μ,−μ′)). On γ^+, F_1 + G = s_+ + G > 0; on L′, F_1 + G < 0 ([Nodal] Lemma 2,
Step 3). Let V′_Γ be the component of the open set {F_1 + G < 0} containing the connected set L′.
*Inside γ^+.* The loops γ_s, s ∈ [0, s_+], avoid every q ∉ Ψ(Γ × [0,s_+]). For q ∈ L_−(Γ) ⊂ ins(Γ) (by (i)), (W1)–(W2) give
wind(γ^+, q) = wind(Γ, q) = ±1, so L_−(Γ) ⊂ ins(γ^+). For q ∈ ext(Γ) ∖ Ψ(Γ × (0, s_+]), wind(γ^+, q) = wind(Γ, q) = 0, so
q ∉ ins(γ^+). Hence (∗) ins(γ^+) ⊂ ins(Γ) ∪ Γ ∪ Ψ(Γ × (0,s_+)) ⊂ ins(Γ) ∪ A_Γ. V′_Γ is connected, misses γ^+ and contains
L′ ⊂ L_−(Γ) ⊂ ins(γ^+); so V′_Γ ⊂ ins(γ^+). Thus V′_Γ is bounded and closure(V′_Γ) ⊂ ins(γ^+) ∪ γ^+ ⊂ conv(γ^+) ⊂ conv(W_Γ)
([Nodal] P6(c) holds for every Jordan curve).
*Injectivity.* Let Γ_1 ≠ Γ_2 be (−)-type elements of 𝒮 with V′_{Γ_1} = V′_{Γ_2} =: V′; write A_j, L′_j, γ_j^+. By (∗),
L′_1 ⊂ V′ ⊂ ins(γ_2^+) ⊂ ins(Γ_2) ∪ A_2, and L′_1 ⊂ A_1 is disjoint from A_2, so L′_1 ⊂ ins(Γ_2). The set Ψ_1(Γ_1 × (−μ,0]) is
connected, contains L′_1 and Γ_1, and lies in A_1, hence misses Γ_2 ⊂ A_2; so it lies in ins(Γ_2): Γ_1 ⊂ ins(Γ_2).
Symmetrically Γ_2 ⊂ ins(Γ_1). But Γ_1 ⊂ ins(Γ_2) implies ins(Γ_1) ⊂ ins(Γ_2) (the set ext(Γ_2) ∪ Γ_2 is connected,
unbounded and misses Γ_1, so it lies in ext(Γ_1)), whence Γ_2 ⊂ ins(Γ_1) ⊂ ins(Γ_2), contradicting Γ_2 ∩ ins(Γ_2) = ∅.
(+)-type: the same with γ^− := γ_{−s_+}, L′ := Ψ(Γ × (μ′,μ)), {F_1 + G > 0}, and the family γ_s, s ∈ [−s_+, 0]. ∎

**Measurability [proved].** N^<_ℓ(R;u_ζ) is Borel on Ω_0 ∖ E^ℓ_sing: if ℓ is regular for u_0 and N^<_ℓ(R;u_0) ≥ k, let Γ_1,…,Γ_k
⊂ D(R) be the outer curves of k pits (Lemma T), choose ν, r_0 > 0 with |∇u_0| > ν on the r_0-neighbourhood of ∪Γ_j and
μ := ν·min(r_0, ½d(∪Γ_j, ∂D(R))); if sup_{D̄(R)}|u − u_0| < μ then Lemma 2^−(ii) with F_1 = u_0 − ℓ, G = u − u_0 gives k
distinct bounded components of {u < ℓ} with closure in conv(W_{Γ_j}) ⊂ D(R), so N^<_ℓ(R;u) ≥ k. (Every point of W_{Γ_j} is
within r_0 of Γ_j, so (a) holds, and (b) holds as W_{Γ_j} ⊂ D(R).) Hence {N^< ≥ k} ∩ (Ω_0 ∖ E^ℓ_sing) is the trace of the
preimage of an open subset of C(D̄(R)). The same argument with [Nodal] Lemma 2 (F_1 = u_0 − ℓ) and Lemma T shows that
N_ℓ(R;·) and N^>_ℓ(R;·) are Borel on Ω_0 ∖ E^ℓ_sing. N^<_ℓ(R;u) ≤ 0.18R² for every u ∈ 𝒮 (Lemma P3^−).

### 5.2 Counting lemmas
**Lemma G_ℓ [proved — audit pending; [Nodal] Lemma G with u − ℓ].** Let Z_grid^ℓ(R;u) be the number of points of
Z(u − ℓ) ∩ D(R) on the lines {x_1 = k}, {x_2 = k} (k ∈ ℤ, |k| < R), and
E^ℓ_grid(R) := {ζ ∈ Ω_0 : |u_ζ(k,0) − ℓ| ≤ e^{−2R} or |u_ζ(0,k) − ℓ| ≤ e^{−2R} for some |k| < R} ∪ {ζ : ∫_{D(526R)}u_ζ² > e^{2R}}.
Then Z_grid^ℓ(R;u_ζ) ≤ C_G R² (C_G = 3100) off E^ℓ_grid(R), and P(E^ℓ_grid(R)) ≤ e^{−R}, for R ≥ R_0(ℓ).
*Proof.* G(w) := u(k,w) − ℓ is entire, |G(0)| > e^{−2R}, and for |w| ≤ 2R, |G(w)| ≤ 2C_0e^{523R} + ℓ ≤ 3C_0e^{523R} (the bound
of [Nodal] for u, valid when R ≥ log(1 + ℓ)). Jensen: n(R) log 2 ≤ 525R + log(3C_0), so ≤ 760R zeros per line for R ≥ R_0;
sum over ≤ 4R + 2 lines. Probability: P(|F(k,0) − ℓ| ≤ e^{−2R}) ≤ e^{−2R} (Lemma P5_ℓ), and the Markov bound for the integral
is unchanged. ∎

**Lemma 3′_− [proved — audit pending].** For ζ ∈ Ω_0 ∖ (E^ℓ_sing ∪ E^ℓ_grid(R)), u = u_ζ, and finite P ⊂ ℝ², #P = m ≥ 1:
#{(−)-type Γ ⊂ D(R) of Z(u − ℓ) : d(Γ, P) < 2} ≤ C_7 m^{1/3}R^{4/3} (same C_7 as [Nodal]).
*Proof.* [Nodal] Lemma 3′ verbatim, with three substitutions: (Large) the count 2C_GR²/L of all components Γ ⊂ D(R) with
diam Γ ≥ L uses Lemma G_ℓ (each such Γ meets ≥ L/4 grid lines in ≥ 2 points each); (Small) for (−)-type Γ with diam Γ < L and
d(Γ,z) < 2, Ω(Γ) ⊂ ins(Γ) ⊂ conv(Γ) ⊂ D(z, L+2), so Lemma P3^− gives ≤ π(L+2)²/A_0 of them per z ∈ P; (m > R²/64) the
total number of (−)-type Γ ⊂ D(R) is N^<_ℓ(R;u) ≤ πR²/A_0 ≤ (4π/A_0)m^{1/3}R^{4/3}. ∎

**Lemma B_− [proved — audit pending].** For ζ ∈ Ω_0 ∖ (E^ℓ_sing ∪ E^ℓ_grid(R)): N^<_ℓ(R;u_ζ) − N^<_ℓ(R−1;u_ζ) ≤ C_B R^{3/2},
C_B = 2C_G + 4π/A_0.
*Proof.* By Lemma T the difference counts (−)-type Γ ⊂ D(R) with Γ ⊄ D(R−1). With L = √R: those with diam ≥ L are
≤ 2C_GR^{3/2} (Lemma G_ℓ); the others have Ω(Γ) ⊂ conv(Γ) ⊂ 𝒜 := {R − 1 − L < |x| < R}, |𝒜| ≤ 4πR^{3/2}, so by Lemma P3^−
there are ≤ 4πR^{3/2}/A_0 of them. ∎

**Lemma 4′** ([Nodal], verbatim): #{i ∈ I : max_{D_i}|h_a| ≥ α} ≤ 14M_2C_0²R‖a‖²/α².

### 5.3 The exceptional set E^ℓ_nd
E^ℓ_nd(α,δ) := {ζ ∈ Ω_0 : at least δR² cells D_i contain an α-critical point of u_ζ − ℓ}.

**Proposition 5′_ℓ [proved — audit pending; [Nodal] Prop. 5′ with u − ℓ].** With the absolute R_0, c_5, α_*(δ) ≥ cδ/log(e/δ)
of [Nodal]: P(E^ℓ_nd(α,δ)) ≤ 3exp(−c_5δ³R/log²(e/δ)) for R ≥ R_0, δ ∈ (0,½], 0 < α ≤ α_*(δ), uniformly in ℓ ∈ ℝ.
*Proof.* The proof of [Nodal] Prop. 5′ with the following changes only. Step 1 concerns H^{(1)}_u, H^{(2)}_u of u itself and
is unchanged (∇²(u − ℓ) = ∇²u). Step 2 is unchanged (it selects separated α-critical points of u − ℓ and discards those
with large local amplitude). Step 3 is unchanged (it concerns h = h_a). Step 4: Taylor's formula for u − ℓ on [x_j, y] gives
|u(y) − ℓ| ≤ α + αγ + Kγ²/2 and |∇u(y)| ≤ α + Kγ, so v := u + h satisfies |v − ℓ| ≤ A and |∇v| ≤ B on D̄(x_j,γ), with the
same A, B. Step 5: U := {ζ : |{x ∈ D(R_+ + 2) : |u_ζ(x) − ℓ| ≤ A, |∇u_ζ(x)| ≤ B}| ≥ c_2πδγ²R²/2}; Markov, Fubini, stationarity
and Lemma P5_ℓ give P(U) ≤ π(R+42)²·A·B²/(c_2πδγ²R²/2), exactly as before. ∎

### 5.4 Local Bezout for pits, and the multiplicity lemma
For u ∈ 𝒮 and z ∈ ℝ²: K^−_0(u;z) := #{(−)-type Γ of Z(u − ℓ) with d(Γ,z) < 2}, s^ℓ_A(u;z) := max{|u(x) − ℓ| : 2 ≤ |x − z| ≤ 3}.

**Lemma 7′_− [proved — audit pending].** With the absolute C_10, C_11 of [Nodal]: for ζ ∈ Ω_0 ∖ E^ℓ_sing, u = u_ζ, z ∈ ℝ²,
r ∈ [2,3] with m_r := max_{∂D(z,r)}|u − ℓ| > 0: K^−_0(u;z) ≤ C_10 + C_11 log((sup_{D(z,20)}|u| + ℓ)/m_r).
*Proof.* (i) (−)-type Γ ⊂ D(z,r): Ω(Γ) ⊂ conv(Γ) ⊂ D(z,r), disjoint, area ≥ A_0 (Lemma P3^−), and πr² ≤ 9π < 2A_0: at most 1.
(ii) Every other (−)-type Γ with d(Γ,z) < 2 meets D(z,2) ⊂ D(z,r) and is not inside D(z,r), so, being connected, it meets
∂D(z,r); distinct components give distinct points, so their number is ≤ Z_r := #(Z(u − ℓ) ∩ ∂D(z,r)).
(iii) G(e^{iφ}) := u(z + r(cos φ, sin φ)) − ℓ is holomorphic on ℂ ∖ {0}, its zeros on |w| = 1 are the points counted by Z_r,
max_{|w|=1}|G| = m_r, and on the annulus 𝒜 of Lemma J, |G| ≤ 2e^{16}sup_{D(z,20)}|u| + ℓ ≤ 2e^{16}(sup_{D(z,20)}|u| + ℓ)
(the computation of [Nodal] Lemma 7′(iii), Lemma P4 with ρ = 16). Lemma J: Z_r ≤ C_J log(2e^{16}(sup_{D(z,20)}|u| + ℓ)/m_r). ∎

**Lemma 8′_ℓ [proved — audit pending].** For m ≥ 1, z ∈ ℝ², η > 0: P(s^ℓ_A(F;z) ≤ η) ≤ C_m^{sb}η^m (same C_m^{sb} as [Nodal]).
*Proof.* With the m points x_j of [Nodal] Lemma 8′ and Σ = (J_0(|x_j − x_k|)) positive definite (proved there),
P(s^ℓ_A ≤ η) ≤ P(max_j|F(x_j) − ℓ| ≤ η) ≤ (2η)^m(2π)^{−m/2}(det Σ)^{−1/2}: the N(0,Σ) density is ≤ (2π)^{−m/2}(det Σ)^{−1/2}
everywhere, in particular on the cube of side 2η centred at (ℓ,…,ℓ). ∎

**Lemma 9′_ℓ [proved — audit pending; [Nodal] Lemma 9′ verbatim with s^ℓ_A].** With η_m(θ′) := ½(θ′/(36C_m^{sb}))^{1/m} and
E^ℓ_small(θ′) := {ζ : #{i ∈ I : s^ℓ_A(u_ζ;z_i) ≤ η_m(θ′)} ≥ θ′R²}: P(E^ℓ_small(θ′)) ≤ 2exp(−c′θ′η_m(θ′)²R), c′ = 1/(8·28·M_4C_0²).
(The proof uses only s^ℓ_A(u + h; z) ≤ s^ℓ_A(u;z) + max_{D̄(z,3)}|h|, (S_4), Lemma 8′_ℓ and (Lévy′).)

**Lemma 10′** ([Nodal], verbatim; it concerns sup|u|): with K_3(θ′) and B_big(u) := {i : sup_{D̄(z_i,20)}|u| ≥ C_0K_3(θ′)},
E_big(θ′) := {#B_big(u_ζ) ≥ θ′R²} has P(E_big(θ′)) ≤ exp(−c_{10}θ′R), R ≥ R_0.

**Proposition 11′_− [proved — audit pending].** Fix m ≥ 1, θ ∈ (0,½], R ≥ R_0(ℓ), and let
E^ℓ_ML(θ) := E^ℓ_small(θ³) ∪ E_big(θ³) ∪ E^ℓ_grid(R) ∪ E^ℓ_sing. Then P(E^ℓ_ML(θ)) ≤ 2exp(−c_mθ^{3+6/m}R) + exp(−c_{10}θ³R) + e^{−R},
and there is C^{ML}_{m,ℓ} (bounded for ℓ in compacts) such that for ζ ∉ E^ℓ_ML(θ), u = u_ζ, and every S ⊂ I with |S| ≤ θR²:
  #{(−)-type Γ ⊂ D(R) of Z(u − ℓ) : d(Γ, z_i) < 2 for some i ∈ S} ≤ C^{ML}_{m,ℓ} θ log(e/θ) R².
*Proof.* The probability bound is that of [Nodal] Prop. 11′ (Lemmas 9′_ℓ, 10′, G_ℓ, P5_ℓ). Bad := {i : s^ℓ_A(u;z_i) ≤ η_m(θ³)}
∪ B_big(u) has |Bad| < 2θ³R². For i ∈ S ∖ Bad pick r ∈ [2,3] with max_{∂D(z_i,r)}|u − ℓ| = s^ℓ_A(u;z_i) > η_m(θ³) (the maximum
over the closed annulus is attained on some circle); as sup_{D(z_i,20)}|u| < C_0K_3(θ³), Lemma 7′_− gives
K^−_0(u;z_i) ≤ C_10 + C_11 log((C_0K_3(θ³) + ℓ)/η_m(θ³)) =: k_0 ≤ C′_{m,ℓ} log(e/θ) (K_3(θ³) ≍ log^{1/2}(e/θ),
η_m(θ³) ≍_m θ^{3/m}). For S ∩ Bad ≠ ∅, Lemma 3′_− with P = {z_i : i ∈ S ∩ Bad} gives ≤ C_7(2θ³R²)^{1/3}R^{4/3} ≤ 1.26C_7θR².
Total ≤ (k_0 + 1.26C_7)θR². ∎

### 5.5 The concentration theorem
**Theorem A(a) [proved — audit pending].** For every ℓ ≥ 0 and integer m ≥ 3 there are c_{m,ℓ} > 0, C′_{m,ℓ} < ∞ (bounded
away from 0 and ∞ for ℓ in compacts) such that for all R ≥ 1 and ε ∈ (0,1), with m^<_R a median of N^<_ℓ(R),
  P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C′_{m,ℓ} exp(−c_{m,ℓ} ε^{3+6/m} R / log⁵(e/ε)).
*Proof.* [Nodal] Theorem C′ with N replaced by N^< = N^<_ℓ, Z(f) by Z(f − ℓ), and the lemmas of §5.1–§5.4. In detail: let
R ≥ R_0 and ε ≥ ε_R := 4C_BR^{−1/2}. Put θ := ε/(A log(e/ε)) with A = A(m,ℓ) so large that C^{ML}_{m,ℓ}θ log(e/θ) ≤ ε/4;
δ := θ/2; α := α_*(δ); ρ² := θRα²/(28M_2C_0²); E := E^ℓ_nd(α,δ) ∪ E^ℓ_ML(θ).
*Stability claim: if ζ ∈ Ω_0 ∖ E and ‖a‖ ≤ ρ then N^<(R; u_ζ + h_a) ≥ N^<(R; u_ζ) − εR²/2.* Let f := u_ζ, g := h_a,
B_f := {i : D_i contains an α-critical point of f − ℓ} (|B_f| < δR² = θR²/2), B_g := {i : max_{D_i}|g| ≥ α} (|B_g| ≤ θR²/2 by
Lemma 4′), B := B_f ∪ B_g. Let Γ ⊂ D(R − 1) be a (−)-type component of Z(f − ℓ) with d(Γ, z_i) ≥ 2 for all i ∈ B, and
W_Γ := {d(·,Γ) < 1} ⊂ D(R). Each x ∈ W_Γ lies in some D_i with d(z_i, Γ) < 2, so i ∉ B: x is not α-critical for f − ℓ and
|g(x)| ≤ max_{D_i}|g| < α; finitely many cells cover the compact closure of W_Γ, so sup_{W_Γ}|g| < α. Thus Γ ∈ 𝒮 for
[Nodal] Lemma 2 with F_1 := f − ℓ, G := g, μ = ν = α (W_Γ = {d < μ/ν}). Lemma 2^−(ii) maps these Γ injectively to bounded
components of {f + g < ℓ} with closure in conv(W_Γ) ⊂ D(R), i.e. to pits of f + g counted by N^<(R; f + g). By Lemma T for
f (ℓ is regular for f as ζ ∉ E^ℓ_sing), Lemma B_− and Prop. 11′_− (S = B, |B| ≤ θR²):
N^<(R; f+g) ≥ N^<(R−1; f) − #{(−)-type Γ ⊂ D(R) : d(Γ, z_i) < 2 for some i ∈ B} ≥ N^<(R;f) − C_BR^{3/2} − εR²/4 ≥ N^<(R;f) − εR²/2.
*Concentration (with the nodal audit's fix M1).* F_+ := {ζ ∈ Ω_0 ∖ E^ℓ_sing : N^<(R;u_ζ) > m^<_R + εR²} and
F_− := {ζ ∈ Ω_0 ∖ E^ℓ_sing : N^<(R;u_ζ) < m^<_R − εR²} are Borel (§5.1). By the claim, (F_+ ∖ E) + ρB ⊂ U_+ :=
{ζ ∈ Ω_0 ∖ E^ℓ_sing : N^<(R;u_ζ) > m^<_R} ∪ E^ℓ_sing, a Borel set of probability ≤ ½; (Lévy′) gives P(F_+ ∖ E) ≤ 2e^{−ρ²/8}.
If ζ ∈ F_−, ‖a‖ ≤ ρ and ζ + a ∉ E, the claim at ζ + a with shift −a gives N^<(R;u_{ζ+a}) ≤ N^<(R;u_ζ) + εR²/2 < m^<_R; so
F_− + ρB ⊂ {ζ ∈ Ω_0 ∖ E^ℓ_sing : N^< < m^<_R} ∪ E. If P(E) ≤ ¼ this set has probability ≤ ¾ and P(F_−) ≤ 2e^{−ρ²/8}; if
P(E) > ¼ the bound below is trivial. So P(|N^< − m^<_R| > εR²) ≤ 4e^{−ρ²/8} + 4P(E).
*Exponents* (as in [Nodal]): θ ≍ ε/log(e/ε), α ≍ θ/log(e/θ), ρ² ≍ θ³R/log²(e/θ) ≳ ε³R/log⁵(e/ε); P(E^ℓ_nd) ≤ 3exp(−cε³R/log⁵(e/ε));
P(E^ℓ_ML(θ)) ≤ 4exp(−cε^{3+6/m}R/log^{3+6/m}(e/ε)) (3 + 6/m ≤ 5). *Remaining ranges* (ε < ε_R or R < R_0(ℓ)): the bound is
≥ 1 once C′_{m,ℓ} ≥ exp(c_{m,ℓ}((4C_B)³ + R_0(ℓ))). ∎

### 5.6 The variance
**Theorem A(b) (Corollary V_−) [proved — audit pending, given Theorem A(a)].** For every ℓ ≥ 0 and γ > 0 there is C_{γ,ℓ} with
Var N^<_ℓ(R) ≤ E(N^<_ℓ(R) − m^<_R)² ≤ C_{γ,ℓ} R^{10/3+γ} for all R ≥ 1.
*Proof.* [Nodal] Corollary V verbatim: its only use of the nodal level is the a.s. cap N ≤ R²/j_{0,1}² ≤ 0.18R², which holds
for N^<_ℓ (Lemma P3^−, for every u ∈ 𝒮). So m^<_R ∈ [0, 0.18R²], |N^< − m^<_R| ≤ 0.18R², E(N^< − m^<_R)² =
R⁴∫_0^{0.18}2εP(|N^< − m^<_R| > εR²)dε, and the split at ε_0 = KR^{−1/p}(log R)^{6/p}, p = 3 + 6/m, gives
≤ K²R^{4−2/p}(log R)^{12/p} + C′_{m,ℓ}, with 4 − 2/p = 10/3 + 4/(3m+6). ∎

### 5.7 Remarks on Theorem A
**A.1 (uniformity; the level ℓ = 0) [proved — same proof].** ℓ enters only through R_0(ℓ) (Lemma G_ℓ) and log(C_0K_3 + ℓ)
(Prop. 11′_−), so the constants are uniform for ℓ in compact subsets of [0,∞). At ℓ = 0 Theorem A is the statement for the
number of negative nodal domains, which the nodal proof also gives.
**A.2 (convex windows, boxes, rectangles) [proved — same proof; changes listed].** Let D be a bounded convex open set with
D(0, r_D) ⊂ D ⊂ D(0, 1/r_D), and count pits with closure in RD. Changes: (1) Lemma 2^−(ii) puts closure(V′_Γ) in conv(W_Γ), so
it suffices that W_Γ ⊂ RD; since (R − t)D + D(0, t r_D) ⊂ RD (convexity), the stability claim compares N^<((R − 1/r_D)D; f) with
N^<(RD; f + g); (2) Lemma G_ℓ: count grid points in RD ⊂ D(R/r_D), using the lines |k| < R/r_D and the Jensen disc of radius
2R/r_D (constants depend on r_D); (3) Lemma B_−: the layer RD ∖ (R − (1 + L)/r_D)D has area ≤ C_D R L; (4) use a 1-net of
the 40-neighbourhood of RD; (5) N^< ≤ |RD|/A_0. For BMM's boxes Λ_R = [−R/2,R/2]² (components "contained in Λ_R", i.e. in its
interior) and BMM22's rectangles RD this is the count of Theorem A. Lemma T and Lemma P3^− need only convexity.
**A.3 (Corollary A′) [proved — audit pending, given A.2 and BMM22].** For ℓ < 0, N_ES(RD, ℓ) (components of {F ≥ ℓ} contained
in RD) equals a.s. the number of bounded components of {F > ℓ} with closure in RD (ℓ is a.s. a regular value, so the
components of {F ≥ ℓ} are the closures of those of {F > ℓ}, and "contained in RD, not meeting ∂(RD)" = closure in the open
set RD), i.e. the number of pits of −F at level −ℓ > 0. As −F is an RPW, Theorem A (A.2) gives Var N_ES(RD, ℓ) ≤ C_γR^{10/3+γ};
BMM22 (label c:Variance RPW) gives ≥ cR³ for every ℓ < 0.

## 6. The variance at every level: Theorem C (via the Euler characteristic)

**Theorem C [proved — audit pending].** For every ℓ ∈ ℝ and γ > 0 there is C_{γ,ℓ} such that for all R ≥ 1
  Var N_ℓ(R) + Var N^>_ℓ(R) + Var N^<_ℓ(R) ≤ C_{γ,ℓ} R^{10/3+γ}.
In particular (b) of the task holds for the level count N_ℓ at every ℓ ≠ 0, and the excursion count N_ES(·,ℓ) = N^>_ℓ
satisfies the same bound at every level (discs; boxes in Remark C.2). This improves R^{7/2} (BMM25) at all levels.

*Idea.* Topology gives N^> − N^< = χ(E_R) − P_R, where E_R := {F ≥ ℓ} ∩ D̄(R) and P_R counts the components of E_R that meet
∂D(R) (Lemma E). Morse theory writes χ(E_R) as a signed count of critical points (Lemma MF); a Kac–Rice second-moment
computation shows that this signed count has variance O(R³) (Lemma K: the term linear in the covariance contributes only
O(R²), because the spectral measure lives on the circle |λ| = 1, where the Fourier transform of 1_{D(R)} is 2πRJ_1(R) = O(R^{1/2})).
The boundary terms are O(R) in L² (Lemma ∂). So N^> and N_ℓ inherit the variance bound of the easy side (Theorem A(b)).

### 6.1 The topological identity
For u ∈ 𝒮 let E_R(u) := {x ∈ D̄(R) : u(x) ≥ ℓ} and P_R(u) := number of components of E_R(u) meeting ∂D(R). For a compact
set Q ⊂ ℝ², a *hole* of Q is a bounded component of ℝ² ∖ Q, and h(Q) := number of holes. ∂_τ denotes the derivative along
∂D(R) (unit speed).

**Lemma E [proved — audit pending].** Let u ∈ 𝒮, ℓ a regular value of u, and assume no y ∈ ∂D(R) has u(y) = ℓ and
∂_τu(y) = 0. Then E_R(u) is a compact planar region bounded by finitely many piecewise smooth Jordan curves (a finite CW
complex), and
  N^>_ℓ(R;u) − N^<_ℓ(R;u) = χ(E_R(u)) − P_R(u).
*Proof.* (0) Regularity. Finitely many components of Z(u − ℓ) meet D̄(R) (P5_ℓ), each a smooth curve meeting ∂D(R)
transversally, hence in finitely many points (compactness and transversality). So ∂E_R consists of finitely many smooth arcs
meeting at finitely many corners, E_R is a finite CW complex with finitely many components Q, each compact and connected,
and by Alexander duality (Hatcher, *Algebraic Topology*, Thm 3.44, in S² = ℝ² ∪ {∞}: H̃_0(S² ∖ Q) ≅ H̃¹(Q), H_2(Q) ≅ H̃_{−1}(S² ∖ Q)
= 0) rank H_1(Q) = (number of components of S² ∖ Q) − 1 = h(Q); so χ(Q) = 1 − h(Q).
(1) Components missing ∂D(R) are islands. Let Q be a component of E_R with Q ∩ ∂D(R) = ∅, and Q′ ⊃ Q the component of
{u ≥ ℓ} containing it. Each x ∈ Q lies in D(R) and has a small disc B with {u ≥ ℓ} ∩ B connected (a disc if u(x) > ℓ, a
closed half-disc if u(x) = ℓ, as ℓ is regular) and contained in E_R, hence in Q; so Q is relatively open in Q′, and closed,
so Q = Q′. For regular ℓ the components of {u ≥ ℓ} are exactly the closures Ū of the components U of {u > ℓ}: every point of
{u = ℓ} is a limit of points of {u > ℓ}; near such a point {u > ℓ} is a single open half-disc, so distinct U have disjoint
closures, and the same local picture shows that each Ū is relatively open in {u ≥ ℓ}. Hence Q = Ū for an island U with
Ū ⊂ D(R); conversely each such Ū is a component of E_R missing ∂D(R). So #{Q : Q ∩ ∂D(R) = ∅} = N^>_ℓ(R;u).
(2) Holes ↔ pits. *From pits to holes.* Let V be a pit (V̄ ⊂ D(R)) and Γ_0 := Ω^{−1}(V) its outer curve (Lemma T), so
Γ_0 ⊂ D(R) and the outer side of Γ_0 is a (+)-side. By the tubular neighbourhood theorem for the smooth compact curve Γ_0,
for small r the r-neighbourhood of Γ_0 minus Γ_0 is the union of a connected outer collar (in ext(Γ_0) ∩ D(R) ∩ {u > ℓ}) and a
connected inner collar {x ∈ ins(Γ_0) : d(x,Γ_0) < r} ⊂ V. Γ_0 with its outer collar lies in E_R, hence in one component Q(V).
As the inner collar lies in V ⊂ {u < ℓ}, K := Q(V) ∩ ins(Γ_0) is closed (its
points are at distance ≥ r from Γ_0), as is K′ := Q(V) ∖ K = Q(V) ∩ (Γ_0 ∪ ext(Γ_0)); Q(V) is connected and K′ ⊃ Γ_0 ≠ ∅, so
K = ∅. Thus H(V) := ins(Γ_0) is a connected open set disjoint from Q(V) with boundary Γ_0 ⊂ Q(V): it is a hole of Q(V).
*From holes to pits.* Let H be a hole of a component Q. (i) H ⊂ D(R): ℝ² ∖ D̄(R) is connected, unbounded and misses Q, so it
lies in the unbounded component of ℝ² ∖ Q; H is open. (ii) ∂H ⊂ Q ∩ D(R) ∩ {u = ℓ}: ∂H ⊂ Q since H is a component of the
complement of the closed set Q. If x ∈ ∂H, |x| < R and u(x) > ℓ, a disc around x lies in E_R, hence in Q, contradicting
x ∈ ∂H. If |x| = R: when u(x) > ℓ, B ∩ D̄(R) ⊂ Q for a small disc B, so H ∩ B = ∅, impossible; when u(x) = ℓ, by
transversality B ∩ {u < ℓ} is a connected set meeting ℝ² ∖ D̄(R), disjoint from Q, hence in the unbounded component, and
B ∩ D̄(R) ∩ {u ≥ ℓ} is connected, contains x and lies in Q; also B ∖ D̄(R) lies in the unbounded component; so again
H ∩ B = ∅. (iii) ∂H is a union of whole level curves Γ ⊂ D(R) (the set Γ ∩ ∂H is open and closed in Γ by the local
picture), and near y ∈ ∂H the (+)-side lies in Q (it is in E_R and touches y ∈ Q) while the (−)-side half-disc meets H, is
connected and misses Q, so it lies in H. (iv) Let x* maximize x_1 over the compact H̄ and Γ* ⊂ ∂H the level curve through
x*. Exactly as in the proof of Lemma T (with H in place of V): the points x* + te_1 (t > 0 small) are not in H̄, so they are
on the (+)-side, which therefore lies in ext(Γ*), so the (−)-side half-disc at x* lies in ins(Γ*), and H ⊂ ins(Γ*). Γ* is of
(−)-type; V_H := Ω(Γ*) is connected, lies in {u < ℓ}, misses Q and contains the (−)-side half-disc at x* ⊂ H, so V_H ⊂ H
and V̄_H ⊂ H̄ ⊂ D(R): V_H is a pit. Its outer curve is Γ* ⊂ Q, so Q(V_H) = Q and H(V_H) = ins(Γ*); both H and ins(Γ*) are
components of ℝ² ∖ Q and H ⊂ ins(Γ*), so H = H(V_H). Conversely, for H = H(V) = ins(Γ_0) the maximizer x* of x_1 over
H̄ = ins(Γ_0) ∪ Γ_0 lies on Γ_0, so Γ* = Γ_0 and V_H = V. So V ↦ H(V) is a bijection from pits onto holes of components
of E_R, and Σ_Q h(Q) = N^<_ℓ(R;u).
(3) χ(E_R) = Σ_Q(1 − h(Q)) = (N^> + P_R) − N^<. ∎

### 6.2 Genericity and the Morse formula
**Lemma MF [proved, from cited results].** Almost surely: (g1) no x ∈ ℝ² has ∇F(x) = 0 and F(x) = ℓ; (g2) every critical
point of F is non-degenerate; (g3) no y ∈ ∂D(R) has F(y) = ℓ and ∂_τF(y) = 0; (g4) every critical point of F|_{∂D(R)} is
non-degenerate; (g5) ∇F ≠ 0 on ∂D(R). Consequently a.s.
  χ(E_R(F)) = χ_int + χ_∂,  χ_int := Σ_{x∈D(R): ∇F(x)=0, F(x)>ℓ} sgn det ∇²F(x),
  χ_∂ := Σ_{y∈∂D(R): ∂_τF(y)=0, ∂_rF(y)>0, F(y)>ℓ} ε(y),  ε(y) = +1 (−1) if y is a local maximum (minimum) of F|_{∂D(R)}.
*Proof.* Azaïs–Wschebor Prop. 6.11 (a C¹ field from a d-dimensional parameter set to ℝ^{d′}, d′ > d, with bounded densities
a.s. misses a fixed value) gives (g1) for (∇F, F − ℓ): ℝ² → ℝ³, (g3) for s ↦ (F − ℓ, ∂_τF)(Re^{is/R}) and (g5) for
s ↦ ∇F(Re^{is/R}) (∇F(x) ~ N(0, ½I) is independent of F(x)); AW Prop. 6.12 (no degenerate zeros of a C² field ℝ^d → ℝ^d
with bounded densities) gives (g2) for ∇F and (g4) for s ↦ ∂_τF(Re^{is/R}). Under (g1)–(g5), F is a Morse function on the
Whitney stratified manifold D̄(R) (strata D(R) and ∂D(R)) in the sense of Adler–Taylor, *Random Fields and Geometry*
(2007), §9.3, and ℓ is not a critical value of either stratum; their Theorem 9.3.2 gives χ(D̄(R) ∩ F^{−1}[ℓ,∞)) as the sum,
over critical points t of F restricted to a stratum, with F(t) ≥ ℓ and ∇F(t) in the (outward) normal cone, of
(−1)^{ι(t)}, ι(t) = number of negative eigenvalues of −∇²(F|_stratum)(t). In the interior this is sgn det ∇²F; on the circle,
∇F(t) = ∂_rF(t)·n(t) and the condition is ∂_rF(t) > 0, with (−1)^ι = +1 at local maxima and −1 at local minima of F|_{∂D(R)}.
(Checks: F = x_1 on the unit disc and ℓ = ½ gives one boundary maximum, χ = 1; F = |x|² + δx_1, ℓ = ¼ gives +1 − 1 = 0, an
annulus.) ∎

### 6.3 The signed count has variance O(R³)
Write X(x) := (∂_1F, ∂_2F, ∂_{11}F, ∂_{12}F, ∂_{22}F)(x) = (g(x), H(x)) ∈ ℝ² × ℝ³; F = −tr H by the Helmholtz equation.
From J_0(r) = 1 − r²/4 + r⁴/64 − …: Σ_0 := Cov X(0) = ½I_2 ⊕ [[3/8, 0, 1/8], [0, 1/8, 0], [1/8, 0, 3/8]], det Σ_0 = 1/256 > 0.
For z ∈ ℝ², C(z) := Cov(X(0), X(z)) has entries C_{ab}(z) = ∫ P_{ab}(λ)e^{iz·λ}dσ(λ), P_{ab}(λ) = (−iλ)^{α_a}(iλ)^{α_b}
(X_a = ∂^{α_a}F, 1 ≤ |α_a| ≤ 2), so |C_{ab}(z)| ≤ C|z|^{−1/2} for |z| ≥ 1 (finite combinations of J_k(|z|)e^{ikθ}).
(∇F(0), ∇F(z)) is non-degenerate for z ≠ 0: if a·∇F(0) + b·∇F(z) = 0 a.s. then (a·λ) + (b·λ)e^{iz·λ} = 0 on S¹; on the open
set of λ with z·λ ∉ πℤ this forces a·λ = b·λ = 0, so a = b = 0.

**Lemma K [proved — audit pending, from the cited Kac–Rice formula and Muirhead's theorem].** Var χ_int ≤ C_ℓR³ for R ≥ 1.
(For squares [−N,N]² in place of D(R) this is in print, with the exact asymptotics: DST24's variance proposition, §2.5. The
proof below is an independent proof of the upper bound for discs.)
*Proof.* Let w(h) := sgn(det h)·1{−tr h > ℓ} for h ∈ ℝ³ (bounded by 1), so χ_int = Σ_{x∈D(R), ∇F(x)=0} w(H(x)) a.s. (g2);
N(B) := number of critical points of F in B. *Tools.* (T1) Muirhead's Theorem t:smb (§2.5; the RPW satisfies its
hypotheses): E N(D(0,r))² < ∞ for every r. (T2) The Rice formula with marks (Azaïs–Wschebor, *Level Sets and Extrema of
Random Processes and Fields*, Thm 6.4, the weighted version of their Thm 6.2; the same formula is Adler–Taylor, *Random Fields
and Geometry*, Thm 11.2.1, which they use for critical points of given index above a level): if Z: U → ℝ^d (U ⊂ ℝ^d open) is
a Gaussian field with C¹ paths, Z(t) has a non-degenerate law for every t ∈ U, and a.s. Z has no zero t with det ∇Z(t) = 0,
then for Borel B with B̄ ⊂ U compact and bounded continuous marks g of the jet (Z, ∇Z) at t,
E Σ_{t∈B: Z(t)=0} g(t) = ∫_B E[|det ∇Z(t)| g(t) | Z(t) = 0] p_{Z(t)}(0) dt (both sides possibly +∞). Approximating from below
by continuous functions (monotone convergence on both sides) it holds for g = 1_O(jet), O open. We use the marks
O_± := {±det h > 0, −tr h > ℓ}; a.s. no critical point has det H = 0 (g2), so signed sums are differences of two such counts,
each with finite expectation by (T1).
*Decomposition.* E χ_int² = E Σ_x w² + E Σ_{x≠y, |x−y|<L_0} w(H(x))w(H(y)) + E Σ_{|x−y|≥L_0} w(H(x))w(H(y)) (sums over
critical points in D(R)). The first term is ≤ E N(D(R)) ≤ CR². The second is at most the expected number of ordered pairs
of distinct critical points at distance < L_0; each such pair with x ∈ D_i has y ∈ D(z_i, L_0 + 1), so it is
≤ Σ_{i∈I} E N(D(z_i, L_0 + 1))² ≤ 9R²C_{L_0} with C_{L_0} := E N(D(0, L_0 + 1))² < ∞ (stationarity, (T1)).
*First moment.* (T2) with Z = ∇F on D(R) (∇F(x) ~ N(0, ½I) is independent of H(x), density 1/π at 0) gives
Eχ_int = πR²K_1, K_1 := π^{−1}E[det H(0)·1{F(0) > ℓ}].
*Far pairs.* Let c_0 := λ_min(Σ_0)/2 and choose L_0 ≥ 1 with ‖C(z)‖ ≤ c_0 for |z| ≥ L_0 (operator norm). For 5×5 matrices C with
‖C‖ ≤ c_0, Σ(C) := [[Σ_0, C], [C^T, Σ_0]] ≥ c_0 I; with φ_Σ the centred Gaussian density on ℝ^{10} put
  Φ(C) := ∫_{ℝ³×ℝ³} det(h) det(h′) 1{−tr h > ℓ} 1{−tr h′ > ℓ} φ_{Σ(C)}(0, h, 0, h′) dh dh′.
Apply (T2) in dimension 4 to Z(x,y) := (∇F(x), ∇F(y)) on U := {(x,y) ∈ ℝ⁴ : x ≠ y} (non-degenerate law, shown before Lemma K), with
B := {(x,y) ∈ D(R)² : |x − y| ≥ L_0} and marks of (H(x), H(y)): ∇Z is block diagonal with det ∇Z(x,y) = det H(x) det H(y)
(≠ 0 at zeros, by (g2)), and the zeros of Z in B are the ordered pairs of critical points in D(R) at distance ≥ L_0. On B the
covariance of (X(x), X(y)) is Σ(C(y − x)) ≥ c_0I, so
  E Σ_{|x−y|≥L_0} w(H(x))w(H(y)) = ∫∫_{|x−y|≥L_0} Φ(C(y − x)) dxdy,
the conditional expectation times the density being the integral of the 10-dimensional density of (X(x), X(y)) at
(0, h, 0, h′). Also Φ(0) = K_1² (independence of X(x), X(y) when C = 0 and of ∇F(x), H(x)).
*Expansion.* Φ is C² on the convex set {‖C‖ ≤ c_0} with ‖D²Φ‖ ≤ C_Φ: the C-derivatives of φ_{Σ(C)}(v) up to order 2 are bounded
by C(1 + |v|)⁴e^{−|v|²/(2Λ)}, Λ := λ_max(Σ_0) + c_0, uniformly on this set (Σ(C)^{−1} ≤ c_0^{−1}), which is integrable against
|det h det h′|; differentiate under the integral. So for |z| ≥ L_0, |Φ(C(z)) − K_1² − DΦ(0)[C(z)]| ≤ C_Φ‖C(z)‖² ≤ C|z|^{−1},
and ∫∫_{D(R)²}|y − x|^{−1}dxdy ≤ πR²∫_{|z|≤2R}|z|^{−1}dz = 4π²R³.
*The linear term is small.* DΦ(0)[C] = Σ_{a,b} φ_{ab}C_{ab} with constants φ_{ab}. By Fubini,
  ∫∫_{D(R)²} C_{ab}(y − x) dxdy = ∫_{S¹} P_{ab}(λ) |1̂_R(λ)|² dσ(λ),  1̂_R(λ) := ∫_{D(R)} e^{iy·λ}dy = 2πR J_1(R) for |λ| = 1,
so |∫∫_{D(R)²} DΦ(0)[C(y − x)]dxdy| ≤ C R² J_1(R)² ≤ C′R (|P_{ab}| ≤ 1 on S¹; |J_1(R)| ≤ CR^{−1/2}, Watson §7.21), while the
part with |x − y| < L_0 is ≤ C L_0²R² (|C_{ab}| ≤ 1).
*Collecting.* Var χ_int = Eχ_int² − (πR²K_1)² and (πR²K_1)² = ∫∫_{D(R)²}K_1², so
Var χ_int ≤ CR² + 9C_{L_0}R² + |∫∫_{|x−y|≥L_0}(Φ(C(y − x)) − K_1²)| + π²L_0²R²K_1² ≤ C(R² + R³ + R + L_0²R²) ≤ C_ℓR³ for
R ≥ R_0 (|I| ≤ 9R²); for 1 ≤ R < R_0, Var χ_int ≤ E N(D(R_0))² < ∞. ∎

### 6.4 Boundary terms
**Lemma ∂ [proved — audit pending].** For R ≥ R_0: E[χ_∂²] + E[P_R²] ≤ C_ℓR².
*Proof.* |χ_∂| ≤ N_1 := #{y ∈ ∂D(R) : ∂_τF(y) = 0}. The set ∂D(R) ∩ {F ≥ ℓ} is the whole circle, empty, or a union of
closed arcs whose endpoints are the N_2 := #(Z(F − ℓ) ∩ ∂D(R)) crossing points; each arc is connected and lies in E_R, and every
component counted by P_R contains one, so P_R ≤ max(1, N_2). Cover ∂D(R) by k := ⌈2πR⌉ arcs A_j = {Re^{i(θ_j + s/R)} : |s| ≤ ½},
y_j := Re^{iθ_j}. g_j(w) := F(R cos(θ_j + w/R), R sin(θ_j + w/R)) is entire in w ∈ ℂ, and for |w| ≤ 3 the complex point is
x + iy with |y| = R sinh(|Im w|/R) ≤ 3.3 and |x − y_j| ≤ 4 (R ≥ R_0), so by Lemma P4 (ρ = 870 ≥ 96e·3.3)
|g_j| ≤ 2e^{870}M_j on {|w| ≤ 3}, M_j := sup_{D(y_j,874)}|F|. Jensen's formula on {|w| ≤ 2} counts the zeros in {|w| ≤ 1} ⊃ [−½,½]:
#(Z(F − ℓ) ∩ A_j) ≤ log₂((2e^{870}M_j + |ℓ|)/|F(y_j) − ℓ|), and, as ∂_τF along A_j is g_j′ with max_{|w|=2}|g_j′| ≤ max_{|w|≤3}|g_j|
(Cauchy), #{∂_τF = 0 on A_j} ≤ log₂(2e^{870}M_j/|∂_τF(y_j)|). By rotation invariance all k terms have the same law, with
E log²(2e^{870}M_j + |ℓ| + 1) ≤ C (EM_j ≤ C_0(π·875²)^{1/2} by Lemma P1) and E log²|F(y_j) − ℓ| + E log²|∂_τF(y_j)| < ∞ (Gaussian
variables with bounded densities). By Minkowski, ‖N_1‖_2 + ‖N_2‖_2 ≤ k·C, so E N_1² + E N_2² ≤ C k² ≤ C′R². ∎

### 6.5 Proof of Theorem C
A.s. (P5_ℓ, Lemma MF) ℓ is regular and (g3) holds, so Lemmas T, E and MF give
  N^>_ℓ = N^<_ℓ + χ_int + χ_∂ − P_R,  N_ℓ = 2N^<_ℓ + χ_int + χ_∂ − P_R.
For ℓ ≥ 0, Var N^<_ℓ(R) ≤ C_γR^{10/3+γ} (Theorem A(b)), Var χ_int ≤ CR³ (Lemma K), Eχ_∂² + EP_R² ≤ CR² (Lemma ∂), and
Var(Σ_{j≤4} Y_j) ≤ 4Σ_j Var Y_j. For ℓ < 0, N^>_ℓ(R;F) = N^<_{−ℓ}(R;−F) and −F is an RPW, so Theorem A(b) bounds Var N^>_ℓ, and
the identity N^<_ℓ = N^>_ℓ − χ_int − χ_∂ + P_R gives the rest. For R < R_0 all variances are bounded (E N_ℓ(R)² ≤
2(0.18R²)² + 2E N(D(R))² < ∞ by Lemma I and Muirhead). ∎

### 6.6 What (a) for N_ℓ needs: Proposition R
Theorem C is a second-moment statement: χ_int is a signed count of critical points, and we have no concentration at speed R
for it. The identity of §6.5 shows that this is exactly what is missing for (a).

**Lemma ∂′ (tails of the boundary terms) [proved — audit pending].** For R ≥ R_0 and ε ∈ (0,1) with εR² ≥ 2:
P(|χ_∂| + P_R > εR²) ≤ C_ℓR·2^{−εR/60}.
*Proof.* With the notation of the proof of Lemma ∂, |χ_∂| + P_R ≤ N_1 + max(1, N_2) ≤ 1 + Σ_{j≤k}(X_j + Y_j), where
X_j := log₂((2e^{870}M_j + |ℓ|)/|F(y_j) − ℓ|) and Y_j := log₂(2e^{870}M_j/|∂_τF(y_j)|) are ≥ 0 (by the maximum principle the
maximum over |w| = 2 dominates the value at 0). If the left side exceeds εR² ≥ 2, one of the 2k ≤ 14R terms exceeds
εR²/(28R) ≥ εR/30 =: s. Now X_j > s forces 2e^{870}M_j + |ℓ| > 2^{s/2} or |F(y_j) − ℓ| < 2^{−s/2}; by Markov and
EM_j ≤ C_0(π·875²)^{1/2} the first has probability ≤ C2^{−s/2} (for 2^{s/2} ≥ 2|ℓ|; otherwise the bound is trivial after
enlarging C), and the second ≤ 2^{−s/2} (F(y_j) ~ N(0,1)); likewise for Y_j (∂_τF(y_j) ~ N(0,½), density ≤ π^{−1/2}).
A union bound over the 2k terms gives the claim. ∎

**Proposition R (reduction of (a) to the Euler characteristic) [proved — audit pending].** Fix ℓ ≥ 0 and p > 3. The
following are equivalent (constants may change from one to the other):
 (i) P(|N_ℓ(R) − m_R| > εR²) ≤ C exp(−cε^pR) for all R ≥ 1, ε ∈ (0,1) (m_R a median of N_ℓ(R));
 (ii) P(|χ_int(R) − m′_R| > εR²) ≤ C exp(−cε^pR) for all R ≥ 1, ε ∈ (0,1) (m′_R a median of χ_int(R)).
The same holds with N^>_ℓ(R) in place of N_ℓ(R) in (i). For ℓ < 0 apply this to −F (then χ_int becomes the signed count of
critical points of F with F(x) < ℓ, as det ∇²(−F) = det ∇²F).
*Proof.* A.s. N_ℓ = 2N^<_ℓ + χ_int + B_R and N^>_ℓ = N^<_ℓ + χ_int + B_R, with B_R := χ_∂ − P_R (§6.5). Choose m ≥ 3 with
3 + 6/m < p; as ε^{p−3−6/m}log⁵(e/ε) is bounded on (0,1), Theorem A(a) gives P(|N^<_ℓ − m^<_R| > εR²) ≤ C exp(−cε^pR). For
B_R, Lemma ∂′ gives P(|B_R| > εR²) ≤ C exp(−cε^pR): if εR ≥ 167 log R then CR·2^{−εR/60} ≤ Ce^{−εR/180} ≤ Ce^{−ε^pR/180};
if εR < 167 log R or εR² < 2 then ε^pR ≤ ε³R ≤ C′ and the bound is trivial for large C. Now if (ii) holds, put
a := 2m^<_R + m′_R; as N_ℓ − a = 2(N^<_ℓ − m^<_R) + (χ_int − m′_R) + B_R, P(|N_ℓ − a| > 4εR²) ≤ δ(ε) := C″exp(−c″ε^pR).
If δ(ε) < ½ then |m_R − a| ≤ 4εR² (if, say, m_R > a + 4εR², then P(|N_ℓ − a| > 4εR²) ≥ P(N_ℓ ≥ m_R) ≥ ½), so
P(|N_ℓ − m_R| > 8εR²) ≤ δ(ε); if δ(ε) ≥ ½ the claimed bound is trivial after doubling C″. Replacing ε by ε/8 gives (i). The converse is the same argument applied to χ_int = N_ℓ − 2N^<_ℓ − B_R; and N^>_ℓ is
handled identically. ∎

So the smallest missing statement for (a) is **Lemma χ**: (ii) with p = 3 + γ for every γ > 0. Lemma M_ℓ (§7.2) is a
sufficient condition (it gives (i) via Theorem B). Lemma χ is no easier than (a) for N_ℓ (they are equivalent), but it is
a statement about critical points only, with no topology: concentration at speed R of #maxima − #saddles + #minima of F
above ℓ in D(R).

**Remarks.** C.2 *Boxes* [proved — same proof; changes listed]. For BMM's boxes Λ_R (and rectangles RD): Lemma T, Lemma E (with
transversality at the four sides and no level crossing at the corners), Lemma MF with the strata (interior, four open sides,
four corners; AT Thm 9.3.2 covers corners, which contribute at most 4 in absolute value), Lemma K with 1̂_{Λ_R}(λ) =
∏_j 2 sin(Rλ_j/2)/λ_j, for which ∫_{S¹}|1̂_{Λ_R}|²dσ ≤ CR (|1̂_{Λ_R}(λ)| ≤ C R²·min(1, (R|λ_1|)^{−1})·min(1, (R|λ_2|)^{−1})
on the circle, where one coordinate has modulus ≥ 1/√2, and the measure of {λ ∈ S¹ : |λ_1| ≤ 1/R or |λ_2| ≤ 1/R} is O(1/R);
for the square boxes Λ_R the bound Var χ_int ≤ CR³ is also DST24's variance proposition, §2.5, and can be cited instead of
re-proved), and Lemma ∂ on the four sides (straight
segments; same Jensen argument). With Theorem A for boxes (Remark A.2) this gives Var N_⋆(Λ_R) ≤ C_γR^{10/3+γ} for BMM's
N_ES and N_LS at every level. C.3 *Numerology.* The R³ in Lemma K is the second-chaos term; BMM22's lower bound Var ≥ cR³ at
ℓ ≠ 0 is consistent with it. The exponent 10/3 in Theorem C comes only from the pits (Theorem A(b)), i.e. from the limit of
the Lévy–Faber–Krahn method; any improvement of Theorem A(b) towards R³ would transfer to N_ℓ through §6.5.

## 7. Concentration for the level-set count N_ℓ (ℓ > 0; ℓ < 0 by F ↦ −F) [two-sided: conditional; lower tail: proved, §7.5]

### 7.1 What transfers [proved — audit pending]
**Proposition S (stability modulo islands near bad cells).** Let ℓ > 0, R ≥ R_0, and θ, δ, α, ρ, B_f, B_g, B be as in the proof
of Theorem A(a) (B_f now = cells containing an α-critical point of f − ℓ). If ζ ∈ Ω_0 ∖ (E^ℓ_sing ∪ E^ℓ_nd(α,δ)), f = u_ζ,
g = h_a, ‖a‖ ≤ ρ, then
  N_ℓ(R; f+g) ≥ N_ℓ(R−1; f) − #{Γ ⊂ D(R−1) component of Z(f − ℓ) : d(Γ, z_i) < 2 for some i ∈ B},
  N^>_ℓ(R; f+g) ≥ N^>_ℓ(R−1; f) − #{(+)-type Γ ⊂ D(R−1) : d(Γ, z_i) < 2 for some i ∈ B}.
*Proof.* As in Theorem A(a), every Γ ⊂ D(R−1) with d(Γ, z_B) ≥ 2 is in 𝒮 for F_1 = f − ℓ, G = g, μ = ν = α. [Nodal] Lemma 2
gives distinct components C_Γ ⊂ W_Γ ⊂ D(R) of Z(f + g − ℓ) (first line); Lemma 2^+(ii) gives distinct islands of f + g with
closure in D(R) (second line); Lemma T for f converts the counts of curves into N_ℓ, N^>_ℓ. ∎

So, with Theorem A for the pits, the loss in N_ℓ is controlled by the pits near B (Prop. 11′_−) plus exactly two island
counts: (L1) (+)-type curves near the ≤ θR² cells of B; (L2) small (+)-type curves in the boundary layer D(R) ∖ D(R−1)
(the large ones are counted by Lemma G_ℓ). By Proposition O neither can be bounded cell by cell from bounds on (sup|u|, s^ℓ_A).

### 7.2 The missing lemma and the conditional theorem
**Lemma M_ℓ (anti-clustering of islands; missing) [open — conditional input].** Fix ℓ > 0. There are q ∈ [1,∞) and
C_M, c_M > 0 such that for R ≥ R_0 and θ ∈ (0,36] there is an event E_M(θ) with P(E_M(θ)) ≤ C_M exp(−c_Mθ^qR) such that for
ζ ∈ Ω_0 ∖ E_M(θ), u = u_ζ: for every S ⊂ I and radii r_i ∈ [1,R] (i ∈ S) with Σ_{i∈S} r_i² ≤ θR², the number of bounded
components of {u > ℓ} contained in ∪_{i∈S} D(z_i, r_i) is at most C_M θ log^{C_M}(e + 1/θ) R².
(Since every island contains a local maximum above ℓ (Lemma I), Lemma M_ℓ follows from the same statement for local maxima
with value > ℓ. An earlier draft also needed a (2+δ)-th moment of the number of critical points for the cap in (b); Theorem C
removes that need.)

**Theorem B [conditional on Lemma M_ℓ].** Fix ℓ ≠ 0 and suppose Lemma M_ℓ holds (for |ℓ|) with exponent q. Then for every
m ≥ 3 there are c, C > 0 with, for all R ≥ 1 and ε ∈ (0,1),
  P(|N_ℓ(R) − m_R| > εR²) ≤ C exp(−c ε^{p} R/log^{C}(e/ε)), p := max(3 + 6/m, q),
and the same for N^>_ℓ(R). With q ≤ 3 this is target (a) (every exponent 3 + γ). Target (b) needs no input: Theorem C.
*Proof (reduction).* Take ℓ > 0. Let θ := ε/(A log^{C_M+1}(e/ε)), δ, α, ρ as in Theorem A(a), θ_M := 25θ, and
E := E^ℓ_nd(α,δ) ∪ E^ℓ_ML(θ) ∪ E_M(θ_M). Assume ε ≥ ε′_R := C R^{−1/2} log^{C_M+1}R (so that θ ≥ 2.6R^{−1/2}). For ζ ∉ E,
bound the losses in Proposition S, with S := B (|B| ≤ θR²) and u = f:
- pits near B: ≤ C^{ML}_{m,ℓ}θ log(e/θ)R² (Prop. 11′_−);
- (+)-type Γ near a good cell i ∈ B ∖ Bad (Bad as in Prop. 11′_−): those meeting ∂D(z_i,r) number ≤ Z_r ≤ k_0 (Lemma 7′_−
  (ii)–(iii), which do not use the type); those inside D(z_i,r) ⊂ D(z_i,3) bound islands contained in ∪_{i∈B} D(z_i,3), with
  Σ r_i² ≤ 9θR² ≤ θ_MR², so there are ≤ C_Mθ_M log^{C_M}(e + 1/θ_M)R² of them (Lemma M_ℓ);
- (+)-type Γ near Bad (|Bad| < 2θ³R², and θ ≤ 0.19 so 2θ³ ≤ 1/64): with L := (2θ³)^{−1/3} ∈ [4, 0.8/θ], those with
  diam ≥ L number ≤ 2C_GR²/L ≤ 2.6C_GθR²
  (Lemma G_ℓ); those with diam < L have Ω(Γ) ⊂ D(z_i, L+2), and Σ_{i∈Bad}(L+2)² ≤ 2θ³R²(2.8/θ)² ≤ 16θR² ≤ θ_MR², so Lemma M_ℓ
  applies;
- boundary layer: N_ℓ(R;f) − N_ℓ(R−1;f) ≤ C_BR^{3/2} + #{(+)-type Γ ⊂ D(R), Γ ⊄ D(R−1), diam Γ < √R}, as in Lemma B_−; the
  islands Ω(Γ) of the last set lie in 𝒜 = {R − 1 − √R < |x| < R}, which is covered by the discs D(z_i,2) with
  R − 2 − √R < |z_i| < R + 1 (the D_i cover D̄(R_+)); there are ≤ 16R^{3/2} such i, so Σ r_i² ≤ 64R^{3/2} ≤ 25θR² = θ_MR²
  and Lemma M_ℓ applies.
Choosing A large makes the total loss ≤ εR²/2 (all terms are ≤ Cθ log^{C_M+1}(e/θ)R² or C R^{3/2}). The concentration step
is then that of Theorem A(a) with N_ℓ (resp. N^>_ℓ) in place of N^<, the measurability of §5.1 and fix M1. The exponents:
ρ² ≳ ε³R/log^{C}(e/ε), P(E^ℓ_nd ∪ E^ℓ_ML) as before, P(E_M(θ_M)) ≤ C_M exp(−c ε^q R/log^{C}(e/ε)). For ε < ε′_R the bound is
trivial (ε^pR ≤ ε³R ≤ C log^C R·R^{−1/2} is bounded for p ≥ 3 after enlarging C). (A ≥ 6 ensures θ ≤ 0.19 and
θ_M ≤ 36; θ ≥ 2.6R^{−1/2} ensures L + 2 ≤ 2.8/θ ≤ R.) ∎

### 7.3 Evidence for Lemma M_ℓ
1. **[proved, from the cited theorem] Shallow islands are rare in L².** By Lemma I(i) the number N^>_{≤t}(R) of islands
   with height ≤ t is at most the number N_{R}[ℓ, ℓ+t] of critical points in D(R) with values in [ℓ, ℓ+t]. Muirhead's theorem
   (§2.5; the RPW satisfies its Conditions 1–2, as stated in that paper) gives E[N^>_{≤t}(R)²] ≤ c(R⁴t² + R²t). In particular
   E[N^>_{≤t}(R)] ≤ c(R²t + R t^{1/2}) and the shallow islands are a vanishing fraction as t → 0, in L². What Lemma M_ℓ adds is
   speed R in the exponent and uniformity over all unions of discs of total area θR².
2. **[heuristic] Where clusters come from.** In Proposition O a cluster of k islands in a unit disc sits on a curve along
   which u − ℓ and ∇u are both ≤ η ≈ (height) — a near-critical *curve*, not a near-critical point. For k islands in a disc one
   needs, roughly, ≳ k well-separated η-critical points of u − ℓ, and the probability that m prescribed separated points are
   η-critical is ≤ C_mη^{3m} (non-degeneracy of (F(x_j), ∇F(x_j))_{j≤m}, as in Lemma 8′); a union bound over a net of
   positions at scale η/K costs (K/η)^{2m}, leaving ≲ C_m K^{2m}η^m. So clusters of size k at height scale η should have
   probability ≲ η^{ck}. A deterministic "ridge-Jensen" lemma — local maxima above ℓ lie on ridges {∂_eu = 0, ∂_e²u ≤ −cℓ} for
   one of finitely many directions e, which are analytic curves, and Jensen's formula along a ridge bounds the islands on it
   by C log(M/η) unless the ridge carries an η-near-critical arc — would turn this into a Lévy-robust statement in the style of
   Lemma 9′. We did not complete it (junctions of ridges and the holomorphic implicit function bounds are the work).
3. **[numerical] Simulation** (`code_A/islands_sim.py`, §11): unit cells with ≥ 2 islands are rare, cells with clusters
   coincide with small near-criticality index, island heights have a linear small-height law (no excess of tiny islands), and
   the smallest pit area exceeds A_0.

### 7.4 Routes tried and rejected for the islands [failed]
- *Height truncation.* Islands of height ≥ t have area ≥ π min(1, 2t/K) (Lemma I(ii)), so the area counting works for them
  with A_0 replaced by ≍ t/K, at the price of a factor K/t in the multiplicity: θ ≍ εt/K, ρ² ≍ ε³t³R. Shallow islands are
  controlled only in L² (item 1 above: contribution R⁴t² to E(N − m)²). Optimizing R⁴t² + R⁴(t³R)^{−2/3} gives t = R^{−1/6} and
  R^{11/3} > R^{7/2}. Worse, the count above a height threshold is not stable (heights move by sup|g|), so thresholds must be
  compared, which reintroduces shallow islands. (Revisited in §7.5: a Lipschitz height weight removes the instability and
  gives two-sided speed-R concentration of the weighted count, hence the *lower* tail of N_ℓ — Theorem D. The upper tail
  still needs the shallow islands, i.e. Lemma U.)
- *Per-cell caps + union bound.* A tail P(≥ k islands in a cell) ≤ e^{−ck^β} gives, over R² cells, a cap ≍ R^{1/β} per cell
  only at probability e^{−cR}; then the bad cells (≍ θR²) contribute θR^{2+1/β}, forcing θ ≲ εR^{−1/β} and killing the speed R.
- *Morse-theoretic loss.* The loss under f ↦ f + g is at most the number of critical points of f with values within sup|g| of
  ℓ — useful only if g is small everywhere, but g = h_a is small only off B_g.
- *Lévy for critical-point counts.* Not Lipschitz along ℓ² (critical points can be created in clusters by tiny shifts, cf.
  Proposition O(iv)), so no Gaussian-isoperimetric control.
- *Moment theorems.* Gass–Stecconi exclude the RPW explicitly (§2.5); Muirhead gives only second moments.
- *Smoothed Euler characteristic (for Lemma χ).* Y_{s,t} := ∫_{D(R)} φ_t(F − ℓ) det_M ∇²F ψ_s(∇F) dx (φ_t a smoothed step,
  ψ_s an approximate identity on ℝ², det_M the determinant cut off smoothly where |∇²F| > M) is Lipschitz along ℓ² with
  constant C(M,s,t)R^{3/2} (by ‖h_a‖²_{L²(D(R))} ≤ CR‖a‖² of [Nodal] and Lemma P1), so (GC′) gives concentration at speed R
  for Y_{s,t}. But without the cutoffs, Y_{s,0} is the average over |v| ≤ s of the signed count of solutions of ∇F = v in
  {F > ℓ} ∩ D(R) (area formula), and this differs from χ_int by the crossings of the segment [0, v] with the curve
  ∇F(∂({F > ℓ} ∩ D(R))), i.e. by near-critical points of F − ℓ on the level curves — in Proposition O's example ≍ n of them
  in one cell. The multiplicity problem reappears unchanged.

### 7.5 The lower tail of N_ℓ: Theorem D [proved — audit pending]
*Idea.* Shallow islands only add to N^>_ℓ, so they cannot hurt the lower tail. Islands of height > t_0 contain a disc of
radius ≍ (t_0/K)^{1/2} (Lemma I(ii)), so they obey a deterministic multiplicity bound in terms of local Hessian norms. A
height weight with Lipschitz constant 1/t_0 (instead of a sharp threshold) removes the instability noted in §7.4. The result
is two-sided concentration at speed R for a weighted island count, hence the lower tail of N^>_ℓ and N_ℓ. The upper tail is
reduced to an upper large-deviation bound for shallow local maxima.

*Notation.* For u ∈ 𝒮 and an island U of u, x_U and t_U := u(x_U) − ℓ = max_U(u − ℓ) are as in Lemma I. For t_0 ∈ (0,1] let
w(h) := min(1, max(0, h/t_0 − 1)) (w = 0 on [0,t_0], w = 1 on [2t_0,∞); nondecreasing and (1/t_0)-Lipschitz), and
  Ñ(R;u) := Σ_{U island of u, Ū ⊂ D(R)} w(t_U),  S_t(R;u) := #{local maxima x ∈ D(R) of u with ℓ < u(x) < ℓ + t}.
Distinct islands have distinct x_U ∈ U, and x_U is a local maximum with value ℓ + t_U (Lemma I(i)). So
  (7.5.1) Ñ(R;u) ≤ N^>_ℓ(R;u) ≤ Ñ(R;u) + S_{2t_0}(R;u).

**Lemma U_0 (mean number of shallow maxima) [proved, from the cited Rice formula].** For every ℓ ∈ ℝ, t ∈ (0,1] and R > 0:
E S_t(R;F) ≤ 0.2 tR².
*Proof.* S_t is at most the number of critical points x ∈ D(R) with ℓ < F(x) < ℓ + t, and F(x) = −tr ∇²F(x). Apply (T2) of
Lemma K to Z = ∇F with the open mark set O := {h : ℓ < −tr h < ℓ + t}. By stationarity, ∇F(x) ~ N(0, ½I) (density 1/π at 0)
is independent of (F(x), ∇²F(x)), since all their covariances are odd derivatives of J_0(|·|) at 0. So
E S_t ≤ R² E[|det ∇²F(0)| 1{ℓ < F(0) < ℓ + t}]. Given F(0) = v, ∇²F(0) = −(v/2)I + Y with Y centred Gaussian and
E|Y|²_HS ≤ E|∇²F(0)|²_HS = 3/8 + 3/8 + 2/8 = 1. With |det h| ≤ |h|²_HS/2 this gives E[|det ∇²F(0)| | F(0) = v] ≤ (1 + v²/2)/2,
and (1 + v²/2)e^{−v²/2} ≤ 1. Hence E S_t ≤ R²·t/(2√(2π)) ≤ 0.2tR². ∎

**Lemma H (height persistence) [proved — audit pending].** Let f ∈ 𝒮 with ℓ a regular value, g ∈ C(ℝ²), μ, ν > 0, and U an
island of f. Let Γ be its outer curve (U = Ω(Γ) by Lemma T, so Γ is of (+)-type) and W_Γ := {d(·,Γ) < μ/ν}. Assume:
(h1) |f − ℓ| > μ or |∇f| > ν at every point of Ū ∪ W_Γ;
(h2) β := sup_{Ū ∪ W_Γ}|g| < μ.
Then Γ ∈ 𝒮 for [Nodal] Lemma 2 with F_1 = f − ℓ, G = g. If moreover t_U > μ, the component V′_Γ of {f + g > ℓ} given by
Lemma 2^+(ii) contains x_U, so max_{V′_Γ}(f + g) − ℓ ≥ t_U − β. (V′_Γ is bounded, has closure in conv(W_Γ), and Γ ↦ V′_Γ is
injective.)
*Proof.* (h1)–(h2) on W_Γ are conditions (a)–(b) of 𝒮. Let μ′ := sup_{W_Γ}|g| ≤ β and fix s ∈ (β, μ).
(1) *Ū_s := {x ∈ Ū : f(x) ≥ ℓ + s} is connected.* Let O := {x ∈ U : ℓ < f(x) < ℓ + μ}. On O, |∇f| > ν by (h1), so
X := ∇f/|∇f|² is smooth there with |X| < 1/ν, and f increases at unit speed along its integral curves. For x ∈ U with
f(x) < ℓ + s, the set K_x := Ū ∩ {f(x) ≤ f ≤ ℓ + s} is compact and contained in O (∂U ⊂ {f = ℓ}). The integral curve φ_τ(x)
satisfies f(φ_τ(x)) = f(x) + τ, and it stays in U, being a connected subset of {f > ℓ} that meets U. So for
τ ∈ [0, τ_x], τ_x := ℓ + s − f(x), it stays in K_x and exists. Define r(x) := φ_{τ_x}(x) if f(x) < ℓ + s and r(x) := x
otherwise. Then r: U → Ū_s is continuous (continuous dependence on initial data, and τ_x → 0 at {f = ℓ + s}). Also
Ū_s ⊂ U and r is the identity on Ū_s. So Ū_s = r(U) is connected, and x_U ∈ Ū_s because t_U > μ > s.
(2) L′ := Ψ(Γ × (μ′, μ)) is the connected set used in the proof of Lemma 2^±(ii) ((+)-type case), and V′_Γ is the component
of {f + g > ℓ} containing it. L′ ⊂ L_+(Γ) ⊂ U (Lemma 2^±(i)), and L′ contains Ψ(Γ × {s}) ⊂ U ∩ {f = ℓ + s} ⊂ Ū_s.
(3) On L′, f − ℓ > μ′ ≥ |g|. On Ū_s, f + g ≥ ℓ + s − β > ℓ. So L′ ∪ Ū_s is a connected subset of {f + g > ℓ} containing L′,
hence it lies in V′_Γ, and (f + g)(x_U) − ℓ ≥ t_U − β. ∎

**Lemma M^H (multiplicity of tall islands) [proved].** Let u ∈ 𝒮 and t_0 ∈ (0,1].
(i) For j ∈ I, with K_j := sup_{D(z_j,2)}|∇²u|, the number of islands U with t_U > t_0 and x_U ∈ D_j is ≤ 4 + 2K_j/t_0.
(ii) For z ∈ ℝ² and r ∈ [2,3], with K := sup_{D(z,4)}|∇²u|, the number of islands U ⊂ D(z,r) with t_U > t_0 is ≤ 9 + 9K/(2t_0).
*Proof.* (i) By Lemma I(ii), D(x_U, ρ) ⊂ U with ρ := min(1, (2t_0/K_j)^{1/2}), because sup_{D(x_U,1)}|∇²u| ≤ K_j and t_U > t_0.
These discs are pairwise disjoint (distinct islands are disjoint) and lie in D(z_j,2). So there are ≤ 4/ρ² ≤ 4 + 2K_j/t_0
of them. (ii) is the same with D(x_U, ρ) ⊂ U ⊂ D(z,3) and sup_{D(x_U,1)}|∇²u| ≤ K. ∎

**Theorem D (lower deviations of the level count) [proved — audit pending].** Fix ℓ ≥ 0. There are c, C > 0 (uniform for ℓ
in compact subsets of [0,∞)) such that the following hold for all R ≥ 1 and ε ∈ (0,1).
(i) With t_0 := ε/16 in the definition of Ñ and m̃_R a median of Ñ(R) := Ñ(R;F):
  P(|Ñ(R) − m̃_R| > εR²) ≤ C exp(−c ε⁸ R / log⁴(e/ε)).
(ii) P(N^>_ℓ(R) < m^>_R − εR²) + P(N_ℓ(R) < m_R − εR²) ≤ C exp(−c ε⁸ R / log⁴(e/ε)).
(iii) P(N^>_ℓ(R) > m^>_R + εR²) + P(N_ℓ(R) > m_R + εR²) ≤ C exp(−c ε⁸ R / log⁴(e/ε)) + 2P(S_{ε/64}(R;F) > εR²/2), where
  E S_{ε/64}(R;F) ≤ εR²/320 by Lemma U_0.
By F ↦ −F, for ℓ ≤ 0 statement (ii) holds for N_ℓ and for N^<_ℓ.
*Proof of (i).* Use the setting of Theorem A(a) with m := 6 in Prop. 11′_−, and A = A(ℓ) ≥ 6 a large constant. Let
θ := ε²/(A log(e/ε)) (≤ 0.19) and θ″ := (εt_0/(3000C_0))². Let K_* := C_0²√π K_3(min(θ³, θ″)) (≥ 1, ≍ log^{1/2}(e/ε)), and
δ := θ/2. Let α := min(α_*(δ), εt_0²/(880K_*)) (< t_0) and ρ² := θRα²/(28M_2C_0²). (K_* and the k′_0 below depend on A only
through log A, so the conditions "A large" below are compatible.) Put
  E := E^ℓ_nd(α,δ) ∪ E^ℓ_ML(θ) ∪ E_big(θ″) ∪ E_L2,  E_L2 := {ζ ∈ Ω_0 : ∫_{D(R_+ + 3)} u_ζ² > 60R²}.
*P(E_L2) ≤ e^{−R/28} for R ≥ 80.* Let Ψ(ζ) := ‖u_ζ‖_{L²(D(R_+ + 3))}. Then |Ψ(ζ + a) − Ψ(ζ)| ≤ ‖h_a‖_{L²(D(R_+ + 3))} ≤
(14R)^{1/2}‖a‖ by (S_r), and EΨ² = π(R + 43)². So (GC′) gives P(Ψ > (2π)^{1/2}(R + 43) + R) ≤ e^{−R/28}, and
(2π)^{1/2}(R + 43) + R ≤ 4.9R ≤ (60)^{1/2}R for R ≥ 80.
*Range.* Assume R ≥ max(80, R_0(ℓ)) and (R1) ε ≥ 32C_GR^{−1/2}, (R2) R^{1/2} ≥ 256(4 + 2K_*/t_0)/ε. Both hold for
ε ≥ ε_R := C_1R^{−1/4}log^{1/4}(eR).
*Stability claim: if ζ ∈ Ω_0 ∖ E and ‖a‖ ≤ ρ, then Ñ(R; u_ζ + h_a) ≥ Ñ(R; u_ζ) − εR²/2.* Let f := u_ζ, g := h_a, and B_f, B_g,
B be as in Theorem A(a), so |B| ≤ θR². Below, U always denotes an island of f with Ū ⊂ D(R). Call U *good* if Ū ⊂ D(R−1)
and d(z_i, Ū) ≥ 2 for every i ∈ B.
For good U, every point of Ū ∪ W_Γ (with μ = ν = α, so W_Γ = {d(·,Γ) < 1}) is within distance 1 of Ū. So it lies in some
D_i with d(z_i, Ū) < 2, i.e. i ∉ B. Hence it is not α-critical for f − ℓ. The finitely many such D_i cover Ū ∪ W_Γ, so
sup_{Ū∪W_Γ}|g| < α. Lemma H applies, and V′_U := V′_Γ are distinct islands of f + g with closure in conv(W_Γ) ⊂ D(R), of
height > t_U − α when t_U > α. Since w is nondecreasing and (1/t_0)-Lipschitz, and w = 0 on [0, t_0] ∋ α,
  (∗) Ñ(R; f+g) ≥ Σ_{U good, t_U > α} w(t_U − α) ≥ Ñ(R; f) − #{U not good : t_U > t_0} − (α/t_0)·#{U : t_U > t_0}.
Off E we have:
- |Bad| < 2θ³R², with Bad := {i : s^ℓ_A(f;z_i) ≤ η_6(θ³)} ∪ B_big(f) at θ′ = θ³ (Prop. 11′_−);
- #B_big(f) < θ″R² at θ′ = θ″ (Lemma 10′);
- ∫_{D(R_++3)}f² ≤ 60R²;
- Z^ℓ_grid(R;f) ≤ C_GR² (Lemma G_ℓ).
*(T0) Islands with maximum in a cell of B_big(θ″).* K_j ≤ C_0H^{(3)}_f(z_j) (Lemma P1, D(y,1) ⊂ D(z_j,3) for y ∈ D(z_j,2)),
and Σ_{j∈I}H^{(3)}_f(z_j)² ≤ M_3∫_{D(R_++3)}f² ≤ 49·60R². So, by Lemma M^H(i) and Cauchy–Schwarz,
Σ_{j∈B_big(θ″)}(4 + 2K_j/t_0) ≤ 4θ″R² + (2C_0/t_0)θ″^{1/2}R·(2940)^{1/2}R ≤ εR²/16.
For j ∉ B_big(θ″), K_j ≤ C_0√π sup_{D(z_j,3)}|f| < K_*. Hence, for every J ⊂ I:
  (T1) #{U : t_U > t_0, x_U ∈ ∪_{j∈J}D_j} ≤ |J|(4 + 2K_*/t_0) + εR²/16.
*(L3) Weight changes.* (T1) with J = I (|I| ≤ 9R²) gives #{U : t_U > t_0} ≤ 9R²(4 + 2K_*/t_0) + R² ≤ 55K_*R²/t_0. So the
last term of (∗) is ≤ 55αK_*R²/t_0² ≤ εR²/16, by the choice of α.
*(L1a) U near i ∈ B ∖ Bad.* Then U meets D(z_i,2). Pick r ∈ [2,3] with max_{∂D(z_i,r)}|f − ℓ| = s^ℓ_A(f;z_i) > η_6(θ³).
If U ⊄ D(z_i,r), then U meets ∂D(z_i,r) (U is connected), so it contains an arc of ∂D(z_i,r) ∩ {f > ℓ}. Distinct islands
contain disjoint arcs, and there are ≤ max(1, Z_r) arcs, where Z_r := #(Z(f − ℓ) ∩ ∂D(z_i,r)) ≤ k′_0 :=
1 + C_J log(2e^{16}(C_0K_3(θ³) + ℓ)/η_6(θ³)) by Lemma 7′_−(iii), as sup_{D(z_i,20)}|f| < C_0K_3(θ³). (Parts (ii)–(iii) of
Lemma 7′_− do not use the type.) If U ⊂ D(z_i,r) and t_U > t_0, Lemma M^H(ii) bounds the number of such U by
9 + 9K/(2t_0) ≤ 9 + 5K_*/t_0, since K = sup_{D(z_i,4)}|∇²f| ≤ C_0√π sup_{D(z_i,5)}|f| < K_*. Summing over i ∈ B gives
≤ θR²(k′_0 + 9 + 5K_*/t_0) ≤ εR²/16 for A large (k′_0 ≍ log(e/ε), K_*/t_0 ≍ log^{1/2}(e/ε)/ε, θ = ε²/(A log(e/ε))).
*(L1b) U near i ∈ Bad.* Let L := (2θ³)^{−1/3}.
- Islands with diam U ≥ L have distinct outer curves Γ ⊂ D(R) with diam Γ ≥ diam U (U ⊂ conv Γ). So there are
  ≤ 2C_GR²/L ≤ 2.6C_GθR² ≤ εR²/16 of them (Lemma G_ℓ, as in Lemma 3′_−; A large).
- Islands with diam U < L and t_U > t_0 have Ū ⊂ D(z_i, L+2), so x_U ∈ D_j with |z_j − z_i| < L + 3. These j form a set J
  with |J| ≤ |Bad|·M_{L+3} ≤ 2θ³R²(2L + 7)² ≤ 18θR² (θ ≤ 0.19 gives 2L + 7 ≤ 3/θ). By (T1) there are
  ≤ 18θR²(4 + 2K_*/t_0) + εR²/16 ≤ 2εR²/16 of them (A large).
*(L2) U with Ū ⊄ D(R−1) and t_U > t_0.*
- Those with diam U ≥ √R number ≤ 2C_GR^{3/2} ≤ εR²/16, by Lemma G_ℓ and (R1).
- Those with diam U < √R lie in {R − 1 − √R < |x| < R}, so x_U ∈ D_j with R − 2 − √R < |z_j| < R + 1. There are
  ≤ 16R^{3/2} such j (as in Theorem B). So (T1) bounds these islands by 16R^{3/2}(4 + 2K_*/t_0) + εR²/16 ≤ 2εR²/16, by (R2).
These losses total ≤ 8εR²/16, and (∗) proves the claim.
*Concentration.* Ñ(R;·) is Borel on Ω_0 ∖ E^ℓ_sing because it is lower semicontinuous there for the sup norm of u on D̄(R).
To see this, take u_0 with ℓ regular, and α_0 ∈ (0, t_0) such that u_0 − ℓ has no α_0-critical point in D̄(R)
(compactness). The islands U_1, …, U_k of u_0 with closure in D(R) are finitely many (Lemma P5_ℓ, Lemma T). Lemma H with
ν = α_0 and μ := α_0 min(1, ½ min_j d(Ū_j, ∂D(R))) applies to each U_j (then W_{Γ_j} ⊂ D(R), and islands with t_{U_j} ≤ μ
have weight 0). It shows: if sup_{D̄(R)}|u − u_0| < μ, then Ñ(R;u) ≥ Ñ(R;u_0) − kμ/t_0. With this in
place of §5.1, the step "Concentration (with fix M1)" of Theorem A(a) applies verbatim with Ñ in place of N^<, and gives
P(|Ñ − m̃_R| > εR²) ≤ 4e^{−ρ²/8} + 4P(E).
*Exponents.* θ ≍ ε²/log(e/ε) and α ≍ ε³/log^{1/2}(e/ε) (the second term of the minimum is the smaller one for small ε). So:
- ρ² ≍ θα²R ≍ ε⁸R/log²(e/ε);
- P(E^ℓ_nd(α,δ)) ≤ 3exp(−cθ³R/log²(e/θ)) ≤ 3exp(−cε⁶R/log⁵(e/ε));
- P(E^ℓ_ML(θ)) ≤ 2exp(−c_6θ⁴R) + exp(−c_{10}θ³R) + e^{−R};
- P(E_big(θ″)) ≤ exp(−c_{10}θ″R) with θ″ ≍ ε⁴;
- P(E_L2) ≤ e^{−R/28}.
For ε < ε_R or R < max(80, R_0(ℓ)), ε⁸R/log⁴(e/ε) is bounded, so the bound is trivial after enlarging C. ∎
*Proof of (ii)–(iii).* Apply (i) with ε/8 in place of ε, so t_0 = ε/128, and put S := S_{2t_0}(R;F) = S_{ε/64}(R;F).
Lemma U_0 gives E S ≤ εR²/320, so P(S > εR²/4) ≤ 1/80. Treat N := N^>_ℓ with Ñ_ℓ := Ñ and M := m̃_R, or N := N_ℓ with
Ñ_ℓ := N^<_ℓ + Ñ and M := m^<_R + m̃_R. By Lemma T and (7.5.1), Ñ_ℓ ≤ N ≤ Ñ_ℓ + S. Let
q := P(|Ñ − m̃_R| > εR²/8) + P(|N^<_ℓ − m^<_R| > εR²/8). By (i) and Theorem A(a) (m = 6), q ≤ C exp(−cε⁸R/log⁴(e/ε)).
If q ≥ 1/4 there is nothing to prove; otherwise:
- P(N < M − εR²/4) ≤ q < ½, so m ≥ M − εR²/4 (m the median of N);
- P(N > M + εR²/2) ≤ q + P(S > εR²/4) < ½, so m ≤ M + εR²/2.
Hence P(N < m − εR²) ≤ P(Ñ_ℓ < M − εR²/2) ≤ q, and P(N > m + εR²) ≤ P(Ñ_ℓ + S > M + 3εR²/4) ≤ q + P(S > εR²/2). ∎

**Remarks D.** (1) *What changed relative to Theorem A.* Theorem A used Faber–Krahn: pits have area ≥ A_0 (Lemma P3^−). For
islands this is replaced by the height–area bound of Lemma M^H. That bound costs a factor K_*/t_0 ≍ ε^{−1} log^{1/2}(e/ε) in
the multiplicity, and so θ ≍ ε² instead of ε. The weight w costs α ≲ ε³; this is the source of ε⁸.
(2) *The upper tail.* By (iii), target-(a)-type two-sided concentration of N_ℓ and N^>_ℓ at speed R (with exponent
max(8, q), up to logarithms) follows from
**Lemma U (upper large deviations of shallow maxima) [open].** For some q < ∞ and t := ε/64:
P(S_t(R;F) > εR²/2) ≤ C exp(−cε^qR) for all R ≥ 1, ε ∈ (0,1).
Lemma U concerns a count whose mean is ≤ εR²/320 (Lemma U_0), and only its upper tail. The difficulty is the one of §7.3–§7.4:
shallow maxima can cluster (Proposition O), and (Lévy′) gives no control of the upper tail of a count that small
perturbations can increase in clusters. For the exponent 3 + γ of target (a) itself, the relevant statement remains Lemma χ
(equivalent by Proposition R).
(3) *Boxes and convex windows.* As in Remark A.2, with the same changes (the area of the boundary layer and the grid count
are the only geometric inputs).

## 8. Claim ledger
| # | Claim | Tag | Where | Depends on |
|---|---|---|---|---|
| 1 | Priya Thm 1.6 is nodal only; BMM25 Thm (t:vub)/Cor. (c:vf2) give R^{7/2} at all levels for ES and LS; BMM22 lower bound R³ at ℓ ≠ 0 (Dini condition; ℓ < 0 for ES); nothing better in print | literature | §2 | TeX sources |
| 2 | Complete list of uses of ℓ = 0 in [Nodal] | analysis | §3 | — |
| 3 | P5_ℓ: ℓ regular a.s.; E^ℓ_sing Borel | proved | §4.1 | Bulinskaya (cited) |
| 4 | Lemma T: bijection curves ↔ bounded components of {u ≠ ℓ}; N_ℓ = N^< + N^> | proved — audit pending | §4.2 | P6(a)–(c), Jordan curve thm |
| 5 | Lemma P3^−: pits have area ≥ πj_{0,1}² for ℓ ≥ 0, any u ∈ 𝒮; N^< ≤ 0.18R² | proved | §4.2 | Faber–Krahn (cited) |
| 6 | Lemma I: islands contain local maxima; height–radius bound; corrected P6 count | proved | §4.2 | — |
| 7 | Proposition O and its consequences: Lemma 7′, Prop. 11′, P6 fail for level curves at ℓ ≠ 0; no cap | proved (numerically double-checked) | §4.3 | Bessel facts (Watson), Cameron–Martin, support thm |
| 8 | Lemma 2^±: one-sided flow-box stability, injective pit → pit and island → island maps | proved — audit pending | §5.1 | [Nodal] Lemma 2, winding numbers |
| 9 | Measurability of N^<, N^>, N_ℓ off E^ℓ_sing | proved — audit pending | §5.1 | 8 |
| 10 | Lemmas G_ℓ, 3′_−, B_−, 5′_ℓ, 7′_−, 8′_ℓ, 9′_ℓ, Prop. 11′_− | proved — audit pending | §5.2–5.4 | [Nodal] proofs + 5, 4 |
| 11 | **Theorem A(a)**: P(\|N^<_ℓ(R) − m\| > εR²) ≤ C exp(−cε^{3+6/m}R/log⁵(e/ε)), ℓ ≥ 0, every m ≥ 3 | proved — audit pending | §5.5 | 8–10 |
| 12 | **Theorem A(b)**: Var N^<_ℓ(R) ≤ C_γR^{10/3+γ}, ℓ ≥ 0 | proved — audit pending | §5.6 | 11, 5 |
| 13 | Same for N_ES(·,ℓ), ℓ ≤ 0 (F ↦ −F), discs and convex windows (boxes, rectangles) | proved — same proof, changes listed | §5.7 A.2–A.3 | 11–12 |
| 14 | Corollary A′: R³ ≲ Var N_ES(RD, ℓ) ≲ R^{10/3+γ} for ℓ < 0, D a rectangle | proved — audit pending, given BMM22 | §5.7 A.3 | 13, BMM22 |
| 15 | Lemma E: N^>_ℓ − N^<_ℓ = χ(E_R) − P_R (holes of the components of E_R ↔ pits) | proved — audit pending | §6.1 | 4, Alexander duality (cited) |
| 16 | Lemma MF: genericity (g1)–(g5) and χ(E_R) = χ_int + χ_∂ a.s. | proved, from the cited theorems | §6.2 | AW Props 6.11–6.12, Adler–Taylor Thm 9.3.2 |
| 17 | Lemma K: Var χ_int ≤ CR³ at every level | proved — audit pending | §6.3 | Kac–Rice with marks (AW Thm 6.4), Muirhead (second moment) |
| 18 | Lemma ∂: Eχ_∂² + EP_R² ≤ CR²; Lemma ∂′: P(\|χ_∂\| + P_R > εR²) ≤ CR·2^{−εR/60} | proved — audit pending | §6.4, §6.6 | Lemmas P1, P4, Jensen |
| 19 | **Theorem C**: Var N_ℓ(R) + Var N^>_ℓ(R) + Var N^<_ℓ(R) ≤ C_γR^{10/3+γ} for every ℓ ∈ ℝ (target (b)) | proved — audit pending | §6.5 | 12, 15–18 |
| 20 | Same for BMM's N_ES, N_LS on boxes and rectangles at every level; Corollary C′ (R³ ≲ Var ≲ R^{10/3+γ} at BMM22's levels) | proved — same proof, changes listed; lower bound cited | §6 Remark C.2, §1 | 13, 19, BMM22 |
| 21 | Proposition R: (a) for N_ℓ (or N^>_ℓ) at exponent p > 3 ⟺ the same concentration for χ_int | proved — audit pending | §6.6 | 11, 15, 16, 18 |
| 22 | Proposition S: stability of N_ℓ and N^>_ℓ modulo islands near bad cells | proved — audit pending | §7.1 | 8, [Nodal] Lemma 2 |
| 23 | Lemma χ (concentration of χ_int at speed R, exponent 3 + γ) — equivalent to (a) for N_ℓ | open | §6.6 | — |
| 24 | Lemma M_ℓ (anti-clustering of islands, Lévy-robust) — sufficient for (a) | open | §7.2 | — |
| 25 | **Theorem B**: (a) for N_ℓ and N^>_ℓ with p = max(3 + 6/m, q) | conditional on Lemma M_ℓ | §7.2 | 11, 22, 24 |
| 26 | E[N^>_{≤t}(R)²] ≤ c(R⁴t² + R²t) (shallow islands) | proved, from Muirhead's theorem (cited) | §7.3 | Lemma I, Muirhead |
| 27 | Height truncation gives only R^{11/3}; other routes for the islands | failed | §7.4 | — |
| 28 | No unit cell with two island maxima in 2.4·10⁵ cells; linear small-height law; min pit area > A_0 | numerical | §11 | — |
| 29 | Lemma E and Lemma MF identities hold exactly in 60/60 simulated samples (ℓ = 0.5, 1, −0.5; R = 10) | numerical | §11 | — |
| 30 | Lemma U_0: E S_t(R) ≤ 0.2tR² (local maxima with values in (ℓ, ℓ+t)) | proved, from the cited Rice formula | §7.5 | Lemma K (T2) |
| 31 | Lemma H (height persistence of robust islands under perturbation) and Lemma M^H (tall islands: ≤ 4 + 2K_j/t_0 per cell) | proved — audit pending | §7.5 | 4, 6, 8 |
| 32 | **Theorem D(i)**: two-sided P(\|Ñ − m̃\| > εR²) ≤ C exp(−cε⁸R/log⁴(e/ε)) for the height-weighted island count, t_0 = ε/16 | proved — audit pending | §7.5 | 10, 30, 31, Lemma 10′, (GC′) |
| 33 | **Theorem D(ii)**: P(N_ℓ < m_R − εR²) + P(N^>_ℓ < m^>_R − εR²) ≤ C exp(−cε⁸R/log⁴(e/ε)), ℓ ≥ 0 (and N_ℓ, N^<_ℓ at ℓ ≤ 0) | proved — audit pending | §7.5 | 11, 30, 32 |
| 34 | Theorem D(iii): the upper tail of N_ℓ, N^>_ℓ is bounded by the same plus 2P(S_{ε/64}(R) > εR²/2) | proved — audit pending | §7.5 | 32 |
| 35 | Lemma U (upper large deviations of shallow maxima at speed R) — with Theorem D gives two-sided speed-R concentration of N_ℓ (exponent max(8,q)) | open | §7.5 Remark D(2) | — |

## 9. Obstacles and what would finish the problem
1. **(b) is done; (a) for N_ℓ (and N^>_ℓ) is open.** Its lower half holds at speed R, but with exponent 8 instead of
   3 + γ (Theorem D). Two-sided speed-R concentration with exponent max(8, q) would follow from Lemma U: upper large
   deviations for the number of local maxima with values in (ℓ, ℓ + ε/64). Its mean is ≤ εR²/320, and the threshold is
   εR²/2. For the exponent 3 + γ of (a), the statement needed is, by Proposition R, *equivalent* to Lemma χ (concentration
   at speed R of the signed count χ_int of critical points above ℓ). Within the Lévy method it would follow from Lemma M_ℓ
   (Theorem B): everything else in the nodal proof transfers to N_ℓ (Proposition S, Theorem A). Proposition O shows that the
   gap is genuine: the local Bezout bound must use more than (sup|u|, s^ℓ_A), because a level-ℓ curve can carry arbitrarily
   many islands of tiny height along a near-critical arc. The same example has ≥ n/17 − 2 local maxima in D(z,2) with
   sup|u_n| ≤ 1.1c and s^ℓ_A ≥ 0.6c, so no cell-by-cell bound on critical points by a function of (sup|u|, s^ℓ_A) that is
   bounded on {sup|u| ≤ 1.1c, s^ℓ_A ≥ 0.6c} (a natural route to Lemma χ) holds either.
2. **Most promising route to Lemma M_ℓ:** a deterministic "ridge-Jensen" lemma (§7.3 item 2): in a unit disc where u has
   bounded C³ norm and no η-near-critical arc of length ≥ 1/10 for u − ℓ, the number of islands is ≤ C log^C(1/η); plus the
   small-ball estimate P(η-near-critical arc in a cell) ≤ C_mη^m (m separated η-critical points, union bound over a net),
   made Lévy-robust exactly as Lemma 9′. The cells with near-critical arcs would then be few (θ³R²), and the islands near
   them would be counted by a global argument — but the global count of *small* islands near few cells is again an island
   count (no area bound), so the scheme needs a second, coarser deterministic bound there (e.g. a bound on islands inside
   D(z, L) by the number of grid-line zeros on a grid of mesh ≍ (height)^{1/2}, combined with the height law). This is where we
   stopped. A sharper statement of the difficulty [heuristic analysis]: at a local maximum x above ℓ > 0, tr ∇²u = −u(x) < −ℓ,
   so for one of six fixed directions e, ∂_e²u(x) ≤ −0.4ℓ and x lies on a ridge segment of Z(∂_eu) of length ≍ ℓ/K which is a
   graph transversal to e; the critical points on it are the zeros of the tangential derivative, and Jensen's formula along
   the holomorphic extension of the ridge (quantitative implicit function theorem with Lemma P4) should give, in every cell,
   #islands ≤ C(K,ℓ)·(1 + length of Z(∂_eu) near the cell)·log(e/η_i), where η_i := sup{η : no ridge segment of cell i has
   |∇u| < η along its whole length}. The event {η_i < η} is robust (as in Lemma 9′) and has probability ≤ C_mη^m (union bound
   over discretized curves; the Gram matrices of ∇F at distinct points are non-degenerate). But the Lévy-robust count of cells
   with η_i < η costs exp(−cθη²R), so it controls only η ≳ R^{−1/2}·poly(θ); cells with η_i ∈ [e^{−cR}, R^{−1/2}] (a union bound
   handles η_i < e^{−cR}) may carry up to C log(1/η_i) ≍ log R … R islands each, and no substitute for the area count of
   [Nodal] Lemma 3′ is available for islands near so few cells. This "deep bad cell" problem is the core of Lemma M_ℓ.
3. **No cap is needed any more.** An earlier draft needed a (2+δ)-th moment of the number of critical points (not available
   for the RPW: Gass–Stecconi exclude it, Muirhead gives the second moment). Theorem C bypasses it: only E N(D(0,r))² < ∞ is
   used (Lemma K).
4. **Exponent 10/3 is the limit of the method** for the pits (same reason as [Nodal] Remark 3), and by Theorem C it is the only
   source of the exponent for N_ℓ: Var χ_int ≤ CR³ already matches BMM22's lower bound. Any improvement of Var N^<_ℓ (e.g. to
   R^{3+γ}) would give the same for N_ℓ, N_ES, N_LS at every level.

## 10. Credits
- [Nodal] (`targets/plane-wave-variance/constructor_A.md`, audited with fix M1): the whole architecture — coefficient space,
  Gaussian isoperimetry on ℓ², Lemmas P1–P6, flow-box Lemma 2, grid Jensen count, Prop. 5′, local Bezout + small ball +
  Lévy-robust multiplicity, Theorem C′, Corollary V. That file credits NS 2009, N087, Priya, Agmon–Hörmander.
- Faber–Krahn (Chavel, Ch. IV); Bulinskaya-type lemma (Azaïs–Wschebor, Props. 6.11–6.12); Rice formula with marks
  (Azaïs–Wschebor, Thm 6.4; Adler–Taylor, Thm 11.2.1); Morse theorem for Whitney stratified manifolds (Adler–Taylor, Thm
  9.3.2); Alexander duality (Hatcher, Thm 3.44); Bessel facts (Watson, §§3.3, 7.21, 15.3); Cameron–Martin and support
  theorems (Bogachev, *Gaussian Measures*, §§2.4, 3.6).
- BMM22, BMM25, Priya (statements and the problem); Muirhead 2020 (second moment of critical points in height windows);
  Gass–Stecconi (their explicit exclusion of the RPW). Writing the Euler characteristic of excursion sets as a signed count
  of critical points and computing its moments by Kac–Rice is standard for isotropic Gaussian fields (Adler–Taylor, Ch. 11–12,
  and the literature on Euler characteristics of excursion sets); here only the crude bound CR³ is needed.
- New here (as far as we can tell): the decomposition N_ℓ = N^< + N^> with one-sided stability (Lemma 2^±), the observation
  that Faber–Krahn survives on the (−) side for every ℓ ≥ 0 without regularity, Theorem A / Corollary A′, Proposition O, the
  identity N^> − N^< = χ(E_R) − P_R used to transfer the variance bound from pits to all level curves (Theorem C, Corollary
  C′), Proposition R, the height-weighted island count and Theorem D (lower tail at speed R), and the formulations of
  Lemmas M_ℓ, χ and U. The (+)/(−) asymmetry and the tiny-loop obstacle were predicted by the coordinator's analysis;
  Proposition O confirms it.

## 11. Numerical checks [numerical — evidence only] (`code_A/`, run with `nice -n 10`, ≤ 2 threads)
- `obstruction.py` (mpmath, precision adapted to the heights): for n = 12, 20, 40, 80, 160, 320 it checks u_n(p_k) − ℓ =
  bJ_n(r_0) > 0, u_n < ℓ on the sampled boundary of S_0 (the maximum of u_n − ℓ there is −bJ_n(r_0), attained on the rays at
  r = r_0), s_A ≥ c/2, and the sector count ≥ n/17 − 2 (19 sectors inside D(z,2) for n = 320, heights 2·10^{−491}). Output
  `obstruction.out`: ALL OK. (Sampling is a sanity check; the proof of Proposition O is analytic.)
- `euler_check.py` (tests Lemmas E and MF; output `euler_check.out`): 20 samples (256 plane waves, so Δu + u = 0 exactly) for
  each of ℓ = 0.5, 1.0, −0.5, disc of radius R = 10. Pixel topology on a grid of step 0.01 (foreground 8-connected, background
  4-connected) gives N^>, N^<, χ(E_R) (components minus holes) and P_R; critical points are found by Newton's method on the
  exact field (≈ 29 per sample in D(10), i.e. ≈ 0.093 per unit area, the RPW density 1/(2√3π) ≈ 0.092), and χ_∂ from 4·10⁴
  points on the circle. **Both identities N^> − N^< = χ(E_R) − P_R and χ(E_R) = χ_int + χ_∂ hold exactly in all 60 samples.**
  A first version without arc merging failed (MF) by one in 2 of 36 samples; the cause was a pixel cut — a single pixel of
  {u ≥ ℓ} ∩ D̄(R) at a shallow crossing of the level curve with the circle, disconnected on the grid from its component —
  and the final version merges pixel components that touch the same arc of {u ≥ ℓ} on the circle (each such arc lies in one
  component: proof of Lemma ∂). Such merges occurred 7 times in 6 of the 60 samples.
- `islands_sim.py` (plane-wave sum with 256 equally spaced directions, window [−40,40]², grid step 0.05, 10 samples per
  level; output `islands_sim.out`): ℓ = 0.3, 0.6, 1.0, 1.5 give 514, 900, 1113, 921 islands in 60 840 unit cells each; **no unit
  cell contains the maxima of two islands**; the largest number of islands with maximum in a disc of radius 3 is 2–4 (means
  0.31–0.68). The fraction of islands of height < t is ≈ t (ratio 0.9–1.1 for ℓ = 1.5, t ∈ [10^{−3}, 10^{−1}]; fewer shallow
  islands at ℓ ≤ 1), i.e. no excess of tiny islands. Pits (bounded components of {u < ℓ}): 23 at ℓ = 0.3 (min area 20.85),
  3 at ℓ = 0.6 (min area 25.38), none at ℓ ≥ 1 — all above A_0 = 18.17, as Lemma P3^− requires; note that at ℓ > 0 the pits
  (holes of islands) are a small part of N_ℓ, so Theorem A is about a low-density count. Grid effects: islands of diameter
  below ≈ 0.1 (heights below ≈ 10^{−3}) are not resolved; the test concerns typical behaviour only and says nothing about the
  large deviations in Lemma M_ℓ.
