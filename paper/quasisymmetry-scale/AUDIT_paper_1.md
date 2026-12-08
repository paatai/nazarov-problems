STATUS: COMPLETE. VERDICT: **PASS WITH FIXES** (paper auditor 1, 2026-12-08). No mathematical error found. 10 required
fixes: 0 mathematical, 1 scope, 4 citation, 5 presentation. All are local text edits; none changes a theorem, a proof or a
constant. `AUDIT_paper_2.md` was not read.

# Paper audit 1: `paper/quasisymmetry-scale/main.tex` (problem N083)

Audited: `main.tex` (md5 dca18737d18801b4c9b54360b8f1b478), `main.pdf` (md5 4cdf7bc9c38d9ebf7e6c10164b0eed8f), `STATUS.md`.
Verified scope (from `targets/quasisymmetry-scale/AUDIT.md`): PARTIAL; Question (b) YES for every c < j_{0,1} (Theorems A
and A′); Proposition B folklore; Question (a) open.

## Required fixes

Line numbers refer to the audited `main.tex`. Replacement texts are exact LaTeX; the longer ones (or those containing `|`)
are given verbatim in the blocks under the tables.

### Mathematical

None. Every proof is complete and correct, with all constants (Section 1 of the details).

### Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | §8, first sentence after Problem 3 (l. 552) | "By Theorem A′, such a bound would be sharp up to the constant." Theorem A′ covers only c < j_{0,1}. For c ≥ j_{0,1} no upper bound of order 1/log n is known (that is Problem 1), so the sentence claims more than the paper proves. | Replace the sentence by `For $c<\jo$, such a bound would be sharp up to the constant, by Theorem~\ref{thm:Ap}.` |

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | Lemma 4.1 header (l. 274) | `\cite[(6.2), (6.3)]{NPS}` uses the LaTeX label names `eq6.2`, `eq6.3` of the NPS source. In arXiv:math/0402412v2 the two bounds on E are printed as (6.3) and (6.4); printed (6.2) is the heuristic display before the proof. | `\begin{lemma}[{\cite[(6.3), (6.4)]{NPS}}]\label{lem:E}` |
| C2 | Remark 3.10, first sentence (l. 266) | `\cite[Lemma~6.1]{NPS}` uses the label name `lemma6.1`. The basis e_{±j} and the numbers A_{jN} are in Lemma 6.6 of arXiv v2 (6.1 is Theorem 6.1). | `the basis functions of \cite[Lemma~6.6]{NPS} (with $N=n$)` |
| C3 | Bibliography entry [NPS] (l. 628) | The pinpoint numbers (equations, lemma, p. 31, footnote on p. 3) are those of arXiv v2. The journal version is listed first, and its numbering and pagination were not checked, so the version should be stated once. | Replace `arXiv:math/0402412.` by `arXiv:math/0402412v2 (the equation, lemma and page numbers cited here refer to this version).` |
| C4 | §1.1, first sentence (l. 60) | The restatement of [NPS, Theorem 1.4] omits two hypotheses of the source: λ ≥ 3, and footnote 1 of NPS ("The radii of all metric balls are assumed to be less than the injectivity radius of the metric"). | Replace `proved that if the positivity set $S_+(\lambda)=\{f>0\}$ meets the concentric half-disc $\frac12D$ of a metric disc $D$, then` by `proved that if $\lambda\ge3$ and the positivity set $S_+(\lambda)=\{f>0\}$ meets the concentric half-disc $\frac12D$ of a metric disc $D$ whose radius is less than the injectivity radius of the metric, then` |

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | Remark 6.1, last sentence (l. 489) | "The two radii in Lemma C cannot be interchanged" is stated as a fact. The only support is a grid computation, which is not certified (the minimum over the zeros is computed on a quadrature grid). A short rigorous argument exists. | Block P1 below |
| P2 | §7.2, paragraph after Prop. 7.2, sentence "It does not say ..." (l. 528) | As written, the sentence contradicts the one before it. Prop. 7.2 does imply that a nonzero limit off V cannot extend to a C² solution of Δb+b=0 across V. The intended point is that the limit off V may be zero, which is the precise form of hostile fix F4. | Block P2 below |
| P3 | (a) §7.2, first paragraph (l. 516); (b) sentence after the proof of Prop. B (l. 470) | Corollary B′ needs 0 < r ≤ π/2 (and width w ≤ r for its last clause). (a) applies it to every r ≥ 4j_{0,1}/(n+½). That is false without r ≤ π/2: for r = w = π the strip is S² minus two points. (b) says "a neighbourhood of one diameter" on caps "large compared with the wavelength", with no bounds on the width or the radius. | (a) Replace `of a cap of radius $r\ge4\jo/(n+\frac12)$.` by `of a cap of radius $r$ with $4\jo/(n+\frac12)\le r\le\pi/2$.` (b) Replace `Proposition~\ref{prop:B} implies that a positivity set confined to a neighbourhood of one diameter is impossible on caps that are large compared with the wavelength.` by `Proposition~\ref{prop:B} implies that the positivity set of a nonzero harmonic cannot be confined to a strip of width at most $r$ around one diameter of a cap of radius $r$, if $4\jo/(n+\frac12)\le r\le\pi/2$.` |
| P4 | §7.3, sentence "For radii much larger ..." (l. 532) | "Proposition B forces the positivity set to meet every cap of radius ϑ_{n,1}". This is false at radius exactly ϑ_{n,1}: −P_n(⟨x,·⟩) ≤ 0 on B(x, ϑ_{n,1}), by Prop. B(i) and Remark 6.1. | Replace `to meet every cap of radius $\vartheta_{n,1}$,` by `to meet every cap of radius larger than $\vartheta_{n,1}$,` |
| P5 | §8, paragraph after Problem 1, last sentence (l. 542) | "By Proposition 7.1 the construction of Section 4 does not give this." Prop. 7.1 needs c > j_{0,1} and the parameter range a ≥ a_1, R ≥ R_1(a), ρ_n → ∞. Problem 1 includes K = j_{0,1}, which Prop. 7.1 does not cover (see observation O9). | Replace the sentence by `By Proposition~\ref{prop:fail}, the construction of Section~\ref{sec:proofA} with $c=K>\jo$ and the parameters of that proposition does not give this.` |

Block P1 (replaces the last sentence of Remark 6.1, from `The two radii in Lemma~\ref{lem:C} cannot be interchanged:`
to the end of the remark):

```latex
The two radii in Lemma~\ref{lem:C} cannot be interchanged. Let $n\ge2$, $f=-P_n(\langle\npole,\cdot\rangle)$, and let
$\vartheta_{n,2}$ be the second positive zero of $P_n(\cos\vartheta)$. For $\vartheta_{n,1}<s<\vartheta_{n,2}$ the set
$\{f>0\}\cap B(\npole,s)$ is the annulus $\vartheta_{n,1}<\vartheta\le s$, so
$\ratio(f,B(\npole,s))=(\cos\vartheta_{n,1}-\cos s)/(1-\cos s)$, which tends to $0$ as $s\downarrow\vartheta_{n,1}$.
On the other hand, $(y,t)\mapsto\ratio(f,B(y,t))$ is continuous, and it is positive on the compact set
$\{f=0\}\times[2\vartheta_{n,1},2\pi]$, because $f$ takes positive values in every neighbourhood of each of its zeros
(see the discussion after Question~(a) in the introduction). So it is bounded below there by some $m_n>0$, and for
$s>\vartheta_{n,1}$ close to $\vartheta_{n,1}$ we get $\ratio(f,B(y,2s))\ge m_n>4\,\ratio(f,B(\npole,s))$ for every
zero $y$ of $f$. For instance, for $s=1.01\,\vartheta_{n,1}$ and $n\in\{20,50,200\}$ the ratio $\ratio(f,B(\npole,s))$
is about $0.02$, whereas the computations reported in Appendix~\ref{app:numerics} give $\ratio(f,B(y,2s))>0.49$ for
every zero $y$ of $f$.
```

(If the authors prefer not to add the argument, the minimal acceptable fix is to begin the sentence with `Numerically,`
and replace `cannot be interchanged:` by `cannot be interchanged for $n\in\{20,50,200\}$:`.)

Block P2 (replaces the sentence `It does not say that a nonzero limit must fail to be smooth across $V$: ... much smaller
elsewhere.`; the following sentence `Nor does ...` stays):

```latex
It does not force the limit off $V$ to be singular across $V$, because that limit may vanish identically: the
alternative $b\equiv0$ is not excluded, and it holds, for instance, if $M_n$ is the maximum of $|f_n|$ on the cap, this
maximum is attained near $V$, and $F_n\to0$ locally uniformly on $B_K\setminus V$.
```

## Recommended (optional) improvements

- O1 (Remark 3.10, l. 266). Give a reason for "The last maximum is at least exp(N^{c'})". Suggested addition after that
  sentence: `Indeed, in the notation of \cite[\S6.1]{NPS}, $P_N(w)=Q_N(r_Nw)$ with $r_N=\frac12c_6^{-1}\log N$, and
  $|Q_N(r_N)|\ge|G(r_N)|-\frac12\ge\exp(e^RN^{1/(2c_6)})-e^{e^R}-2c_4-\frac12$.` (Checked against the NPS source, lines
  1420–1465.) Also point to where M_N is defined in [NPS, §6.2].
- O2 (Remark 3.9, l. 261). "solves the equation because for w = z̄, w₀ = z̄₀ it is the zonal harmonic": add `(the left
  side of the equation, applied to $\mathcal R$, is holomorphic in $(z,w,z_0,w_0)$ and vanishes on the totally real set
  $w=\bar z$, $w_0=\bar z_0$, hence identically)`. I verified the claim symbolically for n ≤ 5 (script below).
- O3 (abstract, l. 51). `of every disc whose concentric half-disc meets it` → `of every disc (of radius below the
  injectivity radius) whose concentric half-disc meets it`.
- O4 (after Theorem A, l. 98). `and $n_0(c)\to\infty$ as $c\to\jo$` → `and our choice of $n_0(c)$ tends to $\infty$ as
  $c\to\jo$`. The paper does not show that every admissible n₀(c) must blow up.
- O5 (after the proof of Prop. 7.1, l. 514). `Thus the threshold $\jo$ is sharp for the construction of
  Section~\ref{sec:proofA}.` → add `, in the parameter range of Proposition~\ref{prop:fail}`.
- O6 (§8, l. 552). `The footnote of \cite{NPS} quoted in the introduction` → `mentioned in the introduction`. The footnote
  is paraphrased in §1.2, not quoted.
- O7 (§4.1, l. 278). `decays very rapidly on the support of $\bar\partial\chi$` → `decays very rapidly as $w\to\infty$
  within the support of $\bar\partial\chi$`. This is the wording of NPS; on the bounded part of the support the function
  is only bounded.
- O8 (l. 470, "Bounds of this kind ... are classical"). Consider a precise pointer, e.g. the chapter on zeros in [Sz].
- O9 (observation; an unchecked sketch, not a required fix). At c = j_{0,1} exactly, the construction of §4 with
  n-dependent parameters a_n, R_n ≈ 2 log log n seems to give ratio O(1/log n) on B(𝐧, j_{0,1}/n). The reasons:
  (i) Lemma 4.3 and (N1) survive slowly growing R_n; (ii) the error terms in Steps 1–3 become O(1/log n); (iii) the set
  where −P_n(cos ϑ) > −O(1/log n) is a band at the boundary of relative area O(1/log n), since J₀ has a simple zero at
  j_{0,1}, plus the annulus (ϑ_{n,1}, j_{0,1}/n] of relative area O(1/n). If this is right, Problem 1 and the scope
  sentences would be better stated with K > j_{0,1} (resp. c > j_{0,1}), or Theorem A could be extended to c = j_{0,1}.
  The authors should check this. It does not affect the correctness of anything stated.
- `STATUS.md` (lines 10–11) repeats the label-based numbers "(6.2)–(6.3)" and "Lemma 6.1". Update them with C1/C2, and
  update the md5 values after the fixes.

## Details

### 1. Mathematics: proofs and constants (all checked line by line; all correct)

- §2. Stereographic formulas, area element 4(1+|z|²)^{-2} dm, Δ = (1+|z|²)²∂_z∂_{z̄}, Area B = 4πε²/(1+ε²), and
  P_n^{(m)}(1) = (n+m)!/(2^m m!(n−m)!) ≤ λ_n^m/(2^m m!), because (n+k)(n−k+1) = λ_n − k(k−1) ≤ λ_n. Mehler–Heine (2.5)
  is [Sz, Thm 8.1.1].
- Lemma 3.3. The DLMF chain was checked formula by formula against the DLMF pages: 14.6.1 gives
  (1−x²)^{m/2}P^{(m)} = (−1)^m 𝖯^m; 14.9.3 gives (−1)^m𝖯^m = ((n+m)!/(n−m)!)𝖯^{−m}; 14.3.1 with μ = −j and
  𝐅 = F/j!. The ODE computation reduces to ξ(1−ξ)F″ + (j+1−2ξ)F′ + n(n+1)F = 0, which is 15.10.1 with
  (a,b,c) = (−n, n+1, 1+j). I also checked the identity independently at 60 random points (n ≤ 30): max relative
  error 4e-36.
- Lemma 3.5. Cauchy path independence; integration by parts; the Beta integral j∫(1−s)^k s^{j−1} ds = k!/(1+j)_k; and
  the expansion of P_n(1−2ξ(1−s)) via DLMF 15.9.7. Independent check along random bent paths: max error 1.3e-28.
- Lemma 3.8. Correct, including |w| ≤ 2|z||t−z| and the termwise bound by (λ_n/2)I₀(2√(λ_n|w|/2)).
- Lemma 4.1 = NPS (6.3)–(6.4) (printed numbering; see C1). The §4.1 description of E = χ exp(e^w) − v, with Π′, Π″ and
  bounded ∂̄χ, matches NPS lines 1397–1419.
- Lemma 4.2. Correct (R ∈ Π₊).
- Lemma 4.3. r_j = log j − log log j − R; r_j ≥ (2/3) log j; 2c₄ ≤ e^{j/log j}; e^{1/log j} ≤ 9/8. These give
  3(9/8·3/2)^j/(log j)^j = 3(27/16)^j/(log j)^j.
- Parameters. a = log(16/μ) gives 2e^{−a} = μ/8. (R1)–(R3) and (N1)–(N4) are satisfiable as stated.
- Tail (4.7). (3/2)(27/32)^{n+1}/(5/32) = 8.1(27/32)^n ≤ τ_n = 9(27/32)^n; this uses ρ ≤ ½ log n < ½ log j.
- Proposition 4.8.
  - Step 1: e^{−x} ≤ 1 − x + x²/2 and (R2) give −a + log 2.
  - (P1), (P2) (length ≤ ρ + π) are correct.
  - (P3): ∫₀^∞ exp(−2e^R s²/π²) ds = π^{3/2}2^{−3/2}e^{−R/2} = 1.9687e^{−R/2} < 1.97e^{−R/2}. The second case
    uses 1 − e^{−x} ≥ min{x/2, ½} and gives 2√2 e^{−R} + ρe^{−e^R/2}, and 2√2e^{−R} ≤ 5e^{−R/2}. On the vertical
    segment the integral is at most π^{3/2}e^{−R/2}/4 = 1.392e^{−R/2} < 1.4e^{−R/2}, and b_R = 0 on the horizontal
    segment. The total is ≤ 5e^{−R/2} + ρe^{−e^R/2}.
  - Step 3: the algebra (c²A/(2ρ))[(κ_R+2τ_n)(ρ+π) + 5e^{−R/2} + ρe^{−e^R/2}] ≤ μ/8 + μ/16 is correct, using ρ > 1.
  - Step 4: 3μ/16 + μ/16 − 8μ/16 + 3μ/16 = −μ/16.
- Corollary 4.11. u(−ε) ≤ −μ/16 because −ρ < −1 ≤ −ae^{−R}; this is where ρ > 1 is used (fix F1). The area bound is
  4(ε/ρ)²π(ρ+1)/(4πε²/(1+ε²)) = (1+ε²)(ρ+1)/ρ².
- Theorem A. ρ = (log n)/8 > 1 by (N1); 1.01·2·8 = 16.16 ≤ 17; 17 log λ_n ≤ 34 log n + 17/n ≤ 35 log n.
- Theorem A′. ρ = ½ log n > 4; 1.01·1.25·2 = 2.525 < 2.53 ≤ 3; 3 log λ_n ≤ 7 log n.
- Question (b). K = max{1/c, √2c} ≥ 1 and C = 35 are correct.
- Role of c < j_{0,1}. It enters only through μ > 0, in (N3) and in the choice of a; Remark 4.12 is correct.
- §5.
  - Remark 5.1: θ = (1−η/2)/(1−η), tail (3/η)(1−η/2)^n; an adequate sketch.
  - Remark 5.2: ε′/ε ≥ (r′/r)cos²(r/2) from y ≤ tan y ≤ y/cos²y; ratio ≤ (2K+o(1))/log n.
  - Lemma 5.3: the leading term is Re(αz^k), and dominated convergence gives ½. A numerical sanity check gives ratios
    0.464, 0.490, 0.500 at r = 0.2, 0.05, 0.005.
- §6.
  - Prop. B(i): strong maximum principle plus Green's identity against Z = P_n(cos ϑ), with ∂_νZ < 0.
  - Prop. B(ii): Sturm/Wronskian comparison; W → 0 at 0, W′ < 0, and W(ϑ*) ≥ 0 gives the contradiction. I checked
    ϑ_{n,1} < j_{0,1}/(n+½) numerically for n ≤ 400.
  - Cor. B′: d(y₀, C) = d₀ needs d₀ < r ≤ π/2, as stated.
  - Lemma C: 4cos²(s/2) ≤ 4 for 2s ≤ π, and 1/sin²(s/2) < 2 for 2s > π (fix F3: all s ∈ (ϑ_{n,1}, π]).
- §7.
  - Prop. 7.1: the displayed error bound and the choice of a₁ and R₁(a) are correct. Margin m₀/4 > 0; the annulus
    limit is (y₂²−y₁²)/c².
  - Prop. 7.2: b ≤ 0 off V and hence on B_K; strong maximum principle; Green's identity against J₀(|y|).
- Remarks 3.9 and 3.10. The chordal identity, the Riemann function (symbolic check for n ≤ 5: residual 0, value 1 on
  the characteristics, R_z(t) = 𝓡(t,0;z,z̄)), e_j = 2^jA_j z^jF_{n,j}, Re f_N = ½T_N[P_N(2·/δ)] and
  u = e^{−e^R}Re f_N with δ_N = 2tan(r/2) are all correct. One claim, exp(N^{c'}), is true but unproved in the text
  (O1); it sits in a remark.

### 2. Items beyond the audited list

| Item | Status |
|---|---|
| Remark 3.9 | correct interpretation; "not used" stated (O2 optional) |
| Remark 3.10 | correct; exp(N^{c'}) unproved in text but in a remark (O1 optional); citation C2 |
| Remarks 4.12, 4.13 | 4.12 correct; 4.13 explicitly labelled heuristic, not used (fix F2 applied) |
| Remarks 5.1, 5.2 | proved (adequate sketches with all ingredients) |
| Lemma 5.3 | proved |
| Corollary B′ incl. "in particular" | proved, for 0 < r ≤ π/2 only (as required); misused in §7.2 (P3) |
| Lemma C (δ ≥ 0, 2s > π) | proved |
| Remark 6.1 | first three sentences correct; last sentence numerical only (P1) |
| Prop. 7.1 | proved; its consequences are slightly overstated in §8 (P5, O5) |
| Prop. 7.2 | proved; the paragraph after it is muddled (P2) |
| §7.3 | labelled "Nothing in this subsection is proved"; one false attribution to Prop. B (P4) |
| §8 Problems 1–3 and remarks | problems stated correctly; S1, P5, O6 |
| Appendix A | evidence only, stated as such; all numbers match the outputs |

### 3. Hostile-audit fixes

F1 (u_n ≢ 0 via ρ > 1): present (Cor. 4.11). F2 (heuristics labelled): present (Remark 4.13, §7.3). F3 (Lemma C for
every s ∈ (ϑ_{n,1}, π], including 2s ≤ π and 2s > π): present. F4 (constraint (ii) precise, with the alternative b ≡ 0):
present in Prop. 7.2, but the explanatory sentence needs P2. F5 (classical and recent references): present
([Ba1], [Ba2], [BP], [BR], [Ve], [MW], [Wa]). F7 (Lemma C radii in the correct order): present. Corollary B′ stated only
for r ≤ π/2: present, but §7.2 and l. 470 drop the restriction (P3).

### 4. Scope and novelty

The abstract ("Our answer is partial ..."), §1.5 and §8 consistently state PARTIAL: (b) is answered for every
c ∈ (0, j_{0,1}); (a) is open for c ≥ j_{0,1} and for r√λ → ∞. The only overstatement is S1 (see also O9). Novelty is
hedged: "As far as we know, Theorems A and A′ are new"; Prop. B is "folklore"; the integral formula is "classical in
substance".

MW [Prop. 5.4(b)] is described accurately. I read the statement in arXiv:2604.22567v2: on S^d, C/T < r < 1/(C√T)
with T ~ frequency, and η = 1 allowed; an uncentred bias D̃ > ε forces |{h<0} ∩ B| < (1−ε)/2·|B|. Read for
degree-ℓ harmonics this is exactly the paper's sentence, and "neither implies nor follows" is correct. Wang [Wa] is also
described accurately: harmonic functions in ℝⁿ, n ≥ 3; Prop. 6.6 averages the NPS function E along a contour Γ_{t,r}
outside Π₊.

### 5. References (all exist; bibliographic data correct)

| Key | Checked against | Result |
|---|---|---|
| NPS | Crossref; arXiv v2 PDF and source | Amer. J. Math. 127(4), 879–910 (2005), doi:10.1353/ajm.2005.0030 correct. Quote verbatim (source lines 1602–1624; §7.2 on p. 31 of v2); footnote on p. 3 correct; Theorems 1.4, 1.5, 6.1 and §§6, 6.1, 6.2, 7.1, 7.2 correct; (6.2), (6.3) and Lemma 6.1 wrong (C1, C2); Thm 1.4 hypotheses (C4) |
| DF | Crossref | Invent. Math. 93(1), 161–183 (1988), doi correct (= NPS [DF1]) |
| Na | Crossref | Ann. Inst. Fourier 41(1), 259–265 (1991), doi correct (= NPS [N]) |
| Ba1 | zbMATH 0173.08901 | Bonn. Math. Schr. 23, 98 pp. (1965); title correct |
| Ba2 | zbMATH 0134.08902 | J. Reine Angew. Math. 221 (1966), 48–84, 176–196; title correct |
| BP | zbMATH 0162.15801 | Bayer. Akad. Wiss. Math.-Natur. Kl. S.-B. 1965, 113–146 (1966); title correct |
| BR | Crossref | LNM 791 (1980), doi:10.1007/BFb0103468; Bauer and Ruscheweyh; title correct |
| Ve | zbMATH 0146.34301 | North-Holland Ser. Appl. Math. Mech. 1 (1967); title correct |
| Sz | zbMATH 0305.42011 | 4th ed., AMS Colloq. Publ. 23 (1975). Thm 8.1.1 (Mehler–Heine) and §3.3 (zeros) are the standard numbering; not checked against the book |
| DLMF | dlmf.nist.gov | Version 1.2.8 of 2026-09-15 confirmed; 15.9.7, 15.10.1, 14.3.1, 14.6.1, 14.9.3 say what the paper uses |
| MW | arXiv 2604.22567v2 | S. Muirhead, I. Wigman, "Sign-balance of random Laplace eigenfunctions" correct |
| Wa | arXiv 2609.11444v2 | Z. Wang, "Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions" correct |

### 6. Hygiene (all pass)

- Build: a clean 3-pass pdflatex build of a copy in `/tmp` gives 14 pages, no errors, no undefined references or
  citations, no overfull or underfull boxes, and text identical to the shipped `main.pdf` (pdftotext comparison).
- md5 of `main.tex` and `main.pdf` match `STATUS.md` (rechecked at the end of the audit).
- Author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; running heads are correct; the PDF Author field
  is "Curated by Paata Ivanisvili", and Creator/Producer are empty.
- The acknowledgment line matches the required wording verbatim. No other company or product names appear in the paper.

### 7. Numerics

- Appendix numbers against the output files in `code/`: (a) 9.19e-59 over 96 samples and 6 symbolic pairs; (b) 4.17e-43;
  (c) ratio ≤ 1 (→ 1 only as w → 0) and 0.873; (d) 0.2512; (e) 3.13e-45; (f) 0.0927 and 0.4922 (n even, so the
  symmetry argument covers every zero).
- All 15 rows of Table 1 match. Ball arithmetic certifies the sign at every grid point (0/3600 uncertified).
- Surrogate bounds, "R > 16 for c = 2" (R ≥ 16.6) and the sizes 6×10^21 and 10^37 were rechecked by hand.
- My own independent script is `code_audit1/audit1_checks.py`; its output is `code_audit1/audit1_checks_output.txt`
  (single-threaded, about 10 s). It covers Lemma 3.3, Lemma 3.5 on bent paths, the Riemann function of Remark 3.9
  (symbolic), Prop. B(ii) for n ≤ 400, the Remark 6.1 formula (0.0197 at s = 1.01ϑ_{n,1}), the constants
  1.9687, 1.392, 16.16 and 2.525 with the log λ_n conversions, and the limit ½ in Lemma 5.3. All agree with the paper.

## Re-review of revision 1

VERDICT: **PASS** (paper auditor 1, 2026-12-08). All ten of my required fixes are applied correctly. The merged passages
and the other changes introduce no error. No required fix remains. `AUDIT_paper_2.md` was not read.

Files checked: revision 1, `main.tex` md5 027c8ed299e0a01dd2da715c4b7311a7 and `main.pdf` md5
07bde101451d1d5464130e435bb4b66d, together with `REVISIONS.md` and `STATUS.md`. The comparison base was my saved copy of
revision 0 (md5 dca18737d18801b4c9b54360b8f1b478).

### What changed

A word diff of revision 0 against revision 1 has 21 hunks. Each one is a change listed in `REVISIONS.md`; there are no
unlisted edits. No statement of a theorem, proposition, lemma or corollary changed; the only edit inside one is the
citation in the header of Lemma 4.1. No constant changed (17, 35, 3, 7, 1.97, 1.4, 5, 16.16, 2.53).

### My required fixes

| Fix | Status |
|---|---|
| S1 (§8, after Problem 3) | Applied, merged with the other audit's text: "For c < j_{0,1}, Theorem A′ shows that such a bound would be sharp up to the constant; for c ≥ j_{0,1} a matching upper bound is the subject of Problem 1." Correct. |
| C1 (Lemma 4.1 header) | Applied: [NPS, (6.3), (6.4)]. Correct for arXiv v2. |
| C2 (Remark 3.10) | Applied: [NPS, Lemma 6.6]. |
| C3 ([NPS] bibliography entry) | Applied in a broader form ("theorem, section, lemma, equation and page numbers ... refer to this version"). I rechecked every pinpoint against v2: Theorems 1.4, 1.5, 6.1; Lemma 6.6; (6.3)–(6.4); §§6, 6.1, 6.2, 7.1, 7.2; p. 31; footnote on p. 3. All correct. |
| C4 (§1.1) | Applied verbatim. The consequential edit in §1.2 ("for λ ≥ 3 and every radius less than π, the injectivity radius of S²") is correct. |
| P1 (Remark 6.1) | Applied (my block plus two additions from the other audit). "Even with a larger constant" is correct, since m_n > K·ratio(f, B(𝐧, s)) for s close to ϑ_{n,1}, for any K. "Because circles have measure zero" is a correct reason for continuity (dominated convergence; the cap areas are continuous and positive). The numerical example is kept as an illustration. |
| P2 (§7.2, after Prop. 7.2) | Applied, merged: "It does not say that the limit off V is nonzero, so it does not force that limit to be singular across V: the alternative b ≡ 0 is allowed ...". Logically correct and consistent with the preceding sentence. |
| P3(a) (§7.2) and P3(b) (§6) | Applied verbatim; both now carry 4j_{0,1}/(n+½) ≤ r ≤ π/2. |
| P4 (§7.3) | Applied ("radius larger than ϑ_{n,1}"). |
| P5 (§8, after Problem 1) | Applied, merged: "for K > j_{0,1} the construction of Section 4 with c = K and the parameters of that proposition (a ≥ a₁, R ≥ R₁(a) and ρ_n → ∞) does not give this". Correct. The remaining condition 1 < ρ_n ≤ ½ log n is part of the construction in §4.3. |

### Other changes, checked for errors (none found)

- Remark 3.10, the proof added in revision 1. I checked it against the NPS source.
  - NPS §6.2 defines M_N = max_{1≤j≤N} max_{r∈[0,1]} |B_j(r)/A_j| · Σ|α_j|, with L_N^{(j)}(√(1−r²)) = A_{jN} + rB_{jN}(r),
    so the choice s = 1 is allowed.
  - With j = 1 and s = 1: B₁(1) = P_N′(0) − N(N+1)/2, and P_N′(0) = N·P_{N−1}(0) (from (1−x²)P_N′ = N(P_{N−1} − xP_N)).
    This gives M_N ≥ (1 − 2/(N+1))·Σ|α_j| ≥ ½·max over |w| = 1 of |𝒫_N(w)| for N ≥ 3.
  - From NPS §6.1: 𝒫_N(w) = Q_N(r_N w), R > 2c₄ + 1, r_N = ½c₆^{−1} log N (so e^{r_N} = N^{1/(2c₆)}), and
    |G − Q_N| ≤ ½ on D̄(0, r_N) for large N.
  - Lemma 4.1 gives |E(R + r_N)| ≥ exp(e^R N^{1/(2c₆)}) − c₄ and |E(R)| ≤ e^{e^R} + c₄, hence the stated lower bound
    for |𝒫_N(1)| and exp(N^{c′}) with c′ = 1/(2c₆).
  - Renaming the NPS polynomial 𝒫_N removes the clash with the Legendre polynomial P_N. "Parameters R and r_N replaced
    by our R and ρ" is correct.
- Remark 3.9 (optional item O2). The added justification is correct: the left side is holomorphic off
  (1+zw)(1+z₀w₀) = 0 and restricts on w = z̄, w₀ = z̄₀ to the zonal-harmonic equation.
- Remark 5.1 (the other audit's optional addition). Replacing j₀(R) by j₀(R,θ) in (N1) and τ_n by (3/η)(1−η/2)^n in
  (N4) is exactly what the modified tail estimate needs. ρ ≤ ½ log n is used only in the tail estimate, so the rest of
  the argument is indeed unchanged.
- Remaining content-neutral items, all accurate:
  - O3 (abstract) and O7 (§4.1, matches the NPS wording).
  - O4 (§1.3). Any n₀(c) satisfying (N3) or (N4) must tend to ∞, since μ → 0.
  - O5 (§7.1), and the qualifiers "in the parameter range of Proposition 7.1" (§1.3) and "considered there"
    (Remark 4.12).
  - "mentioned" for the footnote (§8), and the quotation location reduced to "p. 31 of arXiv:math/0402412v2".
- Problem 1 still includes K = j_{0,1}. That is consistent with Proposition 7.1 now being cited only for K > j_{0,1};
  my optional O9 remains an unchecked suggestion.

### Build and hygiene

- A clean `/tmp` copy of revision-1 `main.tex` builds in three pdflatex passes with exit code 0. The log has no warnings,
  no undefined references or citations, no over- or underfull boxes, and no rerun requests (only package-info lines).
  The result is 14 pages.
- pdftotext of my build and of the shipped `main.pdf` are identical.
- PDF metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- The author line and the acknowledgment line are unchanged. No other company names appear in `main.tex`,
  `REVISIONS.md` or `STATUS.md`.
- The md5 values in `STATUS.md` (main.tex 027c8ed2…, main.pdf 07bde101…, and this file before this section,
  0603600f…) match. This appended section changes the md5 of `AUDIT_paper_1.md`, so the line in `STATUS.md` that
  records it needs updating.
