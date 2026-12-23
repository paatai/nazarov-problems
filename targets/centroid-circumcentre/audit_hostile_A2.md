Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (N121, Theorem 7)

22 December 2026, 04:40–05:02 PT. Audited: `constructor_A2.md`, md5 bffb6d4abbdd7bd8f11ca36fda087281, with `code_A2/two_contacts.py` (7b05dcbf53646db9b5858978ea7a5451) and `code_A2/large_d.py` (8dd911e24670c694b4420b16d27e5333). Read before: sheet N121, `AUDIT.md`, `constructor_A.md`, `audit_hostile_A.md`. No `blind_*` file was opened.

## 1. Verdict

**Theorem 7: VALID.** d ≥ 3, K contains two antipodal points of its circumsphere (equivalently diam K = 2R) ⟹ |g−o| < c_d R; c_d is optimal in this class for every d ≥ 3.

| Claim | Verdict |
|---|---|
| Reduction (2.1), formulas (2.2), (2.3), Proposition 8 | VALID |
| Lemma E, Lemma F, formulas (3.1), (3.2) | VALID |
| (4.1)–(4.5), all estimates of Section 4 | VALID |
| Proposition 9 for 3 ≤ d < 1000 (computation) | VALID; confirmed by an own program that uses another scheme and another arithmetic |
| Proposition 9 for d ≥ 1000 | VALID; the inequality (6.4) confirmed by own interval arithmetic and by a table with nine lines (Section 4) |
| Optimality; strictness | VALID |

No fatal or major issue. Three remarks on wording (Section 5); none of them touches the proof. Novelty: new as far as I can tell (Section 6).

## 2. Line by line

**Section 2.** ε < 9/10 and (2.0) follow from Lemma C (ii) of the first part. *s = 0:* Theorem 3 with p, −p, weights ½, σ = 0, strict for d ≥ 3. *s ≥ ε:* Lemma B with −p gives (d+1)|g| ≤ d h_K(v) − s ≤ d−ε = (d+1)γ; one of the two inequalities is strict in each of the cases h_K(v) < 1, h_K(v) = 1. *0 < s < ε:* polar coordinates in p^⊥ (dimension n = d−1) have the density y^{n−1} = y^{d−2}; ⟨ω,v⟩ = ⟨ω,v−sp⟩ ≤ c. K has interior points, so M_ω has interior points for a set of ω of positive measure; the inequality for K is strict. (2.2): the Jacobian is (1−τ)t₂; B(d−1,2) = 1/(nd), B(d−1,3) = 2/(nd(d+1)), B(d,2) = 1/(d(d+1)). Correct.

**Lemma E.** The two sets M₊∖M ⊂ {ℓ > γ} and M∖M₊ ⊂ {ℓ < γ} are what is needed. The first one is the critical point. For s < γ the part of the triangle with ℓ ≤ γ is conv{(−1,0),(1,0),c_R,c_L}, because ℓ < γ at both ends of the base and ℓ > γ at the apex; all four points are in M. For s ≥ γ (only d = 3, 0.5971 ≤ s < 0.6117) the region {y ≥ 0, not above G₂, ℓ ≤ γ} is the triangle conv{(−1,0),(γ/s,0),c_L}, and γ/s ≤ 1. Correct. The second intersection of G₂ with the circle has −π/2 < −a₂ < π/2, so for s ≥ γ (a₁ = π/2) the case −a₂ ≥ a₁ does not occur. Correct.

**(3.1), (3.2).** Derived again, with cos a sin(a∓φ) = sin a cos(a∓φ) ∓ s and n+1 = d. (3.1) also agrees with a direct integration over the region to 12 digits (d = 3, 4, 5, 10, 30; four values of σ).

**Lemma F.** The sign of ∂e/∂a₁ is that of cos(a₁−φ)−h₊ and a₁−φ ∈ (−π, π/2); similarly for a₂. For a₁* < π/2 the interval (−a₁*, −φ−ψ₂) is not empty since ψ₁ > ψ₂. For a₁* = π/2 the limit at the lower end is 0, not negative; the argument with h₋ − s > 1−ε > 0 repairs this. Correct. (E is not the maximum of e: degenerate triangles give values close to 0. The lemma does not claim it.)

**Section 4.** The two boundary terms in (4.1) are −h_±/(nd). (4.2): chord length 2cos α, sin^{d−2}α(2cos α)^d|dα| = cos^{d−2}a(1+sin a)|da|, and h₊ − dh/n = −(h+ns/d)/n. (4.3) is nd(d+1) times the function of Lemma C, so its left side minus its right side decreases in h. Identity (4.4): derived again, and tested to 12 digits (d = 3, 4, 5, 7, 10). The estimates below it are correct, with these reasons: t = s/(dh) < (1−h)/h < 1; (1−y)^m(1+my) ≤ 1; the products of lower bounds are used only where both factors are ≥ 0; z^{d−3} ≥ h^{d−3} on [h,h₋] and z^{d−3} ≥ h₊^{d−3} on [h₊,h] because d ≥ 3; u(X) ≥ X/r₀ on [0,r₀] because u is concave there.

**(5.1).** For fixed (a₁,a₂) the second derivative in φ is bounded by (d+1)∫_{D₊}|(x,y)|y^{d−2} = ρ. The comparison e_{φ′}(a₁,a₂) ≤ E(φ′) holds because e_{φ′} is a sum of a function of a₁ and one of a₂, each of which has its maximum on the relevant half-line at a_i*(φ′); I checked the four conditions, also for a₁ = π/2. Correct. (iii): the first derivative has the same bound ρ; only φ−φ′ ≤ ψ₂(φ′) is needed. The bound for d ≥ 4 is correct.

**Section 6.** All constants recomputed (exact rational arithmetic, `large_d_own.py`): ε < 0.105 (the left side of (6.1) of the first part is 1.013 at d = 1000 and increases), (6.1)–(6.3), 1.0016, 0.9998, 0.9977, 0.9932, 0.9873, and the coefficients 3.006, 0.4985, 0.9992, 1.498 of (6.4). The two cubic integrals are (h³r₀³/2)·(2−3x+x³)/3 = h³r₀³(1−x)²(2+x)/6 and the same with (x−1)²(x+2)/6. In Case 2 the pairing of X and −X uses that (1+TX)^{n−1} ≥ (1−TX)^{n−1}. The table under (6.5) is correct: 0.1457, 0.1029, 0.0347 on the left, 0.1584, 0.1215, 0.0922 on the right.

**Optimality.** The bodies K_ε of the first part contain (±1,0) and lie in the unit ball, so they are in the class; |g| ≥ c_d cos ε.

**What is used from the first part:** Theorem 3 with σ = 0 (two points ±p), Lemma B, Lemma C. All of it is verified twice already; I read these proofs again and have no objection.

## 3. The computation for 3 ≤ d < 1000: own program

`code_audit_A2/verify_own.cpp`, written from the text before I opened the programs of the constructor. Arithmetic: intervals of double precision numbers, every operation (+, −, ×, /, √) widened outwards by one unit in the last place; no library function except √; h = (d+1)c_d/d is enclosed by certified signs of (4.3), with the integrals ∫cos^m computed by the recurrence for W_m. The scheme is simpler than that of the text:

* (I) L_d(s) > 0 for 0 ≤ σ ≤ σ₁;
* (II) for d ≥ 4 and σ₁ ≤ σ ≤ 1, from (4.2) with the points ±X taken together,
 E/c^{n−1} ≤ (1+s)·[(1−TX₂)^{n−1}+(1+TX₂)^{n−1}]·X₂³/3 − (2/(nd))(h+ns/d)·c·h₊^n(1−TX₁)^n < 0;
* (III) for d = 3 and 0.8 ≤ σ ≤ 1, E < 0 from (3.1), which is elementary for d = 3.

With σ₁ = 0.8 (d = 3), 0.795 (d = 4), 0.75 (5 ≤ d < 500), 0.65 (d ≥ 500) everything is verified for 3 ≤ d ≤ 999 (12 seconds), and also for 1000 ≤ d ≤ 3000 and d = 5000, 10⁴, 3·10⁴, 10⁵. **So for d ≥ 4 the values of E at 33,000 points (step (ii) of the text) are not needed:** two explicit elementary functions of s, with c_d as the only input, are enough. This is a simplification, not a correction.

The programs of the constructor: read completely, run again, same output ("ALL VERIFIED", 0.4246, 32954 points; F ≥ 0.1480, difference ≥ 0.0343). Every comparison is a comparison of whole balls; the condition in (5.1) is tested; the end points in (iii) are taken on the unfavourable side.

## 4. The inequality for d ≥ 1000

(a) *Interval arithmetic.* `large_d_own.py` (exact rational numbers, own exponential function and square root) gives F > 0.140 on the whole range of (6.4) with 1500 boxes, and (6.5) with difference > 0.033.

(b) *An argument without a computer.* Drop the term with e^{−ωx₁} in (6.4); it is positive. The other three terms together increase with K, so K = 0.895 is the worst case. With S = x₁+x₂ and y = 1.3404·σ√(1−σ) it is therefore enough to show

 (∗) 0.9992·(1+x₂/2)/(1+x₂)²·e^{y} + 1.337·x₂³ > (3.0232/S)·e^{−y}, 0 ≤ σ ≤ 3/4.

(κ is 1.0057 in the factor 3.006κ and 0.9987 elsewhere; 1.5·0.895·0.9987·(1−2.1·10⁻⁴) > 1.3404.) Here S and x₂ decrease in σ, y increases up to σ = 2/3 and then decreases, and (1+x/2)/(1+x)² decreases in x. So on an interval [a,b] each quantity can be replaced by its value at one end:

| σ | y ≥ | right side ≤ | first term ≥ | second term ≥ | left − right ≥ |
|---|---|---|---|---|---|
| [0, 0.05] | 0.0000 | 1.5124 | 0.3746 | 1.2372 | 0.0994 |
| [0.05, 0.12] | 0.0653 | 1.4190 | 0.4067 | 1.1030 | 0.0907 |
| [0.12, 0.2] | 0.1508 | 1.3069 | 0.4543 | 0.9560 | 0.1034 |
| [0.2, 0.3] | 0.2397 | 1.2037 | 0.5120 | 0.7825 | 0.0908 |
| [0.3, 0.4] | 0.3364 | 1.1033 | 0.5880 | 0.6209 | 0.1056 |
| [0.4, 0.5] | 0.4153 | 1.0333 | 0.6667 | 0.4724 | 0.1058 |
| [0.5, 0.6] | 0.4739 | 0.9922 | 0.7453 | 0.3380 | 0.0911 |
| [0.6, 0.7] | 0.5086 | 0.9821 | 0.8206 | 0.2195 | 0.0580 |
| [0.7, 0.75] | 0.5026 | 1.0036 | 0.8782 | 0.1670 | 0.0416 |

(The factors 1 ± 2.1·10⁻⁴ in x₁, x₂ are included; every number is rounded in the safe direction, and the last column is the difference of the printed numbers.) So the proof for d ≥ 1000 needs no computer: (6.4) follows from this table, and (6.5) from the six values in the text.

## 5. Attacks, and remarks on wording

*Attacks without success* (`attack_theorem.py`, floating point): (1) the largest |G| over all sets M(a₁,a₂), for d = 3, 4, 5, 8, 20, 100, is c_d, at a₁ = a₂ = arccos h; for a prescribed tilt σ the largest ⟨G,v⟩ is below c_d by about 0.042σ² (d = 3) to 0.0007σ² (d = 100). (2) 40000 random planar convex sets: Φ(M) < 0. (3) Hill climbing over polytopes with two antipodal points in ℝ³ and ℝ⁴: at most 0.5888 (c₃ = 0.5971) and 0.6704 (c₄ = 0.6896). (4) d = 3, s ≥ γ: maximum over a grid of (a₁,a₂) agrees with Lemma F.

*Remarks on wording* (optional):
1. Section 6, Case 1, second item: "TX₂ < 0.0016" gives e^{0.0016} = 1.0016013, not 1.0016. In fact TX₂ < 0.0007, because σ√(1−σ) ≤ 0.385. Replace the number.
2. Section 5 (iii), d = 3: the program uses the point φ′ = arcsin(Sε), not "the last point" of (ii). Both are allowed.
3. Section 5: it could be said that step (ii) is not needed for d ≥ 4 (Section 3 above), and in Section 6 that (6.4) reduces to one variable.

*What the sheet should not say:* that the question for all bodies is settled, or that the theorem covers bodies whose contact points are only close to antipodal.

## 6. Literature and novelty

Searched on 22 December 2026, 04:52–04:56 PT: arXiv (seven searches by abstract), OpenAlex (works citing Scott 1989, Dutkevich 1976, Baronti–Casini–Papini 1997 and Nazarov–Ryabogin–Yaskin 2025), zbMATH, Hexagon (three searches, no hits), three web searches. Croft, Falconer and Guy, A25, say only that the problem "has obvious analogs in three or more dimensions". The known results on the pair (centroid, circumcentre) are planar (Pál, Grünbaum, Eggleston for the diameter; Dutkevich, Scott for the circumradius). The preprint of Myroshnychenko, Ryabogin, Tatarko and Yaskin (arXiv:2611.11635) treats the centroid and the boundary centroid. For bodies with diam K = 2R in dimension d ≥ 3 I found nothing.

**Novelty verdict:** Theorem 7 is new as far as I can tell. For d = 2 the inequality (without strictness) is contained in the theorem of Dutkevich and Scott.

## 7. Wording that I accept for the sheet

```latex
\begin{theorem}[two antipodal contact points]
Let $d\ge3$, and let $K\subset\R^d$ be a convex body that contains two antipodal points of the sphere $\partial B(o,R)$; equivalently,
$\diam K=2R$. Then $|g-o|<c_dR$. The constant $c_d$ is sharp in this class for every $d\ge3$.
\end{theorem}
```

No symmetry is assumed. In the proof one inequality for a function of one variable is checked for 3 ≤ d < 1000 by a computation in interval arithmetic, by two independent programs; for d ≥ 1000 it is proved by hand. The status of N121 stays *partial*. Open: |g−o| ≤ c_dR for all convex bodies, d ≥ 3. A counterexample has no two antipodal contact points and no half-turn symmetry.

## 8. Files

| File | Content |
|---|---|
| `code_audit_A2/verify_own.cpp`, `verify_own.txt` | own verification of Proposition 9, 3 ≤ d ≤ 3000 and four larger d (`g++ -O2 -frounding-math`) |
| `code_audit_A2/large_d_own.py`, `large_d_own.txt` | (6.4), (6.5), the constants of Section 6, the table of Section 4 |
| `code_audit_A2/attack_theorem.py`, `attack_theorem.txt` | attempts to violate the theorem (evidence only) |
