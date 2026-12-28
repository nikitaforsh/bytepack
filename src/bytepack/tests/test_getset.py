from bytepack import BytePack


def test():
    pack = BytePack([1, 2, 3], 8)
    pack.append(9)
    pack[0] = 1
    pack[1] = 6
    print(pack[0], pack[1], pack[2], pack[3], len(pack), bin(pack), int(pack), pack)
    assert pack[0] == 1 
    assert pack[1] == 6 
    assert pack[2] == 3
    assert pack[3] == 9
test()