from Crypto.Util.number import long_to_bytes
# from sage.all import NN

def sqrt3(N):
    a, b = 1, N
    while b != a:
        m = (a + b) // 2
        m3 = m**3
        if m3 > N:
            b = m - 1
        elif m3 < N:
            a = m + 1
        else:
            return m
    if a**3 == N:
        return a
    else:
        print('No sqrt3 found')
        return 0


with open('chall.txt', 'r') as f:
    N = int(f.readline()[6:], 16)
    ct = int(f.readline()[7:], 16)

print(long_to_bytes(sqrt3(ct)))
# print(long_to_bytes(NN(ct).nth_root(3)))
