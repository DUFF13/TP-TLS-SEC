from Crypto.Util.number import bytes_to_long, long_to_bytes
import random
from secret import FLAG, PRIMES

if __name__ == '__main__':
    primes = [int(x, 16) for x in PRIMES]

    nom = input('nom de famille : ').lower()
    random.seed(nom)

    (p, q) = random.sample(primes, 2)
    N = p * q
    e = 3

    flag = bytes_to_long(FLAG)
    ct = pow(flag, e, N)

    with open('chall.txt', 'w') as f:
        f.write(f'N = 0x{long_to_bytes(N).hex()}\n')
        f.write(f'ct = 0x{long_to_bytes(ct).hex()}')
