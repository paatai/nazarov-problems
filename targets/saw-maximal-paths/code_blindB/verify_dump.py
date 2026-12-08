"""Independent (pure Python) verification of a dumped (L1)-counterexample: omega, pi, k from JSON."""
import json
import sys
from recount_B5 import saws

D = json.load(open(sys.argv[1]))
n, R, k = D["n"], D["R"], D["k"]
pi = tuple(tuple(v) for v in D["pi"])
om = {tuple(v): w for v, w in D["omega"]}
y = pi[k]
ys = (pi[k - 1][0] + pi[k + 1][0] - y[0], pi[k - 1][1] + pi[k + 1][1] - y[1])
B = {(y[0] + a, y[1] + b) for a in range(-R, R + 1) for b in range(-R, R + 1)}
piset = set(pi)
strand = [j for j, v in enumerate(pi) if v in B]
om2 = {v: w for v, w in om.items() if v not in B}
for z in B:
    om2[z] = 1.0 if (z in piset and z != y) else 0.0
h1 = sum(1 - om.get(pi[j], 0.0) for j in strand if j < k)
h2 = sum(1 - om.get(pi[j], 0.0) for j in strand if j > k)
print("pi =", pi)
print("y =", y, " y* =", ys, " y* in pi:", ys in piset, " omega_y =", om.get(y, 0.0), " omega_y* =", om.get(ys, 0.0))
print("strand indices:", strand, " contiguous:", strand == list(range(strand[0], strand[-1] + 1)), " R<k<n-R:", R < k < n - R)
print("deficit before y:", h1, " after y:", h2)
L = list(saws(n))
W = lambda w, o: sum(o.get(v, 0.0) for v in w)
M1 = max(W(w, om) for w in L)
M2 = max(W(w, om2) for w in L)
best = [w for w in L if W(w, om2) == M2]
print("M_n(omega) =", M1, " W_pi =", W(pi, om), " M_n(omega') =", M2, " W'_pi =", W(pi, om2))
s = best[0]
print("an omega'-maximal walk:", s, " omega-weight", W(s, om), " contains y:", y in s)
