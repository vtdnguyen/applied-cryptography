#!/usr/bin/env python3

from Crypto.Util.number import getPrime, bytes_to_long, inverse
from random import getrandbits
from math import gcd

# FLAG = b"crypto{?????????????????????????????????????}"

# m = bytes_to_long(FLAG)

# def get_huge_RSA():
#     p = getPrime(1024)
#     q = getPrime(1024)
#     N = p*q
#     phi = (p-1)*(q-1)
#     while True:
#         d = getrandbits(512)
#         if (3*d)**4 > N and gcd(d,phi) == 1:
#             e = inverse(d, phi)
#             break
#     return N,e

# N, e = get_huge_RSA()
# c = pow(m, e, N)

# print(f'N = {hex(N)}')
# print(f'e = {hex(e)}')
# print(f'c = {hex(c)}')

from readfile import read_params
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

N, e, c = read_params('stillbig.txt')

#Have factors, now compute d

print(N)
print(e)
print(c)