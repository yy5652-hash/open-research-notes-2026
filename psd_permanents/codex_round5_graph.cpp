// Round four supplies the permutation table and the box-wise affine upper bound.
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#define main round_four_main
#include "codex_round4_graph.cpp"
#undef main
#pragma clang diagnostic pop
#include <stdexcept>
I rankBase,angleMass,tripleBase; // floor in B^5, then masses in units of 1/G.
I traceTerm; // lower bound for sum of the ten physical exchange terms, in units of B^2.
int rawRow,rawSum,useLocalTriples,angleUpper;
std::array<int,G/4+1> atomFactor;
int ceilRoot(int value) {
    int lo=0,hi=2*G;
    while (hi-lo>1) {int m=(hi+lo)/2;if(m*m>=value) hi=m;else lo=m;}
    return value==0 ? 0 : hi;
}
bool certify(Box lo, Box hi) {
    ++visited;
    for (auto it=order.rbegin(); it!=order.rend(); ++it)
        lo[it->first]=std::max(lo[it->first],lo[it->second]);
    for (auto [a,b]:order) hi[b]=std::min(hi[a],hi[b]);
    int r[5]{}, fill[5]{}, low[5]{}, rowBound[5]{}, sum=0, available=0;
    for (int e=0;e<10;++e) {r[leftEnd[e]]+=lo[e];r[rightEnd[e]]+=lo[e];sum+=lo[e];}
    for (int i=0;i<5;++i) {
        int room=rawRow-B-r[i];
        if (room<0) return true;
        fill[i]=std::min<I>(G/4,100LL*G*room/(100*B+47*r[i])+1);
        available+=fill[i];
    }
    if (available<angleMass) return true;
    for (int i=0;i<5;++i) low[i]=std::max<I>(0,angleMass-available+fill[i]);
    for (int i=0;i<5;++i) {
        I cost=I(100*B+47*r[i])*low[i];
        for (int e:row[i]) cost+=47LL*lo[e]*low[leftEnd[e]+rightEnd[e]-i];
        rowBound[i]=rawRow-B-int(cost/(100*G));
        if (r[i]>rowBound[i]) return true;
        for (int e:row[i]) hi[e]=std::min(hi[e],rowBound[i]-r[i]+lo[e]);
    }
    std::array<int,5> ix{0,1,2,3,4};
    std::sort(ix.begin(),ix.end(),[&](int i,int j){return r[i]<r[j];});
    I left=angleMass, cost=0;
    for (int i:ix) {I a=std::min<I>(left,fill[i]);cost+=a*r[i];left-=a;}
    I budget=(I(rawSum-5*B)*G*100-angleMass*B*100-94*cost);
    if (budget<0) return true;
    int totalBound=std::min<I>(total,budget/(200*G)+1);
    if (sum>totalBound) return true;
    for (int e=0;e<10;++e) {
        hi[e]=std::min(hi[e],lo[e]+totalBound-sum);
        if (lo[e]>hi[e]) return true;
    }
    // For every angle <= 1/2, Z_e >= (2/5) w_e. If mu <= 1/16 the
    // matching average dominates the cycle count (with equality possible at W=0).
    if (hi[0]<=B/16) return true;
    I slow=0,shigh=0, crossUpper[10]{}, exchange[10]{}, sumZ=0;
    for (int e=0;e<10;++e) {
        I a=atomFactor[fill[leftEnd[e]]],b=atomFactor[fill[rightEnd[e]]];
        exchange[e]=std::max(2LL*lo[e]*lo[e], 2LL*a*b*lo[e]*B/(G*G));
        if(useLocalTriples) {
            int i=leftEnd[e],j=rightEnd[e];
            int room=angleUpper;
            for(int v=0;v<5;++v) if(v!=i && v!=j) room-=low[v];
            if(room<0) return true;
            int t=std::min({G/4,(room+1)/2,(fill[i]+fill[j]+1)/2});
            I f=atomFactor[t];
            exchange[e]=std::max<I>(exchange[e],2*f*f*lo[e]*B/(G*G));
        }
        sumZ+=exchange[e];
    }
    I bound=floorScaled;
    for (auto [e,f]:matching)
        bound=std::max(bound,(B2+lo[e]*lo[e]+exchange[e])*(B2+lo[f]*lo[f]+exchange[f])*B);
    for (int e=0;e<10;++e) {slow+=lo[e]*lo[e];shigh+=hi[e]*hi[e];}
    // b'(s) >= 1/5 for s >= 0 on both branches.
    I productExtra=0;
    for(auto [e,f]:matching) productExtra+=(lo[e]*lo[e]+exchange[e])*(lo[f]*lo[f]+exchange[f])*B;
    // rankBase may be the pure matching floor. The extra disjoint product is
    // only added to the elementary average, not to that alternative.
    bound=std::max(bound,rankBase+slow*B3/5);
    bound=std::max(bound,tripleBase+slow*B3/5+productExtra/15);
    bound=std::max(bound,B5+(slow+std::max(sumZ,traceTerm))*B3/5+productExtra/15);
    I upper=constrainedUpper(lo,hi,totalBound,*std::max_element(rowBound,rowBound+5));
    if (upper<bound) return true;
    if (useLocalTriples) {
        I zMax=5*(upper-B5)/B3-slow+1;
        if(zMax<0) return true;
        int loss=ceilRoot(int((zMax+199)/200));
        int neighbors=0;
        for(int e=0;e<10;++e) {
            int a=leftEnd[e],b=rightEnd[e],cnt=0;
            for(int f:row[a]) if(f!=e) cnt+=hi[f];
            for(int f:row[b]) if(f!=e) cnt+=hi[f];
            neighbors=std::max(neighbors,std::min(cnt,rowBound[a]+rowBound[b]-2*lo[e]));
        }
        I coeff=12*B-neighbors-30*loss;
        if(coeff>0 && upper<B5+slow*B3/5+
             coeff*std::max(sumZ,traceTerm)*B2/30+productExtra/15) return true;
    }
    // Subtract the entire internal-permutation contribution at the upper corner.
    I absolute=B5+shigh*B3;
    for (auto &t:terms) {
        I v=t.coeff;
        for(int j=0;j<t.size;++j) v*=hi[t.edges[j]];
        absolute+=v;
    }
    I sumExchangeUpper=0;
    std::array<I,10> zCap{};
    for(int e=0;e<10;++e) {
        auto a=opposite[e];
        I triple=B3, tripleLo=B3;
        for(int f:a) {triple+=I(hi[f])*hi[f]*B;tripleLo+=I(lo[f])*lo[f]*B;}
        triple+=2LL*hi[a[0]]*hi[a[1]]*hi[a[2]];
        tripleLo-=2LL*hi[a[0]]*hi[a[1]]*hi[a[2]];
        tripleLo=std::max(tripleLo,B3);
        crossUpper[e]=absolute-(B2+hi[e]*hi[e])*triple;
        if (crossUpper[e]<exchange[e]*tripleLo) return true;
        // If the fine side does not win, all ten physical exchanges obey these caps.
        I capE=crossUpper[e]/tripleLo+1;
        for(int f:a) capE=std::min(capE,upper/(B*(B2+lo[f]*lo[f]+exchange[f]))-B2-lo[e]*lo[e]+1);
        if(capE<0) return true;
        zCap[e]=capE;sumExchangeUpper+=capE;
    }
    if(sumExchangeUpper<traceTerm) return true;
    if(useLocalTriples) for(int e=0;e<10;++e) {
        auto opp=opposite[e];
        I complement=B2+lo[e]*lo[e]+exchange[e];
        for(int j=0;j<3;++j) {
            int f=opp[j],g=opp[(j+1)%3],h=opp[(j+2)%3];
            int coeff=std::max(0,B-hi[f]-ceilRoot(int(zCap[f])));
            I triple=B*(B2+lo[f]*lo[f]+exchange[f])+coeff*(exchange[g]+exchange[h]);
            if(complement*triple>upper) return true;
        }
    }
    int split=0;
    for (int e=1;e<10;++e) if(hi[e]-lo[e]>hi[split]-lo[split]) split=e;
    if(hi[split]-lo[split]<=1) {
        std::cout<<" mesh";
        for(int v:lo) std::cout<<" "<<v;
        return false;
    }
    int mid=(hi[split]+lo[split])/2;
    Box a=hi,b=lo;a[split]=b[split]=mid;
    return certify(b,hi) && certify(lo,a);
}
int main(){
    setup(); audit();
    for(int t=0;t<=G/4;++t)
        atomFactor[t]=(G-ceilRoot(t*G))*G/ceilRoot((G+t)*G);
    int id;
    while(std::cin>>id>>cap>>total>>floorScaled>>rawRow>>rawSum>>angleMass>>rankBase>>traceTerm>>tripleBase>>useLocalTriples>>angleUpper) {
        Box lo{},hi{};hi.fill(B);visited=0;
        bool ok=certify(lo,hi);
        std::cout<<" case "<<id<<" "<<ok<<" "<<visited<<" 0"<<std::endl;
    }
    return 0;
}
