Curated by Paata Ivanisvili

# N162 — paper audit no. 1: `paper/leja-planar-sets/main.tex` and the sheet

**VERDICT: ACCEPT WITH FIXES.** 0 fatal, 0 major, 2 minor (both in Section 1.3, literature), 5 cosmetic or sheet. No fix changes a statement or an argument; issues 2 and 3 make the wording in two proofs precise.
md5 of the `main.tex` that was read: `34faaf8dda9f57f854094d9a16e6ccd1` (commit f71943fef, 23 pages); sheet `problem.tex`: `aecef488ddb3e82b247e96affd2dfaa1`.
29 December 2026, started 19:15 PT, finished 19:52 PT. Read: every line of the paper, twice, and all estimates derived again, before any other report was opened. Not opened: `READING_0.md`, `targets/leja-general-2/`, `n162_AUDIT_paper_2.md`.

## 1. Table of all statements

| Statement | Verdict | Remark |
|---|---|---|
| (2.1), 2.2, Lemmas 2.1, 2.2, 2.3 | VALID | |
| Lemma 3.1 (a)–(e), Lemma 3.2 | VALID | constants do not depend on ρ(y) |
| Lemmas 3.3, 3.4, 3.5 (far references) | VALID | derived again and tested numerically down to ρ = 1e-6 |
| Lemmas 4.1, 4.2, 4.3 | VALID | |
| Lemmas 5.1, 5.2, 5.3 | VALID | |
| Lemma 6.1, Proposition 6.2, Section 6.4 | VALID | |
| **Theorem 1 (i)–(iv)** | VALID | |
| **Proposition 6.3** | VALID | issue 3 (wording) |
| **Corollary 2 (a)–(e)** | VALID | |
| Lemmas 7.1, 7.2, 7.3, Section 7.5 | VALID | |
| **Theorem 3**, Remark 7.4 | VALID | |
| (G1), (G2), Lemmas 8.1, 8.2 | VALID | |
| Lemma 8.3 | VALID | issue 2 (range of m in (8.5)) |
| **Theorem 4 (i)–(iv), Corollary 5** | VALID | exponent 4 confirmed |
| Sections 9.1–9.3 | VALID | |
| Section 1.3 (earlier work) | VALID WITH FIX | issues 1, 4, 5 |
| Abstract, 1.1, 1.2, 1.4 | VALID | the statements agree with what is proved |
| Sheet, results (a), (b), "still open" | VALID WITH FIX | issues 6, 7 |

**The ten points of STATUS.md.** 1: right; all Harnack chains in 3.1(e) and 3.3 have a length that does not depend on ρ(y), and B(x) ≥ cρ/(ρ+|x−v|) holds for all x ∈ Γ; the order κ, r_*, ρ_*, c_0, c_1 has no circle. 2: right. 3: right; c_1 is fixed first, then M, then k_0, then c_3. 4: right. 5: right. 6: right. 7: I listed all uses of (1.2) in Sections 5 and 6.1–6.3; the proof treats all of them. 8: right. 9: right. 10: the known results on Λ_n are named; one description is inexact (issue 1), and two earlier results on the distribution of Leja points should be added (issue 4).

## 2. Issues, with the complete replacement text

No fatal and no major issue. Lines are lines of `main.tex` (md5 above).

**Issue 1 (minor; literature).** Section 1.3, paragraph "General sets", line 140. The text says that the theorem of [PD] holds for all K with (1.2) if the equilibrium measure is doubling. Theorem 1 of [PD] assumes, besides doubling, that the outer boundary is *uniformly perfect* (constant c_0), and its exponent depends on c_0 and on the doubling constant B. (1.2) and doubling do not give this: a symmetric Cantor set whose ratio is 1/3, except at the generations 2^i, where it is 1/(3i), has a Hölder continuous Green function and a doubling equilibrium measure, but it is not uniformly perfect. Replace the two sentences "If in addition the equilibrium measure is doubling ... gives the exponent $4$." by

```latex
If the outer boundary of $K$ is uniformly perfect, the equilibrium measure is doubling on it and the points $x_j$ lie there, then $\Lambda_n\le\exp(C(\log n)^q)$ and a local law as in Theorem~\ref{thm:reg}\,(iv) are proved in \cite{PD}, with an exponent $q$ that depends on the constants in these two hypotheses. Corollary~\ref{cor:up} removes the doubling condition and the condition on the points, and it gives the exponent $4$.
```

**Issue 2 (cosmetic; range of an index).** Lemma 8.3, proof, lines 906 and 911. γ_m(z), p_m(z) and (8.5) are introduced for m ∈ I only. Section 8.5 (line 953) uses (8.5) for m = N−1, the block I_0, for which there is no J. The proof of (8.5) needs only m < N (it uses B_N ⊂ E_{m+1}). Replace

```latex
For $m\in I$ and $z\in\C\setminus E_m$ let $\gamma_m(z)=g_{E_{m+1}}(x_m,z)$
```
by
```latex
For $0\le m<N$ and $z\in\C\setminus E_m$ let $\gamma_m(z)=g_{E_{m+1}}(x_m,z)$
```
and
```latex
\emph{Step 1. For all $m\in I$ and $z\in\C\setminus E_m$}
```
by
```latex
\emph{Step 1. For all $m$ with $0\le m<N$ and all $z\in\C\setminus E_m$}
```

**Issue 3 (cosmetic; ambiguous sentence).** Proof of Proposition 6.3, line 705: "this holds at all points at which $n\,g_K\le1$ was used before, with $1$ in place of $\log Q$ in (5.3) and in Step 1 ...". It can be read as if 1 were the new bound; the opposite is meant. Replace the sentence "If $\dist(z,K)\le2d$, then ... of the proof of Proposition~\ref{prop:H}." by

```latex
If $\dist(z,K)\le2d$, then $n\,g_K(z)\le nG(d)\le\log Q\le L$. Since $\delta<\delta_1<\Delta\le d$, this bound is available at all points at which $n\,g_K\le1$ was used before; in \eqref{eq:hD} and in Step~1 of the proof of Proposition~\ref{prop:H} the bound $m\,g_K\le1$ is therefore replaced by $m\,g_K\le\log Q$.
```

**Issue 4 (minor; credits for Theorem 4 (iv)).** Section 1.3, "General sets", line 140. For the local law only [PD] is named. Earlier quantitative results on the distribution of Leja points are missing: Pritsker, Ark. Mat. 49 (2011), Corollary 2.3 with Theorem 2.4 (for all sets with (1.2) the averages of a Lipschitz function over n Leja points have an error of at most C(log n/n)^{1/2}; I read this in arXiv:1307.6076), and Götz (discrepancy on quasiconformal curves). [PD] and [PL] name both. Add at the end of this paragraph, after "This is better than what follows from Theorem~\ref{thm:reg}.":

```latex
For the distribution of Leja points there are earlier estimates that are not local. Pritsker \cite[Corollary~2.3 and Theorem~2.4]{Pr} proved under \eqref{eq:hold} that the mean value of a Lipschitz continuous function over the first $n$ points of a Leja sequence differs from its integral with respect to $\mu_K$ by at most $C(\log n/n)^{1/2}$, and G\"otz \cite{Goe} estimated the discrepancy of Leja points on quasiconformal curves.
```
and in the bibliography, after \bibitem{GM} and after \bibitem{Po},
```latex
\bibitem{Goe} M. G\"otz, \emph{On the distribution of Leja--G\'orski points}, J. Comput. Anal. Appl. \textbf{3} (2001), 223--241.
```
```latex
\bibitem{Pr} I. E. Pritsker, \emph{Equidistribution of points via energy}, Ark. Mat. \textbf{49} (2011), 149--173; arXiv:1307.6076.
```

**Issue 5 (cosmetic; missing hypothesis).** Section 1.3, "Polynomial growth", line 138. Theorem 1 of [AN] is for *regular* K ⊂ ℝ. Replace "For $K\subset\R$ and every $d>0$," by

```latex
For regular $K\subset\R$ and every $d>0$,
```

**Issue 6 (cosmetic; sheet).** `problem.tex`, outline of the proof of (a), line 195: "The curvature of the sides changes the costs by $O(ab/|x-y|)$, which $\lambda$ absorbs." In the paper this is so only for |x−y| ≥ 2c_0ρ; close to y the two near reference points absorb it, because ρ_* is small (Lemma 4.2, Steps 2 and 3). Replace this sentence by

```latex
The curvature of the sides changes the costs by $O(ab/|x-y|)$; close to $y$ the gain from the two near reference points absorbs this, and elsewhere $\lambda$ does.
```

**Issue 7 (sheet; to be updated when both paper audits are closed; the second part only if the second paper auditor agrees).** `problem.tex`, line 388: replace "it is stated and proved in the draft \texttt{paper/\allowbreak leja-planar-sets} (Proposition~6.3), which has not been audited." by

```latex
it is stated and proved in \texttt{paper/\allowbreak leja-planar-sets} (Proposition~6.3); this proposition was not part of the hostile audit and of the blind reconstruction, it was checked in the paper audits.
```
and replace the paragraph "Paper on (\ref{it:corners}) and (\ref{it:general}), ... with the same properties.\\" (lines 401–405) by

```latex
Paper on (\ref{it:corners}) and (\ref{it:general}), with complete proofs: Curated by Paata Ivanisvili, \emph{Lebesgue constants of Leja points in the plane: sets with corners and uniformly perfect sets}
(\texttt{paper/\allowbreak leja-planar-sets/\allowbreak main.pdf}, 23~pp.; paper final, passed two independent paper audits). The hostile audit and the blind reconstruction confirmed all statements of (\ref{it:corners}) and (\ref{it:general}). The hostile audit read a proof of
(\ref{it:general}) with $l^8$ and $\log^8n$ in place of $l^4$ and $\log^4n$; the exponent $4$ and its proof are from the blind reconstruction, and they were checked in the paper audits. The window estimate \eqref{eq:window} was checked by the hostile auditor as a step of the proof; it was not among the statements for the blind reader. The construction of the measure $\lambda$
in the proof of (\ref{it:corners}) is new in the paper and was checked in the paper audits; the audited texts of the target contain two other constructions of measures with the same properties.\\
```


## 3. Section 2 (preliminaries), derived again

- (2.1) Beurling: after the inversion z ↦ 1/(z−a) this is the projection theorem for a disc of radius 1/s, a barrier from |w| = 1/R to |w| = 1/s and a starting point with |w| ≤ 1/R. Right, also for q outside of D(a, R) and for closed discs.
- 2.2: right (S connected; Ω crosses S). The iteration gives (1.2) with constants that depend on c only when diam K = 1.
- Lemma 2.1: right; Cauchy's estimate on discs D(ζ, d), ζ ∈ closed D(x′, d), all inside {dist ≤ 2d}. Separation for all pairs 0 ≤ i < j ≤ n (with x_n) is right, because deg w_j = j ≤ n.
- (2.3), (2.4): right. The supremum of h_m is attained on a circle, because h_m is subharmonic also at ∞.
- Lemma 2.2: right; the circle |z−x_k| = δ consists of good points since the nodes have distance ≥ 2δ.
- Lemma 2.3 (descent): right. θ_j is the mass of (π_j−π_{j+1})⁺ ≤ ν_j; u_j ≤ log‖w_j‖ on ℂ is used for the other part. The terms j ∈ E are ≤ 0. Finiteness of all integrals: right by going down from j = m.

## 4. Sections 3–6 (Theorem 1, Corollary 2, Proposition 6.3), derived again

**Lemma 3.1: VALID.** (a) chord ≥ half arc for |σ|, |σ′| ≤ ρ_* ≤ 1/(2κ_0). (b) |p·ν| ≤ ½κ_0σ² ≤ 2κ_0|p|², radius c_0ρ ≤ 1/(16κ_0). (d) barrier in the sector of opening ψ_v ∈ (π, 2π−ω_v); cos(π²/(2ψ_v)) > 0 for |φ| ≤ π/2. (e) first Harnack in one disc, factor h/(2c_0ρ); then a chain whose length does not depend on ρ, because Γ ∩ D(v, 8ρ) is close to one or two rays. Order κ, r_*, ρ_*, c_0, c_1: no circle (the constants in (c), (d) do not see ρ_*).

**Lemma 3.2: VALID**, also on Γ (circular means of a subharmonic function decrease to the value; Γ has area 0, so almost every circle meets it in length 0; the right side is continuous, all points of Γ are regular).

**Lemma 3.3 (integrator only): VALID.** ½g(q⁺) ≥ 2c_2(h/ρ)g(z_0) and the added term +c_2(h/ρ)g(z_0) leave −c_2(h/ρ)g(z_0); so the bracket is B(x). Near v: |x−z_0|²−|x−z_1|² = ρ(x−v)·e_v + ¾ρ² (computed), so B ≥ cρ/(r+ρ). Far from v: |log quotient| ≤ ρ/(3r_*), g(z_0) ≥ cρ^κ with κ < 1. With |x−v| ≤ t+ρ one gets −c_1h/(ρ+t). Positivity: ½ω_{q⁺} ≥ 2c_2(h/ρ)ω_{z_0}. The small-disc bound: dist(z_1, Γ) ≥ cρ ≥ ch.

**Lemma 3.4 (integrator only): VALID.** (3.7): terms h_k ≤ t give ≤ 1/t; the other ones Σ_j (2^{−j}/(ut))(½log2 + j log2 + log u) ≤ (3 log 2 + log 2)/t = 2.78/t.

**Lemma 3.5 (integrator only): VALID**; for q ∈ Ω_Γ and x ∉ Ω_Γ there is no Green function term, so (3.8) holds inside the polygons, too. g(v ± hf) ≥ ch^κ ≥ ch.

**Lemma 4.1: VALID.** (1−s)^{−2} ≤ 1+2s+8s² on [0, ½] (equality at ½); (½−8u) ≥ ¼; values of the bracket at ½ and 5/4: −0.1733, −0.0971; 0.09·16/25 = 0.0576 > 1/20.

**Lemma 4.2: VALID.** t ≥ 2c_0ρ: Ψ ≤ κ_0ab/(2c_0ρt), N_y ≤ −(κ_0/(2c_0)+1)/(ρt). t < 2c_0ρ: 0.99(−1/20+1/200)+1/100 = −0.0346, then a factor ½ for |σ| ≤ 2t: −0.017 ≤ −1/100. (4.4): R is C^{1,1} with constant C/|σ| for |s| ≤ |σ|/2. (c): f′ has the sign of 1−(2ab+a²)|λ_y|; 0.896/0.99 = 0.905 ≤ 0.95.

**Lemma 4.3: VALID**, also at end points (a = ∞, ε = b; log¼ = −1.386 < −5/4). Step 4: −0.2475c_5+0.1c_5 = −0.1475c_5 ≤ −c_5/8.

**Lemmas 5.1–5.3: VALID.** 5.1: 2Cn(δ/δ_1)^{1/2} = 2C(c_6/n)^{1/2}. 5.2: (1−s_0)a_0b_0/100 ≥ 0.0093c_3²ρ² ≥ c_3²ρ²/200; the 𝒫-terms telescope to ≤ 3 log(1/δ); θ_j ≤ 1. 5.3: ε_0 ≥ 0.495r; |X−v| ≤ r/r_1 in both cases of r; E has at most two elements.

**Section 6.1, Lemma 6.1, Proposition 6.2: VALID.** The three cases cover all y ∈ F (y ∈ V is Case 3). In Cases 2 and 3 the auxiliary points z and X lie on Γ, perhaps not in F; (5.3) is used only within δ_1 of a point of F. s = s_0s_1 depends on Γ and K only.

**Proposition 6.3 (integrator and first reader only): VALID.** Q ≥ 2n is right. I went through Sections 5 and 6.1–6.3 and looked for every use of (1.2): the separation (5.2) and that of ζ; n g_K ≤ 1 in (5.3) and in Step 1; the smallness of δ_1 (Lemma 5.3: δ_1 ≤ r_1; Step 2: 4δ_1 < ρ_1, δ_1 < dist(F, V∖F)); R = Δ in Lemma 6.1; that F has no isolated point (continuity of g_K is enough). All are treated in the proof. log(1/δ) ≤ C(1+ℓ) log Q because Q ≥ 2n.

## 5. Section 7 (Theorem 3, Remark 7.4), derived again

(7.1), (I1)–(I3): right; (I2) needs ω(B) > q only; (I3) uses the concavity of the distance to the boundary of a convex set.
**Lemma 7.1 (integrator only): VALID.** Only ω_{q⁻} has a Green function term at x ∈ W. t < 2c_0ρ: U ≤ log(|x−q⁺|/t), |x−q⁺|² = t²+2hη+h². t ≥ 2c_0ρ ≥ 4h: ½log(1+4hη″/|x′−q⁻|²) ≤ 8h/|x′−y|; for η < t/8 the point q⁻ is outside of D(p, t/4) (|q⁻−p| ≥ 5t/8), and the comparison in the half-disc at the supporting line gives C hη/t².
**Lemma 7.2: VALID.** Case 2: 1/200+1/200 and the factor 0.99 give −0.0395; Case 3: 0.98t ≤ b′ ≤ 0.808b; Case 4: ab/(ρt) ≤ 2; Case 5: both atoms are new, only the part abλ_y has to decrease; θ_j ≤ 1. Costs of switches: 𝒫(a, 1.01t) ≥ 𝒫(a, t) − 2 log 1.01.
**Lemma 7.3: VALID.** |x−be_2|² = (t−b)²+2tb(1−cos φ); t ≥ 2b: additional term 2εφ²/t ≤ 8θ²ε/t; ⅘b ≤ t < 2b: φ√z ≤ 0.0056 ≤ 1/100, and ε/t ≤ (5/4)β.
**7.5: VALID** ((7.6): at most C(1+ℓ)2^i points in the i-th annulus, each at most 2^{1−i}).
**Remark 7.4 (integrator and first reader only): VALID.** After the reduction every node lies in F or in a convex polygon W with ∂W ⊂ F; F = Γ is not used in Lemmas 7.1–7.3 and in 7.5.

## 6. Section 8 (Theorem 4, Corollary 5; not read by the hostile auditor), derived again

(G1), (G2): right. Parameters: σ < 0.1227, ε/σ = σ/n ≤ 1/16, κ_1 = l + log(6/τ), κ_2 ≤ 3l. (8.2): Harnack quotient (1+1/32)/(1−1/32) < 2. T < ∞ since |w_N| ≥ ε^N on Z_N.
**Lemma 8.1: VALID**; the only points outside of the closure of Z_{N″} are in discs B_i with i < N′, where U_J is harmonic.
**Lemma 8.2: VALID**; θ_m = p_m(m); p_m(m) ≤ γ_m(y)/κ_1; the errors 1/n add up to ≤ 1.
**Lemma 8.3: VALID.** (8.5): upper bound log(2/ε²) ≤ 4κ_1 because 2n²/σ⁴ ≤ 16n⁴/σ⁴. Step 2: Ψ_{m+1}−Ψ_m ≥ ½p_ma_m. Step 3: on 𝓕_i ∩ 𝓕_m the first point of E_i on the path is in B_i; after it the path must meet B_m before E_{m+1}; strong Markov at this time. E X_k² ≤ E X_k + 2·(2/κ_1)·2Σp_ma_m. Number of classes: ⌈log_2 n⌉ ≤ κ_2, and p_m > 1/n lies in one of them. h = (κ_1(T+1)/κ_2)^{1/2}: 32+32 = 64.
**8.5: VALID.** The blocks cover [0, N); |I_r| ≤ |J_r| = 2^{r−1}. T ≤ C(l²(T+1)^{1/2}+l³) gives T ≤ Cl⁴. (iv): VALID, ∫_{B_i} log(ε/|z−x_i|)dA = πε²/2, nε² = σ⁴/n. Corollary 5: VALID.

## 7. Numerical attacks (own programs, evidence only)

- Lemma 4.1, 4 million random triples (a/b from 1e-4 to 1e4): (a) sup of Φ·t(t+a)/(ab) = −0.087 (claimed −0.05); (b) sup of Φ−𝒫(a,t)+𝒫(a,b) = 0.83 < log 4; (c) sup 1.000 (checked with 40 digits); (3.7): sup of t·(sum) = 2.27 ≤ 4.
- Lemma 3.3: Harnack constant c_2 for exterior sectors of an angle ω = 0, 5, 30, 90, 150, 179 degrees: 0.062–0.124, independent of h/ρ from 0.125 down to 1e-4. B(x)(ρ+|x−v|)/ρ on Γ and inside the polygon, boundary element method, ρ = 1e-1 … 1e-6: square ≥ 0.37, triangle with a 10-degree corner ≥ 0.53, arc with a corner of 140 degrees ≥ 0.17, end point of an arc ≥ 0.53. So the bound does not degenerate with ρ.
- Lemma 7.1, (7.3), square with the exact Green function: sup of [U − ½log(1+h²/t²)]t²/(hη) = 1.95 for all ρ from 0.25 to 1e-3 and h/ρ from 0.06 to 6e-4.
- Section 8 on real sequences (n = 128; square, two Cantor sets at an angle, letter T, L-shape; τ = 1 and 0.3; discs of the radius ε of the paper): γ_m/(κ_1p_m) in [1.21, 3.20] (claimed [1, 4]); the class bound Σp_m ≤ 1+8h/κ_1 is attained up to the factor 0.97; Lemma 8.2 up to 0.20, Lemma 8.3 up to 0.007.
- Λ_n for n ≤ 256 on the square, the closed square (τ = 0.2, points inside) and a bent segment of 60 degrees: consistent with polynomial growth.
- Lemma 3.3 end to end: λ_{y,h} computed as a measure (balayage by a boundary element method, c_2 = 0.06) for a square, a triangle with a corner of 10 degrees, an arc with a corner of 140 degrees and an end point. After mesh refinement (3.3) holds on the whole curve with c_1 ≥ 0.04 for ρ = 1e-2 and c_1 ≥ 0.015 for ρ = 1e-4, h/ρ = 1/16 and 1/64; λ_{y,h} ≥ 0 up to rounding (1e-8); the constants of the potentials agree with −g_Γ(q) in (3.2) up to 1e-8.
- (4.4) and (4.6) for sides whose curvature jumps between 1 and −1 at 30 scales (400 random curves, 1.6 million triples): (Ψ−Φ_{a,b})/min(ab/|σ|, 1) ≤ 0.05; the error term in (4.6) is at most 0.5ε/sin ω_v.
- Lemma 2.3 on K = [−1/2, 1/2] with random τ-Leja sequences, reference measures off K and random switches (300 cases): (2.5) never violated, smallest margin 1.3.
- Adversarial τ-Leja sequences (always the admissible point closest to a corner, or to three targets in turn; square, triangle with a corner of 20 degrees, bent segment of 50 degrees; τ = 1, 0.3, 0.05; n ≤ 384): Λ_n behaves like a small power of n; the mean exponent from n = 24 to n = 384 is at most 1.4.

## 8. Introduction, literature, sheet, form

**Abstract, 1.1, 1.2, 1.4.** Every claim agrees with a proved statement. The quotation from [AN] is exact. The remark in 1.4 on nodes that are seen from y under an angle φ between π/4 and 3π/4 is right: the term of second order in their cost is −(ab/2) cos(2φ)/|x−y|². The exponent n^{C(1+log(1/τ))²} follows from L ≤ C(1+ℓ)² log n. The normalization diam K = 1 is used in Section 8 only for ‖w_N‖ ≤ 1 and for distances ≤ 1.

**Literature, opened and compared.** [AN]: Theorem 1 (with 9/8 and G(δ) taken at the distance 2δ), Theorem 2, Elementary Inequality 1, reference to [CT, pp. 562–563]: right, except that K is regular there (issue 5). [Po, Theorem 1.1], [BKS, Theorem 3.9], [An], [Ou]: right. Pritsker 2011 (arXiv:1307.6076): see issue 4. The three project papers: [PL, Theorems 1–3] and the note of 22 December 2026 in [PC]: right; [PC], failure of the Key Lemma for separated points of the disc: right; [PD]: issue 1; [PD, Section 7] (density |x−v|^{1/θ−1}): right.
Not opened (no access): Totik 2023 (abstract only), Taylor–Totik, Carleson–Totik, Garnett–Marshall, Pommerenke, Białas-Cież–Calvi, Götz. The proofs lean on them at two places only: (2.1), which I derived from Beurling's projection theorem, and Pommerenke's capacity condition for uniformly perfect sets. Both theorems are standard; I did not prove them again.
Web searches for polynomial bounds for Leja points on polygons, arcs with corners or general plane sets: nothing earlier found.

**Sheet.** Results (a) and (b), the outline of (a), the four steps of the proof of (b), "Still open" and the credit agree with the paper and are right, up to issues 6 and 7. The older results (c)–(g) were not audited here.

**Form.** `main.tex` compiles to 23 pages without warnings; the text of `main.pdf` is the same. Author line, PDF author and acknowledgments are as prescribed; no e-mail address. With all fixes above the paper still has 23 pages and no undefined reference (compiled in a local copy); the sheet has 14 pages.

## 9. Optional improvements (not conditions)

1. Section 6.6, part (d) of Corollary 2: the sets themselves may separate the plane. Clearer: "In (d) let $\widehat K_i$ be the union of the $i$th set $K_i$ and the bounded components of its complement. The sets $\widehat K_i$ are connected and pairwise disjoint, and they do not separate the plane; so their union does not separate the plane, and the outer boundary of $K$ is the union of the outer boundaries of the $K_i$."
2. Proof of Proposition 6.2, Step 2: after "since $g_K$ is continuous" add "(an isolated point of $F$ is an isolated point of $K$, and there $g_K$ has a positive limit)".
3. Proof of Lemma 5.1: after "for all $s'>0$" add ", since $ab\le\rho^2$, $\varepsilon\le1$ and $\delta_1\le\rho\le1$".
4. Section 2.2: after "$S$ is not contained in $\Omega$." write "Since $S$ is connected, $S\cap\Omega=\emptyset$."
5. Remark 7.4 is stronger than Theorem 3 and has the same proof; it could be named after Theorem 3 in Section 1.2 ("see also Remark~\ref{rem:inner}").
6. Section 1.3: after "of Calvi and Phung and of Chkifa" add "(see the references in \cite{Ou})", since these two bounds have no entry in the bibliography.
