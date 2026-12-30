from .bytepack import BytePack


class QuantedBP(BytePack):
    __slots__ = ["bitpacker", "quant"]
    def __init__(self, data: list, n_bit: int = 8, quantization: int = 0):
        self.quant = quantization
        data = [e * (10 ** quantization) for e in data]
        super().__init__(data, n_bit)
    
    def __getitem__(self, index: int) -> float:
        return super().__getitem__(index) / (10 ** self.quant)

    def __setitem__(self, index: int, value):
        value *= (10 ** self.quant)
        super().__setitem__(index, int(value))
    
    def append(self, value):
        value *= (10 ** self.quant)
        super().append(int(value))

    def __repr__(self):
        return f"bytepack({self.bitpacker.pack}, {self.bitpacker.n_bit}b, {self.bitpacker.size}e, {self.quant}q)" 