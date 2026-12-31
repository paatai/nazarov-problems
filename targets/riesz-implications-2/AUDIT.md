Curated by Paata Ivanisvili

# AUDIT: target riesz-implications-2 (problem N058, all pairs 0 < s < d)

State: 2026-12-29 23:37 PT. **Two hostile audits: VALID WITH FIXES (all fixes carried out). Two blind reconstructions, both at level 1: Theorems 1, 2 and Corollary 3 PROVED. So the target has passed both checks. Status panel of 29 December 2026: 3 of 3 for "solved in the sense of the source"** (superseded: N058 is partial again since 31 December 2026, see the last line of this file)**.**

## What was claimed
Audited file: `constructor_A.md`, md5 f3926023b2bca9d035a0153f7f3658e1. Notation: A_nu(x,t) is the supremum of the averages of nu over B(x,t) against normalized C^N functions with radial cancellation about x.
1. Theorem 1: int int A_nu^2 dt/t dnu <= C (int S_nu^2 dnu + Lambda^2 nu(R^d)) for all 0 < s < d, N >= 4, every finite nu with growth Lambda.
2. Theorem 2: int |T_{K,delta} nu|^2 dnu <= C (int S_nu^2 dnu + Lambda^2 nu(R^d)) for all odd kernels K of order s.
3. Corollary 3: (iii) => (i) for all pairs, hence (iii) => (ii), and (ii) => (iii) => (i), without the energies (iv).

## Table of the checks
| Statement | Hostile audit 1 | Hostile audit 2 | Blind reconstruction 1 | Blind reconstruction 2 |
|---|---|---|---|---|
| Theorem 1, s not an integer | VALID | VALID | PROVED (level 1, own proof) | PROVED (level 1, own proof) |
| Theorem 1, s an integer | VALID WITH FIXES (support of psi_l for s >= 5; order in 6.7) | VALID WITH FIX F1 (the same support) | PROVED (level 1, own proof, N >= 2) | PROVED (level 1, own proof, N >= 2) |
| Section 2: positivity of (s,d) enters `square-function-sio-direct/constructor_A3.md`, Sections 3, 4, 5(a), only through its Lemma 2 | confirmed | confirmed | confirmed, step by step | used as recorded in erratum G3, not checked again |
| Theorem 2, s > 1 | VALID | VALID | PROVED from Theorem 1 and the audited texts | PROVED from Theorem 1 and the audited texts |
| Theorem 2, s <= 1 | VALID by the audited text (Theorem 2 there), proof for s < 1 also for d = 1 | WITH FIX F2 (new proof by the reduction to s+1, d = 1 included) | PROVED by the audited text | PROVED by the audited text |
| Corollary 3 | VALID (T1 theorem quoted) | VALID (T1 theorem quoted) | PROVED (T1 theorem quoted) | PROVED (T1 theorem quoted) |
| Condition (iv) used? | no | no | no | no |

Files: `audit_hostile_1.md` (n058_audit_hostile_1.md) md5 d31a80eb238f88612d3a5c4dc434a652; `audit_hostile_2.md` (n058_audit_hostile_2.md) md5 95c7dec1027dc7a728a54d48cc70e6e6; `blind_reconstruction_1.md` (n058_blind_reconstruction_1.md) md5 8207a2534161a77c8dfb6bb91eff64a3; `blind_reconstruction_2.md` (n058_blind_reconstruction_2.md) md5 beacfaf69e5c2c6cdcd522b9d3c072f6 (final version, 29 December, 23:37 PT; until 31 December 2026 the state before the last saving was here, md5 42e6563d7378c065c4f5a289804d8074: same verdicts; one sentence on what should fail outside of the hypotheses is now marked as expected, not proved, and the dependence of δ is written out).
All four readers worked independently; the blind readers saw only the statements, the sheet and the older audited texts for s <= 1 and for positive pairs.

## The proofs of Theorem 1
The constructor and blind reader 1: both are proofs by contradiction with weak limits of measures; both normalize the deviation from the limit plane by A_nu itself; **neither uses condition (iv)**, beta-numbers or a corona decomposition. The integrator has read both completely and found no error.
| Step | Constructor | Blind reader 1 |
|---|---|---|
| Frame | The integrated inequality is assumed to fail. Point and scale are chosen at random with the weight A_nu^2 (Skorokhod's theorem, then one deterministic sequence). | A **local inequality** A_nu(x,t)^2 <= eps M[A_nu^2](x,t) + C_eps M[abs(R nu)^2](x,t) for EVERY locally finite measure, M = weighted average over all scales and balls. It is integrated, and the first term is absorbed. |
| Bounds at all scales | covering argument for the law; constants independent of the scale | built into M; M is bounded on L^1(dnu dt/t) with an absolute constant |
| The limit is a plane | exact growth rho^k at infinity (k = dim span supp nu); tangent dimension and lower density at small scales; J_rho(y) = G rho^s | k <= s by an infimum argument for the growth exponent; k >= s by the density on the span; T_y = V outside a set of sigma-finite H^{s-1}; constant density; no holes in the support |
| Heights over the plane | from A_nu, by k_0 - k_y = y.grad psi, in L^2 | rotation to a plane through s good points; second moments from R_tau |
| No loss of a derivative | Lemma 8: small bumps are moved to scale 1 along the rays from typical points; absorption | Lemma 3: two centres 0 and y; gain r^{N-1}; no doubling needed |
| Linear equations | testing with vector fields; mean value property, harmonic functions | Fourier transform of tempered distributions, polynomials |
| Result | with the term Lambda^2 nu(R^d) | **the term Lambda^2 nu(R^d) can be omitted** for finite nu with some growth bound |

**Blind reader 2** also proves a local inequality for every locally finite measure. The averages of abs(R nu)^2 occur in it only at scales and places comparable to (x,t); the small term contains A_nu^2 with power weights min(a,1/a)^{2 kappa}, a = tau/t, kappa <= 1/8. He normalizes A_nu(0,1) = 1 and distinguishes two cases. Bounded density: the limit has R_tau = 0 on its support and an almost constant density, hence is a plane (kernels of Gaussian type, tangent directions, analyticity). Unbounded density: the measures divided by their density are almost flat, and one linearizes: tangential part constant, normal part harmonic with growth below quadratic, hence affine. No derivative is lost by a decomposition into the scales between 1/density and 1, with good and bad cubes (his Lemma 4). (iv) is not used; planes occur as limits and as approximating planes at one scale. The integrator has read this proof once; it was not needed for the decision.

*Consequence for the paper.* The frame of reader 1 is shorter (no probability theory) and gives more; the analysis near the plane is taken from the constructor, because it has been audited twice. So the paper proves the local inequality (as a theorem of its own) and Theorem 1 without the last term. The weights in M are changed to (1+|i|)^{-3}; then the integration needs no smoothing of nu.

## Fixes and where they were carried out
| Fix | Content | Sheet | Paper |
|---|---|---|---|
| A1 Issue 2 = A2 F1 | support of psi_l: cube, radius 2^{i+e} with 2^e >= sqrt(s) | not needed (outline) | proof of Lemma 6.1 |
| A1 Issue 1 | how close Theorem 1 is to (iv); Lemma A of the audit | "What is used, and how close (E) is to the energies" | Section 1.3, Proposition 1.5, proof in Section 10 |
| A1 Issue 3, A2 F2 | s <= 1: the quoted inequality (A) goes through the density of the Wolff energy or the curvature. Replaced by the reduction to nu x dv in R^{d+1}, dimension s+1 (complete proof in audit 2); so only the averages A_nu stand between S_nu and T_K for all s, and d = 1 is covered | "Proof of (G)" | Section 9.1 (Lemma 9.1) |
| A1 Issue 4 | order of the reductions in 6.7 | - | Lemma 6.4, Step 1 |
| A1 Issue 5 | credit to Mattila-Preiss and to the source, Lemmas 4.2-4.4 | "Credits and novelty, Theorem 5" | Sections 1.5 and 4 |
| A1 Issue 6 | reference to the inequality (A), d >= 2 | superseded by F2 | superseded |
| A1 Issue 7 | simplification: Step 4 of Proposition 6 deleted | used | Proposition 5.1 |
| A1 Issue 8, A2 c1-c3 | "for large j", j(eps) independent of q, 0 in supp nu_j, limits along sequences | - | Sections 5, 6.1, Lemma 6.2 |
| A2 F3 | sheet text for s <= 1 and for s not an integer | done | - |

## Differences between the audited text and the paper (`paper/square-function-sio-averages`)
1. *Frame of the proof.* The paper proves the local inequality of blind reader 1 (Theorem 1.4, with weights (1+|i|)^{-3}) and derives Theorem 1.1 from it, without the term Lambda^2 nu(R^d). The random zooms of the constructor are mentioned in Remark 3.2 only. The analysis of the limit (Sections 4, 5) and near the plane (Section 6) is the constructor's; the only change in Section 6 is a factor 2^i in the bound (6.2), which is harmless because h is compared with linear maps by a bound 2^{3i/2} instead of 2^i. Lemma 2.2 (covering) has the constant 1, as in the blind reconstruction.
2. Theorem 2 is split: the paper bounds int |T_{K,delta} nu|^2 by int int A_nu^2 dt/t dnu + Lambda^2 nu(R^d) (Theorem 1.2). The auxiliary function eta of 3.1(c) is phi itself.
3. The algebra for s > 1 is not taken from `constructor_A2.md`, `constructor_A3.md`, but from Sections 8 and 9 of the final paper `paper/square-function-riesz-all-odd-kernels` (two paper audits; the shorter identity comes from the earlier blind reconstruction). Changes: the averages over shells are bounded by A_nu (Lemma 7.1), for all pairs and all scales; the cut-off of the scales at delta appears only in the last step.
4. s <= 1: Section 9.1, from audit 2, F2.
5. Section 10 (comparison with the energies): Lemma A of audit 1, rewritten.

## Passages with fewer checks than the rest
* **Section 3 of the paper (Theorem 1.4 => Theorem 1.1, the sequence, Lemma 3.1) and the factor 2^i in (6.2), (6.6):** written by the integrator from the two proofs. The statements are proved in the blind reconstruction (with weights (1+|i|)^{-2} and a smoothing argument); this combination has one reader so far.
* **Section 9.1 of the paper (reduction of s <= 1 to s+1; fix F2 of audit 2):** written by the author of audit 2, who is also the integrator. Afterwards all three members of the status panel checked it (A line by line; B derived it again; C line by line, with a small numerical test): correct.
* **Proposition 1.5 (comparison with the energies):** author of audit 1 and the integrator; two readers. It is not used in the proofs of the theorems. For s not an integer the statement is close to a theorem of Chousionis, Prat and Tolsa.

## Paper audits
Two independent paper audits of version 2.1 of `paper/square-function-sio-averages`, 29 and 30 December 2026: both ACCEPT WITH FIXES, no fatal and no major problem. Both readers read every proof line by line and derived the key steps again, also the passages of the last section: Section 3 of the paper, the factor 2^i in (6.2) and (6.6), Section 9.1, Proposition 1.5. All of them are correct. Version 2.2 has all fixes: `paper/square-function-sio-averages/STATUS.md`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`.

## Status panel (29 December 2026)
Members A, B, C (`panel_A_N058.md`, `panel_B_N058.md`, `panel_C_N058.md`): GREEN, each about 70:30. Reasons: the only condition of the source, "without going through (iv)", is met for all pairs; "without compactness" and "direct" are words of our sheet; for integers s the deep step (iv) => (i) of Girela-Sarrion is avoided. Main objection: for s not an integer the intermediate quantity is comparable to the Wolff energy, by an argument at one scale. Three votes of 22 December, before Theorem 5, had been "partial"; the gap that they named (the range of the pairs) is closed.
| Condition for the text | Where |
|---|---|
| status line: comparison with the energies, compactness, all kernels in (ii) (A 1, B 1, C 1) | page 1 |
| (G) for s <= 1: checked by further readers (A 2, C 3) | page 11 |
| reply to the objection (B 2, B 3, C 2) | page 12, "In which sense the question is answered" |
| item (b) of "What remains open" stays (A 3) | page 13 |
| the vote and the main objection in one sentence | page 12 |

Member C, remark 4: nu x dv with Theorem 3 for (s+1, d+1) gives (A) and (B) for 0 < s <= 1 without compactness, curvature or L^{-2s}. Checked by the integrator (the marginal of the Riesz kernel, the boundary terms, the profile from Abel's equation); on the sheet, page 11, as a remark with two readers.

## Credits added
Mattila-Preiss 1995 and [JNT18, Lemmas 4.2-4.4] (growth lemma); [JNT18, Theorem 3.1] (statement of Theorem 1 for s not an integer); [JNT18, Section 11] (cylindrical blow-up); Chousionis-Prat-Tolsa 2016 (differences of densities and the Wolff energy); G. David (growth from boundedness).

## Known and new
Known: the equivalence of (i)-(iv); Theorem 1 for s not an integer; both implications for the pairs in the two earlier papers, there even without compactness and with the Riesz transform alone. New as far as we can tell: Theorem 1 for integers s (for s > 1, the pairs of `square-function-riesz-all-odd-kernels` and large N it also follows from Lemma 7.2 and the proof of Theorem 1.5 of that paper) and its proof for all s; Theorem 1.2 of the paper; (iii) => (i) without (iv) for the pairs s > 14, d-s > 14, d >= 59 that were open.

## What it does not give
No explicit constants (compactness). No statement on the Riesz transform alone: (ii) => (i) uses all kernels of the random-sign argument. For s not an integer the intermediate quantity is comparable to the Wolff energy.

## Literature (29 December 2026, PT)
Constructor: keyword searches of arXiv, about 10 PM. Audit 1: two web searches. Audit 2: arXiv searches and two web searches, 10:35 PM. No proof of (iii) => (ii) or (ii) => (i) without (iv) for the open pairs was found. Looked up: the source (Sections 1.4, 2.7, 3, 4), [CPT16, Theorem 1.1].

**Note, 31 December 2026, 05:33 PT: N058 is partial again** (from 29 December, 23:31 PT, to 31 December: solved in the sense of the source). Three new readers applied the stricter rule of 30 December: two for "partial" (`catalog/recheck/strict_1231_7.md`, `strict_1231_9.md`; 60:40 and 65:35), one for "solved" (`catalog/recheck/strict_1231_2.md`; 65:35). For s not an integer, s > 15, d-s > 15, d >= 63, there is only Theorem 1 of this target; its quantity is comparable to the Wolff energy, that is, to (iv), and it is bounded by the method of the source. The main objection of the panel was outvoted, not removed by a theorem. No theorem and no verdict of this file changed. Open: for these s a direct proof of the control of the averages with cancellation (Step 1 of Theorem 3 on the sheet); the positivity of the pair (s,d) would be enough.
