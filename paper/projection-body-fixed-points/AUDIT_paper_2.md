# Paper audit 2: `paper/projection-body-fixed-points/` (N108), version 1

**Auditor:** paper auditor 2. I worked independently and read no other auditor's report.

**Audited files:**
- source commit `8b1483d9` (working tree);
- `main.tex`, md5 `66084da6eb492b5094b649f8f61f7381`;
- `main.pdf`, md5 `f38137b70fe1b876e9b4779a9a6a8924`, 15 pages.

**Scratch code:** `code_audit2/`, containing `audit2_formulas.py`, `audit2_L.py` and `audit2_matroid.py`, each with its `.txt` output. Everything ran single-threaded under `nice -n 10`. Builds and reruns were done only in copies under `/tmp`. I made no git writes and did not edit `main.tex`.

## Verdict: PASS WITH FIXES

I found no mathematical error.
- Every proof I rederived is correct, including the two ‡ items: the face lemma and the bookkeeping of Case B.
- Every constant and formula I checked is right.
- The numerics reproduce.
- The formalities pass, and the build is clean.

The eight required fixes below correct citations, wording and labelling. F6 is the only one that touches a proof: it replaces an incomplete one-line justification of a standard lemma with a complete two-line argument. None of the fixes changes a statement.

The eight replacements were applied together to a scratch copy (`/tmp/audit2_fixcheck`). That copy compiles cleanly: no warnings, no overfull or underfull boxes, still 15 pages.

## Required fixes

Each old text below occurs exactly once in `main.tex`. I checked this by counting exact-string occurrences.

### F1. Line 92 (§1.2, "Near the ball"): Ortega-Moreno and Schuster do not treat Π

Old:
```tex
and Ortega-Moreno and Schuster \cite{OMS21} proved the analogous statement for regular even Minkowski valuations.
```
New:
```tex
and Ortega-Moreno and Schuster \cite{OMS21} proved the analogous statement, with balls in place of ellipsoids, for sufficiently regular even Minkowski valuations intertwining rigid motions; their results do not cover $\Pi$ itself \cite[\S1]{OMS21}.
```

Reason:
- [OMS21, Theorem 1] assumes a C²₊-regular, translation-invariant, even Minkowski valuation of degree 2 ≤ i ≤ n−1 that commutes with SO(n). Its conclusion is that K "must be a Euclidean ball".
- In their §1 (arXiv:2104.11552v1, p. 5) they say that their Theorem 6.1 recovers Ivaki's results for the projection bodies of order 2 ≤ i ≤ n−2, and that "the case i = n−1 is not covered due to affine contravariance of Π".
- As currently written, the sentence reads as if [OMS21] generalized [Iva18], which is the case of Π itself.

### F2. Line 557 (§7, "The classification"): the same point

Old:
```tex
Only local results are known \cite{SZ17,Iva18,OMS21}.
```
New:
```tex
Only local results are known \cite{SZ17,Iva18}; for other Minkowski valuations see \cite{OMS21}.
```

### F3. Line 138 (§1.5): Saroglou's Weil bodies have factors of dimension at most 2

Old:
```tex
the products are Saroglou's Weil bodies \cite{Sar15}.
```
New:
```tex
the products whose factors are segments and centrally symmetric planar convex bodies are Saroglou's Weil bodies \cite{Sar15}.
```

Reason:
- Saroglou defines the term in [Sar15, §1, p. 2] (arXiv:1409.4347): "cartesian products of symmetric convex bodies of dimension 1 or 2. We will call such bodies 'Weil bodies'".
- The family of Corollary `cor:family` also contains products with ball factors B^k, k ≥ 3, and these are not Weil bodies.
- Line 94 already states Saroglou's definition correctly.

### F4. Line 288 (§3.3, fact (i)): Basterfield and Kelly's result is not restricted to real projective space

Old:
```tex
for points of real projective space this is due to Motzkin \cite[Theorem~$T_d$]{Mot51} and Basterfield and Kelly \cite{BK68}, and for finite geometric lattices to Greene \cite{Gre70},
```
New:
```tex
for points of real projective space this is due to Motzkin \cite[Theorem~$T_d$]{Mot51}, for incidence spaces to Basterfield and Kelly \cite{BK68}, and for finite geometric lattices to Greene \cite{Gre70},
```

Reason:
- The BK68 abstract (Crossref, DOI 10.1017/S0305004100043243) begins "Suppose N is a set of points of a d-dimensional incidence space S".
- Heron [Her73, Introduction] credits both Basterfield–Kelly and Greene with the inequality "in any combinatorial geometry".

The rest of facts (i) and (ii) is accurate:
- Greene [Gre70] proves, in Theorem 1, that w(1) ≤ w(i) for 2 ≤ i ≤ n−1. In Theorem 2 he proves that w(1) = w(i) if and only if i = n−1 and the lattice is modular; he notes that the "if" part is Dilworth's.
- Motzkin's T_d reads "Any n points in d-space that are not on one hyperplane determine at least n connecting hyperplanes".
- Heron's Theorem 1, together with his introduction, is fact (ii) in substance.

### F5. Line 140 (§1.5): the 2006 book was not searched

Old:
```tex
we did not find them in \cite{Gar06,Gar26,MSY25,MS26,OMS21,Sar15,SZ17}.
```
New:
```tex
we did not find them in \cite{Gar26,MSY25,MS26,OMS21,Sar15,SZ17}.
```

Reason:
- According to `STATUS.md` (its source list and flagged item 2), only the 2026 update [Gar26] was consulted, not the book [Gar06] itself.
- [Gar26] covers the question. I read Version 3.0: its report under Problem 4.4 lists only Saroglou–Zvavitch, Ivaki's two papers, Schneider's case i = 1, Ortega-Moreno–Schuster, and Saroglou's inclusions.

### F6. Line 174 (proof of Lemma `lem:faces`): "by approximation" is incomplete

Old:
```tex
For zonotopes this is the formula for faces of Minkowski sums of segments \cite[\S1.7]{Sch14}, and the general case follows from it by approximation; see \cite[\S3.5]{Sch14}.
```
New:
```tex
The support function of $F(K,u)$ is the directional derivative $h_K'(u;\cdot)$ of $h_K$ at $u$ \cite[\S1.7]{Sch14}. Differentiating under the integral sign, which is justified because the difference quotients of $|\langle\cdot,v\rangle|$ in a direction $x$ are bounded by $|\langle x,v\rangle|$, gives $h_{Z(\mu)}'(u;x)=\langle x,x_u\rangle+\int_{u^\perp}|\langle x,v\rangle|\dd\mu(v)$ with $x_u=\int_{\langle u,v\rangle\ne0}\operatorname{sgn}\langle u,v\rangle\,v\dd\mu(v)$, and this is the support function of $x_u+Z(\mu|_{u^\perp})$.
```

Reason:
- Under Hausdorff convergence, faces are only upper semicontinuous: lim sup F(K_k,u) ⊆ F(K,u). Approximating by zonotopes therefore does not give the face formula without further argument.
- The locator [Sch14, §3.5] for this step has not been checked by anyone.
- The lemma itself is correct, and every main proof uses it. The replacement is self-contained and uses only macros defined in the preamble (`\dd`, `\operatorname`).

### F7. Line 513 (§5.3, the paragraph after Proposition `prop:cyl`): an unlabelled numerical value

Old:
```tex
Note that $\max L^{*2}1=2.128>2$, so a two-step bound does not give $r(L)\le\sqrt2$.
```
New:
```tex
Note that $\max L^{*2}1\approx2.128>2$ \numerical, so a two-step bound does not give $r(L)\le\sqrt2$.
```

Reason: the value is computed numerically. I get 2.128344, attained at θ = π/4 (`code_audit2/audit2_L.txt`, item (d)). The paragraph is outside §6, where the blanket [numerical] label applies.

### F8. Line 561 (§8): one stored output cannot be reproduced exactly

Old:
```tex
every script was rerun and its stored output reproduced exactly;
```
New:
```tex
every script was rerun and its stored output reproduced exactly, except for the timing line of \texttt{test\_rev.txt};
```

Reason:
- I reran every script in a copy under `/tmp/audit2_rerun`. Every `.txt` and `.json` output reproduced byte for byte, with one exception.
- The exception is the first line of `test_rev.txt`, which prints a wall-clock time (`print("prep", time.time()-t)`). The stored line is `prep 0.2011…`; my rerun gave `prep 0.1631…`.

## Optional suggestions (not required)

- **S1.** Line 130: change "numerically only ellipsoids occur" to "in our numerical experiments only ellipsoids were found". The evidence is 13 iterations and 6 fixed-point searches at N = 60 and N = 120, as §6.2 itself says.
- **S2.** Lines 87 and 224: change `\cite[p.~570]{Sch14}` to `\cite[pp.~570--571]{Sch14}`. This is the locator used by [MSY25, §9.2] ("[68, pp. 570-571]") and by [Gar26] under Problem 9.1 ("[254, pp. 570–1]"); [SZ17, §1] has "[Sc2, pp 570]". None of us checked it against the book.
- **S3.** Line 96: add [MS26, §1] as a second report of the Chen–Feng–Li–Xi–Xu result. Mielke-Sulz writes: "In a recent preprint, Chen, Feng, Li, Xi, and Xu prove the Petty conjecture in dimension three, including the equality cases".
- **S4.** Line 431 (Case B): say that the atom comparison h_{C''}(e) = ta holds identically, since h_{C''}(e) = 4a·h_Z(n) = ta. The information therefore comes from the non-atomic comparison and the area identity.
- **S5.** Line 306 (Remark `rem:weilR3`): add `\numerical` after "confirmed numerically", following the labelling convention of §1.5. My own exhaustive check gives 5671 spanning subsets and 691 solutions, all near-pencils, with no mismatch.
- **S6.** Lines 15–16: Lemma S and Lemma M are open statements. Consider naming them "Lemma S (open)" and "Lemma M (open)", or "Problem S/M", in `\newtheorem*`, so that a reader who jumps to §7 does not take them for proved lemmas.
- **S7.** Line 90: the link between Weil's incidence theorems and [Mot51, KM58] comes from Weil's reference list, which the hostile audit took from the publisher page, not from [BL88, §1]. Writing "… in real projective space; Weil cites [Mot51, KM58]" would be more exact.
- **S8.** Line 524: two of the ten runs counted as "at the discretization floor" were still decreasing slowly at step 40:
  - `mix_t0.3`: 1.351 → 1.318 × 10⁻⁴;
  - `mix_t0.6`: 1.253 → 1.244 × 10⁻⁴.

  "End between 1.22 and 1.32 × 10⁻⁴" would be exact.
- **S9.** Fact (i), optional: mention that the "if" part of Greene's equality case goes back to Dilworth, as Greene himself states.

## What I verified

### Mathematics

I derived the key steps myself before reading each proof.

**Section 3 (results known in substance).**
- **(FP) ⇒ (P2) with c = |ΠK|/|K|.** The proof uses the GL-invariance of P, Schneider's equality case, origin symmetry, and the mixed-volume identity V(K[d−1],ΠL) = V(L[d−1],ΠK). Correct.
- **Product formula.** The formula is Π(K₁×K₂) = (|K₂|ΠK₁) × (|K₁|ΠK₂). The proof:
  - uses the convention d_i = 1, under which the projection body of a segment is [−1,1];
  - writes S_{K₁×K₂} as |K₂| S_{K₁} on S^{d₁−1} plus |K₁| S_{K₂} on S^{d₂−1};
  - then applies Cauchy's formula.

  Numerically, on 16 products in ℝ², ℝ³ and ℝ⁴ with non-symmetric factors, the maximum relative error is 5.5 × 10⁻⁹.
- **Prisms.** For K = C × [−h,h], ΠK = diag(4hR, |C|/h) K and Π²K = 16h|C| K, with relative errors 6 × 10⁻¹⁶ and 7 × 10⁻¹⁰. For the cube the ratio is exactly 4.
- **Cylinder.**
  - ΠK₀ = diag(4,4,π) K₀ holds to relative error 1.4 × 10⁻⁸ (polygonal circles).
  - m₀∧m₀ = π δ_{±e₃} + λ_E = T₀⋆m₀.
  - P(K₀) = 8 and P(B³) = 3π²/4.
- **Generating measure.** ΠZ(μ) = Z(2Φ_#(|v×w| μ⊗μ)) in ℝ³. The relative error on random zonotopes is 8 × 10⁻¹⁶. For the ball the formula gives π, and Z(λ_E/4) is the unit disc. Rules (a)–(c) are correct.
- **Lemma `lem:faces`** is correct as stated (see F6 for the proof). **Lemma `lem:zonotope`** is correct.
- **Weil's theorem and its proof.** The steps are:
  - the chain N(Z) = h(ΠZ) ≥ N(ΠZ) = h(Z) ≥ N(Z);
  - Heron's theorem;
  - Sylvester–Gallai applied in a rank-3 flat of any projective geometry of rank at least 3;
  - from the direct sum to a product.

  All correct. The credit is also correct: the theorem is labelled [Weil], and §1.5 says that the proof is Weil's facet count as described by Bourgain–Lindenstrauss, with only the equality case taken from matroid theory.

**Section 4 (atoms, rich circles and the diffuse part).**
- **Projection lemma.** Correct; relative error 4 × 10⁻¹⁶ on random non-zonotope K₁.
- **‡ Face lemma.** I reproved all six pair-terms of ν∧ν:
  - (s₀δ_{±n})∧(s₀δ_{±n}) = 0;
  - 2(s₀δ_{±n})∧ν₁ and ν₁∧ν₁ are atoms at ±p₁;
  - ρ = 2(s₀δ_{±n})∧ν₂ is non-atomic on G, with Z(ρ) = 4s₀ R_n(Z(ν₂)|n^⊥);
  - ν₁∧ν₂ and ν₂∧ν₂ give G no mass. This follows from Fubini's theorem and the fact that Φ(v,w) ∈ G if and only if n ∈ span(v,w).

  The exact zonotope version, checked by second differences of h_{ΠL} at n, agrees to 3 × 10⁻⁹.
- **Theorem B, Case A.** Cancellation forces Π(Z+I)|n^⊥ = {0}. This is impossible, because Z+I has interior points. The diffuse part cannot be cancelled, because it contributes the 2-dimensional set ΠZ|n^⊥ to the left-hand side of the cancellation.
- **Theorem B, ‡ Case B bookkeeping.** I reproved each step:
  - the atom at ±n has mass |C| + 4a h_C(e) = |C+I|;
  - C'' = 4a R_w(Z|w^⊥);
  - σ = c/(4|C'|);
  - the non-atomic comparison gives ΠZ|n^⊥ = (σ−t) R_nC, so σ > t;
  - the area identity is |L|n^⊥| = σ²|C| + 4taσ h_C(e), while (P2) gives c·h_K(n) = σt(|C| + 4a h_C(e));
  - together these give σ(σ−t)|C| = 0, a contradiction.

  All of these identities hold numerically to at most 4.5 × 10⁻¹⁶.
- **The body Z + I.** The reduction Π(Z+I) = ΠZ + C₁, which solves (P2) with constant c², is correct.
- **Theorem A.** The case n = 1 is K = Z + C + I. If p ∉ ℓ, Case A excludes it; if p ∈ ℓ, Case B does. Correct.

**Section 5 (bodies of revolution).**
- **Theorem C.** Lemma `lem:revmeasure` and the trichotomy are correct.
- **Normal form.**
  - The paper averages an inner product over the Haar measure of sym(K). The constructor used the John ellipsoid instead; both work.
  - The identity component of sym(K) is SO(2) unless K is an ellipsoid.
  - T normalizes SO(2), so T = diag(aU, b).
  - Every diag(U, ±1) lies in sym(K).

  All correct.
- **Linearization at the cylinder.**
  - The formulas g = √(cos²θ/16 + sin²θ sin²φ/π²) and cos Θ = |sinθ sinφ|/(πg) hold to 8 × 10⁻¹⁴.
  - L*1(0) = π/2 and L*1(π/2) = 4/π.
  - The derivative at t = sin²θ = 0 is 2(1/π − π/8) = −0.148778. Concavity in t holds, and L*1 decreases strictly.
  - Hence (4/π)^k ≤ ‖L^k‖ ≤ (π/2)^k.
  - The endpoint two-cycle is L*f(0) = (π/2) f(π/2) and L*f(π/2) = (4/π) f(0). Hence ‖L^{2k}‖ ≥ 2^k and r(L) ≥ √2.
- **Remark `rem:R4`.** At t = 0.3 the face radius 4πt²(π+4t) is 4.9102, and h_{Π²K}(e₃) = π(π+4t)² = 59.2172. The contradiction 4t = π + 4t is correct.

### Numerics

**Reruns.** All scripts in `code/` were rerun in `/tmp`, single-threaded. Every output is identical except the timing line (F8).

**The numbers quoted in §6 match the stored outputs:**
- Perron eigenvalues 1.41731, 1.41587, 1.41522;
- azimuthal sensitivity 1.417313, 1.417340, 1.417355;
- Richardson extrapolations 1.41442 and 1.41424;
- two-step ratios 1.42152, 1.41794, 1.41625;
- max (L*)^{2k}1 / 2^k = 1.217, 1.308, 1.354, 1.379 (my independent implementation gives 1.2169, 1.3079, 1.3541, 1.3794);
- the ratio 2.0058 and the window values 1.339–1.351;
- the iteration floors, and the three unfinished runs at 3.850 × 10⁻⁴, 1.650 × 10⁻⁴ and 5.487 × 10⁻³;
- the fixed-point searches;
- the discretized ΠB³ with h(e₁) = 3.1412676 and h(e₃) = 3.1422498.

**My own Nyström discretization of L\*** (M = 101 to 801):
- The endpoint block reproduces the two-cycle exactly, so every such matrix has the eigenvalue √2.
- The interior block has Perron root 1.3371–1.3438, below √2 and growing slowly with M, like the truncated windows of §6.3(c).
- This is consistent with r(L) = √2 as a numerical statement, and with the paper's remark that truncations are lower approximations.

**Matroid check** (`audit2_matroid.txt`):
- Of the 5720 subsets of size 3 to 7 of the 13 directions of {−1,0,1}³, 5671 span ℝ³.
- (P2) holds for 691 of them, and h(Z) = N(Z) holds for exactly those 691. All 691 are near-pencils, with no mismatch.
- A count by hand gives 246 + 364 + 81 = 691.
- The generator-direction counts are 3,3,3 for the cube, 4,6,7 for the rhombic dodecahedron, and 5,6,7 for the prism with one extra generator.

### Scope and labels

- The Conjecture is labelled as a conjecture, and its scope is consistent with Corollary `cor:family`.
- The open problems are described accurately: Lemma S, Lemma M, infinitely many atoms, the converse, and the classification. Nothing is claimed for the case of infinitely many atoms.
- Section 6 carries the blanket [numerical] label, and Remark `rem:R4` is tagged [numerical]. r(L) = √2 is called numerical everywhere (lines 134, 142, 513, 530).
- The cube remark is labelled [formal].
- The ‡ marks are present on the face lemma and on Case B.
- The only labelling gaps are F7 and S5.

### Citations

**Checked against the source:**
- **FNRZ quotation:** identical, up to the renamed references, to [FNRZ10, §1] (arXiv:1003.4056).
- **[MSY25, §9.2]** (arXiv:2408.08171v4):
  - Schneider is cited at "[68, pp. 570-571]";
  - "It is therefore very interesting to classify those convex bodies K in Rn (n ≥ 3) such that Π2 K = cK";
  - Weil classified the polytopes.

  Their abstract shows that "settled" is the right word for the intersection-body question.
- **[SZ17, §1]** (arXiv:1511.03381): Weil's statement, Schneider's inequality "(see [Sch1] or [Sc2, pp 570])", and the hypotheses of Theorem 1.1.
- **[Sar15]** (arXiv:1409.4347): the inclusions 8K and 6K, both sharp; the definition of "Weil bodies" (see F3).
- **[Iva18]** (arXiv:1610.03796; Mathematika 64 (2018) 1–19): a C²-neighbourhood of the ball, and origin-centred ellipsoids.
- **[OMS21]** (arXiv:2104.11552): see F1 and F2.
- **[MS26]** (arXiv:2609.13517): Petty's conjecture for convex bodies of revolution in ℝⁿ, n ≥ 3, including the equality cases.
- **[Gar26]:** Version 3.0 (PDF created 14 September 2026, matching the bibitem).
  - For Π, the Problem 4.4 report lists only local results.
  - The Chen–Feng–Li–Xi–Xu result is reported under Problem 9.1, which supports "according to [Gar26]".
- **[Gar06]:** the publisher's table of contents confirms that Chapter 4 is "Projection bodies and volume inequalities", with §4.1 "Projection bodies and related concepts". The chapter ends with its own list of open problems (p. 180); by Gardner's numbering, Problem 4.4 belongs to that list.
- **[Gre70], [Her73], [Mot51], [BK68]:** see F4.
- **Bibliographic data:**
  - dBE48: Indag. Math. 10 (1948) 421–423, the same paper as Proc. KNAW 51, 1277–1279 (de Bruijn's publication list).
  - Pet71: pp. 26–41, Norman 1971 (as in MSY25 [59] and MS26 [Pet71]).
  - Kol05: Math. Surveys Monogr. 116 (as in OMS21 [30] and MSY25 [40]).
  - Wei71: Arch. Math. 22 (1971) 664–672.
  - Sar15: Adv. Appl. Math. 67 (2015) 55–74.
  - The remaining journal entries match Crossref.

**Not checked by me** (paywalled or unavailable):
- the text of Weil's paper;
- the text of Bourgain–Lindenstrauss (the hostile audit read it);
- the pages and sections of Schneider's book;
- Sch87, Gar95, and the published version of FNRZ11;
- the Chen–Feng–Li–Xi–Xu preprint.

For these, the paper's wording is already safe ("We have not seen Weil's paper; according to …", "according to [Gar26] … (we have not seen this paper)"). For Schneider's book and for Gar06, see S2 and F5.

### Formalities and build

- **Author:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. pdfinfo reports Author "Curated by Paata Ivanisvili", with empty Creator and Producer.
- **Acknowledgment:** exactly "This work was done with Grok Bot and Cursor agents."
- **Company names:** none elsewhere in `main.tex`. I searched for an unrefereed 2026 preprint, an AI tool, an AI lab, an AI tool, GPT, a web search engine, an industrial research lab and an AI lab.
- **Internal references:** the mentions of the "hostile audit" and the "blind reconstruction" are defined in §1.5 and follow house style (about 20 papers in `paper/` do the same).
- **Build:** clean in `/tmp/audit2_build2`.
  - Three pdflatex passes, each with exit code 0.
  - No LaTeX warnings, no overfull or underfull boxes, no undefined references.
  - 15 pages; all 25 fonts embedded.
  - The `pdftotext` output is identical to that of the committed `main.pdf`.

## Comparison with the project's files

- **`AUDIT.md`** (VERIFIED; N108 PARTIAL, modest): consistent with my findings. The novelty labels agree with §1.5.
- **`audit_hostile_A.md`:**
  - I agree with S1 (Weil's proof is known in substance), which §1.5 reflects, and with M1 (the cube computation is formal), which Remark `rem:cube` reflects.
  - Their reports of the Saroglou and Gardner contents match what I read.
  - Their item m3 credits Basterfield–Kelly with the inequality in general, which is correct. The restriction to real projective space that F4 removes was introduced when the paper was written.
  - They did not flag F1–F2 (Ortega-Moreno–Schuster do not cover Π), F3 or F6. F3 and F6 concern wording that is new in the paper.
- **`blind_reconstruction_A.md`:** its Case B, computed with the atoms at ±w, and its normal form agree in substance with the paper. The paper's ‡ bookkeeping is an equivalent rewrite in generating measures, and I reproved it.
- **`constructor_A.md`:** it used the John ellipsoid for the normal form. The paper's Haar-averaging version is also correct.
- **`STATUS.md` flagged items:**
  - Resolved here:
    - Heron (I read his introduction and Theorem 1);
    - the MSY phrase "very interesting" (read in MSY25 itself);
    - Problem 4.4 and Gar26 (read);
    - the dBE48, Pet71 and Kol05 data (confirmed);
    - the ‡ items (reproved);
    - the numbers produced only by `writer_checks.py` (reproduced).
  - Still unchecked:
    - Weil's paper;
    - Schneider's p. 570 and §§1.7, 3.5 (p. 570 is corroborated by three independent citations of pp. 570–571; see also F6 and S2);
    - the contents of Gar06 (see F5).

## Confirmation round (revision 1)

**Audited files:**
- commit `5107f789`;
- `main.tex`, md5 `5551037452e18bcca0cd0db5039bd6e1`;
- `main.pdf`, md5 `f791835ed3fde7cadfbf6013cde389e3` (working tree), 15 pages.

**Method:**
- I compared `main.tex` with the version-1 source (`8b1483d9`) using `git diff`. The 19 changed lines are exactly:
  - the required fixes of both audits;
  - the three optional suggestions listed in `STATUS.md`;
  - the consequential renaming of §3 and the matching sentence in §1.6.
- I checked audit 1's fixes from the diff and did not read `AUDIT_paper_1.md`.
- The part of this file above this section is unchanged; its md5, `fa421e61d67e6cf4330b7ae463122626`, matches the value recorded in `STATUS.md`.

### Verdict: PASS

No required fix remains.

### My required fixes F1–F8

Each of the eight new texts occurs verbatim, exactly once, in `main.tex`, and none of the eight old texts remains. All eight compile.

| fix | line | status |
|---|---|---|
| F1: [OMS21] gives balls, and Π is not covered | 92 | applied verbatim |
| F2: §7, [OMS21] cited for other valuations | 558 | applied verbatim |
| F3: Weil bodies have factors of dimension ≤ 2 | 139 | applied verbatim |
| F4: Basterfield–Kelly for incidence spaces | 289 | applied verbatim |
| F5: Gar06 dropped from the novelty search | 141 | applied verbatim |
| F6: directional-derivative proof of Lemma `lem:faces` | 175 | applied verbatim |
| F7: 2.128 labelled [numerical] | 515 | applied verbatim |
| F8: §8 states the timing-line exception | 561 | applied verbatim |

F8 asked only for the exception to be stated, which is how it was applied. Not regenerating `test_rev.txt` is correct, because the line is a wall-clock time.

**F6, checked again in place.**
- By [Sch14, §1.7], the support function of F(K,u) is h_K'(u;·).
- For each v, the difference quotient (|⟨u+tx,v⟩| − |⟨u,v⟩|)/t is bounded by |⟨x,v⟩| ≤ |x|. As t ↓ 0 it converges to sgn⟨u,v⟩⟨x,v⟩ if ⟨u,v⟩ ≠ 0, and to |⟨x,v⟩| if ⟨u,v⟩ = 0.
- Since μ is finite, dominated convergence gives h_{Z(μ)}'(u;x) = ⟨x,x_u⟩ + ∫_{u^⊥}|⟨x,v⟩| dμ(v).
- This is the support function of x_u + Z(μ|_{u^⊥}). Because a support function determines the body, F(Z(μ),u) = x_u + Z(μ|_{u^⊥}).
- The lemma's statement is unchanged, and its two remaining sentences still follow.

Numerical check: `code_audit2/audit2_r1_faces.py` tests 200 random measures, each with a diffuse part, a non-atomic part on u^⊥, and atoms both on and off u^⊥. Finite differences at t = 10⁻⁷ agree with the formula to a relative error of 3.7 × 10⁻⁷, which is the expected O(t) truncation error.

### Audit 1's fixes

None of them introduces an error.

- **Abstract, "nonzero zonoid".** This matches the hypothesis μ ≠ 0 of Theorem B.
- **Theorem A (𝒞_n), "pass through one common atom"** (line 115), and the new sentence in the proof of Theorem `thm:structure` (line 370). Correct:
  - L lies in R(μ) = L_c(μ).
  - By Lemma `lem:linear`, TL therefore lies in T L_c(μ) = L_c(ν).
  - In case (iii), where μ_d ≠ 0, Lemma `lem:nu`(2) gives L_c(ν) = {z^⊥ : z ∈ A(μ)}.
  - Hence the pole z_* of TL is an atom of μ, and it lies on L.

  The sharpened statement is consistent with Remark `rem:selfdual`: the dual of a (𝒞_n) configuration is again of type (𝒞_n), with the pole of L as its common atom.
  - The poles of the circles through z_* lie on z_*^⊥, and so does the pole of L, because z_* ∈ L.
  - The polar circles of the atoms, all of which lie on L, pass through the pole of L.

  No other passage uses the old wording "one point of L".
- **Proposition D.** "Numerically r(L) = √2" has moved out of the statement into a separate sentence: "Numerically r(L) = √2 (§6.3) [numerical]; we cannot prove the upper bound √2." Correct. The value 2.128 is labelled, merged with my F7.
- **Line 131.** "in our numerical experiments only ellipsoids were found (§6.2) [numerical]" accurately reflects §6.2.
- **Weil credit (line 139).** "Theorem 3.7 is known: it is Weil's theorem …" and "Its matroid proof is known in substance: …" are accurate and agree with §1.2 and with the hostile audit's S1. The new §3 title, "Known results and results known in substance", and the matching sentence in §1.6 are consistent with this.

### Optional suggestions applied

- **S1:** the wording on line 131, merged with audit 1's F5.
- **S2:** [Sch14, pp. 570–571] at lines 87 and 225. This agrees with [MSY25, §9.2] and with [Gar26], Problem 9.1.
- **S5:** the [numerical] label in Remark `rem:weilR3` (line 307).

All three are correct.

### Build and formalities

**Build** (scratch copy in `/tmp/audit2_build_r1`):
- four pdflatex passes, each with exit code 0;
- 0 LaTeX warnings, 0 overfull or underfull boxes, no undefined references;
- 15 pages, with 25 of 25 fonts embedded;
- `pdftotext` output identical to that of the working-tree `main.pdf`.

**Formalities:**
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfauthor is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company names appear anywhere else. I searched both the source and the PDF text.
