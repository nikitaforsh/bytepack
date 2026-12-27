from ..operations.bit_packing import BitPacking


class BytePack:
    __slots__ = ["bitpacker", "n_bit", "quant", "size"]
    def __init__(self, data: list, n_bit: int = 8, quant: int = 0):
        self.bitpacker = BitPacking()
        self.n_bit = n_bit
        self.quant = quant
        self.size  = len(data)
        self.bitpacker.pack_array(data, size=self.size, n_bit=n_bit, quantization=quant)

    def __getitem__(self, index):
        if index >= self.size:
            raise IndexError("Pack index is out of range")
        return self.bitpacker.get_item(index, self.n_bit, self.quant)

    def __setitem__(self, index, value):
        print(bin(self.bitpacker.pack))
        self.bitpacker.set_item(value, index, self.size, n_bit=self.n_bit, quantization=self.quant)
    
    def append(self, value):
        self.size += 1
        self.bitpacker.set_item(value, self.size - 1, self.size, \
                        n_bit=self.n_bit, quantization=self.quant)

    def __len__(self):
        return self.size
    
    def __iter__(self):
        pass
    
    def __index__(self):
        return self.bitpacker.pack

    def __repr__(self):
        return f"bytepack({self.bitpacker.pack}, {self.n_bit}b, {self.quant}q)"