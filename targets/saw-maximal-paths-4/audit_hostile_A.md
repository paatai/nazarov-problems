Curated by Paata Ivanisvili

# Hostile audit A of `targets/saw-maximal-paths-4/constructor_A.md` (N210, dimension d >= 3, small closed density)

Audited version: `constructor_A.md` md5 13310f77456a0cc307097e8f251b0d02 (frozen 12:10 PT, 22 December 2026). FIRST VERSION; Sections 5 and 6 (additions of the auditor) are being completed.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 3.1 (bumps give paths) | **VALID** |
| Lemma 3.2 (paths without shortcuts have at least n/2 bumps) | **VALID** for d >= 3 (the lemma is false for d = 2, and it is claimed only for d >= 3) |
| Theorem 1(a) | **VALID** |
| Theorem 1(b) | **VALID** |
| Corollary 2 | **VALID**; S8 and S14' are applied within their hypotheses. A stronger form follows by the same method (Section 5) |
| Lemma 3 | **VALID** |
| Example 4 | **VALID** (checked with an own program, also for further sizes) |
| Section 5.3 (remark on the method) | consistent with part 2; it is a remark, not a claim |
| Section 9 (text for the sheet) | needs the wording fixes W1–W3 |

No fatal error and no gap. No fix is needed in the proofs.

## 2. Required fixes (wording only)

- **W1 (sheet text, quantifiers).** "for all large n" is missing, and it must be said that c > 0 depends on d and on the law. The second sentence should be a statement about one event: "the probability that 0 is joined by sites of the largest value to distance n and that there are fewer than 2^{cn} maximal paths is at most e^{-n}".
- **W2 (sheet text, "the planar proof").** The sheet now contains a planar theorem for all p > p_c with a different proof. The sentence can only refer to the older planar proof for p close to 1.
- **W3 ("fails in d = 3").** Example 4 lives on quotients of Z^3. For the statement about Z^3 itself an explicit path is needed. Here is one with 14 sites (all sites of Z^3 open, o = 0):
  (3,0,0),(2,0,0),(1,0,0),(1,1,0),(1,2,0),(0,2,0),(0,1,0),(0,1,1),(0,1,2),(0,0,2),(0,0,1),(1,0,1),(2,0,1),(3,0,1).
  Its ends have distance >= 3 from o, no bump and no free turn involves o, and exactly three neighbours of o are on the path. So Lemma 3.1 of part 2 is false in Z^3, and the number three in Lemma 3 cannot be improved.
- Cosmetic: `SKETCH.md`, item 6, says "all d >= 2" for Theorem 1. The proof needs d >= 3 (on a planar staircase no step has an admissible direction e_i).

## 3. The proofs, line by line

**Lemma 3.1.** Two bumps with the same support have the same two path sites, hence the same i and the same e. A site lies in 4·binom(d,2) = 2d(d-1) unit squares, so a support meets at most 4(2d(d-1)-1) others, and the greedy choice gives at least m/(8d^2) disjoint supports. The indices of these bumps are different, so at most 2k of them are >= n-2k, and at least m'-2k >= 2k remain. The second inserted site of the bump j stands at the position i_j + 2·#{j' in J : i_{j'} <= i_j} <= i_j+2k <= n-1. So truncation to n sites removes no inserted site. A site s_{i_j}+e_j with j not in J is not on s and is no inserted site of another bump, because the supports are disjoint. Hence J is determined by t^J. k >= m/(32d^2) - 5/4.

**Lemma 3.2.** If s_i+e is on s, it is a neighbour of s_i on s, so it is s_{i-1} or s_{i+1}, and e is orthogonal to b_i, so it is s_{i-1}. In the same way s_{i+1}+e can only be s_{i+2}. So at most two of the 2d-2 >= 4 directions are excluded. The choice of e_i depends only on s, not on the configuration; this is what makes the union bound correct. A site z has at most 2d neighbours s_k on s, and each gives only i = k or i = k-1; so z is used by at most 4d indices. More than n/2-1 failing indices give at least (n/2-1)/(4d) different closed sites among at most 2dn fixed sites. n/(8d)-1/(4d) >= n/(9d) for n >= 18. The sum over j is correct since 2edn/j <= 18ed^2. With q_0 = e^{-10d}(2d)^{-9d}/(18ed^2) the union bound is 2e^{-10n/9} <= e^{-n} for n >= 7. (q_0 is tiny, about 10^{-37} for d = 3; this plays no role.) All bounds are uniform in q <= q_0.

**Theorem 1(a).** A piece of a shortest open path has no shortcuts. If C(0) is infinite, D is unbounded on C(0). n/(64d^2)-2 >= n/(65d^2) for n >= 8320d^2.

**Theorem 1(b).** If N_n >= 1 and there is no open path with n sites without shortcuts, then n <= |C(0)| < infinity. The sites of G are closed. G is the whole boundary of the filled set C', so the isoperimetric inequality may be applied to C'; Loomis–Whitney gives |G| >= |C'|^{(d-1)/d}. G is *-connected: this is exactly Lemma 2 of Timár (arXiv:0711.1713v2, "any finite connected subset of Z^d has a *-connected exterior Z^d-boundary"), and C is connected in Z^d. The first site of the half-line in U has its predecessor in C', so it is in G. Two sites k e_1 and -k' e_1 have sup-distance k+k', so b >= k+k'+1. The number of *-connected sets with b sites that contain a given site is at most (e(3^d-1))^b. With e3^d q <= e^{-2} the sum is at most e^{-n^{(d-1)/d}}. The value of q_0 above already satisfies this.

**Corollary 2.** I derived the two imported results again in the form in which they are used.
- *S8 with t = t_n.* For a maximal path pi and S = {z in pi : w_z < 1} one has |S| c_T <= n - M_n < t. After raising S to 1 every path sigma has the weight W(sigma) + (sum over S cap sigma of 1-w) <= n, with equality exactly for the old maximal paths that contain S. So the image lies in E'. The number of pairs (pi,S) for a given image is at most 2^t·(sum_{j<=k} binom(n,j)), and each S costs at most p_1^{-k}. No step uses that t/n is constant.
- *Size of the loss.* n/k = c_T n^{1/d} ln n/c_1 (1+o(1)), so k ln(en/k) = (c_1/(d c_T)) n^{(d-1)/d}(1+o(1)) <= (c/2+o(1)) n^{(d-1)/d}.
- *S14'.* The verified statement is for n steps (n+1 sites): P(M <= n+1-m) <= (1-theta)^{m-1}. With n sites it reads P(M_n <= n-m) <= (1-theta)^{m-1}, as in the text. It holds for every d >= 2 and every finite law; theta > 0 holds here because p_c^{site}(Z^d) <= p_c^{site}(Z^2) < 1-q_0.
- P(E') is bounded by Theorem 1(b), since t < cn for large n.

**Lemma 3.** Correct as written; only the openness of o and of its neighbours is used. A complete enumeration of all local patterns (choices of A and of the two path neighbours of every o+a) confirms |A| = 4 for d = 2 and |A| >= 3 for d = 3, with equality.

**Example 4.** An own program confirms: the paths are closed and self-avoiding, visit all sites except the tunnels (exactly 1/9 of the sites), and have no bump and no free turn, for the four cycles of `code_A` and for own cycles with (T,L) = (6,6), (7,6), (7,9), (8,6), (10,9). In the second family the exchange through a tunnel was carried out at all 96, 384 and 512 places; it always gives two cycles.

## 4. Attacks that failed

1. Bumps near the end of the path (truncation), two bumps with a common site, a bump whose inserted site is adjacent to another inserted site: no loss of injectivity.
2. Dependence of e_i on the configuration: there is none.
3. Paths that turn at s_i and at s_{i+1} (both excluded directions different): two directions remain for d = 3.
4. Clusters with holes, and sites of G with many neighbours in C: covered by the filled set C'.
5. n-dependence of the threshold "large n" on q: there is none.
6. Shift between steps and sites in S14': correct; confirmed by complete enumeration for n = 4, d = 2.
7. Values of the weights between 0 and 1, several values, c_T small: only constants and n_0 change.

## 5. Stronger form of Corollary 2 (auditor's addition)

To be completed in the final version: at least 2^{cn} maximal paths, except with probability e^{-c n^{(d-1)/d}}, for the same laws.

## 6. Extension to all p > p_c (auditor's addition)

To be completed in the final version.

## 7. Computations (`code_audit_A/`)

| Program | What is tested | Result |
|---|---|---|
| `check_theorem1.py`, `.txt` | Lemma 3.1 for random open paths and all subsets J (d = 2, 3, 4); Lemma 3.2: excluded directions, multiplicity, count of closed sites (d = 3, 4, 5); Section 3.4 for 660 random connected sets, also with holes (d = 2, 3, 4); numerical inequalities with q_0 | all passed |
| `check_corollary2.py`, `.txt` | raising map by complete enumeration of all paths (d = 2, n = 7; d = 3, n = 5); probabilities without the factor 2^t; low maximum | all passed |
| `exact_n4.c`, `.txt` | all 2^25 configurations for d = 2, n = 4: raising map, S14' with n sites | all passed |
| `check_lemma3_example4.py`, `.txt` | Lemma 3 (all local patterns), the path of W3, Example 4 | all passed |

The program `code_A/tunnel_example.py` was run again; its output is equal to the recorded one.

## 8. Literature and novelty

arXiv, OpenAlex (works that cite the source), Crossref and web searches on 22 December 2026 found no work on the number of open self-avoiding paths of fixed length with a bound for the lower tail, and none on maximal undirected paths. Closest: Jacquet (arXiv:2310.04091, Theorem 1.4): geodesics on supercritical bond percolation clusters cross every pattern linearly often, except with exponentially small probability. It concerns bonds and "useful" laws; for the chemical distance this means p below the critical probability of oriented percolation. So it does not contain Theorem 1(a). The bound for finite clusters in (b) is standard. **Novelty: Theorem 1, Corollary 2, Lemma 3 and Example 4 are new as far as I can tell, but modest.**

## 9. Independence

I did not open `blind_hints_A.md`. `blind_statements_A.md` was named in my task; I opened it only after the verdicts above were fixed, and the statements agree with those of `constructor_A.md`.
