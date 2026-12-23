Curated by Paata Ivanisvili

# Paper audit 2: "Ahlfors–David regular reflectionless measures in codimension at least two"

Audited: `main.tex`, md5 3b7e3393ba3e3d3abb1ca33a76d35c85 (draft 1 of 05:34 PT, 22 pages), the same at the start (05:41 PT) and at the end (06:23 PT), 22 December 2026. The report of audit 1 and its folder were not opened.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 3.** All five theorems are correct as stated and completely proved. I read every line of every proof and derived every step again. No proof needs a change. The three fixes concern credits and one theorem number.

`code_audit2/fixes.diff` (md5 fa0210e40ac772c5100e26cee892516e) contains the three fixes. It applies with `patch -p1`; the result compiles in 22 pages without warnings.

One optional addition is offered separately: a stronger form of Theorem 1 with a complete proof (Section 6). It needs a second reader before it is used.

## 1. The theorems

| Statement | Proof complete and correct | What I checked in particular |
|---|---|---|
| Theorem 1 (all pairs) | yes | One analytic point x₀ is enough. ∂_s ũ(x,s) does not depend on s for uniform measures; the sign of **h**·∇u_s; monotone convergence; the limit measure in Step 2 is n-uniform with constant 1. |
| Theorem 2(i) | yes | (1.4) and its sign; subharmonicity also through Σ, as a locally uniform limit. |
| Theorem 2(ii), every Y | yes | See Section 2. |
| Theorem 2(iii) | yes | Lemma 3.2 with σ = 0, then (1.5) with Y = 0. |
| Theorem 3(i) | yes | The base point is an almost minimum of u−ℓ; the linear term is bounded by (F3) on annuli. |
| Theorem 3(ii) | yes | L → ∞ removes the error C/L; μ is conical about every point of Σ, so Σ is closed under lines. |
| Theorem 3(iii), (iv) | yes | No circular argument: (iii) uses (i), Lemma 3.1, Lemma 6.1 and Proposition 6.2, and these do not use (iii). |
| Theorem 4(i)–(vi) | yes | All constants depend only on d, n, c₀, C₀. |
| Theorem 5(i)–(iv) | yes | λ₀ > 0 because the infimum is attained; (iv) uses 4(vi) with W = ℝe. |
| Propositions 3.4, 3.5, 6.2, 7.4 | yes | |

## 2. Statements with one earlier check or none

- *Theorem 2(ii) for all Y (one check).* **Proof complete and correct**, also if Y meets Σ. The first variation only sees A△Y; on Σ∖S the gradient of u_ε tends to 0, so the part of Y on Σ costs nothing. The slices {δ = s}: the image under π of an (n+1)-chain is 0, σ_ε goes into a sphere of dimension n−1, and the slice stays in B_R because R₁² + s² < R². The value θ_R → 1 is right.
- *Theorem 4(ii), uniform form (new).* **Proof complete and correct.** Projection of an s-separated set at distance < s/4 from Π gives s/2-separated points, at most (5/ε)^{n−1} of them.
- *Theorem 4(iii), curves (one check).* **Proof complete and correct.** Lemma 7.3 gives steps of length between r and η, so the polygons are infinitely long and their vertices are η-dense in the parameter.
- *Proposition 2.1 (new wording).* **Correct.** (2.3) does not depend on G; it is linear and vanishes for ∫φ dμ = 0; |V(δ)| ≤ C follows from the Lipschitz bound of u; signs of (2.4)–(2.7) recomputed.
- *Lemma 2.4 for all pairs.* **Correct.** (i): the induction on the dimension of the space containing the support ends with (F5). (ii): the iteration runs with 2ϱ = (q/2)^i R, the radii stay below 2R.
- *Section 8.* **Correct.** I went through Sections 6 and 7 with (8.1) in place of (1.6). Lemma 5.5, Lemma 6.1, Proposition 6.2, Theorem 3(ii)–(iv), Theorem 4 and Theorem 5(i), (ii), (iv) need nothing else. Only Theorem 5(iii) uses an affine function.

## 3. The places named in STATUS.md

1. *Section 3.3, Step 2:* see Section 2 above.
2. *Signs:* (2.3), (2.4), (2.5) and Lemma 5.2 recomputed term by term. The terms with K(y−z), |z| ≥ N, cancel, and the brace is u(y)−u(0).
3. *Lemma 5.3:* absolute convergence from ∫|y−z|^{−n} ≤ C log(C/(1−|y|)); J = −(n−1)V(1)·∫θ dσ = 0, because V is bounded.
4. *Lemma 6.1, Proposition 6.2:* the balls of Vitali's theorem carry constant u, so the slices of T by u have total mass ≤ Λη. (6.3) holds at almost every point of β, and β∖S is a null set.
5. *Lemma 7.1(i), 7.2:* correct; both directions of the limit are used, and both are proved.
6. *Theorem 4(ii), Section 7.4:* see Section 2.
7. *Citations used in proofs:* see Section 4.

`code_audit2/good_pairs.py`: the list of good pairs after (1.6) agrees with (1.6) for all 2 ≤ n < d < 400; the first pair that is not good is (6,12). This is a scratch check; no proof uses it.

## 4. Sources

- *Opened and compared:* the two companion papers (md5 as in STATUS.md): [17] Theorems 1, 3, Section 2.1, (2.2), (2.3), Lemmas 2.1–2.3, 3.1, (3.2), Corollary 3.5, Proposition 4.1, Section 8.3; [18] Theorems 1.2, 1.6, Corollary 1.3, (1.2), Section 1.8, Proposition 5.2, (5.10), Lemma 6.1. All numbers and statements agree. Kirchheim–Preiss, Theorem 1.4; Fleming 1966, (7.4)–(7.6), (10.1); Choe, Lemma 2; Beckenbach–Radó; Harvey–Lawson, Propositions 10.2, 10.3; Engelstein–Guillén-Mola, Lemma 3.1; Jaye–Nazarov I (Section 3.8, Corollary 7.2), II (Question 1.2(b) and the sentence from Section 1.3 word for word, Proposition 3.1), and the lecture notes, Proposition 8.5; Tolsa, Question 4.10 and the remark after it; Nazarov–Tolsa–Volberg, Section 10; [33], Theorem 1.3, Lemma 2.4; Eiderman–Nazarov–Volberg; Nimer; Fraser et al.; Balka–Orgoványi–Rutar; Chen–Liu–Liu, Definition 2.1, Theorems 1.1–1.3.
- *Not opened:* Federer and Mattila's book (standard statements; I checked that they are true in the form used here); Petrosyan–Shahgholian–Uraltseva (the theorem number in fix 3 is taken from arXiv:2506.13473, which quotes it); Nachman–Tamasan–Timonov (read in an earlier audit); and the works cited only as credits: Preiss, Kowalski–Preiss, Mattila 1995, Mattila–Preiss, Tolsa 2008 and 2015, Bishop–Jones, David, David–Semmes. The bibliographic data agree with Crossref where it gave an answer.
- *Searches,* 05:50–06:22 PT: arXiv (12 queries, all titles since June 2025 read), Crossref, Zenodo, DataCite, Hexagon, World Research State (12 382 texts), web. **No text contains Theorems 1–5 or settles the question for 2 ≤ n ≤ d−2.** New related texts: arXiv:2609.32179 (cited), arXiv:2612.21895 (Heisenberg group), arXiv:2610.20385 (uniform measures without reflectionless condition). They need no mention. "New as far as we know" is justified.

## 5. Findings (all in `fixes.diff`)

**MINOR**

1. *Section 1.5, Chen–Liu–Liu.* Two hypotheses of their theorem are missing. They define reflectionless measures with the extra condition that the truncated Riesz transforms are uniformly bounded in L²(μ), and the density of the graph measure is bounded above and below. The new text follows [17]. The last sentence ("removes both conditions on the graph") is adapted.
2. *Section 1.5, credit for subharmonicity.* The paper of Beckenbach and Radó treats log|x−y| on surfaces in ℝ³, which is the case n = 1. The kernel Φ of this paper is defined for n ≥ 2. The fix names the function.
3. *Section 3.5, proof of Proposition 3.4.* The case of equality in the monotonicity formula is Theorem 2.9 of [31]; "Chapter 2" is replaced by this number.

## 6. Optional addition: `optional_density.diff`

md5 0e995627ea8cd9c272fdae98fd37f782. It applies to `main.tex` before or after `fixes.diff`; 23 pages, no warnings. It changes nothing in the existing proofs.

**Proposition 4.1 (all pairs 2 ≤ n < d).** Let μ ∈ 𝓡 and let U be a nonempty relatively open subset of Σ. If for almost every x ∈ U the quotient μ(B(x,r))/rⁿ is for every r > 0 at most its limit as r → 0, then μ is flat.

So a measure in 𝓡 that is not flat has, in every piece of its support, points at which the density ratio is larger at some positive scale than in the limit r → 0. For uniform measures the assumption holds with equality; so this contains the last sentence of Theorem 1, now one-sided and local, and without the theorem of Kirchheim and Preiss.

*Idea of the proof.* (a) The proof of (1.5) gives a sharper inequality, (3.12) in the diff: |∇u| may be replaced by its component normal to Y, and the integral of tr_T D²u over T may be added on the left. (b) In ℝ^{d+1} one applies it to a small piece A of Σ∖S and to Y = the copy of A at height s together with the vertical wall over ∂A. The wall costs o(s), the copy costs ∫_A ∂_s ũ + o(s) ≤ bμ(A) + o(s) by the assumption, and the new term is at least cs if μ is not flat. (c) The o(s) for the copy needs that the tilt of Σ at scale s is o(s^{1/2}) at regular points. This follows from the proof of [17, Lemma 3.4] with a small factor in place of ½.

*For the second reader:* (3.12); the sentence on the proof of [17, Lemma 3.4]; the estimates (4.1), (4.2); the lower bound c₁c₂s in Step 4.

## 7. House style

Author line and PDF author "Curated by Paata Ivanisvili"; the disclosure sentence exactly once, in one unnumbered subsection; no other products or companies, no e-mail addresses, no internal words. Abstract and introduction claim what is proved, not more; the open question is stated as open in the abstract, in Section 1.1 and in Section 1.7. All 36 references are cited, no undefined references, no overfull or underfull boxes. Theorem 4 and Theorem 5 say for which measures the constants exist.

## 8. Files in `code_audit2/`

`fixes.diff`, `optional_density.diff`; `good_pairs.py` with output `good_pairs.txt` (scratch check of (1.6), (1.3) and (3.1)). Added in the merge: `optional_theorem1.md`, `optional_theorem1.diff`, `optional_theorem1_check.py` with output.

## 9. Note added in the merge (22 December 2026)

- *Correction of this report.* Audit 1, item 8, is right, and I had overlooked it. Lemma 3.2 of draft 1 said only that σ is carried by Σ∩∂B, but the proof of Theorem 2(iii) needs that σ is carried by Ā∩∂B. The proof of the lemma gives this. So the sentence "No proof needs a change" above is wrong for this one clause; the theorems are not affected. I have checked the new statement and proof.
- *Correction.* The end time in the heading of this report was wrong (06:30 PT); the last comparison of the md5 was at 06:23 PT.
- *Section 6.* The optional theorem is now in a file of its own, `code_audit2/optional_theorem1.md`, with all details and with a second part (one-sided pinching), so that it contains Theorem 1 completely. The patch `optional_theorem1.diff` fits the final `main.tex` and supersedes `optional_density.diff`. It is not in the paper; it waits for a second reader.
