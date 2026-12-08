STATUS (2026-12-08 08:33 PT): second pass VERIFIED (hostile B + blind B1 + blind B2): first power lower bound µ(B(0,R)) ≥ cR^b for all large R and every s ∈ (1, d−1) (b < (s−1)/(s+3) for s < 2, b < 1/5 at s = 2, explicit for s > 2; along sequences every a < min{(s−1)/2, 1/s}); Light Annulus Lemma for 1 < s < 2. First pass: isolated clusters, gaps, lacunary shells. Question 10.4 (exponent s/2 + ε) open. N055 PARTIAL.

# NOTE — reflectionless-growth (P104-Q3 / N055)

Status: LOCKED NOTE (written by NOTE-WRITER, 2026-12-08). Claims ledger at the end is
maintained by the coordinator; entries from constructors stay "audit pending" until audited.

---------------------------------------------------------------------------------------------

## 1. Source (verbatim)

B. Jaye, F. Nazarov, "Reflectionless measures for Calderón–Zygmund operators II: Wolff
potentials and rectifiability", J. Eur. Math. Soc. 21 (2019), 549–583; arXiv:1507.08329
(TeX: `data/src/P104/main.tex`, lines 1153–1158; arXiv PDF p. 28). Cited below as [JN2].
Part I: B. Jaye, F. Nazarov, "Reflectionless measures for Calderón–Zygmund operators I:
general theory", J. Anal. Math. (TeX: `data/src/P097/main.tex`), cited as [JN1].

[JN2, §10 "Behaviour at Infinity", Question 10.4, p. 28 of the arXiv PDF]:

> **Question 10.4.** Suppose that µ is a Λ-nice reflectionless measure for the s-Riesz
> transform with s∈(1,d−1). If µ≠0, does there exist ε>0 such that
>   µ(B(0,R)) ≥ R^{s/2+ε} for all sufficiently large R>0?
> We would be especially interested if one could answer this question with ε=s/2.

Context sentences [JN2, §10, p. 25]:

> "The growth of a reflectionless measure at infinity is something we do not yet understand
> particularly well. [...] there is a hope that studying the behaviour of reflectionless
> measures at infinity could help shed some light on Question 1.2."
> "In this section, we make some elementary remarks about the behaviour of reflectionless
> measures at infinity in order to introduce a couple of simple ideas."

Numbering: the catalogue entry (`catalog/papers/P104.md`) calls the finite-energy result
"Prop. 10.3" and the question "Remark 10.5". In the TeX/arXiv version the numbering is
Lemma 10.1 (p. 25), Proposition 10.2 (p. 27), Remark 10.3 (p. 28), Question 10.4 (p. 28).
We use the TeX numbering throughout.

Openness: `catalog/openness/B_riesz.md`, entry P104-Q3: STILL OPEN (none of the 15 citing
works addresses it; searches 2026-12-06). `problems.yaml` N055: STILL OPEN.
Related: Question 1.2 of [JN2] (= catalogue P092-Q2 / P104-Q1, problem N052, PARTIALLY
SOLVED): is every nonzero nice reflectionless measure for R^s, s∈(0,d), s∉Z, equal to 0, and
for integer s a multiple of H^s on an s-plane?

## 2. Definitions (from [JN2, §2] and [JN1, §3–§4]) and the precise statement

Throughout d ≥ 3, s ∈ (1, d−1), and

  K(x) = x / |x|^{s+1}      (the s-Riesz kernel; R^s is the CZO with kernel K; it is
                             a CZ kernel with smoothness exponent α = 1).

"Measure" = non-negative locally finite Borel measure [JN2, §2.1, p. 5].

* **Λ-nice** [JN2, §2.1, p. 5]: "µ(B(x,r)) ≤ Λr^s for every ball B(x,r) ⊂ R^d."
* **Diffuse** [JN2, §2.3, p. 7]: (x,y) ↦ |x−y|^{1−s} ∈ L¹_loc(µ×µ). (Λ-nice ⇒ diffuse:
  ∫_{B(x,r)}|x−y|^{1−s}dµ(y) ≤ sΛr for s>1.)
* **Restricted growth at infinity** [JN2, §2.3, p. 7]: ∫_{|x|≥1}|x|^{−s−α}dµ(x) < ∞
  (here α = 1; automatic for Λ-nice measures).
* **Pairing** [JN2, §2.3, p. 7]: for f, φ ∈ Lip_0(R^d) (compactly supported Lipschitz),
    ⟨T(fµ),φ⟩_µ = ∬ K(x−y) H_{f,φ}(x,y) dµ(x)dµ(y),  H_{f,φ} = ½[f(y)φ(x) − φ(y)f(x)].
  If ∫f dµ = 0 and φ is bounded Lipschitz, fix ψ ∈ Lip_0 with ψ ≡ 1 on a neighbourhood of
  supp f and set ⟨T(fµ),φ⟩_µ = ⟨T(fµ),ψφ⟩_µ + ∫ T(fµ)(x)[1−ψ(x)]φ(x) dµ(x), where
  T(fµ)(x) = ∫K(x−y)f(y)dµ(y) for x ∉ supp f (independent of ψ).
* **Reflectionless** [JN2, §2.3, p. 7; JN1 §4]: µ (diffuse, restricted growth) is
  reflectionless for T if ⟨T(fµ),1⟩_µ = 0 for every f ∈ Lip_0(R^d) with ∫f dµ = 0.
  No L²(µ)-boundedness of T is assumed in this definition.
* **Energy** (10.2) [JN2, p. 25]: ∬_{R^d×R^d} |x−y|^{1−s} dµ(x)dµ(y) < ∞.
* **Condition (10.1)** [JN2, p. 25]: ∫_{R^d} (1+|x|)^{−s} dµ(x) < ∞.
* Notation used by the constructors: D(p,t) := µ(B̄(p,t))/t^s, D(t) := D(0,t),
  S(p,t) := sup_{τ≥t} D(p,τ).

Invariances (elementary): if µ is Λ-nice reflectionless, then so are cµ ((cΛ)-nice),
translates, rotations, and dilates µ_r := r^{−s}µ(r·) (same Λ). Changing the centre 0 to p
changes µ(B(0,R)) only by R ↦ R ± |p|, irrelevant for power bounds.

### Precise statements fixed for this target

Let µ ≠ 0 be Λ-nice and reflectionless for R^s, s∈(1,d−1), d≥3.

* **(Q_JN)** [JN's question, literal]: ∃ε>0 ∃R_0: µ(B(0,R)) ≥ R^{s/2+ε} for all R ≥ R_0.
  Since cµ is again nice and reflectionless, the constant in front is irrelevant for ε>0:
  (Q_JN) ⇔ ∃a>s/2, c>0: µ(B(0,R)) ≥ cR^a for all large R. ε may depend on µ.
* **(Q_s)** [ε = s/2 version, interpreted scale-invariantly]: liminf_{R→∞} µ(B(0,R))/R^s > 0
  (positive lower density at infinity). The literal "µ(B(0,R)) ≥ R^s" is not invariant
  under µ ↦ cµ and is not the intended reading.
* **(P_a)** [any power, all large R]: ∃a>0, c>0: µ(B(0,R)) ≥ cR^a for all large R.
* **(P'_a)** [any power, along a sequence]: limsup_{R→∞} µ(B(0,R))/R^a > 0 for some a>0.
* **(U)** [uniform versions]: same with a, c depending only on (d,s,Λ) after normalising
  0 ∈ supp µ and µ(B(0,1)) ≥ 1 (R_0 cannot be uniform without a normalisation).

Interpretation fixed: "for all sufficiently large R" is the target; sequence statements
are recorded as partial progress. Nothing is assumed at infinity beyond Λ-niceness (in
particular neither (10.1) nor (10.2) is assumed; (10.2) forces µ=0 by Prop. 10.2).

## 3. Known results (verified in the sources)

K1. [JN2, Lemma 10.1, p. 25] If µ is reflectionless for a CZO T and uniformly diffuse at
    infinity (∀ε ∃δ: µ(B(0,R))^{−1}∬_{x,y∈B(0,R), |x−y|<δR} (R|x−y|^{s−1})^{−1} dµdµ < ε for
    all large R) and satisfies (10.1), then ⟨T(φµ),1⟩_µ = 0 for all φ ∈ Lip_0 (not only
    µ-mean-zero ones). [JN2] remarks: (10.2) implies uniform diffuseness; "Any Λ-reasonable
    measure is also uniformly diffuse at infinity" (p. 25). The proof uses doubling radii
    R_j = 3^{ℓ_j} with µ(B(0,3R_j)) ≤ 9^s µ(B(0,R_j)).
K2. [JN2, Prop. 10.2, p. 27] For s∈(0,d), the only reflectionless measure for R^s with finite
    energy (10.2) is 0. (Proof: extend the identity to φ = x_j, sum over j.)
K3. [JN2, Remark 10.3, p. 28] The arcsine measure on [−1,1] ⊂ R² has vanishing principal
    value Riesz transform on its support but is not reflectionless (by K2).
K4. [JN2, Prop. 9.2, p. 24] (weak porosity) For s∈(0,d−1] and µ Λ-nice reflectionless: for
    each ε>0 there is λ(ε)>0 such that µ(B(x,r))>εr^s implies a ball B'⊂B(x,3r) of radius λr
    with B'∩supp µ=∅. In particular supp µ is nowhere dense. Via [JN2, Lemma 9.3]:
    µ(B(x,r)) ≥ εr^s ⇒ ∫_{B(x,3r)}|R̄_µ(1)| dm_d > cε m_d(B(x,3r)).
K5. [JN2, Prop. 3.5 & §9.1] No nonzero nice reflectionless measures for s∈(d−1,d)
    (maximum principle for the fractional Laplacian, Lemma 9.1). For s∈(0,1): Prat–Tolsa
    (Menger curvature / positivity; see `problems.yaml` N052).
K6. Integer s ∈ {2,…,d−2}: H^s restricted to an s-plane is nice and reflectionless; growth
    exactly ≍ R^s. So (Q_s) is sharp and no argument may give µ = 0 or growth > R^s.
K7. [JN1, §6–§7] Collapse Lemma (Prop. 6.1), decay lemma (Lemma 6.2), non-degeneracy
    (Lemma 6.4, Cor. 6.5), R̄_µ(1)=0 m_d-a.e. on supp µ (Cor. 6.6), Cotlar-type bound
    sup_δ|R̄_{µ,δ}(1)| ≤ C (Lemma 7.1/Cor. 7.2), Wiener-type lemma (Lemma 7.3: R̄_µ(1)
    a.e. constant ⇒ µ=0); weak limits of uniformly nice reflectionless measures are
    reflectionless ([JN1, §8]; [JN2, Cor. 5.6] for Λ-reasonable measures).
K8. (Immediate from K2; folklore.) A nonzero nice reflectionless µ has µ(R^d)=∞: a finite
    Λ-nice measure has energy ≤ (sΛ+µ(R^d))µ(R^d) < ∞. No power lower bound on µ(B(0,R)),
    neither for all R nor along a sequence, is known to us.

## 4. Case split / sub-questions

S1. (P_a) any power a>0 for all large R. Sub-case (P'_a): along a sequence.
S2. The JN exponent a > s/2 (all R / along a sequence).
S3. (Q_s): positive lower density at infinity (best possible, by K6).
S4. Special classes:
    (a) measures whose support has empty annuli / lacunary shells / uniformly porous
        "shell structure" (gap configurations are the natural slow-growth candidates);
    (b) symmetric measures (µ(−A)=µ(A)): barycentres vanish, virial identities simplify;
    (c) measures in a subspace V (dim V = k ≥ ⌈s⌉): reduce to R^k with the same s
        (the s-Riesz transform restricted to V is the s-Riesz transform of R^k), so one may
        assume supp µ spans R^d; products H^k×ν reduce R^s in R^d to R^{s−k} in R^{d−k};
    (d) cones / dilation-homogeneous measures (µ(tA)=t^aµ(A)): growth exactly t^a; the
        question becomes existence of homogeneous reflectionless cones of degree a<s;
    (e) measures with density w.r.t. m_d: empty class (supp µ nowhere dense, K4);
    (f) d = 3 (only non-integer s∈(1,2)) versus d ≥ 4 (integer s allowed, flat examples).

## 5. Forbidden / false routes

F1. Anything that would also prove µ=0 for integer s (contradicts K6), or µ=0 for all
    non-integer s (= open rigidity problem N052) is suspect; a growth proof must be
    consistent with flat measures having growth exactly ≍R^s and no gaps.
F2. Arguments for s∈(d−1,d) (maximum principle, α≤2 fractional Laplacian) or s∈(0,1)
    (Menger curvature positivity) do not transfer: for s∈(1,d−1), |x|^{1−s} is the Riesz
    potential kernel of order d+1−s ∈ (2,d), superharmonic, no maximum principle.
F3. "Slow growth ⇒ finite energy ⇒ µ=0 (K2)" is false: every nonzero nice reflectionless µ
    is infinite and its energy diverges already near the diagonal when µ has positive local
    density at infinitely many separated places; the heuristic "growth < (s−1)/2 gives a
    contradiction" is not a theorem.
F4. Testing the reflectionless identity with non-compactly supported or non-mean-zero
    monotone fields (e.g. F(x)=x/|x|, F=∇Φ with Φ convex) and concluding by positivity:
    the pairing is undefined (∞−∞) for infinite measures; cut-offs create boundary terms of
    the same order as the main term.
F5. Blow-downs normalised by mass, µ(R·)/µ(B(0,R)), are not uniformly nice/diffuse when
    µ(B(0,R))/R^s → 0, so [JN1, §8] does not apply to them; their limits need not be
    reflectionless. Density-normalised blow-downs R^{−s}µ(R·) are nice and reflectionless
    but tend to 0 exactly in the regime of interest.
F6. Single-scale identities that are invariant under dilation of a homogeneous model
    cannot by themselves exclude a growth exponent: they only give "reverse doubling"
    with constants comparable to the flat case. Energy growth E(B_R) ≳ R^{a} gives only
    µ(B_R) ≳ R^{a−1} (since E(B_R) ≤ 2sΛRµ(B_R)).
F7. Arguments for general CZOs: for the kernel z̄/z² in C, m_2|_{disc} is a finite nonzero
    reflectionless measure; any argument must use Riesz-specific structure
    (e.g. (x−y)·K(x−y)=|x−y|^{1−s}>0).

## 6. Claims ledger

| id | claim | tag | where | audit |
|----|-------|-----|-------|-------|
| L0 | K1–K8 as stated in §3 | [literature] | [JN1], [JN2] | verified against TeX/PDF |
| A1 | Λ-nice ⇒ uniformly diffuse at infinity (δ=ε/(sΛ)); so [JN2, Lemma 10.1] applies to nice µ under (10.1) alone | [proved] | constructor_A.md §2 | pending |
| A2 | Splitting formula (Lemma 3.1) and matrix virial identity 𝔼 = −2N for an isolated cluster (empty annulus) | [proved] | constructor_A.md §3 | pending |
| A3 | Isolated cluster bound: empty {ρ₁<|x−p|<ρ₂}, ρ₂≥2ρ₁ ⇒ D(p,ρ₁) ≤ s(s+1)2^{2s+1}(ρ₁/ρ₂)S(p,ρ₂) | [proved] | constructor_A.md §4 | pending |
| A4 | Isolated clusters are nearly (⌊s⌋+1)-flat: λ_k(M) ≤ C(ρ₁/ρ₂)ρ₁²µ(C) for k>s+1 | [proved] | constructor_A.md §5 | pending |
| A5 | Exact stagnation of µ(B̄(p,·)) only up to ratio c₄Λ/D(p,ρ); rigidity for lacunary thin-shell supports | [proved] | constructor_A.md §6 | pending |
| A6 | Virial inequality with cut-off (no gap); light-annulus lemma in weak form and for diffuse annuli | [proved] | constructor_A.md §7 | pending |
| A7 | Light Annulus Lemma (LAL) ⇒ power growth along a sequence (P'_a), a = log(1+η)/log(λ/2) | [conditional on LAL] | constructor_A.md §8 | pending |
| A8 | Quantitative Lemma 10.1, monotone fields, blow-downs, energy iteration, LAL ⇒ all R | [failed] | constructor_A.md §9 | pending |
| A9 | (P_a), (P'_a) unconditionally, (Q_JN), (Q_s) | OPEN | — | — |
