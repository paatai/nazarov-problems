Curated by Paata Ivanisvili

# Paper audit 1: `paper/reflectionless-higher-codimension` (problems N051 and N052(b))

**Object:** `main.tex`, md5 3b7e3393ba3e3d3abb1ca33a76d35c85 at the start and at the end; 22 pages (draft 1 of 22 December 2026, 05:34 PT). Started 22 December 2026, 05:41 PT; finished 22 December 2026, 06:14 PT.

- **Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 8.**
- All proofs are complete and correct. The fixes concern one outdated sentence on the maximum principle, credits, one support in Lemma 3.2, and wording.
- Fixes: `code_audit1/fixes.diff` (`patch -p1` inside the paper folder; 10 replacements). Tested on a copy: 22 pages, three runs, no warnings, no overfull or underfull boxes.
- The files of the other auditor were not opened.

## 1. Statements that had not been checked twice

| Statement | Verdict | What was checked |
|---|---|---|
| **Theorem 2(ii)** for all Y (one inequality with A∖Y and Y∖Σ) | **proof complete and correct** | First variation: ∂T_s = Z, because ∂Z = 0. The limit (3.7): ∇u_ε → 0 on Σ∖S, also on the part of Y in Σ∖S; S is a null set. At almost every x ∈ A∖Y both densities in (3.9) are o(r^n), so points of Y∩Σ are harmless. Slices: \|πz\|² + δ² < R² for \|πz\| < R₁, δ ≤ √R; the (n+1)-chain and σ_ε have image 0 under π; the graph over the disc has height o(1) < s₀; o(1) is uniform in s. θ_R → 1. Fubini: H^n(A′∩B(y,s)) ≤ (1+η)ω_n s^n for all y ∈ R^d; Fatou; order of the limits ε, η, s₀, R₁, then R |
| **Theorem 4(ii)** in the uniform form (every x ∈ S, every r) | **proof complete and correct** | Lemma 7.2 with the radius r/2; distances of the projections ≥ (√3/2)s; number of s/2-separated points in a ball of radius r/2 of Π at most (1+4/ε)^(n−1) ≤ (5/ε)^(n−1) < Kε^(1−n); c = ε/8 |
| **Theorem 4(iii)** (curves), Lemma 7.3, Proposition 7.4 | **proof complete and correct** | λ₀ is attained (both directions of Lemma 7.1(i)) and positive by Lemma 5.5; the minimum of u+λ\|y\| over S∩B̄₁ is a minimum over S; edges have length between η/K_λ and η, so t_k → ∞; the limit curve lies in the closed set S and u(γ(t)) ≤ u(x) − λ₀t; equality case |
| **Proposition 2.1** (new wording, formula (2.3) without an auxiliary vector) | **proof complete and correct** | independence of G; P_x(f) = 0 if ∫f dμ = 0, by (2.2) and (2.3) of [Flat]; the three terms of the bound Λ; the formula for V(δ), \|V(δ)\| ≤ C; all signs in (2.4)–(2.7); properties (a)–(d) |
| **Lemma 2.4** (H^n(S) = 0 and the count (ii), all pairs) | **proof complete and correct** | the class 𝒳 is closed under blow-ups at all points; k = n is impossible by (F5); the nearest point gives e ∈ P, so the dimension drops; θ by compactness; q = θ/2 < 1/4 makes the balls B(z_i,qϱ) disjoint from S_{qϱ} and from each other; the radii R′ add up to at most 2R |
| **Section 8** (pairs that are not good), including Theorem 5(i), (ii), (iv) | **correct** | Every use of the form: Theorem 3(i), (ii) and Lemma 5.4. Lemma 5.5, case (iv), Lemma 6.1, Proposition 6.2, Lemmas 7.1–7.3, Proposition 7.4, Theorem 4, Theorem 5(i), (ii), (iv) use only "u attains its minimum on Σ ⟹ flat". Theorem 5(iii) uses the affine function −λ₀ y·e, as the text says. Cones: Lemma 5.3 holds for all pairs |

## 2. The rest of the proofs (each line checked)

- **Section 2.** Lemma 2.2: compactness in Step 1; decay from (F7); |y| ≤ δ₁/19 and |y′| ≤ δ₁/8 in Step 3, so no hole is possible; u constant along Γ by N steps with error η(s_N)s_N. Lemma 2.3. (C1)–(C6) as used. Lemma 2.5 (the sets e_j, homotopy formula, the rest in W).
- **Section 3.** (3.1), also when the point y lies on F; equality case. Section 3.2: C² convergence at height 1 from the bounds for derivatives of order 2 and 3; (3.5) for every (n+1)-dimensional H. (3.12) from (C3); Lemma 3.1 also for n = 2; Lemma 3.2 (fix 8); Lemma 3.3; Theorem 2(iii). Proposition 3.4: base point on ∂O, weight |x|^(1−n) in dimension n+1, strong convergence of the gradients, equality case. Proposition 3.5: (F4) for all radii.
- **Section 4.** The last component of (2.3) in R^(d+1); ũ(x,s) = u(x)+ms on Σ; Laplace operator of Σ with the mean curvature vector; the trace on P⊕Re_(d+1); monotone convergence; pinching by compactness in R(d,n,1,2).
- **Section 5.** (5.1), (5.2); 𝖡 is the kernel (1.2) of [RSF]; Lemma 5.2 with all signs and the cancellation for |z| ≥ N; (5.6) with C independent of L. Lemma 5.3: translation invariance of the blow-ups at w, absolute convergence of J, both integrations along rays, J = 0. Lemma 5.4. Theorem 3: order of the limits a, b, then L in case (ii); layers {h² > τ} and (F3) in case (i).
- **Section 6.** Existence and uniqueness of β; slices of [Σ] by u vanish; u is constant on Π; finitely many levels; blow-ups at typical points of β; examples.
- **Section 7.** Lemma 7.1; Lemma 7.2 (removed measure CKε_j, boundary mass C_ϱ+CK); the Cantor set with N = δ^(−(n−1+α)), distances 2δ^k r, the bound for ν(G); Theorem 4(v), (iv) (relatively open and closed sets, local minima), (vi) (levels of S are translates; u(S) would be a null set); Theorem 5(ii)–(iv) (|τe+y| ≤ τ+y·e+|y|²/(2τ); semicontinuity; the increasing sets S(ν)−τe).

Independent tests (not part of any proof): `code_audit1/identities_check.py`, output `identities_check.txt`. Kernel (5.1) against (1.2) of [RSF]; bounds (5.2); (3.1) and (3.5); the constant b; Lemma 5.2 without the term 𝒯 for a plane that does not contain the base point, n = 2 and 3 (agreement up to 10⁻⁵ in values between 33 and 181); condition (1.6) against the list of good pairs for all d ≤ 60. All passed.

## 3. Quoted results

| Source | Result of the comparison |
|---|---|
| [Flat] (final version, md5 78e1248686ea3304008118bb7c45750e) | Theorem 1, Theorem 3, (2.2), (2.3), (3.2), Lemmas 2.1, 2.2, 2.3, 3.1, Corollary 3.5, Sections 2.1, 8.3: numbers and contents agree with (F1)–(F7). The norm of the difference of the projections in (F7) follows from Lemma 3.1 for \|y\| → ∞. Proposition 4.1: see fix 7 |
| [RSF] (final version, md5 b8ca2dae8913cc8caa06d9163398a2be) | (1.2), Theorem 1.2, Corollary 1.3, Theorem 1.6, Section 1.8, Proposition 5.2, (5.10), Lemma 6.1: agree. The class 𝒢 has the same moment conditions. Proposition 5.2 is for finite measures with growth, which h(log\|y−x\|)dμ is |
| [N052] | the statement on the convex hull is item (4) of the sheet, for every codimension |
| Jaye–Nazarov 2014, 2018, 2019 (arXiv versions) | Proposition 8.5 (fix 1); Section 3.8, Corollary 7.2; Section 1.3 and Question 1.2(b) (both quotations are verbatim), Section 2.3, Proposition 3.1: agree |
| Tolsa 2026; Chen–Liu–Liu; the preprint DOI 10.83295/x64v-efgw | Question 4.10 and the remark after it; Theorems 1.2, 1.3; Lemma 2.4 (induction on the dimension of the containing space): agree |
| Kirchheim–Preiss 2002 | Theorem 1.4(ii) is what Section 4 uses |
| Preiss 1987, Kowalski–Preiss 1987 | not available to me; the statements agree with the introductions of Nimer (arXiv:1510.03732) and Tolsa (arXiv:1310.0658) |
| Nimer; Engelstein–Guillén-Mola; Tolsa 2015 | dimension at most n−3; Lemma 3.1; uniform measures are uniformly rectifiable: agree |
| Harvey–Lawson 2013, 2014; Choe 1990; Beckenbach–Radó 1933 | Propositions 10.2, 10.3; Lemma 2(ii); the lemma of the introduction concerns log\|x−p\| (fix 5) |
| Nachman–Tamasan–Timonov 2010 | Theorem 2.6: agrees |
| Fleming 1966 | (7.4)–(7.6), (10.1); (5.7) is the slicing inequality in (C3): agree |
| Nazarov–Tolsa–Volberg 2014; Eiderman–Nazarov–Volberg 2014; Eiderman–Nazarov 2018 | Section 10 (touching balls, two steps down); maximum principle, written for d = 2 and valid for d−1 < s < d by the concluding remarks; Conjecture 1.1 (fix 4) |
| Fraser–Howroyd–Käenmäki–Yu; Balka–Orgoványi–Rutar | Theorem 1.1; Theorem B: agree |
| Federer 1969; Petrosyan–Shahgholian–Uraltseva 2012; Mattila 1995 (book) | the books were not available to me. 2.10.25, 4.5.6 and 4.5.11 agree with quotations in lecture notes and in arXiv:1804.11216; the case of equality is in Section 2.2 of Chapter 2 according to the table of contents and to lecture notes of the first author; Theorem 2.8 (Vitali) and Section 4.2.26 (flat chains modulo ν) from memory |
| Simon | no work of Simon is cited in this draft |

The bibliography was compared with Crossref (23 entries): no difference.

## 4. Novelty and range of the claims

- The paper claims no more than its proofs. The question is called open for 2 ≤ n ≤ d−2 in the abstract and in Sections 1.1, 1.7 and 8.
- Compared with the sheets N051 and N052 the paper adds the uniform form of Theorem 4(ii), Theorem 4(iii), the Minkowski bound in Theorem 4(i) and Theorem 5(iv); each has a complete proof in the paper.
- A new search (arXiv, 22 December 2026) for papers on reflectionless measures found nothing after Chen–Liu–Liu that concerns Riesz transforms.
- Remark on Section 8: the null forms of [RSF, Section 1.8] do not give the conical case by averaging over the unit sphere. The sum over the three vertices vanishes only for weights that are symmetric in the three points, and the weight |x|^(−n) is not. So the sentence "we do not know how to use this here" is justified.

## 5. Fixes (all MINOR; exact texts in `code_audit1/fixes.diff`)

1. **Section 1.1, [JN14, Proposition 8.5].** There the Cauchy transform is assumed to be bounded in L²(μ). The sheets and [Flat] say so; now the paper does too.
2. **Section 1.3 and title of Section 3.5.** "Two more consequences of (i)": Proposition 3.5 does not use Theorem 2(i), only (F4) and (F5). New: "two more results".
3. **Section 1.5, uniform rectifiability.** It implies not only H^n(S) = 0. Since its constants are uniform, every ball contains a smaller one of comparable size in which Σ is almost flat; with Lemma 2.2 the set S is porous in Σ, and the bound for the Minkowski dimension in Theorem 4(i) follows. The text now says this and calls the proof in Section 2.4 a direct proof of these two facts.
4. **Section 1.5, maximum principle.** "For 1 ≤ s < d−1 it is an open problem" is outdated: for 1 < s < 4/3 (and slightly beyond) the principle is proved on the sheet N047, and s is an integer here. New: "For integers 1 ≤ s ≤ d−2".
5. **Section 1.5, [BR33].** For surfaces in R³ the function is log|x−y|, not Φ, which is defined for n ≥ 2 only.
6. **Section 1.6, case (iii).** The sketch did not say why a nonzero boundary is impossible (the blow-up would be flat). One sentence rewritten.
7. **Section 2.2, after Proposition 2.1.** For n = d−1 the proposition is not literally contained in [Flat, Proposition 4.1] ((2.5) and the bound for V(δ) are not stated there). New: "see also".
8. **Lemma 3.2.** The statement says that σ is carried by Σ∩∂B; the proof of Theorem 2(iii) needs Ā∩∂B ("since Ā does not meet ∂B, the chain σ is zero"). The proof gives this; statement and proof corrected.

## 6. House style

First line of the file, author line, `pdfauthor`, the acknowledgment sentence (once), no other names of project members, no e-mail addresses, no names of products or companies elsewhere: in order. No unused bibliography entries, no undefined references.
