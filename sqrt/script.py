from Crypto.Util.number import long_to_bytes

N = 0x89e68bde265d4655b739b2135db33cc1bfab50c4f21ea0530b4aa52eed2cac25db8433ad6f1659119972fd3e81f41a707b2d433eef3d729398ddb78a3d4cbbaaeec856cdcfae97d00566e0ae4bd499ea5204a911de895ac4fcea8a4832b1545dbcb01a5a888d8cec03f95ab50d248ac23dd9d31f6e13b56f68ca1608413d541287da0414779507237b7176a7a2668225607aad51e7bd8036d0c57a9f115ba69b331d866e9b92c8a471e8d160d2684a19805d8cd90207c9752d21367b3a7ebd7b6274a9fd87dff167bbf5493f9877c00f166fd8abb12a87d689f4331438443249514acd2c3f8cdb88e367cee2c19d047f559e4874138d9b613432234024192827
ct = 0x10652cdfaa82e51c5918c6ed7744806a810398df6ff5eb907086e4832d54243d5c386f32e16c1c5b10ff358706ad536ff29bdde56d6278ea5de2f40b026badbb9cb10d1477565f65cfd1121467f3291661e6f34ed8645ee0037dc8182d5848e51de4c1844a16aa15bd70469520fff85b7465

def sqrt3(N):
    a, b = 1, N
    while a != b:
        m = (a+b)//2
        if m*m*m < N:
            a = m
        elif m*m*m > N:
            b = m
        elif m*m*m == N:
            return m
        else:
            return 0
        
    return -1

print(long_to_bytes(sqrt3(ct)))
        