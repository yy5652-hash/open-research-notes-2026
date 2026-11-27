"""Independent exact Fourier tight-frame checks over Z[zeta_5]."""
ZERO=(0,0,0,0)
ONE=(1,0,0,0)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(a,b):
    c=[0]*5
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            c[(j+k)%5]+=x*y
    return tuple(x-c[4] for x in c[:4])


def real_sign(a):
    # A real canonical residue is A+C(zeta^2+zeta^3). Twice this is X+Y sqrt(5).
    assert a[1]==0 and a[2]==a[3]
    x,y=2*a[0]-a[2],-a[2]
    def sign(v):
        return (v>0)-(v<0)
    if x*y>=0:return sign(x+y)
    return sign(x)*sign(x*x-5*y*y)


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def perm(mat):
    # Ryser inclusion-exclusion, independent of the round-two subset DP.
    n=len(mat)
    ans=ZERO
    for mask in range(1,1<<n):
        val=ONE
        for row in mat:
            subtotal=ZERO
            for j,x in enumerate(row):
                if mask & (1<<j):subtotal=add(subtotal,x)
            val=mul(val,subtotal)
        ans=(add if (n-mask.bit_count())%2==0 else sub)(ans,val)
    return ans


def run():
    omega=(0,0,0,-1)  # -zeta^3 = exp(pi i/5)
    powers=[ONE]
    for _ in range(10):powers.append(mul(powers[-1],omega))
    assert powers[5]==(-1,0,0,0) and powers[10]==ONE
    order=[0,2,1,4,3,7,5,8,6,9]
    for r in range(5,11):
        lookup=[]
        for delta in range(10):
            x=ZERO
            for k in range(r):x=add(x,powers[k*delta%10])
            lookup.append(x)
        a=[[lookup[(j-i)%10] for j in order] for i in order]
        p=[[add(mul(a[i][j],a[i+1][j+1]),mul(a[i][j+1],a[i+1][j]))
            for j in range(0,10,2)] for i in range(0,10,2)]
        cos=[mul(a[i][i+1],a[i+1][i]) for i in range(0,10,2)]
        assert all(real_sign(sub((144*r*r,0,0,0),mul((625,0,0,0),s)))>0 for s in cos)
        if r in (5,6):assert len(set(cos))>1
        fine=perm(a);out=perm(p)
        delta=sub(fine,out)
        assert real_sign(delta)==int(r!=10)
        print('Fourier rank',r,'twice unnormalized gap (rational and sqrt(5) coefficients)',
              2*delta[0]-delta[2],-delta[2])


if __name__=='__main__':
    run()
