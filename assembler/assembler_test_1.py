opcode = {
    "ADD": "0000", "SUB": "0001", "AND": "0010", "ORR": "0011",
    "XOR": "0100", "NAD": "0101", "NOR": "0110", "ADI": "0111",
    "MOV": "1000", "LOD": "1001", "STR": "1010", "SLL": "1011",
    "SLR": "1100", "MUL": "1101", "BNE": "1110", "BIN": "1111"
}

reg = {
    "ZE": "0000", "M0": "0001", "M1": "0010", "M2": "0011",
    "M3": "0100", "M4": "0101", "M5": "0110", "M6": "0111",
    "M7": "1000", "A0": "1001", "A1": "1010", "A2": "1011",
    "A3": "1100", "A4": "1101", "A5": "1110", "A6": "1111"
}

def binary_to_hex(binary_str):
    # keep leading zeros: a 32-bit word is always 8 hex digits
    return format(int(binary_str, 2), "0{}X".format((len(binary_str) + 3) // 4))

def convert(x):
    str1 = str(x).replace(" ", "")
    str2 = str1.split(",")

    opkey = str2[0][:3]
    opvalue = opcode[opkey]
    reg1 = reg[str2[0][3:]]
    reg2 = reg[str2[1]]

    if str2[2] in reg:
        reg3 = reg[str2[2]]
        HH = "0" * 16  # 4 opcode + 3*4 reg + 16 = 32 bits, same width as type 2
        binary_output = opvalue + reg1 + reg2 + reg3 + HH
        print("Binary Output (Type 1):", binary_output)
        hex_output = binary_to_hex(binary_output)
        print("Hex Output (Type 1):", hex_output)
    else:
        dec = int(str2[2])
        binary = bin(dec)[2:].zfill(20)
        binary_output = opvalue + reg1 + reg2 + binary
        print("Binary Output (Type 2):", binary_output)
        hex_output = binary_to_hex(binary_output)
        print("Hex Output (Type 2):", hex_output)

convert("ADI M1,A2,15")
convert("ADI M2,A2,15") 
convert("ADD M3,M1,M2")
