opcode={"ADD": "0000", "SUB": "0001", "AND" : "0010", "ORR" : "0011", "XOR" : "0100", "NAD" : "0101", "NOR" : "0110", "ADI" : "0111", "MOV" : "1000", "LOD" : "1001", "STR" : "1010", "SLL" : "1011", "SLR" : "1100", "MUL" : "1101", "BNE" : "1110", "BIN" : "1111"};
reg={"ZE":"000", "M0":"001", "M1":"010", "M2":"011", "M3":"100", "A0":"101", "A1":"110", "A2":"111"};

def convert(x) :
    reg1=""
    reg2=""
    reg3=""
    opkey=""
    opvaule=""
    dec=""
    flag=""
    str1=str(x) .replace(" ","");
    str2=str1 .split(",");
    opkey=str2 [0] [0:3];
    for x in opcode:
        if x==str2 [0] [0:3]:
            opvaule= opcode [x];
    if len (str2)==3:
        for t in reg:
            if str2 [2]==t:
                print ("type one");
                flag=1;
                reg3=reg[t];
            else :
                print ("type two");
                flag=2;
        reg1=str2[0] [3:];
        for t in reg:
            if reg1==t:
                reg1=reg[t];
        for t in reg:
            if str2[1]==t:
                reg2=reg[t];
        if flag==1:
         HH="000000000000000";
         print(opvaule+reg1+reg2+reg3+HH);
        if flag==2:
         dec= int(str2 [2]);
         binary= bin(dec)[2:];
         print(opvaule+reg1+reg2+binary.zfill(20));
        
convert ("ADI M1,A2,M1");