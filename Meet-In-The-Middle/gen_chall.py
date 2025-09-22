from Crypto.Cipher import DES
from Crypto.Util.Padding import pad
from json import dumps
import random
from itertools import islice, cycle

if __name__ == '__main__':
    random.seed('SEED_TP')

    # First round of encryption
    des_key1 = random.randbytes(2)
    cipher1 = DES.new(des_key1 * 4, DES.MODE_ECB)

    data = pad(b'Plaintext exchanged to confirm bluetooth pairing', 16)
    ciphertext1 = cipher1.encrypt(data)

    # Second round of encryption
    des_key2 = random.randbytes(3)
    cipher2 = DES.new(bytes(islice(cycle(des_key2), 8)), DES.MODE_ECB)

    ciphertext2 = cipher2.encrypt(ciphertext1)

    with open('result.txt', 'w+') as f:
        f.write(dumps({'data': data.hex(), 'ct': ciphertext2.hex()}))
    print(des_key1.hex())
    print(des_key2.hex())


