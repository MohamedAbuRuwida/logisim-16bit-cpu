# 16-bit CPU in Logisim

A 16-bit processor designed from logic gates in Logisim, with a small Python assembler that turns assembly into machine code.

## Instruction set (16 instructions)
| Opcode | Mnemonic | | Opcode | Mnemonic |
|---|---|---|---|---|
| 0000 | ADD | | 1000 | MOV |
| 0001 | SUB | | 1001 | LOD (load) |
| 0010 | AND | | 1010 | STR (store) |
| 0011 | ORR | | 1011 | SLL (shift left) |
| 0100 | XOR | | 1100 | SLR (shift right) |
| 0101 | NAD (NAND) | | 1101 | MUL |
| 0110 | NOR | | 1110 | BNE (branch if not equal) |
| 0111 | ADI (add immediate) | | 1111 | BIN |

**Registers (8):** `ZE` (zero), `M0`–`M3`, `A0`–`A2`.
Two formats: register (`ADD M1,A2,M1`) and immediate (`ADI M1,A2,5`).

## Files
| File | Content |
|---|---|
| `cpu_final.circ` | **Final CPU**: open this one |
| `architecture.circ`, `architecture_2.circ` | Data-path / architecture designs |
| `processor_unit*.circ`, `design*.circ`, `cpu_oo.circ`, `cpu_early_version.circ` | Earlier stages of the design |
| `components/` | Building blocks: 1-bit full adder, 16-bit register |
| `assembler/` | Python assembler (`assembler.py`) and test versions |

## Run
- Open the `.circ` files with [Logisim](http://www.cburch.com/logisim/) 2.7.1 (or Logisim-evolution).
- Assembler: `python assembler/assembler.py` prints the machine code of the sample instruction.

## Author
Mohammed Abu Ruwida ([@MohamedAbuRuwida](https://github.com/MohamedAbuRuwida))

## License
MIT, see [LICENSE](LICENSE).
