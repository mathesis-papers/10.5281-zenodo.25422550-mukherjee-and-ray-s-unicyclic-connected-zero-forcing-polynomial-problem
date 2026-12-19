"""Exact coefficient comparison. Python 3.9+ standard library."""
from itertools import product
from functools import cache

# A rooted tree is a sorted tuple of child trees. A cycle is a tuple of trees.
@cache
def trees(n):
    def forest(left, low):
        if not left:
            yield ()
        for size in range(1, left+1):
            for t in trees(size):
                if t >= low:
                    for rest in forest(left-size, t):
                        yield (t,)+rest
    return tuple(forest(n-1, ()))

def cycles(n, m):
    if not m:
        if not n:
            yield ()
        return
    for size in range(1, n-m+2):
        for t in trees(size):
            for rest in cycles(n-size, m-1):
                yield (t,)+rest

def graphs(n):
    for m in range(3,n+1):
        for c in cycles(n,m):
            if all(c <= d[i:]+d[:i] for d in (c,c[::-1]) for i in range(m)):
                yield c

def adjacency(c):
    a = []
    def grow(t):
        v = len(a)
        a.append(0)
        for child in t:
            w = grow(child)
            a[v] |= 1 << w
            a[w] |= 1 << v
        return v
    cycle = list(map(grow, c))
    for v,w in zip(cycle, cycle[1:]+cycle[:1]):
        a[v] |= 1 << w
        a[w] |= 1 << v
    return a

def direct(a):
    full = (1 << len(a))-1
    answer = [0]*(len(a)+1)
    for s in range(1,full+1):
        seen = todo = s & -s
        while todo:
            bit = todo & -todo
            new = a[bit.bit_length()-1] & s & ~seen
            todo = (todo ^ bit) | new
            seen |= new
        if seen != s:
            continue
        while seen != full:
            for v,neighbors in enumerate(a):
                white = neighbors & ~seen
                if (seen >> v) & 1 and white and white & (white-1) == 0:
                    seen |= white
                    break
            else:
                break
        if seen == full:
            answer[bin(s).count('1')] += 1
    return tuple(answer)

def add(a,b):
    if len(b)>len(a):
        a,b=b,a
    return tuple(x+y for x,y in zip(a,b))+a[len(b):]

def mul(*polys):
    acc = (1,)
    for b in polys:
        if not b:
            return ()
        result = [0]*(len(acc)+len(b)-1)
        for i,x in enumerate(acc):
            for j,y in enumerate(b):
                result[i+j] += x*y
        acc = tuple(result)
    return acc

@cache
def state(t):
    children = [state(s) for s in t]
    factors = [add(a,b) for a,b,_ in children]
    a = mul((0,1), *factors)
    b = ()
    for i,(_,_,path) in enumerate(children):
        if path:
            b = add(b, mul((0,1), *factors[:i], *factors[i+1:]))
    return a,b, len(t)<=1 and all(s[2] for s in children)

def formula(c):
    m = len(c)
    f = [state(t) for t in c]
    total = [add(a,b) for a,b,_ in f]
    z = mul(*total)
    for start in range(m):
        for g in range(1,m-1):
            indices = [(start+j)%m for j in range(m)]
            gap = indices[1:g+1]
            if not all(f[i][2] for i in gap):
                continue
            for l,r in product(range(2),repeat=2):
                marks = [j for j,i in enumerate(gap,1) if c[i]]
                if l:
                    marks.append(0)
                if r:
                    marks.append(g+1)
                if marks and max(marks)-min(marks)>1:
                    continue
                z = add(z,mul(f[start][l], f[indices[g+1]][r],
                              *(total[i] for i in indices[g+2:])))
    return z

if __name__ == '__main__':
    for n in range(3,11):
        count = 0
        groups = {}
        for c in graphs(n):
            adj = adjacency(c)
            z = direct(adj)
            if z != formula(c) or z != formula(c[::-1]):
                raise ValueError((c,z))
            p = sum(bin(row).count('1') == 1 for row in adj)
            if p:
                groups.setdefault(p, set()).add(z)
            if p == 1:
                peak = z.index(max(z))
                if list(z[:peak]) != sorted(z[:peak]) or list(z[peak:]) != sorted(z[peak:], reverse=True):
                    raise ValueError(("unimodality",c,z))
            count += 1
        for p, group in groups.items():
            least = tuple(map(min,zip(*group))) in group
            greatest = tuple(map(max,zip(*group))) in group
            if (least,greatest) != (p == 1,p == 1 and n <= 6):
                raise ValueError((n,p,least,greatest))
        print(f"Order {n}: {count} graphs agree in both orientations")
    print("All positive leaf counts agree with Theorem 2 and all one-leaf vectors are unimodal.")
    print("Two triangles with two leaves, together and apart")
    for c in [((), (), ((), ())), ((), ((),), ((),))]:
        print(direct(adjacency(c)))
    print("5-cycle with a pendant path of length two")
    print(direct(adjacency(((), (), (), (), (((),),)))))
