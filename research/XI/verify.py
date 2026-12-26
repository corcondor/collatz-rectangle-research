"""Finite checks for Part XI. Python >=3.10, standard library, no network.

python3 -B verify.py          # compare with results.json
python3 -B verify.py --print  # emit the complete report without modifying files
"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, log2, sqrt
from pathlib import Path


def T(x):
    return (3*x+1)//2 if x & 1 else x//2


def trajectory(m, n):
    out = [m]
    for i in range(n):
        out.append(T(out[-1]))
    return out


def lift(bits):
    """Smallest nonnegative starting residue, using triangular bit flips."""
    a = x = s = 0
    for i, b in enumerate(bits):
        if x % 2 != b:
            a += 1 << i
            x += 3**s
        x = T(x)
        s += b
    return a


def row(bits, q):
    """Only use the observed prefix. Reset to zero, no seed."""
    assert sum(bits) >= q
    M = 3**q
    a = 0
    for b in bits:
        a = ((3**b*a + b)*((M+1)//2)) % M
    return a


def decode(a, b, q, r):
    A, B = 3**q, 1 << r
    z = b + B*((a-b)*pow(B, -1, A) % A)
    assert 0 <= z < A*B and z % A == a and z % B == b
    return z, trajectory(z, r)[-1] % 2


def parity_test():
    tested = transported = 0
    for x in range(0, 1024):
        xs = trajectory(x, 10)
        b = [y%2 for y in xs]
        for length in range(7):
            q = sum(b[:length])
            assert row(b[:length], q) == xs[length] % (3**q)
            for r in range(5):
                a = row(b[:length], q)
                Z, predicted = decode(a, lift(b[length:length+r]), q, r)
                M = (3**q) << r
                assert Z == xs[length] % M
                assert (predicted ^ b[length+r]) == (xs[length]//M) % 2
                tested += 1
                low = lift(b[:length+r])
                assert low == x % (1 << (length+r))
                assert Z == trajectory(low, length)[-1]
                assert x >> (length+r) == xs[length]//M
                transported += 1
    return dict(decoded=tested, full_quotient=transported)


def local(xs, q, r):
    """Direct evaluation of conditional information, independent of first passage."""
    groups = defaultdict(Counter)
    A, B = 3**q, 1 << r
    for x in xs:
        groups[x%A, x%B][x//A%3, x//B%2] += 1
    local_types = []
    D = F(0)
    for group in groups.values():
        n = sum(group.values())
        if n == 1:
            continue
        assert n == 2
        (i, j), (u, v) = sorted(group)
        assert i != u and j != v
        # Both new digits are uniform on two labels and determine one another.
        local_types.append([i,j,u,v])
        D += F(n, len(xs))
    return D, local_types


def passage_test():
    checked = hits = paired = 0
    cases = []
    for m in range(1, 513):
        xs = trajectory(m, 168)
        for q in range(1, 7):
            for r in range(1, 8):
                A, B = 3**q, 1 << r
                M = A*B
                if m >= M:
                    continue
                first = next((t for t,x in enumerate(xs[:161]) if x >= M), None)
                errors = []
                for t, x in enumerate(xs[:161]):
                    _, pred = decode(x%A, x%B, q, r)
                    if pred != xs[t+r]%2:
                        errors.append(t)
                        break
                assert (errors[0] if errors else None) == first
                checked += 1
                if first is None:
                    continue
                hits += 1
                y = xs[first]
                z = y - M
                assert 0 < 2*z < M
                past = xs[:first]
                assert len(set(past)) == first
                found = z in past
                paired += int(found)
                D, types = local(xs[:first+1], q, r)
                assert D == F(2*int(found), first+1)
                assert len(types) == int(found)
                if m == 27 and (q, r) in [(2, 2), (2, 5), (3, 4), (4, 4)]:
                    cases.append(dict(q=q, r=r, M=M, t=first, y=y, z=z,
                                      previous=past.index(z) if found else None,
                                      delta=str(D), distinct_digits=types))
    return dict(intervals=checked, crossings=hits, paired=paired, seed27=cases)


def bernoulli_test():
    # Biased Bernoulli(2/3), exact integer weights. Predictions may overlap.
    N = 12
    trials = []
    for q, r in [(1, 1), (2, 2), (2, 3), (3, 1)]:
        start = 5
        n = N-start-r
        counts = Counter()
        weights = 0
        for word in range(1<<N):
            b = [(word>>i)&1 for i in range(N)]
            x = lift(b)
            xs = trajectory(x, N)
            assert [v%2 for v in xs[:N]] == b
            err = 0
            for t in range(start, N-r):
                if sum(b[:t]) < q:
                    pred = 0
                else:
                    a = row(b[:t], q)
                    assert a == xs[t]%(3**q)
                    _, pred = decode(a, lift(b[t:t+r]), q, r)
                err += pred ^ b[t+r]
            counts[err] += 2**sum(b)
            weights += 2**sum(b)
        assert weights == 3**N
        for k in range(n+1):
            assert F(sum(counts[j] for j in range(k+1)), weights) <= F(
                sum(comb(n,j)*2**(n-j) for j in range(k+1)), 3**n)
        trials.append(dict(q=q, r=r, n=n, success=str(F(counts[0], weights)),
                           bound=str(F(2**n, 3**n))))
    return dict(length=N, words=2**N, settings=trials)


def example():
    # One deterministic comparison with changing roots. Not a test of convergence.
    from random import Random
    rng = Random(8927)
    N = 4096
    b, s = [], 0
    for i in range(N):
        v = int(rng.randrange(3) < 2)
        if 3**(s+v) <= 1 << (i+1):
            v = 1
        s += v
        b.append(v)
    seed = lift(b)
    xs = trajectory(seed, N)
    assert all(x > seed for x in xs[1:]) and [x&1 for x in xs[:-1]] == b
    rows = []
    for div in (46,47):
        d = N//div
        tab = [[0,0],[0,0]]
        for t in range(N//2, N-d):
            assert sum(b[:t]) >= d
            z, pred = decode(xs[t]%3**d, xs[t]%(1<<d), d, d)
            assert z == xs[t]%(6**d) and (pred^b[t+d]) == (xs[t]//(6**d))%2
            tab[pred][b[t+d]] += 1
        (a,c),(u,v) = tab
        n = a+c+u+v
        purity = 1-2*(sqrt(a*v)-sqrt(c*u))**2/n**2
        rows.append(dict(divisor=div,d=d,table=tab,errors=c+u,n=n,
                         purity=round(purity,9)))
    return dict(N=N, ones=s, input_bits=seed.bit_length(), scores=rows)


def overlap_test():
    """All adjacent CRT representatives for the four-step gluing argument."""
    checked = admissible = 0
    seen = Counter()
    for d in range(1,7):
        M = 6**d
        for w in range(6*M):
            W = [w]
            for i in range(3):
                W.append(T(W[-1]) % (6*M))
            D = tuple(y//M for y in W)
            checked += 1
            if any(u%2 for u in D):
                continue
            admissible += 1
            seen[''.join(map(str,D))] += 1
            assert D[2:] == (0,0)
            assert T(W[2]%M) == W[3]%M
    assert set(seen) == {'0000','4000','2400'}
    # Starting at a positive integer, check the entire stitched interval where
    # both scales succeed. The examples below are finite, not p=2/3 witnesses.
    glued = Counter()
    for K in [45,46]:
        for m in [1, 27, 6171, 837799, 2**80-1]:
            xs = trajectory(m, K*22+100)
            bits = [v%2 for v in xs]
            def rep(d,t):
                A = row(bits[:t],d)
                B = lift(bits[t:t+d])
                y,g = decode(A,B,d,d)
                return y,g == bits[t+d]
            for d in range(3,19):
                if sum(bits[:K*(d-1)]) < d+1:
                    continue
                for width in (2*K+2, 2*K-1):
                    success = all(rep(j,t)[1] for j in (d-1,d,d+1)
                                  for t in range(K*j,K*j+width))
                    if not success:
                        continue
                    u = K*d+2
                    a, b = rep(d,u)[0], rep(d+1,u+K)[0]
                    assert trajectory(a,K)[-1] == b
                    assert [v%2 for v in trajectory(a,K)] == bits[u:u+K+1]
                    glued[str(width)] += 1
    assert set(glued) == {'89','91','92','94'}
    return dict(all_states=checked, admissible=admissible,
                difference_paths=dict(seen), segments=dict(glued))


def report():
    assert 3**89 > 2**141 and 3**87 < 2**138
    a = log2(3)
    return dict(boundary=dict(p="2/3",critical=round((2*a-3)/(5*a),12),
                            lower_integer_margin=3**89-2**141,
                            upper_integer_margin=2**138-3**87),
                arithmetic=parity_test(), first_passage=passage_test(),
                independent=bernoulli_test(), finite_example=example(),
                overlap=overlap_test())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    result = report()
    if sys.argv[1:] == ["--print"]:
        print(json.dumps(result,indent=2))
    elif not sys.argv[1:]:
        expected = json.loads(Path(__file__).with_name("results.json").read_text())
        if result != expected:
            raise SystemExit("Results differ. Inspect --print output.")
        print("PASS: CRT, transported quotients, first passages, conditional tables,")
        print("      biased-word enumeration, integer threshold and finite illustration.")
    else:
        raise SystemExit("usage: python3 -B verify.py [--print]")
