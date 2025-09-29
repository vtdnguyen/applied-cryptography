from Crypto.Util.number import long_to_bytes
from factordb.factordb import FactorDB
import time
import sys
import random
import threading
import primefac

def modular_expo():
    return pow(101,17,22663)

def public_key():
    p=17;q=23
    n=p*q
    exp=65537
    result = 1
    base=12
    base = base % n
    while exp > 0:
        if exp % 2 == 1:  # if odd exponent
            result = (result * base) % n
        exp //= 2
        base = (base * base) % n
    return result

def phi_euler():
    # Given primes
    p = 857504083339712752489993810777
    q = 1029224947942998075080348647219

    # Euler's totient function for N = p*q (with p, q primes)
    phi_N = (p - 1) * (q - 1)

    print("Euler's totient ϕ(N):")
    print(phi_N)
    return phi_N

def factorization(number_factoring) -> list:
    def loading_animation(stop_event):
        animation = "|/-\\"
        idx = 0
        while not stop_event.is_set():
            print(f"\rProcessing {animation[idx % len(animation)]}", end="", flush=True)
            idx += 1
            time.sleep(0.1)
        print("\rProcessing done!      ")

    def factorization(number_factoring) -> list:
        start_time = time.time()
        stop_event = threading.Event()
        loader_thread = threading.Thread(target=loading_animation, args=(stop_event,))
        loader_thread.start()
        factors = primefac.primefac(number_factoring)
        stop_event.set()
        loader_thread.join()
        elapsed = time.time() - start_time
        print(f"Time needed: {elapsed:.2f} seconds")
        print(factors)
        return factors
    return factorization(number_factoring)

def private_key(n, factors=list, e=66537):

    # Euler's totient function for n = p1 * p2 * ... * p30 (all primes)
    phi_n = 1
    for p in factors:
        phi_n *= (p - 1)

    # Extended Euclidean Algorithm to find modular inverse of e mod phi_n
    def extended_gcd(a, b):
        if a == 0:
            return b, 0, 1
        gcd, x1, y1 = extended_gcd(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return gcd, x, y

    gcd, x, y = extended_gcd(e, phi_n)
    if gcd != 1:
        raise Exception('Modular inverse does not exist')
    else:
        d = x % phi_n
    return d

def decrypt_message(n,e,c):
    factors = [126941806460244095377115101056215170200213929484090514615615360791047815508282999312547430020357429932308768712158161906404559758053111268332560036207583087350177765905028171368043071041697143783557751018420251412743117633405829486334952312669390185416378995607092112979722242788438125727258195819223984881293, 176171647623796415963359037459080158279832338949959164916683927127298628490481547783271812783698644240568426097637418877451963005025506022174220789400439434207167210194263661330803801184790705595672502832081604208722809411817374316086936064983248582792693864440342630864686435882656704880417413599728301262999]
    d = private_key(n,factors, e)
    print("Factoring n, this may take a while...")
    plaintext = pow(c, d, n)
    print(f"Decrypted message: {plaintext}")
    return plaintext

def sign_message():
    import hashlib

    # Flag to sign
    flag = "crypto{Immut4ble_m3ssag1ng}"

    # Convert the flag to bytes
    flag_bytes = flag.encode()

    # Calculate the SHA256 hash of the flag
    hash_value = hashlib.sha256(flag_bytes).digest()

    # Convert the hash value to an integer
    hash_int = int.from_bytes(hash_value, 'big')

    # RSA parameters
    N = 15216583654836731327639981224133918855895948374072384050848479908982286890731769486609085918857664046075375253168955058743185664390273058074450390236774324903305663479046566232967297765731625328029814055635316002591227570271271445226094919864475407884459980489638001092788574811554149774028950310695112688723853763743238753349782508121985338746755237819373178699343135091783992299561827389745132880022259873387524273298850340648779897909381979714026837172003953221052431217940632552930880000919436507245150726543040714721553361063311954285289857582079880295199632757829525723874753306371990452491305564061051059885803
    d = 11175901210643014262548222473449533091378848269490518850474399681690547281665059317155831692300453197335735728459259392366823302405685389586883670043744683993709123180805154631088513521456979317628012721881537154107239389466063136007337120599915456659758559300673444689263854921332185562706707573660658164991098457874495054854491474065039621922972671588299315846306069845169959451250821044417886630346229021305410340100401530146135418806544340908355106582089082980533651095594192031411679866134256418292249592135441145384466261279428795408721990564658703903787956958168449841491667690491585550160457893350536334242689

    # Encrypt the hash value with the private key
    signature = pow(hash_int, d, N)

    print(signature)

n = 1
e = 1
c = 1