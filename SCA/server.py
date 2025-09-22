from time import sleep

from secret import FLAG

def eq(s1, s2):
    for (el1, el2) in zip(s1, s2):
        if el1 != el2:
            return False
        sleep(0.001)
    return len(s1) == len(s2)

class Challenge():
    def __init__(self):
        self.motd = "Welcome. Send me a message, I'll run for you a non-atomic check against a secret value."
        print(self.motd)
        self.name = input("Before we start, give me your name:\n").lower()

    def challenge(self):
        passwd = input('Password:\n').strip('\n')
        if not(passwd.isascii) or chr(92) in passwd or chr(96) in passwd:
            print(f'Non ascii character found, or either {chr(92)} or {chr(96)} used, try another password.')
            return
        if eq(passwd, FLAG):
            print('Password found!')
        else:
            print('Wrong password!')

if __name__ == '__main__':
    try:
        C = Challenge()
        while (True):
            C.challenge()
    except:
        exit()
