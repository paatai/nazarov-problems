# Paper audit 2 of version 2: `paper/dilation-transport/` (N105)

- Auditor: paper auditor 2, working independently. I did not open `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1_v2/` or `REVISIONS.md`.
- Object: version 2, 24 pp., source commit 923f1780. I checked both hashes: `main.tex` md5 `2afd78f156a6338c4bcdf017c850c1ee`, and `main.pdf` (working tree) md5 `09753a612bef7b34b4221a966e6ba77f`.
- Method:
  - I read §8 ("One transference plan in dimension one") on its own first. For each statement I derived the key steps myself, then read the proof.
  - Then I compared with `targets/dilation-transport/AUDIT.md` ("Coordinator's verdict, second pass"), `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` and `STATUS.md`.
- Scratch scripts and outputs: `code_audit2_v2/`.

## Verdict: PASS WITH FIXES

I found no mathematical error, either in the new §8 or in the passages added elsewhere:

- Theorem R, Lemmas plan, I2reduction, psi and halfline, and Corollary R′;
- Propositions equality, hierarchy, VT and K2, with Remarks hierarchy-values, K2 and needlesK.

My independent scripts reproduce every number the paper states. The paper's own scripts rerun with byte-identical output, and the build is clean.

The four required fixes are all about precision or scope; none changes a statement or a proof:

| Fix | Location | Problem |
|---|---|---|
| R1 | Corollary R′ and the intro | The "only information about A" claim leaves out Lemma core. |
| R2 | Problem highdim | Its "known cases" do not satisfy the problem's hypothesis. |
| R3 | Remark needlesK | A is never introduced. |
| R4 | Abstract | The variable-time obstruction is stated more broadly than Proposition VT proves. |

I applied every replacement below to a scratch copy (`code_audit2_v2/apply_fixes_scratch.py`, output in `apply_fixes_scratch.txt`). Each old text occurs exactly once in `main.tex`. The patched copies, with the required fixes alone and with all optional replacements O1–O5 added, both compile to 24 pages with no warnings.

## Required fixes

### R1. Corollary R′: the claim that only ray information is used (two places)

**Why.** The proof of Corollary R′ goes from A to A′ = A ∪ Ã through μ(A′) = μ(A). That step is Lemma core(c), |Ã∖A| = 0, and it is proved from the δ-property of the points of Ã on the centred intervals [x−r, x+r] together with Lebesgue's density theorem. Those intervals are not initial pieces of transport segments. The proof also needs Ã to be closed (Lemma core(b)) so that it is an admissible source set.

So the sentence is exact for the application of Theorem R to (Ã, A′), but not for the corollary as a whole. Lemma I2reduction and the proof of Theorem R do confirm the rest of the claim: only the pieces lying in the closures of the gaps are used.

An alternative is to apply Theorem R to compact sets C_k ⊂ A_δ with μ(C_k) ↑ μ(A_δ), which avoids Lemma core(c). The plan would then depend on k, so the wording fix is simpler.

**R1a. Location:** proof of Corollary R′, last sentence (l. 640).

Old:
```latex
By Lemma~\ref{lem:I2reduction} and the proof of Theorem~\ref{thm:R}, the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their transport segments that lie in the closures of the gaps.
```
New:
```latex
By Lemma~\ref{lem:I2reduction} and the proof of Theorem~\ref{thm:R}, the only information about $A$ that is used, besides Lemma~\ref{lem:core} (which makes $\Ac$ a closed source set and gives $\mu(A')=\mu(A)$, through the $\delta$-property of the points of $\Ac$ on short intervals centred at them), is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their transport segments that lie in the closures of the gaps.
```

**R1b. Location:** §1, the paragraph after Corollary R′ (l. 154).

Old:
```latex
the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their own transport segments.
```
New:
```latex
apart from Lemma~\ref{lem:core}, which shows that $\Ac$ is closed and that $|\Ac\setminus A|=0$, the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their own transport segments.
```

### R2. Problem highdim: the "known cases"

**Location:** Problem highdim, last sentence (l. 880).

**Why.** The problem assumes (I_T) for μ_C-almost every x in a compact C. Neither cited case fits that hypothesis:

- **Proposition K2** assumes the whole-segment condition at the boundary points of the core instead. Those points form the graph of h, a μ_C-null set, about which the almost-everywhere hypothesis says nothing: the one-dimensional measure of B on a segment does not depend continuously on the segment. K2 also adds hypotheses (a) and (b), and its C is relatively closed, not compact.
- **The product case** of §8.6 uses (I_T) at every point of C.

So "the known cases are" says more than the paper proves.

Old:
```latex
By Corollary~\ref{cor:product}, \eqref{eq:HT} does not suffice for log-concave measures; the known cases are the product configurations of \S\ref{sec:single-knothe} and the planar class of Proposition~\ref{prop:K2}.
```
New:
```latex
By Corollary~\ref{cor:product}, \eqref{eq:HT} does not suffice for log-concave measures. Positive results are known for the product configurations of \S\ref{sec:single-knothe}, under \eqref{eq:I2} at every point of $C$, and, with \eqref{eq:HT} at the boundary points of the core in place of \eqref{eq:I2}, for the planar class of Proposition~\ref{prop:K2}.
```

### R3. Remark needlesK: A is not introduced

**Location:** Remark needlesK (l. 797).

**Why.** A first appears in "the set A∩I satisfies (I_T)". The only place that sets up A ⊃ C is the one-dimensional §§8.1–8.5, yet applying Theorem R on a needle needs C∩I ⊂ A∩I. Since the hypotheses of this remark should be explicit:

Old:
```latex
If, for $\nu$-almost every needle $I$, the set $A\cap I$ satisfies \eqref{eq:I2} on $I$
```
New:
```latex
Let $A\supset C$ be a Borel subset of $K$. If, for $\nu$-almost every needle $I$, the set $A\cap I$ satisfies \eqref{eq:I2} on $I$
```

### R4. Abstract: the variable-time obstruction

**Location:** abstract (l. 35).

**Why.** Proposition VT is about the Hölder–Jacobian bound (eq:holder1), which is Bobkov's (4.4)–(4.7) in dimension one, with times in the class (V1)–(V3). §8.5 itself says "We have not treated time functions that are only measurable, nor other Jacobian estimates." The abstract's "Nor can the estimate be carried by the Jacobian of the interpolations of the plan" is broader than that. The introduction (l. 156, "The Jacobian estimate along the plan does not give the sharp form") and Remark RvsT1(c) are already worded correctly; this fix brings the abstract into line with them.

Old:
```latex
Nor can the estimate be carried by the Jacobian of the interpolations of the plan, even with times that depend on the point and are chosen with knowledge of $A$; an interval-certified example with one gap shows this.
```
New:
```latex
Nor does Bobkov's Jacobian estimate along the interpolations of the plan give the sharp form, even with times that depend on the point and are chosen with knowledge of $A$; an interval-certified example with one gap shows this.
```

## Optional suggestions

O1–O5 are written as replacements, and each old text is unique; O6–O9 are comments.

**O1. Abstract (l. 35), to match R1.**

Old:
```latex
The plan supplies all the information about $A$ that is used,
```
New:
```latex
Apart from the elementary properties of the core, the plan supplies all the information about $A$ that is used,
```

**O2. Problem highdim (l. 880): the almost-everywhere form in dimension one.**

The problem's almost-everywhere formulation is natural because, in dimension one, it already follows from Theorem R. The paper does not say this. Here is the argument:

- Let C* = supp μ_C ∩ K. It is relatively closed, contained in C, and has μ(C*) = s, so F_{C*} = F_C and the plan is the same.
- T is continuous on C. Take x ∈ C* with T(x) > x, points x_k → x outside the exceptional null set, and y ∈ (x, T(x)). Then x_k < y < T(x_k) for large k, so |B∩(x_k, y)| ≤ δ(y − x_k). Letting k → ∞, and y ↑ T(x) when T(x) ∈ K, gives (I_T) at x.
- Theorem R then applies to (C*, A).

Old:
```latex
A positive answer would give a proof of \eqref{eq:main} in $\R^n$ by one transference plan, with compact sets $C\subset A_\delta$.
```
New:
```latex
In dimension one the answer is yes: if \eqref{eq:I2} holds for $\mu_C$-almost every $x$, then, by the continuity of $T$, it holds at every point of the support of $\mu_C$ in $K$, a relatively closed subset of $C$ of the same measure with the same plan, and Theorem~\ref{thm:R} applies. A positive answer would give a proof of \eqref{eq:main} in $\R^n$ by one transference plan, with compact sets $C\subset A_\delta$.
```

**O3. "Closed core of A_δ" versus "closed core of A".**

Ã is defined as the closed core of A (§3). Read literally, "the closed core of A_δ" is a different, smaller set. The abstract and l. 100 (the latter inherited from version 1) use "of A_δ", while l. 148, 568, 640, 672 and 723 use "of A". For the abstract:

Old:
```latex
to the closed core of $A_\delta$ onto $\mu$
```
New:
```latex
to the closed core of $A$, a closed set that contains $A_\delta$ and has the same measure, onto $\mu$
```

**O4. Corollary R′ (l. 148): the trivial case μ(Ã) = 1.**

Old:
```latex
If $\mu(\Ac)<1$, then $C=\Ac$ and the set $A\cup\Ac$ satisfy the hypotheses of Theorem~\ref{thm:R}
```
New:
```latex
If $\mu(\Ac)=1$, then $\mu(A)=1$ by Lemma~\ref{lem:core}; if $\mu(\Ac)<1$, then $C=\Ac$ and the set $A\cup\Ac$ satisfy the hypotheses of Theorem~\ref{thm:R}
```

**O5. [Tsu]: remark numbering.**

I checked "Remark 4.2" against arXiv:2104.04705v1, which is the only arXiv version. I could not reach the published version. Unless its numbering is confirmed:

Old:
```latex
Anal. Geom. Metr. Spaces \textbf{9} (2021), no.~1, 219--253; arXiv:2104.04705.
```
New:
```latex
Anal. Geom. Metr. Spaces \textbf{9} (2021), no.~1, 219--253; arXiv:2104.04705. Remark numbers refer to the arXiv version.
```

**O6. Docstrings of the scripts the paper cites.**

`code/h1_identities.py`, `h2_vt_recheck.py`, `h3_k2_criteria.py` and `h6_hierarchy_example.py` open with references to internal documents: "Hostile audit B, item n", "constructor_B.md 3.1", "code_B/configs.py config(0,19)". A reader of the paper cannot resolve these. Cite the paper's statements instead. The scripts contain no company names.

**O7. Title.** "... and an obstruction for transference plans" was apt for version 1. The main new result of version 2 is positive (Theorem R), so the title can now be read as saying that plans fail. Consider a title that reflects both results. STATUS.md already flags the title for the coordinator.

**O8. Introduction (l. 156).** Optionally add "for the time functions of §8.5" after "even with a time that depends on the point".

**O9. Verification paragraph (l. 161).** It agrees with AUDIT.md (second pass):

- both checks confirmed Theorem R, Corollary R′, the bound on the number of components, Proposition K2, and Remark needlesK with the approximation steps (hostile §7 item 6; blind §5.4);
- the audit alone checked Lemma I2reduction, the hierarchy, Proposition VT, the K2 remarks and the product case;
- the required attributions are in place.

Once the paper audits of version 2 are complete, the coordinator may want to add one sentence recording them.

## What I checked

1. **Theorem R.**
   - **Plan and centres.** I derived independently that T = F^{-1}∘F_C, that the centre is z_J = T(a) = T(b), and the three cases. Case 1 forces b ∈ C (otherwise t = 1 ≤ u < 1); Case 3 forces a, b ∈ C.
   - **Share identities.** With Γ⁻ = u − st and Γ⁺ = v − s(1−t):
     - (1−s)(m+v) − m = s(u−t) + Γ⁺;
     - (1−s)(u+m) − m = s(t−(1−v)) + Γ⁻;
     - (1−s)t − (t−u) = Γ⁻;
     - (1−s)(1−t) − (1−t−v) = Γ⁺.
   - **Per-piece bound.** μ(B∩P) ≤ μ(H)χ(μ(P)/μ(H)) ≤ μ(P)ω(1−s), where ω(w) = χ(w)/w is nondecreasing (Lemma psi: χ convex with χ(0) = 0; strictly increasing for κ < 1). This uses P3 in half-line form via the normalized restriction μ_H, which is κ-concave on the open half-line H. That holds also when the free end of H is a centre z ∈ K, i.e. H = (z, β) or (α, z) in Case 3, with the constraint from b (respectively a) reaching exactly to z.
   - **Countable summation.** B∩C = ∅, there are countably many gaps, Σ_J μ(J) = 1 − s and μ({z}) = 0. Lemma I2reduction handles accumulating gaps through its supremum/limit step, which I checked.
   - **Numerics.** Lemma I2reduction by exact-rational brute force: 2877 agreements, 0 counterexamples (`check_I2reduction_hierarchy.txt`). An exact greedy linear program per piece over 498 random configurations and 8 densities (κ ∈ {−1, −½, 0 (two densities), 1/6, 2/7, ½, 1}) gives max sup μ(B)/χ(1−s) = 1.000000. The maximum 1 occurs only for κ = 1, where χ is linear; all other κ stay below 1. The piece bound holds to 4·10⁻¹⁴ (`check_thmR_lp.txt`). `code/h1_identities.py` reruns identically.
2. **Corollary R′.** Ã is closed and contains A_δ, |Ã∖A| = 0 and μ(Ã) = μ(A_δ). A′ = A ∪ Ã satisfies (I_T) because C lies in the core of A′. Correct; see R1 for the information claim and O2 for the almost-everywhere form.
3. **Equality.**
   - **At most two gaps.** For κ < 1, equality forces μ(H) = μ(P)/(1−s) on every piece: Γ⁺ = 0 and t = u in Case 1, Γ⁻ = 0 and t = 1−v in Case 2, Γ⁻ = Γ⁺ = 0 in Case 3. So there are at most two gaps.
   - **Two-gap structure.** It is C = (α,a₁] ∪ {c} ∪ [b₂,β) with T(a₁) = T(c) = T(b₂) = c.
   - **Examples.** The one-gap and two-gap examples attain sup μ(B) = χ(1−s) in my linear program for κ ∈ {−1, 0, ½} and δ ∈ {0.25, 0.6}.
4. **Proposition K2.**
   - **Knothe facts.** T₁ is a locally absolutely continuous increasing bijection of I, T₂(x₁,h(x₁)) = b(T₁(x₁)), and the Monge–Ampère identity holds.
   - **Steps 1 and 2.** Area formula; bathtub on λ ↦ ρ(1−λ); R_δ is the part of U strictly below Γ = Φ(I×{1−δ}), and T^{(δ)}(C) lies on or above Γ, so the two are disjoint.
   - **Step 3, the Jacobian estimate.**
     - Minkowski (Cauchy–Schwarz): det DT^{⟨θ⟩} ≥ ((1−θ) + θ√det DT)², with ∂₁T₂ not entering.
     - Borell: γ = κ/(1−2κ) ∈ (−½, ∞] for κ ≤ ½.
     - Hölder for power means: M_γ·M_{1/2} ≥ M_κ with 1/κ = 1/γ + 2, valid since γ + ½ > 0.
     - Integrating gives μ(T^{(δ)}(C)) ≥ M_κ(s,1;δ) = φ(s).
   - **Numerics** (`check_k2.txt`, for Unif ⊗ Exp and the four shapes of h):
     - hypothesis (a) holds; (b) fails only for the steep h, on 41 of 199 fibres, in line with the paper's −0.5074;
     - μ(R_δ) from the area formula equals 1 − μ(T^{(δ)}(C)) to 6 digits, and all nine ratios 0.9538, …, 0.9931 match;
     - disjointness holds at 0 of 20000 sampled points for each set;
     - the Step 3 inequalities hold to 10⁻¹².
5. **Proposition VT.**
   - **Core.** Exact core C = (0, x₀] with x₀ = r₁ − (r₁−l₁)/δ = 0.065384951490, certified in exact rationals: x₀ is in the core, x₀ + 10⁻¹⁵ is not. s, s^δ and μ(A) agree.
   - **Times and bound.** The forced times are 0, 0.0606, 0.1126, 0.2154 and 0.3814, the greedy τ is admissible, and the bound is 0.652537808000247968… Its mpmath interval enclosure has width 9.4·10⁻⁴², and φ(s) = 0.72023345457303164962… Both are consistent with the paper's intervals and with "≤ 0.6525379" (`check_vt.txt`).
   - `code/h2_vt_recheck.py` reruns identically.
6. **Remark needlesK.**
   - **Klartag.** The source of arXiv:1408.6322v1 confirms the numbering: Theorem 1.2 is the Localization theorem and Theorem 1.5 the Localization theorem with a guiding function, for N ∈ (−∞,1) ∪ [n,∞], CD(κ,N), geodesically convex, ∫f = 0 and a first moment.
   - **Hypotheses.** The paper's hypotheses are sufficient: open convex K, C^∞ positive density, ∫|x| dμ < ∞, and κ ≤ 1/n ⟺ N ∈ (−∞,0) ∪ [n,∞], with Borell's condition stated correctly. f vanishes nowhere, so degenerate needles carry no mass. The needles are κ-concave, there is one monotone plan per needle, and compact C ⊂ A_δ gives the hypothesis on every needle.
   - **Approximation steps.** They are listed and not written out: truncation, smoothing of p^{κ/(1−nκ)} or log p, and compact inner approximation. Both second-pass checks carried them out.
   - **Credit.** The p. 65 statement is attributed to Klartag through Tsuji §1, which I checked in Tsuji's arXiv v1 ("as Klartag mentioned in [K, p.65]"). Klartag's arXiv v1 contains no dilation statement, as the paper says. Tsuji's Remark 4.2 (decreasing rearrangement of [NSV], [BN]) is Remark 4.2 in arXiv v1.
   - **No overclaim.** The paper says "not a new route ... not a proof by a transference plan". See R3 for the missing A.
7. **Scope.** I found no overclaim apart from R1, R2 and R4.
   - **Version 1 reconciled.** Version 1's Problem "a single plan in dimension one" is removed, and the sentences that called this open are rewritten (abstract; l. 100). The statement that the proof of Theorem T1 is not a single-plan proof is kept (l. 448) and now points to Theorem R. Remark sense and §9.3 are consistent.
   - **Open problems.** Problem highdim (n ≥ 2 by Knothe or Brenier plans) needs R2 and could use O2. Problem K2 (K2 without (b); a two-dimensional analogue of the transfer lemma and of the share identities) is accurate. "Without (b) the condition at the boundary points does not suffice, already in dimension one (Theorem P7)" is correct: P7 has the density decreasing away from the core, and there even the whole-segment condition at every point of C fails.
8. **Bibliography.**
   - **Crossref.** [Tsu] Anal. Geom. Metr. Spaces 9 (2021), no. 1, 219–253; [Kla] Mem. AMS 249 (2017), no. 1180; [Fra] EJP 14 (2009), 2068–2090.
   - **Cited theorem and page numbers.** Klartag's Theorems 1.2 and 1.5 (arXiv numbering, as the bibliography says) and Tsuji's §1 and Remark 4.2 are checked in the sources (`sources_check.txt`).
   - **Not checked.** The journal PDF of [Bob07] was not reachable from this machine. Its (4.4)–(4.7) citation repeats version 1's description, which passed audit.
9. **Scripts.** All five scripts in `code/` (h1, h2, h3, h6, p7) rerun with output byte-identical to the committed `*_output.txt` (`script_reruns.txt`; Python 3.12.3, sympy 1.14.0, mpmath 1.3.0, numpy 2.5.5, scipy 1.18.1).
10. **Formalities** (`build_check.txt`).
    - The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are exact.
    - The acknowledgment "This work was done with Grok Bot and Cursor agents." is exact, and these are the only occurrences of Grok and Cursor.
    - There are no other company or product names in `main.tex` or `code/`.
    - Clean build in `/tmp/audit2v2_build`: three pdflatex passes, 0 warnings, no undefined references, no over- or underfull boxes, 24 pages, Author set and Creator/Producer empty, all fonts embedded. The text is identical (pdftotext) to the committed `main.pdf`.

## Files in `code_audit2_v2/`

| File | Contents |
|---|---|
| `check_thmR_lp.py` / `.txt` | Theorem R and the equality examples, by exact greedy linear programs over the pieces, 8 densities |
| `check_I2reduction_hierarchy.py` / `.txt` | Lemma I2reduction (exact rationals), Remark hierarchy-values (HiGHS linear program and closed forms), Proposition hierarchy(b), Lemma psi |
| `check_vt.py` / `.txt` | Proposition VT: exact core, 60-digit forced times, admissibility, interval enclosure |
| `check_k2.py` / `.txt` | Proposition K2 and Remark K2 for Unif ⊗ Exp: hypotheses (a) and (b), μ(R_δ), disjointness, Step 3 inequalities |
| `script_reruns.txt` | Reruns of the paper's scripts |
| `sources_check.txt` | Tsuji, Klartag and Crossref checks |
| `build_check.txt` | Clean build |
| `apply_fixes_scratch.py` / `.txt` | Uniqueness of every old text and compilation of the patched scratch copies |

## Confirmation round (version 2, revision 1)

Object: source commit 076dd193. I checked both hashes: `main.tex` md5 `001e140df6081f847c3ef6f132bc2916` (the working tree equals the commit), and `main.pdf` (working tree, 24 pp.) md5 `34cd005d3e5fe014ce645e6f548d1a47`.

### Verdict: PASS

### 1. My required fixes

- **R1a** (proof of Corollary R′), **R1b** (§1.6), **R2** (Problem 10.1) and **R3** (Remark 8.12): applied verbatim.
- **R4** (abstract): resolved with the other auditor's wording: "Nor can the estimate be carried by Bobkov's Jacobian estimate along the interpolations of the plan, even with times of locally bounded variation that depend on the point and are chosen with knowledge of $A$: for $\kappa=0$ an interval-certified example with one gap shows this."
  - It names Bobkov's estimate and restricts the claim to κ = 0, which is what Proposition VT proves.
  - "Locally bounded variation" matches (V3). The other admissibility conditions, (V1) and (V2), are what make Bobkov's estimate a valid lower bound in the first place, so the wording claims nothing beyond the proposition.

### 2. The other changes

I found no errors in them.

- **Abstract.**
  - "Apart from the core itself and the fact that it lies in $A$ up to a null set" is consistent with R1: Lemma core gives closedness and |Ã∖A| = 0.
  - "the normalized restriction of $\mu$ to a half-line or to the reflection of this restriction" is correct. Pieces on right half-lines use the increasing map from ν_κ to μ_H; pieces with prefix constraints on left half-lines use the mirror form, i.e. the reflected restriction.
- **κ = 0 qualifications.** These are correct, since Theorem P7 and Proposition VT are proved for κ = 0 only, while Theorem R holds for every κ.
  - §1.6: "(H_T) does not suffice for κ = 0", "(I_T) does for every κ", "for κ = 0 the reading on whole segments does not", and "For κ = 0, the Jacobian estimate ... (among the admissible times of §8.5, which have locally bounded variation)".
  - Remark 8.5(c): "for κ = 0 ... admissible variable times".
  - The sentence after Proposition 8.7: "for κ = 0, not when it is read on whole segments only".
- **Remark 8.12, second paragraph.** I checked the new description against the source of arXiv:2104.04705v1:
  - In Tsuji §3.2 (Proof of Theorem MT0), the guiding function is f := 1_A − θ₀ with θ₀ = m(A), where A is the set Tsuji dilates.
  - Tsuji's ε-dilation of E is E ∪ {x : some geodesic from x meets E in measure > 1 − ε}. With E = K∖A and ε = 1 − δ, this is K∖A_δ in the paper's notation, because a segment through x with |B∩Δ| > δ|Δ| contains a sub-segment starting at x with the same property. So "the set E that is dilated, which is K∖A in our notation, and not the core" is correct.
  - Tsuji §4 proceeds "similarly to the proof of Theorem MT0 via Theorem localization", so the citation "§3.2 and §4" is right.
  - Tsuji's Remark 4.2 says that, for K = 0, Klartag's theorem is recovered "by combining the subsequent arguments in this paper with Remark rem1(4) and the decreasing rearrangement used in [NSV] and [BN]". This matches "By [Tsu, Remark 4.2], this route, with the decreasing rearrangement of [NSV, BN] in the one-dimensional step, recovers ...". The attribution of the p. 65 statement to Klartag via Tsuji §1 is unchanged.
  - "Here the guiding function fixes the proportion of the core instead" is accurate. "The only new ingredient is the one-dimensional step" claims no novelty for this change of guiding function; that is a conservative credit statement, not an error.
- **§1.7.** Remark 8.8 (rem:hierarchy-values) is now listed with Remarks 7.1 and 8.11 among the illustrations. That is correct: its two suprema are closed forms evaluated numerically, and they are used in no proof.

### 3. Nothing else changed

`git diff 923f1780 076dd193 -- paper/dilation-transport/main.tex` changes 10 lines, i.e. 10 paragraphs: the abstract, §1.6 (two paragraphs), §1.7, the proof of Corollary R′, Remark 8.5(c), the sentence after Proposition 8.7, Remark 8.12 (two paragraphs) and Problem 10.1. Every change is one of the fixes or qualifications listed above. The preamble, title, author line, bibliography and acknowledgment are unchanged.

### 4. Rebuild

Record in `code_audit2_v2/build_check_v2r1.txt`. The scratch copy `/tmp/audit2v2r1_build` builds in three pdflatex passes:

- 0 warnings, no undefined references, no over- or underfull boxes;
- 24 pages; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; all fonts embedded;
- text (pdftotext) identical to the working-tree `main.pdf`;
- the acknowledgment is exactly "This work was done with Grok Bot and Cursor agents.", and there are no company names.

Of my optional suggestions, O1 was in effect adopted through the other auditor's wording of the abstract. O2–O9 were not adopted; for example, the abstract still says "closed core of $A_\delta$". They remain optional, and none of them affects the verdict.
