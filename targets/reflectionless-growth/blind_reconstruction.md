# Blind reconstruction — reflectionless-growth (level 1: statements only)

Role: blind reconstructor (see `targets/ROLES.md`). **Level 1**: I was given only the hypotheses and the
conclusions W1–W8 (task message). Read: `targets/ROLES.md`; `NOTE.md` §1–§4 only; the sources
[JN2] (`data/src/P104/main.tex`: §2.3 pairing, Lemma 10.1, Prop. 10.2, Question 10.4) and [JN1]
(`data/src/P097/main.tex`, §3–§4; note `data/src/P092` is a different paper). Not read: `NOTE.md` §5+,
any constructor/audit/code file of this target, PROGRESS/STATE/REPORT, problems entries for N055.
Scratch code: `code_blind/checks.py` (numerics = evidence only).

Status: COMPLETE. Verdicts: W1–W8 all VALID (level 1). Details and constants: summary table at the end.

| claim | verdict | one-line note |
|---|---|---|
| W1 | VALID | as stated |
| W2 | VALID | as stated |
| W3 | VALID | as stated |
| W4 | VALID | c₄ exact |
| W5 | VALID | smaller constant suffices |
| W6 | VALID | (a) under standing hypotheses |
| W7 | VALID | 2^{s+4} suffices for 2^{s+6} |
| W8 | VALID | conditional on LAL, as stated |

---------------------------------------------------------------------------------------------

## 0. Conventions and standing facts

d ≥ 3, K(z) = z|z|^{−s−1}, µ a non-negative locally finite Borel measure, B(x,r) open and B̄(x,r)
closed balls, L_f the Lipschitz constant of f, ẑ = z/|z|. Unless said otherwise s ≥ 1.
R(fµ)(x) := ∫K(x−y)f(y)dµ(y) for x ∉ supp f.

**F0 (closed balls, atoms, support).** If µ(B(x,r)) ≤ Λr^s for all open balls, then
µ(B̄(x,r)) = lim_n µ(B(x,r+1/n)) ≤ Λr^s; so µ has no atoms, D(p,t) ≤ Λ, S(p,t) ≤ Λ. µ(ℝ^d∖supp µ) = 0
(ℝ^d is second countable). t ↦ µ(B̄(p,t)) is non-decreasing and right-continuous, hence
t ↦ D(p,t) and t ↦ µ(B̄(p,t))t^{−a} are upper semicontinuous on (0,∞).

**F1 (local potential).** µ Λ-nice, s ≥ 1 ⇒ for all x, r > 0:
∫_{B̄(x,r)}|x−y|^{1−s}dµ(y) ≤ sΛr (also for B(x,r)).
*Proof.* s = 1: the integral is µ(B̄(x,r)) ≤ Λr. s > 1: fix r' > r and g(y) := |x−y|^{1−s}1_{|x−y|<r'}.
For t > 0, {g > t} = B(x, min(r', t^{−1/(s−1)})). Layer cake:
∫g dµ = ∫_0^∞µ({g>t})dt ≤ ∫_0^{r'^{1−s}}Λr'^s dt + ∫_{r'^{1−s}}^∞Λt^{−s/(s−1)}dt = Λr' + Λ(s−1)r' = sΛr'.
Since B̄(x,r) ⊂ B(x,r') for every r' > r, the claim follows. (Equality for the radial measure with
µ(B(0,t)) = Λt^s, so sΛ is sharp.) ∎
Consequences: µ is diffuse; ∬_{B×B}|x−y|^{1−s}dµdµ ≤ sΛ·diam(B)·µ(B) for every ball B.

**F2 (tails).** For a > 0, t > 0: ∫_{|x−p|≥t}|x−p|^{−s−a}dµ(x) ≤ ((s+a)/a)S(p,t)t^{−a}.
In particular I(p,t) ≤ (s+1)S(p,t)/t ≤ (s+1)Λ/t; ∫_{|x−p|≥t}|x−p|^{−s−2}dµ ≤ I(p,t)/t; and
∫_{|x|≥1}|x|^{−s−1}dµ < ∞ (restricted growth at infinity with α = 1).
*Proof.* For r = |x−p| ≥ t, r^{−s−a} = (s+a)∫_t^∞1_{τ>r}τ^{−s−a−1}dτ. By Tonelli the left side is
(s+a)∫_t^∞τ^{−s−a−1}µ({t ≤ |x−p| < τ})dτ ≤ (s+a)∫_t^∞τ^{−a−1}D(p,τ)dτ ≤ ((s+a)/a)S(p,t)t^{−a}. ∎

**F3 (kernel calculus, s ≥ 1).** For z ≠ 0:
(a) DK(z) = |z|^{−s−1}(I − (s+1)ẑẑ^T) is symmetric with eigenvalues |z|^{−s−1} (on ẑ^⊥) and
−s|z|^{−s−1} (on ẑ); ‖DK(z)‖ = s|z|^{−s−1}.
(b) For every rank-k orthogonal projection P: tr(P·DK(z)) = |z|^{−s−1}(k − (s+1)|Pẑ|²) ≥ (k−s−1)|z|^{−s−1}.
(c) D²K(z)[h,h] = −(s+1)|z|^{−s−3}[2(z·h)h + |h|²z − (s+3)(z·h)²z/|z|²] (differentiate
ε ↦ DK(z+εh)h at ε = 0), and sup_{|h|=1}|D²K(z)[h,h]| = s(s+1)|z|^{−s−2}: with |h| = 1, c = ẑ·h,
h = cẑ + (1−c²)^{1/2}w (w ⊥ ẑ unit), the bracket equals |z|[(1−(s+1)c²)ẑ + 2c(1−c²)^{1/2}w], whose
squared norm/|z|² is φ(t) = 1 + 2(1−s)t + (s+3)(s−1)t², t = c² ∈ [0,1]; φ is convex for s ≥ 1, so
max φ = max(φ(0), φ(1)) = max(1, s²) = s².
(d) If |w| ≥ r₀ for all w on the segment [b,a], then |K(a)−K(b)| ≤ s r₀^{−s−1}|a−b| and
|K(a) − K(b) − DK(b)(a−b)| ≤ ½s(s+1)r₀^{−s−2}|a−b|² (Taylor with integral remainder
∫_0^1(1−τ)D²K(b+τ(a−b))[a−b,a−b]dτ).
(Numerical confirmation of (a)–(c): `code_blind/checks.py`, C1–C3.)

**F4 (geometry).** If |z−p| ≤ r and |x−p| ≥ 2r then |x−p|/2 ≤ |x−z| ≤ (3/2)|x−p|.

**F5 (pairing, [JN2 §2.3], [JN1 §3]).** For f, φ ∈ Lip_0: ⟨R(fµ),φ⟩_µ := ∬K(x−y)H_{f,φ}(x,y)dµ(x)dµ(y),
H_{f,φ}(x,y) = ½[f(y)φ(x) − φ(y)f(x)]. For Λ-nice µ this converges absolutely: |H_{f,φ}(x,y)| ≤
½(L_f‖φ‖_∞ + L_φ‖f‖_∞)|x−y|, H_{f,φ} = 0 off (supp f ∪ supp φ)², and F1. For ∫f dµ = 0 and ψ ∈ Lip_0
with ψ ≡ 1 on a neighbourhood of supp f: ⟨R(fµ),1⟩_µ := ⟨R(fµ),ψ⟩_µ + ∫R(fµ)(1−ψ)dµ (independence of ψ:
W2, Step 0). µ is reflectionless iff ⟨R(fµ),1⟩_µ = 0 for all f ∈ Lip_0 with ∫f dµ = 0.

---------------------------------------------------------------------------------------------

## W1 — VALID

### (a) The diffuseness bound
Let µ be Λ-nice, s > 1, R > 0 with µ(B(0,R)) > 0 (otherwise the quotient is 0/0; the hypothesis of
[JN2, Lemma 10.1] only concerns large R, where µ(B(0,R)) > 0 unless µ = 0), and δ > 0 (in particular
δ ∈ (0,1]). For each x ∈ B(0,R), by F1,
∫_{y∈B(0,R), |x−y|<δR}|x−y|^{1−s}dµ(y) ≤ ∫_{B(x,δR)}|x−y|^{1−s}dµ(y) ≤ sΛδR.
Integrating over x ∈ B(0,R) and dividing by R·µ(B(0,R)) gives the quotient ≤ sΛδ. ∎

Uniform diffuseness at infinity ([JN2, Lemma 10.1], TeX l. 1061: "for every ε>0 there exists δ>0 such
that … < ε for all sufficiently large R"): given ε, take δ := min(1, ε/(2sΛ)). ∎

### (b) ⟨R(φµ),1⟩_µ = 0 for all φ ∈ Lip_0 (µ Λ-nice reflectionless, ∫(1+|x|)^{−s}dµ < ∞)
*Hypotheses of [JN2, Lemma 10.1] checked.* It assumes: µ reflectionless for a CZO T (which in JN2
includes diffuse + restricted growth at infinity), uniformly diffuse at infinity, and (10.1). R^s is a
CZO in the sense of [JN2 §2.2]: |K(x)| ≤ |x|^{−s}, K odd, x ↦ |x|^{s+1}K(x) = x is Lipschitz (α = 1),
K(λx) = λ^{−s}K(x). Λ-nice ⇒ diffuse (F1) and restricted growth (F2). Uniform diffuseness: (a). So the
lemma applies. I checked JN2's proof (remarks at the end of (b)) and also give a self-contained proof.

*Extended pairing* ([JN2] TeX l. 1071–1073). For φ ∈ Lip_0 and ψ ∈ Lip_0 with ψ ≡ 1 on a neighbourhood
U of supp φ:
 (P) ⟨R(φµ),1⟩_µ := ⟨R(φµ),ψ⟩_µ + ∫φ(y)[∫K(x−y)(1−ψ(x))dµ(x)]dµ(y).
(P1) *Absolute convergence.* If φ(y) ≠ 0 ≠ 1−ψ(x) then y ∈ supp φ, x ∉ U, so |x−y| ≥ max(η, |x|−r_φ)
with η := dist(supp φ, ℝ^d∖U) > 0, r_φ := max_{supp φ}|·|; hence |x−y| ≥ c(1+|x|) with
c = min(min(η,½)/2, η/(1+2r_φ)) > 0, and the double integral is ≤ ‖φ‖_∞µ(supp φ)c^{−s}∫(1+|x|)^{−s}dµ < ∞.
(P2) *Independence of ψ.* For admissible ψ, ψ', χ := ψ−ψ' ∈ Lip_0 vanishes on a neighbourhood V of
supp φ. The two halves of ⟨R(φµ),χ⟩_µ = ½∬K(x−y)[φ(y)χ(x) − χ(y)φ(x)] are separately absolutely
integrable (on their supports, which are compact, |x−y| ≥ dist(supp φ, ℝ^d∖V) > 0), and the swap
(x,y) ↦ (y,x) with K(−z) = −K(z) shows they are equal. So ⟨R(φµ),χ⟩_µ = ∬K(x−y)φ(y)χ(x)dµdµ, which
cancels the difference of the second terms in (P) (Fubini, justified by (P1)).
(P3) *Consistency.* If ∫φ dµ = 0, (P) equals the pairing of F5 (same ψ; Fubini by (P1)).
(P4) *Linearity* in φ (use a common ψ).

*Proof.* Wlog µ ≠ 0. Let ψ₀(x) := min(1, max(0, 3−2|x|)), ψ_R := ψ₀(·/R): ψ_R = 1 on B̄(0,R),
supp ψ_R = B̄(0,3R/2), L_{ψ_R} = 2/R. Fix φ. For R ≥ 1 with supp φ ⊂ B(0,R) and µ(B(0,R)) > 0, set
c_R := ∫φdµ/∫ψ_Rdµ. Then f := φ − c_Rψ_R ∈ Lip_0, ∫f dµ = 0, and by reflectionlessness, (P3), (P4):
 0 = ⟨R(φµ),1⟩_µ − c_R⟨R(ψ_Rµ),1⟩_µ, so |⟨R(φµ),1⟩_µ| ≤ |∫φdµ|·Q(R), Q(R) := |⟨R(ψ_Rµ),1⟩_µ|/∫ψ_Rdµ.
It suffices to show liminf_{R→∞}Q(R) = 0. Take ψ = ψ_{2R} in (P) (it is 1 on B̄(0,2R), a neighbourhood of
supp ψ_R): ⟨R(ψ_Rµ),1⟩_µ = T₁ + T₂ with T₁ := ⟨R(ψ_Rµ),ψ_{2R}⟩_µ,
T₂ := ∫ψ_R(y)∫K(x−y)(1−ψ_{2R}(x))dµ(x)dµ(y).
* T₂: a nonzero integrand needs |y| ≤ 3R/2 and |x| > 2R, hence |x−y| ≥ |x|/4 and
|T₂| ≤ 4^s(∫ψ_Rdµ)∫_{|x|>2R}|x|^{−s}dµ ≤ 8^s(∫ψ_Rdµ)∫_{|x|>2R}(1+|x|)^{−s}dµ.
* T₁: H(x,y) = ½[ψ_{2R}(x)(ψ_R(y)−ψ_R(x)) + ψ_R(x)(ψ_{2R}(x)−ψ_{2R}(y))], so |H| ≤ (3/(2R))|x−y|, and
H = 0 unless x, y ∈ B̄(0,3R). For any δ > 0, splitting at |x−y| = δR and using F1,
|T₁| ≤ (3/(2R))[µ(B̄(0,3R))·sΛδR + (δR)^{1−s}µ(B̄(0,3R))²].
*Doubling radii.* M(r) := µ(B(0,r)). If M(4^{ℓ+1}) > 16^sM(4^ℓ) for all ℓ ≥ ℓ₀ with M(4^{ℓ₀}) > 0, then
M(4^ℓ)4^{−ℓs} increases by a factor > 4^s at each step, contradicting M(r) ≤ Λr^s. Hence there are
R_j = 4^{ℓ_j} → ∞ with M(4R_j) ≤ 16^sM(R_j), M(R_j) > 0. As ∫ψ_Rdµ ≥ M(R) and µ(B̄(0,3R)) ≤ M(4R):
 Q(R_j) ≤ 8^s∫_{|x|>2R_j}(1+|x|)^{−s}dµ + (3/2)16^s[sΛδ + δ^{1−s}R_j^{−s}µ(B̄(0,3R_j))].
By (10.1) the first term → 0, and R^{−s}µ(B̄(0,3R)) → 0 (for R ≥ R₀,
µ(B̄(0,3R)) ≤ µ(B(0,R₀)) + (1+3R)^s∫_{|x|≥R₀}(1+|x|)^{−s}dµ, so limsup_R R^{−s}µ(B̄(0,3R)) ≤
3^s∫_{|x|≥R₀}(1+|x|)^{−s}dµ → 0 as R₀ → ∞). Hence limsup_j Q(R_j) ≤ (3/2)16^s sΛδ for every δ > 0, so
liminf Q = 0 and ⟨R(φµ),1⟩_µ = 0. ∎

*Remarks on JN2's own proof of Lemma 10.1 (TeX l. 1083–1117), checked:* (i) "Σ_j D_µ(B(0,3R_j)) < ∞"
does follow from (10.1) (Σ_{ℓ≥0}3^{−ℓs}µ(B(0,3^ℓ)) ≤ C_s∫(1+|x|)^{−s}dµ), and only D_µ(B(0,3R_j)) → 0
is needed to choose δ_j; (ii) ψ ≡ 1 "on the support of φ" (not a neighbourhood) is harmless (the extra
near-boundary contribution is ≤ L|x−y|^{1−s}, integrable); (iii) the doubling radii, the 81^s comparison
and the near/far split are correct. No gap affecting W1.

### (c) Nonzero ⇒ infinite mass (s ∈ (1,d))
Suppose µ ≠ 0 is Λ-nice, reflectionless and µ(ℝ^d) < ∞. Then by F1 and |x−y|^{1−s} ≤ 1 for |x−y| ≥ 1,
E(µ) ≤ ∫[∫_{|x−y|<1}|x−y|^{1−s}dµ(y) + µ(ℝ^d)]dµ(x) ≤ (sΛ + µ(ℝ^d))µ(ℝ^d) < ∞.
*Route 1:* (10.2) holds, so [JN2, Prop. 10.2] gives µ = 0; its proof (TeX l. 1124–1147) starts from
"µ finite reflectionless satisfying (10.2)", exactly our situation, and invokes Lemma 10.1, whose
hypotheses hold ((10.1) since µ is finite; uniform diffuseness by (a)).
*Route 2 (self-contained, without Lemma 10.1).*
Step 1. For finite Λ-nice µ and f ∈ Lip_0 with ∫f dµ = 0:
⟨R(fµ),1⟩_µ = ½∬_{ℝ^d×ℝ^d}K(x−y)(f(y)−f(x))dµdµ (absolutely convergent: integrand ≤ L_f|x−y|^{1−s},
E(µ) < ∞). Indeed, apply W2 with θ_n(x) := min(1, max(0, n−|x|)), n large (Ω_n = B̄(0,n−1)); as n → ∞
the Ω_n×Ω_n term tends to the full integral (dominated convergence) and ∫_{ℝ^d∖Ω_n}R(fµ)dµ → 0
(dominated convergence: ∫_{ℝ^d∖Ω_{n₀}}|R(fµ)|dµ < ∞ by W2 and ℝ^d∖Ω_n ↓ ∅).
Step 2. Fix j; with ψ_R as in (b) let c_R := ∫y_jψ_Rdµ/∫ψ_Rdµ (|c_R| ≤ 3R/2) and
f_R(y) := (y_j − c_R)ψ_R(y), so ∫f_Rdµ = 0 and
f_R(y) − f_R(x) = (y_j−x_j)ψ_R(y) + (x_j−c_R)(ψ_R(y)−ψ_R(x)).
Pointwise, K(x−y)(f_R(y)−f_R(x)) → K(x−y)(y_j−x_j) as R → ∞. Domination: the first part is
≤ |x−y|^{1−s}; for the second, if |x| ≤ 4R then |x_j−c_R| ≤ 6R and |ψ_R(y)−ψ_R(x)| ≤ 2|x−y|/R, giving
≤ 12|x−y|^{1−s}; if |x| > 4R then ψ_R(x) = 0, a nonzero term needs |y| < 3R/2, so |x−y| ≥ |x|/2 and
|x_j−c_R| ≤ 2|x| ≤ 4|x−y|, giving ≤ 4|x−y|^{1−s}. Dominant 13|x−y|^{1−s} ∈ L¹(µ×µ). By Step 1 and
reflectionlessness, 0 = ⟨R(f_Rµ),1⟩_µ → ½∬K(x−y)(y_j−x_j)dµdµ, whose j-th component is
−½∬(x_j−y_j)²|x−y|^{−s−1}dµdµ. Summing over j: E(µ) = 0. Since |x−y|^{1−s} > 0 off the diagonal and
(µ×µ)(diagonal) = 0 (no atoms), µ×µ = 0, i.e. µ = 0 — contradiction. ∎

---------------------------------------------------------------------------------------------

## W2 — VALID

Hypotheses: µ Λ-nice (any s ≥ 1; the argument works for all s ∈ (0,d) with F1 replaced by local
integrability of |x−y|^{1−s}), f ∈ Lip_0 with ∫f dµ = 0, θ ∈ Lip_0, 0 ≤ θ ≤ 1, θ ≡ 1 on an open U ⊃ supp f,
Ω := θ^{−1}(1). Ω is closed and contained in supp θ, hence compact; U ⊂ Ω; f = 0 off Ω; and
η := dist(supp f, ℝ^d∖U) > 0, so |x−y| ≥ η whenever y ∈ supp f, x ∉ Ω.

*Step 0 (the pairing is well defined).* For admissible ψ, ψ', χ := ψ−ψ' vanishes on a neighbourhood of
supp f; exactly as in W1 (P2), ⟨R(fµ),χ⟩_µ = ∫R(fµ)χ dµ, so ⟨R(fµ),ψ⟩_µ + ∫R(fµ)(1−ψ)dµ does not depend
on ψ (the integrals ∫|R(fµ)||1−ψ|dµ are finite by Step 2). We may take ψ = θ.

*Step 1 (splitting ⟨R(fµ),θ⟩_µ).* With H = H_{f,θ}: on Ω×Ω, H = ½(f(y)−f(x)); on Ω^c×Ω^c, H = 0; on
{x ∉ Ω, y ∈ Ω}, H = ½f(y)θ(x); on {x ∈ Ω, y ∉ Ω}, H = −½θ(y)f(x). The H-integral is absolutely
convergent (F5), so it splits over the four regions; each cross region is individually absolutely
convergent (integrand ≤ ‖f‖_∞η^{−s}, supported in supp θ × supp θ, which has finite µ×µ-measure). The
swap (x,y) ↦ (y,x) and oddness of K give −½∫_{x∈Ω}∫_{y∉Ω}K(x−y)θ(y)f(x) = ½∫_{x∉Ω}∫_{y∈Ω}K(x−y)θ(x)f(y).
Since ∫_{y∈Ω}K(x−y)f(y)dµ(y) = R(fµ)(x) for x ∉ Ω:
 ⟨R(fµ),θ⟩_µ = ½∬_{Ω×Ω}K(x−y)(f(y)−f(x))dµdµ + ∫_{ℝ^d∖Ω}θ R(fµ)dµ.

*Step 2 (∫_{ℝ^d∖Ω}|R(fµ)|dµ < ∞).* Let r_f := max_{supp f}|y| (if supp f = ∅, f ≡ 0). On
(ℝ^d∖Ω) ∩ B(0, 2r_f+η): |R(fµ)| ≤ η^{−s}‖f‖_{L¹(µ)}, and this set has finite µ-measure. For |x| ≥ 2r_f+η:
by ∫f = 0, R(fµ)(x) = ∫[K(x−y) − K(x)]f(y)dµ(y), and for |y| ≤ r_f ≤ |x|/2 the segment [x−y, x] stays at
distance ≥ |x|/2 from 0, so (F3d) |R(fµ)(x)| ≤ s2^{s+1}|x|^{−s−1}∫|y||f(y)|dµ(y), which is µ-integrable
on {|x| ≥ 2r_f+η} by F2.

*Step 3.* ⟨R(fµ),1⟩_µ = ⟨R(fµ),θ⟩_µ + ∫R(fµ)(1−θ)dµ and 1−θ = 0 on Ω, so the last integral is
∫_{ℝ^d∖Ω}(1−θ)R(fµ)dµ; adding the cross term of Step 1 gives ∫_{ℝ^d∖Ω}R(fµ)dµ. The Ω×Ω integral is
absolutely convergent: |K(x−y)(f(y)−f(x))| ≤ L_f|x−y|^{1−s}, Ω compact, F1. ∎
(The sign conventions were also checked on atomic measures, `checks.py` C5.)

---------------------------------------------------------------------------------------------

## W3 — VALID (matrix virial identity 𝔼 = −2N)

Hypotheses as stated. Preliminaries: m ∈ C (barycentre of the probability measure µ|_C/µ(C) on the
closed convex set C), so for y ∈ C and |x−p| ≥ ρ₂ ≥ 2ρ₁ every z on [m,y] satisfies |x−z| ≥ |x−p|/2 (F4)
and, by F3(d),
 (3.1) |K(y−x) − K(m−x)| ≤ s2^{s+1}|y−m||x−p|^{−s−1} ≤ s2^{s+2}ρ₁|x−p|^{−s−1};
∫_far|x−p|^{−s−1}dµ = I(p,ρ₂) < ∞ (F2). Hence G is well defined on C, |G(y)| ≤ s2^{s+1}|y−m|I(p,ρ₂), and
all integrals below over C × {|x−p| ≥ ρ₂} converge absolutely.

*Test functions.* ε := (ρ₂−ρ₁)/4 > 0, θ₁(y) := min(1, max(0, (ρ₁+ε−|y−p|)/ε)),
θ(x) := min(1, max(0, (ρ₁+3ε−|x−p|)/ε)), f_j(y) := (y_j−m_j)θ₁(y) (j = 1,…,d). Then f_j ∈ Lip_0,
supp f_j ⊂ B̄(p,ρ₁+ε); θ ∈ Lip_0, 0 ≤ θ ≤ 1, θ ≡ 1 on B(p,ρ₁+2ε) (a neighbourhood of supp f_j);
Ω := {θ = 1} = B̄(p,ρ₁+2ε). Since ρ₁+3ε < ρ₂, supp µ ∩ {ρ₁ < |x−p| < ρ₂} = ∅ and µ(ℝ^d∖supp µ) = 0:
µ|_Ω = µ|_C, µ|_{ℝ^d∖Ω} = µ_far, and f_j = (y_j−m_j)1_C µ-a.e.; in particular ∫f_jdµ = 0 by definition of m.

*Identity.* Reflectionlessness and W2 give
 0 = ½∬_{C×C}K(x−y)(y_j−x_j)dµdµ + ∫_far R(f_jµ)dµ.
The first term is −½∬_{C×C}(x−y)(x_j−y_j)|x−y|^{−s−1}dµdµ = −½𝔼e_j. For x ∈ supp µ_far, using
∫_C(y_j−m_j)dµ = 0 and K(x−y) − K(x−m) = −[K(y−x) − K(m−x)],
 R(f_jµ)(x) = ∫_C[K(x−y) − K(x−m)](y_j−m_j)dµ(y) = −∫_C[K(y−x) − K(m−x)](y_j−m_j)dµ(y).
By (3.1) and Fubini, ∫_far R(f_jµ)dµ = −∫_C G(y)(y_j−m_j)dµ(y) = −Ne_j. Hence 𝔼e_j = −2Ne_j for every j,
i.e. 𝔼 = −2N. ∎

Remarks. (i) Numerically, for atomic measures with a gap (diagonal removed) one has exactly
𝔼 + 2N = −2[⟨R(f_jµ),1⟩]_j, residual 2·10^{−12} (`checks.py` C5) — confirms all signs. (ii) Neither s ≥ 1
nor ρ₂ ≥ 2ρ₁ is essential for the identity (only for the constants in (3.1)).

---------------------------------------------------------------------------------------------

## W4 — VALID (c₄ = s(s+1)2^{2s+1} exactly as claimed)

Take traces in W3. tr 𝔼 = ∬_{C×C}|x−y|^{1−s}dµdµ = E(µ|_C) ≥ (2ρ₁)^{1−s}µ(C)² (s ≥ 1, |x−y| ≤ 2ρ₁ on C).
By (3.1) and ∫_C|y−m|²dµ = ∫_C|y−p|²dµ − µ(C)|m−p|² ≤ ρ₁²µ(C):
 |tr N| = |∫_C G(y)·(y−m)dµ(y)| ≤ s2^{s+1}I(p,ρ₂)∫_C|y−m|²dµ ≤ s2^{s+1}I(p,ρ₂)ρ₁²µ(C).
Hence (2ρ₁)^{1−s}µ(C)² ≤ E(µ|_C) = 2|tr N| ≤ s2^{s+2}I(p,ρ₂)ρ₁²µ(C), and dividing by µ(C) > 0:
 µ(B̄(p,ρ₁)) ≤ s2^{s+2}·2^{s−1}ρ₁^{s+1}I(p,ρ₂) = s2^{2s+1}ρ₁^{s+1}I(p,ρ₂).
F2 gives I(p,ρ₂) ≤ (s+1)S(p,ρ₂)/ρ₂, and S ≤ Λ (F0). ∎
By-product used below: I(p,ρ₂) > 0 (since µ(C) > 0).

---------------------------------------------------------------------------------------------

## W5 — VALID (with the smaller constant c₅' = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1) ≤ c₅)

*Linearisation.* A := ∫_far DK(m−x)dµ(x) (absolutely convergent, ‖DK(m−x)‖ ≤ s2^{s+1}|x−p|^{−s−1};
symmetric). By linearity of absolutely convergent integrals,
R(y) := G(y) − A(y−m) = ∫_far[K(y−x) − K(m−x) − DK(m−x)(y−m)]dµ(x), and F3(d) on the segment
{z−x : z ∈ [m,y]} (|z−x| ≥ |x−p|/2) together with F2 give
 (5.1) |R(y)| ≤ ½s(s+1)2^{s+2}|y−m|²∫_far|x−p|^{−s−2}dµ ≤ s(s+1)2^{s+1}(I/ρ₂)|y−m|², I := I(p,ρ₂).
So N = AM + Err with Err := ∫_C R(y)(y−m)^T dµ(y).

*Test matrix.* Let Me_i = λ_ie_i (orthonormal), fix an integer k with s+1 < k ≤ d. If λ_k = 0 there is
nothing to prove; otherwise X := Σ_{i≤k}λ_i^{−1}e_ie_i^T ⪰ 0, ‖X‖ = λ_k^{−1}, P := Σ_{i≤k}e_ie_i^T. Since
v^T𝔼v = ∬_{C×C}(v·(x−y))²|x−y|^{−s−1} ≥ 0, 𝔼 ⪰ 0 and tr(X𝔼) ≥ 0; by W3, tr(XN) ≤ 0. Further
tr(XAM) = tr(AMX) = tr(A·Σ_{i≤k}e_ie_i^T) = tr(PA), and by F3(b) and F4 (|m−x| ≤ (3/2)|x−p|)
 tr(PA) = ∫_far tr(P·DK(m−x))dµ(x) ≥ (k−s−1)∫_far|m−x|^{−s−1}dµ ≥ (k−s−1)(2/3)^{s+1}I.
Therefore, with (5.1) and ∫_C|y−m|³dµ ≤ 2ρ₁∫_C|y−m|²dµ ≤ 2ρ₁³µ(C):
 (k−s−1)(2/3)^{s+1}I ≤ tr(PA) = tr(XN) − tr(X·Err) ≤ |tr(X·Err)| = |∫_C(y−m)^T X R(y)dµ|
  ≤ λ_k^{−1}∫_C|y−m||R(y)|dµ ≤ λ_k^{−1}s(s+1)2^{s+1}(I/ρ₂)·2ρ₁³µ(C).
Dividing by I > 0 (W4):
 λ_k ≤ c₅'(s,k)(ρ₁/ρ₂)ρ₁²µ(C), c₅'(s,k) := s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1).
Since c₅/c₅' = 4k(s+6)/s > 1, the claimed bound with c₅ = 2^{s+4}(s+1)(s+6)(3/2)^{s+1}k/(k−s−1)
follows. ∎

*Sharper form (bonus, not needed).* Cauchy–Schwarz instead of ‖X‖:
|tr(X·Err)| ≤ (tr XM)^{1/2}(∫R^TXR dµ)^{1/2} ≤ √k·λ_k^{−1/2}(∫_C|R|²dµ)^{1/2}
≤ √k·λ_k^{−1/2}s(s+1)2^{s+1}(I/ρ₂)·2ρ₁²µ(C)^{1/2} (using ∫|y−m|⁴ ≤ 4ρ₁²∫|y−m|² ≤ 4ρ₁⁴µ(C)), whence
λ_k ≤ k·c₅'(s,k)²(ρ₁/ρ₂)²ρ₁²µ(C) — quadratic in ρ₁/ρ₂.
Interpretation (as claimed): with k = ⌊s⌋+2, the cluster µ|_C lies, in the L²(µ) sense, within
O((ρ₁/ρ₂)^{1/2}ρ₁) (even O((ρ₁/ρ₂)ρ₁) by the sharper form) of an affine plane of dimension ⌊s⌋+1 through m.

---------------------------------------------------------------------------------------------

## W6 — VALID

Standing hypotheses (implicit in (a), explicit in (b)): µ Λ-nice and reflectionless for R^s, s ≥ 1.

*(a)* If µ(B̄(p,t)) = µ(B̄(p,ρ)) for all t ∈ [ρ,Γρ), then µ({ρ < |x−p| ≤ t}) = 0 for all t < Γρ, hence
µ({ρ < |x−p| < Γρ}) = 0, so this open annulus misses supp µ. W4 with ρ₁ = ρ, ρ₂ = Γρ ≥ 2ρ and
µ(B̄(p,ρ)) > 0 gives µ(B̄(p,ρ)) ≤ c₄ρ^{s+1}S(p,Γρ)/(Γρ), i.e. D(p,ρ) ≤ (c₄/Γ)S(p,Γρ). ∎

*(b)* Monotonicity: a_k ≤ b_k < a_{k+1}; for j ≥ 2, a_j > b_{j−1} ≥ 0 and a_{j+1} ≥ λb_j ≥ λa_j > a_j;
a_j → ∞ (a_{j+1} ≥ λb_j, b_j → ∞). Hence for each k, supp µ ∩ {b_k < |x−p| < a_{k+1}} = ∅ (points there
are outside every shell j ≤ k since |x−p| > b_k ≥ b_j, and inside none with j ≥ k+1 since
|x−p| < a_{k+1} ≤ a_j). For k ≥ 1 with b_k > 0 put D_k := µ(B̄(p,b_k))/b_k^s ≤ Λ (for k ≥ 2, b_k ≥ a_k > 0;
if b₁ = 0 then µ(B̄(p,b₁)) = µ({p}) = 0).
*Claim:* D_k ≤ q·sup_{j>k}D_j with q := c₄β^s/λ < 1, for every k ≥ 2 (and k = 1 if b₁ > 0).
If µ(B̄(p,b_k)) = 0 this is trivial. Otherwise W4 applies with ρ₁ = b_k, ρ₂ = a_{k+1} ≥ λb_k ≥ 2b_k:
µ(B̄(p,b_k)) ≤ c₄b_k^{s+1}S(p,a_{k+1})/a_{k+1}. For τ ≥ a_{k+1} choose j ≥ k+1 with a_j ≤ τ < a_{j+1};
then µ(B̄(p,τ)) ≤ µ(B̄(p,b_j)) (no mass in (b_j, a_{j+1})) and τ ≥ a_j ≥ b_j/β, so
D(p,τ) ≤ β^sD_j. Thus S(p,a_{k+1}) ≤ β^s sup_{j>k}D_j and D_k ≤ c₄(b_k/a_{k+1})β^s sup_{j>k}D_j ≤
q sup_{j>k}D_j.
*Conclusion:* σ_k := sup_{j≥k}D_j ∈ [0,Λ] satisfies σ_k ≤ qσ_{k+1} ≤ qσ_k for k ≥ 2, so σ_k = 0. Hence
µ(B̄(p,b_k)) = 0 for all k ≥ 2, and b_k → ∞ gives µ = 0. ∎
(Remark: λ ≥ 2 is automatic, since c₄β^s ≥ c₄ ≥ 16 for s ≥ 1.)

---------------------------------------------------------------------------------------------

## W7 — VALID (inequality even with s(s+1)2^{s+4} in place of s(s+1)2^{s+6}; (i), (ii) as claimed)

Setting as stated; write ψ(x) = g(|x−p|), g(r) := min(1, max(0, 2−r/ρ)): g is non-increasing,
(1/ρ)-Lipschitz, g = 1 on [0,ρ], g = 0 on [2ρ,∞). ∫ψdµ ≥ µ(B̄(p,ρ)) > 0, so m is defined, and |m−p| < 2ρ
(ψ > 0 only on B(p,2ρ)). f(y) := (y−m)ψ(y) (vector, components f_j ∈ Lip_0, ∫f_jdµ = 0). Take
θ(x) := min(1, max(0, (ρ₂/2 + ρ − |x−p|)/ρ)): θ ∈ Lip_0, 0 ≤ θ ≤ 1, {θ = 1} = Ω = B̄(p,ρ₂/2), and θ ≡ 1
on B(p,ρ₂/2) ⊃ B(p,4ρ), a neighbourhood of supp f_j ⊂ B̄(p,2ρ).

*Identity.* Apply W2 to each f_j, take the j-th component and sum over j ("trace"):
 0 = ½∬_{Ω×Ω}K(x−y)·(f(y)−f(x))dµdµ + Z,  Z := ∫_{ℝ^d∖Ω}[∫K(x−y)·f(y)dµ(y)]dµ(x).
Algebra: f(y)−f(x) = ½(ψ(x)+ψ(y))(y−x) + ½(ψ(y)−ψ(x))(x+y−2m), so
 K(x−y)·(f(y)−f(x)) = −½(ψ(x)+ψ(y))|x−y|^{1−s} + ½(ψ(y)−ψ(x))K(x−y)·(x+y−2m),
which equals −ψ(x)|x−y|^{1−s} where ψ(x) = ψ(y). With V := ½∬_{Ω²∩{ψ(x)=ψ(y)}}ψ(x)|x−y|^{1−s}dµdµ and
Y := ½∬_{Ω²∩{ψ(x)≠ψ(y)}}K(x−y)·(f(y)−f(x))dµdµ the identity reads V = Y + Z. Since ψ ≡ 1 on B̄(p,ρ) and
the integrand of V is ≥ 0: V ≥ ½E(µ|_{B̄(p,ρ)}) ≥ ½(2ρ)^{1−s}µ(B̄(p,ρ))² (s ≥ 1).

*Lemma 7.1.* |ψ(y)−ψ(x)|·|x+y−2m| ≤ 9|x−y| for all x, y (when |m−p| ≤ 2ρ).
Proof: symmetric in x,y; assume ψ(y) > ψ(x), a := |y−p|, b := |x−p|. Then a < b, a < 2ρ, b > ρ, and
max(a,ρ) ≤ min(b,2ρ); u := min(b,2ρ) − max(a,ρ) ∈ [0,ρ], u ≤ b−a, and
ψ(y)−ψ(x) = g(max(a,ρ)) − g(min(b,2ρ)) ≤ u/ρ. Also |x+y−2m| ≤ a+b+4ρ = (b−a) + (2a+4ρ) < (b−a) + 8ρ.
Hence the product is ≤ (u/ρ)(b−a) + 8u ≤ 9(b−a) ≤ 9|x−y|. ∎ (Numerically the sup of the ratio is
≈ 7.96 < 9, `checks.py` C4.)

*Bound on Y.* Dropping the non-positive first part and using Lemma 7.1:
Y ≤ ½∬_{Ω²∩{ψ≠ψ}}½|ψ(y)−ψ(x)||x−y|^{−s}|x+y−2m| ≤ ½∬_{Ω²∩{ψ≠ψ}}(9/2)|x−y|^{1−s} = (9/4)X.

*Bound on Z.* For |x−p| > ρ₂/2 ≥ 4ρ, by ∫(y−m)ψdµ = 0,
∫K(x−y)·f(y)dµ(y) = ∫[K(x−y) − K(x−m)]·(y−m)ψ(y)dµ(y); for y ∈ B(p,2ρ) and z ∈ [m,y] ⊂ B(p,2ρ),
|x−z| ≥ |x−p|−2ρ ≥ |x−p|/2, so |K(x−y)−K(x−m)| ≤ s2^{s+1}|x−p|^{−s−1}|y−m| (F3d). With F2
(∫_{|x−p|>ρ₂/2}|x−p|^{−s−1}dµ ≤ I(p,ρ₂/2) ≤ 2(s+1)S(p,ρ₂/2)/ρ₂) and
∫|y−m|²ψdµ ≤ ∫|y−p|²ψdµ ≤ 4ρ²µ(B(p,2ρ)):
 |Z| ≤ s2^{s+1}·2(s+1)(S(p,ρ₂/2)/ρ₂)·4ρ²µ(B̄(p,2ρ)) = s(s+1)2^{s+4}ρ²µ(B̄(p,2ρ))S(p,ρ₂/2)/ρ₂.
Altogether ½(2ρ)^{1−s}µ(B̄(p,ρ))² ≤ ½E(µ|_{B̄(p,ρ)}) ≤ (9/4)X + s(s+1)2^{s+4}ρ²µ(B̄(p,2ρ))S(p,ρ₂/2)/ρ₂,
which implies the claimed inequality (constant 2^{s+6}). ∎

*Consequences.* Notation µ₁ := µ(B̄(p,ρ)), D := D(p,ρ), S' := S(p,ρ₂/2), A := Ω∖B̄(p,ρ), m_A = µ(A), and
c_E := s(s+1)2^{s+6} (the claimed constant; with ours, 2^{s+4}, everything improves by 4). If
ψ(x) ≠ ψ(y) then x ∈ A or y ∈ A (ψ ≡ 1 on B̄(p,ρ)), so X ≤ 2∫_A∫_Ω|x−y|^{1−s}dµ(y)dµ(x). Also
B̄(p,2ρ) ⊂ Ω, so µ(B̄(p,2ρ)) ≤ µ₁ + m_A.
(i) For x ∈ Ω, Ω ⊂ B̄(x,ρ₂), so ∫_Ω|x−y|^{1−s}dµ(y) ≤ sΛρ₂ (F1) and X ≤ 2sΛρ₂m_A. Under the hypothesis,
(9/4)X ≤ (9/2)sΛρ₂·(2^{1−s}/(36s))(ρ/ρ₂)(D/Λ)µ₁ = (1/8)2^{1−s}ρDµ₁ = (1/8)(2ρ)^{1−s}µ₁², and
m_A ≤ µ₁/288 (ρ/ρ₂ ≤ 1/8, D ≤ Λ, 2^{1−s}/s ≤ 1). Hence (3/8)(2ρ)^{1−s}µ₁² ≤ c_E(289/288)ρ²µ₁S'/ρ₂, i.e.
D ≤ (8/3)(289/288)2^{s−1}c_E(ρ/ρ₂)S' = (289/108)·2^{2s+5}s(s+1)(ρ/ρ₂)S' < s(s+1)2^{2s+7}(ρ/ρ₂)S',
within the claimed s(s+1)2^{2s+8}(ρ/ρ₂)S'. ∎
(ii) (K₀ > 0 is forced: for x ∈ Ω∖B̄(p,ρ) the integral is ≥ ∫_{B̄(p,ρ)}|x−y|^{1−s}dµ > 0.) X ≤ 2m_AK₀ρD, so
(9/4)X ≤ (9/2)K₀ρD·2^{1−s}µ₁/(18(K₀+1)) ≤ ¼(2ρ)^{1−s}µ₁², and µ(B̄(p,2ρ)) ≤ (19/18)µ₁. Hence
¼(2ρ)^{1−s}µ₁² ≤ c_E(19/18)ρ²µ₁S'/ρ₂, i.e. D ≤ (19/18)2^{s+1}c_E(ρ/ρ₂)S' = (19/18)s(s+1)2^{2s+7}(ρ/ρ₂)S'
< s(s+1)2^{2s+8}(ρ/ρ₂)S'. ∎

---------------------------------------------------------------------------------------------

## W8 — VALID (the implication LAL ⇒ growth along a sequence)

Assume LAL with (η, C_*), fix λ ≥ 8 with λ > C_*, a₀ := log(1+η)/log(λ/2), so (λ/2)^{a₀} = 1+η and
0 < a₀ ≤ log2/log4 = ½ < 1 ≤ s. Let µ ≠ 0 be Λ-nice reflectionless and suppose, for contradiction,
µ(B(0,R))/R^{a₀} → 0. Then F(R) := µ(B̄(0,R))R^{−a₀} ≤ 2^{a₀}µ(B(0,2R))(2R)^{−a₀} → 0 as R → ∞.
F is upper semicontinuous on (0,∞) (F0). Pick R₀ with F(R₀) > 0 and T > R₀ with F < F(R₀) on [T,∞);
then sup_{[R₀,∞)}F = max_{[R₀,T]}F is attained at some ρ* ≥ R₀ (usc on a compact set), and
 F(τ) ≤ F(ρ*) for all τ ≥ ρ*, F(ρ*) > 0.
*LAL hypothesis at (p,ρ) = (0,ρ*):* F(λρ*/2) ≤ F(ρ*) means µ(B̄(0,λρ*/2)) ≤ (λ/2)^{a₀}µ(B̄(0,ρ*)) =
(1+η)µ(B̄(0,ρ*)), i.e. µ(B̄(0,λρ*/2)∖B̄(0,ρ*)) ≤ ηµ(B̄(0,ρ*)). So D(0,ρ*) ≤ (C_*/λ)S(0,λρ*/2).
*Upper bound for S:* for τ ≥ λρ*/2, D(0,τ) = F(τ)τ^{a₀−s} ≤ F(ρ*)(λρ*/2)^{a₀−s} (a₀ < s), so
S(0,λρ*/2) ≤ (2/λ)^{s−a₀}F(ρ*)ρ*^{a₀−s} = (2/λ)^{s−a₀}D(0,ρ*).
Hence D(0,ρ*) ≤ (C_*/λ)(2/λ)^{s−a₀}D(0,ρ*) < D(0,ρ*) (as C_*/λ < 1, (2/λ)^{s−a₀} ≤ 1, D(0,ρ*) > 0):
contradiction. Therefore limsup_{R→∞}µ(B(0,R))/R^{a₀} > 0. ∎
Remarks: (1) the argument only needs C_*(2/λ)^{s−a₀} < λ, slightly weaker than λ > C_*; (2) it gives
growth only along a sequence (record radii of F), consistent with the claim; (3) LAL itself is not
proved here (the claim is explicitly conditional).

---------------------------------------------------------------------------------------------

## Numerics (evidence only) — `code_blind/checks.py`, output in `code_blind/checks_output.txt`

* C1–C3 (300 random (d,s,z,h), d ∈ {3,…,6}, s ∈ [1,d−1]): DK formula vs finite differences (rel. err
  3·10^{−9}); ‖DK(z)‖ = s|z|^{−s−1} (err 10^{−15}); D²K[h,h] formula vs second differences (rel. err
  3·10^{−4}, finite-difference noise); sup_{|h|=1}|D²K[h,h]|/(s(s+1)|z|^{−s−2}) = 1.000000; min of
  tr(P·DK)|z|^{s+1} − (k−s−1) over random rank-k projections = −3·10^{−15} (equality when Pẑ = ẑ).
* C4 (Lemma 7.1): random search + hill climbing for sup |ψ(y)−ψ(x)||x+y−2m|/|x−y| with |m−p| ≤ 2ρ:
  ≈ 7.95–7.96 < 9.
* C5 (W2/W3 signs): atomic measure (40 points in B̄(0,1), 60 points with 5 ≤ |x| ≤ 20, d = 4, s = 1.7,
  diagonal removed): max|𝔼 + 2N + 2[⟨R(f_jµ),1⟩]_j| = 2·10^{−12} vs max|𝔼| ≈ 500. For a reflectionless µ
  the bracket vanishes, giving W3.
* C6 (W5 algebra): tr(XAM) = tr(PA) to 10^{−11}.
No numerics bear on the analytic limit arguments (W1, W2 Step 2, W8); those are proved above.

## Comparison with the written proofs
Per the blindness rules I did not read `constructor_*.md`, `audit_*.md`, `AUDIT.md` or `code_*`; the
comparison step of the protocol is left to the coordinator. Points worth comparing: (1) W5 — my
constant c₅' = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1) is smaller than the claimed c₅ by the factor
4k(s+6)/s, and a Cauchy–Schwarz variant gives the quadratic bound λ_k ≤ k·c₅'²(ρ₁/ρ₂)²ρ₁²µ(C);
(2) W7 — the error term holds with s(s+1)2^{s+4} (claimed 2^{s+6}), and the factor 9/4 comes from
Lemma 7.1 after dropping the non-positive part −½(ψ(x)+ψ(y))|x−y|^{1−s}; (3) W1(c) — I give a
self-contained proof via the test functions (y_j−c_R)ψ_R, avoiding [JN2, Lemma 10.1]; (4) W8 — proof
via a record radius of R ↦ µ(B̄(0,R))R^{−a₀}.

---------------------------------------------------------------------------------------------

## Summary of verdicts (level 1, all reconstructed independently)

| claim | verdict | constants / hypotheses |
|---|---|---|
| W1 | VALID | bound sΛδ as stated (quotient read for R with µ(B(0,R)) > 0); [JN2, Lemma 10.1] hypotheses verified and its proof checked; self-contained proofs of the identity and of µ(ℝ^d) = ∞ |
| W2 | VALID | as stated |
| W3 | VALID | as stated (the identity needs neither s ≥ 1 nor ρ₂ ≥ 2ρ₁, only the constants do) |
| W4 | VALID | c₄ = s(s+1)2^{2s+1} exactly; by-product I(p,ρ₂) > 0 |
| W5 | VALID | holds with c₅' = s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1) < c₅; also λ_k ≤ k c₅'²(ρ₁/ρ₂)²ρ₁²µ(C) |
| W6 | VALID | (a) needs the standing hypotheses (µ Λ-nice reflectionless, s ≥ 1), implicit in the statement |
| W7 | VALID | inequality holds even with s(s+1)2^{s+4} (claimed 2^{s+6}); from the claimed inequality, (i) gives D ≤ (289/108)2^{2s+5}s(s+1)(ρ/ρ₂)S and (ii) gives D ≤ (19/18)2^{2s+7}s(s+1)(ρ/ρ₂)S, both within the claimed 2^{2s+8} (a further factor 4 better with 2^{s+4}) |
| W8 | VALID | as stated (conditional on LAL); λ > C_* may be weakened to C_*(2/λ)^{s−a₀} < λ |

No constant had to be enlarged and no hypothesis had to be added beyond the implicit ones listed.
