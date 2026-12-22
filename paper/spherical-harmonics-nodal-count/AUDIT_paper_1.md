Curated by Paata Ivanisvili

# Paper audit 1: `paper/spherical-harmonics-nodal-count`

*The number of nodal components of spherical harmonics* (N089), `main.tex` md5 31c741f344743c1fb2e8bcf7eb45f934, 18 pages, with `anc/certify_constant.py` (md5 4b419352db479717ac3ef5ad2bdb77c1). Audit of 22 December 2026, 07:33–08:10 PT. `main.tex` did not change during the audit. The files of the other auditor were not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 14. All theorems, lemmas and remarks are correct as printed, and all proofs are complete. The major point is a credit: Theorem 3(c) is called new for n = 4, but it is in Leydold's thesis of 1993, which the paper cites. All replacements are in `code_audit1/fixes.diff` (22 replacements; tested with `patch -p1`: 18 pages, no warnings, no overfull boxes).

## 2. What was checked

I read every line and derived every step again.

| Statement | Result |
|---|---|
| Lemmas 2.1–2.3, Proposition 2.4 | correct, complete (bijection of components by Mayer–Vietoris; tree without cycles; semicontinuity; Sard) |
| Theorem 1, Lemmas 3.1, 3.2 | correct, complete; also for singular f, and for even n with N(f) odd |
| Theorem 2, Lemma 5.1 | correct, complete; details in 3.1 and 3.2 |
| Theorem 3(a), (c) | correct, complete; credit for (c): M1 |
| **Theorem 3(b)**, new proof of D(f) < M_n (one reader before) | **proof complete and correct**; details in 3.3 |
| Theorem 4(a) | correct, complete; see m5 |
| **Theorem 4(b)**, form with the maximum (one reader before) | **proof complete and correct**: every component has length at least the minimum of the two numbers, and the total length is at most λ\|T\|/2 |
| Theorem 5 | correct, complete (Jensen for a trigonometric polynomial; Schur's lemma; addition theorem at complex points with w·w = 1) |
| Theorem 6, Corollary 7, Lemmas 8.1–8.6 | correct, complete; details in 3.4 |
| **Remark 8.7** and **Remark 8.8** (one reader before) | **correct**; for 8.8 the same proof works with b = π/(16sk) and sin(π/(16s)) in (A3). See m10 |
| **Section 8.7**, θ_* > arcsin(1/28) by hand (new) | **correct**: log(27/2) = 2.6027 > 2.6, and 1/27 − 1/28 = 1/756 > 1/(6·27³) |
| **Certificate** (new) | **correct**; details in 3.5 |
| Theorem 8 | correct, complete, also for m = 1 and m = n |

## 3. Details

1. **Lemma 5.1.** (ii) is Bessel's integral, and J_k(1) > 0. (iii): the integral of cos^l ψ cos kψ vanishes for l < k and, by parity, for l = k+1. (iv): 2n²·4ρ²/n² = 8ρ² ≤ k²/2, and v = u_t/u cannot fall below k/√2. The interpolation step: |ζ − w_j| ≥ 1 − e^{−h} on both circles, so the bounds do not depend on the points w_j; e^{0.1}·(2/3)^{1/2} = 0.902 < 1; R has degree at most 2m−1, so w^{−m}R has frequencies in [−m, m−1], and m ≤ k_0. The constants depend only on ρ and L.
2. **Section 5.3.** Step 2: W′ meets the open set U_K, because ∂W′ lies in it, so W′ ⊂ U_K. Step 3: more than (2/3)ηn² good choices, at most (1/3)ηn² good indices. Step 4: Δ_k g_k + (1+1/n)g_k = 0. Step 5: ∂U_k ⊂ K_k, so K_k comes close to every point of the limit circle. Step 6: the annulus lies in {|y| < ρ}, because |a_0| + j ≤ ρ − 1.
3. **Theorem 3(b).** P_n is strictly convex on [cos θ_n, 1] (for n = 2, P_n″ = 3), so y > 2/(n(n+1)), and sin²θ_n > 4(n²+n−1)/(n²(n+1)²) ≥ 4/(n+1)². Then n(n+1)/2 + 1 ≤ n(n+2)/2 for n ≥ 2. Numerically without exception for 2 ≤ n < 400.
4. **Section 8.** Lemma 8.2: F′ = Q′u² ≥ 0 gives |u| ≤ (π/2)h on (0, π/2]; the maximum of |p_j| is not in (0, τ_j), because sin²θ ≤ μ² < j²/(n(n+1)) there. Lemma 8.3(d): for p ≥ 2 two cells with equal signs have at most one common corner, and both octagons are cut along the same segment there. (8.5): at least m−2−(2ν/π)(θ_B−τ_m) zeros in I_B, three fewer rows. (8.6): 2k·ν/π = n²/(14π)·(1+o(1)). Numerical test (`check_octagons.py`, n = 560, 1120, 1148; all rows of the band and of the northern cap): (A1), (A3) and all signs in Lemmas 8.5 and 8.6 hold.
5. **Certificate.** Read line by line and run again: the output is identical. The directions of all roundings are right (sine by partial sums with 8 and 9 terms, square roots with `isqrt`, log 2 with its tail, Machin's formula). The ranges of the sums are the right and left end points that the text describes. Independent values: θ_* = 0.09706324851…, c_0 = 0.00108207226…; among odd s ≥ 3 the number s = 7 is the best (s = 5: 0.001008, s = 9: 0.001015).
6. **Theorem 5** was also tested numerically (`check_theorem5.py`: random, zonal and sectoral harmonics, n = 4, 9, 16, 25).

## 4. Issues

**MAJOR**

* **M1 (Theorem 3(c) is not new; an earlier bound is missing).** The paper says that Harnack's bound gives (c) for n ≤ 3, that an example with six components in degree 4 is in [Ley93], and that all other statements are new as far as is known. But J. Leydold, *Nodal properties of spherical harmonics* (thesis, 1993), in the same chapter as the cited Theorem 1, has
  - *Theorem 2a, p. 68:* a nonsingular harmonic of degree n ≥ 2 has at most (n−1)(n−3)+4 nodal domains;
  - *Corollary 1, p. 68:* sharp bounds for the number of nodal domains of nonsingular harmonics of degree 1, 2, 3, 4, the last one being 7. (For degree 2 the thesis prints 2; this is a misprint for 3.)

  With Proposition 2.4 this is Theorem 3(c). Theorem 2a gives N(f) ≤ (n−1)(n−3)+3, which is better than Harnack's bound for n ≥ 4, and it implies the first statement of Theorem 3(b) for n ≤ 8, not only for n ≤ 6 (39 < 40 for n = 8, 52 > 50 for n = 9; `compare_bounds.txt`).
  *Caution:* the proof of Theorem 2a has a gap for n ≥ 6. It concludes from "arcs longer than π/n on a circle, at most q through each point" that there are at most 2(n−1)q arcs. For q ≥ 2 this does not follow: 2nq−2 equally spaced arcs are possible (`check_arcs.py`). For n = 4 only q ≤ 1 occurs. For n ≥ 5 the bound itself is true, because Theorem 1 of the paper gives a smaller number. So the replacement says "stated".
  Fix: a sentence after Theorem 3, two places in Section 1.4, and question (4) in Section 10.

**MINOR**

* m1. Abstract: "Nazarov and Sodin asked for the sharp asymptotic upper bound". They write that it "is not known yet".
* m2. Abstract: "Similar upper bounds" follows the local theorem and seems to refer to it. The abstract should also say that κ_N > 1/4 is a result of the companion paper.
* m3. Section 1.1: the source does not say what its "simple examples" are; "presumably".
* m4. Section 1.4, question (3): Bourgain and Steinerberger treat plane domains, Donnelly relatively compact domains in complete Riemannian manifolds, closed surfaces included (wording of the companion paper, which was checked against a review); so [Don14] is the reference for κ_D ≤ 4/j² − δ.
* m5. Theorem 4(a): the reader should know that this bound is not always better than the one for nodal domains. The quotient of the leading constants is j·ω_d/|S^d| with j = j_{d/2−1,1}: it is 0.601 for d = 2, 0.989 for d = 12, 1.015 for d = 13, and it tends to infinity (`compare_bounds.txt`; j_{ν,1} > ν and Watson's inequality for the Gamma function).
* m6. Section 1.4: [Ley93, Theorem 1] also treats odd degrees 2m−1, with (m−1)²+1 or (m−1)²+2 nodal components; [EJN07, Theorem 2.1] is for large n.
* m7. Section 1.4: "nodal domains of plane domains".
* m8. Section 1.4: the bound (1/j_{0,1}+o(1))j is for components, while the sentence before is about domains; and j has two meanings.
* m9. Section 1.4: that N(f) is odd for odd n, more precisely N(f) ≡ n mod 2 for nonsingular f, is in the introduction of [EJN07].
* m10. Remark 8.8 needs θ_* > arcsin(1/12), which comes from the certificate, and "s = 7 is the best choice" is numerical. So "No other statement in this paper depends on a computation" is not exact.
* m11. Section 6.3: π is the covering map and the number π in the same paragraph.
* m12. (F5): the form of the leading term alone does not give the integrability of log|f|; one needs f = ar^m(cos(mφ−β)+O(r)), also for the derivative in φ.
* m13. The label [SH] stands between [Har76] and [JM09].
* m14. Section 2.2: for nonsingular f the tree is in [Ley93, p. 73], with the nodal domains as vertices.

The sentence "all other statements in Theorems 1–8 are new" also covers M_n ≤ max D and κ_D ≥ 1/2, which are classical, and Theorems 6 and 8, which are in the companion paper. This is corrected together with M1.

## 5. Citations

Bibliographic data of the journal articles agree with Crossref or with the reference lists of later papers (for Whitney only the first page was compared). Every entry is cited. Opened and compared with the text: Nazarov–Sodin 2010 (quotation exact), Gichev (Theorem 3), Leydold 1993 (pp. 9, 63–73; the conjecture on p. 66 is quoted correctly, for nonsingular harmonics of even degree) and Leydold 1996 (Section 2, Lemma 8, conjecture and theorem for n ≤ 6), both from the author's page (statmath.wu.ac.at/papers, reports 93-01-01 and 93-08-01), Eremenko–Jakobson–Nadirashvili (introduction, Remarks 1.2 and 2.2, Theorem 2.1, quotation exact), Bérard–Helffer 2014 ((3.3)) and 2016 (Theorem 4, Conjecture 2), Jakobson–Mangoubi (Section 10.3), Jung (Theorems 1.1 and 3.1), Nazarov–Polterovich–Sodin ((1.7), Section 7.3), Badger–Jeznach (Remark 1.3), Bourgain, Steinerberger. The companion paper has the statements that are quoted from it (n ≥ 2128, version 1.1).
Not opened: the books of Ambrosio–Fusco–Pallara, Maggi and Szegő (the theorem numbers agree with their use elsewhere, as far as I could compare), Donnelly, Karpushkin (his bounds as in Leydold 1996, (4), and Bérard–Helffer 2016), Brüning–Gromes, Harnack, Lewy, Peetre, Pleijel, Schmidt, Sperner, Whitney.
A search in arXiv found no other bound for the number of nodal components on the sphere.

## 6. Style

Author line, metadata, the Acknowledgments sentence and the absence of internal jargon are in order. Title and abstract are accurate up to m1 and m2.

## 7. For the sheet N089 and the target

The same credit is missing there. In the paragraph *Credit* of the sheet, "For n ≤ 3 Corollary C(c), … follow already from Harnack's bound; that six components occur in degree 4 is in [Ley93]. New …: the rest of Corollary C" should become: "Corollary C(c) is in [Ley93, Corollary 1, p. 68]. That maximisers of D are singular follows from Harnack's bound for n ≤ 6 and from a bound stated in [Ley93, Theorem 2a, p. 68] for n ≤ 8. New …: κ_N < 1/2, and that maximisers of D are singular for n ≥ 7 (for n = 7, 8 it would follow from the bound stated in the thesis)." The item on Harnack's bound should mention N ≤ (n−1)(n−3)+3. `AUDIT.md` of `targets/spherical-harmonics-count-upper` lists "max N ≤ 6 for n = 4" and "singular maximisers for n ≥ 7" as new.
