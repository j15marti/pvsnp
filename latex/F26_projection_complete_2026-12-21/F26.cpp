// g++ -O3 -std=c++17 F26.cpp -o f26 && ./f26
#include <algorithm>
#include <bitset>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int main(){
    constexpr unsigned N=1u<<27;
    vector<unsigned char> a(N);
    array<int,3> p{0,1,2},q=p;
    do{do{
        unsigned m=0;
        for(int i=0;i<3;i++)m|=1u<<(9*i+3*p[i]+q[i]);
        a[m]=1;
    }while(next_permutation(q.begin(),q.end()));}while(next_permutation(p.begin(),p.end()));
    for(unsigned h=1;h<N;h*=2)for(unsigned j=0;j<N;j+=2*h)
        for(unsigned i=0;i<h;i++)a[j+h+i]|=a[j+i];
    for(unsigned h=1;h<N;h*=2)for(unsigned j=0;j<N;j+=2*h)
        for(unsigned i=0;i<h;i++)a[j+i]^=a[j+h+i];
    constexpr int d=3304;
    vector<unsigned> Q;
    for(unsigned i=0;i<N;i++)if(__builtin_popcount(i)<=3)Q.push_back(i);
    assert(Q.size()==d);
    vector<bitset<d>> piv(d);
    int rank=0;
    for(int k=0;k<=7 && rank<3268;k++){
        for(unsigned i=0;i<N && rank<3268;i++){
            if(__builtin_popcount(i)!=k)continue;
            bitset<d> r;
            for(int j=0;j<d;j++)if(a[i|Q[j]])r.set(j);
            while(r.any()){
                int j=r._Find_first();
                if(piv[j].none()){piv[j]=r;rank++;break;}
                r^=piv[j];
            }
        }
        const int expected[]={1,28,379,3042,3268}; assert(k<=4 && rank==expected[k]);
        cout<<k<<" rank "<<rank<<endl;
    }
    assert(rank==3268);
}
