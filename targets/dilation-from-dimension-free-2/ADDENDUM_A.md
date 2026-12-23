Curated by Paata Ivanisvili

# Addendum to constructor_A.md (N104): further ideas, not part of the audited version

The audited files `constructor_A.md` (md5 e7ab5448...) and `blind_statements_A.md` (md5 2ab261a4...) are unchanged. **Nothing in this file has been checked by a second reader.** Notation as there; (FG) is the localization theorem of Fradelizi and Guédon.

## 0. Withdrawn wording
The headings "WITH (E): YES" in `MAIN_READY.txt` and "B. With (E): yes" in `constructor_A.md`, and the phrase "one property decides", say too much (audit, Sections 2.3 and 2.5, fix 3). Correct: for n = 1 there is a derivation, but (1.3) is elementary there; for n >= 2 an operation with (E) that satisfies (1.1) for intervals is contained in A -> A_delta, so that (1.3) holds by the known theorem. This is not a derivation. The result is partial. The two files were not edited, because the checks refer to them.

## 1. Proposition 6 for n >= 2: what was found

**No direct derivation.** Tried without success: liftings (K x simplex, K x [0,1]^m, cones over K), extensions of K beyond core points in R^n and in R^(n+m), tensor powers K^m.
- *Liftings alone* give the dimension-free inequality for the marginal measure and nothing else (audit, fix 2; Theorem 1).
- *The argument for n = 1 cannot carry over* (Remark 6.2 of the paper). It would prove |K\A| <= delta|K\A_delta|, and this is false for every n >= 2: K a cone of height 1, A the part of height < delta u+1-delta; then the core contains the part of height <= u, and 1-(delta u+1-delta)^n > delta(1-u^n). So in any construction with |K^R| -> infinity the complement of the core has to grow.
- *Tensor powers.* In dimension nm the ratio |C^m|^{1/(nm)} = |C|^{1/n} is the same as for K, so that even a non-sharp inequality would become sharp as m -> infinity, if there were a set in K^m of volume about |A|^m whose core contains C^m. The set A^m is not such a set: on a segment the coordinates leave A at different times. We found no substitute.

**With localization: a complete derivation.** The following proposition gives (1.3) for all n from (1.1) for intervals, the formal properties, (E) and (FG); the inequality (1.3) is not quoted. *It is the known proof (the one-dimensional step is close to Fradelizi 2009, Section 4) with Proposition 3 in front, so it is not an answer to the question.*

> **Proposition A.** Let A -> A^flat be an operation as in Corollary 5. If K in R^n is bounded and |A^flat| > 0, then |A|^{1/n} >= delta |A^flat|^{1/n} + (1-delta)|K|^{1/n}.

**Lemma B.** Let $n\ge1$, $I=(a,b)$ bounded, $\ell:I\to(0,\infty)$ affine, $\mu(E)=\int_E\ell^{n-1}dr$. Let $F\subset I$ be nonempty and closed in $I$, $B\subset I$ Borel, and $|B\cap[x,y]|\le\delta|x-y|$ for all $x\in F$, $y\in I$. Then $\mu(I\setminus B)^{1/n}\ge\delta\mu(F)^{1/n}+(1-\delta)\mu(I)^{1/n}$.

*Proof.* By symmetry let $\ell$ be nondecreasing. Let $c=\sup F$, $m=\delta c+(1-\delta)b$, $\Gamma(x)=\mu((a,x))$. No point of $F$ is a density point of $B$, so $\mu(B\cap F)=0$. Let $J=(d,e)$ be a component of $(a,c)\setminus F$. Then $e\in F$ (for $e=c$ we have $c<b$, because $F$ accumulates at $c$ if $c=b$). So $|B\cap(r,e)|\le\delta(e-r)$ for $r\in J$, and integration by parts gives $\mu(B\cap J)=\ell(d)^{n-1}|B\cap J|+\int_J|B\cap(r,e)|\,d(\ell^{n-1})(r)\le\delta\mu(J)$. With $v=\mu((a,c)\setminus F)$ we get $\mu(B\cap(a,c))\le\delta v$ and $\mu(F)=\Gamma(c)-v$. If $c<b$, then $|B\cap(c,b)|\le\delta(b-c)=b-m$, hence $\mu(B\cap(c,b))\le\mu((m,b))$. So $\mu(I\setminus B)\ge\Gamma(m)-\delta v$, and it suffices that
$$(\Gamma(m)-\delta v)^{1/n}\ge\delta(\Gamma(c)-v)^{1/n}+(1-\delta)\Gamma(b)^{1/n}\qquad(0\le v\le\Gamma(c)).$$
For $v=0$ this is the concavity of $\Gamma^{1/n}$ on $[a,b]$: clear if $\ell$ is constant; otherwise $\Gamma=(\ell^n-\ell(a)^n)/(n\ell')$, and the derivative of $(\ell^n-\ell(a)^n)^{1/n}$ with respect to $\ell$ is $(1-(\ell(a)/\ell)^n)^{1/n-1}$, which is nonincreasing. For $v>0$: since $m\ge c$, $\Gamma(m)-\delta v\ge\Gamma(c)-v$, so the difference of the two sides has the derivative $\frac\delta n\bigl((\Gamma(c)-v)^{1/n-1}-(\Gamma(m)-\delta v)^{1/n-1}\bigr)\ge0$ in $v$. ∎

*Proof of Proposition A.* By the first half of the proof of Corollary 5, $A^\flat\subset A_\delta$. For $n=1$ apply Lemma B with $\ell=1$, $F$ the closure of $A^\flat$ and $B=K\setminus A$. Let $n\ge2$ and suppose that the inequality fails. By regularity there are a compact convex $K_0\subset K$ with interior points, a compact $D\subset A^\flat\cap K_0$ and a relatively open $G\subset K_0$, $A\cap K_0\subset G$, such that the normalized volume $\mu$ on $K_0$ satisfies $w=\mu(D)>0$ and $\mu(G)^{1/n}<\delta w^{1/n}+1-\delta$. The measure $\mu$ is $\frac1n$-concave. (FG) for $s=\frac1n\le\frac12$, $f=\mathbf 1_D-w$ and $\Phi(\lambda)=-\lambda(G)$ gives a measure $\lambda$ with $\lambda(G)\le\mu(G)<1$ that is a point mass at a point of $D\subset G$, which is impossible, or has a density $\ell^{n-1}$ on a segment $[p,q]\subset K_0$, $\ell\ge0$ affine, with $\lambda(D)=w$. Lemma B on $(p,q)$ with $F=D\cap(p,q)$ and $B=(p,q)\setminus G$ gives $\mu(G)^{1/n}\ge\lambda(G)^{1/n}\ge\delta w^{1/n}+1-\delta$, a contradiction. ∎

## 2. Theorem 2, item 6: an exact test (n = 1)

Reason: at 05:37 PT the hostile auditor suspended his verdict on this item, because a numerical test had given mu(A)/mu(A^#)^delta = 0.985 < 1.
The proof of item 6 uses (6.1) only for normalized restrictions of mu itself. The substitution u = F(x) (distribution function of mu) turns mu into Lebesgue measure on (0,1) and these restrictions into uniform measures. For B a finite union of intervals the condition is then decided by its values at the finitely many end points of B, because the right side of (6.1) has derivative in [0,1) with respect to the length and is monotone in the core side. Result (`code_addendum_A/`): 3000 random sets, smallest quotient 1.0000036; a search that minimizes the quotient ends at 1.000000000; the equality case B = (u^delta,1), D = (0,u) gives 1.000000. If x, y, z are restricted to a grid, then only finitely many instances of (6.1) are tested, the computed A^# is too large, and the quotient falls below 1: 0.971 for step 1/100, 0.998 for step 1/200, never below 1 for steps 1/800 and 1/3200 (60 random sets each). The auditor's program was not opened.

## 3. A shorter proof of Proposition 4

Let T have the law Beta(delta,1-delta) and Y = 1/(T/u+1-T). Lemma 1 with 1/a, 1/b says E[1/(T/a+(1-T)/b)] = a^delta b^(1-delta). So E Y = u^delta. By Lemma 2 the function rho -> 1/F(1/rho), the perspective of x/F(x), is convex; hence 1/F(Y) <= T/F(u)+(1-T)/F(1), and E F(Y) >= F(u)^delta F(1)^(1-delta). With alpha(r) = P(Y>r) this is Proposition 4. (That P(Y>r) = P(T < u(1-r)/(r(1-u))) is the density of Proposition 4 was found by the hostile auditor.) This proof is used in the paper.

## 4. Which operations satisfy which inequality

(a) A^# is the largest operation with the properties 3-5 and "if x in A^flat and [x,z) in A, then [x,z) in A^flat" that satisfies (LC) for n = 1 (Remark 5.1 of the paper). (b) An operation with 4 and 5 that satisfies |K\A| <= delta|K\A^flat| for all intervals, whenever A^flat is not empty, is contained in A -> A_delta (Remark 6.5 of the paper).

## 5. Relations between different values of delta

Constructor_A leaves open whether relations such as (I): A_{d1} ∩ A'_{d2} ⊂ (A∩A')_{d1+d2}, d1+d2 < 1, can replace (E). *For delta >= 1/2 they cannot, if they are used as formal properties only.* For delta >= 1/2 let A^flat be A^# for this delta; for delta < 1/2 let A^flat = K if A = K, and A^flat = empty otherwise. This family has the properties 2-6 for every delta, it increases with delta, and it satisfies (I): two nontrivial cores occur only for d1, d2 >= 1/2, and then d1+d2 >= 1. But (1.3) fails for every delta >= 1/2 by Theorem 2, item 7. The example is artificial, because the cores for small delta are trivial. For delta < 1/2, and for families that contain the cores A_delta for small delta, the question is open.

Written 22 December 2026, 05:54 PT.
