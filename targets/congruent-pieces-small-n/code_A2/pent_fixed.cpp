// Curated by Paata Ivanisvili
// Second program for pentagons with prescribed angles (Lemma 4.3).  stdin: marked dual graphs (format of types.cpp).  usage: ./pent_fixed n
// For every graph and every cyclic order of angles below: all choices of flat angles and of the positions of the five corners of every piece with the right angle sums
// (60 at the corners of the triangle, 180 at half vertices, 360 at full vertices).  Prints the labellings; sides are tested by pent_fixed.py.
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> Rot; static int n,N;
static int ord[7][5]={{8,4,4,10,10},{4,6,8,10,8},{4,6,10,8,8},{2,6,9,11,8},{2,6,11,9,8},{2,6,11,8,9},{2,6,9,8,11}}; // units of 15 degrees
static int ix(const vector<int>&a,int x){return find(a.begin(),a.end(),x)-a.begin();}
int main(int c,char**v){n=atoi(v[1]);N=n+3;string line;long gi=0,cnt[7]={0},nodes=0;
  while(getline(cin,line)){gi++;Rot R(1);for(char ch:line){if(ch=='|')R.push_back({});else R.back().push_back(ch-'a');}R.pop_back();assert((int)R.size()==N);
    map<pair<int,int>,int> face;vector<vector<int>>F;
    for(int u=0;u<N;u++)for(int w:R[u])if(!face.count({u,w})){int a=u,b=w;vector<int>cy;while(!face.count({a,b})){face[{a,b}]=F.size();cy.push_back(a);int d=R[b].size();int e=R[b][(ix(R[b],a)+d-1)%d];a=b;b=e;}F.push_back(cy);}
    int inf=face[{0,1}],w=-1;for(int x:F[inf])if(x>1)w=x;auto outer=[&](int x){return x==0||x==1||x==w;};int nF=F.size();
    vector<int>bd(nF,0),left(nF,0);for(int f=0;f<nF;f++)for(int x:F[f]){if(outer(x))bd[f]++;else left[f]++;}
    vector<int> P;{vector<char>used(N,0);set<int>seen;for(int s=0;s<n;s++){int best=-1;double bs=-1e9;for(int x=0;x<N;x++)if(!outer(x)&&!used[x]){double sc=0;for(int y:R[x]){int f=face[{x,y}];int l=0;for(int z:F[f])if(!outer(z)&&!used[z])l++;if(l==1)sc+=50;if(seen.count(f))sc+=5.0/l;if(s==0&&bd[f]==2)sc+=100;}sc-=0.1*R[x].size();if(sc>bs){bs=sc;best=x;}}
        used[best]=1;P.push_back(best);for(int y:R[best])seen.insert(face[{best,y}]);}}
    for(int o=0;o<7;o++){int*A=ord[o];int mn=*min_element(A,A+5);
      vector<int> sum(nF,0),flat(nF,0),rem=left;vector<vector<int>> lab(N);
      auto ok=[&](int f){int tot=bd[f]==2?4:bd[f]==1?12:24;if(flat[f])tot=12;int s=sum[f],l=rem[f];if(bd[f]&&flat[f])return false;if(s>tot)return false;if(l==0)return s==tot;
        if(s+l*11<tot)return false; if(bd[f])return s+l*mn<=tot; /* inner: a flat piece may still come */ if(flat[f])return s+l*mn<=tot; return s+l*mn<=24||(s+(l-1)*mn<=12);};
      function<void(int)> dfs=[&](int t){nodes++;if(t==n){cnt[o]++;printf("%d %s ",o,line.c_str());for(int x:P){printf("%c:",'a'+x);for(int q:lab[x])putchar(q<0?'-':char('1'+q));putchar(' ');}puts("");return;}
        int x=P[t];int d=R[x].size();vector<int> fs;for(int y:R[x])fs.push_back(face[{x,y}]);
        for(int mask=0;mask<(1<<d);mask++){if(__builtin_popcount(mask)!=d-5)continue;bool g=true;for(int i=0;i<d;i++)if(mask>>i&1)if(bd[fs[i]]||flat[fs[i]])g=false;if(!g)continue;
          for(int r=0;r<10;r++){ if(t==0&&r>=10)break; vector<int> L(d,-1);int j=0;for(int i=0;i<d;i++)if(!(mask>>i&1)){L[i]=r<5?(r+j)%5:((r-5-j)%5+5)%5;j++;}
            for(int i=0;i<d;i++){int f=fs[i];rem[f]--;if(L[i]<0)flat[f]++;else sum[f]+=A[L[i]];}
            bool good=true;for(int f:fs)if(!ok(f)){good=false;break;}
            if(good){lab[x]=L;dfs(t+1);}
            for(int i=0;i<d;i++){int f=fs[i];rem[f]++;if(L[i]<0)flat[f]--;else sum[f]-=A[L[i]];}}}};
      dfs(0);}}
  fprintf(stderr,"n=%d graphs %ld nodes %ld labellings",n,gi,nodes);for(int o=0;o<7;o++)fprintf(stderr," %ld",cnt[o]);fprintf(stderr,"\n");}
