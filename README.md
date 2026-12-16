# Divisor Sum Sprint

Fast Python 3.13 entry for the make.fun bounty "Divisor Sum Sprint: Fastest Python".

![make.fun competition](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)
![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/ansyahh/divisor-sum-sprint/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/ansyahh/divisor-sum-sprint/reward.svg)

Bounty: https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3

`main.py` reads up to 128 integers below 2^62 from `/input/<id>.in` and writes the
sum of all positive divisors of each to `/output/<id>.out`. It peels small prime
factors by trial division, decides primality with a deterministic Miller-Rabin
test for 64-bit integers, splits hard composites with Pollard's rho (Brent's
cycle search, batched gcd), handles perfect squares via integer square root,
and builds sigma from the prime factorisation.
