from subprocess import Popen, STDOUT, PIPE
from time import time

server = Popen('python server.py', shell=True, stdin=PIPE, stdout=PIPE, stderr=STDOUT)
rx, tx = server.stdin, server.stdout

print(tx.readline())
print(tx.readline())
rx.write(b'toto\n')
rx.flush()

passwd = b''

while True:
    dmax, imax = 0, 0
    for i in range(30, 128):
        if i == 92 or i == 96:
            continue
        tx.readline()
        rx.write(passwd + chr(i).encode('ascii') + b'\n')
        before = time()
        rx.flush()
        ret = tx.readline().decode().strip('\n')
        after = time()
        if ret != 'Wrong password!':
            print(ret)
            print(passwd + chr(i).encode('ascii'))
            exit()
        delta = after - before
        if delta > dmax:
            dmax, imax = delta, i
    passwd += chr(imax).encode('ascii')
    print(passwd)
