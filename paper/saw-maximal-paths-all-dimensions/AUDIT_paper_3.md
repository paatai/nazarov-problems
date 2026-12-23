Curated by Paata Ivanisvili

# Third paper audit: *The number of maximal self-avoiding paths in every dimension*

Tuesday 22 December 2026. First version 18:09 PT, final version 18:17 PT.
**Audited:** `main.tex`, md5 0ab590c70c28bc291242ee5c3b83c109 (30 pages, 24 references). The two wording points of Section 4 were applied afterwards, at 18:12 PT (md5 1539c450ba84e897f1fb95ab0a644017); I compared the two files: nothing else differs.
**Reason:** the author of one of the two paper audits had written the source of Sections 2.3, 3, 5 and 11, so these sections had only one independent paper audit.
**Earlier contact:** This morning I read the problem sheet and a sketch in `targets/saw-maximal-paths-2/` for a status audit and wrote there a short sketch of a possible proof (penalised maximum, resampling of one box; `catalog/recheck/reverse_audit_3.md`), which `saw-maximal-paths-2/constructor_A.md` credits. I wrote no part of this paper or of its sources, and the sections audited here use a different method.
I did not open the reports or the fixes of the two other audits.

## 1. Verdict

**ACCEPT.** FATAL 0, MAJOR 0, MINOR 2 (wording, Section 4). No fix is required.
In Sections 2.1, 2.2, 4 and 6–10 I found no error either; how they were read is said in Section 2.
Sections 2.3, 3, 5 and 11: every definition, statement and proof is complete and correct as printed.

## 2. What was read, and how

| Part | How | Result |
|---|---|---|
| **2.3** (Lemma 2.3) | line by line, every step derived again | complete and correct |
| **3** (rooms, Lemmas 3.1–3.3) | line by line, derived again; own programs | complete and correct |
| **5** (Lemmas 5.1–5.3, the numbers of the pattern) | line by line, derived again; own program for Lemma 5.2 | complete and correct |
| **11** (Proposition 11.1, proofs of Theorem 1.1 and Corollary 1.2) | line by line, all constants and counts computed again; statements of [I] compared | complete and correct |
| 2.1, 2.2 (definitions, Lemma 2.2) | line by line, because Sections 3, 5 and 11 rest on them | complete and correct; one wording |
| 4 (Theorem 4.1, Lemmas 4.2–4.4, Theorem 2.1 near p_c) | line by line, all cases | complete and correct |
| 6, 7, 8, 9, 10 (Theorem 2.1 above p_c) | line by line, one reading: every step and estimate followed, not derived independently | no error found |
| 1, 12 | read; the claims of the abstract and of Section 1 on what is proved, and where, agree with the theorems | no objection |
| literature | only [I, Theorems 1.1 and 1.2] compared; no other source opened, bibliography not checked | – |

## 3. The four sections, step by step

**Lemma 2.3.** Each Q_j is visited by s, because an empty link set has only the empty filling; so n ≥ m ≥ 2K^d m′, and the last K^d m′ sites exist. The surplus is g ≤ m′(K^d−1) < K^d m′, so the cut removes only sites outside of the chosen boxes. Weight ≥ W_s because every weight is ≤ 1. The path determines its strands in each chosen box, so the 2^{m′} paths are different.

**Section 3.1.** 20 sites; U_{f,c}(u,v) = U_{f,−2−c}(v,u); distance ≤ 7. Both closed paths have 16 different sites and contain the step (0,3)–(1,3); for c = 0, −2 the corner argument gives this step. The two passages are different and contain all 20 sites.

**Lemma 3.2.** The surgeries do not interfere, because N[U_a] ⊂ B_a and the cubes are disjoint. A block of t in U_a has two different open neighbours in N(U_a), so these are u_a and v_a; t visits each of them once, so there is one block at most. Contraction gives an open filling for the *old* configuration, because the only sites that the surgeries open lie in the sets U_a. The equality case is right, and the fillings with equality exist.

**Lemma 3.3.** The marked M-boxes (ends of steps that belong to some but not to all longest fillings) depend only on ω′; there are at most 9^d m of them, and each of the m disjoint cubes contains one, by (P2). The count (9^d 2^{9^d})^m · 2^{(9M)^d m} and the choice of m are right, also for m = 0. c_M depends only on M, p and d.

**Lemma 5.1.** Both limits keep degree 2 and the absence of bumps and free turns, since these are local properties. The half-space {x·ν ≥ −β} is right. (1), (2), (3) hold for every i ∈ I. The count |V_0(m+2)| ≥ 2|V_0(m)| contradicts polynomial growth.

**Lemma 5.2.** |y′|_1 ≤ 4C−4, so B(y,9) lies in the region where y is minimal. For j ∈ {0,1} the formula for φ on the room is exact, because φ(y+a) = φ(y)+¼. All sites of N[U] other than y, y+a have φ ≤ φ(y)−½.

**Lemma 5.3.** Hypotheses of Lemma 5.1 for D = D(x) and of Lemma 5.2 for C = C_1: verified, including k+dk/4 ≤ 2dk, D_1+1−k > 0, and that the region without ends lies in 𝒬_ξ. The shell 𝒮_ξ is not empty and is connected. The three properties of a place are satisfied.

**Proposition 11.1.** *Order of the constants:* ϱ, M, c_M, K, ε; none depends on a later one. *Step 1:* (2d)^{2v}·2^v·ϱ^{v/(8·17^d)} ≤ 2^{−v}; the one-box property depends only on b*, so it is independent for disjoint cubes. *Step 2:* the means nM/K and 8dMv/K are right (8 of the K/M shifts are bad in each coordinate); 24d/400d < 1/16. *Step 3:* 1−1/8−1/16−1/16 = 3/4; n/(20M^d) ≤ v/20; the lemma on many places is applied to data that do not depend on the configuration, and the union over the data is counted correctly: all factors are exp(O_d(n(M/K) ln K)). *Step 4:* right. The proofs of Theorem 1.1 and Corollary 1.2 are right; [I, Theorems 1.1 and 1.2] are quoted with their exact hypotheses.

## 3a. Points of Sections 6–10 that I looked at most closely

- *Lemma 6.1, Step 2:* the projections of γ₂ and γ₃ stay in x₁+x₂ ≥ (3/2)a−O(k) and end on the sides named, so they separate the start of γ₁ from its end; the fibre over the common site is opened by the independent second set.
- *Lemma 7.2:* the detour through J₁ has more than Λ sites (the longer arc has at least |J₁|/2+1), and it is disjoint from V(r); the case of a strand that ends before ⌊Λ/2⌋ sites is covered by the hypothesis on inner boundary sites of Q.
- *Lemma 8.1:* for a crossing of kind (I) the levels up to the landing stay ≥ t₀+1, by (e1). For kind (II) the open neighbours of X are u, sites of V(r), or sites of D in two thin layers, which gives m₀. Hall's theorem applies, since ½m₀ ≥ 2d. The three ways to leave 𝒞 are complete, and a half-strand that leaves downwards meets ℋ in Λ₀. The two bounds for N give F ≤ 2C₀δ₁a^{d−1} with C₀ depending only on d, so the choice of δ₁ is not circular.
- *Lemma 8.2:* the layer of level −D₁ lies in 𝒮_ξ and contains no site of s; landings in the outer layers of 𝒬_ξ are allowed for.
- *Lemma 9.1:* the constants in the bounds for n_i and for the perimeter do not depend on i and j; j → ∞ is taken for fixed q before i → ∞.
- *Section 10:* each number depends only on earlier ones; regularity of v₀, …, v_I does not depend on the sites of the pattern; Steps 1–5 use each lemma with its hypotheses.

## 4. Wording (both points are applied)

1. Section 2.2, proof of Lemma 2.2. "Closed" has a fixed meaning (Y_x > p); here p′-closed is meant.
   Old: `otherwise a path from $0$ to $x$ with at most $j$ closed sites would have at least $n$ sites`
   New: `otherwise a path from $0$ to $x$ with at most $j$ $p'$-closed sites would have at least $n$ sites`
2. Section 11, Step 2. As printed one can read that the box contains no closed site at all.
   Old: `At most $\eps n+2$ of the boxes in $\cQ$ contain a closed site or an end of $s$.`
   New: `At most $\eps n+2$ of the boxes in $\cQ$ contain a closed site of $s$ or an end of $s$.`

`code_audit3/fixes.diff` contains both, against the audited file.

## 5. Tests (evidence only)

`code_audit3/check.py`, output `check.txt`.
1. Lemma 3.1, complete enumeration: the rooms with c = −2, −1, 0 have 6, 4, 6 longest passages, each with all 20 sites.
2. Lemma 3.2, brute force in boxes of the plane: 2455 random cases with one place and 166 with two places (small sets U with (P1), (P2)). The set of all longest open fillings after the surgeries was always the predicted one.
3. Lemma 5.2: 588 random paths near a face of a cube that satisfy the hypotheses (d = 2, 3, 4). A room was found in every case.

Lemma 5.1 (a compactness argument) and the probabilistic estimates were not tested numerically.
