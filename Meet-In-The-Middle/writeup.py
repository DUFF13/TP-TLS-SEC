from Crypto.Cipher import DES
from json import loads
from tqdm import tqdm
from itertools import islice, cycle

with open('result.txt', 'r') as f:
    result = loads(f.readline())

data = bytes.fromhex(result['data'])
ct = bytes.fromhex(result['ct'])

long_to_bytes1 = lambda x: x.to_bytes(2)
long_to_bytes2 = lambda x: x.to_bytes(3)

lut_cipher1 = {}
for des_key1 in tqdm(map(long_to_bytes1, range(2**(2 * 8))), total=2**(2 * 8)):
    DES1 = DES.new(des_key1 * 4, DES.MODE_ECB)
    enc = DES1.encrypt(data)
    if enc in lut_cipher1:
        lut_cipher1[enc].append(des_key1)
    else:
        lut_cipher1[enc] = [des_key1]

cnt = 0
for des_key2 in tqdm(map(long_to_bytes2, range(2**(3 * 8))), total=2**(3 * 8)):
    DES2 = DES.new(bytes(islice(cycle(des_key2), 8)), DES.MODE_ECB)
    if (dec := DES2.decrypt(ct)) in lut_cipher1:
        des_keys1 = lut_cipher1[dec]
        cnt += len(des_keys1)
        print(f'key1: {[dk.hex() for dk in des_keys1]}, key2: {des_key2.hex()}')

print(cnt)
