from ..operations.bit_packing import BitPacking


#TODO: ADD QUANTIZATION
class BytePack:
    __slots__ = ["bitpacker", "n_bit", "size"]
    def __init__(self, data: list, n_bit: int = 8):
        self.bitpacker: BitPacking = BitPacking().packed_array(data, n_bit=n_bit)

    def __getitem__(self, index):
        if index >= self.bitpacker.size:
            raise IndexError("Pack index is out of range")
        return self.bitpacker.get_item(index)

    def __setitem__(self, index, value):
        if value > (2 ** self.bitpacker.n_bit - 1):
            raise BytesWarning(f"Cell with index {index} overflowed")
        self.bitpacker.set_item(value, index)
    
    def append(self, value):
        if value > (2 ** self.bitpacker.n_bit - 1):
            raise BytesWarning("Cannot append value - cell overflowed")
        self.bitpacker.size += 1
        self.bitpacker.pack = self.bitpacker.pack << self.bitpacker.n_bit | value

    def __len__(self):
        return self.bitpacker.size
    
    def __iter__(self):
        pass
    
    def __index__(self):
        return self.bitpacker.pack

    def __repr__(self):
        return f"bytepack({self.bitpacker.pack}, {self.bitpacker.n_bit}b, {self.bitpacker.size}e)"