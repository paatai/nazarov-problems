import re, sys
def labels(path):
    d = {}
    for line in open(path, encoding='latin-1'):
        m = re.match(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}', line)
        if m and not m.group(1).endswith('@cref'):
            d[m.group(1)] = (m.group(2), m.group(3))
    return d
v1 = labels(sys.argv[1]); v2 = labels(sys.argv[2])
changed = [(k, v1[k][0], v2.get(k, ('MISSING',))[0]) for k in v1 if v2.get(k, ('MISSING',))[0] != v1[k][0]]
print("v1 labels:", len(v1), " v2 labels:", len(v2))
print("v1 labels whose number changed in v2:")
for k, a, b in changed: print("  ", k, a, "->", b)
print("new labels in v2:")
for k in v2:
    if k not in v1: print("  ", k, v2[k][0], "p.", v2[k][1])
