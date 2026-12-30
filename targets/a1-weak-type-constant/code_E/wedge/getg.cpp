// Curated by Paata Ivanisvili
// getg.cpp: keeps g=W_0 and, for k>=1, the values W_k on the diagonal, on the line a=c above c and on the line b=B. The other W_k are concave hulls and are rebuilt by solve4 with LOADG=file.g. ./getg full.bin small.g
#include <cstdio>
#include <vector>
using namespace std; int main(int c,char**v){ FILE*f=fopen(v[1],"rb"),*o=fopen(v[2],"wb"); int N,L,n,M; double Q; size_t r=fread(&N,4,1,f)+fread(&L,4,1,f)+fread(&n,4,1,f)+fread(&Q,8,1,f); vector<double> x(N+1),p(L),g((size_t)(N+1)*(N+1)); r+=fread(x.data(),8,N+1,f)+fread(p.data(),8,L,f)+fread(g.data(),8,g.size(),f); fseek(f,-4,SEEK_END); r+=fread(&M,4,1,f);
 fwrite(&N,4,1,o);fwrite(&L,4,1,o);fwrite(&n,4,1,o);fwrite(&Q,8,1,o);fwrite(x.data(),8,N+1,o);fwrite(p.data(),8,L,o); for(int i=0;i<=n;i++)fwrite(&g[(size_t)i*(N+1)],8,i+1,o); fwrite(&M,4,1,o); const long off=20+8L*(N+1)+8L*L,nn=(long)(N+1)*(N+1); for(int k=1;k<L;k++){ fseek(f,off+8*nn*k,SEEK_SET); r+=fread(g.data(),8,nn,f); auto w=[&](int i,int j){fwrite(&g[(size_t)i*(N+1)+j],8,1,o);}; for(int j=1;j<=M;j++)w(j,j); for(int j=M+1;j<=n;j++)w(M,j); for(int i=1;i<M;i++)w(i,n); } fclose(o); return r?0:1; }
