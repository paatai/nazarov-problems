# Curated by Paata Ivanisvili
"""jsonl certificates -> plain text for verify_interval.cpp.  usage: conv.py in.jsonl [more.jsonl ...] out.txt"""
import sys, json
SN = ["A","R","T","D","E","F","G","P","Q","W","B","tau","U1","U2","W1","W2","Z","th","J0","J1","O0","O1","hX0","hX1","hd0","hd1","ht0","ht1"]
FN = ["psi","N","b","y","a0","mu","nu","beta","ga","eta","Hx","be0"]
out = open(sys.argv[-1], "w"); n = 0
out.write("# Curated by Paata Ivanisvili\n")
for fn in sys.argv[1:-1]:
    for i, line in enumerate(open(fn)):
        if line.startswith("#"): continue
        c = json.loads(line)
        if c["kind"] in ("empty", "todo"): continue
        rs = c.get("rs") or ["none", "none"]
        out.write("CERT %s:%d %s %s %s\n%d\n" % (fn.split("/")[-1], i, c["kind"], " ".join(c[t] for t in ("k0", "k1", "u", "v", "c0", "c1")), " ".join(rs), len(c["x"])))
        out.write(" ".join(c["x"]) + "\n" + " ".join(c["scal"][s] for s in SN) + "\n")
        for f in FN: out.write(" ".join(c["fun"][f]) + "\n")
        if c["kind"] == "axial":
            a = c["ax"]; out.write("1 %s %s %s %d %s %d %s\n" % (a["w0"], a["w1"], a["qy"], len(a["bq"]), " ".join(a["bq"]), len(a["wt"]), " ".join("%d %d %d %s" % tuple(t) for t in a["wt"])))
        else: out.write("0\n")
        n += 1
print("written", n, "certificates")
