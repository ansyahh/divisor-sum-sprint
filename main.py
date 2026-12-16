import os
from math import gcd, isqrt

# Primes below 1000, sieved once at start-up.
def _sieve(limit=1000):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = b"\x00" * len(flags[i * i :: i])
    return [i for i in range(limit + 1) if flags[i]]

SMALL = _sieve()
# Deterministic Miller-Rabin bases for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n, Brent's cycle search."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = (n % 1000003) + 2 + c
        r = 1
        q = 1
        g = 1
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor_into(n, out):
    """Append prime factors of n (with multiplicity) to out."""
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        # Peel small primes; this also finishes smooth numbers outright.
        for p in SMALL:
            if p * p > v:
                break
            if v % p == 0:
                while v % p == 0:
                    out.append(p)
                    v //= p
                if v == 1:
                    break
        if v == 1:
            continue
        if is_prime(v):
            out.append(v)
            continue
        root = isqrt(v)
        if root * root == v:
            stack.append(root)
            stack.append(root)
            continue
        d = rho(v)
        stack.append(d)
        stack.append(v // d)


def sigma(x, cache):
    hit = cache.get(x)
    if hit is not None:
        return hit
    if x < 2:
        return 1
    facs = []
    factor_into(x, facs)
    facs.sort()
    total = 1
    i = 0
    while i < len(facs):
        p = facs[i]
        term = 1
        power = 1
        while i < len(facs) and facs[i] == p:
            power *= p
            term += power
            i += 1
        total *= term
    cache[x] = total
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    nums = [int(tok) for tok in data[1:]]
    cache = {}
    lines = [str(sigma(x, cache)) for x in nums]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines))
        if lines:
            fh.write("\n")


if __name__ == "__main__":
    main()
