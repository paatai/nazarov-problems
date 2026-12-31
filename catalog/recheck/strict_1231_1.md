Curated by Paata Ivanisvili

# Strict re-reading of green disks, reader 1 (31 December 2026)

FINISHED. Begun 05:13 PT, finished 05:20 PT. State of the branch: commit 15d3af6b5 (05:07 PT). The other reports `strict_*.md` were not opened. Proofs are not checked again.

| Problem | Vote | Confidence | Class or part that is not covered (quotation) | Wording to change |
|---|---|---|---|---|
| N013 | **BACK TO HALF** | 60:40 | compact commutators of infinite rank: "intertwined up to a compact operator" (source); sheet, "Not settled": "If K is compact but not of finite rank, ... it is not known which K occur" | label, see below |
| N034 | **STAYS GREEN** | 87:13 | none | optional: the header should say that most points lie outside the arcs (text below) |
| N053 | **STAYS GREEN** | 85:15 | none of the class "AD-regular". Next to it: measures whose lower density is only positive almost everywhere (source: "essentially the AD-regularity"). The sheet calls this case open, but it seems to follow from the Main theorem and a lemma in the literature | the item "Measures without the lower bound" on the sheet and question 3 in the last section of the paper (text below) |
| N134 | **STAYS GREEN** | 92:8 | none (the first sentence of the quotation, conditions on two half-lines, is another problem of the collection, N130) | optional: name N130 in the first lines (text below) |

## N013: operators that almost intertwine two singular unitary operators. BACK TO HALF (60:40)

*Classes and parts that are named.*
1. "up to rank-one operator" (source, sheet; catalogue "compact (or of rank one)"): covered by the literature (Kapustin; Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytonen).
2. "almost---meaning that they are intertwined up to a compact operator" (source; the same class on the sheet and in the catalogue, P024-Q1). Finite rank: covered by Part D. Compact commutators of infinite rank: only the form of Z is known (Part A: a multiple of the overlap of two unitary operators with a compact difference).
3. "a 'singular' substitute for the wave operators" (sheet): Parts B and C for finite rank; nothing for infinite rank.

*Target of the source.* "it leads again to two-weight Hilbert transform and to the critirea of its boundedness", that is, conditions on the two spectral measures. Reached for finite rank, not for the class by which the source defines "almost". Part D, (v), proves that the tests are not sufficient there, not even for trace class; this says that the answer does not extend, not what the answer is.

*Earlier objections.* Panels 1 and 2 (tests for rank r >= 2): removed by Part D. Panel 3 on Part A, "it moves the question to such pairs; it does not say which Z occur for given spectral measures": removed for finite rank, **not for infinite rank**. The three members of 29 December say so themselves (A: "No for infinite rank"; B: "The objection is good, therefore only 60"; C: "stays true for infinite rank") and outvoted it. Rule 9 excludes this now.

*For green one can say:* the question is open-ended; Part A is an "if and only if" for all compact commutators, so "describe the bounded Z" is answered literally; the reverse audit of 22 December wrote "NOTHING MISSING in a fair reading". Therefore only 60. But the sheet itself puts infinite rank under "Not settled", and the description uses operators that are not easier than Z. In doubt: half.

*What would make it green again.* A condition for compact K of infinite rank (at least for trace class), or a theorem on the sheet that none can be expected. For the second, member A of the panel has a short argument: let b be an infinite matrix with rows and columns in l^2, and U_1, U_2 diagonal with distinct eigenvalues that tend to 1 fast enough. Then K = b(U_1-1)-(U_2-1)b is of trace class and Z = b is the only candidate, so a bounded Z exists if and only if b is bounded: a criterion would decide which infinite matrices are bounded. I went through it; it is correct. As a checked proposition on the sheet, with "Not settled" rewritten accordingly, it would make me lean to green.

*Wording for the half disk (first lines of the sheet and `our_status`):* "partial (open-ended question): for commutators of finite rank answered in the form to which the source points, by tests for the two spectral measures (rank one: literature; finite rank: here). For compact commutators of infinite rank only the form of Z is known, and the tests are not sufficient."

## N034: what is B on (1, sqrt 3)? STAYS GREEN (87:13)

*What is asked.* A remark that names one case: "[we] do not have any clear idea about what B may be between 1 and sqrt 3" (p. 4). Title and statement on the sheet name the same case: "Determine B(x) for 1 < x < sqrt 3: give a formula, or describe the extremal splittings"; "An answer would also give the constant c".

*Classes and parts.* (1) All x in (1, sqrt 3): covered by the Theorem of the sheet, (i) to (iv): on the arcs an explicit rule with exactly one extremal splitting, outside of the arcs the limit of the same recursion with the error C*16^-n. (2) The extremal splittings: covered, (ii), including the proof that there are none outside of the arcs. (3) The constant c: covered (and earlier by Eriksson). No class is left. The open points of the sheet (closed formula, proof without computer, explicit constants) are not named in the question; "give a formula, or describe ..." is an alternative, and the second part is answered.

*Target.* The source calls B known "exactly" on [0,1], where it is given by a recursion over the dyadic numbers and by continuity. The answer on (1, sqrt 3) has the same form. So the measure of the source is reached.

*Earlier objections.* No panel ever voted "partial". The reasons in the log and on the older sheet ("between the points it is open", "a rigorous description of the extremal splittings", dependence on the identity on [0,1]) are removed by the Theorem. "No formula" is still true for a closed formula, but the source has none on [0,1] either.

*What a specialist could say.* Numerically about 96% of the points lie outside of the arcs; there B(x) is only a limit, and the constant C is not explicit. This is true word for word for the source on [0,1] (all but countably many points). The proof is computer-assisted, as in the source; the label says so.

*Wording (optional).* Header of the sheet, after "The points outside the arcs have none.": add "They are most points of the interval (numerically about 96%); there $\mathbb B$ is the limit of the recursion."

## N053: an AD-regular purely unrectifiable measure with bounded singular integral for the kernel conj(z)/z^2? STAYS GREEN (85:15)

*What is asked.* A request for an example (arXiv:1307.3678, p. 2, read in its context): "it would be of interest to construct an AD-regular measure supported on an unrectifiable set for which the conclusion of Theorem 1.1 holds. We have not been able to construct such a measure (yet)." The sheet and the catalogue ask the same as a yes/no question. The answer is no.

*Classes and parts.*
1. "AD-regular", dimension 1, in the plane, the complex kernel conj(z)/z^2: covered by the Main theorem (bounded on L^2(mu) if and only if uniformly rectifiable).
2. "the conclusion of Theorem 1.1", T_mu(1) bounded off the support: covered by Corollary K, second part. The weaker condition of the sheet, T_mu bounded on L^2(mu): covered, too.
3. "supported on an unrectifiable set" (source), "purely unrectifiable" (title): both readings are covered (Corollary K).
4. The pointwise condition. Just before the question the source writes "if liminf mu(B(z,r))/r in (0,infinity) mu-a.e. (essentially the AD-regularity of mu)" and "Unfortunately the measure in Theorem 1.1 does not satisfy the AD-regularity condition". So a specialist can read "AD-regular" in this weaker sense, and for that the sheet has no theorem; it lists the case as open. I do not count it as a part of the question: the sentence that asks says "AD-regular measure", the same page uses "Ahlfors-David (AD)-regular" for Huovinen's set, title and statement of the sheet define the uniform condition. But here one can ask back; therefore only 85.

This gap can probably be closed at once by a lemma in the literature; see the remark at the end of this file. The vote does not rest on it.

*Earlier objections.* There was no panel on N053. The reverse audit of 22 December named as missing: "There is no (or: there is a) non-flat AD-regular measure that is reflectionless ... and has constant density". Removed by Theorems Y and Z. "The negative alternative is our reformulation" is harmless: a proof that there is no such measure answers a request to construct one.

*Not part of the question:* the real part of the kernel and the family k_t, higher dimensions, constants.

*Wording.* Now, under "What is not claimed": "The weaker condition that the lower density is positive almost everywhere, which the source calls 'essentially the AD-regularity', is not treated here." After a check of the remark at the end: replace this sentence, the item "Measures without the lower bound" of "What remains open", and question 3 in the last section of the paper `ad-regular-zbar-rigidity` by a corollary.

## N134: semi-one-sided uniqueness without the logarithmic factor. STAYS GREEN (92:8)

*What is asked.* A precise conjecture in the form of a remark: "The constant 97 in the exponent can be replaced by 1+eps, but this is of no value because even the logarithmic factor might have been superfluous." The sheet and the catalogue ask: is there an absolute constant C such that Theorem 2.4 holds with e^{Cab}? "More modestly": with any exponent o(ab log ab)?

*Classes and parts.*
1. All f in L^2(R), all Phi that majorize |f| on the whole line and all Psi that majorize the transform on the negative half-line, liminf for a, b to infinity, an absolute constant: covered by Theorem C, word for word the hypotheses of Theorem 2.4. No special position of the spectrum, no special majorants, no small sets are assumed.
2. The modest version o(ab log ab): contained in it.
3. "97 can be replaced by 1+eps" (stated in the source without proof): contained, too.
4. The quotation on the sheet begins with a wider question: "What happens if the condition of fast distribution decrease is one-sided?" The case in which both conditions are on half-lines is a separate entry (N130); title, restatement and catalogue entry of N134 name only the semi-one-sided case. So it is not a part of this disk.

*Earlier objections.* There was no panel. Log, 22 December: "Status stays partial: the problem asks for an absolute constant, or for an exponent o(ab log ab), for all f": removed by Theorem C. Reverse audit 2: missing is "the lemma |h^(N)| <= C^n rho^theta for heads with several terms in each of many scales, |F| close to 1": removed by Theorem A, consequence (i), for all positions of the low coefficients.

*Not part of the question:* the best constant (the two proofs give constants of the size 10^34 and 10^25; every admissible one is at least pi^2), the lemma for sets of measure 1/2, the sharp conjecture on the cost.

*Wording (optional).* First lines of the sheet, last sentence: add "The first question in the quotation, with both conditions on half-lines, is problem N130 and is not settled by this."

## Remark on N053, not a part of the vote: the open item on the lower density seems to follow from a known lemma

(Own remark, checked by nobody.) Sheet and paper ask whether a positive lower density at almost every point is sufficient instead of AD-regularity. Nazarov, Tolsa and Volberg, "The Riesz transform, rectifiability, and removability for Lipschitz harmonic functions" (arXiv:1212.5431), Main Lemma 2.1, after Pajot: let mu be finite with compact support and mu(B(x,r)) <= Cr, let its lower density be positive mu-a.e., and let the Riesz transform be bounded on L^2(mu). Then mu <= sum_k mu_k with AD-regular measures mu_k, and the Riesz transform is bounded on every L^2(mu_k).

I read the proof. It adds a line and small segments to pieces of mu. Of the kernel it uses only the bounds for size and smoothness, the oddness, and the boundedness for length on lines and segments (their Proposition 3.1 on sums of two measures is stated there to hold for general Calderon-Zygmund operators). K = conj(z)/z^2 has all this: the regularized kernel is conj(z)^3/max(|z|,eps)^4, and on a line K(t e^{ia}) = e^{-3ia}/t, a multiple of the kernel of the Hilbert transform. So the lemma should hold for T_K. The Main theorem, which allows unbounded supports, then applies to every mu_k, and one gets:

*If mu is finite with compact support, mu(B(z,r)) <= Cr, the lower density is positive mu-a.e., and T_K is bounded on L^2(mu), then mu is carried by countably many rectifiable curves. In particular supp mu is not purely unrectifiable (if mu is not 0).*

Then the answer to N053 is no also when "AD-regular" is read as in the parenthesis of the source, in full analogy to Huovinen's theorem on principal values; and the example of the source shows that the condition on the lower density cannot be dropped. The project uses the same lemma for Riesz transforms on the sheet N050 (there [NToV14b]). An author of the lemma who reads the sheet or the paper will see this at once, so the question should not stay there as open.
