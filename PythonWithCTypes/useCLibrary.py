import ctypes 

loaded = ctypes.CDLL('./libtest.so')

print(loaded)

print(loaded.sum(3, 5))