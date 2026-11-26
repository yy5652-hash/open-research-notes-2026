"""Closed-box Husimi surplus and negativity bounds for the constant-leading chart."""
from math import factorial,comb
from flint import acb as C, arb as A, ctx
from round2_verify import modulus_floor, odd_tail, pois
ctx.prec=224
ZERO=A(0)
ONE=A(1)


def local_constants():
    # R=h/s. Positivity inside, and 2K <= C*s²*exp(-h²/(2s²)) outside.
    s,h=ONE/32,A(3)/8
    y=h*h/(2*s*s)
    lower=1-sum(h**i for i in range(1,5))
    deriv=[sum(factorial(i)//factorial(i-k)*h**(i-k) for i in range(k,5)) for k in (1,3)]
    if not lower**2>s*s*deriv[0]**2+s**6*deriv[1]**2/6: raise ArithmeticError('interior')
    scaled=ZERO
    for k in (1,3):
        for i in range(k,5):
            j=i-k
            scaled+=2*(factorial(i)//factorial(j))**2*2**j*factorial(j)/A(factorial(k))*sum(
                s**(2*(i-l)-2)*(h*h/2)**l/factorial(l) for l in range(j+1))
    U=sum(2**j*factorial(j)*s**(2*j) for j in range(5))
    if not(U<2 and y>4 and scaled*(-y).exp()*2**27<s**8):raise ArithmeticError('local tail')


def analytic(box,negative):
    p=[C(1)]
    for k in range(1,5):
        p.append(C(*[A(lo).union(A(hi)) for lo,hi in box[2*k:2*k+2]]))
    mag=[abs(z).upper() for z in p]
    if all(mag[k]<=(ONE/32)**k for k in range(1,5)):return 1
    if mag[2]>ONE/2 or mag[3]>ONE/4 or mag[4]>ONE/8:return 0
    norm=sum(factorial(i)*v**2 for i,v in enumerate(mag)).upper()
    H=ZERO
    for k in range(7):
        coeff=sum((j*(j-1)-i*j)*p[i]*p[j] for i in range(5) for j in range(5) if i+j==k+2)
        H=max(H,(modulus_floor(coeff)*(ONE+A(k)/2).gamma()).lower())
    # The coefficient-recurrence argument gives a simultaneous curvature
    # bound, even when every individual interval coefficient straddles zero.
    if all(value<=1 for value in mag[1:]):
        s_lower=max(modulus_floor(p[i]).root(i).lower() for i in range(1,5))
        H=max(H,(s_lower**5/4096).lower())
    t=min(ONE,(H/(2*norm)).lower())
    gain=(t*H-t*t*norm).lower()
    def stable(R):
        a=[z*R**i for i,z in enumerate(p)]
        while len(a)>1:
            if not abs(a[-1])<abs(a[0]):return False
            a=[a[0].conjugate()*x-a[-1]*y.conjugate() for x,y in zip(a[:-1],a[:0:-1])]
        return True
    lo,hi=0.,64.
    for _ in range(9):
        mid=(lo+hi)/2
        if stable(A(mid)):lo=mid
        else:hi=mid
    R=A(lo)
    loss=None
    sep=A(33)/8
    if R>sep:
        loss=2*odd_tail([C(v) for v in mag],(R-sep)**2/2)
        if gain>loss:return 2
    if R>0:
        h=[C(1)]
        g=ONE
        T=sos=ZERO
        y=R*R/2
        for k in range(1,8):
            pk=p[k] if k<=4 else C(0)
            h.append((pk-sum(h[j]*h[k-j] for j in range(1,k)))/2)
            u=(2**k*factorial(k))*abs(h[k]).upper()**2
            g+=u
            T+=u*pois(y,k-1)
            sos+=sum(2**k*factorial(i)*factorial(k-i)*modulus_floor(
                h[i]*h[k-i]-pk*comb(k,i)/2**k)**2 for i in range(k+1))
            if k>=4:
                beyond=sum(2**(i+j)*factorial(i)*factorial(j)*modulus_floor(h[i])**2*
                           modulus_floor(h[j])**2 for i in range(k+1) for j in range(k+1) if i+j>k)
                gain=max(gain,(sos+beyond-2*g*(-y).exp()*T).lower())
    if loss is not None and gain>loss:return 3
    if gain>0:
        for bound in negative:
            if gain>2*bound(p):return 4
    return 0


if __name__=='__main__':
    local_constants()
    sep=A(33)/8
    if not 16/sep**2+96/sep**6<1:raise ArithmeticError('quartic root clearance')
    print('PASS quartic local constants')
