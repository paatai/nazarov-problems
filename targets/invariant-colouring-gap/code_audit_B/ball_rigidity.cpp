// Curated by Paata Ivanisvili
// Rigidity certificate in the infinite graph Cay(F_2,S) for small parameters (evidence only, not used in the proof).
//
// S = {a^{+-1}} u {b^{+-1},...,b^{+-(k-1)}} u {(a^{-p} b^{K j} a^{q})^{+-1} : (p,q) in L, 1 <= j <= m}.
// The program builds the ball B_r of radius r around 1 (reduced words, induced subgraph), starts with the colouring by
// the distance from 1 and refines colours.  Every automorphism of the infinite graph that fixes 1 preserves B_r and
// the refined colours.  If all neighbours of 1 have different colours, such an automorphism fixes all neighbours of 1;
// by transitivity and connectedness it is the identity, so Aut(Cay(F_2,S)) = F_2.
//
// usage: ball_rigidity r k K m p1 q1 [p2 q2 ...]
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
typedef vector<pair<char, int>> Word;  // (letter, exponent)

static string enc(const Word &w) {
    string s;
    for (auto &x : w) {
        s.push_back(x.first);
        s.push_back((char)(int8_t)x.second);
    }
    return s;
}
static string mul(const string &x, const string &y) {  // reduced product of encoded reduced words
    size_t n = x.size(), i = 0;
    while (n > 0 && i < y.size()) {
        if (x[n - 2] != y[i]) break;
        int e = (int8_t)x[n - 1] + (int8_t)y[i + 1];
        if (e > 120 || e < -120) { fprintf(stderr, "exponent overflow\n"); exit(1); }
        if (e == 0) { n -= 2; i += 2; continue; }
        string r = x.substr(0, n - 1);
        r.push_back((char)(int8_t)e);
        r.append(y, i + 2, string::npos);
        return r;
    }
    string r = x.substr(0, n);
    r.append(y, i, string::npos);
    return r;
}
static uint64_t mix(uint64_t z) {
    z += 0x9e3779b97f4a7c15ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

int main(int argc, char **argv) {
    int r = atoi(argv[1]), k = atoi(argv[2]), K = atoi(argv[3]), m = atoi(argv[4]);
    vector<string> S;
    vector<string> name;
    auto add = [&](Word w, string nm) {
        Word v;
        for (int i = (int)w.size() - 1; i >= 0; i--) v.push_back({w[i].first, -w[i].second});
        S.push_back(enc(w)); name.push_back(nm);
        S.push_back(enc(v)); name.push_back(nm + "^-1");
    };
    add({{'a', 1}}, "a");
    for (int j = 1; j < k; j++) add({{'b', j}}, "b^" + to_string(j));
    for (int t = 5; t + 1 < argc; t += 2) {
        int p = atoi(argv[t]), q = atoi(argv[t + 1]);
        for (int j = 1; j <= m; j++)
            add({{'a', -p}, {'b', K * j}, {'a', q}}, "s(" + to_string(p) + "," + to_string(q) + ")_" + to_string(j));
    }
    size_t D = S.size();
    unordered_map<string, uint32_t> id;
    vector<string> V;
    vector<int> dist;
    id[""] = 0; V.push_back(""); dist.push_back(0);
    size_t lo = 0;
    for (int d = 1; d <= r; d++) {
        size_t hi = V.size();
        for (size_t v = lo; v < hi; v++)
            for (auto &s : S) {
                string w = mul(V[v], s);
                if (id.emplace(w, (uint32_t)V.size()).second) { V.push_back(w); dist.push_back(d); }
            }
        lo = hi;
    }
    size_t n = V.size();
    vector<uint32_t> nb(n * D, UINT32_MAX);
    for (size_t v = 0; v < n; v++)
        for (size_t i = 0; i < D; i++) {
            auto it = id.find(mul(V[v], S[i]));
            if (it != id.end()) nb[v * D + i] = it->second;
        }
    vector<uint64_t> c(n), c2(n);
    for (size_t v = 0; v < n; v++) c[v] = mix(1000 + dist[v]);
    size_t classes = 0;
    int rounds = 0;
    bool sep = false;
    while (true) {
        rounds++;
        for (size_t v = 0; v < n; v++) {
            uint64_t s = 0;
            for (size_t i = 0; i < D; i++) {
                uint32_t w = nb[v * D + i];
                if (w != UINT32_MAX) s += mix(c[w] ^ 0x1234567ULL);
            }
            c2[v] = mix(c[v] * 3 + mix(s));
        }
        c.swap(c2);
        vector<uint64_t> t(c);
        sort(t.begin(), t.end());
        size_t cl = unique(t.begin(), t.end()) - t.begin();
        set<uint64_t> N;
        for (size_t i = 0; i < D; i++) N.insert(c[nb[i]]);
        sep = N.size() == D;
        if (cl == classes || rounds > 60) break;
        classes = cl;
    }
    printf("r=%d k=%d K=%d m=%d places:", r, k, K, m);
    for (int t = 5; t + 1 < argc; t += 2) printf(" (%s,%s)", argv[t], argv[t + 1]);
    printf("  degree=%zu |B_r|=%zu classes=%zu rounds=%d : ", D, n, classes, rounds);
    map<uint64_t, vector<string>> cls;
    for (size_t i = 0; i < D; i++) cls[c[nb[i]]].push_back(name[i]);
    if (sep) printf("all neighbours of 1 separated -> Aut = F_2\n");
    else {
        printf("NOT separated in this ball:");
        for (auto &x : cls) if (x.second.size() > 1) { printf(" {"); for (auto &y : x.second) printf(" %s", y.c_str()); printf(" }"); }
        printf("\n");
    }
    return 0;
}
