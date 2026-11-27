// Finite closed boxes for five-vertex graphs. All acceptance tests use integers.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I = int64_t;
constexpr int B=128;
constexpr I B2=I(B)*B, B3=B2*B, B5=B3*B2;
using Box=std::array<int,10>;
struct Term { std::array<int,5> edges; int size; I coeff; };
std::vector<Term> terms;
std::array<std::array<int,4>,5> row;
std::vector<std::pair<int,int>> matching,order;
std::array<std::array<int,3>,10> opposite;
std::array<I,49> tripleFloor;
int cap,total,rawCap,rawTotal,initialExcess,tilt;
std::array<I,65> meanTargets{}; I rawFine;
constexpr int G=4096;
std::array<int,10> leftEnd{},rightEnd{};
I floorScaled,visited,passed;
void setup(){
    int index[5][5]{}, pos[5]{}, count=0;
    for(int i=0;i<5;i++) for(int j=i+1;j<5;j++){
        index[i][j]=index[j][i]=count;
        leftEnd[count]=i;rightEnd[count]=j;
        row[i][pos[i]++]=row[j][pos[j]++]=count++;
    }
    for(int i=0;i<5;i++) for(int j=i+1;j<5;j++)
        for(int k=i+1;k<5;k++) for(int l=k+1;l<5;l++)
            if(k!=j && l!=j) matching.push_back({index[i][j],index[k][l]});
    assert(matching.size()==15);
    for(int e=0;e<10;e++){
        int used=0;
        for(auto [a,b]:matching) if(a==e || b==e) opposite[e][used++]=(a==e ? b : a);
        assert(used==3);
    }
    for(int j=1;j<10;j++) order.push_back({0,j});
    for(int j : {2,4,5,6}) order.push_back({1,j});
    order.push_back({2,3});
    std::array<int,5> p{0,1,2,3,4};
    do{
        Term t{}; t.coeff=1;
        for(int i=0;i<5;i++) if(p[i]!=i) t.edges[t.size++]=index[i][p[i]];
        if(t.size<3) continue;
        std::sort(t.edges.begin(),t.edges.begin()+t.size);
        for(int k=t.size;k<5;k++) t.coeff*=B;
        auto it=std::find_if(terms.begin(),terms.end(),[&](const Term &s){
            return s.size==t.size && s.edges==t.edges;
        });
        if(it==terms.end()) terms.push_back(t); else it->coeff+=t.coeff;
    }while(std::next_permutation(p.begin(),p.end()));
}
I sumSquares(const int* xs,int n,int budget){
    std::array<int,10> v{};
    std::copy(xs,xs+n,v.begin());
    std::sort(v.begin(),v.begin()+n,std::greater<int>());
    I out=0;
    for(int j=0;j<n;j++){
        int x=std::min(budget,v[j]);
        out+=x*x; budget-=x;
    }
    return out;
}
// A linear upper bound on a box. In the expansion about lo, allocate each
// degree-k increment monomial by the arithmetic mean of its k coordinates.
I constrainedUpper(const Box &lo,const Box &hi,int totalCap,int rowCap){
    std::array<I,10> gradient{};
    I full=B5;
    for(int e=0;e<10;e++){
        full+=I(hi[e])*hi[e]*B3;
        gradient[e]=I(hi[e]+lo[e])*B3;
    }
    for(const auto &t:terms){
        I high=t.coeff;
        for(int k=0;k<t.size;k++) high*=hi[t.edges[k]];
        full+=high;
        if(!high) continue;
        for(int k=0;k<t.size;k++){
            int e=t.edges[k];
            I low=t.coeff;
            for(int j=0;j<t.size;j++) if(j!=k) low*=lo[t.edges[j]];
            // Integral of the partial derivative along the full box diagonal.
            // Its polynomial in the line parameter has nonnegative coefficients
            // and degree <= size-1. The constant term integrates exactly.
            gradient[e]+=(high/hi[e]+(t.size-1)*low)/t.size;
        }
    }
    std::array<int,10> sorted{};
    for(int i=0;i<10;i++) sorted[i]=i;
    std::sort(sorted.begin(),sorted.end(),[&](int i,int j){return gradient[i]<gradient[j];});
    int over=-totalCap;
    std::array<int,5> rowOver{};
    rowOver.fill(-rowCap);
    for(int e=0;e<10;e++){
        over+=hi[e];rowOver[leftEnd[e]]+=hi[e];rowOver[rightEnd[e]]+=hi[e];
    }
    I lost=0,rowLost=0;
    for(int e:sorted){
        int width=hi[e]-lo[e];
        int amt=std::clamp(over,0,width);over-=amt;lost+=gradient[e]*amt;
        for(int i:{leftEnd[e],rightEnd[e]}){
            amt=std::clamp(rowOver[i],0,width);rowOver[i]-=amt;rowLost+=gradient[e]*amt;
        }
    }
    return full-std::max(lost,rowLost/2);
}
bool cover(Box lo,Box hi){
    visited++;
    for(auto it=order.rbegin();it!=order.rend();++it)
        lo[it->first]=std::max(lo[it->first],lo[it->second]);
    for(auto [i,j]:order) hi[j]=std::min(hi[j],hi[i]);
    int avail=total;
    for(int x:lo) avail-=x;
    for(int j=0;j<10;j++) hi[j]=std::min(hi[j],avail+lo[j]);
    for(auto r:row){
        int rest=cap;
        for(int j:r) rest-=lo[j];
        for(int j:r) hi[j]=std::min(hi[j],lo[j]+rest);
    }
    for(int j=0;j<10;j++) if(lo[j]>hi[j]) return true;
    I matchingLo=0;
    for(auto [i,j]:matching)
        matchingLo=std::max(matchingLo,(B2+3*lo[i]*lo[i])*(B2+3*lo[j]*lo[j])*B);
    for(int e=0;e<10;e++){
        auto t=opposite[e];
        int bin=(lo[t[0]]+lo[t[1]]+lo[t[2]])*16/B;
        matchingLo=std::max(matchingLo,tripleFloor[bin]*(B2+3*lo[e]*lo[e]));
    }
    I target=std::max(floorScaled,matchingLo);
    I sq=sumSquares(hi.data(),10,total), rowsq=0;
    for(auto r:row){
        int entries[4]{hi[r[0]],hi[r[1]],hi[r[2]],hi[r[3]]};
        rowsq+=sumSquares(entries,4,cap);
    }
    sq=std::min(sq,(rowsq+1)/2);
    I mu=hi[0];
    I coeff=10*B3+20*mu*B2+45*mu*mu*B+44*mu*mu*mu;
    if(10*B5+sq*coeff<10*target){passed++;return true;}
    I upper=B5+sq*B3;
    for(const auto &t:terms){
        I v=t.coeff;
        for(int k=0;k<t.size;k++) v*=hi[t.edges[k]];
        upper+=v;
    }
    if(upper<target){passed++;return true;}
    // A putative failure needs prod(d_i) > fineLower/upper. AM-GM
    // converts this to a necessary lower bound on sum(d_i-1).
    int lowerIndex=0, past=65;
    while(past-lowerIndex>1){
        int mid=(past+lowerIndex)/2;
        if(upper<meanTargets[mid]) lowerIndex=mid;else past=mid;
    }
    int excess=std::max(initialExcess,lowerIndex*5*G/256);
    Box before=hi;
    // Bounds on d_i-1 and the cost of distributing their required total.
    // Use units 1/G for d_i-1 and 1/B for normalized edge magnitudes.
    std::array<int,5> deg{},caps{},minima{},coeffWeights{};
    int sumLow=0;
    for(int e=0;e<10;e++){
        deg[leftEnd[e]]+=lo[e]; deg[rightEnd[e]]+=lo[e]; sumLow+=lo[e];
    }
    int capSum=0;
    for(int i=0;i<5;i++){
        int room=rawCap-B-deg[i];
        if(room<0) return true;
        caps[i]=std::min(I(G/4),I(100)*G*room/(100*B+47*deg[i])+1);
        capSum+=caps[i];
    }
    if(capSum<excess) return true;
    for(int i=0;i<5;i++) minima[i]=std::max(0,excess-capSum+caps[i]);
    // Each remaining row capacity can also be reduced by mandatory neighbor mass.
    // Joint budgets on the k largest rows, and on the ends of dense triangles.
    // The common tangent is used only when all variable costs stay nonnegative.
    auto possible=[&](int mask){
        int size=0,degsum=0;
        std::array<int,5> weights{};
        int kappa=tilt<=B ? tilt : 0;
        int basecap=tilt<=B ? 5*B/2+tilt : rawCap;
        for(int i=0;i<5;i++) if(mask & (1<<i)){
            ++size;degsum+=deg[i];
            weights[i]+=100*(B-kappa)+47*deg[i];
            for(int e:row[i]) weights[leftEnd[e]+rightEnd[e]-i]+=47*lo[e];
        }
        std::array<int,5> idx{0,1,2,3,4};
        std::sort(idx.begin(),idx.end(),[&](int i,int j){return weights[i]<weights[j];});
        I remaining=excess,cost=0;
        for(int i:idx){
            I take=std::min(remaining,I(caps[i]));
            cost+=take*weights[i];remaining-=take;
        }
        return I(100)*G*(size*(basecap-B)-degsum)>=cost;
    };
    std::array<int,5> ranks{0,1,2,3,4};
    std::sort(ranks.begin(),ranks.end(),[&](int i,int j){return deg[i]>deg[j];});
    int subset=0;
    for(int k=0;k<4;k++){
        subset|=1<<ranks[k];
        if(!possible(subset)) return true;
    }
    int newTotal=total;
    for(int i=0;i<5;i++){
        I neighbor=0;
        for(int e:row[i]) neighbor+=I(lo[e])*minima[leftEnd[e]+rightEnd[e]-i];
        I free=I(100)*G*(rawCap-B-deg[i])-I(100*B+47*deg[i])*minima[i]-47*neighbor;
        if(free<0) return true;
        for(int e:row[i]) hi[e]=std::min(I(hi[e]),lo[e]+free/(100*G)+1);
        coeffWeights[i]=deg[i];
    }
    std::array<int,5> ix{0,1,2,3,4};
    std::sort(ix.begin(),ix.end(),[&](int i,int j){return coeffWeights[i]<coeffWeights[j];});
    int rest=excess; I cost=0;
    for(int i:ix){
        int take=std::min(rest,caps[i]); rest-=take;cost+=I(take)*coeffWeights[i];
    }
    I allowance=I(rawTotal-5*B)*G*100-I(excess)*B*100-94*cost;
    if(allowance<0) return true;
    newTotal=std::min(I(newTotal),allowance/(200*G)+1);
    if(newTotal<sumLow) return true;
    for(int e=0;e<10;e++) hi[e]=std::min(hi[e],lo[e]+newTotal-sumLow);
    for(int e=0;e<10;e++) if(lo[e]>hi[e]) return true;
    if(constrainedUpper(lo,hi,newTotal,cap)<target){passed++;return true;}
    int j=0;
    for(int k=1;k<10;k++) if(hi[k]-lo[k]>hi[j]-lo[j]) j=k;
    if(hi[j]-lo[j]<=1 && hi!=before) return cover(lo,hi);
    if(hi[j]-lo[j]<=1){
        std::cout<<" mesh";
        for(int x:lo) std::cout<<" "<<x;
        return false;
    }
    int mid=(hi[j]+lo[j])/2;
    Box a=hi,b=lo;
    a[j]=b[j]=mid;
    return cover(b,hi) && cover(lo,a);
}
void audit(){
    // A separately evaluated permutation sum, both at a point and inside a
    // box constrained by the actual total and largest row sum of that point.
    for(int seed=0;seed<1024;seed++){
        Box point{},lo{},hi{};
        I entries[5][5]{};
        for(int i=0;i<5;i++) entries[i][i]=B;
        int sum=0,rmax=0;
        for(int e=0;e<10;e++){
            int x=seed<512 ? ((seed>>e)&1)*B : (seed*(e+7)+17*e*e)%(B+1);
            point[e]=x;lo[e]=x/2;hi[e]=(x+B+1)/2;
            entries[leftEnd[e]][rightEnd[e]]=entries[rightEnd[e]][leftEnd[e]]=x;
            sum+=x;
        }
        for(auto r:row) rmax=std::max(rmax,point[r[0]]+point[r[1]]+point[r[2]]+point[r[3]]);
        std::array<int,5> p{0,1,2,3,4}; I direct=0;
        do{
            I term=1;
            for(int i=0;i<5;i++) term*=entries[i][p[i]];
            direct+=term;
        }while(std::next_permutation(p.begin(),p.end()));
        assert(constrainedUpper(point,point,sum,rmax)==direct);
        assert(constrainedUpper(lo,hi,sum,rmax)>=direct);
    }
}
int main(int argc,char**){
    setup();
    audit();
    if(argc>1){std::cout<<"1024 graph audits passed"<<std::endl;return 0;}
    for(I &f:tripleFloor) if(!(std::cin>>f)) return 1;
    int id;
    while(std::cin>>id>>cap>>total>>floorScaled>>rawCap>>rawTotal>>initialExcess>>tilt>>rawFine){
        assert(cap>=0 && total>=0 && floorScaled>=0 && floorScaled<1000*B5);
        for(int k=0;k<=64;k++){
            __int128 num=rawFine,den=1;
            for(int j=0;j<5;j++){num*=256;den*=256+k;}
            meanTargets[k]=I(num/den);
        }
        Box lo{},hi{};hi.fill(B);
        visited=passed=0;
        bool ok=cover(lo,hi);
        std::cout<<" case "<<id<<" "<<ok<<" "<<visited<<" "<<passed<<std::endl;
    }
}
