from bytepack import QuantedBP


def test():
    pack = QuantedBP([1, 2, 3], 8, 1)
    pack.append(9.2)
    pack[0] = 1.1
    pack[1] = 6.4
    print(pack[0], pack[1], pack[2], pack[3], len(pack), bin(pack), int(pack), pack)
    assert pack[0] == 1.1
    assert pack[1] == 6.4
    assert pack[2] == 3.0
    assert pack[3] == 9.2
test()