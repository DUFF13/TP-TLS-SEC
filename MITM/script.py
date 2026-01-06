from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from Crypto.Util.number import long_to_bytes

# ====== VALEURS À REMPLIR À LA MAIN ======
psk = "84e7ebc483ddac097f26ee1ab528ebe27d46a6f87f2bd5e82300124ba7baf8521cf9ce0df63eed905f18bbb9377d0b0c27263c198e73ad"
nonceBob = "6409ab5ad293aa2b"
nonceAlice = "fdb352c7cd929b21"

QBx = 9134   # Bob: Q = [QBx, QBy]
QAx = 2568  # Alice: Q = [QAx, QAy]
# =======================================

keyBob = SHA256.new(data=long_to_bytes(QBx)).digest()
mid = AES.new(keyBob, AES.MODE_CTR, nonce=bytes.fromhex(nonceBob)).decrypt(bytes.fromhex(psk))

keyAlice = SHA256.new(data=long_to_bytes(QAx)).digest()
answer = AES.new(keyAlice, AES.MODE_CTR, nonce=bytes.fromhex(nonceAlice)).encrypt(mid)

print(answer.hex())

# {"Q": [1804, 5368]}7
# {"answer" : "30076f1b69ff4019b594c26b8b47f22e96008d40d9cbf3f8484adbef8c0ea3b403801505c2796c77a58d8dd22b1266438d40460e8189c5"}