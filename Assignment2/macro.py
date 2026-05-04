# Two Pass Macro Processor in Python

mnt = {}   # Macro Name Table
mdt = []   # Macro Definition Table

# ---------------- PASS 1 ----------------
def pass1(lines):
    i = 0
    while i < len(lines):
        if lines[i].strip() == "MACRO":
            i += 1
            header = lines[i].strip()
            parts = header.split()
            macro_name = parts[0]
            params = []

            if len(parts) > 1:
                params = parts[1].split(',')

            # Store in MNT
            mnt[macro_name] = {
                "mdt_index": len(mdt),
                "params": params
            }

            i += 1
            while lines[i].strip() != "MEND":
                mdt.append(lines[i].strip())
                i += 1
            mdt.append("MEND")
        i += 1

# ---------------- PASS 2 ----------------
def pass2(lines):
    output = []
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if line == "MACRO":
            # Skip macro definition
            while lines[i].strip() != "MEND":
                i += 1
            i += 1
            continue

        parts = line.split()
        if len(parts) > 0 and parts[0] in mnt:
            macro_name = parts[0]
            args = []

            if len(parts) > 1:
                args = parts[1].split(',')

            param_map = dict(zip(mnt[macro_name]["params"], args))

            mdt_index = mnt[macro_name]["mdt_index"]

            # Expand macro
            while mdt[mdt_index] != "MEND":
                expanded_line = mdt[mdt_index]

                for p in param_map:
                    expanded_line = expanded_line.replace(p, param_map[p])

                output.append(expanded_line)
                mdt_index += 1
        else:
            output.append(line)

        i += 1

    return output

# ---------------- MAIN ----------------
with open("input.txt", "r") as f:
    lines = f.readlines()

pass1(lines)

print("MNT:")
for k, v in mnt.items():
    print(k, "->", v)

print("\nMDT:")
for i, line in enumerate(mdt):
    print(i, ":", line)

output = pass2(lines)

print("\nExpanded Code:")
for line in output:
    print(line)
