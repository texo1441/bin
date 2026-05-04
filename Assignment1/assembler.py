import re

# Tables
symbol_table = {}
literal_table = []
pool_table = [0]
intermediate_code = []

LC = 0

opcodes = {
    "START": ("AD", 1),
    "END": ("AD", 2),
    "LTORG": ("AD", 5),
    "MOVER": ("IS", 4),
    "ADD": ("IS", 1),
    "SUB": ("IS", 2),
    "MOVEM": ("IS", 5),
    "DS": ("DL", 1),
    "DC": ("DL", 2)
}

registers = {
    "AREG": 1,
    "BREG": 2,
    "CREG": 3,
    "DREG": 4
}

source_code = [
    "START 100",
    "MOVER AREG, ='5'",
    "ADD BREG, ='1'",
    "LOOP MOVER AREG, ='2'",
    "LTORG",
    "SUB AREG, ='1'",
    "END"
]

# ---------------- HELPER FUNCTIONS ----------------

def get_literal_index(lit):
    for i, l in enumerate(literal_table):
        if l["value"] == lit:
            return i + 1
    return None


# ---------------- PASS 1 ----------------

for line in source_code:
    parts = re.split(r"[ ,]+", line.strip())

    # LABEL handling
    if parts[0] not in opcodes:
        label = parts[0]
        if label not in symbol_table:
            symbol_table[label] = LC
        else:
            symbol_table[label] = LC   # update forward reference
        parts = parts[1:]

    inst = parts[0]

    # START
    if inst == "START":
        LC = int(parts[1])
        intermediate_code.append(f"(AD,01) (C,{LC})")

    # LTORG / END
    elif inst in ["LTORG", "END"]:
        intermediate_code.append(f"(AD,{opcodes[inst][1]:02})")

        temp = LC
        for i in range(pool_table[-1], len(literal_table)):
            if literal_table[i]["address"] is None:
                literal_table[i]["address"] = temp
                temp += 1

        LC = temp
        pool_table.append(len(literal_table))

    # DECLARATIVE (DS, DC)
    elif inst in ["DS", "DC"]:
        symbol = list(symbol_table.keys())[-1]

        if inst == "DS":
            size = int(parts[1])
            symbol_table[symbol] = LC
            intermediate_code.append(f"(DL,01) (C,{size})")
            LC += size

        elif inst == "DC":
            value = parts[1]
            symbol_table[symbol] = LC
            intermediate_code.append(f"(DL,02) (C,{value})")
            LC += 1

    # IMPERATIVE
    else:
        opcode_type, opcode_val = opcodes[inst]
        code = f"({opcode_type},{opcode_val:02}) "

        # Register
        if len(parts) > 1 and parts[1] in registers:
            code += f"({registers[parts[1]]}) "

        operand = parts[-1]

        # LITERAL
        if "=" in operand:
            index = get_literal_index(operand)
            if index is None:
                literal_table.append({"value": operand, "address": None})
                index = len(literal_table)
            code += f"(L,{index})"

        # SYMBOL
        else:
            if operand not in symbol_table:
                symbol_table[operand] = None

            index = list(symbol_table.keys()).index(operand) + 1
            code += f"(S,{index})"

        intermediate_code.append(code.strip())
        LC += 1


# ---------------- OUTPUT ----------------

print("\n--- SYMBOL TABLE ---")
for i, (sym, addr) in enumerate(symbol_table.items(), start=1):
    print(f"{i}  {sym}  {addr}")

print("\n--- LITERAL TABLE ---")
for i, lit in enumerate(literal_table, start=1):
    print(f"{i}  {lit['value']}  {lit['address']}")

print("\n--- POOL TABLE ---")
for i, p in enumerate(pool_table, start=1):
    print(f"{i}  {p}")

print("\n--- INTERMEDIATE CODE ---")
for ic in intermediate_code:
    print(ic)
