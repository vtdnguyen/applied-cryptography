from readfile import read_params
import owiener


# Since e is large, it might be possible to easily find d.
# It's an oversimplification, but e and d can often have
# an inverse relationship wrt. their size, where when one
# is relatively small, then the other is relatively large.
# If d is small, then we can find it using Weiner's attack:
# https://en.wikipedia.org/wiki/Wiener%27s_attack


# print(f"n = {n.bit_length()}")
# print(f"e = {e.bit_length()}")
# print(f"ct = {ct.bit_length()}")
# n = 2048
# e = 2048
# ct = 2046

from gmpy2 import iroot
from Crypto.Util.number import long_to_bytes
from fractions import Fraction

path = 'output_everthingbig.txt'

n, e, ct = read_params(path)
d = owiener.attack(e, n)

if d:
    pt = long_to_bytes(pow(ct, d, n))
    print(pt)