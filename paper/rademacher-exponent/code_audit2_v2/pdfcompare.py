import re, sys
a = open(sys.argv[1], 'rb').read()
b = open(sys.argv[2], 'rb').read()
print("sizes", len(a), len(b))
def norm(x):
    x = re.sub(rb"/CreationDate \(D:[^)]*\)", b"/CreationDate ()", x)
    x = re.sub(rb"/ModDate \(D:[^)]*\)", b"/ModDate ()", x)
    x = re.sub(rb"/ID \[<[0-9A-Fa-f]+> <[0-9A-Fa-f]+>\]", b"/ID []", x)
    return x
na, nb = norm(a), norm(b)
print("identical after removing dates and /ID:", na == nb)
diffpos = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
print("raw differing bytes:", len(diffpos))
