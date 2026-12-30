Curated by Paata Ivanisvili

# Paper audit 1: `paper/pv-cauchy-gluing` (N054)

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue; 10 minor and 9 cosmetic corrections (Section 7). All theorems, lemmas and propositions are true as printed, except the last sentence of Proposition 1.7, whose wording is too wide.

- md5 of the `main.tex` that I read: 2d98e1c10a2f93b3d4cc850bb43070a7 (version 1, 14 pages).
- Start: Wednesday 30 December 2026, 4:45 AM PT. End: 5:13 AM PT.
- **O2 ("typical solutions have no hidden continuum"): checked independently, TRUE.** I found an own proof first and then checked the proof in `audit_hostile.md`; both are correct and different (Section 4). I propose it as part (c) of Theorem 1.2, with a complete proof (correction 3).
- What must be changed outside of the theorems: two sentences are false as stated (4: how often a solution occurs in the list; 7: last sentence of Remark 7.2); Definition 1.6 does not give what the next sentence says (5); one step of a proof is too short (10c); one credit is wrong (8); one quoted source was never opened and is not needed (9).

## 1. Object

`main.tex` of version 1, md5 2d98e1c10a2f93b3d4cc850bb43070a7 (496 lines, 14 pages), branch `cursor/nazarov-48h-hunt-3ca5`, commit efcd7647c. The report of the second auditor (`n054_AUDIT_paper_gluing_2.md`) was not opened while I wrote this report.

## 2. Statements

| Statement | Verdict | Corrections |
|---|---|---|
| Lemma 2.1 (complete metric, density) | VALID | 18 (text after it) |
| Lemma 2.2 (changes near points) | VALID, for 0 < s < 1/4 | 1 |
| Lemma 2.3 (cutting) | VALID; last step of the proof incomplete | 1, 10 |
| Lemma 2.4 (new arc) | VALID | 1, 12 |
| Theorem 1.1 (dense list) | VALID | 13, 10a |
| Theorem 1.2(a), (b) (typical solutions) | VALID | 2 (text after it) |
| Theorem 1.2(c) = O2 | new, VALID (two proofs) | 3 |
| Remark 4.1 | VALID | – |
| Lemma 5.1 (surface with a hole) | VALID | 11, 14a |
| Theorem 1.3(a), (b) (hidden continuum) | VALID | 1, 14b |
| Definition 1.4, sufficient condition for (1.2) | VALID | – |
| Theorem 1.5(a), (b), (c) | VALID | 9, 15 |
| Text after Theorem 1.5 ("only finitely often") | **FALSE as stated** | 4 |
| Remark 6.1 | VALID | 16 |
| Definition 1.6 and the sentence after it | **GAP** in the definition | 5 |
| Proposition 1.7 | VALID WITH FIX (last sentence) | 6 |
| Lemma 7.1 | VALID | – |
| Theorem 1.8(a), (b) | VALID | – |
| Remark 7.2 | first part VALID, last sentence **FALSE as stated** | 7 |

The five "points to attack" of STATUS.md: 1 (Lemma 2.3): the surfaces agree off small discs, correct; the position of the arcs needs 10c. 2 (order of the choices in Lemma 2.4): correct. 3 (last part of Lemma 5.1, hypotheses in Section 5.3; read by the integrator only until now): correct. 4 (coarea argument): correct. 5 (slit maps): correct, now with a formula and [AB] only.

## 3. Proofs, section by section

### 3.1 Sections 2.1–2.3

| Place | What I derived | Result |
|---|---|---|
| Section 2.1, (2.1) | size s+s'+ss' of S'∘S, size s/(1−s) of S^{−1}; both rules | correct |
| Lemma 2.1 | uniform structure with a countable base, separated; Σ: exp(2^{−n−4})−1 ≤ 2^{−n−3}; Q_n = Q_{n+1}∘S_n; closedness of 𝒮 by (1.1) (size s/4+s/4+s²/16 ≤ s); metric on 𝓜∖{0} | correct |
| Lemma 2.2 | area theorem on \|z\| > R/2: \|j(z)−z\| ≤ (R/2)(log 4/3)^{1/2} for \|z\| ≥ R; limit is the identity; S = id+χ(j−id); 2ν(K(2t)) < s | correct |
| (A1), (A2), recollection of the trees | compared with [Arc], Theorems 1.1, 1.2(d), 1.5(c),(d), Section 5.1, (5.1): angle A = π for one horizontal edge, alone or with one up-edge | correct |
| Lemma 2.3 | (T1)–(T3) for T_h, case by case; the walk goes up by h more exactly at the corners without an up-edge; ν_h ∈ 𝓕_0; Lemma 2.2 with s/4 | correct; the last step (position of the arcs) is too short, see Section 7 |
| Lemma 2.4, Step 1 | F_±dz = ∓iπ dν from (A1); cosh of the integral has the same values from both sides; T_j = 1+(2c²/m_j²)(z−a_j)+…; arcsine law | correct |
| Step 2 | L_ww injective: residue at w, O(z^{−2}) at infinity, Green's formula with no contribution of the end points and of infinity | correct |
| Steps 3, 4 | joint continuity of P_{ab,M} at (w,w,0), so η does not depend on a,b; in Step 4 \|k−M\| must be small against M, so δ depends on M: the order of the choices is right; g' ⊂ B(w,(2+ε)δ) | correct; "\|x\| ≤ 2" should be "\|x\| ≤ 3" (cosmetic) |
| Step 5 | sign of ρ̃ against ρq_ab, positivity, 𝓕_0, S_j | correct; the identity ρ̃ = ρq_ab is stated off W_j but used on γ_j ⊂ W_j (cosmetic) |

### 3.2 Sections 3 and 4 (Theorems 1.1 and 1.2)

| Place | What I derived | Result |
|---|---|---|
| Theorem 1.1(a) | product of the DS_l converges uniformly; size exp(2^{−n−4})−1 ≤ 2^{−n−3}; T_{n−1} = T_n∘S_n; ν does not depend on the choice of the motions, since a limit in 𝓜 is unique | correct |
| g_n^{(n)} ⊂ B(w_n, 3δ_n) | the lemma gives B(w,3δ) with δ ≥ δ_n; but it follows from the length: \|p−(a+b)/2\| ≤ \|a−b\| < 2δ_n | correct, one word is missing |
| (3.1) | \|x'−y'\| ≥ e_n(1−4/64), r > e_n/4, length < 2^{−n−1}e_n² | correct |
| Theorem 1.1(b), (c) | maximal elements of 𝒢(ν); s/8+s/8+s²/64 < s | correct; "so many arcs" is in the proof of Lemma 2.3, not in its statement |
| Theorem 1.2, open and dense sets | 1/(2k)−5/(16k) = 3/(16k) > r; (1−s)·2r > r; ℋ(γ∖E'') ≥ r against < r/4 | correct |
| Theorem 1.2(b), Remark 4.1 | density inside 𝒮(B) by Lemmas 2.3 and 2.4 | correct |
| Text after Theorem 1.2 | the potential is defined only for compact support, a typical ν ∈ 𝒮 has support ℂ; "the only domain" is not literally true | wording, see Section 7 |

### 3.3 Section 5 (Theorem 1.3)

| Place | What I derived | Result |
|---|---|---|
| Lemma 5.1, potential | continuity of G at N, submean property at N, total mass m, no mass on N | correct |
| Equation | Plemelj almost everywhere on the arcs; the exceptional set is countable and ν has no atoms | correct |
| Boundary of N, (1), (2) | minimum principle; the cases "both", "one", "none" of the halves B^± in N; boundary bumping gives a subarc of Γ in N; contradiction to (1). No case is missing | correct. Γ must be a part of a longer analytic arc (x may be an end point); the paper does not define "analytic arc" |
| Section 5.2 | Joukowski chart, (5.1), Δu = 2dθ = 2πν_X, van Kampen, type of X by q_n and the equilibrium measure: (1/2π)∫∇q_n·∇p = ∫q_n dμ | correct |
| K_0 finite | one end, total angle nπ at the missing point, so X ≅ ℂ | correct |
| Section 5.3, Steps 1, 2 | (i)–(iii) of Lemma 5.1 for the new surface: 0, L ∈ K*, so Γ_X is closed in X; mass m; K_1 of length 0 and positive capacity | correct |
| Steps 3, 4 | size at most (1+s_1)³(1+3s_1)−1 < 6.2 s_1 < s; c in the convex hull of N; h(z) = z+O(1/z) | correct |

### 3.4 Section 6 (Theorem 1.5)

| Place | What I derived | Result |
|---|---|---|
| Definition 1.4 | v extends continuously to the prime ends, because {H > −∞} is dense (a crosscut that spans an interval of v must cross a ray with a fixed H(v)); almost every line ends at an inner point of a horizontal segment | correct |
| (1.2), sufficient condition | a non-compact component of {u=c} accumulates at an end with limit c | correct |
| (a), curl | coarea; exceptional levels countable (critical points off the folded arcs are vertices); absolute convergence for almost every c | correct |
| (a), divergence, limit | ΔU_0 = 2πν_0; ‖ν_0−ν‖ ≤ \|{H<c_0}\|/π → 0; (6.2) everywhere | correct |
| (b) | \|a\| = 1 from the two distributions; ς a rotation; Σ closed by continuity of translations in measure, finite because v*−v = θ−2v | correct |
| (c) | α_θ = ½(α_0+α_{π/2}) + ½(α_0−α_{π/2})e^{2iθ}, B_0 = half of the span; (1.2) does not depend on f, so (b) may be used for p_θ∘f | correct with the quoted classical theorem |
| Remark 6.1 | base of the slit π/2+π/2 = π, tip 2π; f'(b) = −f(−b) | correct; c_1 is used as a point of 𝕋 and as an angle |
| Text after Theorem 1.5, "every solution occurs in it only finitely often" | remove one class {p,p*} from 𝓛_0: again a folding with (1.2), the same solution. So there are infinitely many foldings for one solution, without any slit | **false as stated**, minor; see Section 7 |

### 3.5 Section 7 (Proposition 1.7, Theorem 1.8)

| Place | What I derived | Result |
|---|---|---|
| Lemma 7.1 | inner points of N in B; N∩B ⊂ Γ; subarc; contradiction | correct |
| Definition 1.6, "So natural data do not change under maps z ↦ az+b" | ν ∼ A_*ν by points N = {p} needs a point p ∈ supp ν with U_ν ≥ U_ν(p) near p. U_ν is only upper semicontinuous, so such a point needs a reason; the text gives none | **gap in the definition**, see Section 7 |
| Proposition 1.7, proof | N a point or a continuum; Ω ∩ N = ∅; lines, levels, rotation | correct |
| Proposition 1.7, last sentence | plane trees exist only for solutions that *fill* graphs; "carried by finitely many arcs" is wider, and the proof needs analytic arcs | wording must be corrected |
| Theorem 1.8(a), (b) | disc and segment of capacity t; (1.3) from Lemma 5.1; circle against segment | correct |
| Remark 7.2, last sentence | the two sets ℂ∖supp are conformally equivalent, not equal. D(ν) = ℂ∖supp ν is a map as in (b), and it separates the two solutions | **wrong as stated**; true for the data of (b) up to conformal equivalence |

### 3.6 Numerical test of Lemma 2.4 (evidence, not a proof)

`n054_AUDIT_paper_gluing_1_code/new_arc_test.py`, own code: ν = arcsine measure of [−1,1], w = 0.5+0.8i, M = 0.05, three pairs a, b. The arcs start at a_1 and a and end at b_1 and b (error below 10^{−6}), length/|a−b| between 1.000 and 1.021, both signs of the masses positive, and |C(ν')| on both arcs halves when the step is halved (5.7·10^{−5} at 16000 nodes). (My first quadrature left out the charge near the end points and gave a residual that did not go to 0; this was an error of the test, corrected with midpoint nodes.) The formula for p_θ was checked for the outside of the disc.

## 4. Second reading of O2 ("typical solutions have no hidden continuum")

**Result: the statement of `second_reader_O2.md` is true.** I found the proof below before I opened the proof in `audit_hostile.md`. It gives more: N need not be full, and neither ν(N) = 0 nor ∂N ⊂ supp ν is used.

**Claim.** Let U_ν(z) = ∫(log|z−w| − log⁺|w|)dν(w). For a typical ν in 𝒮, and for a typical ν in 𝒮(B), there are no continuum N with more than one point and no number u_0 with U_ν = u_0 on N and U_ν ≥ u_0 in a neighbourhood of N.

**Proof.** For k ≥ 1 let 𝓑_k be the set of all ν for which there are N ⊂ {|z| ≤ k} and u_0 with diam N ≥ 1/k, U_ν = u_0 on N, and U_ν ≥ u_0 at all points with distance less than 1/k from N. Every ν with a continuum as in the claim lies in some 𝓑_k. Let ν' ∈ 𝓕 have arcs of diameter less than 1/(4k); such ν' are dense (Lemma 2.3). It is enough to find s > 0 with V_s[ν'] ∩ 𝓑_k = ∅.

1. *Choice of constants (they depend on ν' and k only).* U' = U_{ν'} has finitely many critical points off the arcs. Choose δ < 1/(8k) so small that the δ-neighbourhoods of the arcs and of these points are disjoint. Each of them has diameter less than 1/k. Let A be their union. On {|z| ≤ k} ∖ A we have |∇U'| ≥ c > 0. Choose ρ < min(δ/2, 1/(4k)) such that, for every z_0 in this set, U' ≤ U'(z_0) − cρ/4 on D⁻ = {z ∈ B(z_0,ρ): ∇U'(z_0)·(z−z_0) ≤ −|∇U'(z_0)|ρ/2}, and then ρ_1 < ρ such that |U'−U'(z_0)| ≤ cρ/32 on B(z_0,ρ_1).
2. *A good point.* Let ν'' ∈ V_s[ν'] ∩ 𝓑_k with N, u_0, and λ = ν''−S_*ν', ‖λ‖ < s. N is connected with diameter at least 1/k, so N ⊄ A. Let z_0 ∈ N∖A.
3. *u_0 is too low.* On B(z_0,ρ) we have |U_{S_*ν'}−U'| ≤ C s, and ∫_{|z|≤k+1}|U_λ|dA ≤ C s. Since U_{ν''} ≥ u_0 on D⁻, the mean over D⁻ gives u_0 ≤ U'(z_0) − cρ/4 + Cs + Cs/ρ². So u_0 ≤ U'(z_0) − cρ/8 for small s.
4. *But N is too large for that.* The component E of N ∩ {|z−z_0| ≤ ρ_1} that contains z_0 reaches the boundary, so its capacity is at least ρ_1/4. On E we get U_λ = u_0 − U_{S_*ν'} ≤ −cρ/8 + cρ/32 + Cs. The negative part of λ is at most S_*ν' and has the distance δ/4 from E, so its potential is O(s) there. So U_{λ⁺} ≤ −cρ/32 on E for small s. Integrate with the equilibrium measure ω of E. Since ∫log|z−w|dω(z) ≥ log cap E for all w, we get −cρ/32 ≥ ∫U_{λ⁺}dω ≥ −s(C + log(4/ρ_1)). For small s this is false. ∎

**Comparison with the proof in `audit_hostile.md`, O2 (read afterwards).** That proof shows that the sets ℋ_k are closed (by capacity: \|U_{σ_n}−U_ν\| ≤ C d_n^{1/2} off a set of capacity ≤ C exp(−d_n^{−1/2})) and have no inner points. I checked: u_0 is finite, because N has positive capacity; condition (1) passes to the limit for almost every z after passing to a subsequence with Σ d_n < ∞, and then for all z by means over discs; condition (2) passes by the subadditivity of 1/log(c/cap); for a continuous potential (1) and (2) say that every point of N is a local minimum, so N lies in one arc. **This proof is correct, too.** So the statement has two different proofs by two readers.

**Answers to the two questions of the file.** (1) Yes. (2) Yes for 𝒮(B): if ν is typical and ν ∼ ν', then N is a point, so ν' = A_*ν with A(z) = az+b, and ν' has the same property. So ν ↦ (class of ν) is a natural map that separates the typical solutions in 𝒮(B) up to maps az+b. This map is abstract. The data named in Proposition 1.7 say nothing about a typical ν ∈ 𝒮(B) except its mass, because its support is a closed disc and has no regular point. For 𝒮 the relation is not defined for typical ν (no compact support).

**Consequence for the paper.** The sentence "We do not know which of the two is typical" (Section 1.8) is out of date. I propose a part (c) of Theorem 1.2 with proof, see correction 3.

**Note on Definition 1.6 (sketch, from (C)(b) of the sheet).** There are solutions on a line with compact support without any local minimum of U_ν on the support: let H be constant on nested fat Cantor sets F_1, F_2, … that together have full measure, and lower on the small complementary intervals the smaller they are, at every stage. Then H is upper semicontinuous, (T) holds almost everywhere, and near every boundary point there are lower values. For such ν the definition gives not even ν ∼ ν.

## 5. Quotations and credits (originals opened unless noted)

| Reference | What I compared | Result |
|---|---|---|
| [JN] | arXiv version, p. 4; journal data (Crossref) | quotation exact |
| [MPV] | journal version, p. 306 | quotation exact; the question is the one stated |
| [Arc] | version 2, own build: Theorems 1.1, 1.2, 1.5, 1.6, Definition 1.4, Sections 1.4, 5.1 | numbers and contents right |
| [N054] | parts (B), (C) of the sheet | right |
| [Ham, Section 5] | original | right: the remark is there, with the same reason |
| [Leu] | abstract of the thesis (Caltech repository) | right |
| [LR] | abstract, introduction | right |
| [Bis], [Bis2], [ILRS] | originals: Theorem 3 and the definition of flexible curves; Theorem 1.2; abstract | right |
| [AB, Theorem 6] | original, p. 112 (page image) | Theorem 6 is quoted correctly. **The credit in Section 1.9 is not right:** [AB] says there that the class N_D "has previously been considered by Nevanlinna and Sario", and the footnote to Theorem 6 is "Stated in Nevanlinna [6] and proved in Sario [9]" |
| [AS, Chapter III] | not accessible (only the title of the chapter, pp. 148–195). Not needed: [AB, pp. 109–112] contains the two slit maps p, q for arbitrary regions and a−b > 0, and p_θ = e^{iθ}(cos θ·p − i sin θ·q) | replace the reference by this formula |

## 6. Introduction, abstract, language, form

- I read every sentence of the abstract and of Sections 1, 1.7–1.10 and all remarks a second time after the proofs. Corrections 2, 4, 5b, 6a, 7, 8, 17, 18, 19 come from this reading.
- The statement in Section 1.9 about finite trees (harmonic measure from both sides), the examples after (1.2), the case "K_0 finite", and the capacities of disc, segment and ellipse are right.
- Section 1.8: 𝒮 is a Borel set for the weak topology (atoms: a countable union of closed sets; the principal value: rational ε), so the remark on Borel bijections is right.
- First page, `pdfauthor`, the sentence on the generation of the proofs: as required. No names of companies or products elsewhere, no e-mail addresses. Own build: 14 pages, no warning, no undefined reference, no overfull box.
- With all corrections applied to a private copy: 16 pages, no warning, no overfull box; the numbers of all statements, equations and sections stay the same; the only new number is (4.1) in the proof of Theorem 1.2(c).

## 7. Corrections (all lines refer to the `main.tex` above; every old text occurs exactly once)

**1** (minor). Section 1.2, after the definition of $V_s$, line 75. V_s[ν] and "motion of size s" are defined for 0<s<1/4 only, but Lemmas 2.2, 2.3, 2.4 and Theorem 1.3(b) say "s>0".

Old:

```latex
here $\|\cdot\|$ is the total variation. It is the topology of the following approximation theorem.
```

New:

```latex
here $\|\cdot\|$ is the total variation. (Wherever a motion of size $s$ or a set $V_s[\nu]$ occurs, $0<s<\frac14$ is understood.) This is the topology of the following approximation theorem.
```

**2** (minor). Section 1.4, text after Theorem 1.2, line 103. The potential is defined for compact support only, and a typical ν ∈ 𝒮 has the support ℂ. "The only domain free of charge is the outside" is not literally true, since every smaller domain is free of charge, too.

Old:

```latex
So for a typical solution in $\cS$ there is no open set on which the potential is harmonic, and for a typical solution in $\cS(B)$ the only domain free of charge is the outside of the disc.
```

New:

```latex
So for a typical solution in $\cS$ no non-empty open set is free of charge, and for a typical solution in $\cS(B)$ every open set that is free of charge lies outside of the disc.
```

**3a** (minor (content)). Section 1.4, paragraph before Theorem 1.2, line 94. Definition for part (c), see 3b.

Old:

```latex
and every non-empty open subset of $\cS$ meets $\cS(B)$ for all large $B$.
```

New:

```latex
and every non-empty open subset of $\cS$ meets $\cS(B)$ for all large $B$. In part (c) of the next theorem $U_\nu(z)=\int(\log|z-w|-\log^+|w|)\,d\nu(w)$; this is defined for every finite positive measure, and for compact support it differs from the potential in Section~\ref{ss:question} by a constant.
```

**3b** (minor (content)). Theorem 1.2, line 99. The second reading of O2 is done (Section 4 of this report): the statement is true, with two different proofs. Without it the paper says "We do not know which of the two is typical", which is out of date.

Old:

```latex
\item[(b)] For a typical $\nu\in\cS(B)$ we have $\supp\nu=\overline B$, and again there are no such $\gamma$ and $c$.

```

New:

```latex
\item[(b)] For a typical $\nu\in\cS(B)$ we have $\supp\nu=\overline B$, and again there are no such $\gamma$ and $c$.
\item[(c)] For a typical $\nu\in\cS$, and for a typical $\nu\in\cS(B)$, there are no compact connected set $N$ with more than one point and no number $u_0$ such that $U_\nu=u_0$ on $N$ and $U_\nu\ge u_0$ in a neighbourhood of $N$.

```

**3c** (minor (content)). Section 1.4, text after Theorem 1.2, line 103. Consequence of (c) for the solutions of Theorem 1.3.

Old:

```latex
those in Theorem~\ref{thm:list}, and those in Theorem~\ref{thm:embedding} below form only meager sets.
```

New:

```latex
those in Theorem~\ref{thm:list}, and those in Theorem~\ref{thm:embedding} below form only meager sets. By (c) and Lemma~\ref{lem:hole} the solutions in Theorem~\ref{thm:hidden} below form a meager set, too, although those in its part (b) are dense in $\cS$.
```

**3d** (minor (content)). Section 4, end of the proof of (b), line 332. Proof of (c).

Old:

```latex
So $\mathcal U(B')\cap\cS(B)$ is open and dense in $\cS(B)$, and the proof of (a) can be repeated in $\cS(B)$.\qed

```

New:

```latex
So $\mathcal U(B')\cap\cS(B)$ is open and dense in $\cS(B)$, and the proof of (a) can be repeated in $\cS(B)$.

\emph{Proof of \textup{(c)}.} For $k\in\N$ let $\mathcal B_k$ be the set of all $\nu\in\cS$ for which there are a compact connected set $N\subset\{|z|\le k\}$ with $\diam N\ge\frac1k$ and a number $u_0$ such that $U_\nu=u_0$ on $N$ and $U_\nu(z)\ge u_0$ whenever $\dist(z,N)<\frac1k$. Every $\nu$ with $N$ and $u_0$ as in (c) belongs to $\mathcal B_k$ for all large $k$. By Lemma~\ref{lem:cut} the solutions in $\cF_0$ all of whose arcs have diameters less than $\frac1{4k}$ are dense in $\cS$, and those among them whose arcs lie in $B$ are dense in $\cS(B)$. So it is enough to find for every such solution $\nu'$ a number $s>0$ with $V_s[\nu']\cap\mathcal B_k=\emptyset$.

Let $U'=U_{\nu'}$. Off the arcs $\nabla U'=\overline{\cC\nu'}$ has only finitely many zeros. We choose $\delta<\frac1{8k}$ so small that the $\delta$-neighbourhoods of the arcs and of these zeros are disjoint. Let $A$ be their union. These neighbourhoods are connected, and their diameters are less than $\frac1{2k}$. So a connected set with a diameter of at least $\frac1k$ is not contained in $A$. On the compact set $A'=\{|z|\le k\}\setminus A$ we have $|\nabla U'|\ge c$ with some $c>0$. By Taylor's formula there are $\varrho\in(0,\frac\delta2)$ and $\varrho_1\in(0,\varrho)$ such that for all $z_0\in A'$
\begin{equation}\label{eq:halfdisc}
U'\le U'(z_0)-\tfrac{c\varrho}4\ \text{ on }D(z_0),\qquad|U'-U'(z_0)|\le\tfrac{c\varrho}{32}\ \text{ on }\{|z-z_0|\le\varrho_1\},
\end{equation}
where $D(z_0)$ is the set of all $z$ with $|z-z_0|<\varrho$ and $\nabla U'(z_0)\cdot(z-z_0)<-\frac\varrho2|\nabla U'(z_0)|$. In what follows $C$ denotes numbers that depend only on $k,\nu',\delta,\varrho,\varrho_1$, and $s$ is small.

Suppose that there is $\nu''\in V_s[\nu']\cap\mathcal B_k$, with $N$ and $u_0$. Let $S$ be the motion and $\lambda=\nu''-S_*\nu'$, so $\|\lambda\|<s$. There is a point $z_0\in N\setminus A$. For $|z-z_0|<\varrho$ the distance from $z$ to the arcs is at least $\frac\delta2$, and so $|U_{S_*\nu'}-U'|\le Cs$. Moreover, $\int_{\{|z|\le k+1\}}|U_\lambda|\,dA\le Cs$, because the integral of $\bigl|\log|z-w|-\log^+|w|\bigr|$ over this disc is a bounded function of $w\in\C$. On $D(z_0)$ we have $U_{\nu''}\ge u_0$. The mean over $D(z_0)$ gives
\[
u_0\le U'(z_0)-\tfrac{c\varrho}4+Cs\le U'(z_0)-\tfrac{c\varrho}8 .
\]
Let $K$ be the component of $N\cap\{|z-z_0|\le\varrho_1\}$ that contains $z_0$. As $\diam N>2\varrho_1$, it meets the circle $|z-z_0|=\varrho_1$. So its diameter is at least $\varrho_1$, and its logarithmic capacity is at least $\frac{\varrho_1}4$. On $K$ we have $U_{\nu''}=u_0$, and with \eqref{eq:halfdisc}
\[
U_\lambda=u_0-U_{S_*\nu'}\le-\tfrac{c\varrho}8+\tfrac{c\varrho}{32}+Cs .
\]
Let $\lambda=\lambda^+-\lambda^-$ be the Jordan decomposition. Since $\lambda^-\le S_*\nu'$, the measure $\lambda^-$ has no charge at distances less than $\frac\delta4$ from $K$; so $|U_{\lambda^-}|\le Cs$ on $K$, and $U_{\lambda^+}\le-\frac{c\varrho}{32}$ on $K$. Let $\omega$ be the equilibrium measure of $K$. For all $w\in\C$ we have $\int\log|z-w|\,d\omega(z)\ge\log\frac{\varrho_1}4$, hence $\int(\log|z-w|-\log^+|w|)\,d\omega(z)\ge-C$. So
\[
-\tfrac{c\varrho}{32}\ge\int U_{\lambda^+}\,d\omega=\iint\bigl(\log|z-w|-\log^+|w|\bigr)\,d\omega(z)\,d\lambda^+(w)\ge-Cs ,
\]
which is false for small $s$. So $V_s[\nu']\cap\mathcal B_k=\emptyset$ for small $s$. Hence the inner points of $\cS\setminus\mathcal B_k$ are dense in $\cS$, and those in $\cS(B)$ are dense in $\cS(B)$. As in (a) and (b), a typical solution belongs to no $\mathcal B_k$.\qed

```

**3e** (minor (content)). Section 1.8, first paragraph, line 167. Out of date by Theorem 1.2(c).

Old:

```latex
So the solutions that are determined by natural data and those that are not are both dense. We do not know which of the two is typical.
```

New:

```latex
So the solutions that are determined by natural data and those that are not are both dense. The first ones are typical, in the following sense. If $\nu$ has compact support and the property in Theorem~\ref{thm:typical}(c), and if $\nu\sim\nu'$, then $N$ and $N'$ are points, and $\nu'$ is the image of $\nu$ under a map $z\mapsto az+b$; so $\nu'$ has this property, too. Hence the map $D$ is natural for which $D(\nu)$ is the set of all images of $\nu$ under such maps if $\nu$ has this property, and $D(\nu)=\emptyset$ otherwise; and it separates the typical solutions in $\cS(B)$ up to maps $z\mapsto az+b$. But $D$ is no explicit description. The data in Proposition~\ref{prop:natural} say nothing about a typical $\nu\in\cS(B)$ except its total mass, because its support is a disc.
```

**3f** (minor (content)). Abstract, last sentence, line 48. Theorem 1.2(c); and "bounded from below" needs "by a positive constant".

Old:

```latex
has the whole plane as its support and has no arc on which its density is bounded from below.
```

New:

```latex
has the whole plane as its support, has no arc on which its density is bounded from below by a positive constant, and has no hidden continuum of the above kind.
```

**4** (minor). Section 1.6, text after Theorem 1.5, line 142. False as stated. Take one class {p,p*} out of 𝓛_0: this is again a locally finite folding with (1.2), without any slit, and f restricted to the new surface gives the same solution. So one solution belongs to infinitely many foldings. Theorem 1.5(b) is a statement for one given folding.

Old:

```latex
Apart from slits that are glued to themselves and change nothing in $X$, every solution occurs in it only finitely often up to maps $z\mapsto az+b$.
```

New:

```latex
For one given folding every solution occurs in it only finitely often, up to maps $z\mapsto az+b$, by (b). Different foldings of the same solution have the same $H$ and the same partners almost everywhere, up to a rotation and a constant. They can differ, for example, by slits that are glued to themselves and by classes of points that are left out of $\mathcal L_0$.
```

**5a** (minor). Definition 1.6, line 146. ν ∼ A_*ν by points N = {p} needs a point p of the support at which U_ν has a local minimum. U_ν is only upper semicontinuous, and there are solutions on a line with compact support without such a point (sketch in the note at the end of Section 4). For these ν not even ν ∼ ν holds, and the sentence "So natural data do not change under maps az+b" fails. For points condition (1.3) is not needed anywhere.

Old:

```latex
such that $h_*\nu=\nu'$, $U_{\nu'}\circ h=U_\nu+\mathrm{const}$, and
\begin{equation}\label{eq:plus}
```

New:

```latex
such that $h_*\nu=\nu'$, $U_{\nu'}\circ h=U_\nu+\mathrm{const}$, and, if $N$ and $N'$ are full continua,
\begin{equation}\label{eq:plus}
```

**5b** (minor). Section 1.7, text after Definition 1.6, line 153. See 5a: the converse direction was missing.

Old:

```latex
If $N$ and $N'$ are points, then $h(z)=az+b$. So natural data do not change under maps $z\mapsto az+b$.
```

New:

```latex
If $N$ or $N'$ is a point, then both are points and $h(z)=az+b$. Conversely, $\nu$ is related to its image under every map $z\mapsto az+b$, $a\ne0$; for $N$ one can take any point of $\supp\nu$. So natural data do not change under maps $z\mapsto az+b$.
```

**6a** (minor). Proposition 1.7, last sentence, line 156. Plane trees are defined for the solutions in 𝓕 only. "Carried by finitely many arcs" is wider: such a solution need not fill the arcs, the C¹ arcs need not be analytic, and then the proof does not apply.

Old:

```latex
So the combs and the plane trees of the solutions that are carried by finitely many arcs, and the foldings
```

New:

```latex
So the combs and the plane trees of the solutions in $\cF$, and the foldings
```

**6b** (minor). Section 7.1, end of the proof, line 466. See 6a.

Old:

```latex
If $\nu$ is carried by finitely many disjoint analytic arcs, all points of its support are regular.
```

New:

```latex
If $\nu\in\cF$, then all points of $\supp\nu$ are regular, because the arcs are analytic by (A1).
```

**7** (minor). Remark 7.2, last sentence, line 474. Wrong as stated. The sets ℂ∖supp ν^N and ℂ∖supp ν^{N'} are different, so D(ν) = ℂ∖supp ν, a map as in (b), separates the two solutions. The remark proves the statement for the conformal type of this set with its potential.

Old:

```latex
So (a) remains true for maps $D$ that use natural data and the data in (b) together.
```

New:

```latex
So (a) remains true for maps $D$ that use, together with natural data, the open set $\C\setminus\supp\nu$ and the potential in it, if both are used only up to conformal maps and additive constants.
```

**8a** (minor (credit)). Section 1.9, "Removable sets", line 176. [AB, p. 112]: "The former has previously been considered by Nevanlinna [6] and Sario [9]" (the class N_D), and the footnote to Theorem 6: "Stated in Nevanlinna [6] and proved in Sario [9]."

Old:

```latex
The class $N_D$ and its relation to injective holomorphic functions are due to Ahlfors and Beurling \cite{AB}.
```

New:

```latex
The class $N_D$ was considered by Nevanlinna and by Sario before \cite{AB}. Its characterization by injective holomorphic functions, \cite[Theorem~6]{AB}, was stated by Nevanlinna and proved by Sario, as Ahlfors and Beurling say there on p.~112.
```

**8b** (minor (credit)). Section 1.6, text after Theorem 1.5, line 142. See 8a.

Old:

```latex
The compact sets in (c) form the class $N_D$ of Ahlfors and Beurling \cite[Theorem~6]{AB}.
```

New:

```latex
The compact sets in (c) form the class $N_D$, see \cite[Theorem~6]{AB}.
```

**9a** (minor). Section 6.3, proof of Theorem 1.5(c), line 453. The statement is right, but it is quoted from [AS], which nobody has opened, and [AB] does not contain it in this form. [AB, pp. 109–112] has the two slit maps p, q for arbitrary regions and a ≠ b; the rest is one line. "Complement of slits" is not needed.

Old:

```latex
By classical results on extremal conformal maps (Gr\"otzsch; see \cite{AB} and \cite[Chapter~III]{AS}) there are for every $\theta\in[0,\pi)$ an injective holomorphic function $p_\theta(z)=z+\frac{\alpha_\theta}z+\dots$ on $f(X)$, which maps it onto the complement of slits in one direction, and numbers $A_0$, $B_0$ with $\alpha_\theta=A_0+B_0e^{2i\theta}$; moreover $B_0=0$ only if every injective holomorphic function on $f(X)$ is a M\"obius map. So here $B_0\ne0$, and the maps $p_\theta\circ f$ are infinitely many different normalized maps.
```

New:

```latex
We use the classical parallel slit maps, see \cite[pp.~109--112]{AB}. Let first $\Omega\ni\infty$ be a domain that is bounded by finitely many analytic curves, and let $p(z)=z+\frac az+\dots$ and $q(z)=z+\frac bz+\dots$ be the conformal maps of $\Omega$ onto domains that are bounded by horizontal and by vertical slits. For $\theta\in[0,\pi)$ let $p_\theta=e^{i\theta}(\cos\theta\,p-i\sin\theta\,q)=z+\frac{\alpha_\theta}z+\dots$; so $\alpha_\theta=\frac{a+b}2+\frac{a-b}2e^{2i\theta}$. On every boundary curve $\Im(e^{-i\theta}p_\theta)=\cos\theta\,\Im p-\sin\theta\,\Re q$ is constant. By the argument principle $p_\theta$ is injective. Now we exhaust $f(X)$ by such domains. In the limit we get, as in \cite[p.~112]{AB}, functions $p$, $q$ and $p_\theta$ on $f(X)$ with the same relations. They are injective, because they are normalized limits of injective functions. By \cite[(20) and Theorem~6]{AB} $a=b$ only if every injective holomorphic function on $f(X)$ is a M\"obius map. So here $a\ne b$, and the maps $p_\theta\circ f$ are infinitely many different normalized maps.
```

**9b** (minor). Bibliography, line 482. No longer quoted after 9a.

Old:

```latex
\bibitem[AS]{AS} L.~V.~Ahlfors and L.~Sario, \emph{Riemann Surfaces}, Princeton Mathematical Series \textbf{26}, Princeton University Press, Princeton, N.J., 1960.

```

New:

(delete)

**10a** (minor). Lemma 2.3, statement, line 239. The proof of Theorem 1.1(c) uses "so many arcs that 2^{−N} < s/8", but the lemma says nothing about the number of the arcs.

Old:

```latex
with $\nu'(\C)=\nu(\C)$ such that every arc of $\nu'$ lies in the $s$-neighbourhood of the closure of a component of $E\setminus Y_0$, where $E$ is the union of the arcs of $\nu$.
```

New:

```latex
with $\nu'(\C)=\nu(\C)$ that fills more than $|Y_0|$ arcs, such that every one of these arcs lies in the $s$-neighbourhood of the closure of a component of $E\setminus Y_0$, where $E$ is the union of the arcs of $\nu$.
```

**10b** (minor). Lemma 2.3, proof, line 245. See 10a.

Old:

```latex
and its arcs are the horizontal edges of $T_h$. At their end points
```

New:

```latex
and its arcs are the horizontal edges of $T_h$. There are more than $|Y_0|$ of them, because the closure of every component of $E\setminus Y_0$ contains at least one horizontal edge of $T$. At their end points
```

**10c** (minor). Lemma 2.3, end of the proof (STATUS, point 1), line 247. Gap. The text describes an arc of ν_h outside of the discs of radius s/2 only. It does not say why the arc cannot enter the disc about a point of Y that is far from its own component. This is true, but it needs small s (disjoint discs) and the connectedness of the arc.

Old:

```latex
So the complement of the image of the outside of these discs lies in the discs of radius $\frac s2$. An arc of $\nu_h$ is outside of them the image of a part of one component of $E\setminus Y_0$. This proves the first claim.
```

New:

```latex
So the complement of the image of the outside of these discs lies in the discs of radius $\frac s2$. We may assume that $s$ is so small that the discs of radius $s$ about the points of $Y$ are disjoint, that each of them meets only those horizontal edges of $T$ that end at its centre, and that none of them contains a horizontal edge. Let $g'$ be an arc of $\nu_h$, and let $e$ be the horizontal edge of $T$ from which it comes. Outside of the discs of radius $\frac s2$ the points of $g'$ are images of points of $e$, so their distance from $e$ is less than $\frac s4$; and there are such points, because $e$ has points outside of the discs of radius $\frac{3s}4$. Since $g'$ is connected, it meets only the discs of radius $\frac s2$ about the end points of $e$. So $g'$ lies in the $s$-neighbourhood of $e$, and $e$ lies in the closure of one component of $E\setminus Y_0$. This proves the first claim.
```

**11** (cosmetic). Section 1.10, conventions, line 185. ρ_+, F_±, dw and "analytic arc" are used but not explained. The end points matter: in Lemma 5.1, part (2), x may be an end point.

Old:

```latex
under an injective $C^1$ map whose derivative does not vanish. We use
```

New:

```latex
under an injective $C^1$ map whose derivative does not vanish. An \emph{analytic arc} is an arc that is contained in a longer open real-analytic arc. Arcs are oriented; the index $+$ means the boundary value from the left side, $-$ that from the right side, and $dw=\tau\,ds$ with the unit tangent vector $\tau$. We use
```

**12a** (cosmetic). Lemma 2.4, Step 4, line 285. Uniform convergence for |x| ≤ 2 gives injectivity only for |x| < 2−ε. The proof gives the convergence for |x| ≤ 3.

Old:

```latex
it tends to $x$ uniformly for $|x|\le2$.
```

New:

```latex
it tends to $x$ uniformly for $|x|\le3$.
```

**12b** (cosmetic). Lemma 2.4, Step 5, line 287. The identity is stated outside of the sets W_j, but it is used on the loops γ_j ⊂ W_j.

Old:

```latex
Outside of the sets $W_j$ and of a disc about $w$ we have $\widetilde\rho=\rho\,q_{ab}$, since both functions have the same square and the same behaviour at infinity.
```

New:

```latex
For small changes $E'$ lies inside of the loops $\gamma_0,\dots,\gamma_n$. On these loops and outside of them we have $\widetilde\rho=\rho\,q_{ab}$, since both functions have the same square there and the same behaviour at infinity.
```

**13** (cosmetic). Section 3, construction, line 298. Lemma 2.4 gives the disc B(w,3δ), and δ_n may be smaller than δ. The bound for the length gives B(w_n,3δ_n).

Old:

```latex
and an arc $g_n^{(n)}\subset B(w_n,3\delta_n)$ with the end points $a_n,b_n$ and the mass $m_n$; moreover
```

New:

```latex
and an arc $g_n^{(n)}$ with the end points $a_n,b_n$ and the mass $m_n$, which lies in $B(w_n,3\delta_n)$, because its length is at most $2|a_n-b_n|$; moreover
```

**14a** (cosmetic). Lemma 5.1(ii), line 345. Γ_X must be closed in X, so that ν has compact support.

Old:

```latex
$\supp\nu_X$ is contained in a closed set $\Gamma_X\subset X\setminus\{\infty\}$ that is near each
```

New:

```latex
$\supp\nu_X$ is contained in a closed subset $\Gamma_X$ of $X$, $\infty\notin\Gamma_X$, that is near each
```

**14b** (cosmetic). Section 5.3, Step 2, line 394. Step 1 gives U ≥ u_0 near compact subarcs of the open arc.

Old:

```latex
Let $\sigma\subset g$ be a closed subarc that contains $x_0$ as an inner point,
```

New:

```latex
Let $\sigma$ be a compact subarc of the open arc $g$ that contains $x_0$ as an inner point,
```

**15** (cosmetic). Section 6.1, first lines, line 410. "The coordinate z∘f^{-1}, that is, z itself" is not clear.

Old:

```latex
In a coordinate $z$ at $\infty$ with a simple pole $u=m\log|z|+\kappa+o(1)$; we use the coordinate $z\circ f^{-1}$, that is, $z\in\C$ itself.
```

New:

```latex
The function $f$ is a coordinate of $X$ at $\infty$ with a simple pole. So $u\circ f^{-1}(z)=m\log|z|+\kappa+o(1)$ for $z\to\infty$, with a constant $\kappa$.
```

**16** (cosmetic). Remark 6.1, line 447. c_1 is a point of 𝕋, but H is a function of the angle.

Old:

```latex
Change only one value of $H=0$: let $H(c_1)=1$, and glue the two sides of the slit $\{v=c_1,0<u\le1\}$
```

New:

```latex
Let $c_1=e^{iv_1}$. Change only one value of $H=0$: let $H(v_1)=1$, and glue the two sides of the slit $\{v=v_1,0<u\le1\}$
```

**17** (cosmetic). Section 1.9, "Typical objects", line 178. Lemma 2.4 does not use (1.1).

Old:

```latex
Both rest on \eqref{eq:B}.
```

New:

```latex
The first rests on \eqref{eq:B}, the second on (A1); see Lemmas~\ref{lem:complete} and~\ref{lem:newarc}.
```

**18** (cosmetic). Section 2.1, text after Lemma 2.1, line 213. The metric comes from the metrization theorem and is not explicit; the uniform structure is.

Old:

```latex
with respect to an explicit distance.
```

New:

```latex
with respect to the uniform structure given by the sets $V_s$.
```

**19** (cosmetic). Section 1.8, second paragraph, line 169. Say which Polish space.

Old:

```latex
because $\cS$ is an uncountable Borel subset of a Polish space.
```

New:

```latex
because $\cS$ is an uncountable Borel subset of a Polish space, the finite positive measures with the weak topology.
```

After corrections 3 and 9 change in STATUS.md: "O2 … is not in the paper" and "[AS]: not opened".

## 8. Optional improvements

1. Section 1.2: "\cite[Theorem~1.6 and the remark after it]{Arc}", since the existence of solutions on countably many circles stands in the remark.
2. Section 1.4: "for all large $B$" could be "for all discs $B$ that contain a certain compact set".
3. End of Section 5.2: "it is the conformal type of $X$ that decides" is shown there for these surfaces only; "for these surfaces" would make this clear.

## 9. Sheet N054, part (M) (lines of `problem.tex`, md5 adc3d6acd996d58d680a0429123cb956)

Parts (a), (c), (e) agree with the paper. Corrections:

**S1** (minor). (M)(b), end, line 376. New: Theorem 1.2(c) of the paper.

Old:

```latex
and this is why the comb-like domain in (C)(b) exists for all of them.
\item[(c)] \emph{A comb with its gluing rule
```

New:

```latex
and this is why the comb-like domain in (C)(b) exists for all of them. \emph{Moreover, for a typical $\nu$ in $\mathcal S$ or in $\mathcal S(B)$ there is no compact connected set with more than one point on which the potential is constant and near which it is not smaller.} So the measures in (c) are few in the sense of Baire, although they are dense.
\item[(c)] \emph{A comb with its gluing rule
```

**S2** (minor). (M)(d), line 378. As correction 5a.

Old:

```latex
and if the potentials are constant on $N$, $N'$ and not smaller near these sets.
```

New:

```latex
and if, in the case of full continua, the potentials are constant on $N$, $N'$ and not smaller near these sets.
```

**S3** (minor). (M)(d), line 378. The paper proves this for lines that end at regular points only.

Old:

```latex
the levels, up to one additive constant, at which the lines of steepest descent from infinity end; the pairs of lines that end at the same regular point of the support (a point near which the support lies on an analytic arc);
```

New:

```latex
the levels, up to one additive constant, at which lines of steepest descent from infinity end at regular points of the support (points near which the support lies on an analytic arc); the pairs of lines that end at the same regular point;
```

**S4** (minor). (M), "What this excludes", line 381. Out of date.

Old:

```latex
We do not know whether natural data determine a typical solution.
```

New:

```latex
A typical $\nu\in\mathcal S(B)$ is related only to its images under maps $z\mapsto az+b$, by (b); but we know no explicit natural data that determine it.
```

**S5** (minor). "What is open", typical solutions, line 580. Out of date.

Old:

```latex
Does the comb, or do other natural data, determine a typical solution? By (M)(d) they do not separate all solutions.
```

New:

```latex
Does the comb, or do other explicit data, determine a typical solution? By (M)(d) natural data do not separate all solutions; by (M)(b) the reason for this, a hidden continuum, is absent for typical solutions.
```

**S6** (cosmetic (credit)). (M)(e), end, line 379. As correction 8.

Old:

```latex
(class $N_D$ of Ahlfors and Beurling \cite{AB50})
```

New:

```latex
(class $N_D$, see \cite[Theorem~6]{AB50})
```

After the merge: "draft, paper audit pending" (last paragraph before the bibliography) and the number of pages.
