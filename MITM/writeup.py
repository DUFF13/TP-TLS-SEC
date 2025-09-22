from json import loads, dumps
from Crypto.Util.number import long_to_bytes
from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from subprocess import Popen, STDOUT, PIPE

from ECC import WECC

Curve = WECC(497, 1768, 9739)
G = (1804, 5368)

Alice = Popen('python Alice.py', shell=True, stdin=PIPE, stdout=PIPE, stderr=STDOUT)
rxAlice, txAlice = Alice.stdin, Alice.stdout

Bob = Popen('python Bob.py', shell=True, stdin=PIPE, stdout=PIPE, stderr=STDOUT)
rxBob, txBob = Bob.stdin, Bob.stdout

print('\n===Alice===\n')
print(txAlice.readline())
print(txAlice.readline())
QA = loads(txAlice.readline())['Q']
print(txAlice.readline())
rxAlice.write(dumps({'Q': G}).encode() + b'\n')
rxAlice.flush()
shared_keyA = SHA256.new(data=long_to_bytes(QA[0])).digest()
print(txAlice.readline())
nonceA = bytes.fromhex(loads(txAlice.readline())['nonce'])
cipherA = AES.new(shared_keyA, AES.MODE_CTR, nonce=nonceA)

print('\n===Bob===\n')
print(txBob.readline())
print(txBob.readline())
QB = loads(txBob.readline())['Q']
print(txBob.readline())
rxBob.write(dumps({'Q': G}).encode() + b'\n')
rxBob.flush()
shared_keyB = SHA256.new(data=long_to_bytes(QB[0])).digest()
print(txBob.readline())
Bobanswer = loads(txBob.readline())
(psk, nonceB) = (bytes.fromhex(Bobanswer['psk']), bytes.fromhex(Bobanswer['nonce']))
cipherB = AES.new(shared_keyB, AES.MODE_CTR, nonce=nonceB)
psk = cipherA.encrypt(cipherB.decrypt(psk))

print('\n===Alice===\n')
print(txAlice.readline())
rxAlice.write(dumps({'answer': psk.hex()}).encode() + b'\n')
rxAlice.flush()
print(txAlice.readline())
print(txAlice.readline())
