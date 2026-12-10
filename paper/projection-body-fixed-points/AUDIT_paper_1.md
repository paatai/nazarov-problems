# Paper audit 1: `paper/projection-body-fixed-points/`, version 1 (N108)

Auditor 1. I worked independently and read no other auditor's report.

- **Date:** 2026-12-09.
- **Source:** `main.tex` md5 `66084da6eb492b5094b649f8f61f7381`, source commit 8b1483d9.
- **PDF:** `main.pdf` md5 `f38137b70fe1b876e9b4779a9a6a8924`, 15 pp.
- Both md5s were checked at the start and again at the end of the audit.
- **Read:** `STATUS.md`, `targets/projection-body-fixed-points/AUDIT.md`, `constructor_A.md`, `audit_hostile_A.md` and `blind_reconstruction_A.md`, plus `NOTE.md` and `problem.tex` for context.
- **Scratch code:** `code_audit1/`.

## Verdict: PASS WITH FIXES

The mathematics is correct. Both arguments marked ‡ are complete and correct, and I found no gap in either:

- the face lemma (Lemma 4.7);
- the Case B bookkeeping in the proof of Theorem B.

Everything else in §§2–5 also checks out. Six fixes are required, all local text edits:

- **F1.** One sentence of the abstract is false as written: Z must be nonzero.
- **F2.** Theorem A (𝒞ₙ) is weaker than what the proof gives and than the blind reconstruction's sharpened statement: the common point is an atom. One sentence is added to the proof.
- **F3–F5.** Three numerical statements outside §6 carry no numerical label.
- **F6.** The credit for Weil's theorem must read: the result is known, and the matroid proof is known in substance.

---

## 1. The two ‡ arguments

**Conventions used throughout.**
- t δ±p = (t/2)(δ_p + δ_{−p}).
- h_{Z(μ)}(u) = ∫ |⟨u, v⟩| dμ(v).
- μ∧μ′ = Φ_#(|v×w|(μ⊗μ′ + μ′⊗μ)).

I re-derived Lemma 2.6 under these conventions. In particular, (a δ±p)∧μ′ = 2a (π_p)_#(|p×w| μ′), which generates 2a R_p(Z(μ′)|p^⊥).

### 1.1 Face lemma (Lemma 4.7): verified

Expand ν̃ = ν∧ν term by term.

1. (s₀δ±n)∧(s₀δ±n) = 0.
2. 2(s₀δ±n)∧ν₁ = 4s₀ (π_n)_#(|n×w| ν₁) is an atom at the pole ±p₁ of ℓ₁, because π_n maps ℓ₁∖{±n} to ±p₁.
3. ν₁∧ν₁ = |Z(ν₁)| δ±p₁, also an atom at ±p₁.
4. ρ = 2(s₀δ±n)∧ν₂ has three properties:
   - it is carried by G;
   - it has no atoms, because ν₂ charges no great circle through n;
   - it generates 4s₀ R_n(Z(ν₂)|n^⊥).
5. ν₁∧ν₂ and ν₂∧ν₂ give G no mass. Φ(v, w) lies in G if and only if n ∈ span(v, w). Then by Fubini:
   - for ν₁-almost every v ∈ ℓ₁, w must lie on ℓ₁, which ν₂ does not charge;
   - for ν₂-almost every v, we have v ∉ ℓ₁, so the circle through n and v meets ℓ₁ only in ±n, which ν₁ does not charge;
   - ν₂∧ν₂ is covered by the hypothesis on ν₂.

The hypotheses are exactly the ones used, and s = 0 when ν₁ = 0.

### 1.2 Case B bookkeeping: verified

**Decomposition of ν.**
- μ_C∧μ_C = |C| δ±n.
- 2(aδ±w)∧μ_C = 4a (π_w)_#(|w×v| μ_C). This is an atom at ±n of mass 4a ∫ |⟨e, v⟩| dμ_C = 4a h_C(e).
- |C| + 4a h_C(e) = |C + I|.
- (aδ±w)∧(aδ±w) = 0.
- ν₁ is non-atomic and carried by w^⊥ ∋ n, with Z(ν₁) = 4a R_w(Z|w^⊥) = C″.
- ν₂ charges no great circle, by Lemma 2.6(c).

**Face comparison.**
- The face lemma applies with s₀ = |C′| > 0, ℓ₁ = w^⊥ and p₁ = ±w.
- (P2) gives ν̃|_G = c(μ_C + aδ±w).
- Comparing non-atomic parts gives L₂|n^⊥ = σ R_n C, using R_n^{−1}C = R_n C for symmetric C.
- Then L|n^⊥ = σ R_n C + [−h_{C″}(e) e, h_{C″}(e) e].
- Lemma 4.6 is applied with K₁ = Z, C′ = C + I and h_Z(n) = h_K(n).

**Planar uniqueness.**
- Planar zonoids have unique generating measures.
- R_n C and ΠZ|n^⊥ have non-atomic generating measures: ΠZ is strictly convex, and projections of strictly convex bodies are strictly convex.
- Hence ΠZ|n^⊥ = (σ − t) R_n C, so σ > t, and h_{C″}(e) = t a.

**Contradiction.**
- |L|n^⊥| = σ²|C| + 4taσ h_C(e).
- By (P2), h_{ΠL}(n) = c h_K(n) = σ t (|C| + 4a h_C(e)).
- So σ(σ − t)|C| = 0, which contradicts σ > t.

**Also verified:**
- Case A;
- the case Z + I, which reduces to Case A with a = 0 because Π²(ΠK′) = c²ΠK′;
- the use of Theorem B in the proof of Theorem A: when n = 1, Case A covers p ∉ ℓ and Case B covers p ∈ ℓ.

### 1.3 Numerical confirmation

Files: `code_audit1/check_face_caseB.py` and `.txt` (about 4 s).

**Set-up.**
- Exact zonotope arithmetic, h_{ΠZ}(u) = 4 Σ_{i<j} |⟨a_i × a_j, u⟩|.
- Z has 36 random generators, and C is a zonogon with N generators in n^⊥.
- I = [−aw, aw], with w ∈ n^⊥ for Case B and w transversal for Case A.
- N = 6, 12, 24, 48.

**Exact identities.** The following all hold to relative error at most 1.2e−15:
- the atom |C′| = |C| + 4a h_C(e);
- Z(ν₁) = 4a R_w(Z|w^⊥) and h_{C″}(e) = t a;
- Lemma 4.6;
- the atom of the face of ΠL at ±w;
- L₂|n^⊥ and the area identity.

**Face identity.** The face of ΠL at n matches 4|C′| R_n(L₂|n^⊥) once a discretization artefact is removed:
- the artefact comes from pairs of generators of L on a common circle through n, which a zonogon C produces but a strictly convex C does not;
- it decays like 1/N, from 2.8e−1 to 3.5e−2;
- after subtracting it explicitly, the identity holds to at most 1.2e−15.

---

## 2. §3: verified

- **Proposition 3.1, (FP) ⟹ (P2).**
  - P is GL(d)-invariant, and the equality case of Schneider's inequality applies.
  - Both bodies are origin-symmetric, so the homothety is a dilation.
  - c = |ΠK|/|K| follows from V(K[d−1], ΠL) = V(L[d−1], ΠK) with L = ΠK.
- **Product formula and prism constant 4.**
  - ΠK₀ = diag(4, 4, π)K₀ for the cylinder (also m₀∧m₀ = πδ±e₃ + λ_E = T₀⋆m₀), and ΠQ = 4Q for the cube.
  - P = 8 for both, and P(B³) = 3π²/4.
- **Theorem 3.5, matroid proof.**
  - Lemma 3.4 holds, and the chain N(Z) = h(ΠZ) ≥ N(ΠZ) = h(Z) ≥ N(Z) is correct.
  - The equality case is a direct sum of projective geometries and pieces of rank at most 2 (Greene, Heron).
  - Real realizability: a rank-3 flat of a projective geometry would be a finite non-collinear set in ℝP² with no ordinary line, which contradicts Sylvester–Gallai.
  - A direct sum of a real vector matroid of rank d gives ℝ^d = ⊕V_j with dim V_j ≤ 2.
  - Remark 3.8 matches de Bruijn–Erdős.
- **Credit:** the wording needs F6.

## 3. ℝ³ results: verified, with one sharpening

**Verified:**
- Proposition 2.5 and Lemma 2.6 (a)–(c).
- Lemma 4.2, including the Fubini argument for non-rich circles and the description 𝓛_c(ν) = {z^⊥ : z ∈ 𝒜(μ), μ(S² ∖ (U_z ∪ {±z})) > 0}.
- Lemma 4.3.
- Theorem 4.4:
  - when μ_d = 0, via Weil's theorem and the one-circle case;
  - when μ_d ≠ 0, by counting;
  - the collinear and near-pencil enumerations.
- Remark 4.5. It remains true after F2: the sharpened (𝒞ₙ) is mapped to itself, with the common point becoming the pole of L.
- Theorem A, from Theorem 4.4 and Theorem B.
- Remark 4.9. The predicted face radius 4πt²(π + 4t) is 4.910 at t = 0.3, as stated.

**Sharpening (F2).** In the collinear case the common point z_* is an atom:
- z_*^⊥ = TL;
- TL ∈ T𝓛_c(μ) = 𝓛_c(ν) = {z^⊥ : z ∈ 𝒜(μ)};
- so z_* is an atom.

This is the blind reconstruction's sharpened statement (R6, dual condition (L): "the other n−1 circles pass through one common atom"). The paper states only "one point of L". In (𝒫ₙ) condition (L) holds automatically, so nothing else changes.

## 4. Bodies of revolution: verified

- **Lemma 5.1:** μ = Aδ±e₃ + βλ_E + μ_d.
- **Theorem C:** Z(βλ_E) = 4βB², and every case of (A, β, μ_d) is covered.
- **Proposition 5.2, normal form:**
  - Sym(K) is compact, and an SO(2)-invariant inner product has the form diag(q, q, q′);
  - the identity component of Sym(K) is SO(2) unless K is an ellipsoid;
  - T normalizes SO(2), so T = diag(M, b) with M = aU;
  - diag(U, ±1) ∈ Sym(K).
- **Reduced equation:** the kernel k(ψ, θ) is correct.
- **Proposition 5.4:**
  - (1) the first variation is correct;
  - (2) the formula for L*1 is concave in sin²θ, with derivative 2(1/π − π/8) < 0 and endpoint values π/2 and 4/π, so (4/π)^k ≤ ‖L^k‖ ≤ (π/2)^k;
  - (3) L*f(0) = (π/2) f(π/2) and L*f(π/2) = (4/π) f(0), so (L*)^{2k}1(0) = 2^k by continuity, which gives √2 ≤ r(L) ≤ π/2.
- **Labelling:**
  - r(L) = √2 is called numerical in the abstract, §5 and §6, but not in the statement of Proposition D (F3);
  - max L*²1 = 2.128 is a computed value (`code/adjoint_L.txt`: 2.12834) and is untagged (F4).

## 5. Citations

| Item | Checked against | Result |
|---|---|---|
| Wei71 | Crossref (DOI 10.1007/BF01222633); Springer article page | Arch. Math. 22 (1971) 664–672 ✓. Weil's reference list includes Motzkin 1951 and Kelly–Moser 1958, consistent with the paper's §1.2 description of his method. The statement agrees with SZ17 §1 ✓. |
| Chen–Feng–Li–Xi–Xu | Gar26 V3.0, report on Problem 9.1, ref. [68]; Zenodo record 10.5281/zenodo.21828435 (concept DOI …434), 2026-08-06; preprint abstract (YMSC archive) | The preprint exists and claims V(ΠK) ≥ (3π²/4)V(K)² in ℝ³, with equality exactly for ellipsoids. Gardner writes "present an affirmative answer". The paper's "according to [Gar26] … (we have not seen this paper)" is safe; see S2. |
| Gar26 | Gardner's "Update Version 3.0", September 14, 2026 | Version and date ✓, report under Problem 4.4 ✓. The report lists SZ17, Ivaki (two papers, one on Π_i), Schneider for i = 1, Ortega-Moreno–Schuster, and Saroglou's inclusions as "related". "Lists only the local results described below" is slightly loose; see S1. |
| Sch87 and Sch14 p. 570 | SZ17 §1 ("[Sch1] or [Sc2, pp 570]"); MSY25 §9.2 ("pp. 570–571"); Gar26 ("(10.80), p. 570", "pp. 570–1"); Sar15 §1 | ✓ (S5: pp. 570–571). |
| MSY25 §9.2 | arXiv:2408.08171v4 | The quote "very interesting" ✓; Weil classified the polytopes ✓; Schneider pp. 570–571 ✓. MSY does not state the product form; see S4. |
| SZ17 §1 | arXiv:1511.03381 | The Weil statement, the Schneider fact and Theorem 1.1 are as the paper describes ✓. |
| Sar15 | arXiv:1409.4347, abstract and §1 | Π²K ⊆ 8K for zonoids and Π²K ⊇ 6K for symmetric bodies, both sharp ✓; the term "Weil bodies" ✓. |
| dBE48 | MathSciNet MR0028289; TU/e repository; Erdős list 1948-01 | Indag. Math. 10 (1948) 421–423 ✓. The same paper is Proc. KNAW 51 (1948) 1277–1279. |
| Pet71 | MathSciNet MR0362057 | ✓ |
| Kol05 | Crossref DOI 10.1090/surv/116 | Math. Surveys Monogr. 116, AMS 2005 ✓ |
| MS26 | arXiv 2609.13517 | Title, author and claim (Petty's conjecture for bodies of revolution, including equality) ✓ |
| Her73, BK68 | Crossref; CUP abstract; Greene (1975) and Dowling–Wilson (1974) | Bibliographic data ✓. BK68 proves the inequality for incidence spaces, i.e. finite geometric lattices; the paper places it on the real-projective side (S3). |
| Gar06 Ch. 4; Sch14 §§1.7, 3.5 | Not checked against the books | Standard locations; acceptable. |
| BL88 §1 | Not accessible to me (the hostile audit read it) | Accepted. The Motzkin/Kelly–Moser part is independently consistent with Weil's reference list. |

## 6. Scope, numerics and reruns

- **Abstract and introduction.** They match the theorems except for F1 (abstract) and F5 (introduction).
- **Conjecture 1.1** is labelled as a conjecture ✓.
- **Lemma S and Lemma M.**
  - Both are posed as open problems, and their stated consequences are correct:
    - with Theorem C, Lemma S gives the bodies-of-revolution case of (C3);
    - with Theorem A, Lemma M gives the case of finitely many atoms.
  - After F2, the (𝒞ₙ) in Lemma M refers to the sharpened configuration, which only makes Lemma M easier to prove.
- **Numerical labels.** §6 is labelled \numerical as a whole. Outside §6 there are three untagged numerical statements: F3, F4 and F5.
- **Reruns.**
  - All 14 scripts in `code/` were rerun in a scratch copy, single-threaded with `nice -n 10`; the whole run took about 4 minutes.
  - Every stdout and all 4 JSON outputs reproduce the stored files exactly. The only difference is a `prep` timing line in `test_rev`.
  - The numbers quoted in §6 and Remark 4.9 match the stored outputs.
  - Files: `code_audit1/rerun_code.sh`, `rerun_compare.py` and `rerun_compare.txt`.

## 7. Formalities: pass

- **Author:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. pdfauthor is "Curated by Paata Ivanisvili" in both the stored and the rebuilt PDF (`pdfinfo`).
- **Acknowledgment:** exactly "This work was done with Grok Bot and Cursor agents."
- **Company names:** none appear outside the acknowledgment.
- **Build:** rebuilt in `/tmp/pbfp-audit1` with 4 passes.
  - There are no warnings and no undefined references, and the output has 15 pages.
  - The `pdftotext` output is identical to that of the stored `main.pdf`.

---

## Required fixes

Each old text occurs exactly once in `main.tex` (checked by script).

**F1. Abstract.** This is a false statement. With Z = {0}, whose zero generating measure charges no great circle, the body C + I with I transversal is a prism and satisfies Π²K = cK. Theorem B assumes μ ≠ 0.

Old:
```tex
where $Z$ is a zonoid whose generating measure charges no great circle, $C$ a strictly convex planar body and $I$ a segment, satisfies $\Pi^2K=cK$.
```
New:
```tex
where $Z$ is a nonzero zonoid whose generating measure charges no great circle, $C$ a strictly convex planar body and $I$ a segment, satisfies $\Pi^2K=cK$.
```

**F2. Theorem A (𝒞ₙ) and the proof of Theorem 4.4.** The common point is an atom; this is the blind reconstruction's dual condition (L).

(a) Theorem A. Old:
```tex
the other $n-1$ circles pass through one point of $L$; or
```
New:
```tex
the other $n-1$ circles pass through one common atom; or
```

(b) Proof of Theorem 4.4, collinear case. Old:
```tex
so they are collinear, on a circle $z_*^\perp$. Hence all circles of $\cR(\mu)$ pass through $z_*$, and $z_*\in L$. This is type $(\cC_n)$.
```
New:
```tex
so they are collinear, on the circle $z_*^\perp=TL$. Hence all circles of $\cR(\mu)$ pass through $z_*$, and $z_*\in L$. Moreover $TL\in T\cL_c(\mu)=\cL_c(\nu)=\{z^\perp:z\in\cA(\mu)\}$ by Lemma~\ref{lem:linear} and the description of $\cL_c(\nu)$ above, so $z_*$ is an atom of $\mu$. This is type $(\cC_n)$.
```

**F3. Proposition D.** The numerical claim sits inside the statement and has no label. Move it out and label it. The old text spans two lines.

Old:
```tex
Numerically $r(L)=\sqrt2$.
\end{propL}
```
New:
```tex
\end{propL}
Numerically $r(L)=\sqrt2$ (\S\ref{sec:numL}) \numerical; we cannot prove the upper bound $\sqrt2$.
```

**F4. §5, after the proof of Proposition 5.4.** This is a computed value with no label.

Old:
```tex
Note that $\max L^{*2}1=2.128>2$, so a two-step bound does not give $r(L)\le\sqrt2$.
```
New:
```tex
Note that numerically $\max L^{*2}1=2.128>2$ \numerical, so a two-step bound does not give $r(L)\le\sqrt2$.
```

**F5. §1.3, after Theorem C.** Numerics cannot show that only ellipsoids occur; the new text matches the abstract and §6.2.

Old:
```tex
which we could not solve; numerically only ellipsoids occur (\S\ref{sec:numrev}).
```
New:
```tex
which we could not solve; in our numerical experiments only ellipsoids were found (\S\ref{sec:numrev}) \numerical.
```

**F6. §1.5, the credit for Weil's theorem.** The required reading is that the result is known and the matroid proof is known in substance.

(a) Old:
```tex
Three results of \S\ref{sec:known-subst} are known in substance, and we include them
```
New:
```tex
Three results of \S\ref{sec:known-subst} are known or known in substance, and we include them
```

(b) Old:
```tex
Theorem~\ref{thm:weil} is Weil's theorem \cite{Wei71}, extended in the usual way from (P2) to (FP); its proof by counting the generator directions
```
New:
```tex
Theorem~\ref{thm:weil} is known: it is Weil's theorem \cite{Wei71}, extended in the usual way from (P2) to (FP). Its matroid proof is known in substance: counting the generator directions
```
The rest of the sentence is unchanged and still reads correctly ("… of $Z$, $\Pi Z$ and $\Pi^2Z$ is the facet count of Weil's proof as described in …").

---

## Optional suggestions

**S1. §1.2, description of Gardner's update.** Old (unique):
```tex
Gardner's 2026 update \cite{Gar26} of his book reports on this question under Problem~4.4 of \cite{Gar06} and lists only the local results described below.
```
New:
```tex
Gardner's 2026 update \cite{Gar26} of his book reports on this question under Problem~4.4 of \cite{Gar06}; besides results on mixed projection bodies, it lists the local results described below and, as related results, Saroglou's inclusions.
```

**S2. §1.2, Chen–Feng–Li–Xi–Xu.** Gardner's wording is "present an affirmative answer". Old (unique):
```tex
and according to \cite{Gar26} it has been proved for $d=3$ by Chen, Feng, Li, Xi and Xu (we have not seen this paper).
```
New:
```tex
and according to \cite{Gar26} Chen, Feng, Li, Xi and Xu have presented a proof for $d=3$ \cite{CFLXX26} (we have not checked this proof).
```
Then insert before `\bibitem[dBE48]{dBE48}`:
```tex
\bibitem[CFLXX26]{CFLXX26} S.~Chen, Y.~Feng, Y.~Li, D.~Xi and L.~Xu, \emph{Petty's conjectured projection inequality in dimension three}, preprint, 2026, DOI 10.5281/zenodo.21828435.
```

**S3. §3.3, fact (i).** BK68 works in general incidence spaces, i.e. finite geometric lattices. Old (unique):
```tex
for points of real projective space this is due to Motzkin \cite[Theorem~$T_d$]{Mot51} and Basterfield and Kelly \cite{BK68}, and for finite geometric lattices to Greene \cite{Gre70}, who showed
```
New:
```tex
for points of real projective space this is due to Motzkin \cite[Theorem~$T_d$]{Mot51}, and for finite geometric lattices to Basterfield and Kelly \cite{BK68} and to Greene \cite{Gre70}, who showed
```

**S4. §1.2, "Polytopes".** MSY §9.2 says only that Weil classified the polytopes; the product form is stated in SZ17 §1 and Sar15 §1.
- Replace `(as stated in \cite[\S1]{SZ17} and \cite[\S9.2]{MSY25})` with `(as stated in \cite[\S1]{SZ17} and \cite[\S1]{Sar15}; see also \cite[\S9.2]{MSY25})`.
- Optionally note that \cite{Mot51,KM58} appear in Weil's reference list.

**S5. Schneider page locator.** Replace `\cite[p.~570]{Sch14}` with `\cite[pp.~570--571]{Sch14}` at both occurrences. This is the range given by MSY and Gardner.

**S6. Remark 4.9.** The face is only determined up to translation.
- Replace `and $F(\Pi^2K,e_3)=4\pi t^2(\pi+4t)D$,` with `and that $F(\Pi^2K,e_3)$ is a translate of $4\pi t^2(\pi+4t)D$,`.

**S7. §5, after Proposition 5.4.** The current sentence covers only summands of revolution; Theorem B covers every summand whose generating measure charges no great circle.
- Replace `Theorem~\ref{thmC} excludes those of the form cylinder plus strictly convex summand.` with:
```tex
Theorem~\ref{thmC} excludes those of the form cylinder plus strictly convex summand of revolution, and Theorem~\ref{thmB} (with $C=B^2$, $I=[-e_3,e_3]$) excludes the cylinder plus any zonoid summand whose generating measure charges no great circle.
```

**S8. Section title, to match F6.**
- Replace `\section{Results known in substance}\label{sec:known-subst}` with `\section{Known results and results known in substance}\label{sec:known-subst}`.
- Replace `Section~\ref{sec:known-subst} contains the results known in substance.` with `Section~\ref{sec:known-subst} contains the known results and those known in substance.`

**S9. Notation.**
- L denotes three things:
  - a great circle in Theorem A;
  - ΠK in §§4.3–4.4;
  - the operator in Proposition D.
- n denotes both the number of atoms and a unit normal.

Renaming the circle (for example ℓ_L) and the body (for example M) would help.

**S10. dBE48.** Optionally add the parallel reference "= Nederl. Akad. Wetensch. Proc. 51 (1948), 1277--1279". The current data are correct.

**S11. Remark 3.8.** For uniformity, add \numerical after "were confirmed numerically on all $5671$ spanning subsets … (\S\ref{sec:numzono})".

**S12. Remark 4.5.** State the dual condition explicitly: every point where two circles of ℛ(μ) meet is an atom. It holds automatically in (𝒫ₙ), and it is the content of F2 in (𝒞ₙ).

**S13. Abstract.** "near the ball only ellipsoids occur" could read "near the ball, in a suitable sense, only ellipsoids occur". The results of SZ17 and Iva18 assume curvature or C² closeness to the ball.

---

## Files (`code_audit1/`)

| File | Contents |
|---|---|
| `check_face_caseB.py`, `check_face_caseB.txt` | Exact zonotope check of the face lemma, Case A, Case B and Lemma 4.6 (§1.3 above). |
| `rerun_code.sh` | Reruns all 14 scripts of `code/` in a scratch directory, single-threaded, `nice -n 10`. |
| `rerun_compare.py`, `rerun_compare.txt` | Comparison of the rerun with the stored outputs: all 14 scripts reproduced. |

I made no git writes and did not edit `main.tex`.

---

## Confirmation round (revision 1)

- **Commit:** 5107f789.
- **Source:** `main.tex` md5 `5551037452e18bcca0cd0db5039bd6e1`.
- **PDF:** `main.pdf` md5 `f791835ed3fde7cadfbf6013cde389e3` (working tree), 15 pp. Both md5s were checked.
- **Comparison:** against the audited version (8b1483d9, md5 `66084da6…`) with `git diff --word-diff`. All 12 hunks are accounted for below.
- **Code:** `code/` is unchanged, so the earlier rerun still applies.

### Verdict: PASS

No fix remains.

### My required fixes: all applied

| Fix | Revision 1 | Status |
|---|---|---|
| F1, abstract | "where $Z$ is a nonzero zonoid whose generating measure charges no great circle, …" | ✓ verbatim |
| F2a, Theorem A (𝒞ₙ) | "the other $n-1$ circles pass through one common atom" | ✓ verbatim |
| F2b, proof of Theorem 4.4 | "on the circle $z_*^\perp=TL$ … Moreover $TL\in T\cL_c(\mu)=\cL_c(\nu)=\{z^\perp:z\in\cA(\mu)\}$ … so $z_*$ is an atom of $\mu$" | ✓ verbatim. I re-checked the argument, and Remark 4.5 (self-duality) still holds. |
| F3, Proposition D | The sentence now follows `\end{propL}`: "Numerically $r(L)=\sqrt2$ (§6.3) \numerical; we cannot prove the upper bound $\sqrt2$." The statement itself contains only proved bounds. | ✓ verbatim |
| F4, §5 | "$\max L^{*2}1\approx2.128>2$ \numerical" | ✓ (equivalent wording) |
| F5, §1.3 | "in our numerical experiments only ellipsoids were found (§6.2) \numerical" | ✓ verbatim |
| F6, §1.5 | "known or known in substance"; "Theorem 3.5 is known: it is Weil's theorem … Its matroid proof is known in substance: …" | ✓ verbatim |

Three of my optional suggestions were applied correctly:
- S5: Sch14 pp. 570–571, in both places;
- S8: the §3 title and the §1.6 sentence;
- S11: \numerical in Remark 3.8.

### Audit 2's fixes: no new error

**Lemma 2.1 (faces), new directional-derivative proof: verified completely.**
- h_{F(K,u)} = h′_K(u;·) is the standard fact cited from [Sch14, §1.7].
- For K = Z(μ), the difference quotient is (|⟨u,v⟩ + t⟨x,v⟩| − |⟨u,v⟩|)/t. It is bounded by |⟨x,v⟩| ≤ |x|, and μ is finite, so dominated convergence applies.
- Its limit as t ↓ 0 is sgn⟨u,v⟩⟨x,v⟩ when ⟨u,v⟩ ≠ 0 and |⟨x,v⟩| when ⟨u,v⟩ = 0.
- Hence h′(u;x) = ⟨x, x_u⟩ + h_{Z(μ|_{u^⊥})}(x), with the finite vector integral x_u as stated. Since support functions determine convex bodies, F(Z(μ),u) = x_u + Z(μ|_{u^⊥}).
- The corollaries follow:
  - Z(ρ) = {0} if and only if ρ = 0, which gives the strict-convexity criterion;
  - a planar zonoid is at most a segment exactly when its generating measure is carried by one antipodal pair.
- The proof works in every dimension d and no longer relies on approximation.

**Ortega-Moreno–Schuster:** checked against arXiv:2104.11552.
- Their Theorem 1 concerns C²₊-regular, translation-invariant, even, SO(n)-equivariant Φ_i of degree 2 ≤ i ≤ n−1. Solutions of Φ_i²K = αK that are C²-close to the ball are Euclidean balls.
- Their §1 states: "The case i = n − 1 is not covered due to affine contravariance of Π".
- The new §1.2 wording ("with balls in place of ellipsoids … do not cover Π itself") and the change in §7 ("[SZ17, Iva18]; for other Minkowski valuations see [OMS21]") are therefore accurate.

**Other fixes:**
- **Weil bodies:** "products whose factors are segments and centrally symmetric planar convex bodies" matches Sar15 §1 ("cartesian products of symmetric convex bodies of dimension 1 or 2"). Ball factors are correctly excluded.
- **Basterfield–Kelly:** "for incidence spaces" matches the BK68 abstract ("d-dimensional incidence space").
- **Gardner 2006:** removed only from the novelty-search list in §1.5. It is still cited in three places and still in the bibliography, so there is no dangling reference.
- **2.128:** labelled, as in F4.
- **§8:** the stated `test_rev.txt` timing exception matches my rerun (`code_audit1/rerun_compare.txt`).

### Build and formalities: pass

- **Build:** rebuilt in `/tmp/pbfp-audit1-r1` with 4 pdflatex passes.
  - There are no warnings, no undefined references and no overfull boxes; the output has 15 pages.
  - The `pdftotext` output is identical to that of the stored `main.pdf`.
- **Author:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. pdfauthor is "Curated by Paata Ivanisvili" (`pdfinfo`) ✓.
- **Acknowledgment:** exactly "This work was done with Grok Bot and Cursor agents." ✓
- **Company names:** no company or product names appear elsewhere; "an AI assistant" and "an AI assistant" occur only on line 578 ✓.

I made no git writes and did not edit `main.tex`.
