Curated by Paata Ivanisvili

# N054, version 2 of both texts: delta check, part R4 ([1], Section 4; [2], 3.4 to 3.6)

Started: 2026-12-30 14:01 PST. Reader: the hostile auditor of part R4 of the first text and of part S3 of the second text.

## 0. Verdicts

| part | verdict |
|---|---|
| [1], Section 4 (Theorem 3) as a whole | **FIX** (one insertion in 4.1, D1); no theorem is false |
| [1], 4.1, first lines, numbers, choice of N_n, (a), (b) | OK |
| [1], 4.1, proof of (c) (new) | **FIX D1**: a small gap; my own text F2 of the R4 report had it, too |
| [1], 4.2 to 4.6 | OK |
| [2], 3.4, first lines, (A), (B), (C), (D) | OK |
| [2], 3.4 (E), (N_e), new argument of the author | OK |
| [2], 3.4 (F) | **FIX D2**: the first sentence is right, the second one is false as worded; nothing depends on it |
| [2], 3.5, 3.6 | OK |
| [2], Theorem 5 (d), first sentence | OK, with D1 |

No alarm. md5 of the frozen files checked: [1] 5ae0c864..., [2] d909d652...

## 1. My issues of the first round

| issue | place | repaired? |
|---|---|---|
| R4 F1, F4 (k_0 o iota = k_0; independent y_i) | [1], 4.1, first lines | yes |
| R4 F2 (lines that begin in the strip) | 4.1, choice of N_n, (a), (c) | yes, but (c) needs D1 |
| R4 F3 (closed orbits) | not needed, (P) excludes them | yes; see Section 3 |
| R4 F5 (sections instead of rungs, weight 2+o(1)) | (4.2), (4.3) | yes; the length of the rung now comes from Remark (2), correct |
| R4 F6 (iterated averages; what is used of Section 1) | 4.4, Section 6 | yes |
| R4 F7 (orientation by an index) | 4.5 | yes, taken over completely; the two references to (S3) are changed to its first part and Remark (2), correct |
| S3 F1 (circles covered by discs) | [2], Lemma 13, 3.4 first lines, (A) end | yes |
| S3 F2 (recurrent orbits) | 3.4 (B) | yes, correctly understood |
| S3 F3 (three reasons) | 3.4 (D) | yes; C e instead of C e^{1/2} is consistent everywhere |
| S3 F4 (radii before phi') | Lemma 13, 3.5 | yes |
| S3 F5 (a) no other ends | 3.4 (F) | not in the final form, D2 |
| S3 F5 (b) (N_e) for the embedding of Theorem 3 | 3.6 | yes |

## 2. New problems and exact fixes

**D1 ([1], 4.1, proof of (c)).** *The gap.* It is shown that a horizontal grid line meets k_s between h^- and h^+ in a point of H, so in a point k_s(tau) = h_t(s') with t in T, |s'| < 2n. Then the text says "by (S1) ... t^- < t < t^+" and "|a| < n+2l_n". This needs |t-tau|, |s-s'| <= om_n r_n. (S1) gives only that h_t and k_s *also* meet near (s,t). The point k_s(tau) could be a second common point, with tau exceptional for k_s and s' exceptional for h_t in (S3); then t can be outside of (t^-,t^+), and |a| can be up to 3n. The exceptional tau cannot be summed over all k_s (there are about Lam_n l_n of them), but the exceptional s' can be summed over the h_t (only C n^2).
*Fix.* (i) Insert after "it a.s. meets none of them outside of H.": "*Common points are where they should be.* The expected number of the pairs of a horizontal grid line h_t, t in T, and a vertical grid line that meets it in a point h_t(s') with s' exceptional in (S3), is at most C(Lam_n r_n)(Lam_n om_n r_n) <= C n^{-5} (Remark (2), independence). If s' is not exceptional and h_t(s') = k_s(tau) with s in Sig, |tau| <= 3r_n/4, then |s-s'|, |tau-t| <= om_n r_n. (4.0) [By (S3) h_t(s') = k_{s_1}(t_1) with s_1 in Sig, |s_1-s'|, |t_1-t| <= om_n r_n. So k_{s_1}(u) = k_s(u+b) for all u, b = tau-t_1, |b| < 7r_n/4. The u with |u|, |u+b| < r_n form an interval of length > r_n/4; so by (S3) for one of them k_{s_1}(u) = h_{t_2}(s_2), k_s(u+b) = h_{t_3}(s_3) with |s_2-s_1|, |s_3-s| <= om_n r_n. As the points phi_a psi_t x, |a| <= 3n, t in T, are different, s_2 = s_3. So |s-s_1| <= 2om_n r_n, and by (S2) s = s_1, tau = t_1.]"
(ii) Replace "Then it is an orbit h_t, t in T, and by (S1) and since no other grid line ... |a| < n+2l_n." by: "Then the common point k_s(tau) is a point h_t(s') of H, and by (4.0) |s-s'|, |t-tau| <= om_n r_n; the same is true for the common points of k_s with h^{+-}. So t^--2om_n r_n < t < t^++2om_n r_n, and if the line is not h^+ or h^-, then t^- < t < t^+, since no other grid line has a label closer than 4om_n r_n to t^{+-}. Its point x_i (or iota x_i) is phi_a psi_t x with |a| <= n+|s'| < n+2l_n+1."
(iii) In "Choice of N_n" take l = 2l_n+1, and in (a) and (c) write n+2l_n+1 for n+2l_n.
(iv) In "Ladders" add: "A rung meets h^+ and h^- only once: two common points with h^+ would be at a distance <= 2om_n r_n by (4.0), and together with h^- and a rung at a larger distance on the suitable side they would form a graph with 5 vertices, 6 edges and one face, of genus 1." [Checked with a face tracing program, all 8 cases; for each case one of the two sides gives genus 1, and the ladder has rungs on both sides.]
*What depends on it:* the ladders, so all of Theorem 3 in this proof. After the fix 4.2 to 4.6 are unchanged.

**D2 ([2], 3.4 (F)).** The second sentence ("An end that is not disjoint from A_j has the end point x_j and the residue m_j ...") is false: for two atoms m, -m the half-orbits that begin close to one atom x_l form a forward end with the end point x_j, and it is not disjoint from the backward end A_l at x_l. (This was the first wording of my F5 (a); the final version of the S3 report, md5 87c7bed4..., has the text below.) *Fix.* Replace (F) by: "*(F) There are no other ends.* Let A' be an end of the item, x' its end point, m' its residue, t_0' its flux. The proof of m'_j = m_j in 1.4, applied to the loops of A', gives m' = nu({x'}). As |Re m'| = t_0'/2 pi > 0, x' is an atom of nu; so x' = x_j and m' = m_j for some j. Hence A' has the same direction and the same flux t_j as A_j. By (C) all half-orbits in M_+ that tend to x_j in this direction have together the flux t_j; so A' and A_j consist of the same half-orbits up to their beginnings." The remark after (N_e) ("no end that is disjoint from all A_j") stays correct.

**Cosmetic.** (a) [1], 4.1, bracket in "Choice of N_n": "(S) holds at x with om/8" should be "with om/(C(l+1))", because mu(phi_{(0,1)}P*) counts a line with the time that it spends in the window; N_n is chosen after n, so nothing changes. (b) [1], 2.3: "a third one in 3.10" should be "in 3.13". (c) [1], Section 6: constructor_B1_v2.md should be constructor_B1_v3.md. (d) [1], first page: compact flat surfaces of genus 0 are examples only "for all but countably many directions of the flows", since (P) now excludes closed orbits (5.4 says it correctly).

## 3. The definitions as they stand now

* *Theorem 3* has the same words, but its hypotheses have changed: (S2) is stronger (no exceptional crossings), the flux part of (S3) is weaker (only orbits that meet the k_s for a set of labels of positive measure), (P) now excludes closed orbits and is asked for almost every l. In v1 closed orbits were allowed (my F3); now a flat sphere in a direction with closed orbits is not "planar". This costs nothing for Theorems 1, 2, 4, 5: the surfaces of solutions satisfy the new conditions for all but countably many directions ([1], 3.9, 3.13, 3.14; not my part).
* Section 4 uses the last sentence of (S2) in two places: Remark (2) (flux through a set of times), and "a.s. meets none of them outside of H" in 4.1 (c). Both uses are correct. The weak form of the flux part of (S3) is used only for P*, in 4.1 (b), (c), and it is enough (with D1).
* *Definition 5:* backward ends are now written out and agree with what is proved in 3.4 (D). *(N_e):* same statement as before; the remark in brackets is correct. *(0.2):* not used in my part.

## 4. New text, what I tried to break

| place | attack | result |
|---|---|---|
| [1], 4.1 (a) | crossings at times outside of T; rho against om_n r_n (rho >= c r_n/n^2, om_n = n^{-9}); points iota x_i | holds |
| 4.1 (b) | the exceptional points on h^{+-} depend on the x_i; the y_i are independent of them; the base point of h^{+-} is x_i, so Remark (2) can be used | holds |
| 4.1 (c), P* | covering of the part of a line in P\H by countably many pieces phi_{(-1,1)}y; null set of labels; law of the y_i | holds |
| 4.1 (c), end | second common point of h_t and k_s | D1 |
| 4.5 (1) | the same attack: here the exceptional times are taken on v_n^{+-} themselves, and (S3) gives the position directly | holds |
| [2], 3.4 (B) | orbits of phi^n in the sheet + for large n: the integrals of the numbers of the changes of the sheet are 2 pi norm(Re nu_n restricted to the arcs) and converge, and the numbers are lower semicontinuous; so they converge | holds |
| [2], 3.4 (E) | one level c for infinitely many n and for both flows; convergence on M_tau (only "<= lim inf" is needed, Fatou); M_tau may have infinite measure, but A^i and phi_{-tau}A^i have finite measure; jumps at E are included, since orbits pass through E inside of Omega_i; an orbit leaves Omega_i only through circles, finitely many in bounded times; from finite differences to jumps on the open time intervals over Omega_i | holds |
| [2], 3.5 | order: radii, theta, phi'; Banach's formula; summation over j | holds |
| [2], 3.6 | (N_e) in the form of 5.1 for the new embedding; signs at the ends for eps' | holds |

*Not checked:* [1], 3.9, 3.13, 3.14 (I read them only as far as Lemma 8 is used in 3.4), [2], Sections 1, 2, 3.1 to 3.3, 4. D1 is my text and has not been read by anybody else.
