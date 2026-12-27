class BitPacking:
    def __init__(self):
        self.pack = 0

    @classmethod
    def packed_array(cls, data: list, size: int, n_bit: int = 8, quantization: int = 0):
        realized_cls = cls()
        if data is not None:
            for i, e in enumerate(data):
                realized_cls.set_item(e, i, size=size, n_bit=n_bit, quantization=quantization)
        return realized_cls

    #TODO: Create unpacking
    def unpack_asarray():
        pass

    def get_item(self, index: int, size: int, n_bit: int = 8, quantization: int = 0):
        return (self.pack >> (n_bit * (size - index - 1)) & (2 ** n_bit - 1)) / (10 ** quantization)

    def set_item(self, value, index: int, size: int, n_bit: int = 8, quantization: int = 0):
        if(quantization > 0):
            value = int(value * (10 ** quantization))
        mask = (2 ** (n_bit * index) - 1) << (n_bit * (size - index)) | 2 ** ((size - (index + 1)) * n_bit) - 1
        self.pack = self.pack & mask | (value << (n_bit * (size - index - 1)))

    # @staticmethod
    # def append(value, pack: int, n_bit: int = 8, quantization: int = 0):
    #     return BitPacking.set_item(value, pack, n_bit=n_bit, quantization=quantization)
