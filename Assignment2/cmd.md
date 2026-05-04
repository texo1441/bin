
How to run : 

python3 macro.py



Expected Output (important to verify)
MNT:
INCR -> {'mdt_index': 0, 'params': ['&ARG1', '&ARG2']}

MDT:
0 : LDA &ARG1
1 : ADD &ARG2
2 : STA &ARG1
3 : MEND

Expanded Code:
START
LDA A
ADD B
STA A
END



Explanation :
What this program does (Big Picture)

👉 It implements a Two-Pass Macro Processor

✔ Pass 1:
Stores macro definitions
Builds tables (MNT, MDT)
✔ Pass 2:
Expands macro calls
Produces final code
🔁 Overall Flow
Input Program
     ↓
Pass 1 → Build MNT & MDT
     ↓
Pass 2 → Expand macros
     ↓
Output Program
✅ Data Structures Used
🔹 1. MNT (Macro Name Table)
mnt = {}

👉 Stores:

Macro Name → { MDT index, parameters }

Example:

INCR → { index: 0, params: [&ARG1,&ARG2] }
🔹 2. MDT (Macro Definition Table)
mdt = []

👉 Stores macro body line-by-line

Example:

0 : LDA &ARG1
1 : ADD &ARG2
2 : STA &ARG1
3 : MEND
🔥 PASS 1 (Macro Definition Processing)
🔹 Step 1: Traverse input
while i < len(lines):

👉 Reads program line by line

🔹 Step 2: Detect MACRO
if lines[i].strip() == "MACRO":

👉 Start of macro definition

🔹 Step 3: Read macro header
header = lines[i].strip()
parts = header.split()

Example:

INCR &ARG1,&ARG2
🔹 Step 4: Extract macro name & parameters
macro_name = parts[0]
params = parts[1].split(',')

👉 Result:

Macro Name → INCR  
Parameters → [&ARG1, &ARG2]
🔹 Step 5: Store in MNT
mnt[macro_name] = {
    "mdt_index": len(mdt),
    "params": params
}

👉 Why len(mdt)?

It marks where macro starts in MDT
🔹 Step 6: Store macro body in MDT
while lines[i].strip() != "MEND":
    mdt.append(lines[i].strip())

👉 Stores all instructions inside macro

Finally:

mdt.append("MEND")
🔥 PASS 2 (Macro Expansion)
🔹 Step 1: Skip macro definition
if line == "MACRO":

👉 We don’t output macro definitions

🔹 Step 2: Detect macro call
if parts[0] in mnt:

Example:

INCR A,B
🔹 Step 3: Extract arguments
args = parts[1].split(',')

👉 Result:

[A, B]
🔹 Step 4: Create parameter mapping
param_map = dict(zip(params, args))

👉 Result:

&ARG1 → A  
&ARG2 → B
🔹 Step 5: Expand macro using MDT
while mdt[mdt_index] != "MEND":

👉 Reads macro body line by line

🔹 Step 6: Replace parameters
expanded_line = expanded_line.replace(p, param_map[p])

Example:

LDA &ARG1 → LDA A
ADD &ARG2 → ADD B
🔹 Step 7: Add to output
output.append(expanded_line)
🔹 Step 8: Normal lines
else:
    output.append(line)

👉 Non-macro lines are copied as-is

🧪 Example Execution
Input (input.txt)
MACRO
INCR &ARG1,&ARG2
LDA &ARG1
ADD &ARG2
STA &ARG1
MEND

START
INCR A,B
END
After Pass 1
MNT:
INCR → index:0, params:[&ARG1,&ARG2]
MDT:
0 : LDA &ARG1
1 : ADD &ARG2
2 : STA &ARG1
3 : MEND
After Pass 2 (Final Output)
START
LDA A
ADD B
STA A
END
💬 Viva Questions (IMPORTANT)
➤ What is Macro?

A macro is a group of instructions that can be reused with parameters.

➤ Why two-pass macro processor?

First pass stores macro definitions, second pass expands them.

➤ What is MNT?

Stores macro name, MDT index, and parameters.

➤ What is MDT?

Stores macro body.

➤ What is parameter substitution?

Replacing formal parameters with actual arguments.

⚠️ Limitations (say if asked)

This implementation does not support nested macros, keyword parameters, or advanced parameter handling.

🎯 Final Understanding

👉 Your program:

Reads macros
Stores definitions
Expands them correctly
Produces final code

👉 That’s exactly what a basic macro processor should do

