// Numerical search only. Physical signs enter through a positive herald scale
// and the negative real phases of the four vacuum Gram triangle products.
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <vector>
using C = std::complex<double>;
using std::abs;
template <class T, size_t N> using Vec = std::array<T,N>;
using Row = Vec<C,3>;
using Params = Vec<double,8>;
using Resid = Vec<double,14>;
struct Model { C a,b; Vec<Row,3> cols; Vec<Vec<Row,3>,3> cubic; };
C dot(const Row &a,const Row &b) {
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
}
C gram(const Row &a,const Row &b) {
    return a[0]*conj(b[0])+a[1]*conj(b[1])+a[2]*conj(b[2]);
}
Row cross(const Row &a,const Row &b) {
    return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};
}
Row polar(const Model &m,const Row &a,const Row &b) {
    Row r{};
    for (int i=0;i<3;i++) for (int j=0;j<3;j++) r[i]+=a[j]*dot(m.cubic[i][j],b);
    return r;
}
void normalize(Row &r) { C v=r[2]; for (C &z:r) z/=v; }
double cost(const Resid &r) {
    double v=0; for (double z:r) v+=z*z; return std::isfinite(v)?v:1e20;
}
Vec<Row,4> chart_rows(const Model &m,int sheet,const Params &par) {
    C x(par[0],par[1]), p(par[2],par[3]);
    C y=double(sheet)*sqrt(x*(x*x+m.a*x+m.b));
    Row P{},Q{};
    for(int i=0;i<3;i++) {
        P[i]=x*m.cols[0][i]+y*m.cols[1][i]+m.cols[2][i];
        Q[i]=m.b*(x*m.cols[0][i]-y*m.cols[1][i])+x*x*m.cols[2][i];
    }
    Row D=cross(P,Q), A=polar(m,P,P), B=polar(m,Q,Q);
    normalize(D); normalize(A); normalize(B);
    Row r=cross(A,B), u=cross(B,D), v=cross(D,A);
    Row uv=polar(m,u,v), rr=polar(m,r,r);
    C ca=3.*dot(v,rr), cb=3.*dot(u,rr)/ca;
    C q=(3.*dot(r,uv)/ca-p)/cb;
    C H=sqrt(p*p-3.*dot(u,uv)/ca), J=sqrt(q*q-3.*dot(v,uv)/(ca*cb));
    Vec<Row,4> rows{};
    for (int i=0;i<4;i++) {
        int sign=(i%2==0)?1:-1;
        C w=(i<2)?H:J, avg=(i<2)?p:q, coef=(i<2)?cb:C(1);
        for(int k=0;k<3;k++)
            rows[i][k]=(-2.*sign*w/coef)*(D[k]+(avg+double(sign)*w)*(i<2?A[k]:B[k]));
    }
    return rows;
}
bool solve(Vec<Vec<double,9>,8> &a,Params &step,int dim);
Resid real_plane(const Vec<Row,4> &rows,double *herald){
    Vec<Vec<C,4>,4> h{};
    double scale=0,imax=0; int p=0,q=1;
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++){
        h[i][j]=gram(rows[i],rows[j]); h[j][i]=conj(h[i][j]);
        scale=std::max(scale,abs(h[i][j]));
        if(abs(h[i][j].imag())>imax){ imax=abs(h[i][j].imag()); p=i; q=j; }
    }
    Resid bad{}; bad[0]=100.;
    if(!(scale>0 && imax>1e-15*scale)) return bad;
    for(auto &row:h) for(C &z:row) z/=scale;
    auto a=[&](int i,int j){return h[i][j].imag();};
    double pivot=a(p,q);
    Vec<double,4> x{},y{};
    for(int i=0;i<4;i++){x[i]=a(i,q)/pivot; y[i]=a(p,i)/pivot;}
    Vec<Vec<double,5>,6> eq{};
    Vec<Vec<double,9>,8> normal{};
    int k=0;
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++){
        eq[k++]={x[i]*x[j],x[i]*y[j]+x[j]*y[i],y[i]*y[j],1.,-h[i][j].real()};
    }
    for(const auto &row:eq) for(int i=0;i<4;i++) for(int j=0;j<5;j++)
        normal[i][j]+=row[i]*row[j];
    Params beta{};
    if(!solve(normal,beta,4)) return bad;
    Resid out{};
    k=0;
    for(const auto &row:eq){
        double diff=-row[4],mag=abs(row[4]);
        for(int j=0;j<4;j++){diff+=row[j]*beta[j]; mag+=abs(row[j]*beta[j]);}
        out[k++]=diff/(1e-13+mag);
    }
    double ac=beta[0]*beta[2],bb=beta[1]*beta[1];
    out[k++]=(ac-bb-pivot*pivot)/(1e-13+abs(ac)+bb+pivot*pivot);
    out[k++]=(a(0,1)*a(2,3)-a(0,2)*a(1,3)+a(0,3)*a(1,2))/(pivot*pivot);
    for(int j:{0,2,3}) out[k++]=std::min(0.,beta[j])/(1.+abs(beta[j]));
    if(herald) *herald=beta[3]*scale;
    return out;
}
Resid row_residual(const Vec<Row,4> &rows,const Params &par,int method,double *herald=nullptr) {
    Vec<double,4> n{};
    for(int i=0;i<4;i++) n[i]=sqrt(gram(rows[i],rows[i]).real());
    if(method==2) return real_plane(rows,herald);
    if(method==1){
        Vec<double,4> weights{exp(par[4]),exp(par[5]),exp(par[6]),1.};
        double total=2.+1./(1.+exp(-par[7]));
        double sum=weights[0]+weights[1]+weights[2]+weights[3];
        Row mean{};
        for(int i=0;i<4;i++){
            weights[i]*=total/(sum*n[i]*n[i]);
            for(int j=0;j<3;j++) mean[j]+=weights[i]*rows[i][j];
        }
        double mean_norm=gram(mean,mean).real();
        double slope=(3.-total)/mean_norm;
        if(herald) *herald=1./(1./slope+weights[0]+weights[1]+weights[2]+weights[3]);
        Resid out{};
        int coord=0;
        for(int i=0;i<3;i++) for(int j=i;j<3;j++){
            C value=slope*conj(mean[i])*mean[j]-double(i==j);
            for(int k=0;k<4;k++) value+=weights[k]*conj(rows[k][i])*rows[k][j];
            out[coord++]=value.real();
            if(i!=j) out[coord++]=value.imag();
        }
        return out;
    }
    double s=exp(par[4])*sqrt(n[0]*n[1]*n[2]*n[3]);
    if(herald) *herald=s;
    Vec<Vec<C,4>,4> k{};
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) {
        k[i][j]=(gram(rows[i],rows[j])+s)/(n[i]*n[j]+s);
        k[j][i]=conj(k[i][j]);
    }
    Resid out{};
    int offset=0;
    for(int j=1;j<4;j++) {
        int a=j%3+1,b=a%3+1;
        C lhs=k[0][a]*k[j][b], rhs=k[0][b]*k[j][a];
        C e=(lhs-rhs)/(1e-13+abs(lhs)+abs(rhs));
        out[offset++]=e.real(); out[offset++]=e.imag();
    }
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) for(int l=j+1;l<4;l++){
        C tri=k[i][j]*k[j][l]*k[l][i];
        // Drive each phase to -1. A vanishing pivot is deliberately not certified here.
        C e=tri/(1e-15+abs(tri))+1.;
        out[offset++]=e.real(); out[offset++]=e.imag();
    }
    return out;
}
Resid evaluate(const Model &m,int sheet,const Params &par,int method,double *herald=nullptr) {
    return row_residual(chart_rows(m,sheet,par),par,method,herald);
}
bool fourier_control(){
    Vec<Row,4> rows{};
    for(int i=0;i<4;i++) for(int j=0;j<3;j++)
        rows[i][j]=std::polar(1.,2.*std::acos(-1.)*i*(j-3)/5.);
    for(int method:{0,1,2}){
        Params p{}; double s=0;
        if(method==1) p[7]=std::log(2./3.);
        else p[4]=-std::log(3.);
        if(cost(row_residual(rows,p,method,&s))>1e-22 || abs(s-1)>1e-12) return false;
    }
    return true;
}
bool solve(Vec<Vec<double,9>,8> &a, Params &step,int dim) {
    for(int i=0;i<dim;i++) {
        int p=i; for(int j=i+1;j<dim;j++) if(abs(a[j][i])>abs(a[p][i])) p=j;
        if(abs(a[p][i])<1e-20) return false;
        std::swap(a[p],a[i]);
        for(int j=i+1;j<dim;j++){
            double f=a[j][i]/a[i][i];
            for(int k=i;k<=dim;k++) a[j][k]-=f*a[i][k];
        }
    }
    for(int i=dim-1;i>=0;i--){
        double f=a[i][dim]; for(int j=i+1;j<dim;j++) f-=a[i][j]*step[j];
        step[i]=f/a[i][i];
    }
    return true;
}
double refine(const Model &m,int sheet,Params &p,int method) {
    int dim=method==2?4:method==1?8:5;
    double damp=1e-2;
    Resid r=evaluate(m,sheet,p,method); double current=cost(r);
    for(int iter=0;iter<100 && current>1e-18;iter++){
        Vec<Resid,8> col{};
        for(int j=0;j<dim;j++){
            Params v=p;
            double h=2e-7*(1+abs(p[j])); v[j]+=h;
            auto rr=evaluate(m,sheet,v,method);
            for(int l=0;l<14;l++) col[j][l]=(rr[l]-r[l])/h;
        }
        Vec<Vec<double,9>,8> normal{};
        for(int i=0;i<dim;i++){
            for(int j=0;j<dim;j++) for(int l=0;l<14;l++) normal[i][j]+=col[i][l]*col[j][l];
            normal[i][i]+=damp*(normal[i][i]+1e-4);
            for(int l=0;l<14;l++) normal[i][dim]-=col[i][l]*r[l];
        }
        Params step{},v=p;
        if(!solve(normal,step,dim)) break;
        for(int j=0;j<dim;j++) v[j]+=step[j];
        bool finite=std::all_of(v.begin()+4,v.begin()+dim,[](double w){return abs(w)<24;}) && std::all_of(v.begin(),v.end(),[](double w){return std::isfinite(w)&&abs(w)<1000;});
        auto rr=finite?evaluate(m,sheet,v,method):r; double next=cost(rr);
        if(next<current){
            p=v; r=rr; current=next; damp=std::max(1e-12,damp*.4);
        }else{
            damp*=5;
            if(damp>1e12) break;
        }
    }
    return current;
}
int main(int argc,char **argv) {
    if(!fourier_control()) return 3;
    int starts=argc>1?std::stoi(argv[1]):2000;
    int seed=argc>2?std::stoi(argv[2]):263191;
    std::string mode=argc>3?argv[3]:"edges";
    int method=mode=="columns"?1:mode=="plane"?2:0;
    std::mt19937_64 rng(seed);
    std::normal_distribution<double> normal;
    std::uniform_real_distribution<double> unit(-1,1);
    auto get=[](){double a,b; std::cin>>a>>b; return C(a,b);};
    std::cout<<std::setprecision(16);
    for(int ti=0;ti<3;ti++){
        Model m; m.a=get(); m.b=get();
        for(auto &r:m.cols) for(C &z:r) z=get();
        for(auto &a:m.cubic) for(auto &r:a) for(C &z:r) z=get();
        if(!std::cin) return 2;
        struct Candidate { double cost; int sheet; Params par; };
        std::vector<Candidate> retained;
        double best=1e20; int hits=0;
        for(int k=0;k<starts;k++){
            int sh=k%2?1:-1;
            double a=exp(2*unit(rng)), b=exp(2*unit(rng));
            Params p{a*normal(rng),a*normal(rng),b*normal(rng),b*normal(rng),4*unit(rng)-1};
            if(method==1) for(int j=4;j<8;j++) p[j]=2*unit(rng);
            double err=refine(m,sh,p,method); best=std::min(best,err);
            if(retained.size()<12 || err<retained.back().cost){
                auto same=std::find_if(retained.begin(),retained.end(),[&](const Candidate &other){
                    if(other.sheet!=sh) return false;
                    for(int j=0;j<4;j++) if(abs(p[j]-other.par[j])>.01*(1+abs(p[j]))) return false;
                    return true;
                });
                if(same==retained.end()) retained.push_back({err,sh,p});
                else if(err<same->cost) *same={err,sh,p};
                std::sort(retained.begin(),retained.end(),[](const Candidate &a,const Candidate &b){return a.cost<b.cost;});
                if(retained.size()>12) retained.pop_back();
            }
            if(err<1e-12){
                hits++;
                double s; evaluate(m,sh,p,method,&s);
                std::cout<<"candidate "<<ti<<" "<<sh;
                for(double z:p) std::cout<<" "<<z;
                std::cout<<" cost "<<err<<" s "<<s<<std::endl;
            }
        }
        std::cout<<"type "<<ti<<" starts "<<starts<<" small residuals "<<hits<<" best cost "<<best<<std::endl;
        for(const auto &c:retained){
            std::cout<<"shortlist "<<ti<<" "<<c.sheet;
            for(double z:c.par) std::cout<<" "<<z;
            std::cout<<" "<<c.cost<<std::endl;
        }
    }
}
