sudo apt update
sudo apt install python3


nano assembler.py

python3 assembler.py



Example Output : 

You’ll see something like:

--- SYMBOL TABLE ---
1  LOOP  102

--- LITERAL TABLE ---
1  ='5'  100
2  ='1'  101

--- POOL TABLE ---
1  0
2  3

--- INTERMEDIATE CODE ---
(AD,01) (C,100)
(IS,04) (1) (L,1)
...



Explanation :
What this program does (big picture)

👉 It simulates Pass 1 of a Two-Pass Assembler

It generates:

Symbol Table
Literal Table
Pool Table
Intermediate Code
🔁 Overall Flow
Read source code line by line
        ↓
Process instruction
        ↓
Update tables (symbol, literal, pool)
        ↓
Generate intermediate code
✅ 1. Data Structures Used
🔹 Symbol Table
symbol_table = {}

👉 Stores:

Symbol → Address

Example:

LOOP → 102
🔹 Literal Table
literal_table = []

👉 Stores:

Literal → Address

Example:

='5' → 100
🔹 Pool Table
pool_table = [0]

👉 Stores:

Starting index of each literal pool
🔹 Intermediate Code
intermediate_code = []

👉 Stores processed instructions like:

(IS,04) (1) (L,1)
🔹 Location Counter (LC)
LC = 0

👉 Tracks memory address of instructions

✅ 2. Opcode Table
opcodes = {
    "START": ("AD", 1),
    "END": ("AD", 2),
    "LTORG": ("AD", 5),

👉 Types:

AD → Assembler Directive
IS → Imperative Statement
DL → Declarative
✅ 3. Register Table
registers = {
    "AREG": 1,
    "BREG": 2,
    "CREG": 3,
    "DREG": 4
}
✅ 4. Helper Function (Important)
def get_literal_index(lit):

👉 Checks if literal already exists
👉 Prevents duplicates ✔

🔥 MAIN LOGIC (PASS 1)
🔹 Step 1: Read each line
for line in source_code:

👉 Example:

MOVER AREG, ='5'
🔹 Step 2: Split line
parts = re.split(r"[ ,]+", line.strip())

👉 Converts into:

["MOVER", "AREG", "='5'"]
🔹 Step 3: Handle Label
if parts[0] not in opcodes:

👉 Example:

LOOP MOVER AREG, ='2'

✔ LOOP is label
✔ Stored in symbol table

🔹 Step 4: START Instruction
if inst == "START":

👉 Sets starting address:

LC = 100

👉 Intermediate Code:

(AD,01) (C,100)
🔹 Step 5: LTORG / END (VERY IMPORTANT)
elif inst in ["LTORG", "END"]:

👉 Purpose:

Assign addresses to literals
Example:

Before LTORG:

='5', ='1'

After LTORG:

='5' → 100
='1' → 101
Logic:
for i in range(pool_table[-1], len(literal_table)):

👉 Assign addresses to all pending literals

Pool Table Update:
pool_table.append(len(literal_table))
🔹 Step 6: DS / DC
DS (Define Storage)
LC += size

👉 Reserves memory

DC (Define Constant)
LC += 1

👉 Stores constant value

🔹 Step 7: Imperative Instructions
MOVER, ADD, SUB, etc.
✔ Opcode
(IS,04)
✔ Register
(1) → AREG
✔ Operand Handling
🔸 Literal
if "=" in operand:

👉 Add to literal table
👉 Reference as:

(L,1)
🔸 Symbol
else:

👉 Add to symbol table
👉 Reference as:

(S,1)
🔹 Step 8: Update LC
LC += 1

👉 Move to next instruction

✅ 5. Output Section
Symbol Table
1  LOOP  102
Literal Table
1  ='5'  100
Pool Table
1  0
2  3
Intermediate Code
(IS,04) (1) (L,1)
💬 Viva Explanation (Golden Answer)
➤ What does this program do?

It performs Pass 1 of a two-pass assembler by generating symbol table, literal table, pool table, and intermediate code.

➤ What is LC?

Location Counter used to assign memory addresses.

➤ What is LTORG?

It assigns addresses to literals and creates a new literal pool.

➤ What is difference between symbol & literal?
Symbol → label (like LOOP)
Literal → constant (like ='5')
🎯 Final Understanding

👉 This program:

Reads assembly code
Tracks addresses
Organizes data into tables
Produces intermediate representation
