How to run :
python3 optimization.py

Example Output
Original:
t1 = 5 + 3
t2 = t1 + 0
t3 = 5 + 3
t4 = t2
t5 = t4
t6 = t3 * 1
Optimized:
t1 = 8
t2 = t1
t3 = t1
t4 = t2
t6 = t3


Explanation :
What this program does (Big Picture)

👉 It takes Three Address Code (TAC)
👉 Applies optimization techniques
👉 Produces optimized TAC

🔁 Overall Flow
Original TAC
     ↓
Apply optimizations
     ↓
Remove useless code
     ↓
Final optimized TAC
✅ Input TAC
tac = [
    "t1 = 5 + 3",
    "t2 = t1 + 0",
    "t3 = 5 + 3",
    "t4 = t2",
    "t5 = t4",
    "t6 = t3 * 1"
]

👉 These are intermediate instructions from compiler

✅ Data Structures Used
🔹 optimized
optimized = []

👉 Stores intermediate optimized code

🔹 expr_table
expr_table = {}

👉 Used for:

Common Subexpression Elimination

🔹 copy_table
copy_table = {}

👉 Used for:

Copy Propagation

🔥 Step-by-Step Optimization
🔹 1. Loop through each TAC line
for line in tac:
🔹 2. Split instruction
left, right = line.split("=")

Example:

t1 = 5 + 3

👉 becomes:

left  → t1  
right → 5 + 3
🔥 3. Constant Folding
if op1.isdigit() and op2.isdigit():

👉 If both operands are constants:

5 + 3 → 8

👉 Replace:

t1 = 8

✔ Done at compile time
✔ Saves runtime work

🔥 4. Algebraic Simplification
Case 1:
if "+ 0" in right:

👉 Example:

t2 = t1 + 0 → t2 = t1
Case 2:
if "* 1" in right:

👉 Example:

t6 = t3 * 1 → t6 = t3
🔥 5. Common Subexpression Elimination
if right in expr_table:

👉 Example:

t1 = 5 + 3
t3 = 5 + 3

👉 Instead of recomputing:

t3 = t1

✔ Saves repeated computation

🔥 6. Copy Propagation
if len(right.split()) == 1:

👉 Example:

t4 = t2
t5 = t4

👉 Replace:

t5 = t2

✔ Removes unnecessary copies

🔥 7. Dead Code Elimination
Step 1: Find used variables
used = set()

👉 Example:

t5 is never used later
Step 2: Remove unused assignments
if left in used

👉 Removes:

t5 = t4   ❌

✔ Improves efficiency

🧪 Full Example Transformation
Original TAC
t1 = 5 + 3
t2 = t1 + 0
t3 = 5 + 3
t4 = t2
t5 = t4
t6 = t3 * 1
Step-by-step
1. Constant Folding
t1 = 8
t3 = 8
2. Algebraic Simplification
t2 = t1
t6 = t3
3. Common Subexpression
t3 = t1
4. Copy Propagation
t5 = t2
5. Dead Code Removal
t5 removed
✅ Final Output
t1 = 8
t2 = t1
t3 = t1
t4 = t2
t6 = t3
💬 Viva Questions (VERY IMPORTANT)
➤ What is Code Optimization?

Process of improving code efficiency without changing output.

➤ What is Constant Folding?

Evaluating constant expressions at compile time.

➤ What is Common Subexpression?

Avoid recomputing same expression.

➤ What is Dead Code?

Code whose result is not used.

➤ What is Copy Propagation?

Replacing variables with original values.

⚠️ Limitations (say if asked)

This program handles simple TAC and does not use advanced control flow or data flow analysis.

🎯 Final Understanding

👉 This program:

Reads TAC
Applies basic optimizations
Produces improved TAC

👉 That’s exactly what assignment expects ✔
