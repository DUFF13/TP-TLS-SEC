from Crypto.Util.number import inverse
from typing import Tuple

class WECC():
    ZERO = (0 ,0)

    def __init__(self, a, b, p):
        self.p = p
        self.a = a
        self.b = b
        
    def ADD(self, P : Tuple[int, int], Q : Tuple[int, int]):
        if P == WECC.ZERO:
            return Q
        elif Q == WECC.ZERO:
            return P
        else:
            (Px, Py) = P
            (Qx, Qy) = Q
            if Px == Qx and Py == -Qy:
                return WECC.ZERO
            elif P != Q:
                l = (Qy - Py) * inverse(Qx - Px, self.p)
            elif P == Q:
                l = (3 * Px**2 + self.a) * inverse(2 * Py, self.p)
            Rx = l**2 - Px - Qx
            Ry = l * (Px - Rx) - Py
            R = (Rx % self.p, Ry % self.p)
            return R
    
    def SCAL_PROD(self, n : int, P : Tuple[int, int]):
        Q = P
        R = WECC.ZERO
        while n > 0:
            if n % 2:
                R = self.ADD(R, Q)
            Q = self.ADD(Q, Q)
            n = n // 2
        return R
