Curated by Paata Ivanisvili

# Hostile audit of N110, text A9 (Theorem 39, Corollary 40, Proposition 41)

Auditor: hostile auditor no. 1 (also integrator of N110, and hostile auditor of A5). 30 December 2026, begun after 02:22 PT, report finished 02:26 PT.
Audited file: `n110_A9_audit_version.md` = `constructor_A9.md`, md5 736215d8ac0943f7cb22b193d9151971 (frozen 02:19 PT). Read for it: `targets/maximal-sections-cartan/constructor_A.md` (Sections 1 to 4), `constructor_A2.md` (Lemma 8), `constructor_A3.md` (Sections 1 to 4), `constructor_A4.md`, `constructor_A5.md`, `code_A/r26_slices.py`. No blind reconstruction was read. Own programs: `n110_A9_audit_code/`.

## Verdict per claim

| Claim | Verdict |
|---|---|
| Theorem 39, dim E = 14 (Sp(3)) | **VALID**, given C1, C2, C3, C4 (verified folder `maximal-sections-cartan`) |
| Theorem 39, dim E = 26 (F₄) | **VALID**, given C1, C2, C3, C5; the new exact computation was repeated with an own program |
| Lemma 42 (Borell) and (3.1) | **VALID** |
| Corollary 40 (no exceptions any more) | **VALID**, given A5, Corollary 28 |
| Proposition 41 (uniqueness and continuity of the largest section if P_K is constant) | **VALID** |
| Remark 2 in Section 4 | cosmetic error (issue 1) |

**So the exceptional case in Theorem 1.4 (b) of the paper `constant-maximal-sections-symmetry` and in item (ix) of the sheet can be removed.** The proof for dim E = 26 uses exact computer algebra. The question of the source is not touched.

## What was checked

| Place | What I checked | Result |
|---|---|---|
| (1.1), (1.2) | fibres of projection and section over y; {(ξ,η,y)} is a convex set and ξ(η,y) its upper function, so ξ is concave in all variables and √z is a geometric mean of ξ ∓ √3η | right |
| Linear relation, F ≠ 0 | N_E lies in the closed chamber (gK = K, x regular); test function f₁ linear on the chamber, so the boundary integrand is 0; ρ̄ = ∫ρ_y^{3m+1}dy is Lipschitz (abs(∇ρ_y) ≤ √3ρ_y); the Radon transform on S^{3m+1} gains 3m/2 derivatives; 1 + 3m/2 > m + ½; ℓ_m(1) = 1; N is even in s because A_K is even and M_K is constant | right |
| (1.3) | the inequalities of C4 (Lemma 25) and C5 (Lemma 30) are inequalities for each slice with the same constant U | right |
| Sections near q | the part (p−k)^{m/2−1} is an exact polynomial; for the part (k−p)_+ the bound C T^m(p^{-1} + p^{-1-m/2})p^m has a constant that depends only on max abs(η) and on ε; the domain {(p,η,y)} is bounded, so dominated convergence applies | right |
| Maximum | a(0,·) is even with a(0,·)^{1/(d−1)} concave; t(ε) = O(ε); τ (and τ₀, τ₁) is one number for all slices, defined by the integrals over Ω | right |
| m = 4 | all steps of C4, Section 6: convexity pointwise in (η,y); integration by parts in η for a.e. y (z Lipschitz, zero at η_±(y)); (i), (ii) slice by slice; Cauchy–Schwarz on Ω; 400/729·√(13/5) = 0.885 | right |
| m = 8, unchanged steps | (5.2)–(5.4), (6.1) of C5 use only linearity, pointwise polynomial inequalities, Lemma 31 (a) and Cauchy–Schwarz | right; the maximum z_m occurs only in Lemma 31 (b), (c), as the text says |
| Lemma 42 | level sets, sign pattern −,+,−; the case h_max > ς gives only one change of sign and is excluded by the two moments; three-term function positive between its zeros | right |
| (3.1) | exponents 20, 22, 24 and 18, 22, 24; telescoping products; every factor > 1 ((22+n)³ − (18+n)(24+n)² = 12n + 280); limits 92/77 and 1.7356 | right |
| ϑ | abs(𝒥) ≤ ∫abs(η)ρ since 386 ≤ 421, 8712/5 ≤ 11286/5, 2112 ≤ 3168; ∫η²ρ ≤ 55.7233∫z^{12} | right |
| New (6.2) | own exact computation: best constants 6.505, 11.464, 43.586 (text 6.6, 11.5, 47); total 13.582 < 13.6 < 14 | right |
| Section 4 | the exception of A5, Corollary 28 (b) is exactly the case of Theorem 39 (b) | right |
| Proposition 41 | S_K + S_{−K} = const·σ, so S_K ≤ Cσ; equality in Brunn–Minkowski for sections of equal volume gives translates; the lateral surface of the cylinder has positive measure (d ≥ 3) and all its normals are orthogonal to w; continuity by upper semicontinuity | right |

**Numerical test with an own program** (`own_random.py`, 400 random families of slices, dim F from 0 to 20, also with corners): the right side of the relation divided by (P_K − A_K)(q) is at most 0.390 for m = 4 and 0.363 for m = 8 (the proof gives 0.885 and 0.970); the quotients in (3.1) are at most 1.088 and 1.302.

## Issues

1. **Cosmetic.** Section 4, Remark 2, count of variables. Replace the first sentence by: "If Γ is transitive on S(E), then K is described by a function of dim F variables; if the orbits have codimension one in S(E), by a function of 1 + dim F variables."
2. **Cosmetic.** Section 5, Consequence 2, last sentence: "through every point p of ℝ^d there pass largest sections" should be "for every point p the hyperplane of some largest section passes through p (for p in the interior of K: the section itself)".
3. **For the ledger.** Theorem 39 depends on C1 to C5. These texts have a hostile audit and a blind reconstruction each. A mistake there would also affect Theorem 39.

## The points that decide the validity (own derivation)

*Why the slices do not disturb the proof.* In C4 and C5 the unknown is the pair (quadratic or higher functionals of the arc) → number. All of them are of the form Φ = ∫φ(z,η,ξ′)dη with fixed φ, or the maximum over one number t of such an integral. For K ⊂ E ⊕ F every quantity is the integral of the same Φ over y ∈ F_K, *before* the maximum over t is taken, and the same number t = τε serves all slices. So the proof needs only: linear identities (they survive integration), pointwise inequalities, and the Cauchy–Schwarz inequality on the larger measure space Ω. The only step that is not of this type is z_m∫z^k ≤ C∫z^{k+1}, because z_m would become a function of y; it is replaced by ∫z^{10}∫z^{12} ≤ γ₁(∫z^{11})², which is a statement about one concave function on Ω. Its constant grows with dim F but stays below 92/77.

*Why the relation holds with F ≠ 0.* Only P_K = c₂ on S(E) is used, tested against χ_ϱ on S(E); the boundary integrand f₁(N_E) − ⟨∇f₁(x),N_E⟩ vanishes almost everywhere, since x and N_E are in the same closed chamber.

## Text for the paper `constant-maximal-sections-symmetry` (merger bc-027c1b77)

Smallest change that is correct: keep Theorem 1.4 as it is, and replace the paragraph after it ("For F = {0} the exceptional case in (b) has been settled in [N110] …") by

> The exceptional case in (b) has been settled in \cite{N110}: $K$ is a ball there, too, for every $F$. (This is not proved in the present paper. For $F=\{0\}$ and for $F\ne\{0\}$ the proof compares terms of order $4$ for $Sp(3)$ and of order $8$ for $F_4$; for $\dim E=26$ it uses exact computer algebra. For bodies near a ball see \cite[Theorem~3]{CPMS}.) So \emph{if $\dim E\ge3$ and a convex body $K\subset\R^d$ with constant $P_K$ and $M_K$ is invariant under a closed group $\Gamma\subset O(E)$ with an orbit of codimension at most one in $S(E)$, then $K$ is a ball.} For $E=\R^d$ and $d\ne5$ this was known.

In Section 11 delete question (2) or replace it by: "For $Sp(3)$ and $F_4$ the hypothesis on all of $S(E)$ is used in \cite{N110}. Is it sufficient that $P_K-M_K$ is constant near one orbit?" In comment (4) of Section 1.2 add at the end: "(They are treated in \cite{N110} with terms of higher order.)" In the bibliography item [N110] add the file `constructor_A9.md` of the folder `targets/constant-maximal-sections-2`.

## Relation to the source; novelty

The question of the source stays open; nothing new for d = 3, 4. New as far as I can tell; Borell's inequality is quoted correctly (C. Borell, Complements of Lyapunov's inequality, Math. Ann. 205 (1973), 323–331; to be cited).
