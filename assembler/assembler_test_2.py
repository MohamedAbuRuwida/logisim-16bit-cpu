opcode = {
    "ADD": "0000", "SUB": "0001", "AND": "0010", "ORR": "0011",
    "XOR": "0100", "NAD": "0101", "NOR": "0110", "ADI": "0111",
    "MOV": "1000", "LOD": "1009", "STR": "1010", "SLL": "1011",
    "SLR": "1100", "MUL": "1101", "BNE": "1110", "BIN": "1111"
}

reg = {
    "ZE": "000", "M0": "001", "M1": "010", "M2": "011",
    "M3": "100", "A0": "101", "A1": "110", "A2": "111"
}

def convert(x):
    str1 = str(x).replace(" ", "")
    str2 = str1.split(",")

    opkey = str2[0][:3]
    opvalue = opcode[opkey]
    reg1 = reg[str2[0][3:]]
    reg2 = reg[str2[1]]

    if str2[2] in reg:
        
        reg3 = reg[str2[2]]
        HH = "000000000000000"
        print("type one")
        print(opvalue + reg1 + reg2 + reg3 + HH);
        firsttypehex=(opvalue + reg1+reg2+reg3+HH);
        fir=int(hex(firsttypehex)[2:]);
        print (fir);
    else:
        
        print("type two")
        dec = int(str2[2])
        binary = bin(dec)[2:].zfill(20)  
        print(opvalue + reg1 + reg2 + binary)


convert("ADD M1,A2,M0")
