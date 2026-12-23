Curated by Paata Ivanisvili

# Statements only (target `large-spaces-2`, problems N139, N141, N142): large spaces and the coefficient problem

Prove or refute each claim from this file alone. No proof is given here.

## Setting
- (Omega, m) is a probability space, ||.||_2 the norm of L^2(m) (complex-valued functions), (f, psi) = int f psi dm (no conjugation).
- A **Bessel system** is a finite or countable family (psi_j) in L^2(m) with ||sum c_j psi_j||_2 <= (sum |c_j|^2)^{1/2} for all finitely supported complex (c_j). Hence sum_j |(f,psi_j)|^2 <= ||f||_2^2 for all f in L^2(m).
  (For real psi_j it is enough to require this for real c_j.)
- X is a Banach space, X in L^2(m) as a linear subspace, with ||f||_2 <= ||f||_X.
- X is **C-large** for (psi_j) if for all a_j >= 0 with sum a_j^2 <= 1 there is F in X with ||F||_X <= C and |(F,psi_j)| >= a_j for all j. X is **large** if it is C-large for some C < oo.
  (If for every such (a_j) there is some F in X with |(F,psi_j)| >= a_j for all j, then X is C-large for some C; this is known, F. Nazarov 1997, and may be used.)
- X is **finitely C-large** for (psi_j) if every finite subsystem has the C-large property (same C).
- X satisfies **(D)** with constant c > 0 for (psi_j) if for every finitely supported (b_j), b_j >= 0, sum b_j^2 = 1, there is f in X with ||f||_X <= 1 and sum_j b_j |(f,psi_j)| >= c.
  ((D) is the obvious necessary condition: C-large implies (D) with c = 1/C.)
- T is the unit circle with normalized Lebesgue measure, f^(k) the Fourier coefficients. A **homogeneous Banach space on T** is a Banach space X in L^2(T), ||f||_2 <= ||f||_X, that is invariant under rotations, with rotations acting as isometries
  of X, and z -> f(z .) continuous from T to X for every f in X. Examples: C(T), the disc algebra, U(T).
- U(T): functions f for which sum_{k=n}^m f^(k) z^k converges uniformly as n -> -oo, m -> +oo; ||f||_U = sup_{n <= m} || sum_{k=n}^m f^(k) z^k ||_oo.
- For a complex Banach space Y and k > 0: Y is **2-uniformly PL-convex with constant k** if (1/2pi) int_0^{2pi} ||z + e^{it} h||^2 dt >= ||z||^2 + k ||h||^2 for all z, h in Y.

## Claims

**Theorem 1.** Let Y be a complex Banach space, 2-uniformly PL-convex with constant k > 0. Let (x_j) be a finite or countable family in Y with ||sum c_j x_j|| <= M (sum |c_j|^2)^{1/2} for all finitely supported complex (c_j), and
||x_j|| >= beta > 0 for all j. Then for all a_j >= 0 with sum a_j^2 <= 1 there is a functional y* in Y*, ||y*|| <= 1, with |y*(x_j)| >= (k beta^2/(2M)) a_j for all j.

**Theorem 1' (real scalars).** Let Y be a real Banach space with ||(x+y)/2||^2 + s ||(x-y)/2||^2 <= (||x||^2+||y||^2)/2 for all x, y in Y (s > 0). Under the same hypotheses with real c_j there is y* in Y* with ||y*|| <= 1 and |y*(x_j)| >= (s beta^2/M) a_j for all j.

**Corollary 1 (for spaces X).** Let (psi_j) be a Bessel system, and let X be isomorphic, with constants 1/C_0 and C_0, to a dual space Y* as follows: x_j in Y, J: X -> Y* is a linear bijection with (f,psi_j) = (Jf)(x_j), ||f||_X/C_0 <= ||Jf|| <= C_0 ||f||_X, and Y is as in Theorem 1.
Then (D) for (psi_j) with constant c implies that X is C-large with C depending only on C_0, c, k.

**Theorem 2 (hereditary (D)).** Let (psi_j) be a Bessel system. For a set J of indices let X_J = { f in X : (f,psi_j) = 0 for all j not in J }. Suppose there is c > 0 such that for every J and every (b_j) with b_j >= 0, b_j = 0 for j not in J,
sum b_j^2 = 1, there is f in X_J with ||f||_X <= 1 and sum b_j |(f,psi_j)| >= c. Then X is C-large with C = 32 c^{-3}.

**Theorem 3 (almost largeness).** There is an absolute constant C_1 such that: if (psi_j) is a Bessel system, X satisfies (D) with constant c, a_j > 0, sum a_j^2 = 1, 0 < s < 1, and the system is finite, then there is F in X with
||F||_X <= C_1 c^{-3} s^{-2} log(2/s) and |(F,psi_j)| >= a_j for all j outside a set S with sum_{j in S} a_j^2 <= s. For countable systems the same holds (with another absolute constant).

**Theorem 4 (characters).** Let X be a homogeneous Banach space on T, L a set of integers, and suppose X is finitely C-large for the system (z^{-n})_{n in L}, for which (f, z^{-n}) = f^(n). Then X is C'-large for this system for every C' > C.

**Theorem 5 (from finite systems to infinite systems).** Let X be a homogeneous Banach space on T and beta in (0,1]. Suppose there is C such that for every finite Bessel system (psi_j) in L^2(T) with int |psi_j| dm >= beta/2 for all j, X is C-large for it.
Then X is large for every countable Bessel system (psi_j) with int |psi_j| dm >= beta for all j. In particular: if, for every beta in (0,1], U(T) is C(beta)-large for all finite Bessel systems with int |psi_j| dm >= beta, then U(T) is large for every
countable Bessel system with inf_j int |psi_j| dm > 0. (The same is true if "Bessel system" is replaced by "Bessel system of real-valued functions" in hypothesis and conclusion.)

**Theorem 6 (the same for (D)).** Let X be a homogeneous Banach space on T. Suppose that for every c > 0 there is C(c) such that for every finite Bessel system in L^2(T) for which X satisfies (D) with constant c, X is C(c)-large.
Then X is large for every countable Bessel system for which it satisfies (D).

**Theorem 7 (converse of Theorem 5 for U(T)).** If U(T) is large for every countable Bessel system of real-valued functions with inf_j int |psi_j| dm > 0, then for every beta in (0,1] there is C(beta) such that U(T) is C(beta)-large for all
finite Bessel systems of real-valued functions with int |psi_j| dm >= beta. (So the question N139, asked for all beta, is equivalent to its version for finite systems with a bound depending only on beta.)

## Published results that may be used as black boxes
- F. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272-287 (the bound with a uniform constant for large spaces; definitions).
- The minimax theorem (von Neumann, Ky Fan, Sion); the Paley-Zygmund inequality; Banach-Alaoglu; Cohen's factorization theorem (P. J. Cohen, Duke Math. J. 26 (1959), 199-205) or Kolmogorov's theorem on L^1 functions with slowly decaying
  convex Fourier coefficients (Zygmund, *Trigonometric Series*, Ch. V, Thm 1.5); Fejer and de la Vallee-Poussin kernels; Fejer's lemma (int u(M t) v(t) dt -> int u int v as M -> oo, normalized integrals).
- Facts on PL-convexity (needed only for examples, not for the theorems): W. J. Davis, D. J. H. Garling, N. Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110-150 (L^1 is 2-uniformly PL-convex).

## What is NOT claimed
- Not claimed: that (D) implies "large" for every Banach space X (this is the open question, N141); that U(T) is large for the systems of Theorem 5 (open, N139); that finitely C-large implies large for a single given system in a general space X (open, N142).
- Theorem 5 needs the hypothesis for all finite systems with the bound beta/2, not only for the finite subsystems of the given system.
- No constant is claimed to be good.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Numerics are evidence only.
