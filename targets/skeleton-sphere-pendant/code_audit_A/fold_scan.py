# Normal form: a local maximum at 0 after a rotation of the sphere.  With u_j = 1/a_j, sum u_j = 0:
#   U = log|1 + alpha z^2 + beta z^3 + ...| - (N/2) log(1+|z|^2),  0 <= alpha < N/2 (rotation about 0); alpha = N/2 is the fold set.
# For random coefficients with alpha = N/2 - eta the degree of the vertex at 0 is computed (skel.c, mode -2).
import numpy as np, subprocess, sys, collections
N, n, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); eta = float(sys.argv[4]) if len(sys.argv) > 4 else 1e-3
rng = np.random.default_rng(seed); lines = []; par = []
while len(lines) < n:
    al = N/2-(eta*10**(-rng.random()) if eta > 0 else rng.uniform(0, N/2)); s = (N/2)**.5*np.exp(rng.normal()*.6)
    c = [1, 0, al]+[s**k*np.exp(rng.normal()*.8)*np.exp(2j*np.pi*rng.random())/(1+.3*k) for k in range(3, N+1)]
    u = np.roots(c)                    # roots of z^N + 0 z^(N-1) + alpha z^(N-2) + ... = reciprocals up to sign conventions: prod (1 - u_j z)
    if np.min(np.abs(u)) < 1e-6: continue
    a = 1/u; lines.append(" ".join("%.17g %.17g" % (z.real, z.imag) for z in a)); par.append(c)
o = subprocess.run(["/tmp/aud069/skel2", str(N), str(n), "1", "-2"], input="\n".join(lines), capture_output=True, text=True).stdout.split("\n")
r = [list(map(int, l.split()[1::2])) for l in o if l.startswith("M ")]; cnt = collections.Counter((x[0], x[1]) for x in r)
print("N=%d eta<=%g: %d configurations; failures %d; min degree over all maxima %d; pairs of saddles with the same two ends in %d; loop saddles %d" % (N, eta, len(r), sum(x[0] == 0 for x in r), min(x[2] for x in r if x[0]), sum(x[3] > 0 for x in r), r[-1][4]))
print("   (number of maxima, degree of the vertex at 0): count ->", dict(sorted(cnt.items())))
k = [i for i, x in enumerate(r) if x[0] and (x[1] == 2 or x[3])]
for i in k[:4]: print("   example:", r[i], [complex(np.round(z, 4)) for z in par[i]])
