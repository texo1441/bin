# Code Optimization for Three Address Code

tac = [
    "t1 = 5 + 3",
    "t2 = t1 + 0",
    "t3 = 5 + 3",
    "t4 = t2",
    "t5 = t4",
    "t6 = t3 * 1"
]

optimized = []
expr_table = {}
copy_table = {}

print("Original TAC:")
for line in tac:
    print(line)

print("\nOptimized TAC:\n")

for line in tac:
    left, right = line.split("=")
    left = left.strip()
    right = right.strip()

    # ---------------- Constant Folding ----------------
    if "+" in right:
        op1, op2 = right.split("+")
        op1, op2 = op1.strip(), op2.strip()

        if op1.isdigit() and op2.isdigit():
            result = str(int(op1) + int(op2))
            optimized.append(f"{left} = {result}")
            continue

    if "*" in right:
        op1, op2 = right.split("*")
        op1, op2 = op1.strip(), op2.strip()

        if op1.isdigit() and op2.isdigit():
            result = str(int(op1) * int(op2))
            optimized.append(f"{left} = {result}")
            continue

    # ---------------- Algebraic Simplification ----------------
    if "+ 0" in right:
        optimized.append(f"{left} = {right.replace('+ 0', '').strip()}")
        continue

    if "* 1" in right:
        optimized.append(f"{left} = {right.replace('* 1', '').strip()}")
        continue

    # ---------------- Common Subexpression ----------------
    if right in expr_table:
        optimized.append(f"{left} = {expr_table[right]}")
        continue
    else:
        expr_table[right] = left

    # ---------------- Copy Propagation ----------------
    if right in copy_table:
        optimized.append(f"{left} = {copy_table[right]}")
        continue

    if len(right.split()) == 1:
        copy_table[left] = right

    optimized.append(line)

# ---------------- Dead Code Removal ----------------
used = set()
for line in optimized:
    parts = line.split("=")[1].strip().split()
    for p in parts:
        if p.startswith("t"):
            used.add(p)

final_code = []
for line in optimized:
    left = line.split("=")[0].strip()
    if left in used or not left.startswith("t"):
        final_code.append(line)

# ---------------- Output ----------------
for line in final_code:
    print(line)
