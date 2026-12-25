// max subset of {1..2N} containing no pairwise-sum set of k distinct integers
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u;
int N,k,M; set<u> E; vector<int> b;
// witnesses: increasing b; at most b[0] can be <=0 (two distinct nonpositives sum <0)
void gen(int from,u s){
  if((int)b.size()==k){E.insert(s);return;}
  for(int x=from;x<=M;x++){ u t=s; bool ok=1,big=0;
    for(int y:b){int v=x+y; if(v>M){ok=0;big=1;break;} if(v<1){ok=0;break;} t|=1ULL<<(v-1);}
    if(big)break; if(!ok)continue;
    if(!b.empty() && x<=0) continue;
    b.push_back(x); gen(x+1,t); b.pop_back(); }
}
int main(){
  printf("#k N nwit maxavoid g set\n");
  for(k=6;k<=6;k++) for(N=20;N<=20;N++){
    M=2*N; E.clear(); b.clear(); gen(-M,0);
    vector<vector<u>> last(M); for(u m:E){int h=63-__builtin_clzll(m); last[h].push_back(m&~(1ULL<<h));}
    for(auto&v:last) sort(v.begin(),v.end(),[](u a,u c){return __builtin_popcountll(a)<__builtin_popcountll(c);});
    vector<int> best(M+1,0); vector<u> bs(M+1,0);
    for(int s=M-1;s>=0;s--){
      int target=best[s+1]+1; bool found=0;
      auto ok=[&](int p,u A){ for(u m:last[p]) if((m&A)==m) return false; return true; };
      function<void(int,u,int)> go=[&](int p,u A,int c){
        if(found)return;
        if(c>=target){found=1;bs[s]=A;return;}
        if(p>=M || c+best[p]<target) return;
        if(ok(p,A)) go(p+1,A|1ULL<<p,c+1);
        go(p+1,A,c);
      };
      if(ok(s,0)) go(s+1,1ULL<<s,1);
      best[s]=found?target:best[s+1]; if(!found) bs[s]=bs[s+1];
    }
    printf("%d %d %zu %d %d ",k,N,E.size(),best[0],best[0]+1-N);
    for(int p=0;p<M;p++) if(bs[0]>>p&1) printf("%d,",p+1); puts(""); fflush(stdout);
  }
}
