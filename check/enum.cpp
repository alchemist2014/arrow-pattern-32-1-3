// Count permutations of [n] avoiding the arrow pattern (32;1->3), with the first entry fixed (for parallel runs).
#include <stdio.h>
#include <stdlib.h>
#include <algorithm>
int n; int pi[16], pos[17], hat[17];
static inline int avoids(){
    // pihat: blocks start at left-to-right maxima; each block is a cycle
    int mx=0, bs=0;
    for(int i=0;i<n;i++){ if(pi[i]>mx){ if(i>0) hat[pi[i-1]]=pi[bs]; bs=i; mx=pi[i]; } else hat[pi[i-1]]=pi[i]; pos[pi[i]]=i; }
    hat[pi[n-1]]=pi[bs];
    for(int x1=1;x1<=n;x1++){ int x3=hat[x1]; if(x3>x1+1){ int p3=pos[x3]; for(int x2=x1+1;x2<x3;x2++) if(pos[x2]>p3) return 0; } }
    return 1;
}
int main(int argc,char**argv){ n=atoi(argv[1]); int first=atoi(argv[2]);
    pi[0]=first; int k=1; for(int v=1;v<=n;v++) if(v!=first) pi[k++]=v;
    long long c=0; do{ c+=avoids(); }while(std::next_permutation(pi+1,pi+n));
    printf("%lld\n",c); return 0; }
