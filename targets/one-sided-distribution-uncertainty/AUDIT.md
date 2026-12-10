# AUDIT — one-sided-distribution-uncertainty (P004-Q6 / P005-Q6 / N130, f and f̂ small in distribution only on ℝ_−)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 18:20 PT; `constructor_A.md`, 604 lines)
[proved]: Lemma R (layer-cake bound for a decreasing weight against a function small in distribution); Prop. 1.1 (any constant in form (a) must exceed 2π;
K(p) ≥ b₂(p) = 2π sin(π/p′)/(p^(1/p) p′^(1/p′)) in the Morgan form (b); (a) ⟹ (b) with K = C/2 ⟹ (c)); Prop. 1.2 (if f or f̂ vanishes on a left half-line,
(a) holds for every C > 0; log-integral); Prop. 1.3 (a nonzero f ∈ L²(ℝ_+) can have distribution majorant e^(−ψ) for |f̂| on ℝ_− iff ∫ψ/t² < ∞); Prop. 1.4
(no single-scale inequality); **Theorem M = Thm 2.1** (sharp one-sided Morgan theorem with one condition in distribution: if ∫_(−∞)^0 |f|e^(2πη|x|) ≤
C_δ e^((c_p(B)+δ)η^(p′)) — e.g. |f(x)| ≤ Ce^(−B|x|^p) for x < 0, or ∫_(−∞)^(−r)|f| ≤ Ce^(−Br^p) — and |{ξ < 0 : |f̂(ξ)| > C₀e^(−B′t^(p′))}| ≤ t for t ≥ t₀, with
B^(1/p)B′^(1/p′) > b₂(p), then f ≡ 0; all p ∈ (1,∞); b₂(p) cannot be lowered; proof: Jensen's inequality in a half-disc pulled back to the sector of opening
π/p′ adjacent to ℝ_−, plus Lemma R); Lemmas 2.2–2.3; Cor. 2.4 (roles exchanged), Cor. 2.5 (order level 1/p + 1/q < 1), Cor. 2.6 (doubly distributional
with K-localized exceptional sets, constant K·b₂(p)); Rem. 2.7 (Hardy form AA′ > 1, the Gaussian exactly critical); Prop. 3.1 (single-scale quantitative
one-sided Amrein–Berthier construction) and Example 3.3 (its modulation is not controlled by distributional data); Prop. 4.1 (exceptional sets of one side
K-localized around finitely many centres ⟹ (b) with K·b₂(p)); Prop. 4.2 ((LOC′) ⟹ (b) with K²b₂(p)); Rem. 4.3 (separated-shift multipliers impossible,
Ingham) [failed route, obstruction proved]. [heuristic] Rem. 4.4 (Gaussian-atom count suggests (LOC) with K = 1). Open: the localization lemma (LOC),
hence (a), (b), (c) in the doubly distributional case.

## Launched (18:22 PT)
- Hostile audit A (bc-0be89a39…) → `audit_hostile_A.md` (code in `code_hostile_A/`).
- Blind reconstruction A, level 1 (`blind_statements_A.md`: R1 Theorem M, R2 sharpness and lower bounds, R3 trivial case and H² characterization,
  R4 finitely many centres, R5 (LOC′), R6 Ingham obstruction; bc-c89d15ca…) → `blind_reconstruction_A.md` (code in `code_blind_A/`).

## Blind reconstruction A (bc-c89d15ca…, `blind_reconstruction_A.md`), finished 2026-12-09 19:14 PT — recorded by the coordinator
R1 (**Theorem M**) **proved with exactly the sharp constant b₂(p)**, in the pointwise and L¹-tail forms and with the roles of f and f̂ exchanged (Poisson–Jensen on
a sector next to ℝ₋ mapped to a half-disc; the pulled-back harmonic-measure weight is non-increasing beyond a fixed point since p′ > 1, and a rearrangement lemma
gives the same leading log R term as a pointwise bound; spreading the exceptional sets far out only strengthens the bound; Gaussian at the threshold: equality
to ~10⁻¹⁴). R2 proved, (i) even AT the threshold B^(1/p)B′^(1/p′) ≤ b₂(p) (so neither the constant nor the strict inequality can be improved); R3 (i), (ii) proved;
R4 proved (constant BK^(−p) − δ). **R5 needs an extra hypothesis**: f₁, f₂ vanish on (0,∞) and f₂ ∈ L² (as written, the trivial split f₁ = −fχ_(0,∞), f₂ = f makes it
equivalent to the open form (b)); with it, proved. **R6 false as written** (no c depending only on L|J|: q ≡ 1, |J| → 0); **proved with c = (1/L)cot(π/(2L|J|))**
(= |J| × a function of L|J|), so the "in particular" clause holds; L|J| > 1 cannot be dropped (Runge). Independence: five status-table lines of NOTE.md beyond §3
were seen after all proofs were finished (disclosed). Awaiting hostile A.

## Hostile audit A (bc-0be89a39…, `audit_hostile_A.md`), finished 2026-12-09 19:28 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal or serious error.** Theorem M (Steps 1–7, Lemmas 2.2–2.3, half-disc kernel) re-derived: VALID, including the sharp constant b₂(p);
numerics: (J) an identity for the Gaussian (5·10⁻¹⁴) and for P005's Morgan extremals with p ≠ 2 (q = 1.25, 1.5, 1.75; 2·10⁻¹²; ratio exactly sin^q(π/q));
spreading the exceptional sets never beats the concentrated configuration. VALID: Lemma R (sharp), Prop. 1.1(i),(iii), the p ∈ (1,2) reduction, Props 1.2, 1.4,
Rem. 2.8, Prop. 3.1, Rem. 3.2, Prop. 4.1; VALID (minor): Prop. 1.1(ii) (P005 only sketches F → f), Prop. 1.3 (non-monotone ψ), Cor. 2.4–2.6 (γ overloaded),
Rem. 2.7 (arc term exactly 0), Rem. 4.3 (Ingham constant (1/L)cot(π/(2L|J|))). **Moderate:** F1 Prop. 4.2 — use f̂'s own majorant, and (LOC′) must require
f₁, f₂ supported in (−∞, 0] (else the trivial split makes it the open statement (b)); F4 Rem. 4.4 heuristic claims false (γ(x)+γ(x+10) reaches any value
below π; several configurations reach π) — restrict to near-side far atoms uniformly in positions; F6 missing prior art — Dzhrbashyan, Izv. Akad. Nauk
Armyan. SSR Ser. Fiz.-Mat. Nauk 10 (1957), no. 6, Thm 1 and its one-sided remark, plus Lemma R, gives Theorem M with the non-sharp half-plane constant of
Rem. 2.8; F7 Ex. 3.3 closing paragraph is heuristic and its claim "unbounded λ_k is exactly the failure of (LOC)" is false (counterexample given). Novelty:
Theorem M with the sharp constant NEW AS FAR AS WE CAN TELL (sector step new; check Havin–Jöricke pp. 128–137 and Levin, Lectures 24–25 before publication);
Theorem M with the half-plane constant KNOWN IN SUBSTANCE (Dzhrbashyan 1957 + Lemma R); Lemma R, Prop. 1.1, Lemmas 2.2–2.3 KNOWN; Props 1.2–1.4, 3.1 KNOWN IN
SUBSTANCE; Cor. 2.4–2.6, Ex. 3.3, Props 4.1–4.2, Rem. 4.3 NEW (elementary). Stronger form available: (H2) may be replaced by the log-integral condition
limsup_(R→∞) (1/log R)∫₁^R log⁻|f̂(−r)| r^(−q−1) dr > c_p(B) sin^q(π/q).

## Coordinator's verdict (2026-12-09 19:30 PT)
**VERIFIED (hostile audit A + blind reconstruction A, level 1):** if f ∈ L²(ℝ) decays like e^(−B|x|^p) on ℝ₋ (pointwise, or as an L¹ tail) and |f̂| is
majorized in distribution on ℝ₋ by C₀e^(−B′t^(p′)), then f ≡ 0 as soon as B^(1/p)B′^(1/p′) > b₂(p) = 2π sin(π/p′)/(p^(1/p)p′^(1/p′)) (Morgan's one-sided
constant), for every p ∈ (1,∞), and symmetrically with f and f̂ exchanged; the constant is sharp (nonzero examples, pointwise on both sides, for every
B^(1/p)B′^(1/p′) ≤ b₂(p)); consequences: the order-level form, and the doubly distributional problem whenever the exceptional sets of one side are
K-localized around finitely many centres (constant K·b₂(p)); any admissible constant in the e^(Cab) form exceeds 2π; degenerate cases (vanishing on a left
half-line; one-sided H² characterization). Theorem M with the sharp constant: NEW AS FAR AS WE CAN TELL (a non-sharp version is known in substance:
Dzhrbashyan 1957 + layer-cake). **N130 → PARTIAL (modest).** Apply the fixes: F1 (support hypothesis in (LOC′) and the proof of Prop. 4.2), F4 (Rem. 4.4
restricted and the counterexamples mentioned), F6 (cite Dzhrbashyan 1957, the new point is the sharp constant via the sector), F7 (Ex. 3.3 closing paragraph
heuristic, claim removed), the Ingham constant, and the minor fixes. Open: the doubly distributional problem (a)–(c) without localization; the localization
lemma (LOC). Paper: `paper/one-sided-morgan-distribution/` (version 1).
