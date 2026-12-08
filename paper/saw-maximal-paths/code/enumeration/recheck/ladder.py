import sys
sys.setrecursionlimit(10000)
def count(W, H, src):
    vis = set([src]); cnt = {}
    def dfs(v, l):
        cnt[l] = cnt.get(l, 0) + 1
        x, y = v
        for u in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0 <= u[0] < W and 0 <= u[1] < H and u not in vis:
                vis.add(u); dfs(u, l+1); vis.remove(u)
    dfs(src, 0)
    L = max(cnt); return L, cnt[L], cnt[L-1], cnt[L-2]
for L in (4, 8, 12):
    print("2x%d ladder corner:" % L, count(L, 2, (0,0)))
