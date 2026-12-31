"""Exact finite checks for the formulas for truncated means."""
from math import comb
from fractions import Fraction as Q


def moments(a, r):
    row = a[:r+1]
    mass = sum(row)
    mean = Q(sum(j*w for j, w in enumerate(row)), mass)
    second = Q(sum(j*j*w for j, w in enumerate(row)), mass)
    return mass, mean / r, second - mean**2


def require(condition, case):
    if not condition:
        raise ArithmeticError(case)


def check():
    count = tails = 0
    for n in range(1, 81):
        for u, v in [(1, 3), (1, 2), (3, 4)]:
            p = Q(u, v)
            a = [comb(n, j)*u**j*(v-u)**(n-j) for j in range(n+1)]
            for r in range(1, n+11):
                s, f, variance = moments(a, r)
                t, g, _ = moments(a, r+1)
                gap = s*variance / ((1-p)*r*(r+1)*t)
                require(f-g == gap > 0, (n, p, r))
                if r < n:
                    q = 1-p
                    mu = r*f
                    m = n-mu
                    x = n-r-1
                    require(variance == n*q-q*m+(n*q-m)*(m-x-1), (n,p,r))
                    require(n*p-mu == q*(r+1)*a[r+1]/s, (n,p,r))
                    require((r+1)*g*t == s*mu+(r+1)*a[r+1], (n,p,r))
                count += 1
                if r >= n:
                    require(gap == n*p / (r*(r+1)), (n, p, r))
                    tails += 1
    print(f"Binomial gaps: {count} exact comparisons including {tails} tail cases.")
    for z in range(1, 81):
        b = Q(comb(2*z, z), 4**z)
        endpoints = []
        for n in (2*z, 2*z+1):
            row = [comb(n, j) for j in range(n+1)]
            endpoints.append(moments(row, z)[1])
        even, odd = endpoints
        require(even == 1/(1+b) and odd == Q(2*z+1, 2*z)*(1-b), z)
        require(odd > even, z)
    print("Both central values and their strict ordering hold for 1 <= z <= 80.")


def higher():
    count = ties = 0
    rows = [[comb(n, j)*2**j for j in range(n+1)] for n in range(1, 21)]
    rows += [[Q(1, 2**j) for j in range(23)], [1]*23, [2**j for j in range(23)]]
    for i, row in enumerate(rows):
        a = row + [0]
        for r in range(1, 22):
            js = range(min(r+1, len(row)))
            s, t = sum(a[:r+1]), sum(a[:r+2])
            h = [j-Q((j+1)*a[j+1], a[j]) for j in js]
            monotone = all(x <= y for x, y in zip(h, h[1:]))
            for d in range(1, r+1):
                left = Q(sum(comb(j,d)*a[j] for j in js), s*comb(r,d))
                right = Q(sum(comb(j,d)*w for j,w in enumerate(a[:r+2])), t*comb(r+1,d))
                cov = Q(sum(a[j]*h[j]*(comb(j,d)-left*comb(r,d)) for j in js), s)
                gap = left-right
                require(gap == Q(s, (r+1)*t*comb(r,d))*cov, (i,r,d))
                if monotone:
                    strict = d < len(js) and h[0] < h[-1]
                    require(gap >= 0 and (gap > 0) == strict, (i,r,d))
                    ties += (gap == 0)
                count += 1
    print(f"Factorial moment gaps: {count} exact comparisons including {ties} monotone ties.")


if __name__ == "__main__":
    check()
    higher()
