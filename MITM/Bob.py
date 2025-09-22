from json import dumps, loads
from Crypto.Util.number import getRandomInteger, long_to_bytes
from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from ECC import WECC

from PSK import PRESHAREDKEY_AUTH

Curve = WECC(497, 1768, 9739)
G = (1804, 5368)

class Challenge():
    def __init__(self):
        self.motd = "Yay! Let's do an ECDH key exchange to communicate safely!"
        print(self.motd)
        self.dB = getRandomInteger(254)
        self.QB = Curve.SCAL_PROD(self.dB, G)

    def challenge(self):
        print(f'Here is my public key:')
        print(dumps({'Q': self.QB}))
        QA = loads(input('What is your public value?\n'))['Q']
        Qx = Curve.SCAL_PROD(self.dB, QA)[0]
        shared_key = SHA256.new(data=long_to_bytes(Qx)).digest()
        cipher = AES.new(shared_key, AES.MODE_CTR)
        print("Alice? It's me, Bob! Here's my pre-shared key and nonce to authenticate me:")
        print(dumps({'psk': cipher.encrypt(PRESHAREDKEY_AUTH).hex(), 'nonce': cipher.nonce.hex()}))

if __name__ == '__main__':
    try:
        Challenge().challenge()
    except:
        exit()

