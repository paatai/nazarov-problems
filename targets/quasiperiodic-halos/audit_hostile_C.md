Curated by Paata Ivanisvili

# Hostile audit C: `constructor_B.md` (N223, sets whose thin sections are rare)

Audited file: `constructor_B.md`, md5 728a1c82ab97eb65684ccd790780d320. Audit: 22 December 2026, 02:31–02:58 PT. No `blind_*` file of this round was opened (`blind_statements_C.md`: only its md5 was compared, cd0aae61abd9708a49feb07c19840c91).
Disclosure: the auditor is the author of `blind_reconstruction_B.md`; Proposition 2 of that file is the model of Theorem 1. So Section 2 deserves the most attention in the blind reconstruction.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Tools (1.0)–(1.3); Theorem 1; Lemma 2 | **VALID** |
| Theorem A(i), (ii), Examples 1–4, single-scale form, lattice form | **VALID** |
| Theorem B, for W and for the complement | **VALID** |
| Theorem C; Corollary G | **VALID** |
| Theorem D(i) (polyhedra, c(n)); D(ii) (polynomially bounded o-minimal structures); Lemma 3 | **VALID** |
| Theorem E | **VALID** |
| Theorem F | **VALID** |
| Section 10 (what remains open), Section 11 (comparison) | correct; two credits to add (Section 5) |

No gap was found, and **no fix is required in any proof**. All "large N" conditions are uniform in b. The conjecture itself stays open: status **partial**.

## 2. The attack points of the task

1. *Rarity of thin sections in the induction over the dimension.* The induction does not run over parents one by one. For each level i it uses one global number: the poor low nodes of level i are at most Cλ^{i−γσ_{i+1}/2}. A node in T_i^* has all its positions ≥ λ^{1−σ_j}, so its weight is at most λ^{−i+σ_1+…+σ_i}. The product is λ^{−γσ_{i+1}/2+σ_1+…+σ_i} ≤ λ^{−(5/14)γσ_{i+1}}. So it does not matter where the poor nodes stand, or whether they concentrate under few parents. The exponents were recomputed in rational arithmetic for n ≤ 12 and γ from 1 to 10^{−6}.
2. *Sections that are non-empty but have few lattice points.* If the section contains no lattice point, there is no node. If it contains some, the node is counted as thin unless the section contains a ball of radius δ_i. A section of large measure without a large ball (for example, dust) also counts as thin. A ball of radius ≥ δ_i gives ≥ λ^{1−σ_{i+1}/2} children by the inscribed cube, whose edges are ≥ 1.
3. *Uniformity in b and in real N.* The translation enters only through the shifted lattice λ^{−1}(ℤ^i−b'), and (3.0) counts points of any shifted lattice in any rotated box. N is real throughout. In Theorem C the restricted set is a dilate by the real number N/Q with a new translation; this is where "for all b" is needed.
4. *No loss of ln ln N.* At each level the positions run through the full interval [λ^{1−σ_{i+1}}, λ^{1−σ_{i+1}/2}], which contributes ≥ (σ_{i+1}/4) ln λ. The errors are powers of λ.
5. *Is the constant in Theorem A independent of the diameter and volume of W?* Yes. It is C_0^n∏(σ_i/8), σ_i = (γ/8)^{n−i}, with γ = γ(n,c) or γ = α. The size of W, r_0, c_0, h_0, L enter only in C and r of Theorem 1, that is, in N_0. This is consistent with scaling: L_N(tW) = L_{tN}(W) and ln(tN) ~ ln N.
6. *Theorem C.* Q^n > N^{n−ε} classes, at most N^{n−ε} exceptional points, so one class is free. Restriction to it does not increase the norm. The condition N ≥ 4^{n/ε} gives N/Q ≥ N^{ε/2n}. Added and removed points are treated alike. Correct.
7. *The o-minimal part.* e(δ) → 0 by compactness and ∩Z_δ = ∅. Polynomial boundedness is used once, for the inverse function of e, and there it is needed. Lemma 3 is applied to the family ∂Z_δ with the parameter δ, so its constant does not depend on δ. The induction in Lemma 3 (clopen pieces inside a cube, faces, finitely many exceptional hyperplanes) is complete. No uniform cell decomposition beyond the standard bounds for definable families is used.
8. *Trivial counterexamples.* A fat set together with a lower-dimensional set violates (K) and (C) at the points of the lower-dimensional part, so Theorem A does not apply to it; Theorem C does. Exponentially thin cusps violate (C) for every α, and Theorem B needs one good point elsewhere. For Theorem E a fat set with segments that stick out in every direction violates the hypothesis on the projection. I found no set that satisfies the hypotheses and contradicts a known upper bound (cube, polyhedra: (ln N)^n; ball: N^{(n−1)/2}).

## 3. Notes of the line-by-line reading (two passes)

- **(1.1)–(1.3).** Orthogonality on ℤ^n/Aℤ^n, preservation of Haar measure by x ↦ A^Tx, the ratio (3/8·2)^n = (3/4)^n, and the limit of Fejér kernels in (b): correct. No measurability of W is used anywhere; W may be an arbitrary bounded set.
- **Theorem 1.** "Low nodes = low occupied κ" uses both (2.1) and (2.2). The low children of the root occupy the first positions; without this the window in Theorem B would fail. Correct for H = ∞ and for H < ∞. For n = 1 condition (T) is empty.
- **Lemma 2(i).** (P) with |z'−y| ≤ (1−c)s; the division step is used only for δ_0 ≤ ℓ/4 ≤ r_0; the final cubes have edges < 4δ_0 = 8δ/c, and 8δ/c ≥ 1/λ, so (3.0) applies. γ depends on n and c only.
- **Lemma 2(ii).** (Q) is applied to the point y with the smaller value of s(·) and with its own direction. The lower bound for |a_l| is needed only if Z_l ≠ ∅. The box has the edge s_* ≥ 1/λ. Correct, also for i = 1.
- **Examples.** 1–4 checked, including c_0 ≤ ½ in 3 and the pigeonhole for the index l in 4. A point of cl W farthest from x_0 satisfies ξ·(x−q) ≥ |x−q|²/(2|q−x_0|).
- **Theorem B.** (Am−b)/N = T^{−1}p_m because Lλ = N. V, T, ν_l' depend on N, but all constants in (T) and (2.3) do not. (K) on G holds with respect to V, although the balls may leave the cap. Complement: 1+‖R‖ ≥ …, and the 1 is absorbed for large N.
- **Corollary G.** Goodness of q depends only on the set inside B(q,r_1); (K) and (C) stay inside this ball because r_0 = r_1/2 and h_0 ≤ r_1/4. W_0 need not be bounded.
- **Theorem D(i).** Components of the complement of finitely many hyperplanes are convex and open, and finitely many. So Example 2 gives α = 1 and c(n).
- **Theorem E.** ρ is lower semicontinuous on Y, K_δ is compact, |K_δ| → |K_0| = 0. At most 2ηN positions are lost. The rate is not explicit.
- **Theorem F.** The discrepancy exponent 1/(s+1), ‖A_0/L − I‖ ≤ CN^{−1/4}, no wrap-around since |m·δ| ≤ CN^{κ−η}, and one level u* for all dyadic t at once (the measures of the bad sets sum to < M/8) are correct. The point a exists because ακ/2 < η.
- **Section 10, item 1.** The statement about a counterexample follows by a window of radius M, then a free class modulo Q, then the lattice A. Correct.

## 4. What is contained in what (for the sheet)

| Old item of the sheet | Relation to the new theorems |
|---|---|
| (i) lattice reformulation | not affected; stays |
| (ii) planar set with a fat extreme point in a lattice direction | **not contained**: it needs only long segments in the sections, and it has the constant C_0²/(48γ). Its examples (Lipschitz, star-shaped, polygons, cusps) are contained |
| (iii) protrusions on N^{1−ε} hyperplanes | contained in Theorem C |
| (iv) clean corner, convex cap | contained in Theorem B. The multiscale perturbation theorem and concave quasi-periodic profiles are not contained |
| (v) third round | not contained (uniformity in the pieces) |
| (vi) quasi-periodic halos, n = 2, Lipschitz | contained in Theorem F |
| (vii) almost every superlevel set | not contained in A–F, but a short corollary of Theorem 1 |
| conditional growth faster than ln N | stays for general W; unconditional now for bounded domains |

## 5. Novelty

**New as far as I can tell:** Theorem 1 in this form; Theorem A outside convex sets, polyhedra and the plane; B; C; D(ii) for n ≥ 3; E without the inverse theorem; F for n ≥ 3.
**Known in substance:** D(i), the order ln^n N for polyhedra (Liflyand 2006, (6.1); proofs: Belinsky, Baiborodov with Yudin, Podkorytov, Travaglini for integer vertices). New there: a constant c(n), all real N, all translations, arbitrary Boolean combinations. In the plane D(ii) and the Lipschitz case of A were on the sheet.
**Checked in the sources:** Travaglini 1993 (vertices with integral coordinates, unions of non-overlapping convex polyhedra around the origin); Liflyand 2006, Theorems 1.3, 1.4, 4.2 and Section 4.2; Ash–De Carli 2009, Section 1.3; Hanson, Theorems 1.2, 1.3; van den Dries–Miller, Duke Math. J. 84 (1996), 497–540 (bibliographic data).
**Search:** five arXiv listings; works citing Yudin 1979, Travaglini 1993, Ash–De Carli 2009, Lebedev and Hanson; the general search of the same night (`blind_reconstruction_B.md`, 6.5). Opened: Nursultanov–Tikhonov–Weisz, J. Fourier Anal. Appl. 32 (2026), DOI 10.1007/s00041-026-10263-1 (only 1 < p < ∞).

*Two credits to add.*
1. V. Lebedev, *On the Fourier transform of the characteristic functions of domains with C¹-smooth boundary*, Funct. Anal. Appl. 47 (2013), 27–37, arXiv:1201.0408. Corollary 1: for a bounded domain D ⊂ ℝ^n with C^{1,α} boundary the Fourier transform of 1_D is not in L^p for p ≤ 1+(n−1)α/(n+α). With Hölder's inequality on dyadic shells and the bound C/R for the L² mass at |x| ≥ R this implies (my remark) that ∫_{|x|<R}|1̂_D| exceeds a fixed power of R for arbitrarily large R. So in the continuous setting more than ln^n is true for such domains. For planar C¹ domains it can fail for every p > 1 (his Corollary 4), so Lipschitz domains are not covered.
2. The sentence of Ash and De Carli (the bound "is valid" for bounded sets with interior points, without proof) must stay on the sheet.

## 6. Tests (`code_audit_C/attack.py`, output `attack.out`; evidence only)

One run, one process, own code; nothing is imported from the other folders.
- *(1.1)–(1.3):* 60 random polynomials in dimension 2, 3: ‖P‖/tree sum ≥ 0.849; no violation for windows and for cosets of Aℤ^n with random A.
- *Section 5, steps (2)–(4):* n = 2, 3, N up to 10⁶, random unit vectors ξ and translations b; a cone, a horn with exponent ½, and a chain of balls that accumulates at the exposed point. The support of (a_m) is exactly {m : p_m ∈ V}; on the low nodes a_m ≥ 1.39·(3/4)^n; |(Tx)_1−ξ·x| ≤ 0.08·2n/L; τ ≥ −2n/L.
- *Lemma 2:* unions of 40 horns with 6 directions in ℝ³, λ = 64, 128, random translation: number of thin sections/(λ^iδ^α) at most 9.6 for α = 1 and 4.5 for α = ½, i = 1, 2.
- *Theorem C:* 100 random cases with n = 1, 2, 3: a free class exists, and the restricted set is the asserted dilate at every point.
- *Norms:* snowflake domain, N = 50, 200, 800: ‖·‖/ln²N = 0.79, 0.95, 1.30. Union of 25 random cubes in ℝ³, N = 16, 32, 64: ‖·‖/ln³N = 0.52, 0.50, 0.48.
- *Section 9(2),(3):* n = 2, 3, N = 10⁹, θ = (√2,√3) and (√2,√3,√5) in exact integer arithmetic, a Hölder-½ function F, 8 choices of a for each n: S_a, computed from its definition, agrees with the superlevel set of Φ_a at all points (21,156 points of S_a).

The values of N are far too small to test the constants. The numerical tests of the constructor (`code_audit_B/`) were not used.

## 7. Optional remarks (no fix)

1. Section 5(1): if cl G_0∖B(0,r_1/4) is empty, take h = 1.
2. Section 0: "a point of cl W with maximal distance from x_0" needs W ≠ {x_0}.
3. For the sheet the name "Theorem F" and the function F should not collide.

## 8. Wording that I accept for the sheet

```latex
We say that a bounded set $W\subset\R^n$ \emph{satisfies} (N) \emph{with the constant} $c>0$ if there is $N_0$ such that
$\|\Z^n\cap(NW+b)\|\ge c\ln^nN$ for all real $N\ge N_0$ and all $b\in\R^n$. For $b=0$ this is the conjecture for $W$.

\emph{Sets with few thin sections.} Let $W\subset\R^n$ be bounded and nonempty.
(a) Suppose that there are $c,r_0\in(0,1]$ such that $W\cap B(x,s)$ contains a ball of radius $cs$ for all $x\in W$ and
$0<s\le r_0$. Then $W$ satisfies (N) with a constant that depends only on $n$ and $c$. This covers bounded John domains.
(b) Suppose that there are $\alpha,c_0,h_0\in(0,1]$ and finitely many unit vectors $\nu_1,\dots,\nu_L$ such that for every $x\in W$
one of the horns $\{x+s\nu_l+w:0<s<h_0,\ |w|<c_0s^{1/\alpha}\}$ lies in $W$. Then $W$ satisfies (N) with a constant that depends
only on $n$ and $\alpha$. This covers bounded open sets whose boundary is locally the graph of a H\"older function with exponent
$\alpha$. With $\alpha=1$ and a constant $c(n)$ it covers bounded Lipschitz domains, arbitrary unions of convex subsets of a fixed
ball that all contain a ball of a fixed radius, sets that are star-shaped with respect to a ball, and every neighbourhood
$\{x:\operatorname{dist}(x,E)<t\}$, $t>0$, of a bounded set $E\ne\emptyset$.
\emph{One good exposed point suffices}, for $W$ or for its complement. \emph{Stability:} (N) survives if $N^{n-\varepsilon}$ lattice
points are added or removed. \emph{Tame sets:} (N) holds for all bounded polyhedra with interior points, with a constant $c(n)$ (the
order is known), and for all bounded semialgebraic or subanalytic sets with interior points. \emph{Domains:}
$L_N(W)/\ln N\to\infty$ for every bounded domain, $n\ge2$. \emph{Quasi-periodic sets:} item (vi) in every dimension, for H\"older
continuous $F\not\equiv0$. The conjecture remains open for general bounded $W$, also for bounded open sets and for $n=2$.
```

Not acceptable: "the conjecture holds for all reasonable sets", "for all bounded open sets", or "for all domains" (for domains only Theorem E is proved).
