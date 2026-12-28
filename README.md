# BytePack

BytePack is an experimental Python 3.14+ library that stores a sequence of unsigned integers inside one Python integer using fixed-width bit packing.

It is useful for compact, in-memory integer sequences and for experimenting with low-level data layouts. The first implementation is intentionally small, with a simple list-like API for reading, writing, and appending values.

> **Experimental:** BytePack is under active development. APIs, validation, and behavior may change.

## Features

- Configurable width for every packed value
- Reading and updating values by integer index
- Appending values without unpacking the whole sequence
- `len()` support
- Conversion of the packed backing integer through `int()` and `bin()`
- A dependency-free implementation

## Installation

Clone the repository and use [uv](https://docs.astral.sh/uv/) to create the environment:

```bash
git clone https://github.com/nikitaforsh/bytepack.git
cd bytepack
uv sync
```

## Quick Start

```python
from bytepack import BytePack

# Reserve 8 bits for each integer.
values = BytePack([1, 2, 3], n_bit=8)

print(values[0])  # 1
print(values[1])  # 2
print(values[2])  # 3
print(len(values))  # 3

values.append(9)
values[1] = 6

print(values[3])  # 9
print(values[1])  # 6
print(bin(values))  # 0b1000001100000001100001001
```

## Bit Width

The `n_bit` argument defines how many bits are allocated to every item.

| `n_bit` | Supported unsigned values |
|---:|---|
| `4` | `0–15` |
| `8` | `0–255` |
| `16` | `0–65,535` |
| `n` | `0–2^n - 1` |

```python
values = BytePack([0, 7, 15], n_bit=4)

print(values[2])  # 15
```

BytePack does not currently validate `n_bit` or values supplied in the constructor. Assigning or appending a value outside the configured range raises `BytesWarning` for the public assignment and append operations.

```python
values = BytePack([1, 2, 3], n_bit=4)

values.append(16)  # Raises BytesWarning
```

## API

### `BytePack(data, n_bit=8)`

Creates a packed sequence from a list of unsigned integers.

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `data` | `list[int]` | Required | Initial values |
| `n_bit` | `int` | `8` | Number of bits per value |

### Operations

| Expression | Result |
|---|---|
| `values[index]` | Returns the value at `index` |
| `values[index] = value` | Updates the value at `index` |
| `values.append(value)` | Appends a value |
| `len(values)` | Returns the number of packed values |
| `int(values)` | Returns the backing integer |
| `bin(values)` | Returns the backing integer in binary |

Reading with a negative index or an index outside the sequence may not behave consistently yet. Use non-negative indices within `range(len(values))`.

## Development

Run the test module:

```bash
uv run python src/bytepack/tests/test.py
```

No third-party runtime dependencies are required.

## Project Layout

```text
src/bytepack/
├── core/
│   └── bytepack.py       # Public BytePack container
├── operations/
│   └── bit_packing.py    # Fixed-width packing operations
└── tests/
    └── test.py           # Basic behavior assertions
```

## Known Limitations

- Negative values are not supported
- Constructor values are not validated
- `n_bit` is not validated
- A negative or otherwise invalid index may not behave safely
- Iteration and `to_list()` are not implemented
- `BytePack.__repr__()` is incomplete
- The public API is not stable

## Contributing

Contributions, bug reports, and feature requests are welcome through [GitHub Issues](https://github.com/nikitaforsh/bytepack/issues).
