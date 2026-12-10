"""Instantiate the uniform orbit certificate (written with the variables of N = 5) for N lines: rewrite every representative
monomial by variable names in the variable list of N lines.  Usage: python3 uniform_instance.py CERT_UNIFORM N OUT_JSON
(an entry whose representative uses more than N indices has no image for this N and is dropped; verify_F.py would expand it
to nothing anyway)."""
import sys
import json
import sysF

src, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
c = json.load(open(src))
V5 = c['variables']
names = sysF.body_names(N) + sysF.theta_names(N)
pos = {nm: i for i, nm in enumerate(names)}
entries = []
for rname, vec, cf in c['orbit_multipliers']:
    used = [(V5[i], ex) for i, ex in enumerate(vec) if ex]
    idx = set()
    if rname not in ('At0', 'D0'):
        idx.add(int(rname[-1]))
    for nm, _ in used:
        if nm[0] == 't' and len(nm) == 3:
            idx.update((int(nm[1]), int(nm[2])))
        elif nm not in ('k0', 'a0', 'd0', 'z3'):
            idx.add(int(nm[-1]))
    # relabel the involved indices to 1..len(idx) (order preserving) so that they fit into N lines
    rel = {o: i + 1 for i, o in enumerate(sorted(idx))}
    if len(idx) > N:
        continue

    def rn(nm):
        if nm in ('k0', 'a0', 'd0', 'z3', 'At0', 'D0'):
            return nm
        if nm[0] == 't' and len(nm) == 3:
            a, b = sorted((rel[int(nm[1])], rel[int(nm[2])]))
            return f't{a}{b}'
        return nm[:-1] + str(rel[int(nm[-1])])
    e = [0] * len(names)
    for nm, ex in used:
        e[pos[rn(nm)]] += ex
    entries.append([rn(rname), e, cf])
outd = {'description': c['description'] + f'; instance N = {N}', 'lines': N, 'theta': c['theta'], 'variables': names,
        'equations': list(sysF.build(N, 'vars', tuple([1] * (N + 1)))[0]), 'orbit_multipliers': entries}
json.dump(outd, open(out, 'w'), separators=(',', ':'))
print(f'{out}: {len(entries)} orbit entries for N = {N}')
