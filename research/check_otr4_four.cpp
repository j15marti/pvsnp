// Build with g++ -O2 -std=c++17 check_otr4_four.cpp -o check_four
// Exhaustive finite lemma in otr4_four.md. Vectors use consecutive bit pairs.
// On each candidate section test both row elimination and the common kernel.
#include <cstdio>
#include <cstdlib>
int sym(int a,int b){
    int swapped = ((a&85)<<1)|((a&170)>>1);
    return __builtin_parity(swapped & b);
}
struct Plane {int u,v;};
Plane P[5440];
int n, path[4], R[5440][81][4];
long long total, exposed, certified;
void require(bool ok){if(!ok) std::abort();}
bool full(int t){
    int basis[4]={}, rank=0;
    for(int i:path) for(int x:R[i][t]){
        while(x){
            int j=__builtin_ctz(x);
            if(!basis[j]){basis[j]=x;rank++;break;}
            x^=basis[j];
        }
    }
    return rank==4;
}
// A two-form on the section contributes its two factors to the joint
// row span precisely when those factors are independent.
void verify(int t){
    for(int x=1;x<16;x++){
        bool hit=false;
        for(int i:path){
            int u=0,v=0,z=t;
            for(int j=0;j<4;j++,z/=3){
                int local=1+z%3;
                u |= __builtin_parity(local & (P[i].u>>(2*j)))<<j;
                v |= __builtin_parity(local & (P[i].v>>(2*j)))<<j;
            }
            if(u&&v&&u!=v&&(__builtin_parity(x&u)||__builtin_parity(x&v)))hit=true;
        }
        require(hit);
    }
}
void test(){
    total++;
    for(int i:path) if(P[i].v==2*P[i].u && !(P[i].u&(P[i].u-1))){
        exposed++;return;
    }
    for(int t=0;t<81;t++) if(full(t)){
        verify(t);certified++;return;
    }
    for(int i:path) std::printf("(%d,%d) ",P[i].u,P[i].v);
    std::puts("failed");std::exit(1);
}
void dfs(int depth,const int* S,int len){
    if(depth==4){test();return;}
    int L[400];
    for(int j=0;j<len;j++){
        int i=S[j];path[depth]=i;int d=0;
        for(int k=j+1;k<len;k++){
            int a=S[k];
            if(!sym(P[i].u,P[a].u)&&!sym(P[i].v,P[a].u)&&
               !sym(P[i].u,P[a].v)&&!sym(P[i].v,P[a].v)){
                require(d<400);L[d++]=a;
            }
        }
        if(depth==3||d) dfs(depth+1,L,d);
    }
}
int main(){
    int S[5440];
    for(int a=1;a<256;a++) for(int b=a+1;b<256;b++) if(b<(a^b)&&sym(a,b)){
        require(n<5440);
        P[n]={a,b};S[n]=n;
        for(int t=0;t<81;t++){
            int u=0,v=0,m=t;
            for(int k=0;k<4;k++,m/=3){
                int x=(m%3+1)<<(2*k);
                u|=__builtin_parity(a&x)<<k;
                v|=__builtin_parity(b&x)<<k;
            }
            for(int k=0;k<4;k++)R[n][t][k]=(((u>>k)&1)*v)^(((v>>k)&1)*u);
        }
        n++;
    }
    require(n==5440);dfs(0,S,n);
    std::printf("planes=%d total=%lld exposed=%lld certified=%lld\n",n,total,exposed,certified);
    require(total==1523200&&exposed==4423&&certified==1518777);
}
