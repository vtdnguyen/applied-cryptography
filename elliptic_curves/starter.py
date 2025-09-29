from Crypto.Util.number import inverse
from hashlib import sha1

def sum(P, Q, E):
    O = (0, 0)
    if P == O: return Q
    elif Q == O: return P
    else:
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2 and y1 == -y2: return O
        Ea, Ep = E['a'], E['p']
        if P != Q:
            k = ((y2 - y1) * inverse(x2 - x1, Ep)) % Ep
        else:
            k = ((3*x1**2 + Ea) * inverse(2 * y1, Ep)) % Ep

        x3 = (k**2 - x1 - x2) % Ep
        y3 = (k*(x1 - x3) - y1) % Ep
        return x3, y3

def mul(P, n, E):
    O = (0, 0)
    Q = P
    R = O
    while n>0:
        if n%2 == 1: R = sum(R, Q, E)
        Q = sum(Q, Q, E)
        n //=2
    return R

def point_addition():
    P = (493, 5564)
    Q = (1539, 4742)
    R = (4403, 5202)

    # E: Y^2 = X^3 + 497X + 1768 mod 9739
    E = {'a': 497, 'b': 1768, 'p': 9739}

    S = sum(P, P, E)
    S = sum(S, Q, E)
    S = sum(S, R, E)

    print("crypto{"f"{S[0]},{S[1]}""}")

def scalar_multiplication():
    P = (2339,2213)
    n = 7863

    # E: Y^2 = X^3 + 497X + 1768 mod 9739
    E = {'a': 497, 'b': 1768, 'p': 9739}

    S = mul(P, n, E)
    print("crypto{"f"{S[0]},{S[1]}""}")

def curves_and_logs():
    G = (1804,5368)

    # E: Y^2 = X^3 + 497X + 1768 mod 9739
    E = {'a': 497, 'b': 1768, 'p': 9739}

    Q_a = (815, 3190)
    n_b = 1829

    # calculate T = n_b * Q_a
    T = mul(Q_a, n_b, E)
    x = T[0]
    key = sha1(str(x).encode()).hexdigest()
    print(f"crypto{{{key}}}")

if __name__ == "__main__":
    curves_and_logs()