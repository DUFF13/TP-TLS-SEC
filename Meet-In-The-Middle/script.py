from Crypto.Cipher import DES
from json import loads
from itertools import islice, cycle

with open("result.txt", "r") as f:
    r = loads(f.readline())

P = bytes.fromhex(r["data"])
C = bytes.fromhex(r["ct"])

def key1(k1: int) -> bytes:
    b = k1.to_bytes(2, "big")
    return b * 4

def key2(k2: int) -> bytes:
    b = k2.to_bytes(3, "big")
    return bytes(islice(cycle(b), 8))

lut = {}
for k1 in range(1 << 16):
    mid = DES.new(key1(k1), DES.MODE_ECB).encrypt(P)
    lut.setdefault(mid, []).append(k1)

sol = []
for k2 in range(1 << 24):
    mid = DES.new(key2(k2), DES.MODE_ECB).decrypt(C)
    if mid in lut:
        for k1 in lut[mid]:
            sol.append((k1, k2))

for k1, k2 in sol:
    print(f"k1={k1:04x}  k2={k2:06x}")
print("nb sol :", len(sol))
