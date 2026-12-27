from bytepack import BytePack


def test():
    pack = BytePack([1, 2, 3], 8, 1)
    pack[0] = 1.4
    pack[1] = 6.2
    print(pack[0], pack[1], pack[2], len(pack), bin(pack))
    assert pack[0] == 1.4 
    assert pack[1] == 6.2 
    assert pack[2] == 3.0