"""Exact integer checks for round seven. Run with assertions enabled."""
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import prod
from random import Random
from typing import NamedTuple


class Z(NamedTuple):
    re: int
    im: int = 0

    def __add__(self, other):
        return Z(self.re + other.re, self.im + other.im)

    def __mul__(self, other):
        return Z(self.re * other.re - self.im * other.im,
                 self.re * other.im + self.im * other.re)

    def conj(self):
        return Z(self.re, -self.im)

    def norm(self):
        return self.re**2 + self.im**2

    def real(self):
        assert self.im == 0
        return self.re


ZERO, ONE = Z(0), Z(1)


def permutation_sum(matrix):
    return sum((prod((matrix[i][j] for i, j in enumerate(p)), start=ONE)
                for p in permutations(range(len(matrix)))), ZERO)


def minor_function(matrix):
    @cache
    def per(rows, cols):
        if not rows:
            return ONE
        bit = rows & -rows
        i = bit.bit_length() - 1
        result = ZERO
        left = cols
        while left:
            col = left & -left
            result += matrix[i][col.bit_length()-1] * per(rows ^ bit, cols ^ col)
            left ^= col
        return result
    return per


def packet_matrix(matrix, packets):
    return [[matrix[a][c]*matrix[b][d] + matrix[a][d]*matrix[b][c]
             for c, d in packets] for a, b in packets]


PAIRS = [(i, i+5) for i in range(5)]


def full_pair(matrix, packets=PAIRS):
    n = len(matrix)
    mask = (1 << n)-1
    return (minor_function(matrix)(mask, mask).real(),
            permutation_sum(packet_matrix(matrix, packets)).real())


def layer_gram(cross, diag):
    n = len(cross)
    matrix = [[Z(diag * (i == j)) for j in range(2*n)] for i in range(2*n)]
    for i in range(n):
        for j in range(n):
            matrix[i][n+j] = cross[i][j]
            matrix[n+j][i] = cross[i][j].conj()
    return matrix


def sum_squared_subpermanents(cross, diag):
    n = len(cross)
    result = 0
    for k in range(n+1):
        for rows in combinations(range(n), k):
            for cols in combinations(range(n), k):
                sub = [[cross[i][j] for j in cols] for i in rows]
                result += diag**(2*(n-k)) * permutation_sum(sub).norm()
    return result


def one_exchange(matrix, subset, per):
    """Constant and linear coefficients in squared cross-block amplitude."""
    left = set(subset)
    right = set(range(len(matrix))) - left
    rows = sum(1 << i for i in left)
    cols = sum(1 << j for j in right)
    first = ZERO
    for i in left:
        for k in left:
            bminor = per(rows ^ (1 << i), rows ^ (1 << k))
            for j in right:
                for h in right:
                    dminor = per(cols ^ (1 << h), cols ^ (1 << j))
                    first += matrix[i][j]*matrix[h][k]*bminor*dminor
    return (per(rows, rows)*per(cols, cols)).real(), first.real()


def audit_layers():
    rng = Random(710)
    best = None
    for trial in range(32):
        cross = [[Z(rng.randrange(-3, 4), 0 if trial < 16 else rng.randrange(-3, 4))
                  for j in range(5)] for i in range(5)]
        # The maximum absolute row/column sum bounds the operator norm.
        size = max(sum(abs(z.re)+abs(z.im) for z in row)
                   for row in [*cross, *zip(*cross)])
        matrix = layer_gram(cross, size)
        fine, coarse = full_pair(matrix)
        assert fine == sum_squared_subpermanents(cross, size) and fine > coarse
        best = min(best or Fraction(fine, coarse), Fraction(fine, coarse))
    print("32 rational contraction probes; min ratio", best)


def rank_seven_cross():
    # C = H diag(6,6i,-6,3,2i) H P / 150, H=5I-2J.
    h = [[5*(i == j)-2 for j in range(5)] for i in range(5)]
    diag = [Z(6), Z(0, 6), Z(-6), Z(3), Z(0, 2)]
    order = [1, 4, 0, 2, 3]
    return [[sum((Z(h[i][k]*h[k][j])*diag[k] for k in range(5)), ZERO)
             for j in order] for i in range(5)]


def rank_seven():
    cross = rank_seven_cross()
    matrix = layer_gram(cross, 150)
    fine, coarse = full_pair(matrix)
    assert fine == sum_squared_subpermanents(cross, 150)
    assert all(z.norm() for row in cross for z in row)
    max_angle = Fraction(max(cross[i][i].norm() for i in range(5)),150**2)
    assert max_angle < Fraction(144,625)
    deletions = []
    for k in range(5):
        keep = [i for i in range(5) if i != k]
        sub = [[cross[i][j] for j in keep] for i in keep]
        packet = packet_matrix(layer_gram(sub,150), [(i,i+4) for i in range(4)])
        deletions.append(Fraction(sum_squared_subpermanents(sub,150),
                                  permutation_sum(packet).real()))
    assert max(deletions) < 5 and fine > coarse
    print("rank seven max c^2", max_angle, "ratio", Fraction(fine, coarse),
          "max deletion", max(deletions))


def audit_bipartite_packets():
    rng = Random(711)
    # Includes p=3, q=4. Distinct planes on each side are orthogonal.
    for p, q in [(2,3), (3,3), (3,4)]:
        packets = [(2*i, 2*i+1) for i in range(p+q)]
        n = 2*len(packets)
        matrix = [[Z(60*(i == j)) for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(i+1, n):
                if i//2 == j//2 or i < 2*p <= j:
                    z = Z(rng.randrange(1,4),rng.randrange(-2,3))
                    matrix[i][j], matrix[j][i] = z, z.conj()
        assert all(sum(abs(z.re)+abs(z.im) for j,z in enumerate(row) if j!=i)<60
                   for i,row in enumerate(matrix))
        gram = packet_matrix(matrix, packets)
        den = prod(gram[i][i].real() for i in range(p+q))
        mass = sum((Fraction(gram[i][j].norm(),gram[i][i].real()*gram[j][j].real())
                    for i in range(p) for j in range(p,p+q)), Fraction())
        fine, coarse = full_pair(matrix, packets)
        low = 1+3*mass
        high = 1+Fraction(2**p-1,p)*mass
        assert Fraction(fine,den) >= low > high >= Fraction(coarse,den)
    print("packet bipartitions (2,3), (3,3), (3,4) passed both bounds")


def higher_degrees():
    for k in (3, 4):
        # Four k-atom packets, groups (0,1) versus (2,3), complex cross blocks.
        size = 4*k
        rng = Random(7100+k)
        m = [[Z(80*(i==j)) for j in range(size)] for i in range(size)]
        for i in range(size):
            for j in range(i+1,size):
                if i//k==j//k or i<2*k<=j:
                    z = Z(rng.randrange(1,4),rng.randrange(-2,3))
                    m[i][j],m[j][i] = z,z.conj()
        assert all(sum(abs(z.re)+abs(z.im) for j,z in enumerate(row) if j!=i)<80
                   for i,row in enumerate(m))
        blocks=[range(i*k,(i+1)*k) for i in range(4)]
        packet=[[permutation_sum([[m[i][j] for j in b] for i in a]) for b in blocks]
                for a in blocks]
        norm=prod(packet[i][i].real() for i in range(4))
        mass=sum(Fraction(packet[i][j].norm(),packet[i][i].real()*packet[j][j].real())
                 for i in range(2) for j in (2,3))
        mask=(1<<size)-1
        fine=minor_function(m)(mask,mask).real()
        assert Fraction(fine,norm)>=1+(2**k-1)*mass
        assert 1+Fraction(3,2)*mass>=Fraction(permutation_sum(packet).real(),norm)
    print("cubic and quartic packet bounds passed")


def referee_direction():
    from codex_round6_deletion import core_from_seed
    rows = [[Z(*v) for v in row] for row in core_from_seed(8)]
    for i in range(8):
        rows[i][i] = Z(6)
    rows += rows[:2]
    m = [[sum((x.conj()*y for x,y in zip(u,v)),ZERO) for v in rows] for u in rows]
    p = packet_matrix(m, [(i,i+1) for i in range(0,10,2)])
    fine_core = minor_function(m)(255,255).real()
    negative = fine_core*p[0][0].real()-permutation_sum(p).real()
    assert negative == -2845510056685440
    print("referee semidefinite test direction",negative)


def odd_cycle():
    matrix = [[Z(4*(i==j)) for j in range(10)] for i in range(10)]
    for i,j,v in [(0,1,-1),(0,7,2),(1,7,2)]:
        matrix[i][j] = matrix[j][i] = Z(v)
    f,c = full_pair(matrix)
    assert Fraction(f,4**10)==Fraction(23,16) and c==4**10
    print("one same-layer edge: fine 23/16, coarse 1, orthonormal estimate 3/2")


def general_probes():
    rng = Random(712)
    passing = total = 0
    weakest = None
    for rank in range(5,9):
        for trial in range(12):
            atoms = [[Z(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(rank)]
                     for _ in range(10)]
            for i in range(rank):
                atoms[i][i:] = [Z(4)]+[ZERO]*(rank-i-1)
            matrix = [[sum((x.conj()*y for x,y in zip(u,v)),ZERO) for v in atoms]
                      for u in atoms]
            if any(625*matrix[i][j].norm() >= 144*matrix[i][i].re*matrix[j][j].re
                   for i,j in PAIRS):
                continue
            per = minor_function(matrix)
            coarse = permutation_sum(packet_matrix(matrix, PAIRS)).real()
            fine = per(1023,1023).real()
            lower = 0
            for i,j in combinations(range(5),2):
                base, exchange = one_exchange(matrix, (*PAIRS[i],*PAIRS[j]), per)
                assert exchange >= 0 and base+exchange <= fine
                lower = max(lower, base+exchange)
            total += 1
            passing += lower >= coarse
            ratio = Fraction(lower, coarse)
            weakest = min(weakest or ratio, ratio)
            assert fine >= coarse
    print("general exact two-versus-three cut test:", passing,"of",total,
          "angle-filtered inputs; min max-cut lower/coarse",weakest)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit_layers()
    rank_seven()
    audit_bipartite_packets()
    higher_degrees()
    referee_direction()
    odd_cycle()
    general_probes()
