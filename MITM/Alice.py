from json import loads, dumps
from Crypto.Util.number import getRandomInteger, long_to_bytes
from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from ECC import WECC

from PSK import PRESHAREDKEY_AUTH

Curve = WECC(497, 1768, 9739)
G = (1804, 5368)

class Challenge():
    def __init__(self):
        self.motd  = 'Bob! Are you here? Let me tell you a super duper secret once we secure our communication!'
        print(self.motd)
        self.dA = getRandomInteger(254)
        self.flag = 'flag{BOB}'
        self.QA = Curve.SCAL_PROD(self.dA, G)

    def challenge(self):
        print(f'Here is my public key:')
        print(dumps({'Q': self.QA}))
        QB = loads(input('Now, give me yours!\n'))['Q']
        Qx = Curve.SCAL_PROD(self.dA, QB)[0]
        shared_key = SHA256.new(data=long_to_bytes(Qx)).digest()
        cipher = AES.new(shared_key, AES.MODE_CTR)
        print('Here is my nonce:')
        print(dumps({'nonce': cipher.nonce.hex()}))
        Bob_answer = loads(input('Bob, is the communication successful?\n'))['answer']
        Bob_answer = bytes.fromhex(Bob_answer)
        if PRESHAREDKEY_AUTH in cipher.decrypt(Bob_answer):
            print('Bob, let me tell you this super-secret flag:')
            print(self.flag)
        else:
            print("Liar! You're note Bob! Bye!")

if __name__ == '__main__':
    try:
        Challenge().challenge()
    except:
        exit()

