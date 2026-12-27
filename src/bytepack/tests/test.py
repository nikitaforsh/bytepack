from bytepack import BytePack

a = 0b00000000000010000011100 
value = 6
b = a | (a & (0xFF << 8) | (value << 8))
a = a | (((a >> 8 & 0xFF) & 0 | value & 0xFF) << 8)
print(bin(a) == bin(b))

pack = BytePack([1, 2, 3], 8, 1)
pack[0] = 1.4
pack[1] = 6.2
print(pack[0], pack[1], pack[2])