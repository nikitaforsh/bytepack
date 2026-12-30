class BitPacking:
    __slots__ = ["n_bit", "pack", "size"]

    def __init__(self):
        self.pack = 0

    @classmethod
    def from_array(cls, data: list, n_bit: int = 8):
        realized_cls = cls()
        realized_cls.n_bit = n_bit
        realized_cls.size  = len(data)
        if data is not None:
            for i, e in enumerate(data):
                realized_cls.set_item(e, i)
        return realized_cls

    #TODO: Create unpacking
    def to_list():
        pass

    def append(self, value):
        self.size += 1
        self.pack = self.pack << self.n_bit | value

    def get_item(self, index: int) -> int:
        return (self.pack >> (self.n_bit * (self.size - index - 1)) & (2 ** self.n_bit - 1))

    def set_item(self, value, index: int):
        mask = (2 ** (self.n_bit * index) - 1) << (self.n_bit * (self.size - index))\
                                    | 2 ** ((self.size - (index + 1)) * self.n_bit) - 1
        self.pack = self.pack & mask | (value << (self.n_bit * (self.size - index - 1)))
