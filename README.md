# BytePack

BytePack is an experimental Python 3.14+ library for storing fixed-width integer values in a single packed integer. It provides indexed access and updates, append operations, and a quantized variant for working with decimal values.

> **Experimental:** The API and behavior may change as the project develops.

## Features

- Fixed-width bit packing with configurable `n_bit`
- Integer-indexed reads and updates
- Appending values
- `len()`, `int()`, and `bin()` support
- `QuantedBP` for decimal fixed-point values
- No third-party runtime dependencies

## Installation

Clone the repository and install it with [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/nikitaforsh/bytepack.git
cd bytepack
uv sync
```

## Quick Start

```python
from bytepack import BytePack

values = BytePack([1, 2, 3], n_bit=8)

print(values[0])  # 1
values[1] = 6
values.append(9)

print(values[1])  # 6
print(values[3])  # 9
print(len(values))  # 4
print(bin(values))  # Packed values represented as a binary integer
```

`n_bit` determines the width of each value. For example, an 8-bit field can represent unsigned values from `0` to `255`.

## Decimal Values with `QuantedBP`

`QuantedBP` extends `BytePack` with decimal scaling. Set `quantization` to the number of decimal places to preserve: the stored integer values are scaled by `10 ** quantization`, and reads scale them back.

```python
from bytepack import QuantedBP

# Preserve one decimal place: stored values are multiplied by 10.
values = QuantedBP([1, 2, 3], n_bit=8, quantization=1)

values[0] = 1.1
values.append(9.2)

print(values[0])  # 1.1
print(values[3])  # 9.2
print(len(values))  # 4
```

For example, `quantization=2` scales values by 100 and represents two decimal places. The scaled values must still fit within the selected `n_bit` width. When assigning or appending, values with more precision than configured are converted to an integer after scaling; use inputs at the intended precision.

## API

### `BytePack(data, n_bit=8)`

Create a packed sequence from integer values.

### `QuantedBP(data, n_bit=8, quantization=0)`

Create a packed sequence with decimal scaling. `quantization` sets the number of decimal places; the default `0` applies no decimal scaling.

| Operation | Description |
|---|---|
| `values[index]` | Read a value |
| `values[index] = value` | Update a value |
| `values.append(value)` | Append a value |
| `len(values)` | Get the number of values |
| `int(values)` | Get the packed backing integer |
| `bin(values)` | Get the packed backing integer in binary |

Use non-negative indices within `range(len(values))`. Negative values and invalid widths are not currently supported or validated consistently.

## Development

Run the project tests with Python:

```bash
uv run python src/bytepack/tests/test_getset.py
uv run python src/bytepack/tests/test_quantization.py
```

## Project Layout

```text
src/bytepack/
├── core/
│   ├── bytepack.py          # BytePack
│   └── quanted_bytepack.py  # QuantedBP
├── operations/
│   └── bit_packing.py       # Fixed-width packing operations
└── tests/
    ├── test_getset.py
    └── test_quantization.py
```

## Potential Growth

Possible future directions for the project include:

- **Explicit signed and unsigned variants:** make the integer range and negative-value behavior clear in the API.
- **Integer-based transport conversion:** add helpers to serialize a packed sequence as one integer and reconstruct it at the receiving end, rather than transferring an array of values. A transport format would also need to preserve decoding metadata such as field width, sequence length, signedness, and quantization.

These are potential extensions, not capabilities currently provided by the library.

## Contributing

Bug reports, ideas, and contributions are welcome through [GitHub Issues](https://github.com/nikitaforsh/bytepack/issues).
