"""List-transversal induction for disjoint orthogonal triples with one cross edge per pair."""
from functools import cache
from itertools import product


@cache
def always_extends(sizes):
    if not sizes:
        return True
    if sizes[0] == 0:
        return False
    for size in set(sizes):
        other = list(sizes)
        other.remove(size)
        # Between this list and any other list at most one pair is forbidden.
        # Assign unused constraints arbitrarily; this only shrinks the remaining lists.
        for assignment in product(range(size), repeat=len(other)):
            if all(not always_extends(tuple(sorted(d-int(v==choice) for d,v in zip(other,assignment))))
                   for choice in range(size)):
                break
        else:
            return True
    return False


def six_triangles(adj):
    if len(adj)!=18 or any(nb.bit_count()!=2 for nb in adj):
        return False
    for nb in adj:
        a=(nb & -nb).bit_length()-1
        if not adj[a]&nb:
            return False
    return always_extends((2,3,3,3,3,3))


if __name__=='__main__':
    print(always_extends((2,3,3,3,3,3)))
