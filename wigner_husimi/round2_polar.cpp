// Polar-cell reductions. fenv is restored before returning to Python.
#include <algorithm>
#include <cfenv>
#include <cmath>
#include <limits>
#pragma STDC FENV_ACCESS ON

struct Rounding {
    int old = std::fegetround();
    bool ok = (old >= 0 && std::fesetround(FE_UPWARD) == 0);
    ~Rounding() { std::fesetround(old); }
};
static double nan_result() { return std::numeric_limits<double>::quiet_NaN(); }

extern "C" int rounding_test() {
    Rounding mode;
    volatile double one=1, tiny=0x1p-54;
    if (!(mode.ok && one+tiny>one && -one+tiny>-one && -one-tiny==-one)) return 0;
    volatile double two=2, ten=10, inc=0x1.0000000000001p0;
    volatile double root_up=std::sqrt(two), div_up=one/ten, prod_up=inc*inc;
    if(std::fesetround(FE_DOWNWARD)!=0) return 0;
    return std::sqrt(two)<root_up && one/ten<div_up && inc*inc<prod_up;
}

// Bounds for a complex disk centered at a specified binary64 point.
// Only sector candidates from the matrix test need this second evaluation.
struct Interval { double lo,hi; };
static Interval times(Interval a,double b) {
    return b>=0 ? Interval{-((-a.lo)*b),a.hi*b} : Interval{-((-a.hi)*b),a.lo*b};
}
static Interval plus(Interval a,Interval b) {return {-((-a.lo)-b.lo),a.hi+b.hi};}
static Interval minus(Interval a,Interval b) {return {-((-a.lo)+b.hi),a.hi-b.lo};}
struct CI { Interval re,im; };
static CI advance(CI a,double x,double y,double re,double im) {
    return {plus(minus(times(a.re,x),times(a.im,y)),{re,re}),
            plus(plus(times(a.re,y),times(a.im,x)),{im,im})};
}
static double far(Interval a) {return std::max(-a.lo,a.hi);}
static double near0(Interval a) {return std::max(0.,std::max(a.lo,-a.hi));}
static double square_down(double x) {return -((-x)*x);}

static double negative_cap(const double *p,int d,const double *disk) {
    // Taylor coefficients t[k]=P^(k)(center)/k!, simultaneous Horner.
    CI t[4]={};
    for(int j=d;j>=0;--j) {
        for(int k=d-j;k>=1;--k) {
            CI u=advance(t[k],disk[0],disk[1],0,0);
            t[k]={plus(u.re,t[k-1].re),plus(u.im,t[k-1].im)};
        }
        t[0]=advance(t[0],disk[0],disk[1],p[2*j],p[2*j+1]);
    }
    double upper[4],lower2[4];
    for(int j=0;j<=d;++j) {
        double x=far(t[j].re),y=far(t[j].im);
        upper[j]=std::sqrt(x*x+y*y);
        x=near0(t[j].re); y=near0(t[j].im);
        lower2[j]=-((-square_down(x))-square_down(y));
    }
    // For even k bound |t[k](z)|^2 below using
    // |u+v|^2 >= |u|^2 - 2|u||v|. Odd k use the upper disk bound.
    constexpr int choose[4][4]={{1,0,0,0},{1,1,0,0},{1,2,1,0},{1,3,3,1}};
    constexpr int factorial[4]={1,1,2,6};
    double cap=0;
    for(int k=0;k<=d;++k) {
        double err=0;
        for(int j=d;j>k;--j) err=(err+choose[j][k]*upper[j])*disk[2];
        if(k%2) {
            double a=upper[k]+err;
            cap+=factorial[k]*(a*a);
        } else {
            double neg=std::min(0.,2*upper[k]*err-lower2[k]);
            cap+=factorial[k]*neg;
        }
    }
    return cap;
}

// For each basis function the row stores [lo,hi] for its sector range,
// then [lo,hi] for its conditional mean. q is exactly representable.
// w is an upper bound for the cell mass.
extern "C" double neg_cells(int cells, int terms, const double *table,
                             const double *w, const double *q, const double *p, int degree, const double *disk) {
    Rounding mode;
    if (!mode.ok || degree<0 || degree>3) return nan_result();
    double integral=0;
    for (int i=0;i<cells;++i) {
        const double *s=table+4*terms*i;
        double minus_lo=0,hi=0;
        for(int j=0;j<terms;++j,s+=4) {
            double t=q[j];
            minus_lo+=(-t)*(t>=0?s[0]:s[1]);
            hi+=t*(t>=0?s[1]:s[0]);
        }
        if (minus_lo<=0) continue;
        minus_lo=std::min(minus_lo,negative_cap(p,degree,disk+3*i));
        if (minus_lo<=0) continue;
        s=table+4*terms*i;
        double minus_mean=0;
        for(int j=0;j<terms;++j,s+=4) {
            double t=q[j];
            minus_mean+=(-t)*(t>=0?s[2]:s[3]);
        }
        double bound=std::max(0.,minus_mean);
        if (hi>0) {
            // Denominator is rounded DOWN, numerator UP.
            double denom=-((-hi)-minus_lo);
            if (!(denom>0)) return nan_result();
            bound=std::min(minus_lo,minus_lo*(std::max(0.,hi+minus_mean)/denom));
        }
        integral+=w[i]*bound;
    }
    return integral;
}

// Arbitrary phase proposed at each sector, then rigorously normalized.
// For each monomial: [lo,hi] of the real/imaginary mass-weighted integral.
// Return lower/upper bounds on each real support-plane coefficient.
extern "C" int plane_cells(int cells, int degree, const double *basis,
                           const double *p, double *out) {
    Rounding mode;
    if (!mode.ok) return 0;
    int n=2*(degree+1);
    std::fill(out,out+2*n,0.);
    for(int i=0;i<cells;++i) {
        const double *s=basis+2*n*i;
        double x=0,y=0;
        for(int j=0;j<n;j+=2) {
            double re=s[2*j],im=s[2*j+2];
            x+=p[j]*re-p[j+1]*im;
            y+=p[j]*im+p[j+1]*re;
        }
        double mag=std::sqrt(x*x+y*y);
        if (!(mag>0)) continue;
        // Magnitudes of both components rounded DOWN.
        double a=std::copysign(-(-std::abs(x)/mag),x);
        double b=std::copysign(-(-std::abs(y)/mag),y);
        if (!std::isfinite(a) || !std::isfinite(b)) return 0;
        for(int j=0;j<n;j+=2) {
            double l=s[2*j],u=s[2*j+1],v=s[2*j+2],w=s[2*j+3];
            // Plane coefficients are a*Re+b*Im and b*Re-a*Im.
            out[2*j]+=(-a)*(a>=0?l:u)+(-b)*(b>=0?v:w);
            out[2*j+1]+=a*(a>=0?u:l)+b*(b>=0?w:v);
            out[2*j+2]+=(-b)*(b>=0?l:u)+a*(a>=0?w:v);
            out[2*j+3]+=b*(b>=0?u:l)+(-a)*(a>=0?v:w);
        }
    }
    for(int j=0;j<n;++j) out[2*j]=-out[2*j];
    return 1;
}

// Bernstein coefficients already include their positive integration weights.
// Accumulate each possible negative coefficient with rounding toward +infinity.
extern "C" double bern_negative(int n,int k,const double *table,const double *coef) {
    Rounding mode;
    if(!mode.ok) return nan_result();
    double total=0;
    for(int i=0;i<n;++i) {
        double v=0;
        for(int j=0;j<k;++j) {
            double t=-coef[j];
            v+=t*table[(2*j+(t>=0))*n+i];
        }
        total+=std::max(0.,v);
    }
    return total;
}

extern "C" double bern_box(int n,int k,const double *table,const double *lo,const double *hi) {
    Rounding mode;
    if(!mode.ok) return nan_result();
    double total=0;
    for(int i=0;i<n;++i) {
        double v=0;
        for(int j=0;j<k;++j) {
            double a=table[2*j*n+i],b=table[(2*j+1)*n+i];
            double t=-lo[j],u=-hi[j];
            if(a>=0) v+=t*(t>=0?b:a);
            else if(b<=0) v+=u*(u>=0?b:a);
            else v+=std::max(u*a,t*b);
        }
        total+=std::max(0.,v);
    }
    return total;
}
